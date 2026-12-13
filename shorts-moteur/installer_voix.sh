#!/bin/bash
# Installe ce qu'il faut pour parler avec la voix de Theo (kNN-VC, licence MIT). Environ 2 minutes.
set -e
pip install -q --break-system-packages torch torchaudio 2>/dev/null || pip install -q torch torchaudio
D="${KNNVC_DIR:-/home/claude/knnvc}"
mkdir -p "$D" && cd "$D"
[ -d code ] || git clone -q --depth 1 https://github.com/bshall/knn-vc code
[ -f WavLM-Large.pt ] || curl -sL -o WavLM-Large.pt https://github.com/bshall/knn-vc/releases/download/v0.1/WavLM-Large.pt
[ -f prematch_g_02500000.pt ] || curl -sL -o prematch_g_02500000.pt https://github.com/bshall/knn-vc/releases/download/v0.1/prematch_g_02500000.pt
echo "Voix de Theo : installation terminée"
