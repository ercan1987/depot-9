"""Gliederpuppe fuer Figur 01: grober Koerper in A-Pose, nur als Haltungsvorlage fuer die Zeichnungen.

Aufruf:  python3 tools/figur/mann.py [Zielpfad.glb] [nur=Kopf,Haare,...]
Die fertige Figur entsteht in zeichnung.py aus den Zeichnungen; diese Puppe gibt nur Haltung und Proportionen vor.
Haltung: A-Pose (Arme schraeg nach unten, Beine leicht gespreizt) fuer das spaetere Skelett.
"""
import sys
import time

import numpy as np
from scipy.interpolate import PchipInterpolator

from sdf import (F, Feld, Netz, ebene, ei, gedreht, geschnitten, glaetten, kappe, kasten, kegel, kugel, kugelnetz,
                 neu_abtasten, rx, ry, rz, schreibe_glb, smax, smin, strich, strich_auf, vereint)

# ------------------------------------------------------------------ Farben (sRGB)
HAUT = (0.93, 0.60, 0.29)
HAUT_ROT = (0.90, 0.47, 0.24)
MUETZE = (0.96, 0.42, 0.10)
HAAR = (0.075, 0.07, 0.085)
SHIRT = (0.105, 0.10, 0.115)
JEANS = (0.17, 0.42, 0.84)
SCHUH = (0.10, 0.095, 0.10)
SOHLE = (0.94, 0.89, 0.76)
BAND = (0.97, 0.95, 0.90)
AUGE = (1.0, 0.975, 0.93)
IRIS = (0.20, 0.11, 0.05)

KOPF_S = 1.15                      # Kopf wie in der Vorlage: gut ein Fuenftel der Figur
KOPF_T = np.array([0, 1.680, 0], F)  # Kopfmitte in der Welt
GROESSE = 0.947                    # am Ende wird alles auf rund 1,80 m gebracht
ZEIT = time.time()


def log(*a):
    print(f"[{time.time() - ZEIT:5.1f}s]", *a, flush=True)


def norm(v):
    v = np.asarray(v, F)
    return v / np.linalg.norm(v)


def profil(zeilen, kappe_k=0.02):
    """Elliptischer Schlauch entlang y. zeilen: (y, cx, cz, rx, rz)."""
    K = np.array(zeilen, np.float64)
    ys = np.linspace(K[0, 0], K[-1, 0], 240)
    tab = [PchipInterpolator(K[:, 0], K[:, i])(ys).astype(F) for i in range(1, 5)]

    def f(X, Y, Z):
        y = np.clip(Y, ys[0], ys[-1])
        cx, cz, a, b = (np.interp(y, ys, t).astype(F) for t in tab)
        q = np.sqrt(((X - cx) / a) ** 2 + ((Z - cz) / b) ** 2)
        d = (q - 1.0) * np.minimum(a, b)
        return smax(d, np.maximum(ys[0] - Y, Y - ys[-1]), kappe_k)

    f.mitte = lambda y: (np.interp(y, ys, tab[0]), np.interp(y, ys, tab[1]))
    f.radius = lambda y: (np.interp(y, ys, tab[2]), np.interp(y, ys, tab[3]))
    return f


def ring(c, R, r, M=None):
    """Torus um c, Achse = y des Rahmens M."""
    c = np.asarray(c, F)
    M = np.eye(3, dtype=F) if M is None else np.asarray(M, F)

    def f(X, Y, Z):
        x, y, z = X - c[0], Y - c[1], Z - c[2]
        u = x * M[0, 0] + y * M[1, 0] + z * M[2, 0]
        v = x * M[0, 1] + y * M[1, 1] + z * M[2, 1]
        w = x * M[0, 2] + y * M[1, 2] + z * M[2, 2]
        return np.sqrt((np.sqrt(u * u + w * w) - R) ** 2 + v * v) - r

    return f


def locke(punkte, r0, r1, n=6, flach=None):
    """Haarstraehne: Bezier durch drei Punkte, laeuft spitz aus. flach=(Richtung, Anteil) drueckt sie platt."""
    a, b, c = (np.asarray(p, F) for p in punkte)
    t = np.linspace(0, 1, n + 1)[:, None]
    p = (1 - t) ** 2 * a + 2 * (1 - t) * t * b + t ** 2 * c
    r = r0 + (r1 - r0) * np.linspace(0, 1, n + 1) ** 1.6
    lo = (p - r[:, None]).min(0)
    hi = (p + r[:, None]).max(0)
    if flach is None:
        return vereint(*[kegel(p[i], p[i + 1], r[i], r[i + 1]) for i in range(n)], k=0.0), lo, hi
    d, anteil = norm(flach[0]), flach[1]
    A = np.eye(3, dtype=F) + (1 / anteil - 1) * np.outer(d, d)
    q = p @ A.T
    kette = vereint(*[kegel(q[i], q[i + 1], r[i], r[i + 1]) for i in range(n)], k=0.0)

    def f(X, Y, Z):
        s = (X * d[0] + Y * d[1] + Z * d[2]) * (1 / anteil - 1)
        return kette(X + s * d[0], Y + s * d[1], Z + s * d[2]) * anteil

    return f, lo, hi


def skaliert(f, s):
    return lambda X, Y, Z: f(X / s, Y / s, Z / s) * s


def treffer(feld, starts, ziele):
    """Strahlen von aussen auf die Flaeche; Fehlschuesse fallen weg."""
    aus = [feld.strahl(s, z) for s, z in zip(starts, ziele)]
    return np.array([p for p in aus if p is not None], F)


def von_vorn(feld, xy, z0=0.3, z1=-0.05):
    xy = np.asarray(xy, F)
    s = np.column_stack([xy, np.full(len(xy), z0, F)])
    z = np.column_stack([xy, np.full(len(xy), z1, F)])
    return treffer(feld, s, z)


