# render_d25fix.py : Fri 25 Dec fix. New Rajni-face covers for EMI (d25e) and rent (d25f),
# new posts: Jhunjhunwala side-by-side (rj, 7 slides) and Christmas-sale No Cost EMI (sale, 7 slides).
# PIL only. Fonts: Poppins from google/fonts in /tmp/fonts. usage: python3 render_d25fix.py <outdir> <repo_root>
import sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont, ImageOps
OUT, REPO = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
CEL = '/mnt/project-files/sotechyy/celeb_library/'
W, H = 1080, 1350; BG = (14, 14, 16); Y = (255, 201, 60); WH = (255, 255, 255); GR = (165, 165, 172)
GN = (70, 214, 140); RD = (255, 110, 100); PAN = (30, 30, 34); YP = (52, 44, 24)
P = '/tmp/fonts/'; XB = P + 'Poppins-ExtraBold.ttf'; BD = P + 'Poppins-Bold.ttf'; SB = P + 'Poppins-SemiBold.ttf'; MD = P + 'Poppins-Medium.ttf'
_C = {}
def F(p, s):
    if (p, s) not in _C: _C[(p, s)] = ImageFont.truetype(p, s, layout_engine=ImageFont.Layout.RAQM)
    return _C[(p, s)]
def sm(t): return t * t * (3 - 2 * t)
def vfade(size, top, bot):
    a = Image.new('L', size, 255); d = ImageDraw.Draw(a); w, h = size
    for y in range(top): d.line([(0, y), (w, y)], fill=int(255 * sm(y / top)))
    for y in range(bot): d.line([(0, h - 1 - y), (w, h - 1 - y)], fill=int(255 * sm(y / bot)))
    return a
def wrap(d, t, f, mw):
    out = []
    for para in t.split('\n'):
        line = ''
        for w in para.split(' '):
            s = (line + ' ' + w).strip()
            if d.textlength(s, font=f) <= mw: line = s
            else:
                if line: out.append(line)
                line = w
        out.append(line)
    return out
def para(d, x, y, t, f, c, mw, gap=1.32, shadow=False):
    for ln in wrap(d, t, f, mw):
        if shadow: d.text((x + 4, y + 4), ln, font=f, fill=(0, 0, 0))
        d.text((x, y), ln, font=f, fill=c); y += int(f.size * gap)
    return y
