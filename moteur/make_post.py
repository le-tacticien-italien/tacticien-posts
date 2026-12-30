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

# ---------------------------------------------------------------------------
# Pastilles de club : repère visuel maison, aux vraies couleurs de chaque club.
# On n'utilise JAMAIS les écussons officiels, qui sont des marques déposées.
# Chaque pastille est un carré arrondi en deux bandes aux couleurs du club,
# avec ses initiales par-dessus. C'est reconnaissable d'un coup d'oeil et
# ça appartient entièrement au Tacticien Italien.
# ---------------------------------------------------------------------------

# club : (couleur 1, couleur 2, couleur du texte, initiales)
CLUBS = {
    "Atalanta":   ((26, 26, 26),    (0, 87, 184),    WHITE, "ATA"),
    "Bologna":    ((159, 27, 50),   (26, 43, 73),    WHITE, "BOL"),
    "Cagliari":   ((164, 0, 30),    (0, 43, 92),     WHITE, "CAG"),
    "Como":       ((0, 91, 172),    (255, 255, 255), WHITE, "COM"),
    "Fiorentina": ((91, 45, 142),   (91, 45, 142),   WHITE, "FIO"),
    "Frosinone":  ((31, 75, 153),   (242, 195, 0),   WHITE, "FRO"),
    "Genoa":      ((180, 21, 43),   (0, 46, 93),     WHITE, "GEN"),
    "Inter":      ((0, 104, 168),   (17, 17, 17),    WHITE, "INT"),
    "Juventus":   ((17, 17, 17),    (255, 255, 255), WHITE, "JUV"),
    "Lazio":      ((135, 206, 235), (255, 255, 255), (20, 40, 70), "LAZ"),
    "Lecce":      ((242, 195, 0),   (180, 21, 43),   (40, 30, 0),  "LEC"),
    "Milan":      ((196, 18, 46),   (17, 17, 17),    WHITE, "MIL"),
    "Monza":      ((196, 18, 46),   (255, 255, 255), WHITE, "MON"),
    "Napoli":     ((0, 154, 223),   (255, 255, 255), WHITE, "NAP"),
    "Parma":      ((242, 195, 0),   (0, 87, 184),    (40, 30, 0),  "PAR"),
    "Roma":       ((142, 31, 47),   (240, 188, 66),  WHITE, "ROM"),
    "Sassuolo":   ((0, 161, 75),    (17, 17, 17),    WHITE, "SAS"),
    "Torino":     ((122, 31, 43),   (122, 31, 43),   WHITE, "TOR"),
    "Udinese":    ((17, 17, 17),    (255, 255, 255), WHITE, "UDI"),
    "Venezia":    ((17, 17, 17),    (0, 161, 75),    WHITE, "VEN"),
}

def pastille(im, x, y, club, taille=58):                    # dessine la pastille d'un club sur l'image
    c1, c2, _, sigle = CLUBS.get(club, ((70, 90, 150), (40, 60, 110), WHITE, club[:3].upper()))
    puce = Image.new("RGBA", (taille, taille), (0, 0, 0, 0))  # calque de la taille de la pastille
    pd = ImageDraw.Draw(puce)                               # de quoi dessiner dessus
    pd.rectangle((0, 0, taille, taille), fill=c1)           # fond entier dans la couleur principale
    pd.rectangle((int(taille * 0.74), 0, taille, taille), fill=c2)  # fine bande de la seconde couleur
    masque = Image.new("L", (taille, taille), 0)            # masque pour arrondir les coins
    ImageDraw.Draw(masque).rounded_rectangle((0, 0, taille - 1, taille - 1), radius=taille // 4, fill=255)
    puce.putalpha(masque)                                   # applique les coins arrondis
    pd = ImageDraw.Draw(puce)                               # on redessine par-dessus, après l'arrondi
    clair = (c1[0] * 299 + c1[1] * 587 + c1[2] * 114) / 1000 > 140  # la couleur principale est-elle claire ?
    txt = (25, 35, 60) if clair else WHITE                  # texte sombre sur fond clair, blanc sinon
    f = font("Black", int(taille * 0.32))                   # taille des initiales proportionnelle
    bbox = pd.textbbox((0, 0), sigle, font=f)               # mesure le texte pour le centrer
    pd.text(((taille * 0.74 - bbox[2] + bbox[0]) / 2, (taille - bbox[3] - bbox[1]) / 2 - 1),
            sigle, font=f, fill=txt)                        # initiales centrées sur la partie principale
    im.paste(puce, (int(x), int(y)), puce)                  # colle la pastille sur l'image
