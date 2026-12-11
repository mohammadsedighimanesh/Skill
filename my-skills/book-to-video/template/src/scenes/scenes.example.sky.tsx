import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { C, SPECTRUM, fontFamily } from "../theme";
import { FPS, cue, cueEnd, enter, exit, prog, lin, mix, line, faDigits, rnd } from "../lib";
import { Glass, KWords, Pill, T } from "../components/ui";
import { Layer, Ray, Sun, Molecule, WavePath, Eye, Burst } from "../components/gfx";
import { GodRays, LightLeak, Clouds, GhostStat } from "../components/fx";

const useT = () => useCurrentFrame() / FPS;
export type BG = { day: number; sunset: number };

/* ───────────── A · S01–S02 — the paradox ───────────── */
export const SceneA: React.FC = () => {
  const t = useT();
  const sunIn = enter(t, 0.1, 0.9);
  const rayP = prog(t, cue("L01", "نور"), cueEnd("L01", "است") + 0.4);
  const q = cue("L02", "چرا");
  const textOut = exit(t, q - 0.35);
  return (
    <AbsoluteFill>
      <GodRays id="a" x={1600} y={210} angle={2.85} spread={0.7} n={6} intensity={sunIn * 0.85} />
      <Layer>
        <Sun x={1600} y={210} r={62} opacity={sunIn} />
        <Ray a={[1560, 250]} b={[180, 600]} p={rayP} width={9} />
      </Layer>
      <div style={{ opacity: textOut }}>
        <KWords size={92} style={{ right: 300, top: 610 }} words={[
          { w: "نورِ", at: cue("L01", "نور") },
          { w: "خورشید", at: cue("L01", "خورشید") },
          { w: "سفید", at: cue("L01", "سفید"), color: "#FFFFFF" },
          { w: "است", at: cue("L01", "است") },
        ]} />
      </div>
      <KWords size={128} style={{ right: 0, left: 0, justifyContent: "center", top: 560 }} words={[
        { w: "چرا", at: q },
        { w: "آسمان", at: cue("L02", "آسمان") },
        { w: "آبی", at: cue("L02", "آبی"), color: C.blue },
        { w: "است؟", at: cue("L02", "است") },
      ]} />
    </AbsoluteFill>
  );
};
export const bgA = (t: number): BG => ({ day: 0.85 * prog(t, cue("L02", "آبی"), cue("L02", "آبی") + 1.4), sunset: 0 });

/* ───────────── B · S03 — white light = all colours (prism) ───────────── */
const PRISM = { x: 980, y: 420 };
export const SceneB: React.FC = () => {
  const t = useT();
  const s0 = line("L03").start - 0.2;
  const prismIn = enter(t, s0, 0.6);
  const inRay = prog(t, s0 + 0.1, cue("L03", "سفید") + 0.5);
  const fan = cue("L03", "ترکیبی");
  const names = cue("L03", "رنگ");
  const ends = SPECTRUM.map((c, i) => ({ ...c, x: 240, y: 250 + i * 74 }));
  return (
    <AbsoluteFill>
      <Layer>
        <Ray a={[1980, 300]} b={[PRISM.x + 70, PRISM.y]} p={inRay} width={9} />
        {ends.map((e, i) => (
          <Ray key={i} a={[PRISM.x - 60, PRISM.y + 20]} b={[e.x, e.y]} p={prog(t, fan + i * 0.07, fan + i * 0.07 + 0.9)} color={e.color} width={7} head={false} />
        ))}
        <Burst x={PRISM.x - 50} y={PRISM.y + 20} at={fan} n={28} color="#FFF6D8" dist={180} />
        <g opacity={prismIn} transform={`translate(${PRISM.x} ${PRISM.y}) scale(${mix(prismIn, 0.9, 1)})`}>
          <polygon points="0,-170 150,110 -150,110" fill="url(#prismFill)" stroke="rgba(255,255,255,0.75)" strokeWidth={3} filter="url(#glow-s)" />
          <polygon points="0,-170 150,110 -150,110" fill="none" stroke="rgba(255,255,255,0.25)" strokeWidth={14} />
          <line x1={-20} y1={-130} x2={-120} y2={90} stroke="rgba(255,255,255,0.5)" strokeWidth={3} />
        </g>
      </Layer>
      {ends.map((e, i) => (
        <Pill key={i} at={names + i * 0.07} x={e.x - 20} y={e.y} anchor="right" size={28} color={e.color}>{e.name}</Pill>
      ))}
      <KWords size={66} style={{ right: 140, top: 92 }} words={[
        { w: "نورِ سفید", at: cue("L03", "نور") },
        { w: "=", at: fan },
        { w: "همهٔ رنگ‌ها", at: names, color: C.yellow },
      ]} />
    </AbsoluteFill>
  );
};
export const bgB = (): BG => ({ day: 0.1, sunset: 0 });

