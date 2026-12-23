# render_dec25.py : 24-25 Dec posts (fraud 5-day rule, hike creep, bank insurance consent, sale trap, recovery agent rule, rent vs SIP, APK card scam, bonus 4 dabbe)
# usage: python3 render_dec23.py <outdir> [repo_root]
import asyncio, base64, io, os, sys
from playwright.async_api import async_playwright
from PIL import Image

OUT = sys.argv[1]; REPO = sys.argv[2] if len(sys.argv) > 2 else '.'
os.makedirs(OUT, exist_ok=True)
_b = io.BytesIO()
Image.open(os.path.join(REPO, 's', 'd4fc-7.png')).convert('RGB').crop((74, 391, 1006, 851)).save(_b, 'PNG')
FAM = 'data:image/png;base64,' + base64.b64encode(_b.getvalue()).decode()
BASE = '''<html><head><meta charset="utf-8"><style>*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;font-family:'Poppins',sans-serif;position:relative;overflow:hidden}
.abs{position:absolute}.col{position:absolute;display:flex;flex-direction:column;justify-content:center}</style></head><body>%s</body></html>'''
S = {}
N = 7

def face(expr, size):
    skin, hair = '#C68E62', '#1B1210'
    brows = {'shock': 'M140 128 Q165 112 188 126 M212 126 Q235 112 260 128', 'worry': 'M142 140 Q165 140 188 124 M212 124 Q235 140 258 140',
             'think': 'M142 138 Q165 128 188 136 M212 124 Q235 110 258 124', 'smile': 'M142 136 Q165 124 188 136 M212 136 Q235 124 258 136',
             'confident': 'M142 134 Q165 124 188 134 M212 134 Q235 124 258 134'}[expr]
    def oe(dx=0, dy=0):
        return ''.join(f'<ellipse cx="{x}" cy="162" rx="15" ry="14" fill="#fff"/><circle cx="{x+dx}" cy="{163+dy}" r="7.5" fill="#111"/><circle cx="{x+dx+2.5}" cy="{160+dy}" r="2.4" fill="#fff"/>' for x in (165, 235))
    arcs = '<path d="M148 166 Q165 148 182 166 M218 166 Q235 148 252 166" stroke="#111" stroke-width="7" fill="none" stroke-linecap="round"/>'
    eyes = {'shock': oe(), 'worry': oe(0, 3), 'think': oe(5, -3), 'smile': arcs, 'confident': oe()}[expr]
    mouth = {'shock': '<ellipse cx="200" cy="228" rx="14" ry="18" fill="#5a1620"/>',
             'worry': '<path d="M178 232 Q200 218 222 232" stroke="#5a1620" stroke-width="7" fill="none" stroke-linecap="round"/>',
             'think': '<path d="M184 230 L218 224" stroke="#5a1620" stroke-width="7" fill="none" stroke-linecap="round"/>',
             'smile': '<path d="M170 214 Q200 252 230 214 Z" fill="#fff" stroke="#5a1620" stroke-width="6" stroke-linejoin="round"/>',
             'confident': '<path d="M176 220 Q200 242 224 220" stroke="#5a1620" stroke-width="7" fill="none" stroke-linecap="round"/>'}[expr]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="40 0 320 320">
