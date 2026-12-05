"""NOIR format A (Victoria, THEME a) : crédit 20 ou 25 ans, 145 €/mois de moins mais ~28 000 € d'intérêts en plus."""
import math, subprocess, sys, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

THEME = "a"
W, H, FPS = 1080, 1920, 30
AUDIO = 32.42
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
    gd.ellipse([W / 2 - 520, 520, W / 2 + 520, 1500], fill=(34, 28, 16))
    g = np.asarray(g.filter(ImageFilter.GaussianBlur(160)), dtype="int16")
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




def bars(d, a, t, items, base, mh, vmax, w=300, gap=80, fmt=None, x0=None):
    n = len(items); tw = n * w + (n - 1) * gap; x0 = (W - tw) / 2 if x0 is None else x0
    for k, (lab, val, col, t0) in enumerate(items):
        x = x0 + k * (w + gap)
        p = back((t - t0) / .7) if t > t0 else 0
        h = mh * val / vmax * p
        if h > 0:
            d.rectangle([x, base - h, x + w, base], fill=A(tuple(int(c * .3) for c in col), a), outline=A(col, a), width=3)
            if p >= .9: d.text((x + w / 2, base - h - 55), fmt(val) if fmt else str(val), font=SERIF(58), fill=A(col, a), anchor="mm")
        d.text((x + w / 2, base + 44), lab, font=COND(38), fill=A(TXT, a), anchor="mm")

