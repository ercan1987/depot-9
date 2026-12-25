"""Bausteine fuer die Figuren: Dichtefelder (SDF) -> Netz, Tintenstriche, GLB-Ausgabe.

Alle Masse in Metern, Y nach oben, die Figur schaut nach +Z.
"""
import json
import struct

import numpy as np
import pyfqmr
from scipy import ndimage
from skimage import measure

F = np.float32


# ---------------------------------------------------------------- Abstaende
def smin(a, b, k):
    if k <= 0:
        return np.minimum(a, b)
    h = np.maximum(k - np.abs(a - b), 0) / k
    return np.minimum(a, b) - h * h * k * 0.25


def smax(a, b, k):
    return -smin(-a, -b, k)


def kugel(c, r):
    c = np.asarray(c, F)
    return lambda X, Y, Z: np.sqrt((X - c[0]) ** 2 + (Y - c[1]) ** 2 + (Z - c[2]) ** 2) - r


def ei(c, r):
    """Ellipsoid mit Halbachsen r."""
    c = np.asarray(c, F)
    r = np.asarray(r, F)

    def f(X, Y, Z):
        x, y, z = (X - c[0]), (Y - c[1]), (Z - c[2])
        k0 = np.sqrt((x / r[0]) ** 2 + (y / r[1]) ** 2 + (z / r[2]) ** 2)
        k1 = np.sqrt((x / r[0] ** 2) ** 2 + (y / r[1] ** 2) ** 2 + (z / r[2] ** 2) ** 2)
        return np.where(k1 > 1e-9, k0 * (k0 - 1.0) / np.maximum(k1, 1e-9), -min(r))

    return f


def kegel(a, b, ra, rb):
    """Kapsel von a nach b mit Radius ra -> rb."""
    a = np.asarray(a, F)
    b = np.asarray(b, F)
    ba = b - a
    l2 = float(ba @ ba) + 1e-12

    def f(X, Y, Z):
        x, y, z = X - a[0], Y - a[1], Z - a[2]
        t = np.clip((x * ba[0] + y * ba[1] + z * ba[2]) / l2, 0, 1)
        dx, dy, dz = x - t * ba[0], y - t * ba[1], z - t * ba[2]
        return np.sqrt(dx * dx + dy * dy + dz * dz) - (ra + (rb - ra) * t)

    return f


def kasten(c, b, r=0.0):
    """Quader mit Halbmassen b und Kantenrundung r."""
    c = np.asarray(c, F)
    b = np.asarray(b, F) - r

    def f(X, Y, Z):
        qx, qy, qz = np.abs(X - c[0]) - b[0], np.abs(Y - c[1]) - b[1], np.abs(Z - c[2]) - b[2]
        aus = np.sqrt(np.maximum(qx, 0) ** 2 + np.maximum(qy, 0) ** 2 + np.maximum(qz, 0) ** 2)
        return aus + np.minimum(np.maximum(qx, np.maximum(qy, qz)), 0) - r

    return f


def ebene(p, n):
    """Halbraum: negativ auf der Seite, von der n wegzeigt."""
    p = np.asarray(p, F)
    n = np.asarray(n, F)
    n = n / np.linalg.norm(n)
    return lambda X, Y, Z: (X - p[0]) * n[0] + (Y - p[1]) * n[1] + (Z - p[2]) * n[2]


def gedreht(f, M, c=(0, 0, 0)):
    """f in einem um c gedrehten Rahmen (Spalten von M = Achsen des Rahmens)."""
    M = np.asarray(M, F)
    c = np.asarray(c, F)

    def g(X, Y, Z):
        x, y, z = X - c[0], Y - c[1], Z - c[2]
        u = x * M[0, 0] + y * M[1, 0] + z * M[2, 0]
        v = x * M[0, 1] + y * M[1, 1] + z * M[2, 1]
        w = x * M[0, 2] + y * M[1, 2] + z * M[2, 2]
        return f(u, v, w)

    return g


def vereint(*fs, k=0.0):
    def g(X, Y, Z):
        d = fs[0](X, Y, Z)
        for f in fs[1:]:
            d = smin(d, f(X, Y, Z), k)
        return d

    return g


def geschnitten(*fs, k=0.0):
    def g(X, Y, Z):
        d = fs[0](X, Y, Z)
        for f in fs[1:]:
            d = smax(d, f(X, Y, Z), k)
        return d

    return g


def rx(a):
    c, s = np.cos(a), np.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]], F)


