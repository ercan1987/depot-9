"""Figur 01: saubere Formen aller Teile, an den Zeichnungen ausgemessen (Schritt 1 von 3).

Aufruf:  python3 tools/figur/form.py [/tmp/fig/hoch.npz]
Ergebnis: je Teil ein dichtes, glattes Dreiecksnetz. Daraus macht retopo.py (Blender) das Viereck-Netz,
figur.py legt die Bemalung darauf und schreibt das GLB.

Die Masse stehen als Zahlen hier im Kopf der Abschnitte. Sie stammen aus lesen.py (messe) und aus den
Zeichnungen mit Messgitter. Y nach oben, Blick nach +Z, Meter. Linke Koerperseite = x > 0.
"""
import sys
import time

import numpy as np
from scipy.interpolate import PchipInterpolator

from sdf import F, Feld, Netz, ebene, ei, gedreht, geschnitten, kasten, kegel, kugel, rx, ry, rz, smax, smin, vereint

ZEIT = time.time()


def log(*a):
    print(f"[{time.time() - ZEIT:5.1f}s]", *a, flush=True)


def norm(v):
    v = np.asarray(v, F)
    return v / np.linalg.norm(v)


def profil(zeilen, kappe_k=0.02, p=2.0):
    """Schlauch entlang y mit rundem bis kastigem Querschnitt. zeilen: (y, cx, cz, rx, rz)."""
    K = np.array(zeilen, np.float64)
    ys = np.linspace(K[0, 0], K[-1, 0], 240)
    tab = [PchipInterpolator(K[:, 0], K[:, i])(ys).astype(F) for i in range(1, 5)]

    def f(X, Y, Z):
        y = np.clip(Y, ys[0], ys[-1])
        cx, cz, a, b = (np.interp(y, ys, t).astype(F) for t in tab)
        q = (np.abs((X - cx) / a) ** p + np.abs((Z - cz) / b) ** p) ** (1.0 / p)
        d = (q - 1.0) * np.minimum(a, b)
        return smax(d, np.maximum(ys[0] - Y, Y - ys[-1]), kappe_k)

    f.mitte = lambda y: (np.interp(y, ys, tab[0]), np.interp(y, ys, tab[1]))
    return f


def ring(c, R, r, M=None):
    c = np.asarray(c, F)
    M = np.eye(3, dtype=F) if M is None else np.asarray(M, F)

    def f(X, Y, Z):
        x, y, z = X - c[0], Y - c[1], Z - c[2]
        u = x * M[0, 0] + y * M[1, 0] + z * M[2, 0]
        v = x * M[0, 1] + y * M[1, 1] + z * M[2, 1]
        w = x * M[0, 2] + y * M[1, 2] + z * M[2, 2]
        return np.sqrt((np.sqrt(u * u + w * w) - R) ** 2 + v * v) - r

    return f


def locke(punkte, r0, r1, quer, flach=0.55, n=14):
    """Haarstraehne: Bezier durch drei Punkte, laeuft spitz aus, in Richtung `quer` platt gedrueckt."""
    a, b, c = (np.asarray(p, F) for p in punkte)
    t = np.linspace(0, 1, n + 1)[:, None]
    p = (1 - t) ** 2 * a + 2 * (1 - t) * t * b + t ** 2 * c
    r = r0 + (r1 - r0) * np.linspace(0, 1, n + 1) ** 1.6
    lo, hi = (p - r[:, None]).min(0), (p + r[:, None]).max(0)
    d = norm(quer)
    A = np.eye(3, dtype=F) + (1 / flach - 1) * np.outer(d, d)
    q = p @ A.T
    kette = vereint(*[kegel(q[i], q[i + 1], r[i], r[i + 1]) for i in range(n)], k=0.0)

    def f(X, Y, Z):
        s = (X * d[0] + Y * d[1] + Z * d[2]) * (1 / flach - 1)
        return kette(X + s * d[0], Y + s * d[1], Z + s * d[2]) * flach

    return f, lo, hi


