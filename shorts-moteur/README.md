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

`"voix": "theo"` dans le JSON : la voix est clonée à partir d'un enregistrement de Theo (`voix_clone.py`,
Chatterbox Multilingual de Resemble AI, licence MIT, en français). Le modèle ajoute un filigrane audio inaudible
qui signale une voix générée.
- Installation : `bash installer_voix.sh` (il faut que huggingface.co et *.hf.co soient autorisés dans le réseau de Claude).
- Référence : un extrait propre d'environ 14 secondes de la voix de Theo, dans `/home/claude/voix_theo/theo_ref.wav`
  (ou le chemin de la variable `VOIX_THEO_REF`). Cet enregistrement ne doit JAMAIS être mis dans ce dépôt, qui est public.
- `"vitesse_theo"` (1.12 par défaut) accélère un peu la voix sans changer sa hauteur ; `"reglages_voix"` :
  {"energie": 0.6, "cfg": 0.4, "temperature": 0.7}.
- Environ 7 minutes de calcul pour un Short de 40 secondes. Si les phrases n'ont pas changé, la voix déjà faite est réutilisée.
`"voix": "auto"` (par défaut) garde la voix automatique.
