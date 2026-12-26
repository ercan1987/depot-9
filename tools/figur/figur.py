"""Schritt 3 von 3: das Viereck-Netz als GLB schreiben, mit einer Textur, die direkt auf dem Modell gemalt ist.

Aufruf:  python3 tools/figur/figur.py mann NETZ.npz HOCH.npz docs/figur
         (NETZ: tools/figur/stand/mann_netz.npz ist das abgenommene Netz; HOCH kommt aus form.py)
Ergebnis: docs/figur/mann.glb (neun benannte Teile, Material "Zeichnung" mit eingebetteter Textur, unbeleuchtet)
und zur Ansicht dieselbe Textur als docs/figur/mann_textur.jpg. Gemalt wird in malen.py.

Im GLB je Teil: POSITION, NORMAL, TEXCOORD_0 und _MERKMAL (y = Konturgewicht 0,4 bis 1; x, z = Kennungen fuer Arm
und Schuh). Die Kanten der Vierecke stehen als Indexpaare in einem eigenen Accessor (mesh.extras.kanten).
"""
import json
import os
import struct
import sys

import numpy as np

import skelett
from scipy.spatial import cKDTree

from raster import zeichne
from zeichnung import log

REIHENFOLGE = ["Kopf", "Haare", "Muetze", "Shirt", "Arm_L", "Hose", "Schuh_L"]
GROSS = 2560                                  # Kantenlaenge der Textur (bis zur sechsten Fassung 2048)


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
        if name == "Kopf":                                          # die Nase bekommt nur eine feine Kontur, so duenn wie die gemalten Linien
            nase = (v[:, 2] > 0.1075) & (np.abs(v[:, 0]) < 0.027) & (v[:, 1] > 1.549) & (v[:, 1] < 1.612)
            kontur[nase] = 0.17
        for _ in range(2):                                          # leicht glaetten, damit die Kontur nicht springt
            summe, zahl = kontur.copy(), np.ones(len(v))
            for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)):
                np.add.at(summe, q[:, a], kontur[q[:, b]]); np.add.at(zahl, q[:, a], 1)
                np.add.at(summe, q[:, b], kontur[q[:, a]]); np.add.at(zahl, q[:, b], 1)
            kontur = summe / zahl
        # Woelbung: wie stark die Normalen zu den Nachbarn auseinanderlaufen (+ = Kuppe, - = Mulde), in 1/m
        woelb, zahl = np.zeros(len(v)), np.zeros(len(v))
        for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)):
            dp, dn = v[q[:, b]] - v[q[:, a]], n[q[:, b]] - n[q[:, a]]
            w = (dn * dp).sum(1) / ((dp * dp).sum(1) + 1e-12)
            for e in (a, b):
                np.add.at(woelb, q[:, e], w); np.add.at(zahl, q[:, e], 1)
        woelb /= np.maximum(zahl, 1)
        summe, zahl = woelb.copy(), np.ones(len(v))
        for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)):
            np.add.at(summe, q[:, a], woelb[q[:, b]]); np.add.at(zahl, q[:, a], 1)
            np.add.at(summe, q[:, b], woelb[q[:, a]]); np.add.at(zahl, q[:, b], 1)
        woelb = summe / zahl
        # Ecken an UV-Naehten verdoppeln
        schluessel = np.column_stack([lv[loop].reshape(-1), np.round(uv[loop].reshape(-1, 2) * 16384).astype(np.int64)])
        einzig, erste, neu = np.unique(schluessel, axis=0, return_index=True, return_inverse=True)
        vi = einzig[:, 0]
        Q = neu.reshape(-1, 4)
        UV = uv[loop].reshape(-1, 2)[erste]
        UV = np.column_stack([UV[:, 0], 1 - UV[:, 1]])              # glTF zaehlt v von oben, wie die Zeilen der Textur
        kanten = np.unique(np.sort(np.concatenate([Q[:, [0, 1]], Q[:, [1, 2]], Q[:, [2, 3]], Q[:, [3, 0]]]), 1), axis=0)   # je Insel der Abwicklung
        art = [0.0 if name.startswith("Arm") else 1.0, 1.0 if name.startswith("Schuh") else 0.0]
        seiten = (("_L", 1), ("_R", -1)) if name.endswith("_L") else (("", 1),)
        for endung, sp in seiten:
            V, N = v[vi] * [sp, 1, 1], n[vi] * [sp, 1, 1]
            QQ = Q if sp > 0 else Q[:, ::-1]
            a, b, c, e = (V[QQ[:, i]] for i in range(4))
            kurz = (np.linalg.norm(a - c, axis=1) <= np.linalg.norm(b - e, axis=1))[:, None]
            f = np.where(np.repeat(kurz, 6, 1), QQ[:, [0, 1, 2, 0, 2, 3]], QQ[:, [0, 1, 3, 1, 2, 3]]).reshape(-1, 3)
            merkmal = np.column_stack([np.full(len(V), art[0]), kontur[vi], np.full(len(V), art[1])])
            teile.append(dict(name=name[:-2] + endung if endung else name, klasse=name.split("_")[0], gespiegelt=sp < 0,
                              v=V, n=N, uv=UV, f=f, q=QQ, kanten=kanten, merkmal=merkmal, woelb=woelb[vi]))
    return teile


