import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { FPS, mix, rnd } from "../lib";
import { fontFamily } from "../theme";

const useT = () => useCurrentFrame() / FPS;

/**
 * huashu-art-motion · 35_shinkai — god rays (Tyndall effect = scattering made visible).
 * Wedges from a light source, blurred 18px, screen-blended, alpha breathing 0.75+0.25·sin.
 */
export const GodRays: React.FC<{ x: number; y: number; angle: number; spread?: number; n?: number; len?: number; color?: string; intensity?: number; id: string }> = ({ x, y, angle, spread = 0.5, n = 5, len = 1900, color = "#FFF3D6", intensity = 1, id }) => {
  const t = useT();
  if (intensity <= 0.001) return null;
  return (
    <AbsoluteFill style={{ filter: "blur(18px)", mixBlendMode: "screen", opacity: intensity, pointerEvents: "none" }}>
      <svg width={1920} height={1080} style={{ position: "absolute", overflow: "visible" }}>
        <defs>
          <radialGradient id={`gr-${id}`} gradientUnits="userSpaceOnUse" cx={x} cy={y} r={len}>
            <stop offset="0%" stopColor={color} stopOpacity={0.55} />
            <stop offset="55%" stopColor={color} stopOpacity={0.16} />
            <stop offset="100%" stopColor={color} stopOpacity={0} />
          </radialGradient>
        </defs>
        {Array.from({ length: n }).map((_, i) => {
          const a = angle + (i / Math.max(1, n - 1) - 0.5) * spread + Math.sin(t * 0.17 + i * 1.7) * 0.015;
          const w = 0.025 + rnd(i + 31) * 0.05;
          const alpha = 0.75 + 0.25 * Math.sin(t * 1.3 + i * 2.1);
          const p1 = [x + Math.cos(a - w) * len, y + Math.sin(a - w) * len];
          const p2 = [x + Math.cos(a + w) * len, y + Math.sin(a + w) * len];
          return <polygon key={i} points={`${x},${y} ${p1[0]},${p1[1]} ${p2[0]},${p2[1]}`} fill={`url(#gr-${id})`} opacity={alpha} />;
        })}
      </svg>
    </AbsoluteFill>
  );
};

/**
 * frame-light-leak-cinema + bang-motion — warm/cool light leak: two drifting ellipses, screen blend.
 * env 0..1 = envelope (use sin(πp) for a sweep transition).
 */
export const LightLeak: React.FC<{ env: number; warm?: boolean; x?: number; y?: number }> = ({ env, warm = true, x = 78, y = 18 }) => {
  const t = useT();
  if (env <= 0.001) return null;
  const c1 = warm ? "#ffb547" : "#7fd4ff";
  const c2 = warm ? "#ff7e3f" : "#5a7dff";
  const dx = 4 * Math.sin((2 * Math.PI * t) / 9), dy = 3 * Math.cos((2 * Math.PI * t) / 11);
  return (
    <AbsoluteFill
      style={{
        mixBlendMode: "screen", opacity: env * (0.7 + 0.2 * Math.sin(t * 0.9)), pointerEvents: "none",
        background: `radial-gradient(ellipse at ${x + dx}% ${y + dy}%, ${c1} 0%, transparent 38%), radial-gradient(ellipse at ${x + 12 + dx}% ${y + 12 - dy}%, ${c2} 0%, transparent 30%), linear-gradient(180deg, transparent 60%, ${warm ? "#d9775744" : "#3a5bff33"} 110%)`,
      }}
    />
  );
};

/**
 * huashu-art-motion · 35_shinkai clouds — silhouette puffs + a highlight ball offset toward the sun,
 * whole layer blurred 3px with a 55% sharp copy on top (avoids the "soap bubble" look).
 */
type Puff = [number, number, number];
const CLOUDS: { x: number; y: number; s: number; puffs: Puff[] }[] = [
  { x: 380, y: 250, s: 1, puffs: [[0, 0, 70], [60, -30, 80], [80, -20, 90], [130, -35, 70], [170, 5, 70], [250, 15, 50], [-70, 15, 50], [40, 25, 60], [120, 28, 62], [200, 30, 48]] },
  { x: 1250, y: 170, s: 0.8, puffs: [[0, 0, 60], [70, -25, 80], [110, -30, 64], [150, 0, 60], [-60, 12, 44], [30, 22, 52], [100, 24, 54]] },
  { x: 820, y: 360, s: 0.6, puffs: [[0, 0, 55], [65, -18, 70], [135, 4, 52]] },
];
export const Clouds: React.FC<{ sunX: number; sunY: number; base: [string, string]; light: string; opacity?: number; id: string }> = ({ sunX, sunY, base, light, opacity = 1, id }) => {
  const t = useT();
  const layer = (sharp: boolean) => (
    <svg width={1920} height={1080} style={{ position: "absolute", filter: sharp ? "blur(1px)" : "blur(7px)", opacity: sharp ? 0.4 : 1 }}>
      <defs>
        <linearGradient id={`cb-${id}-${sharp ? 1 : 0}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={base[0]} /><stop offset="100%" stopColor={base[1]} />
        </linearGradient>
        <radialGradient id={`cl-${id}-${sharp ? 1 : 0}`}>
          <stop offset="0%" stopColor={light} stopOpacity={0.95} /><stop offset="100%" stopColor={light} stopOpacity={0} />
        </radialGradient>
      </defs>
      {CLOUDS.map((c, k) => {
        const cx = c.x + t * 10 * c.s;
        return (
          <g key={k} transform={`translate(${cx} ${c.y}) scale(${c.s})`}>
            {c.puffs.map(([px, py, r], i) => <circle key={i} cx={px} cy={py} r={r * (1 + 0.05 * Math.sin(1.3 * t + i))} fill={`url(#cb-${id}-${sharp ? 1 : 0})`} />)}
            {c.puffs.map(([px, py, r], i) => {
              const ang = Math.atan2(sunY - (c.y + py), sunX - (cx + px));
              return <circle key={`h${i}`} cx={px + Math.cos(ang) * r * 0.3} cy={py + Math.sin(ang) * r * 0.3 - r * 0.1} r={r * 0.82} fill={`url(#cl-${id}-${sharp ? 1 : 0})`} opacity={0.45} />;
            })}
          </g>
        );
      })}
    </svg>
  );
  return (
    <AbsoluteFill style={{ opacity }}>
      {layer(false)}
      {layer(true)}
    </AbsoluteFill>
  );
};

/** frame-pentagram-stat — giant ghost number bleeding off the edge, opacity 0.07, rises into place */
export const GhostStat: React.FC<{ text: string; p: number; color?: string; left?: number; top?: number; size?: number }> = ({ text, p, color = "#FFFFFF", left = -60, top = 40, size = 760 }) => (
  <div style={{ position: "absolute", left, top, fontFamily, fontWeight: 900, fontSize: size, lineHeight: 0.82, letterSpacing: -20, color, opacity: 0.08 * p, transform: `translateY(${mix(p, 12, 0)}%)`, whiteSpace: "nowrap", pointerEvents: "none" }}>
    {text}
  </div>
);
