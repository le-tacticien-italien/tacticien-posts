# Voix de Theo : clone sa voix avec Chatterbox Multilingual (Resemble AI, licence MIT, français).
# Lancé par render.py avec le Python de l'environnement Chatterbox (installer_voix.sh) :
#   python voix_clone.py phrases.json dossier_sortie reference.wav
# phrases.json : liste de textes. Sortie : 000.wav, 001.wav... (24 kHz), une par phrase.
# Chatterbox ajoute un filigrane audio inaudible (Perth) qui signale une voix générée : on le garde.
import json, os, sys
import torch

_charge = torch.load
torch.load = lambda *a, **k: _charge(*a, **{**k, "map_location": "cpu"})  # machine sans carte graphique

import torchaudio
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

phrases = json.load(open(sys.argv[1], encoding="utf-8"))
sortie, ref = sys.argv[2], sys.argv[3]
reglages = json.loads(sys.argv[4]) if len(sys.argv) > 4 else {}
os.makedirs(sortie, exist_ok=True)
torch.set_num_threads(os.cpu_count() or 2)
m = ChatterboxMultilingualTTS.from_pretrained(device=torch.device("cpu"))
m.prepare_conditionals(ref, exaggeration=reglages.get("energie", 0.6))
for i, txt in enumerate(phrases):
    torch.manual_seed(1234 + i)
    wav = m.generate(txt, language_id="fr", exaggeration=reglages.get("energie", 0.6),
                     cfg_weight=reglages.get("cfg", 0.4), temperature=reglages.get("temperature", 0.7))
    torchaudio.save(os.path.join(sortie, f"{i:03d}.wav"), wav, m.sr)
    print(f"[voix_clone] phrase {i + 1}/{len(phrases)}", file=sys.stderr, flush=True)
