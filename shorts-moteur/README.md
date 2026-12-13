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

## Voix

- `"voix": "aucune"` (choix de Theo) : pas de voix, seulement le texte et la musique. Chaque phrase reste à l'écran
  le temps de la lire (`"lecture"` : secondes par mot, 0,30 par défaut), les sous-titres sont plus gros et la musique plus forte.
  Dans ce mode, écrire `"texte"` comme on le lit à l'écran, avec des chiffres (« 3-2 à la 93e »), pas en lettres.
- `"voix": "pocket"` (recommandé) : Pocket TTS de Kyutai (licence CC-BY 4.0, français natif, rapide sur processeur).
  `"voix_pocket"` : un fichier audio de Theo pour cloner sa voix (il faut avoir accepté les conditions de
  huggingface.co/kyutai/pocket-tts et une clé Hugging Face), ou une voix du catalogue comme `"estelle"`.
  Le texte lu est `"dit_ia"` s'il existe, sinon `"texte"` (les nombres sont mis en lettres automatiquement).
  Mettre « Voix : Kyutai Pocket TTS » dans la description de la vidéo.
- `"voix": "theo"` : Chatterbox (`voix_clone.py`, licence MIT). Garde un accent anglais : seulement en secours.
- `"voix": "elevenlabs"` : ElevenLabs (payant), clé dans un fichier privé, jamais dans ce dépôt.
- `"voix": "auto"` (par défaut) : Kokoro, voix automatique.
- Installation : `bash installer_voix.sh`. Il faut que huggingface.co et *.hf.co soient autorisés dans le réseau de Claude.
- Les enregistrements de Theo et les clés ne doivent JAMAIS être mis dans ce dépôt, qui est public.
- `"vitesse_theo"` accélère ou ralentit la voix sans changer sa hauteur. Si les phrases n'ont pas changé, la voix déjà faite est réutilisée.
