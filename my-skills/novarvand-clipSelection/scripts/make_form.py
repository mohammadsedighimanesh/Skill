"""Cut every section of every take into small mp3 clips and write the listening form.

python make_form.py sections.json OUT_DIR

sections.json:
{
 "title": "فرم انتخاب بخش‌های آهنگ «...»",
 "help": "HTML text shown at the top (optional)",
 "takes": [{"id":"A","label":"نسخهٔ A (آهنگ اول)","file":"C:/.../song.wav"},
           {"id":"B","label":"نسخهٔ B (آهنگ دوم)","file":"C:/.../song (2).mp3"}],
 "margin": 0.5,
 "sections": [{"id":"01_intro","title":"شروع","lyrics":"...","hint":"...",
               "span":{"A":[0,22],"B":[0,25]}}, ...]
}
Clips: OUT_DIR/<id>_<take>.mp3 (192k, 30 ms fades). Form: OUT_DIR/فرم انتخاب بخش‌ها.html
Original files are only read, never changed.
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))

def mmss(t):
    t = max(0, t); return f"{int(t // 60)}:{int(t % 60):02d}"

def main(cfg_path, out):
    cfg = json.load(open(cfg_path, encoding='utf-8'))
    os.makedirs(out, exist_ok=True)
    m = cfg.get('margin', 0.5)
    for s in cfg['sections']:
        s['times'] = {}
        for t in cfg['takes']:
            a, b = s['span'][t['id']]
            a0 = max(0, a - m); dur = (b + m) - a0
            s['times'][t['id']] = f"\u200e{mmss(a)}–{mmss(b)}"
            dst = os.path.join(out, f"{s['id']}_{t['id']}.mp3")
            if os.path.exists(dst):
                print('keep', dst); continue
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a0:.3f}', '-t', f'{dur:.3f}', '-i', t['file'],
                            '-af', f'afade=t=in:d=0.03,afade=t=out:st={dur - 0.05:.3f}:d=0.05',
                            '-c:a', 'libmp3lame', '-b:a', '192k', dst], check=True)
    tpl = open(os.path.join(HERE, '..', 'templates', 'form.html'), encoding='utf-8').read()
    help_ = cfg.get('help') or ('آهنگ به <b>%d بخش</b> تقسیم شده است. هر بخش را با همهٔ نسخه‌ها گوش دهید، '
                               'یکی را انتخاب کنید و اگر یک خط در نسخهٔ دیگر بهتر است در یادداشت بنویسید. '
                               'آخر صفحه «ساختن متن جواب» را بزنید و متن را بفرستید.' % len(cfg['sections']))
    data = {'takes': [{'id': t['id'], 'label': t['label']} for t in cfg['takes']],
            'sections': [{k: s.get(k) for k in ('id', 'title', 'lyrics', 'hint', 'times')} for s in cfg['sections']],
            'reply_head': cfg.get('reply_head', 'انتخاب بخش‌ها:'), 'choices': cfg.get('choices')}
    html = (tpl.replace('__TITLE__', cfg['title']).replace('__HELP__', help_)
               .replace('__DATA__', json.dumps(data, ensure_ascii=False)))
    name = cfg.get('form_name', 'فرم انتخاب بخش‌ها.html')
    dst = os.path.join(out, name)
    if os.path.exists(dst):
        base, ext = os.path.splitext(dst); k = 2
        while os.path.exists(f'{base}_v{k:03d}{ext}'): k += 1
        dst = f'{base}_v{k:03d}{ext}'
    open(dst, 'w', encoding='utf-8').write(html)
    print('form', dst)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
