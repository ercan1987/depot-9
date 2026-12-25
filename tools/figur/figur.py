"""Schritt 3 von 3: das Viereck-Netz mit Normalen, UVs und Konturgewicht als GLB schreiben, dazu die Bemalung.

Aufruf:  python3 tools/figur/figur.py mann /tmp/fig/netz.npz /tmp/fig/hoch.npz docs/figur
Ergebnis: docs/figur/mann.glb (reines Netz in benannten Teilen, Material "Ton") und docs/figur/mann_bemalung.jpg
(fuenf Zeichnungen in acht Kacheln). Wo welche Zeichnung liegt, steht im GLB am Wurzelknoten unter extras.abb.

Im GLB je Teil: POSITION, NORMAL, TEXCOORD_0 (abgewickelt, fuer eine spaetere feste Textur) und _MERKMAL
(x = 0 fuer Armhaut, sonst 1; y = Konturgewicht 0,4 bis 1; z = 1 fuer Schuhe). Die Kanten der Vierecke stehen als
Indexpaare in einem eigenen Accessor, dessen Nummer in mesh.extras.kanten steht (fuer die Drahtgitter-Ansicht).
"""
import json
import os
import struct
import sys

import cv2
import numpy as np
from scipy import ndimage as ndi
from scipy.spatial import cKDTree

from lesen import lese
from zeichnung import ANSICHTEN, GRAD, VERKLEINERT, fuellen, log, maske, zeilenweise

REIHENFOLGE = ["Kopf", "Haare", "Muetze", "Shirt", "Arm_L", "Hose", "Schuh_L"]


def lade_teile(netz, hoch):
    d, h = np.load(netz), np.load(hoch)
    teile = []
    for name in REIHENFOLGE:
        v, lv, ps, uv = d[name + "_v"].astype(np.float64), d[name + "_lv"], d[name + "_ps"], d[name + "_uv"]
        q = lv[ps[:, None] + np.arange(4)]                         # Vierecke als Ecken
        loop = ps[:, None] + np.arange(4)
        p = v[q]
        fn = np.cross(p[:, 2] - p[:, 0], p[:, 3] - p[:, 1])        # flaechengewichtete Normalen
        n = np.zeros_like(v)
        for i in range(4):
            np.add.at(n, q[:, i], fn)
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
        # Konturgewicht aus der Dicke: Punkte ein Stueck nach innen schieben und den Abstand zur Oberflaeche messen
        baum = cKDTree(h[name + "_v"])
        kontur = np.ones(len(v))
        for t in (0.006, 0.012, 0.020):
            kontur = np.minimum(kontur, baum.query(v - n * t)[0] / t)
        kontur = np.clip(kontur, 0.4, 1.0)
        for _ in range(2):                                          # leicht glaetten, damit die Kontur nicht springt
            summe, zahl = kontur.copy(), np.ones(len(v))
            for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)):
                np.add.at(summe, q[:, a], kontur[q[:, b]]); np.add.at(zahl, q[:, a], 1)
                np.add.at(summe, q[:, b], kontur[q[:, a]]); np.add.at(zahl, q[:, b], 1)
            kontur = summe / zahl
        # Ecken an UV-Naehten verdoppeln
        schluessel = np.column_stack([lv[loop].reshape(-1), np.round(uv[loop].reshape(-1, 2) * 16384).astype(np.int64)])
        einzig, erste, neu = np.unique(schluessel, axis=0, return_index=True, return_inverse=True)
        vi = einzig[:, 0]
        Q = neu.reshape(-1, 4)
        UV = uv[loop].reshape(-1, 2)[erste]
        erst_von = np.full(len(v), -1, np.int64)
        erst_von[vi[::-1]] = np.arange(len(vi))[::-1]
        kanten = erst_von[d[name + "_e"]]
        art = [0.0 if name.startswith("Arm") else 1.0, 1.0 if name.startswith("Schuh") else 0.0]
        seiten = (("_L", 1), ("_R", -1)) if name.endswith("_L") else (("", 1),)
        for endung, sp in seiten:
            V, N = v[vi] * [sp, 1, 1], n[vi] * [sp, 1, 1]
            QQ = Q if sp > 0 else Q[:, ::-1]
            a, b, c, e = (V[QQ[:, i]] for i in range(4))
            kurz = (np.linalg.norm(a - c, axis=1) <= np.linalg.norm(b - e, axis=1))[:, None]
            f = np.where(np.repeat(kurz, 6, 1), QQ[:, [0, 1, 2, 0, 2, 3]], QQ[:, [0, 1, 3, 1, 2, 3]]).reshape(-1, 3)
            merkmal = np.column_stack([np.full(len(V), art[0]), kontur[vi], np.full(len(V), art[1])])
            teile.append(dict(name=name[:-2] + endung if endung else name, v=V, n=N, uv=UV, f=f, q=QQ, kanten=kanten, merkmal=merkmal))
    return teile


