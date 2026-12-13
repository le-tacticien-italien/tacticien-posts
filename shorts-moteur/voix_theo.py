# Voix de Theo : transforme la voix auto (Kokoro) pour qu'elle sonne comme la voix de Theo.
# Méthode : kNN-VC (licence MIT, utilisable pour une chaîne monétisée). On n'apprend rien :
# chaque petit morceau de la voix auto est remplacé par les morceaux les plus proches de
# l'enregistrement de Theo. Plus l'enregistrement est long (2 à 5 minutes), plus c'est fidèle.
#
# Préparation (une fois par session) : bash installer_voix.sh
# Les enregistrements de Theo sont dans le dossier VOIX_THEO (par défaut /home/claude/voix_theo),
# n'importe quel format audio. Ils ne doivent PAS être mis dans un dépôt public.
import os, sys, glob, subprocess, tempfile
import numpy as np, soundfile as sf

KNNVC = os.environ.get("KNNVC_DIR", "/home/claude/knnvc")
DOSSIER = os.environ.get("VOIX_THEO", "/home/claude/voix_theo")
SR = 16000


def _lire_16k(chemin):
    # n'importe quel format (m4a, mp3, wav...) -> mono 16 kHz, via ffmpeg
    with tempfile.NamedTemporaryFile(suffix=".wav") as tmp:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", chemin, "-ac", "1", "-ar", str(SR),
                        "-af", "highpass=f=70,loudnorm=I=-18:TP=-2", tmp.name], check=True)
        x, _ = sf.read(tmp.name, dtype="float32")
    return x


def _sans_silences(x, seuil_db=-38, fen=0.03):
    # retire les longs blancs (ils n'apportent rien et brouillent la correspondance)
    n = int(fen * SR); garde = []
    for i in range(0, len(x) - n, n):
        rms = np.sqrt(np.mean(x[i:i + n] ** 2) + 1e-12)
        garde.append(20 * np.log10(rms) > seuil_db)
    garde = np.array(garde)
    # on garde aussi un peu autour de la parole
    g2 = garde.copy()
    for d in range(1, 4):
        g2[d:] |= garde[:-d]; g2[:-d] |= garde[d:]
    morceaux = [x[i * n:(i + 1) * n] for i, g in enumerate(g2) if g]
    return np.concatenate(morceaux) if morceaux else x


def _resample(x, sr_in, sr_out):
    if sr_in == sr_out:
        return x.astype(np.float32)
    import torch, torchaudio
    return torchaudio.functional.resample(torch.from_numpy(x.astype(np.float32)), sr_in, sr_out).numpy()


class Convertisseur:
    def __init__(self, dossier=DOSSIER):
        import torch
        sys.path.insert(0, os.path.join(KNNVC, "code"))
        # les poids sont déjà téléchargés par installer_voix.sh : on les place dans le cache de torch
        os.environ.setdefault("TORCH_HOME", os.path.join(KNNVC, "torch_home"))
        ck = os.path.join(os.environ["TORCH_HOME"], "hub", "checkpoints"); os.makedirs(ck, exist_ok=True)
        for f in ("WavLM-Large.pt", "prematch_g_02500000.pt"):
            if not os.path.exists(os.path.join(ck, f)):
                os.symlink(os.path.join(KNNVC, f), os.path.join(ck, f))
        torch.set_num_threads(os.cpu_count() or 2)
        from hubconf import knn_vc
        self.torch = torch
        self.m = knn_vc(pretrained=True, progress=False, prematched=True, device="cpu")
        cache = os.path.join(dossier, "theo_features.pt")
        sources = sorted(f for f in glob.glob(os.path.join(dossier, "*")) if not f.endswith((".pt", ".txt", ".md")))
        if not sources and not os.path.exists(cache):
            raise SystemExit(f"Aucun enregistrement de Theo dans {dossier}")
        if os.path.exists(cache) and all(os.path.getmtime(cache) > os.path.getmtime(s) for s in sources):
            self.ref = torch.load(cache)
        else:
            feats = []
            for s in sources:
                x = _sans_silences(_lire_16k(s))
                for i in range(0, len(x), 15 * SR):  # par tranches de 15 s pour la mémoire
                    bout = x[i:i + 15 * SR]
                    if len(bout) > SR:
                        with torch.inference_mode():
                            feats.append(self.m.get_features(torch.from_numpy(bout)[None]).cpu())
            self.ref = torch.cat(feats, 0)
            torch.save(self.ref, cache)
        print(f"[voix_theo] {self.ref.shape[0] * 0.02:.0f} s de voix de Theo chargées", file=sys.stderr)

    def __call__(self, s, sr):
        torch = self.torch
        duree = len(s) / sr
        x = _resample(s, sr, SR)
        with torch.inference_mode():
            q = self.m.get_features(torch.from_numpy(x)[None])
            y = self.m.match(q, self.ref, topk=4, tgt_loudness_db=-18, target_duration=duree).numpy()
        y = _resample(y, SR, sr)
        # même durée exacte que la phrase d'origine, pour garder les animations calées
        n = len(s)
        y = y[:n] if len(y) >= n else np.pad(y, (0, n - len(y)))
        return y.astype(np.float32)


if __name__ == "__main__":
    # test : python3 voix_theo.py entree.wav sortie.wav
    x, sr = sf.read(sys.argv[1], dtype="float32")
    if x.ndim > 1:
        x = x.mean(1)
    sf.write(sys.argv[2], Convertisseur()(x, sr), sr)
