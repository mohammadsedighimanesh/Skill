# -*- coding: utf-8 -*-
"""The one Persian guide of the system: tools/guide_text.md + lists from registry.json and connectors.json
-> docs/راهنمای_جامع.docx and ../1_Guides/راهنمای_جامع.docx

  python guide.py        (needs: pip install python-docx)
"""
import sys,re,io,os,datetime
from docx import Document
from docx.shared import Pt,RGBColor,Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import json,shutil
TOOLS=os.path.dirname(os.path.abspath(__file__)); SYS=os.path.dirname(TOOLS); ROOT=os.path.dirname(SYS)
NAME="راهنمای_جامع.docx"; out=os.path.join(SYS,"docs",NAME)
J=lambda f: json.load(io.open(os.path.join(SYS,f),encoding="utf-8"))
reg=J("registry.json"); con=J("connectors.json"); S=reg["skills"]
md=io.open(os.path.join(TOOLS,"guide_text.md"),encoding="utf-8").read()
def tab(head,rows): return "\n".join(["| "+" | ".join(head)+" |","|"+"---|"*len(head)]+["| "+" | ".join(str(c).replace("|","/").replace("\n"," ") for c in r)+" |" for r in rows])
FAD=lambda n:"".join("۰۱۲۳۴۵۶۷۸۹"[int(c)] for c in str(n))
def own_commands():
    own=sorted(n for n in os.listdir(os.path.join(SYS,"my-skills")) if os.path.isfile(os.path.join(SYS,"my-skills",n,"SKILL.md")))
    extra={"account-handoff":"نگه‌داشتن وضعیت هر پروژه در STATUS.md برای ادامهٔ کار در اکانت، چت یا کامپیوتر دیگر.",
           "skill-manager":"افزودن، بایگانی، بازگرداندن و بررسی اسکیل‌ها و ساخت دستهٔ تازه."}
    groups=[("سیناتک: فیلم با هوش مصنوعی (به ترتیب)",lambda n:n.startswith("cinatech-") and "-tool-" not in n),
            ("سیناتک: ابزارهای کمکی",lambda n:n.startswith("cinatech-tool-")),
            ("نوآروند: مقاله",lambda n:n.startswith("novarvand-Article-")),
            ("نوآروند: پایان‌نامه",lambda n:n.startswith("novarvand-Thesis-")),
            ("نوآروند: کتاب",lambda n:n.startswith("novarvand-Book-")),
            ("نوآروند: موشن‌گرافیک (به ترتیب)",lambda n:n.startswith("novarvand-Motion-")),
            ("نوآروند: فرانت، بک‌اند و اپ",lambda n:n.split("-")[1:2] in (["Frontend"],["Backend"],["App"]) and n.startswith("novarvand-")),
            ("نوآروند: مالی و بازاریابی",lambda n:n.split("-")[1:2] in (["Finance"],["Marketing"]) and n.startswith("novarvand-")),
            ("نگه‌داری سیستم",lambda n:n in extra),
            ("اسکیل‌های دیگر خودمان",lambda n:True)]
    order={"novarvand-Article-TopicSearch":0,"novarvand-Article-Structure":1,"novarvand-Article-Writing":2,"novarvand-Article-Thesiss":3,
           "novarvand-Thesis-TopicSearch":0,"novarvand-Thesis-Structure":1,"novarvand-Thesis-Writing":2,
           "novarvand-Book-TopicSearch":0,"novarvand-Book-Structure":1,"novarvand-Book-Writing":2,"novarvand-Book-Thesiss":3}
    left=list(own); L=[]
    for title,f in groups:
        names=[n for n in left if f(n)]
        if not names: continue
        left=[n for n in left if n not in names]
        names.sort(key=lambda n:(order.get(n,9),n))
        L+=[f"### {title}","",tab(["دستور","به چه کار می‌آید"],[[f"`/{n}`",reg["skills"].get(n,{}).get("fa") or extra.get(n,"")] for n in names]),""]
    return "\n".join(L)

