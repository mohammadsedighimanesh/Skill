import { loadFont } from "@remotion/google-fonts/Vazirmatn";

export const { fontFamily } = loadFont("normal", { weights: ["400", "500", "600", "700", "800", "900"], subsets: ["arabic", "latin"] });

/** 00_visual-style.md — colour = meaning, never reused for decoration */
export const C = {
  night: "#060A1C",
  indigo: "#141A45",
  deep: "#0B2A5B",
  white: "#FFFFFF",
  blue: "#4FC3FF",
  cyan: "#7FE8FF",
  amber: "#FFB347",
  red: "#FF6B5B",
  violet: "#A07BFF",
  green: "#5FE3A1",
  yellow: "#FFE066",
  text: "#F5F3EE",
  dim: "rgba(245,243,238,0.66)",
};

export const SPECTRUM = [
  { name: "بنفش", color: "#A07BFF" },
  { name: "نیلی", color: "#6C7BFF" },
  { name: "آبی", color: "#4FC3FF" },
  { name: "سبز", color: "#5FE3A1" },
  { name: "زرد", color: "#FFE066" },
  { name: "نارنجی", color: "#FFB347" },
  { name: "قرمز", color: "#FF6B5B" },
];

/** motion-language spec (02_brief_E01.md) */
export const EASE_IN = [0.16, 1, 0.3, 1] as const;
export const EASE_OUT = [0.7, 0, 0.84, 0] as const;
export const UNIT = 0.4;
export const SAFE_BOTTOM = 830;
