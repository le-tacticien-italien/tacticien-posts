# Beat original style "GTA type beat" : G-funk West Coast, 94 BPM, mélodie sifflée
import sys, numpy as np, soundfile as sf

SR = 48000
BPM = 94
DUREE = float(sys.argv[1]) if len(sys.argv) > 1 else 40.0
noire = 60 / BPM
n = int(DUREE * SR)
out = np.zeros((n, 2), dtype=np.float64)
rng = np.random.default_rng(7)

def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)

def ajoute(sig, t0, gain=1.0, pan=0.0):
    i = int(t0 * SR)
    if i >= n:
        return
    sig = sig[: n - i]
    out[i:i + len(sig), 0] += sig * gain * (1 - pan) / 1.0
    out[i:i + len(sig), 1] += sig * gain * (1 + pan) / 1.0

def env(longueur, a=0.005, r=0.1):
    t = np.arange(int(longueur * SR)) / SR
    e = np.minimum(1, t / a) * np.exp(-t / r)
    return t, e

# --- batterie ---
def kick():
    t, e = env(0.45, 0.002, 0.16)
    f = 50 + 110 * np.exp(-t * 35)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * e

def snare():
    t, e = env(0.3, 0.001, 0.09)
    bruit = rng.standard_normal(len(t))
    bruit = np.diff(np.concatenate([[0], bruit]))   # bruit plus aigu
    ton = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30)
    return (bruit * 0.5 + ton * 0.6) * e

def hat(ouvert=False):
    t, e = env(0.18 if ouvert else 0.05, 0.001, 0.06 if ouvert else 0.015)
    b = rng.standard_normal(len(t))
    b = np.diff(np.concatenate([[0], np.diff(np.concatenate([[0], b]))]))
    return b * e * 0.25

def clap():
    t, e = env(0.25, 0.001, 0.07)
    b = rng.standard_normal(len(t)) * e
    return b * 0.6

# --- instruments ---
def basse(midi, duree, glisse_de=None):
    t = np.arange(int(duree * SR)) / SR
    f0 = hz(midi)
    if glisse_de is not None:
        f = hz(glisse_de) + (f0 - hz(glisse_de)) * np.minimum(1, t / 0.08)
    else:
        f = np.full_like(t, f0)
    ph = 2 * np.pi * np.cumsum(f) / SR
    sig = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.12 * np.sign(np.sin(ph))
    e = np.minimum(1, t / 0.01) * np.minimum(1, (duree - t) / 0.03)
    return sig * e * 0.55

def accord(notes, duree):
    # piano électrique doux (type Rhodes)
    t = np.arange(int(duree * SR)) / SR
    sig = np.zeros_like(t)
    for m in notes:
        f = hz(m)
        sig += np.sin(2 * np.pi * f * t + 0.6 * np.sin(2 * np.pi * f * t) * np.exp(-t * 3))
    e = np.minimum(1, t / 0.01) * np.exp(-t * 1.1) * np.minimum(1, (duree - t) / 0.05)
    trem = 1 + 0.15 * np.sin(2 * np.pi * 4.5 * t)
    return sig * e * trem * 0.09

def siffle(midi, duree, depuis=None):
    # sifflement : sinus pur + vibrato + souffle, avec glissando
    t = np.arange(int(duree * SR)) / SR
    f0 = hz(midi)
    f = f0 if depuis is None else hz(depuis) + (f0 - hz(depuis)) * np.minimum(1, t / 0.06)
    vib = 1 + 0.012 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t / 0.15)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    souffle = rng.standard_normal(len(t)) * 0.02
    e = np.minimum(1, t / 0.04) * np.minimum(1, (duree - t) / 0.06)
    return (np.sin(ph) + souffle) * e * 0.22

# progression sur 4 mesures (accords de 4 temps) : Am7, Dm9, G7, Cmaj7 -> couleur G-funk
ACCORDS = [[57, 60, 64, 67], [50, 57, 60, 64], [55, 59, 62, 65], [48, 55, 59, 64]]
BASSES = [33, 38, 31, 36]
# mélodie sifflée (midi, début en temps, durée en temps) sur 4 mesures
MELODIE = [(76, 0, 1.5), (74, 1.5, 0.5), (72, 2, 1), (69, 3, 1),
           (74, 4, 1.5), (72, 5.5, 0.5), (69, 6, 2),
           (71, 8, 1), (74, 9, 1), (77, 10, 1.5), (76, 11.5, 0.5),
           (76, 12, 1), (72, 13, 1), (71, 14, 2)]

mesure = 4 * noire
nb_mesures = int(DUREE / mesure) + 1
for m in range(nb_mesures):
    t0 = m * mesure
    idx = m % 4
    # accords
    ajoute(accord(ACCORDS[idx], mesure), t0, 1.0, -0.2)
    # basse funky (syncopée, avec glissades)
    b = BASSES[idx]
    motif = [(0, 0.75, b, b - 12), (1.0, 0.4, b + 12, None), (1.5, 0.5, b, None),
             (2.5, 0.5, b + 7, None), (3.25, 0.6, b, b + 2)]
    for pos, d, note, gl in motif:
        ajoute(basse(note, d * noire, gl), t0 + pos * noire, 1.0)
    # batterie : swing léger sur les charlestons
    for temps in range(4):
        tt = t0 + temps * noire
        if temps in (0,):
            ajoute(kick(), tt, 0.9)
        if temps == 2:
            ajoute(kick(), tt + 0.5 * noire, 0.7)
        if temps in (1, 3):
            ajoute(snare(), tt, 0.55)
            ajoute(clap(), tt + 0.01, 0.25)
        for sub in range(4):
            sw = 0.03 if sub % 2 else 0
            ajoute(hat(ouvert=(sub == 2 and temps == 3)), tt + (sub * 0.25 + sw) * noire, 0.6, 0.3)
    if m % 4 == 3:
        ajoute(kick(), t0 + 3.75 * noire, 0.6)
    # mélodie sifflée toutes les 4 mesures, à partir de la 3e mesure
    if m % 4 == 0 and m >= 2 or m == 0:
        pass
for bloc in range(0, nb_mesures, 4):
    if bloc == 0:
        continue      # on laisse l'intro sans sifflement pour que la voix démarre propre
    t0 = bloc * mesure
    prec = None
    for note, deb, d in MELODIE:
        ajoute(siffle(note, d * noire * 0.95, prec), t0 + deb * noire, 1.0, 0.15)
        prec = note

# petit écho sur l'ensemble (style vintage) puis normalisation
delai = int(0.75 * noire * SR)
echo = np.zeros_like(out)
echo[delai:] = out[:-delai] * 0.18
out = out + echo
out = np.tanh(out * 1.2)
fin = int(1.5 * SR)
out[-fin:] *= np.linspace(1, 0, fin)[:, None]
out = out / np.max(np.abs(out)) * 0.85
sf.write(sys.argv[2] if len(sys.argv) > 2 else "beat.wav", out.astype(np.float32), SR)
print("beat ok", DUREE)
