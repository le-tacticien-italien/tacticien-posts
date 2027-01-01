# Carrousel du 31 decembre 2026 : ce qui attend le calcio en janvier 2027
# 1) l'info du jour, 2) les rendez-vous dates, 3) les italiens avant les deux dernieres journees de C1
# Sources : site officiel de l'Inter (calendrier de janvier), Lega Serie A (classement), UEFA (dates C1).
from PIL import Image, ImageDraw                            # outils pour dessiner sur l'image
import make_post as mp                                      # fond officiel, couleurs et polices du kit
MUTED = (170, 185, 230)                                     # bleu clair pour les textes secondaires

# ---------- Image 1 : l'info du jour ----------
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "SERIE A · L'INFO DU JOUR", "JANVIER")
d.text((70, 240), "six journées en un seul mois", font=mp.font("Bold", 50), fill=mp.WHITE)
mp.panel(d, (60, 330, 1020, 560), 175)                       # bandeau de la reprise
d.text((100, 362), "REPRISE", font=mp.font("SemiBold", 32), fill=mp.GOLD)
d.text((100, 406), "SAMEDI 2 JANVIER", font=mp.font("Black", 54), fill=mp.WHITE)
d.text((100, 480), "Cagliari - Genoa ouvre la 17e journée, à 12h30", font=mp.font("Medium", 28), fill=MUTED)
mp.panel(d, (60, 600, 1020, 1060), 170)                      # les chiffres cles
for i, (tag, txt) in enumerate([("6", "journées de Serie A, du 2 au 31 janvier."),
                                ("2", "dernières journées de Ligue des champions."),
                                ("5", "points d'avance pour la Lazio sur l'Inter.")]):
    d.text((100, 628 + i * 85), tag, font=mp.font("Black", 40), fill=mp.GOLD)
    d.text((180, 631 + i * 85), txt, font=mp.font("Bold", 30), fill=mp.WHITE)
d.line((100, 895, 980, 895), fill=(255, 255, 255, 70), width=2)
d.text((100, 920), "Un mois qui peut décider\nde toute la saison.",
       font=mp.font("SemiBold", 34), fill=mp.WHITE, spacing=12)
Image.alpha_composite(im, ov).convert("RGB").save("/home/claude/2026-12-31_info.png", quality=95)

# ---------- Image 2 : les rendez-vous ----------
# (date, affiche ou evenement, precision, a mettre en avant ?)
rdv = [("SAM 2 JAN", "Reprise de la Serie A", "17e journée", False),
       ("MER 6 JAN", "Lazio - Inter", "le 1er contre le 2e", True),
       ("DIM 10 JAN", "Inter - Juventus", "le derby d'Italie", True),
       ("19-20 JAN", "Ligue des champions", "7e journée", False),
       ("MER 27 JAN", "Ligue des champions", "8e et dernière journée", False)]
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "LE CALCIO EN JANVIER", "LES DATES")
y = 280
for date, quoi, precision, phare in rdv:                     # un bandeau par rendez-vous
    mp.panel(d, (60, y, 1020, y + 136), 175 if phare else 145)
    if phare: d.rounded_rectangle((60, y, 72, y + 136), radius=6, fill=mp.GOLD)  # barre dorée = affiche
    d.text((100, y + 26), date, font=mp.font("Black", 34), fill=mp.GOLD)         # la date
    d.text((100, y + 74), quoi, font=mp.font("Bold", 40), fill=mp.WHITE)         # l'affiche
    d.text((640, y + 84), precision, font=mp.font("Medium", 28), fill=MUTED)     # la précision
    y += 150
d.text((70, y + 16), "En doré : les deux affiches du mois.", font=mp.font("SemiBold", 30), fill=mp.WHITE)
Image.alpha_composite(im, ov).convert("RGB").save("/home/claude/2026-12-31_dates.png", quality=95)

# ---------- Image 3 : les italiens en Ligue des champions ----------
clst = [("4e", "Como", 13), ("13e", "Inter", 9), ("25e", "Napoli", 7), ("29e", "Roma", 6)]  # (place, club, points)
im = mp.base().convert("RGBA"); ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)
mp.header(d, "LIGUE DES CHAMPIONS · APRÈS 6 JOURNÉES", "L'EUROPE")
y = 290
for pos, team, pts in clst:                                  # un bandeau par club italien
    top8 = pos == "4e"                                       # seul le Como est dans le top 8
    mp.panel(d, (60, y, 1020, y + 116), 175 if top8 else 145)
    if top8: d.rounded_rectangle((60, y, 72, y + 116), radius=6, fill=mp.GOLD)
    d.text((100, y + 32), pos, font=mp.font("Black", 46), fill=mp.GOLD)          # place au classement
    d.text((270, y + 34), team, font=mp.font("Black", 44), fill=mp.WHITE)        # club
    d.text((790, y + 26), f"{pts}", font=mp.font("Black", 58), fill=mp.GOLD)     # points
    d.text((880, y + 46), "pts", font=mp.font("SemiBold", 28), fill=MUTED)
    y += 130
d.text((70, y + 16), "Tout se joue les 19-20 et le 27 janvier.\nTop 8 : huitièmes directs. 9e à 24e : barrages.",
       font=mp.font("SemiBold", 32), fill=mp.WHITE, spacing=10)
Image.alpha_composite(im, ov).convert("RGB").save("/home/claude/2026-12-31_europe.png", quality=95)
print("ok")
