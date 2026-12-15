# Module de base des visuels Instagram du Tacticien Italien : fond, polices, couleurs et blocs réutilisables
from PIL import Image, ImageDraw, ImageFont                 # outils de dessin et de texte

import os                                                   # pour retrouver le fond a cote de ce fichier
BG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fond_officiel.png")  # fond officiel fourni par Theo (sans les logos)
FONTS = "/usr/share/fonts/opentype/inter/InterDisplay-%s.otf"  # famille Inter Display, une police par graisse
WHITE = (255, 255, 255)                                     # texte principal
GOLD = (232, 196, 104)                                      # accent doré de la charte
GREEN = (0, 146, 70)                                        # vert du drapeau italien
RED = (206, 43, 55)                                         # rouge du drapeau italien

def font(weight, size):                                     # renvoie une police Inter Display à la graisse demandée
    return ImageFont.truetype(FONTS % weight, size)

def base():                                                 # prépare le fond au format post (1080 x 1350)
    im = Image.open(BG).convert("RGB")                      # ouvre le fond d'origine (788 x 1402)
    w, h = im.size                                          # dimensions d'origine
    im = im.resize((1080, int(h * 1080 / w)), Image.LANCZOS)  # mise à l'échelle sur 1080 px de large
    return im.crop((0, im.size[1] - 1350, 1080, im.size[1]))  # on garde les 1350 px du bas, là où se trouve le logo

def panel(d, box, a):                                       # bandeau sombre arrondi, semi-transparent
    d.rounded_rectangle(box, radius=24, fill=(5, 15, 50, a))  # a = opacité, de 0 (invisible) à 255 (opaque)

def header(d, kicker, title):                               # en-tête commun : sur-titre doré, titre, barre tricolore
    d.text((70, 70), kicker, font=font("SemiBold", 34), fill=GOLD)   # sur-titre, en doré
    d.text((66, 112), title, font=font("Black", 82), fill=WHITE)     # titre principal, en gros
    for i, c in enumerate((GREEN, WHITE, RED)):             # trois rectangles côte à côte = drapeau italien
        d.rectangle((70 + i * 110, 212, 180 + i * 110, 222), fill=c)
