"""NOIR format B (François Louis, THEME b) : les 11 éléments obligatoires d'une location meublée (décret 2015-981) et le risque de requalification en location vide."""
import os, math
os.environ.setdefault("THEME", "b")
from noirbase import *

ITEMS = [(7.36, "Literie + couette"), (8.84, "Occultation des chambres"), (10.78, "Plaques de cuisson"),
         (11.6, "Four ou micro-ondes"), (13.22, "Frigo + freezer"), (14.72, "Vaisselle"),
         (15.5, "Ustensiles de cuisine"), (16.6, "Table et sièges"), (18.06, "Étagères"),
         (19.04, "Luminaires"), (20.12, "Matériel de ménage")]

def sofa(d, cx, cy, a, col=DIM):
    d.rounded_rectangle([cx - 260, cy - 60, cx + 260, cy + 90], 30, outline=A(col, a), width=6)
    d.rounded_rectangle([cx - 200, cy - 170, cx + 200, cy - 50], 26, outline=A(col, a), width=6)
    d.rounded_rectangle([cx - 320, cy - 110, cx - 240, cy + 90], 24, outline=A(col, a), width=6)
    d.rounded_rectangle([cx + 240, cy - 110, cx + 320, cy + 90], 24, outline=A(col, a), width=6)
    d.line([cx - 230, cy + 90, cx - 230, cy + 150], fill=A(col, a), width=8)
    d.line([cx + 230, cy + 90, cx + 230, cy + 150], fill=A(col, a), width=8)

def sc1(L, d, t):
    a = win(t, 0, 3.3)
    if not a: return
    label(d, "01  ·  LOCATION MEUBLÉE", "RÉSIDENCE PRINCIPALE DU LOCATAIRE", a)
    d.text((MX, 320), "Ton appart meublé...", font=SERIF(80), fill=A(TXT, a))
    d.text((MX, 425), "vraiment meublé ?", font=SERIF_I(88), fill=A(LIME, a))
    sofa(d, W / 2, 920, a)
    if t > 1.3:
        q = back((t - 1.3) / .4)
        d.text((W / 2, 860), "?", font=COND(int(220 * max(.3, q))), fill=A(RED, a), anchor="mm")

def sc2(L, d, t):
    a = win(t, 3.4, 7.05)
    if not a: return
    label(d, "02  ·  DÉCRET N° 2015-981 DU 31 JUILLET 2015", "EN VIGUEUR DEPUIS LE 1ER SEPTEMBRE 2015", a)
    d.text((MX, 320), "Depuis 2015, la loi", font=SERIF(84), fill=A(TXT, a))
    d.text((MX, 425), "fixe une liste.", font=SERIF_I(88), fill=A(LIME, a))
    if t > 5.6:
        q = back((t - 5.6) / .5)
        d.text((W / 2, 900), "11", font=COND(int(380 * max(.3, q))), fill=A(GOLD, a), anchor="mm")
        d.text((W / 2, 1160), "ÉLÉMENTS OBLIGATOIRES", font=COND(64), fill=A(TXT, a * eo((t - 6.0) / .3)), anchor="mm")

def sc3(L, d, t):
    a = win(t, 7.15, 21.15)
    if not a: return
    label(d, "03  ·  LA LISTE MINIMALE", "DÉCRET 2015-981, ARTICLE 2", a)
    n = sum(1 for t0, _ in ITEMS if t >= t0)
    d.text((MX, 300), "Le minimum :", font=SERIF(84), fill=A(TXT, a))
    d.text((W - MX, 300), f"{n}/11", font=COND(96), fill=A(GOLD, a), anchor="ra")
    for i, (t0, s) in enumerate(ITEMS):
        y = 470 + i * 84
        on = t >= t0
        p = eo((t - t0) / .3) if on else 0
        d.rectangle([MX, y, W - MX, y + 70], fill=A(CHIP, a), outline=A(LIME if on and t < t0 + 1.0 else CHIPB, a), width=2)
        d.rectangle([MX + 18, y + 15, MX + 58, y + 55], outline=A(LIME if on else DIM2, a), width=3)
        if on:
            k = back((t - t0) / .35)
            d.line([MX + 24, y + 36, MX + 36, y + 48 * min(1, k) + 2], fill=A(LIME, a), width=6)
            d.line([MX + 36, y + 50, MX + 36 + 20 * min(1, k), y + 50 - 34 * min(1, k)], fill=A(LIME, a), width=6)
        d.text((MX + 86 - (1 - p) * 20, y + 35), s, font=SERIF(40), fill=A(TXT if on else DIM2, a * (0.35 + 0.65 * p)), anchor="lm")

