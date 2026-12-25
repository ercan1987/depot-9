"""Schritt 3 von 3: das Viereck-Netz als GLB schreiben und die Zeichnungen als eine feste Textur darauf backen.

Aufruf:  python3 tools/figur/figur.py mann /tmp/fig/netz.npz /tmp/fig/hoch.npz docs/figur
Ergebnis: docs/figur/mann.glb (neun benannte Teile, Material "Zeichnung" mit eingebetteter Textur, unbeleuchtet)
und zur Ansicht dieselbe Textur als docs/figur/mann_textur.jpg.

Die Textur ist fuer jeden Blickwinkel dieselbe. Sie entsteht so: Jeder Bildpunkt der Abwicklung kennt seinen Ort und
seine Richtung auf der Figur. Aus acht Blickrichtungen (fuenf Zeichnungen, drei davon auch gespiegelt) zaehlt jede
Zeichnung umso mehr, je gerader sie auf die Stelle schaut, und nur, wenn die Stelle von dort nicht verdeckt ist.

Im GLB je Teil: POSITION, NORMAL, TEXCOORD_0 und _MERKMAL (y = Konturgewicht 0,4 bis 1; x, z = Kennungen fuer Arm
und Schuh). Die Kanten der Vierecke stehen als Indexpaare in einem eigenen Accessor (mesh.extras.kanten).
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
from raster import zeichne
from zeichnung import ANSICHTEN, GRAD, fuellen, log, maske, zeilenweise

REIHENFOLGE = ["Kopf", "Haare", "Muetze", "Shirt", "Arm_L", "Hose", "Schuh_L"]
GROSS = 2048                                  # Kantenlaenge der Textur
WAS = [0, 3, 2, 4, 1, 4, 2, 3]                # Blick alle 45 Grad -> Nummer der Zeichnung in ANSICHTEN
SPIEGEL = [1, 1, 1, 1, 1, -1, -1, -1]         # ... und ob sie gespiegelt gilt
VORRANG = {"Kopf": 0}                         # das Gesicht kommt ganz aus der Zeichnung von vorne, so weit sie es sieht
SCHAERFE = 10                                 # je hoeher, desto haerter der Wechsel zwischen zwei Zeichnungen
RAND_PX = 10                                  # so nah an einer verdeckenden Kante gilt eine Stelle noch als verdeckt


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
                              v=V, n=N, uv=UV, f=f, q=QQ, kanten=kanten, merkmal=merkmal))
    return teile


def backe(name, teile, ziel):
    """Eine Textur fuer alle Blickwinkel aus den fuenf Zeichnungen."""
    D = lese(name)
    bild, M, eng, FA, mk, kragen = D["bild"], D["M"], D["eng"], D["FA"], D["mk"], D["kragen"]
    s, xc, zc, unten, hoehe, breite = D["s"], D["xc"], D["zc"], D["unten"], D["hoehe"], D["breite"]
    bild["hinten"] = zeilenweise(bild["hinten"], M["hinten"], M["vorne"])     # Rueckansicht je Zeile auf den Umriss von vorne strecken
    M["hinten"] = maske(bild["hinten"])
    eng["hinten"] = ndi.binary_erosion(M["hinten"], iterations=7)
    voll = {a: fuellen(bild[a], eng[a]) for a in ANSICHTEN}                   # Farben ueber den Rand hinaus fortsetzen

    def nur_arm(a):
        """Zeichnung, in der ueberall Armfarbe steht: Die Arme sind duenn, ihre gezeichnete schwarze Aussenkontur wuerde
        sonst einen grossen Teil der Flaeche schwarz faerben. Linien zwischen den Fingern bleiben."""
        m = FA[a]["haut"] & M[a]
        m[:kragen] = False
        m[int(mk["vorne"][3]):] = False
        m = ndi.binary_opening(m, iterations=3)
        lab, n = ndi.label(m)
        gross = ndi.sum(m, lab, np.arange(1, n + 1))
        return fuellen(bild[a], ndi.binary_closing(np.isin(lab, 1 + np.flatnonzero(gross > 1500)), iterations=5))

    arm = {a: nur_arm(a) for a in ANSICHTEN}
    klassen = sorted({t["klasse"] for t in teile})
    off = np.cumsum([0] + [len(t["v"]) for t in teile])
    alle_v = np.concatenate([t["v"] for t in teile])
    alle_n = np.concatenate([t["n"] for t in teile])
    alle_f = np.concatenate([t["f"] + o for t, o in zip(teile, off)])
    f_klasse = np.concatenate([np.full(len(t["f"]), klassen.index(t["klasse"])) for t in teile])
    richtung = {a: (np.cos(np.radians(GRAD[a])), -np.sin(np.radians(GRAD[a]))) for a in ANSICHTEN}   # Bild-rechts in (x, z)
    richtung["hinten"] = (1.0, 0.0)                                                                    # ist gespiegelt gespeichert
    mitte = {"vorne": xc, "hinten": xc, "seite": zc}

    def blick(i, P):
        """Punkte der Figur -> Spalte, Zeile und Tiefe im Bild der Blickrichtung i (0 = vorne, weiter alle 45 Grad)."""
        a = ANSICHTEN[WAS[i]]
        w = np.radians(i * 45)
        d = np.array([np.sin(w), 0, np.cos(w)])
        spalte = mitte[a] + (P[:, 0] * richtung[a][0] * SPIEGEL[i] + P[:, 2] * richtung[a][1]) * s
        return a, d, spalte, unten - P[:, 1] * s, (P @ d) * s

    deckung = {}
    for i in (0, 1, 2, 3, 4):                 # Umriss des Netzes unter die Zeichnung schieben: Mitte der schraegen Blicke
        a = ANSICHTEN[WAS[i]]
        mitte.setdefault(a, breite / 2)
        _, _, spalte, zeile, tiefe = blick(i, alle_v)
        zb, _ = zeichne(np.stack([spalte, zeile, tiefe], 1), alle_f, breite, hoehe)
        lw = zb > -1e8
        if a.startswith("schraeg"):
            pa, pm = eng[a].sum(0).astype(float), lw.sum(0).astype(float)
            beste = max(range(-80, 81), key=lambda dd: float((np.roll(pm, dd) * pa).sum()))
            mitte[a] += beste
            lw = np.roll(lw, beste, 1)
        deckung[a] = round(float((lw & M[a]).sum() / (lw | M[a]).sum()), 3)
    log("Deckung Netz/Zeichnung", deckung)

    # ---- jeder Bildpunkt der Abwicklung: Ort und Richtung auf der Figur (rechte Teile teilen sich die Flaeche der linken)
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
    P = w0[:, None] * alle_v[tri[:, 0]] + w1[:, None] * alle_v[tri[:, 1]] + w2[:, None] * alle_v[tri[:, 2]]
    N = w0[:, None] * alle_n[tri[:, 0]] + w1[:, None] * alle_n[tri[:, 1]] + w2[:, None] * alle_n[tri[:, 2]]
    N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
    kl = k_eigen[idb[ys, xs]]
    log("Abwicklung", len(ys), "Bildpunkte belegt,", round(100 * len(ys) / GROSS ** 2), "% der Textur")

    # ---- acht Blicke: sichtbar (1), vom selben Teil verdeckt (2), sonst (3)
    stufen = [[np.zeros((len(ys), 3), np.float32), np.zeros(len(ys), np.float32)] for _ in range(3)]
    kx, ky = np.zeros((GROSS, GROSS), np.float32), np.zeros((GROSS, GROSS), np.float32)
    kern = np.ones((2 * RAND_PX + 1, 2 * RAND_PX + 1), np.uint8)
    for i in range(8):
        a, d, spalte, zeile, tiefe = blick(i, alle_v)
        zb, vorn = zeichne(np.stack([spalte, zeile, tiefe], 1), alle_f, breite, hoehe)
        zweit = cv2.dilate(zb, kern)                                  # vorderste Tiefe in der Umgebung
        vorn_klasse = np.where(vorn >= 0, f_klasse[np.maximum(vorn, 0)], -1)
        _, _, spalte, zeile, tiefe = blick(i, P)
        kx[ys, xs], ky[ys, xs] = spalte - 0.5, zeile - 0.5
        farbe = cv2.remap(voll[a], kx, ky, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[ys, xs].astype(np.float32)
        ist_arm = kl == klassen.index("Arm")
        farbe[ist_arm] = cv2.remap(arm[a], kx, ky, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[ys, xs][ist_arm]
        c = np.clip(N @ d, 0, 1)
        ci, ri = np.clip(spalte.astype(int), 0, breite - 1), np.clip(zeile.astype(int), 0, hoehe - 1)
        schraeg = np.sqrt(1 - c * c) / np.maximum(c, 0.08)
        sichtbar = tiefe >= zweit[ri, ci] - (0.008 * s + RAND_PX * schraeg * 1.3)
        selbst = vorn_klasse[ri, ci] == kl
        sichtbar |= selbst & (tiefe >= zb[ri, ci] - 0.05 * s)        # dicht hinter dem eigenen Teil (Nase vor Wange, Finger vor Finger): gilt als gesehen
        g = (c ** SCHAERFE).astype(np.float32)
        for name_k, vor in VORRANG.items():
            if i == vor:                                              # weicher Uebergang erst dort, wo die Flaeche fast von der Seite gesehen wird
                t = np.clip((c - 0.15) / 0.20, 0, 1)
                g = np.where(kl == klassen.index(name_k), g * (1 + 1e5 * t * t * (3 - 2 * t)), g).astype(np.float32)
            elif i % 2:                                               # schraege Zeichnungen zeigen dieselben Zuege verschoben: fast ausblenden
                g = np.where(kl == klassen.index(name_k), g * 0.02, g).astype(np.float32)
        for stufe, wahl in zip(stufen, (sichtbar, ~sichtbar & selbst, np.ones(len(g), bool))):
            gw = g * wahl
            stufe[0] += farbe * gw[:, None]
            stufe[1] += gw
    farbe = np.zeros((len(ys), 3), np.float32)
    offen = np.ones(len(ys), bool)
    anteil = []
    for (summe, gewicht), schwelle in ((stufen[0], 1e-4), (stufen[1], 1e-4), (stufen[0], 1e-12), (stufen[2], 1e-12)):
        nimm = offen & (gewicht > schwelle)
        farbe[nimm] = summe[nimm] / gewicht[nimm, None]
        offen &= ~nimm
        anteil.append(round(100 * float(nimm.mean()), 1))
    log("Herkunft in %: sichtbar", anteil[0], "| vom selben Teil verdeckt", anteil[1], "| streifend", anteil[2], "| verdeckt", anteil[3], "| ohne", round(100 * float(offen.mean()), 2))

    # ---- Textur: belegte Punkte setzen, den Rest mit der naechsten Farbe fuellen (kein Durchbluten an den Naehten)
    textur = np.zeros((GROSS, GROSS, 3), np.uint8)
    belegt = np.zeros((GROSS, GROSS), bool)
    gut = ~offen
    textur[ys[gut], xs[gut]] = np.clip(np.round(farbe[gut]), 0, 255).astype(np.uint8)
    belegt[ys[gut], xs[gut]] = True
    _, (iy, ix) = ndi.distance_transform_edt(~belegt, return_indices=True)
    textur = textur[iy, ix]
    pfad = os.path.join(ziel, f"{name}_textur.jpg")
    cv2.imwrite(pfad, cv2.cvtColor(textur, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 90])
    log("Textur", textur.shape, round(os.path.getsize(pfad) / 1e6, 2), "MB")
    return pfad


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
        prim = {"attributes": {"POSITION": acc(t["v"].astype(np.float32), "VEC3", 5126, 34962, mm=True), "NORMAL": acc(t["n"].astype(np.float32), "VEC3", 5126, 34962),
                               "TEXCOORD_0": acc(t["uv"].astype(np.float32), "VEC2", 5126, 34962), "_MERKMAL": acc(t["merkmal"].astype(np.float32), "VEC3", 5126, 34962)},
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
    schreibe(os.path.join(ziel, f"{name}.glb"), name.capitalize(), teile, backe(name, teile, ziel))
