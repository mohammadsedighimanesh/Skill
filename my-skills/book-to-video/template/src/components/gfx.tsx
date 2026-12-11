import React from "react";
import { useCurrentFrame } from "remotion";
import { C } from "../theme";
import { FPS, mix } from "../lib";

/** Shared SVG defs (glow filters), mounted once in Main. */
export const Defs: React.FC = () => (
  <svg width={0} height={0} style={{ position: "absolute" }}>
    <defs>
      <filter id="glow-s" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b" /><feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge></filter>
      <filter id="glow-m" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10" result="b" /><feMerge><feMergeNode in="b" /><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge></filter>
      <filter id="glow-l" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="26" /></filter>
      {[1, 2, 3, 4, 5].map((k) => (
        <filter key={k} id={`mbx${k}`} x="-20%" y="-5%" width="140%" height="110%"><feGaussianBlur stdDeviation={`${k * 9} 0`} /></filter>
      ))}
      {[1, 2, 3, 4, 5].map((k) => (
        <filter key={`r${k}`} id={`mbz${k}`}><feGaussianBlur stdDeviation={k * 3} /></filter>
      ))}
      <radialGradient id="flareGhost"><stop offset="0%" stopColor="#FFFFFF" stopOpacity="0.35" /><stop offset="70%" stopColor="#9FD8FF" stopOpacity="0.08" /><stop offset="100%" stopColor="#9FD8FF" stopOpacity="0" /></radialGradient>
      <radialGradient id="sunCore"><stop offset="0%" stopColor="#FFFFFF" /><stop offset="55%" stopColor="#FFF6D8" /><stop offset="100%" stopColor="#FFE3A0" /></radialGradient>
      <radialGradient id="sunHalo"><stop offset="0%" stopColor="#FFF3C4" stopOpacity="0.9" /><stop offset="40%" stopColor="#FFD27A" stopOpacity="0.35" /><stop offset="100%" stopColor="#FFB347" stopOpacity="0" /></radialGradient>
      <linearGradient id="prismFill" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stopColor="#FFFFFF" stopOpacity="0.35" /><stop offset="60%" stopColor="#BFD8FF" stopOpacity="0.12" /><stop offset="100%" stopColor="#FFFFFF" stopOpacity="0.05" /></linearGradient>
    </defs>
  </svg>
);

/** full-canvas SVG layer */
export const Layer: React.FC<{ children: React.ReactNode; style?: React.CSSProperties }> = ({ children, style }) => (
  <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={{ position: "absolute", left: 0, top: 0, overflow: "visible", ...style }}>
    {children}
  </svg>
);

/** Hero light ray drawn from a to b (p = 0..1 draw-on), with glow and a bright travelling head. */
export const Ray: React.FC<{ a: [number, number]; b: [number, number]; p: number; color?: string; width?: number; opacity?: number; head?: boolean }> = ({ a, b, p, color = C.white, width = 10, opacity = 1, head = true }) => {
  if (p <= 0) return null;
  const x = mix(p, a[0], b[0]);
  const y = mix(p, a[1], b[1]);
  return (
    <g opacity={opacity}>
      <line x1={a[0]} y1={a[1]} x2={x} y2={y} stroke={color} strokeWidth={width * 5} strokeLinecap="round" opacity={0.28} filter="url(#glow-l)" />
      <line x1={a[0]} y1={a[1]} x2={x} y2={y} stroke={color} strokeWidth={width * 1.8} strokeLinecap="round" opacity={0.55} filter="url(#glow-m)" />
      <line x1={a[0]} y1={a[1]} x2={x} y2={y} stroke={color === C.white ? "#FFFFFF" : color} strokeWidth={width * 0.7} strokeLinecap="round" />
      <line x1={a[0]} y1={a[1]} x2={x} y2={y} stroke="#FFFFFF" strokeWidth={Math.max(1.5, width * 0.22)} strokeLinecap="round" opacity={0.9} />
      {head && p < 0.999 && <circle cx={x} cy={y} r={width * 1.6} fill="#FFFFFF" filter="url(#glow-m)" />}
      {head && p < 0.999 && Array.from({ length: 12 }).map((_, i) => {
        const back = (i + 1) * 0.012;
        const q = Math.max(0, p - back);
        const jx = (Math.sin(i * 12.9 + p * 40) * 10), jy = (Math.cos(i * 7.3 + p * 33) * 10);
        return <circle key={i} cx={mix(q, a[0], b[0]) + jx} cy={mix(q, a[1], b[1]) + jy} r={Math.max(0.8, width * 0.35 * (1 - i / 12))} fill={color === C.white ? "#FFF6D8" : color} opacity={0.9 * (1 - i / 12)} />;
      })}
    </g>
  );
};

