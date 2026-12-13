# Moteur de Shorts du Tacticien Italien

Fabrique automatiquement un Short vertical (1080x1920) : animations aux couleurs de la chaîne, voix off française et beat style "GTA type beat" en fond.

## Comment ça marche

1. `bash installer.sh` installe la voix gratuite (une seule fois par session).
2. On écrit un fichier JSON qui décrit le Short : les scènes, et pour chaque scène les phrases de la voix off.
3. `python3 render.py mon_short.json dossier_sortie` fabrique la voix, le beat, les animations calées sur la voix, puis le MP4 final, avec une image de contrôle par scène (`controle_0.png`, etc.).

## Les types de scènes

- `titre` : une à trois grosses lignes de texte (`lignes` : texte, couleur, phrase où elle apparaît).
- `score` : tableau de score avec les buts qui tombent un par un, une frise chronologique et la liste des buteurs. `score_fixe` affiche un score sans rejouer le match (pratique pour l'accroche).
- `stat` : un gros chiffre (`grand`), une ligne dessous (`sous`) et une ligne de contexte (`petit`).
- `barres` : un classement de 6 lignes maximum (`titre`, `items` avec label et valeur, `unite`).
- `cta` : la fin avec la question et le bouton "DIS-LE EN COMMENTAIRE".
- `joueur` : carte d'un joueur (`prenom`, `nom`, `infos`, et jusqu'à 3 `chiffres` {valeur, label, phrase}).
- `frise` : le parcours en dates (`titre`, `etapes` : {date, texte, couleur, phrase}, 5 maximum). Idéal pour raconter une histoire.

## Montage

- Transitions automatiques entre les scènes (l'ancienne part vers le haut, la nouvelle arrive par le bas), avec un petit souffle sonore.
- Zoom lent permanent pendant chaque scène, pour que l'image ne soit jamais figée.
- Sous-titres mot à mot en bas de l'écran (le mot prononcé s'allume en or). `"sous_titres": false` pour les enlever.
- Le beat démarre et s'arrête en fondu. `minutage.json` donne le début et la fin de chaque scène.

## Voix de Theo

`"voix": "theo"` dans le JSON : la voix auto est transformée pour sonner comme Theo (`voix_theo.py`, méthode kNN-VC, licence MIT).
Il faut d'abord `bash installer_voix.sh`, et les enregistrements de Theo dans le dossier `/home/claude/voix_theo`
(ou celui indiqué par la variable `VOIX_THEO`). Ces enregistrements ne doivent jamais être mis dans ce dépôt, qui est public.
`"voix": "auto"` (par défaut) garde la voix automatique.

Options valables pour toutes les scènes : `surtitre` (petite ligne grise en haut), `tampon` (étiquette penchée qui apparaît sur une phrase, avec `fin_phrase` pour la faire disparaître), `flash_phrase` (flash blanc au moment fort).

Dans chaque phrase, `texte` est le texte écrit, et `dit` (facultatif) la version phonétique que la voix prononce, pour les noms de joueurs.

Couleurs disponibles : or, bleu, rouge, blanc, vert, gris, violet, orange.

Voir `exemple_frosinone.json` pour un Short complet.
