# render_dec23.py : 23 Dec posts (black-bold Rajni: unclaimed deposits, bank SMS rule; drawn trend: New Year step-up SIP, year-end 5 money checks)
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

# ---- A: 10:30 unclaimed deposits (face_07, grad) ----
L = 'मेरे घर की कहानी'
cover('a', L, '₹18,400', 'दादी की पुरानी पासबुक मिली… पैसा खाते में था, घर में किसी को पता नहीं था', 'faces/web/face_07_close_blue.jpg', 'grad')
inner('a', 2, L, head('अलमारी साफ़ करते हुए…', 72) + cd('एक पुरानी पासबुक निकली। आख़िरी एंट्री 10 साल से भी पहले की।') + cd('पापा बोले: “इतना पुराना खाता? पैसा तो गया।”') + cd('पर पैसा गया नहीं था।', '#2a2405', 52) + src_('कहानी और ₹18,400 समझाने के लिए उदाहरण हैं।'))
inner('a', 3, L, head(f'10 साल बाद पैसा {y("कहाँ जाता है?")}', 70) + num('1', '10 साल से जिस खाते में कोई लेन-देन नहीं, उसका पैसा RBI के DEA Fund में चला जाता है') + num('2', 'खाताधारक या वारिस अपने बैंक से claim कर सकते हैं') + num('3', 'claim की कोई आख़िरी तारीख़ नहीं') + num('4', 'ब्याज सिर्फ़ ब्याज वाले खाते पर मिलता है'))
inner('a', 4, L, head(f'{y("UDGAM")} पर ढूँढें', 80) + t('RBI का portal: udgam.rbi.org.in', 44, '#fff', 700) + num('1', 'नाम और मोबाइल नंबर से register करें') + num('2', 'खाताधारक का नाम लिखें और बैंक चुनें') + num('3', 'PAN, Voter ID, DOB, पता जैसी कोई जानकारी दें') + num('4', 'नतीजे देखें और बैंक का नाम नोट करें'))
inner('a', 5, L, head(f'मिल गया, तो {y("आगे?")}', 76) + cd('UDGAM सिर्फ़ ढूँढने में मदद करता है, पैसा नहीं देता') + cd('claim उसी बैंक में होता है। ID और KYC काग़ज़ साथ रखें') + cd('खाताधारक नहीं रहे? वारिस के काग़ज़ों की list बैंक से पूछें') + cd('UDGAM पर न मिले तो बैंक से सीधे भी पूछें'))
inner('a', 6, L, head(f'यहाँ {sp("सावधान",RD)} रहें', 80) + cd('“आपका पुराना पैसा दिलवा देंगे” कहने वाले को OTP या PIN कभी न दें') + cd('अनजान link या app मत खोलें। website का पता ख़ुद टाइप करें') + cd('ठगी हो जाए तो तुरंत 1930 पर call करें, या cybercrime.gov.in', '#3a1414'))
cta('a', L, f'ये अपने {y("family group")} में भेजें', 'घर में कोई पुराना खाता पड़ा है', 'सारे खाते चालू हैं', 'स्रोत: RBI के UDGAM और DEA Fund FAQ। कहानी उदाहरण है। ' + FE)

# ---- E: 23:00 bank SMS rule (face_65, grad) ----
L = 'बैंक का नया नियम'
cover('e', L, '₹499', '1 जनवरी से कुछ बैंकों में छोटा SMS बंद… मम्मी को पता कैसे चलेगा?', 'faces/web/face_65_close_floral.jpg', 'grad')
inner('e', 2, L, head(f'नियम में {y("क्या बदला?")}', 76) + num('1', '₹500 से ऊपर के electronic payment पर SMS ज़रूरी रहेगा') + num('2', '₹500 या कम पर SMS भेजना है या नहीं, ये बैंक तय करेगा') + num('3', 'SMS बंद होगा, पेमेंट नहीं') + num('4', 'बैंक में email दर्ज है तो email alert आता रहेगा') + src_('स्रोत: Business Standard, 9 दिसंबर 2026 (RBI के निर्देश, 1 जनवरी 2027 से)'))
inner('e', 3, L, head('किसने क्या बताया है?', 74) + cd(f'{y("HDFC Bank")}<br>₹500 तक के UPI पेमेंट का SMS 1 जनवरी से बंद') + cd(f'{y("ICICI Bank")}<br>₹500 तक के electronic लेन-देन का SMS 7 जनवरी से बंद') + cd(f'{y("आपका बैंक?")}<br>उसका message, email या website ख़ुद देखें') + src_('स्रोत: Business Standard, Business Today, Outlook Money (दिसंबर 2026)'))
inner('e', 4, L, head('मम्मी का महीना (उदाहरण)', 68) + cd('₹499 की 6 छोटी कटौतियाँ, और फ़ोन पर कोई SMS नहीं') + f'<div style="background:{YB};color:#0B0B0D;border-radius:34px;padding:40px 44px;font-size:74px;font-weight:800;line-height:1.35">₹499 × 6<br>= ₹2,994</div>' + cd('email या statement न देखें, तो पता महीने भर बाद भी न चले'))
inner('e', 5, L, head(f'31 दिसंबर से पहले {y("4 काम")}', 68) + num('1', 'बैंक में email ID जोड़ें या जाँचें') + num('2', 'बैंक और UPI app के notification ON रखें') + num('3', 'हर रविवार 2 मिनट statement देखें') + num('4', 'UPI AutoPay की list खोलकर बेकार वाले बंद करें'))
inner('e', 6, L, head(f'अनजान कटौती {sp("दिखे तो?",RD)}', 74) + cd('बैंक के official नंबर पर तुरंत बताएँ, card या UPI block करवाएँ') + cd('ठगी हो तो 1930 पर call करें, या cybercrime.gov.in', '#3a1414') + cd('“SMS alert चालू करवाने” के नाम पर आया link या OTP वाला call: मत मानिए'))
cta('e', L, f'मम्मी-पापा वाले {y("family group")} में भेजें', 'घर में statement देखते हैं', 'सिर्फ़ SMS के भरोसे हैं', 'हर बैंक का नियम अलग हो सकता है, अपने बैंक से पक्का करें। ' + FE)

