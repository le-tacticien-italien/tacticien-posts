# Fabrique le son du Short (beat + petit souffle à chaque changement de scène), au volume de render.py (VOLUME).
# Usage : python3 son.py short.json sortie.wav
import sys, json, subprocess, os
ICI = os.path.dirname(os.path.abspath(__file__))
MOTEUR = os.path.dirname(ICI)
sys.path.insert(0, MOTEUR)
import render
spec = json.load(open(sys.argv[1], encoding="utf-8")); sortie = sys.argv[2]
durees = [float(s["duree"]) for s in spec["scenes"]]
total = sum(durees); t = 0; scenes = []
for d in durees:
    scenes.append({"_debut": t}); t += d
tmp = os.path.join(os.path.dirname(os.path.abspath(sortie)), "_son_tmp"); os.makedirs(tmp, exist_ok=True)
subprocess.run([sys.executable, os.path.join(MOTEUR, "beat.py"), str(total), f"{tmp}/beat.wav"], check=True)
render.whooshs({"scenes": scenes}, total, f"{tmp}/wh.wav")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{tmp}/beat.wav", "-i", f"{tmp}/wh.wav", "-filter_complex",
    f"[0:a]volume=0.9,afade=t=in:d=0.3,afade=t=out:st={max(0, total - 1.3):.2f}:d=1.3[b];"
    f"[1:a]volume=0.8[w];[b][w]amix=inputs=2:normalize=0,alimiter=limit=0.95,volume={render.VOLUME}[a]",
    "-map", "[a]", "-c:a", "pcm_s16le", sortie], check=True)
print(f"son {total:.1f} s, volume {render.VOLUME:.0%}")
