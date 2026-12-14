# Story du jeudi 10 decembre 2026 : tous les clubs italiens engages en Europe cette semaine
# Ligue des champions deja jouee (scores verifies par le classement UEFA + comptes rendus d'apres-match),
# Ligue Europa et Conference ce soir (affiches et horaires verifies sur UEFA.com et Sky).
from PIL import Image, ImageDraw                            # outils pour dessiner sur l'image
import make_post as mp                                      # fond officiel, couleurs et polices du kit
MUTED = (170, 185, 230)                                     # bleu clair pour les textes secondaires

# fond officiel mis au format story (1080 x 1920)
im = Image.open(mp.BG).convert("RGB").resize((1080, 1920), Image.LANCZOS).convert("RGBA")
ov = Image.new("RGBA", im.size); d = ImageDraw.Draw(ov)     # calque transparent pour dessiner par-dessus

d.text((70, 230), "COUPES D'EUROPE · CETTE SEMAINE", font=mp.font("SemiBold", 36), fill=mp.GOLD)  # sur-titre
d.text((66, 278), "LES ITALIENS", font=mp.font("Black", 96), fill=mp.WHITE)                       # titre
for i, c in enumerate((mp.GREEN, mp.WHITE, mp.RED)):        # barre tricolore sous le titre
    d.rectangle((70 + i * 110, 404, 180 + i * 110, 414), fill=c)

# (titre de la competition, [(gauche, milieu, droite)], a jouer ce soir ?)
# pour les matchs joues, le milieu est le score ; pour ceux a venir, la ligne porte l'heure
blocs = [("LIGUE DES CHAMPIONS · JOUÉ",
          [("Roma", "0 - 0", "Sporting"), ("Napoli", "2 - 1", "Bruges"),
           ("Betis", "0 - 0", "Como"), ("Dortmund", "2 - 1", "Inter")], False),
         ("LIGUE EUROPA · CE SOIR",
          [("18:45", "", "Hapoel Beer Sheva - Juventus"), ("21:00", "", "Milan - Sunderland")], True),
         ("CONFERENCE LEAGUE · CE SOIR",
          [("18:45", "", "Riga - Atalanta")], True)]

y = 440
for titre, lignes, ce_soir in blocs:                         # un bloc par competition
    d.text((70, y), titre, font=mp.font("SemiBold", 30), fill=mp.GOLD)
    y += 54
    for g, m, dte in lignes:                                 # une ligne par match
        mp.panel(d, (60, y, 1020, y + 80), 175 if ce_soir else 145)
        if ce_soir:                                          # barre doree = match a venir ce soir
            d.rounded_rectangle((60, y, 72, y + 80), radius=6, fill=mp.GOLD)
            d.text((100, y + 22), g, font=mp.font("Black", 32), fill=mp.GOLD)        # heure
            d.text((260, y + 23), dte, font=mp.font("Bold", 32), fill=mp.WHITE)      # affiche
        else:
            d.text((100, y + 22), g, font=mp.font("Bold", 34), fill=mp.WHITE)        # equipe a domicile
            d.text((470, y + 19), m, font=mp.font("Black", 36), fill=mp.GOLD)        # score
            d.text((690, y + 22), dte, font=mp.font("Bold", 34), fill=mp.WHITE)      # equipe a l'exterieur
        y += 92
    y += 20

d.text((70, y + 10), "En doré : les trois matchs de ce soir.", font=mp.font("SemiBold", 32), fill=mp.WHITE)
d.text((70, y + 70), "Sept clubs italiens engagés dans les trois coupes.",
       font=mp.font("Medium", 28), fill=MUTED)
Image.alpha_composite(im, ov).convert("RGB").save("2026-12-10_story_europe.png", quality=95)
print("ok", y)