def ry(a):
    c, s = np.cos(a), np.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]], F)


def rz(a):
    c, s = np.cos(a), np.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], F)


# ------------------------------------------------------------------- Feld
class Feld:
    """Dichtefeld auf einem Gitter. Teile werden nur in ihrem Kasten gerechnet."""

    def __init__(self, lo, hi, h):
        self.lo = np.asarray(lo, F)
        self.h = float(h)
        self.n = (np.ceil((np.asarray(hi, F) - self.lo) / h).astype(int) + 1)
        self.d = np.full(self.n, 9.0, F)
        self.ax = [self.lo[i] + self.h * np.arange(self.n[i], dtype=F) for i in range(3)]

    def _aus(self, lo, hi):
        sl = []
        for i in range(3):
            a = int(max(0, np.floor((lo[i] - self.lo[i]) / self.h)))
            b = int(min(self.n[i], np.ceil((hi[i] - self.lo[i]) / self.h) + 1))
            sl.append(slice(a, max(a, b)))
        P = np.meshgrid(self.ax[0][sl[0]], self.ax[1][sl[1]], self.ax[2][sl[2]], indexing="ij", sparse=True)
        return tuple(sl), P

    def _kasten(self, lo, hi, k):
        if lo is None:
            return self.lo, self.lo + self.h * self.n
        rand = 1.5 * k + 4 * self.h
        return np.asarray(lo, F) - rand, np.asarray(hi, F) + rand

    def dazu(self, f, lo=None, hi=None, k=0.0):
        sl, P = self._aus(*self._kasten(lo, hi, k))
        d = np.broadcast_to(f(*P), self.d[sl].shape).astype(F)
        self.d[sl] = smin(self.d[sl], d, k)
        return self

    def weg(self, f, lo=None, hi=None, k=0.0):
        sl, P = self._aus(*self._kasten(lo, hi, k))
        d = np.broadcast_to(f(*P), self.d[sl].shape).astype(F)
        self.d[sl] = smax(self.d[sl], -d, k)
        return self

    def nur(self, f, k=0.0):
        P = np.meshgrid(*self.ax, indexing="ij", sparse=True)
        self.d = smax(self.d, np.broadcast_to(f(*P), self.d.shape).astype(F), k)
        return self

    def schieb(self, f):
        """d -= f(P): Falten, Rippen und andere Auftraege."""
        P = np.meshgrid(*self.ax, indexing="ij", sparse=True)
        self.d = (self.d - np.broadcast_to(f(*P), self.d.shape)).astype(F)
        return self

    # -------- Abtasten
    def wert(self, p):
        q = ((np.asarray(p, F) - self.lo) / self.h).T
        return ndimage.map_coordinates(self.d, q, order=1, mode="nearest")

    def gefaelle(self, p):
        p = np.asarray(p, F)
        e = self.h
        g = np.stack([self.wert(p + np.eye(3, dtype=F)[i] * e) - self.wert(p - np.eye(3, dtype=F)[i] * e) for i in range(3)], 1)
        return g / (np.linalg.norm(g, axis=1, keepdims=True) + 1e-9)

    def auf(self, p, n=8):
        """Punkte auf die Oberflaeche ziehen (muessen nah dran starten)."""
        p = np.array(p, F)
        for _ in range(n):
            p = p - self.gefaelle(p) * self.wert(p)[:, None]
        return p

    def strahl(self, start, ziel, schritt=None):
        """Erster Treffer auf dem Weg start -> ziel (start liegt draussen)."""
        start = np.asarray(start, F)
        ziel = np.asarray(ziel, F)
        s = schritt or self.h * 0.5
        n = int(np.linalg.norm(ziel - start) / s) + 2
        t = np.linspace(0, 1, n, dtype=F)
        pts = start[None] + t[:, None] * (ziel - start)[None]
        d = self.wert(pts)
        i = np.argmax(d < 0)
        if d[i] >= 0:
            return None
        if i == 0:
            return pts[0]
        a = d[i - 1] / (d[i - 1] - d[i])
        return pts[i - 1] + a * (pts[i] - pts[i - 1])

    # -------- Netz
    def netz(self, ziel=None, glatt=0):
        v, f, _, _ = measure.marching_cubes(self.d, 0.0, spacing=(self.h,) * 3, gradient_direction="ascent")
        v = v.astype(F) + self.lo
        f = f.astype(np.int64)
        if _volumen(v, f) < 0:
            f = f[:, ::-1]
        if ziel and len(f) > ziel:
            s = pyfqmr.Simplify()
            s.setMesh(v.astype(np.float64), f.astype(np.int32))
            s.simplify_mesh(target_count=int(ziel), aggressiveness=5, preserve_border=True, verbose=False)
            v, f, _ = s.getMesh()
            v = v.astype(F)
            f = f.astype(np.int64)
        v, f = _aufraeumen(v, f)
        for _ in range(glatt):
            v = self.auf(v, 2)
        return Netz(v, f)


