"""ZWEITE FASSUNG (abgeloest): Figur aus Zeichnungen als ein gestapeltes Stueck. Das Netz daraus war unbrauchbar.
Die aktuelle Figur entsteht mit form.py, retopo.py und figur.py. Diese Datei bleibt, weil lesen.py und figur.py ihre
Bausteine zum Lesen der Zeichnungen benutzen (lade, maske, farben, marken, fuellen, zeilenweise ...).

Alter Aufruf:  python3 tools/figur/zeichnung.py mann [Zielordner]

Die Form entsteht aus den Umrissen: In jeder Hoehe wird aus der Breite (Zeichnung von vorne) und der Tiefe
(Zeichnung von der Seite) ein runder Querschnitt. Die Zeichnungen selbst werden danach als Bemalung von vorne,
hinten und der Seite auf die Figur gelegt. Y nach oben, die Figur schaut nach +Z, Masse in Metern.
"""
import json
import os
import struct
import sys
import time

import cv2
import numpy as np
import pyfqmr
from scipy import ndimage as ndi
from skimage import measure

F = np.float32
HIER = os.path.dirname(os.path.abspath(__file__))
ANSICHTEN = ["vorne", "hinten", "seite", "schraeg_vorne", "schraeg_hinten"]
GRAD = {"vorne": 0, "hinten": 180, "seite": 90, "schraeg_vorne": 45, "schraeg_hinten": 135}   # wo die Kamera der Zeichnung steht
VERKLEINERT = 0.8     # Bemalung wird auf 80 % gespeichert
HOEHE = 1.80          # Zielgroesse der Figur
H = 0.0025            # Gitterweite der Form
RAND = 7              # so viele Pixel der gezeichneten Kontur fallen weg (die Kontur kommt in 3D als Huelle wieder)
ZEIT = time.time()


def log(*a):
    print(f"[{time.time() - ZEIT:5.1f}s]", *a, flush=True)


# ------------------------------------------------------------------ Zeichnung lesen
def lade(name, ansicht):
    return cv2.cvtColor(cv2.imread(os.path.join(HIER, "vorlagen", f"{name}_{ansicht}.jpg")), cv2.COLOR_BGR2RGB)


def maske(rgb):
    """Figur = alles, was nicht zum hellen Hintergrund gehoert, der den Bildrand beruehrt."""
    hell = rgb.min(2) > 215
    lab, _ = ndi.label(hell)
    rand = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    m = ~np.isin(lab, rand[rand > 0])
    m = ndi.binary_opening(m, iterations=2)
    lab, n = ndi.label(m)
    gross = ndi.sum(m, lab, np.arange(1, n + 1))
    return np.isin(lab, 1 + np.flatnonzero(gross > 3000))


def farben(rgb):
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    h, s, v = hsv[..., 0].astype(int), hsv[..., 1].astype(int), hsv[..., 2].astype(int)
    return {
        "blau": (h > 95) & (h < 130) & (s > 90) & (v > 60),
        "orange": (h < 13) & (s > 170) & (v > 150),
        "haut": (h >= 9) & (h < 26) & (s > 100) & (v > 110),
        "dunkel": v < 85,
        "creme": (s < 90) & (v > 150),
    }


def marken(m, fa):
    """Zeilen, an denen sich die Ansichten ausrichten: oben, Muetzenrand, Hosenbund, Hosensaum, unten."""
    zeilen = np.flatnonzero(m.any(1))
    oben, unten = zeilen[0], zeilen[-1]
    n = m.sum(1).clip(1)
    blau = (fa["blau"] & m).sum(1) / n
    bz = np.flatnonzero(blau > 0.25)
    orange = (fa["orange"] & m).sum(1)
    oz = np.flatnonzero((orange > 25) & (np.arange(len(n)) < oben + 0.25 * (unten - oben)))
    return np.array([oben, oz[-1], bz[0], bz[-1], unten], float)


def zeilen_angleichen(rgb, von, nach, hoehe):
    """Bild senkrecht so verziehen, dass die Marken `von` auf den Zeilen `nach` liegen."""
    ziel = np.arange(hoehe, dtype=np.float64)
    quelle = np.interp(ziel, nach, von, left=np.nan, right=np.nan)
    quelle = np.where(np.isnan(quelle), np.where(ziel < nach[0], von[0] + (ziel - nach[0]) * (von[1] - von[0]) / (nach[1] - nach[0]),
                                                 von[-1] + (ziel - nach[-1]) * (von[-1] - von[-2]) / (nach[-1] - nach[-2])), quelle)
    mx, my = np.meshgrid(np.arange(rgb.shape[1], dtype=F), quelle.astype(F))
    return cv2.remap(rgb, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(255, 255, 255))


