# render_dec27.py : 26-27 Dec posts (phone update, EMI vs FD, bank-hack fake call, credit score, toll e-notice, bank holiday payments, senior FD TDS, AI loan questions)
# usage: python3 render_dec27.py <outdir> [repo_root]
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


def duo(a, b, na, nb, c1, c2, size=330, bgc='#fff', fg='#0E3B2E'):
    cell = lambda e, p1, p2, n: f'<div style="display:flex;flex-direction:column;align-items:center">{girl(e,size,p1,p2)}<div style="background:{bgc};color:{fg};border-radius:30px;padding:4px 40px;font-size:38px;font-weight:800;margin-top:-6px">{n}</div></div>'
    return f'<div style="display:flex;justify-content:space-around">{cell(a,"#E4572E","#2E86AB",na)}{cell(b,"#7B2FBF","#D7263D",nb)}</div>'
def twopost(k, label, bg, acc, cc, an, bn, cover_rupee, cover_title, cover_note, s2, s3, s4, s5, s6, cta_args):
    shell(k, 1, label, col(duo('think', 'confident', an, bn, 0, 0, 400) + big(cover_rupee, 170, acc)
          + f'<div style="font-size:54px;font-weight:800;line-height:1.36">{cover_title}</div>'
          + f'<div style="font-size:30px;font-weight:600;color:#cdd6f0">{cover_note}</div>', 110, 1130, 22), bg, acc)
    for i, b in zip(range(2, 7), (s2, s3, s4, s5, s6)): inner(k, i, label, b, bg, acc, 32)
    cta(k, label, *cta_args, bg=bg, c=acc)
def res2(n, inv, val, cc, acc): return f'<div style="background:{cc};border-radius:34px;padding:34px 40px"><div style="font-size:42px;font-weight:700;color:#cdd6f0">{n} · जमा किए {inv}</div><div style="font-size:92px;font-weight:800;color:{acc};line-height:1.35">{val}</div></div>'

def emi(P, r, n):
    i = r / 1200
    return P * i * (1 + i) ** n / ((1 + i) ** n - 1)
assert round(emi(3e6, 8.5, 240)) == 26035 and round(emi(3e6, 9, 240)) == 26992 and (26992 - 26035) * 12 == 11484
assert 500000 * 0.005 == 2500
_e = lambda r: emi(3e5, r, 36)
assert round(_e(11)) == 9822 and round(_e(15)) == 10400
assert round(_e(11) * 36 - 3e5) == 53578 and round(_e(15) * 36 - 3e5) == 74386 and 74386 - 53578 == 20808
assert round(emi(5e5, 12, 36)) == 16607 and round(emi(5e5, 12, 36) * 36 - 5e5) == 97858
LB2 = '#667085'
def cardc(x, bg='#F2F4F7', fg=INK, fs=41): return card(x, bg, fg, fs)
def pc(x, fs=42, bg='#fff'): return f'<div style="background:{bg};color:{PI};border-radius:30px;padding:28px 34px;font-size:{fs}px;font-weight:600;line-height:1.6">{x}</div>'
def lrow(k, x, fs=40): return row(k, x, '#F2F4F7', BL, '#fff', INK, fs)

