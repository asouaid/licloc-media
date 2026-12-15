"""NOIR format A (Victoria, THEME a) : fonds de travaux de copropriété, non remboursé à la vente sauf accord avec l'acheteur."""
import os, sys, math
os.environ.setdefault("THEME", "a")
from noirbase import *

CH, TX, YRS = 2400, 0.05, 8
PAN = CH * TX; TOT = PAN * YRS
assert PAN == 120 and TOT == 960

def building(d, x, y, w, h, a, hot=None, floors=5, cols=4):
    d.rectangle([x, y, x + w, y + h], fill=A((22, 21, 20), a), outline=A(DIM, a), width=3)
    d.polygon([(x - 16, y), (x + w + 16, y), (x + w - 24, y - 50), (x + 24, y - 50)], fill=A((34, 32, 28), a), outline=A(DIM, a))
    gw, gh = w / cols, (h - 30) / floors
    for r in range(floors):
        for c in range(cols):
            bx = [x + c * gw + gw * .24, y + 18 + r * gh + gh * .12, x + (c + 1) * gw - gw * .24, y + 18 + (r + 1) * gh - gh * .22]
            on = hot == (r, c)
            d.rectangle(bx, fill=A(GOLD if on else (40, 38, 35), a), outline=A(GOLD if on else DIM2, a), width=2)
    return gw, gh

def jar(d, x, y, w, h, fill, a, col=GOLD):
    if fill > 0:
        yy = y + h - 8 - (h - 30) * cl(fill)
        d.rounded_rectangle([x + 8, yy, x + w - 8, y + h - 8], 14, fill=A(tuple(int(c * .55) for c in col), a))
        d.line([x + 14, yy, x + w - 14, yy], fill=A(col, a), width=4)
    d.rounded_rectangle([x, y, x + w, y + h], 24, outline=A(TXT, a * .8), width=5)
    d.rounded_rectangle([x - 10, y - 26, x + w + 10, y + 4], 8, fill=A((40, 38, 35), a), outline=A(TXT, a * .8), width=4)

def sc1(L, d, t):
    a = win(t, 0, 4.05)
    if not a: return
    label(d, "01  ·  REVENTE EN COPROPRIÉTÉ", "LE FONDS DE TRAVAUX", a)
    d.text((MX, 320), "Tu vends ton appart…", font=SERIF(88), fill=A(TXT, a))
    d.text((MX, 428), "tu récupères l'argent ?", font=SERIF_I(88), fill=A(GOLD, a))
    if t <= 3.55:
        building(d, MX + 20, 760, 380, 520, a, hot=(2, 1))
        jx, jy = 650, 900
        jar(d, jx, jy, 270, 380, .25 + .55 * eo(t / 2.2), a)
        d.text((jx + 135, jy + 425), "FONDS DE TRAVAUX", font=MONO(24), fill=A(GOLD, a), anchor="mm")
        for i in range(4):
            k = (t * .7 + i / 4) % 1
            if t < 2.8:
                bx = 420 + (jx + 100 - 420) * k; by = 930 - math.sin(k * math.pi) * 120
                bill(L, bx, by, 74, 40, GREEN, a * math.sin(k * math.pi), rot=k * 40 - 20)
    if t > 3.55:
        sz = int(250 * max(.5, back((t - 3.55) / .3)))
        d.text((W / 2, 1010), "Non.", font=SERIF_I(sz), fill=A(RED, a), anchor="mm")

def sc2(L, d, t):
    a = win(t, 4.15, 7.5)
    if not a: return
    label(d, "02  ·  CHAQUE ANNÉE", "COTISATION OBLIGATOIRE, MINIMUM LÉGAL", a)
    d.text((MX, 320), "Tu verses au moins", font=SERIF(88), fill=A(TXT, a))
    d.text((MX, 428), "5 % du budget.", font=SERIF_I(88), fill=A(GOLD, a))
    x0, y0, n, g = 175, 660, 10, 73
    for i in range(100):
        r, c = divmod(i, n); q = cl((t - 4.3 - i * .006) / .2)
        hot = i < 5 and t > 5.6
        x, y = x0 + c * g, y0 + r * g * .8
        d.rectangle([x, y, x + g - 12, y + g * .8 - 12], fill=A(GOLD if hot else (38, 37, 35), a * q))
    if t > 5.6: d.text((MX, 1270), "5 % = fonds de travaux", font=SERIF(50), fill=A(GOLD, a * eo((t - 5.6) / .3)))
    if t > 6.4: d.text((MX, 1340), "BUDGET ANNUEL DE LA COPROPRIÉTÉ", font=MONO(24), fill=A(DIM, a))

