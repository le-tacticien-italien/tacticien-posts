# Transcrit l'enregistrement de Theo, mot par mot, pour caler les scènes sur sa voix.
# Usage : python3 transcrire.py voix.(mp4|m4a|mp3|wav) [debut_s fin_s]
# Les temps affichés sont ceux de la vidéo finale : la voix y commence à DEBUT_VOIX (0,3 s) après la coupe du silence.
# Installation la 1re fois : pip install --break-system-packages faster-whisper
import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
DEBUT_VOIX = 0.3
f = sys.argv[1]; deb = float(sys.argv[2]) if len(sys.argv) > 2 else None; fin = float(sys.argv[3]) if len(sys.argv) > 3 else None
cmd = ['ffmpeg', '-v', 'error'] + (['-ss', str(deb)] if deb is not None else []) + (['-to', str(fin)] if fin is not None else []) + ['-i', f, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-']
x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32)
m = WhisperModel('small', device='cpu', compute_type='int8')
segs, _ = m.transcribe(x, language='fr', word_timestamps=True)
segs = list(segs)
t0 = segs[0].words[0].start if segs else 0  # mixer_voix.py coupe le silence du début au même endroit (à 0,1 s près)
print(f"# premier mot à {t0:.2f} s de l'extrait ; temps ci-dessous = temps dans la vidéo")
for s in segs:
    print(f"{s.start - t0 + DEBUT_VOIX:6.2f}-{s.end - t0 + DEBUT_VOIX:6.2f} {s.text.strip()}")
    print('        ' + ' '.join(f"{w.word.strip()}@{w.start - t0 + DEBUT_VOIX:.2f}" for w in s.words))
