import React from "react";
import { useCurrentFrame } from "remotion";
import { C, fontFamily } from "../theme";
import { FPS, enter, mix, prog, spr } from "../lib";

const useT = () => useCurrentFrame() / FPS;

/**
 * glassmorphism (4 ingredients) + motion-video-director §11 "2D→3D pop":
 * enters tilted in perspective (rotateX 22°→0), frost resolves from clear, then one specular sweep crosses the surface.
 */
/** glisse (Liquid Glass) displacement map: R = x, B = y, neutral grey centre → only the rim bends */
const lgMap = (W: number, H: number, R: number, depth = 0.22) => {
  const bezel = (depth * Math.min(W, H)) / 2;
  const r = Math.min(R, Math.min(W, H) / 2);
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}"><defs><linearGradient id="x"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#f00"/></linearGradient><linearGradient id="y" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#00f"/></linearGradient><filter id="b"><feGaussianBlur stdDeviation="${(bezel * 0.55).toFixed(1)}"/></filter></defs><rect width="${W}" height="${H}" rx="${r}" fill="url(#x)"/><rect width="${W}" height="${H}" rx="${r}" fill="url(#y)" style="mix-blend-mode:screen"/><rect x="${bezel}" y="${bezel}" width="${W - 2 * bezel}" height="${H - 2 * bezel}" rx="${Math.max(r - bezel, 4)}" fill="#808080" filter="url(#b)"/></svg>`;
  return `data:image/svg+xml;utf8,${encodeURIComponent(svg)}`;
};

export const Glass: React.FC<{ style?: React.CSSProperties; children?: React.ReactNode; tint?: string; at?: number; radius?: number; flip?: boolean; liquid?: boolean; lightDeg?: number }> = ({ style, children, tint, at, radius = 34, flip, liquid = true, lightDeg }) => {
  const t = useT();
  const id = "lg" + React.useId().replace(/[^a-zA-Z0-9]/g, "");
  const W = typeof style?.width === "number" ? style.width : 0;
  const H = typeof style?.height === "number" ? style.height : 0;
  const useLiquid = liquid && W > 0 && H > 0;
  // rim light follows the scene light (always from upper-right) with a slow drift
  const ld = lightDeg ?? 35 + 12 * Math.sin(t * 0.35);
  const p = at === undefined ? 1 : enter(t, at, 0.7);
  const sweep = at === undefined ? 1 : prog(t, at + 0.35, at + 1.35);
  const rot = flip ? `rotateY(${mix(p, -80, 0)}deg)` : `rotateX(${mix(p, 22, 0)}deg)`;
  return (
    <div
      style={{
        position: "absolute",
        borderRadius: radius,
        background: `linear-gradient(135deg, rgba(255,255,255,0.12) 0%, rgba(255,255,255,0.05) 55%, rgba(255,255,255,0.02) 100%)`,
        backdropFilter: useLiquid ? `url(#${id})` : `blur(${mix(p, 0, 26)}px) saturate(160%)`,
        WebkitBackdropFilter: useLiquid ? `url(#${id})` : `blur(${mix(p, 0, 26)}px) saturate(160%)`,
        border: "1.5px solid rgba(255,255,255,0.22)",
        boxShadow: `0 ${mix(p, 10, 30)}px ${mix(p, 30, 80)}px rgba(0,0,10,0.45), inset 0 1.5px 0 rgba(255,255,255,0.45), inset 0 -1px 0 rgba(0,0,0,0.25)${tint ? `, 0 0 90px ${tint}40` : ""}`,
        opacity: Math.min(1, p * 1.3),
        transform: `perspective(1600px) translateY(${mix(p, 40, 0)}px) ${rot} scale(${mix(p, 0.94, 1)})`,
        transformOrigin: "50% 100%",
        overflow: "hidden",
        ...style,
      }}
    >
      {useLiquid && (
        <svg width={0} height={0} style={{ position: "absolute" }}>
          <filter id={id} x="0" y="0" width="100%" height="100%" colorInterpolationFilters="sRGB">
            <feGaussianBlur in="SourceGraphic" stdDeviation={mix(p, 0, 13)} result="f" />
            <feColorMatrix in="f" type="saturate" values="1.6" result="s" />
            <feImage href={lgMap(W, H, radius)} x="0" y="0" width={W} height={H} preserveAspectRatio="none" result="m" />
            <feDisplacementMap in="s" in2="m" scale={-90 * p} xChannelSelector="R" yChannelSelector="B" result="dr" />
            <feColorMatrix in="dr" type="matrix" values="1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0" result="r" />
            <feDisplacementMap in="s" in2="m" scale={-90 * p * 1.03} xChannelSelector="R" yChannelSelector="B" result="dg" />
            <feColorMatrix in="dg" type="matrix" values="0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 1 0" result="g" />
            <feDisplacementMap in="s" in2="m" scale={-90 * p * 1.06} xChannelSelector="R" yChannelSelector="B" result="db" />
            <feColorMatrix in="db" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 1 0" result="b" />
            <feBlend in="r" in2="g" mode="screen" result="rg" />
            <feBlend in="rg" in2="b" mode="screen" />
          </filter>
        </svg>
      )}
      <div style={{ position: "absolute", inset: 0, borderRadius: radius, background: "linear-gradient(135deg, rgba(255,255,255,0.22) 0%, rgba(255,255,255,0) 32%)", pointerEvents: "none" }} />
      {/* glisse rim-shine / glassmorphism masked ring: conic highlight aimed at the light */}
      <div style={{ position: "absolute", inset: 0, borderRadius: radius, padding: 1.8, pointerEvents: "none",
        background: `conic-gradient(from ${ld}deg, rgba(255,255,255,0.85), rgba(255,255,255,0) 22%, rgba(255,255,255,0) 48%, rgba(255,255,255,0.32) 60%, rgba(255,255,255,0) 78%, rgba(255,255,255,0.85))`,
        WebkitMask: "linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0)", WebkitMaskComposite: "xor",
        mask: "linear-gradient(#000 0 0) content-box exclude, linear-gradient(#000 0 0)", opacity: p }} />
      {tint && <div style={{ position: "absolute", inset: 0, borderRadius: radius, background: `radial-gradient(ellipse at 85% 0%, ${tint}30 0%, transparent 60%)` }} />}
      {sweep > 0 && sweep < 1 && (
        <div style={{ position: "absolute", top: -40, bottom: -40, width: 160, left: `${mix(sweep, 115, -25)}%`, transform: "skewX(-18deg)", background: "linear-gradient(90deg, rgba(255,255,255,0) 0%, rgba(255,255,255,0.22) 50%, rgba(255,255,255,0) 100%)", pointerEvents: "none" }} />
      )}
      <div style={{ position: "relative", width: "100%", height: "100%" }}>{children}</div>
    </div>
  );
};

