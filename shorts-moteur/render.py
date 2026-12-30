# Moteur de Shorts du Tacticien Italien
# Usage : python3 render.py short.json dossier_sortie
# Le fichier JSON décrit les scènes et leurs « temps » (moments où les éléments apparaissent) ;
# le moteur fabrique le beat, les animations, puis assemble le MP4 vertical. Pas de voix, pas de sous-titres :
# tout doit se comprendre avec les visuels.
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
        "violet": (170, 120, 255), "orange": (255, 140, 50), "noir": (22, 22, 26), "jaune": (250, 210, 40),
        "bleu_ciel": (120, 190, 235), "bleu_fonce": (20, 50, 130), "grenat": (130, 20, 40), "fond": BLEU_BAS}
VERT_IT, BLANC_IT, ROUGE_IT = (0, 146, 70), (255, 255, 255), (206, 43, 55)
PAUSE_SCENE, DEBUT = 0.3, 0.1
TRANS = 0.42          # durée de la transition entre deux scènes (secondes)
DECALAGE = 170       # descend tout le contenu pour le centrer dans l'écran (plus de sous-titres en bas)
HAUT_FIXE = 200       # au-dessus de cette ligne (drapeau + nom de la chaîne), rien ne bouge

def c(nom):
    return COUL.get(nom, COUL["blanc"]) if isinstance(nom, str) else tuple(nom)

VOLUME = 0.10  # volume final du son (choix de Theo : 10 % du niveau d'origine)

# ---------------------------------------------------------------- minutage
def minuter(spec):
    # chaque scène a une liste "phrases" (= ses temps forts). Chaque temps dure "duree" secondes
    # (1,8 s par défaut) : c'est le moment où l'élément lié apparaît, et le temps laissé pour le lire.
    t = DEBUT
    for sc in spec["scenes"]:
        sc["_debut"] = t
        for ph in sc["phrases"]:
            d = float(ph.get("duree", spec.get("duree_temps", 1.8)))
            ph["_debut"], ph["_duree"] = t, d
            t += d
        t += PAUSE_SCENE
        sc["_fin"] = t
    spec["scenes"][-1]["_fin"] = t + 1.0
    return t + 1.0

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


