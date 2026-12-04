"""NOIR format B : indemnités de remboursement anticipé (IRA), plafond légal."""
import math, subprocess, sys, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

THEME = "b"
W, H, FPS = 1080, 1920, 30
AUDIO = 33.72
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


# ---- 1 : hook ----
def sc1(L, d, t):
    a = win(t, 0, 3.3)
    if not a: return
    label(d, "01  ·  REMBOURSEMENT ANTICIPÉ", "CE QUE LA BANQUE PEUT TE FACTURER", a)
    d.text((MX, 330), "Tu rembourses", font=SERIF(100), fill=A(TXT, a))
    d.text((MX, 450), "ton crédit en avance…", font=SERIF_I(92), fill=A(GOLD, a))
    sc = 1 if t < 2.0 else 1 + 0.06 * math.sin((t - 2.0) * 9) * max(0, 1 - (t - 2.0) / 1.0)
    d.text((MX, 660), "la banque te fait", font=SERIF(84), fill=A(TXT, a))
    d.text((MX, 770), "payer combien ?", font=SERIF_I(int(124 * sc)), fill=A(RED, a))
    # barre du crédit qui se vide d'un coup
    x0, x1, y = MX, W - MX, 1110
    d.rectangle([x0, y, x1, y + 60], fill=A(CHIP, a), outline=A(CHIPB, a), width=2)
    p = 0.72 - 0.72 * eo((t - 1.0) / 0.8)
    d.rectangle([x0 + 4, y + 4, x0 + 4 + (x1 - x0 - 8) * max(p, 0.002), y + 56], fill=A((120, 100, 50), a))
    d.text((x0, y - 40), "CAPITAL RESTANT DÛ", font=MONO(20), fill=A(DIM, a))
    if t > 1.8:
        q = back((t - 1.8) / .5)
        d.text((x1, y + 140), "+ ? €", font=SERIF_I(int(80 * max(.4, q))), fill=A(RED, a), anchor="rm")

# ---- 2 : la règle ----
def sc2(L, d, t):
    a = win(t, 3.4, 11.3)
    if not a: return
    label(d, "02  ·  CE QUE DIT LA LOI", "CODE DE LA CONSOMMATION (CRÉDIT IMMOBILIER)", a)
    q = eo((t - 3.5) / .4)
    d.text((MX, 320), "Pénalité", font=SERIF(96), fill=A(TXT, a * q))
    d.text((MX, 430), "plafonnée.", font=SERIF_I(110), fill=A(LIME, a * q))
    if t > 5.5:
        q = eo((t - 5.5) / .4)
        d.text((MX, 620), "le plus petit des deux :", font=MONO(30), fill=A(DIM, a * q))
    if t > 7.3:
        q = back((t - 7.3) / .5); s = max(0, min(1.05, q))
        chip(d, MX, 700, W - 2 * MX, 190, "OPTION 1", "6 mois d'intérêts", GOLD, a * min(1, s), vsize=64)
        d.text((MX + 22, 840), "sur la somme remboursée, au taux du prêt", font=MONO(19), fill=A(DIM, a * min(1, s)))
    if t > 8.6:
        d.text((W / 2, 945), "OU", font=COND(52), fill=A(TXT, a * eo((t - 8.6) / .3)), anchor="mm")
    if t > 9.6:
        q = back((t - 9.6) / .5); s = max(0, min(1, q))
        chip(d, MX, 1000, W - 2 * MX, 190, "OPTION 2", "3 % du capital restant dû", GOLD, a * s, vsize=60)
        d.text((MX + 22, 1140), "avant le remboursement", font=MONO(19), fill=A(DIM, a * s))