def abwicklung(teile):
    """Jeder belegte Bildpunkt der Textur: Ort, Richtung und Teil auf der Figur. Rechte Teile teilen sich die Flaeche der linken."""
    klassen = sorted({t["klasse"] for t in teile})
    off = np.cumsum([0] + [len(t["v"]) for t in teile])
    alle_v = np.concatenate([t["v"] for t in teile])
    alle_n = np.concatenate([t["n"] for t in teile])
    alle_w = np.concatenate([t["woelb"] for t in teile])
    alle_f = np.concatenate([t["f"] + o for t, o in zip(teile, off)])
    eigen = [k for k, t in enumerate(teile) if not t["gespiegelt"]]
    uv_alle = np.concatenate([t["uv"] for t in teile]) * GROSS
    f_eigen = np.concatenate([teile[k]["f"] + off[k] for k in eigen])
    k_eigen = np.concatenate([np.full(len(teile[k]["f"]), klassen.index(teile[k]["klasse"])) for k in eigen])
    _, idb = zeichne(np.column_stack([uv_alle, np.zeros(len(uv_alle))]), f_eigen, GROSS, GROSS)
    ys, xs = np.nonzero(idb >= 0)
    tri = f_eigen[idb[ys, xs]]
    A, B, C = uv_alle[tri[:, 0]], uv_alle[tri[:, 1]], uv_alle[tri[:, 2]]
    px, py = xs + 0.5, ys + 0.5
    fl = (B[:, 0] - A[:, 0]) * (C[:, 1] - A[:, 1]) - (B[:, 1] - A[:, 1]) * (C[:, 0] - A[:, 0])
    w0 = ((B[:, 0] - px) * (C[:, 1] - py) - (B[:, 1] - py) * (C[:, 0] - px)) / fl
    w1 = ((C[:, 0] - px) * (A[:, 1] - py) - (C[:, 1] - py) * (A[:, 0] - px)) / fl
    w2 = 1 - w0 - w1
    mische = lambda a: w0[:, None] * a[tri[:, 0]] + w1[:, None] * a[tri[:, 1]] + w2[:, None] * a[tri[:, 2]]
    P, N = mische(alle_v), mische(alle_n)
    N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
    woelb = mische(alle_w[:, None])[:, 0]
    log("Abwicklung", len(ys), "Bildpunkte belegt,", round(100 * len(ys) / GROSS ** 2), "% der Textur")
    return dict(ys=ys, xs=xs, P=P.astype(np.float32), N=N.astype(np.float32), woelb=woelb.astype(np.float32), kl=k_eigen[idb[ys, xs]],
                klassen=klassen, alle_v=alle_v, alle_f=alle_f, gross=GROSS)


