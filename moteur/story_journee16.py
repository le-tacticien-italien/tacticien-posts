# Story du programme de la 16e journee de Serie A (18 au 20 decembre 2026)
from PIL import Image, ImageDraw
import make_post as mp
MUTED = (170, 185, 230)

im = Image.open(mp.BG).convert("RGB").resize((1080, 1920), Image.LANCZOS).convert("RGBA")
ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)

d.text((70, 230), "SERIE A · LE PROGRAMME", font=mp.font("SemiBold", 40), fill=mp.GOLD)
d.text((66, 280), "16E JOURNÉE", font=mp.font("Black", 104), fill=mp.WHITE)
for i, c in enumerate((mp.GREEN, mp.WHITE, mp.RED)):
    d.rectangle((70 + i * 110, 412, 180 + i * 110, 422), fill=c)

# programme recoupe sur Gonfia la Rete et MilanNews : dix matchs, dont deux le vendredi
days = [("VENDREDI 18 DÉCEMBRE", [("18:30", "Frosinone", "Lazio", False),
                                  ("20:45", "Lecce", "Inter", False)]),
        ("SAMEDI 19 DÉCEMBRE", [("15:00", "Sassuolo", "Parma", False),
                                ("18:00", "Milan", "Como", True),
                                ("20:45", "Roma", "Juventus", True)]),
        ("DIMANCHE 20 DÉCEMBRE", [("12:30", "Fiorentina", "Bologna", False),
                                  ("15:00", "Torino", "Cagliari", False),
                                  ("15:00", "Venezia", "Monza", False),
                                  ("18:00", "Genoa", "Udinese", False),
                                  ("20:45", "Atalanta", "Napoli", False)])]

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

d.text((70, y + 10), "Lazio, toujours invaincue, ouvre la journée à Frosinone.", font=mp.font("Medium", 30), fill=MUTED)
Image.alpha_composite(im, ov).convert("RGB").save("/tmp/claude-0/-home-claude-tacticien-posts/6f13a4e2-1e28-56da-b7c6-ef23564f1572/scratchpad/journee-16.png", quality=95)
print("ok, bas du texte =", y + 10 + 36)
