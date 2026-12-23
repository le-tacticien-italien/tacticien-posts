# -*- coding: utf-8 -*-
# Carrousel Supercoppa Italiana 2026 : Lazio bat Inter 2-1 a San Siro le 22 decembre 2026
# 1) l'info du jour, 2) la finale, 3) les chiffres
# Verification : trois sources d'apres-match concordantes, aucune page live ou diretta.
#   - AGI (agence, 22/12 au soir) : Lazio 2-1 Inter, sixieme Supercoppa de la Lazio
#   - Goal.com (tabellino) : Isaksen 29', Isaksen 56', Spence 76', arbitre Guida
#   - Open.online (article publie a 23h02) : memes buteurs, memes minutes
# Classement et points d'avance : classement officiel de la Lega (legaseriea.it/serie-a/classifica).
from PIL import Image, ImageDraw
import make_post as mp
MUTED = (170, 185, 230)

def largeur(d, txt, f):
    return d.textbbox((0, 0), txt, font=f)[2]

# ---------- Image 1 : l'info du jour ----------
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SUPERCOPPA · L'INFO DU JOUR", "SUPERCOUPE")
d.text((70, 240), "Lazio renverse Inter à San Siro", font=mp.font("Bold", 46), fill=mp.WHITE)

mp.panel(d, (60, 330, 1020, 560), 175)
fc = mp.font("Black", 54); fs = mp.font("Black", 96)
d.text((100, 369), "INTER", font=fc, fill=mp.WHITE)
score = "1 - 2"
d.text((540 - largeur(d, score, fs) // 2, 338), score, font=fs, fill=mp.GOLD)
d.text((980 - largeur(d, "LAZIO", fc), 369), "LAZIO", font=fc, fill=mp.WHITE)
d.text((100, 480), "Finale à San Siro · Isaksen 29' et 56', Spence 76'",
       font=mp.font("Medium", 28), fill=MUTED)

mp.panel(d, (60, 600, 1020, 1060), 170)
for i, (tag, txt) in enumerate([("6", "Supercoupes pour Lazio, un record\nde plus dans son histoire."),
                                ("2", "buts d'Isaksen, l'homme\nde la finale."),
                                ("0", "défaite en Serie A :\nLazio reste invaincue.")]):
    d.text((100, 622 + i * 148), tag, font=mp.font("Black", 44), fill=mp.GOLD)
    d.text((215, 626 + i * 148), txt, font=mp.font("Bold", 29), fill=mp.WHITE, spacing=10)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-25_info.png", quality=95)

# ---------- Image 2 : la finale ----------
# (minute, buteur, club)
buts = [("29'", "Isaksen", "Lazio"), ("56'", "Isaksen", "Lazio"), ("76'", "Spence", "Inter")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SAN SIRO · 22 DÉCEMBRE", "LA FINALE")
d.text((70, 252), "Inter 1 - 2 Lazio", font=mp.font("Bold", 42), fill=mp.GOLD)

y = 330
for minute, joueur, club in buts:
    lazio = club == "Lazio"
    mp.panel(d, (60, y, 1020, y + 100), 175 if lazio else 140)
    if lazio: d.rounded_rectangle((60, y, 72, y + 100), radius=6, fill=mp.GOLD)
    d.text((100, y + 30), minute, font=mp.font("Black", 36), fill=mp.GOLD if lazio else MUTED)
    d.text((250, y + 20), joueur, font=mp.font("Bold", 38), fill=mp.WHITE)
    d.text((252, y + 64), club, font=mp.font("Medium", 26), fill=MUTED)
    y += 108

mp.panel(d, (60, y + 20, 1020, y + 290), 160)
d.text((100, y + 56), "Mandas a tenu la Lazio en première\npériode, Lautaro a trouvé le poteau.\nSpence a réveillé Inter trop tard.",
       font=mp.font("SemiBold", 32), fill=mp.WHITE, spacing=14)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-25_finale.png", quality=95)

# ---------- Image 3 : les chiffres ----------
chiffres = [("6", "Supercoupes pour Lazio,\nla dernière remontait à 2019."),
            ("42", "points en Serie A, cinq\nde plus qu'Inter, 2e."),
            ("16", "journées sans défaite\npour les hommes de Gattuso."),
            ("1", "trophée de la saison,\net il part à Rome.")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SUPERCOPPA · CE QU'IL FAUT RETENIR", "LES CHIFFRES")
y = 280
for chif, txt in chiffres:
    mp.panel(d, (60, y, 1020, y + 170), 160)
    d.rounded_rectangle((60, y, 72, y + 170), radius=6, fill=mp.GOLD)
    d.text((100, y + 42), chif, font=mp.font("Black", 76), fill=mp.GOLD)
    d.text((290, y + 48), txt, font=mp.font("Bold", 30), fill=mp.WHITE, spacing=12)
    y += 190
d.text((70, y + 12), "La Serie A reprend le samedi 2 janvier.",
       font=mp.font("SemiBold", 29), fill=mp.WHITE)
print("ok, dernier y =", y + 50)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-25_chiffres.png", quality=95)
