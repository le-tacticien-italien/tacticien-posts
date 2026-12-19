# -*- coding: utf-8 -*-
# Carrousel du samedi 19 decembre 2026 : l'ouverture de la 16e journee de Serie A
# 1) l'info du jour, 2) les resultats et le programme, 3) le classement, 4) les chiffres
# Scores recoupes avec le classement officiel de la Lega (19/12, 09h) :
#   Lazio 42 pts 13v 3n 0d 40:15 (16 j.) -> +6/-2 depuis 39 pts et 34:13 = Frosinone 2-6 Lazio
#   Inter 37 pts 11v 4n 1d 48:25 (16 j.) -> +5/-1 depuis 34 pts et 43:24 = Lecce 1-5 Inter
# Confirmes aussi par ANSA (cronaca, hors page live), AGI, DAZN et ESPN. Aucune source live utilisee.
from PIL import Image, ImageDraw
import make_post as mp
import os
OUT = "/tmp/claude-0/-home-claude-tacticien-posts/6d22ade7-eda3-5c63-a0fd-6cc716570392/scratchpad"
os.makedirs(OUT, exist_ok=True)
MUTED = (170, 185, 230)

# ---------- Image 1 : l'info du jour ----------
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · L'INFO DU JOUR", "ONZE BUTS")
d.text((70, 240), "pour ouvrir la 16e journée", font=mp.font("Bold", 46), fill=mp.WHITE)

for i, (dom, sc, ext) in enumerate([("FROSINONE", "2 - 6", "LAZIO"),
                                    ("LECCE", "1 - 5", "INTER")]):
    yy = 330 + i * 200
    mp.panel(d, (60, yy, 1020, yy + 170), 175)
    d.rounded_rectangle((60, yy, 72, yy + 170), radius=6, fill=mp.GOLD)
    d.text((100, yy + 36), dom, font=mp.font("Black", 44), fill=mp.WHITE)
    d.text((455, yy + 22), sc, font=mp.font("Black", 86), fill=mp.GOLD)
    d.text((760, yy + 36), ext, font=mp.font("Black", 44), fill=mp.WHITE)
    d.text((100, yy + 112), "Vendredi 18 décembre", font=mp.font("Medium", 28), fill=MUTED)

mp.panel(d, (60, 760, 1020, 1010), 170)
for i, (tag, txt) in enumerate([("4", "buts en moins de vingt minutes pour Lazio."),
                                ("2", "doublés : Rovella et Barella."),
                                ("0", "défaite pour Lazio en seize journées.")]):
    d.text((100, 790 + i * 78), tag, font=mp.font("Black", 40), fill=mp.GOLD)
    d.text((190, 793 + i * 78), txt, font=mp.font("Bold", 29), fill=mp.WHITE)
