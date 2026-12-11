import React from "react";
import { AbsoluteFill, Audio, Easing, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Backdrop } from "./components/Backdrop";
import { Defs } from "./components/gfx";
import { LightLeak } from "./components/fx";
import { Subtitles } from "./components/Subtitles";
import { FPS, TL, shot, mix, lin } from "./lib";
import { C, fontFamily } from "./theme";
import * as S from "./scenes/scenes";
import sfx from "./sfx.json";

type TrType = "cut" | "fade" | "iris" | "whip" | "zoom" | "flash" | "rack" | "leak";
type SceneDef = {
  id: string; shots: string[]; C: React.FC; bg: (t: number) => S.BG; push?: boolean;
  inT: TrType; origin?: [number, number];
  skills: { s: string; d: string }[];
};

const ALWAYS = [
  { s: "glisse + glassmorphism", d: "شیشهٔ مایع: شکستِ نور در لبه + حلقهٔ نورِ رو به منبع" },
  { s: "karaoke-captions", d: "زیرنویس: واژهٔ گفته‌شده روشن، رنگ = معنا" },
  { s: "remotion-official-best-practices", d: "موتور ساخت، فریم‌به‌فریم و قطعی" },
  { s: "caption-animation", d: "زیرنویس بزرگ پایین از زمان کلمه‌ها" },
  { s: "filmguard", d: "تداوم: نور همیشه از راست، رنگ = معنا" },
];

