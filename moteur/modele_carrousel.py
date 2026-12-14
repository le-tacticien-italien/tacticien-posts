# Carrousel du lundi 14 decembre 2026 : l'Italie U17 championne du monde pour la premiere fois
# 1) l'info du jour, 2) les buts de la finale, 3) le parcours, 4) les recompenses
# Sources croisees : ANSA, Rai News, Sky Sport, Gazzetta dello Sport, il Post, il Fatto Quotidiano.
from PIL import Image, ImageDraw                            # outils pour dessiner sur l'image
import make_post as mp                                      # fond officiel, couleurs et polices du kit
MUTED = (170, 185, 230)                                     # bleu clair pour les textes secondaires

# ---------- Image 1 : l'info du jour ----------
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "MONDIAL U17 · L'INFO DU JOUR", "CHAMPIONS")
d.text((70, 240), "du monde, pour la première fois", font=mp.font("Bold", 48), fill=mp.WHITE)
mp.panel(d, (60, 330, 1020, 560), 175)                       # bandeau du score
d.text((100, 365), "ITALIE", font=mp.font("Black", 56), fill=mp.WHITE)
d.text((430, 345), "3 - 1", font=mp.font("Black", 110), fill=mp.GOLD)
d.text((730, 369), "ESPAGNE", font=mp.font("Black", 50), fill=mp.WHITE)
d.text((100, 470), "Dimanche 13 décembre · Qatar · Finale", font=mp.font("Medium", 30), fill=MUTED)
mp.panel(d, (60, 600, 1020, 1060), 170)                      # les chiffres cles
for i, (tag, txt) in enumerate([("1re", "fois que l'Italie gagne ce Mondial."),
                                ("2'", "Landi ouvre le score dès la 2e minute."),
                                ("5", "tours gagnés, dont le Brésil et la France.")]):
    d.text((100, 628 + i * 85), tag, font=mp.font("Black", 40), fill=mp.GOLD)
    d.text((225, 631 + i * 85), txt, font=mp.font("Bold", 30), fill=mp.WHITE)
d.line((100, 895, 980, 895), fill=(255, 255, 255, 70), width=2)
d.text((100, 920), "Championne d'Europe en titre,\nl'Italie ajoute le monde.",
       font=mp.font("SemiBold", 34), fill=mp.WHITE, spacing=12)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-14_info.png", quality=95)

# ---------- Image 2 : les buts de la finale ----------
# (minute, buteur, equipe) : minutes confirmees par l'ANSA
buts = [("2'", "Landi", "Italie"), ("6'", "Tunkara (pen.)", "Espagne"),
        ("39'", "Perillo", "Italie"), ("88'", "Casagrande", "Italie")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "ITALIE 3-1 ESPAGNE", "LA FINALE")
y = 300
for mn, who, side in buts:                                   # une ligne par but
    ita = side == "Italie"
    mp.panel(d, (60, y, 1020, y + 110), 175 if ita else 140)
    if ita: d.rounded_rectangle((60, y, 72, y + 110), radius=6, fill=mp.GOLD)  # barre doree = but italien
    d.text((100, y + 34), mn, font=mp.font("Black", 38), fill=mp.GOLD)         # minute
    d.text((260, y + 34), who, font=mp.font("Bold", 40), fill=mp.WHITE)        # buteur
    d.text((780, y + 40), side, font=mp.font("SemiBold", 30), fill=mp.GOLD if ita else MUTED)
    y += 124
d.text((70, y + 20), "Menée après six minutes sur penalty,\nl'Italie renverse tout avant la pause.",
       font=mp.font("SemiBold", 32), fill=mp.WHITE, spacing=10)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-14_finale.png", quality=95)

# ---------- Image 3 : le parcours ----------
# (tour, adversaire, score)
tours = [("16es", "Tadjikistan", "3 - 0"), ("8es", "Belgique", "2 - 0"),
         ("Quarts", "Brésil", "0 - 0"), ("Demie", "France", "3 - 0"), ("Finale", "Espagne", "3 - 1")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "MONDIAL U17 · QATAR", "LE PARCOURS")
y = 290
for tour, adv, score in tours:                               # une ligne par tour
    finale = tour == "Finale"
    mp.panel(d, (60, y, 1020, y + 96), 175 if finale else 145)
    if finale: d.rounded_rectangle((60, y, 72, y + 96), radius=6, fill=mp.GOLD)
    d.text((100, y + 30), tour, font=mp.font("SemiBold", 32), fill=mp.GOLD)    # le tour
    d.text((320, y + 28), adv, font=mp.font("Bold", 36), fill=mp.WHITE)        # l'adversaire
    d.text((800, y + 26), score, font=mp.font("Black", 38), fill=mp.GOLD)      # le score
    y += 108
d.text((70, y + 16), "Contre le Brésil, 0-0 puis 3-2 aux tirs au but.\nUn seul but encaissé en cinq tours, sur penalty.",
       font=mp.font("SemiBold", 30), fill=mp.WHITE, spacing=10)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-14_parcours.png", quality=95)

# ---------- Image 4 : les recompenses ----------
# (le nom, ce qu'il a gagne)
prix = [("Federico Croci", "meilleur joueur du tournoi.\n16 ans, le plus jeune de l'équipe."),
        ("Carlo Galliera", "meilleur gardien du tournoi.\nHéros des tirs au but contre le Brésil."),
        ("Daniele Franceschini", "le sélectionneur, déjà champion\nd'Europe avec cette génération.")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "MONDIAL U17 · LES HOMMES", "LES PRIX")
y = 300
for nom, txt in prix:                                        # un bandeau par personne
    mp.panel(d, (60, y, 1020, y + 180), 160)
    d.rounded_rectangle((60, y, 72, y + 180), radius=6, fill=mp.GOLD)
    d.text((100, y + 32), nom, font=mp.font("Black", 40), fill=mp.GOLD)        # le nom
    d.text((100, y + 92), txt, font=mp.font("Bold", 30), fill=mp.WHITE, spacing=10)  # ce qu'il a gagne
    y += 200
d.text((70, y + 16), "Le président Mattarella les attend au Quirinale.",
       font=mp.font("SemiBold", 30), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-14_prix.png", quality=95)
print("ok", y)
