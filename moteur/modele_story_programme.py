# Story du programme de la 15e journee de Serie A (11 au 14 decembre 2026)
from PIL import Image, ImageDraw                            # outils pour dessiner sur l'image
import make_post as mp                                      # fond officiel, couleurs et polices du kit
MUTED = (170, 185, 230)                                     # bleu clair pour les textes secondaires

# fond officiel mis au format story (1080 x 1920)
im = Image.open(mp.BG).convert("RGB").resize((1080, 1920), Image.LANCZOS).convert("RGBA")
ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)     # calque transparent pour dessiner par-dessus

d.text((70, 230), "SERIE A · LE PROGRAMME", font=mp.font("SemiBold", 40), fill=mp.GOLD)   # sur-titre
d.text((66, 280), "15E JOURNÉE", font=mp.font("Black", 104), fill=mp.WHITE)               # titre
for i, c in enumerate((mp.GREEN, mp.WHITE, mp.RED)):        # barre tricolore sous le titre
    d.rectangle((70 + i * 110, 412, 180 + i * 110, 422), fill=c)

# (jour, [(heure, domicile, exterieur, grosse affiche ?)]) : programme verifie sur DAZN et Virgilio
days = [("VENDREDI 11 DÉCEMBRE", [("20:45", "Udinese", "Frosinone", False)]),
        ("SAMEDI 12 DÉCEMBRE", [("15:00", "Cagliari", "Venezia", False),
                                ("18:00", "Lecce", "Sassuolo", False),
                                ("20:45", "Como", "Bologna", False)]),
        ("DIMANCHE 13 DÉCEMBRE", [("12:30", "Lazio", "Roma", True),
                                  ("15:00", "Inter", "Torino", False),
                                  ("18:00", "Parma", "Fiorentina", False),
                                  ("20:45", "Napoli", "Milan", True)]),
        ("LUNDI 14 DÉCEMBRE", [("18:30", "Atalanta", "Genoa", False),
                               ("20:45", "Juventus", "Monza", False)])]

y = 445
for day, matches in days:                                    # un bloc par jour
    d.text((70, y), day, font=mp.font("SemiBold", 32), fill=mp.GOLD)
    y += 50
    for h, home, away, big in matches:                       # une ligne par match
        mp.panel(d, (60, y, 1020, y + 74), 175 if big else 140)
        if big: d.rounded_rectangle((60, y, 72, y + 74), radius=6, fill=mp.GOLD)  # barre doree = grosse affiche
        d.text((100, y + 19), h, font=mp.font("Black", 32), fill=mp.GOLD)         # heure
        d.text((250, y + 19), f"{home} - {away}", font=mp.font("Bold", 34), fill=mp.WHITE)  # affiche
        y += 86
    y += 10

d.text((70, y + 10), "Le derby de Rome oppose le 1er au 2e.", font=mp.font("Medium", 30), fill=MUTED)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-11_story_journee15.png", quality=95)
print("ok", y)
