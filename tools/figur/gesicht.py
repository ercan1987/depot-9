"""Das Gesicht des Mannes, gemalt nach dem Concept Art (Bild A2), direkt auf dem Kopf.

Nichts kommt aus einer Zeichnung: Augen, Brauen, Mund, Bart und Haaransatz sind Formen aus Massen, die am Concept Art
abgelesen sind. Das Vorbild zeigt den Kopf im Halbprofil; hier steht dasselbe Gesicht von vorne:

- grosse, halb geschlossene Augen mit dickem Oberlid und Schwung nach aussen, schwarze Pupillen mit Glanzpunkt,
  der Blick geht zur Seite (zu seiner Linken, im Bild nach rechts);
- kraeftige Brauen, die zur Nase hin abfallen; die rechte (im Bild links) sitzt tief auf dem Auge, die linke ist gehoben;
- ein breites, schiefes Grinsen, das im Bild links weit in die Wange hochzieht, mit Gruebchen am Mundwinkel;
- Bart als dunkler Rand am Kiefer entlang, Stoppeln am Kinn, ein Fleck unter der Unterlippe;
- Haarstraehnen, die unter dem Muetzenrand in die Stirn fallen, Haaransatz an den Schlaefen.

x zaehlt wie in der Form: plus ist seine linke Seite, im Bild von vorne also rechts. Alle Masse in Metern.
Die Zeichnung von vorne haengt an x und y und liegt nur auf der Vorderseite; Bart, Haaransatz und Licht haengen
an der Form (Ort und Neigung der Flaeche) und laufen deshalb sauber um den Kopf herum.
Schnelle Ansicht ohne Textur und Browser: gesicht_probe.py.
"""
import numpy as np

import form
from malen import F, FARBEN, TINTE, WEISS, mische, rauschen, stufe, ton

AUGE_Y, AUGE_X, AUGE_A = 1.6015, 0.0475, 0.0260        # Hoehe, Abstand von der Mitte, halbe Breite der Augen
LID_OBEN, LID_UNTEN = 0.0074, 0.0150                    # so weit reichen die Lider ueber und unter die Augenmitte
BLICK = (0.0062, -0.0018)                               # so weit sitzen die Pupillen neben der Augenmitte
PUPILLE = 0.0116
LICHT = np.array((-0.40, 0.58, 0.71), F) / np.linalg.norm((-0.40, 0.58, 0.71))    # von oben, etwas von seiner Rechten
BART = np.array((52, 32, 16), F)
STOPPELGRUND = np.array((204, 160, 106), F)             # im Vorbild ist die Bartzone heller und matter als die Haut
AUGENWEISS = np.array((250, 248, 240), F)
#        innen ................................................................ aussen   (x, y, halbe Dicke)
BRAUE_TIEF = [(0.0095, 1.6085, 0.0034), (0.0260, 1.6150, 0.0066), (0.0470, 1.6212, 0.0068), (0.0660, 1.6235, 0.0046), (0.0810, 1.6200, 0.0010)]
BRAUE_HOCH = [(0.0115, 1.6150, 0.0032), (0.0275, 1.6250, 0.0062), (0.0480, 1.6325, 0.0064), (0.0670, 1.6335, 0.0043), (0.0820, 1.6285, 0.0010)]
MUND = [(-0.0565, 1.5690, 0.0006), (-0.0500, 1.5580, 0.0018), (-0.0350, 1.5465, 0.0025), (-0.0160, 1.5390, 0.0027),
        (0.0040, 1.5360, 0.0026), (0.0220, 1.5378, 0.0021), (0.0350, 1.5428, 0.0015), (0.0430, 1.5482, 0.0005)]
GRUEBCHEN = [(-0.0615, 1.5632, 0.0004), (-0.0584, 1.5688, 0.0014), (-0.0572, 1.5756, 0.0004)]
UNTERLIPPE = [(-0.0080, 1.5272, 0.0004), (0.0040, 1.5256, 0.0012), (0.0170, 1.5272, 0.0004)]
FLECK = [(0.0035, 1.5185, 0.0034), (0.0035, 1.5150, 0.0022), (0.0035, 1.5105, 0.0004)]            # Baertchen unter der Lippe
NASE_UNTEN = [(-0.0128, 1.5630, 0.0004), (-0.0118, 1.5578, 0.0011), (-0.0052, 1.5547, 0.0013), (0.0, 1.5540, 0.0012),
              (0.0052, 1.5547, 0.0013), (0.0118, 1.5578, 0.0011), (0.0128, 1.5630, 0.0004)]