def catalogue():
    L=[f"در مجموع {FAD(len(S))} اسکیل ثبت شده است. در هر دسته، اول مرحله‌های کار و بعد همهٔ اسکیل‌ها آمده است. اسکیل‌هایی که نامشان دو بخش با `:` دارد از پلاگین‌ها می‌آیند.",""]
    for dom in reg["domains"]+[{"id":"general","title":"اسکیل‌های عمومی","stages":[]}]:
        own=[(n,s) for n,s in sorted(S.items(),key=lambda x:x[0].lower()) if s["domain"]==dom["id"]]
        if not own: continue
        L+=[f"### {dom['title']} ({FAD(len(own))} اسکیل)",""]
        if dom["stages"]:
            L+=[f"هماهنگ‌کننده: `/{dom['hub']}`","",tab(["مرحله","اسکیل‌ها (اولی پیش‌فرض است)"],[[s["title"],"، ".join(f"`{n}`" for n in s["skills"])] for s in dom["stages"]]),""]
        L+=[tab(["اسکیل","کار"],[[f"`{n}`",s.get("fa","")] for n,s in own]),""]
    return "\n".join(L)
PR={"required":"لازم","recommended":"پیشنهادی","optional":"اختیاری"}
items=sorted(con["items"],key=lambda i:list(PR).index(i["priority"]))
for k,v in {"[[DATE]]":datetime.date.today().isoformat(),"[[MARKET]]":"\n".join(m["add"] for m in con["marketplaces"]),
  "[[PLUGINS]]":tab(["نام","اهمیت","نصب در Claude"],[[f"`{i['id']}`",PR[i["priority"]],i["claude"]] for i in items]),
  "[[HUBS]]":tab(["دسته","دستور","چند کلمهٔ فعال‌کننده"],[[x["title"],f"`/{x['hub']}`","، ".join(x["triggers_fa"][:6])] for x in reg["domains"]]),
  "[[CATALOGUE]]":catalogue(),"[[OWN]]":own_commands()}.items(): md=md.replace(k,v)
assert "[[" not in md.replace("[[TOC]]",""), "unfilled placeholder"
TITLE="راهنمای جامع SkillClaude"
if "--commands" in sys.argv:   # separate Word file: only the command list of our own skills
    NAME="فهرست_دستورهای_اسکیل‌ها.docx"; out=os.path.join(SYS,"docs",NAME); TITLE="فهرست دستورهای اسکیل‌های SkillClaude"
    md="\n".join(["# "+TITLE,"",f"همهٔ اسکیل‌هایی که خودمان ساخته‌ایم، با کار هر کدام. به‌روز شده در {datetime.date.today().isoformat()}.","",
        "- در Claude Code دستور را همین‌طور بنویسید؛ در Codex به‌جای `/` علامت `$` بگذارید.",
        "- بعد از دستور، خواسته‌تان را به زبان عادی بنویسید؛ مثلا `/novarvand-Thesis-TopicSearch ارشد مدیریت ورزشی، روش کمی`.",
        "- چند مرحله را می‌توانید در یک پیام بنویسید و بگویید «به ترتیب انجام بده»؛ فقط سر هزینه، ارسال آنلاین و انتخاب‌های شما می‌ایستد.",
        "- توضیح کامل هر مسیر در `راهنمای_جامع.docx` است.",""]+[l.replace("### ","## ",1) for l in own_commands().split("\n")])