/* ───────────── C · S04 — each colour is a wave ───────────── */
const Bracket: React.FC<{ x0: number; x1: number; y: number; color: string; p: number }> = ({ x0, x1, y, color, p }) => (
  <g opacity={p}>
    <line x1={x0} y1={y} x2={mix(p, x0, x1)} y2={y} stroke={color} strokeWidth={3} />
    <line x1={x0} y1={y - 14} x2={x0} y2={y + 14} stroke={color} strokeWidth={3} />
    <line x1={x1} y1={y - 14} x2={x1} y2={y + 14} stroke={color} strokeWidth={3} opacity={p > 0.95 ? 1 : 0} />
  </g>
);
export const SceneC: React.FC = () => {
  const t = useT();
  const s0 = line("L04").start - 0.25;
  const blue = cue("L04", "آبی");
  const red = cue("L04", "قرمز");
  return (
    <AbsoluteFill>
      <Glass at={s0} style={{ left: 200, top: 150, width: 1520, height: 640 }} />
      <KWords size={60} style={{ right: 260, top: 180 }} words={[
        { w: "هر", at: cue("L04", "هر") },
        { w: "رنگ", at: cue("L04", "رنگ") },
        { w: "=", at: cue("L04", "یک") },
        { w: "یک موج", at: cue("L04", "موج") },
      ]} />
      <Layer>
        {/* lane guides */}
        <line x1={300} y1={400} x2={1300} y2={400} stroke="rgba(255,255,255,0.10)" strokeWidth={2} strokeDasharray="6 10" />
        <line x1={300} y1={640} x2={1300} y2={640} stroke="rgba(255,255,255,0.10)" strokeWidth={2} strokeDasharray="6 10" />
        <WavePath x0={300} x1={1300} y={400} amp={52} wl={96} color={C.blue} reveal={prog(t, blue, blue + 1.0)} speed={70} width={6} />
        <WavePath x0={300} x1={1300} y={640} amp={56} wl={340} color={C.red} reveal={prog(t, red, red + 1.0)} speed={70} width={6} />
        <Bracket x0={1204} x1={1300} y={318} color={C.cyan} p={enter(t, cue("L04", "کوتاه"), 0.5)} />
        <Bracket x0={960} x1={1300} y={552} color={C.amber} p={enter(t, cue("L04", "بلند"), 0.6)} />
      </Layer>
      <Pill at={cue("L04", "کوتاه")} x={1500} y={400} color={C.blue} size={40}>آبی · موجِ کوتاه</Pill>
      <Pill at={cue("L04", "بلند")} x={1500} y={640} color={C.red} size={40}>قرمز · موجِ بلند</Pill>
      <div style={{ opacity: enter(t, cue("L04", "کوتاه") + 0.3), position: "absolute", left: 1150, top: 268, fontFamily, fontSize: 26, color: C.cyan, fontWeight: 600 }}>طول‌موج</div>
      <div style={{ opacity: enter(t, cue("L04", "بلند") + 0.3), position: "absolute", left: 1060, top: 500, fontFamily, fontSize: 26, color: C.amber, fontWeight: 600 }}>طول‌موج</div>
    </AbsoluteFill>
  );
};
export const bgC = (): BG => ({ day: 0.1, sunset: 0 });

/* ───────────── D · S05–S06 — tiny molecules scatter light ───────────── */
const LENS = { x: 900, y: 430 };
const MOLS = [[-150, -110], [120, -160], [190, 60], [-60, 150], [-230, 40], [40, -20], [250, -60], [-120, 10], [100, 170], [-20, -200]];
export const SceneD: React.FC = () => {
  const t = useT();
  const s0 = line("L05").start - 0.25;
  const lensIn = enter(t, s0, 0.8);
  const l6 = line("L06").start;
  const focus = prog(t, l6 - 0.2, l6 + 0.5); // diagram-animation: focus + context
  const R = mix(focus, 300, 360);
  const zoom = mix(prog(t, s0, l6), 1.0, 1.06);
  const waveIn = prog(t, cue("L05", "طول"), cue("L05", "طول") + 1.0);
  const rayP = prog(t, cue("L06", "نور"), cue("L06", "نور") + 0.6);
  const burst = cue("L06", "همه");
  const center = MOLS[5];
  return (
    <AbsoluteFill style={{ transform: `scale(${zoom})`, transformOrigin: `${LENS.x}px ${LENS.y}px` }}>
      <Glass at={s0} radius={999} style={{ left: LENS.x - R, top: LENS.y - R, width: R * 2, height: R * 2 }} />
      <Layer>
        <defs><clipPath id="lensClip"><circle cx={LENS.x} cy={LENS.y} r={R - 6} /></clipPath></defs>
        <g clipPath="url(#lensClip)" opacity={lensIn}>
          <g opacity={1 - focus * 0.75}>
            <WavePath x0={LENS.x - 380} x1={LENS.x + 380} y={LENS.y} amp={150} wl={520} color={C.blue} reveal={waveIn} speed={90} width={5} />
          </g>
          {MOLS.map(([dx, dy], i) => (
            <Molecule key={i} x={LENS.x + dx} y={LENS.y + dy} s={i === 5 ? mix(focus, 11, 22) : 11} seed={i} opacity={i === 5 ? 1 : 1 - focus * 0.65} />
          ))}
          {/* scattering burst */}
          {Array.from({ length: 18 }).map((_, i) => {
            const a = (i / 18) * Math.PI * 2 + 0.2;
            const st = burst + (i % 6) * 0.05;
            const L = 330;
            const cx = LENS.x + center[0], cy = LENS.y + center[1];
            return <Ray key={i} a={[cx, cy]} b={[cx + Math.cos(a) * L, cy + Math.sin(a) * L]} p={prog(t, st, st + 0.9)} color={i % 3 === 2 ? C.cyan : C.blue} width={4} head={false} opacity={1 - lin(t, st + 1.6, st + 3.2) * 0.5} />;
          })}
          {[0, 1, 2].map((k) => {
            const st = burst + k * 0.55;
            const r = lin(t, st, st + 1.6) * 300;
            return t > st ? <circle key={k} cx={LENS.x + center[0]} cy={LENS.y + center[1]} r={r} fill="none" stroke={C.cyan} strokeWidth={3} opacity={0.6 * (1 - r / 300)} /> : null;
          })}
        </g>
        <Ray a={[1990, 300]} b={[LENS.x + center[0], LENS.y + center[1]]} p={rayP} width={7} />
        <Burst x={LENS.x + center[0]} y={LENS.y + center[1]} at={burst - 0.05} n={22} color={C.cyan} dist={140} size={3.5} />
        {/* lens rim highlight */}
        <circle cx={LENS.x} cy={LENS.y} r={R} fill="none" stroke="rgba(255,255,255,0.55)" strokeWidth={4} opacity={lensIn} />
        <path d={`M ${LENS.x + R * 0.7} ${LENS.y + R * 0.7} L ${LENS.x + R * 1.15} ${LENS.y + R * 1.15}`} stroke="rgba(255,255,255,0.45)" strokeWidth={26} strokeLinecap="round" opacity={lensIn * (1 - focus)} />
      </Layer>
      <div style={{ opacity: 1 - focus }}>
        <Pill at={cue("L05", "مولکول")} x={1540} y={260} size={38}>مولکول‌های N₂ و O₂</Pill>
        <Pill at={cue("L05", "ریزتر")} x={1540} y={380} size={38} color={C.cyan}>بسیار ریزتر از طولِ موج</Pill>
      </div>
      <Pill at={cue("L06", "پراکندگی")} x={1520} y={300} size={52} color={C.blue}>پراکندگیِ ریلی</Pill>
      <Pill at={cue("L06", "همه")} x={1520} y={420} size={34}>پخشِ نور به همه طرف</Pill>
    </AbsoluteFill>
  );
};
export const bgD = (): BG => ({ day: 0.12, sunset: 0 });

