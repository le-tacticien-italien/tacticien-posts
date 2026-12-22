# -*- coding: utf-8 -*-
# Carrousel du mercredi 23 decembre 2026 : la Serie A a la treve de Noel
# 1) l'info du jour, 2) les buteurs, 3) le classement, 4) les chiffres
# Classement : classement officiel de la Lega (legaseriea.it/serie-a/classifica), recoupe
# avec TuttoAtalanta (bilan de la 16e journee). Les deux concordent ligne par ligne.
# Buteurs : DAZN, Sky Sport et PianetAtalanta, mis a jour au 20 decembre, les trois concordent.
# Reprise le 2 janvier : spazioj (calendrier de la 17e journee) + juventus.com (Bologna-Juventus
# dimanche 3 janvier 20h45). Aucune page live ou diretta utilisee.
from PIL import Image, ImageDraw
import make_post as mp
MUTED = (170, 185, 230)

# ---------- Image 1 : l'info du jour ----------
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · L'INFO DU JOUR", "LA TRÊVE")
d.text((70, 240), "douze jours sans Serie A", font=mp.font("Bold", 46), fill=mp.WHITE)
mp.panel(d, (60, 330, 1020, 560), 175)
d.text((100, 369), "LAZIO", font=mp.font("Black", 54), fill=mp.WHITE)
d.text((520, 345), "42", font=mp.font("Black", 110), fill=mp.GOLD)
d.text((700, 369), "POINTS", font=mp.font("Black", 54), fill=mp.WHITE)
d.text((100, 470), "Seule équipe invaincue · 13 victoires, 3 nuls", font=mp.font("Medium", 28), fill=MUTED)
mp.panel(d, (60, 600, 1020, 1060), 170)
for i, (tag, txt) in enumerate([("16", "journées jouées avant la coupure."),
                                ("5", "points d'avance sur Inter, 2e."),
                                ("2", "janvier, la Serie A reprend.")]):
    d.text((100, 628 + i * 85), tag, font=mp.font("Black", 40), fill=mp.GOLD)
    d.text((215, 631 + i * 85), txt, font=mp.font("Bold", 29), fill=mp.WHITE)
d.line((100, 895, 980, 895), fill=(255, 255, 255, 70), width=2)
d.text((100, 920), "Rien n'est joué derrière la Lazio : quatre\npoints entre la 2e et la 5e place.",
       font=mp.font("SemiBold", 32), fill=mp.WHITE, spacing=12)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-23_info.png", quality=95)

# ---------- Image 2 : les buteurs ----------
# (rang, joueur, club, buts)
buteurs = [(1, "Malen", "Roma", 14), (2, "Varela", "Monza", 13), (3, "Krstovic", "Atalanta", 11),
           (4, "Thuram", "Inter", 10), (5, "Esposito", "Inter", 9), (5, "Raimondo", "Frosinone", 9)]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · APRÈS 16 JOURNÉES", "LES BUTEURS")
d.text((880, 252), "BUTS", font=mp.font("SemiBold", 26), fill=MUTED)
y = 290
for rang, joueur, club, buts in buteurs:
    tete = rang == 1
    mp.panel(d, (60, y, 1020, y + 100), 175 if tete else 140)
    if tete: d.rounded_rectangle((60, y, 72, y + 100), radius=6, fill=mp.GOLD)
    d.text((100, y + 33), str(rang), font=mp.font("Black", 32), fill=mp.GOLD if tete else MUTED)
    d.text((180, y + 20), joueur, font=mp.font("Bold", 38), fill=mp.WHITE)
    d.text((182, y + 64), club, font=mp.font("Medium", 26), fill=MUTED)
    d.text((880, y + 30), str(buts), font=mp.font("Black", 38), fill=mp.GOLD if tete else mp.WHITE)
    y += 108
d.text((70, y + 10), "Cinq joueurs les suivent à sept buts.",
       font=mp.font("SemiBold", 31), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-23_buteurs.png", quality=95)

# ---------- Image 3 : le classement ----------
# (rang, equipe, matchs joues, points)
clt = [(1, "Lazio", 16, 42), (2, "Inter", 16, 37), (3, "Milan", 16, 35), (4, "Roma", 16, 33),
       (5, "Como", 16, 33), (6, "Juventus", 16, 27), (7, "Frosinone", 16, 27), (8, "Bologna", 16, 25),
       (9, "Atalanta", 16, 23), (10, "Napoli", 16, 21)]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · À LA TRÊVE DE NOËL", "CLASSEMENT")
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
d.text((70, y + 14), "Napoli, 10e, compte vingt et un points de retard.",
       font=mp.font("SemiBold", 30), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-23_classement.png", quality=95)

# ---------- Image 4 : les chiffres ----------
# (le chiffre, ce qu'il dit)
chiffres = [("48", "buts pour Inter,\nmeilleure attaque du championnat."),
            ("14", "buts encaissés par Como,\nmeilleure défense."),
            ("0", "défaite pour Lazio\nen seize journées."),
            ("11", "buts seulement pour Cagliari\net Venezia, attaques les plus pauvres.")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · CE QU'IL FAUT RETENIR", "LES CHIFFRES")
y = 280
for chif, txt in chiffres:
    mp.panel(d, (60, y, 1020, y + 170), 160)
    d.rounded_rectangle((60, y, 72, y + 170), radius=6, fill=mp.GOLD)
    d.text((100, y + 42), chif, font=mp.font("Black", 76), fill=mp.GOLD)
    d.text((290, y + 48), txt, font=mp.font("Bold", 30), fill=mp.WHITE, spacing=12)
    y += 190
d.text((70, y + 12), "Reprise le samedi 2 janvier avec la 17e journée.",
       font=mp.font("SemiBold", 29), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-23_chiffres.png", quality=95)
print("ok, dernier y =", y)
