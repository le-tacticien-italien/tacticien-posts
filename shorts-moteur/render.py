# Moteur de Shorts du Tacticien Italien
# Usage : python3 render.py short.json dossier_sortie
# Le fichier JSON décrit les scènes et les phrases de la voix off ; le moteur fabrique
# la voix, le beat, les animations calées sur la voix, puis assemble le MP4 vertical.
import json, os, sys, math, subprocess
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ICI = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
FONTS = "/usr/share/fonts/truetype/google-fonts/ofl/"
ANTON = FONTS + "anton/Anton-Regular.ttf"
MONT = FONTS + "montserrat/Montserrat[wght].ttf"
BLEU_HAUT, BLEU_BAS = (12, 34, 84), (4, 13, 38)
COUL = {"blanc": (255, 255, 255), "gris": (170, 185, 215), "or": (245, 196, 66),
        "rouge": (226, 58, 62), "bleu": (90, 170, 255), "vert": (40, 190, 110),
        "violet": (170, 120, 255), "orange": (255, 140, 50), "fond": BLEU_BAS}
VERT_IT, BLANC_IT, ROUGE_IT = (0, 146, 70), (255, 255, 255), (206, 43, 55)
SR_VOIX, PAUSE, PAUSE_SCENE, DEBUT = 24000, 0.22, 0.42, 0.15
CLARTE = ("highpass=f=90,equalizer=f=300:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,"
          "highshelf=f=7500:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=80")
TRANS = 0.42          # durée de la transition entre deux scènes (secondes)
HAUT_FIXE = 200       # au-dessus de cette ligne (drapeau + nom de la chaîne), rien ne bouge

def c(nom):
    return COUL.get(nom, COUL["blanc"]) if isinstance(nom, str) else tuple(nom)

# ---------------------------------------------------------------- voix off
def nettoyer(x, sr, vitesse, dos):
    # retire les blancs au début et à la fin de chaque phrase
    e = np.abs(x) > 0.02 * np.max(np.abs(x))
    if e.any():
        i0, i1 = np.argmax(e), len(e) - np.argmax(e[::-1])
        x = x[max(0, i0 - int(0.03 * sr)): min(len(x), i1 + int(0.08 * sr))]
    # raccourcit les blancs trop longs à l'intérieur d'une phrase (plus de 0,18 s)
    fen = int(0.02 * sr); n = len(x) // fen
    if n > 0:
        seuil = 0.03 * np.max(np.abs(x))
        calme = [np.max(np.abs(x[j * fen:(j + 1) * fen])) < seuil for j in range(n)]
        garde, run = [], 0
        for j in range(n):
            run = run + 1 if calme[j] else 0
            if run <= 9:
                garde.append(x[j * fen:(j + 1) * fen])
        x = np.concatenate(garde + [x[n * fen:]])
    # accélère un peu sans changer la hauteur de la voix
    if abs(vitesse - 1) > 0.01:
        src, dst = os.path.join(dos, "tmp_in.wav"), os.path.join(dos, "tmp_out.wav")
        sf.write(src, x, sr)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af", f"atempo={vitesse}", dst], check=True)
        x, _ = sf.read(dst, dtype="float32")
    return x

def voix_locale(spec, dossier, outil):
    # voix fabriquée en local, toutes les phrases d'un coup (le modèle n'est chargé qu'une fois)
    #  - "pocket" : Pocket TTS (Kyutai), voix française naturelle, clone la voix de Theo
    #  - "theo"   : Chatterbox (garde un accent anglais, gardé en secours)
    if outil == "pocket":
        py = os.environ.get("POCKET_PY", "/home/claude/pk/bin/python")
        voix = spec.get("voix_pocket") or os.environ.get("VOIX_THEO_REF", "/home/claude/voix_theo/theo_ref.wav")
        textes = [ph.get("dit_ia", ph["texte"]) for sc in spec["scenes"] for ph in sc["phrases"]]
        cmd = lambda jp, dos: [py, os.path.join(ICI, "voix_pocket.py"), jp, dos, voix]
        vitesse = spec.get("vitesse_theo", 1.0)
    else:
        py = os.environ.get("CHATTERBOX_PY", "/home/claude/cb/bin/python")
        ref = os.environ.get("VOIX_THEO_REF", "/home/claude/voix_theo/theo_ref.wav")
        textes = [ph.get("dit", ph["texte"]) for sc in spec["scenes"] for ph in sc["phrases"]]
        cmd = lambda jp, dos: [py, os.path.join(ICI, "voix_clone.py"), jp, dos, ref, json.dumps(spec.get("reglages_voix", {}))]
        vitesse = spec.get("vitesse_theo", 1.12)
    dos = os.path.join(dossier, f"phrases_{outil}"); os.makedirs(dos, exist_ok=True)
    jp = os.path.join(dossier, "phrases.json"); json.dump(textes, open(jp, "w", encoding="utf-8"), ensure_ascii=False)
    deja = os.path.join(dos, "textes.json")
    if not (os.path.exists(deja) and json.load(open(deja, encoding="utf-8")) == [textes, cmd(jp, dos)[3:]]):
        subprocess.run(cmd(jp, dos), check=True)
        json.dump([textes, cmd(jp, dos)[3:]], open(deja, "w", encoding="utf-8"), ensure_ascii=False)
    sons = []
    for i in range(len(textes)):
        src, wav = os.path.join(dos, f"{i:03d}.wav"), os.path.join(dos, f"{i:03d}_24k.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", str(SR_VOIX), wav], check=True)
        x, sr = sf.read(wav, dtype="float32")
        sons.append(nettoyer(x, sr, vitesse, dos))
    return sons

