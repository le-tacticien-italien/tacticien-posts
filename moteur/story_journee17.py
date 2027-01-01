# Story du programme de la 17e journee de Serie A (reprise, 2 et 3 janvier 2027)
from PIL import Image, ImageDraw
import make_post as mp
MUTED = (170, 185, 230)

im = Image.open(mp.BG).convert("RGB").resize((1080, 1920), Image.LANCZOS).convert("RGBA")
ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)

d.text((70, 230), "SERIE A · LE PROGRAMME", font=mp.font("SemiBold", 40), fill=mp.GOLD)
d.text((66, 280), "17E JOURNÉE", font=mp.font("Black", 104), fill=mp.WHITE)
for i, c in enumerate((mp.GREEN, mp.WHITE, mp.RED)):
    d.rectangle((70 + i * 110, 412, 180 + i * 110, 422), fill=c)

# programme recoupe sur MilanNews, Gonfia la Rete et Foot Mercato : dix matchs, aucun le vendredi
days = [("SAMEDI 2 JANVIER", [("12:30", "Cagliari", "Genoa", False),
                              ("15:00", "Fiorentina", "Lazio", True),
                              ("15:00", "Torino", "Venezia", False),
                              ("18:00", "Roma", "Frosinone", False),
                              ("20:45", "Monza", "Milan", False)]),
        ("DIMANCHE 3 JANVIER", [("12:30", "Inter", "Sassuolo", False),
                                ("15:00", "Como", "Lecce", False),
                                ("15:00", "Udinese", "Atalanta", False),
                                ("18:00", "Parma", "Napoli", False),
                                ("20:45", "Bologna", "Juventus", True)])]

y = 445
for day, matches in days:
    d.text((70, y), day, font=mp.font("SemiBold", 32), fill=mp.GOLD)
    y += 50
    for h, home, away, big in matches:
        mp.panel(d, (60, y, 1020, y + 74), 175 if big else 140)
        if big: d.rounded_rectangle((60, y, 72, y + 74), radius=6, fill=mp.GOLD)
        d.text((100, y + 19), h, font=mp.font("Black", 32), fill=mp.GOLD)
        d.text((250, y + 19), f"{home} - {away}", font=mp.font("Bold", 34), fill=mp.WHITE)
        y += 86
    y += 10

d.text((70, y + 10), "Lazio, seule invaincue, reprend à Florence, 17e.", font=mp.font("Medium", 30), fill=MUTED)
OUT = "/tmp/claude-0/-home-claude-tacticien-posts/3a0481d3-5b6d-5897-9d58-12a47d017d6c/scratchpad/journee-17.png"
Image.alpha_composite(im, ov).convert("RGB").save(OUT, quality=95)
print("ok, bas du texte =", y + 10 + 36, "(limite 1600)")