def linie(feld, punkte, breite, dicht=0.005, glatt=2, **kw):
    """Tintenstrich durch Punkte, die schon auf der Flaeche liegen."""
    if len(punkte) < 2:
        return None
    p = glaetten(punkte, glatt)
    p, _ = neu_abtasten(p, dicht)
    p = feld.auf(p, 6)
    kw.setdefault('seiten', 6)
    return strich(p, feld.gefaelle(p), breite, **kw)


def kopf_welt(m):
    return None if m is None else m.bewegt(s=KOPF_S, t=KOPF_T)


# ====================================================================== Kopf
AUGE_M = np.array([0.040, 0.012, 0.066], F)   # linkes Auge (x > 0), Kopf-Koordinaten
LID_R, BALL_R = 0.0355, 0.0325
SCHRAEG = np.radians(7)                        # aeusserer Augenwinkel sitzt hoeher
OBEN, UNTEN = np.radians(57), np.radians(66)   # wie weit die Lider offen stehen
ECKE = np.radians(40)


def auge_rahmen(seite):
    e = AUGE_M * np.array([seite, 1, 1], F)
    f = np.array([0, 0, 1], F)
    a = np.array([seite * np.cos(SCHRAEG), np.sin(SCHRAEG), 0], F)      # zur Aussenseite
    up = np.array([-seite * np.sin(SCHRAEG), np.cos(SCHRAEG), 0], F)
    ci = e + LID_R * (np.cos(ECKE) * f - np.sin(ECKE) * a)
    co = e + LID_R * (np.cos(ECKE) * f + np.sin(ECKE) * a)
    nu = np.cos(OBEN) * up - np.sin(OBEN) * f
    nl = np.cos(UNTEN) * up + np.sin(UNTEN) * f
    return e, f, a, up, ci, co, nu, nl


def lidbogen(seite, n_, R, anteil=(0.0, 1.0)):
    """Kreisbogen der Lidkante: Schnitt der Lid-Ebene mit der Kugel R ums Auge. anteil: 0 = innen, 1 = aussen."""
    e, f, a, up, ci, co, nu, nl = auge_rahmen(seite)
    dist = float(n_ @ (ci - e))
    c0 = e + n_ * dist
    rho = np.sqrt(R * R - dist * dist)
    u = a
    v = np.cross(n_, u)
    if v[2] < 0:
        v = -v
    ti = np.arctan2((ci - c0) @ v, (ci - c0) @ u)
    to = np.arctan2((co - c0) @ v, (co - c0) @ u)
    t = ti + (to - ti) * np.linspace(anteil[0], anteil[1], 26)
    p = c0[None] + rho * (np.cos(t)[:, None] * u[None] + np.sin(t)[:, None] * v[None])
    nrm = (p - e) / np.linalg.norm(p - e, axis=1, keepdims=True)
    return p.astype(F), nrm.astype(F)