def schreibe(pfad, wurzel, teile, bildpfad):
    zahl = {"vierecke": int(sum(len(t["q"]) for t in teile)), "dreiecke": int(sum(len(t["f"]) for t in teile)),
            "ecken": int(sum(len(t["v"]) for t in teile)), "teile": len(teile)}
    bilddaten = open(bildpfad, "rb").read()
    g = {"asset": {"version": "2.0", "generator": "depot-9 tools/figur/figur.py"}, "extensionsUsed": ["KHR_materials_unlit"], "scene": 0, "scenes": [{"nodes": [0]}],
         "nodes": [{"name": wurzel, "children": [], "extras": {"netz": zahl}}], "meshes": [], "accessors": [], "buffers": [{}],
         "bufferViews": [{"buffer": 0, "byteOffset": 0, "byteLength": len(bilddaten)}], "images": [{"bufferView": 0, "mimeType": "image/jpeg", "name": "Zeichnung"}],
         "samplers": [{"magFilter": 9729, "minFilter": 9987, "wrapS": 33071, "wrapT": 33071}], "textures": [{"source": 0, "sampler": 0}],
         "materials": [{"name": "Zeichnung", "pbrMetallicRoughness": {"baseColorTexture": {"index": 0}, "metallicFactor": 0, "roughnessFactor": 1}, "extensions": {"KHR_materials_unlit": {}}}]}
    blob = bytearray(bilddaten)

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
        # TEXCOORD_1 traegt dieselben Kennwerte wie _MERKMAL (x = Art, y = Konturstaerke): Godot liest eigene Attribute nicht, UV2 schon
        prim = {"attributes": {"POSITION": acc(t["v"].astype(np.float32), "VEC3", 5126, 34962, mm=True), "NORMAL": acc(t["n"].astype(np.float32), "VEC3", 5126, 34962),
                               "TEXCOORD_0": acc(t["uv"].astype(np.float32), "VEC2", 5126, 34962), "_MERKMAL": acc(t["merkmal"].astype(np.float32), "VEC3", 5126, 34962),
                               "TEXCOORD_1": acc(np.ascontiguousarray(t["merkmal"][:, :2]).astype(np.float32), "VEC2", 5126, 34962),
                               "JOINTS_0": acc(np.ascontiguousarray(t["j"]).astype(np.uint8), "VEC4", 5121, 34962), "WEIGHTS_0": acc(t["w"].astype(np.float32), "VEC4", 5126, 34962)},
                "indices": acc(t["f"].reshape(-1).astype(np.uint32), "SCALAR", 5125, 34963), "material": 0}
        g["meshes"].append({"name": t["name"], "primitives": [prim], "extras": {"kanten": acc(t["kanten"].reshape(-1).astype(np.uint32), "SCALAR", 5125), "vierecke": int(len(t["q"]))}})
        g["nodes"].append({"name": t["name"], "mesh": len(g["meshes"]) - 1, "skin": 0})
        g["scenes"][0]["nodes"].append(len(g["nodes"]) - 1)        # Netze mit Haut stehen laut glTF neben der Wurzel, nicht darunter
    skelett.haut(g, acc, teile)
    g["nodes"][0]["extras"]["knochen"] = len(skelett.NAMEN)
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
    import cv2
    from malen import male
    name, netz, hoch, ziel = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    teile = skelett.gewichte(lade_teile(netz, hoch))
    textur = male(abwicklung(teile), name)
    bildpfad = os.path.join(ziel, f"{name}_textur.jpg")
    cv2.imwrite(bildpfad, cv2.cvtColor(textur, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
    schreibe(os.path.join(ziel, f"{name}.glb"), name.capitalize(), teile, bildpfad)
