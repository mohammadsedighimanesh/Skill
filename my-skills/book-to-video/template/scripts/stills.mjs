// usage: node scripts/stills.mjs outDir t1 t2 ...   (seconds) — bundles once, renders many stills
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "node:path";
import fs from "node:fs";
const [outDir, ...ts] = process.argv.slice(2);
fs.mkdirSync(outDir, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
const comp = await selectComposition({ serveUrl, id: process.env.COMP || "Episode" });
for (const t of ts) {
  const frame = Math.min(comp.durationInFrames - 1, Math.round(parseFloat(t) * 30));
  const out = path.join(outDir, `f_${String(frame).padStart(5, "0")}.png`);
  await renderStill({ composition: comp, serveUrl, output: out, frame, scale: 0.5 });
  console.log(out);
}