def _volumen(v, f):
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    return float(np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6.0)


def _aufraeumen(v, f):
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    ok = np.linalg.norm(np.cross(b - a, c - a), axis=1) > 1e-12
    f = f[ok]
    benutzt = np.zeros(len(v), bool)
    benutzt[f] = True
    neu = np.cumsum(benutzt) - 1
    return v[benutzt], neu[f]


def normalen(v, f):
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    fn = np.cross(b - a, c - a)
    n = np.zeros_like(v)
    for i in range(3):
        np.add.at(n, f[:, i], fn)
    return (n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12)).astype(F)


class Netz:
    """v Punkte, f Dreiecke, n Normalen, c Farbe (sRGB), k Konturgewicht je Punkt (0..1)."""

    def __init__(self, v, f, farbe=None, n=None, k=None):
        self.v = np.asarray(v, F)
        self.f = np.asarray(f, np.int64)
        self.n = normalen(self.v, self.f) if n is None else np.asarray(n, F)
        self.c = np.ones((len(self.v), 3), F) if farbe is None else np.asarray(farbe, F)
        self.k = np.ones(len(self.v), F) if k is None else np.asarray(k, F)

    def faerbe(self, c):
        """c: Farbe (r,g,b in sRGB 0..1) oder Funktion(v) -> (N,3)."""
        c = c(self.v) if callable(c) else np.broadcast_to(np.asarray(c, F), (len(self.v), 3))
        self.c = np.array(c, F)
        return self

    def kontur(self, k):
        """k: Gewicht oder Funktion(v) -> (N,). Macht die schwarze Kontur stellenweise duenner."""
        self.k = np.clip(k(self.v) if callable(k) else np.full(len(self.v), k, F), 0, 1).astype(F)
        return self

    def gespiegelt(self):
        v = self.v * np.array([-1, 1, 1], F)
        n = self.n * np.array([-1, 1, 1], F)
        return Netz(v, self.f[:, ::-1], self.c.copy(), n, self.k.copy())

    def bewegt(self, M=None, t=(0, 0, 0), s=1.0):
        M = np.eye(3, dtype=F) if M is None else np.asarray(M, F)
        return Netz((self.v * s) @ M.T + np.asarray(t, F), self.f, self.c.copy(), self.n @ M.T, self.k.copy())

    @staticmethod
    def zusammen(netze):
        netze = [m for m in netze if m is not None and len(m.f)]
        if not netze:
            return None
        v, f, n, c, k, o = [], [], [], [], [], 0
        for m in netze:
            v.append(m.v)
            f.append(m.f + o)
            n.append(m.n)
            c.append(m.c)
            k.append(m.k)
            o += len(m.v)
        return Netz(np.concatenate(v), np.concatenate(f), np.concatenate(c), np.concatenate(n), np.concatenate(k))


# ---------------------------------------------------------- Tintenstriche
def glaetten(p, runden=2):
    p = np.asarray(p, F)
    for _ in range(runden):
        q = np.empty((len(p) * 2 - 1, 3), F)
        q[0::2] = p
        q[1::2] = (p[:-1] + p[1:]) * 0.5
        q[2:-1:2] = (q[1:-2:2] + q[3::2]) * 0.25 + p[1:-1] * 0.5
        p = q
    return p


def neu_abtasten(p, schritt):
    p = np.asarray(p, F)
    l = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])
    n = max(3, int(l[-1] / schritt) + 1)
    t = np.linspace(0, l[-1], n)
    return np.stack([np.interp(t, l, p[:, i]) for i in range(3)], 1).astype(F), t / max(l[-1], 1e-9)