def identifiants_elevenlabs():
    # clé et voix : variables ELEVENLABS_API_KEY / ELEVENLABS_VOICE_ID, sinon le fichier privé
    # /home/claude/tacticien-voix/elevenlabs.json {"api_key", "voice_id"} (dépôt privé, jamais ce dépôt public)
    cle, voix = os.environ.get("ELEVENLABS_API_KEY"), os.environ.get("ELEVENLABS_VOICE_ID")
    f = os.environ.get("ELEVENLABS_FICHIER", "/home/claude/tacticien-voix/elevenlabs.json")
    if (not cle or not voix) and os.path.exists(f):
        d = json.load(open(f, encoding="utf-8")); cle, voix = cle or d.get("api_key"), voix or d.get("voice_id")
    if not cle or not voix:
        raise SystemExit("ElevenLabs : clé ou identifiant de voix introuvable")
    return cle, voix

def voix_elevenlabs(spec, dossier):
    # voix de Theo clonée chez ElevenLabs. Le texte envoyé est "dit_ia" s'il existe, sinon "texte"
    # (ElevenLabs lit bien les noms italiens et les chiffres : pas besoin de l'orthographe phonétique de "dit").
    import urllib.request, hashlib
    cle, voix = identifiants_elevenlabs()
    textes = [ph.get("dit_ia", ph["texte"]) for sc in spec["scenes"] for ph in sc["phrases"]]
    dos = os.path.join(dossier, "phrases_elevenlabs"); os.makedirs(dos, exist_ok=True)
    reg = {"stability": 0.45, "similarity_boost": 0.85, "style": 0.25, "use_speaker_boost": True}
    reg.update(spec.get("reglages_voix", {}))
    modele = spec.get("modele_voix", "eleven_multilingual_v2")
    sons = []
    for i, txt in enumerate(textes):
        corps = {"text": txt, "model_id": modele, "voice_settings": reg,
                 "previous_text": " ".join(textes[max(0, i - 2):i]), "next_text": " ".join(textes[i + 1:i + 3])}
        h = hashlib.sha1(json.dumps([corps, voix], sort_keys=True).encode()).hexdigest()[:12]
        mp3 = os.path.join(dos, f"{i:03d}_{h}.mp3")
        if not os.path.exists(mp3):  # déjà fait : on ne repaie pas la même phrase
            req = urllib.request.Request(
                f"https://api.elevenlabs.io/v1/text-to-speech/{voix}?output_format=mp3_44100_128",
                data=json.dumps(corps).encode(), method="POST",
                headers={"xi-api-key": cle, "Content-Type": "application/json", "Accept": "audio/mpeg"})
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    open(mp3, "wb").write(r.read())
            except urllib.error.HTTPError as e:
                raise SystemExit(f"ElevenLabs a refusé la phrase {i + 1} : {e.code} {e.read()[:300]!r}")
            print(f"[elevenlabs] phrase {i + 1}/{len(textes)}", file=sys.stderr)
        wav = os.path.join(dos, f"{i:03d}.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-ac", "1", "-ar", str(SR_VOIX), wav], check=True)
        x, sr = sf.read(wav, dtype="float32")
        sons.append(nettoyer(x, sr, spec.get("vitesse_theo", 1.05), dos))
    return sons