def bemalung(name, teile, ziel):
    """Die fuenf Zeichnungen in ein Bild legen und fuer jede merken, wie ein Punkt der Figur darauf faellt."""
    D = lese(name)
    bild, M, FA, eng, mk = D["bild"], D["M"], D["FA"], D["eng"], D["mk"]
    s, xc, zc, oben, unten, hoehe, breite, kragen = D["s"], D["xc"], D["zc"], D["oben"], D["unten"], D["hoehe"], D["breite"], D["kragen"]
    bild["hinten"] = zeilenweise(bild["hinten"], M["hinten"], M["vorne"])     # Rueckansicht je Zeile auf den Umriss von vorne strecken
    M["hinten"] = maske(bild["hinten"])
    alle_v = np.concatenate([t["v"] for t in teile])
    alle_f = np.concatenate([t["f"] + o for t, o in zip(teile, np.cumsum([0] + [len(t["v"]) for t in teile[:-1]]))])
    richtung = {a: (np.cos(np.radians(GRAD[a])), -np.sin(np.radians(GRAD[a]))) for a in ANSICHTEN}   # Bild-rechts in (x, z)
    richtung["hinten"] = (1.0, 0.0)                                                                    # ist gespiegelt gespeichert
    mitte = {"vorne": xc, "hinten": xc, "seite": zc}
    deckung = {}
    for a in ANSICHTEN:                       # Umriss des Netzes unter die Zeichnung schieben: so findet sich die Mitte der schraegen Blicke
        u = alle_v[:, 0] * richtung[a][0] + alle_v[:, 2] * richtung[a][1]
        if a == "hinten":
            u = alle_v[:, 0]
        pts = np.stack([breite / 2 + u * s, unten - alle_v[:, 1] * s], 1)
        leinwand = np.zeros((hoehe, breite), np.uint8)
        for dreieck in np.round(pts[alle_f]).astype(np.int32):          # einzeln fuellen: fillPoly wuerde Vorder- gegen Rueckseite aufrechnen
            cv2.fillConvexPoly(leinwand, dreieck, 255)
        pa, pm = eng[a].sum(0).astype(float), (leinwand > 0).sum(0).astype(float)
        beste = max(range(-80, 81), key=lambda dd: float((np.roll(pm, dd) * pa).sum()))
        if a.startswith("schraeg"):
            mitte[a] = breite / 2 + beste
        lw = np.roll(leinwand > 0, int(round(mitte[a] - breite / 2)), 1)
        deckung[a] = round(float((lw & M[a]).sum() / (lw | M[a]).sum()), 3)
    log("Deckung Netz/Zeichnung", deckung, "Mitte", {a: round(float(m), 1) for a, m in mitte.items()})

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
    kacheln = {}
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
        x, stuecke = 0, []
        for a, welche in reihe:
            b = kacheln[a][welche]
            platz[(a, welche)] = (x, ri * (r1 - r0))
            stuecke.append(b)
            x += b.shape[1]
        zeilenbilder.append(np.concatenate(stuecke, 1))
    Wv = max(z.shape[1] for z in zeilenbilder)
    atlas = np.concatenate([np.pad(z, ((0, 0), (0, Wv - z.shape[1]), (0, 0)), mode="edge") for z in zeilenbilder], 0)
    atlas = cv2.resize(atlas, None, fx=VERKLEINERT, fy=VERKLEINERT, interpolation=cv2.INTER_AREA)
    Hh, W = atlas.shape[:2]
    sk = VERKLEINERT
    abb = {"bild": f"{name}_bemalung.jpg", "kv": -s * sk / Hh, "ansichten": []}
    for a in ANSICHTEN:
        k0 = kacheln[a][1]
        px, py = platz[(a, 2)]
        pxa = platz.get((a, 3), platz[(a, 2)])[0]
        abb["ansichten"].append({"name": a, "grad": GRAD[a], "a": richtung[a][0] * s * sk / W, "b": richtung[a][1] * s * sk / W,
                                 "m": (px + mitte[a] - k0) * sk / W, "m_arm": (pxa + mitte[a] - k0) * sk / W, "mv": (py + unten - r0) * sk / Hh})
    cv2.imwrite(os.path.join(ziel, abb["bild"]), cv2.cvtColor(atlas, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
    log("Bemalung", atlas.shape)
    return abb


def schreibe(pfad, wurzel, teile, abb):
    zahl = {"vierecke": int(sum(len(t["q"]) for t in teile)), "dreiecke": int(sum(len(t["f"]) for t in teile)),
            "ecken": int(sum(len(t["v"]) for t in teile)), "teile": len(teile)}
    g = {"asset": {"version": "2.0", "generator": "depot-9 tools/figur/figur.py"}, "scene": 0, "scenes": [{"nodes": [0]}],
         "nodes": [{"name": wurzel, "children": [], "extras": {"abb": abb, "netz": zahl}}], "meshes": [], "accessors": [], "bufferViews": [], "buffers": [{}],
         "materials": [{"name": "Ton", "pbrMetallicRoughness": {"baseColorFactor": [0.72, 0.70, 0.66, 1.0], "metallicFactor": 0, "roughnessFactor": 0.9}}]}
    blob = bytearray()

    def acc(arr, typ, comp, ziel=None, mm=False):
        while len(blob) % 4:
            blob.append(0)
        bv = {"buffer": 0, "byteOffset": len(blob), "byteLength": arr.nbytes}
        if ziel:
            bv["target"] = ziel
        g["bufferViews"].append(bv)
        blob.extend(arr.tobytes())
        a = {"bufferView": len(g["bufferViews"]) - 1, "componentType": comp, "count": int(len(arr)), "type": typ}
        if mm:
            a["min"], a["max"] = [float(x) for x in arr.min(0)], [float(x) for x in arr.max(0)]
        g["accessors"].append(a)
        return len(g["accessors"]) - 1

    for t in teile:
        uv = np.column_stack([t["uv"][:, 0], 1 - t["uv"][:, 1]])       # glTF zaehlt v von oben
        prim = {"attributes": {"POSITION": acc(t["v"].astype(np.float32), "VEC3", 5126, 34962, mm=True), "NORMAL": acc(t["n"].astype(np.float32), "VEC3", 5126, 34962),
                               "TEXCOORD_0": acc(uv.astype(np.float32), "VEC2", 5126, 34962), "_MERKMAL": acc(t["merkmal"].astype(np.float32), "VEC3", 5126, 34962)},
                "indices": acc(t["f"].reshape(-1).astype(np.uint32), "SCALAR", 5125, 34963), "material": 0}
        g["meshes"].append({"name": t["name"], "primitives": [prim], "extras": {"kanten": acc(t["kanten"].reshape(-1).astype(np.uint32), "SCALAR", 5125), "vierecke": int(len(t["q"]))}})
        g["nodes"].append({"name": t["name"], "mesh": len(g["meshes"]) - 1})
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
    log(pfad, zahl, round(os.path.getsize(pfad) / 1e6, 2), "MB", {t["name"]: len(t["q"]) for t in teile})


if __name__ == "__main__":
    name, netz, hoch, ziel = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    teile = lade_teile(netz, hoch)
    abb = bemalung(name, teile, ziel)
    schreibe(os.path.join(ziel, f"{name}.glb"), name.capitalize(), teile, abb)
