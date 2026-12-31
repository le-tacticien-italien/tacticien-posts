import React from "react";
import {
  AbsoluteFill,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
  Easing,
  staticFile,
  Img,
} from "remotion";
import { loadFont } from "@remotion/fonts";

loadFont({ family: "Anton", url: staticFile("Anton-Regular.ttf") });
loadFont({ family: "Montserrat", url: staticFile("Montserrat.ttf"), weight: "100 900" });

export const C = {
  blanc: "#ffffff",
  gris: "#aab9d7",
  or: "#f5c442",
  rouge: "#e23a3e",
  bleu: "#5aaaff",
  vert: "#28be6e",
  grenat: "#82142a",
  bleuFonce: "#143282",
  samp: "#194baa",
  azzurro: "#006ec8",
  noir: "#16161a",
  fondHaut: "#0c2254",
  fondBas: "#040d26",
};

export const ANTON = "Anton";
export const MONT = "Montserrat";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// apparition « ressort » à partir d'un instant (en secondes, temps local à la scène)
export const useSpring = (at: number, damping = 14, stiffness = 140) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return spring({ frame: frame - Math.round(at * fps), fps, config: { damping, stiffness, mass: 0.8 } });
};

export const useProg = (at: number, dur: number, ease = Easing.bezier(0.16, 1, 0.3, 1)) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return interpolate(frame, [at * fps, (at + dur) * fps], [0, 1], { ...clamp, easing: ease });
};

// ---------------------------------------------------------------- fond animé (fixe d'une scène à l'autre)
export const Fond: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const p = frame / durationInFrames;
  const hx = 50 + 12 * Math.sin(frame / 70);
  const hy = 38 + 6 * Math.cos(frame / 90);
  return (
    <AbsoluteFill style={{ background: `linear-gradient(180deg, ${C.fondHaut} 0%, ${C.fondBas} 100%)` }}>
      <AbsoluteFill
        style={{
          background: `radial-gradient(circle at ${hx}% ${hy}%, rgba(60,110,210,0.38) 0%, rgba(60,110,210,0) 55%)`,
        }}
      />
      {/* lignes de terrain très discrètes, droites */}
      <svg width={1080} height={1920} style={{ position: "absolute", opacity: 0.07, scale: String(1 + 0.08 * p) }}>
        <line x1={0} y1={1000} x2={1080} y2={1000} stroke="#fff" strokeWidth={4} />
        <circle cx={540} cy={1000} r={260} stroke="#fff" strokeWidth={4} fill="none" />
        <circle cx={540} cy={1000} r={10} fill="#fff" />
      </svg>
      <AbsoluteFill
        style={{ background: "radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)" }}
      />
    </AbsoluteFill>
  );
};

export const EnTete: React.FC = () => (
  <AbsoluteFill>
    <div style={{ display: "flex", height: 14 }}>
      <div style={{ flex: 1, background: "#009246" }} />
      <div style={{ flex: 1, background: "#ffffff" }} />
      <div style={{ flex: 1, background: "#ce2b37" }} />
    </div>
    <div
      style={{
        position: "absolute",
        top: 150,
        width: "100%",
        textAlign: "center",
        fontFamily: MONT,
        fontWeight: 800,
        fontSize: 38,
        letterSpacing: 2,
        color: C.gris,
      }}
    >
      LE TACTICIEN ITALIEN
    </div>
  </AbsoluteFill>
);

// ---------------------------------------------------------------- texte qui monte derrière un masque (jamais penché)
export const Monte: React.FC<{
  at: number;
  children: React.ReactNode;
  style?: React.CSSProperties;
}> = ({ at, children, style }) => {
  const s = useSpring(at, 16, 150);
  return (
    <div style={{ ...style }}>
      <div style={{ overflow: "hidden", padding: "70px 160px 40px", margin: "-70px -160px -40px" }}>
        <div style={{ translate: `0 ${(1 - s) * 160}%`, opacity: Math.min(1, s * 1.5) }}>{children}</div>
      </div>
    </div>
  );
};

