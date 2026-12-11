import { interpolate, Easing } from "remotion";
import timeline from "./timeline.json";
import { EASE_IN, EASE_OUT, UNIT } from "./theme";

export const FPS = 30;
export const W = 1920;
export const H = 1080;

export type Word = { w: string; start: number; end: number };
export type Line = { id: string; text: string; start: number; end: number; words: Word[] };
export type Shot = { id: string; lines: string[]; from: number; to: number };
export type Chunk = { text: string; start: number; end: number; words: Word[] };
export type Timeline = {
  mode: "plan" | "audio";
  duration: number;
  lines: Line[];
  shots: Shot[];
  chunks: Chunk[];
  subtitles: { enabled: boolean; size: "medium" | "large" | "xlarge"; position: "bottom" | "lower-middle"; highlight: boolean };
  audio: string | null;
};

export const TL = timeline as unknown as Timeline;

export const line = (id: string): Line => {
  const l = TL.lines.find((x) => x.id === id);
  if (!l) throw new Error("missing line " + id);
  return l;
};
export const shot = (id: string): Shot => {
  const s = TL.shots.find((x) => x.id === id);
  if (!s) throw new Error("missing shot " + id);
  return s;
};

const strip = (s: string) => s.replace(/[‌،؛:.؟?!]/g, "");

/** global second at which the word containing `key` is spoken in line `id` (n-th match). Word-level timing. */
export const cue = (id: string, key: string, n = 0): number => {
  const l = line(id);
  const k = strip(key);
  const hits = l.words.filter((w) => strip(w.w).includes(k));
  const w = hits[Math.min(n, hits.length - 1)];
  if (!w) throw new Error(`cue: "${key}" not in ${id}`);
  return w.start;
};
export const cueEnd = (id: string, key: string, n = 0): number => {
  const l = line(id);
  const k = strip(key);
  const hits = l.words.filter((w) => strip(w.w).includes(k));
  return hits[Math.min(n, hits.length - 1)].end;
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const eIn = Easing.bezier(...EASE_IN);
const eOut = Easing.bezier(...EASE_OUT);

/** entrance 0→1 starting at global second `at`, length `dur` (default one base unit) */
export const enter = (t: number, at: number, dur = UNIT) => interpolate(t, [at, at + dur], [0, 1], { ...clamp, easing: eIn });
/** exit 1→0 */
export const exit = (t: number, at: number, dur = UNIT * 0.75) => interpolate(t, [at, at + dur], [1, 0], { ...clamp, easing: eOut });
/** smooth eased progress between a and b */
export const prog = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], { ...clamp, easing: Easing.bezier(0.45, 0, 0.25, 1) });
export const lin = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], clamp);
export const mix = (p: number, a: number, b: number) => a + (b - a) * p;

export const faDigits = (s: string | number) => String(s).replace(/\d/g, (d) => "۰۱۲۳۴۵۶۷۸۹"[+d]);

/** deterministic pseudo random 0..1 */
export const rnd = (i: number) => {
  const x = Math.sin(i * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};

import { spring } from "remotion";
/** spring 0→1 (support-tier elements: small overshoot = animation-principles follow-through) */
export const spr = (t: number, at: number, stiffness = 170, damping = 14) =>
  t < at ? 0 : spring({ frame: Math.round((t - at) * FPS), fps: FPS, config: { stiffness, damping, mass: 0.8 } });
