#!/bin/bash
# Installe le clonage de la voix de Theo (Chatterbox Multilingual, Resemble AI, licence MIT). Environ 3 minutes.
# Il faut que huggingface.co et *.hf.co soient autorisés dans les réglages réseau de Claude.
set -e
D="${CHATTERBOX_ENV:-/home/claude/cb}"
[ -x "$D/bin/python" ] || python3 -m venv "$D"
"$D/bin/pip" install -q chatterbox-tts "setuptools<81"
# télécharge le modèle une première fois (environ 3 Go)
"$D/bin/python" -c "from huggingface_hub import snapshot_download; snapshot_download('ResembleAI/chatterbox')" >/dev/null
echo "Voix de Theo : installation terminée"