/* ───────────── E · S07 — analogy: water waves and posts ───────────── */
const Lane: React.FC<{ y0: number; h: number; t0: number; spacing: number; color: string; scatter: boolean; t: number; show: number }> = ({ y0, h, t0, spacing, color, scatter, t, show }) => {
  const speed = 300, xs = 1700, xe = 230;
  const posts = [1180, 900, 620];
  const dt = spacing / speed;
  const n = Math.ceil((xs - xe) / spacing) + 2;
  const fronts: React.ReactNode[] = [];
  const rings: React.ReactNode[] = [];
  const cy = y0 + h / 2;
  for (let k = 0; k < 60; k++) {
    const born = t0 + k * dt;
    if (t < born) break;
    const x = xs - (t - born) * speed;
    if (x < xe || k > n + 60) continue;
    const passed = posts.filter((p) => x < p).length;
    const op = scatter ? [1, 0.6, 0.36, 0.2][passed] : 1;
    fronts.push(<path key={k} d={`M ${x + 10} ${y0 + 22} Q ${x - 14} ${cy} ${x + 10} ${y0 + h - 22}`} stroke={color} strokeWidth={scatter ? 5 : 26} fill="none" opacity={op * (scatter ? 0.95 : 0.45)} strokeLinecap="round" filter="url(#glow-s)" />);
  }
  if (scatter) {
    posts.forEach((px, pi) => {
      for (let k = 0; k < 60; k++) {
        const tp = t0 + k * dt + (xs - px) / speed;
        if (tp > t) break;
        const r = (t - tp) * 170;
        if (r > 150) continue;
        rings.push(<circle key={`${pi}-${k}`} cx={px} cy={cy} r={r} fill="none" stroke={C.cyan} strokeWidth={3} opacity={0.75 * (1 - r / 150)} />);
      }
    });
  }
  return (
    <g opacity={show}>
      <defs><clipPath id={`lane${y0}`}><rect x={200} y={y0} width={1520} height={h} rx={30} /></clipPath></defs>
      <g clipPath={`url(#lane${y0})`}>
        {Array.from({ length: 7 }).map((_, i) => <line key={i} x1={200} x2={1720} y1={y0 + 20 + i * (h - 40) / 6} y2={y0 + 20 + i * (h - 40) / 6} stroke="rgba(160,200,255,0.06)" strokeWidth={2} />)}
        {fronts}
        {rings}
      </g>
      {posts.map((px, i) => (
        <g key={i}>
          <circle cx={px} cy={cy} r={17} fill="#0B1230" stroke="rgba(255,255,255,0.8)" strokeWidth={3} />
          <circle cx={px - 5} cy={cy - 5} r={5} fill="#FFFFFF" opacity={0.7} />
        </g>
      ))}
    </g>
  );
};
export const SceneE: React.FC = () => {
  const t = useT();
  const s0 = line("L07").start - 0.25;
  const short = cue("L07", "کوتاه");
  const long = cue("L07", "بلند");
  return (
    <AbsoluteFill>
      <Glass at={s0} style={{ left: 200, top: 150, width: 1520, height: 300 }} tint={C.blue} radius={30} />
      <Glass at={s0 + 0.15} style={{ left: 200, top: 480, width: 1520, height: 300 }} tint={C.red} radius={30} />
      <Layer>
        <Lane y0={150} h={300} t0={short - 0.6} spacing={44} color={C.blue} scatter t={t} show={enter(t, s0, 0.6)} />
        <Lane y0={480} h={300} t0={long - 0.6} spacing={260} color={C.red} scatter={false} t={t} show={enter(t, s0 + 0.15, 0.6)} />
      </Layer>
      <div style={{ position: "absolute", left: 210, top: 78, opacity: enter(t, line("L07").start) }}>
        <T size={44} weight={700} color={C.dim}>تشبیه: موج‌های آب و تیرک‌ها</T>
      </div>
      <Pill at={short} x={1720} y={118} size={32} color={C.blue} anchor="right">موجِ کوتاه</Pill>
      <Pill at={long} x={1720} y={812} size={32} color={C.red} anchor="right">موجِ بلند</Pill>
      <Pill at={cue("L07", "پخش")} x={420} y={408} size={34} color={C.cyan}>پخش می‌شود</Pill>
      <Pill at={cue("L07", "گذرد")} x={420} y={738} size={34} color={C.amber}>می‌گذرد</Pill>
    </AbsoluteFill>
  );
};
export const bgE = (): BG => ({ day: 0.12, sunset: 0 });