# ---- 3 : exemple ----
def sc3(L, d, t):
    a = win(t, 11.4, 20.1)
    if not a: return
    label(d, "03  ·  EXEMPLE ILLUSTRATIF", "REMBOURSEMENT TOTAL D'UN PRÊT À TAUX FIXE", a)
    q = eo((t - 11.5) / .4)
    sc = max(.5, back((t - 12.6) / .5))
    d.text((MX, 320), "150 000 €", font=SERIF_I(int(124 * sc)), fill=A(TXT, a * q))
    d.text((MX, 470), "restants, à 3,5 %", font=SERIF(64), fill=A(DIM, a * q))
    base, top = 1240, 640
    vmax = 4500.0; hmax = base - top - 80
    bars = [(15.6, "6 MOIS D'INTÉRÊTS", 2625, LIME, 16.7), (18.3, "3 % DU CAPITAL", 4500, RED, 19.2)]
    for i, (t0, lab, v, col, tv) in enumerate(bars):
        if t < t0: continue
        p = eo((t - t0) / 0.8)
        x = MX + 40 + i * 450; bw = 330
        hh = hmax * v / vmax * p
        d.rectangle([x, base - hh, x + bw, base], fill=A(tuple(int(c * .45) for c in col), a), outline=A(col, a), width=3)
        d.text((x + bw / 2, base + 40), lab, font=MONO(20), fill=A(DIM, a), anchor="mm")
        if t > tv:
            d.text((x + bw / 2, base - hh - 50), eur(v * eo((t - tv) / .5)), font=SERIF_I(60), fill=A(col, a), anchor="mm")
    d.line([MX, base, W - MX, base], fill=A(CHIPB, a), width=2)

# ---- 4 : verdict ----
def sc4(L, d, t):
    a = win(t, 20.2, 22.8)
    if not a: return
    label(d, "04  ·  LE PLAFOND", "MIN(2 625 € ; 4 500 €)", a)
    d.text((MX, 360), "Tu paies", font=SERIF(96), fill=A(TXT, a))
    d.text((MX, 470), "au maximum", font=SERIF_I(96), fill=A(TXT, a))
    sc = max(.5, back((t - 21.3) / .5))
    d.text((W / 2, 820), "2 625 €", font=SERIF_I(int(170 * sc)), fill=A(LIME, a), anchor="mm")
    if t > 21.8:
        q = eo((t - 21.8) / .4)
        d.text((W / 2, 1010), "4 500 €", font=SERIF(70), fill=A(DIM, a * q), anchor="mm")
        tw = d.textlength("4 500 €", font=SERIF(70))
        d.line([W / 2 - tw / 2 - 10, 1012, W / 2 - tw / 2 - 10 + (tw + 20) * eo((t - 21.9) / .4), 1012], fill=A(RED, a), width=6)

# ---- 5 : exonérations ----
def sc5(L, d, t):
    a = win(t, 22.9, 27.5)
    if not a: return
    label(d, "05  ·  ZÉRO PÉNALITÉ", "SI TU VENDS TON LOGEMENT APRÈS…", a)
    sc = max(.5, back((t - 23.0) / .5))
    d.text((MX, 320), "0 €", font=SERIF_I(int(150 * sc)), fill=A(LIME, a))
    d.text((MX + 260, 370), "de pénalité si", font=SERIF(60), fill=A(TXT, a))
    d.text((MX + 260, 440), "vente du logement après :", font=MONO(24), fill=A(DIM, a))
    items = [(24.3, "une mutation", "toi ou ton conjoint"), (25.1, "un licenciement", "cessation forcée d'activité"), (26.2, "un décès", "toi ou ton conjoint")]
    for i, (t0, lab, sub) in enumerate(items):
        if t < t0: continue
        p = back((t - t0) / .45); x = MX - 60 * (1 - min(1, p))
        y = 640 + i * 200
        d.rectangle([x, y, x + W - 2 * MX, y + 160], fill=A(CHIP, a), outline=A(CHIPB, a), width=2)
        d.ellipse([x + 26, y + 50, x + 86, y + 110], outline=A(LIME, a), width=4)
        d.line([x + 40, y + 82, x + 52, y + 94, x + 74, y + 66], fill=A(LIME, a), width=5)
        d.text((x + 120, y + 30), lab, font=SERIF(62), fill=A(TXT, a))
        d.text((x + 122, y + 110), sub.upper(), font=MONO(18), fill=A(DIM, a))

