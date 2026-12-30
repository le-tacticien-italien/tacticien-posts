import React from "react";
import { Composition } from "remotion";
import { Generique, calculerDuree } from "./Generique";

// le Short est décrit par le JSON passé avec --props (voir ../README.md)
export const RemotionRoot: React.FC = () => (
  <Composition
    id="Short"
    component={Generique}
    durationInFrames={300}
    fps={30}
    width={1080}
    height={1920}
    defaultProps={{ scenes: [] }}
    calculateMetadata={calculerDuree}
  />
);