/* ───────────── F · S08 / S10 — bar chart (shared, continuity) ───────────── */
const BARS = [
  { name: "قرمز", nm: "۷۰۰", v: 1, color: C.red, x: 1380 },
  { name: "زرد", nm: "۵۸۰", v: 2.1, color: C.yellow, x: 1150 },
  { name: "سبز", nm: "۵۳۰", v: 3, color: C.green, x: 920 },
  { name: "آبی", nm: "۴۵۰", v: 5.86, color: C.blue, x: 690 },
  { name: "بنفش", nm: "۴۰۰", v: 9.4, color: C.violet, x: 460 },
];
const BASE = 700, K = 52, BW = 130;
const Bars: React.FC<{ starts: number[]; focus?: number[]; dimP?: number; values?: number[]; showViolet: boolean; valueAt: number[] }> = ({ starts, focus, dimP = 0, showViolet, valueAt }) => {
  const t = useT();
  return (
    <>
      <Layer>
        <line x1={380} x2={1480} y1={BASE} y2={BASE} stroke="rgba(255,255,255,0.35)" strokeWidth={2} />
        {BARS.map((b, i) => {
          if (i === 4 && !showViolet) return null;
          const g = prog(t, starts[i], starts[i] + 0.9);
          const h = b.v * K * g;
          const dim = focus && !focus.includes(i) ? 1 - 0.6 * dimP : 1;
          return (
            <g key={i} opacity={dim}>
              <defs><linearGradient id={`bar${i}`} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={b.color} stopOpacity={0.95} /><stop offset="100%" stopColor={b.color} stopOpacity={0.35} /></linearGradient></defs><rect x={b.x - BW / 2} y={BASE - h} width={BW} height={h} rx={16} fill={`url(#bar${i})`} />
              <rect x={b.x - BW / 2} y={BASE - h} width={BW} height={h} rx={16} fill="none" stroke={b.color} strokeWidth={3} filter="url(#glow-s)" />
              <rect x={b.x - BW / 2 + 12} y={BASE - h + 8} width={18} height={Math.max(0, h - 16)} rx={9} fill="#FFFFFF" opacity={0.28} />
            </g>
          );
        })}
      </Layer>
      {BARS.map((b, i) => {
        if (i === 4 && !showViolet) return null;
        const p = enter(t, starts[i]);
        const dim = focus && !focus.includes(i) ? 1 - 0.6 * dimP : 1;
        const vp = enter(t, valueAt[i]);
        const shown = b.v === 1 ? "۱×" : i === 3 ? `≈ ${faDigits(Math.max(1, Math.round(mix(prog(t, valueAt[i], valueAt[i] + 0.8), 1, 6))))}×` : `${faDigits(Number.isInteger(b.v) ? b.v : b.v.toFixed(1)).replace(".", "٫")}×`;
        return (
          <React.Fragment key={i}>
            <div style={{ position: "absolute", left: b.x - 100, width: 200, top: BASE + 14, textAlign: "center", opacity: p * dim, fontFamily, direction: "rtl" }}>
              <div style={{ fontSize: 34, fontWeight: 800, color: b.color }}>{b.name}</div>
              <div style={{ fontSize: 22, fontWeight: 500, color: C.dim }}>{b.nm} نانومتر</div>
            </div>
            <div style={{ position: "absolute", left: b.x - 120, width: 240, top: BASE - b.v * K - (i === 3 ? 92 : 62), textAlign: "center", opacity: vp * dim, fontFamily, fontSize: i === 3 ? 62 : 36, fontWeight: 900, color: i === 3 ? C.cyan : C.text, textShadow: i === 3 ? `0 0 30px ${C.blue}` : undefined, direction: "ltr" }}>
              {shown}
            </div>
          </React.Fragment>
        );
      })}
    </>
  );
};
export const SceneF: React.FC = () => {
  const t = useT();
  const s0 = line("L08").start - 0.25;
  const g0 = cue("L08", "کوتاه");
  const six = cue("L08", "شش");
  const starts = [g0, g0 + 0.25, g0 + 0.5, g0 + 0.75, 999];
  return (
    <AbsoluteFill>
      <GhostStat text="۶×" p={enter(t, six, 1.1)} color={C.blue} left={-40} top={120} size={820} />
      <Glass at={s0} style={{ left: 330, top: 140, width: 1260, height: 680 }} />
      <Bars starts={starts} showViolet={false} focus={[0, 3]} dimP={enter(t, six, 0.6)} valueAt={[g0 + 0.6, g0 + 0.85, g0 + 1.1, six, 999]} />
      <div style={{ position: "absolute", right: 380, top: 170, opacity: enter(t, cue("L08", "پخش")) }}>
        <T size={40} weight={800} color={C.cyan}>موجِ کوتاه‌تر ← پخشِ بیشتر</T>
      </div>
      <div style={{ position: "absolute", left: 400, top: 176, opacity: enter(t, six + 0.6), fontFamily, fontSize: 34, color: C.dim, direction: "rtl" }}>
        {"شدتِ پخش ∝ \u20661/λ⁴\u2069"}
      </div>
    </AbsoluteFill>
  );
};
export const bgF = (): BG => ({ day: 0.12, sunset: 0 });