export const Pop: React.FC<{ at: number; children: React.ReactNode; style?: React.CSSProperties; from?: number }> = ({
  at,
  children,
  style,
  from = 0.4,
}) => {
  const s = useSpring(at, 11, 170);
  return (
    <div style={{ scale: String(from + (1 - from) * s), opacity: Math.min(1, s * 2), ...style }}>{children}</div>
  );
};

// ---------------------------------------------------------------- écusson générique fait maison
export const Ecusson: React.FC<{ couleurs: string[]; lettre: string; taille?: number; id: string; logo?: string; drapeau?: boolean }> = ({
  couleurs,
  lettre,
  taille = 170,
  id,
  logo,
  drapeau,
}) => {
  if (logo) {
    // vrai écusson (dossier public/logos) ; un drapeau est affiché en rectangle aux coins arrondis
    return drapeau ? (
      <div style={{ height: taille, display: "flex", alignItems: "center" }}>
        <Img
          src={staticFile(`logos/${logo}`)}
          style={{ width: taille * 1.1, height: taille * 0.73, objectFit: "cover", borderRadius: 14, boxShadow: "0 10px 24px rgba(0,0,0,0.45)", border: "4px solid #fff" }}
        />
      </div>
    ) : (
      ["juventus.png", "tottenham.png"].includes(logo) ? (
        // écusson noir ou bleu nuit (Juventus, Tottenham) : posé sur un disque blanc pour rester lisible sur le fond bleu foncé
        <div style={{ width: taille, height: taille, borderRadius: taille / 2, background: "#fff", display: "flex", alignItems: "center", justifyContent: "center", boxShadow: "0 10px 18px rgba(0,0,0,0.45)" }}>
          <Img src={staticFile(`logos/${logo}`)} style={{ width: taille * 0.7, height: taille * 0.7, objectFit: "contain" }} />
        </div>
      ) : (
        <Img
          src={staticFile(`logos/${logo}`)}
          style={{ width: taille, height: taille, objectFit: "contain", filter: "drop-shadow(0 10px 18px rgba(0,0,0,0.45)) drop-shadow(0 0 2px rgba(255,255,255,0.35))" }}
        />
      )
    );
  }
  const w = 84, h = 100;
  const n = couleurs.length > 1 ? 5 : 1;
  const path = "M3,3 H81 V56 L42,97 L3,56 Z";
  const cid = `clip-${id.replace(/[^a-zA-Z0-9]/g, "")}`;
  return (
    <svg width={taille * 0.84} height={taille} viewBox={`0 0 ${w} ${h}`} style={{ filter: "drop-shadow(0 10px 18px rgba(0,0,0,0.45))" }}>
      <defs>
        <clipPath id={cid}>
          <path d={path} />
        </clipPath>
      </defs>
      <g clipPath={`url(#${cid})`}>
        {Array.from({ length: n }).map((_, i) => (
          <rect key={i} x={(i * w) / n} y={0} width={w / n + 0.5} height={h} fill={couleurs[i % couleurs.length]} />
        ))}
        <rect x={0} y={30} width={w} height={30} fill={C.fondBas} opacity={0.92} />
      </g>
      <path d={path} fill="none" stroke="#fff" strokeWidth={4} strokeLinejoin="round" />
      <text x={42} y={54.5} textAnchor="middle" fontFamily={ANTON} fontSize={26} fill="#fff">
        {lettre}
      </text>
    </svg>
  );
};