# ---------- A 26 Dec 10:30: phone update 4 checks (light) ----------
L = 'फ़ोन अपडेट से पहले'
def A(i, body, src=''): ch2(i, body, L, src)
A(1, big('₹38,000', 150, BL) + f'<div style="font-size:60px;font-weight:800;line-height:1.35">“Update available” का link खोला… मम्मी के फ़ोन से ₹38,000 गए?</div>' + t('उदाहरण · कोई ब्रांड नहीं', 32, LB2, 600))
A(2, head('कहानी (उदाहरण)', 74) + cardc('मम्मी के व्हाट्सऐप पर आया: “आपके फ़ोन का नया update तैयार है, यहाँ दबाएँ।”') + cardc('उन्होंने file install कर दी। अगले दिन बैंक से ₹38,000 कट गए।') + cardc('असली update ऐसे link से नहीं आता', '#FEE4E2', '#B42318'))
A(3, head(f'बड़ा update? पहले {sp("4 जाँच",BL)}', 70) + lrow('1', 'ज़रूरी photos और contacts का backup') + lrow('2', 'फ़ोन में कम से कम 5 GB जगह (आम सलाह)') + lrow('3', 'battery 50% से ऊपर, या charger लगा हो') + lrow('4', 'Wi-Fi चालू, मोबाइल डेटा नहीं'), 'ये आम सलाह है। सही आँकड़े अपने फ़ोन के ब्रांड से पक्का करें।')
A(4, head('backup पहले क्यों?', 76) + cardc('update बीच में रुके तो data जाने का डर रहता है') + cardc('photos और chats cloud में हों तो फ़ोन बदलना भी आसान') + cardc('backup बनाना free और 10 मिनट का काम है', '#ECFDF3', '#067647'))
A(5, head(f'नक़ली update की {sp("पहचान",'#B42318')}', 70) + cardc('व्हाट्सऐप, SMS या अनजान link से आए') + cardc('file का नाम “.apk” पर ख़त्म') + cardc('install के लिए “अनजान स्रोत” की अनुमति माँगे', '#FEE4E2', '#B42318'))
A(6, head('सही तरीक़ा क्या है?', 78) + cardc('फ़ोन की Settings खोलें, वहाँ “System update” या “Software update” देखें') + cardc('app update सिर्फ़ Play Store से') + cardc('गड़बड़ लगे तो बैंक और 1930 को बताएँ'), 'menu का नाम हर ब्रांड में थोड़ा अलग हो सकता है।')
A(7, head(f'ये उस घर में भेजें जहाँ {sp("मम्मी-पापा",BL)} व्हाट्सऐप चलाते हैं', 58) + fam(700) + card('कमेंट में 1 = आज backup बनाऊँगा<br>2 = मम्मी को बता दूँगा', '#EEF4FF', INK, 40), 'कहानी और रक़म उदाहरण हैं। ' + FE)
mv('ch', 'a')

# ---------- B 26 Dec 16:30: EMI vs FD two people (green) ----------
L = 'ब्याज दर बढ़ी · EMI और FD'
twopost('b', L, G1, GC, C1, 'विकास', 'मीना', '₹957', 'ब्याज दर 0.5% बढ़ी… विकास की EMI ₹957 बढ़ी, मीना की FD ₹2,500 साल ज़्यादा कमाएगी?', 'उदाहरण · मानी हुई दरें · गारंटी नहीं',
    head('एक ही ख़बर, दो घर', 72) + duo('think', 'smile', 'विकास', 'मीना', 0, 0, 260) + box('विकास: ₹30 लाख का होम लोन, 20 साल, दर 8.5% से 9.0% (मानी हुई)') + box('मीना: ₹5 लाख की FD, नई दर 0.5% ज़्यादा'),
    head('विकास की EMI', 76) + cd('पहले: ₹26,035 महीना', C1) + cd('अब: ₹26,992 महीना', C1) + f'<div style="background:{GC};color:#0E3B2E;border-radius:32px;padding:30px 38px;font-size:46px;font-weight:800;line-height:1.5">फ़र्क़ ₹957 महीना<br>यानी साल में ₹11,484</div>' + t('दर पूरी तरह लागू मानकर, अवधि वही', 30, '#cdd6f0', 600),
    head('मीना की FD', 76) + cd('₹5,00,000 × 0.5% = ₹2,500 साल', C1) + cd('सादा ब्याज, tax से पहले, नई FD पर', C1) + cd('FD का ब्याज taxable होता है', C1),
    head(f'दोनों की {sp("सीख",GC)}', 78) + cd('पुरानी FD की दर आम तौर पर तय रहती है, नई दर नई FD पर लगती है', C1) + cd('लोन floating है तो दर बदलने पर EMI या अवधि बदल सकती है', C1) + cd('हर बैंक का नियम अलग, काग़ज़ देखें', C1),
    head('अपनी बारी: 3 जाँच', 76) + num('1', 'लोन की दर fixed है या floating?', C1, GC) + num('2', 'दर बदलने की तारीख़ कौन सी है?', C1, GC) + num('3', 'FD की maturity कब है?', C1, GC),
    (f'उस {sp("दोस्त",GC)} को भेजें जिसकी EMI चल रही है', 'दर देखूँगा', 'सब ठीक है', 'आँकड़े मानी हुई दरों के उदाहरण हैं, RBI की किसी घोषणा के नहीं। गारंटी नहीं। ' + FE))

# ---------- C 26 Dec 20:30: bank hack news then fake call (face_02 melt) ----------
L = 'ख़बर के बाद आया “बैंक” का call'
cover('c', L, '₹86,000', 'बैंक हैक की ख़बर पढ़ी… उसी शाम “बैंक से” call आया', 'faces/cutouts/face_02_close_black.png', 'melt')
inner('c', 2, L, head('कहानी (उदाहरण)', 74) + cd('पापा ने सुबह एक बैंक पर साइबर हमले की ख़बर पढ़ी।') + cd('शाम को call आया: “आपका खाता सुरक्षित करना है, OTP बताइए।”') + cd(f'घबराहट में OTP दे दिया। {y("₹86,000")} निकल गए।'))
inner('c', 3, L, head(f'ठग ख़बर का {y("फ़ायदा")} क्यों उठाते हैं?', 70) + cd('डर और जल्दी, दोनों एक साथ बनते हैं') + cd('ख़बर में किसी बैंक का नाम आना, आपके खाते से पैसे जाना नहीं होता', '#1A1A20') + cd('घबराएँ नहीं, पहले अपने बैंक app में statement देखें'))
inner('c', 4, L, head(f'call आए तो {y("4 काम")}', 78) + num('1', 'call तुरंत काट दें') + num('2', 'OTP, PIN, CVV किसी को नहीं') + num('3', 'बैंक के official नंबर पर ख़ुद call करें') + num('4', 'SMS alert चालू रखें'))
inner('c', 5, L, head('बैंक कभी नहीं माँगता', 78) + cd('OTP या UPI PIN', '#3a1414') + cd('card का पूरा नंबर और CVV', '#3a1414') + cd('link भेजकर app install करवाना', '#3a1414'))
inner('c', 6, L, head(f'अगर बता दिया, तो {sp("तुरंत",RD)}', 70) + num('1', 'बैंक को official नंबर से बताएँ, card और UPI block') + num('2', '1930 पर call') + num('3', 'cybercrime.gov.in पर शिकायत') + src_('कहानी और रक़म उदाहरण हैं। बैंक साइबर हमले की ख़बर की जानकारी अलग से पक्की करें।'))
cta('c', L, f'ये अपने {y("family group")} में भेजें', 'पापा को बता दिया', 'अभी बताऊँगा', '1930 / cybercrime.gov.in। कहानी उदाहरण है। ' + FE)

# ---------- D 26 Dec 23:00: credit score myth (cream) ----------
L = 'क्रेडिट स्कोर · सच या झूठ'
def D(i, body): pe2(i, pcol(body, 30), L)
D(1, f'<div style="font-size:150px;font-weight:800;color:{COR};line-height:1.1">₹20,800</div><div style="font-size:56px;font-weight:800;line-height:1.35">₹3 लाख का लोन, दो दोस्त… सिर्फ़ स्कोर के फ़र्क़ से ब्याज में लगभग ₹20,800 ज़्यादा?</div>' + t('उदाहरण · मानी हुई दरें 11% और 15%', 32, '#6b6252', 600))
D(2, head('एक जैसा लोन', 76) + pc('रेखा: स्कोर अच्छा, मानी हुई दर 11%') + pc('सीमा: स्कोर कम, मानी हुई दर 15%') + pc('दोनों: ₹3 लाख, 36 महीने'))
D(3, head('हिसाब', 76) + ps('रेखा की EMI', '₹9,822') + ps('सीमा की EMI', '₹10,400') + ps('रेखा का कुल ब्याज', '₹53,578') + ps('सीमा का कुल ब्याज', '₹74,386') + t('फ़र्क़ लगभग ₹20,800', 44, COR, 800), )
D(4, head('अपना स्कोर देखने से गिरता है?', 66) + pc('नहीं। अपनी जाँच को soft check कहते हैं, स्कोर पर असर नहीं') + pc('लोन के लिए आवेदन पर बैंक की जाँच अलग होती है') + pc('इसलिए बार-बार आवेदन न करें'))
D(5, head('साल में एक बार free रिपोर्ट', 66) + pc('RBI नियम के मुताबिक़ (रिपोर्ट के अनुसार), हर credit bureau से साल में एक बार पूरी रिपोर्ट मुफ़्त मिलती है') + pc('रिपोर्ट में ग़लती दिखे तो bureau और बैंक को लिखकर सुधरवाएँ') + t('तारीख़ और शर्तें bureau की साइट पर पक्की करें', 30, '#6b6252', 500))
D(6, head('स्कोर के लिए 3 आदतें', 72) + pc('EMI और card का बिल समय पर') + pc('card की limit का बहुत बड़ा हिस्सा न भरें (आम सलाह)') + pc('बिना ज़रूरत नए लोन के लिए आवेदन न करें'))
D(7, head(f'ये उस दोस्त को भेजें जो {sp("लोन",COR)} लेने वाला है', 60) + fam(700) + f'<div style="background:{COR};color:#fff;border-radius:32px;padding:26px 36px;font-size:40px;font-weight:800;line-height:1.55">कमेंट में 1 = स्कोर देख चुका हूँ<br>2 = अब देखूँगा</div>' + t('दरें और रक़म मानी हुई उदाहरण हैं, किसी बैंक की नहीं। ' + FE, 24, '#6b6252', 500))
mv('pe', 'd')

# ---------- E 27 Dec 10:30: toll e-notice (navy) ----------
L = 'टोल e-notice · सच या ठगी'
BX = '#1b2850'
shell('e', 1, L, col(big('₹150', 170, Y) + f'<div style="font-size:58px;font-weight:800;line-height:1.36">“टोल ₹150 बाकी है” SMS आया… link से भरें या नहीं?</div>' + t('उदाहरण · असली नंबर या link नहीं', 32, '#cdd6f0', 600), 120, 1120, 30), NAVY, Y)
inner('e', 2, L, head('कहानी (उदाहरण)', 74) + cd('चाचा की गाड़ी का FASTag balance कम था, टोल कट नहीं पाया।', BX) + cd('कुछ घंटे बाद SMS आया: “टोल बाकी, इस link पर भरें।”', BX) + cd('सवाल: SMS असली है या नक़ली?', BX), NAVY, Y, 32)
inner('e', 3, L, head('रिपोर्ट किया गया नियम', 70) + cd('ख़बरों के मुताबिक़, 17 मार्च 2026 से unpaid टोल पर e-notice (SMS, email, app या portal) भेजा जा सकता है', BX, 40) + cd('72 घंटे में भरें तो सिर्फ़ असली टोल, उसके बाद up to दोगुना', BX, 40) + src_('ये समाचार रिपोर्ट हैं। नियम का पूरा पाठ और portal का नाम सरकारी साइट से पक्का करें।'), NAVY, Y, 30)
inner('e', 4, L, head(f'₹150 का {y("हिसाब")}', 76) + cd('72 घंटे में: ₹150', BX) + cd('उसके बाद: up to ₹300', BX) + cd('15 दिन तक न भरा, न लड़ा: गाड़ी की सेवाओं पर रोक की रिपोर्ट', BX, 40), NAVY, Y, 32)
inner('e', 5, L, head(f'पर नक़ली SMS भी {sp("आते हैं",RD)}', 70) + cd('ठग “टोल बाकी” के नाम पर link भेजते हैं', '#3a1414') + cd('नोटिस असली लगे, तब भी SMS का link न दबाएँ', '#3a1414') + cd('link पर कार्ड या UPI PIN डालने से पहले रुकें', '#3a1414'), NAVY, Y, 32)
inner('e', 6, L, head(f'सही जाँच, {y("3 क़दम")}', 78) + num('1', 'FASTag app या बैंक app में ख़ुद जाकर बकाया देखें') + num('2', 'portal या app का पता सरकारी साइट से लें, SMS से नहीं') + num('3', 'OTP, PIN, UPI PIN किसी को नहीं'), NAVY, Y, 32)
cta('e', L, f'ये अपने {y("family group")} में भेजें', 'अब जाँचकर भरूँगा', 'पहले से जानता था', 'स्रोत: Business Today (18 मार्च 2026) की रिपोर्ट। कहानी और रक़म उदाहरण हैं। ' + FE, NAVY, Y)

# ---------- F 27 Dec 16:30: bank holiday payments (light) ----------
L = 'बैंक की छुट्टी · पैसा कब पहुँचे'
def F(i, body, src=''): ch2(i, body, L, src)
F(1, big('₹8,500', 150, BL) + f'<div style="font-size:60px;font-weight:800;line-height:1.35">रविवार को बिजली बिल ₹8,500 भरना है… बैंक बंद है, payment होगा?</div>' + t('उदाहरण', 32, LB2, 600))
F(2, head('छुट्टी में क्या चलता है?', 70) + lrow('1', 'UPI: रिपोर्ट के मुताबिक़ 24x7, छुट्टी में भी', 38) + lrow('2', 'IMPS: रिपोर्ट के मुताबिक़ 24x7, छुट्टी में भी', 38) + lrow('3', 'NEFT: रिपोर्ट के मुताबिक़ 24x7, पर batch में पहुँचता है', 38), 'सीमा हर बैंक की अलग होती है। नियम बैंक या RBI से पक्का करें।')
F(3, head('क्या नहीं चलता?', 78) + cardc('बैंक की शाखा और locker बंद') + cardc('cheque अगले working day पर क्लियर होता है') + cardc('DD और काग़ज़ी काम working day पर'))
F(4, head('auto-debit छुट्टी में भी', 72) + cardc('रिपोर्ट के मुताबिक़ NACH सभी दिन चलता है') + cardc('EMI या SIP की तारीख़ छुट्टी पर पड़े, तब भी पैसा कट सकता है') + cardc('खाते में balance रखें, वरना bounce charge', '#FEF0C7', INK))
F(5, head(f'साल के आख़िर में {sp("3 काम",BL)}', 68) + lrow('1', 'बिजली, फ़ोन, बीमा के बिल की last date') + lrow('2', 'EMI की तारीख़ और खाते का balance') + lrow('3', 'SIP की तारीख़, calendar में लिखें'))
F(6, head('सही तरीक़ा चुनें', 78) + cardc('आज ही पहुँचना है: UPI या IMPS') + cardc('बड़ी रक़म: पहले बैंक की limit देखें') + cardc('cheque: working day जोड़कर चलें'))
F(7, head(f'ये उस घर में भेजें जहाँ {sp("बिल",BL)} आख़िरी दिन भरते हैं', 58) + fam(700) + card('कमेंट में 1 = आज ही भर दूँगा<br>2 = आख़िरी दिन ही भरता हूँ', '#EEF4FF', INK, 40), 'स्रोत: Paytm Blog, CareerIndia (2026) की रिपोर्ट। उदाहरण है। ' + FE)
mv('ch', 'f')

# ---------- G 27 Dec 20:30: papa FD TDS (face_08 melt) ----------
L = 'पापा की FD · TDS'
cover('g', L, '₹1 लाख', 'पापा की FD का ब्याज ₹1 लाख के पार गया… बैंक ने TDS क्यों काटा?', 'faces/cutouts/face_08_close_bindi.png', 'melt')
inner('g', 2, L, head('कहानी (उदाहरण)', 74) + cd('पापा सीनियर सिटीज़न हैं, उनकी FD का सालाना ब्याज ₹1 लाख से ऊपर गया।') + cd('बैंक ने बिना बताए TDS काट लिया। पापा को लगा कि कोई गड़बड़ हुई है।'))
inner('g', 3, L, head(f'रिपोर्ट किया गया {y("नियम")}', 70) + cd('ख़बरों के मुताबिक़, सीनियर सिटीज़न के लिए ब्याज ₹1 लाख सालाना से ऊपर जाने पर बैंक आम तौर पर 10% TDS काटता है (PAN दिया हो तो)') + src_('स्रोत: Business Today (18 दिसंबर 2026)। नियम बैंक या income tax साइट से पक्का करें।'))
inner('g', 4, L, head(f'TDS से बचने का {y("फ़ॉर्म")}', 70) + cd('60 साल या उससे ऊपर वाले, जिनका कुल tax बनता ही नहीं, वे घोषणा-पत्र दे सकते हैं') + cd('रिपोर्ट के मुताबिक़ ये हर वित्त वर्ष की शुरुआत में देना होता है') + cd('फ़ॉर्म का नाम 15H है, और रिपोर्ट में नए Act के Form 121 की बात भी है: बैंक से पक्का करें'))
inner('g', 5, L, head('बजट 2027 की चर्चा', 76) + cd('सुझाव आया है कि सीनियर सिटीज़न के ब्याज पर TDS हटे या घटे') + cd(f'पर ये सिर्फ़ {y("सुझाव")} है, अभी नियम नहीं', '#1A1A20') + cd('बजट के फ़ैसले तक पुराना नियम मानें'))
inner('g', 6, L, head(f'पापा के लिए {y("3 जाँच")}', 76) + num('1', 'FD में PAN सही जुड़ा है?') + num('2', 'साल की शुरुआत में बैंक से फ़ॉर्म पूछें') + num('3', 'TDS कटा हो तो tax statement में देखें, ज़रूरत पर ITR में refund माँगें'))
cta('g', L, f'ये अपने {y("पापा-मम्मी")} को भेजें', 'फ़ॉर्म पूछूँगा', 'पहले ही भर दिया', 'स्रोत: Business Today (18 दिसंबर 2026, 3 जुलाई 2026)। कहानी उदाहरण है। tax के लिए CA से पूछें। ' + FE)

# ---------- H 27 Dec 23:00: AI loan questions (purple chat) ----------
PU = '#150F2E'; PA = '#B8A4FF'; BU = '#2b2257'
def bub(x, c=PA): return f'<div style="background:{BU};border-left:12px solid {c};border-radius:28px;padding:28px 34px;font-size:40px;font-weight:600;line-height:1.55">{x}</div>'
L = 'AI से पूछें · लोन से पहले'
shell('h', 1, L, col(big('₹97,858', 150, PA) + f'<div style="font-size:56px;font-weight:800;line-height:1.36">₹5 लाख का लोन, 3 साल: कुल ब्याज लगभग ₹97,858? AI से ये 3 सवाल पूछें</div>' + t('उदाहरण · मानी हुई दर 12%', 32, '#c9bfff', 600), 120, 1120, 30), PU, PA)
inner('h', 2, L, head('सवाल 1: हिसाब', 76) + bub('“₹5 लाख, 12% सालाना, 36 महीने। EMI और कुल ब्याज बताओ।”') + cd('जवाब का नमूना: EMI लगभग ₹16,607, कुल ब्याज लगभग ₹97,858', BU, 40) + src_('गणना हमेशा बैंक के calculator से मिलाएँ।'), PU, PA, 30)
inner('h', 3, L, head('सवाल 2: छिपे चार्ज', 76) + bub('“Loan agreement में processing fee, prepayment charge और late fee कहाँ देखूँ? 3 बिंदु में बताओ।”') + cd('AI बताएगा कहाँ देखना है। असली रक़म आपके काग़ज़ में होती है।', BU, 40), PU, PA, 30)
inner('h', 4, L, head('सवाल 3: दर का फ़र्क़', 76) + bub('“Floating और fixed दर का फ़र्क़ आसान हिंदी में, एक उदाहरण के साथ बताओ।”') + cd('उदाहरण से समझ आता है कि दर बदलने पर EMI पर क्या असर पड़ेगा', BU, 40), PU, PA, 30)
inner('h', 5, L, head(f'AI को ये कभी {sp("न दें",RD)}', 74) + cd('आधार या PAN नंबर', '#3a1414') + cd('खाते या card का नंबर, OTP, PIN', '#3a1414') + cd('पूरा bank statement', '#3a1414'), PU, PA, 32)
inner('h', 6, L, head('AI की जाँच कैसे करें', 74) + num('1', 'EMI को बैंक के calculator से मिलाएँ', BU, PA) + num('2', 'फ़ीस और शर्तें बैंक के काग़ज़ में पढ़ें', BU, PA) + num('3', 'AI ग़लत हो सकता है, आख़िरी बात बैंक की', BU, PA), PU, PA, 32)
cta('h', L, f'ये उस दोस्त को भेजें जो {sp("लोन",PA)} ले रहा है', 'AI से पूछूँगा', 'बैंक से पूछूँगा', 'आँकड़े मानी हुई दर के उदाहरण हैं। AI सलाहकार नहीं है। ' + FE, PU, PA)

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
PRE = list('abcdefgh')
sh = Image.new('RGB', (7 * 300, 8 * 375), '#ff00ff')
for r, pre in enumerate(PRE):
    for i in range(7):
        sh.paste(Image.open(f'{OUT}/{pre}_{i+1}.png').convert('RGB').resize((296, 371)), (i * 300 + 2, r * 375 + 2))
sh.save(f'{OUT}/contact.jpg', quality=80)
print('ok', len(S))