def sc3(L, d, t):
    a = win(t, 7.6, 13.95)
    if not a: return
    label(d, "03  ·  EXEMPLE ILLUSTRATIF", "2 400 € DE CHARGES PAR AN (BUDGET COURANT)", a)
    q = eo((t - 8.5) / .4)
    d.text((MX, 310), "2 400 € de charges", font=SERIF(84), fill=A(TXT, a * q))
    if t > 10.6: d.text((MX, 415), "120 € par an mis de côté", font=SERIF_I(76), fill=A(GOLD, a * eo((t - 10.6) / .4)))
    x0, yb, bw = MX + 20, 1290, 84
    d.line([MX, yb, W - MX, yb], fill=A(DIM, a), width=3)
    for i in range(YRS):
        t0 = 10.9 if i == 0 else 11.85 + (i - 1) * .13
        p = eo((t - t0) / .4)
        x = x0 + i * 107; h = 470 * (i + 1) / YRS * p
        if p > 0: d.rectangle([x, yb - h, x + bw, yb], fill=A(tuple(int(c * .5) for c in GOLD) if i < 7 else GOLD, a), outline=A(GOLD, a), width=2)
        d.text((x + bw / 2, yb + 32), f"AN {i+1}", font=MONO(22), fill=A(DIM, a), anchor="mm")
    if t > 12.75:
        v = TOT * eo((t - 12.75) / .6)
        d.text((MX, 600), eur(v), font=SERIF_I(int(170 * max(.7, back((t - 12.75) / .4)))), fill=A(LIME, a))
        d.text((MX, 800), "EN 8 ANS", font=MONO(28), fill=A(DIM, a))

def sc4(L, d, t):
    a = win(t, 14.05, 17.7)
    if not a: return
    label(d, "04  ·  LA RÈGLE", "LOI DU 10 JUILLET 1965, ART. 14-2-1", a)
    d.text((MX, 320), "L'argent reste", font=SERIF(96), fill=A(TXT, a))
    d.text((MX, 432), "attaché au lot.", font=SERIF_I(96), fill=A(GOLD, a))
    building(d, 330, 730, 420, 540, a, hot=(2, 1))
    mv = eio((t - 15.9) / 1.2)
    # vendeur qui part les mains vides
    vx = 790 + 130 * mv; vy = 1090
    d.ellipse([vx - 34, vy - 34, vx + 34, vy + 34], fill=A(DIM, a)); d.rounded_rectangle([vx - 48, vy + 42, vx + 48, vy + 180], 30, fill=A(DIM, a))
    d.text((vx, vy - 66), "VENDEUR", font=MONO(22), fill=A(TXT, a), anchor="mm")
    p = eo((t - 14.7) / .5)
    if p > 0:
        d.rounded_rectangle([110, 925, 110 + 210, 1005], 12, fill=A((50, 42, 20), a * p), outline=A(GOLD, a * p), width=3)
        d.text((215, 965), "960 €", font=SERIF(52), fill=A(GOLD, a * p), anchor="mm")
        d.line([320, 965, 460, 1005], fill=A(GOLD, a * p), width=5)
    if t > 17.0:
        d.text((vx, vy + 225), "0 €", font=SERIF_I(int(84 * max(.6, back((t - 17.0) / .35)))), fill=A(RED, a), anchor="mm")

def sc5(L, d, t):
    a = win(t, 17.8, 21.9)
    if not a: return
    label(d, "05  ·  LA SOLUTION", "SI L'ACHETEUR EST D'ACCORD", a)
    d.text((MX, 320), "L'acheteur peut", font=SERIF(92), fill=A(TXT, a))
    d.text((MX, 430), "te le rembourser.", font=SERIF_I(92), fill=A(LIME, a))
    y = 900
    for x, lab, col in [(220, "ACHETEUR", BLUE), (860, "TOI", GOLD)]:
        d.ellipse([x - 50, y - 110, x + 50, y - 10], fill=A(col, a)); d.rounded_rectangle([x - 74, y + 4, x + 74, y + 190], 44, fill=A(col, a))
        d.text((x, y + 230), lab, font=MONO(26), fill=A(TXT, a), anchor="mm")
    d.line([330, y + 60, 735, y + 60], fill=A(DIM2, a), width=3)
    if t > 19.4:
        k = eio((t - 19.6) / 1.1)
        bill(L, 330 + 290 * k, y - 10 - 60 * math.sin(k * math.pi), 130, 70, GREEN, a, rot=10 * math.sin(k * 6))
        d.text((W / 2, y - 130), "960 €", font=SERIF_I(84), fill=A(GREEN, a * eo((t - 19.5) / .4)), anchor="mm")
    if t > 21.0:
        q = eo((t - 21.0) / .35)
        d.rectangle([240, 1225, 840, 1325], fill=A(CHIP, a * q), outline=A(LIME, a * q), width=3)
        d.text((W / 2, 1275), "EN PLUS DU PRIX", font=COND(54), fill=A(LIME, a * q), anchor="mm")

