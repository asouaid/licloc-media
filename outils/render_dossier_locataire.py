"""NOIR format B (François Louis, THEME b) : justificatifs autorisés / interdits dans le dossier du candidat locataire (loi 89-462 art. 22-2, décret 2015-1437)."""
import os
os.environ.setdefault("THEME", "b")
from noirbase import *

OK = [(7.54, "PIÈCE D'IDENTITÉ", "Une seule, en cours de validité"), (9.08, "DOMICILE", "Quittances, attestation d'hébergement…"),
      (11.08, "SITUATION PRO", "Contrat de travail, carte d'étudiant…"), (12.62, "RESSOURCES", "3 derniers bulletins de salaire…")]
NO = [(17.48, "Relevés de compte"), (18.46, "Carte Vitale"), (19.46, "Photo d'identité"),
      (20.66, "Casier judiciaire"), (21.86, "Contrat de mariage"), (23.16, "Chèque de réservation")]

def statement(d, cx, cy, a):
    d.rectangle([cx - 230, cy - 300, cx + 230, cy + 300], fill=A(CHIP, a), outline=A(DIM, a), width=4)
    d.text((cx - 190, cy - 260), "RELEVÉ DE COMPTE", font=MONO(26), fill=A(DIM, a))
    for i in range(9):
        y = cy - 190 + i * 52
        d.line([cx - 190, y, cx + 60 - (i % 3) * 40, y], fill=A(DIM2, a), width=8)
        d.text((cx + 190, y), ("-" if i % 2 else "+") + f"{(i*37+12)%90+10},00", font=MONO(22), fill=A(RED if i % 2 else GREEN, a * .8), anchor="rm")

def sc1(L, d, t):
    a = win(t, 0, 3.8)
    if not a: return
    label(d, "01  ·  DOSSIER DE LOCATION", "CANDIDAT LOCATAIRE, LOGEMENT VIDE OU MEUBLÉ", a)
    d.text((MX, 320), "Ses relevés", font=SERIF(84), fill=A(TXT, a))
    d.text((MX, 425), "bancaires ?", font=SERIF_I(92), fill=A(LIME, a))
    statement(d, W / 2, 930, a)
    if t > 1.6:
        q = back((t - 1.6) / .45)
        d.text((W / 2 + 250, 700), "?", font=COND(int(260 * max(.3, q))), fill=A(GOLD, a), anchor="mm")

def sc2(L, d, t):
    a = win(t, 3.9, 7.35)
    if not a: return
    label(d, "02  ·  LOI DU 6 JUILLET 1989, ART. 22-2", "DÉCRET N° 2015-1437 DU 5 NOVEMBRE 2015", a)
    q = back((t - 3.9) / .4)
    d.text((W / 2, 640), "NON.", font=COND(int(300 * max(.3, q))), fill=A(RED, a), anchor="mm")
    if t > 4.6:
        p = eo((t - 4.6) / .4)
        d.text((W / 2, 930), "La loi fixe", font=SERIF(76), fill=A(TXT, a * p), anchor="mm")
        d.text((W / 2, 1030), "une liste fermée.", font=SERIF_I(84), fill=A(LIME, a * p), anchor="mm")

def sc3(L, d, t):
    a = win(t, 7.45, 15.6)
    if not a: return
    label(d, "03  ·  CE QUE TU PEUX DEMANDER", "4 CATÉGORIES DE JUSTIFICATIFS (+ GARANT ÉVENTUEL)", a)
    d.text((MX, 300), "Autorisé :", font=SERIF(84), fill=A(TXT, a))
    for i, (t0, k, s) in enumerate(OK):
        if t < t0: continue
        p = eo((t - t0) / .35); y = 470 + i * 220
        d.rectangle([MX, y, W - MX, y + 190], fill=A(CHIP, a * p), outline=A(LIME if t < t0 + 1.2 else CHIPB, a * p), width=3)
        kk = back((t - t0) / .35)
        d.line([MX + 40, y + 95, MX + 62, y + 95 + 24 * min(1, kk)], fill=A(LIME, a * p), width=9)
        d.line([MX + 62, y + 119, MX + 62 + 40 * min(1, kk), y + 119 - 60 * min(1, kk)], fill=A(LIME, a * p), width=9)
        d.text((MX + 150, y + 62), k, font=COND(56), fill=A(TXT, a * p), anchor="lm")
        d.text((MX + 150, y + 135), s, font=SERIF(36), fill=A(DIM, a * p), anchor="lm")

