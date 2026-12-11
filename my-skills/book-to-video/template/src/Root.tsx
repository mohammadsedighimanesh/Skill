import React from "react";
import { Composition } from "remotion";
import { Main } from "./Main";
import { TL, FPS, W, H } from "./lib";

export const Root: React.FC = () => (
  <>
    <Composition id="Episode" component={Main} durationInFrames={Math.ceil(TL.duration * FPS)} fps={FPS} width={W} height={H} defaultProps={{ breakdown: false }} />
    <Composition id="Breakdown" component={Main} durationInFrames={Math.ceil(TL.duration * FPS)} fps={FPS} width={W} height={H} defaultProps={{ breakdown: true }} />
  </>
);