def strich(p, nrm, breite, spitz=(0.25, 0.25), hoch=0.42, heben=0.0, seiten=8, ende=0.12):
    """Gemalter Strich: flaches Band entlang der Punkte p, liegt auf der Flaeche (Normalen nrm).

    breite: halbe Strichbreite; spitz: Anteil der Laenge, ueber den Anfang und Ende auslaufen.
    """
    p = np.asarray(p, F)
    nrm = np.asarray(nrm, F)
    n = len(p)
    l = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])
    t = l / max(l[-1], 1e-9)
    w = np.ones(n, F)
    if spitz[0] > 0:
        w = np.minimum(w, ende + (1 - ende) * np.clip(t / spitz[0], 0, 1) ** 0.7)
    if spitz[1] > 0:
        w = np.minimum(w, ende + (1 - ende) * np.clip((1 - t) / spitz[1], 0, 1) ** 0.7)
    tang = np.gradient(p, axis=0)
    tang /= np.linalg.norm(tang, axis=1, keepdims=True) + 1e-9
    quer = np.cross(nrm, tang)
    quer /= np.linalg.norm(quer, axis=1, keepdims=True) + 1e-9
    auf = np.cross(tang, quer)
    a = np.linspace(0, 2 * np.pi, seiten, endpoint=False)
    v = []
    for i in range(n):
        r = breite * w[i]
        mitte = p[i] + auf[i] * heben
        v.append(mitte[None] + np.cos(a)[:, None] * quer[i][None] * r + np.sin(a)[:, None] * auf[i][None] * r * hoch)
    v = np.concatenate(v + [p[:1] - tang[:1] * breite * ende, p[-1:] + tang[-1:] * breite * ende])
    f = []
    for i in range(n - 1):
        for j in range(seiten):
            a0, a1 = i * seiten + j, i * seiten + (j + 1) % seiten
            b0, b1 = a0 + seiten, a1 + seiten
            f += [[a0, a1, b1], [a0, b1, b0]]
    s, e = n * seiten, n * seiten + 1
    for j in range(seiten):
        f.append([s, (j + 1) % seiten, j])
        f.append([e, (n - 1) * seiten + j, (n - 1) * seiten + (j + 1) % seiten])
    f = np.array(f, np.int64)
    if _volumen(v, f) < 0:
        f = f[:, ::-1]
    return Netz(v, f).faerbe((0.02, 0.02, 0.025))


def strich_auf(feld, punkte, breite, schritt=0.004, glatt=2, **kw):
    """Strich entlang grob gesetzter Punkte, die auf die Flaeche des Feldes gezogen werden."""
    p = glaetten(punkte, glatt)
    p, _ = neu_abtasten(p, schritt)
    p = feld.auf(p, 10)
    p, _ = neu_abtasten(p, schritt)
    p = feld.auf(p, 4)
    return strich(p, feld.gefaelle(p), breite, **kw)


def kugelnetz(c, r, nu=20, nv=14):
    u = np.linspace(0, 2 * np.pi, nu, endpoint=False)
    w = np.linspace(0, np.pi, nv)
    v = [[r[0] * np.sin(b) * np.cos(a), r[1] * np.cos(b), r[2] * np.sin(b) * np.sin(a)] for b in w for a in u]
    v = np.array(v, F)
    f = []
    for i in range(nv - 1):
        for j in range(nu):
            a0, a1 = i * nu + j, i * nu + (j + 1) % nu
            f += [[a0, a1, a0 + nu], [a1, a1 + nu, a0 + nu]]
    f = np.array(f, np.int64)
    n = v / np.asarray(r, F) ** 2
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
    v = v + np.asarray(c, F)
    if _volumen(v - np.asarray(c, F), f) < 0:
        f = f[:, ::-1]
    return Netz(v, f, n=n)


def kappe(mitte, richtung, R, winkel, n=20, ringe=4):
    """Kugelkappe (Iris, Pupille, Glanzpunkt) auf einer Kugel um mitte mit Radius R."""
    d = np.asarray(richtung, F)
    d = d / np.linalg.norm(d)
    h = np.array([0, 1, 0], F) if abs(d[1]) < 0.9 else np.array([1, 0, 0], F)
    u = np.cross(h, d)
    u /= np.linalg.norm(u)
    w = np.cross(d, u)
    v = [d * R]
    for i in range(1, ringe + 1):
        a = winkel * i / ringe
        for j in range(n):
            b = 2 * np.pi * j / n
            v.append((d * np.cos(a) + (u * np.cos(b) + w * np.sin(b)) * np.sin(a)) * R)
    v = np.array(v, F)
    f = [[0, 1 + j, 1 + (j + 1) % n] for j in range(n)]
    for i in range(ringe - 1):
        for j in range(n):
            a0, a1 = 1 + i * n + j, 1 + i * n + (j + 1) % n
            f += [[a0, a0 + n, a1 + n], [a0, a1 + n, a1]]
    nrm = v / R
    return Netz(v + np.asarray(mitte, F), np.array(f, np.int64), n=nrm)