LOCAL_ONLY=False
if "--own" in sys.argv:   # full guide of our own skills, built on this computer (real paths + list of reports); not committed
    LOCAL_ONLY=True
    NAME="راهنمای_کامل_اسکیل‌های_خودمان.docx"; TITLE="راهنمای کامل اسکیل‌های خودمان (Claude و Codex)"
    g=os.path.join(ROOT,"1_Guides"); out=os.path.join(g if os.path.isdir(g) else os.path.join(SYS,"docs"),NAME)
    HOME=os.path.expanduser("~"); CS=os.path.join(HOME,".claude","skills"); XS=os.path.join(HOME,".codex","skills")
    cl=tuple(reg.get("codex_links",[])); sysk=set(reg.get("system",[]))
    own=sorted(n for n in os.listdir(os.path.join(SYS,"my-skills")) if os.path.isfile(os.path.join(SYS,"my-skills",n,"SKILL.md")))
    extra={"account-handoff":"نگه‌داشتن وضعیت هر پروژه در STATUS.md برای ادامهٔ کار در اکانت، چت یا کامپیوتر دیگر.",
           "skill-manager":"افزودن، بایگانی، بازگرداندن و بررسی اسکیل‌ها و ساخت دستهٔ تازه."}
    def desc(n):
        s=reg["skills"].get(n,{}).get("fa") or extra.get(n)
        if s: return s
        m=re.search(r'^description:\s*"?(.+?)"?\s*$',io.open(os.path.join(SYS,"my-skills",n,"SKILL.md"),encoding="utf-8").read(),re.M)
        return (m.group(1)[:220]+"…") if m else ""
    def files(n,sub):
        d=os.path.join(SYS,"my-skills",n,sub)
        return sorted(f for f in os.listdir(d) if not f.startswith(("__","test_"))) if os.path.isdir(d) else []
    groups=[("سیناتک: فیلم با هوش مصنوعی، مرحله به مرحله",lambda n:n.startswith("cinatech-") and "-tool-" not in n),
            ("سیناتک: ابزارهای کمکی",lambda n:n.startswith("cinatech-tool-")),
            ("فیلم: کنترل تداوم، بازسازی نما و تدوین",lambda n:n in ("filmguard","shot-reconstruction","davinci-cinematic-edit","frame-continuity-review") or n.startswith(("locked-set-","blender-","higgsfield"))),
            ("فانوس موشن",lambda n:n.startswith("fanoos-Motion-")),
            ("نوآروند: مقاله، پایان‌نامه و کتاب",lambda n:n.split("-")[1:2] in (["Article"],["Thesis"],["Book"]) and n.startswith("novarvand-")),
            ("نوآروند: موشن‌گرافیک، فرانت، بک‌اند و اپ",lambda n:n.split("-")[1:2] in (["Motion"],["Frontend"],["Backend"],["App"]) and n.startswith("novarvand-")),
            ("نوآروند: مالی، بازاریابی و موسیقی",lambda n:n.startswith("novarvand-")),
            ("نگه‌داری سیستم",lambda n:n in sysk),
            ("اسکیل‌های دیگر خودمان",lambda n:True)]
    L=["# "+TITLE,"",f"به‌روز شده در {datetime.date.today().isoformat()} روی همین کامپیوتر. در این فایل همهٔ {FAD(len(own))} اسکیلی که خودمان ساخته‌ایم آمده است: کار هر کدام، دستور آن در Claude و Codex، ابزارهایش و مسیر فایل‌هایش.","","[[TOC]]","",
       "## کجا هستند","",
       tab(["چه چیزی","مسیر"],[["مخزن گیت‌هاب (همگام با همهٔ کامپیوترها)","`https://github.com/mohammadsedighimanesh/Skill`"],
           ["سیستم (همان مخزن)",f"`{SYS}`"],["نسخهٔ اصلی اسکیل‌های خودمان (فقط این‌جا ویرایش شود)",f"`{os.path.join(SYS,'my-skills')}`"],
           ["اسکیل‌های نصب‌شده برای Claude",f"`{CS}`"],["اسکیل‌های Codex (پیوند به همان پوشهٔ Claude)",f"`{XS}`"],
           ["قانون مسیریابی Claude",f"`{os.path.join(HOME,'.claude','CLAUDE.md')}`"],["قانون مسیریابی Codex",f"`{os.path.join(HOME,'.codex','AGENTS.md')}`"],
           ["فهرست همهٔ اسکیل‌ها و هاب‌ها",f"`{os.path.join(SYS,'registry.json')}`"],["بایگانی (اسکیل پاک نمی‌شود، این‌جا می‌رود)",f"`{os.path.join(ROOT,'5_Archive')}`"],
           ["راهنماها (Word)",f"`{os.path.join(ROOT,'1_Guides')}`"],["گزارش‌ها و پروندهٔ پروژه",f"`{os.path.join(ROOT,'گزارش‌ها')}`"]]),"",
       "## در Claude چطور استفاده کنیم","",
       "- در Claude Code (برنامهٔ دسکتاپ، بخش Code، یا `claude` در ترمینال) نام اسکیل را با `/` بنویسید و بعد خواسته‌تان را به زبان عادی، مثلا `/cinatech-11-export اینستاگرام` یا `/novarvand-Thesis-TopicSearch ارشد مدیریت ورزشی`.",
       "- لازم نیست نام را بدانید: اگر کار را توضیح دهید، قانون مسیریابی در `CLAUDE.md` هاب درست را خودش باز می‌کند (مثلا «فیلم» → `film-studio`، «سیناتک» → `cinatech-00-studio`).",
       "- برای کار طولانی یک پوشهٔ پروژه انتخاب کنید تا گزارش‌ها و `STATUS.md` در همان پوشه بماند.",
       "- چند مرحله را در یک پیام بنویسید و بگویید «به ترتیب انجام بده»؛ فقط سر هزینه، ارسال آنلاین و انتخاب‌های شما می‌ایستد.",
       "- بعد از هر به‌روزرسانی، Claude را یک بار ببندید و باز کنید.","",
       "## در Codex چطور استفاده کنیم","",
       "- در Codex (برنامه یا `codex` در ترمینال) به‌جای `/` علامت `$` بگذارید: `$cinatech-11-export اینستاگرام`. فهرست اسکیل‌ها با تایپ `$` باز می‌شود.",
       "- Codex فقط پوشهٔ خودش را می‌بیند؛ اسکیل‌های خودمان در آن پیوند (junction) به همان پوشهٔ Claude هستند، پس هر تغییر در هر دو یکی است.",
       "- اسکیلی که در جدول‌ها «از راه هاب» دارد، پیوند مستقیم ندارد: نامش را در پیام بیاورید یا هاب آن را صدا بزنید؛ Codex فایل `SKILL.md` آن را از پوشهٔ Claude می‌خواند.",
       "- قانون مسیریابی Codex در `AGENTS.md` همان قانون Claude است؛ گزارش‌ها هم همان قواعد را دارند.",
       "- بعد از هر به‌روزرسانی، Codex را یک بار ببندید و باز کنید.","",
       "## به‌روزرسانی این کامپیوتر از گیت‌هاب","",
       "در PowerShell، هر دستور جدا:","",
       f"1. `cd {SYS}`","2. `git pull`","3. `python install.py --target both --update-own`","4. `python tools/build.py --check` (باید «ok» بدهد)","",
       "نسخهٔ قبلی هر اسکیلی که عوض شده به `skills_backup` کنار پوشهٔ اسکیل‌ها می‌رود و پاک نمی‌شود.",""]
    left=list(own)
    for title,f in groups:
        names=[n for n in left if f(n)]
        if not names: continue
        left=[n for n in left if n not in names]
        L+=[f"## {title}","",tab(["اسکیل","Claude","Codex"],[[n,f"`/{n}`",f"`${n}`" if (n.startswith(cl) or n in sysk) else "از راه هاب"] for n in names]),""]
        for n in names:
            sc,rf=files(n,"scripts"),files(n,"references")
            L+=[f"### {n}","",desc(n),"",
                f"- در Claude: `/{n}` و بعد خواسته‌تان",
                f"- در Codex: "+(f"`${n}`" if (n.startswith(cl) or n in sysk) else f"از راه هاب، یا بنویسید «اسکیل {n} را بخوان و اجرا کن»"),
                f"- نسخهٔ اصلی: `{os.path.join(SYS,'my-skills',n)}`",f"- نصب‌شده: `{os.path.join(CS,n)}`"]
            if sc: L.append("- اسکریپت‌ها ("+FAD(len(sc))+"): "+"، ".join(f"`{x}`" for x in sc[:18])+(" …" if len(sc)>18 else ""))
            if rf: L.append("- مرجع‌ها ("+FAD(len(rf))+"): "+"، ".join(f"`{x}`" for x in rf[:12])+(" …" if len(rf)>12 else ""))
            L.append("")
    rd=os.path.join(ROOT,"گزارش‌ها")
    if os.path.isdir(rd):
        reps=sorted(f for f in os.listdir(rd) if re.match(r"\d{4}-\d{2}-\d{2}_\d{4}_",f))
        L+=["## گزارش‌هایی که تا امروز نوشته‌ایم","",f"همه در `{rd}`. پروندهٔ پیوستهٔ کار: `پرونده_پروژه.md` در همان پوشه.","",
            tab(["تاریخ","ساعت","موضوع"],[[f[:10],f[11:13]+":"+f[13:15],os.path.splitext(f[16:])[0].replace("_"," ")] for f in reps]),""]
    md="\n".join(L)