// ---------------------------------------------------------------- maillot dessiné, vu de face, avec le vrai écusson
// motif : "uni", "rayures" (bandes verticales, ex. Juve, Inter, Milan), "bande" (bande horizontale, ex. Sampdoria)
export const Maillot: React.FC<{
  couleur: string;
  manches: string;
  nom?: string;
  taille?: number;
  bande?: string[];
  motif?: "uni" | "rayures" | "bande";
  rayure?: string;
  col?: string;
  logo?: string;
}> = ({ couleur, manches, taille = 340, bande, motif, rayure, col, logo }) => {
  const m = motif ?? (bande && bande.length ? "bande" : "uni");
  const corps = "M30,12 C36,9 41,8 44,7 C46,11 54,11 56,7 C59,8 64,9 70,12 L92,26 L84,44 L74,38 L75,95 C60,98 40,98 25,95 L26,38 L16,44 L8,26 Z";
  const id = `m${couleur.replace(/[^a-zA-Z0-9]/g, "")}${m}`;
  return (
    <svg width={taille} height={taille} viewBox="0 0 100 100" style={{ filter: "drop-shadow(0 16px 24px rgba(0,0,0,0.5))" }}>
      <defs>
        <clipPath id={`c${id}`}>
          <path d={corps} />
        </clipPath>
        <linearGradient id={`g${id}`} x1="0" x2="1" y1="0" y2="0">
          <stop offset="0" stopColor="#000" stopOpacity="0.28" />
          <stop offset="0.3" stopColor="#000" stopOpacity="0" />
          <stop offset="0.7" stopColor="#000" stopOpacity="0" />
          <stop offset="1" stopColor="#000" stopOpacity="0.28" />
        </linearGradient>
        <linearGradient id={`h${id}`} x1="0" x2="0" y1="0" y2="1">
          <stop offset="0" stopColor="#fff" stopOpacity="0.16" />
          <stop offset="0.5" stopColor="#fff" stopOpacity="0" />
        </linearGradient>
      </defs>
      <g clipPath={`url(#c${id})`}>
        <rect x={0} y={0} width={100} height={100} fill={couleur} />
        {m === "rayures"
          ? [0, 1, 2, 3, 4, 5, 6].map((i) => <rect key={i} x={27 + i * 7.2} y={0} width={3.6} height={100} fill={rayure ?? "#fff"} />)
          : null}
        {/* manches */}
        <path d="M30,12 L8,26 L16,44 L26,38 Z" fill={manches} />
        <path d="M70,12 L92,26 L84,44 L74,38 Z" fill={manches} />
        <path d="M10.5,31 L17.5,45" stroke={col ?? "#fff"} strokeWidth={2.4} opacity={0.9} />
        <path d="M89.5,31 L82.5,45" stroke={col ?? "#fff"} strokeWidth={2.4} opacity={0.9} />
        {m === "bande" ? (bande ?? []).map((c2, i) => <rect key={i} x={0} y={40 + 3.2 * i} width={100} height={3.2} fill={c2} />) : null}
        <rect x={0} y={0} width={100} height={100} fill={`url(#g${id})`} />
        <rect x={0} y={0} width={100} height={100} fill={`url(#h${id})`} />
        {/* plis */}
        <path d="M38,60 Q42,75 39,94" stroke="#000" strokeOpacity={0.12} strokeWidth={1.2} fill="none" />
        <path d="M63,58 Q59,74 62,94" stroke="#000" strokeOpacity={0.12} strokeWidth={1.2} fill="none" />
      </g>
      {/* col en V */}
      <path d="M44,7 L50,17 L56,7" fill="none" stroke={col ?? "#fff"} strokeWidth={2.6} strokeLinejoin="round" />
      <path d={corps} fill="none" stroke="rgba(255,255,255,0.85)" strokeWidth={1} strokeLinejoin="round" />
      {logo ? <image href={staticFile(`logos/${logo}`)} x={56} y={21} width={14} height={14} preserveAspectRatio="xMidYMid meet" /> : null}
    </svg>
  );
};

// ---------------------------------------------------------------- étiquette arrondie
export const Etiquette: React.FC<{ fond: string; texte: string; children: React.ReactNode; size?: number; font?: string }> = ({
  fond,
  texte,
  children,
  size = 76,
  font = ANTON,
}) => (
  <div
    style={{
      background: fond,
      color: texte,
      fontFamily: font,
      fontSize: size,
      fontWeight: font === MONT ? 800 : 400,
      padding: `${size * 0.14}px ${size * 0.5}px`,
      borderRadius: 999,
      lineHeight: 1.15,
      boxShadow: `0 0 50px ${fond}66`,
      whiteSpace: "nowrap",
    }}
  >
    {children}
  </div>
);

export const Flash: React.FC<{ at: number }> = ({ at }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const o = interpolate(frame, [at * fps, at * fps + 8], [0.55, 0], clamp);
  if (frame < at * fps) return null;
  return <div style={{ position: "absolute", left: -200, right: -200, top: -600, bottom: -600, background: "#fff", opacity: o }} />;
};
