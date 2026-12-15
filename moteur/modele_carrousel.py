# -*- coding: utf-8 -*-
# Carrousel du mardi 15 decembre 2026 : bilan de la 15e journee de Serie A
# 1) l'info du jour, 2) les resultats, 3) le classement, 4) les chiffres
# Scores recoupes : calendrier Sky (hors page live) + classement reconstitue sur les 150 matchs,
# compare aux classements publies par Pronosoft, Sports Infos et 11contro11 (15/12, 06h00).
# Matchs du lundi soir confirmes par l'ANSA (Juventus-Monza) et Fantacalcio (Atalanta-Genoa).
from PIL import Image, ImageDraw
import make_post as mp
MUTED = (170, 185, 230)

# ---------- Image 1 : l'info du jour ----------
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · L'INFO DU JOUR", "LAZIO")
d.text((70, 240), "gagne le derby et prend le large", font=mp.font("Bold", 46), fill=mp.WHITE)
mp.panel(d, (60, 330, 1020, 560), 175)
d.text((100, 369), "LAZIO", font=mp.font("Black", 54), fill=mp.WHITE)
d.text((430, 345), "2 - 1", font=mp.font("Black", 110), fill=mp.GOLD)
d.text((790, 369), "ROMA", font=mp.font("Black", 54), fill=mp.WHITE)
d.text((100, 470), "Dimanche 13 décembre · Olimpico · 15e journée", font=mp.font("Medium", 28), fill=MUTED)
mp.panel(d, (60, 600, 1020, 1060), 170)
for i, (tag, txt) in enumerate([("0", "défaite en quinze journées."),
                                ("5", "points d'avance sur Inter et Milan."),
                                ("12", "victoires, trois nuls, zéro défaite.")]):
    d.text((100, 628 + i * 85), tag, font=mp.font("Black", 40), fill=mp.GOLD)
    d.text((215, 631 + i * 85), txt, font=mp.font("Bold", 29), fill=mp.WHITE)
d.line((100, 895, 980, 895), fill=(255, 255, 255, 70), width=2)
d.text((100, 920), "Même soir, Monza renverse Juventus\nà l'Allianz Stadium.",
       font=mp.font("SemiBold", 34), fill=mp.WHITE, spacing=12)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-16_info.png", quality=95)

# ---------- Image 2 : les resultats ----------
# (domicile, score, exterieur) dans l'ordre chronologique de la journee
res = [("Udinese", "2 - 3", "Frosinone"), ("Cagliari", "0 - 0", "Venezia"),
       ("Lecce", "0 - 1", "Sassuolo"), ("Como", "2 - 1", "Bologna"),
       ("Lazio", "2 - 1", "Roma"), ("Inter", "3 - 3", "Torino"),
       ("Parma", "1 - 0", "Fiorentina"), ("Napoli", "1 - 1", "Milan"),
       ("Atalanta", "3 - 0", "Genoa"), ("Juventus", "1 - 2", "Monza")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "15e JOURNÉE · 11 AU 14 DÉCEMBRE", "RÉSULTATS")
y = 258
for dom, sc, ext in res:
    phare = dom == "Lazio"                                   # le derby, match de la journee
    mp.panel(d, (60, y, 1020, y + 72), 175 if phare else 140)
    if phare: d.rounded_rectangle((60, y, 72, y + 72), radius=6, fill=mp.GOLD)
    d.text((100, y + 21), dom, font=mp.font("Bold", 32), fill=mp.WHITE)
    d.text((455, y + 19), sc, font=mp.font("Black", 34), fill=mp.GOLD if phare else mp.WHITE)
    d.text((640, y + 21), ext, font=mp.font("Bold", 32), fill=mp.WHITE)
    y += 76
d.text((70, y + 14), "Dix matchs, trois victoires à l'extérieur.",
       font=mp.font("SemiBold", 31), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-16_resultats.png", quality=95)

# ---------- Image 3 : le classement ----------
# (rang, equipe, matchs joues, points)
clt = [(1, "Lazio", 15, 39), (2, "Inter", 15, 34), (3, "Milan", 15, 34), (4, "Roma", 15, 33),
       (5, "Como", 15, 32), (6, "Frosinone", 15, 27), (7, "Juventus", 15, 24), (8, "Bologna", 15, 22),
       (9, "Atalanta", 15, 22), (10, "Napoli", 15, 20)]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · APRÈS 15 JOURNÉES", "CLASSEMENT")
d.text((880, 252), "PTS", font=mp.font("SemiBold", 26), fill=MUTED)
y = 290
for rang, eq, j, pts in clt:
    tete = rang == 1
    mp.panel(d, (60, y, 1020, y + 70), 175 if tete else 140)
    if tete: d.rounded_rectangle((60, y, 72, y + 70), radius=6, fill=mp.GOLD)
    d.text((100, y + 20), str(rang), font=mp.font("Black", 32), fill=mp.GOLD if tete else MUTED)
    d.text((180, y + 19), eq, font=mp.font("Bold", 34), fill=mp.WHITE)
    d.text((880, y + 18), str(pts), font=mp.font("Black", 34), fill=mp.GOLD if tete else mp.WHITE)
    y += 78
d.text((70, y + 14), "Deux points seulement entre la 2e et la 5e place.",
       font=mp.font("SemiBold", 30), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-16_classement.png", quality=95)

# ---------- Image 4 : les chiffres ----------
# (le chiffre, ce qu'il dit)
chiffres = [("0", "défaite pour Lazio,\nseule invaincue du championnat."),
            ("2", "points entre Inter, 2e,\net Como, 5e."),
            ("13", "buts encaissés par Lazio\net Como, meilleures défenses."),
            ("9", "points entre Juventus, 7e,\net la 4e place.")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · CE QU'IL FAUT RETENIR", "LES CHIFFRES")
y = 280
for chif, txt in chiffres:
    mp.panel(d, (60, y, 1020, y + 170), 160)
    d.rounded_rectangle((60, y, 72, y + 170), radius=6, fill=mp.GOLD)
    d.text((100, y + 42), chif, font=mp.font("Black", 76), fill=mp.GOLD)
    d.text((290, y + 48), txt, font=mp.font("Bold", 32), fill=mp.WHITE, spacing=12)
    y += 190
d.text((70, y + 12), "16e journée dès vendredi, Roma-Juventus samedi soir.",
       font=mp.font("SemiBold", 29), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-16_chiffres.png", quality=95)
print("ok, dernier y =", y)
