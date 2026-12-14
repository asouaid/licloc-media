"""NOIR format B (François Louis, THEME b) : diagnostics obligatoires en location, durées de validité, piège de l'état des risques (6 mois)."""
import os, sys, math
os.environ.setdefault("THEME", "b")
from noirbase import *

DOCS = [("DPE", "énergie", GOLD), ("PLOMB", "avant 1949", RED), ("ÉLECTRICITÉ", "+ de 15 ans", BLUE),
        ("GAZ", "+ de 15 ans", BLUE), ("RISQUES", "zones à risques", LIME), ("BRUIT", "près des aéroports", DIM)]

def sc1(L, d, t):
    a = win(t, 0, 3.1)
    if not a: return
    label(d, "01  ·  BAILLEUR", "AVANT DE SIGNER LE BAIL", a)
    d.text((MX, 320), "Tu loues ton appart ?", font=SERIF(84), fill=A(TXT, a))
    d.text((MX, 425), "Tous les diagnostics ?", font=SERIF_I(84), fill=A(LIME, a))
    cx, cy = W / 2, 900
    d.rectangle([cx - 270, cy - 330, cx + 270, cy + 330], fill=A((22, 22, 24), a), outline=A(DIM, a), width=3)
    d.text((cx, cy - 280), "BAIL D'HABITATION", font=MONO(26), fill=A(DIM, a), anchor="mm")
    for j in range(6):
        y = cy - 200 + j * 85
        d.rectangle([cx - 210, y, cx - 170, y + 40], outline=A(DIM, a), width=3)
        d.line([cx - 140, y + 20, cx + 200 - (j % 3) * 60, y + 20], fill=A(DIM2, a), width=8)
        if t > 0.8 + j * 0.25:
            q = back((t - 0.8 - j * 0.25) / .35)
            d.text((cx - 190, y + 20), "?", font=COND(int(44 * max(.3, q))), fill=A(RED, a), anchor="mm")

