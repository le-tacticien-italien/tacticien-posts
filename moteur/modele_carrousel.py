# Carrousel du mardi 8 decembre 2026 : la 14e journee complete de Serie A
# 1) quatre equipes en trois points, 2) les 10 resultats, 3) le classement, 4) les chiffres
# Tous les scores ont ete verifies deux fois : par le calcul des points et des buts du classement
# officiel de la Lega, et par un compte rendu d'apres-match pour chacun.
from PIL import Image, ImageDraw                            # outils pour dessiner sur l'image
import make_post as mp                                      # fond officiel, couleurs et polices du kit
MUTED = (170, 185, 230)                                     # bleu clair pour les textes secondaires

# ---------- Image 1 : l'info du jour ----------
tete = [("Lazio", 36), ("Roma", 33), ("Inter", 33), ("Milan", 33)]   # (club, points) les quatre premiers
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · L'INFO DU JOUR", "3 POINTS")
d.text((70, 240), "séparent les quatre premiers", font=mp.font("Bold", 50), fill=mp.WHITE)
mp.panel(d, (60, 330, 1020, 700), 175)                       # bandeau des quatre premiers
y = 360
for i, (team, pts) in enumerate(tete, 1):                    # une ligne par club
    leader = i == 1                                          # la Lazio, seule en tete
    d.text((100, y + 8), f"{i}", font=mp.font("Black", 36), fill=mp.GOLD)        # position
    d.text((170, y + 8), team, font=mp.font("Black", 38), fill=mp.WHITE)         # club
    barre = int(380 * pts / 36)                                                  # longueur proportionnelle
    d.rounded_rectangle((420, y + 16, 420 + barre, y + 42), radius=13,
                        fill=mp.GOLD if leader else (90, 130, 230, 230))
    d.text((860, y + 6), f"{pts}", font=mp.font("Black", 40), fill=mp.WHITE)     # points
    d.text((925, y + 18), "pts", font=mp.font("SemiBold", 26), fill=MUTED)
    y += 80
d.line((100, 760, 980, 760), fill=(255, 255, 255, 70), width=2)
d.text((100, 790), "Le Milan gagne et rejoint la Roma et l'Inter.\nLa Lazio, tenue en échec par l'Atalanta,\ngarde trois points d'avance.",
       font=mp.font("SemiBold", 34), fill=mp.WHITE, spacing=12)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-08_info.png", quality=95)

# ---------- Image 2 : les 10 resultats ----------
res = [("Bologna", "1 - 0", "Roma", False), ("Monza", "2 - 0", "Como", False),   # (domicile, score, exterieur, affiche)
       ("Frosinone", "4 - 4", "Inter", True), ("Napoli", "0 - 1", "Lecce", False),
       ("Genoa", "2 - 2", "Torino", False), ("Lazio", "2 - 2", "Atalanta", False),
       ("Juventus", "4 - 0", "Udinese", False), ("Milan", "1 - 0", "Parma", False),
       ("Venezia", "2 - 1", "Sassuolo", False), ("Fiorentina", "3 - 1", "Cagliari", False)]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · 14E JOURNÉE", "LES RÉSULTATS")
y = 255
for dom, score, ext, affiche in res:                         # une ligne par match
    mp.panel(d, (60, y, 1020, y + 68), 175 if affiche else 140)
    if affiche: d.rounded_rectangle((60, y, 72, y + 68), radius=6, fill=mp.GOLD)  # barre doree = le match de la journee
    d.text((100, y + 16), dom, font=mp.font("Bold", 34), fill=mp.WHITE)           # equipe a domicile
    d.text((470, y + 13), score, font=mp.font("Black", 38), fill=mp.GOLD)         # score
    d.text((690, y + 16), ext, font=mp.font("Bold", 34), fill=mp.WHITE)           # equipe a l'exterieur
    y += 76
d.text((70, y + 12), "Journée complète, du vendredi au lundi.", font=mp.font("SemiBold", 32), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-08_resultats.png", quality=95)

# ---------- Image 3 : le classement ----------
table = [("Lazio", 36), ("Roma", 33), ("Inter", 33), ("Milan", 33), ("Como", 29),   # (club, points)
         ("Frosinone", 24), ("Juventus", 24), ("Bologna", 22), ("Napoli", 19), ("Atalanta", 19)]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · APRÈS 14 JOURNÉES", "LE TOP 10")
y = 260
for i, (team, pts) in enumerate(table, 1):                   # une ligne par club
    star = i <= 4                                            # les quatre premiers, en dore
    mp.panel(d, (60, y, 1020, y + 62), 175 if star else 140)
    if star: d.rounded_rectangle((60, y, 72, y + 62), radius=6, fill=mp.GOLD)
    d.text((90, y + 12), f"{i}", font=mp.font("Black", 34), fill=mp.GOLD)         # position
    d.text((160, y + 12), team, font=mp.font("Bold", 34), fill=mp.WHITE)          # club
    d.rounded_rectangle((470, y + 20, 470 + int(380 * pts / 36), y + 42), radius=11, fill=(90, 130, 230, 230))
    d.text((875, y + 10), f"{pts} pts", font=mp.font("Black", 34), fill=mp.WHITE) # points
    y += 70
d.text((70, y + 10), "En doré : les quatre équipes qui se tiennent\nen trois points.",
       font=mp.font("SemiBold", 32), fill=mp.WHITE, spacing=10)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-08_classement.png", quality=95)

# ---------- Image 4 : les chiffres de la journee ----------
# (le chiffre, la phrase qui va avec)
chiffres = [("3", "points séparent les quatre premiers :\nLazio, Roma, Inter, Milan."),
            ("32", "buts en 10 matchs, soit 3,2 par match."),
            ("1", "seule victoire à l'extérieur :\nle Lecce, dernier, gagne à Naples.")]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · 14E JOURNÉE", "LES CHIFFRES")
y = 330
for tag, txt in chiffres:                                    # un bandeau par chiffre
    mp.panel(d, (60, y, 1020, y + 180), 160)
    d.rounded_rectangle((60, y, 72, y + 180), radius=6, fill=mp.GOLD)
    d.text((100, y + 44), tag, font=mp.font("Black", 76), fill=mp.GOLD)           # le chiffre
    d.text((280, y + 48), txt, font=mp.font("Bold", 32), fill=mp.WHITE, spacing=12)  # l'explication
    y += 210
d.text((70, y + 10), "Six victoires à domicile, trois nuls.", font=mp.font("Medium", 28), fill=MUTED)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-08_chiffres.png", quality=95)
print("ok", y)