d.text((70, 1040), "Lazio garde cinq points d'avance sur Inter.",
       font=mp.font("SemiBold", 33), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save(f"{OUT}/j16_info.png", quality=95)

# ---------- Image 2 : les resultats et le programme ----------
# (domicile, score ou horaire, exterieur, joue ?)
res = [("Frosinone", "2 - 6", "Lazio", True, "VEN"), ("Lecce", "1 - 5", "Inter", True, "VEN"),
       ("Sassuolo", "15:00", "Parma", False, "SAM"), ("Milan", "18:00", "Como", False, "SAM"),
       ("Roma", "20:45", "Juventus", False, "SAM"), ("Fiorentina", "12:30", "Bologna", False, "DIM"),
       ("Torino", "15:00", "Cagliari", False, "DIM"), ("Venezia", "15:00", "Monza", False, "DIM"),
       ("Genoa", "18:00", "Udinese", False, "DIM"), ("Atalanta", "20:45", "Napoli", False, "DIM")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "16e JOURNÉE · 18 AU 20 DÉCEMBRE", "LA JOURNÉE")
y = 258
for dom, sc, ext, joue, jour in res:
    mp.panel(d, (60, y, 1020, y + 72), 175 if joue else 135)
    if joue: d.rounded_rectangle((60, y, 72, y + 72), radius=6, fill=mp.GOLD)
    d.text((100, y + 21), dom, font=mp.font("Bold", 32), fill=mp.WHITE if joue else MUTED)
    d.text((440, y + 19), sc, font=mp.font("Black", 34) if joue else mp.font("Bold", 30),
           fill=mp.GOLD if joue else MUTED)
    d.text((620, y + 21), ext, font=mp.font("Bold", 32), fill=mp.WHITE if joue else MUTED)
    d.text((910, y + 26), jour, font=mp.font("SemiBold", 24), fill=mp.GOLD if joue else MUTED)
    y += 76
d.text((70, y + 14), "Deux matchs joués, huit à venir ce week-end.",
       font=mp.font("SemiBold", 31), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save(f"{OUT}/j16_resultats.png", quality=95)

# ---------- Image 3 : le classement ----------
# (rang, equipe, matchs joues, points) - classement officiel de la Lega, 19 decembre
clt = [(1, "Lazio", 16, 42), (2, "Inter", 16, 37), (3, "Milan", 15, 34), (4, "Roma", 15, 33),
       (5, "Como", 15, 32), (6, "Frosinone", 16, 27), (7, "Juventus", 15, 24), (8, "Bologna", 15, 22),
       (9, "Atalanta", 15, 22), (10, "Napoli", 15, 20)]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · AU 19 DÉCEMBRE", "CLASSEMENT")
d.text((775, 252), "J", font=mp.font("SemiBold", 26), fill=MUTED)
d.text((880, 252), "PTS", font=mp.font("SemiBold", 26), fill=MUTED)
y = 290
for rang, eq, j, pts in clt:
    tete = rang == 1
    mp.panel(d, (60, y, 1020, y + 70), 175 if tete else 140)
    if tete: d.rounded_rectangle((60, y, 72, y + 70), radius=6, fill=mp.GOLD)
    d.text((100, y + 20), str(rang), font=mp.font("Black", 32), fill=mp.GOLD if tete else MUTED)
    d.text((180, y + 19), eq, font=mp.font("Bold", 34), fill=mp.WHITE)
    d.text((775, y + 21), str(j), font=mp.font("SemiBold", 30), fill=MUTED)
    d.text((880, y + 18), str(pts), font=mp.font("Black", 34), fill=mp.GOLD if tete else mp.WHITE)
    y += 78
d.text((70, y + 14), "Milan, Roma et Como jouent encore ce week-end.",
       font=mp.font("SemiBold", 30), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save(f"{OUT}/j16_classement.png", quality=95)

# ---------- Image 4 : les chiffres ----------
chiffres = [("11", "buts dans les deux matchs\nd'ouverture de la journée."),
            ("0", "défaite pour Lazio,\nseule invaincue du championnat."),
            ("5", "points d'avance pour Lazio\nsur Inter, son dauphin."),
            ("48", "buts marqués par Inter,\nmeilleure attaque de Serie A.")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · CE QU'IL FAUT RETENIR", "LES CHIFFRES")
y = 280
for chif, txt in chiffres:
    mp.panel(d, (60, y, 1020, y + 170), 160)
    d.rounded_rectangle((60, y, 72, y + 170), radius=6, fill=mp.GOLD)
    d.text((100, y + 42), chif, font=mp.font("Black", 76), fill=mp.GOLD)
    d.text((330, y + 48), txt, font=mp.font("Bold", 32), fill=mp.WHITE, spacing=12)
    y += 190
d.text((70, y + 12), "Roma-Juventus ce soir, Atalanta-Napoli dimanche.",
       font=mp.font("SemiBold", 29), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save(f"{OUT}/j16_chiffres.png", quality=95)
print("ok, dernier y =", y)
