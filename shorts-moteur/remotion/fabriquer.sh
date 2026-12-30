#!/bin/bash
# Fabrique un Short avec le nouveau montage.
# Usage : bash fabriquer.sh /chemin/short.json /chemin/dossier_sortie
set -e
ICI="$(cd "$(dirname "$0")" && pwd)"
JSON="$(realpath "$1")"; SORTIE="$(realpath -m "$2")"
mkdir -p "$SORTIE"
cd "$ICI"
[ -d node_modules ] || npm ci --no-audit --no-fund --loglevel=error
# écussons du dépôt (et photos de joueurs fournies par Theo, s'il y en a)
rm -rf public/logos && cp -r ../logos public/logos
rm -rf public/joueurs && { [ -d ../joueurs ] && cp -r ../joueurs public/joueurs || mkdir -p public/joueurs; }
python3 son.py "$JSON" public/son.wav
# vérifie que chaque écusson ou photo cité existe
python3 - "$JSON" <<'P'
import json, sys, os
spec = json.load(open(sys.argv[1], encoding="utf-8")); manque = []
def voir(v, cle=""):
    if isinstance(v, dict): [voir(x, k) for k, x in v.items()]
    elif isinstance(v, list): [voir(x, cle) for x in v]
    elif cle == "logo" and not os.path.exists(f"public/logos/{v}"): manque.append(v)
    elif cle == "photo" and not os.path.exists(f"public/joueurs/{v}"): manque.append(v)
voir(spec)
if manque: sys.exit("Fichier(s) introuvable(s) : " + ", ".join(manque))
total = sum(s["duree"] for s in spec["scenes"]); print(f"durée {total:.1f} s, {len(spec['scenes'])} scènes")
P
NOM=$(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['fichier'])" "$JSON")
npx remotion render Short "$SORTIE/$NOM.mp4" --props="$JSON" --x264-preset=veryfast --crf=18 --concurrency=2 --log=error
# images de contrôle : la fin de chaque scène, et minutage.json
python3 - "$JSON" "$SORTIE" "$NOM" <<'P'
import json, sys, subprocess
spec = json.load(open(sys.argv[1], encoding="utf-8")); dos, nom = sys.argv[2], sys.argv[3]
t = 0; mt = []
for i, s in enumerate(spec["scenes"]):
    d = float(s["duree"]); mt.append({"scene": i, "type": s["type"], "debut": round(t, 2), "fin": round(t + d, 2)})
    x = t + d - 0.4 if i < len(spec["scenes"]) - 1 else t + d - 0.2
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{x:.2f}", "-i", f"{dos}/{nom}.mp4", "-frames:v", "1", "-vf", "scale=540:-1", f"{dos}/controle_{i:02d}.png"], check=True)
    t += d
json.dump(mt, open(f"{dos}/minutage.json", "w"), indent=1)
print("OK", f"{dos}/{nom}.mp4", f"{t:.1f} s")
P
