# -*- coding: utf-8 -*-
# Carrousel du jeudi 31 decembre 2026 : le bilan de l'annee civile 2026 en Serie A
# 1) l'info du jour, 2) le classement de l'annee, 3) la bascule printemps/automne, 4) les chiffres
#
# SOURCES ET VERIFICATIONS
# - Classement de l'annee civile 2026 (points pris du 1er janvier au 21 decembre) :
#   TuttoMercatoWeb (20 dec.) et GianlucaDiMarzio.com (21 dec.) concordent ligne par ligne,
#   club par club, points et matchs joues. Deux sources independantes.
# - Classement actuel apres 16 journees : classement officiel de la Lega
#   (legaseriea.it/serie-a/classifica), releve le 31 decembre. Les 20 clubs y ont 16 matchs.
# - Les moyennes printemps/automne sont calculees ici meme a partir de ces deux releves :
#   automne = points et matchs du classement officiel actuel (16 journees) ;
#   printemps = total de l'annee moins l'automne. Aucun chiffre recopie a la main.
# - Reprise : 17e journee les 2 et 3 janvier 2027, premier match Cagliari - Genoa samedi 12h30
#   (MilanNews, programme complet des dix matchs, recoupe avec PianetaMilan).
# - Aucune page live ou diretta utilisee. Aucun score de match n'apparait dans ce carrousel.
# - Pas de pastilles de club sur ce carrousel : Theo les a ecartees le 31 decembre.
from PIL import Image, ImageDraw
import make_post as mp
MUTED = (170, 185, 230)
VERT = (104, 214, 140)
ROUGE = (240, 120, 120)

# (club, points sur l'annee 2026, matchs sur l'annee, points a l'automne, matchs a l'automne)
ANNEE = [("Inter", 88, 38, 37), ("Como", 77, 38, 33), ("Roma", 73, 37, 33),
         ("Lazio", 72, 37, 42), ("Milan", 70, 38, 35), ("Juventus", 64, 37, 27),
         ("Napoli", 63, 38, 21), ("Atalanta", 60, 37, 23), ("Bologna", 55, 38, 25),
         ("Fiorentina", 45, 37, 12)]
AUTOMNE_M = 16

def moyennes(total, matchs, pts_automne):
    """Renvoie (moyenne du printemps, moyenne de l'automne, ecart), calculees et non recopiees."""
    pts_print = total - pts_automne
    m_print = matchs - AUTOMNE_M
    mp_print = pts_print / m_print
    mp_aut = pts_automne / AUTOMNE_M
    return mp_print, mp_aut, mp_aut - mp_print

def fr(x, signe=False):
    """Un nombre a deux decimales, a la francaise, avec une virgule."""
    s = ("%+.2f" if signe else "%.2f") % x
    return s.replace(".", ",")

# ---------- Image 1 : l'info du jour ----------
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · L'INFO DU JOUR", "LE BILAN 2026")
d.text((70, 240), "le classement de l'année civile", font=mp.font("Bold", 46), fill=mp.WHITE)
mp.panel(d, (60, 330, 1020, 560), 175)
d.text((100, 369), "INTER", font=mp.font("Black", 54), fill=mp.WHITE)
d.text((520, 345), "88", font=mp.font("Black", 110), fill=mp.GOLD)
d.text((700, 369), "POINTS", font=mp.font("Black", 54), fill=mp.WHITE)
d.text((100, 470), "Plus que n'importe qui en 2026 · 38 matchs joués",
       font=mp.font("Medium", 28), fill=MUTED)
mp.panel(d, (60, 600, 1020, 1060), 170)
for i, (tag, txt) in enumerate([("88", "points pris par Inter sur l'année."),
                                ("5", "points de retard sur Lazio aujourd'hui."),
                                ("2", "janvier, la Serie A reprend.")]):
    d.text((100, 628 + i * 85), tag, font=mp.font("Black", 40), fill=mp.GOLD)
    d.text((215, 631 + i * 85), txt, font=mp.font("Bold", 29), fill=mp.WHITE)
d.line((100, 895, 980, 895), fill=(255, 255, 255, 70), width=2)
d.text((100, 920), "Meilleure équipe de l'année, deuxième\ndu championnat : tout l'écart est là.",
       font=mp.font("SemiBold", 32), fill=mp.WHITE, spacing=12)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-31_info.png", quality=95)

