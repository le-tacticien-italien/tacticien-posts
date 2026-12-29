# -*- coding: utf-8 -*-
# Carrousel du 29 decembre 2026 : Como, la meilleure defense de Serie A, 5e a la treve
# 1) l'histoire, 2) le mur (domicile / exterieur / Europe), 3) les chiffres
# Verification des chiffres :
#   - Classement officiel de la Lega (legaseriea.it/serie-a/classifica, consulte le 29/12) :
#     Como 5e, 33 pts, 16 joues, 10V 3N 3D, 26 buts marques, 14 encaisses.
#   - Meilleure defense : colonne des buts encaisses du classement Lega, Como 14, puis
#     Lazio 15, Milan 16, Roma 17, Juventus 17. Como est bien le plus bas total.
#   - Attaque : 26 buts marques, 22 de moins que l'Inter (48). Classement Lega.
#     On evite le rang d'attaque : Como est a egalite avec Monza (26 buts).
#   - Reparti domicile / exterieur (2 encaisses en 7 matchs au Sinigaglia, 12 en 9 dehors) :
#     DAZN, 26 decembre 2026.
#   - 33 points, 9 de plus qu'a la meme journee la saison passee, 3 defaites : DAZN, 25 decembre.
#   - Milan-Como 1-1 du 19 decembre (Pulisic puis Nico Paz) : Corriere dello Sport,
#     Sportivo24 et Sky concordent. Coherent avec le classement (Milan 5 nuls, Como 3).
#   - Champions League, 4e de la phase de ligue apres 6 journees, 13 pts, 20 buts marques
#     et 6 encaisses, 4V 1N 1D : Sky TG24. Meilleur club italien de la phase de ligue
#     (Inter 13e, Napoli 25e, Roma 29e).
#   - Aucune page live ou diretta utilisee. Championnat a l'arret depuis le 21 decembre.
#   - Prochain match : Como-Lecce, dimanche 3 janvier a 15h00 (programme de la 17e journee,
#     MilanNews et Gonfia la Rete concordent, dix matchs comptes).
from PIL import Image, ImageDraw
import make_post as mp
MUTED = (170, 185, 230)

# ---------- Image 1 : l'histoire ----------
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · L'INFO DU JOUR", "COMO")
d.text((70, 240), "la meilleure défense du championnat", font=mp.font("Bold", 42), fill=mp.WHITE)

mp.panel(d, (60, 330, 1020, 560), 175)
d.text((100, 362), "14", font=mp.font("Black", 86), fill=mp.GOLD)
d.text((245, 381), "buts encaissés en seize journées.", font=mp.font("Bold", 34), fill=mp.WHITE)
d.text((245, 430), "Personne ne fait mieux.", font=mp.font("Bold", 34), fill=mp.WHITE)
d.text((100, 492), "5e à la trêve, 33 points · 10 victoires, 3 nuls, 3 défaites",
       font=mp.font("Medium", 28), fill=MUTED)

mp.panel(d, (60, 600, 1020, 1060), 170)
for i, (tag, txt) in enumerate([("33", "points, à égalité avec Roma,\nneuf de plus que l'an dernier."),
                                ("1-1", "à San Siro contre Milan,\négalisation de Nico Paz."),
                                ("4e", "de la phase de ligue de\nChampions League.")]):
    d.text((100, 622 + i * 148), tag, font=mp.font("Black", 44), fill=mp.GOLD)
    d.text((275, 626 + i * 148), txt, font=mp.font("Bold", 29), fill=mp.WHITE, spacing=10)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-29_info.png", quality=95)

# ---------- Image 2 : le mur ----------
blocs = [("2", "buts encaissés en sept matchs\nau Sinigaglia. Sept matchs."),
         ("12", "en neuf déplacements :\nc'est dehors que ça se complique."),
         ("6", "buts encaissés en six matchs\nde Champions League."),
         ("20", "buts pris en vingt-deux matchs,\ntoutes compétitions confondues.")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "COMO · OÙ SE CONSTRUIT LE MUR", "LA DÉFENSE")
y = 280
for tag, txt in blocs:
    mp.panel(d, (60, y, 1020, y + 170), 160)
    d.rounded_rectangle((60, y, 72, y + 170), radius=6, fill=mp.GOLD)
    d.text((100, y + 42), tag, font=mp.font("Black", 76), fill=mp.GOLD)
    d.text((290, y + 48), txt, font=mp.font("Bold", 28), fill=mp.WHITE, spacing=12)
    y += 190
d.text((70, y + 12), "Butez dans le but, Ramon et Chalobah devant lui.",
       font=mp.font("SemiBold", 29), fill=mp.WHITE)
print("page 2, dernier y =", y + 50)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-29_defense.png", quality=95)

# ---------- Image 3 : les chiffres ----------
chiffres = [("26", "buts marqués seulement :\n22 de moins que l'Inter."),
            ("13", "points en Champions League :\nle meilleur total italien."),
            ("3", "défaites en seize journées,\nautant que Roma."),
            ("+12", "de différence de buts, bâtie\nsans jamais forcer devant.")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "COMO · CE QU'IL FAUT RETENIR", "LES CHIFFRES")
y = 280
for chif, txt in chiffres:
    mp.panel(d, (60, y, 1020, y + 170), 160)
    d.rounded_rectangle((60, y, 72, y + 170), radius=6, fill=mp.GOLD)
    d.text((100, y + 42), chif, font=mp.font("Black", 76 if len(chif) <= 2 else 62), fill=mp.GOLD)
    d.text((290, y + 48), txt, font=mp.font("Bold", 28), fill=mp.WHITE, spacing=12)
    y += 190
d.text((70, y + 12), "Dimanche 3 janvier, Como reçoit Lecce pour la reprise.",
       font=mp.font("SemiBold", 29), fill=mp.WHITE)
print("page 3, dernier y =", y + 50)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-29_chiffres.png", quality=95)
print("OK")
