"""Kontrolle ohne Browser: das Viereck-Netz als Tonfigur mit Drahtgitter, mit Tiefenpuffer gezeichnet.
Aufruf: pruef_netz.py netz.npz bild.jpg [grad,grad,...] [ymin,ymax] [teil,teil|-] [draht 0/1] [hoehe px]
Der Zeichner raster.c (30 Zeilen C) liegt daneben und wird beim ersten Lauf mit gcc uebersetzt."""
import ctypes
import os
import subprocess
import sys
import cv2
import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
SO = "/tmp/figur_raster.so"
if not os.path.exists(SO) or os.path.getmtime(SO) < os.path.getmtime(HIER + "/raster.c"):
    subprocess.run(["gcc", "-O3", "-march=native", "-shared", "-fPIC", "-o", SO, HIER + "/raster.c", "-lm"], check=True)
lib = ctypes.CDLL(SO)
d = np.load(sys.argv[1])
grade = [float(g) for g in sys.argv[3].split(",")] if len(sys.argv) > 3 else [0, 45, 90, 180]
y0, y1 = (float(a) for a in sys.argv[4].split(",")) if len(sys.argv) > 4 else (-0.03, 1.85)
nur = sys.argv[5].split(",") if len(sys.argv) > 5 and sys.argv[5] != "-" else None
draht = len(sys.argv) <= 6 or sys.argv[6] == "1"
H = int(sys.argv[7]) if len(sys.argv) > 7 else 1500
namen = sorted({k[:-2] for k in d.files if k.endswith("_v")})
V, Q, n0 = [], [], 0
for n in namen:
    if nur and not any(n.startswith(t) for t in nur):
        continue
    v = d[n + "_v"]
    if n + "_lv" in d.files:
        q = d[n + "_lv"][d[n + "_ps"][:, None] + np.arange(4)]
    else:                                     # dichtes Dreiecksnetz: als "Viereck" mit doppelter Ecke
        f = d[n + "_f"]
        q = np.concatenate([f, f[:, :1]], 1)
    for sp in ((1, -1) if n.endswith("_L") else (1,)):
        V.append(v * [sp, 1, 1])
        Q.append((q if sp > 0 else q[:, ::-1]) + n0)
        n0 += len(v)
V, Q = np.concatenate(V).astype(np.float64), np.concatenate(Q)
T = np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]).astype(np.int32)
s = H / (y1 - y0)
W = int(s * 0.95 * min(1.0, (y1 - y0) / 1.2 + 0.2))
licht = np.array([0.35, 0.55, 0.75]); licht /= np.linalg.norm(licht)
bilder = []
for g in grade:
    a = np.radians(g)
    rechts, vor = np.array([np.cos(a), 0, -np.sin(a)]), np.array([np.sin(a), 0, np.cos(a)])
    P = np.ascontiguousarray(np.stack([W / 2 + (V @ rechts) * s, (y1 - V[:, 1]) * s, (V @ vor) * s], 1), np.float32)
    zb = np.full((H, W), -1e9, np.float32)
    idb = np.full((H, W), -1, np.int32)
    lib.raster(len(T), P.ctypes.data_as(ctypes.c_void_p), np.ascontiguousarray(T).ctypes.data_as(ctypes.c_void_p), W, H,
               zb.ctypes.data_as(ctypes.c_void_p), idb.ctypes.data_as(ctypes.c_void_p))
    p = V[Q]
    nrm = np.cross(p[:, 2] - p[:, 0], p[:, 3] - p[:, 1])
    nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-12
    L = np.stack([rechts, [0, 1, 0], vor], 1) @ licht
    hell = np.clip(nrm @ L, -1, 1)
    hell = np.where(hell > 0, hell * 0.62 + 0.38, 0.38 + hell * 0.15)
    hell = np.where(nrm @ vor < 0, 0.12, hell)                 # Rueckseiten (offenes Netz) fast schwarz
    ton = np.concatenate([hell, hell])
    bild = np.full((H, W, 3), 255, np.uint8)
    m = idb >= 0
    c = (205 * ton[idb[m]]).astype(np.uint8)
    bild[m] = np.stack([c, c, (c * 0.96).astype(np.uint8)], 1)
    if draht:
        e = np.unique(np.sort(np.concatenate([Q[:, [0, 1]], Q[:, [1, 2]], Q[:, [2, 3]], Q[:, [3, 0]]]), 1), axis=0)
        e = e[e[:, 0] != e[:, 1]]
        t = np.linspace(0, 1, 40)[None, :, None]
        S = P[e[:, 0]][:, None] * (1 - t) + P[e[:, 1]][:, None] * t
        x, y = np.round(S[..., 0] - 0.5).astype(int), np.round(S[..., 1] - 0.5).astype(int)
        ok = (x >= 1) & (x < W - 1) & (y >= 1) & (y < H - 1)
        x, y, z = x[ok], y[ok], S[..., 2][ok]
        zmax = np.max([zb[y + dy, x + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1)], 0)
        vorn = z >= zmax - 0.004 * s
        bild[y[vorn], x[vorn]] = (60, 40, 40)
    bilder.append(bild)
cv2.imwrite(sys.argv[2], np.concatenate(bilder, 1), [cv2.IMWRITE_JPEG_QUALITY, 88])
print(len(V), "Ecken,", len(Q), "Flaechen")