#           Ansatz x, halbe Breite am Muetzenrand, Spitze x, Spitze y
STRAEHNEN = [(0.0150, 0.0085, -0.0010, 1.6240), (0.0300, 0.0060, 0.0200, 1.6330), (0.0530, 0.0060, 0.0470, 1.6385), (-0.0080, 0.0050, -0.0150, 1.6345),
             (-0.0270, 0.0075, -0.0390, 1.6325), (-0.0500, 0.0055, -0.0580, 1.6385), (0.0720, 0.0070, 0.0800, 1.6340), (-0.0720, 0.0070, -0.0810, 1.6330)]
MUETZENRAND = 1.650
_G = np.array(form.GESICHT_P)[:7]                        # Umriss des Unterkiefers aus der Form: von vorne (Breite) und von der Seite (hintere Kante)
KIEFER_X = (np.concatenate([[0.0], _G[:, 3]]), np.concatenate([[_G[0, 0]], _G[:, 0]]))
KIEFER_Z = (np.concatenate([(_G[:5, 2] - _G[:5, 4])[::-1], [0.110]]), np.concatenate([_G[:5, 0][::-1], [_G[0, 0]]]))


def kurve(punkte, je=8):
    """Weiche Kurve durch die Punkte (Catmull-Rom) als dichte Punktfolge."""
    K = np.asarray(punkte, np.float64)
    K = np.vstack([2 * K[0] - K[1], K, 2 * K[-1] - K[-2]])
    t = np.linspace(0, 1, je, endpoint=False)[:, None]
    aus = [0.5 * (2 * K[i] + (K[i + 1] - K[i - 1]) * t + (2 * K[i - 1] - 5 * K[i] + 4 * K[i + 1] - K[i + 2]) * t * t
                  + (3 * K[i] - K[i - 1] - 3 * K[i + 1] + K[i + 2]) * t ** 3) for i in range(1, len(K) - 2)]
    return np.vstack(aus + [K[-2][None]])


def strich(x, y, punkte, weich=0.00032, je=8):
    """Deckung 0..1 eines Pinselstrichs entlang der Kurve durch die Punkte (x, y, halbe Dicke)."""
    K = kurve(punkte, je)
    aus = np.zeros(len(x), F)
    rand = K[:, 2].max() + 3 * weich
    nah = np.flatnonzero((x > K[:, 0].min() - rand) & (x < K[:, 0].max() + rand) & (y > K[:, 1].min() - rand) & (y < K[:, 1].max() + rand))
    if not len(nah):
        return aus
    px, py = x[nah].astype(np.float64), y[nah].astype(np.float64)
    d = np.full(len(nah), 1e9)
    for a, b in zip(K[:-1], K[1:]):
        vx, vy = b[0] - a[0], b[1] - a[1]
        t = np.clip(((px - a[0]) * vx + (py - a[1]) * vy) / (vx * vx + vy * vy + 1e-18), 0, 1)
        d = np.minimum(d, np.hypot(px - a[0] - t * vx, py - a[1] - t * vy) - (a[2] + t * (b[2] - a[2])))
    aus[nah] = 1 - stufe(d, 0.0, weich)
    return aus


def scheibe(x, y, mx, my, r, weich=0.00032):
    return 1 - stufe(np.hypot(x - mx, y - my), r, weich)


def fleck(x, y, mx, my, rx, ry):
    return np.exp(-(((x - mx) / rx) ** 2 + ((y - my) / ry) ** 2))


def gespiegelt(punkte, s):
    return [(s * x, y, w) for x, y, w in punkte]


def lider(x, s, auf):
    """Ein Auge (s = +1 seine linke, -1 seine rechte Seite): u von -1 (Nase) bis +1 (aussen), obere und untere Lidkante."""
    u = s * (x - s * AUGE_X) / AUGE_A
    uu = np.clip(np.abs(u), 0, 1)
    mitte = AUGE_Y + 0.0014 * np.clip(u, -1.4, 1.4)                         # aussen etwas hoeher
    oben = mitte + auf * (LID_OBEN + 0.0030 * np.clip(u, -1, 1)) * np.sqrt(1 - uu ** 5)   # schweres Lid: flach, faellt zur Nase
    unten = mitte - LID_UNTEN * (1 - uu ** 2) ** 0.8
    return u, oben, unten