def fabriquer_voix(spec, dossier):
    mode = spec.get("voix", "auto")
    if mode in ("theo", "pocket", "elevenlabs"):
        sons = iter(voix_elevenlabs(spec, dossier) if mode == "elevenlabs" else voix_locale(spec, dossier, mode))
        dire = lambda texte: (next(sons), SR_VOIX)
    elif mode == "aucune":
        # Short sans voix : chaque phrase reste à l'écran le temps de la lire (texte + musique)
        lecture = spec.get("lecture", 0.30)  # secondes par mot
        dire = lambda texte: (np.zeros(int(SR_VOIX * max(1.6, 0.6 + lecture * len(texte.split()))), np.float32), SR_VOIX)
    else:
        from kokoro_onnx import Kokoro
        modele = os.environ.get("KOKORO_DIR", "/home/claude/tts")
        k = Kokoro(os.path.join(modele, "kokoro-v1.0.onnx"), os.path.join(modele, "voices-v1.0.bin"))
        dire = lambda texte: k.create(texte, voice="ff_siwis", speed=spec.get("vitesse", 1.12), lang="fr-fr")
    morceaux = [np.zeros(int(DEBUT * SR_VOIX), np.float32)]
    t = DEBUT
    for sc in spec["scenes"]:
        sc["_debut"] = t
        for j, ph in enumerate(sc["phrases"]):
            s, sr = dire(ph["texte"] if mode == "aucune" else ph.get("dit", ph["texte"]))
            s = s.astype(np.float32)
            pause = PAUSE_SCENE if j == len(sc["phrases"]) - 1 else PAUSE
            ph["_debut"], ph["_duree"] = t, len(s) / sr
            morceaux += [s, np.zeros(int(pause * SR_VOIX), np.float32)]
            t += len(s) / sr + pause
        sc["_fin"] = t
    voix = np.concatenate(morceaux)
    voix = voix / max(1e-6, np.max(np.abs(voix))) * 0.9
    sf.write(os.path.join(dossier, "voix.wav"), voix, SR_VOIX)
    spec["scenes"][-1]["_fin"] = t + 1.2
    return t + 1.2

# ---------------------------------------------------------------- dessin
_c = {}
def anton(s):
    return _c.setdefault(("a", s), ImageFont.truetype(ANTON, s))
def mont(s, w="Bold"):
    k = ("m", s, w)
    if k not in _c:
        f = ImageFont.truetype(MONT, s); f.set_variation_by_name(w); _c[k] = f
    return _c[k]
def eo(t):
    t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def eb(t):
    t = max(0.0, min(1.0, t)); k = 1.7
    return 1 + (k + 1) * (t - 1) ** 3 + k * (t - 1) ** 2

def police_qui_rentre(txt, police, taille, largeur_max):
    # réduit la taille du texte jusqu'à ce qu'il tienne dans la largeur voulue
    while taille > 30:
        f = police(taille)
        l, _, r, _ = f.getbbox(txt)
        if r - l <= largeur_max:
            return f
        taille -= 6
    return police(taille)

