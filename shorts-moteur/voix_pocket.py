# Voix française naturelle avec Pocket TTS (Kyutai, licence CC-BY 4.0, tourne sur processeur).
# Lancé par render.py avec le Python de l'environnement Pocket TTS (installer_voix.sh) :
#   python voix_pocket.py phrases.json dossier_sortie voix
# voix = un fichier audio (clonage : il faut avoir accepté les conditions de kyutai/pocket-tts sur
# Hugging Face et être connecté) ou une voix du catalogue (ex. "estelle").
# Sortie : 000.wav, 001.wav... une par phrase.
import json, os, re, sys
import numpy as np, scipy.io.wavfile as wavfile
from num2words import num2words
from pocket_tts import TTSModel


def en_lettres(txt):
    # « 2019 » -> « deux mille dix-neuf », « 93e » -> « quatre-vingt-treizième »
    txt = re.sub(r"\b(\d+)e\b", lambda m: num2words(int(m.group(1)), lang="fr", to="ordinal"), txt)
    return re.sub(r"\d+", lambda m: num2words(int(m.group(0)), lang="fr"), txt)


phrases = json.load(open(sys.argv[1], encoding="utf-8"))
sortie, voix = sys.argv[2], sys.argv[3]
langue = sys.argv[4] if len(sys.argv) > 4 else "french_24l"
os.makedirs(sortie, exist_ok=True)
m = TTSModel.load_model(language=langue)
etat = m.get_state_for_audio_prompt(voix)
for i, txt in enumerate(phrases):
    a = m.generate_audio(etat, en_lettres(txt)).numpy().astype(np.float32)
    wavfile.write(os.path.join(sortie, f"{i:03d}.wav"), m.sample_rate, a)
    print(f"[voix_pocket] phrase {i + 1}/{len(phrases)}", file=sys.stderr, flush=True)