def sauber(fe, glatt=1):
    """Netz in voller Aufloesung, ohne Ausduennen: bleibt geschlossen und ohne Selbstdurchdringung. Nur die groesste Schale."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    rand = min(fe.d[0].min(), fe.d[-1].min(), fe.d[:, 0].min(), fe.d[:, -1].min(), fe.d[:, :, 0].min(), fe.d[:, :, -1].min())
    if rand <= 0:
        raise ValueError("Form stoesst an den Rand ihres Feldes: das Netz waere dort offen")
    m = fe.netz(None, glatt=glatt)
    f, n = m.f, len(m.v)
    g = coo_matrix((np.ones(len(f) * 3, np.int8), (np.r_[f[:, 0], f[:, 1], f[:, 2]], np.r_[f[:, 1], f[:, 2], f[:, 0]])), shape=(n, n))
    k, marke = connected_components(g, directed=False)
    if k > 1:
        drin = marke == np.bincount(marke).argmax()
        neu = np.cumsum(drin) - 1
        return Netz(m.v[drin], neu[f[drin[f[:, 0]]]])
    return m


def skaliert(f, s):
    return lambda X, Y, Z: f(X / s, Y / s, Z / s) * s


# ====================================================================== Kopf
# Vorbild ist der Kopf des Mannes in Bild A2 (Concept Art): langes Gesicht, breite Wangen, kantiger Kiefer, der zum
# kraeftigen Kinn zulaeuft, kleine Nase mit runder Spitze, grosse Augen dicht unter dem Muetzenrand. Die erste Kopfform
# folgte der Gliederpuppe (eingeschnuerter Kiefer, langer Nasenkegel, Bartzapfen am Kinn) und sah dem Concept Art
# nicht aehnlich. Gemessen an A2 mit der Figurhoehe als Massstab (915 Bildpunkte = 1,795 m): vom Kinn (1,462) bis zu den
# Augen 13,9 cm, bis zum Muetzenrand 22 cm, bis zum Scheitel der Muetze 34 cm. Augen 1,60, Nasenspitze 1,566, Mund 1,54,
# Bart ab 1,51. Das Gesicht ist 20 cm breit an den Wangen, 16 cm auf Mundhoehe und laeuft zum Kinn spitz zu; der Hals ist
# 7,4 cm duenn, das Ohr 6,5 cm hoch (1,56 bis 1,625) und steht ab. Augen, Brauen, Mund und Bart sind gemalt (gesicht.py).
GESICHT_P = [  # y, cx, cz, halbe Breite, halbe Tiefe: das Gesicht vom Kinn bis unter die Muetze (oben im Schaedel versenkt)
    (1.462, 0, 0.078, 0.019, 0.020), (1.476, 0, 0.068, 0.033, 0.034), (1.496, 0, 0.055, 0.049, 0.048), (1.520, 0, 0.042, 0.066, 0.060),
    (1.546, 0, 0.032, 0.083, 0.070), (1.575, 0, 0.022, 0.096, 0.078), (1.610, 0, 0.008, 0.102, 0.092), (1.645, 0, -0.008, 0.100, 0.104),
    (1.690, 0, -0.012, 0.086, 0.094)]


def baue_kopf():
    fe = Feld((-0.16, 1.30, -0.16), (0.16, 1.80, 0.19), 0.0018)
    fe.dazu(ei((0, 1.655, -0.012), (0.108, 0.125, 0.118)))                              # Schaedel
    fe.dazu(profil(GESICHT_P, 0.016, p=2.6), k=0.020)                                   # Wangen und kantiger Kiefer bis zum Kinn
    for s in (-1, 1):                                                                   # Ohr: gross und abstehend, liegt frei vor den Haaren
        fe.dazu(gedreht(ei((0, 0, 0), OHR_R), ohr_rahmen(s), (s * OHR[2], OHR[0], OHR[1])), k=0.007)
    fe.dazu(ei((0, 1.485, 0.085), (0.024, 0.020, 0.018)), k=0.016)                      # Kinn
    fe.dazu(ei((0, 1.538, 0.092), (0.036, 0.015, 0.015)), k=0.022)                      # Mundpartie, nur leicht gewoelbt
    fe.dazu(kegel((0, 1.612, 0.088), (0, 1.573, 0.115), 0.0110, 0.0135), k=0.018)       # Nasenruecken, laeuft weich in die Stirn
    fe.dazu(ei((0, 1.566, 0.120), (0.0165, 0.0135, 0.0165)), k=0.007)                   # Nasenspitze, rund und leicht nach oben
    for s in (-1, 1):
        fe.dazu(kugel((s * 0.0135, 1.5605, 0.108), 0.0078), k=0.008)                    # Nasenfluegel
    fe.dazu(kegel((0, 1.36, -0.036), (0, 1.52, 0.000), 0.037, 0.037), k=0.02)           # Hals: duenn, leicht nach vorn geneigt
    return fe


OHR = (1.592, -0.020, 0.108)        # Mitte des Ohrs: Hoehe, Tiefe, Abstand von der Mitte
OHR_R = (0.012, 0.034, 0.024)       # Halbachsen: Dicke, Hoehe, Tiefe


def ohr_rahmen(s):
    """Das Ohr haengt vorn am Kopf und steht hinten ab; seine Aussenflaeche zeigt schraeg nach vorn."""
    return rz(s * 0.20) @ ry(-s * 0.66)


def stirn_z(x, y):
    """Wie weit vorn die Stirn an der Stelle (x, y) liegt (Gesichtsprofil und Schaedel, ohne Nase)."""
    G = np.array(GESICHT_P)
    cz, a, b = (np.interp(y, G[:, 0], G[:, i]) for i in (2, 3, 4))
    vorn = cz + b * (1 - min(abs(x) / a, 1.0) ** 2.6) ** (1 / 2.6)
    q = 1 - (x / 0.108) ** 2 - ((y - 1.655) / 0.125) ** 2
    return max(vorn, -0.012 + 0.118 * np.sqrt(q) if q > 0 else -1.0)


# ====================================================================== Muetze
# Am Vorbild gemessen (Figurhoehe als Massstab): Die Muetze ist so breit wie der ganze Kopf hoch ist (33 cm) und damit
# gut anderthalbmal so breit wie das Gesicht. Sie sitzt hoch auf der Stirn (Rand vorn 8 cm ueber den Augen, bei 1,684 m)
# und faellt nach hinten ab (seitlich 1,634, im Nacken 1,58). Der umgeschlagene Rand ist 6,5 cm hoch, die Kuppel
# darueber flach; Scheitel bei 1,80 m. Zwischen Schaedel und Muetze liegen Haare.
MUETZE_C = np.array([0.0, 1.655, -0.015], F)      # Mitte
MUETZE_NEIGUNG = 0.31                             # Bogenmass: vorn hoeher als im Nacken (knapp 18 Grad)
MUETZE_M = rx(-MUETZE_NEIGUNG)
MUETZE_KUPPEL = (0.156, 0.146, 0.156)             # Halbachsen im Rahmen der Muetze
MUETZE_RAND = (0.166, 0.162, 0.166)
RAND_UNTEN, RAND_OBEN = -0.022, 0.048             # der umgeschlagene Rand, Hoehe im Rahmen der Muetze


def baue_muetze():
    fe = Feld((-0.20, 1.52, -0.22), (0.20, 1.83, 0.19), 0.0022)
    kuppel = geschnitten(ei((0, 0, 0), MUETZE_KUPPEL), ebene((0, RAND_UNTEN + 0.010, 0), (0, -1, 0)), k=0.004)
    rand = geschnitten(ei((0, 0, 0), MUETZE_RAND), ebene((0, RAND_OBEN, 0), (0, 1, 0)), ebene((0, RAND_UNTEN, 0), (0, -1, 0)), k=0.010)
    fe.dazu(gedreht(vereint(kuppel, rand, k=0.004), MUETZE_M, MUETZE_C))
    return fe


# ====================================================================== Haare
# Am Vorbild: Die Haare kommen rundum unter dem Muetzenrand hervor. An den Seiten liegen sie HINTER den Ohren, das Gesicht
# und die Ohren bleiben frei. Auf jeder Seite schwingen zwei grosse Spitzen nach aussen und oben (auf Augen- und auf
# Mundhoehe, bis 22 cm neben der Mitte: die Haare sind breiter als die Muetze), darunter haengen duenne Straehnen bis zum
# Hals. Am Hinterkopf (im Vorbild nicht zu sehen) liegt eine glatte Masse, nur ihre Spitzen schwingen unten nach aussen. Vorn fallen spitze Straehnen schraeg in die Stirn bis auf die Brauen. Die erste Fassung hatte rundum dicke
# Wuelste, die Wangen und Ohren verdeckten.
def rad(grad):
    return np.array([np.sin(np.radians(grad)), 0, np.cos(np.radians(grad))], F)


#        Seite, Winkel um den Kopf (90 = seitlich, 180 = hinten), Abstand von der Achse (Ansatz, Bogen, Spitze), Hoehe (ebenso), Dicke
SCHWUENGE = [
    (-1, 106, (0.128, 0.190, 0.244), (1.634, 1.578, 1.622), 0.042),      # seine Rechte (im Vorbild vorn): Fluegel auf Augenhoehe
    (-1, 117, (0.118, 0.196, 0.250), (1.598, 1.498, 1.540), 0.044),      # ... und der grosse Schwung auf Mundhoehe
    (-1, 128, (0.100, 0.150, 0.205), (1.560, 1.462, 1.474), 0.028),      # darunter, am Kiefer
    (-1, 140, (0.118, 0.176, 0.228), (1.570, 1.478, 1.512), 0.036),      # hinten nur noch eine Reihe: die Spitzen der langen Haare
    (-1, 157, (0.112, 0.168, 0.216), (1.560, 1.462, 1.488), 0.036),
    (-1, 173, (0.108, 0.162, 0.208), (1.556, 1.452, 1.472), 0.036),
    (1, 104, (0.128, 0.190, 0.246), (1.638, 1.590, 1.640), 0.041),       # seine Linke: Fluegel etwas hoeher
    (1, 119, (0.118, 0.186, 0.236), (1.604, 1.533, 1.577), 0.042),
    (1, 129, (0.100, 0.146, 0.192), (1.565, 1.474, 1.492), 0.028),
    (1, 142, (0.118, 0.174, 0.224), (1.572, 1.486, 1.522), 0.036),
    (1, 160, (0.112, 0.166, 0.212), (1.560, 1.468, 1.498), 0.036),
    (1, 177, (0.108, 0.160, 0.204), (1.556, 1.458, 1.482), 0.036),
]
#        Ansatz x, Spitze x, Spitze y, Dicke am Ansatz: Straehnen in der Stirn (von seiner Linken zur Rechten); sie
#        beginnen verdeckt im Muetzenrand, ueberlappen sich dort und laufen schraeg zu seiner Rechten spitz aus
STIRNHAAR = [(0.112, 0.104, 1.618, 0.020), (0.080, 0.054, 1.644, 0.021), (0.046, 0.010, 1.622, 0.022), (0.010, -0.014, 1.650, 0.019),
             (-0.024, -0.050, 1.636, 0.021), (-0.062, -0.082, 1.650, 0.020), (-0.106, -0.104, 1.618, 0.020)]
HAAR_UNTEN = (1.612, 0.51)                 # Unterkante der Haarlage unter der Muetze: Hoehe bei z = 0, Steigung nach vorn
                                           # (vorn endet sie im Muetzenrand, dort haengen nur die Straehnen heraus)


def haar_locken():
    """Alle Straehnen als (drei Bezier-Punkte, Dicke am Ansatz, Dicke an der Spitze, Richtung zum Plattdruecken, wie platt)."""
    achse = np.array([0, 0, MUETZE_C[2]], F)
    L = []
    for s, az, ab, ho, dick in SCHWUENGE:
        r = rad(az * s)
        L.append((tuple(r * ab[i] + achse + np.array([0, ho[i], 0], F) for i in range(3)), dick, 0.0060, np.cross(r, [0, 1, 0]), 0.72))
    for xa, xs, ys, dick in STIRNHAAR:
        za = MUETZE_C[2] + 0.150 * np.sqrt(max(1 - (xa / 0.150) ** 2, 0.05)) * 0.78
        ya = MUETZE_C[1] + RAND_UNTEN / np.cos(MUETZE_NEIGUNG) + np.tan(MUETZE_NEIGUNG) * (za - MUETZE_C[2]) + 0.016   # im Muetzenrand verdeckt
        ym = ys + 0.55 * (ya - ys)
        mitte = (0.6 * xa + 0.4 * xs, ym, stirn_z(0.6 * xa + 0.4 * xs, ym) + 0.022)
        L.append((((xa, ya, za), mitte, (xs, ys, stirn_z(xs, ys) + 0.002)), dick, 0.0042, np.array([0, 0.25, 1], F), 0.45))
    return L


def baue_haare():
    fe = Feld((-0.27, 1.40, -0.28), (0.27, 1.73, 0.17), 0.0022)
    unter_rand = gedreht(lambda X, Y, Z: Y - (RAND_UNTEN + 0.010) + 0 * X + 0 * Z, MUETZE_M, MUETZE_C)   # endet knapp im Muetzenrand
    unten = lambda X, Y, Z: (HAAR_UNTEN[0] + HAAR_UNTEN[1] * Z - Y) * 0.93 + 0 * X
    fe.dazu(geschnitten(ei(MUETZE_C, (0.152, 0.128, 0.152)), unter_rand, unten, k=0.010))                 # Lage unter der Muetze, rundum
    fe.dazu(geschnitten(ei((0, 1.580, -0.086), (0.134, 0.104, 0.104)), unter_rand, k=0.010), k=0.014)      # die Masse am Hinterkopf bis in den Nacken, glatt
    for pkt, r0, r1, quer, flach in haar_locken():
        f, lo, hi = locke(pkt, r0, r1, quer, flach)
        fe.dazu(f, lo, hi, k=0.008)
    return fe


# ====================================================================== Rumpf und Arme
# Aus den Zeichnungen: Schulter 1,375 m bei x = 19,5 cm, Arm 29,7 Grad abgespreizt, Aermelsaum 1,235 m,
# Handgelenk 0,95 m bei x = 42,8 cm, Fingerspitzen 0,714 m, Shirtsaum 0,908 m.
SCHULTER = np.array([0.190, 1.375, -0.012], F)
ELLE = np.array([0.312, 1.170, 0.015], F)         # Ellbogen
GELENK = np.array([0.424, 0.957, 0.082], F)       # Handgelenk: die schmalste Stelle des Arms
ARM_R = norm(ELLE - SCHULTER)
SHIRT_P = [  # y, cx, cz, rx, rz  (Breite und Tiefe aus den Zeichnungen)
    (0.895, 0, 0.012, 0.198, 0.130), (0.95, 0, 0.009, 0.188, 0.130), (1.03, 0, 0.008, 0.172, 0.123), (1.11, 0, 0.008, 0.163, 0.113),
    (1.19, 0, 0.002, 0.160, 0.108), (1.27, 0, -0.006, 0.168, 0.102), (1.34, 0, -0.010, 0.176, 0.094), (1.395, 0, -0.013, 0.150, 0.078),
    (1.435, 0, -0.014, 0.085, 0.056)]


def baue_shirt():
    fe = Feld((-0.40, 0.87, -0.19), (0.40, 1.48, 0.19), 0.0025)
    fe.dazu(profil(SHIRT_P, 0.025, p=2.4))
    for s in (-1, 1):
        sp = np.array([s, 1, 1], F)
        fe.dazu(kegel((s * 0.07, 1.405, -0.012), SCHULTER * sp, 0.046, 0.058), k=0.05)
        fe.dazu(kegel(SCHULTER * sp, (SCHULTER + ARM_R * 0.22) * sp, 0.062, 0.071), k=0.03)

    def falten(X, Y, Z):                       # wenige weiche Falten zum Saum hin
        th = np.arctan2(Z, X)
        unten = np.clip((1.16 - Y) / 0.26, 0, 1) ** 1.5
        return 0.005 * unten * np.sin(5 * th + 6 * Y + 0.6)

    fe.schieb(falten)
    for s in (-1, 1):
        sp = np.array([s, 1, 1], F)
        kante = (SCHULTER + ARM_R * 0.185) * sp
        fe.weg(geschnitten(ebene(kante, -ARM_R * sp), kugel(kante, 0.12)), k=0.003)                           # Aermelsaum, flach geschlossen
    fe.nur(lambda X, Y, Z: 0.905 - Y, k=0.003)                                                                  # Saum, flach geschlossen
    fe.weg(kegel((0, 1.42, -0.012), (0, 1.50, 0.004), 0.048, 0.056), k=0.008)                                   # Halsloch
    fe.dazu(ring((0, 1.432, -0.010), 0.056, 0.011, rx(0.22)), k=0.008)                                          # Kragenbund
    return fe


def hand_rahmen():
    u = norm((0.12, -0.99, -0.05))                      # die Hand haengt fast senkrecht, der Unterarm kommt schraeg an
    w = np.array([-0.90, -0.10, -0.30], F)             # Handflaeche zum Oberschenkel, Daumen nach vorn
    w = norm(w - u * (w @ u))
    return np.column_stack([u, np.cross(w, u), w]).astype(F)


def baue_arm():
    """Linker Arm (x > 0) mit Hand, in einem Stueck. Aus den Zeichnungen: Der Arm ist duenn (Oberarm gut 6 cm,
    Handgelenk 4,5 cm), die Hand gross (22 cm lang, 13 cm breit). Am Handgelenk laeuft der Unterarm ohne Absatz
    in den Handballen aus; frueher sass dort ein dickerer Ring, das sah wie eine Manschette aus."""
    M, c, HG, r = hand_rahmen(), GELENK, 1.12, 0.0128
    ecken = np.array([[a, b, cc] for a in (-0.08, 0.23) for b in (-0.08, 0.13) for cc in (-0.05, 0.11)], F) * HG @ M.T + c
    hlo, hhi = ecken.min(0), ecken.max(0)
    fe = Feld(np.minimum(np.minimum(SCHULTER, GELENK) - 0.07, hlo), np.maximum(np.maximum(SCHULTER, GELENK) + 0.07, hhi), 0.0016)
    bauch = ELLE + (GELENK - ELLE) * 0.30
    # Die Abschnitte teilen sich an jedem Gelenk dieselbe Kugel und werden fast hart vereint: staerkeres
    # Verschmelzen wuerde dort Wuelste aufwerfen.
    fe.dazu(kegel(SCHULTER + ARM_R * 0.03, ELLE, 0.033, 0.029))                 # Oberarm
    fe.dazu(kegel(ELLE, bauch, 0.0290, 0.0285), k=0.004)                         # Unterarm: Muskelbauch ...
    fe.dazu(kegel(bauch, GELENK, 0.0285, 0.0215), k=0.004)                       # ... und Verjuengung zum Handgelenk
    finger = []
    for b0, L, spreiz, kruemm in [(0.0375, 0.090, 8, 0), (0.0125, 0.100, 2.5, 3), (-0.0125, 0.092, -3, 7), (-0.0375, 0.074, -10, 12)]:
        p = np.array([0.104, b0, 0.0], F)
        glieder = []
        sa = np.radians(spreiz)
        for anteil, grad, r0, r1 in [(0.44, 10 + kruemm, r, r * 0.97), (0.31, 28 + kruemm * 1.5, r * 0.97, r * 0.93), (0.25, 48 + kruemm * 2, r * 0.93, r * 0.86)]:
            ka = np.radians(grad)
            d = np.array([np.cos(ka) * np.cos(sa), np.cos(ka) * np.sin(sa), np.sin(ka)], F)
            q = p + d * L * anteil
            glieder.append(kegel(p, q, r0, r1))
            p = q
        finger.append(vereint(*glieder, k=0.003))
    d1, d2 = norm((0.74, 0.60, 0.30)), norm((0.92, 0.26, 0.30))
    p0 = np.array([0.034, 0.040, 0.006], F)
    p1 = p0 + d1 * 0.052
    daumen = vereint(kegel(p0, p1, 0.0170, 0.0150), kegel(p1, p1 + d2 * 0.044, 0.0150, 0.0128), k=0.004)
    gelenk = kegel((0.0, 0, 0), (0.016, 0, 0), 0.0192, 0.0200)                  # Kugel im Gelenk, so dick wie das Ende des Unterarms
    ballen = ei((0.038, 0.0, 0.0), (0.046, 0.041, 0.0200))                      # Handballen: wird zum Gelenk hin schmal
    teller = kasten((0.072, 0.0, 0.0), (0.036, 0.049, 0.0185), 0.0185)          # Handflaeche bis zu den Knoecheln
    woelbung = ei((0.064, 0.0, -0.001), (0.052, 0.050, 0.0235))                 # Handruecken und Handflaeche leicht gewoelbt
    f = vereint(vereint(vereint(gelenk, ballen, k=0.016), teller, k=0.014), woelbung, k=0.012)
    f = vereint(f, vereint(*finger, k=0.0), k=0.009)
    f = vereint(f, daumen, k=0.012)
    fe.dazu(gedreht(skaliert(f, HG), M, c), hlo, hhi, k=0.006)
    return fe


# ====================================================================== Hose
# Aus den Zeichnungen: Schritt 0,715 m. Beine je Hoehe: Mitte, halbe Breite (vorne) und halbe Tiefe (Seite).
BEIN_P = [  # y, cx (|x|), cz, rx, rz
    (0.02, 0.200, -0.016, 0.140, 0.150), (0.15, 0.199, -0.016, 0.139, 0.148), (0.27, 0.187, -0.016, 0.143, 0.139), (0.35, 0.173, -0.018, 0.139, 0.130),
    (0.43, 0.165, -0.010, 0.124, 0.132), (0.52, 0.150, -0.005, 0.110, 0.123), (0.60, 0.135, -0.004, 0.108, 0.122), (0.685, 0.121, 0.002, 0.107, 0.118),
    (0.78, 0.108, 0.002, 0.108, 0.120)]
HUEFTE_P = [(0.68, 0, 0.0, 0.216, 0.118), (0.75, 0, 0.0, 0.214, 0.121), (0.83, 0, 0.006, 0.199, 0.127), (0.895, 0, 0.008, 0.184, 0.117), (0.965, 0, 0.007, 0.160, 0.100)]   # oben steckt sie im Shirt


def baue_hose():
    fe = Feld((-0.40, 0.0, -0.24), (0.40, 1.02, 0.24), 0.0028)
    bein = profil(BEIN_P, 0.02, p=2.15)
    fe.dazu(lambda X, Y, Z: bein(np.abs(X), Y, Z))
    fe.dazu(profil(HUEFTE_P, 0.03, p=2.5), k=0.045)

    def falten(X, Y, Z):                       # Faltenstapel ueber den Schuhen, eine schraege Falte am Knie
        sx = np.where(X >= 0, 1.0, -1.0).astype(F)
        cx, cz = bein.mitte(np.clip(Y, 0.02, 0.78))
        th = np.arctan2(Z - cz, np.abs(X) - cx)
        stapel = 0.013 * np.clip((0.50 - Y) / 0.34, 0, 1) ** 1.2
        ph1 = 2 * np.pi * Y / 0.095 + 1.2 * np.sin(th + 0.6 + 1.3 * sx) + 0.7 * np.sin(2 * th + 1.0 - 0.8 * sx)
        knie = 0.006 * np.exp(-((Y - 0.56) / 0.15) ** 2)
        ph2 = 2 * np.pi * Y / 0.20 + 2.0 * th + 0.8 + 2.1 * sx
        return stapel * (np.abs(np.sin(ph1 / 2)) - 0.55) + knie * (np.abs(np.sin(ph2 / 2)) - 0.5)

    fe.schieb(falten)
    def saum(X, Y, Z):                         # vorn liegt der Saum auf dem Schuh, hinten haengt er fast bis zum Boden
        t = np.clip((Z + 0.10) / 0.23, 0, 1)
        return 0.035 + 0.165 * t * t * (3 - 2 * t) - Y

    fe.nur(saum, k=0.006)
    return fe


# ====================================================================== Schuhe
# Aus den Zeichnungen: Sohle 8 cm hoch und 25,5 cm breit, Spitze 31 cm vor der Koerpermitte, Rist bei 22 cm Hoehe.
SCHUH_X = 0.197
FERSE, BALLEN = np.array([0.0, -0.005], F), np.array([0.004, 0.186], F)
FERSE_R, BALLEN_R = 0.104, 0.124
SOHLE_H = 0.078


def baue_schuh():
    """Linker Schuh, Ursprung unter dem Knoechel bei (SCHUH_X, 0, 0), Spitze nach +z. Schnuersenkel und Naehte sind gemalt."""
    fe = Feld((-0.15, -0.012, -0.14), (0.15, 0.30, 0.34), 0.0022)

    def umriss(X, Z, weit=0.0):
        ba = BALLEN - FERSE
        t = np.clip(((X - FERSE[0]) * ba[0] + (Z - FERSE[1]) * ba[1]) / (ba @ ba), 0, 1)
        return np.sqrt((X - FERSE[0] - t * ba[0]) ** 2 + (Z - FERSE[1] - t * ba[1]) ** 2) - (FERSE_R + (BALLEN_R - FERSE_R) * t) - weit

    def sohle(X, Y, Z):
        t = np.clip((Z - 0.20) / 0.09, 0, 1)
        h = SOHLE_H + 0.012 * t * t * (3 - 2 * t)                                 # zur Spitze hin etwas hoeher
        return smax(umriss(X, Z), np.abs(Y - h / 2) - h / 2, 0.010)

    ober = vereint(
        ei((0.004, 0.105, 0.195), (0.108, 0.056, 0.105)),                         # Zehenkappe
        kegel((0.002, 0.112, 0.165), (0.0, 0.142, 0.000), 0.098, 0.092),          # Rist
        ei((0.0, 0.150, -0.030), (0.092, 0.110, 0.080)),                          # Ferse und Schaft (steckt im Hosenbein)
        k=0.03)

    def schaft(X, Y, Z):
        return smax(smax(ober(X, Y, Z), umriss(X, Z, -0.012), 0.014), SOHLE_H - 0.012 - Y, 0.004)

    fe.dazu(sohle)
    fe.dazu(schaft, k=0.0)
    return fe


# ====================================================================== Zusammenbau
def baue():
    teile = {}
    teile["Kopf"] = sauber(baue_kopf())
    log("Kopf")
    teile["Haare"] = sauber(baue_haare(), 0)
    log("Haare")
    teile["Muetze"] = sauber(baue_muetze())
    teile["Shirt"] = sauber(baue_shirt())
    log("Shirt")
    teile["Arm_L"] = sauber(baue_arm())
    log("Arm mit Hand")
    teile["Hose"] = sauber(baue_hose())
    log("Hose")
    teile["Schuh_L"] = sauber(baue_schuh()).bewegt(ry(np.radians(7)), (SCHUH_X, 0.0, 0.0))
    log("Schuh")
    return teile


if __name__ == "__main__":
    ziel = sys.argv[1] if len(sys.argv) > 1 else "/tmp/fig/hoch.npz"
    teile = baue()
    aus = {}
    for name, m in teile.items():
        aus[name + "_v"], aus[name + "_f"] = m.v.astype(np.float32), m.f.astype(np.int32)
    np.savez(ziel, **aus)
    lo = np.min([m.v.min(0) for m in teile.values()], 0)
    hi = np.max([m.v.max(0) for m in teile.values()], 0)
    log(ziel, {n: len(m.f) for n, m in teile.items()}, "von", np.round(lo, 3), "bis", np.round(hi, 3))