/* ───────────── G · S09 — AHA: blue from every corner of the sky ───────────── */
const PTS = Array.from({ length: 26 }).map((_, i) => ({ x: 260 + rnd(i * 3 + 1) * 1460, y: 110 + rnd(i * 5 + 2) * 430 }));
const EYE = { x: 420, y: 700 };
export const SceneG: React.FC = () => {
  const t = useT();
  const s0 = line("L09").start - 0.3;
  const out = prog(t, s0, cue("L09", "آسمان") + 0.8);
  const sc = mix(out, 2.6, 1);
  const corner = cue("L09", "گوشه");
  const blue = cue("L09", "آبی");
  const eyeT = cue("L09", "چشم");
  const focusPt = PTS[7];
  return (
    <AbsoluteFill style={{ transform: `perspective(1800px) rotateX(${mix(out, 32, 0)}deg) scale(${sc})`, transformOrigin: `${focusPt.x}px ${focusPt.y}px` }}>
      <GodRays id="g" x={2000} y={-120} angle={2.45} spread={0.6} n={6} color="#DFF3FF" intensity={0.6 * prog(t, cue("L09", "آسمان"), cue("L09", "رسد"))} />
      <Layer>
        <Ray a={[1990, 80]} b={[-40, 260]} p={1} width={6} opacity={0.75} head={false} />
        {PTS.map((p, i) => {
          const pop = enter(t, i === 7 ? s0 : corner + (i % 9) * 0.06, 0.4);
          return (
            <g key={i} opacity={pop}>
              <circle cx={p.x} cy={p.y} r={22} fill={C.blue} opacity={0.35} filter="url(#glow-m)" />
              <circle cx={p.x} cy={p.y} r={6} fill="#DDF4FF" />
              {Array.from({ length: 6 }).map((_, k) => {
                const a = (k / 6) * Math.PI * 2 + i;
                const r = 16 + 26 * prog(t, corner + (i % 9) * 0.06, corner + 0.8 + (i % 9) * 0.06);
                return <line key={k} x1={p.x + Math.cos(a) * 9} y1={p.y + Math.sin(a) * 9} x2={p.x + Math.cos(a) * r} y2={p.y + Math.sin(a) * r} stroke={C.cyan} strokeWidth={2.5} opacity={0.7} strokeLinecap="round" />;
              })}
            </g>
          );
        })}
        {PTS.map((p, i) => {
          const d = Math.hypot(p.x - EYE.x, p.y - EYE.y);
          const st = blue - 0.2 + (d / 1600) * 0.9;
          return <Ray key={`r${i}`} a={[p.x, p.y]} b={[EYE.x, EYE.y]} p={prog(t, st, st + 0.8)} color={C.blue} width={3} head={false} opacity={0.85} />;
        })}
        {/* ground */}
        <path d="M -1800 770 C -900 730, -300 760, -20 760 C 300 700, 600 720, 900 750 S 1500 720, 1940 745 C 2400 760, 3000 730, 3700 750 L 3700 1600 L -1800 1600 Z" fill="#050817" opacity={0.92} />
        <path d="M -20 760 C 300 700, 600 720, 900 750 S 1500 720, 1940 745" stroke="rgba(127,232,255,0.35)" strokeWidth={2} fill="none" />
        <Eye x={EYE.x} y={EYE.y} s={58} glow={enter(t, eyeT, 0.6)} />
        <Burst x={EYE.x} y={EYE.y} at={eyeT} n={30} color={C.cyan} dist={200} />
      </Layer>
      <Pill at={eyeT + 0.2} x={1300} y={660} size={44} color={C.blue}>نورِ آبی از همه طرف ← چشمِ ما</Pill>
    </AbsoluteFill>
  );
};
export const bgG = (t: number): BG => ({ day: mix(prog(t, cue("L09", "آسمان"), cue("L09", "رسد") + 0.5), 0.12, 0.9), sunset: 0 });

/* ───────────── H · S10–S11 — but why not violet? ───────────── */
const Curve: React.FC<{ x0: number; y0: number; w: number; h: number; f: (u: number) => number; p: number; marks: { u: number; label: string; color: string; at: number }[] }> = ({ x0, y0, w, h, f, p, marks }) => {
  const t = useT();
  const pts: string[] = [];
  for (let i = 0; i <= 80; i++) { const u = i / 80; pts.push(`${(x0 + u * w).toFixed(1)},${(y0 + h - f(u) * h).toFixed(1)}`); }
  const cut = Math.max(0, Math.min(80, Math.round(p * 80)));
  const area = pts.slice(0, cut + 1).join(" ") + (cut > 0 ? ` ${(x0 + (cut / 80) * w).toFixed(1)},${y0 + h} ${x0},${y0 + h}` : "");
  const tipU = Math.min(1, p), tipX = x0 + tipU * w, tipY = y0 + h - f(tipU) * h;
  return (
    <g>
      {/* frame-data-chart-nyt: 3 hairline gridlines only */}
      {[0.25, 0.5, 0.75].map((k) => <line key={k} x1={x0} x2={x0 + w} y1={y0 + h - k * h} y2={y0 + h - k * h} stroke="#FFFFFF" strokeWidth={0.8} opacity={0.22 * Math.min(1, p * 3)} />)}
      {cut > 0 && <polygon points={area} fill="#FFFFFF" opacity={0.07} />}
      {SPECTRUM.map((s, i) => <rect key={i} x={x0 + (i / 7) * w} y={y0 + h + 10} width={w / 7 + 1} height={14} fill={s.color} opacity={0.9} />)}
      <polyline points={pts.join(" ")} fill="none" stroke="#FFFFFF" strokeWidth={5} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} strokeLinecap="round" filter="url(#glow-s)" />
      {/* frame-nyt-graph: a dot rides the tip while the line draws */}
      {p > 0.01 && p < 0.999 && <g><circle cx={tipX} cy={tipY} r={22} fill="#FFFFFF" opacity={0.18} /><circle cx={tipX} cy={tipY} r={8} fill="#FFFFFF" /></g>}
      {marks.map((m, i) => {
        const a = enter(t, m.at);
        const x = x0 + m.u * w, y = y0 + h - f(m.u) * h;
        return (
          <g key={i} opacity={a}>
            <line x1={x} x2={x} y1={y} y2={y0 + h + 8} stroke={m.color} strokeWidth={3} strokeDasharray="5 6" />
            <circle cx={x} cy={y} r={13} fill={m.color} filter="url(#glow-s)" />
          </g>
        );
      })}
    </g>
  );
};
export const SceneH: React.FC = () => {
  const t = useT();
  const s0 = line("L10").start - 0.25;
  const vio = cue("L10", "بنفش");
  const l11 = line("L11").start;
  const out = exit(t, l11 - 0.3, 0.5);
  const sunT = cue("L11", "خورشید");
  const eyeT = cue("L11", "چشم");
  const eyeCard = Math.min(eyeT - 0.2, sunT + 0.9);
  const sunF = (u: number) => 0.22 + 0.7 * Math.sin(Math.min(1, u / 0.62) * Math.PI / 2) - 0.12 * Math.pow(Math.max(0, u - 0.62) / 0.38, 1.4);
  const eyeF = (u: number) => Math.exp(-Math.pow((u - 0.52) / 0.2, 2));
  return (
    <AbsoluteFill>
      <div style={{ opacity: out }}>
        <Glass at={s0} style={{ left: 330, top: 140, width: 1260, height: 680 }} />
        <Bars starts={[s0 - 5, s0 - 5, s0 - 5, s0 - 5, vio]} showViolet focus={[3, 4]} dimP={enter(t, vio)} valueAt={[s0, s0, s0, s0, vio + 0.6]} />
        <div style={{ position: "absolute", right: 400, top: 150, opacity: enter(t, cue("L10", "چرا"), 0.5), transform: `scale(${mix(enter(t, cue("L10", "چرا"), 0.5), 0.6, 1)})`, fontFamily, fontSize: 96, fontWeight: 900, color: C.violet, direction: "rtl", textShadow: `0 0 50px ${C.violet}` }}>پس چرا بنفش نه؟</div>
      </div>
      {/* L11: two reasons */}
      <Glass at={sunT - 0.2} tint={C.amber} style={{ left: 1000, top: 170, width: 700, height: 600 }} />
      <Glass at={eyeCard} tint={C.blue} style={{ left: 220, top: 170, width: 700, height: 600 }} />
      <Layer>
        <g opacity={enter(t, sunT - 0.2)}>
          <Sun x={1110} y={248} r={24} />
          <Curve x0={1060} y0={330} w={580} h={300} f={sunF} p={prog(t, sunT, sunT + 1.0)} marks={[{ u: 0.07, label: "", color: C.violet, at: cue("L11", "کمتری") }]} />
        </g>
        <g opacity={enter(t, eyeCard)}>
          <Eye x={320} y={248} s={36} glow={0.6} />
          <Curve x0={280} y0={330} w={580} h={300} f={eyeF} p={prog(t, eyeT, eyeT + 1.0)} marks={[{ u: 0.07, label: "", color: C.violet, at: cue("L11", "حساس") }, { u: 0.3, label: "", color: C.blue, at: cue("L11", "حساس") + 0.2 }]} />
        </g>
      </Layer>
      <div style={{ position: "absolute", right: 280, top: 200, opacity: enter(t, sunT) }}><T size={46} weight={800}>تابشِ خورشید</T></div>
      <div style={{ position: "absolute", right: 1060, top: 200, opacity: enter(t, eyeCard + 0.2) }}><T size={46} weight={800}>حساسیتِ چشم</T></div>
      <Pill at={cue("L11", "کمتری")} x={1350} y={715} size={32} color={C.violet}>بنفشِ کمتر</Pill>
      <Pill at={cue("L11", "حساس") + 0.2} x={570} y={715} size={32} color={C.blue}>آبی ↑ · بنفش ↓</Pill>
    </AbsoluteFill>
  );
};
export const bgH = (): BG => ({ day: 0.25, sunset: 0 });