def fond():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    for y in range(H):
        r = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(BLEU_HAUT[i] * (1 - r) + BLEU_BAS[i] * r) for i in range(3)))
    halo = Image.new("L", (W // 4, H // 4), 0)
    ImageDraw.Draw(halo).ellipse([W // 16, H // 10, W // 4 - W // 16, H // 4 - H // 10], fill=60)
    halo = halo.filter(ImageFilter.GaussianBlur(30)).resize((W, H))
    img = Image.composite(Image.new("RGB", (W, H), (40, 80, 160)), img, halo)
    d = ImageDraw.Draw(img)
    t3 = W // 3
    d.rectangle([0, 0, t3, 14], fill=VERT_IT); d.rectangle([t3, 0, 2 * t3, 14], fill=BLANC_IT)
    d.rectangle([2 * t3, 0, W, 14], fill=ROUGE_IT)
    f = mont(38, "ExtraBold"); l, _, r, _ = d.textbbox((0, 0), "LE TACTICIEN ITALIEN", font=f)
    d.text((W / 2 - (r - l) / 2 - l, 150), "LE TACTICIEN ITALIEN", font=f, fill=c("gris"))
    return img

def zoom(base, txt, cx, cy, font, fill, scale=1.0, alpha=1.0, angle=0):
    if scale <= 0.01 or alpha <= 0.01 or not txt:
        return
    l, t, r, b = font.getbbox(txt)
    w, h = r - l + 24, b - t + 24
    cal = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(cal).text((12 - l, 12 - t), txt, font=font, fill=fill + (int(255 * alpha),))
    if abs(scale - 1) > 0.01:
        cal = cal.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.LANCZOS)
    if angle:
        cal = cal.rotate(angle, expand=True, resample=Image.BICUBIC)
    base.paste(cal, (int(cx - cal.width / 2), int(cy - cal.height / 2)), cal)

def etiquette(base, txt, cx, cy, font, fond_c, texte_c, scale=1.0, angle=0, pad=(36, 18)):
    if scale <= 0.01 or not txt:
        return
    l, t, r, b = font.getbbox(txt)
    w, h = r - l + 2 * pad[0], b - t + 2 * pad[1]
    cal = Image.new("RGBA", (w + 8, h + 8), (0, 0, 0, 0))
    dc = ImageDraw.Draw(cal)
    dc.rounded_rectangle([4, 4, w + 4, h + 4], radius=h // 2, fill=fond_c + (255,))
    dc.text((4 + pad[0] - l, 4 + pad[1] - t), txt, font=font, fill=texte_c + (255,))
    if abs(scale - 1) > 0.01:
        cal = cal.resize((max(1, int(cal.width * scale)), max(1, int(cal.height * scale))), Image.LANCZOS)
    if angle:
        cal = cal.rotate(angle, expand=True, resample=Image.BICUBIC)
    base.paste(cal, (int(cx - cal.width / 2), int(cy - cal.height / 2)), cal)

def t_phrase(sc, i, delai=0.0):
    # moment où l'élément lié à la phrase i de la scène apparaît
    i = max(0, min(i, len(sc["phrases"]) - 1))
    return sc["phrases"][i]["_debut"] + delai

# ---------------------------------------------------------------- types de scènes
# Chaque scène peut avoir "surtitre" (petite ligne grise en haut) et "tampon"
# ({"texte", "phrase", "couleur"}) : une étiquette penchée qui apparaît sur une phrase.

def scene_titre(img, sc, t):
    # "lignes" : [{"texte", "couleur", "phrase" (index de la phrase où elle apparaît), "taille"}]
    lignes = sc["lignes"]
    tailles = [li.get("taille", 150) for li in lignes]
    hauteur = sum(int(s * 1.15) for s in tailles)
    y = 900 - hauteur / 2
    for li, s in zip(lignes, tailles):
        f = police_qui_rentre(li["texte"], anton, s, 900)
        y += s * 0.575
        zoom(img, li["texte"], W // 2, y, f, c(li.get("couleur", "blanc")),
             eb((t - t_phrase(sc, li.get("phrase", 0), li.get("delai", 0))) / 0.35))
        y += s * 0.575

def scene_score(img, sc, t):
    # "equipes": [nom1, nom2], "couleurs": [c1, c2], "buts": [{"equipe":1|2, "minute":"45+1'",
    #  "minute_num":46, "buteur", "phrase", "delai"}], "frise": true/false,
    # "score_fixe": [a, b] (affiche ce score sans rejouer les buts, pour une accroche)
    d = ImageDraw.Draw(img, "RGBA")
    c1, c2 = c(sc.get("couleurs", ["or", "bleu"])[0]), c(sc.get("couleurs", ["or", "bleu"])[1])
    e1, e2 = sc["equipes"]
    k = eb((t - sc["_debut"]) / 0.35)
    ys = 620
    zoom(img, e1, 270, ys - 150, police_qui_rentre(e1, anton, 76, 420), c1, k)
    zoom(img, e2, 810, ys - 150, police_qui_rentre(e2, anton, 76, 420), c2, k)
    buts = [dict(b, _t=t_phrase(sc, b.get("phrase", 0), b.get("delai", 0.8))) for b in sc.get("buts", [])]
    if "score_fixe" in sc:
        s1, s2 = sc["score_fixe"]; p1 = p2 = 1.0
    else:
        vus = [b for b in buts if t >= b["_t"]]
        s1 = sum(1 for b in vus if b["equipe"] == 1); s2 = sum(1 for b in vus if b["equipe"] == 2)
        def pop(e):
            ts = [b["_t"] for b in vus if b["equipe"] == e]
            return 1 + 0.45 * (1 - eo((t - max(ts)) / 0.35)) if ts else 1.0
        p1, p2 = pop(1), pop(2)
    zoom(img, str(s1), 360, ys + 40, anton(300), c1, k * p1)
    zoom(img, "-", W // 2, ys + 30, anton(200), c("gris"), k)
    zoom(img, str(s2), 720, ys + 40, anton(300), c2, k * p2)
    if "score_fixe" in sc:
        return
    vus = [b for b in buts if t >= b["_t"]]
    if vus and not tampon_actif(sc, t):
        b = vus[-1]
        etiquette(img, f"BUT  {b['minute']}  {b['buteur'].upper()}", W // 2, ys + 250, mont(44, "ExtraBold"),
                  c1 if b["equipe"] == 1 else c2, BLEU_BAS, eb((t - b["_t"]) / 0.3))
    if sc.get("frise", True):
        x0, x1, ty = 100, 940, 1030
        mmax = max([92] + [b.get("minute_num", 0) + 2 for b in buts])
        xm = lambda m: x0 + (x1 - x0) * m / mmax
        a = eo((t - sc["_debut"]) / 0.4)
        d.line([(x0, ty), (x1, ty)], fill=(255, 255, 255, int(140 * a)), width=4)
        for m, lab in ((0, "0'"), (45, "MT"), (90, "90'")):
            d.line([(xm(m), ty - 16), (xm(m), ty + 16)], fill=(255, 255, 255, int(160 * a)), width=3)
            f = mont(26, "SemiBold"); l, _, r, _ = d.textbbox((0, 0), lab, font=f)
            d.text((xm(m) - (r - l) / 2 - l, ty + 70), lab, font=f, fill=c("gris") + (int(255 * a),))
        cur = vus[-1].get("minute_num", 0) if vus else 0
        nxt = [b for b in buts if b["_t"] > t]
        if nxt:
            dep_t = vus[-1]["_t"] if vus else sc["_debut"]
            cur += (nxt[0].get("minute_num", 0) - cur) * eo((t - dep_t) / max(0.3, nxt[0]["_t"] - dep_t)) * 0.85
        d.line([(x0, ty), (xm(cur), ty)], fill=(255, 255, 255, int(255 * a)), width=6)
        for b in vus:
            s = eb((t - b["_t"]) / 0.3); col = c1 if b["equipe"] == 1 else c2
            dy = (-40 if b["equipe"] == 1 else 40) * s; x = xm(b.get("minute_num", 0)); rr = 16 * s
            d.line([(x, ty), (x, ty + dy)], fill=col + (255,), width=3)
            d.ellipse([x - rr, ty + dy - rr, x + rr, ty + dy + rr], fill=col + (255,))
    y1 = y2 = 1180
    for b in vus:
        a2 = eo((t - b["_t"]) / 0.3); txt = f"{b['minute']}  {b['buteur']}"; f = mont(40, "Bold")
        if b["equipe"] == 1:
            d.text((90 + 30 * (1 - a2), y1), txt, font=f, fill=c1 + (int(255 * a2),)); y1 += 62
        else:
            l, _, r, _ = d.textbbox((0, 0), txt, font=f)
            d.text((930 - (r - l) - 30 * (1 - a2), y2), txt, font=f, fill=c2 + (int(255 * a2),)); y2 += 62

def scene_stat(img, sc, t):
    # "grand" (gros chiffre ou mot), "sous" (ligne sous le chiffre), "petit" (ligne de contexte)
    zoom(img, sc.get("grand", ""), W // 2, 700, police_qui_rentre(sc.get("grand", ""), anton, 260, 940),
         c(sc.get("couleur", "bleu")), eb((t - sc["_debut"]) / 0.3))
    zoom(img, sc.get("sous", ""), W // 2, 920, police_qui_rentre(sc.get("sous", ""), anton, 120, 940),
         c("blanc"), eb((t - sc["_debut"] - 0.3) / 0.3))
    zoom(img, sc.get("petit", ""), W // 2, 1100, police_qui_rentre(sc.get("petit", ""), mont, 56, 940),
         c("or"), 1, eo((t - sc["_debut"] - 0.8) / 0.3))

def scene_barres(img, sc, t):
    # classement horizontal : "titre", "unite", "items": [{"label", "valeur", "couleur", "phrase"}] (5 max)
    d = ImageDraw.Draw(img, "RGBA")
    zoom(img, sc.get("titre", ""), W // 2, 400, police_qui_rentre(sc.get("titre", ""), anton, 110, 940),
         c(sc.get("couleur_titre", "or")), eb((t - sc["_debut"]) / 0.35))
    items = sc["items"][:6]
    vmax = max(abs(float(it["valeur"])) for it in items) or 1
    x0, x1 = 90, 830
    for i, it in enumerate(items):
        t0 = t_phrase(sc, it.get("phrase", 0), it.get("delai", 0.3 + 0.35 * i))
        if t < t0:
            continue
        k = eo((t - t0) / 0.6); y = 600 + i * 150
        f = mont(42, "ExtraBold")
        d.text((x0, y), it["label"], font=f, fill=c("blanc") + (int(255 * min(1, k * 2)),))
        larg = (x1 - x0) * abs(float(it["valeur"])) / vmax * k
        col = c(it.get("couleur", "or"))
        d.rounded_rectangle([x0, y + 60, x0 + max(12, larg), y + 110], radius=12, fill=col + (255,))
        val = it.get("affiche", f"{it['valeur']}{sc.get('unite', '')}")
        d.text((x0 + max(12, larg) + 16, y + 62), str(val), font=mont(40, "ExtraBold"), fill=c("blanc") + (255,))

def scene_cta(img, sc, t):
    u = t - sc["_debut"]
    zoom(img, sc.get("ligne1", ""), W // 2, 660, police_qui_rentre(sc.get("ligne1", ""), anton, 110, 940), c("blanc"), eb(u / 0.3))
    zoom(img, sc.get("ligne2", ""), W // 2, 820, police_qui_rentre(sc.get("ligne2", ""), anton, 110, 940), c("or"), eb((u - 0.25) / 0.3))
    puls = 1 + 0.04 * math.sin(max(0, u - 1.2) * 6)
    etiquette(img, sc.get("bouton", "DIS-LE EN COMMENTAIRE"), W // 2, 1040, mont(46, "ExtraBold"), c("rouge"), c("blanc"),
              eb((u - 0.9) / 0.3) * puls)
    zoom(img, sc.get("petit", "Abonne-toi pour le calcio en data"), W // 2, 1200, mont(40, "SemiBold"), c("gris"), 1, eo((u - 1.5) / 0.4))

def scene_joueur(img, sc, t):
    # carte d'un joueur : "nom" (gros), "prenom" (au-dessus), "infos" (ligne sous le nom, ex. "DÉFENSEUR  ·  JUVENTUS"),
    # "chiffres": [{"valeur", "label", "phrase", "delai"}] (3 max), "couleur" (couleur du nom)
    u = t - sc["_debut"]
    zoom(img, sc.get("prenom", ""), W // 2, 520, police_qui_rentre(sc.get("prenom", ""), anton, 90, 940), c("blanc"), eb(u / 0.3))
    zoom(img, sc.get("nom", ""), W // 2, 690, police_qui_rentre(sc.get("nom", ""), anton, 210, 960),
         c(sc.get("couleur", "or")), eb((u - 0.12) / 0.32))
    d = ImageDraw.Draw(img, "RGBA")
    a = eo((u - 0.4) / 0.4); lw = int(300 * a)
    for i, col in enumerate((VERT_IT, BLANC_IT, ROUGE_IT)):
        d.rectangle([W // 2 - lw + i * 2 * lw // 3, 830, W // 2 - lw + (i + 1) * 2 * lw // 3, 840], fill=col + (255,))
    zoom(img, sc.get("infos", ""), W // 2, 900, police_qui_rentre(sc.get("infos", ""), mont, 46, 940), c("gris"), 1, eo((u - 0.5) / 0.3))
    ch = sc.get("chiffres", [])[:3]
    for i, it in enumerate(ch):
        t0 = t_phrase(sc, it.get("phrase", 0), it.get("delai", 0.6 + 0.3 * i))
        k = eb((t - t0) / 0.32)
        if k <= 0.01:
            continue
        cx = W // 2 + (i - (len(ch) - 1) / 2) * 330
        zoom(img, str(it["valeur"]), cx, 1090, police_qui_rentre(str(it["valeur"]), anton, 130, 300), c(it.get("couleur", "bleu")), k)
        zoom(img, it.get("label", ""), cx, 1200, police_qui_rentre(it.get("label", ""), mont, 34, 300), c("blanc"), 1, min(1, k))

def scene_frise(img, sc, t):
    # parcours en dates : "titre", "etapes": [{"date", "texte", "couleur", "phrase", "delai"}] (5 max)
    d = ImageDraw.Draw(img, "RGBA")
    zoom(img, sc.get("titre", ""), W // 2, 440, police_qui_rentre(sc.get("titre", ""), anton, 100, 940),
         c(sc.get("couleur_titre", "or")), eb((t - sc["_debut"]) / 0.35))
    et = sc["etapes"][:5]
    x, y0, pas = 170, 600, 190
    vus = [i for i, e in enumerate(et) if t >= t_phrase(sc, e.get("phrase", i), e.get("delai", 0.2))]
    if vus:
        dern = vus[-1]; t0 = t_phrase(sc, et[dern].get("phrase", dern), et[dern].get("delai", 0.2))
        ybas = y0 + pas * (dern - 1) + pas * eo((t - t0) / 0.4) if dern > 0 else y0
        d.line([(x, y0), (x, ybas)], fill=(255, 255, 255, 120), width=6)
    for i in vus:
        e = et[i]; t0 = t_phrase(sc, e.get("phrase", i), e.get("delai", 0.2))
        k = eo((t - t0) / 0.35); y = y0 + i * pas; col = c(e.get("couleur", "or"))
        rr = 22 * eb((t - t0) / 0.3)
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=col + (255,))
        fa = int(255 * k); dx = 40 * (1 - k)
        d.text((x + 60 + dx, y - 62), str(e["date"]), font=anton(64), fill=col + (fa,))
        f = police_qui_rentre(e["texte"], lambda s_: mont(s_, "Bold"), 44, 760)
        d.text((x + 60 + dx, y + 14), e["texte"], font=f, fill=c("blanc") + (fa,))

TYPES = {"titre": scene_titre, "joueur": scene_joueur, "frise": scene_frise, "score": scene_score, "stat": scene_stat, "barres": scene_barres, "cta": scene_cta}

def tampon_actif(sc, t):
    # le tampon s'affiche à partir de sa phrase, et disparaît au début de "fin_phrase" si elle est donnée
    tp = sc.get("tampon")
    if not tp or t < t_phrase(sc, tp.get("phrase", 0), tp.get("delai", 0.4)):
        return False
    return "fin_phrase" not in tp or t < t_phrase(sc, tp["fin_phrase"], tp.get("fin_delai", 0.0))

def rendu_scene(base, sc, t):
    img = base.copy()
    TYPES[sc["type"]](img, sc, t)
    tp = sc.get("tampon")
    if tampon_actif(sc, t):
        y = 870 if sc["type"] == "score" else 1300
        clair = tp.get("couleur", "rouge") in ("blanc", "or", "gris")
        etiquette(img, tp["texte"], W // 2, y, anton(76), c(tp.get("couleur", "rouge")), BLEU_BAS if clair else c("blanc"),
                  eb((t - t_phrase(sc, tp.get("phrase", 0), tp.get("delai", 0.4))) / 0.3), angle=-5)
    return img

def camera(img, base, echelle, dy):
    # zoom lent + glissement vertical de la zone de contenu, le haut (drapeau, nom de la chaîne) reste fixe
    out = base.copy()
    zone = img.crop((0, HAUT_FIXE, W, H))
    if abs(echelle - 1) > 0.002:
        zw, zh = int(W * echelle), int((H - HAUT_FIXE) * echelle)
        zone = zone.resize((zw, zh), Image.BILINEAR)
        zone = zone.crop(((zw - W) // 2, (zh - (H - HAUT_FIXE)) // 2, (zw - W) // 2 + W, (zh - (H - HAUT_FIXE)) // 2 + H - HAUT_FIXE))
    out.paste(zone.crop((0, max(0, -int(dy)), W, H - HAUT_FIXE - max(0, int(dy)))), (0, HAUT_FIXE + max(0, int(dy))))
    return out

def sous_titre(img, spec, sc, t):
    # sous-titres mot à mot : le mot prononcé s'allume en or
    ph = next((p for p in sc["phrases"] if p["_debut"] - 0.05 <= t < p["_debut"] + p["_duree"] + 0.15), None)
    if ph is None:
        return
    mots = []
    for m in ph["texte"].split():
        # la ponctuation isolée (« ! », « ? », « : ») reste collée au mot d'avant
        if mots and all(ch in "!?:;…»" for ch in m):
            mots[-1] += "\u00a0" + m
        else:
            mots.append(m)
    if not mots:
        return
    poids = [len(m) + 2 for m in mots]; tot = sum(poids)
    avance = (t - ph["_debut"]) / max(0.1, ph["_duree"])
    cumul, actif = 0, len(mots) - 1
    for i, p in enumerate(poids):
        cumul += p
        if avance < cumul / tot:
            actif = i; break
    f = mont(58 if spec.get("voix") == "aucune" else 50, "ExtraBold"); d = ImageDraw.Draw(img)
    esp = d.textlength(" ", font=f); lignes, cur, lg = [], [], 0
    for i, m in enumerate(mots):
        w = d.textlength(m, font=f)
        if cur and lg + esp + w > 920:
            lignes.append(cur); cur, lg = [], 0
        cur.append((i, m, w)); lg += (esp if len(cur) > 1 else 0) + w
    lignes.append(cur)
    a = eo((t - ph["_debut"] + 0.05) / 0.15)
    y = 1600 - (len(lignes) - 1) * 36
    for li in lignes:
        larg = sum(w for _, _, w in li) + esp * (len(li) - 1); x = W / 2 - larg / 2
        for i, m, w in li:
            col = c("or") if i == actif else c("blanc")
            d.text((x, y + 12 * (1 - a)), m, font=f, fill=col, stroke_width=6, stroke_fill=BLEU_BAS)
            x += w + esp
        y += 72

def frame(spec, base, t):
    scs = spec["scenes"]
    i = next((j for j, s in enumerate(scs) if s["_debut"] <= t < s["_fin"]), len(scs) - 1)
    sc = scs[i]
    dur = max(0.5, sc["_fin"] - sc["_debut"]); p = (t - sc["_debut"]) / dur
    img = camera(rendu_scene(base, sc, t), base, 1 + 0.035 * p, 0)
    u = t - sc["_debut"]
    if i > 0 and u < TRANS:
        # transition : l'ancienne scène part vers le haut, la nouvelle arrive par le bas
        pr = scs[i - 1]; k = eo(u / TRANS)
        ancienne = camera(rendu_scene(base, pr, t), base, 1.035 + 0.04 * k, -220 * k)
        nouvelle = camera(rendu_scene(base, sc, t), base, 1.0 + 0.06 * (1 - k), 260 * (1 - k))
        # l'ancienne s'efface dans la première moitié, la nouvelle apparaît ensuite : pas de mélange illisible
        ancienne = Image.blend(base, ancienne, max(0.0, 1 - u / (TRANS * 0.45)))
        img = Image.blend(ancienne, nouvelle, eo((u - TRANS * 0.4) / (TRANS * 0.6)))
    d = ImageDraw.Draw(img)
    st = sc.get("surtitre", "")
    if st:
        meme = i > 0 and scs[i - 1].get("surtitre", "") == st
        a = 1 if (meme or i == 0) else eo(u / 0.4)
        zoom(img, st, W // 2, 300, mont(38, "Bold"), c("gris"), 1, a)
    if spec.get("sous_titres", True):
        sous_titre(img, spec, sc, t)
    fl = sc.get("flash_phrase")
    if fl is not None:
        tf = t_phrase(sc, fl, sc.get("flash_delai", 0.8))
        if tf <= t < tf + 0.25:
            img = Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), 0.6 * (1 - (t - tf) / 0.25))
    return img

def whooshs(spec, total, chemin):
    # petit souffle à chaque changement de scène, pour lier les scènes à l'oreille
    sr = 48000; n = int(total * sr); out = np.zeros(n, np.float32)
    rng = np.random.default_rng(3)
    for sc in spec["scenes"][1:]:
        L = int(0.5 * sr); bruit = rng.standard_normal(L).astype(np.float32)
        x = np.linspace(0, 1, L)
        env = np.sin(np.pi * x) ** 2
        # filtre passe-bas qui s'ouvre puis se referme
        alpha = 0.02 + 0.25 * np.sin(np.pi * x)
        y = np.zeros(L, np.float32); acc = 0.0
        for j in range(L):
            acc += alpha[j] * (bruit[j] - acc); y[j] = acc
        y = y * env; y = y / (np.max(np.abs(y)) + 1e-9) * 0.35
        d0 = int((sc["_debut"] - 0.3) * sr)
        if 0 <= d0 < n:
            out[d0:d0 + L] += y[: n - d0]
    sf.write(chemin, np.stack([out, out], 1), sr)

# ---------------------------------------------------------------- assemblage
def main(chemin, dossier):
    spec = json.load(open(chemin, encoding="utf-8"))
    os.makedirs(dossier, exist_ok=True)
    total = fabriquer_voix(spec, dossier)
    subprocess.run([sys.executable, os.path.join(ICI, "beat.py"), str(total), os.path.join(dossier, "beat.wav")], check=True)
    base = fond()
    tmp = os.path.join(dossier, "video_tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f in range(int(total * FPS)):
        p.stdin.write(frame(spec, base, f / FPS).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    v, b = os.path.join(dossier, "voix.wav"), os.path.join(dossier, "beat.wav")
    mix = os.path.join(dossier, "mix.wav")
    # voix plus claire : moins de grave étouffé, plus de présence, niveau régulier
    clarte = spec.get("filtre_voix", CLARTE if spec.get("voix", "auto") in ("pocket", "theo", "elevenlabs") else "")
    clarte = clarte + "," if clarte else ""
    wh = os.path.join(dossier, "whoosh.wav")
    whooshs(spec, total, wh)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-i", b, "-i", wh, "-filter_complex",
                    f"[0:a]aresample=48000,{clarte}pan=stereo|c0=c0|c1=c0,volume=1.6,apad=whole_dur={total},asplit=2[v][sc];"
                    f"[1:a]volume={0.95 if spec.get('voix') == 'aucune' else 0.5},afade=t=in:d=0.3,afade=t=out:st={max(0, total - 1.3):.2f}:d=1.3[b];"
                    "[b][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[bd];"
                    "[2:a]volume=0.8[w];[bd][v][w]amix=inputs=3:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "[a]", "-c:a", "pcm_s16le", mix], check=True)
    nom = spec.get("fichier", "Short") + ".mp4"
    sortie = os.path.join(dossier, nom)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", mix, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", sortie], check=True)
    os.remove(tmp)
    # images de contrôle : milieu de chaque scène
    for i, sc in enumerate(spec["scenes"]):
        frame(spec, base, (sc["_debut"] + sc["_fin"]) / 2 + 0.6).resize((360, 640)).save(os.path.join(dossier, f"controle_{i}.png"))
    json.dump([{"scene": i, "type": sc["type"], "debut": round(sc["_debut"], 2), "fin": round(sc["_fin"], 2)}
               for i, sc in enumerate(spec["scenes"])], open(os.path.join(dossier, "minutage.json"), "w"), indent=1)
    print("OK", sortie, round(total, 1), "s")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "sortie")