export const T: React.FC<{ size: number; weight?: number; color?: string; children: React.ReactNode; style?: React.CSSProperties; glow?: string }> = ({ size, weight = 700, color = C.text, children, style, glow }) => (
  <div style={{ fontFamily, fontSize: size, fontWeight: weight, color, direction: "rtl", lineHeight: 1.3, textShadow: glow ? `0 0 34px ${glow}aa, 0 0 8px ${glow}66` : "0 6px 24px rgba(0,0,0,0.45)", whiteSpace: "nowrap", ...style }}>
    {children}
  </div>
);

/**
 * kinetic-typography: word mask-reveal + blur-in (Persian: by word, never by letter), each word on its spoken time.
 * Coloured keywords get a light sweep (gradient travelling through the glyphs) after they land.
 */
export const KWords: React.FC<{ words: { w: string; at: number; color?: string; weight?: number }[]; size: number; style?: React.CSSProperties; gap?: number }> = ({ words, size, style, gap }) => {
  const t = useT();
  return (
    <div style={{ position: "absolute", display: "flex", flexDirection: "row", direction: "rtl", gap: gap ?? size * 0.26, alignItems: "baseline", ...style }}>
      {words.map((x, i) => {
        const p = enter(t, x.at, 0.5);
        const sw = prog(t, x.at + 0.35, x.at + 1.25);
        const ca = 1 - prog(t, x.at + 0.12, x.at + 0.42);
        const fringe = ca > 0.01 && p > 0.05 ? ` drop-shadow(${(5 * ca).toFixed(1)}px 0 0 rgba(79,195,255,${0.9 * ca})) drop-shadow(${(-5 * ca).toFixed(1)}px 0 0 rgba(255,179,71,${0.9 * ca}))` : "";
        const base: React.CSSProperties = {
          display: "inline-block", fontFamily, fontWeight: x.weight ?? 900, fontSize: size,
          transform: `translateY(${mix(p, 105, 0)}%)`, opacity: Math.min(1, p * 1.6), whiteSpace: "nowrap",
        };
        const colored: React.CSSProperties = x.color
          ? {
              color: "transparent",
              backgroundImage: `linear-gradient(100deg, ${x.color} 0%, ${x.color} 42%, #FFFFFF 50%, ${x.color} 58%, ${x.color} 100%)`,
              backgroundSize: "300% 100%", backgroundPosition: `${mix(sw, 100, 0)}% 0`,
              WebkitBackgroundClip: "text", backgroundClip: "text",
              filter: `blur(${mix(p, 6, 0)}px) drop-shadow(0 0 26px ${x.color}aa)${fringe}`,
            }
          : { color: C.text, filter: `blur(${mix(p, 6, 0)}px)${fringe}`, textShadow: "0 8px 30px rgba(0,0,0,0.45)" };
        return (
          <span key={i} style={{ display: "inline-block", overflow: "hidden", paddingBottom: size * 0.12, paddingTop: size * 0.08 }}>
            <span style={{ ...base, ...colored }}>{x.w}</span>
          </span>
        );
      })}
    </div>
  );
};

/** glass pill label — support tier: spring with small overshoot + 3D tilt-in (animation-principles: anticipation/follow-through) */
export const Pill: React.FC<{ at: number; children: React.ReactNode; x: number; y: number; color?: string; size?: number; anchor?: "center" | "right" | "left" }> = ({ at, children, x, y, color = C.text, size = 36, anchor = "center" }) => {
  const t = useT();
  const s = spr(t, at);
  const p = enter(t, at, 0.35);
  const tx = anchor === "center" ? "-50%" : anchor === "right" ? "-100%" : "0%";
  return (
    <div
      style={{
        position: "absolute", left: x, top: y, transform: `translate(${tx}, -50%) perspective(800px) rotateX(${mix(p, -50, 0)}deg) scale(${mix(s, 0.7, 1)})`, opacity: p,
        fontFamily, fontWeight: 700, fontSize: size, color, direction: "rtl", whiteSpace: "nowrap",
        padding: `${size * 0.28}px ${size * 0.7}px`, borderRadius: 999,
        background: "linear-gradient(135deg, rgba(10,14,36,0.78), rgba(10,14,36,0.58))", border: `1.5px solid ${color === C.text ? "rgba(255,255,255,0.28)" : color + "88"}`,
        backdropFilter: "blur(18px)", boxShadow: `0 14px 40px rgba(0,0,0,0.35), inset 0 1px 0 rgba(255,255,255,0.4), 0 0 40px ${color}30`,
        textShadow: `0 0 18px ${color}88`,
      }}
    >
      {children}
    </div>
  );
};