def sc2(L, d, t):
    a = win(t, 3.2, 5.5)
    if not a: return
    label(d, "02  ·  DOSSIER DE DIAGNOSTIC TECHNIQUE", "ANNEXÉ AU BAIL (LOI DU 6 JUILLET 1989, ART. 3-3)", a)
    d.text((MX, 320), "Jusqu'à", font=SERIF(90), fill=A(TXT, a))
    q = back((t - 3.5) / .5)
    d.text((MX + 380, 285), "6", font=COND(int(150 * max(.3, q))), fill=A(LIME, a))
    d.text((MX, 440), "documents.", font=SERIF_I(90), fill=A(LIME, a))
    for i, (n, s, c) in enumerate(DOCS):
        if t < 3.6 + i * 0.22: continue
        p = eo((t - 3.6 - i * 0.22) / .35)
        x = MX + (i % 2) * 450; y = 640 + (i // 2) * 210 + (1 - p) * 40
        d.rectangle([x, y, x + 420, y + 170], fill=A(CHIP, a * p), outline=A(c, a * p), width=3)
        d.text((x + 24, y + 30), n, font=COND(52), fill=A(c, a * p))
        d.text((x + 24, y + 110), s, font=MONO(22), fill=A(DIM, a * p))
    if t > 4.9:
        d.text((MX, 1300), "+ amiante : à tenir à disposition (immeubles collectifs)", font=MONO(21), fill=A(DIM, a * eo((t - 4.9) / .3)))

def sc3(L, d, t):
    a = win(t, 5.68, 11.4)
    if not a: return
    label(d, "03  ·  DIAGNOSTIC DE PERFORMANCE ÉNERGÉTIQUE", "DURÉE DE VALIDITÉ", a)
    d.text((MX, 320), "Le DPE :", font=SERIF(92), fill=A(TXT, a))
    q = back((t - 6.6) / .5) if t > 6.6 else 0
    if q: d.text((MX, 430), "10 ans.", font=SERIF_I(int(100 * max(.3, q))), fill=A(GOLD, a))
    # frise 2018 -> 2031
    x0, x1, y = MX + 10, W - MX - 10, 900
    def X(yr): return x0 + (x1 - x0) * (yr - 2018) / 13
    p = eo((t - 6.0) / .7)
    d.line([x0, y, x0 + (x1 - x0) * p, y], fill=A(DIM, a), width=3)
    for yr in range(2018, 2032):
        if X(yr) > x0 + (x1 - x0) * p + 1: break
        d.line([X(yr), y - 10, X(yr), y + 10], fill=A(DIM, a), width=2)
        if yr in (2018, 2021, 2026, 2031): d.text((X(yr), y + 40), str(yr), font=MONO(22), fill=A(DIM, a), anchor="mm")
    # DPE fait en 2022 -> valable jusqu'en 2032 (barre)
    if t > 6.9:
        r = eo((t - 6.9) / .8)
        xs = X(2021.5); xe = xs + (x1 - xs) * r
        d.rectangle([xs, y - 120, xe, y - 60], fill=A((60, 70, 30), a), outline=A(LIME, a), width=3)
        d.text((xs + 16, y - 90), "DPE RÉCENT : 10 ANS", font=MONO(20), fill=A(LIME, a), anchor="lm")
    if t > 7.7:
        r = eo((t - 7.7) / .6)
        xs = X(2018.2); xe = X(2021.45)
        d.rectangle([xs, y + 90, xs + (xe - xs) * r, y + 150], fill=A((70, 30, 24), a), outline=A(RED, a), width=3)
        d.text((xs + 14, y + 120), "AVANT 07/2021", font=MONO(19), fill=A(RED, a), anchor="lm")
    if t > 9.4:
        s = max(0, back((t - 9.4) / .4)); sz = 1 + 1.0 * (1 - min(1, s))
        st = Image.new("RGBA", (560, 150), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([5, 5, 555, 145], 18, outline=A(RED, a), width=8)
        sd.text((280, 77), "PLUS VALABLE", font=COND(80), fill=A(RED, a), anchor="mm")
        st = st.rotate(8, expand=True, resample=Image.BICUBIC)
        st = st.resize((int(st.width * sz), int(st.height * sz)))
        L.alpha_composite(st, (int(W / 2 - st.width / 2), int(1180 - st.height / 2)))

def sc4(L, d, t):
    a = win(t, 11.54, 19.3)
    if not a: return
    label(d, "04  ·  SELON L'ÂGE DU LOGEMENT", "INSTALLATIONS ET CONSTRUCTION", a)
    rows = [(11.6, "ÉLECTRICITÉ", "installation de + de 15 ans", "6 ans", BLUE),
            (12.4, "GAZ", "installation de + de 15 ans", "6 ans", BLUE),
            (16.3, "PLOMB (CREP)", "permis avant 1949", "6 ans*", RED)]
    d.text((MX, 320), "Électricité, gaz,", font=SERIF(84), fill=A(TXT, a))
    if t > 16.3: d.text((MX, 425), "et plomb.", font=SERIF_I(84), fill=A(RED, a * eo((t - 16.3) / .4)))
    for i, (t0, n, s, v, c) in enumerate(rows):
        if t < t0: continue
        p = eo((t - t0) / .4)
        y = 600 + i * 230; x = MX - (1 - p) * 60
        d.rectangle([x, y, W - MX, y + 190], fill=A(CHIP, a * p), outline=A(CHIPB, a * p), width=2)
        d.rectangle([x, y, x + 10, y + 190], fill=A(c, a * p))
        d.text((x + 40, y + 30), n, font=COND(54), fill=A(c, a * p))
        d.text((x + 40, y + 120), s, font=MONO(22), fill=A(DIM, a * p))
        tv = 15.1 if i < 2 else 17.0
        if t > tv:
            q = back((t - tv) / .45)
            d.text((W - MX - 40, y + 95), v, font=SERIF_I(int(78 * max(.3, q))), fill=A(TXT, a), anchor="rm")
            d.text((W - MX - 40, y + 30), "VALABLE", font=MONO(18), fill=A(DIM, a), anchor="rm")
    if t > 17.2:
        d.text((MX, 1310), "* illimité si absence de plomb", font=MONO(21), fill=A(DIM, a * eo((t - 17.2) / .3)))

def sc5(L, d, t):
    a = win(t, 19.48, 24.8)
    if not a: return
    label(d, "05  ·  LE PIÈGE", "ÉTAT DES RISQUES ET POLLUTIONS (ERP)", a)
    d.text((MX, 320), "L'état des risques :", font=SERIF(84), fill=A(TXT, a))
    if t > 21.5:
        q = back((t - 21.5) / .5)
        d.text((MX, 425), "6 mois seulement.", font=SERIF_I(int(88 * max(.4, q))), fill=A(LIME, a))
    # 6 cases-mois qui se vident
    for i in range(6):
        x = MX + 20 + i * 145; y = 700
        on = t < 22.3 + i * 0.25
        col = LIME if on else RED
        d.rectangle([x, y, x + 120, y + 150], fill=A((40, 52, 22) if on else (50, 22, 20), a), outline=A(col, a), width=3)
        d.text((x + 60, y + 75), f"M{i + 1}", font=COND(46), fill=A(col, a), anchor="mm")
    if t > 23.1:
        p = eo((t - 23.1) / .5)
        d.text((W / 2, 1010), "NOUVEAU LOCATAIRE", font=COND(64), fill=A(TXT, a * p), anchor="mm")
        d.text((W / 2, 1100), "= nouvel état des risques", font=SERIF_I(58), fill=A(GOLD, a * p), anchor="mm")
        ang = (t - 23.1) * 4
        cx, cy, r = W / 2, 1250, 50
        d.arc([cx - r, cy - r, cx + r, cy + r], math.degrees(ang), math.degrees(ang) + 280, fill=A(LIME, a * p), width=8)

def sc6(L, d, t):
    a = win(t, 24.98, AUDIO, fout=0.5)
    if not a: return
    label(d, "06  ·  NEWSLETTER GRATUITE", "UN SUJET IMMO PAR SEMAINE", a)
    d.text((MX, 400), "Tu mets en", font=SERIF(84), fill=A(TXT, a))
    d.text((MX, 505), "location bientôt ?", font=SERIF_I(88), fill=A(LIME, a))
    x0, y0, x1, y1 = MX, 760, W - MX, 890
    d.rectangle([x0, y0, x1, y1], fill=A(CHIP, a), outline=A(CHIPB, a), width=2)
    d.text((x0 + 24, y0 + 16), "COMMENTAIRE", font=MONO(17), fill=A(DIM, a))
    word = "DIAGNOSTIC"
    typed = word[:int(cl((t - 25.2) / 0.8) * len(word))]
    cur = "|" if int(t * 2.5) % 2 == 0 else " "
    d.text((x0 + 24, y0 + 46), typed + cur, font=SERIF(58), fill=A(LIME, a))
    d.text((x1 - 24, (y0 + y1) / 2 + 8), "PUBLIER", font=MONO(22), fill=A(TXT if typed == word else DIM, a), anchor="rm")

def end_card(L, d, t):
    if t < AUDIO + 0.05: return
    a = eo((t - AUDIO - 0.05) / 0.5)
    d.text((W / 2, 880), "Commente DIAGNOSTIC", font=SERIF_I(80), fill=A(LIME, a), anchor="mm")
    d.text((W / 2, 970), "pour recevoir la newsletter gratuite", font=SERIF(42), fill=A(TXT, a), anchor="mm")
    for i, line in enumerate(["Contenu éducatif, pas un conseil personnalisé.",
                              "Durées à la date de signature du bail.",
                              "Sources : loi 89-462 art. 3-3 ; service-public.gouv.fr",
                              "(F33463, vérifiée le 20/02/2026) ; ANIL ; PAP."]):
        d.text((W / 2, 1560 + i * 34), line, font=MONO(18), fill=A(DIM2, a), anchor="mm")

SCENES = [sc1, sc2, sc3, sc4, sc5, sc6, end_card]
STARTS = [0, 3.2, 5.68, 11.54, 19.48, 24.98, AUDIO + 0.05]
if __name__ == "__main__":
    run(SCENES, STARTS, "voix.mp3")
