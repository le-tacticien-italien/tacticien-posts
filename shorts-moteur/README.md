# Moteur de Shorts du Tacticien Italien

> **Depuis le 30 décembre 2026, les Shorts se font avec le NOUVEAU MONTAGE (dossier `remotion/`, voir plus bas).**
> L'ancien moteur (`render.py`) ne sert plus qu'à fabriquer le beat et les souffles (`beat.py`, `whooshs`, `VOLUME`).

Fabrique automatiquement un Short vertical (1080x1920) : animations aux couleurs de la chaîne et beat style "GTA type beat" en fond.
**Pas de voix et pas de sous-titres** (choix de Theo) : l'histoire doit se comprendre d'un coup d'œil avec les visuels.

## Comment ça marche

1. `bash installer.sh` (une seule fois par session).
2. On écrit un fichier JSON qui décrit le Short : les scènes, et pour chaque scène ses « temps » (liste `phrases`).
3. `python3 render.py mon_short.json dossier_sortie` fabrique le beat, les animations, puis le MP4 final,
   avec une image de contrôle par scène (`controle_0.png`, etc.) et `minutage.json` (début et fin de chaque scène).

## Les temps (`phrases`)

Chaque scène a une liste `phrases` : ce sont ses temps forts, rien n'est écrit à l'écran.
Chaque temps dure `duree` secondes (1,8 par défaut, ou `duree_temps` au niveau du Short) : c'est le moment
où l'élément lié apparaît (un but, une étape de la frise, une ligne de titre...) et le temps laissé pour le lire.
`note` (facultatif) sert juste à se rappeler ce que montre ce temps. Compter 1,5 à 2,5 s par temps selon ce qu'il y a à lire.
Viser 15 à 30 secondes au total.

## Les types de scènes

