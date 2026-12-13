#!/bin/bash
# Installe ce qu'il faut pour fabriquer les Shorts : la voix française gratuite (Kokoro) et ses modèles
set -e
pip install -q kokoro-onnx soundfile pillow numpy 2>/dev/null || pip install -q --break-system-packages kokoro-onnx soundfile pillow numpy
mkdir -p "${KOKORO_DIR:-/home/claude/tts}"
cd "${KOKORO_DIR:-/home/claude/tts}"
[ -f kokoro-v1.0.onnx ] || curl -sL -o kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -f voices-v1.0.bin ] || curl -sL -o voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
echo "Installation terminée"