FA="۰۱۲۳۴۵۶۷۸۹"; fa=lambda n:"".join(FA[int(d)] for d in str(n))
d=Document()
sec=d.sections[0]; sec.left_margin=sec.right_margin=Cm(1.8); sec.top_margin=sec.bottom_margin=Cm(1.8)
sec.page_width=Cm(21.0); sec.page_height=Cm(29.7)
sp=sec._sectPr; b=OxmlElement("w:bidi"); sp.append(b)
FONT="Vazirmatn" ; FALL="Tahoma"
st=d.styles["Normal"]; st.font.name=FALL; st.font.size=Pt(10.5)
rpr=st.element.get_or_add_rPr(); rf=rpr.find(qn("w:rFonts")) 
if rf is None: rf=OxmlElement("w:rFonts"); rpr.append(rf)
for a in ("w:ascii","w:hAnsi","w:cs"): rf.set(qn(a),FALL)
def fld(p,code):
    for typ,txt in (("begin",None),(None,code),("separate",None),("t","1"),("end",None)):
        r=OxmlElement("w:r")
        if typ in ("begin","separate","end"):
            f=OxmlElement("w:fldChar"); f.set(qn("w:fldCharType"),typ); r.append(f)
        elif typ=="t":
            t=OxmlElement("w:t"); t.text=txt; r.append(t)
        else:
            it=OxmlElement("w:instrText"); it.set(qn("xml:space"),"preserve"); it.text=txt; r.append(it)
        p._p.append(r)