# -------------------------------------------------------------------- GLB
def _lin(c):
    c = np.clip(np.asarray(c, np.float64), 0, 1)
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


MATERIAL = {
    "Farbe": {"name": "Farbe", "pbrMetallicRoughness": {"baseColorFactor": [1, 1, 1, 1], "metallicFactor": 0, "roughnessFactor": 0.9}},
    "Tinte": {"name": "Tinte", "pbrMetallicRoughness": {"baseColorFactor": [0.004, 0.004, 0.005, 1], "metallicFactor": 0, "roughnessFactor": 1}, "extensions": {"KHR_materials_unlit": {}}},
    "Flach": {"name": "Flach", "pbrMetallicRoughness": {"baseColorFactor": [1, 1, 1, 1], "metallicFactor": 0, "roughnessFactor": 1}, "extensions": {"KHR_materials_unlit": {}}},
}


def schreibe_glb(pfad, teile, wurzel="Figur", marken=None):
    """teile: Liste (Name, {Material: Netz}, extras). Farben kommen in sRGB und werden linear gespeichert."""
    mats = list(MATERIAL)
    gltf = {
        "asset": {"version": "2.0", "generator": "depot-9 tools/figur"},
        "extensionsUsed": ["KHR_materials_unlit"],
        "scene": 0,
        "scenes": [{"nodes": [0]}],
        "nodes": [{"name": wurzel, "children": []}],
        "meshes": [],
        "materials": [MATERIAL[m] for m in mats],
        "accessors": [],
        "bufferViews": [],
        "buffers": [{}],
    }
    blob = bytearray()

    def sicht(daten, ziel):
        while len(blob) % 4:
            blob.append(0)
        gltf["bufferViews"].append({"buffer": 0, "byteOffset": len(blob), "byteLength": len(daten), "target": ziel})
        blob.extend(daten)
        return len(gltf["bufferViews"]) - 1

    def acc(arr, typ, comp, ziel, norm=False, mm=False):
        a = {"bufferView": sicht(arr.tobytes(), ziel), "componentType": comp, "count": int(len(arr)), "type": typ}
        if norm:
            a["normalized"] = True
        if mm:
            a["min"] = [float(x) for x in arr.min(0)]
            a["max"] = [float(x) for x in arr.max(0)]
        gltf["accessors"].append(a)
        return len(gltf["accessors"]) - 1

    for name, netze, extras in teile:
        prims = []
        for mat, m in netze.items():
            if m is None or not len(m.f):
                continue
            farbe = np.concatenate([_lin(m.c), np.clip(m.k, 0, 1)[:, None]], 1)
            prims.append({
                "attributes": {
                    "POSITION": acc(m.v.astype(np.float32), "VEC3", 5126, 34962, mm=True),
                    "NORMAL": acc(m.n.astype(np.float32), "VEC3", 5126, 34962),
                    "COLOR_0": acc(np.round(farbe * 65535).astype(np.uint16), "VEC4", 5123, 34962, norm=True),
                },
                "indices": acc(m.f.astype(np.uint32).reshape(-1), "SCALAR", 5125, 34963),
                "material": mats.index(mat),
            })
        gltf["meshes"].append({"name": name, "primitives": prims})
        knoten = {"name": name, "mesh": len(gltf["meshes"]) - 1}
        if extras:
            knoten["extras"] = extras
        gltf["nodes"].append(knoten)
        gltf["nodes"][0]["children"].append(len(gltf["nodes"]) - 1)
    for name, ort in (marken or {}).items():
        gltf["nodes"].append({"name": name, "translation": [float(x) for x in ort]})
        gltf["nodes"][0]["children"].append(len(gltf["nodes"]) - 1)
    while len(blob) % 4:
        blob.append(0)
    gltf["buffers"][0]["byteLength"] = len(blob)
    js = json.dumps(gltf, separators=(",", ":")).encode()
    js += b" " * (-len(js) % 4)
    with open(pfad, "wb") as fh:
        fh.write(struct.pack("<III", 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(blob)))
        fh.write(struct.pack("<II", len(js), 0x4E4F534A) + js)
        fh.write(struct.pack("<II", len(blob), 0x004E4942) + bytes(blob))
    return sum(len(m.f) for _, n, _ in teile for m in n.values() if m is not None)
