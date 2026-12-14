# Moteur des visuels du Tacticien Italien

Tout ce qu'il faut pour fabriquer les images, sans dépendre d'une session précédente.

## Mise en route

```bash
git clone --depth 1 https://github.com/le-tacticien-italien/tacticien-posts /home/claude/tacticien-posts
cd /home/claude/tacticien-posts/moteur
python3 -c "import PIL" || pip install --break-system-packages pillow
```

Les polices Inter Display doivent exister à `/usr/share/fonts/opentype/inter/InterDisplay-*.otf`.
Si elles manquent, les installer avant de générer quoi que ce soit.

## Les fichiers

- `make_post.py` : la base. Fond officiel, couleurs, polices, et les blocs réutilisables
  (`base()` pour un visuel de carrousel en 1080x1350, `panel()` pour un bandeau arrondi,
  `header()` pour le sur-titre et le titre avec la barre tricolore).
- `fond_officiel.png` : le fond de marque. Ne pas le remplacer.
- `modele_carrousel.py` : carrousel à 4 pages (info du jour, résultats, classement, chiffres).
- `modele_story_programme.py` : story du programme d'une journée de Serie A (1080x1920).
- `modele_story_europe.py` : story des clubs italiens dans les trois coupes d'Europe.

Pour un nouveau visuel, copier le modèle le plus proche, changer les données en haut,
lancer `python3 le_fichier.py`, puis REGARDER chaque image produite avant de l'envoyer.

## Règles de fabrication

- Le contenu doit tenir au-dessus du logo. Un carrousel ne descend pas sous y=1120,
  une story pas sous y=1600.
- En doré : ce qu'on veut mettre en avant (le match de la journée, les clubs qualifiés).
- Pas d'article devant les noms de clubs dans les titres.
- Aucun chiffre sur une image sans vérification (voir la règle ci-dessous).

## Règle de vérification des scores

Une erreur a déjà été publiée le 6 décembre 2026 (Genoa-Torino donné 2-1 au lieu de 2-2,
parce qu'une page « live » de Sky affichait le match terminé alors qu'il ne l'était pas).

Donc, sans exception :

1. Aucun score venant d'une page « live » ou « diretta », même affichée comme terminée.
2. Tout score est recoupé avec le classement officiel de la Lega
   (https://www.legaseriea.it/it/serie-a/classifica) : les points gagnés donnent
   victoire, nul ou défaite, et l'écart de buts marqués et encaissés donne le score exact.
3. Aucun match fini depuis moins d'une heure ne part en publication sans ce recoupement.
4. Sources contradictoires ou doute : on ne publie pas, on prévient Theo.

## Publication

- Les images vont dans un dossier daté à la racine du dépôt (carrousel) ou dans
  `stories/` (story), puis sont poussées sur `main`.
- Chaque URL publique est vérifiée en curl (HTTP 200) avant d'aller dans Metricool.
- Metricool : blogId `7467104`, fuseau `Europe/Paris`, compte `le.tacticien.italien`.
  Dépôt 5 minutes avant l'heure annoncée. Une story n'a pas de champ texte.
- `compteur/AAAA-MM.txt` tient le compte des publications du mois (20 maximum).