/** The sun: halo + core + slow corona. */
export const Sun: React.FC<{ x: number; y: number; r: number; tint?: string; opacity?: number }> = ({ x, y, r, tint, opacity = 1 }) => {
  const t = useCurrentFrame() / FPS;
  const pulse = 1 + 0.03 * Math.sin(t * 1.6);
  return (
    <g opacity={opacity}>
      <circle cx={x} cy={y} r={r * 4.2 * pulse} fill="url(#sunHalo)" />
      {Array.from({ length: 16 }).map((_, i) => {
        const ang = (i / 16) * Math.PI * 2 + t * 0.12;
        const len = r * (1.9 + 0.35 * Math.sin(t * 1.3 + i * 1.7));
        return <line key={i} x1={x + Math.cos(ang) * r * 1.15} y1={y + Math.sin(ang) * r * 1.15} x2={x + Math.cos(ang) * len} y2={y + Math.sin(ang) * len} stroke={tint ?? "#FFE9B0"} strokeWidth={r * 0.06} strokeLinecap="round" opacity={0.45} filter="url(#glow-s)" />;
      })}
      <circle cx={x} cy={y} r={r * pulse} fill={tint ?? "url(#sunCore)"} filter="url(#glow-m)" />
      <ellipse cx={x} cy={y} rx={r * 9} ry={r * 0.09} fill={tint ?? "#CFE8FF"} opacity={0.5} filter="url(#glow-s)" />
      <ellipse cx={x} cy={y} rx={r * 4.5} ry={r * 0.05} fill="#FFFFFF" opacity={0.8} />
      {[0.35, 0.62, 0.85].map((k, i) => (
        <circle key={i} cx={mix(k, x, 960)} cy={mix(k, y, 540)} r={r * (0.5 + i * 0.35)} fill="url(#flareGhost)" opacity={0.6} />
      ))}
    </g>
  );
};

/** Diatomic air molecule (N2/O2) with soft shading */
export const Molecule: React.FC<{ x: number; y: number; s: number; seed?: number; color?: string; opacity?: number; label?: string }> = ({ x, y, s, seed = 0, color = "#BFD0FF", opacity = 1 }) => {
  const t = useCurrentFrame() / FPS;
  const rot = Math.sin(t * 1.1 + seed) * 30 + seed * 47;
  const dx = Math.sin(t * 0.7 + seed * 2) * s * 0.4;
  const dy = Math.cos(t * 0.6 + seed) * s * 0.4;
  return (
    <g transform={`translate(${x + dx} ${y + dy}) rotate(${rot})`} opacity={opacity}>
      <circle r={s * 2.4} fill={color} opacity={0.12} filter="url(#glow-m)" />
      <rect x={-s * 0.8} y={-s * 0.22} width={s * 1.6} height={s * 0.44} rx={s * 0.22} fill={color} opacity={0.55} />
      <circle cx={-s} r={s} fill={color} />
      <circle cx={s} r={s} fill={color} />
      <circle cx={-s * 1.3} cy={-s * 0.35} r={s * 0.32} fill="#FFFFFF" opacity={0.7} />
      <circle cx={s * 0.7} cy={-s * 0.35} r={s * 0.32} fill="#FFFFFF" opacity={0.7} />
    </g>
  );
};

