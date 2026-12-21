# -*- coding: utf-8 -*-
# Carrousel du lundi 21 decembre 2026 : bilan complet de la 16e journee de Serie A
# 1) l'info du jour, 2) les resultats, 3) le classement, 4) les chiffres
#
# VERIFICATION DES SCORES (21/12/2026) :
# - Les dix resultats concordent sur trois recaps independants hors page live :
#   Tuttomercatoweb (tabellini 16a giornata), TuttoAtalanta, AntennaSud.
# - Recoupement arithmetique buts pour / buts contre entre deux releves de classement
#   pris a des heures differentes (DAZN dimanche midi, avant les matchs du dimanche ;
#   tableau d'apres-journee) : chaque score exact est confirme par l'ecart de GF/GS.
# - Roma 0-3 Juventus confirme aussi par la page officielle Lega Serie A (legaseriea.it/team/roma).
# - Le classement officiel de la Lega (legaseriea.it/it/serie-a/classifica) n'affiche aucune
#   donnee (page en JavaScript) et l'hote est hors reseau du conteneur : d'ou le recoupement
#   arithmetique ci-dessus en remplacement.
from PIL import Image, ImageDraw
import make_post as mp
MUTED = (170, 185, 230)

# ---------- Image 1 : l'info du jour ----------
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · L'INFO DU JOUR", "JUVENTUS")
d.text((70, 240), "gagne à Rome et relance sa saison", font=mp.font("Bold", 46), fill=mp.WHITE)
mp.panel(d, (60, 330, 1020, 560), 175)
d.text((100, 369), "ROMA", font=mp.font("Black", 54), fill=mp.WHITE)
d.text((430, 345), "0 - 3", font=mp.font("Black", 110), fill=mp.GOLD)
d.text((760, 369), "JUVENTUS", font=mp.font("Black", 54), fill=mp.WHITE)
d.text((100, 470), "Samedi 19 décembre · Olimpico · 16e journée", font=mp.font("Medium", 28), fill=MUTED)
mp.panel(d, (60, 600, 1020, 1060), 170)
for i, (tag, txt) in enumerate([("0", "but encaissé à l'Olimpico."),
                                ("6", "points de retard sur le top 4."),
                                ("27", "points, 6e du championnat.")]):
    d.text((100, 628 + i * 85), tag, font=mp.font("Black", 40), fill=mp.GOLD)
    d.text((215, 631 + i * 85), txt, font=mp.font("Bold", 29), fill=mp.WHITE)
d.line((100, 895, 980, 895), fill=(255, 255, 255, 70), width=2)
d.text((100, 920), "Kolo Muani, Woltemade sur penalty,\npuis Conceição.",
       font=mp.font("SemiBold", 34), fill=mp.WHITE, spacing=12)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-21_info.png", quality=95)

# ---------- Image 2 : les resultats ----------
# (domicile, score, exterieur) dans l'ordre chronologique : vendredi, samedi, dimanche
res = [("Frosinone", "2 - 6", "Lazio"), ("Lecce", "1 - 5", "Inter"),
       ("Sassuolo", "4 - 1", "Parma"), ("Milan", "1 - 1", "Como"),
       ("Roma", "0 - 3", "Juventus"), ("Fiorentina", "1 - 3", "Bologna"),
       ("Torino", "1 - 0", "Cagliari"), ("Venezia", "1 - 2", "Monza"),
       ("Genoa", "0 - 2", "Udinese"), ("Atalanta", "2 - 2", "Napoli")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "16e JOURNÉE · 18 AU 20 DÉCEMBRE", "RÉSULTATS")
y = 258
for dom, sc, ext in res:
    phare = dom == "Roma"                                    # le match de la journee
    mp.panel(d, (60, y, 1020, y + 72), 175 if phare else 140)
    if phare: d.rounded_rectangle((60, y, 72, y + 72), radius=6, fill=mp.GOLD)
    d.text((100, y + 21), dom, font=mp.font("Bold", 32), fill=mp.WHITE)
    d.text((455, y + 19), sc, font=mp.font("Black", 34), fill=mp.GOLD if phare else mp.WHITE)
    d.text((640, y + 21), ext, font=mp.font("Bold", 32), fill=mp.WHITE)
    y += 76
d.text((70, y + 14), "Dix matchs, six victoires à l'extérieur.",
       font=mp.font("SemiBold", 31), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-21_resultats.png", quality=95)

# ---------- Image 3 : le classement ----------
# (rang, equipe, matchs joues, points)
clt = [(1, "Lazio", 16, 42), (2, "Inter", 16, 37), (3, "Milan", 16, 35), (4, "Roma", 16, 33),
       (5, "Como", 16, 33), (6, "Juventus", 16, 27), (7, "Frosinone", 16, 27), (8, "Bologna", 16, 25),
       (9, "Atalanta", 16, 23), (10, "Napoli", 16, 21)]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · APRÈS 16 JOURNÉES", "CLASSEMENT")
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
d.text((70, y + 14), "Lazio termine 2026 en tête, et toujours invaincue.",
       font=mp.font("SemiBold", 30), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-21_classement.png", quality=95)

# ---------- Image 4 : les chiffres ----------
# (le chiffre, ce qu'il dit)
chiffres = [("38", "buts en dix matchs,\npresque quatre par rencontre."),
            ("0", "défaite pour Lazio\naprès seize journées."),
            ("6", "victoires à l'extérieur,\ndeux à domicile, deux nuls."),
            ("14", "buts encaissés par Como,\nmeilleure défense du championnat.")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · CE QU'IL FAUT RETENIR", "LES CHIFFRES")
y = 280
for chif, txt in chiffres:
    mp.panel(d, (60, y, 1020, y + 170), 160)
    d.rounded_rectangle((60, y, 72, y + 170), radius=6, fill=mp.GOLD)
    d.text((100, y + 42), chif, font=mp.font("Black", 76), fill=mp.GOLD)
    d.text((290, y + 48), txt, font=mp.font("Bold", 32), fill=mp.WHITE, spacing=12)
    y += 190
d.text((70, y + 12), "Reprise le 2 janvier avec Fiorentina-Lazio.",
       font=mp.font("SemiBold", 29), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-21_chiffres.png", quality=95)
print("ok, dernier y =", y)
