# -*- coding: utf-8 -*-
# Carrousel du 27 decembre 2026 : l'histoire du Frosinone d'Alvini, promu 7e a la treve
# 1) l'histoire, 2) le parcours d'Alvini, 3) les chiffres
# Verification des chiffres :
#   - Classement officiel de la Lega (legaseriea.it/serie-a/classifica, 26/12) :
#     Frosinone 7e, 27 pts, 16 joues, 8V 3N 5D, 37 buts marques, 32 encaisses.
#   - Les seize resultats officiels (page club de la Lega, highlights dates) additionnes
#     redonnent exactement 8V 3N 5D = 27 pts, 37 buts marques et 32 encaisses.
#   - Aucune page live ou diretta utilisee. Dernier match joue le 18 decembre.
#   - Attaques du championnat (classement Lega) : Inter 48, Roma 41, Lazio 40, Frosinone 37.
#   - Buts dans les matchs (marques + encaisses) : Inter 73, Frosinone 69, puis Atalanta 59.
#   - Promotion 2026 a 81 points, titre pris a Monza a la derniere journee : Gianluca Di Marzio.
#   - Parcours d'Alvini (debuts amateurs en 2000, Reggiana, limogeage a Cremonese, Cosenza) : Di Marzio.
from PIL import Image, ImageDraw
import make_post as mp
MUTED = (170, 185, 230)

def largeur(d, txt, f):
    return d.textbbox((0, 0), txt, font=f)[2]

# ---------- Image 1 : l'histoire ----------
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · L'HISTOIRE DU JOUR", "FROSINONE")
d.text((70, 240), "le promu qui joue sans frein", font=mp.font("Bold", 46), fill=mp.WHITE)

mp.panel(d, (60, 330, 1020, 560), 175)
d.text((100, 362), "7e", font=mp.font("Black", 86), fill=mp.GOLD)
d.text((245, 379), "à la trêve, 27 points,", font=mp.font("Bold", 38), fill=mp.WHITE)
d.text((245, 432), "autant que Juventus", font=mp.font("Bold", 38), fill=mp.WHITE)
d.text((100, 492), "Seize journées · 8 victoires, 3 nuls, 5 défaites",
       font=mp.font("Medium", 28), fill=MUTED)

mp.panel(d, (60, 600, 1020, 1060), 170)
for i, (tag, txt) in enumerate([("37", "buts marqués, la quatrième\nattaque du championnat."),
                                ("4-4", "contre Inter, et déjà 4-4\nà Bergamo en octobre."),
                                ("81", "points en Serie B l'an dernier,\npour monter au finish.")]):
    d.text((100, 622 + i * 148), tag, font=mp.font("Black", 44), fill=mp.GOLD)
    d.text((275, 626 + i * 148), txt, font=mp.font("Bold", 29), fill=mp.WHITE, spacing=10)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-27_histoire.png", quality=95)

# ---------- Image 2 : le parcours d'Alvini ----------
etapes = [("2000", "il entraîne l'équipe amateur\nde ses amis, en Toscane."),
          ("20 ans", "de montées pour atteindre la Serie B,\ngagnée en barrages avec Reggiana."),
          ("CREMONESE", "sa première Serie A finit\npar un limogeage."),
          ("COSENZA", "limogé, rappelé, puis relégué.\nFrosinone le reprend quand même.")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "L'HOMME DERRIÈRE · MASSIMILIANO ALVINI", "LE PARCOURS")
y = 280
for tag, txt in etapes:
    mp.panel(d, (60, y, 1020, y + 170), 160)
    d.rounded_rectangle((60, y, 72, y + 170), radius=6, fill=mp.GOLD)
    f = mp.font("Black", 52 if len(tag) <= 7 else 40)
    d.text((100, y + 58 if len(tag) <= 7 else y + 64), tag, font=f, fill=mp.GOLD)
    d.text((390, y + 50), txt, font=mp.font("Bold", 28), fill=mp.WHITE, spacing=12)
    y += 190
d.text((70, y + 12), "Personne ne l'attendait dans le premier tiers du classement.",
       font=mp.font("SemiBold", 29), fill=mp.WHITE)
print("page 2, dernier y =", y + 50)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-27_parcours.png", quality=95)

# ---------- Image 3 : les chiffres ----------
chiffres = [("27", "points, à égalité avec Juventus,\npour un promu."),
            ("37", "buts marqués : seuls Inter, Roma\net Lazio font mieux."),
            ("69", "buts dans ses seize matchs,\nle deuxième total du championnat."),
            ("32", "buts encaissés aussi : on ne\ns'ennuie jamais au Stirpe.")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "FROSINONE · CE QU'IL FAUT RETENIR", "LES CHIFFRES")
y = 280
for chif, txt in chiffres:
    mp.panel(d, (60, y, 1020, y + 170), 160)
    d.rounded_rectangle((60, y, 72, y + 170), radius=6, fill=mp.GOLD)
    d.text((100, y + 42), chif, font=mp.font("Black", 76), fill=mp.GOLD)
    d.text((290, y + 48), txt, font=mp.font("Bold", 30), fill=mp.WHITE, spacing=12)
    y += 190
d.text((70, y + 12), "Le 2 janvier, Frosinone va défier Roma à l'Olimpico.",
       font=mp.font("SemiBold", 29), fill=mp.WHITE)
print("page 3, dernier y =", y + 50)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-27_chiffres.png", quality=95)
