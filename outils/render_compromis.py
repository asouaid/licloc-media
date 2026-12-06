"""NOIR format B : compromis de vente, 10 jours de rétractation, dépôt de garantie, condition suspensive de prêt."""
import math, subprocess, sys, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

THEME = "b"
W, H, FPS = 1080, 1920, 30
AUDIO = 33.85
TAIL = 2.0
DUR = AUDIO + TAIL
FD = "/home/claude/fonts/use/"
_fc = {}
def F(n, s):
    k = (n, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + n + ".woff", s)
    return _fc[k]
SERIF = lambda s: F("source-serif-4-latin-400-normal", s)
SERIF_I = lambda s: F("source-serif-4-latin-400-italic", s)
COND = lambda s: F("oswald-latin-600-normal", s)
MONO = lambda s: F("jetbrains-mono-latin-400-normal", s)

BG0 = (10, 10, 11); TXT = (236, 232, 222); DIM = (108, 106, 102); DIM2 = (64, 63, 61)
GOLD = (232, 194, 92); RED = (226, 86, 64); GREEN = (128, 196, 96); LIME = (198, 240, 107); BLUE = (110, 150, 230)
CHIP = (18, 18, 20); CHIPB = (40, 40, 43)
MX = 100

SEGS = [tuple(x) for x in json.load(open("segs.json"))]
WORDS = []
for s, e, txt in SEGS:
    ws = txt.split(); tot = sum(len(w) + 1 for w in ws); t = s
    for w in ws:
        d = (e - s) * (len(w) + 1) / tot; WORDS.append((t, t + d, w)); t += d

def cl(x): return max(0.0, min(1.0, x))
def eo(x): x = cl(x); return 1 - (1 - x) ** 3
def eio(x): x = cl(x); return x * x * (3 - 2 * x)
def back(x):
    x = cl(x); c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def A(c, a): return tuple(c[:3]) + (int(255 * cl(a)),)
def eur(v): return f"{int(round(v)):,}".replace(",", " ") + " €"

def make_bg():
    bg = np.zeros((H, W, 3), dtype="int16") + np.array(BG0, dtype="int16")
    g = Image.new("RGB", (W, H)); gd = ImageDraw.Draw(g)
    gd.ellipse([-380, 1050, 560, 2150], fill=(13, 34, 20))
    gd.ellipse([520, -300, 1500, 760], fill=(11, 19, 40))
    gd.ellipse([W / 2 - 380, 700, W / 2 + 380, 1200], fill=(14, 20, 18))
    g = np.asarray(g.filter(ImageFilter.GaussianBlur(190)), dtype="int16")
    im = Image.fromarray(np.clip(bg + g, 0, 255).astype("uint8"))
    d = ImageDraw.Draw(im); c = (34, 34, 34); L = 26
    for (x, y, sx, sy) in [(46, 46, 1, 1), (W - 46, 46, -1, 1), (46, H - 46, 1, -1), (W - 46, H - 46, -1, -1)]:
        d.line([x, y, x + sx * L, y], fill=c, width=2); d.line([x, y, x, y + sy * L], fill=c, width=2)
    return im.convert("RGBA")
BG = make_bg()

def win(t, s, e, fin=0.3, fout=0.3):
    if t < s or t > e + fout: return 0
    return min(1 if s == 0 else eo((t - s) / fin), 1 - eio((t - e) / fout))

def label(d, txt, sub, a):
    d.text((MX, 214), txt, font=MONO(23), fill=A(DIM, a))
    d.text((MX, 248), sub, font=MONO(19), fill=A(DIM2, a))

def chip(d, x, y, w, h, lab, val, col, a, vsize=48, vfont=None):
    d.rectangle([x, y, x + w, y + h], fill=A(CHIP, a), outline=A(CHIPB, a), width=2)
    d.text((x + 22, y + 16), lab, font=MONO(18), fill=A(DIM, a))
    d.text((x + 22, y + 46), val, font=(vfont or SERIF)(vsize), fill=A(col, a))

