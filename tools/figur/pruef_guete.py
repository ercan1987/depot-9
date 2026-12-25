"""Netzguete in Zahlen und ein Bild der UV-Abwicklung. Aufruf: pruef_guete.py netz.npz [uv.png]"""
import sys
import cv2
import numpy as np

d = np.load(sys.argv[1])
namen = sorted({k[:-2] for k in d.files if k.endswith("_v")})
bild = np.full((1400, 1400, 3), 250, np.uint8)
farben = [(60, 60, 200), (40, 150, 40), (200, 120, 30), (150, 40, 150), (30, 150, 190), (90, 90, 90), (190, 60, 60)]
print(f"{'Teil':9} {'Vierecke':>8} {'Ecken':>6} {'Pole %':>6} {'Kante mm (5..95 %)':>20} {'Winkel<45 %':>11} {'schmal>3:1 %':>12} {'uneben>15 Grad %':>16} {'geschl.':>7} {'aussen':>6}")
alle = 0
for i, n in enumerate(namen):
    v, lv, ps, uv = d[n + "_v"].astype(np.float64), d[n + "_lv"], d[n + "_ps"], d[n + "_uv"]
    loop = ps[:, None] + np.arange(4)
    q = lv[loop]
    alle += len(q)
    p = v[q]
    kante = np.stack([np.linalg.norm(p[:, (k + 1) % 4] - p[:, k], axis=1) for k in range(4)], 1)
    winkel = []
    for k in range(4):
        a, b = p[:, (k + 1) % 4] - p[:, k], p[:, (k - 1) % 4] - p[:, k]
        winkel.append(np.degrees(np.arccos(np.clip((a * b).sum(1) / (np.linalg.norm(a, axis=1) * np.linalg.norm(b, axis=1) + 1e-12), -1, 1))))
    winkel = np.stack(winkel, 1)
    schmal = np.maximum(kante[:, 0] + kante[:, 2], kante[:, 1] + kante[:, 3]) / (np.minimum(kante[:, 0] + kante[:, 2], kante[:, 1] + kante[:, 3]) + 1e-12)
    n1, n2 = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]), np.cross(p[:, 2] - p[:, 0], p[:, 3] - p[:, 0])
    knick = np.degrees(np.arccos(np.clip((n1 * n2).sum(1) / (np.linalg.norm(n1, axis=1) * np.linalg.norm(n2, axis=1) + 1e-12), -1, 1)))
    e = np.sort(np.concatenate([q[:, [0, 1]], q[:, [1, 2]], q[:, [2, 3]], q[:, [3, 0]]]), 1)
    _, wie_oft = np.unique(e, axis=0, return_counts=True)
    gerichtet = np.concatenate([q[:, [0, 1]], q[:, [1, 2]], q[:, [2, 3]], q[:, [3, 0]]])
    einig = len(np.unique(gerichtet, axis=0)) == len(gerichtet)              # jede Kante je Richtung genau einmal: Normalen einheitlich
    vol = (np.einsum("ij,ij->i", p[:, 0], np.cross(p[:, 1], p[:, 2])).sum() + np.einsum("ij,ij->i", p[:, 0], np.cross(p[:, 2], p[:, 3])).sum()) / 6
    valenz = np.bincount(q.ravel(), minlength=len(v))
    print(f"{n:9} {len(q):8d} {len(v):6d} {100 * (valenz != 4).mean():6.1f} {np.percentile(kante, 5) * 1000:9.1f} ..{np.percentile(kante, 95) * 1000:6.1f} "
          f"{100 * (winkel.min(1) < 45).mean():11.1f} {100 * (schmal > 3).mean():12.1f} {100 * (knick > 15).mean():16.1f} {'ja' if (wie_oft == 2).all() and einig else 'NEIN':>7} {'ja' if vol > 0 else 'NEIN':>6}")
    t = uv[loop]
    assert t.min() >= -1e-4 and t.max() <= 1 + 1e-4, n
    pts = np.round(np.stack([t[..., 0] * 1399, (1 - t[..., 1]) * 1399], -1) * 8).astype(np.int32)
    cv2.fillPoly(bild, list(pts), tuple(int(c * 0.35 + 255 * 0.65) for c in farben[i % 7]), cv2.LINE_AA, 3)
    cv2.polylines(bild, list(pts), True, farben[i % 7], 1, cv2.LINE_AA, 3)
print("zusammen", alle, "Vierecke (gespiegelte Teile einfach gezaehlt)")
if len(sys.argv) > 2:
    cv2.imwrite(sys.argv[2], bild)