def male_kopf(P, N, ao, woelb, z):
    """Farbe je Punkt des Kopfes. ao: Anteil freier Himmel, woelb: Woelbung (-1..1), z: Zufall je Punkt (Koernung)."""
    X, Y, Z = (np.ascontiguousarray(P[:, i], F) for i in range(3))
    N = N.astype(F)
    grob, haarig = rauschen(P, 0.05, 11), rauschen(P, (0.0009, 0.0038, 0.0009), 71)
    vorn = (stufe(N[:, 2], 0.22, 0.14) * stufe(Z, 0.035, 0.015)).astype(F)          # nur hier liegt die Zeichnung von vorne
    nase = (stufe(Z, 0.1075, 0.0025) * (1 - stufe(np.abs(X), 0.024, 0.004)) * stufe(Y, 1.549, 0.003) * (1 - stufe(Y, 1.612, 0.006))).astype(F)

    # ---------------------------------------------------------------- Haut: Licht von oben links, Schatten unter der Muetze
    hell = 0.57 + 0.36 * (N @ LICHT - 0.71) + 1.05 * (ao - 0.90) + 0.10 * woelb + 0.10 * (grob - 0.5)
    hell -= 0.20 * stufe(Y, 1.632, 0.010) * vorn                                    # Schlagschatten der Muetze auf der Stirn
    hell += vorn * (0.24 * fleck(X, Y, -0.060, 1.577, 0.019, 0.015) + 0.14 * fleck(X, Y, 0.062, 1.575, 0.014, 0.012))   # Wangen
    hell += 0.26 * nase * stufe(N[:, 2], 0.72, 0.12) * fleck(X, Y, -0.002, 1.5700, 0.010, 0.008)                        # Nasenspitze
    hell -= 0.20 * nase * stufe(N[:, 0], 0.42, 0.14)                                # Nasenflanke im Schatten
    hell -= 0.16 * vorn * fleck(X, Y, 0.004, 1.5245, 0.020, 0.0045)                 # unter der Unterlippe
    hell -= 0.10 * (1 - stufe(Y, 1.462, 0.012))                                     # Hals im Schatten des Kinns
    c = ton("haut", hell.astype(F), z, koernung=0.09, breite=0.036)
    c = mische(c, TINTE, 0.8 * stufe(-woelb, 0.55, 0.15) * (1 - vorn))              # Tinte in tiefen Mulden, nur abseits des Gesichts (Ohr)
    tief, schatten = np.array(FARBEN["haut"][0], F), np.array(FARBEN["haut"][1], F)

    # ---------------------------------------------------------------- Nase: Unterseite im Schatten, Linie unter der Spitze
    c = mische(c, schatten, 0.80 * nase * stufe(-N[:, 1], 0.40, 0.14))
    c = mische(c, TINTE, vorn * strich(X, Y, NASE_UNTEN))

    # ---------------------------------------------------------------- Bart: dunkler Rand am Kiefer, Stoppeln am Kinn
    kante = np.interp(Z, *KIEFER_Z).astype(F)                                       # Unterkante des Kiefers an dieser Stelle
    ueber = Y - kante
    umriss = Y - np.interp(np.abs(X), *KIEFER_X).astype(F)                          # Abstand zum Umriss, von vorne gesehen
    kopfteil = stufe(ueber, -0.007, 0.004) * stufe(Z, -0.046, 0.008) * (1 - stufe(Y, 1.560, 0.012))   # nicht am Hals, nicht hinterm Ohr
    seite = (1 - stufe(N[:, 2], 0.44, 0.14)) * (1 - stufe(ueber, 0.017, 0.007))
    rand = 1 - stufe(umriss, 0.0095, 0.0060)
    kinn = (1 - stufe(Y, 1.4960, 0.0070)) * (1 - stufe(np.abs(X), 0.040, 0.012)) * stufe(Z, 0.02, 0.02)
    bart = np.clip(np.maximum(np.maximum(seite, rand), 0.55 * kinn) * kopfteil, 0, 1)
    c = mische(c, STOPPELGRUND, 0.62 * stufe(bart, 0.25, 0.22))                     # matte, hellere Bartzone
    c = mische(c, BART, 0.90 * stufe(haarig, 0.70 - 0.30 * bart, 0.035) * stufe(bart, 0.12, 0.08))   # kurze braune Striche
    zacken = 0.0085 * (haarig - 0.5)                                                # der schwarze Rand franst nach oben aus
    saum = np.maximum(1 - stufe(umriss, 0.0042 + zacken, 0.0010), (1 - stufe(N[:, 2], 0.40, 0.12)) * (1 - stufe(ueber, 0.0075 + 1.4 * zacken, 0.0012)))
    c = mische(c, TINTE, 0.96 * saum * kopfteil)
    c = mische(c, TINTE, vorn * strich(X, Y, FLECK))

    # ---------------------------------------------------------------- Mund: schiefes Grinsen
    c = mische(c, schatten, 0.9 * vorn * strich(X, Y, UNTERLIPPE, weich=0.0006))    # Unterlippe nur als weicher Schatten
    c = mische(c, TINTE, vorn * np.maximum(strich(X, Y, MUND), strich(X, Y, GRUEBCHEN)))

    # ---------------------------------------------------------------- Augen
    for s, auf in ((-1, 0.86), (1, 1.0)):                                           # seine rechte Seite kneift etwas mehr
        u, oben, unten = lider(X, s, auf)
        innen = (np.abs(u) < 1) * stufe(oben - Y, 0.0, 0.0004) * stufe(Y - unten, 0.0, 0.0004) * vorn
        c = mische(c, schatten, 0.55 * vorn * (np.abs(u) < 1.15) * stufe(Y, AUGE_Y, 0.004) * (1 - stufe(Y - oben, 0.0075, 0.003)) * (1 - innen))  # Lidschatten
        weiss = AUGENWEISS * (1 - 0.13 * (1 - stufe(oben - Y, 0.0030, 0.0016)))[:, None]   # Schatten des Lids auf dem Augapfel
        c = c + (weiss - c) * innen[:, None]
        mx, my = s * AUGE_X + BLICK[0], AUGE_Y + BLICK[1]
        c = mische(c, TINTE, innen * scheibe(X, Y, mx, my, PUPILLE))
        c = mische(c, WEISS, innen * np.maximum(scheibe(X, Y, mx - 0.0042, my + 0.0030, 0.0030), scheibe(X, Y, mx + 0.0040, my - 0.0044, 0.0013)))
        us = np.linspace(-1.0, 1.0, 9)
        xs = s * (AUGE_X + us * AUGE_A)
        _, ob, un = lider(xs, s, auf)
        dick = 0.0011 + 0.0022 * stufe(us, -0.45, 0.50)
        lid = [(x, y + 0.0004, w) for x, y, w in zip(xs, ob, dick)]
        lid += [(s * (AUGE_X + 1.17 * AUGE_A), ob[-1] + 0.0038, 0.0019), (s * (AUGE_X + 1.33 * AUGE_A), ob[-1] + 0.0080, 0.0003)]   # Schwung nach aussen
        unterlid = [(x, y - 0.0002, 0.0005 + 0.0006 * stufe(q, 0.55, 0.40)) for x, y, q in zip(xs[1:], un[1:], us[1:])]
        c = mische(c, TINTE, vorn * np.maximum(strich(X, Y, lid), strich(X, Y, unterlid)))

    # ---------------------------------------------------------------- Brauen
    c = mische(c, TINTE, vorn * np.maximum(strich(X, Y, gespiegelt(BRAUE_TIEF, -1)), strich(X, Y, gespiegelt(BRAUE_HOCH, 1))))

    # ---------------------------------------------------------------- Haare: Straehnen in der Stirn, Ansatz an den Schlaefen
    haar = ton("haar", (0.42 + 0.5 * (grob - 0.5) + 0.2 * (haarig - 0.5)).astype(F), z)
    deck = np.zeros(len(X), F)
    for xa, breit, xs_, ys_ in STRAEHNEN:
        t = np.clip((Y - ys_) / (MUETZENRAND - ys_), 0, 1.3)
        mitte = xs_ + (xa - xs_) * t ** 0.75
        deck = np.maximum(deck, (1 - stufe(np.abs(X - mitte), breit * t ** 0.65, 0.0004)) * (Y > ys_))
    deck = np.maximum(deck * vorn, stufe(Y, MUETZENRAND + 0.004, 0.003))             # ueber dem Muetzenrand ist alles Haar
    ansatz = np.interp(Y, [1.50, 1.555, 1.575, 1.60, 1.64, 1.67], [-0.062, -0.052, 0.008, 0.020, 0.040, 0.052]).astype(F)
    ohr = (np.abs(X) > 0.1040) * (Y > 1.540) * (Y < 1.618) * (Z < 0.004)
    hinten = (1 - stufe(Z, ansatz + 0.010 * (rauschen(P, (0.004, 0.012, 0.004), 31) - 0.5), 0.0015)) * stufe(Y, 1.497, 0.004) * (1 - ohr)
    return mische(c, haar, np.maximum(deck, hinten))
