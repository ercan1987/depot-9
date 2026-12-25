"""Die Textur der Figur, direkt auf dem Modell gemalt (Spruehdosen-Look).

Nichts wird aus mehreren Zeichnungen zusammengesetzt. Jede Farbe, jeder Schatten und jede Linie haengt nur vom Ort auf
der Figur ab und sieht deshalb aus jeder Richtung gleich aus und laeuft ueber die Naehte der Abwicklung hinweg:

- Grundfarben je Teil in vier Stufen (tief, Schatten, Grund, Licht), aus den Zeichnungen gemessen.
- Helligkeit aus der Form: Verdeckung (wie viel Himmel eine Stelle sieht), Neigung nach oben, Woelbung, dazu weiche Flecken.
  Die Stufen gehen gekoernt ineinander ueber, wie gesprueht.
- Linien aus Massen der Form: Faltenknicke der Hose, Naehte, Taschen, Saeume, Rippen der Muetze, Sohle, Kappe, Schnuersenkel.
- Das Gesicht (Augen, Brauen, Nase, Mund) ist das einzige Stueck aus einer Zeichnung: die von vorne, als Abziehbild,
  das weich in die gemalte Haut uebergeht. Bart und Stoppeln sind gemalt.
"""
import os

import cv2
import numpy as np

import form
from lesen import lese
from raster import zeichne
from zeichnung import log

F = np.float32
#            tief            Schatten        Grund           Licht
FARBEN = {
    "haut":   [(112, 50, 12), (176, 94, 28), (232, 147, 54), (247, 188, 118)],
    "muetze": [(92, 28, 4), (186, 64, 8), (238, 95, 12), (251, 146, 66)],
    "jeans":  [(2, 30, 70), (4, 66, 122), (8, 106, 182), (64, 154, 226)],
    "shirt":  [(5, 5, 6), (13, 13, 14), (25, 25, 27), (74, 76, 82)],
    "haar":   [(4, 4, 5), (9, 9, 11), (19, 18, 21), (70, 76, 100)],
    "schuh":  [(5, 5, 5), (12, 12, 13), (25, 24, 24), (86, 86, 90)],
    "creme":  [(126, 110, 82), (198, 182, 150), (238, 218, 182), (250, 244, 228)],
}
TINTE = np.array((10, 9, 9), F)
WEISS = np.array((252, 250, 244), F)


def stufe(x, kante, breite):
    t = np.clip((x - (kante - breite)) / (2 * breite), 0, 1)
    return t * t * (3 - 2 * t)


def rauschen(P, zelle, saat):
    """Weiches Rauschen 0..1 im Raum der Figur (Wertrauschen auf einem Gitter). zelle: Zahl oder (x, y, z) in Metern."""
    q = P.astype(np.float64) / np.asarray(zelle, np.float64) + 1000.0
    i = np.floor(q).astype(np.int64)
    f = (q - i).astype(F)
    f = f * f * (3 - 2 * f)

    def h(dx, dy, dz):
        n = (i[:, 0] + dx) * 73856093 ^ (i[:, 1] + dy) * 19349663 ^ (i[:, 2] + dz) * 83492791 ^ (saat * 2654435761)
        n = (n ^ (n >> 13)) * 1274126177 & 0xFFFFFFFF
        return ((n ^ (n >> 16)) & 0xFFFF).astype(F) / 65535.0

    x0 = h(0, 0, 0) + (h(1, 0, 0) - h(0, 0, 0)) * f[:, 0]
    x1 = h(0, 1, 0) + (h(1, 1, 0) - h(0, 1, 0)) * f[:, 0]
    x2 = h(0, 0, 1) + (h(1, 0, 1) - h(0, 0, 1)) * f[:, 0]
    x3 = h(0, 1, 1) + (h(1, 1, 1) - h(0, 1, 1)) * f[:, 0]
    y0, y1 = x0 + (x1 - x0) * f[:, 1], x2 + (x3 - x2) * f[:, 1]
    return y0 + (y1 - y0) * f[:, 2]