def sc4(L, d, t):
    a = win(t, 15.7, 24.2)
    if not a: return
    label(d, "04  ·  TOUT LE RESTE EST INTERDIT", "LISTE NON EXHAUSTIVE (ART. 22-2)", a)
    d.text((MX, 300), "Interdit :", font=SERIF(84), fill=A(TXT, a))
    n = sum(1 for t0, _ in NO if t >= t0)
    for i, (t0, s) in enumerate(NO):
        y = 470 + i * 140; on = t >= t0
        p = eo((t - t0) / .3) if on else 0
        d.rectangle([MX, y, W - MX, y + 115], fill=A(CHIP, a), outline=A(RED if on and t < t0 + 1.0 else CHIPB, a), width=3)
        if on:
            k = min(1, back((t - t0) / .3))
            cx, cy, r = MX + 60, y + 57, 24 * k
            d.line([cx - r, cy - r, cx + r, cy + r], fill=A(RED, a), width=8); d.line([cx - r, cy + r, cx + r, cy - r], fill=A(RED, a), width=8)
        d.text((MX + 130 - (1 - p) * 20, y + 57), s, font=SERIF(48), fill=A(TXT if on else DIM2, a * (0.3 + 0.7 * p)), anchor="lm")
        if on and p > .5:
            d.line([MX + 130, y + 60, MX + 130 + d.textlength(s, font=SERIF(48)) * eo((t - t0 - .2) / .4), y + 60], fill=A(RED, a * .8), width=4)

def sc5(L, d, t):
    a = win(t, 24.3, 28.95)
    if not a: return
    label(d, "05  ·  LA SANCTION", "AMENDE ADMINISTRATIVE PRONONCÉE PAR LE PRÉFET", a)
    d.text((MX, 320), "Une demande", font=SERIF(84), fill=A(TXT, a))
    d.text((MX, 425), "interdite ?", font=SERIF_I(88), fill=A(RED, a))
    for i, (t0, lab, v) in enumerate([(26.42, "PARTICULIER", 3000), (27.84, "SOCIÉTÉ (SCI, AGENCE…)", 15000)]):
        if t < t0: continue
        y = 640 + i * 330; p = eo((t - t0) / .35)
        d.rectangle([MX, y, W - MX, y + 280], fill=A(CHIP, a * p), outline=A(CHIPB, a * p), width=2)
        d.text((MX + 36, y + 40), lab, font=MONO(26), fill=A(DIM, a * p))
        cnt = v * eo((t - t0) / .7)
        d.text((MX + 36, y + 110), "jusqu'à " + eur(cnt), font=COND(110), fill=A(GOLD if i == 0 else RED, a * p))

def sc6(L, d, t):
    a = win(t, 29.0, AUDIO, fout=0.5)
    if not a: return
    label(d, "06  ·  NEWSLETTER GRATUITE", "UN SUJET IMMO PAR SEMAINE", a)
    d.text((MX, 400), "Tu prépares ta", font=SERIF(84), fill=A(TXT, a))
    d.text((MX, 505), "mise en location ?", font=SERIF_I(88), fill=A(LIME, a))
    x0, y0, x1, y1 = MX, 760, W - MX, 890
    d.rectangle([x0, y0, x1, y1], fill=A(CHIP, a), outline=A(CHIPB, a), width=2)
    d.text((x0 + 24, y0 + 16), "COMMENTAIRE", font=MONO(17), fill=A(DIM, a))
    word = "DOSSIER"
    typed = word[:int(cl((t - 31.0) / 0.8) * len(word))]
    cur = "|" if int(t * 2.5) % 2 == 0 else " "
    d.text((x0 + 24, y0 + 46), typed + cur, font=SERIF(58), fill=A(LIME, a))
    d.text((x1 - 24, (y0 + y1) / 2 + 8), "PUBLIER", font=MONO(22), fill=A(TXT if typed == word else DIM, a), anchor="rm")

def end_card(L, d, t):
    if t < AUDIO + 0.05: return
    a = eo((t - AUDIO - 0.05) / 0.5)
    d.text((W / 2, 880), "Commente DOSSIER", font=SERIF_I(80), fill=A(LIME, a), anchor="mm")
    d.text((W / 2, 970), "pour recevoir la newsletter gratuite", font=SERIF(42), fill=A(TXT, a), anchor="mm")
    for i, line in enumerate(["Contenu éducatif, pas un conseil personnalisé.",
                              "Liste des pièces autorisées : décret 2015-1437.",
                              "Sources : loi 89-462 art. 22-2 ; service-public F1169 ;",
                              "CNIL (10/10/2025) ; INC ; PAP."]):
        d.text((W / 2, 1560 + i * 34), line, font=MONO(18), fill=A(DIM2, a), anchor="mm")

SCENES = [sc1, sc2, sc3, sc4, sc5, sc6, end_card]
STARTS = [0, 3.9, 7.45, 15.7, 24.3, 29.0, AUDIO + 0.05]
if __name__ == "__main__":
    run(SCENES, STARTS, "voix.mp3")