# ---------------------------------------------------------------- visuels faits maison (jamais de vrai logo ni de photo)
_vis = {}
def ecusson(couleurs, lettre, taille):
    # écusson générique : bouclier à bandes verticales aux couleurs du club, initiale au centre
    cle = ("e", tuple(map(str, couleurs)), lettre, taille)
    if cle in _vis:
        return _vis[cle]
    S = 4; w, h = int(taille * 0.84) * S, taille * S
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    pts = [(0, 0), (w, 0), (w, h * 0.55), (w / 2, h), (0, h * 0.55)]
    masque = Image.new("L", (w, h), 0); ImageDraw.Draw(masque).polygon(pts, fill=255)
    bandes = Image.new("RGBA", (w, h)); db = ImageDraw.Draw(bandes)
    cols = [c(x) for x in couleurs] or [c("blanc")]
    n = 5 if len(cols) > 1 else 1
    for i in range(n):
        db.rectangle([i * w / n, 0, (i + 1) * w / n, h], fill=cols[i % len(cols)] + (255,))
    im.paste(bandes, (0, 0), masque)
    d = ImageDraw.Draw(im)
    d.line(pts + [pts[0]], fill=(255, 255, 255, 255), width=7 * S, joint="curve")
    # bandeau sombre et initiale
    by = int(h * 0.30); bh = int(h * 0.30)
    bande = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(bande).rectangle([0, by, w, by + bh], fill=BLEU_BAS + (235,))
    im = Image.alpha_composite(im, Image.composite(bande, Image.new("RGBA", (w, h), (0, 0, 0, 0)), masque))
    f = ImageFont.truetype(ANTON, int(bh * 0.9)); d = ImageDraw.Draw(im)
    l, tt, r, b = f.getbbox(lettre)
    d.text((w / 2 - (r - l) / 2 - l, by + bh / 2 - (b - tt) / 2 - tt), lettre, font=f, fill=(255, 255, 255, 255))
    im = im.resize((w // S, h // S), Image.LANCZOS)
    _vis[cle] = im
    return im

def maillot(couleurs, nom, numero, taille):
    # maillot générique vu de dos : couleur principale, manches de la 2e couleur, nom et numéro
    cle = ("m", tuple(map(str, couleurs)), nom, str(numero), taille)
    if cle in _vis:
        return _vis[cle]
    S = 4; w = h = taille * S
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c1 = c(couleurs[0]); c2 = c(couleurs[1]) if len(couleurs) > 1 else c1
    u = w / 100
    corps = [(28 * u, 8 * u), (40 * u, 4 * u), (60 * u, 4 * u), (72 * u, 8 * u), (74 * u, 96 * u), (26 * u, 96 * u)]
    mg = [(28 * u, 8 * u), (6 * u, 22 * u), (13 * u, 40 * u), (27 * u, 33 * u)]
    md = [(72 * u, 8 * u), (94 * u, 22 * u), (87 * u, 40 * u), (73 * u, 33 * u)]
    for poly, col in ((mg, c2), (md, c2), (corps, c1)):
        d.polygon(poly, fill=col + (255,))
    for poly in (mg, md, corps):
        d.line(poly + [poly[0]], fill=(255, 255, 255, 255), width=3 * S, joint="curve")
    d.arc([40 * u, -2 * u, 60 * u, 10 * u], 0, 180, fill=c2 + (255,), width=3 * S)
    clair = sum(c1) > 450
    tc = BLEU_BAS if clair else (255, 255, 255)
    if nom:
        f = ImageFont.truetype(ANTON, int(12 * u))
        while f.getbbox(nom)[2] - f.getbbox(nom)[0] > 42 * u and f.size > 4 * u:
            f = ImageFont.truetype(ANTON, f.size - S)
        l, tt, r, b = f.getbbox(nom)
        d.text((50 * u - (r - l) / 2 - l, 20 * u - tt), nom, font=f, fill=tc + (255,))
    if numero not in (None, ""):
        f = ImageFont.truetype(ANTON, int(44 * u)); txt = str(numero)
        l, tt, r, b = f.getbbox(txt)
        d.text((50 * u - (r - l) / 2 - l, 38 * u - tt), txt, font=f, fill=tc + (255,))
    im = im.resize((taille, taille), Image.LANCZOS)
    _vis[cle] = im
    return im

def coller(base, vis, cx, cy, k=1.0):
    # colle un visuel centré en (cx, cy), avec une apparition qui grandit (k de 0 à 1)
    if k <= 0.01:
        return
    if abs(k - 1) > 0.01:
        vis = vis.resize((max(1, int(vis.width * k)), max(1, int(vis.height * k))), Image.LANCZOS)
    base.paste(vis, (int(cx - vis.width / 2), int(cy - vis.height / 2)), vis)

def club(spec_sc, nom):
    # infos d'un club dans "clubs" du Short : {"NOM": {"couleurs": [..], "lettre": "U"}}
    return spec_sc.get("_clubs", {}).get(nom)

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
    for nomc, x in ((e1, 270), (e2, 810)):
        cl = club(sc, nomc)
        if cl:
            coller(img, ecusson(cl.get("couleurs", ["blanc"]), cl.get("lettre", nomc[:1]), 170), x, ys - 310, k)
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

def ecusson_scene(img, sc, t, y):
    # "ecusson": "NOM DU CLUB" (déclaré dans "clubs") -> écusson maison au-dessus du contenu
    cl = club(sc, sc.get("ecusson", ""))
    if cl:
        coller(img, ecusson(cl.get("couleurs", ["blanc"]), cl.get("lettre", sc["ecusson"][:1]), 170), W // 2, y,
               eb((t - sc["_debut"]) / 0.35))

def scene_stat(img, sc, t):
    ecusson_scene(img, sc, t, 450)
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
    ecusson_scene(img, sc, t, 450)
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
    # "maillot": {"couleurs": [..], "nom": "ZANIOLO", "numero": 10} -> maillot dessiné au-dessus, le reste descend
    mo = sc.get("maillot"); Y = 190 if mo else 0
    if mo:
        coller(img, maillot(mo.get("couleurs", ["bleu", "blanc"]), mo.get("nom", ""), mo.get("numero"), 340), W // 2, 440, eb(u / 0.35))
    zoom(img, sc.get("prenom", ""), W // 2, 520 + Y, police_qui_rentre(sc.get("prenom", ""), anton, 90, 940), c("blanc"), eb(u / 0.3))
    zoom(img, sc.get("nom", ""), W // 2, 690 + Y, police_qui_rentre(sc.get("nom", ""), anton, 210, 960),
         c(sc.get("couleur", "or")), eb((u - 0.12) / 0.32))
    d = ImageDraw.Draw(img, "RGBA")
    a = eo((u - 0.4) / 0.4); lw = int(300 * a)
    for i, col in enumerate((VERT_IT, BLANC_IT, ROUGE_IT)):
        d.rectangle([W // 2 - lw + i * 2 * lw // 3, 830 + Y, W // 2 - lw + (i + 1) * 2 * lw // 3, 840 + Y], fill=col + (255,))
    zoom(img, sc.get("infos", ""), W // 2, 900 + Y, police_qui_rentre(sc.get("infos", ""), mont, 46, 940), c("gris"), 1, eo((u - 0.5) / 0.3))
    ch = sc.get("chiffres", [])[:3]
    for i, it in enumerate(ch):
        t0 = t_phrase(sc, it.get("phrase", 0), it.get("delai", 0.6 + 0.3 * i))
        k = eb((t - t0) / 0.32)
        if k <= 0.01:
            continue
        cx = W // 2 + (i - (len(ch) - 1) / 2) * 330
        zoom(img, str(it["valeur"]), cx, 1090 + Y, police_qui_rentre(str(it["valeur"]), anton, 130, 300), c(it.get("couleur", "bleu")), k)
        zoom(img, it.get("label", ""), cx, 1200 + Y, police_qui_rentre(it.get("label", ""), mont, 34, 300), c("blanc"), 1, min(1, k))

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
        f = police_qui_rentre(e["texte"], lambda s_: mont(s_, "Bold"), 50, 780)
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
                  eb((t - t_phrase(sc, tp.get("phrase", 0), tp.get("delai", 0.4))) / 0.3))
    return img

def camera(img, base, echelle, dy):
    # zoom lent + glissement vertical de la zone de contenu, le haut (drapeau, nom de la chaîne) reste fixe
    out = base.copy()
    zone = img.crop((0, HAUT_FIXE, W, H))
    if abs(echelle - 1) > 0.002:
        zw, zh = int(W * echelle), int((H - HAUT_FIXE) * echelle)
        zone = zone.resize((zw, zh), Image.BILINEAR)
        zone = zone.crop(((zw - W) // 2, (zh - (H - HAUT_FIXE)) // 2, (zw - W) // 2 + W, (zh - (H - HAUT_FIXE)) // 2 + H - HAUT_FIXE))
    dy = dy + DECALAGE
    out.paste(zone.crop((0, max(0, -int(dy)), W, H - HAUT_FIXE - max(0, int(dy)))), (0, HAUT_FIXE + max(0, int(dy))))
    return out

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
        zoom(img, st, W // 2, 320, mont(38, "Bold"), c("gris"), 1, a)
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
    total = minuter(spec)
    for sc in spec["scenes"]:
        sc["_clubs"] = spec.get("clubs", {})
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
    b = os.path.join(dossier, "beat.wav")
    mix = os.path.join(dossier, "mix.wav")
    wh = os.path.join(dossier, "whoosh.wav")
    whooshs(spec, total, wh)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", b, "-i", wh, "-filter_complex",
                    f"[0:a]volume=0.9,afade=t=in:d=0.3,afade=t=out:st={max(0, total - 1.3):.2f}:d=1.3[b];"
                    f"[1:a]volume=0.8[w];[b][w]amix=inputs=2:normalize=0,alimiter=limit=0.95,volume={VOLUME}[a]",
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