def sc6(L, d, t):
    a = win(t, 21.97, 26.4)
    if not a: return
    label(d, "06  ·  AVANT DE SIGNER", "PAS D'ACCORD, PAS DE REMBOURSEMENT", a)
    d.text((MX, 320), "Un accord écrit", font=SERIF(92), fill=A(TXT, a))
    d.text((MX, 430), "dans l'acte de vente.", font=SERIF_I(88), fill=A(GOLD, a))
    cx, cy = W / 2, 950; b = math.sin(t * 3) * 6
    d.rectangle([cx - 280, cy - 320 + b, cx + 280, cy + 340 + b], fill=A((22, 22, 24), a), outline=A(DIM, a), width=3)
    d.text((cx, cy - 265 + b), "ACTE DE VENTE", font=MONO(30), fill=A(TXT, a), anchor="mm")
    for j in range(3): d.line([cx - 220, cy - 195 + j * 45 + b, cx + 220 - (j % 2) * 70, cy - 195 + j * 45 + b], fill=A(DIM2, a), width=6)
    p = eo((t - 23.1) / .5)
    if p > 0:
        d.rectangle([cx - 240, cy - 40 + b, cx - 240 + 480 * p, cy + 90 + b], fill=A((58, 48, 20), a), outline=A(GOLD, a), width=3)
        if p > .8:
            d.text((cx, cy + 2 + b), "FONDS DE TRAVAUX", font=MONO(26), fill=A(GOLD, a), anchor="mm")
            d.text((cx, cy + 50 + b), "remboursé au vendeur", font=SERIF_I(38), fill=A(TXT, a), anchor="mm")
    if t > 24.7:
        k = eo((t - 24.7) / 1.1); n = max(2, int(60 * k))
        pts = [(cx - 190 + 330 * i / 60, cy + 215 + b + math.sin(i * .55) * 34 * (1 - i / 80)) for i in range(n)]
        d.line(pts, fill=A(LIME, a), width=6, joint="curve")
        d.text((cx - 220, cy + 285 + b), "SIGNATURES", font=MONO(20), fill=A(DIM, a), anchor="lm")

def sc7(L, d, t):
    a = win(t, 26.5, AUDIO, fout=0.5)
    if not a: return
    label(d, "07  ·  NEWSLETTER GRATUITE", "UN SUJET IMMO PAR SEMAINE", a)
    d.text((MX, 400), "Tu vends", font=SERIF(92), fill=A(TXT, a))
    d.text((MX, 510), "en copropriété ?", font=SERIF_I(96), fill=A(GOLD, a))
    x0, y0, x1, y1 = MX, 760, W - MX, 890
    d.rectangle([x0, y0, x1, y1], fill=A(CHIP, a), outline=A(CHIPB, a), width=2)
    d.text((x0 + 24, y0 + 16), "COMMENTAIRE", font=MONO(17), fill=A(DIM, a))
    word = "FONDS"; typed = word[:int(cl((t - 27.9) / 0.6) * len(word))]
    cur = "|" if int(t * 2.5) % 2 == 0 else " "
    d.text((x0 + 24, y0 + 46), typed + cur, font=SERIF(58), fill=A(GOLD, a))
    d.text((x1 - 24, (y0 + y1) / 2 + 8), "PUBLIER", font=MONO(22), fill=A(TXT if typed == word else DIM, a), anchor="rm")

def end_card(L, d, t):
    if t < AUDIO + 0.05: return
    a = eo((t - AUDIO - 0.05) / 0.5)
    d.text((W / 2, 880), "Commente FONDS", font=SERIF_I(96), fill=A(GOLD, a), anchor="mm")
    d.text((W / 2, 980), "pour recevoir la newsletter gratuite", font=SERIF(42), fill=A(TXT, a), anchor="mm")
    for i, line in enumerate(["Contenu éducatif, pas un conseil personnalisé.",
                              "Exemple illustratif : 5 % de 2 400 € pendant 8 ans, montant non utilisé.",
                              "Sources : service-public.gouv.fr (F34026, 09/06/2026),",
                              "loi n° 65-557 du 10 juillet 1965, art. 14-2-1."]):
        d.text((W / 2, 1560 + i * 34), line, font=MONO(19), fill=A(DIM, a), anchor="mm")

SCENES = [sc1, sc2, sc3, sc4, sc5, sc6, sc7, end_card]
STARTS = [0, 4.15, 7.6, 14.05, 17.8, 21.97, 26.5, AUDIO + 0.05]
if __name__ == "__main__":
    run(SCENES, STARTS, "voix.mp3")
