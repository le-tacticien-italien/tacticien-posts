#!/bin/bash
# Installe ce qu'il faut pour fabriquer les Shorts (images, son, vidéo). Quelques secondes.
set -e
pip install -q soundfile pillow numpy 2>/dev/null || pip install -q --break-system-packages soundfile pillow numpy
echo "Installation terminée"