<path d="M60 400 Q70 300 140 288 L260 288 Q330 300 340 400 Z" fill="#E4572E"/><path d="M120 400 Q130 320 190 300 L260 300 Q300 340 300 400 Z" fill="#2E86AB"/>
<rect x="176" y="248" width="48" height="52" rx="14" fill="{skin}"/><ellipse cx="200" cy="170" rx="82" ry="94" fill="{skin}"/>
<ellipse cx="118" cy="176" rx="12" ry="20" fill="{skin}"/><ellipse cx="282" cy="176" rx="12" ry="20" fill="{skin}"/>
<circle cx="116" cy="194" r="7" fill="#E0A526"/><circle cx="284" cy="194" r="7" fill="#E0A526"/>
<path d="M114 168 Q104 70 200 62 Q296 70 286 168 Q272 108 200 104 Q128 108 114 168Z" fill="{hair}"/><circle cx="200" cy="48" r="34" fill="{hair}"/><circle cx="200" cy="112" r="6" fill="#D7263D"/>
<path d="{brows}" stroke="{hair}" stroke-width="8" fill="none" stroke-linecap="round"/>{eyes}<path d="M200 176 q-8 20 2 26" stroke="#9c6a47" stroke-width="5" fill="none" stroke-linecap="round"/>{mouth}</svg>'''

def dots(i, col, act, left=72, n=N):
    s = ''.join(f'<div style="width:{26 if j==i else 12}px;height:12px;border-radius:6px;background:{act if j==i else col}"></div>' for j in range(n))
    return f'<div class="abs" style="left:{left}px;top:1274px;display:flex;gap:10px">{s}</div>'
def foot(col, last, right=72):
    return f'<div class="abs" style="right:{right}px;top:1262px;font-size:28px;font-weight:700;color:{col}">{"@sotechyy" if last else "SWIPE →"}</div>'
def col(body, top=140, h=1080, gap=36, left=72, w=936):
    return f'<div class="col chk" style="left:{left}px;top:{top}px;width:{w}px;height:{h}px;gap:{gap}px">{body}</div>'
def t(x, fs=38, c='#475467', w=500): return f'<div style="font-size:{fs}px;font-weight:{w};line-height:1.55;color:{c}">{x}</div>'
def head(x, fs=70): return f'<div style="font-size:{fs}px;font-weight:800;line-height:1.28">{x}</div>'
def sp(x, c): return f'<span style="color:{c}">{x}</span>'
def row(k, x, bg, kbg, kfg, fg, fs=36):
    return (f'<div style="display:flex;gap:28px;align-items:center;background:{bg};border-radius:30px;padding:28px 32px;color:{fg}"><div style="flex:none;width:68px;height:68px;border-radius:34px;background:{kbg};color:{kfg};display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:800">{k}</div>'
            f'<div style="font-size:{fs}px;font-weight:600;line-height:1.5">{x}</div></div>')
def stack(*a, gap=20): return f'<div style="display:flex;flex-direction:column;gap:{gap}px">{"".join(a)}</div>'
def fam(w=936): return f'<img src="{FAM}" style="width:{w}px;align-self:center;border-radius:32px">'

INK = '#17202E'; BL = '#2563EB'; OR = '#F97316'; GR = '#0F9D76'
def ch(i, body, src=''):
    S[f'ch_{i}'] = (f'<div style="width:1080px;height:1350px;background:#E9EDF3;color:{INK}"><div class="abs" style="left:40px;top:40px;width:1000px;height:1200px;background:#fff;border-radius:44px"></div>'
        f'<div class="abs" style="left:88px;top:82px;font-size:29px;font-weight:700;color:{BL}">₹500 नोट की जाँच</div><div class="abs" style="right:88px;top:82px;font-size:27px;font-weight:700;color:#98a2b3">{i}/7</div>'
        + col(body, 140, 1010, 34, 88, 904) +
        f'<div class="abs" style="left:88px;top:1168px;width:904px;font-size:22px;line-height:1.5;color:#8a93a3">{src}</div>{dots(i-1,"#c3cad6",BL)}{foot(BL,i==7)}</div>')
def card(x, bg='#F2F4F7', fg=INK, fs=41): return f'<div style="background:{bg};color:{fg};border-radius:30px;padding:28px 34px;font-size:{fs}px;font-weight:600;line-height:1.6">{x}</div>'
PI = '#1b1b1b'; COR = '#B03A2E'; HL = '#FFD35C'
def mark(x): return f'<span style="background:linear-gradient(transparent 60%,{HL} 60%)">{x}</span>'
Y = '#FFC93C'
def y(x): return sp(x, Y)
def bb(i, body):
    S[f'bb_{i}'] = f'<div style="width:1080px;height:1350px;background:#0B0B0D;color:#fff"><div class="abs" style="right:72px;top:62px;font-size:26px;font-weight:700;color:#66666e">{i}/7</div>{body}{dots(i-1,"#3a3a3f",Y)}{foot("#8a8a92",i==7)}</div>'
G = '#b9b9c0'
def calc(a, b, c): return f'<div style="background:#1A1A20;border-radius:34px;padding:36px 40px"><div style="font-size:38px;font-weight:600;color:{G};line-height:1.6">{a}</div><div style="font-size:44px;font-weight:700;line-height:1.6">{b}</div><div style="font-size:120px;font-weight:800;line-height:1.3;color:{Y}">{c}</div></div>'
def bbrow(a, b): return f'<div style="display:flex;justify-content:space-between;align-items:center;gap:20px;background:#1A1A20;border-radius:30px;padding:34px 36px"><div style="font-size:37px;font-weight:600;line-height:1.5">{a}</div><div style="font-size:52px;font-weight:800;color:{Y};white-space:nowrap">{b}</div></div>'
NAVY = '#101a33'; LB = '#b4bddb'; RD = '#FF5A4F'
def ae(i, body, tag):
    S[f'ae_{i}'] = (f'<div style="width:1080px;height:1350px;background:{NAVY};color:#fff"><div class="abs" style="left:72px;top:56px;background:{Y};color:{NAVY};border-radius:60px;padding:10px 32px;font-size:30px;font-weight:800">{tag}</div>'
        f'<div class="abs" style="right:72px;top:66px;font-size:28px;font-weight:700;color:#8d9ac0">{i}/7</div>{body}{dots(i-1,"#2c3a63",Y)}{foot("#8d9ac0",i==7)}</div>')
def box(x, fs=42): return f'<div style="background:#1b2850;border-radius:30px;padding:28px 34px;font-size:{fs}px;font-weight:600;line-height:1.55">{x}</div>'
def fc(i, body):
    S[f'fc_{i}'] = f'<div style="width:1080px;height:1350px;background:#0B0B0D;color:#fff">{body}{dots(i-1,"#3a3a3f",Y)}{foot("#8a8a92",i==7)}</div>'
def fcs(i, expr, kicker, hd, body, hs=70):
    fc(i, f'<div class="abs" style="right:40px;top:34px">{face(expr,250)}</div><div class="abs" style="left:72px;top:100px;width:660px;font-size:40px;font-weight:700;color:{Y}">{kicker}</div>'
          + col(head(hd, hs) + body, 300, 920, 40))
def fcard(x, fs=45): return f'<div style="background:#1A1A20;border-radius:32px;padding:30px 38px;font-size:{fs}px;font-weight:600;line-height:1.6">{x}</div>'
def p(x): return t(x, 40, '#c4c4cb')

# ---------- extra wrappers ----------
def mv(old, new):
    for i in range(1, N + 1): S[f'{new}_{i}'] = S.pop(f'{old}_{i}')
def pe2(i, body, label):
    S[f'pe_{i}'] = (f'<div style="width:1080px;height:1350px;background:#F4ECDD;color:{PI}"><div class="abs" style="left:72px;top:62px;font-size:26px;font-weight:700;letter-spacing:3px;color:{COR}">{label}</div>'
        f'<div class="abs" style="right:72px;top:62px;font-size:26px;font-weight:700;color:#8a7f6b">{i}/7</div>{body}{dots(i-1,"#d8cdb8",COR)}{foot(COR,i==7)}</div>')
def ch2(i, body, label, src=''):
    S[f'ch_{i}'] = (f'<div style="width:1080px;height:1350px;background:#E9EDF3;color:{INK}"><div class="abs" style="left:40px;top:40px;width:1000px;height:1200px;background:#fff;border-radius:44px"></div>'
        f'<div class="abs" style="left:88px;top:82px;font-size:29px;font-weight:700;color:{BL}">{label}</div><div class="abs" style="right:88px;top:82px;font-size:27px;font-weight:700;color:#98a2b3">{i}/7</div>'
        + col(body, 140, 1010, 34, 88, 904) +
        f'<div class="abs" style="left:88px;top:1168px;width:904px;font-size:22px;line-height:1.5;color:#8a93a3">{src}</div>{dots(i-1,"#c3cad6",BL)}{foot(BL,i==7)}</div>')
DARK = '#0B0B0D'
def pcol(b, gap=34): return col(b, 150, 1060, gap)
def ps(a, b, fs=36):
    fs = fs + 5  # PE white row: left text, right number
    return f'<div style="display:flex;justify-content:space-between;align-items:center;gap:18px;background:#fff;border-radius:26px;padding:26px 32px"><div style="font-size:{fs}px;font-weight:600;line-height:1.45">{a}</div><div style="font-size:46px;font-weight:800;color:{COR};white-space:nowrap">{b}</div></div>'
def dk(x, fs=43): return f'<div style="background:#1A1A20;border-radius:30px;padding:28px 36px;font-size:{fs}px;font-weight:600;line-height:1.55">{x}</div>'
YR = lambda a, fs=44: f'<div style="background:{Y};color:{DARK};border-radius:32px;padding:34px 38px;font-size:{fs}px;font-weight:800;line-height:1.5">{a}</div>'
def kr(k, x, bg='#1A1A20', fs=41): return row(k, x, bg, Y, DARK, '#fff', fs)
def bar(label, amt, w, c): return f'<div style="background:#F2F4F7;border-radius:28px;padding:22px 30px"><div style="display:flex;justify-content:space-between;font-size:34px;font-weight:700;color:{INK}"><div>{label}</div><div style="color:{c}">{amt}</div></div><div style="height:30px;width:{w}px;border-radius:15px;background:{c};margin-top:12px"></div></div>'
FOOT_EDU = 'सिर्फ़ शैक्षिक जानकारी, वित्तीय सलाह नहीं।'

FE = 'सिर्फ़ शैक्षिक जानकारी, वित्तीय सलाह नहीं।'

# =================== 23 Dec content ===================
def b64(p, mime):
    return f'data:{mime};base64,' + base64.b64encode(open(os.path.join(REPO, p), 'rb').read()).decode()
YB = '#FFD10A'
def top(i, label, c=YB):
    return (f'<div class="abs" style="left:0;top:0;width:1080px;height:12px;background:{c};z-index:5"></div>'
            f'<div class="abs" style="left:72px;top:46px;font-size:30px;font-weight:700;color:{c};z-index:5">{label}</div>'
            f'<div class="abs" style="right:72px;top:46px;font-size:30px;font-weight:700;color:#fff;z-index:5">{i}/7</div>')
def bfoot(i, c=YB):
    return (f'<div class="abs" style="left:72px;top:1262px;font-size:32px;font-weight:800;color:{c};z-index:5">@sotechyy</div>'
            + (f'<div class="abs" style="right:72px;top:1264px;font-size:30px;font-weight:600;color:#fff;z-index:5">आगे स्वाइप करें →</div>' if i < 7 else ''))
def shell(k, i, label, body, bg='#0B0B0D', c=YB):
    S[f'{k}_{i}'] = f'<div style="width:1080px;height:1350px;background:{bg};color:#fff">{top(i,label,c)}{body}{bfoot(i,c)}</div>'
def inner(k, i, label, body, bg='#0B0B0D', c=YB, gap=34):
    shell(k, i, label, col(body, 130, 1100, gap), bg, c)
def cd(x, bg='#1A1A20', fs=45): return f'<div style="background:{bg};border-radius:30px;padding:30px 38px;font-size:{fs}px;font-weight:600;line-height:1.55">{x}</div>'
def num(n, x, bg='#1A1A20', c=YB, fs=42): return row(n, x, bg, c, '#0B0B0D', '#fff', fs)
def src_(x): return f'<div style="font-size:26px;font-weight:500;line-height:1.6;color:#9a9aa2">{x}</div>'
def big(x, fs=190, c=YB): return f'<div style="font-size:{fs}px;font-weight:800;line-height:1.12;color:{c}">{x}</div>'

def cover(k, label, rupee, title, photo, mode):
    if mode == 'melt':  # A: cut-out fading softly into black
        m = 'radial-gradient(ellipse 62% 68% at 50% 46%, #000 64%, transparent 100%)'
        pic = ('<div class="abs" style="left:0;top:430px;width:1080px;height:920px;background:radial-gradient(ellipse 60% 55% at 50% 55%,#5a4a00 0%,#0B0B0D 72%)"></div>'
               f'<div class="abs" style="left:20px;top:420px;width:1040px;height:930px;overflow:hidden;-webkit-mask-image:{m};mask-image:{m}">'
               f'<img src="{b64(photo, "image/png")}" style="width:1040px;display:block"></div>'
               '<div class="abs" style="left:0;top:1120px;width:1080px;height:230px;background:linear-gradient(rgba(11,11,13,0),#0B0B0D 75%)"></div>')
    else:  # B: own background with black gradients top and bottom
        pic = (f'<img class="abs" src="{b64(photo, "image/jpeg")}" style="left:0;top:360px;width:1080px">'
               '<div class="abs" style="left:0;top:350px;width:1080px;height:230px;background:linear-gradient(#0B0B0D 12%,rgba(11,11,13,0))"></div>'
               '<div class="abs" style="left:0;top:1090px;width:1080px;height:260px;background:linear-gradient(rgba(11,11,13,0),#0B0B0D 72%)"></div>')
    shell(k, 1, label, pic + f'<div class="col chk" style="left:72px;top:100px;width:940px;height:390px;gap:6px;justify-content:flex-start;z-index:4">{big(rupee,160)}<div style="font-size:52px;font-weight:800;line-height:1.36;text-shadow:0 2px 14px #000">{title}</div></div>')

def cta(k, label, share, o1, o2, note, bg='#0B0B0D', c=YB):
    inner(k, 7, label, head(share, 64) + fam(760)
          + f'<div style="background:{c};color:#0B0B0D;border-radius:32px;padding:28px 36px;font-size:40px;font-weight:800;line-height:1.55">कमेंट में 1 या 2 लिखें<br>1 = {o1}<br>2 = {o2}</div>'
          + src_(note), bg, c, 30)

G1 = '#0E3B2E'; GC = '#FFCF4A'; C1 = '#17503E'
def girl(expr, size, c1, c2):
    return face(expr, size).replace('#E4572E', c1).replace('#2E86AB', c2)
L = 'NEW YEAR 2027 · पैसा resolution'

# =================== 24-25 Dec content ===================
def sipfv(m, years, rate=.12):
    v = 0
    for _ in range(years * 12): v = v * (1 + rate / 12) + m
    return v
SIP_H = sipfv(5000, 10); SIP_R = sipfv(5000, 5)
assert round(SIP_H / 1e5, 1) == 11.5 and round(SIP_R / 1e5, 1) == 4.1
assert min(round(40000 * .85), 25000) == 25000 and round(40000 * .85) == 34000
assert 20000 + 15000 + 10000 + 5000 == 50000

def duo(a, b, na, nb, c1, c2, size=330, bgc='#fff', fg='#0E3B2E'):
    cell = lambda e, p1, p2, n: f'<div style="display:flex;flex-direction:column;align-items:center">{girl(e,size,p1,p2)}<div style="background:{bgc};color:{fg};border-radius:30px;padding:4px 40px;font-size:38px;font-weight:800;margin-top:-6px">{n}</div></div>'
    return f'<div style="display:flex;justify-content:space-around">{cell(a,"#E4572E","#2E86AB",na)}{cell(b,"#7B2FBF","#D7263D",nb)}</div>'

# ---------- A 24 Dec 10:30: fraud 5-day rule (face_48 melt) ----------
L = 'ठगी हो जाए तो · पहले 5 दिन'
cover('a', L, '₹40,000', 'मौसी के खाते से पैसे गए… असली सवाल: अब पहले 5 दिन में क्या करें?', 'faces/cutouts/face_48_waist_orange.png', 'melt')
inner('a', 2, L, head('कहानी (उदाहरण)', 74) + cd('मौसी को “बैंक KYC” के नाम पर call आया। link खुला, और UPI से ₹40,000 निकल गए।') + cd('शर्म के मारे उन्होंने 3 दिन किसी को नहीं बताया।') + cd(f'यहीं सबसे बड़ी {sp("देरी",RD)} हो गई।'))
inner('a', 3, L, head(f'सबसे पहले {y("5 दिन")}', 80) + cd('रिपोर्ट की गई ख़बरों के मुताबिक, नए RBI ढाँचे में बैंक और 1930 / cybercrime.gov.in को 5 कैलेंडर दिन के अंदर बताना ज़रूरी बताया गया है') + cd('इसलिए चुप रहना सबसे महँगा पड़ता है'))
inner('a', 4, L, head(f'अभी करें {y("4 काम")}', 78) + num('1', 'card या UPI तुरंत block करवाएँ') + num('2', 'बैंक के official नंबर पर बताएँ') + num('3', '1930 पर call, और cybercrime.gov.in पर शिकायत') + num('4', 'SMS और screenshot संभालकर रखें'))
inner('a', 5, L, head('रिपोर्ट की गई राहत का नियम', 68) + cd('₹50,000 तक के नुक़सान पर: नुक़सान का 85% या ₹25,000, जो कम हो') + cd('हर ग्राहक को सिर्फ़ एक बार, और अपने आप नहीं मिलती') + f'<div style="background:{YB};color:#0B0B0D;border-radius:32px;padding:30px 38px;font-size:46px;font-weight:800;line-height:1.5">₹40,000 × 85% = ₹34,000<br>इनमें कम: ₹25,000</div>' + src_('उदाहरण। असली रक़म बैंक की जाँच पर निर्भर है'), gap=28)
inner('a', 6, L, head(f'इन बातों से {sp("बचें",RD)}', 78) + cd('“पैसा वापस दिलवा देंगे” कहने वाले को OTP, PIN या पैसे न दें', '#3a1414') + cd('अनजान link या APK न खोलें') + cd('बैंक फ़ोन पर PIN या OTP कभी नहीं माँगता'))
cta('a', L, f'ये अपने {y("family group")} में भेजें', 'पहले से पता था', 'आज पता चला', 'स्रोत: Outlook Money (21 दिसंबर 2026) की रिपोर्ट, 1930 / cybercrime.gov.in। कहानी उदाहरण है। नियम बैंक से पक्का करें। ' + FE)

# ---------- generic two-person story (green or navy) ----------
def twopost(k, label, bg, acc, cc, an, bn, cover_rupee, cover_title, cover_note, s2, s3, s4, s5, s6, cta_args):
    shell(k, 1, label, col(duo('think', 'confident', an, bn, 0, 0, 400) + big(cover_rupee, 170, acc)
          + f'<div style="font-size:54px;font-weight:800;line-height:1.36">{cover_title}</div>'
          + f'<div style="font-size:30px;font-weight:600;color:#cdd6f0">{cover_note}</div>', 110, 1130, 22), bg, acc)
    for i, b in zip(range(2, 7), (s2, s3, s4, s5, s6)): inner(k, i, label, b, bg, acc, 32)
    cta(k, label, *cta_args, bg=bg, c=acc)
def res2(n, inv, val, cc, acc): return f'<div style="background:{cc};border-radius:34px;padding:34px 40px"><div style="font-size:42px;font-weight:700;color:#cdd6f0">{n} · जमा किए {inv}</div><div style="font-size:92px;font-weight:800;color:{acc};line-height:1.35">{val}</div></div>'

# ---------- B 24 Dec 16:30: hike creep two cousins (green) ----------
L = 'सैलरी बढ़ी · अब क्या?'
twopost('b', L, G1, GC, C1, 'अमन', 'रवि', '₹10,000', 'दोनों भाइयों की सैलरी ₹10,000 बढ़ी… 10 साल बाद एक के पास कुछ नहीं, दूसरे के पास ₹11.5 लाख?', 'उदाहरण · 12% सालाना मानकर · गारंटी नहीं',
    head('इन्क्रीमेंट वाला महीना', 70) + duo('smile', 'smile', 'अमन', 'रवि', 0, 0, 260) + cd('अमन: पूरे ₹10,000 नए ख़र्च में, नया फ़ोन EMI और बाहर खाना', C1) + cd('रवि: ₹5,000 की SIP, बाकी ₹5,000 अपनी ख़ुशी पर', C1),
    head(f'10 साल बाद {sp("(12% मान लें)",GC)}', 66) + res2('अमन', '₹0 अतिरिक्त', '₹0 बचत', C1, GC) + res2('रवि', '₹6 लाख', 'लगभग ₹11.5 लाख', C1, GC) + t('रवि ने ख़ुशी नहीं छोड़ी, बस आधा हिस्सा पहले अलग रखा', 40, '#fff', 700),
    head(f'{sp("हिसाब",GC)} सीधा है', 76) + cd('₹5,000 × 12 महीने × 10 साल = ₹6 लाख जमा', C1) + cd('12% मानने पर लगभग ₹11.5 लाख', C1) + cd('बाज़ार गिरे तो रक़म कम भी हो सकती है', C1),
    head('अमन की गलती क्या थी?', 72) + cd('ख़र्च गलत नहीं था, पर बढ़ी हुई सैलरी अपने आप ख़र्च में बह गई', C1) + cd('“जितना मिला उतना ख़र्च” आदत को lifestyle creep कहते हैं', C1) + cd('नया ख़र्च EMI पर हो तो और भारी पड़ता है', C1),
    head('अपनी बारी: 3 सवाल', 76) + num('1', 'इस बार सैलरी कितनी बढ़ी?', C1, GC) + num('2', 'उसका आधा हिस्सा कितना हुआ?', C1, GC) + num('3', 'कौन सी तारीख़ को अलग रखेंगे?', C1, GC),
    (f'उस {sp("दोस्त",GC)} को भेजें जिसकी सैलरी अभी बढ़ी है', 'आधा हिस्सा अलग रखूँगा', 'पहले ख़र्च, फिर बचत', 'Mutual fund निवेश बाज़ार जोखिम के अधीन है। आँकड़े काल्पनिक उदाहरण हैं, गारंटी नहीं। ' + FE))

# ---------- C 24 Dec 20:30: bank sells insurance, consent (drawn face cover) ----------
L = 'बैंक में साइन करने से पहले'
shell('c', 1, L, f'<div class="abs" style="left:250px;top:110px">{face("worry",580)}</div><div class="abs" style="left:0;top:630px;width:1080px;height:80px;background:linear-gradient(rgba(11,11,13,0),#0B0B0D 60%)"></div>'
      + col(f'<div style="font-size:78px;font-weight:800;line-height:1.3">{y("₹50,000")} की कटौती… पापा तो सिर्फ़ FD कराने गए थे</div>'
            + f'<div style="background:#1A1A20;border-left:14px solid {YB};border-radius:24px;padding:26px 34px;font-size:40px;font-weight:700;line-height:1.55">साथ में एक “पॉलिसी” भी थमा दी गई थी। (उदाहरण)</div>', 710, 530, 30))
inner('c', 2, L, head('कहानी (उदाहरण)', 74) + cd('पापा ₹3 लाख की FD कराने बैंक गए। स्टाफ़ बोला: “साथ में ये एक फ़ॉर्म भी भर दीजिए।”') + cd('भरोसे में साइन हो गए। महीनों बाद statement में ₹50,000 premium दिखा।'))
inner('c', 3, L, head(f'रिपोर्ट किया गया {y("नया नियम")}', 70) + cd('समाचारों के मुताबिक, 1 जनवरी 2027 से बैंक को कोई भी product या insurance बेचने से पहले ग्राहक की साफ़ सहमति लेनी होगी') + cd('फ़ीस, चार्ज और जोखिम भी बताने होंगे'))
inner('c', 4, L, head(f'साइन से पहले {y("4 सवाल")}', 74) + num('1', 'ये FD है या insurance?') + num('2', 'premium कितना, कब तक?') + num('3', 'बीच में छोड़ें तो क्या कटेगा?') + num('4', 'free-look में policy लौटा सकते हैं?'))
inner('c', 5, L, head('“ना” कहना ठीक है', 80) + cd('FD या खाता खोलने के लिए policy लेना अपने आप ज़रूरी नहीं होता') + cd('दबाव डाले तो शांति से लिखित में माँगें', '#1A1A20') + cd('फ़ॉर्म की कॉपी हमेशा अपने पास रखें'))
inner('c', 6, L, head(f'पहले से ले ली है तो?', 78) + cd('policy के काग़ज़ और statement मिलाएँ') + cd('बैंक की शिकायत इकाई को लिखित में बताएँ') + cd('जवाब न मिले तो 30 दिन बाद cms.rbi.org.in पर शिकायत') + src_('free-look के दिन policy के हिसाब से अलग होते हैं'))
cta('c', L, f'ये अपने {y("पापा-मम्मी")} को भेजें', 'पहले सारे सवाल पूछे हैं', 'अब पूछूँगा', 'स्रोत: Outlook Money / JournalArta की रिपोर्ट (दिसंबर 2026), RBI शिकायत पोर्टल। कहानी उदाहरण है। नियम बैंक से पक्का करें। ' + FE)

# ---------- D 24 Dec 23:00: sale trap (light card, faceless, non-family) ----------
L = 'सेल का सच · उदाहरण'
def dsl(i, body, src=''): ch2(i, body, L, src)
dsl(1, big('₹4,999', 150, BL) + f'<div style="font-size:62px;font-weight:800;line-height:1.35">“50% OFF”… पर यही जैकेट दो हफ़्ते पहले ₹4,299 में थी?</div>' + t('उदाहरण, कोई ब्रांड नहीं', 32, '#667085', 600))
dsl(2, head('सेल का पोस्टर कहता है', 70) + card('MRP ₹9,999') + card('सेल क़ीमत ₹4,999') + card('“50% OFF”', '#FEF0C7', INK, 56) + t('पर MRP में कौन ख़रीदता था?', 42, INK, 700))
dsl(3, head('असली बचत किससे नापें?', 68) + card('सेल से 2 हफ़्ते पहले: ₹4,299') + card('सेल में: ₹4,999 + डिलीवरी ₹99') + card(f'फ़र्क़: ₹799 ज़्यादा', '#FEE4E2', '#B42318', 54))
dsl(4, head(f'सेल से पहले {sp("4 जाँच",BL)}', 74) + row('1', 'पिछले हफ़्तों की क़ीमत देखें', '#F2F4F7', BL, '#fff', INK, 40) + row('2', 'दो-तीन साइट पर वही मॉडल मिलाएँ', '#F2F4F7', BL, '#fff', INK, 40) + row('3', 'डिलीवरी और cod चार्ज जोड़ें', '#F2F4F7', BL, '#fff', INK, 40) + row('4', 'वापसी की नीति पढ़ें', '#F2F4F7', BL, '#fff', INK, 40))
dsl(5, head('“सिर्फ़ आज” का दबाव', 76) + card('countdown timer देखकर जल्दी में न ख़रीदें') + card('cart में डालें, 24 घंटे रुकें', '#ECFDF3', '#067647') + card('अगले दिन भी चाहिए, तो ही लें'))
dsl(6, head('अपना हिसाब लगाएँ', 76) + card('असली क़ीमत = सेल क़ीमत + डिलीवरी') + card('फिर सोचें: पिछली क़ीमत से कितनी बचत हुई?') + card('बचत ₹0 या कम हो तो रुक जाएँ', '#FEF0C7', INK))
dsl(7, head(f'ये उस दोस्त को भेजें जो हर {sp("सेल",BL)} में ख़रीदता है', 60) + fam(700) + card('कमेंट में 1 = जाँचकर ख़रीदता हूँ<br>2 = जल्दी में ले लेता हूँ', '#EEF4FF', INK, 40), 'क़ीमतें काल्पनिक उदाहरण हैं, किसी दुकान या ब्रांड का नहीं। ' + FE)

# ---------- E 25 Dec 10:30: recovery agent timing (cream PE) ----------
L = 'EMI छूटी तो · जानें अपने हक़'
def pe(i, body): pe2(i, pcol(body, 30), L)
pe(1, f'<div style="font-size:150px;font-weight:800;color:{COR};line-height:1.1">₹12,400</div><div style="font-size:60px;font-weight:800;line-height:1.35">भाई की एक EMI छूटी… रात 9:30 बजे call आया</div>' + t('उदाहरण · अपने हक़ जानें', 32, '#6b6252', 600))
pe(2, head('कहानी (उदाहरण)', 74) + card('भाई की एक EMI ₹12,400 छूट गई।', '#fff', PI, 42) + card('रात 9:30 बजे recovery एजेंट का call आया, फिर सुबह 7 बजे।', '#fff', PI, 42) + card('पूरा घर घबरा गया, किसी को नहीं पता था कि नियम क्या है।', '#fff', PI, 42))
pe(3, head('रिपोर्ट किया गया नियम', 70) + card('समाचारों के मुताबिक, 1 जनवरी 2027 से recovery एजेंट सुबह 8 से शाम 7 बजे के बीच ही संपर्क कर सकेंगे', '#fff', PI, 42) + card('पहली visit से पहले नोटिस की बात एक ही रिपोर्ट में है, उसे बैंक से पक्का करें', '#fff', PI, 40))
pe(4, head('बातचीत में याद रखें', 74) + card('धमकी या बदतमीज़ी का हक़ किसी को नहीं', '#fff', PI, 42) + card('call का समय, नंबर और नाम नोट करें', '#fff', PI, 42) + card('घर के बाकी लोगों को पैसों की बात बताना ज़रूरी नहीं है', '#fff', PI, 40))
pe(5, head(f'EMI छूट गई? {sp("3 क़दम",COR)}', 72) + card('1. पहले ख़ुद बैंक को बताएँ, तारीख़ या विकल्प पूछें', '#fff', PI, 42) + card('2. जो भी बात हो, लिखित में माँगें', '#fff', PI, 42) + card('3. अगली EMI के लिए पैसा अलग रखें', '#fff', PI, 42))
pe(6, head('शिकायत कहाँ?', 78) + card('पहले बैंक या NBFC की शिकायत इकाई को लिखें', '#fff', PI, 42) + card('30 दिन में जवाब न मिले या असंतुष्ट हों, तो cms.rbi.org.in', '#fff', PI, 42) + card('धोखाधड़ी लगे तो 1930', '#fff', PI, 42))
pe(7, head(f'ये उस घर में भेजें जहाँ {sp("EMI",COR)} चल रही है', 62) + fam(700) + f'<div style="background:{COR};color:#fff;border-radius:32px;padding:26px 36px;font-size:40px;font-weight:800;line-height:1.55">कमेंट में 1 = मुझे ये नियम पता था<br>2 = अब पता चला</div>' + t('स्रोत: Outlook Money / JournalArta (दिसंबर 2026), RBI। कहानी उदाहरण है। ' + FE, 24, '#6b6252', 500))

# ---------- F 25 Dec 16:30: rent two friends (navy) ----------
L = 'किराया vs बचत'
NV2 = '#1b2850'
twopost('f', L, NAVY, Y, NV2, 'अंकित', 'रोहित', '₹5,000', 'दोनों की सैलरी ₹25,000… किराए में ₹5,000 का फ़र्क़ 5 साल में कितना बन जाता है?', 'उदाहरण · 12% सालाना मानकर · गारंटी नहीं',
    head('दोनों दोस्त, एक जैसी सैलरी', 66) + duo('smile', 'think', 'अंकित', 'रोहित', 0, 0, 260, '#fff', NAVY) + box('अंकित: अकेले फ़्लैट, किराया ₹9,000') + box('रोहित: रूम शेयर, किराया ₹4,000'),
    head('सीधा फ़र्क़', 78) + box('किराए का फ़र्क़: ₹9,000 − ₹4,000 = ₹5,000 महीना') + box('रोहित ने वही ₹5,000 हर महीने SIP में डाले') + box('अंकित की प्राइवेसी बढ़ी, पर बचत नहीं'),
    head(f'5 साल बाद {sp("(12% मान लें)",Y)}', 68) + res2('अंकित', '₹0 अतिरिक्त', '₹0', NV2, Y) + res2('रोहित', '₹3 लाख', 'लगभग ₹4.1 लाख', NV2, Y),
    head(f'कौन सही है? {sp("दोनों",Y)} भी हो सकते हैं', 66) + box('अकेले रहना कई बार ज़रूरत होती है') + box('पर अपनी बचत का हिसाब भी साथ चले') + box('किराया, सफ़र और सुकून तीनों जोड़कर देखें'),
    head('अपना किराया जाँचें', 76) + num('1', 'सैलरी का कितना % किराया है?', NV2, Y) + num('2', 'किराया घटे तो कितना बचेगा?', NV2, Y) + num('3', 'वो रक़म कहाँ जाएगी?', NV2, Y),
    (f'उस {sp("दोस्त",Y)} को भेजें जो अकेले फ़्लैट ढूँढ रहा है', 'किराया कम करूँगा', 'आराम पहले', 'Mutual fund निवेश बाज़ार जोखिम के अधीन है। आँकड़े काल्पनिक उदाहरण हैं, गारंटी नहीं। ' + FE))

# ---------- G 25 Dec 20:30: APK card scam (face_84 melt) ----------
L = 'शादी का कार्ड · ठगी से सावधान'
cover('g', L, '₹2,35,000', 'व्हाट्सऐप पर “शादी का कार्ड” आया… पापा ने खोला, फिर खाता ख़ाली?', 'faces/cutouts/face_84_close_blackembroid.png', 'melt')
inner('g', 2, L, head('कहानी (उदाहरण)', 74) + cd('पापा के व्हाट्सऐप पर “शर्मा जी की बेटी की शादी का कार्ड.apk” आया।') + cd('उन्होंने file खोली और install कर दी। कुछ घंटे बाद बैंक से ₹2,35,000 निकल चुके थे।'))
inner('g', 3, L, head(f'कार्ड {y("फ़ाइल")} कैसे हुआ?', 72) + cd('असली कार्ड फ़ोटो या PDF होता है, “.apk” नहीं') + cd(f'APK एक app file है। ये फ़ोन के SMS और बैंक app तक पहुँच माँग सकती है', '#3a1414') + cd('जान-पहचान वाले का नंबर भी हैक हो सकता है'))
inner('g', 4, L, head(f'{y("3 निशान")} जो बताते हैं', 76) + num('1', 'फ़ाइल का नाम .apk पर ख़त्म') + num('2', 'install की अनुमति माँगना') + num('3', 'SMS या contacts की permission माँगना'))
inner('g', 5, L, head(f'अगर खोल दी, तो {sp("तुरंत",RD)}', 70) + num('1', 'फ़ोन का इंटरनेट बंद करें') + num('2', 'बैंक को official नंबर से बताएँ, card और UPI block') + num('3', '1930 पर call, cybercrime.gov.in पर शिकायत') + num('4', 'app हटाएँ, सारे पासवर्ड बदलें'))
inner('g', 6, L, head('घर के फ़ोन में ये करें', 76) + cd('अनजान स्रोत से install की अनुमति बंद रखें') + cd('app सिर्फ़ Play Store से लें') + cd('कार्ड भेजने वाले को call करके पूछ लें'))
cta('g', L, f'ये अपने {y("family group")} में भेजें', 'पापा को बता दिया', 'अभी बताऊँगा', 'स्रोत: 1930 / cybercrime.gov.in। कहानी और रक़म उदाहरण हैं। ' + FE)

# ---------- H 25 Dec 23:00: bonus 4 dabbe (face_38 grad) ----------
L = 'बोनस आया · 4 डिब्बे'
cover('h', L, '₹50,000', 'बोनस आया… मम्मी बोलीं: सब मत उड़ाओ, चार डिब्बे बना लो', 'faces/web/face_38_close_green.jpg', 'grad')
inner('h', 2, L, head('कहानी (उदाहरण)', 74) + cd('साल के आख़िर में ₹50,000 का बोनस आया।') + cd('मम्मी ने काग़ज़ पर चार डिब्बे बनाए और हर डिब्बे में एक रक़म लिखी।') + cd('“पहले डिब्बे, फिर ख़र्चा,” वो बोलीं।'))
def dab(i, n, amt, name, why): inner('h', i, L, f'<div style="font-size:120px;font-weight:800;color:{YB};line-height:1.1">डिब्बा {n}</div>' + big(amt, 150) + head(name, 70) + cd(why), gap=30)
dab(3, 1, '₹20,000', 'इमरजेंसी फंड', 'अचानक ख़र्च के लिए अलग रखें, UPI वाले खाते से दूर')
dab(4, 2, '₹15,000', 'महँगा कर्ज़ पहले', 'credit card या छोटे लोन की बाकी रक़म घटाएँ')
dab(5, 3, '₹10,000', 'बीमा और काग़ज़', 'premium की तारीख़, nominee और policy की कॉपी')
dab(6, 4, '₹5,000', 'अपने लिए', 'बिना अपराधबोध के ख़र्च करें, ये भी योजना का हिस्सा है')
cta('h', L, f'ये अपने {y("family group")} में भेजें', 'डिब्बे बना लूँगा', 'पहले ही बनाए हैं', 'सभी रक़म उदाहरण हैं, हर घर का हिसाब अलग होता है। ' + FE)

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for k, h in S.items():
            await pg.set_content(BASE % h); await pg.wait_for_timeout(300)
            bad = await pg.evaluate("""()=>[...document.querySelectorAll('.chk')].map(c=>{const r=c.getBoundingClientRect();const k=[...c.children].map(x=>x.getBoundingClientRect());const top=Math.min(...k.map(a=>a.top)),bot=Math.max(...k.map(a=>a.bottom));return [Math.round(r.top-top),Math.round(bot-r.bottom),c.scrollWidth-c.clientWidth]}).filter(a=>a[0]>4||a[1]>4||a[2]>2)""")
            if bad: print('OVERFLOW', k, bad)
            await pg.screenshot(path=f'{OUT}/{k}.png')
        await b.close()
asyncio.run(main())
PRE = {'a': 'a', 'b': 'b', 'c': 'c', 'd': 'ch', 'e': 'pe', 'f': 'f', 'g': 'g', 'h': 'h'}
sh = Image.new('RGB', (7 * 300, 8 * 375), '#ff00ff')
for r, (k, pre) in enumerate(PRE.items()):
    for i in range(7):
        sh.paste(Image.open(f'{OUT}/{pre}_{i+1}.png').convert('RGB').resize((296, 371)), (i * 300 + 2, r * 375 + 2))
sh.save(f'{OUT}/contact.jpg', quality=80)
print('ok', len(S))