# ---- B: 16:30 trend (New Year) drawn friends, step-up SIP ----
def fv(step, years, rate):
    v = inv = 0
    for yr in range(years):
        m = 2000 * (1 + step) ** yr
        for _ in range(12): v = v * (1 + rate / 12) + m; inv += m
    return v, inv
F12, FI = fv(0, 15, .12); S12, SI = fv(.10, 15, .12); F8 = fv(0, 15, .08)[0]; S8 = fv(.10, 15, .08)[0]
assert [round(x/1e5, 1) for x in (F12, S12, F8, S8, FI, SI)] == [10.0, 17.2, 6.9, 12.7, 3.6, 7.6]
assert round(2000 * 1.1 ** 14) == 7595
G1 = '#0E3B2E'; GC = '#FFCF4A'; C1 = '#17503E'
def girl(expr, size, c1, c2):
    return face(expr, size).replace('#E4572E', c1).replace('#2E86AB', c2)
L = 'NEW YEAR 2027 · पैसा resolution'
def pair(a, b, size=330):
    cell = lambda e, c1, c2, n: f'<div style="display:flex;flex-direction:column;align-items:center">{girl(e,size,c1,c2)}<div style="background:#fff;color:{G1};border-radius:30px;padding:4px 40px;font-size:38px;font-weight:800;margin-top:-6px">{n}</div></div>'
    return f'<div style="display:flex;justify-content:space-around">{cell(a,"#E4572E","#2E86AB","नेहा")}{cell(b,"#7B2FBF","#D7263D","प्रिया")}</div>'
shell('b', 1, L, col(pair('think', 'confident', 400) + big('₹2,000', 170, GC)
      + '<div style="font-size:56px;font-weight:800;line-height:1.36">दो सहेलियाँ, एक जैसी SIP… 15 साल बाद एक के पास ₹10 लाख, दूसरी के पास ₹17 लाख?</div>'
      + '<div style="font-size:30px;font-weight:600;color:#bfe3d2">उदाहरण · 12% सालाना मानकर · गारंटी नहीं</div>', 110, 1130, 22), G1, GC)
inner('b', 2, L, head('शुरुआत बिल्कुल एक जैसी', 70) + pair('smile', 'smile', 270) + cd('नेहा: हर महीने ₹2,000, कभी नहीं बढ़ाया', C1) + cd('प्रिया: हर New Year पर 10% बढ़ाया<br>₹2,000 → ₹2,200 → ₹2,420…', C1), G1, GC)
def res(n, inv, val): return f'<div style="background:{C1};border-radius:34px;padding:34px 40px"><div style="font-size:42px;font-weight:700;color:#bfe3d2">{n} · जमा किए {inv}</div><div style="font-size:92px;font-weight:800;color:{GC};line-height:1.35">{val}</div></div>'
inner('b', 3, L, head('15 साल बाद (12% मान लें)', 68) + res('नेहा', '₹3.6 लाख', 'लगभग ₹10 लाख') + res('प्रिया', '₹7.6 लाख', 'लगभग ₹17.2 लाख') + t('फ़र्क़ करीब ₹7.2 लाख', 56, '#fff', 800), G1, GC, 36)
inner('b', 4, L, head(f'लेकिन… {sp("पूरी बात",GC)} सुनो', 74) + cd('प्रिया ने जादू नहीं किया, करीब ₹4 लाख ज़्यादा जमा भी किए', C1) + cd('15वें साल में उसकी SIP ₹7,595 महीना हो जाती है', C1) + cd('सैलरी साथ न बढ़े तो ये भारी लग सकता है। अपनी जेब देखकर % तय करें', C1), G1, GC)
inner('b', 5, L, head(f'अगर return {sp("8%",GC)} ही रहा?', 72) + res('नेहा', '₹3.6 लाख', 'लगभग ₹6.9 लाख') + res('प्रिया', '₹7.6 लाख', 'लगभग ₹12.7 लाख') + t('return तय नहीं होता। बाज़ार गिरे तो नुकसान भी हो सकता है।', 40, '#e3f3ec', 600), G1, GC, 36)
inner('b', 6, L, head('बढ़ाने से पहले 3 सवाल', 72) + num('1', 'अचानक ख़र्च के लिए अलग पैसा है?', C1, GC) + num('2', 'credit card जैसा महँगा कर्ज़ बाकी तो नहीं?', C1, GC) + num('3', 'हर साल कितना % आराम से बढ़ा पाओगे?', C1, GC) + cd('कई apps में “step-up” या “top-up” SIP का विकल्प होता है', C1), G1, GC)
cta('b', L, f'family group या उस {sp("दोस्त",GC)} को भेजें जिसकी SIP वहीं अटकी है', '2027 में SIP बढ़ानी है', 'अभी जितनी है, उतनी ठीक', 'Mutual fund निवेश बाज़ार जोखिम के अधीन है। 12% और 8% सिर्फ़ अनुमान हैं। ' + FE, G1, GC)