fp=sec.footer.paragraphs[0]; fp.alignment=WD_ALIGN_PARAGRAPH.CENTER; fld(fp," PAGE ")
def rtl_p(p,align=True):
    pPr=p._p.get_or_add_pPr(); e=OxmlElement("w:bidi"); pPr.append(e)
    if align: p.alignment=WD_ALIGN_PARAGRAPH.LEFT  # with bidi, LEFT == start(right)
def run(p,text,bold=False,code=False,color=None,size=None,link=None,latin=False):
    r=p.add_run(text); rp=r._r.get_or_add_rPr()
    f=OxmlElement("w:rFonts"); fn="Consolas" if code else FALL
    for a in ("w:ascii","w:hAnsi"): f.set(qn(a),fn)
    f.set(qn("w:cs"),FALL); rp.append(f)
    if not code and not latin:
        e=OxmlElement("w:rtl"); rp.append(e)
    if bold:
        r.bold=True; e=OxmlElement("w:bCs"); rp.append(e)
    sz=size or (9.5 if code else None)
    if sz:
        r.font.size=Pt(sz); e=OxmlElement("w:szCs"); e.set(qn("w:val"),str(int(sz*2))); rp.append(e)
    if color: r.font.color.rgb=RGBColor(*color)
    if code and not color: r.font.color.rgb=RGBColor(0x1F,0x3A,0x5F)
    if link: r.font.color.rgb=RGBColor(0x0B,0x57,0xD0); r.underline=True
    return r
LAT=re.compile(r"([A-Za-z0-9][A-Za-z0-9 .,:/_%+\\-]*[A-Za-z0-9%]|[A-Za-z0-9])")
TOK=re.compile(r"(\*\*.+?\*\*|`[^`]+`|\[[^\]]+\]\([^)]+\))")
def ltr(p,text,bold,size):
    """Latin code inside a right-to-left line: isolated, so / $ . -- stay on their own side."""
    h=OxmlElement("w:dir"); h.set(qn("w:val"),"ltr"); p._p.append(h)
    h.append(run(p,"\u200e"+text+"\u200e",bold,True,None,size and size-0.5)._r)
def inline(p,text,bold=False,size=None,color=None):
    for t in TOK.split(text):
        if not t: continue
        if t.startswith("**"): inline(p,t[2:-2],True,size,color)
        elif re.match(r"`[/$][A-Za-z]",t) and re.search(r"[\u0600-\u06FF]",t):   # command + Persian text
            c,rest=t[1:-1].split(" ",1); ltr(p,c,bold,size); inline(p," "+rest,bold,size,(0x1F,0x3A,0x5F))
        elif t.startswith("`") and re.search(r"[\u0600-\u06FF]",t): run(p,t[1:-1],bold,False,(0x1F,0x3A,0x5F),size)
        elif t.startswith("`"): ltr(p,t[1:-1],bold,size)
        elif t.startswith("["):
            m=re.match(r"\[([^\]]+)\]\(([^)]+)\)",t)
            rid=p.part.relate_to(m.group(2),"http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",is_external=True)
            h=OxmlElement("w:hyperlink"); h.set(qn("r:id"),rid); p._p.append(h)
            for seg in LAT.split(m.group(1)):
                if not seg: continue
                r=run(p,seg,bold,False,None,size,link=True,latin=bool(LAT.fullmatch(seg))); h.append(r._r)
        else:
            for seg in LAT.split(t):
                if not seg: continue
                if LAT.fullmatch(seg): run(p,seg,bold,False,color,size,latin=True)
                else: run(p,seg,bold,False,color,size)
