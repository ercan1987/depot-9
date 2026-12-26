"""Pruefposen fuer Skelett und Hautgewichte: verbiegt die Figur (lineare Haut wie im Spiel) und zeichnet sie flach schattiert.

Zeigt, ob Gelenke sauber knicken, ob Teile durcheinander stossen und ob ein Punkt am falschen Knochen haengt.
Aufruf: skelett_probe.py netz.npz hoch.npz bild.jpg [Posen, z. B. hocke,arme,dreh] [Winkel, z. B. 0,40,90]
"""
import sys

import cv2
import numpy as np

import figur
from raster import zeichne
from skelett import drehung as D, gewichte, verbiege

X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
POSEN = {
    "ruhe": ({}, {}),
    # tiefe Hocke auf dem Brett: Huefte 95 Grad, Knie 110 Grad, Ruecken rund, Arme vor
    "hocke": ({"thigh_l": D(X, -95) @ D(Z, 8), "thigh_r": D(X, -95) @ D(Z, -8), "calf_l": D(X, 112), "calf_r": D(X, 112), "foot_l": D(X, -20), "foot_r": D(X, -20),
               "spine_01": D(X, 16), "spine_02": D(X, 14), "spine_03": D(X, 10), "neck_01": D(X, -14), "head": D(X, -16),
               "upperarm_l": D(X, -55) @ D(Z, 10), "upperarm_r": D(X, -55) @ D(Z, -10), "lowerarm_l": D(X, -40), "lowerarm_r": D(X, -40)}, {"pelvis": np.array([0, -0.42, -0.10])}),
    # Arme hoch, Kopf gedreht und geneigt, ein Bein seitlich
    "arme": ({"upperarm_l": D(Z, 125), "upperarm_r": D(Z, -150), "clavicle_l": D(Z, 18), "clavicle_r": D(Z, -22), "lowerarm_l": D(Y, -50), "lowerarm_r": D(Z, -25),
              "neck_01": D(Y, 28), "head": D(Y, 34) @ D(Z, -12), "thigh_l": D(Z, 38), "calf_l": D(Z, -30)}, {}),
    # Oberkoerper verdreht und zur Seite geneigt, Schritt nach vorn, Hand zum Fuss
    "dreh": ({"spine_01": D(Y, 16) @ D(Z, -8), "spine_02": D(Y, 16) @ D(Z, -8), "spine_03": D(Y, 16) @ D(X, 12), "head": D(Y, -30),
              "thigh_l": D(X, -55), "calf_l": D(X, 60), "thigh_r": D(X, 25), "calf_r": D(X, 20), "upperarm_r": D(X, -70) @ D(Z, 20), "lowerarm_r": D(X, -30),
              "upperarm_l": D(X, 35) @ D(Z, 15), "hand_l": D(X, -40), "hand_r": D(Z, 35), "ball_l": D(X, -30), "ball_r": D(X, -30)}, {}),
}
netz, hoch, ziel = sys.argv[1:4]
posen = (sys.argv[4] if len(sys.argv) > 4 else "hocke,arme,dreh").split(",")
winkel = [float(a) for a in (sys.argv[5] if len(sys.argv) > 5 else "0,40,90").split(",")]
S = 400.0
B, H, MITTE = int(1.5 * S), int(1.95 * S), np.array([0.0, 0.93, 0.0])
teile = gewichte(figur.lade_teile(netz, hoch))
farben = {"Kopf": (226, 160, 96), "Haare": (60, 60, 72), "Muetze": (236, 120, 40), "Shirt": (84, 84, 92), "Arm": (226, 160, 96), "Hose": (60, 120, 190), "Schuh": (230, 222, 200)}
start = np.cumsum([0] + [len(t["v"]) for t in teile])
Fl = np.concatenate([t["f"] + start[i] for i, t in enumerate(teile)])
farbe = np.concatenate([np.tile(farben[t["name"].split("_")[0]], (len(t["f"]), 1)) for t in teile]).astype(np.float32)
zeilen = []
for name in posen:
    V = np.concatenate(verbiege(teile, *POSEN[name]))
    n = np.cross(V[Fl[:, 1]] - V[Fl[:, 0]], V[Fl[:, 2]] - V[Fl[:, 0]])
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    bilder = []
    for dreh in winkel:
        a = np.radians(dreh)
        d, r = np.array([np.sin(a), 0, np.cos(a)]), np.array([np.cos(a), 0, -np.sin(a)])
        lage = np.stack([B / 2 + ((V - MITTE) @ r) * S, H / 2 - (V[:, 1] - MITTE[1]) * S, (V @ d) * S], 1)
        zb, idb = zeichne(lage, Fl, B, H)
        bild = np.full((H, B, 3), (212, 206, 196), np.float32)
        m = idb >= 0
        licht = 0.38 + 0.62 * np.clip(n[idb[m]] @ (0.35 * r + 0.55 * np.array([0, 1, 0]) + 0.75 * d), 0, 1)
        bild[m] = farbe[idb[m]] * licht[:, None]
        tiefe = np.where(m, zb, zb[m].min() - 0.3 * S)
        kante = cv2.morphologyEx(tiefe, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0.02 * S
        bild[kante] *= 0.35
        bilder.append(bild)
    zeilen.append(np.concatenate(bilder, 1))
aus = np.concatenate(zeilen, 1)[:, :, ::-1]
cv2.imwrite(ziel, np.clip(aus, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 88])
print(ziel, aus.shape[1], "x", aus.shape[0])
