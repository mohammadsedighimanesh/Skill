import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame } from "remotion";
import { FPS, TL } from "../lib";
import { C, fontFamily } from "../theme";

const SIZE = { medium: 46, large: 58, xlarge: 70 } as const;
const strip = (w: string) => w.replace(/[\u200c\u064B-\u0652،؛:.؟?!]/g, "");
/** colour = meaning (same code as the visuals) */
const semantic = (w: string): string | null => {
  const x = strip(w);
  if (/آبی|کوتاه|پراکندگی|پخش/.test(x)) return C.blue;
  if (/قرمز|سرخ|نارنجی|بلند/.test(x)) return C.amber;
  if (/بنفش/.test(x)) return C.violet;
  if (/سفید|خورشید/.test(x)) return "#FFF6D8";
  return null;
};

/** remotion-captions / caption-animation: chunks from word-level timing; size + position from 00_settings.json */
export const Subtitles: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  const s = TL.subtitles;
  if (!s.enabled) return null;
  const c = TL.chunks.find((x, i) => t >= x.start - 0.08 && t < (TL.chunks[i + 1] ? Math.min(TL.chunks[i + 1].start - 0.08, x.end + 0.6) : x.end + 0.6));
  if (!c) return null;
  const size = SIZE[s.size];
  const a = interpolate(t, [c.start - 0.08, c.start + 0.1], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: s.position === "bottom" ? 58 : 230 }}>
      <div
        style={{
          fontFamily, fontWeight: 700, fontSize: size, color: C.text, direction: "rtl", textAlign: "center",
          background: "rgba(4,7,20,0.62)", border: "1px solid rgba(255,255,255,0.12)", borderRadius: 24,
          padding: `${size * 0.2}px ${size * 0.6}px`, maxWidth: "84%", lineHeight: 1.5, opacity: a,
          backdropFilter: "blur(14px)", boxShadow: "0 12px 40px rgba(0,0,0,0.35)", filter: "drop-shadow(0 8px 7px rgba(0,0,0,0.44))",
        }}
      >
        {c.words.map((w, i) => {
          const active = t >= w.start && t < (c.words[i + 1]?.start ?? c.end + 0.3);
          const spoken = t >= w.start;
          const sem = semantic(w.w);
          const col = sem && spoken ? sem : C.text;
          return (
            <span key={i} style={{ color: col, opacity: spoken ? 1 : 0.5, textShadow: active && sem ? `0 0 22px ${sem}aa` : undefined }}>
              {w.w}{i < c.words.length - 1 ? " " : ""}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