def sc4(L, d, t):
    a = win(t, 21.3, 25.95)
    if not a: return
    label(d, "04  ·  S'IL EN MANQUE", "LE LOCATAIRE PEUT AGIR (À L'AMIABLE OU EN JUSTICE)", a)
    d.text((MX, 320), "Un seul élément", font=SERIF(84), fill=A(TXT, a))
    d.text((MX, 425), "qui manque ?", font=SERIF_I(88), fill=A(RED, a))
    # liste raccourcie avec une ligne rouge
    for i, s in enumerate(["Plaques de cuisson", "Frigo + freezer", "Table et sièges"]):
        y = 620 + i * 100; miss = i == 1
        d.rectangle([MX, y, W - MX, y + 80], fill=A(CHIP, a), outline=A(RED if miss else CHIPB, a), width=3 if miss else 2)
        d.text((MX + 40, y + 40), ("X  " if miss else "OK  ") + s, font=SERIF(42), fill=A(RED if miss else DIM, a), anchor="lm")
    if t > 24.0:
        s_ = max(0, back((t - 24.0) / .4)); sz = 1 + 1.0 * (1 - min(1, s_))
        st = Image.new("RGBA", (820, 220), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([5, 5, 815, 215], 18, outline=A(RED, a), width=8)
        sd.text((410, 70), "REQUALIFIÉ EN", font=COND(64), fill=A(RED, a), anchor="mm")
        sd.text((410, 150), "LOCATION VIDE", font=COND(80), fill=A(RED, a), anchor="mm")
        st = st.rotate(6, expand=True, resample=Image.BICUBIC)
        st = st.resize((int(st.width * sz), int(st.height * sz)))
        L.alpha_composite(st, (int(W / 2 - st.width / 2), int(1150 - st.height / 2)))

def sc5(L, d, t):
    a = win(t, 26.0, 31.8)
    if not a: return
    label(d, "05  ·  CE QUI CHANGE POUR LE BAILLEUR", "LOI DU 6 JUILLET 1989 (ART. 10, 15 ET 25-7, 25-8)", a)
    d.text((MX, 320), "Résultat :", font=SERIF(84), fill=A(TXT, a))
    cx1, cx2 = MX + 450, W - MX - 130
    d.text((cx1, 520), "MEUBLÉ", font=COND(46), fill=A(LIME, a), anchor="mm")
    d.text((cx2, 520), "VIDE", font=COND(46), fill=A(RED, a), anchor="mm")
    rows = [(26.86, "Durée du bail", "1 an", "3 ans", 27.36), (29.0, "Ton préavis\npour congé", "3 mois", "6 mois", 29.06)]
    for i, (t0, lab, v1, v2, tv) in enumerate(rows):
        if t < t0: continue
        p = eo((t - t0) / .4); y = 600 + i * 300
        d.rectangle([MX, y, W - MX, y + 250], fill=A(CHIP, a * p), outline=A(CHIPB, a * p), width=2)
        d.multiline_text((MX + 30, y + 125), lab, font=MONO(26), fill=A(DIM, a * p), anchor="lm", spacing=10)
        d.text((cx1, y + 125), v1, font=SERIF(60), fill=A(TXT, a * p), anchor="mm")
        if t > tv:
            q = back((t - tv) / .45)
            d.text((cx2, y + 125), v2, font=SERIF_I(int(70 * max(.3, q))), fill=A(RED, a), anchor="mm")
    if t > 30.0:
        d.text((MX, 1250), "Bail d'habitation, résidence principale du locataire.", font=MONO(21), fill=A(DIM, a * eo((t - 30) / .3)))

def sc6(L, d, t):
    a = win(t, 31.9, AUDIO, fout=0.5)
    if not a: return
    label(d, "06  ·  NEWSLETTER GRATUITE", "UN SUJET IMMO PAR SEMAINE", a)
    d.text((MX, 400), "Tu loues", font=SERIF(84), fill=A(TXT, a))
    d.text((MX, 505), "en meublé ?", font=SERIF_I(88), fill=A(LIME, a))
    x0, y0, x1, y1 = MX, 760, W - MX, 890
    d.rectangle([x0, y0, x1, y1], fill=A(CHIP, a), outline=A(CHIPB, a), width=2)
    d.text((x0 + 24, y0 + 16), "COMMENTAIRE", font=MONO(17), fill=A(DIM, a))
    word = "MOBILIER"
    typed = word[:int(cl((t - 32.9) / 0.8) * len(word))]
    cur = "|" if int(t * 2.5) % 2 == 0 else " "
    d.text((x0 + 24, y0 + 46), typed + cur, font=SERIF(58), fill=A(LIME, a))
    d.text((x1 - 24, (y0 + y1) / 2 + 8), "PUBLIER", font=MONO(22), fill=A(TXT if typed == word else DIM, a), anchor="rm")

def end_card(L, d, t):
    if t < AUDIO + 0.05: return
    a = eo((t - AUDIO - 0.05) / 0.5)
    d.text((W / 2, 880), "Commente MOBILIER", font=SERIF_I(80), fill=A(LIME, a), anchor="mm")
    d.text((W / 2, 970), "pour recevoir la newsletter gratuite", font=SERIF(42), fill=A(TXT, a), anchor="mm")
    for i, line in enumerate(["Contenu éducatif, pas un conseil personnalisé.",
                              "Requalification : à l'amiable ou décidée par le juge.",
                              "Sources : décret 2015-981 du 31/07/2015 ; loi 89-462",
                              "art. 25-4 ; ANIL ; BailFacile."]):
        d.text((W / 2, 1560 + i * 34), line, font=MONO(18), fill=A(DIM2, a), anchor="mm")

SCENES = [sc1, sc2, sc3, sc4, sc5, sc6, end_card]
STARTS = [0, 3.4, 7.15, 21.3, 26.0, 31.9, AUDIO + 0.05]
if __name__ == "__main__":
    run(SCENES, STARTS, "voix.mp3")
