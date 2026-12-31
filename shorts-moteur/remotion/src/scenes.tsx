import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig, Easing, Img, staticFile } from "remotion";
import {
  ANTON,
  MONT,
  C,
  Monte,
  Pop,
  Ecusson,
  Maillot,
  Etiquette,
  Flash,
  useSpring,
  useProg,
} from "./ui";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// ---------------------------------------------------------------- coque de scène : entrée par le bas, sortie vers le haut, zoom lent
export const Scene: React.FC<{ dur: number; surtitre: string; children: React.ReactNode; first?: boolean }> = ({
  dur,
  surtitre,
  children,
  first,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const ent = first ? 1 : interpolate(frame, [0, 13], [0, 1], { ...clamp, easing: Easing.bezier(0.16, 1, 0.3, 1) });
  const sortie = interpolate(frame, [dur * fps - 9, dur * fps], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  const zoomLent = 1 + 0.035 * (frame / (dur * fps));
  const stO = first ? 1 : interpolate(frame, [4, 16], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ opacity: ent * (1 - sortie) }}>
      <div
        style={{
          position: "absolute",
          top: 300,
          width: "100%",
          textAlign: "center",
          fontFamily: MONT,
          fontWeight: 700,
          fontSize: 40,
          letterSpacing: 3,
          color: C.gris,
          opacity: stO, translate: `0 ${-sortie * 30}px`,
        }}
      >
        {surtitre}
      </div>
      <AbsoluteFill
        style={{
          top: 200,
          translate: `0 ${(1 - ent) * 220 - sortie * 70}px`,
          scale: String(zoomLent * (1 + (1 - ent) * 0.06)),
        }}
      >
        {children}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const centre: React.CSSProperties = {
  position: "absolute",
  width: "100%",
  display: "flex",
  flexDirection: "column",
  alignItems: "center",
  textAlign: "center",
};

// ---------------------------------------------------------------- 1. accroche
export type Ligne = { texte: string; couleur: string; at: number; taille: number; pop?: boolean; barre?: boolean };
export const Accroche: React.FC<{ dur: number; surtitre: string; lignes: Ligne[]; flash?: number; first?: boolean; eclats?: boolean; top?: number }> = ({ dur, surtitre, lignes, flash, first = true, eclats, top = 420 }) => {
  const barre = useProg(0.35, 0.5);
  return (
    <Scene dur={dur} surtitre={surtitre} first={first}>
      {eclats && flash !== undefined ? <Particules at={flash} /> : null}
      <div style={{ ...centre, top, gap: 24 }}>
        {lignes.map((l) => {
          const txt = (
            <div style={{ fontFamily: ANTON, fontSize: l.taille, color: l.couleur, lineHeight: 1.05, textShadow: l.pop ? `0 0 60px ${l.couleur}77` : "0 8px 30px rgba(0,0,0,0.4)" }}>
              {l.texte}
            </div>
          );
          return (
            <div key={l.texte}>
              {l.pop ? <Pop at={l.at} from={1.35}>{txt}</Pop> : <Monte at={l.at}>{txt}</Monte>}
              {l.barre ? <div style={{ height: 10, background: C.rouge, width: `${barre * 100}%`, margin: "0 auto", borderRadius: 5 }} /> : null}
            </div>
          );
        })}
      </div>
      {flash !== undefined ? <Flash at={flash} /> : null}
    </Scene>
  );
};

// ---------------------------------------------------------------- 2. carte joueur
const Compteur: React.FC<{ val: number; at: number }> = ({ val, at }) => {
  const p = useProg(at, 0.7, Easing.out(Easing.cubic));
  return <>{Math.round(val * p)}</>;
};

export const Joueur: React.FC<{
  dur: number;
  prenom: string;
  nom: string;
  infos: string;
  maillot: { couleur: string; manches: string; bande?: string[]; motif?: "uni" | "rayures" | "bande"; rayure?: string; col?: string; logo?: string };
  stats: { v: number; l: string; at: number }[];
  photo?: string; // fichier fourni par Theo dans public/joueurs (PNG détouré) ; sinon le maillot dessiné
}> = ({ dur, prenom, nom, infos, maillot: mo, stats, photo }) => {
  const maillot = useSpring(0.0, 12, 120);
  const trait = useProg(0.45, 0.5);
  return (
    <Scene dur={dur} surtitre="SON HISTOIRE">
      <div style={{ ...centre, top: 200 }}>
        <div style={{ translate: `0 ${(1 - maillot) * -160}px`, opacity: Math.min(1, maillot * 2) }}>
          {photo ? (
            <Img src={staticFile(`joueurs/${photo}`)} style={{ height: 330, maxWidth: 520, objectFit: "contain", filter: "drop-shadow(0 16px 24px rgba(0,0,0,0.5))" }} />
          ) : (
            <Maillot {...mo} nom={nom} taille={330} />
          )}
        </div>
        <Monte at={0.15} style={{ marginTop: 0 }}>
          <div style={{ fontFamily: ANTON, fontSize: 92, color: C.blanc, lineHeight: 1 }}>{prenom}</div>
        </Monte>
        <Monte at={0.28}>
          <div style={{ fontFamily: ANTON, fontSize: 220, color: C.or, lineHeight: 0.95, textShadow: "0 0 70px rgba(245,196,66,0.35)" }}>
            {nom}
          </div>
        </Monte>
        <div style={{ display: "flex", width: 290 * trait, height: 9, marginTop: 6 }}>
          <div style={{ flex: 1, background: "#009246" }} />
          <div style={{ flex: 1, background: "#fff" }} />
          <div style={{ flex: 1, background: "#ce2b37" }} />
        </div>
        <Monte at={0.6} style={{ marginTop: 18 }}>
          <div style={{ fontFamily: MONT, fontWeight: 700, fontSize: 44, color: C.gris }}>{infos}</div>
        </Monte>
        <div style={{ display: "flex", gap: 40, marginTop: 50, justifyContent: "center" }}>
          {stats.map((s) => (
            <Pop key={s.l} at={s.at} style={{ width: 290 }}>
              <div style={{ fontFamily: ANTON, fontSize: 140, color: C.bleu, lineHeight: 1 }}>
                <Compteur val={s.v} at={s.at} />
              </div>
              <div style={{ fontFamily: MONT, fontWeight: 800, fontSize: 32, color: C.blanc, marginTop: 8, whiteSpace: "nowrap" }}>{s.l}</div>
            </Pop>
          ))}
        </div>
      </div>
    </Scene>
  );
};

// ---------------------------------------------------------------- 3. frise
export type EtapeT = { d: string; t: string; c: string; at: number };

const Etape: React.FC<{ e: EtapeT; i: number; actif: boolean }> = ({ e, i, actif }) => {
  const s = useSpring(e.at, 14, 160);
  const dot = useSpring(e.at, 9, 220);
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const halo = interpolate(frame, [e.at * fps, e.at * fps + 18], [1, 0], clamp);
  const y = i * 205;
  return (
    <div style={{ position: "absolute", top: y, left: 0, width: "100%", height: 200, opacity: frame < e.at * fps ? 0 : 1 }}>
      <div
        style={{
          position: "absolute",
          left: 130 - 26,
          top: 40 - 26,
          width: 52,
          height: 52,
          borderRadius: 26,
          background: e.c,
          scale: String(dot),
          boxShadow: `0 0 ${20 + 50 * halo}px ${e.c}`,
        }}
      />
      <div
        style={{
          position: "absolute",
          left: 200,
          top: -14,
          translate: `${(1 - s) * 60}px 0`,
          opacity: Math.min(1, s * 1.6) * (actif ? 1 : 0.6),
        }}
      >
        <div style={{ fontFamily: ANTON, fontSize: 84, color: e.c, lineHeight: 1 }}>{e.d}</div>
        <div style={{ fontFamily: MONT, fontWeight: 800, fontSize: 50, color: C.blanc, marginTop: 6, whiteSpace: "nowrap" }}>
          {e.t}
        </div>
      </div>
    </div>
  );
};

export const Frise: React.FC<{ dur: number; etapes: EtapeT[]; surtitre?: string; entete?: string }> = ({ dur, etapes: ETAPES, surtitre = "SON PARCOURS", entete = "LES DATES CLÉS" }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const ats = ETAPES.map((e) => e.at * fps);
  // la ligne descend d'une étape à l'autre (fonctionne de 1 à 4 étapes)
  const kIn: number[] = [ats[0]];
  const kOut: number[] = [0];
  for (let i = 1; i < ats.length; i++) {
    if (i > 1) { kIn.push(ats[i - 1] + 1); kOut.push(205 * (i - 1)); }
    kIn.push(ats[i]); kOut.push(205 * i);
  }
  const bas = kIn.length > 1 ? interpolate(frame, kIn, kOut, { ...clamp, easing: Easing.inOut(Easing.cubic) }) : 0;
  const actifIdx = ats.filter((a) => frame >= a).length - 1;
  return (
    <Scene dur={dur} surtitre={surtitre}>
      <div style={{ ...centre, top: 200 }}>
        <Monte at={0}>
          <div style={{ fontFamily: ANTON, fontSize: 110, color: C.or }}>{entete}</div>
        </Monte>
      </div>
      <div style={{ position: "absolute", top: 440, left: 0, width: 1080, height: 900 }}>
        <div style={{ position: "absolute", left: 127, top: 40, width: 6, height: bas, background: "rgba(255,255,255,0.45)", borderRadius: 3 }} />
        {ETAPES.map((e, i) => (
          <Etape key={e.d} e={e} i={i} actif={i === actifIdx} />
        ))}
      </div>
    </Scene>
  );
};

// ---------------------------------------------------------------- 4 et 5. score
type But = { equipe: 1 | 2; minute: number; label: string; buteur: string; at: number };
type Equipe = { nom: string; couleur: string; ecusson: string[]; lettre: string; logo?: string; drapeau?: boolean };

const Chiffre: React.FC<{ val: number; at: number; couleur: string }> = ({ val, at, couleur }) => {
  const s = useSpring(at, 10, 200);
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const glow = interpolate(frame, [at * fps, at * fps + 20], [1, 0], clamp);
  return (
    <div style={{ height: 330, overflow: "hidden", width: 260, textAlign: "center" }}>
      <div
        style={{
          fontFamily: ANTON,
          fontSize: 300,
          lineHeight: 1.1,
          color: couleur,
          translate: `0 ${(1 - s) * 70}%`,
          scale: String(1 + 0.25 * glow),
          textShadow: `0 0 ${80 * glow + 20}px ${couleur}88`,
        }}
      >
        {val}
      </div>
    </div>
  );
};

const ScoreEquipe: React.FC<{ eq: Equipe; at: number; id: string }> = ({ eq, at, id }) => {
  const s = useSpring(at, 12, 150);
  return (
    <div style={{ width: 440, display: "flex", flexDirection: "column", alignItems: "center" }}>
      <div style={{ translate: `0 ${(1 - s) * -120}px`, opacity: Math.min(1, s * 2) }}>
        <Ecusson couleurs={eq.ecusson} lettre={eq.lettre} taille={175} id={id} logo={eq.logo} drapeau={eq.drapeau} />
      </div>
      <div style={{ fontFamily: ANTON, fontSize: 84, color: eq.couleur, marginTop: 14, opacity: Math.min(1, s * 2), lineHeight: 1.1 }}>
        {eq.nom}
      </div>
    </div>
  );
};

export const Score: React.FC<{
  dur: number;
  surtitre: string;
  e1: Equipe;
  e2: Equipe;
  buts: But[];
  finCurseur: number;
  tampon: { texte: string; fond: string; texteC: string; at: number; fin?: number };
  flash?: number;
  fixe?: [number, number];
  maxMin?: number;
  marqueur?: { minute: number; at: number; couleur: string };
}> = ({ dur, surtitre, e1, e2, buts, finCurseur, tampon, flash, fixe, maxMin = 120, marqueur }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const vus = buts.filter((b) => t >= b.at);
  const s1 = fixe ? fixe[0] : vus.filter((b) => b.equipe === 1).length;
  const s2 = fixe ? fixe[1] : vus.filter((b) => b.equipe === 2).length;
  const dernier1 = [...vus].reverse().find((b) => b.equipe === 1);
  const dernier2 = [...vus].reverse().find((b) => b.equipe === 2);
  // curseur de la frise du match : avance jusqu'à chaque but, puis jusqu'à la 120e
  const etapesC = marqueur ? [{ at: marqueur.at, minute: marqueur.minute }] : buts;
  const kIn = [0.25 * fps, ...etapesC.map((b) => b.at * fps), finCurseur * fps];
  const kOut = [0, ...etapesC.map((b) => b.minute), maxMin];
  const minuteCourante = interpolate(frame, kIn, kOut, { ...clamp, easing: Easing.inOut(Easing.quad) });
  const X0 = 110, L = 860;
  const xm = (m: number) => X0 + (L * m) / maxMin;
  const tpOn = t >= tampon.at && (tampon.fin === undefined || t < tampon.fin);
  const tpS = useSpring(tampon.at, 10, 180);
  const dernierBut = vus[vus.length - 1];
  const chipS = useSpring(dernierBut ? dernierBut.at + 0.05 : 999, 11, 190);
  return (
    <Scene dur={dur} surtitre={surtitre}>
      <div style={{ position: "absolute", top: 210, left: 100, width: 880, display: "flex", justifyContent: "space-between" }}>
        <ScoreEquipe eq={e1} at={0} id={`${surtitre}-1`} />
        <ScoreEquipe eq={e2} at={0.1} id={`${surtitre}-2`} />
      </div>
      <div style={{ position: "absolute", top: 520, left: 100, width: 880, display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <div style={{ width: 440, display: "flex", justifyContent: "center" }}>
          <Chiffre key={`a${s1}`} val={s1} at={fixe ? 0.15 : dernier1 ? dernier1.at : -1} couleur={e1.couleur} />
        </div>
        <div style={{ position: "absolute", left: 410, top: 150, width: 60, height: 22, borderRadius: 11, background: C.gris }} />
        <div style={{ width: 440, display: "flex", justifyContent: "center" }}>
          <Chiffre key={`b${s2}`} val={s2} at={fixe ? 0.25 : dernier2 ? dernier2.at : -1} couleur={e2.couleur} />
        </div>
      </div>
      <Particules at={flash ?? 999} />
      {/* puce du dernier but, ou tampon */}
      <div style={{ position: "absolute", top: 880, width: "100%", display: "flex", justifyContent: "center" }}>
        {tpOn ? (
          <div style={{ scale: String(0.5 + 0.5 * tpS), opacity: Math.min(1, tpS * 2) }}>
            <Etiquette fond={tampon.fond} texte={tampon.texteC}>{tampon.texte}</Etiquette>
          </div>
        ) : dernierBut ? (
          <div style={{ scale: String(0.5 + 0.5 * chipS), opacity: Math.min(1, chipS * 2) }}>
            <Etiquette fond={dernierBut.equipe === 1 ? e1.couleur : e2.couleur} texte={dernierBut.equipe === 1 && e1.couleur === C.blanc ? C.fondBas : dernierBut.equipe === 2 && e2.couleur === C.blanc ? C.fondBas : C.blanc} size={54} font={MONT}>
              BUT {dernierBut.label} {dernierBut.buteur.toUpperCase()}
            </Etiquette>
          </div>
        ) : null}
      </div>
      {/* frise du match */}
      <svg width={1080} height={200} style={{ position: "absolute", top: 1030, left: 0 }}>
        <line x1={X0} y1={80} x2={X0 + L} y2={80} stroke="rgba(255,255,255,0.25)" strokeWidth={6} strokeLinecap="round" />
        <line x1={X0} y1={80} x2={xm(minuteCourante)} y2={80} stroke="#fff" strokeWidth={6} strokeLinecap="round" />
        {(maxMin > 90 ? [0, 45, 90, 120] : [0, 45, 90]).map((m) => (
          <g key={m}>
            <line x1={xm(m)} y1={64} x2={xm(m)} y2={96} stroke="rgba(255,255,255,0.6)" strokeWidth={4} />
            <text x={xm(m)} y={172} textAnchor="middle" fontFamily={MONT} fontWeight={700} fontSize={32} fill={C.gris}>
              {m === 45 ? "MT" : `${m}'`}
            </text>
          </g>
        ))}
        {marqueur && t >= marqueur.at ? (
          <>
            <line x1={xm(marqueur.minute)} y1={80} x2={xm(Math.max(marqueur.minute, minuteCourante))} y2={80} stroke={marqueur.couleur} strokeWidth={10} strokeLinecap="round" />
            <circle cx={xm(marqueur.minute)} cy={80} r={20 * Math.min(1, (t - marqueur.at) * 6)} fill={marqueur.couleur} stroke="#fff" strokeWidth={3} />
          </>
        ) : null}
        <circle cx={xm(minuteCourante)} cy={80} r={12} fill="#fff" />
        {vus.map((b) => {
          const col = b.equipe === 1 ? e1.couleur : e2.couleur;
          const k = Math.min(1, (t - b.at) * 6);
          return <circle key={b.buteur} cx={xm(b.minute)} cy={b.equipe === 1 ? 36 : 124} r={18 * k} fill={col} stroke="#fff" strokeWidth={3} />;
        })}
      </svg>
      {/* buteurs */}
      <div style={{ position: "absolute", top: 1250, left: 110, width: 860, display: "flex", justifyContent: "space-between" }}>
        <div style={{ fontFamily: MONT, fontWeight: 800, fontSize: 46, color: e1.couleur, display: "flex", flexDirection: "column", gap: 6 }}>
          {vus.filter((b) => b.equipe === 1).map((b) => (
            <div key={b.buteur} style={{ whiteSpace: "nowrap" }}>{`${b.label} ${b.buteur}`}</div>
          ))}
        </div>
        <div style={{ fontFamily: MONT, fontWeight: 800, fontSize: 46, color: e2.couleur, display: "flex", flexDirection: "column", alignItems: "flex-end", gap: 6 }}>
          {vus.filter((b) => b.equipe === 2).map((b) => (
            <div key={b.buteur} style={{ whiteSpace: "nowrap" }}>{`${b.label} ${b.buteur}`}</div>
          ))}
        </div>
      </div>
      {flash !== undefined ? <Flash at={flash} /> : null}
    </Scene>
  );
};

// ---------------------------------------------------------------- éclats dorés (ronds, rien de penché)
const Particules: React.FC<{ at: number }> = ({ at }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const u = frame / fps - at;
  if (u < 0 || u > 2.2) return null;
  return (
    <AbsoluteFill>
      {Array.from({ length: 46 }).map((_, i) => {
        const a = (i * 137.5 * Math.PI) / 180;
        const v = 420 + ((i * 53) % 380);
        const x = 540 + Math.cos(a) * v * u;
        const y = 700 + Math.sin(a) * v * u + 520 * u * u;
        const r = 7 + (i % 4) * 3;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x - r,
              top: y - r,
              width: 2 * r,
              height: 2 * r,
              borderRadius: r,
              background: i % 3 === 0 ? "#fff" : C.or,
              opacity: Math.max(0, 1 - u / 2.2),
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- 6. stat
export const Stat: React.FC<{
  dur: number;
  surtitre: string;
  compte?: { val: number; suffixe: string };
  grand?: string;
  sous: string;
  petit: string;
  ecusson?: { couleurs: string[]; lettre: string; logo?: string };
}> = ({ dur, surtitre, compte, grand, sous, petit, ecusson }) => {
  const p = useProg(0.1, 1.0, Easing.out(Easing.cubic));
  const s = useSpring(0.05, 16, 110);
  const ec = useSpring(0, 12, 140);
  return (
    <Scene dur={dur} surtitre={surtitre}>
      <div style={{ ...centre, top: ecusson ? 200 : 330 }}>
        {ecusson ? (
          <div style={{ translate: `0 ${(1 - ec) * -100}px`, opacity: Math.min(1, ec * 2), marginBottom: 30 }}>
            <Ecusson couleurs={ecusson.couleurs} lettre={ecusson.lettre} taille={190} id={`stat${ecusson.lettre}`} logo={ecusson.logo} />
          </div>
        ) : null}
        <div style={{ fontFamily: ANTON, fontSize: compte ? 280 : 220, color: C.or, lineHeight: 1, scale: String(0.85 + 0.15 * s), textShadow: "0 0 80px rgba(245,196,66,0.35)" }}>
          {compte ? `${Math.round(compte.val * p)} ${compte.suffixe}` : grand}
        </div>
        <Monte at={0.45} style={{ marginTop: 20 }}>
          <div style={{ fontFamily: ANTON, fontSize: 130, color: C.blanc, lineHeight: 1.05 }}>{sous}</div>
        </Monte>
        <Monte at={0.9} style={{ marginTop: 40 }}>
          <div style={{ fontFamily: MONT, fontWeight: 800, fontSize: 58, color: C.or, letterSpacing: 2 }}>{petit}</div>
        </Monte>
      </div>
    </Scene>
  );
};

// ---------------------------------------------------------------- 7. cta
export const Cta: React.FC<{ dur: number; ligne1: string; ligne2: string; ecusson: { couleurs: string[]; lettre: string; logo?: string } }> = ({ dur, ligne1, ligne2, ecusson }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pulse = 1 + 0.035 * Math.max(0, Math.sin(((frame / fps - 1.0) * Math.PI * 2) / 0.9));
  const ec = useSpring(0, 12, 140);
  return (
    <Scene dur={dur} surtitre="ET TOI ?">
      <div style={{ ...centre, top: 230 }}>
        <div style={{ translate: `0 ${(1 - ec) * -100}px`, opacity: Math.min(1, ec * 2) }}>
          <Ecusson couleurs={ecusson.couleurs} lettre={ecusson.lettre} taille={190} id="cta" logo={ecusson.logo} />
        </div>
        <Monte at={0.15} style={{ marginTop: 40 }}>
          <div style={{ fontFamily: ANTON, fontSize: 120, color: C.blanc, lineHeight: 1.05 }}>{ligne1}</div>
        </Monte>
        <Monte at={0.4}>
          <div style={{ fontFamily: ANTON, fontSize: 120, color: C.or, lineHeight: 1.05 }}>{ligne2}</div>
        </Monte>
        <Pop at={0.8} style={{ marginTop: 60 }}>
          <div style={{ scale: String(pulse) }}>
            <Etiquette fond={C.rouge} texte={C.blanc} size={50} font={MONT}>
              DIS-LE EN COMMENTAIRE
            </Etiquette>
          </div>
        </Pop>
        <Monte at={1.3} style={{ marginTop: 50 }}>
          <div style={{ fontFamily: MONT, fontWeight: 600, fontSize: 42, color: C.gris }}>Abonne-toi pour le calcio en data</div>
        </Monte>
      </div>
    </Scene>
  );
};