/* ───────────── I · S12 — sunset: the long path ───────────── */
export const SceneI: React.FC = () => {
  const t = useT();
  const s0 = line("L12").start - 0.25;
  const set = prog(t, cue("L12", "غروب"), cue("L12", "طولانی"));
  const longP = prog(t, cue("L12", "طولانی"), cue("L12", "طولانی") + 1.2);
  const scat = cue("L12", "پخش");
  const red = cue("L12", "سرخ");
  const ER = 1500, ECX = 960, ECY = 700 + ER;
  const OBS = { x: 960, y: 700 };
  const sunX = mix(set, 960, 1830), sunY = mix(set, 150, 560);
  const noonOp = 1 - prog(t, cue("L12", "غروب"), cue("L12", "غروب") + 0.8);
  const sunTint = set > 0.6 ? "#FF9A55" : undefined;
  const A: [number, number] = [1800, 585];
  const grad = prog(t, scat, red + 0.4);
  return (
    <AbsoluteFill>
      <Layer>
        <defs>
          <linearGradient id="longRay" x1="1" y1="0" x2="0" y2="0">
            <stop offset="0%" stopColor="#FFFFFF" />
            <stop offset={`${mix(grad, 100, 35)}%`} stopColor={mix(grad, 0, 1) > 0.5 ? C.amber : "#FFFFFF"} />
            <stop offset="100%" stopColor={grad > 0.3 ? C.red : "#FFFFFF"} />
          </linearGradient>
        </defs>
      </Layer>
      <Clouds id="i" sunX={sunX} sunY={sunY} base={["#4a2f6b", "#b2506a"]} light="#FFB070" opacity={0.85 * prog(t, cue("L12", "غروب"), cue("L12", "طولانی") + 0.5)} />
      <GodRays id="i" x={sunX} y={sunY} angle={Math.atan2(OBS.y - sunY, OBS.x - sunX)} spread={0.55} n={5} color="#FFC48A" intensity={0.8 * set} />
      <LightLeak env={0.75 * set} warm x={86} y={48} />
      <Layer>
        {/* atmosphere + earth */}
        <circle cx={ECX} cy={ECY} r={ER + 300} fill="rgba(79,195,255,0.10)" stroke="rgba(127,232,255,0.35)" strokeWidth={2} />
        <circle cx={ECX} cy={ECY} r={ER} fill="#050817" stroke="rgba(127,232,255,0.5)" strokeWidth={3} />
        <Sun x={sunX} y={sunY} r={46} tint={sunTint} />
        {/* noon: short path */}
        <g opacity={noonOp}>
          <Ray a={[960, 200]} b={[OBS.x, OBS.y - 6]} p={prog(t, s0, s0 + 0.5)} width={7} head={false} />
        </g>
        {/* sunset: long path through the air */}
        {longP > 0 && (
          <g>
            <line x1={A[0]} y1={A[1]} x2={mix(longP, A[0], OBS.x)} y2={mix(longP, A[1], OBS.y - 6)} stroke="url(#longRay)" strokeWidth={30} opacity={0.3} filter="url(#glow-l)" />
            <line x1={A[0]} y1={A[1]} x2={mix(longP, A[0], OBS.x)} y2={mix(longP, A[1], OBS.y - 6)} stroke="url(#longRay)" strokeWidth={9} strokeLinecap="round" />
          </g>
        )}
        {Array.from({ length: 34 }).map((_, i) => {
          const st = scat + (i % 12) * 0.09;
          if (t < st) return null;
          const u = rnd(i + 40);
          const bx = mix(u, A[0], OBS.x), by = mix(u, A[1], OBS.y - 6);
          const d = (t - st) * 120;
          const a = -Math.PI / 2 + (rnd(i + 90) - 0.5) * 2.2;
          return <circle key={i} cx={bx + Math.cos(a) * d} cy={by + Math.sin(a) * d} r={5} fill={C.blue} opacity={Math.max(0, 1 - d / 260)} filter="url(#glow-s)" />;
        })}
        <circle cx={OBS.x} cy={OBS.y} r={12} fill="#FFFFFF" />
        <circle cx={OBS.x} cy={OBS.y} r={40} fill={C.red} opacity={0.5 * enter(t, red, 0.8)} filter="url(#glow-l)" />
      </Layer>
      <div style={{ opacity: noonOp }}><Pill at={s0 + 0.1} x={700} y={330} size={32}>ظهر: مسیرِ کوتاه</Pill></div>
      <Pill at={cue("L12", "طولانی")} x={1420} y={470} size={36} color={C.amber}>غروب: مسیرِ بلند در هوا</Pill>
      <Pill at={scat + 0.3} x={1280} y={330} size={32} color={C.blue}>آبی در راه پخش می‌شود</Pill>
      <Pill at={red} x={560} y={600} size={36} color={C.red}>نارنجی و سرخ می‌رسند</Pill>
    </AbsoluteFill>
  );
};
export const bgI = (t: number): BG => ({ day: 0.2 * (1 - prog(t, line("L12").start, cue("L12", "طولانی"))), sunset: prog(t, line("L12").start + 0.3, cue("L12", "سرخ") + 0.5) });