# ---------- Image 2 : le classement de l'annee ----------
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · DU 1er JANVIER AU 21 DÉCEMBRE", "L'ANNÉE 2026")
d.text((760, 252), "MATCHS", font=mp.font("SemiBold", 26), fill=MUTED)
d.text((930, 252), "PTS", font=mp.font("SemiBold", 26), fill=MUTED)
y = 290
for rang, (eq, pts, matchs, _) in enumerate(ANNEE, start=1):
    tete = rang == 1
    mp.panel(d, (60, y, 1020, y + 70), 175 if tete else 140)
    if tete: d.rounded_rectangle((60, y, 72, y + 70), radius=6, fill=mp.GOLD)
    d.text((100, y + 20), str(rang), font=mp.font("Black", 32), fill=mp.GOLD if tete else MUTED)
    d.text((180, y + 19), eq, font=mp.font("Bold", 34), fill=mp.WHITE)
    d.text((790, y + 22), str(matchs), font=mp.font("SemiBold", 30), fill=MUTED)
    d.text((930, y + 18), str(pts), font=mp.font("Black", 34), fill=mp.GOLD if tete else mp.WHITE)
    y += 78
d.text((70, y + 14), "Tous les clubs n'ont pas joué le même nombre de matchs.",
       font=mp.font("SemiBold", 28), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-31_annee.png", quality=95)

# ---------- Image 3 : la bascule printemps / automne ----------
bascule = [c for c in ANNEE if c[0] in ("Lazio", "Milan", "Roma", "Atalanta", "Napoli", "Fiorentina")]
bascule.sort(key=lambda c: -moyennes(c[1], c[2], c[3])[2])
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · POINTS PAR MATCH EN 2026", "LA BASCULE")
d.text((500, 252), "PRINTEMPS", font=mp.font("SemiBold", 26), fill=MUTED)
d.text((720, 252), "AUTOMNE", font=mp.font("SemiBold", 26), fill=MUTED)
d.text((915, 252), "ÉCART", font=mp.font("SemiBold", 26), fill=MUTED)
y = 300
for eq, pts, matchs, pts_aut in bascule:
    av, ap, ecart = moyennes(pts, matchs, pts_aut)
    mp.panel(d, (60, y, 1020, y + 108), 150)
    d.rounded_rectangle((60, y, 72, y + 108), radius=6, fill=VERT if ecart > 0 else ROUGE)
    d.text((100, y + 22), eq, font=mp.font("Bold", 36), fill=mp.WHITE)
    d.text((102, y + 68), "%d matchs · %d pts" % (matchs, pts), font=mp.font("Medium", 24), fill=MUTED)
    d.text((500, y + 34), fr(av), font=mp.font("SemiBold", 38), fill=MUTED)
    d.text((720, y + 32), fr(ap), font=mp.font("Black", 40), fill=mp.WHITE)
    d.text((890, y + 36), fr(ecart, signe=True), font=mp.font("Black", 34),
           fill=VERT if ecart > 0 else ROUGE)
    y += 116
d.text((70, y + 10), "Lazio a changé de dimension après l'été.\nFiorentina a fait l'inverse.",
       font=mp.font("SemiBold", 31), fill=mp.WHITE, spacing=12)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-31_bascule.png", quality=95)

# ---------- Image 4 : les chiffres ----------
chiffres = [("88", "points pour Inter en 2026,\nmeilleur total du championnat."),
            ("77", "points pour Como, 2e de l'année,\ndevant Roma, Lazio et Milan."),
            ("42", "des 72 points de Lazio pris\nsur les seize dernières journées."),
            ("12", "points pour Fiorentina cet automne,\naprès 33 au printemps.")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · CE QU'IL FAUT RETENIR", "LES CHIFFRES")
y = 280
for chif, txt in chiffres:
    mp.panel(d, (60, y, 1020, y + 170), 160)
    d.rounded_rectangle((60, y, 72, y + 170), radius=6, fill=mp.GOLD)
    d.text((100, y + 42), chif, font=mp.font("Black", 76), fill=mp.GOLD)
    d.text((290, y + 48), txt, font=mp.font("Bold", 30), fill=mp.WHITE, spacing=12)
    y += 190
d.text((70, y + 12), "Reprise samedi 2 janvier, Cagliari - Genoa à 12h30.",
       font=mp.font("SemiBold", 29), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-31_chiffres.png", quality=95)

print("ok, dernier y =", y)
for eq, pts, matchs, pts_aut in ANNEE:
    av, ap, ecart = moyennes(pts, matchs, pts_aut)
    print("%-12s annee %3d en %2d | printemps %2d en %2d = %s | automne %2d en 16 = %s | ecart %s"
          % (eq, pts, matchs, pts - pts_aut, matchs - 16, fr(av), pts_aut, fr(ap), fr(ecart, True)))
