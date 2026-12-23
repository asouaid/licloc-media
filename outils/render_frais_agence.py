"""NOIR format A (Victoria, THEME a) : frais d'agence en location, plafonds 2026 à la charge du locataire, le bailleur paie au moins autant."""
import os, sys, math
os.environ.setdefault("THEME", "a")
from noirbase import *

ZONES = [("TRÈS TENDUE", 12.10), ("TENDUE", 10.09), ("AILLEURS", 8.07)]
EDL, SURF = 3.03, 40
P1, P2 = SURF * 10.09, SURF * EDL
assert round(P1, 2) == 403.60 and round(P2, 2) == 121.20 and round(P1 + P2) == 525

def e2(v): return f"{v:.2f}".replace(".", ",") + " €"

def flat(d, x, y, w, h, a, hot=False):
    d.rectangle([x, y, x + w, y + h], fill=A((24, 23, 22), a), outline=A(GOLD if hot else DIM, a), width=3)
    for r in range(2):
        for c in range(3):
            bx = x + 30 + c * (w - 60) / 3; by = y + 40 + r * (h - 80) / 2
            d.rectangle([bx + 8, by + 8, bx + (w - 60) / 3 - 8, by + (h - 80) / 2 - 18], fill=A(GOLD if hot and (r + c) % 2 == 0 else (40, 38, 35), a))

def person(d, x, y, col, lab, a, s=1.0):
    d.ellipse([x - 46 * s, y - 100 * s, x + 46 * s, y - 8 * s], fill=A(col, a))
    d.rounded_rectangle([x - 70 * s, y + 4 * s, x + 70 * s, y + 180 * s], int(42 * s), fill=A(col, a))
    d.text((x, y + 220 * s), lab, font=MONO(26), fill=A(TXT, a), anchor="mm")

def sc1(L, d, t):
    a = win(t, 0, 3.1)
    if not a: return
    label(d, "01  ·  LOUER PAR UNE AGENCE", "LES HONORAIRES DE LOCATION", a)
    d.text((MX, 320), "Tu passes par une agence…", font=SERIF(80), fill=A(TXT, a))
    d.text((MX, 428), "qui paie les frais ?", font=SERIF_I(96), fill=A(GOLD, a))
    flat(d, 300, 760, 480, 460, a, hot=True)
    d.text((540, 1270), "AGENCE", font=MONO(28), fill=A(GOLD, a), anchor="mm")
    for i in range(5):
        k = (t * .6 + i / 5) % 1
        bill(L, 160 + 760 * k, 700 - math.sin(k * math.pi) * 140, 90, 48, GREEN, a * math.sin(k * math.pi), rot=k * 50 - 25)
    if t > 1.9:
        sz = int(220 * max(.5, back((t - 1.9) / .3)))
        d.text((540, 990), "?", font=SERIF_I(sz), fill=A(LIME, a), anchor="mm")

def sc2(L, d, t):
    a = win(t, 3.18, 12.75)
    if not a: return
    label(d, "02  ·  PART DU LOCATAIRE, PLAFONDS 2026", "VISITE + DOSSIER + RÉDACTION DU BAIL, PAR M²", a)
    items = [("VISITE", 3.2), ("DOSSIER", 3.9), ("BAIL", 4.55)]
    for i, (lab, t0) in enumerate(items):
        q = eo((t - t0) / .35)
        if q > 0:
            x = MX + i * 300
            d.rectangle([x, 310, x + 270, 400], fill=A(CHIP, a * q), outline=A(GOLD, a * q), width=3)
            d.text((x + 135, 355), lab, font=COND(46), fill=A(GOLD, a * q), anchor="mm")
    if t > 5.7:
        d.text((MX, 450), "Ton locataire paie au maximum :", font=SERIF(56), fill=A(TXT, a * eo((t - 5.7) / .3)))
    yb, bw = 1290, 220
    d.line([MX, yb, W - MX, yb], fill=A(DIM, a), width=3)
    starts = [6.8, 9.8, 11.55]
    for i, ((lab, v), t0) in enumerate(zip(ZONES, starts)):
        p = eo((t - t0) / .5)
        x = MX + 40 + i * 300; h = 560 * v / 12.10 * p
        if p > 0:
            col = GOLD if i == 0 else (tuple(int(c * .7) for c in GOLD) if i == 1 else tuple(int(c * .5) for c in GOLD))
            d.rectangle([x, yb - h, x + bw, yb], fill=A(col, a), outline=A(GOLD, a), width=2)
            d.text((x + bw / 2, yb - h - 50), e2(v * min(1, p * 1.05)), font=SERIF_I(58), fill=A(TXT, a), anchor="mm")
        d.text((x + bw / 2, yb + 36), lab, font=MONO(24), fill=A(DIM if p <= 0 else TXT, a), anchor="mm")
    d.text((W / 2, yb + 84), "PAR M² HABITABLE", font=MONO(22), fill=A(DIM, a), anchor="mm")