def baue_kopf():
    fe = Feld((-0.135, -0.235, -0.135), (0.135, 0.15, 0.16), 0.0016)
    fe.dazu(ei((0, 0.025, -0.008), (0.094, 0.110, 0.106)))
    fe.dazu(kegel((0, -0.030, 0.020), (0, -0.118, 0.062), 0.066, 0.022), k=0.035)       # schmaler Kiefer, spitzes Kinn
    for s in (-1, 1):
        fe.dazu(kugel((s * 0.050, -0.012, 0.052), 0.036), k=0.025)                       # Wangenknochen
        fe.dazu(gedreht(ei((0, 0, 0), (0.011, 0.030, 0.020)), rz(s * 0.22) @ ry(s * 0.5), (s * 0.094, -0.006, -0.014)), k=0.008)  # Ohr
    fe.dazu(kegel((-0.05, 0.043, 0.080), (0.05, 0.043, 0.080), 0.021, 0.021), k=0.02)   # Brauenwulst
    fe.dazu(kegel((0, -0.215, -0.022), (0, -0.085, -0.012), 0.037, 0.035), k=0.02)      # duenner, langer Hals
    # Nase: schmal und spitz
    fe.dazu(kegel((0, 0.016, 0.094), (0, -0.036, 0.119), 0.0080, 0.0105), k=0.008)
    for s in (-1, 1):
        fe.dazu(kugel((s * 0.0105, -0.043, 0.103), 0.0080), k=0.006)
    fe.dazu(ei((0, -0.082, 0.077), (0.030, 0.012, 0.012)), k=0.012)                      # Mundpartie
    # Augen: Lidkugel aufsetzen, dann die Mandel herausschneiden
    for s in (-1, 1):
        e, f, a, up, ci, co, nu, nl = auge_rahmen(s)
        fe.dazu(kugel(e, LID_R), e - 0.05, e + 0.05, k=0.010)
    for s in (-1, 1):
        e, f, a, up, ci, co, nu, nl = auge_rahmen(s)
        keil = geschnitten(ebene(ci, nu), ebene(ci, -nl), kugel(e, LID_R + 0.012))
        fe.weg(keil, e - 0.06, e + 0.06, k=0.002)
    netz = fe.netz(12500, glatt=1)

    def farbe(v):
        c = np.tile(np.array(HAUT, F), (len(v), 1))
        rot = np.clip(1 - np.linalg.norm((v - np.array([0, -0.038, 0.122], F)) / 0.024, axis=1), 0, 1)
        for s in (-1, 1):
            rot = np.maximum(rot, 0.7 * np.clip(1 - np.linalg.norm((v - np.array([s * 0.062, -0.035, 0.07], F)) / 0.035, axis=1), 0, 1))
            rot = np.maximum(rot, 0.8 * np.clip(1 - np.linalg.norm((v - np.array([s * 0.1, -0.006, -0.012], F)) / 0.03, axis=1), 0, 1))
        return c + (np.array(HAUT_ROT, F) - c) * rot[:, None]

    netz.faerbe(farbe)

    def gewicht(v):
        a, b = np.array([0, 0.016, 0.094], F), np.array([0, -0.040, 0.116], F)
        t = np.clip(((v - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1)
        nase = np.linalg.norm(v - a - t[:, None] * (b - a), axis=1)
        w = 0.32 + 0.53 * np.clip((nase - 0.016) / 0.03, 0, 1)
        return np.where(np.abs(v[:, 0]) > 0.088, np.minimum(w, 0.5), w)

    netz.kontur(gewicht)

    # ---- Tinte im Gesicht
    tinte = []
    for s in (-1, 1):
        e, f, a, up, ci, co, nu, nl = auge_rahmen(s)
        p, n = lidbogen(s, nu, LID_R + 0.0004, anteil=(-0.02, 1.16))             # Oberlid, mit kleinem Schwung aussen
        tinte.append(strich(p, n, 0.0036, spitz=(0.45, 0.2), hoch=0.5, seiten=6))
        p, n = lidbogen(s, nl, LID_R + 0.0004, anteil=(0.42, 1.0))              # Unterlid, nur aussen
        tinte.append(strich(p, n, 0.0015, spitz=(0.4, 0.3), hoch=0.5, seiten=6))
        # Braue: innen tief und dick, aussen spitz
        xy = np.array([[0.009, 0.026], [0.026, 0.036], [0.046, 0.042], [0.064, 0.041], [0.078, 0.033]], F) * np.array([s, 1], F)
        if s < 0:
            xy[:, 1] += np.array([0.004, 0.004, 0.003, 0.002, 0.0], F)           # eine Braue leicht gehoben
        tinte.append(linie(fe, von_vorn(fe, xy), 0.0070, dicht=0.004, spitz=(0.05, 0.6), hoch=0.45, heben=0.0006))
    # Nase: kurzer Haken unter der Spitze an der Schattenseite
    xy = np.array([[0.0150, -0.030], [0.0185, -0.043], [0.0140, -0.0515], [0.004, -0.0525]], F)
    tinte.append(linie(fe, von_vorn(fe, xy), 0.0019, dicht=0.003, spitz=(0.5, 0.3), hoch=0.5))
    # Mund: schiefes Grinsen, rechter Mundwinkel (x < 0) gezogen
    xy = np.array([[-0.044, -0.064], [-0.032, -0.076], [-0.012, -0.083], [0.010, -0.0845], [0.026, -0.083], [0.034, -0.080]], F)
    tinte.append(linie(fe, von_vorn(fe, xy), 0.0030, spitz=(0.2, 0.35), hoch=0.5))
    xy = np.array([[-0.052, -0.052], [-0.050, -0.061], [-0.043, -0.069]], F)
    tinte.append(linie(fe, von_vorn(fe, xy), 0.0022, spitz=(0.5, 0.3), hoch=0.5))
    xy = np.array([[-0.008, -0.0985], [0.004, -0.1], [0.016, -0.0985]], F)
    tinte.append(linie(fe, von_vorn(fe, xy), 0.0017, spitz=(0.45, 0.45), hoch=0.5))
    # Ohrmuschel
    for s in (-1, 1):
        st = np.array([[s * 0.2, y, -0.012 + z] for y, z in [(0.008, 0.006), (-0.004, 0.002), (-0.016, 0.005)]], F)
        zi = st * np.array([0, 1, 1], F)
        tinte.append(linie(fe, treffer(fe, st, zi), 0.0016, spitz=(0.4, 0.4), hoch=0.5))
    return fe, netz, Netz.zusammen(tinte)


def baue_augen():
    weiss, flach = [], []
    for s in (-1, 1):
        e, f, a, up, ci, co, nu, nl = auge_rahmen(s)
        weiss.append(kugelnetz(e, (BALL_R,) * 3, 28, 18).faerbe(AUGE))
        blick = norm(f + 0.0 * up + 0.16 * np.array([1, 0, 0], F))           # schaut leicht zur Seite
        flach.append(kappe(e, blick, BALL_R + 0.0005, np.radians(20), 28, 3).faerbe(IRIS))
        flach.append(kappe(e, blick, BALL_R + 0.0009, np.radians(11), 20, 2).faerbe((0.02, 0.02, 0.02)))
        glanz = norm(blick + 0.10 * up - 0.17 * np.array([1, 0, 0], F))
        flach.append(kappe(e, glanz, BALL_R + 0.0013, np.radians(5.5), 12, 2).faerbe((1, 1, 1)))
    return Netz.zusammen(weiss), Netz.zusammen(flach)


def baue_bart(kopf):
    fe = Feld((-0.06, -0.175, 0.0), (0.06, -0.075, 0.12), 0.0014)
    sl, P = fe._aus(fe.lo, fe.lo + fe.h * fe.n)
    pts = np.stack(np.broadcast_arrays(*P), -1).reshape(-1, 3)
    d = kopf.wert(pts).reshape(fe.d.shape) - 0.0032                # duenne Schale auf dem Kinn
    kinn = ei((0, -0.128, 0.076), (0.026, 0.021, 0.027))(*P)
    fe.d = smax(d, np.broadcast_to(kinn, d.shape), 0.004).astype(F)
    for x, l, r in [(-0.011, 0.009, 0.0065), (0.0, 0.016, 0.008), (0.011, 0.009, 0.0065)]:
        fe.dazu(kegel((x, -0.139, 0.070), (x * 1.3, -0.139 - l, 0.074), r, 0.0015), k=0.003)
    fe.dazu(kegel((0, -0.097, 0.086), (0, -0.106, 0.0865), 0.004, 0.0028), k=0.002)   # Fliege unter der Lippe
    return fe.netz(1100).faerbe(HAAR)


def baue_haare():
    rng = np.random.default_rng(11)
    fe = Feld((-0.24, -0.2, -0.21), (0.24, 0.165, 0.14), 0.0022)
    # Haarmasse an Hinterkopf und Seiten, unter der Muetze
    masse = geschnitten(ei((0, 0.024, -0.010), (0.103, 0.121, 0.114)), ebene((0, 0.078, 0.086), (0, -0.6, 1)), ebene((0, -0.072, 0), (0, -1, 0.3)), k=0.012)
    fe.dazu(masse)
    rad = lambda grad: np.array([np.sin(np.radians(grad)), 0, np.cos(np.radians(grad))], F)
    hoch = lambda y, z=0.0: np.array([0, y, z], F)
    straehnen = []
    for seite in (1, -1):
        for az in (58, 82, 106, 130, 154, 176):
            az += rng.uniform(-7, 7)
            l = rng.uniform(0.75, 1.25)
            r = rad(az * seite)
            # obere Lage: kurz, steht unter dem Muetzenrand ab, Spitze nach oben
            straehnen.append(((r * 0.088 + hoch(0.040, -0.010), r * 0.126 + hoch(-0.012 * l, -0.010), r * (0.126 + 0.052 * l) + hoch(0.016 * l, -0.012)), 0.027, 0.003, r))
            # untere Lage: lang bis zum Kiefer, schlaegt nach aussen
            l = rng.uniform(0.7, 1.3)
            r = rad((az + rng.uniform(8, 18)) * seite)
            straehnen.append(((r * 0.086 + hoch(-0.002, -0.010), r * 0.118 + hoch(-0.086 * l, -0.012), r * (0.118 + 0.056 * l) + hoch(-0.098 * l + 0.026, -0.016)), 0.036, 0.003, r))
            if l > 1.0:   # dazwischen noch eine kurze Straehne
                r = rad((az + 6) * seite)
                straehnen.append(((r * 0.088 + hoch(0.010, -0.010), r * 0.124 + hoch(-0.050, -0.012), r * 0.158 + hoch(-0.058, -0.014)), 0.028, 0.003, r))
    vorn = np.array([0, 0, 1], F)
    straehnen += [  # Straehnen unter dem Muetzenrand auf der Stirn
        (((0.050, 0.060, 0.082), (0.064, 0.036, 0.086), (0.079, 0.016, 0.080)), 0.014, 0.002, vorn),
        (((0.070, 0.055, 0.066), (0.086, 0.024, 0.066), (0.098, -0.002, 0.062)), 0.016, 0.002, rad(50)),
        (((-0.040, 0.062, 0.088), (-0.058, 0.040, 0.088), (-0.070, 0.020, 0.084)), 0.014, 0.002, vorn),
        (((-0.066, 0.056, 0.070), (-0.086, 0.030, 0.068), (-0.100, 0.006, 0.060)), 0.016, 0.002, rad(-50)),
    ]
    for pkt, r0, r1, quer in straehnen:
        f, lo, hi = locke(pkt, r0, r1, flach=(quer, 0.55))
        fe.dazu(f, lo, hi, k=0.007)
    return fe.netz(11000).faerbe(HAAR)


MUETZE_M = rx(-0.17)
MUETZE_C = (0, 0.0, 0)


def baue_muetze():
    fe = Feld((-0.14, -0.02, -0.16), (0.14, 0.215, 0.15), 0.002)
    kuppel = geschnitten(ei((0, 0.070, -0.008), (0.109, 0.120, 0.119)), ebene((0, 0.085, 0), (0, -1, 0)), k=0.004)
    rand = geschnitten(ei((0, 0.070, -0.008), (0.1185, 0.130, 0.1285)), ebene((0, 0.100, 0), (0, 1, 0)), ebene((0, 0.040, 0), (0, -1, 0)), k=0.009)
    fe.dazu(gedreht(vereint(kuppel, rand, k=0.004), MUETZE_M, MUETZE_C))

    def rippen(X, Y, Z):
        th = np.arctan2(X, Z + 0.008)
        r = np.sqrt(X * X + (Z + 0.008) ** 2)
        return 0.0034 * (np.abs(np.cos(11 * th)) - 0.62) * np.clip((r - 0.02) / 0.05, 0, 1)

    fe.schieb(rippen)
    netz = fe.netz(9000, glatt=1).faerbe(MUETZE)
    # Naht zwischen Kuppel und umgeschlagenem Rand
    tinte = []
    M = MUETZE_M
    pts = []
    for a in np.linspace(0, 2 * np.pi, 72, endpoint=False):
        lok = np.array([np.sin(a) * 0.3, 0.103, np.cos(a) * 0.3 - 0.008], F)
        mit = np.array([0, 0.103, -0.008], F)
        pts.append((M @ lok + np.array(MUETZE_C, F), M @ mit + np.array(MUETZE_C, F)))
    p = treffer(fe, [a for a, _ in pts], [b for _, b in pts])
    p = np.concatenate([p, p[:2]])
    tinte.append(linie(fe, p, 0.0022, glatt=1, spitz=(0, 0), hoch=0.5))
    return netz, Netz.zusammen(tinte)


# ====================================================================== Rumpf
SCHULTER = np.array([0.205, 1.398, -0.012], F)
ARM_R = norm((np.sin(np.radians(32)), -np.cos(np.radians(32)), 0.02))
ELLE = SCHULTER + ARM_R * 0.285
UNTER_R = norm((0.44, -0.87, 0.21))
GELENK = ELLE + UNTER_R * 0.265

SHIRT_P = [  # y, cx, cz, rx, rz
    (0.885, 0, 0.008, 0.212, 0.156), (0.98, 0, 0.007, 0.205, 0.150), (1.12, 0, 0.004, 0.195, 0.138), (1.26, 0, 0.0, 0.196, 0.130),
    (1.36, 0, -0.004, 0.196, 0.120), (1.42, 0, -0.008, 0.170, 0.104), (1.47, 0, -0.010, 0.105, 0.080)]


def baue_shirt():
    fe = Feld((-0.42, 0.86, -0.2), (0.42, 1.5, 0.2), 0.003)
    rumpf = profil(SHIRT_P, 0.03)
    fe.dazu(rumpf)
    for s in (-1, 1):
        sp = np.array([s, 1, 1], F)
        fe.dazu(kegel((s * 0.09, 1.425, -0.012), SCHULTER * sp, 0.052, 0.064), k=0.05)
        fe.dazu(kegel(SCHULTER * sp, (SCHULTER + ARM_R * 0.21) * sp, 0.068, 0.076), k=0.035)

    def falten(X, Y, Z):
        th = np.arctan2(Z, X)
        unten = np.clip((1.16 - Y) / 0.26, 0, 1) ** 1.5
        return 0.0065 * unten * np.sin(5 * th + 7 * Y + 0.6) + 0.003 * np.sin(23 * Y + 3 * th) * np.clip((1.3 - Y) / 0.3, 0, 1)

    fe.schieb(falten)
    for s in (-1, 1):
        sp = np.array([s, 1, 1], F)
        kante = (SCHULTER + ARM_R * 0.195) * sp
        fe.weg(geschnitten(ebene(kante, -ARM_R * sp), kugel(kante, 0.105)), k=0.004)                             # Aermelkante
        fe.weg(kegel((SCHULTER + ARM_R * 0.11) * sp, (SCHULTER + ARM_R * 0.30) * sp, 0.060, 0.066), k=0.004)   # Aermel ist hohl
    fe.nur(lambda X, Y, Z: 0.893 - Y, k=0.004)                                                                   # Saum
    innen = profil([(y, cx, cz, a - 0.016, b - 0.016) for y, cx, cz, a, b in SHIRT_P[:3]], 0.02)
    fe.weg(lambda X, Y, Z: np.maximum(innen(X, Y, Z), Y - 1.0), k=0.004)                                        # unten hohl
    fe.weg(kegel((0, 1.40, -0.016), (0, 1.52, -0.004), 0.060, 0.066), k=0.01)                                  # Halsloch
    kragen = rx(0.30)
    fe.dazu(ring((0, 1.452, -0.010), 0.066, 0.0095, kragen), k=0.004)
    netz = fe.netz(7500, glatt=1).faerbe(SHIRT)

    tinte = []
    # Kragennaht
    pts = []
    for a in np.linspace(0, 2 * np.pi, 48, endpoint=False):
        lok = kragen @ np.array([np.sin(a) * 0.082, -0.004, np.cos(a) * 0.082], F) + np.array([0, 1.452, -0.010], F)
        pts.append(lok)
    p = fe.auf(np.array(pts, F), 10)
    tinte.append(linie(fe, np.concatenate([p, p[:2]]), 0.0022, glatt=1, spitz=(0, 0), hoch=0.5))
    # Aermelnaht
    for s in (-1, 1):
        sp = np.array([s, 1, 1], F)
        u = norm(np.cross(ARM_R, (0, 0, 1)))
        w = np.cross(ARM_R, u)
        mit = SCHULTER + ARM_R * 0.172
        st = [mit + (np.cos(a) * u + np.sin(a) * w) * 0.2 for a in np.linspace(0, 2 * np.pi, 40, endpoint=False)]
        p = treffer(fe, np.array(st, F) * sp, np.tile(mit * sp, (40, 1)))
        tinte.append(linie(fe, np.concatenate([p, p[:2]]), 0.002, glatt=1, spitz=(0, 0), hoch=0.5))
        # zwei Falten von der Achsel in den Bauch
        for (x0, y0, x1, y1, x2, y2), b in [((0.165, 1.30, 0.120, 1.22, 0.090, 1.12), 0.0030), ((0.180, 1.22, 0.150, 1.12, 0.135, 1.02), 0.0026)]:
            xy = np.array([[s * x0, y0], [s * x1, y1], [s * x2, y2]], F)
            tinte.append(linie(fe, von_vorn(fe, xy), b, spitz=(0.35, 0.5), hoch=0.5))
    return netz, Netz.zusammen(tinte)


def hand_rahmen():
    u = norm((0.30, -0.92, 0.24))                       # Finger zeigen nach unten aussen
    w = np.array([-0.86, -0.28, -0.30], F)             # Handflaeche zum Koerper
    w = norm(w - u * (w @ u))
    v = np.cross(w, u)                                  # Daumenseite (nach vorn)
    return np.column_stack([u, v, w]).astype(F)


def baue_arm():
    """Linker Arm (x > 0) mit Hand; der rechte ist das Spiegelbild."""
    fa = Feld(np.minimum(SCHULTER, GELENK) - 0.07, np.maximum(SCHULTER, GELENK) + 0.07, 0.0025)
    fa.dazu(kegel(SCHULTER + ARM_R * 0.03, ELLE, 0.041, 0.035))
    fa.dazu(kegel(ELLE, GELENK, 0.0365, 0.0275), k=0.018)
    fa.dazu(kugel(ELLE - ARM_R * 0.004 + np.array([0.004, 0, -0.012], F), 0.030), k=0.02)
    arm = fa.netz(1300, glatt=1).faerbe(HAUT)

    M = hand_rahmen()
    c = GELENK
    r = 0.0122
    finger = []
    for b0, L, spreiz, kruemm in [(0.0375, 0.090, 8, 0), (0.0125, 0.100, 2.5, 3), (-0.0125, 0.092, -3, 7), (-0.0375, 0.074, -10, 12)]:
        p = np.array([0.104, b0, 0.0], F)
        glieder = []
        sa = np.radians(spreiz)
        for anteil, grad, r0, r1 in [(0.44, 12 + kruemm, r, r * 0.97), (0.31, 34 + kruemm * 1.5, r * 0.97, r * 0.93), (0.25, 58 + kruemm * 2, r * 0.93, r * 0.86)]:
            ka = np.radians(grad)
            d = np.array([np.cos(ka) * np.cos(sa), np.cos(ka) * np.sin(sa), np.sin(ka)], F)
            q = p + d * L * anteil
            glieder.append(kegel(p, q, r0, r1))
            p = q
        finger.append(vereint(*glieder, k=0.003))
    d1, d2 = norm((0.74, 0.60, 0.30)), norm((0.92, 0.26, 0.30))
    p0 = np.array([0.030, 0.046, 0.006], F)
    p1 = p0 + d1 * 0.052
    daumen = vereint(kegel(p0, p1, 0.0165, 0.0148), kegel(p1, p1 + d2 * 0.044, 0.0148, 0.0125), k=0.004)
    hand_f = vereint(
        vereint(kasten((0.060, 0.0, 0.0), (0.050, 0.051, 0.021), 0.019), kegel((-0.035, 0, 0), (0.025, 0, 0), 0.0275, 0.031), k=0.014),
        vereint(*finger, k=0.0),
        k=0.009)
    hand_f = vereint(hand_f, daumen, k=0.012)
    HG = 1.12                                          # grosse Haende
    ecken = np.array([[a, b, cc] for a in (-0.07, 0.23) for b in (-0.08, 0.13) for cc in (-0.05, 0.11)], F) * HG @ M.T + c
    fh = Feld(ecken.min(0), ecken.max(0), 0.0013)
    fh.dazu(gedreht(skaliert(hand_f, HG), M, c))
    hand = fh.netz(5200, glatt=1).faerbe(HAUT)
    hand.kontur(lambda v: 1.0 - 0.38 * np.clip((((v - c) @ M)[:, 0] / HG - 0.07) / 0.04, 0, 1))
    return Netz.zusammen([arm, hand])


# ====================================================================== Hose
BEIN_P = [  # y, cx (|x|), cz, rx, rz
    (0.035, 0.188, 0.014, 0.132, 0.130), (0.20, 0.178, 0.012, 0.128, 0.128), (0.45, 0.150, 0.012, 0.118, 0.124),
    (0.62, 0.132, 0.006, 0.120, 0.128), (0.80, 0.112, 0.0, 0.122, 0.132), (0.93, 0.092, -0.004, 0.102, 0.122)]


def baue_hose():
    fe = Feld((-0.40, 0.0, -0.24), (0.40, 1.02, 0.24), 0.003)
    bein = profil(BEIN_P, 0.02)
    fe.dazu(lambda X, Y, Z: bein(np.abs(X), Y, Z))
    fe.dazu(ei((0, 0.86, -0.006), (0.192, 0.175, 0.140)), k=0.05)

    def falten(X, Y, Z):
        sx = np.where(X >= 0, 1.0, -1.0).astype(F)
        cx, cz = bein.mitte(np.clip(Y, 0.035, 0.93))
        th = np.arctan2(Z - cz, np.abs(X) - cx)
        stapel = 0.0125 * np.clip((0.50 - Y) / 0.36, 0, 1) ** 1.2
        ph1 = 2 * np.pi * Y / 0.078 + 1.4 * np.sin(th + 0.6 + 1.3 * sx) + 0.9 * np.sin(2 * th + 1.0 - 0.8 * sx)
        knie = 0.007 * np.exp(-((Y - 0.56) / 0.17) ** 2)
        ph2 = 2 * np.pi * Y / 0.18 + 2.0 * th + 0.8 + 2.1 * sx
        weit = 0.006 * np.sin(8 * Y + 2 * th + sx)
        return stapel * (np.abs(np.sin(ph1 / 2)) - 0.55) + knie * (np.abs(np.sin(ph2 / 2)) - 0.5) + weit

    fe.schieb(falten)
    fe.nur(lambda X, Y, Z: Y - 0.985, k=0.012)                                  # Bund
    fe.nur(lambda X, Y, Z: (0.070 + 0.45 * (Z - 0.03)) - Y, k=0.006)            # Saum: vorn hoeher, hinten bis zum Boden
    fe.nur(lambda X, Y, Z: 0.012 - Y, k=0.004)
    innen = profil([(y, cx, cz, a - 0.02, b - 0.02) for y, cx, cz, a, b in BEIN_P[:3]], 0.02)
    fe.weg(lambda X, Y, Z: np.maximum(innen(np.abs(X), Y, Z), Y - 0.30), k=0.004)   # Hosenbein unten hohl
    netz = fe.netz(9500, glatt=1).faerbe(JEANS)

    tinte = []
    # Faltentaeler im Stapel ueber den Schuhen
    for sx in (-1.0, 1.0):
        for nr, (t0, t1) in zip(range(2, 6), [(-0.7, 2.1), (0.2, 2.5), (-1.3, 1.6), (0.6, 2.4)]):
            st, zi = [], []
            for th in np.linspace(t0, t1, 30):
                y = 0.078 * (nr - (1.4 * np.sin(th + 0.6 + 1.3 * sx) + 0.9 * np.sin(2 * th + 1.0 - 0.8 * sx)) / (2 * np.pi))
                cx, cz = bein.mitte(y)
                st.append([sx * (cx + np.cos(th) * 0.17), y, cz + np.sin(th) * 0.17])
                zi.append([sx * cx, y, cz])
            p = treffer(fe, np.array(st, F), np.array(zi, F))
            tinte.append(linie(fe, p, 0.0032, spitz=(0.3, 0.4), hoch=0.5))
        # schraege Falte am Knie
        st, zi = [], []
        nr = round(0.56 / 0.18 + (2.0 * 1.0 + 0.8 + 2.1 * sx) / (2 * np.pi))
        for th in np.linspace(-0.5, 2.0, 26):
            y = 0.18 * (nr - (2.0 * th + 0.8 + 2.1 * sx) / (2 * np.pi))
            cx, cz = bein.mitte(y)
            st.append([sx * (cx + np.cos(th) * 0.16), y, cz + np.sin(th) * 0.16])
            zi.append([sx * cx, y, cz])
        p = treffer(fe, np.array(st, F), np.array(zi, F))
        tinte.append(linie(fe, p, 0.0028, spitz=(0.35, 0.45), hoch=0.5))
        # Gesaesstasche
        eck = np.array([[0.035, 0.875], [0.150, 0.885], [0.156, 0.790], [0.098, 0.748], [0.040, 0.782], [0.035, 0.875]], F)
        eck = np.concatenate([np.linspace(eck[i], eck[i + 1], 6, endpoint=False) for i in range(5)] + [eck[-1:]])
        st = np.column_stack([eck[:, 0] * sx, eck[:, 1], np.full(len(eck), -0.4, F)])
        zi = np.column_stack([eck[:, 0] * sx, eck[:, 1], np.full(len(eck), 0.0, F)])
        p = treffer(fe, st, zi)
        tinte.append(linie(fe, p, 0.0020, glatt=0, spitz=(0, 0), hoch=0.5))
        # Seitennaht
        st = [[sx * 0.5, y, 0.0] for y in np.linspace(0.90, 0.50, 20)]
        zi = [[sx * bein.mitte(y)[0], y, 0.0] for y in np.linspace(0.90, 0.50, 20)]
        p = treffer(fe, np.array(st, F), np.array(zi, F))
        tinte.append(linie(fe, p, 0.0016, spitz=(0.2, 0.6), hoch=0.5))
    # Hosenschlitz
    xy = np.array([[0.004, 0.94], [0.006, 0.86], [0.004, 0.78], [0.0, 0.715]], F)
    tinte.append(linie(fe, von_vorn(fe, xy), 0.0022, spitz=(0.1, 0.4), hoch=0.5))
    return netz, Netz.zusammen(tinte)


# ====================================================================== Schuhe
FERSE, BALLEN = np.array([0.0, -0.078], F), np.array([0.004, 0.135], F)
FERSE_R, BALLEN_R = 0.063, 0.083
SOHLE_H = 0.056


def baue_schuh():
    """Linker Schuh im eigenen Rahmen: Knoechel ueber dem Ursprung, Spitze nach +z."""
    fe = Feld((-0.11, 0.0, -0.16), (0.11, 0.27, 0.24), 0.002)

    def umriss(X, Z, weit=0.0):
        ba = BALLEN - FERSE
        t = np.clip(((X - FERSE[0]) * ba[0] + (Z - FERSE[1]) * ba[1]) / (ba @ ba), 0, 1)
        return np.sqrt((X - FERSE[0] - t * ba[0]) ** 2 + (Z - FERSE[1] - t * ba[1]) ** 2) - (FERSE_R + (BALLEN_R - FERSE_R) * t) - weit

    def sohle(X, Y, Z):
        h = SOHLE_H + 0.026 * np.clip((Z - 0.125) / 0.07, 0, 1) ** 2 * (3 - 2 * np.clip((Z - 0.125) / 0.07, 0, 1))   # Stossleiste an der Spitze
        return smax(umriss(X, Z), np.abs(Y - h / 2) - h / 2, 0.012)

    ober = vereint(
        ei((0.003, 0.088, 0.128), (0.071, 0.052, 0.086)),                       # Zehenkappe, dick gepolstert
        kegel((0.002, 0.100, 0.105), (0.0, 0.128, -0.035), 0.066, 0.064),       # Mittelfuss
        ei((0.0, 0.118, -0.074), (0.058, 0.074, 0.057)),                        # Ferse
        ei((0.0, 0.172, -0.045), (0.064, 0.034, 0.070)),                        # Polsterkragen
        gedreht(ei((0, 0, 0), (0.043, 0.050, 0.024)), rx(-0.5), (0, 0.196, 0.022)),   # dicke Zunge
        k=0.022)

    def obermat(X, Y, Z):
        return smax(smax(ober(X, Y, Z), umriss(X, Z, -0.007), 0.012), SOHLE_H - 0.01 - Y, 0.004)

    fe.dazu(sohle)
    fe.dazu(obermat, k=0.0)
    netz = fe.netz(4200, glatt=1)

    def farbe(v):
        X, Y, Z = v[:, 0], v[:, 1], v[:, 2]
        ist_sohle = sohle(X, Y, Z) < obermat(X, Y, Z) + 0.0006
        return np.where(ist_sohle[:, None], np.array(SOHLE, F), np.array(SCHUH, F))

    netz.faerbe(farbe)

    tinte, baender = [], []

    def rund_um(y, weite):
        st, zi = [], []
        for a in np.linspace(0, 2 * np.pi, 72, endpoint=False):
            s = np.array([np.cos(a) * 0.3, y, 0.03 + np.sin(a) * 0.45], F)
            ba = BALLEN - FERSE
            t = np.clip(((s[0] - FERSE[0]) * ba[0] + (s[2] - FERSE[1]) * ba[1]) / (ba @ ba), 0, 1)
            st.append(s)
            zi.append([FERSE[0] + t * ba[0], y, FERSE[1] + t * ba[1]])
        p = treffer(fe, np.array(st, F), np.array(zi, F))
        return linie(fe, np.concatenate([p, p[:2]]), weite, glatt=1, spitz=(0, 0), hoch=0.5)

    def hoehe(z):
        t = np.clip((z - 0.125) / 0.07, 0, 1)
        return SOHLE_H + 0.026 * t * t * (3 - 2 * t)

    def kante():
        st, zi = [], []
        ba = BALLEN - FERSE
        for a in np.linspace(0, 2 * np.pi, 72, endpoint=False):
            s = np.array([np.cos(a) * 0.3, 0.0, 0.03 + np.sin(a) * 0.45], F)
            t = np.clip(((s[0] - FERSE[0]) * ba[0] + (s[2] - FERSE[1]) * ba[1]) / (ba @ ba), 0, 1)
            m = np.array([FERSE[0] + t * ba[0], 0.0, FERSE[1] + t * ba[1]], F)
            y = SOHLE_H + 0.003
            for _ in range(3):
                h = fe.strahl(s + [0, y, 0], m + [0, y, 0])
                if h is None:
                    break
                y = hoehe(h[2]) + 0.003
            if h is not None:
                st.append(h)
        p = np.array(st, F)
        return linie(fe, np.concatenate([p, p[:2]]), 0.0026, glatt=1, spitz=(0, 0), hoch=0.5)

    tinte.append(kante())                                   # Kante zwischen Sohle und Schaft
    tinte.append(rund_um(SOHLE_H * 0.5, 0.0016))            # Zierlinie in der Sohle

    def von_oben(xz):
        xz = np.asarray(xz, F)
        st = np.column_stack([xz[:, 0], np.full(len(xz), 0.4, F), xz[:, 1]])
        zi = np.column_stack([xz[:, 0], np.full(len(xz), 0.0, F), xz[:, 1]])
        return treffer(fe, st, zi)

    # Naht der Zehenkappe und Kanten der Schnuerleiste
    tinte.append(linie(fe, von_oben([[-0.066, 0.100], [-0.045, 0.142], [0.0, 0.158], [0.048, 0.142], [0.070, 0.100]]), 0.0022, spitz=(0.25, 0.25), hoch=0.5))
    for s in (-1, 1):
        tinte.append(linie(fe, von_oben([[s * 0.036, 0.118], [s * 0.040, 0.06], [s * 0.042, 0.0]]), 0.0018, spitz=(0.2, 0.3), hoch=0.5))
    # Schnuersenkel: dicke weisse Baender, ueber Kreuz
    for i, z in enumerate([0.052, 0.078, 0.104, 0.130]):
        dz = 0.011 * (1 if i % 2 else -1)
        xz = [[x, z + dz * x / 0.034] for x in np.linspace(-0.034, 0.034, 9)]
        p = von_oben(xz)
        if len(p) > 2:
            p = fe.auf(p, 4)
            baender.append(strich(p, fe.gefaelle(p), 0.0066, spitz=(0.08, 0.08), hoch=0.75, heben=0.0035, ende=0.75).faerbe(BAND).kontur(0.45))
    return netz, Netz.zusammen(tinte), Netz.zusammen(baender)


# ====================================================================== Zusammenbau
def main():
    ziel = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("nur=") else "/tmp/puppe.glb"
    nur = next((a[4:].split(",") for a in sys.argv[1:] if a.startswith("nur=")), None)
    will = lambda n: nur is None or n in nur
    teile, marken = [], {}

    if will("Kopf") or will("Bart"):
        fk, kopf, kopf_t = baue_kopf()
        log("Kopf", len(kopf.f))
        weiss, flach = baue_augen()
        if will("Kopf"):
            teile.append(("Kopf", {"Farbe": kopf_welt(kopf), "Tinte": kopf_welt(kopf_t)}, {"kontur": 1.0, "glanz": 0.8}))
            teile.append(("Augen", {"Farbe": kopf_welt(weiss), "Flach": kopf_welt(flach)}, {"kontur": 0.0, "glanz": 0.0}))
        if will("Bart"):
            bart = baue_bart(fk)
            log("Bart", len(bart.f))
            teile.append(("Bart", {"Farbe": kopf_welt(bart)}, {"kontur": 0.4, "glanz": 0.0}))
    if will("Haare"):
        haare = baue_haare()
        log("Haare", len(haare.f))
        teile.append(("Haare", {"Farbe": kopf_welt(haare)}, {"kontur": 0.9, "glanz": 0.3}))
    if will("Muetze"):
        muetze, muetze_t = baue_muetze()
        log("Muetze", len(muetze.f))
        teile.append(("Muetze", {"Farbe": kopf_welt(muetze), "Tinte": kopf_welt(muetze_t)}, {"kontur": 1.0, "glanz": 0.6}))
    if will("Shirt"):
        shirt, shirt_t = baue_shirt()
        log("Shirt", len(shirt.f))
        teile.append(("Shirt", {"Farbe": shirt, "Tinte": shirt_t}, {"kontur": 1.0, "glanz": 0.0}))
    if will("Arme"):
        arm = baue_arm()
        log("Arm", len(arm.f))
        teile.append(("Arm_L", {"Farbe": arm}, {"kontur": 0.9, "glanz": 0.85}))
        teile.append(("Arm_R", {"Farbe": arm.gespiegelt()}, {"kontur": 0.9, "glanz": 0.85}))
    if will("Hose"):
        hose, hose_t = baue_hose()
        log("Hose", len(hose.f))
        teile.append(("Hose", {"Farbe": hose, "Tinte": hose_t}, {"kontur": 1.0, "glanz": 0.9}))
    if will("Schuhe"):
        schuh, schuh_t, baender = baue_schuh()
        log("Schuh", len(schuh.f))
        M = ry(np.radians(14))
        t = np.array([0.190, 0.0, 0.090], F)
        for name, sp in (("Schuh_L", False), ("Schuh_R", True)):
            netze = {}
            for mat, m in (("Farbe", Netz.zusammen([schuh, baender])), ("Tinte", schuh_t)):
                m = m.bewegt(M, t, s=1.15)
                netze[mat] = m.gespiegelt() if sp else m
            teile.append((name, netze, {"kontur": 0.95, "glanz": 0.8}))
    marken = {"Funke_1": (-0.115, 1.90, 0.12), "Funke_2": (-0.25, 0.17, 0.38), "Funke_3": (0.23, 0.62, 0.17)}
    teile = [(name, {mat: (None if m is None else m.bewegt(s=GROESSE)) for mat, m in netze.items()}, ex) for name, netze, ex in teile]
    marken = {k: tuple(np.array(v) * GROESSE) for k, v in marken.items()}
    n = schreibe_glb(ziel, teile, "Mann", marken)
    lo = np.min([m.v.min(0) for _, ne, _ in teile for m in ne.values() if m is not None], 0)
    hi = np.max([m.v.max(0) for _, ne, _ in teile for m in ne.values() if m is not None], 0)
    log(f"{ziel}: {n} Dreiecke, Masse {np.round(hi - lo, 3)}, von {np.round(lo, 3)} bis {np.round(hi, 3)}")


if __name__ == "__main__":
    main()
