"""Schnelle Ansicht des gemalten Gesichts, ohne Textur und ohne Browser.

Der Kopf wird mit raster.py gezeichnet; fuer jeden Bildpunkt des Kopfes wird der Ort auf der Form bestimmt und dort
gesicht.male_kopf ausgewertet (dieselbe Funktion, die spaeter die Textur malt). Haare, Muetze und Shirt sind einfarbig,
die Kontur ist aus Tiefenspruengen nachgeahmt. Zum Entwerfen des Gesichts; das Ergebnis im Betrachter pruefen
weiterhin pruefbilder.sh.

Aufruf: gesicht_probe.py netz.npz hoch.npz bild.jpg [dreh:neig,dreh:neig,...] [Pixel je Meter] [vergleich.jpg]
"""
import sys

import cv2
import numpy as np

import figur
from gesicht import male_kopf
from malen import himmel
from raster import zeichne

netz, hoch, ziel = sys.argv[1:4]
blicke = [tuple(float(a) for a in b.split(":")) for b in (sys.argv[4] if len(sys.argv) > 4 else "-35:0,0:0,35:0,90:0,0:20").split(",")]
S = float(sys.argv[5]) if len(sys.argv) > 5 else 2600.0
B, H, MITTE = int(0.42 * S), int(0.44 * S), np.array([0.0, 1.615, 0.0])

teile = [t for t in figur.lade_teile(netz, hoch) if t["name"] in ("Kopf", "Haare", "Muetze", "Shirt")]
V = np.concatenate([t["v"] for t in teile])
N = np.concatenate([t["n"] for t in teile])
start = np.cumsum([0] + [len(t["v"]) for t in teile])
Fl = np.concatenate([t["f"] + start[i] for i, t in enumerate(teile)])
teil = np.concatenate([np.full(len(t["f"]), i) for i, t in enumerate(teile)])
kopf = [t["name"] for t in teile].index("Kopf")
woelb = np.concatenate([np.clip(t["woelb"] / 45.0, -1, 1) for t in teile])
k0, k1 = start[kopf], start[kopf + 1]
ao = np.full(len(V), 0.9, np.float32)
ao[k0:k1] = himmel(V, Fl, V[k0:k1], N[k0:k1], 48, 380)
grund = {"Haare": (19, 18, 21), "Muetze": (238, 95, 12), "Shirt": (25, 25, 27)}
bilder = []
for dreh, neig in blicke:
    a, b = np.radians(dreh), np.radians(neig)
    d = np.array([np.sin(a) * np.cos(b), np.sin(b), np.cos(a) * np.cos(b)])
    r = np.array([np.cos(a), 0, -np.sin(a)])
    u = np.array([-np.sin(a) * np.sin(b), np.cos(b), -np.cos(a) * np.sin(b)])
    lage = np.stack([B / 2 + ((V - MITTE) @ r) * S, H / 2 - ((V - MITTE) @ u) * S, (V @ d) * S], 1)
    zb, idb = zeichne(lage, Fl, B, H)
    ys, xs = np.nonzero(idb >= 0)
    f = Fl[idb[ys, xs]]
    p0, p1, p2 = (lage[f[:, i], :2] for i in range(3))
    q = np.stack([xs + 0.5, ys + 0.5], 1)
    kreuz = lambda m, n: m[:, 0] * n[:, 1] - m[:, 1] * n[:, 0]
    fl = kreuz(p1 - p0, p2 - p0)
    fl = np.where(np.abs(fl) < 1e-9, 1e-9, fl)
    w1, w2 = np.clip(kreuz(q - p0, p2 - p0) / fl, 0, 1), np.clip(kreuz(p1 - p0, q - p0) / fl, 0, 1)
    w0 = np.clip(1 - w1 - w2, 0, 1)
    misch = lambda A: A[f[:, 0]] * w0[..., None] + A[f[:, 1]] * w1[..., None] + A[f[:, 2]] * w2[..., None]
    P, Nn = misch(V), misch(N)
    Nn /= np.linalg.norm(Nn, axis=1, keepdims=True) + 1e-12
    bild = np.full((H, B, 3), (214, 206, 190), np.float32)
    art = teil[idb[ys, xs]]
    for i, t in enumerate(teile):
        m = art == i
        if i == kopf:
            rng = np.random.default_rng(5)
            farbe = male_kopf(P[m].astype(np.float32), Nn[m].astype(np.float32), misch(ao[:, None])[m, 0], misch(woelb[:, None])[m, 0], rng.random(int(m.sum())).astype(np.float32))
        else:
            farbe = np.array(grund[t["name"]], np.float32) * (0.72 + 0.5 * np.clip(Nn[m] @ np.array([-0.3, 0.6, 0.74]), 0, 1))[:, None]
        bild[ys[m], xs[m]] = farbe
    # Kontur: wo die Tiefe springt oder ein anderes Teil beginnt
    tiefe = np.where(idb >= 0, zb, zb[idb >= 0].min() - 0.2 * S)
    nummer = np.where(idb >= 0, teil[np.maximum(idb, 0)], -1).astype(np.float32)
    sprung = (cv2.morphologyEx(tiefe, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0.012 * S) | (cv2.morphologyEx(nummer, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0)
    dick = cv2.dilate(sprung.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(0.007 * S) | 1,) * 2))
    bild[dick > 0] = (10, 9, 9)
    bilder.append(bild)
aus = np.concatenate(bilder, 1)[:, :, ::-1]
if len(sys.argv) > 6:                                   # Vorbild daneben
    v = cv2.imread(sys.argv[6])
    v = cv2.resize(v, (int(v.shape[1] * H / v.shape[0]), H), interpolation=cv2.INTER_AREA)
    aus = np.concatenate([v.astype(np.float32), aus], 1)
cv2.imwrite(ziel, np.clip(aus, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 90])
print(ziel, aus.shape[1], "x", aus.shape[0])