def ton(name, hell, zufall, koernung=0.10, breite=0.045):
    """Vier Farbstufen; die Uebergaenge sind gekoernt (zufall verschiebt die Kante je Bildpunkt)."""
    c = np.array(FARBEN[name], F)
    x = hell + (zufall - 0.5) * koernung
    aus = c[0] + (c[1] - c[0]) * stufe(x, 0.13, breite)[:, None]
    aus += (c[2] - c[1]) * stufe(x, 0.36, breite)[:, None]
    aus += (c[3] - c[2]) * stufe(x, 0.72, breite)[:, None]
    return aus


def mische(farbe, ziel, anteil):
    return farbe + (np.asarray(ziel, F) - farbe) * np.clip(anteil, 0, 1)[:, None]


def verdeckung(T, richtungen=96, pixel_je_m=380):
    """Anteil des Himmels, den jede Stelle sieht (0 = ganz verdeckt, 1 = frei). Aus vielen Richtungen mit Tiefenbild geprueft."""
    import hashlib
    pfad = f"/tmp/figur_verdeckung_{hashlib.md5(T['P'].tobytes()).hexdigest()[:12]}_{richtungen}.npy"   # Zwischenspeicher je Netz
    if os.path.exists(pfad):
        return np.load(pfad)
    V, Fl, P, N = T["alle_v"], T["alle_f"], T["P"].astype(np.float64), T["N"].astype(np.float64)
    mitte = np.array([0, 0.9, 0.0])
    G = int(2.3 * pixel_je_m)
    summe, gewicht = np.zeros(len(P), F), np.zeros(len(P), F)
    for k in range(richtungen):
        z = 1 - 2 * (k + 0.5) / richtungen                         # gleichmaessig ueber die Kugel
        w = k * np.pi * (3 - np.sqrt(5))
        d = np.array([np.sqrt(1 - z * z) * np.cos(w), z, np.sqrt(1 - z * z) * np.sin(w)])
        r = np.cross(d, [0, 1, 0] if abs(d[1]) < 0.9 else [1, 0, 0])
        r /= np.linalg.norm(r)
        u = np.cross(d, r)
        lage = lambda X: np.stack([G / 2 + ((X - mitte) @ r) * pixel_je_m, G / 2 + ((X - mitte) @ u) * pixel_je_m, (X @ d) * pixel_je_m], 1)
        zb, _ = zeichne(lage(V), Fl, G, G)
        L = lage(P)
        c = np.clip(N @ d, 0, 1).astype(F)
        ci, ri = np.clip(L[:, 0].astype(int), 0, G - 1), np.clip(L[:, 1].astype(int), 0, G - 1)
        schraeg = np.sqrt(1 - c * c) / np.maximum(c, 0.1)
        frei = L[:, 2] >= zb[ri, ci] - (0.005 * pixel_je_m + 1.5 * schraeg)
        summe += c * frei
        gewicht += c
    ao = summe / np.maximum(gewicht, 1e-6)
    # leicht glaetten (im Bild der Abwicklung, nur ueber belegte Punkte)
    bild, belegt = np.zeros((T["gross"], T["gross"]), F), np.zeros((T["gross"], T["gross"]), F)
    bild[T["ys"], T["xs"]], belegt[T["ys"], T["xs"]] = ao, 1
    ao = (cv2.GaussianBlur(bild, (0, 0), 2.5) / np.maximum(cv2.GaussianBlur(belegt, (0, 0), 2.5), 1e-6))[T["ys"], T["xs"]]
    np.save(pfad, ao.astype(F))
    return ao.astype(F)


def sicht_von_vorn(T, pixel_je_m=900, rand=8):
    """True, wo eine Stelle von vorne zu sehen ist (mit Sicherheitsrand an Kanten davor liegender Teile)."""
    V, Fl, P, N = T["alle_v"], T["alle_f"], T["P"], T["N"]
    lage = lambda X: np.stack([600 + X[:, 0] * pixel_je_m, 1750 - X[:, 1] * pixel_je_m, X[:, 2] * pixel_je_m], 1)
    zb, _ = zeichne(lage(V), Fl, 1200, 1800)
    weit = cv2.dilate(zb, np.ones((2 * rand + 1, 2 * rand + 1), np.uint8))
    L = lage(P.astype(np.float64))
    ci, ri = np.clip(L[:, 0].astype(int), 0, 1199), np.clip(L[:, 1].astype(int), 0, 1799)
    c = np.clip(N[:, 2], 0.08, 1)
    return L[:, 2] >= weit[ri, ci] - (0.006 * pixel_je_m + rand * np.sqrt(1 - c * c) / c * 1.3)