# ---- 6 : négocier ----
def sc6(L, d, t):
    a = win(t, 27.6, 30.4)
    if not a: return
    label(d, "06  ·  AVANT DE SIGNER", "LA CLAUSE SE NÉGOCIE AVEC L'OFFRE DE PRÊT", a)
    d.text((MX, 330), "Négocie-les", font=SERIF(96), fill=A(TXT, a))
    d.text((MX, 440), "dès la signature.", font=SERIF_I(96), fill=A(GOLD, a))
    # contrat
    cx, cy = W / 2, 900; bob = math.sin(t * 3) * 6
    d.rectangle([cx - 230, cy - 260 + bob, cx + 230, cy + 260 + bob], fill=A((22, 22, 24), a), outline=A(DIM, a), width=3)
    d.text((cx, cy - 210 + bob), "OFFRE DE PRÊT", font=MONO(26), fill=A(DIM, a), anchor="mm")
    for j in range(6):
        d.line([cx - 180, cy - 140 + j * 50 + bob, cx + 180 - (j % 3) * 50, cy - 140 + j * 50 + bob], fill=A(DIM2, a), width=6)
    if t > 28.7:
        s = max(0, back((t - 28.7) / .4)); sz = 1 + 1.2 * (1 - min(1, s))
        st = Image.new("RGBA", (420, 170), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([5, 5, 415, 165], 18, outline=A(LIME, a), width=8)
        sd.text((210, 88), "IRA : 0 €", font=COND(84), fill=A(LIME, a), anchor="mm")
        st = st.rotate(-12, expand=True, resample=Image.BICUBIC)
        st = st.resize((int(st.width * sz), int(st.height * sz)))
        L.alpha_composite(st, (int(cx - st.width / 2), int(cy + 60 - st.height / 2 + bob)))

# ---- 7 : CTA ----
def sc7(L, d, t):
    a = win(t, 30.5, 33.65, fout=0.5)
    if not a: return
    label(d, "07  ·  NEWSLETTER GRATUITE", "UN CALCUL PAR SEMAINE", a)
    d.text((MX, 400), "Tu veux", font=SERIF(84), fill=A(TXT, a))
    d.text((MX, 505), "rembourser plus tôt ?", font=SERIF_I(88), fill=A(GOLD, a))
    x0, y0, x1, y1 = MX, 760, W - MX, 890
    d.rectangle([x0, y0, x1, y1], fill=A(CHIP, a), outline=A(CHIPB, a), width=2)
    d.text((x0 + 24, y0 + 16), "COMMENTAIRE", font=MONO(17), fill=A(DIM, a))
    word = "AVANCE"
    typed = word[:int(cl((t - 30.9) / 0.8) * len(word))]
    cur = "|" if int(t * 2.5) % 2 == 0 else " "
    d.text((x0 + 24, y0 + 46), typed + cur, font=SERIF(58), fill=A(GOLD, a))
    d.text((x1 - 24, (y0 + y1) / 2 + 8), "PUBLIER", font=MONO(22), fill=A(TXT if typed == word else DIM, a), anchor="rm")
    bob = math.sin(t * 5) * 10
    d.polygon([(W / 2 - 22, 970 + bob), (W / 2 + 22, 970 + bob), (W / 2, 1002 + bob)], fill=A(DIM, a))

def end_card(L, d, t):
    if t < 33.7: return
    a = eo((t - 33.7) / 0.5)
    d.text((W / 2, 880), "Commente AVANCE", font=SERIF_I(84), fill=A(GOLD, a), anchor="mm")
    d.text((W / 2, 970), "pour recevoir la newsletter", font=SERIF(44), fill=A(TXT, a), anchor="mm")
    for i, line in enumerate(["Contenu éducatif, pas un conseil personnalisé.",
                              "Exemple illustratif, prêt à taux fixe.",
                              "Sources : service-public.gouv.fr (F1669, 16/09/2026),",
                              "Code de la consommation, art. L313-47 et L313-48."]):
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

SCENES = [sc1, sc2, sc3, sc4, sc5, sc6, sc7, end_card]
STARTS = [0, 3.4, 11.4, 20.2, 22.9, 27.6, 30.5, 33.7]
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
