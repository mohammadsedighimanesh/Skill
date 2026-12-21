"""Offline map with a strictly allowlisted subset of the project configuration."""
from pathlib import Path
import json,re,sys,html
m=Path(sys.argv[1]);output=Path(sys.argv[2])
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def clean(v):
    s=str(v or 'ثبت نشده')
    if re.search(r'(?i)(?:https?://|[A-Z]:[\\/]|token|password|api.key|www\.)',s):return 'در تنظیمات محلی'
    return html.escape(s)
b=read(m/'brand.json');state=read(m/'state.json').get('fanoos',{})
s=(Path(__file__).resolve().parents[1]/'references/pipeline.html').read_text(encoding='utf8')
data=[]
for k,label in zip(['scene_image','voice','motion','face_video','export'],['تصویر','صدا','موشن','چهره','خروجی']):
    d=b['tools'].get(k,{})
    data.append([label,d.get('who'),d.get('tool'),d.get('model'),d.get('cost_note'),d.get('sent_online')])
rows=''.join('<tr>'+''.join('<td>'+clean(v)+'</td>' for v in row)+'</tr>' for row in data)
s=re.sub(r'(?s)(<table>.*?</tr>).*?(</table>)',lambda a:a[1]+rows+a[2],s,count=1)
summary=clean(b['series'])+' · '+clean(state.get('status'))+' · سقف ریلز '+clean(b['export']['reel_limit_s'])+' ثانیه · سقف هر بخش '+clean(b['export']['part_max_s'])+' ثانیه'
s=s.replace('<!--STATUS-->',summary)
assert not re.search(r'(?i)(https?:|<script|<iframe|\b(?:href|src)\s*=(?!"#s[0-6]"))',s)
with output.open('x',encoding='utf8') as o:o.write(s)