# ---------------------------------------------------------------------------------------------- einzelne Teile
BEIN = form.profil(form.BEIN_P, 0.02, p=2.15)


def hosenknicke(P):
    """Dieselben Falten wie in form.baue_hose: Winkel ums Bein, Tiefe und Lage im Faltenstapel und in der Kniefalte."""
    X, Y, Z = P[:, 0].astype(np.float64), P[:, 1].astype(np.float64), P[:, 2].astype(np.float64)
    sx = np.where(X >= 0, 1.0, -1.0)
    cx, cz = BEIN.mitte(np.clip(Y, 0.02, 0.78))
    th = np.arctan2(Z - cz, np.abs(X) - cx)
    stapel = np.clip((0.50 - Y) / 0.34, 0, 1) ** 1.2
    ph1 = 2 * np.pi * Y / 0.095 + 1.2 * np.sin(th + 0.6 + 1.3 * sx) + 0.7 * np.sin(2 * th + 1.0 - 0.8 * sx)
    knie = np.exp(-((Y - 0.56) / 0.15) ** 2)
    ph2 = 2 * np.pi * Y / 0.20 + 2.0 * th + 0.8 + 2.1 * sx
    return th.astype(F), stapel.astype(F), np.abs(np.sin(ph1 / 2)).astype(F), knie.astype(F), np.abs(np.sin(ph2 / 2)).astype(F)


