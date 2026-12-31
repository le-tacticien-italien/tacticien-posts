#!/bin/bash
for c in "$@"; do
  bash /home/claude/tacticien-posts/shorts-moteur/remotion/fabriquer.sh /home/claude/janvier/$c.json /home/claude/janvier/sortie/$c > /home/claude/janvier/sortie/$c.log 2>&1 && echo "$c OK" || echo "$c ERREUR"
done
