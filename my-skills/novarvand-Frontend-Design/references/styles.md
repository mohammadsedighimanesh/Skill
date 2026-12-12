# فهرست سبک‌های طراحی

Show the owner the first two columns. Open one skill from the row. If it is not installed, use `design-it` or `design-style`, which cover most looks.

| سبک | مناسب برای | Skill to open | Watch out |
|---|---|---|---|
| **اپلی (HIG)** | محصول، اپ موبایل و دسکتاپ | `apple-design` to build the look; `apple-hig-design` to review against Apple's guidelines | no SF Pro as a web font, no Apple pictures |
| **Liquid Glass (شیشهٔ مایع اپل)** | نوار، منو، کنترل شناور | `apple-liquid-glass` | glass for controls over content, not for the content itself |
| **شیشه‌ای (Glassmorphism)** | داشبورد، لندینگ، کارت | `design-it` → glassmorphism; `web-animation-skills:glassmorphism` | needs a rich background; give a solid fallback and honour `prefers-reduced-transparency` |
| **Material Design 3 و Expressive** | اندروید، وب گوگلی | `material-design-3` | use its colour roles, do not mix with Apple controls |
| **مینیمال** | ابزار، شرکت، نمونه‌کار | `taste-minimalist-skill` | empty is not minimal: type and spacing carry it |
| **نرم و لطیف** | سلامت، کودک، سبک زندگی | `taste-soft-skill` | contrast gets too low easily |
| **بروتالیست / نئوبروتالیست** | برند جسور، رویداد، استارتاپ | `taste-brutalist-skill`; `design-it` → neo-brutalism | thick lines need strict alignment |
| **نئومورفیسم** | کنترل، ابزار صوتی | `design-it` → neumorphism | weak contrast: add a line or text for state |
| **کلی (Claymorphism)** | کودک، بازی، آموزش | `design-it` → claymorphism | one soft light direction |
| **بنتو (Bento)** | معرفی ویژگی‌ها، داشبورد | `design-it` → bento-ui | cells differ in importance, so differ in size |
| **سوئیسی / ادیتوریال** | مجله، مقاله، موزه | `design-it` → swiss-design, editorial-design | Persian needs its own type scale |
| **داشبورد و داده‌محور** | مدیریت، مالی | `design-it` → dashboard-design, data-dense-design | numbers aligned, colour only for meaning |
| **تاریک، سایبرپانک، علمی‌تخیلی** | بازی، امنیت، هوش مصنوعی | `design-it` → cyberpunk-ui, dark-mode, sci-fi-interface | glow only on the active item |
| **رترو، Y2K، ویپرویو** | موسیقی، مد، کمپین | `design-it` → retro-design, y2k-design, vaporwave | limit to accent parts in long use |
| **آرورا، گرادیان، هولوگرافیک** | لندینگ، هوش مصنوعی | `design-it` → aurora-ui, gradient-design, holographic-ui | keep text on a calm plate |
| **سه‌بعدی و فضایی** | محصول، نمایشگاه | `design-it` → 3d-ui, spatial-design; `threejs-fundamentals` | give a still fallback on weak phones |
| **نمی‌دانم، پیشنهاد بده** | هر چیزی | `uupm-ui-ux-pro-max` or `design-style` (compares several looks) | choose one at the end |

## Glass recipe for the web

```css
.glass{
  background: color-mix(in srgb, var(--surface) 55%, transparent);
  -webkit-backdrop-filter: blur(24px) saturate(160%);
  backdrop-filter: blur(24px) saturate(160%);
  border: 1px solid color-mix(in srgb, white 30%, transparent);
  box-shadow: inset 0 1px 0 rgb(255 255 255 / .35), 0 12px 40px rgb(0 0 0 / .18);
  border-radius: 24px;
}
@supports not ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px))){
  .glass{ background: var(--surface) }
}
@media (prefers-reduced-transparency: reduce){
  .glass{ background: var(--surface); backdrop-filter:none; -webkit-backdrop-filter:none }
}
```

Few glass layers per screen (blur is costly on phones), no glass on glass, and test the text over the brightest and the darkest part of the background. Real edge refraction works only in some browsers: treat it as an extra.