/* ───────────── J · S13–S14 — recap chain + review question ───────────── */
const CHIPS = [
  { label: "نورِ سفید", key: "نور", color: "#FFFFFF", x: 1530 },
  { label: "مولکول‌های ریز", key: "مولکول", color: "#BFD0FF", x: 1130 },
  { label: "پخشِ بیشترِ موجِ کوتاه", key: "پخش", color: C.blue, x: 730 },
  { label: "آسمانِ آبی", key: "آسمان", color: C.cyan, x: 330 },
];
export const SceneJ: React.FC = () => {
  const t = useT();
  const q = line("L13").end + 0.6;
  const shrink = prog(t, q, q + 0.8);
  const endAt = q + 4.0;
  const endOut = exit(t, endAt - 0.4, 0.5);
  return (
    <AbsoluteFill>
     <AbsoluteFill style={{ opacity: endOut }}>
      <div style={{ position: "absolute", inset: 0, transform: `translateY(${mix(shrink, 0, -170)}px) scale(${mix(shrink, 1, 0.8)})`, opacity: mix(shrink, 1, 0.4), transformOrigin: "960px 200px" }}>
        {CHIPS.map((c, i) => {
          const at = cue("L13", c.key);
          return (
            <Glass key={i} at={at} flip tint={c.color} style={{ left: c.x - 165, top: 290, width: 330, height: 280, background: "linear-gradient(135deg, rgba(8,20,60,0.55), rgba(8,20,60,0.35))" }}>
              <svg width={330} height={170} style={{ position: "absolute", top: 10 }}>
                {i === 0 && <g><circle cx={240} cy={70} r={30} fill="url(#sunCore)" filter="url(#glow-m)" /><line x1={215} y1={88} x2={70} y2={140} stroke="#FFF" strokeWidth={7} strokeLinecap="round" filter="url(#glow-s)" /></g>}
                {i === 1 && <g>{[[110, 70], [190, 110], [240, 60], [150, 130]].map(([x, y], k) => <Molecule key={k} x={x} y={y} s={13} seed={k} />)}</g>}
                {i === 2 && <g>{Array.from({ length: 12 }).map((_, k) => { const a = (k / 12) * Math.PI * 2; return <line key={k} x1={165 + Math.cos(a) * 14} y1={90 + Math.sin(a) * 14} x2={165 + Math.cos(a) * 70} y2={90 + Math.sin(a) * 70} stroke={C.blue} strokeWidth={5} strokeLinecap="round" filter="url(#glow-s)" />; })}<circle cx={165} cy={90} r={12} fill="#DDF4FF" /></g>}
                {i === 3 && <g><rect x={65} y={25} width={200} height={130} rx={22} fill="url(#skyChip)" /><defs><linearGradient id="skyChip" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#0B47A8" /><stop offset="100%" stopColor="#7CC8FF" /></linearGradient></defs><circle cx={230} cy={55} r={16} fill="#FFF6D8" filter="url(#glow-s)" /></g>}
              </svg>
              <div style={{ position: "absolute", bottom: 26, width: "100%", textAlign: "center", fontFamily, fontWeight: 800, fontSize: i === 2 ? 30 : 38, color: C.text, direction: "rtl", textShadow: "0 2px 12px rgba(0,10,40,0.6)" }}>{c.label}</div>
            </Glass>
          );
        })}
        <Layer>
          {CHIPS.slice(1).map((c, i) => {
            const at = cue("L13", c.key) - 0.1;
            const x0 = CHIPS[i].x - 175, x1 = c.x + 180;
            const p = prog(t, at, at + 0.45);
            return (
              <g key={i} opacity={p > 0 ? 1 : 0}>
                <line x1={x0} y1={430} x2={mix(p, x0, x1)} y2={430} stroke="#FFFFFF" strokeWidth={5} strokeLinecap="round" filter="url(#glow-s)" />
                {p > 0.95 && <path d={`M ${x1 + 16} 416 L ${x1} 430 L ${x1 + 16} 444`} stroke="#FFFFFF" strokeWidth={5} fill="none" strokeLinecap="round" strokeLinejoin="round" />}
              </g>
            );
          })}
        </Layer>
      </div>
      {/* S14 review question */}
      <Glass at={q + 0.4} tint={C.amber} style={{ left: 260, top: 470, width: 1400, height: 300, background: "linear-gradient(135deg, rgba(8,20,60,0.62), rgba(8,20,60,0.42))" }}>
        <div style={{ position: "absolute", top: 40, width: "100%", textAlign: "center", fontFamily, fontSize: 34, fontWeight: 700, color: C.amber, direction: "rtl" }}>پرسشِ مرور</div>
        <div style={{ position: "absolute", top: 110, width: "100%", textAlign: "center", fontFamily, fontSize: 60, fontWeight: 800, color: C.text, direction: "rtl" }}>چرا خورشیدِ ظهر سفیدتر از خورشیدِ غروب است؟</div>
      </Glass>
     </AbsoluteFill>
      <EndCard at={endAt} />
    </AbsoluteFill>
  );
};

/* end card: kinetic lock-up — words fly together from wide spacing, ray draws under the logo */
const EndCard: React.FC<{ at: number }> = ({ at }) => {
  const t = useT();
  if (t < at - 0.1) return null;
  const p = enter(t, at, 0.9);
  const gap = mix(p, 260, 26);
  const words = ["کتاب", "به", "ویدیو"];
  const sh = prog(t, at + 1.6, at + 3.4);
  const glow = enter(t, at + 1.1, 0.8);
  return (
    <AbsoluteFill>
      <Layer>
        <Ray a={[1500, 600]} b={[420, 600]} p={prog(t, at + 0.5, at + 1.3)} width={5} />
        <Burst x={960} y={420} at={at + 0.85} n={34} color="#FFF6D8" dist={320} />
        {/* frame-logo-outro: prism + 7 spectrum slivers fly in and assemble (overshoot, 0.08s stagger) */}
        <g transform="translate(1010 250)" style={{ filter: `drop-shadow(0 0 ${32 * glow}px rgba(90,200,250,0.6))` }}>
          {SPECTRUM.map((c, i) => {
            const k = Math.min(1, Math.max(0, (t - at - 0.2 - i * 0.08) / 1.0));
            const e = k === 0 ? 0 : 1 + 2.56 * Math.pow(k - 1, 3) + 1.56 * Math.pow(k - 1, 2);
            const ang = Math.PI - 0.32 + i * 0.105;
            return (
              <g key={i} opacity={Math.min(1, k * 2)} transform={`translate(${(1 - e) * (i % 2 ? 60 : -60)} ${(1 - e) * (i - 3) * 30}) scale(${mix(e, 1.4, 1)})`}>
                <line x1={-30} y1={4} x2={-30 + Math.cos(ang) * 150} y2={4 + Math.sin(ang) * 150} stroke={c.color} strokeWidth={6} strokeLinecap="round" />
              </g>
            );
          })}
          <polygon points="0,-46 42,30 -42,30" fill="url(#prismFill)" stroke="rgba(255,255,255,0.85)" strokeWidth={2.5} opacity={enter(t, at + 0.1, 0.6)} transform={`scale(${mix(enter(t, at + 0.1, 0.6), 1.4, 1)})`} />
        </g>
      </Layer>
      <div style={{ position: "absolute", top: 360, left: 0, right: 0, display: "flex", flexDirection: "row", direction: "rtl", justifyContent: "center", gap }}>
        {words.map((w, i) => (
          <span key={i} style={{ fontFamily, fontSize: 130, fontWeight: 900, color: i === 2 ? C.blue : C.text, opacity: p, filter: `blur(${mix(p, 14, 0)}px)`, textShadow: i === 2 ? `0 0 40px ${C.blue}` : "0 10px 40px rgba(0,0,0,0.5)" }}>{w}</span>
        ))}
      </div>
      {/* frame-logo-outro shimmer: a light band sweeps through the lock-up once */}
      {sh > 0 && sh < 1 && (
        <div style={{ position: "absolute", top: 360, left: 0, right: 0, display: "flex", flexDirection: "row", direction: "rtl", justifyContent: "center", gap, pointerEvents: "none" }}>
          {words.map((w, i) => (
            <span key={i} style={{ fontFamily, fontSize: 130, fontWeight: 900, color: "transparent", backgroundImage: "linear-gradient(120deg, transparent 30%, rgba(255,255,255,0.75) 50%, transparent 70%)", backgroundSize: "300% 100%", backgroundPosition: `${mix(sh, 100, 0)}% 0`, WebkitBackgroundClip: "text", backgroundClip: "text" }}>{w}</span>
          ))}
        </div>
      )}
      <div style={{ position: "absolute", top: 640, width: "100%", textAlign: "center", fontFamily, fontSize: 40, fontWeight: 600, color: C.dim, direction: "rtl", opacity: enter(t, at + 1.1) }}>
        فصل ۱ · رنگِ آسمان
      </div>
    </AbsoluteFill>
  );
};
export const bgJ = (t: number): BG => ({ day: mix(prog(t, cue("L13", "آسمان") - 0.3, cue("L13", "آسمان") + 0.8), 0.3, 0.9), sunset: 0 });

/* ───────────── lower-thirds: episode tag (top-left, subtitle band stays free) ───────────── */
export const ChapterTag: React.FC = () => {
  const t = useT();
  const at = line("L02").end + 0.3;
  const p = enter(t, at, 0.6);
  const out = exit(t, at + 4.2, 0.5);
  const bar = prog(t, at, at + 0.5);
  if (t < at || t > at + 5) return null;
  return (
    <div style={{ position: "absolute", left: 64, top: 70, opacity: out, display: "flex", flexDirection: "row", alignItems: "stretch", gap: 14 }}>
      <div style={{ width: 6, borderRadius: 3, background: C.blue, boxShadow: `0 0 16px ${C.blue}`, transform: `scaleY(${bar})`, transformOrigin: "top" }} />
      <div style={{ overflow: "hidden" }}>
        <div style={{ transform: `translateX(${mix(p, -110, 0)}%)`, fontFamily, direction: "rtl" }}>
          <div style={{ fontSize: 26, fontWeight: 600, color: C.dim }}>کتاب به ویدیو · فصل ۱ · قسمت ۱</div>
          <div style={{ fontSize: 40, fontWeight: 900, color: C.text }}>رنگِ آسمان</div>
        </div>
      </div>
    </div>
  );
};