def strecke(px, py, a, b):
    """Abstand der Punkte (px, py) zur Strecke a-b in der Ebene."""
    ax, ay, bx, by = a[0], a[1], b[0], b[1]
    t = np.clip(((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1)
    return np.hypot(px - ax - t * (bx - ax), py - ay - t * (by - ay))


def male_hose(P, N, hell, z, fein, mittel):
    X, Y, Z = P.T
    th, st, a1, kn, a2 = hosenknicke(P)
    lauf = rauschen(np.column_stack([th * 0.125, Y, X * 0 + np.sign(X)]).astype(F), (0.075, 0.05, 0.5), 23)     # wechselt ums Bein herum
    h = hell + 0.15 * st * (a1 - 0.55) * (0.4 + 1.2 * lauf) + 0.10 * kn * (a2 - 0.5)
    c = ton("jeans", h, z)
    # helle Kratzer in Laengsrichtung, wie mit weisser Dose nachgezogen
    kratzer = rauschen(P, (0.006, 0.11, 0.006), 21)
    c = mische(c, (150, 204, 244), 0.7 * stufe(kratzer, 0.86, 0.035) * stufe(h, 0.50, 0.12))
    c = mische(c, (110, 182, 236), 0.30 * st * stufe(a1, 0.93, 0.05) * stufe(lauf, 0.55, 0.15))   # Glanz auf einzelnen Faltenruecken
    # Tinte: Knicke im Faltenstapel und die Kniefalte, Strich wird zum Ende hin duenner
    breit = 0.045 + 0.075 * mittel
    strich = stufe(lauf, 0.42, 0.10)                                                          # jeder Knick ist nur stueckweise gezogen
    linie = stufe(st, 0.28, 0.14) * (1 - stufe(a1, breit * (0.35 + 0.65 * strich), 0.022)) * (0.25 + 0.75 * strich)
    knie_strich = stufe(rauschen(np.column_stack([th * 0.125, Y, np.sign(X)]).astype(F), (0.11, 0.30, 0.5), 27), 0.50, 0.08)
    linie = np.maximum(linie, 0.85 * stufe(kn, 0.62, 0.18) * (1 - stufe(a2, (0.03 + 0.04 * mittel) * knie_strich, 0.02)) * knie_strich * stufe(Y, 0.45, 0.03))
    # Naehte: aussen und innen am Bein, Mitte vorn und hinten
    radius = 0.125
    naht = np.zeros(len(Y), F)
    unter_schritt = 1 - stufe(Y, 0.70, 0.015)
    naht = np.maximum(naht, (1 - stufe(np.abs(th) * radius, 0.0022, 0.0010)) * (1 - stufe(Y, 0.93, 0.01)))                 # Aussennaht
    naht = np.maximum(naht, (1 - stufe((np.pi - np.abs(th)) * radius, 0.0022, 0.0010)) * unter_schritt)                  # Innennaht
    naht = np.maximum(naht, (1 - stufe(np.abs(X), 0.0022, 0.0010)) * stufe(Y, 0.70, 0.015))                               # Mittelnaht
    steppe = (1 - stufe(np.abs(np.abs(th) * radius - 0.009), 0.0012, 0.0008)) * (1 - stufe(Y, 0.93, 0.01))               # Steppnaht daneben
    # Saum unten: Steppnaht zwei Zentimeter ueber der Kante
    t = np.clip((Z + 0.10) / 0.23, 0, 1)
    saum = 0.035 + 0.165 * t * t * (3 - 2 * t)
    naht = np.maximum(naht, 1 - stufe(np.abs(Y - saum - 0.024), 0.0020, 0.0010))
    vorn, hinten = stufe(N[:, 2], 0.15, 0.1), stufe(-N[:, 2], 0.15, 0.1)
    # Hosenschlitz (J-Naht) und Eingrifftaschen vorn
    schlitz = np.where(Y > 0.80, np.abs(X - 0.034), np.abs(np.hypot((X - 0.0) / 0.034, (Y - 0.80) / 0.055) - 1) * 0.034)
    schlitz = (1 - stufe(schlitz, 0.0020, 0.0010)) * (X > -0.002) * stufe(Y, 0.745, 0.004) * vorn
    tasche = (1 - stufe(np.abs(np.hypot(np.abs(X) - 0.205, Y - 0.912) - 0.125), 0.0020, 0.0010)) * (np.abs(X) < 0.205) * (Y < 0.912) * vorn
    # Gesaesstaschen hinten: Fuenfeck mit Steppnaht
    ecken = [(-0.062, 0.862), (0.062, 0.862), (0.066, 0.752), (0.0, 0.712), (-0.066, 0.752)]
    xt = np.abs(X) - 0.106
    d = np.min([strecke(xt, Y, ecken[i], ecken[(i + 1) % 5]) for i in range(5)], 0)
    innen = (np.abs(xt) < 0.066) & (Y < 0.862) & (Y > 0.712)
    gesaess = np.maximum(1 - stufe(d, 0.0024, 0.0010), 0.6 * (1 - stufe(np.abs(d - 0.008), 0.0012, 0.0008)) * innen) * hinten
    linie = np.maximum.reduce([linie, 0.9 * naht, 0.9 * schlitz, 0.9 * tasche, gesaess])
    c = mische(c, (96, 168, 230), 0.5 * steppe)
    return mische(c, TINTE, linie)


def male_shirt(P, N, hell, z, fein, mittel):
    X, Y, Z = P.T
    c = ton("shirt", hell, z, koernung=0.16)
    glanz = rauschen(P, (0.05, 0.012, 0.05), 31)                                             # liegende Glanzstreifen
    c = mische(c, (120, 122, 130), 0.45 * stufe(glanz, 0.86, 0.05) * stufe(hell, 0.66, 0.10))
    c = mische(c, WEISS, 0.5 * stufe(glanz, 0.93, 0.02) * stufe(hell, 0.78, 0.06))
    # helle Striche auf den Faltenruecken der unteren Haelfte (dieselben Falten wie in form.baue_shirt)
    falte = np.sin(5 * np.arctan2(Z, X) + 6 * Y + 0.6)
    unten = np.clip((1.16 - Y) / 0.26, 0, 1) ** 1.5
    stueck = stufe(rauschen(P, (0.09, 0.05, 0.09), 33), 0.50, 0.10)
    c = mische(c, (112, 114, 124), 0.7 * stufe(falte, 0.88, 0.08) * unten * stueck)
    # Kragenbund: gerippter Ring, darunter eine Naht
    M = form.rx(0.22)
    q = (P - np.array([0, 1.432, -0.010], F)) @ M
    ring = np.hypot(np.hypot(q[:, 0], q[:, 2]) - 0.056, q[:, 1])
    im_bund = 1 - stufe(ring, 0.0125, 0.0015)
    rippen = stufe(np.abs(np.sin(np.arctan2(q[:, 0], q[:, 2]) * 34)), 0.35, 0.2)
    c = mische(c, (52, 53, 58), im_bund * (0.35 + 0.5 * rippen))
    naht = 1 - stufe(np.abs(ring - 0.0155), 0.0016, 0.0008)
    # Saeume: Steppnaht an beiden Aermeln und unten
    S, A = np.asarray(form.SCHULTER, F), np.asarray(form.ARM_R, F)
    laengs = (np.abs(X) - S[0]) * A[0] + (Y - S[1]) * A[1] + (Z - S[2]) * A[2]
    naht = np.maximum(naht, (1 - stufe(np.abs(laengs - 0.158), 0.0018, 0.0008)) * (np.abs(X) > 0.19))
    naht = np.maximum(naht, 1 - stufe(np.abs(Y - 0.930), 0.0018, 0.0008))
    return mische(c, (104, 106, 114), 0.8 * naht)


def male_haut(P, N, hell, z, woelb):
    c = ton("haut", hell, z)
    # Tinte in tiefen Mulden: zwischen den Fingern, am Ohr
    return mische(c, TINTE, 0.8 * stufe(-woelb, 0.55, 0.15))


def male_haare(P, N, hell, z, woelb):
    straehne = rauschen(P, (0.005, 0.045, 0.005), 41)
    h = hell + 0.30 * (straehne - 0.5) + 0.12 * woelb
    c = ton("haar", h, z, koernung=0.14)
    return mische(c, (172, 182, 210), 0.55 * stufe(straehne, 0.86, 0.04) * stufe(hell, 0.60, 0.1))


def male_muetze(P, N, hell, z, mittel):
    u = ((P - form.KOPF_T) / form.KOPF_S) @ form.MUETZE_M                                   # Lage im Rahmen der Muetze
    q = u - np.array([0, 0.045, 0.006], F)
    phi = np.arctan2(q[:, 0], q[:, 2])
    kuppel = np.sqrt((q[:, 0] / 0.103) ** 2 + (q[:, 1] / 0.105) ** 2 + (q[:, 2] / 0.117) ** 2)
    am_rand = (1 - stufe(u[:, 1], 0.056, 0.004)) * stufe(kuppel, 1.03, 0.02)                  # der umgeschlagene Rand
    rippe = np.abs(np.sin(phi * 11 + am_rand * 0.5 * np.pi))                                  # 22 Rippen, am Rand versetzt
    polnah = stufe(np.hypot(q[:, 0], q[:, 2]), 0.040, 0.018)                                  # zur Spitze hin laufen die Rippen aus
    c = ton("muetze", hell + 0.20 * (rippe - 0.6) * polnah, z)
    breit = (0.13 + 0.06 * mittel) * (0.55 + 0.45 * am_rand) * (0.45 + 0.55 * (1 - stufe(u[:, 1], 0.11, 0.04)))
    linie = (1 - stufe(rippe, breit, 0.04)) * polnah
    kante = (1 - stufe(np.abs(u[:, 1] - 0.057), 0.004, 0.002)) * stufe(kuppel, 1.012, 0.008)  # Oberkante des Rands
    unten = 1 - stufe(u[:, 1], -0.006, 0.003)                                                 # Unterseite
    return mische(c, TINTE, np.maximum.reduce([0.92 * linie, 0.95 * kante, 0.9 * unten]))


KAPPE = 0.252            # ab hier (Meter vor dem Knoechel) beginnt die helle Zehenkappe


def male_schuh(P, N, hell, z, mittel):
    L = (P - np.array([form.SCHUH_X, 0, 0], F)) @ form.ry(np.radians(7))                      # im Rahmen des Schuhs: Spitze nach +z
    x, y, zz = L.T
    t = np.clip((zz - 0.20) / 0.09, 0, 1)
    sohle_h = form.SOHLE_H + 0.012 * t * t * (3 - 2 * t)
    ist_sohle = 1 - stufe(y, sohle_h + 0.003, 0.0015)
    ist_kappe = stufe(zz, KAPPE, 0.003) * (1 - ist_sohle)
    c = ton("schuh", hell, z, koernung=0.16)
    c = mische(c, (120, 122, 130), 0.5 * stufe(rauschen(P, (0.02, 0.006, 0.02), 51), 0.84, 0.04) * stufe(hell, 0.6, 0.1))
    creme = ton("creme", hell + 0.10, z)
    c = np.where((np.maximum(ist_sohle, ist_kappe) > 0.5)[:, None], creme, c)
    # Sohle: dunkler Streifen ringsum, Kante zum Schaft
    linie = (1 - stufe(np.abs(y - 0.052), 0.0035, 0.0012)) * ist_sohle * (1 - stufe(np.abs(N[:, 1]), 0.6, 0.1))
    linie = np.maximum(linie, 1 - stufe(np.abs(y - sohle_h - 0.003), 0.0035, 0.0012))
    linie = np.maximum(linie, (1 - stufe(np.abs(zz - KAPPE), 0.0035, 0.0012)) * (1 - ist_sohle))            # Rand der Kappe
    # Schnuerung: zwei Oesenleisten, dazwischen gekreuzte weisse Senkel auf der Zunge
    oben = stufe(N[:, 1], 0.25, 0.1) * (1 - ist_sohle) * (1 - ist_kappe) * (zz > 0.0) * (zz < KAPPE - 0.012)
    f = ((zz - 0.012) / 0.034) % 1.0
    kreuz = np.minimum(np.abs(x - 0.040 * (2 * f - 1)), np.abs(x + 0.040 * (2 * f - 1)))
    im_feld = (np.abs(x) < 0.046) * oben
    senkel = (1 - stufe(kreuz, 0.0052, 0.0012)) * im_feld
    senkel_rand = (1 - stufe(np.abs(kreuz - 0.0068), 0.0014, 0.0008)) * im_feld
    leiste = (1 - stufe(np.abs(np.abs(x) - 0.047), 0.0020, 0.0010)) * oben
    c = mische(c, TINTE, np.maximum.reduce([0.95 * linie, 0.9 * senkel_rand, 0.5 * leiste]))
    return mische(c, WEISS, 0.96 * senkel)


def male_kopf(P, N, hell, z, woelb, fein, D, sichtbar):
    X, Y, Z = P.T
    c = male_haut(P, N, hell, z, woelb)
    # ---- Abziehbild: das Gesicht aus der Zeichnung von vorne, in einem Fenster um Augen, Nase und Mund
    s, xc, unten = D["s"], D["xc"], D["unten"]
    bild = D["bild"]["vorne"]
    spalte, zeile = (xc + (X + GESICHT_SCHUB) * s - 0.5).astype(F), (unten - Y * s - 0.5).astype(F)
    n = len(X)
    breit = 2048
    kx, ky = np.zeros((-(-n // breit), breit), F), np.zeros((-(-n // breit), breit), F)
    kx.reshape(-1)[:n], ky.reshape(-1)[:n] = spalte, zeile
    gezeichnet = cv2.remap(bild, kx, ky, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).reshape(-1, 3)[:n].astype(F)
    oval = (np.abs(X) / 0.088) ** 2.6 + (np.abs(Y - 1.588) / 0.060) ** 2.6
    anteil = (1 - stufe(oval, 0.72, 0.26)) * stufe(N[:, 2], 0.30, 0.14) * sichtbar
    anteil *= 1 - stufe(Y, STIRN, 0.005)                      # darueber zeigt die Zeichnung schon den Muetzenrand
    c = c + (gezeichnet - c) * anteil[:, None]
    # ---- Kinnbart und Stoppeln, gemalt
    bart = stufe(Z, 0.070, 0.008) * (1 - stufe(Y, 1.512, 0.006)) * (1 - stufe(np.abs(X), 0.026, 0.006))
    stoppel_zone = (1 - stufe(Y, 1.548, 0.012)) * stufe(Z, 0.02, 0.02) * stufe(Y, 1.488, 0.004)
    stoppel = stufe(rauschen(P, 0.0032, 61), 0.66, 0.05) * stoppel_zone * (0.45 + 0.55 * (1 - stufe(Y, 1.528, 0.012)))
    haar = np.array(FARBEN["haar"][2], F)
    c = mische(c, haar, np.maximum(0.96 * bart, 0.85 * stoppel))
    return c


STIRN = 1.634            # Oberkante des Abziehbilds (Meter): bis hier reichen die Brauen
GESICHT_SCHUB = 0.0      # so weit sitzt das gezeichnete Gesicht seitlich neben der Mitte der Form (Meter)


def male(T, name):
    D = lese(name)
    P, N, kl, klassen = T["P"], T["N"], T["kl"], T["klassen"]
    n = len(P)
    rng = np.random.default_rng(5)
    z = rng.random(n).astype(F)
    ao = verdeckung(T)
    log("Verdeckung", round(float(ao.mean()), 3))
    woelb = np.clip(T["woelb"] / 45.0, -1, 1)
    grob, mittel, fein = rauschen(P, 0.07, 1), rauschen(P, 0.02, 2), rauschen(P, 0.0026, 3)
    hell = (0.50 + 1.25 * (ao - 0.90) + 0.16 * N[:, 1] + 0.20 * woelb + 0.34 * (grob - 0.5)).astype(F)
    for k in range(len(klassen)):                             # je Teil oben etwas heller als unten, wie von oben angesprueht
        i = kl == k
        y0, y1 = np.percentile(P[i, 1], [2, 98])
        hell[i] += 0.16 * (np.clip((P[i, 1] - y0) / (y1 - y0), 0, 1) - 0.5)
    farbe = np.zeros((n, 3), F)
    w = lambda k: np.flatnonzero(kl == klassen.index(k))
    i = w("Hose");   farbe[i] = male_hose(P[i], N[i], hell[i], z[i], fein[i], mittel[i])
    i = w("Shirt");  farbe[i] = male_shirt(P[i], N[i], hell[i] - 0.24 * (grob[i] - 0.5), z[i], fein[i], mittel[i])   # Schwarz ohne Wolken
    i = w("Arm");    farbe[i] = male_haut(P[i], N[i], hell[i], z[i], woelb[i])
    i = w("Haare");  farbe[i] = male_haare(P[i], N[i], hell[i], z[i], woelb[i])
    i = w("Muetze"); farbe[i] = male_muetze(P[i], N[i], hell[i], z[i], mittel[i])
    i = w("Schuh");  farbe[i] = male_schuh(P[i], N[i], hell[i], z[i], mittel[i])
    i = w("Kopf");   farbe[i] = male_kopf(P[i], N[i], hell[i], z[i], woelb[i], fein[i], D, sicht_von_vorn(T)[i])
    # ---- Spruehkoernung: feine dunkle und helle Punkte ueber allem
    licht = (farbe @ np.array([0.299, 0.587, 0.114], F)) / 255.0
    sparsam = np.where(np.isin(kl, [klassen.index("Kopf"), klassen.index("Arm")]), 0.45, 1.0).astype(F)
    farbe = mische(farbe, TINTE, 0.38 * stufe(fein, 0.84, 0.025) * stufe(licht, 0.30, 0.15) * sparsam)       # dunkle Punkte auf hellen Flaechen
    farbe = mische(farbe, WEISS, 0.34 * (1 - stufe(fein, 0.13, 0.025)) * (0.35 + 0.65 * stufe(licht, 0.30, 0.15)) * sparsam)
    # ---- Kontaktschatten: wo fast kein Himmel zu sehen ist, wird es dunkel
    farbe *= (0.42 + 0.58 * stufe(ao, 0.34, 0.22))[:, None]
    # ---- Textur: belegte Punkte setzen, den Rest mit der naechsten Farbe fuellen (kein Durchbluten an den Naehten)
    from scipy import ndimage as ndi
    G = T["gross"]
    textur, belegt = np.zeros((G, G, 3), np.uint8), np.zeros((G, G), bool)
    textur[T["ys"], T["xs"]] = np.clip(np.round(farbe), 0, 255).astype(np.uint8)
    belegt[T["ys"], T["xs"]] = True
    _, (iy, ix) = ndi.distance_transform_edt(~belegt, return_indices=True)
    return textur[iy, ix]
