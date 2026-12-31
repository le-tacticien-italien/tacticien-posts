# Pose la voix de Theo, sa musique et ses bruitages sur un Short déjà fabriqué (l'image ne change pas).
# Usage : python3 mixer_voix.py short.json video.mp4 voix.(mp4|m4a|mp3|wav) sortie.mp4 [--musique fichier] [--sons dossier] [--extrait debut fin]
# - Voix : 55 % du niveau de l'enregistrement de Theo (choix de Theo, sans remise à niveau), pas de 15 %, silence du début coupé, posée à 0,3 s (comme transcrire.py).
# - Musique (fournie par Theo, ex. Trap Hamza de Mixkit) : 10 % de son niveau d'origine, baisse de 10 dB quand la voix parle.
# - Bruitages (pack Mixkit de Theo, FICHE_BRUITAGES.md) : le pic de chaque son est calé sur l'image, réglage de la fiche puis 15 %,
#   pop x3, whoosh x2,2, zoom x2,5, battement de cœur x4 pour qu'ils ne disparaissent pas sous la musique.
# --brut : voix déjà montée (plusieurs prises assemblées), posée telle quelle à 0,3 s.
# Sans --musique ni --sons : la voix seule. Aucun bruitage fabriqué. Ne jamais mettre les sons de Theo dans le dépôt (public, licence Mixkit).
import sys, json, glob, argparse, subprocess, tempfile, os, numpy as np, soundfile as sf
ap = argparse.ArgumentParser(); ap.add_argument('json'); ap.add_argument('video'); ap.add_argument('voix'); ap.add_argument('sortie')
ap.add_argument('--musique'); ap.add_argument('--sons'); ap.add_argument('--extrait', nargs=2, type=float)
ap.add_argument('--brut', action='store_true', help='voix déjà montée : ne pas couper le silence du début')
A = ap.parse_args(); SR = 48000; DEBUT_VOIX = 0.3
VOLUME_VOIX = 0.55  # choix de Theo du 31 décembre 2026 : voix à 55 % du niveau de son enregistrement (aucune remise à niveau)
spec = json.load(open(A.json, encoding='utf-8')); scenes = spec['scenes']
TOTAL = sum(float(s['duree']) for s in scenes); N = int(SR * TOTAL)
def dec(f, ss=None, to=None, af=None):
    c = ['ffmpeg', '-v', 'error'] + (['-ss', str(ss)] if ss is not None else []) + (['-to', str(to)] if to is not None else []) + ['-i', f, '-vn'] + (['-af', af] if af else []) + ['-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float)
# --- voix
v = dec(A.voix, *(A.extrait or (None, None)), af='highpass=f=80')
e = np.convolve(np.abs(v).max(1), np.ones(int(.02 * SR)) / int(.02 * SR), 'same'); seuil = e.max() * .06
i0 = max(0, int(np.argmax(e > seuil)) - int(.1 * SR)); i1 = min(len(v), len(e) - int(np.argmax(e[::-1] > seuil)) + int(.25 * SR))
v = v if A.brut else v[i0:i1]; v = v * VOLUME_VOIX; n = int(.03 * SR); v[:n] *= np.linspace(0, 1, n)[:, None]; v[-n:] *= np.linspace(1, 0, n)[:, None]
voix = np.zeros((N, 2)); a0 = int(DEBUT_VOIX * SR); L = min(len(v), N - a0); voix[a0:a0 + L] = v[:L]
if len(v) > N - a0: print(f"ATTENTION : la voix dépasse la vidéo de {(len(v) - (N - a0)) / SR:.1f} s, allonger les scènes")
# --- bruitages calés sur les temps du JSON
fx = np.zeros((N, 2))
if A.sons:
    def ld(k):
        f = glob.glob(os.path.join(A.sons, f'*{k}*'))[0]; x = dec(f); return x / np.abs(x).max()
    S = {'coeur': (ld('heartbeat'), .45), 'pop': (ld('long-pop'), .55), 'wh': (ld('arrow-whoosh'), .60), 'zo': (ld('zoom-in'), .35), 'im': (ld('deep-impact'), .95)}
    BOOST = {'pop': 3.0, 'wh': 2.2, 'zo': 2.5, 'coeur': 4.0}
    def put(k, debut, d=None, fo=.15):
        x, g = S[k]; g *= BOOST.get(k, 1); x = x[:int(SR * d)].copy() if d else x.copy()
        m = min(int(SR * fo), len(x)); x[-m:] *= np.linspace(1, 0, m)[:, None]
        a = max(0, int(SR * debut)); x = x[:N - a]; fx[a:a + len(x)] += x * g
    def cale(k, t): x = S[k][0]; put(k, t - np.abs(x).max(1).argmax() / SR)
    t = 0.0
    for i, s in enumerate(scenes):
        ty = s['type']
        if i > 0 and ty != 'titre': cale('wh', t)
        if ty in ('accroche', 'titre'):
            if i == 0: put('coeur', 0, 2.0, .3)
            for l in s.get('lignes', []): cale('im' if l.get('pop') else 'pop', t + l['at'])
            if 'flash' in s and not any(l.get('pop') for l in s.get('lignes', [])): cale('im', t + s['flash'])
        elif ty == 'score':
            for b in s.get('buts', []): cale('pop', t + b['at'])
            if 'marqueur' in s: cale('zo', t + s['marqueur']['at'])
            if 'tampon' in s: cale('im' if 'flash' in s else 'pop', t + s['tampon']['at'])
        elif ty == 'stat': cale('pop', t + .05)
        elif ty == 'joueur':
            for st in s.get('stats', []): cale('pop', t + st['at'])
        elif ty == 'frise':
            for et in s.get('etapes', []): cale('pop', t + et['at'])
        elif ty == 'cta': cale('pop', t + .8)
        t += float(s['duree'])
    fx = np.tanh(fx * .89 * .15 * 3) / 3
# --- musique
mus = np.zeros((N, 2))
if A.musique:
    m = dec(A.musique, to=TOTAL + 1)[:N]; m = np.pad(m, ((0, N - len(m)), (0, 0)))
    tt = np.arange(N) / SR; env = np.clip(tt / .3, 0, 1) * np.clip((TOTAL - tt) / 1.3, 0, 1)
    act = (np.convolve(np.abs(voix).max(1), np.ones(int(.05 * SR)) / int(.05 * SR), 'same') > .02 * VOLUME_VOIX).astype(float)
    cible = 1 - (1 - .32) * act; duck = np.empty(N); g = 1.0; ka, kr = 1 / (.10 * SR), 1 / (.40 * SR)
    for k in range(N):
        c = cible[k]; g += max(-ka, c - g) if c < g else min(kr, c - g); duck[k] = g
    mus = m * (env * duck)[:, None] * 0.10
mix = voix + fx + mus
if np.abs(mix).max() > .9: mix = np.tanh(mix * 1.2) / 1.2
tmp = tempfile.mktemp(suffix='.wav'); sf.write(tmp, mix, SR, subtype='PCM_16')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', A.video, '-i', tmp, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', A.sortie], check=True)
os.remove(tmp); print(f"OK {A.sortie} {TOTAL:.1f} s, voix {len(v) / SR:.1f} s" + (", musique 10 %" if A.musique else "") + (", bruitages" if A.sons else ""))
