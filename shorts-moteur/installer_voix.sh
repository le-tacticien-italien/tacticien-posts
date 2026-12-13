#!/bin/bash
# Installe les voix : Pocket TTS (Kyutai, recommandé) et Chatterbox (secours). Quelques minutes.
# Il faut que huggingface.co et *.hf.co soient autorisés dans les réglages réseau de Claude,
# et une clé Hugging Face (HF_TOKEN) d'un compte qui a accepté les conditions de kyutai/pocket-tts pour cloner une voix.
set -e
P="${POCKET_ENV:-/home/claude/pk}"
[ -x "$P/bin/python" ] || python3 -m venv "$P"
"$P/bin/pip" install -q pocket-tts scipy num2words
if [ "$1" = "--chatterbox" ]; then
  D="${CHATTERBOX_ENV:-/home/claude/cb}"
  [ -x "$D/bin/python" ] || python3 -m venv "$D"
  "$D/bin/pip" install -q chatterbox-tts "setuptools<81"
fi
echo "Voix : installation terminée"