def shade(cell,hexc):
    tc=cell._tc.get_or_add_tcPr(); s=OxmlElement("w:shd"); s.set(qn("w:val"),"clear"); s.set(qn("w:color"),"auto"); s.set(qn("w:fill"),hexc); tc.append(s)
lines=md.split("\n"); i=0; TOC=[]; a_=b_=0; code_=False
for k_,l_ in enumerate(lines):
    if l_.startswith("```"): code_=not code_
    m_=None if code_ else re.match(r"(#{2,3}) (.*)",l_)
    if not m_: continue
    if len(m_.group(1))==2: a_+=1; b_=0; num=FAD(a_)
    else: b_+=1; num=FAD(a_)+"."+FAD(b_)
    lines[k_]=f"{m_.group(1)} {num}. {m_.group(2)}"; TOC.append((len(m_.group(1)),f"{num}. {m_.group(2)}",f"h{len(TOC)}"))
BM={x[1]:(n,x[2]) for n,x in enumerate(TOC)}
def mark(p,title):
    if title not in BM: return
    n,name=BM[title]
    for tg,pos in (("w:bookmarkStart",1),("w:bookmarkEnd",None)):
        e=OxmlElement(tg); e.set(qn("w:id"),str(n+1))
        if pos: e.set(qn("w:name"),name)
        p._p.append(e)