def bill(L, x, y, w, h, col, a=1, rot=0):
    b = Image.new("RGBA", (w + 4, h + 4), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    bd.rectangle([1, 1, w, h], fill=A(tuple(int(c * 0.55) for c in col), a), outline=A(col, a), width=2)
    bd.ellipse([w / 2 - h * .28, h / 2 - h * .28, w / 2 + h * .28, h / 2 + h * .28], outline=A(col, a * .9), width=2)
    if rot: b = b.rotate(rot, expand=True, resample=Image.BICUBIC)
    L.alpha_composite(b, (int(x), int(y)))



def doc(L, x, y, w, h, a, title="COMPROMIS DE VENTE", rot=0, sig=0):
    b = Image.new("RGBA", (w + 8, h + 8), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    bd.rectangle([2, 2, w, h], fill=A((22, 22, 24), a), outline=A(DIM, a), width=3)
    bd.text((w / 2, 50), title, font=MONO(22), fill=A(DIM, a), anchor="mm")
    for j in range(6):
        bd.line([40, 110 + j * 42, w - 40 - (j % 3) * 50, 110 + j * 42], fill=A(DIM2, a), width=6)
    if sig > 0:
        pts = [(60 + k * 6, h - 70 + 18 * math.sin(k * 0.55)) for k in range(int(45 * cl(sig)))]
        if len(pts) > 1: bd.line(pts, fill=A(GOLD, a), width=4)
    if rot: b = b.rotate(rot, expand=True, resample=Image.BICUBIC)
    L.alpha_composite(b, (int(x - b.width / 2), int(y - b.height / 2)))

# ---- 1 : hook ----
def sc1(L, d, t):
    a = win(t, 0, 3.6)
    if not a: return
    label(d, "01  ·  ACHAT IMMOBILIER", "COMPROMIS DE VENTE", a)
    d.text((MX, 320), "Tu signes", font=SERIF(100), fill=A(TXT, a))
    d.text((MX, 440), "le compromis…", font=SERIF_I(96), fill=A(GOLD, a))
    d.text((MX, 590), "et tu changes d'avis :", font=SERIF(64), fill=A(TXT, a))
    sc = 1 if t < 2.6 else 1 + 0.08 * math.sin((t - 2.6) * 9) * max(0, 1 - (t - 2.6) / 0.9)
    d.text((MX, 690), "tu perds", font=SERIF(80), fill=A(TXT, a))
    d.text((MX, 790), "ton dépôt ?", font=SERIF_I(int(120 * sc)), fill=A(RED, a))
    wob = math.sin(t * 7) * 4 if t > 1.4 else 0
    doc(L, W / 2 + 180, 1200, 380, 360, a, rot=-6 + wob, sig=(t - 0.3) / 1.0)

# ---- 2 : 10 jours ----
def sc2(L, d, t):
    a = win(t, 3.75, 12.15)
    if not a: return
    label(d, "02  ·  CE QUE DIT LA LOI", "ACQUÉREUR NON PROFESSIONNEL, LOGEMENT", a)
    q = eo((t - 3.85) / .4)
    d.text((MX, 320), "Bonne nouvelle :", font=SERIF(84), fill=A(TXT, a * q))
    if t > 4.84:
        d.text((MX, 420), "dès la réception du compromis", font=MONO(26), fill=A(DIM, a * eo((t - 4.84) / .4)))
    if t > 6.86:
        sc = max(.4, back((t - 6.86) / .5))
        d.text((MX, 470), "10 jours", font=SERIF_I(int(150 * sc)), fill=A(LIME, a))
        d.text((MX + 560, 540), "pour te rétracter", font=SERIF(46), fill=A(TXT, a * eo((t - 7.4) / .4)))
    # calendrier 10 cases
    if t > 6.9:
        for i in range(10):
            ti = 6.9 + i * 0.16
            if t < ti: continue
            p = back((t - ti) / .35)
            r, c = divmod(i, 5)
            x = MX + c * 178; y = 720 + r * 150
            s = max(0, min(1, p))
            d.rectangle([x, y, x + 150, y + 120], fill=A(CHIP, a * s), outline=A(LIME if t > 8.4 else CHIPB, a * s), width=3)
            d.text((x + 75, y + 62), f"J{i+1}", font=COND(46), fill=A(TXT, a * s), anchor="mm")
    if t > 8.72:
        q = eo((t - 8.72) / .4); bob = math.sin(t * 4) * 6
        x0, y0 = MX, 1050 + bob
        d.rectangle([x0, y0, x0 + 300, y0 + 190], fill=A((24, 24, 27), a * q), outline=A(TXT, a * q), width=3)
        d.line([x0, y0, x0 + 150, y0 + 100, x0 + 300, y0], fill=A(TXT, a * q), width=3)
        d.text((x0 + 340, y0 + 30), "lettre recommandée", font=SERIF(50), fill=A(TXT, a * q))
        if t > 9.98:
            d.text((x0 + 340, y0 + 100), "sans te justifier", font=SERIF_I(50), fill=A(GOLD, a * eo((t - 9.98) / .4)))
    if t > 11.3:
        s = max(0, back((t - 11.3) / .4)); sz = 1 + 1.0 * (1 - min(1, s))
        st = Image.new("RGBA", (560, 150), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([5, 5, 555, 145], 18, outline=A(LIME, a), width=8)
        sd.text((280, 77), "100 % RENDU", font=COND(80), fill=A(LIME, a), anchor="mm")
        st = st.rotate(8, expand=True, resample=Image.BICUBIC)
        st = st.resize((int(st.width * sz), int(st.height * sz)))
        L.alpha_composite(st, (int(W / 2 + 120 - st.width / 2), int(880 - st.height / 2)))

# ---- 3 : exemple ----
def sc3(L, d, t):
    a = win(t, 12.25, 18.75)
    if not a: return
    label(d, "03  ·  EXEMPLE ILLUSTRATIF", "DÉPÔT DE GARANTIE CHEZ LE NOTAIRE (SÉQUESTRE)", a)
    q = eo((t - 12.35) / .4)
    d.text((MX, 320), "Exemple illustratif", font=MONO(30), fill=A(DIM, a * q))
    if t > 13.74:
        sc = max(.5, back((t - 13.74) / .5))
        d.text((MX, 380), "200 000 €", font=SERIF_I(int(140 * sc)), fill=A(TXT, a))
        d.text((MX, 550), "le prix de l'appart", font=SERIF(52), fill=A(DIM, a))
    # barre prix + part dépôt
    x0, x1, y = MX, W - MX, 760
    if t > 14.2:
        p = eo((t - 14.2) / .8)
        d.rectangle([x0, y, x0 + (x1 - x0) * p, y + 110], fill=A((40, 40, 44), a), outline=A(CHIPB, a), width=2)
    if t > 16.76:
        p = eo((t - 16.76) / .6)
        d.rectangle([x0, y, x0 + (x1 - x0) * 0.10 * p, y + 110], fill=A((110, 92, 40), a), outline=A(GOLD, a), width=3)
        d.text((x0, y + 140), "DÉPÔT DE GARANTIE : SOUVENT 10 %", font=MONO(22), fill=A(GOLD, a * p))
    if t > 17.72:
        sc = max(.4, back((t - 17.72) / .5))
        d.text((W / 2, 1110), "20 000 €", font=SERIF_I(int(160 * sc)), fill=A(GOLD, a), anchor="mm")
        for k in range(5):
            bill(L, MX + 40 + k * 170, 1240 + 8 * math.sin(t * 5 + k), 140, 70, GOLD, a * eo((t - 17.9 - k * .08) / .3), rot=(k - 2) * 6)

# ---- 4 : après 10 jours ----
def sc4(L, d, t):
    a = win(t, 18.85, 24.15)
    if not a: return
    label(d, "04  ·  APRÈS LES 10 JOURS", "RENONCER SANS CAUSE LÉGITIME", a)
    d.text((MX, 320), "Après 10 jours,", font=SERIF(90), fill=A(TXT, a))
    if t > 20.24:
        d.text((MX, 430), "tu renonces sans", font=SERIF(70), fill=A(TXT, a * eo((t - 20.24) / .4)))
        d.text((MX, 515), "raison valable ?", font=SERIF_I(80), fill=A(RED, a * eo((t - 20.24) / .4)))
    # toi -> vendeur
    yb = 900
    d.text((MX + 120, yb + 250), "TOI", font=MONO(26), fill=A(DIM, a), anchor="mm")
    d.text((W - MX - 120, yb + 250), "VENDEUR", font=MONO(26), fill=A(DIM, a), anchor="mm")
    for xx in (MX + 120, W - MX - 120):
        d.ellipse([xx - 55, yb + 20, xx + 55, yb + 130], outline=A(DIM, a), width=4)
        d.arc([xx - 90, yb + 140, xx + 90, yb + 300], 200, 340, fill=A(DIM, a), width=4)
    p = eio((t - 22.2) / 1.2) if t > 22.2 else 0
    xb = MX + 60 + (W - 2 * MX - 300) * p
    bill(L, xb, yb - 90 - 60 * math.sin(math.pi * p), 200, 95, RED if p > 0.05 else GOLD, a)
    d.text((xb + 100, yb - 150 - 60 * math.sin(math.pi * p)), "20 000 €", font=SERIF_I(54), fill=A(RED if p > 0.05 else GOLD, a), anchor="mm")
    if t > 23.4:
        d.text((W / 2, 1280), "peuvent rester au vendeur", font=SERIF_I(54), fill=A(RED, a * eo((t - 23.4) / .4)), anchor="mm")

# ---- 5 : condition suspensive ----
def sc5(L, d, t):
    a = win(t, 24.25, 30.0)
    if not a: return
    label(d, "05  ·  TA PROTECTION", "CONDITION SUSPENSIVE D'OBTENTION DE PRÊT", a)
    d.text((MX, 320), "Ta protection :", font=SERIF(84), fill=A(TXT, a))
    if t > 25.34:
        q = eo((t - 25.34) / .4)
        d.text((MX, 430), "la condition", font=SERIF_I(84), fill=A(LIME, a * q))
        d.text((MX, 530), "suspensive de prêt", font=SERIF_I(84), fill=A(LIME, a * q))
        d.text((MX, 650), "DÉLAI D'AU MOINS 1 MOIS POUR OBTENIR LE PRÊT", font=MONO(21), fill=A(DIM, a * q))
    # bouclier
    cx, cy = W / 2, 1000
    if t > 25.6:
        s = max(0, min(1, back((t - 25.6) / .5)))
        r = 170 * s
        d.polygon([(cx - r, cy - r * .9), (cx + r, cy - r * .9), (cx + r, cy + r * .1), (cx, cy + r * 1.1), (cx - r, cy + r * .1)],
                  fill=A((20, 40, 24), a), outline=A(LIME, a))
        if t > 27.4:
            d.text((cx, cy - r * .35), "PRÊT", font=COND(54), fill=A(TXT, a), anchor="mm")
            d.text((cx, cy + r * .2), "REFUSÉ", font=COND(54), fill=A(RED, a * eo((t - 27.66) / .3)), anchor="mm")
    if t > 28.88:
        sc = max(.4, back((t - 28.88) / .45))
        d.text((W / 2, 1290), "dépôt rendu", font=SERIF_I(int(76 * sc)), fill=A(LIME, a), anchor="mm")

# ---- 6 : CTA ----
def sc6(L, d, t):
    a = win(t, 30.1, 33.8, fout=0.5)
    if not a: return
    label(d, "06  ·  NEWSLETTER GRATUITE", "UN CALCUL PAR SEMAINE", a)
    d.text((MX, 400), "Tu prépares", font=SERIF(84), fill=A(TXT, a))
    d.text((MX, 505), "ton premier achat ?", font=SERIF_I(88), fill=A(GOLD, a))
    x0, y0, x1, y1 = MX, 760, W - MX, 890
    d.rectangle([x0, y0, x1, y1], fill=A(CHIP, a), outline=A(CHIPB, a), width=2)
    d.text((x0 + 24, y0 + 16), "COMMENTAIRE", font=MONO(17), fill=A(DIM, a))
    word = "COMPROMIS"
    typed = word[:int(cl((t - 30.5) / 0.9) * len(word))]
    cur = "|" if int(t * 2.5) % 2 == 0 else " "
    d.text((x0 + 24, y0 + 46), typed + cur, font=SERIF(58), fill=A(GOLD, a))
    d.text((x1 - 24, (y0 + y1) / 2 + 8), "PUBLIER", font=MONO(22), fill=A(TXT if typed == word else DIM, a), anchor="rm")
    bob = math.sin(t * 5) * 10
    d.polygon([(W / 2 - 22, 970 + bob), (W / 2 + 22, 970 + bob), (W / 2, 1002 + bob)], fill=A(DIM, a))

def end_card(L, d, t):
    if t < 33.9: return
    a = eo((t - 33.9) / 0.5)
    d.text((W / 2, 880), "Commente COMPROMIS", font=SERIF_I(80), fill=A(GOLD, a), anchor="mm")
    d.text((W / 2, 970), "pour recevoir la newsletter", font=SERIF(44), fill=A(TXT, a), anchor="mm")
    for i, line in enumerate(["Contenu éducatif, pas un conseil personnalisé.",
                              "Exemple illustratif. Logement, acquéreur non professionnel.",
                              "Sources : service-public.gouv.fr (F2965, 10/04/2026),",
                              "CCH art. L271-1 ; Code de la consommation art. L313-41."]):
        d.text((W / 2, 1560 + i * 34), line, font=MONO(18), fill=A(DIM2, a), anchor="mm")


def captions(L, d, t):
    if t > AUDIO + 0.2: return
    cur = None
    for i, (s, e, _) in enumerate(SEGS):
        if t >= s - 0.05: cur = i
    if cur is None: return
    s, e, _ = SEGS[cur]
    if t > e + 0.6: return
    words = [w for w in WORDS if s - 1e-6 <= w[0] < e]
    f = COND(48)
    lines, line, lw = [], [], 0
    for w in words:
        ww = d.textlength(w[2] + " ", font=f)
        if lw + ww > 860 and line: lines.append(line); line, lw = [], 0
        line.append(w); lw += ww
    if line: lines.append(line)
    y = 1440
    for ln in lines[:3]:
        total = sum(d.textlength(w[2] + " ", font=f) for w in ln)
        x = W / 2 - total / 2
        for ws, we, w in ln:
            if ws <= t < we + 0.05:
                tw = d.textlength(w, font=f)
                d.rounded_rectangle([x - 8, y - 2, x + tw + 8, y + 64], 10, fill=(198, 240, 107, 255))
                d.text((x, y), w, font=f, fill=(12, 12, 12))
            else:
                d.text((x, y), w, font=f, fill=TXT if t >= ws else (96, 94, 90))
            x += d.textlength(w + " ", font=f)
        y += 64

SCENES = [sc1, sc2, sc3, sc4, sc5, sc6, end_card]
STARTS = [0, 3.75, 12.25, 18.85, 24.25, 30.1, 33.9]
def frame(t):
    img = BG.copy(); L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for sc in SCENES: sc(L, d, t)
    st = max(x for x in STARTS if x <= t)
    k = t - st
    z = 1 + (0.07 * (1 - eo(k / 0.45)) if st > 0 else 0) + 0.012 * min(k, 5) / 5
    if abs(z - 1) > 1e-3:
        Z = L.resize((int(W * z), int(H * z)), Image.BILINEAR)
        L = Z.crop((int((Z.width - W) / 2), int((Z.height - H) / 2), int((Z.width - W) / 2) + W, int((Z.height - H) / 2) + H))
    C = Image.new("RGBA", (W, H), (0, 0, 0, 0)); captions(C, ImageDraw.Draw(C), t)
    img.alpha_composite(L); img.alpha_composite(C); return img.convert("RGB")

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        ims = [frame(float(x)) for x in sys.argv[2:]]
        sh = Image.new("RGB", (360 * len(ims), 640))
        for i, im in enumerate(ims): sh.paste(im.resize((360, 640)), (360 * i, 0))
        sh.save("contact.png"); sys.exit()
    out = sys.argv[1]
    n = int(DUR * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", "voix.mp3", "-filter_complex", f"[1:a]apad=pad_dur={TAIL}[a]",
                          "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(DUR), "-movflags", "+faststart", out],
                         stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print("ok", n)
