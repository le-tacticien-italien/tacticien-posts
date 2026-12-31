#!/bin/bash
for c in "$@"; do
  F=$(python3 -c "import json;print(json.load(open('/home/claude/janvier/$c.json'))['fichier'])")
  python3 /home/claude/tacticien-posts/shorts-moteur/remotion/mixer_voix.py /home/claude/janvier/$c.json /home/claude/janvier/sortie/$c/$F.mp4 /home/claude/janvier/voix/${c}_compose.wav /home/claude/janvier/final/${c}_$F.mp4 --brut --musique /home/claude/musique_theo/trap_hamza.mp3 --sons /home/claude/bruitages_pack/sons
done
