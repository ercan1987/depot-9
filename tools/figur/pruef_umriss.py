"""Kontrolle: Umriss der Form (gruen) ueber den Zeichnungen von vorne und von der Seite. Aufruf: pruef_umriss.py netz.npz bild.jpg"""
import sys
import cv2
import numpy as np
from lesen import lese

D = lese("mann")
d = np.load(sys.argv[1])
namen = sorted({k[:-2] for k in d.files if k.endswith("_v")})
s, unten = D["s"], D["unten"]
aus = []
for ansicht, mitte, achse in (("vorne", D["xc"], 0), ("seite", D["zc"], 2)):
    bild = D["bild"][ansicht].copy()
    lw = np.zeros(bild.shape[:2], np.uint8)
    for n in namen:
        v, f = d[n + "_v"], d[n + "_f"]
        if f.ndim == 1:
            continue
        for sp in ((1, -1) if n.endswith("_L") else (1,)):
            u = v[:, 0] * sp if achse == 0 else -v[:, 2]
            pts = np.stack([mitte + u * s, unten - v[:, 1] * s], 1)
            for dreieck in np.round(pts[f[:, :3]]).astype(np.int32):
                cv2.fillConvexPoly(lw, dreieck, 255)
    rand = cv2.morphologyEx(lw, cv2.MORPH_GRADIENT, np.ones((5, 5), np.uint8)) > 0
    bild[lw > 0] = (bild[lw > 0] * 0.55 + np.array([0, 255, 0]) * 0.45).astype(np.uint8)
    bild[rand] = (0, 90, 0)
    m = D["eng"][ansicht]
    print(ansicht, "Deckung", round(float((m & (lw > 0)).sum() / (m | (lw > 0)).sum()), 3))
    aus.append(bild)
k = cv2.resize(np.concatenate(aus, 1), None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
cv2.imwrite(sys.argv[2], cv2.cvtColor(k, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 82])