PB=[False]
HS={4:(11,(0x1F,0x4E,0x79)),1:(20,(0x12,0x2B,0x4A)),2:(15,(0x12,0x2B,0x4A)),3:(12.5,(0x1F,0x4E,0x79))}
while i<len(lines):
    l=lines[i]
    if l.startswith("```"):
        i+=1; buf=[]
        while not lines[i].startswith("```"): buf.append(lines[i]); i+=1
        i+=1
        t=d.add_table(rows=1,cols=1); t.style="Table Grid"; cell=t.rows[0].cells[0]; shade(cell,"F4F6F8")
        p=cell.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.LEFT
        for k,bl in enumerate(buf):
            r=p.add_run(bl); r.font.name="Consolas"; r.font.size=Pt(9)
            rp=r._r.get_or_add_rPr(); f=OxmlElement("w:rFonts")
            for a in ("w:ascii","w:hAnsi"): f.set(qn(a),"Consolas")
            f.set(qn("w:cs"),FALL); rp.append(f)
            if k<len(buf)-1: r.add_break()
        d.add_paragraph(); continue
    m=re.match(r"(#{1,4}) (.*)",l)
    if m:
        lv=len(m.group(1)); p=d.add_paragraph(style={1:"Title",2:"Heading 1",3:"Heading 2",4:"Heading 3"}[lv]); rtl_p(p); sz,col=HS[lv]
        p.paragraph_format.space_before=Pt(14 if lv<3 else 9); p.paragraph_format.space_after=Pt(5); p.paragraph_format.keep_with_next=True
        if PB[0] and lv==2: p.paragraph_format.page_break_before=True; PB[0]=False
        mark(p,m.group(2)); inline(p,m.group(2),True,sz,col); i+=1; continue
    if l.startswith("|"):
        rows=[]
        while i<len(lines) and lines[i].startswith("|"):
            if not re.match(r"\|[-| :]+\|$",lines[i]): rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
            i+=1
        n=max(len(r) for r in rows); t=d.add_table(rows=len(rows),cols=n); t.style="Table Grid"; t.alignment=WD_TABLE_ALIGNMENT.CENTER
        tp=t._tbl.tblPr; e=OxmlElement("w:bidiVisual"); tp.append(e)
        for ri,r in enumerate(rows):
            for ci in range(n):
                cell=t.rows[ri].cells[ci]; p=cell.paragraphs[0]; rtl_p(p)
                p.paragraph_format.space_after=Pt(1)
                inline(p,(r[ci].replace("`","") if ri==0 else r[ci]) if ci<len(r) else "",ri==0,9 if n>4 else 9.5,(0xFF,0xFF,0xFF) if ri==0 else None)
                if ri==0: p.paragraph_format.keep_with_next=True
                if ri==0: shade(cell,"1F4E79")
                elif ri%2==0: shade(cell,"F3F6FA")
        L=[max(len(re.sub(r"\(https?://[^)]+\)","",r[ci])) if ci<len(r) else 0 for r in rows) for ci in range(n)]
        def tok(c):
            c=re.sub(r"\[([^\]]+)\]\([^)]+\)",r"\1",c).replace("`"," ").replace("**","")
            return max([len(x) for x in re.split(r"[\s/\\\\_.\-،؛:()]+",c)]+[1])
        MT=[max(tok(r[ci]) if ci<len(r) else 1 for r in rows) for ci in range(n)]
        mn=[m*0.165+0.5 for m in MT]; W=17.4
        if sum(mn)>W*0.8: k=W*0.8/sum(mn); mn=[x*k for x in mn]
        wts=[min(max(x,10),70)**0.6 for x in L]; tot=sum(wts); rest=W-sum(mn)
        CW=[mn[ci]+rest*wts[ci]/tot for ci in range(n)]; t.autofit=False
        lay=OxmlElement('w:tblLayout'); lay.set(qn('w:type'),'fixed'); tp.append(lay)
        tw=tp.find(qn('w:tblW'))
        if tw is None: tw=OxmlElement('w:tblW'); tp.append(tw)
        tw.set(qn('w:type'),'dxa'); tw.set(qn('w:w'),str(int(17.4*567)))
        for ci in range(n): t.columns[ci].width=Cm(CW[ci])
        for r_ in t.rows:
            for ci in range(n): r_.cells[ci].width=Cm(CW[ci])
        for r_ in t.rows:
            cs=OxmlElement("w:cantSplit"); r_._tr.get_or_add_trPr().append(cs)
        if rows:
            trPr=t.rows[0]._tr.get_or_add_trPr(); h=OxmlElement("w:tblHeader"); trPr.append(h)
        d.add_paragraph(); continue
    m=re.match(r"(\s*)- (.*)",l)
    if m:
        p=d.add_paragraph(); rtl_p(p); ind=0.6+ (0.6 if len(m.group(1))>=2 else 0)
        p.paragraph_format.right_indent=Cm(0); p.paragraph_format.left_indent=Cm(ind); p.paragraph_format.first_line_indent=Cm(-0.45); p.paragraph_format.space_after=Pt(2)
        run(p,"•  "); inline(p,m.group(2)); i+=1; continue
    m=re.match(r"(\d+)\. (.*)",l)
    if m:
        p=d.add_paragraph(); rtl_p(p); p.paragraph_format.left_indent=Cm(0.8); p.paragraph_format.first_line_indent=Cm(-0.6); p.paragraph_format.space_after=Pt(2)
        p.paragraph_format.keep_with_next=l.rstrip().endswith(":"); run(p,fa(m.group(1))+".  ",True); inline(p,m.group(2)); i+=1; continue
    if l.strip()=="[[TOC]]":
        p=d.add_paragraph(); rtl_p(p); run(p,"فهرست مطالب",True,size=14,color=(0x12,0x2B,0x4A))
        p=d.add_paragraph(); rtl_p(p); 
        for lv,ti,nm in TOC:
            q=d.add_paragraph(); rtl_p(q); q.paragraph_format.space_after=Pt(1); q.paragraph_format.left_indent=Cm(0 if lv==2 else 0.8)
            h=OxmlElement("w:hyperlink"); h.set(qn("w:anchor"),nm); q._p.append(h)
            for seg in LAT.split(ti):
                if seg: h.append(run(q,seg,lv==2,False,(0x12,0x2B,0x4A) if lv==2 else (0x1F,0x4E,0x79),10.5 if lv==2 else 9.5,latin=bool(LAT.fullmatch(seg)))._r)
        PB[0]=True; i+=1; continue
    if l.strip():
        p=d.add_paragraph(); rtl_p(p); p.paragraph_format.space_after=Pt(6); p.paragraph_format.line_spacing=1.25; p.paragraph_format.keep_with_next=l.rstrip().endswith(":"); inline(p,l)
    i+=1
d.core_properties.title=TITLE; d.core_properties.author="SkillClaude"
os.makedirs(os.path.dirname(out),exist_ok=True); d.save(out); print(out)
g=os.path.join(ROOT,"1_Guides")
if os.path.isdir(g) and not LOCAL_ONLY: shutil.copyfile(out,os.path.join(g,NAME)); print(os.path.join(g,NAME))

