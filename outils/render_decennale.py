"""NOIR format A (Victoria, THEME a) : garanties après travaux, 1 an / 2 ans / 10 ans, décennale transmise à l'acheteur."""
import os, sys, math
os.environ.setdefault("THEME", "a")
from noirbase import *

def sc1(L, d, t):
    a = win(t, 0, 4.95)
    if not a: return
    label(d, "01  ·  ACHAT DANS L'ANCIEN RÉCENT", "LOGEMENT CONSTRUIT IL Y A 8 ANS", a)
    d.text((MX, 320), "Une grosse fissure", font=SERIF(92), fill=A(TXT, a))
    d.text((MX, 430), "dans un appart de 8 ans…", font=SERIF_I(80), fill=A(GOLD, a))
    # mur + fissure qui se dessine
    x0, y0, x1, y1 = MX + 40, 620, W - MX - 40, 1180
    d.rectangle([x0, y0, x1, y1], fill=A((24, 23, 22), a), outline=A(CHIPB, a), width=3)
    for j in range(5):
        yy = y0 + 70 + j * 105
        d.line([x0 + 20, yy, x1 - 20, yy], fill=A((34, 33, 31), a), width=2)
    pts = [(560, 640), (535, 720), (575, 790), (520, 880), (560, 960), (505, 1050), (540, 1160)]
    p = eo((t - 0.6) / 2.6) * (len(pts) - 1)
    k = int(p)
    path = pts[:k + 1]
    if k < len(pts) - 1:
        f = p - k; (ax, ay), (bx, by) = pts[k], pts[k + 1]; path = path + [(ax + (bx - ax) * f, ay + (by - ay) * f)]
    if len(path) > 1: d.line(path, fill=A(RED, a), width=7, joint="curve")
    if t > 4.2:
        q = back((t - 4.2) / .45); sc = max(.4, q)
        d.text((W / 2, 1300), "Qui paie ?", font=SERIF_I(int(130 * sc)), fill=A(RED, a), anchor="mm")

GAR = [(8.28, 1, "PARFAIT ACHÈVEMENT", "tous les défauts signalés", GOLD),
       (11.74, 2, "BON FONCTIONNEMENT", "équipements démontables (ex. ballon d'eau chaude)", BLUE),
       (16.74, 10, "DÉCENNALE", "solidité menacée ou logement inhabitable", LIME)]

def axis(d, a, y, x0, x1, t0):
    p = eo((t0) / .6)
    d.line([x0, y, x0 + (x1 - x0) * p, y], fill=A(DIM, a), width=3)
    for yr in range(0, 11):
        x = x0 + (x1 - x0) * yr / 10
        if x > x0 + (x1 - x0) * p + 1: break
        d.line([x, y - 10, x, y + 10], fill=A(DIM, a), width=2)
        if yr in (0, 1, 2, 5, 8, 10):
            d.text((x, y + 40), f"{yr}", font=MONO(24), fill=A(DIM, a), anchor="mm")
    if p > .99: d.text((x1, y + 78), "ANS APRÈS LA RÉCEPTION", font=MONO(17), fill=A(DIM2, a), anchor="rm")

def sc2(L, d, t):
    a = win(t, 5.0, 21.9)
    if not a: return
    label(d, "02  ·  APRÈS LA RÉCEPTION DES TRAVAUX", "3 GARANTIES LÉGALES DES CONSTRUCTEURS", a)
    q = eo((t - 5.1) / .4)
    d.text((MX, 320), "3 garanties,", font=SERIF(100), fill=A(TXT, a * q))
    d.text((MX, 435), "3 durées.", font=SERIF_I(100), fill=A(GOLD, a * q))
    x0, x1, ya = MX + 10, W - MX - 10, 1260
    axis(d, a, ya, x0, x1, t - 6.2)
    for i, (t0, yrs, lab, sub, col) in enumerate(GAR):
        if t < t0: continue
        p = eo((t - t0) / .9)
        y = 640 + i * 190
        xe = x0 + (x1 - x0) * yrs / 10 * p
        d.rectangle([x0, y, max(x0 + 4, xe), y + 70], fill=A(tuple(int(c * .4) for c in col), a), outline=A(col, a), width=3)
        sc = max(.5, back((t - t0) / .5))
        big = f"{yrs} an" + ("s" if yrs > 1 else "")
        tx = max(xe + 20, x0 + 20) if yrs < 5 else x0 + 22
        d.text((tx, y + 35), big, font=SERIF_I(int(52 * sc)), fill=A(col if yrs < 5 else (12, 12, 12), a), anchor="lm")
        d.text((x0, y + 90), lab, font=MONO(22), fill=A(col, a)); d.text((x0, y + 122), sub, font=MONO(20), fill=A(DIM, a))