- `titre` : une à trois grosses lignes de texte (`lignes` : texte, couleur, `phrase` = temps où elle apparaît, `taille`).
- `joueur` : carte d'un joueur (`prenom`, `nom`, `infos`, et jusqu'à 3 `chiffres` {valeur, label, phrase}).
- `frise` : le parcours en dates (`titre`, `etapes` : {date, texte, couleur, phrase}, 5 maximum).
- `score` : tableau de score avec les buts qui tombent un par un, une frise chronologique et la liste des buteurs.
  `score_fixe` affiche un score sans rejouer le match (pratique pour l'accroche).
- `stat` : un gros chiffre (`grand`), une ligne dessous (`sous`) et une ligne de contexte (`petit`).
- `barres` : un classement de 6 lignes maximum (`titre`, `items` avec label et valeur, `unite`).
- `cta` : la fin avec la question et le bouton "DIS-LE EN COMMENTAIRE".

Options valables pour toutes les scènes : `surtitre` (petite ligne grise en haut), `tampon` (étiquette qui apparaît
sur un temps, avec `fin_phrase` pour la faire disparaître), `flash_phrase` (flash blanc au moment fort).
Textes courts : ce qui est écrit doit se lire en une seconde.

## Visuels faits maison (jamais de photo ni de vrai logo)

- `"clubs"` (au niveau du Short) : `{"UDINESE": {"couleurs": ["blanc", "noir"], "lettre": "U"}}`. Chaque club déclaré
  a un écusson générique (bouclier à bandes à ses couleurs + initiale) au-dessus de son nom dans la scène `score`.
- `"ecusson": "UDINESE"` sur une scène `stat` ou `cta` : affiche cet écusson au-dessus.
- `"maillot": {"couleurs": [..], "nom": "ZANIOLO", "numero": 10}` sur une scène `joueur` : maillot dessiné vu de dos
  (le numéro seulement s'il est vérifié).
Ne jamais ajouter de photo de joueur ni de vrai logo de club.

## Montage

- Transitions automatiques entre les scènes (l'ancienne part vers le haut, la nouvelle arrive par le bas), avec un petit souffle sonore.
- Zoom lent permanent pendant chaque scène, pour que l'image ne soit jamais figée.
- Le beat démarre et s'arrête en fondu.
- Volume du son réglé à 15 % du niveau d'origine (choix de Theo, 30 décembre 2026) : `VOLUME` dans `render.py`. Ne pas le remonter, et ne pas rebaisser le MP4 ensuite.

Couleurs disponibles : or, bleu, rouge, blanc, vert, gris, violet, orange.

Voir `exemple_frosinone.json` pour un Short complet.


## Nouveau montage (par défaut, choix de Theo du 30 décembre 2026)

Réglages de Theo à respecter :
- **Durée : entre 61 et 70 secondes** (1 min 01 à 1 min 10), pour raconter une vraie histoire : environ 13 à 16 scènes de 3 à 6 s.
- **Pas de voix, pas de phrases** : gros titres de 2 à 4 mots, chiffres, scores, dates. Rien de penché.
- **Vrais écussons** (dossier `logos/`, voir `logos/LISEZMOI.txt`) ; drapeaux pour les sélections.
- **Maillot dessiné** vu de face, aux vraies couleurs, avec le vrai écusson sur la poitrine. Photo de joueur seulement si Theo l'a fournie
  (PNG détouré dans le dossier `joueurs/` du dépôt, ex. `joueurs/chiesa.png`) : ne jamais télécharger soi-même une photo de joueur.
- **Son à 15 %** (`VOLUME` dans `render.py`).

Fabriquer : `bash remotion/fabriquer.sh /chemin/short.json /chemin/sortie`
(installe les modules la première fois, fabrique le son, vérifie que chaque écusson cité existe, rend le MP4, puis écrit
`controle_XX.png` = une image à la fin de chaque scène, et `minutage.json`). Compter 3 à 4 minutes pour 1 minute de vidéo.

Exemple complet : `exemple_chiesa.json`. Chaque scène a un `type` et une `duree` (secondes). Les temps `at` sont en secondes
depuis le début de la scène. Couleurs : `blanc, gris, or, rouge, bleu, vert, noir, grenat, bleu_fonce, azzurro, violet, orange, jaune,
bleu_ciel, fond` ou un code `#rrggbb` (vraies couleurs du club).

- `accroche` (1re scène) / `titre` : `surtitre`, `lignes` [{texte, couleur, at, taille (120 à 180), pop, barre}], `flash` (s), `eclats` (pluie dorée), `top`.
- `joueur` : `prenom`, `nom`, `infos`, `maillot` {couleur, manches, motif "uni"|"rayures"|"bande", rayure, bande [couleurs], col, logo},
  `stats` [{v (nombre), l (libellé court), at}] (3 au plus), `photo` (facultatif, fichier de `joueurs/`).
- `frise` : `etapes` [{d (date), t (texte, 5 mots max), c (couleur), at}] (4 au plus).
- `score` : `surtitre`, `e1`/`e2` {nom, couleur, ecusson [couleurs de secours], lettre, logo, drapeau}, puis soit `buts`
  [{equipe 1|2, minute, label "95'", buteur, at}], soit `fixe` [score1, score2] (+ `marqueur` {minute, at, couleur} pour un moment clé) ;
  `maxMin` (90, ou 120 par défaut pour une prolongation), `finCurseur` (s), `tampon` {texte, fond, texteC, at, fin}, `flash`.
- `stat` : `surtitre`, `ecusson` {couleurs, lettre, logo}, `grand` (ou `compte` {val, suffixe} qui compte depuis 0), `sous`, `petit`.
- `cta` : `ligne1`, `ligne2` (question courte), `ecusson`.

Vérifier chaque `controle_XX.png` avec Read (texte lisible, rien qui déborde, rien qui se chevauche, rien de penché) ; si une ligne
déborde, la raccourcir. Les textes longs du type « LIGAMENT CROISÉ ROMPU » (21 caractères) tiennent ; au-delà de 24, raccourcir.

## Shorts avec la voix de Theo (choix de Theo du 31 décembre 2026)

3 Shorts par semaine, d'environ 1 minute. Claude écrit le texte, Theo le lit et envoie son enregistrement, puis Claude cale les images sur sa voix.
Pas de voix reproduite par une IA : uniquement la vraie voix de Theo.

1. Texte à lire : 150 à 170 mots (environ 1 minute), phrases courtes, une phrase par scène, chiffres écrits comme on les dit.
2. Quand Theo envoie sa voix : `python3 remotion/transcrire.py voix.mp4` donne chaque mot avec son temps dans la vidéo finale
   (installer d'abord `pip install --break-system-packages faster-whisper`). Choisir les `duree` et les `at` du JSON d'après ces temps
   (un titre, un but ou un chiffre apparaît quand Theo le dit), la dernière scène finit 1 à 2 s après sa dernière phrase.
3. Fabriquer l'image : `bash remotion/fabriquer.sh short.json sortie` (le son de cette étape est remplacé ensuite).
4. Poser le son : `python3 remotion/mixer_voix.py short.json sortie/<fichier>.mp4 voix.mp4 sortie/<fichier>_final.mp4 [--musique musique.mp3] [--sons dossier_des_sons]`
   (voix à son niveau normal ; musique de Theo à 10 % qui baisse quand il parle ; bruitages Mixkit de Theo calés sur l'image à 15 %).
   La musique et les bruitages de Theo ne sont PAS dans le dépôt (dépôt public, licence Mixkit) : Theo les joint avec sa voix.
5. Vérifier la synchro en relançant `transcrire.py` sur le MP4 final.