def spannen(zeile):
    """Zusammenhaengende Stuecke einer Zeile als (Anfang, Ende) mit Ende exklusiv."""
    d = np.diff(np.concatenate([[0], zeile.astype(np.int8), [0]]))
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))


def schuhmaske(m, fa, mk):
    """Schuhe = Figur unterhalb des Knies, die nicht zur Hose gehoert."""
    oben, unten = mk[0], mk[-1]
    grenze = int(unten - 0.22 * (unten - oben))
    kern = ndi.binary_closing(fa["blau"] & m, structure=np.ones((9, 9), bool), iterations=2)
    kern = ndi.binary_fill_holes(kern)
    s = m & ~ndi.binary_dilation(kern, iterations=20)
    s[:grenze] = False
    s = ndi.binary_opening(s, iterations=9)                               # die schmale Hosenkontur faellt weg
    lab, n = ndi.label(s)
    gross = ndi.sum(s, lab, np.arange(1, n + 1))
    s = np.isin(lab, 1 + np.flatnonzero(gross > 2500))
    return ndi.binary_dilation(s, iterations=16) & m & ~ndi.binary_dilation(kern, iterations=4)


def ruhig(m, senkrecht=9.0, quer=1.5):
    """Umriss senkrecht glaetten: schmale waagrechte Zacken (Haarspitzen, Falten) fallen weg, der Koerper bleibt."""
    f = ndi.gaussian_filter1d(m.astype(F), senkrecht, axis=0)
    return ndi.gaussian_filter1d(f, quer, axis=1) > 0.5


def fuellen(rgb, m):
    """Farben der Figur nach aussen fortsetzen, damit am Rand kein Weiss durchblutet."""
    _, (iy, ix) = ndi.distance_transform_edt(~ndi.binary_erosion(m, iterations=3), return_indices=True)
    return rgb[iy, ix]


def zeilenweise(rgb, ist, soll, sanft=2.0):
    """Bild waagrecht so verziehen, dass der Umriss `ist` in jeder Zeile auf dem Umriss `soll` liegt."""
    hoehe, breite = ist.shape
    col = np.arange(breite, dtype=np.float64)
    karte = np.tile(col.astype(F), (hoehe, 1))
    versatz = float(np.argwhere(ist)[:, 1].mean() - np.argwhere(soll)[:, 1].mean())
    karte += versatz
    for r in range(hoehe):
        a, b = spannen(soll[r]), spannen(ist[r])
        if not a or not b:
            continue
        if len(a) != len(b):
            a, b = [(a[0][0], a[-1][1])], [(b[0][0], b[-1][1])]
        xs_ = np.array([p for sp in a for p in sp], float)
        xi = np.array([p for sp in b for p in sp], float)
        karte[r] = np.where(col < xs_[0], xi[0] + (col - xs_[0]), np.where(col >= xs_[-1], xi[-1] + (col - xs_[-1]), np.interp(col, xs_, xi)))
    karte = ndi.gaussian_filter1d(karte, sanft, axis=0)
    my = np.tile(np.arange(hoehe, dtype=F)[:, None], (1, breite))
    return cv2.remap(rgb, karte, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(255, 255, 255))