# ---- 1 : hook ----
def sc1(L, d, t):
    a = win(t, 0, 4.0)
    if not a: return
    label(d, "01  ·  DURÉE DU CRÉDIT", "20 ANS OU 25 ANS ?", a)
    d.text((MX, 320), "Ton crédit sur", font=SERIF(84), fill=A(TXT, a))
    sc = max(.6, back(t / .5)) if t > 0 else 1
    d.text((MX, 430), "25 ans", font=SERIF_I(int(190 * sc)), fill=A(GOLD, a))
    d.text((MX + 10, 650), "au lieu de 20 ?", font=SERIF(84), fill=A(TXT, a))
    if t > 2.6:
        q = eo((t - 2.6) / .4)
        d.text((MX, 860), "ça coûte combien", font=SERIF_I(92), fill=A(GOLD, a * q))
        d.text((MX, 970), "de plus ?", font=SERIF_I(92), fill=A(GOLD, a * q))
    # calendrier : 20 cases + 5 rouges
    for i in range(25):
        x = MX + (i % 13) * 68; y = 1150 + (i // 13) * 80
        on = i >= 20 and t > 1.2 + (i - 20) * .15
        d.rectangle([x, y, x + 54, y + 62], fill=A(tuple(int(c * .35) for c in (RED if on else GOLD)) if (on or i < 20) else CHIP, a), outline=A(RED if on else (GOLD if i < 20 else CHIPB), a), width=2)

# ---- 2 : taux ----
def sc2(L, d, t):
    a = win(t, 4.1, 11.05)
    if not a: return
    label(d, "02  ·  TAUX MOYENS · DÉBUT DÉCEMBRE 2026", "HORS ASSURANCE · SOURCE : PRETTO", a)
    d.text((MX, 320), "Plus c'est long,", font=SERIF(84), fill=A(TXT, a))
    d.text((MX, 425), "plus c'est cher", font=SERIF_I(96), fill=A(GOLD, a))
    f = lambda v: f"{v:.2f} %".replace(".", ",")
    # barres à partir de 3 % pour lisibilité
    items = [("15 ANS", 3.59, TXT, 4.6), ("20 ANS", 3.80, TXT, 5.6), ("25 ANS", 3.91, GOLD, 8.4)]
    base = 1300; mh = 560
    n = 3; w = 250; gap = 60; x0 = (W - (n * w + (n - 1) * gap)) / 2
    for k, (lab, val, col, t0) in enumerate(items):
        x = x0 + k * (w + gap); p = back((t - t0) / .7) if t > t0 else 0
        h = mh * (val - 3.0) / 0.91 * p
        if h > 0:
            d.rectangle([x, base - h, x + w, base], fill=A(tuple(int(c * .3) for c in col), a), outline=A(col, a), width=3)
            if p >= .9: d.text((x + w / 2, base - h - 50), f(val), font=SERIF(54), fill=A(col, a), anchor="mm")
        d.text((x + w / 2, base + 44), lab, font=COND(38), fill=A(TXT, a), anchor="mm")
    d.text((W / 2, base + 100), "axe à partir de 3 %", font=MONO(20), fill=A(DIM2, a), anchor="mm")

# ---- 3 : mensualités ----
def sc3(L, d, t):
    a = win(t, 11.15, 19.95)
    if not a: return
    label(d, "03  ·  EXEMPLE ILLUSTRATIF", "200 000 € EMPRUNTÉS · HORS ASSURANCE", a)
    q = eo((t - 11.2) / .4)
    chip(d, MX, 300, W - 2 * MX, 170, "MONTANT EMPRUNTÉ", "", TXT, a * q)
    v = 200000 * eo((t - 12.6) / 1.0) if t > 12.6 else 0
    d.text((MX + 22, 346), eur(round(v, -3) if v < 199000 else 200000), font=SERIF_I(80), fill=A(GOLD, a * q))
    d.text((MX, 560), "Mensualité", font=MONO(26), fill=A(DIM, a))
    bars(d, a, t, [("20 ANS · 3,80 %", 1191, TXT, 14.6), ("25 ANS · 3,91 %", 1046, GOLD, 18.0)], 1260, 520, 1191, w=340, gap=120, fmt=eur)

# ---- 4 : le vrai coût ----
def sc4(L, d, t):
    a = win(t, 20.05, 25.4)
    if not a: return
    label(d, "04  ·  LE VRAI COÛT", "INTÉRÊTS TOTAUX · EXEMPLE ILLUSTRATIF", a)
    s1 = max(.5, back((t - 20.1) / .5))
    d.text((MX, 290), "− 145 € / mois", font=SERIF_I(int(110 * s1)), fill=A(GREEN, a))
    if t > 22.4:
        s2 = max(.5, back((t - 22.4) / .5))
        v = 27891 * eo((t - 22.5) / 1.2)
        d.text((MX, 440), "+ " + eur(round(v, -1)), font=SERIF_I(int(130 * s2)), fill=A(RED, a))
        d.text((MX + 8, 600), "d'intérêts en plus", font=MONO(28), fill=A(DIM, a))
    bars(d, a, t, [("20 ANS", 85837, TXT, 22.6), ("25 ANS", 113728, RED, 23.0)], 1290, 520, 113728, w=340, gap=120, fmt=eur)

# ---- 5 : arbitrage ----
def sc5(L, d, t):
    a = win(t, 25.5, 29.3)
    if not a: return
    label(d, "05  ·  L'ARBITRAGE", "INFO GÉNÉRALE · PAS UN CONSEIL PERSONNALISÉ", a)
    ang = 0.12 * math.sin((t - 25.5) * 2.2) * (1 - eo((t - 27.6) / 1.0))
    cx, cy = W / 2, 820
    d.polygon([(cx, cy), (cx - 50, cy + 260), (cx + 50, cy + 260)], fill=A(CHIPB, a))
    dx, dy = 380 * math.cos(ang), 380 * math.sin(ang)
    d.line([cx - dx, cy - dy, cx + dx, cy + dy], fill=A(TXT, a), width=8)
    for sgn, lab1, lab2, col, t0 in [(-1, "MARGE", "chaque mois", GREEN, 25.6), (1, "INTÉRÊTS", "au total", GOLD, 26.9)]:
        if t < t0: continue
        q = eo((t - t0) / .4)
        px, py = cx + sgn * dx, cy + sgn * dy
        d.line([px, py, px, py + 120], fill=A(DIM, a * q), width=3)
        d.rectangle([px - 170, py + 120, px + 170, py + 270], fill=A(CHIP, a * q), outline=A(col, a * q), width=3)
        d.text((px, py + 172), lab1, font=COND(46), fill=A(col, a * q), anchor="mm")
        d.text((px, py + 228), lab2, font=SERIF_I(36), fill=A(TXT, a * q), anchor="mm")
    if t > 28.3:
        d.text((W / 2, 400), "à toi de choisir", font=SERIF_I(96), fill=A(GOLD, a * eo((t - 28.3) / .4)), anchor="mm")

# ---- 6 : CTA ----
def sc6(L, d, t):
    a = win(t, 29.4, 32.35, fout=0.5)
    if not a: return
    label(d, "06  ·  NEWSLETTER GRATUITE", "UN CALCUL PAR SEMAINE", a)
    d.text((MX, 400), "Tu veux d'autres", font=SERIF(84), fill=A(TXT, a))
    d.text((MX, 505), "calculs comme ça ?", font=SERIF_I(90), fill=A(GOLD, a))
    x0, y0, x1, y1 = MX, 760, W - MX, 890
    d.rectangle([x0, y0, x1, y1], fill=A(CHIP, a), outline=A(CHIPB, a), width=2)
    d.text((x0 + 24, y0 + 16), "COMMENTAIRE", font=MONO(17), fill=A(DIM, a))
    word = "DURÉE"
    typed = word[:int(cl((t - 29.6) / 0.6) * len(word))]
    cur = "|" if int(t * 2.5) % 2 == 0 else " "
    d.text((x0 + 24, y0 + 46), typed + cur, font=SERIF(58), fill=A(GOLD, a))
    d.text((x1 - 24, (y0 + y1) / 2 + 8), "PUBLIER", font=MONO(22), fill=A(TXT if typed == word else DIM, a), anchor="rm")
    bob = math.sin(t * 5) * 10
    d.polygon([(W / 2 - 22, 970 + bob), (W / 2 + 22, 970 + bob), (W / 2, 1002 + bob)], fill=A(DIM, a))

def end_card(L, d, t):
    if t < 32.4: return
    a = eo((t - 32.4) / 0.5)
    d.text((W / 2, 880), "Commente DURÉE", font=SERIF_I(80), fill=A(GOLD, a), anchor="mm")
    d.text((W / 2, 970), "pour recevoir la newsletter", font=SERIF(44), fill=A(TXT, a), anchor="mm")
    for i, line in enumerate(["Contenu éducatif, pas un conseil personnalisé. Exemple illustratif.",
                              "Taux moyens hors assurance : Pretto, décembre 2026 (via MoneyVox, 02/12/2026).",
                              "Mensualités et intérêts : calcul à échéances constantes, 200 000 €."]):
        d.text((W / 2, 1580 + i * 34), line, font=MONO(18), fill=A(DIM2, a), anchor="mm")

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
            d.text((x, y), w, font=f, fill=TXT if t >= ws else (96, 94, 90))
            x += d.textlength(w + " ", font=f)
        y += 64

SCENES = [sc1, sc2, sc3, sc4, sc5, sc6, end_card]
STARTS = [0, 4.1, 11.15, 20.05, 25.5, 29.4, 32.4]
def frame(t):
    img = BG.copy(); L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for sc in SCENES: sc(L, d, t)
    st = max(x for x in STARTS if x <= t)
    k = t - st
    z = 1 + 0.012 * min(k, 5) / 5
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