def sc3(L, d, t):
    a = win(t, 12.96, 14.75)
    if not a: return
    label(d, "03  ·  EN PLUS", "ÉTAT DES LIEUX D'ENTRÉE", a)
    d.text((MX, 320), "État des lieux :", font=SERIF(92), fill=A(TXT, a))
    sz = int(230 * max(.6, back((t - 13.1) / .35)))
    d.text((W / 2, 900), "+ " + e2(EDL), font=SERIF_I(sz), fill=A(LIME, a), anchor="mm")
    d.text((W / 2, 1080), "PAR M², MAXIMUM", font=MONO(28), fill=A(DIM, a), anchor="mm")

def sc4(L, d, t):
    a = win(t, 14.86, 20.2)
    if not a: return
    label(d, "04  ·  EXEMPLE ILLUSTRATIF", "40 M² EN ZONE TENDUE, PLAFONDS 2026", a)
    d.text((MX, 320), "40 m², zone tendue", font=SERIF(88), fill=A(TXT, a))
    rows = [(16.3, "40 m² × 10,09 €", e2(P1)), (17.2, "40 m² × 3,03 €", e2(P2))]
    for i, (t0, l, v) in enumerate(rows):
        q = eo((t - t0) / .4)
        if q > 0:
            y = 560 + i * 150
            d.rectangle([MX, y, W - MX, y + 120], fill=A(CHIP, a * q), outline=A(CHIPB, a * q), width=2)
            d.text((MX + 30, y + 60), l, font=MONO(34), fill=A(DIM, a * q), anchor="lm")
            d.text((W - MX - 30, y + 60), v, font=SERIF(56), fill=A(GOLD, a * q), anchor="rm")
    if t > 18.2:
        v = (P1 + P2) * eo((t - 18.2) / .6)
        d.text((W / 2, 1100), "environ " + eur(v), font=SERIF_I(int(120 * max(.7, back((t - 18.2) / .4)))), fill=A(LIME, a), anchor="mm")
        d.text((W / 2, 1220), "POUR LE LOCATAIRE, AU MAXIMUM", font=MONO(26), fill=A(DIM, a), anchor="mm")

def sc5(L, d, t):
    a = win(t, 20.34, 22.15)
    if not a: return
    label(d, "05  ·  ET LE PROPRIÉTAIRE ?", "LOI DU 6 JUILLET 1989, ART. 5", a)
    d.text((MX, 320), "Et toi ?", font=SERIF(96), fill=A(TXT, a))
    d.text((MX, 430), "Au moins autant.", font=SERIF_I(96), fill=A(GOLD, a))
    cx, cy = W / 2, 960
    tilt = 0.0
    d.polygon([(cx - 40, cy + 300), (cx + 40, cy + 300), (cx, cy + 40)], fill=A(DIM, a))
    d.line([cx - 330, cy + 40 + tilt, cx + 330, cy + 40 - tilt], fill=A(TXT, a), width=6)
    for sx, lab, col in [(-1, "LOCATAIRE", BLUE), (1, "TOI", GOLD)]:
        x = cx + sx * 300; y = cy + 40 - sx * tilt
        d.line([x, y, x, y + 120], fill=A(DIM, a), width=3)
        d.arc([x - 110, y + 60, x + 110, y + 180], 0, 180, fill=A(col, a), width=6)
        n = 3 if sx < 0 else (3 if t < 21.2 else 4)
        for j in range(n):
            bill(L, x - 60, y + 70 - j * 26, 120, 40, GREEN, a)
        d.text((x, y + 240), lab, font=MONO(26), fill=A(col, a), anchor="mm")