def sc3(L, d, t):
    a = win(t, 22.0, 26.3)
    if not a: return
    label(d, "03  ·  LA DÉCENNALE SUIT LE BIEN", "ELLE PROTÈGE AUSSI LES PROPRIÉTAIRES SUIVANTS", a)
    d.text((MX, 320), "Tu achètes à 8 ans ?", font=SERIF(84), fill=A(TXT, a))
    d.text((MX, 430), "Encore 2 ans couverts.", font=SERIF_I(84), fill=A(LIME, a))
    x0, x1, y = MX + 10, W - MX - 10, 820
    d.rectangle([x0, y, x1, y + 90], fill=A(CHIP, a), outline=A(CHIPB, a), width=2)
    p = eo((t - 22.3) / .8)
    x8 = x0 + (x1 - x0) * .8
    d.rectangle([x0 + 3, y + 3, x0 + 3 + (x8 - x0 - 3) * p, y + 87], fill=A((50, 48, 44), a))
    d.text((x0 + 22, y + 45), "ANCIEN PROPRIÉTAIRE", font=MONO(20), fill=A(DIM, a), anchor="lm")
    if t > 23.8:
        q = eo((t - 23.8) / .6)
        d.rectangle([x8, y + 3, x8 + (x1 - x8 - 3) * q, y + 87], fill=A((70, 92, 40), a))
        d.text(((x8 + x1) / 2, y + 45), "TOI", font=COND(40), fill=A(LIME, a * q), anchor="mm")
    axis(d, a, y + 170, x0, x1, 3)
    d.line([x8, y - 40, x8, y + 130], fill=A(GOLD, a), width=4)
    d.text((x8, y - 70), "TU ACHÈTES", font=MONO(20), fill=A(GOLD, a), anchor="mm")

def sc4(L, d, t):
    a = win(t, 26.38, 30.0)
    if not a: return
    label(d, "04  ·  AVANT DE SIGNER", "MENTION ANNEXÉE À L'ACTE SI MOINS DE 10 ANS", a)
    d.text((MX, 320), "Demande", font=SERIF(96), fill=A(TXT, a))
    d.text((MX, 430), "l'attestation.", font=SERIF_I(96), fill=A(GOLD, a))
    cx, cy = W / 2, 930; bob = math.sin(t * 3) * 6
    d.rectangle([cx - 250, cy - 270 + bob, cx + 250, cy + 270 + bob], fill=A((22, 22, 24), a), outline=A(DIM, a), width=3)
    d.text((cx, cy - 215 + bob), "ATTESTATION", font=MONO(26), fill=A(DIM, a), anchor="mm")
    d.text((cx, cy - 175 + bob), "DOMMAGES-OUVRAGE", font=MONO(26), fill=A(GOLD, a), anchor="mm")
    for j in range(6):
        d.line([cx - 190, cy - 100 + j * 50 + bob, cx + 190 - (j % 3) * 50, cy - 100 + j * 50 + bob], fill=A(DIM2, a), width=6)
    if t > 28.2:
        s = max(0, back((t - 28.2) / .4)); sz = 1 + 1.2 * (1 - min(1, s))
        st = Image.new("RGBA", (440, 170), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([5, 5, 435, 165], 18, outline=A(LIME, a), width=8)
        sd.text((220, 88), "VÉRIFIÉ", font=COND(90), fill=A(LIME, a), anchor="mm")
        st = st.rotate(-12, expand=True, resample=Image.BICUBIC)
        st = st.resize((int(st.width * sz), int(st.height * sz)))
        L.alpha_composite(st, (int(cx - st.width / 2), int(cy + 80 - st.height / 2 + bob)))

def sc5(L, d, t):
    a = win(t, 30.05, AUDIO, fout=0.5)
    if not a: return
    label(d, "05  ·  NEWSLETTER GRATUITE", "UN SUJET IMMO PAR SEMAINE", a)
    d.text((MX, 400), "Tu achètes", font=SERIF(84), fill=A(TXT, a))
    d.text((MX, 505), "un logement récent ?", font=SERIF_I(88), fill=A(GOLD, a))
    x0, y0, x1, y1 = MX, 760, W - MX, 890
    d.rectangle([x0, y0, x1, y1], fill=A(CHIP, a), outline=A(CHIPB, a), width=2)
    d.text((x0 + 24, y0 + 16), "COMMENTAIRE", font=MONO(17), fill=A(DIM, a))
    word = "DÉCENNALE"
    typed = word[:int(cl((t - 30.3) / 0.8) * len(word))]
    cur = "|" if int(t * 2.5) % 2 == 0 else " "
    d.text((x0 + 24, y0 + 46), typed + cur, font=SERIF(58), fill=A(GOLD, a))
    d.text((x1 - 24, (y0 + y1) / 2 + 8), "PUBLIER", font=MONO(22), fill=A(TXT if typed == word else DIM, a), anchor="rm")

def end_card(L, d, t):
    if t < AUDIO + 0.05: return
    a = eo((t - AUDIO - 0.05) / 0.5)
    d.text((W / 2, 880), "Commente DÉCENNALE", font=SERIF_I(80), fill=A(GOLD, a), anchor="mm")
    d.text((W / 2, 970), "pour recevoir la newsletter gratuite", font=SERIF(42), fill=A(TXT, a), anchor="mm")
    for i, line in enumerate(["Contenu éducatif, pas un conseil personnalisé.",
                              "Durées comptées à partir de la réception des travaux.",
                              "Sources : service-public.gouv.fr (F2958, 25/09/2026 ;",
                              "F2034, 10/04/2026), Code civil art. 1792 et suivants."]):
        d.text((W / 2, 1560 + i * 34), line, font=MONO(18), fill=A(DIM2, a), anchor="mm")

SCENES = [sc1, sc2, sc3, sc4, sc5, end_card]
STARTS = [0, 5.0, 22.0, 26.38, 30.05, AUDIO + 0.05]
if __name__ == "__main__":
    run(SCENES, STARTS, "voix.mp3")
