# سبک‌ها (styles)

Show the first two columns to the owner. Open only the skills of the chosen row; skip one that is not installed.

| سبک | حس و کاربرد | Build recipe | Skills / blocks |
|---|---|---|---|
| **شیشه‌ای (Glass)** | مدرن، تمیز؛ محصول، فناوری، معرفی اپ | A colourful, slowly moving background is what makes glass visible. Panels: blur 20-40 px, white fill 8-18%, 1 px light edge brighter at the top, soft shadow, 24-40 px radius. At most 3 layers of glass; text sits on a slightly more solid plate | `hyperframes-registry` blocks with "glass" in the name, `apple-liquid-glass`, `web-animation-skills:glassmorphism` |
| **اپلی (Apple-like)** | لوکس، آرام؛ محصول و برند | Lots of empty space, one object, black or near-white, big tight type, slow push-in, light sweep, spring with no visible bounce | `apple-design`, `apple-liquid-glass` |
| **مینیمال** | جدی، خوانا؛ آموزش، شرکت | 2 colours and a grey, one shape language, small moves (up to 24 px), long holds | `frame-build-minimal`, `frame-swiss-grid` |
| **سینمایی** | احساسی، بزرگ؛ تیزر و افتتاحیه | Dark, one light source, shallow depth, grain 3-5%, slow camera, wide letter spacing | `frame-light-leak-cinema`, `frame-warm-grain` |
| **داده و نمودار** | عدد، گزارش، مقایسه | One number at a time, draw the axis first, count-up stops before the voice says it, highlight one series | `chart-animation`, `frame-nyt-graph`, `animated-infographic` |
| **وایت‌برد** | درس، توضیح قدم‌به‌قدم | Hand-drawn lines appear with the sentence, one accent colour, nothing erased before it is understood | `whiteboard-animation` |
| **کاغذی / کلاژ** | فرهنگی، تاریخی، کودک | Cut edges, paper shadow, 8-12 fps stepped movement, textures, limited palette | `animate-canvas` style `cut-paper`, `motionmaxxing`, `huashu-art-motion` |
| **دست‌کشیده (هاشور، ریسو، دفترچه، پیکسل)** | داستان کوتاه، تاریخ، کودک، نوستالژی | Drawn on 2s, ink or print texture, limited palette; one hero that stays while the world changes | `animate-canvas` styles `crosshatch`, `riso`, `sketchbook`, `pixel` (shown side by side with its `gallery` tool) |
| **سه‌بعدی** | محصول، معماری، علم | One hero object, soft studio light, camera moves more than the object; 3D only for the key shots | `threejs-fundamentals`, `isometric-animation` |
| **تایپوگرافی متحرک** | شعار، نقل‌قول، موسیقی | Words are the picture: size = importance, one change per stress. Persian letters stay joined: animate by word, never split letters | `kinetic-typography` |
| **نئون / آینده‌نگر** | بازی، امنیت، هوش مصنوعی | Near-black, two bright colours, thin lines, glow only on the active thing, grid in depth | `shader-glsl`, `motion-background` |
| **ایزومتریک** | سیستم، فرایند، شهر | 30° axes, blocks that build up, flow shown by moving dots | `isometric-animation`, `diagram-animation`, `animate-canvas` style `isometric` |
| **معرفی نرم‌افزار / مخزن** | ابزار برنامه‌نویسی، نسخهٔ تازه | Real code, commands and output of the project on one continuous stage; facts only from the repository | `repo-launch-video` |
| **ایرانی معاصر** | فرهنگی، هنر، مناسبت | Geometric pattern built line by line, turquoise, lapis and brick on cream, Nastaliq only for one title | `motion-art-direction` |

Glass check: freeze the brightest background frame behind the text. If text is hard to read, make the plate more solid before making the blur stronger.

Mixing: one main style, and at most one detail from another. Write which is which.