# ------------------------------------------------------------------ Form
def gitter(wert, spalte_von_x, zeile_von_y, xs, ys, schwelle=None):
    mx, my = np.meshgrid(spalte_von_x(xs).astype(F), zeile_von_y(ys).astype(F))
    aus = cv2.remap(wert.astype(F), mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    return aus > schwelle if schwelle is not None else aus


def tabellen(vorn, tiefe, mitte_x, xs, klasse=None, p_fn=None):
    """Je Zeile und Spalte: Lage im Querschnitt (R), halbe Breite A, halbe Tiefe B, Tiefenmitte Z, Art K, Rundung P.

    vorn: Maske (ny, nx) im Gitter. tiefe(i, spanne_mitte, halbe_breite, hauptteil) -> (B, Zc).
    """
    ny, nx = vorn.shape
    R = np.full((ny, nx), 9.0, F)
    A = np.full((ny, nx), 0.01, F)
    B = np.full((ny, nx), 0.01, F)
    Z = np.zeros((ny, nx), F)
    K = np.zeros((ny, nx), F)
    for i in range(ny):
        sp = spannen(vorn[i])
        if not sp:
            continue
        haupt = klasse(i, sp) if klasse else [True] * len(sp)
        best = np.full(nx, 1e9, F)
        for (j0, j1), hp in zip(sp, haupt):
            x0, x1 = xs[j0] - H / 2, xs[j1 - 1] + H / 2
            c, a = (x0 + x1) / 2, max((x1 - x0) / 2, H)
            b, zc = tiefe(i, c, a, hp)
            ab = np.abs(xs - c)
            aussen = np.maximum(ab - a, 0)
            naeher = aussen < best
            r = np.where(ab <= a, ab / a, 1 + aussen / a)
            R[i, naeher], A[i, naeher], B[i, naeher], Z[i, naeher], K[i, naeher] = r[naeher], a, max(b, H), zc, 1.0 if hp else 0.0
            best = np.minimum(best, aussen)
    return R, A, B, Z, K


def feld(R, A, B, Z, P, zs, glatt=(2.8, 1.4, 1.4), dazu=None):
    ny, nx = R.shape
    d = np.empty((ny, nx, len(zs)), F)
    for i0 in range(0, ny, 48):
        s = slice(i0, i0 + 48)
        rz = np.abs(zs[None, None, :] - Z[s, :, None]) / B[s, :, None]
        p = P[s, :, None]
        g = (R[s, :, None] ** p + rz ** p) ** (1.0 / p) - 1.0
        d[s] = g * np.minimum(A[s], B[s])[:, :, None]
    for extra in dazu or []:
        extra(d)
    return ndi.gaussian_filter(d, glatt)


def netz(d, ursprung, ziel):
    v, f, _, _ = measure.marching_cubes(d, 0.0, spacing=(H, H, H))
    v = (v[:, [1, 0, 2]] + np.array(ursprung, F)).astype(F)      # Feld liegt als (y, x, z)
    f = f.astype(np.int64)
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    if np.einsum("ij,ij->i", a, np.cross(b, c)).sum() < 0:
        f = f[:, ::-1]
    if len(f) > ziel:
        s = pyfqmr.Simplify()
        s.setMesh(v.astype(np.float64), f.astype(np.int32))
        s.simplify_mesh(target_count=int(ziel), aggressiveness=5, preserve_border=True, verbose=False)
        v, f, _ = s.getMesh()
        v, f = v.astype(F), f.astype(np.int64)
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    f = f[np.linalg.norm(np.cross(b - a, c - a), axis=1) > 1e-12]
    fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
    n = np.zeros_like(v)
    for i in range(3):
        np.add.at(n, f[:, i], fn)
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    return v, f, n.astype(F)


# ------------------------------------------------------------------ Ablauf
def baue(name, ziel):
    os.makedirs(ziel, exist_ok=True)
    bild = {a: lade(name, a) for a in ANSICHTEN}
    bild["hinten"] = bild["hinten"][:, ::-1].copy()                     # gespiegelt: gleiche x-Richtung wie vorne
    mk = {a: marken(maske(b), farben(b)) for a, b in bild.items()}
    log("Marken", {a: np.round((m - m[0]) / (m[-1] - m[0]), 3).tolist() for a, m in mk.items()})
    hoehe = bild["vorne"].shape[0]
    for a in ANSICHTEN[1:]:                                             # nur oben, Hosenbund und unten: der Rest passt auf 2 %
        bild[a] = zeilen_angleichen(bild[a], mk[a][[0, 2, 4]], mk["vorne"][[0, 2, 4]], hoehe)
    M = {a: maske(b) for a, b in bild.items()}
    FA = {a: farben(b) for a, b in bild.items()}
    oben, unten = mk["vorne"][0], mk["vorne"][-1]
    s = (unten - oben) / HOEHE                                          # Pixel je Meter
    zeile_von_y = lambda y: unten - np.asarray(y) * s
    y_von_zeile = lambda r: (unten - np.asarray(r)) / s

    # ---- Teile trennen
    schuh = {a: schuhmaske(M[a], FA[a], mk["vorne"]) for a in ("vorne", "seite", "hinten")}
    eng = {a: ndi.binary_erosion(M[a], iterations=RAND) for a in M}     # ohne gezeichnete Aussenkontur
    xc = np.argwhere(eng["vorne"])[:, 1].mean()
    spalte_von_x = lambda x: xc + np.asarray(x) * s

    # Seite: Arm (Haut unterhalb des Kragens) herausnehmen, er verdeckt nur den Rumpf
    kragen = int(zeile_von_y(HOEHE * 0.795))

    def grundform(m):       # Kopf stark beruhigen (Haarspitzen kommen einzeln zurueck), Koerper nur leicht
        return np.where(np.arange(hoehe)[:, None] < kragen, ruhig(m, 24.0), ruhig(m, 13.0))

    arm_s = FA["seite"]["haut"] & M["seite"]
    arm_s[:kragen] = False
    arm_s[int(mk["vorne"][3]):] = False
    arm_s = ndi.binary_opening(arm_s, iterations=3)
    lab, n = ndi.label(arm_s)
    if n:
        gross = ndi.sum(arm_s, lab, np.arange(1, n + 1))
        arm_s = lab == 1 + int(np.argmax(gross))
    arm_weit = ndi.binary_dilation(arm_s, iterations=12)
    rumpf_s = grundform(eng["seite"] & ~schuh["seite"])
    zmin = np.full(hoehe, np.nan)
    zmax = np.full(hoehe, np.nan)
    for r in range(hoehe):
        sp = spannen(rumpf_s[r])
        if not sp:
            continue
        a0, a1 = min(p[0] for p in sp), max(p[1] for p in sp)
        if arm_weit[r, max(a0 - 1, 0)] or arm_weit[r, min(a1, rumpf_s.shape[1] - 1)]:
            continue                                                     # der Arm steht hier ueber: Zeile wird ueberbrueckt
        zmin[r], zmax[r] = a0, a1
    ok = ~np.isnan(zmin)
    rr = np.arange(hoehe)
    innen = (rr >= rr[ok][0]) & (rr <= rr[ok][-1])
    zmin = np.where(innen, np.interp(rr, rr[ok], zmin[ok]), np.nan)
    zmax = np.where(innen, np.interp(rr, rr[ok], zmax[ok]), np.nan)
    bein = slice(int(zeile_von_y(0.75)), int(zeile_von_y(0.45)))
    zc = np.nanmedian((zmin[bein] + zmax[bein]) / 2)                     # Beinmitte = Tiefe 0
    z_von_spalte = lambda c: -(np.asarray(c) - zc) / s                   # die Seitenansicht schaut nach links
    spalte_von_z = lambda z: zc - np.asarray(z) * s
    # Arm in der Seitenansicht: Tiefe und Lage je Zeile
    arm_z = np.full(hoehe, np.nan)
    arm_b = np.full(hoehe, np.nan)
    for r in range(hoehe):
        c = np.flatnonzero(arm_s[r])
        if len(c) > 6:
            arm_z[r], arm_b[r] = z_von_spalte((c[0] + c[-1]) / 2), (c[-1] - c[0]) / 2 / s
    okz = ~np.isnan(arm_z)
    arm_z = np.interp(rr, rr[okz], ndi.gaussian_filter1d(arm_z[okz], 6))
    arm_b_voll = np.where(okz, arm_b, np.nan)

    # ---- Gitter
    xs = np.arange(-0.60, 0.60 + 1e-6, H).astype(F)
    ys = np.arange(-0.012, HOEHE + 0.03, H).astype(F)
    zs = np.arange(-0.30, 0.42 + 1e-6, H).astype(F)
    zeile_g = np.clip(np.round(zeile_von_y(ys)).astype(int), 0, hoehe - 1)
    grund_v = grundform(eng["vorne"] & ~schuh["vorne"])
    rumpf_v = gitter(ndi.gaussian_filter(grund_v.astype(F), 1.0), spalte_von_x, zeile_von_y, xs, ys, 0.5)
    schuh_v = gitter(ndi.gaussian_filter(ruhig(eng["vorne"] & schuh["vorne"], 3.0).astype(F), 1.0), spalte_von_x, zeile_von_y, xs, ys, 0.5)
    # Schritt: erste Zeile (von oben), ab der die Mitte dauerhaft frei ist
    jm = int(np.argmin(np.abs(xs)))
    mitte_frei = ~rumpf_v[:, jm - 2:jm + 3].any(1)
    i_schritt = next(i for i in range(int(len(ys) * 0.15), len(ys) - 6) if not mitte_frei[i:i + 6].any())
    y_schritt = ys[i_schritt]
    log(f"Massstab {s:.1f} px/m, Mitte x {xc:.1f}, Tiefe 0 bei Spalte {zc:.1f}, Schritt bei y = {y_schritt:.3f}")

    tief_b = ndi.gaussian_filter1d(np.nan_to_num((zmax - zmin) / 2 / s, nan=0.0), 2)
    tief_z = ndi.gaussian_filter1d(np.nan_to_num(z_von_spalte((zmin + zmax) / 2), nan=0.0), 2)

    def klasse(i, sp):
        mitten = np.array([(xs[a] + xs[b - 1]) / 2 for a, b in sp])
        if ys[i] > y_schritt:
            k = int(np.argmin(np.abs(mitten)))
            return [j == k for j in range(len(sp))]
        links = [j for j in range(len(sp)) if mitten[j] < 0]
        rechts = [j for j in range(len(sp)) if mitten[j] >= 0]
        beine = set()
        if links:
            beine.add(max(links, key=lambda j: mitten[j]))
        if rechts:
            beine.add(min(rechts, key=lambda j: mitten[j]))
        return [j in beine for j in range(len(sp))]

    def tiefe(i, c, a, haupt):
        r = zeile_g[i]
        if haupt and tief_b[r] > 0.004:
            return tief_b[r], tief_z[r]
        b = arm_b_voll[r]
        b = min(0.85 * a, 0.05) if np.isnan(b) else min(max(b, 0.012), 1.4 * a)
        return b, arm_z[r]

    R, A, B, Z, K = tabellen(rumpf_v, tiefe, xc, xs, klasse)
    rampe = np.clip((ys[:, None] - y_schritt) / 0.22, 0, 1) * np.clip((HOEHE * 0.80 - ys[:, None]) / 0.05, 0, 1)
    P = (2.2 + 0.7 * rampe * (K > 0.5)).astype(F)

    # C: Haarspitzen. Was beim Glaetten des Kopfes wegfiel, kommt als flache Straehne zurueck.
    def straehnen(voll, grund):
        rest = voll & ~ndi.binary_dilation(grund, iterations=2)
        rest[kragen:] = False
        rest = ndi.binary_opening(rest, iterations=1)
        lab, n = ndi.label(rest)
        gross = ndi.sum(rest, lab, np.arange(1, n + 1))
        rest = np.isin(lab, 1 + np.flatnonzero(gross > 80))
        return rest, ndi.distance_transform_edt(rest | grund) / s

    rest, dick_ = straehnen(eng["vorne"] & ~schuh["vorne"], grund_v)
    sv = gitter(np.where(rest, np.minimum(dick_, 0.016) * 1.6, -1.0).astype(F), spalte_von_x, zeile_von_y, xs, ys)
    rest, dick_ = straehnen(eng["seite"] & ~schuh["seite"], rumpf_s)
    kopf_z = np.nanmedian(((zmin + zmax) / 2)[int(zeile_von_y(HOEHE * 0.93)):kragen])     # Spalte der Kopfmitte
    gesicht = np.arange(rest.shape[1])[None, :] < kopf_z                                   # die Figur schaut nach links
    breit = np.where(gesicht, np.minimum(dick_, 0.013) * 1.0, np.minimum(dick_, 0.016) * 2.2)   # Nase und Kinn schmal, Haare breit
    ssd = gitter(np.where(rest, breit, -1.0).astype(F), spalte_von_z, zeile_von_y, zs, ys)

    def dazu_vorn(d):       # Straehnen aus der Ansicht von vorne: flach in der Tiefe, um die Kopfmitte
        for i in np.flatnonzero((sv > 0).any(1)):
            j = np.flatnonzero(sv[i] > 0)
            neu = (np.abs(zs[None, :] - (Z[i, j, None] - 0.02)) - sv[i, j, None]) * 0.7
            d[i, j] = np.minimum(d[i, j], neu)

    def dazu_seite(d):      # Straehnen aus der Seitenansicht: quer ueber den Hinterkopf
        for i in np.flatnonzero((ssd > 0).any(1)):
            k = np.flatnonzero(ssd[i] > 0)
            neu = (np.abs(xs[:, None]) - ssd[i][None, k]) * 0.7
            d[i][:, k] = np.minimum(d[i][:, k], neu)

    d = feld(R, A, B, Z, P, zs, dazu=[dazu_vorn, dazu_seite])
    log("Feld Koerper", d.shape)
    v, f, n = netz(d, (xs[0], ys[0], zs[0]), 80000)
    del d
    log("Koerper", len(f))
    wo = [(v[:, 1] - ys[0]) / H, (v[:, 0] - xs[0]) / H]
    art = ndi.map_coordinates(ndi.gaussian_filter(K, 1.5), wo, order=1, mode="nearest")
    dick = ndi.map_coordinates(np.minimum(A, B), wo, order=1, mode="nearest")
    haut_v = ndi.binary_dilation(FA["vorne"]["haut"] & M["vorne"] & (np.arange(hoehe)[:, None] > kragen), iterations=14)
    haut_g = gitter(ndi.gaussian_filter(haut_v.astype(F), 2.0), spalte_von_x, zeile_von_y, xs, ys)
    armhaut = ndi.map_coordinates(haut_g * (1 - ndi.gaussian_filter(K, 1.5)), wo, order=1, mode="nearest")
    kontur = np.clip(dick / 0.04, 0.4, 1.0)
    strang = ndi.map_coordinates((sv > 0).astype(F), wo, order=1, mode="nearest")
    flosse = ndi.map_coordinates((ssd > 0).astype(F), [(v[:, 1] - ys[0]) / H, (v[:, 2] - zs[0]) / H], order=1, mode="nearest") * (np.abs(v[:, 0]) < 0.03)
    kontur = np.where(flosse > 0.3, 0.0, np.where(strang > 0.3, 0.55, kontur))
    teile = [("Koerper", v, f, n, np.column_stack([1 - np.clip(armhaut * 2 - 0.5, 0, 1), kontur, np.zeros(len(v))]))]

    # ---- Schuhe: Breite von vorne, Laenge und Hoehe von der Seite
    ss = eng["seite"] & schuh["seite"]
    szmin = np.full(hoehe, np.nan)
    szmax = np.full(hoehe, np.nan)
    for r in range(hoehe):
        c = np.flatnonzero(ss[r])
        if len(c) > 3:
            szmin[r], szmax[r] = c[0], c[-1]

    oks = ~np.isnan(szmin)
    szmin, szmax = np.interp(rr, rr[oks], szmin[oks]), np.interp(rr, rr[oks], szmax[oks])

    def tiefe_schuh(i, c, a, haupt):
        r = zeile_g[i]
        return (szmax[r] - szmin[r]) / 2 / s, float(z_von_spalte((szmin[r] + szmax[r]) / 2))

    R, A, B, Z, K = tabellen(schuh_v, tiefe_schuh, xc, xs)
    iy = slice(0, int(0.30 / H))
    d = feld(R[iy], A[iy], B[iy], Z[iy], np.full_like(R[iy], 3.0), zs, glatt=(1.2, 1.0, 1.0))
    v, f, n = netz(d, (xs[0], ys[0], zs[0]), 9000)
    del d
    log("Schuhe", len(f))
    teile.append(("Schuhe", v, f, n, np.column_stack([np.ones(len(v)), np.full(len(v), 0.9), np.ones(len(v))])))

    # ---- Bemalung: fuenf Zeichnungen in einem Bild
    # hinten: je Zeile so strecken, dass der Umriss auf dem von vorne liegt (beide Umrisse sind fast gleich)
    bild["hinten"] = zeilenweise(bild["hinten"], M["hinten"], M["vorne"])
    M["hinten"] = maske(bild["hinten"])
    # schraege Zeichnungen: Umriss der fertigen Form unter die Zeichnung schieben und so die Mitte finden
    alle_v = np.concatenate([t[1] for t in teile])
    alle_f = np.concatenate([t[2] + o for t, o in zip(teile, np.cumsum([0] + [len(t[1]) for t in teile[:-1]]))])
    richtung = {a: (np.cos(np.radians(GRAD[a])), -np.sin(np.radians(GRAD[a]))) for a in ANSICHTEN}   # Bild-rechts in (x, z)
    richtung["hinten"] = (1.0, 0.0)                                                                    # ist gespiegelt gespeichert
    breite = bild["vorne"].shape[1]
    mitte = {"vorne": xc, "hinten": xc, "seite": zc}
    for a in ("seite", "schraeg_vorne", "schraeg_hinten"):
        u = alle_v[:, 0] * richtung[a][0] + alle_v[:, 2] * richtung[a][1]
        pts = np.stack([breite / 2 + u * s, unten - alle_v[:, 1] * s], 1)
        leinwand = np.zeros((hoehe, breite), np.uint8)
        cv2.fillPoly(leinwand, list(np.round(pts[alle_f]).astype(np.int32)), 255)
        pa, pm = eng[a].sum(0).astype(float), (leinwand > 0).sum(0).astype(float)
        beste = max(range(-80, 81), key=lambda d: float((np.roll(pm, d) * pa).sum()))
        if a != "seite":
            mitte[a] = breite / 2 + beste
        log(f"Mitte {a}: aus Umriss {breite / 2 + beste:.1f}" + (f", aus Beinen {zc:.1f}" if a == "seite" else ""))

    def armmaske(a):
        m = FA[a]["haut"] & M[a]
        m[:kragen] = False
        m[int(mk["vorne"][3]):] = False
        m = ndi.binary_opening(m, iterations=3)
        lab, n = ndi.label(m)
        gross = ndi.sum(m, lab, np.arange(1, n + 1))
        return np.isin(lab, 1 + np.flatnonzero(gross > 1500))

    def kasten(m, rand=28):
        c = np.flatnonzero(m.any(0))
        return max(c[0] - rand, 0), min(c[-1] + rand, m.shape[1])

    r0, r1 = max(int(oben) - 28, 0), min(int(unten) + 28, hoehe)
    kacheln = {}                                                         # Name -> (Ansicht, Bild)
    for a in ANSICHTEN:
        k0, k1 = kasten(M[a])
        voll = fuellen(bild[a], M[a])
        if a in ("vorne", "hinten"):
            kacheln[a] = (a, k0, voll[r0:r1, k0:k1], voll[r0:r1, k0:k1])
            continue
        arm = armmaske(a)                                               # Haut der Arme
        weit = ndi.binary_dilation(arm, iterations=8)
        ohne = cv2.inpaint(cv2.cvtColor(bild[a], cv2.COLOR_RGB2BGR), weit.astype(np.uint8) * 255, 9, cv2.INPAINT_TELEA)
        ohne = fuellen(cv2.cvtColor(ohne, cv2.COLOR_BGR2RGB), M[a] & ~weit)     # Kachel fuer den Koerper: Arme uebermalt
        nur_arm = fuellen(bild[a], ndi.binary_closing(arm, iterations=5))            # Kachel fuer die Arme: ueberall Armfarbe
        kacheln[a] = (a, k0, ohne[r0:r1, k0:k1], nur_arm[r0:r1, k0:k1])
    reihen = [[("vorne", 2), ("hinten", 2), ("seite", 2), ("seite", 3)],
              [("schraeg_vorne", 2), ("schraeg_vorne", 3), ("schraeg_hinten", 2), ("schraeg_hinten", 3)]]
    platz, zeilenbilder = {}, []
    for ri, reihe in enumerate(reihen):
        x = 0
        teile_b = []
        for a, welche in reihe:
            b = kacheln[a][welche]
            platz[(a, welche)] = (x, ri * (r1 - r0))
            teile_b.append(b)
            x += b.shape[1]
        zeilenbilder.append(np.concatenate(teile_b, 1))
    Wv = max(z.shape[1] for z in zeilenbilder)
    atlas = np.concatenate([np.pad(z, ((0, 0), (0, Wv - z.shape[1]), (0, 0)), mode="edge") for z in zeilenbilder], 0)
    atlas = cv2.resize(atlas, None, fx=VERKLEINERT, fy=VERKLEINERT, interpolation=cv2.INTER_AREA)
    Hh, W = atlas.shape[:2]
    sk = VERKLEINERT
    abb = {"kv": -s * sk / Hh, "ansichten": []}
    for a in ANSICHTEN:
        k0 = kacheln[a][1]
        px, py = platz[(a, 2)]
        pxa = platz.get((a, 3), platz[(a, 2)])[0]
        abb["ansichten"].append({"name": a, "grad": GRAD[a], "a": richtung[a][0] * s * sk / W, "b": richtung[a][1] * s * sk / W,
                                 "m": (px + mitte[a] - k0) * sk / W, "m_arm": (pxa + mitte[a] - k0) * sk / W, "mv": (py + unten - r0) * sk / Hh})
    bildpfad = f"/tmp/{name}_bemalung.jpg"                             # steckt danach im GLB
    cv2.imwrite(bildpfad, cv2.cvtColor(atlas, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
    log("Bemalung", atlas.shape)

    schreibe(os.path.join(ziel, f"{name}.glb"), name.capitalize(), teile, abb, bildpfad)
    # Kontrollbild
    k = np.concatenate([np.where(M[a][..., None], bild[a], bild[a] // 3 + 120) for a in ("vorne", "seite", "hinten")], 1)
    for a, off in (("vorne", 0), ("seite", 1), ("hinten", 2)):
        k[:, off * 1208:(off + 1) * 1208][schuh[a]] = (k[:, off * 1208:(off + 1) * 1208][schuh[a]] * 0.4 + np.array([0, 255, 0]) * 0.6).astype(np.uint8)
    k[:, 1208:2416][arm_s] = (255, 0, 255)
    k = np.concatenate([k] + [np.where(M[a][..., None], bild[a], bild[a] // 3 + 120) for a in ("schraeg_vorne", "schraeg_hinten")], 1)
    for z in mk["vorne"]:
        k[int(z) - 1:int(z) + 1] = (255, 0, 0)
    cv2.imwrite("/tmp/zk.jpg", cv2.cvtColor(cv2.resize(k, None, fx=0.3, fy=0.3, interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR))


def schreibe(pfad, wurzel, teile, abb, bildpfad):
    """GLB: je Teil Punkte, Normalen, Punktfarbe (r = Seitenansicht erlaubt, g = Konturgewicht, b = Schuh) und
    feste UVs (jedes Dreieck nimmt die Ansicht, die am besten zu seiner Richtung passt)."""
    bilddaten = open(bildpfad, "rb").read()
    g = {"asset": {"version": "2.0", "generator": "depot-9 tools/figur/zeichnung.py"}, "extensionsUsed": ["KHR_materials_unlit"], "scene": 0,
         "scenes": [{"nodes": [0]}], "nodes": [{"name": wurzel, "children": [], "extras": {"abb": abb}}], "meshes": [], "accessors": [], "bufferViews": [],
         "buffers": [{}], "images": [{"bufferView": 0, "mimeType": "image/jpeg"}], "samplers": [{"magFilter": 9729, "minFilter": 9987, "wrapS": 33071, "wrapT": 33071}],
         "textures": [{"source": 0, "sampler": 0}],
         "materials": [{"name": "Zeichnung", "pbrMetallicRoughness": {"baseColorTexture": {"index": 0}, "metallicFactor": 0, "roughnessFactor": 1}, "extensions": {"KHR_materials_unlit": {}}}]}
    blob = bytearray(bilddaten)
    g["bufferViews"].append({"buffer": 0, "byteOffset": 0, "byteLength": len(bilddaten)})

    def acc(arr, typ, comp, ziel, norm=False, mm=False):
        while len(blob) % 4:
            blob.append(0)
        g["bufferViews"].append({"buffer": 0, "byteOffset": len(blob), "byteLength": arr.nbytes, "target": ziel})
        blob.extend(arr.tobytes())
        a = {"bufferView": len(g["bufferViews"]) - 1, "componentType": comp, "count": int(len(arr)), "type": typ}
        if norm:
            a["normalized"] = True
        if mm:
            a["min"], a["max"] = [float(x) for x in arr.min(0)], [float(x) for x in arr.max(0)]
        g["accessors"].append(a)
        return len(g["accessors"]) - 1

    for name, v, f, n, c in teile:
        fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
        fn /= np.linalg.norm(fn, axis=1, keepdims=True) + 1e-12
        seite_ok = c[f, 0].mean(1) > 0.5
        gew = np.stack([np.maximum(fn[:, 2], 0), np.maximum(-fn[:, 2], 0), np.abs(fn[:, 0]) * seite_ok], 1)
        gew[gew.sum(1) < 1e-3, 0] = 1
        sicht = np.argmax(gew, 1)
        schluessel = f * 3 + sicht[:, None]
        einzig, neu = np.unique(schluessel.reshape(-1), return_inverse=True)
        vi, si = einzig // 3, einzig % 3
        V, N, C = v[vi], n[vi], c[vi]
        k = np.array([[x["a"], x["b"], x["m"], x["mv"]] for x in abb["ansichten"][:3]])[si]
        uv = np.column_stack([k[:, 0] * V[:, 0] + k[:, 1] * V[:, 2] + k[:, 2], abb["kv"] * V[:, 1] + k[:, 3]]).astype(np.float32)
        farbe = np.round(np.column_stack([C, np.ones(len(C))]).clip(0, 1) * 255).astype(np.uint8)
        g["meshes"].append({"name": name, "primitives": [{"attributes": {
            "POSITION": acc(V.astype(np.float32), "VEC3", 5126, 34962, mm=True), "NORMAL": acc(N.astype(np.float32), "VEC3", 5126, 34962),
            "TEXCOORD_0": acc(uv, "VEC2", 5126, 34962), "COLOR_0": acc(farbe, "VEC4", 5121, 34962, norm=True)},
            "indices": acc(neu.reshape(-1).astype(np.uint32), "SCALAR", 5125, 34963), "material": 0}]})
        g["nodes"].append({"name": name, "mesh": len(g["meshes"]) - 1})
        g["nodes"][0]["children"].append(len(g["nodes"]) - 1)
    while len(blob) % 4:
        blob.append(0)
    g["buffers"][0]["byteLength"] = len(blob)
    js = json.dumps(g, separators=(",", ":")).encode()
    js += b" " * (-len(js) % 4)
    with open(pfad, "wb") as fh:
        fh.write(struct.pack("<III", 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(blob)))
        fh.write(struct.pack("<II", len(js), 0x4E4F534A) + js)
        fh.write(struct.pack("<II", len(blob), 0x004E4942) + bytes(blob))
    log(pfad, sum(len(t[2]) for t in teile), "Dreiecke,", round(os.path.getsize(pfad) / 1e6, 2), "MB")


if __name__ == "__main__":
    baue(sys.argv[1] if len(sys.argv) > 1 else "mann", sys.argv[2] if len(sys.argv) > 2 else "docs/figur")