def sc6(L, d, t):
    a = win(t, 22.32, 25.6)
    if not a: return
    label(d, "06  ·  À TA CHARGE SEULEMENT", "TARIFS LIBRES DE L'AGENCE", a)
    d.text((MX, 320), "Le reste :", font=SERIF(96), fill=A(TXT, a))
    d.text((MX, 430), "100 % pour toi.", font=SERIF_I(96), fill=A(LIME, a))
    rows = [(22.4, "GESTION LOCATIVE"), (23.1, "ASSURANCE LOYERS IMPAYÉS")]
    for i, (t0, l) in enumerate(rows):
        q = eo((t - t0) / .4)
        if q > 0:
            y = 700 + i * 200
            d.rectangle([MX, y, W - MX, y + 150], fill=A(CHIP, a * q), outline=A(GOLD, a * q), width=3)
            d.text((MX + 34, y + 75), l, font=COND(52), fill=A(TXT, a * q), anchor="lm")
            if t > 24.4:
                d.text((W - MX - 34, y + 75), "100 %", font=SERIF_I(64), fill=A(GOLD, a), anchor="rm")
    if t > 24.6:
        person(d, W / 2, 1200, GOLD, "TOI", a * eo((t - 24.6) / .3), s=.7)

def sc7(L, d, t):
    a = win(t, 25.74, AUDIO, fout=0.5)
    if not a: return
    label(d, "07  ·  NEWSLETTER GRATUITE", "UN SUJET IMMO PAR SEMAINE", a)
    d.text((MX, 400), "Tu loues", font=SERIF(92), fill=A(TXT, a))
    d.text((MX, 510), "par une agence ?", font=SERIF_I(96), fill=A(GOLD, a))
    x0, y0, x1, y1 = MX, 760, W - MX, 890
    d.rectangle([x0, y0, x1, y1], fill=A(CHIP, a), outline=A(CHIPB, a), width=2)
    d.text((x0 + 24, y0 + 16), "COMMENTAIRE", font=MONO(17), fill=A(DIM, a))
    word = "AGENCE"; typed = word[:int(cl((t - 26.0) / 0.6) * len(word))]
    cur = "|" if int(t * 2.5) % 2 == 0 else " "
    d.text((x0 + 24, y0 + 46), typed + cur, font=SERIF(58), fill=A(GOLD, a))
    d.text((x1 - 24, (y0 + y1) / 2 + 8), "PUBLIER", font=MONO(22), fill=A(TXT if typed == word else DIM, a), anchor="rm")

def end_card(L, d, t):
    if t < AUDIO + 0.05: return
    a = eo((t - AUDIO - 0.05) / 0.5)
    d.text((W / 2, 880), "Commente AGENCE", font=SERIF_I(96), fill=A(GOLD, a), anchor="mm")
    d.text((W / 2, 980), "pour recevoir la newsletter gratuite", font=SERIF(42), fill=A(TXT, a), anchor="mm")
    for i, line in enumerate(["Contenu éducatif, pas un conseil personnalisé.",
                              "Plafonds TTC au 1er janvier 2026 (arrêté du 17/07/2025).",
                              "Exemple illustratif : 40 m² en zone tendue.",
                              "Sources : loi n° 89-462, art. 5 ; décret 2014-890 ;",
                              "ANIL / ADIL 44 (27/02/2026) ; INC (12/02/2026)."]):
        d.text((W / 2, 1540 + i * 34), line, font=MONO(19), fill=A(DIM, a), anchor="mm")

SCENES = [sc1, sc2, sc3, sc4, sc5, sc6, sc7, end_card]
STARTS = [0, 3.18, 12.96, 14.86, 20.34, 22.32, 25.74, AUDIO + 0.05]
if __name__ == "__main__":
    run(SCENES, STARTS, "voix.mp3")