/** scene groups = camera set-ups from 04_shotlist_E01.md; inT = transition family into the scene */
export const SCENES: SceneDef[] = [
  { id: "A", shots: ["S01", "S02"], C: S.SceneA, bg: S.bgA, inT: "cut", skills: [
    { s: "motion-art-direction", d: "موتیف پرتو نور · یک قهرمان در قاب" },
    { s: "huashu-art-motion (shinkai)", d: "پرتوهای نور در هوا (god rays) از خورشید" },
    { s: "vfx-text-cursor", d: "لبهٔ رنگیِ آبی/کهربایی روی واژهٔ تازه، ۰٫۲۵ ثانیه" },
    { s: "kinetic-typography", d: "ورود واژه‌به‌واژه با ماسک و بلور + برقِ روی «آبی»" },
    { s: "motion-video-director §11", d: "پارالاکس ۲.۵‌بعدی آسمان و دوربین شناور" },
    { s: "lower-thirds", d: "برچسب قسمت با ورود ماسکی" },
  ] },
  { id: "B", shots: ["S03"], C: S.SceneB, bg: S.bgB, inT: "iris", origin: [980, 420], skills: [
    { s: "motion-video-director §6", d: "گذار iris: آشکارسازی دایره‌ای از منشور" },
    { s: "motion-art-direction", d: "stagger ثابت ۷۰ms برای طیف" },
    { s: "motion-video-director §5", d: "انفجار ذرات روی لحظهٔ تجزیه" },
    { s: "animation-principles", d: "برچسب‌ها با فنر و overshoot کوچک" },
  ] },
  { id: "C", shots: ["S04"], C: S.SceneC, bg: S.bgC, inT: "whip", skills: [
    { s: "motion-video-director §6", d: "whip pan با motion blur جهت‌دار" },
    { s: "glassmorphism", d: "کارت شیشه‌ای: ورود سه‌بعدی + برق سطح" },
    { s: "diagram-animation", d: "نمایش تدریجی موج‌ها و خط‌کش طول‌موج" },
  ] },
  { id: "D", shots: ["S05", "S06"], C: S.SceneD, bg: S.bgD, push: false, inT: "zoom", origin: [960, 420], skills: [
    { s: "motion-video-director §6", d: "zoom-through به درون ذره‌بین" },
    { s: "camera-lens-and-movement", d: "push-in پیوسته روی مولکول" },
    { s: "diagram-animation", d: "focus + context: مولکول اصلی روشن، بقیه کم‌رنگ" },
    { s: "motion-video-director §5", d: "پاشش ۱۸ پرتو و موج‌های حلقوی" },
  ] },
  { id: "E", shots: ["S07"], C: S.SceneE, bg: S.bgE, inT: "rack", skills: [
    { s: "bang-motion", d: "گذار rack-focus: صحنهٔ قبل محو و دور، صحنهٔ تازه تیز" },
    { s: "explainer-video", d: "یک تشبیه برای کل قسمت: موج آب و تیرک" },
    { s: "diagram-animation", d: "جبهه‌های موج روان و حلقه‌های پخش" },
    { s: "glassmorphism", d: "دو مسیر شیشه‌ای با رنگ معنادار" },
  ] },
  { id: "F", shots: ["S08"], C: S.SceneF, bg: S.bgF, inT: "zoom", origin: [960, 500], skills: [
    { s: "chart-animation", d: "رشد میله‌ها با فنر، شمارش ۱→۶" },
    { s: "frame-pentagram-stat", d: "عدد شبحِ غول‌پیکر «۶×» پشتِ نمودار" },
    { s: "diagram-animation", d: "focus + context روی آبی و قرمز" },
    { s: "kinetic-typography", d: "فرمول و عنوان با ورود نرم" },
  ] },
  { id: "G", shots: ["S09"], C: S.SceneG, bg: S.bgG, push: false, inT: "flash", skills: [
    { s: "motion-art-direction", d: "تنها لحظهٔ «وای» قسمت" },
    { s: "huashu-art-motion (shinkai)", d: "پرتوهای نور در آسمانِ روز" },
    { s: "motion-video-director §11", d: "۲.۵‌بعدی: صفحهٔ آسمان کج و صاف می‌شود" },
    { s: "camera-lens-and-movement", d: "pull-out بزرگ ۲.۶× → ۱×" },
    { s: "motion-video-director §5", d: "فلاش نور + انفجار ذره روی چشم" },
  ] },
  { id: "H", shots: ["S10", "S11"], C: S.SceneH, bg: S.bgH, inT: "rack", skills: [
    { s: "frame-nyt-graph", d: "نقطهٔ سوار بر سرِ منحنی + سطحِ کم‌رنگ زیر آن" },
    { s: "frame-data-chart-nyt", d: "فقط سه خطِ راهنمای مویی" },
    { s: "chart-animation", d: "بازگشت همان نمودار (تداوم) + میلهٔ بنفش" },
    { s: "glassmorphism", d: "دو کارت با ورود سه‌بعدی" },
    { s: "diagram-animation", d: "منحنی‌ها با draw-on و نشانگرها" },
  ] },
  { id: "I", shots: ["S12"], C: S.SceneI, bg: S.bgI, inT: "leak", origin: [960, 150], skills: [
    { s: "frame-light-leak-cinema", d: "گذار با نشتِ نورِ گرم + نشتِ نورِ غروب" },
    { s: "huashu-art-motion (shinkai)", d: "ابرهای سینمایی با نورِ سمتِ خورشید + god rays" },
    { s: "motion-video-director §8", d: "گرید رنگی غروب و تغییر رنگ پرتو" },
    { s: "motion-video-director §5", d: "جدا شدن ذرات آبی از مسیر" },
  ] },
  { id: "J", shots: ["S13", "S14"], C: S.SceneJ, bg: S.bgJ, inT: "zoom", origin: [960, 430], skills: [
    { s: "diagram-animation", d: "زنجیرهٔ جمع‌بندی: گره ← یال" },
    { s: "motion-video-director §14", d: "چرخش سه‌بعدی کارت‌ها (Y-flip)" },
    { s: "frame-logo-outro", d: "کارت پایانی: سرهم شدنِ منشور و طیف + برقِ عنوان" },
  ] },
];

const WIN: Record<TrType, number> = { cut: 0.05, fade: 0.4, iris: 0.8, whip: 0.55, zoom: 0.7, flash: 0.5, rack: 0.8, leak: 1.0 };
const easeIO = Easing.bezier(0.65, 0, 0.35, 1);
const range = (s: SceneDef) => ({ from: shot(s.shots[0]).from, to: shot(s.shots[s.shots.length - 1]).to });

const SECTIONS = [
  { name: "پرسش", shot: "S01" },
  { name: "نور و رنگ", shot: "S03" },
  { name: "هوا و پراکندگی", shot: "S05" },
  { name: "چرا آبی بیشتر", shot: "S07" },
  { name: "لحظهٔ آها", shot: "S09" },
  { name: "بنفش و غروب", shot: "S10" },
  { name: "جمع‌بندی", shot: "S13" },
];