# ---- C: 20:30 year-end 5 checks (illustrated woman face) ----
L = 'साल के आख़िरी दिन · checklist'
shell('c', 1, L, f'<div class="abs" style="left:250px;top:110px">{face("think",580)}</div><div class="abs" style="left:0;top:630px;width:1080px;height:80px;background:linear-gradient(rgba(11,11,13,0),#0B0B0D 60%)"></div>'
      + col(f'<div style="font-size:78px;font-weight:800;line-height:1.3">साल ख़त्म होने से पहले पैसों के {y("5 काम")}</div>'
            + f'<div style="background:#1A1A20;border-left:14px solid {YB};border-radius:24px;padding:26px 34px;font-size:42px;font-weight:700;line-height:1.55">पापा से पूछा: “{y("₹5 लाख")} की policy में nominee कौन है?” जवाब नहीं था।</div>', 710, 530, 30))
def task(i, n, hd, *rows_):
    inner('c', i, L, f'<div style="font-size:130px;font-weight:800;color:{YB};line-height:1.1">{n}/5</div>' + head(hd, 70) + ''.join(rows_), gap=32)
task(2, 1, 'PF passbook देखें', cd('passbook.epfindia.gov.in पर UAN से login करें'), cd('देखें कि हर महीने का पैसा जमा हो रहा है या नहीं'), cd('कमी दिखे तो HR से पूछें। शिकायत: epfigms.gov.in'))
task(3, 2, 'हर खाते में nominee', cd('bank account में अब 4 तक nominee जोड़ सकते हैं'), cd('बीमा, PF और mutual fund में भी नाम जाँचें'), cd('तरीक़ा हर बैंक में थोड़ा अलग हो सकता है'))
task(4, 3, 'SIP की तारीख़ और रक़म', cd('तारीख़ सैलरी आने के बाद की है?'), cd('उस दिन खाते में balance रहता है?'), cd('सैलरी बढ़ी है तो SIP पर भी एक बार सोचें'))
task(5, 4, 'Emergency fund कितने महीने का?', cd('महीने का ज़रूरी ख़र्च लिखें, उदाहरण ₹25,000'), f'<div style="background:{YB};color:#0B0B0D;border-radius:32px;padding:32px 38px;font-size:56px;font-weight:800;line-height:1.45">₹25,000 × 3 = ₹75,000</div>', cd('3 से 6 महीने एक आम अंदाज़ा है, हालात के हिसाब से तय करें'))
task(6, 5, 'बीमा की तारीख़ और काग़ज़', cd('premium की अगली तारीख़ पर reminder लगाएँ'), cd('policy number और claim helpline घर में सबको पता हो'), cd('OTP, PIN या password किसी group में न लिखें', '#3a1414'))
cta('c', L, f'save करें और {y("family group")} में भेजें', 'पाँचों काम हो चुके हैं', 'कुछ काम बाकी हैं', 'स्रोत: EPFO (passbook), PIB 23 अक्टूबर 2025 (nominee)। ' + FE)

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for k, h in S.items():
            await pg.set_content(BASE % h); await pg.wait_for_timeout(300)
            bad = await pg.evaluate("""()=>[...document.querySelectorAll('.chk')].map(c=>{const r=c.getBoundingClientRect();const k=[...c.children].map(x=>x.getBoundingClientRect());const top=Math.min(...k.map(a=>a.top)),bot=Math.max(...k.map(a=>a.bottom));return [Math.round(r.top-top),Math.round(bot-r.bottom),c.scrollWidth-c.clientWidth]}).filter(v=>v[0]>2||v[1]>2||v[2]>2)""")
            if bad: print('OVERFLOW', k, bad)
            await pg.screenshot(path=f'{OUT}/{k}.png')
        await b.close()
asyncio.run(main())
sh = Image.new('RGB', (7 * 300, 4 * 375), '#ff00ff')
for r, pre in enumerate(['a', 'b', 'c', 'e']):
    for i in range(7):
        sh.paste(Image.open(f'{OUT}/{pre}_{i+1}.png').convert('RGB').resize((296, 371)), (i * 300 + 2, r * 375 + 2))
sh.save(f'{OUT}/contact.jpg', quality=88)
print('ok', len(S))
