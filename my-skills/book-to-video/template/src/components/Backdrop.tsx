import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { FPS, rnd } from "../lib";

/**
 * Living twilight sky (texture tier): gradient + luminous drifting blobs + dust motes + grain + vignette.
 * day 0..1 → blue daytime sky, sunset 0..1 → sunset sky. Busy enough for glass to frost (glassmorphism rule).
 */
export const Backdrop: React.FC<{ day?: number; sunset?: number; dust?: number; camX?: number; camY?: number }> = ({ day = 0, sunset = 0, dust = 1, camX = 0, camY = 0 }) => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const night = Math.max(0, 1 - day - sunset);
  const blob = (x: number, y: number, r: number, color: string, a: number, key: string) => (
    <div
      key={key}
      style={{
        position: "absolute", left: x - r, top: y - r, width: r * 2, height: r * 2, borderRadius: "50%",
        background: `radial-gradient(circle at 50% 50%, ${color} 0%, ${color}00 68%)`, opacity: a, filter: "blur(40px)",
        mixBlendMode: "screen",
      }}
    />
  );
  return (
    <AbsoluteFill style={{ background: "linear-gradient(180deg, #141A45 0%, #0B1638 48%, #060A1C 100%)", overflow: "hidden" }}>
     <AbsoluteFill style={{ transform: `translate(${camX * 0.35}px, ${camY * 0.35}px) scale(1.06)` }}>
      <AbsoluteFill style={{ background: "linear-gradient(180deg, #0B47A8 0%, #1F7FDB 42%, #5DB6F5 78%, #A9DEFF 100%)", opacity: day * 0.92 }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, #21164B 0%, #6B2A6A 34%, #D2525E 64%, #FF9E4A 88%, #FFD08A 100%)", opacity: sunset * 0.95 }} />
      {/* luminous clouds */}
      {blob(380 + Math.sin(t * 0.21) * 90, 300 + Math.cos(t * 0.17) * 60, 520, sunset > 0.5 ? "#FF7A59" : "#7B5CFF", 0.42 * (night + 0.5 * sunset) + 0.12, "b1")}
      {blob(1520 + Math.cos(t * 0.19) * 110, 260 + Math.sin(t * 0.23) * 70, 560, sunset > 0.5 ? "#FFB347" : "#2E9BFF", 0.40 * (night + day * 0.4 + sunset * 0.6) + 0.1, "b2")}
      {blob(980 + Math.sin(t * 0.13) * 160, 860 + Math.cos(t * 0.15) * 50, 640, sunset > 0.5 ? "#C2456B" : "#3A5BFF", 0.30 * night + 0.12, "b3")}
      {blob(1150 + Math.cos(t * 0.11) * 140, 120, 380, "#FFFFFF", 0.10 * day + 0.04, "b4")}
      {/* dust motes, drifting right→left (screen direction of the light) */}
      {Array.from({ length: 110 }).map((_, i) => {
        const sp = 6 + rnd(i) * 18;
        const x = ((rnd(i + 7) * 2100 - t * sp) % 2100 + 2100) % 2100 - 90;
        const y = rnd(i + 3) * 1080 + Math.sin(t * 0.5 + i) * 8;
        const s = 1.2 + rnd(i + 11) * 2.6;
        const tw = 0.35 + 0.35 * Math.sin(t * (0.8 + rnd(i) * 1.4) + i);
        return <div key={i} style={{ position: "absolute", left: x, top: y, width: s, height: s, borderRadius: s, background: "#FFFFFF", opacity: tw * dust * (0.25 + night * 0.6), boxShadow: `0 0 ${s * 3}px rgba(255,255,255,0.6)` }} />;
      })}
     </AbsoluteFill>
      {/* grain */}
      <AbsoluteFill style={{ opacity: 0.07, mixBlendMode: "overlay" }}>
        <svg width="1920" height="1080">
          <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={f % 12} stitchTiles="stitch" /></filter>
          <rect width="1920" height="1080" filter="url(#grain)" />
        </svg>
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 52%, rgba(2,4,14,0.62) 100%)" }} />
    </AbsoluteFill>
  );
};