def melt_face(im, path, fh, cx, bottom):
    ph = Image.open(path).convert('RGBA'); ph = ph.crop(ph.getchannel('A').getbbox())
    a = ph.getchannel('A').filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(14))
    a = ImageChops.multiply(a, vfade(ph.size, 1, int(ph.size[1] * 0.42)))
    sf = vfade((ph.size[1], ph.size[0]), int(ph.size[0] * 0.14), int(ph.size[0] * 0.14)).transpose(Image.Transpose.ROTATE_90)
    ph.putalpha(ImageChops.multiply(a, sf))
    fw = int(ph.size[0] * fh / ph.size[1]); ph = ph.resize((fw, fh), Image.LANCZOS)
    im.paste(ph, (cx - fw // 2, bottom - fh), ph)
def glow(im):
    g = Image.new('L', (W, H), 0); ImageDraw.Draw(g).ellipse([120, 700, W - 120, H + 260], fill=60)
    im.paste(Image.new('RGB', (W, H), Y), (0, 0), g.filter(ImageFilter.GaussianBlur(130)))
def botband(im, h=260):
    band = Image.new('L', (W, H), 0); bd = ImageDraw.Draw(band)
    for y in range(H - h, H): bd.line([(0, y), (W, y)], fill=int(240 * sm((y - (H - h)) / h)))
    im.paste(Image.new('RGB', (W, H), BG), (0, 0), band)
def chrome(d, i, n, tag, foot, last=False):
    d.rectangle([0, 0, W, 12], fill=Y)
    d.text((56, 70), tag, font=F(BD, 28), fill=Y, anchor='lm')
    d.text((W - 56, 70), f'{i}/{n}', font=F(BD, 30), fill=GR, anchor='rm')
    d.text((56, H - 62), foot, font=F(MD, 23), fill=GR, anchor='lm')
    if not last:
        d.rounded_rectangle([W - 210, H - 90, W - 56, H - 34], radius=28, fill=Y)
        d.text((W - 133, H - 62), 'आगे >>', font=F(BD, 28), fill=BG, anchor='mm')
def pill(d, x, y, t):
    f = F(BD, 28); w = d.textlength(t, font=f)
    d.rounded_rectangle([x, y, x + w + 44, y + 54], radius=27, fill=PAN, outline=Y, width=2)
    d.text((x + 22, y + 27), t, font=f, fill=WH, anchor='lm')

def face_cover(name, face, n, tag, big, title, chip, foot):
    im = Image.new('RGB', (W, H), BG); glow(im)
    melt_face(im, face, 720, W // 2 + 30, H - 30); botband(im)
    d = ImageDraw.Draw(im); chrome(d, 1, n, tag, foot)
    d.text((60, 124), big, font=F(XB, 150), fill=(0, 0, 0)); d.text((56, 120), big, font=F(XB, 150), fill=Y)
    y = para(d, 56, 330, title, F(XB, 62), WH, W - 112, 1.3, shadow=True)
    if chip: pill(d, 56, y + 18, chip)
    im.save(os.path.join(OUT, name + '-1.png'), optimize=True)

def card(d, y, t, f=None, fill=PAN, c=WH, edge=None, pad=30):
    f = f or F(SB, 44); lines = wrap(d, t, f, W - 112 - 2 * pad - 10); hh = int(len(lines) * f.size * 1.4) + 2 * pad - 8
    d.rounded_rectangle([56, y, W - 56, y + hh], radius=26, fill=fill)
    if edge: d.rectangle([56, y + 14, 64, y + hh - 14], fill=edge)
    yy = y + pad - 6
    for ln in lines: d.text((56 + pad + 10, yy), ln, font=f, fill=c); yy += int(f.size * 1.4)
    return y + hh + 22
def numrow(d, y, k, t, kc=Y):
    f = F(SB, 42); lines = wrap(d, t, f, W - 112 - 150); hh = max(110, int(len(lines) * f.size * 1.42) + 48)
    d.rounded_rectangle([56, y, W - 56, y + hh], radius=26, fill=PAN)
    d.ellipse([84, y + hh // 2 - 34, 152, y + hh // 2 + 34], fill=kc); d.text((118, y + hh // 2), k, font=F(XB, 34), fill=BG, anchor='mm')
    yy = y + (hh - int(len(lines) * f.size * 1.42)) // 2 - 4
    for ln in lines: d.text((180, yy), ln, font=f, fill=WH); yy += int(f.size * 1.42)
    return y + hh + 20
def head(d, y, t, size=68, c=WH): return para(d, 56, y, t, F(XB, size), c, W - 112, 1.28) + 26
def amt_row(d, y, a, b, c=Y):
    d.rounded_rectangle([56, y, W - 56, y + 112], radius=26, fill=PAN)
    d.text((90, y + 56), a, font=F(SB, 42), fill=WH, anchor='lm'); d.text((W - 90, y + 56), b, font=F(XB, 50), fill=c, anchor='rm')
    return y + 132
def new(): im = Image.new('RGB', (W, H), BG); return im, ImageDraw.Draw(im)
def center(im, top=120, bot=H - 110):
    g = im.crop((0, top, W, bot)).convert('L').point(lambda v: 255 if v > 20 else 0)
    bb = g.getbbox()
    if not bb: return
    y0, y1 = top + bb[1], top + bb[3]; dy = (top + bot) // 2 - (y0 + y1) // 2
    if dy > 0:
        reg = im.crop((0, y0, W, y1)); ImageDraw.Draw(im).rectangle([0, y0, W, y1], fill=BG); im.paste(reg, (0, y0 + dy))
def save(im, name, i):
    if i > 1: center(im)
    im.save(os.path.join(OUT, f'{name}-{i}.png'), optimize=True)
def cta(name, n, tag, foot, line, o1, o2, src):
    im, d = new(); chrome(d, n, n, tag, foot, last=True)
    y = head(d, 150, line, 70)
    y = card(d, y + 10, f'कमेंट में सिर्फ़ 1 या 2 लिखें', F(BD, 44), Y, BG)
    y = numrow(d, y + 10, '1', o1); y = numrow(d, y, '2', o2)
    para(d, 56, y + 30, src, F(MD, 25), GR, W - 112, 1.45)
    save(im, name, n)

# ---------- 1) new covers on two Friday posts (slides 2-7 stay as they are) ----------
FC = REPO + '/faces/cutouts/'
face_cover('d25-emi', FC + 'face_02_close_black.png', 7, 'EMI छूटी तो · जानें अपने हक़', '₹12,400',
           'भाई की एक EMI छूटी… रात 9:30 बजे recovery call आया', 'उदाहरण · 1 जनवरी 2027 से नया नियम', 'कहानी उदाहरण है। सिर्फ़ शैक्षिक जानकारी।')
face_cover('d25-rent', FC + 'face_07_close_blue.png', 7, 'किराया vs बचत', '₹5,000',
           'दोनों दोस्तों की सैलरी ₹25,000… किराए का ₹5,000 का फ़र्क़ 5 साल में कितना?', 'उदाहरण · 12% सालाना मानकर', 'आँकड़े उदाहरण हैं, गारंटी नहीं।')

# ---------- 2) rj: Rajni + Rakesh Jhunjhunwala side-by-side ----------
N = 7; T = 'नए साल का पहला निवेश'; FT = 'कहानी उदाहरण है। सिर्फ़ शैक्षिक जानकारी, सलाह नहीं।'
PW, PH = 470, 640
def panel(path):
    im = ImageOps.fit(Image.open(path).convert('RGB'), (PW, PH), Image.LANCZOS, centering=(0.5, 0.3))
    m = Image.new('L', (PW, PH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, PW - 1, PH - 1], 28, fill=255)
    return im, m
im, d = new(); chrome(d, 1, N, T, 'फ़ोटो (दाएँ): PIB Mumbai, GODL-India, Wikimedia Commons, क्रॉप')
d.text((60, 114), '₹5,000', font=F(XB, 130), fill=(0, 0, 0)); d.text((56, 110), '₹5,000', font=F(XB, 130), fill=Y)
y = para(d, 56, 285, 'से शुरुआत… तो भाई ने सोचा, सारे ₹20,000 शेयर में?', F(XB, 54), WH, W - 112, 1.3, shadow=True) + 22
for k, (path, nm, ln) in enumerate([(REPO + '/faces/web/face_54_close_pinkfloral.jpg', 'मैं, Rajni', 'भाई को: पहले 4 सीढ़ियाँ'),
                                    (CEL + 'rakesh_jhunjhunwala__GODL-India__PIB_Mumbai__WikimediaCommons.jpg', 'Rakesh Jhunjhunwala', '1985 में ₹5,000 से शुरुआत')]):
    x = 50 + k * 510; p, m = panel(path)
    d.rounded_rectangle([x - 6, y - 6, x + PW + 5, y + PH + 5], 32, fill=Y); im.paste(p, (x, y), m)
    d.text((x + PW // 2, y + PH + 40), nm, font=F(BD, 40), fill=WH, anchor='mm')
    d.text((x + PW // 2, y + PH + 92), ln, font=F(SB, 32), fill=Y, anchor='mm')
save(im, 'd25-rj', 1)
im, d = new(); chrome(d, 2, N, T, FT)
y = head(d, 150, 'कहानी (उदाहरण)', 74, Y)
y = card(d, y, 'भाई ने साल भर में ₹20,000 बचाए। बोला: “1 जनवरी को सब शेयर में। Jhunjhunwala ने भी तो ₹5,000 से शुरू किया था।”')
y = card(d, y, 'ये सच है: Rakesh Jhunjhunwala ने 1985 में करीब ₹5,000 से निवेश शुरू किया था (Wikipedia)।')
y = card(d, y, 'मैंने कहा: ठीक है। पर पहले घर की ये 4 सीढ़ियाँ चढ़ो, फिर शेयर।', F(BD, 42), YP, Y, Y)
save(im, 'd25-rj', 2)
steps = [('सीढ़ी 1', 'इमरजेंसी फंड', ['3 से 6 महीने का ख़र्च अलग खाते या FD में', 'नौकरी या बीमारी में शेयर बेचने की नौबत न आए']),
         ('सीढ़ी 2', 'महँगा कर्ज़ पहले', ['क्रेडिट कार्ड का बकाया ब्याज अक्सर 3% से ज़्यादा महीना होता है', 'पहले ये चुकाओ, ये सबसे पक्की “कमाई” है']),
         ('सीढ़ी 3', 'बीमा', ['परिवार की हेल्थ इंश्योरेंस', 'घर कोई आप पर निर्भर है तो टर्म बीमा'])]
for i, (k, h, lines) in enumerate(steps, 3):
    im, d = new(); chrome(d, i, N, T, FT)
    d.text((56, 150), k, font=F(XB, 110), fill=Y); y = head(d, 300, h, 76)
    for j, l in enumerate(lines): y = numrow(d, y, str(j + 1), l)
    save(im, 'd25-rj', i)
im, d = new(); chrome(d, 6, N, T, FT)
d.text((56, 150), 'सीढ़ी 4', font=F(XB, 110), fill=Y); y = head(d, 300, 'अब निवेश, लंबे समय के लिए', 70)
y = numrow(d, y, '1', 'थोड़ा-थोड़ा, हर महीने, कम से कम 5 साल के लिए')
y = numrow(d, y, '2', 'किसी के “टिप” पर नहीं, समझ कर')
y = card(d, y + 6, 'F&O से दूर: SEBI की स्टडी (सितंबर 2024) में FY22 से FY24 के बीच F&O करने वाले 93% लोगों को नुकसान हुआ।', F(SB, 42), (58, 22, 22), WH, RD)
save(im, 'd25-rj', 6)
cta('d25-rj', N, T, FT, 'ये उस भाई/दोस्त को भेजें जो 2027 में शेयर शुरू करने वाला है',
    'पहले 4 सीढ़ियाँ पूरी करूँगा', 'सीधे शेयर में जाऊँगा',
    'स्रोत: Wikipedia (Rakesh Jhunjhunwala), SEBI स्टडी सितंबर 2024। Rakesh Jhunjhunwala से कोई संबंध या समर्थन नहीं। बाज़ार निवेश जोखिम के अधीन है। सिर्फ़ शैक्षिक जानकारी, वित्तीय सलाह नहीं।')

# ---------- 3) sale: Christmas sale No Cost EMI ----------
T = 'क्रिसमस सेल · No Cost EMI'; FT = 'उदाहरण: 15% सालाना ब्याज मानकर। बैंक के हिसाब से अलग।'
face_cover('d25-sale', FC + 'face_57_close_pink.png', N, T, '₹24,000', 'भाई ने सेल में फ़ोन “No Cost EMI” पर लिया… फिर भी ₹426 ज़्यादा कैसे?', 'उदाहरण · 6 महीने की EMI', FT)
im, d = new(); chrome(d, 2, N, T, FT)
y = head(d, 150, 'कहानी (उदाहरण)', 74, Y)
y = card(d, y, 'क्रिसमस सेल में ₹24,000 का फ़ोन। 6 महीने की No Cost EMI: ₹4,000 महीना।')
y = card(d, y, 'भाई खुश: “ब्याज ज़ीरो!”')
y = card(d, y, 'फिर कार्ड के बिल में ₹4,000 के अलावा भी कुछ कटा।', F(BD, 42), YP, Y, Y)
save(im, 'd25-sale', 2)
im, d = new(); chrome(d, 3, N, T, FT)
y = head(d, 150, 'No Cost EMI असल में कैसे चलती है?', 70)
y = numrow(d, y, '1', 'बैंक EMI पर ब्याज लेता है (यहाँ करीब ₹1,061)')
y = numrow(d, y, '2', 'दुकान या ब्रांड उतना ही डिस्काउंट दे देता है')
y = numrow(d, y, '3', 'इसलिए ब्याज “ज़ीरो” दिखता है, पर काग़ज़ पर ब्याज लगता है')
save(im, 'd25-sale', 3)
im, d = new(); chrome(d, 4, N, T, FT)
y = head(d, 150, 'छुपा ख़र्च 1: ब्याज पर GST', 70)
y = card(d, y, 'ब्याज पर 18% GST लगता है, और ये डिस्काउंट से नहीं कटता।')
y = amt_row(d, y + 10, 'ब्याज (6 महीने)', '₹1,061', WH); y = amt_row(d, y, '18% GST', '₹191', RD)
save(im, 'd25-sale', 4)
im, d = new(); chrome(d, 5, N, T, FT)
y = head(d, 150, 'छुपा ख़र्च 2: प्रोसेसिंग फ़ीस', 70)
y = card(d, y, 'कई बैंक EMI बनाने की फ़ीस लेते हैं, उस पर भी 18% GST।')
y = amt_row(d, y + 10, 'फ़ीस (उदाहरण)', '₹199', WH); y = amt_row(d, y, 'उस पर GST', '₹36', RD)
y = amt_row(d, y + 16, 'कुल अतिरिक्त ख़र्च', '≈ ₹426', Y)
save(im, 'd25-sale', 5)
im, d = new(); chrome(d, 6, N, T, FT)
y = head(d, 150, 'EMI चुनने से पहले घर पर जाँचें', 66)
for j, l in enumerate(['EMI स्क्रीन पर “कुल चुकाना” देखें, सिर्फ़ महीने की EMI नहीं', 'प्रोसेसिंग फ़ीस पूछें', 'पूरा पेमेंट करने पर डिस्काउंट ज़्यादा तो नहीं?', 'हर EMI समय पर, वरना लेट फ़ीस और ब्याज']):
    y = numrow(d, y, str(j + 1), l)
save(im, 'd25-sale', 6)
cta('d25-sale', N, T, FT, 'ये उसे भेजें जो सेल में EMI पर कुछ ले रहा है',
    'अब कुल रकम देखूँगा', 'पहले से पता था',
    'सभी रकम उदाहरण हैं (₹24,000, 6 महीने, 15% सालाना, फ़ीस ₹199)। असली ब्याज और फ़ीस अपने बैंक से पक्का करें। सिर्फ़ शैक्षिक जानकारी, वित्तीय सलाह नहीं।')
print('done')