/** travelling sine wave along x from x0 to x1 (draws right→left when dir = -1) */
export const WavePath: React.FC<{ x0: number; x1: number; y: number; amp: number; wl: number; color: string; reveal?: number; speed?: number; width?: number; phase?: number }> = ({ x0, x1, y, amp, wl, color, reveal = 1, speed = 120, width = 6, phase = 0 }) => {
  const t = useCurrentFrame() / FPS;
  const shift = t * speed + phase;
  const from = x1 - (x1 - x0) * reveal; // reveal from the right (light enters from the right)
  const pts: string[] = [];
  for (let x = from; x <= x1; x += 3) pts.push(`${x.toFixed(1)},${(y + Math.sin(((x + shift) / wl) * Math.PI * 2) * amp).toFixed(1)}`);
  if (pts.length < 2) return null;
  return (
    <g>
      <polyline points={pts.join(" ")} fill="none" stroke={color} strokeWidth={width * 3} opacity={0.3} filter="url(#glow-m)" strokeLinecap="round" />
      <polyline points={pts.join(" ")} fill="none" stroke={color} strokeWidth={width} strokeLinecap="round" strokeLinejoin="round" />
      <polyline points={pts.join(" ")} fill="none" stroke="#FFFFFF" strokeWidth={width * 0.3} opacity={0.6} strokeLinecap="round" />
    </g>
  );
};

/** stylised eye (observer) */
export const Eye: React.FC<{ x: number; y: number; s: number; opacity?: number; glow?: number }> = ({ x, y, s, opacity = 1, glow = 0 }) => {
  const f = useCurrentFrame();
  const blink = f % 210 > 205 ? 0.15 : 1;
  return (
    <g transform={`translate(${x} ${y})`} opacity={opacity}>
      <circle r={s * 1.5} fill={C.blue} opacity={0.25 * glow} filter="url(#glow-l)" />
      <g transform={`scale(1 ${blink})`}>
        <path d={`M${-s} 0 Q0 ${-s * 0.75} ${s} 0 Q0 ${s * 0.75} ${-s} 0 Z`} fill="rgba(10,16,40,0.65)" stroke="#FFFFFF" strokeWidth={s * 0.07} />
        <circle r={s * 0.34} fill={C.blue} />
        <circle r={s * 0.16} fill="#060A1C" />
        <circle cx={-s * 0.1} cy={-s * 0.12} r={s * 0.07} fill="#FFFFFF" />
      </g>
    </g>
  );
};

/** particle burst (motion-video-director §5: particles on a reveal) — seeded, frame-deterministic */
export const Burst: React.FC<{ x: number; y: number; at: number; n?: number; color?: string; dist?: number; dur?: number; size?: number }> = ({ x, y, at, n = 26, color = "#FFFFFF", dist = 220, dur = 1.1, size = 4 }) => {
  const t = useCurrentFrame() / FPS;
  if (t < at || t > at + dur) return null;
  const k = (t - at) / dur;
  const e = 1 - Math.pow(1 - k, 3);
  return (
    <g>
      <circle cx={x} cy={y} r={mix(e, 10, dist * 0.9)} fill="none" stroke={color} strokeWidth={mix(k, 6, 0.5)} opacity={(1 - k) * 0.7} />
      {Array.from({ length: n }).map((_, i) => {
        const a = (i / n) * Math.PI * 2 + Math.sin(i * 3.1) * 0.3;
        const d = dist * (0.55 + 0.45 * Math.abs(Math.sin(i * 5.7))) * e;
        return <circle key={i} cx={x + Math.cos(a) * d} cy={y + Math.sin(a) * d} r={size * (1 - k * 0.7)} fill={color} opacity={1 - k} filter="url(#glow-s)" />;
      })}
    </g>
  );
};
