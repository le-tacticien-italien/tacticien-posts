// Short décrit entièrement par un fichier JSON (voir ../README.md, partie « Nouveau montage »).
import React from "react";
import { AbsoluteFill, Sequence, useVideoConfig, staticFile, CalculateMetadataFunction } from "remotion";
import { Audio } from "@remotion/media";
import { Fond, EnTete, C } from "./ui";
import { Accroche, Joueur, Frise, Score, Stat, Cta } from "./scenes";

// noms de couleurs utilisables dans le JSON (sinon un code « #rrggbb »)
const NOMS: Record<string, string> = {
  blanc: C.blanc, gris: C.gris, or: C.or, rouge: C.rouge, bleu: C.bleu, vert: C.vert, noir: C.noir,
  grenat: C.grenat, bleu_fonce: C.bleuFonce, azzurro: C.azzurro, fond: C.fondBas,
  violet: "#5b2a86", orange: "#ff8c32", jaune: "#fad228", bleu_ciel: "#78bee6",
};
const CLES = new Set(["couleur", "c", "fond", "texteC", "manches", "rayure", "col", "bande", "ecusson", "couleurs"]);
const resoudre = (v: unknown, cle = ""): any => {
  if (Array.isArray(v)) return v.map((x) => resoudre(x, cle));
  if (v && typeof v === "object") return Object.fromEntries(Object.entries(v).map(([k, x]) => [k, resoudre(x, k)]));
  if (typeof v === "string" && CLES.has(cle)) return NOMS[v] ?? v;
  return v;
};

export type Spec = { scenes: ({ type: string; duree: number } & Record<string, any>)[] };

export const calculerDuree: CalculateMetadataFunction<Spec> = ({ props }) => {
  const total = props.scenes.reduce((a, s) => a + s.duree, 0);
  return { durationInFrames: Math.round(total * 30) + 1 };
};

const Une: React.FC<{ s: any; premiere: boolean }> = ({ s, premiere }) => {
  const p = resoudre(s);
  const dur = p.duree;
  switch (p.type) {
    case "accroche":
    case "titre":
      return <Accroche dur={dur} surtitre={p.surtitre ?? ""} lignes={p.lignes} flash={p.flash} eclats={p.eclats} first={premiere} top={p.top} />;
    case "joueur":
      return <Joueur dur={dur} prenom={p.prenom} nom={p.nom} infos={p.infos ?? ""} maillot={p.maillot} stats={p.stats ?? []} photo={p.photo} />;
    case "frise":
      return <Frise dur={dur} etapes={p.etapes} surtitre={p.surtitre} entete={p.entete} />;
    case "score":
      return (
        <Score dur={dur} surtitre={p.surtitre ?? ""} e1={p.e1} e2={p.e2} buts={p.buts ?? []} finCurseur={p.finCurseur ?? dur - 1}
          tampon={p.tampon ?? { texte: "", fond: C.or, texteC: C.fondBas, at: 999 }} flash={p.flash} fixe={p.fixe} maxMin={p.maxMin} marqueur={p.marqueur} />
      );
    case "stat":
      return <Stat dur={dur} surtitre={p.surtitre ?? ""} compte={p.compte} grand={p.grand} sous={p.sous ?? ""} petit={p.petit ?? ""} ecusson={p.ecusson} />;
    case "cta":
      return <Cta dur={dur} ligne1={p.ligne1} ligne2={p.ligne2} ecusson={p.ecusson} />;
    default:
      return null;
  }
};

export const Generique: React.FC<Spec> = ({ scenes }) => {
  const { fps } = useVideoConfig();
  let t = 0;
  return (
    <AbsoluteFill style={{ background: C.fondBas }}>
      <Fond />
      {scenes.map((s, i) => {
        const from = Math.round(t * fps);
        t += s.duree;
        const fin = Math.round(t * fps);
        return (
          <Sequence key={i} name={`${i + 1} ${s.type}`} from={from} durationInFrames={fin - from + (i === scenes.length - 1 ? 1 : 0)}>
            <Une s={s} premiere={i === 0} />
          </Sequence>
        );
      })}
      <EnTete />
      <Audio src={staticFile("son.wav")} />
    </AbsoluteFill>
  );
};