const Progress: React.FC<{ t: number }> = ({ t }) => {
  const total = TL.duration;
  const idx = SECTIONS.reduce((a, s, i) => (t >= shot(s.shot).from ? i : a), 0);
  const cur = SECTIONS[idx];
  const since = t - shot(cur.shot).from;
  const a = interpolate(since, [0, 0.5], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const appear = lin(t, 0.3, 1.2);
  return (
    <div style={{ position: "absolute", left: 64, right: 64, top: 30, opacity: appear * 0.9 }}>
      <div style={{ position: "relative", height: 4, borderRadius: 4, background: "rgba(255,255,255,0.12)", direction: "rtl" }}>
        <div style={{ position: "absolute", right: 0, top: 0, bottom: 0, width: `${(t / total) * 100}%`, borderRadius: 4, background: `linear-gradient(270deg, #FFFFFF, ${C.blue})`, boxShadow: `0 0 12px ${C.blue}` }} />
        {SECTIONS.slice(1).map((s, i) => (
          <div key={i} style={{ position: "absolute", right: `${(shot(s.shot).from / total) * 100}%`, top: -3, width: 2, height: 10, background: "rgba(255,255,255,0.5)" }} />
        ))}
      </div>
      <div style={{ position: "absolute", right: 0, top: 14, fontFamily, fontSize: 24, fontWeight: 600, color: "rgba(245,243,238,0.75)", direction: "rtl", opacity: a, transform: `translateY(${mix(a, 8, 0)}px)` }}>
        {cur.name}
      </div>
    </div>
  );
};

const BreakdownPanel: React.FC<{ s: SceneDef; t: number }> = ({ s, t }) => {
  const r = range(s);
  const a = Math.min(lin(t, r.from, r.from + 0.4), 1 - lin(t, r.to - 0.2, r.to + 0.2));
  return (
    <div style={{ position: "absolute", left: 40, top: 74, width: 600, opacity: a, fontFamily, direction: "rtl", background: "rgba(3,6,18,0.78)", border: "1px solid rgba(255,214,102,0.5)", borderRadius: 18, padding: "16px 22px", boxShadow: "0 10px 30px rgba(0,0,0,0.4)" }}>
      <div style={{ fontSize: 22, color: "#FFD666", fontWeight: 800, marginBottom: 8 }}>صحنهٔ {s.id} · شات‌های {s.shots.join("، ")} · گذار ورود: {s.inT}</div>
      {[...s.skills, ...ALWAYS].map((k, i) => (
        <div key={i} style={{ display: "flex", flexDirection: "row", gap: 10, alignItems: "baseline", fontSize: 19, lineHeight: 1.55, color: i < s.skills.length ? C.text : "rgba(245,243,238,0.55)" }}>
          <span style={{ direction: "ltr", fontFamily: "Consolas, monospace", fontSize: 16, color: i < s.skills.length ? C.cyan : "rgba(127,232,255,0.5)", minWidth: 0, whiteSpace: "nowrap" }}>{k.s}</span>
          <span>{k.d}</span>
        </div>
      ))}
    </div>
  );
};

export const Main: React.FC<{ breakdown?: boolean }> = ({ breakdown = false }) => {
  const t = useCurrentFrame() / FPS;
  // 2.5D floating camera (motion-video-director §11): content drifts, backdrop moves at 0.35× → parallax
  const camX = 16 * Math.sin(t * 0.21), camY = 9 * Math.cos(t * 0.17);
  let day = 0, sunset = 0, flash = 0, leak = 0;
  SCENES.forEach((s, i) => {
    const r = range(s);
    const w = i === 0 ? (t < r.to ? 1 : 0) : lin(t, r.from - 0.3, r.from + 0.5);
    const wEnd = i === SCENES.length - 1 ? 1 : 1 - lin(t, r.to - 0.3, r.to + 0.5);
    const k = Math.min(w, wEnd);
    if (k > 0) { const b = s.bg(t); day += b.day * k; sunset += b.sunset * k; }
    if (s.inT === "leak") { const p = lin(t, r.from - 0.6, r.from + 0.9); leak = Math.max(leak, Math.sin(Math.PI * p)); }
    if (s.inT === "flash") { const p = lin(t, r.from - 0.25, r.from + 0.45); flash = Math.max(flash, Math.pow(Math.sin(Math.PI * p), 2)); }
  });
  const active = SCENES.find((s) => { const r = range(s); return t >= r.from && t < r.to; }) ?? SCENES[SCENES.length - 1];
  return (
    <AbsoluteFill style={{ backgroundColor: "#060A1C" }}>
      <Defs />
      <Backdrop day={Math.min(1, day)} sunset={Math.min(1, sunset)} camX={camX} camY={camY} />
      {SCENES.map((s, i) => {
        const r = range(s);
        const wIn = WIN[s.inT];
        const next = SCENES[i + 1];
        const wOut = next ? WIN[next.inT] : 0.4;
        if (t < r.from - wIn / 2 || t > r.to + wOut / 2) return null;
        const pIn = easeIO(lin(t, r.from - wIn / 2, r.from + wIn / 2));
        const pOut = next ? easeIO(lin(t, r.to - wOut / 2, r.to + wOut / 2)) : 0;
        let opacity = 1, tx = 0, scale = 1, filter = "none";
        let clip: string | undefined;
        // entering
        if (pIn < 1 && i > 0) {
          if (s.inT === "fade" || s.inT === "flash") opacity *= pIn;
          if (s.inT === "whip") { tx += (1 - pIn) * 1500; const k = Math.round(5 * Math.sin(Math.PI * pIn)); if (k > 0) filter = `url(#mbx${k})`; }
          if (s.inT === "zoom") { scale *= mix(pIn, 0.72, 1); opacity *= pIn; const k = Math.round(4 * (1 - pIn)); if (k > 0) filter = `url(#mbz${k})`; }
          if (s.inT === "iris") { const o = s.origin ?? [960, 540]; clip = `circle(${pIn * 2300}px at ${o[0]}px ${o[1]}px)`; }
          if (s.inT === "rack") { opacity *= pIn; scale *= mix(pIn, 1.04, 1); }
          if (s.inT === "leak") opacity *= pIn;
        }
        // leaving (style set by the next scene's transition)
        if (pOut > 0 && next) {
          if (next.inT === "fade" || next.inT === "flash") opacity *= 1 - pOut;
          if (next.inT === "whip") { tx -= pOut * 1500; const k = Math.round(5 * Math.sin(Math.PI * pOut)); if (k > 0) filter = `url(#mbx${k})`; }
          if (next.inT === "zoom") { scale *= mix(pOut, 1, 1.6); opacity *= 1 - pOut; const k = Math.round(4 * pOut); if (k > 0) filter = `url(#mbz${k})`; }
          if (next.inT === "iris") { scale *= mix(pOut, 1, 0.94); opacity *= 1 - pOut * 0.6; }
          if (next.inT === "rack") { scale *= mix(pOut, 1, 0.9); opacity *= 1 - pOut; const k = Math.round(5 * pOut); if (k > 0) filter = `url(#mbz${k})`; }
          if (next.inT === "leak") opacity *= 1 - pOut;
        }
        const push = s.push === false ? 1 : mix(lin(t, r.from, r.to), 1, 1.03);
        const o = s.origin ?? [960, 454];
        return (
          <AbsoluteFill key={s.id} style={{ opacity, filter, clipPath: clip, transform: `translate(${tx + camX}px, ${camY}px) scale(${scale * push})`, transformOrigin: `${o[0]}px ${o[1]}px`, zIndex: pIn < 1 && s.inT === "iris" ? 2 : 1 }}>
            <s.C />
          </AbsoluteFill>
        );
      })}
      <AbsoluteFill style={{ zIndex: 5 }}><LightLeak env={leak} warm x={70} y={20} /></AbsoluteFill>
      {flash > 0.01 && <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 40%, #FFFFFF 0%, #CFEFFF 45%, rgba(79,195,255,0) 100%)", opacity: flash * 0.85, mixBlendMode: "screen", zIndex: 5 }} />}
      <AbsoluteFill style={{ zIndex: 6 }}>
        <Progress t={t} />
        <S.ChapterTag />
        <Subtitles />
        {breakdown && <BreakdownPanel s={active} t={t} />}
      </AbsoluteFill>
      {TL.audio && <Audio src={staticFile(TL.audio)} />}
      {(sfx as { file: string; at: number; volume: number }[]).map((x, i) => (
        <Sequence key={i} from={Math.max(0, Math.round(x.at * FPS))} durationInFrames={Math.round(3 * FPS)}>
          <Audio src={staticFile(x.file)} volume={x.volume} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
