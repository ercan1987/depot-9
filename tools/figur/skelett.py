"""Skelett und Hautgewichte der Figur.

Die Knochen heissen wie im Spiel (scripts/rig.gd treibt pelvis, spine_01..03, neck_01, head, upperarm/lowerarm/hand und
thigh/calf/foot je Seite); dazu kommen clavicle, ball (Zehen) und drei Haarknochen, die das Spiel federn laesst.
Alle Knochen stehen in der Ruhepose achsparallel (keine Drehung), nur verschoben: rig.gd rechnet ohnehin mit
"Drehung mal Ruhebasis" und setzt die Orte selbst, und so bleibt jede Drehung um x, y oder z lesbar.
Die Figur blickt nach +z, ihre Linke ist +x.

Gewichte: nicht aus Blender, sondern aus der Form gerechnet, damit sie nachvollziehbar und wiederholbar sind.
An jedem Gelenk teilt eine Ebene (senkrecht zur Winkelhalbierenden der beiden Knochen) die Punkte; ueber eine Breite,
die zur Dicke des Glieds passt, gehen die Gewichte weich ineinander ueber. Danach werden sie ueber die Kanten des
Netzes geglaettet und auf vier Knochen je Punkt begrenzt.
Ansehen: skelett_probe.py verbiegt die Figur in Pruefposen.
"""
import numpy as np

import form

F = np.float32
S, E, G = form.SCHULTER, form.ELLE, form.GELENK
SX = form.SCHUH_X
HUEFTE, KNIE, KNOECHEL, BALLEN = np.array([0.095, 0.875, 0.0], F), np.array([0.158, 0.470, -0.008], F), np.array([SX, 0.100, -0.020], F), np.array([SX, 0.035, 0.140], F)
sp = lambda p: np.array([-p[0], p[1], p[2]], F)

KNOCHEN = [("root", None, (0, 0, 0)), ("pelvis", "root", (0, 0.93, 0.0)), ("spine_01", "pelvis", (0, 1.02, 0.0)), ("spine_02", "spine_01", (0, 1.13, 0.0)),
           ("spine_03", "spine_02", (0, 1.25, -0.005)), ("neck_01", "spine_03", (0, 1.40, -0.022)), ("head", "neck_01", (0, 1.49, -0.008)),
           ("hair_l", "head", (0.135, 1.61, -0.065)), ("hair_r", "head", (-0.135, 1.61, -0.065)), ("hair_b", "head", (0, 1.60, -0.145))]
for s, e in ((1, "l"), (-1, "r")):
    m = (lambda p: np.asarray(p, F)) if s > 0 else sp
    KNOCHEN += [("clavicle_" + e, "spine_03", m((0.045, 1.385, -0.012))), ("upperarm_" + e, "clavicle_" + e, m(S)), ("lowerarm_" + e, "upperarm_" + e, m(E)),
                ("hand_" + e, "lowerarm_" + e, m(G)), ("thigh_" + e, "pelvis", m(HUEFTE)), ("calf_" + e, "thigh_" + e, m(KNIE)),
                ("foot_" + e, "calf_" + e, m(KNOECHEL)), ("ball_" + e, "foot_" + e, m(BALLEN))]
NAMEN = [k[0] for k in KNOCHEN]
ORT = {k[0]: np.asarray(k[2], F) for k in KNOCHEN}
ELTER = {k[0]: k[1] for k in KNOCHEN}
NR = {n: i for i, n in enumerate(NAMEN)}


def weich(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def norm(v):
    v = np.asarray(v, np.float64)
    return v / np.linalg.norm(v)


def gelenk(V, vor, ort, nach, breite):
    """Anteil des Knochens hinter dem Gelenk: Ebene durch `ort`, senkrecht zur Winkelhalbierenden der beiden Knochen."""
    n = norm(norm(ort - vor) + norm(nach - ort))
    return weich(-breite, breite, (V - ort) @ n)


def kette(V, w, namen, orte, breiten, anteil=1.0):
    """Verteilt `anteil` entlang einer Knochenkette (Schulter, Ellbogen, Hand ...): orte[i] ist das Gelenk, an dem namen[i] beginnt."""
    rest = np.ones(len(V)) * anteil
    for i in range(len(namen) - 1, 0, -1):
        vor = orte[i - 1]
        nach = orte[i + 1] if i + 1 < len(orte) else orte[i] + (orte[i] - vor)
        g = gelenk(V, vor, orte[i], nach, breiten[i - 1]) * rest
        g = np.minimum(g, rest)
        w[namen[i]] = w.get(namen[i], 0) + g
        rest = rest - g
    w[namen[0]] = w.get(namen[0], 0) + rest
    return w


def rumpf(V):
    """Becken und Wirbel nach Hoehe."""
    y, w = V[:, 1], {}
    hoch = [ORT[n][1] for n in ("pelvis", "spine_01", "spine_02", "spine_03")]
    a1, a2, a3 = weich(hoch[0] - 0.02, hoch[1] + 0.02, y), weich(hoch[1], hoch[2] + 0.02, y), weich(hoch[2], hoch[3] + 0.03, y)
    w["pelvis"], w["spine_01"], w["spine_02"], w["spine_03"] = 1 - a1, a1 * (1 - a2), a1 * a2 * (1 - a3), a1 * a2 * a3
    return w


def teilgewichte(name, V):
    """Gewichte eines Teils als {Knochen: Anteil je Punkt}. V in Weltkoordinaten; rechte Teile werden gespiegelt gerechnet."""
    y = V[:, 1]
    if name in ("Muetze",):
        return {"head": np.ones(len(V))}
    if name == "Haare":                                    # am Kopf fest, nach aussen und unten zunehmend an den Haarknochen
        rho = np.hypot(V[:, 0], V[:, 2] - form.MUETZE_C[2])
        lose = 0.85 * np.maximum(weich(0.140, 0.220, rho), 0.8 * weich(1.555, 1.470, y)) * weich(0.03, -0.02, V[:, 2])   # Stirnhaar bleibt fest
        hinten = weich(120, 152, np.degrees(np.arctan2(np.abs(V[:, 0]), V[:, 2] - form.MUETZE_C[2])))
        links = weich(-0.02, 0.02, V[:, 0])
        return {"head": 1 - lose, "hair_b": lose * hinten, "hair_l": lose * (1 - hinten) * links, "hair_r": lose * (1 - hinten) * (1 - links)}
    if name == "Kopf":
        kopf, brust = weich(1.455, 1.505, y), 1 - weich(1.355, 1.405, y)
        return {"head": kopf, "spine_03": brust, "neck_01": 1 - kopf - brust}
    if name == "Arm":                                      # linker Arm: Oberarm, Unterarm, Hand
        return kette(V, {}, ["upperarm_l", "lowerarm_l", "hand_l"], [S, E, G, G + (G - E)], [0.040, 0.022])
    if name == "Schuh":                                    # linker Schuh: Fuss, vorn die Zehen
        zehen = weich(0.105, 0.175, V[:, 2]) * weich(0.20, 0.10, y)
        return {"foot_l": 1 - zehen, "ball_l": zehen}
    if name == "Hose":
        w = {}
        links = weich(-0.028, 0.028, V[:, 0])
        for e, seite, m in (("l", links, lambda p: p), ("r", 1 - links, sp)):
            h, k, f = m(HUEFTE), m(KNIE), m(KNOECHEL)
            bein = weich(-0.075, 0.095, (V - h) @ norm(k - h)) * seite          # ab der Leiste gehoert der Stoff zum Bein
            kette(V, w, ["thigh_" + e, "calf_" + e], [h, k, f], [0.065], bein)
        rest = 1 - sum(w.values())
        w["pelvis"] = rest * (1 - weich(0.93, 1.00, y))
        w["spine_01"] = rest * weich(0.93, 1.00, y)
        return w
    if name == "Shirt":
        w = {}
        arm = np.zeros(len(V))
        for e, m in (("l", lambda p: p), ("r", sp)):
            s_, e_ = m(S), m(E)
            d = norm(e_ - s_)
            laengs = (V - s_) @ d
            quer = np.linalg.norm((V - s_) - np.outer(laengs, d), axis=1)
            a = weich(-0.055, 0.045, laengs) * (1 - weich(0.080, 0.130, quer))       # der Aermel: nah an der Armachse, jenseits der Schulter
            w["upperarm_" + e] = a
            schulter = weich(0.10, 0.19, V[:, 0] * (1 if e == "l" else -1)) * weich(1.30, 1.36, y) * (1 - a)    # Schulterpartie hebt sich mit
            w["clavicle_" + e] = 0.6 * schulter
            arm += a + 0.6 * schulter
        for n, g in rumpf(V).items():
            w[n] = g * (1 - arm)
        return w
    raise ValueError(name)


def gewichte(teile, glatt=4):
    """Traegt in jedes Teil 'j' (vier Knochennummern je Punkt) und 'w' (ihre Gewichte) ein."""
    for t in teile:
        rechts = t["name"].endswith("_R")
        V = t["v"].astype(np.float64)
        if rechts:
            V = V * [-1, 1, 1]
        w = teilgewichte(t["name"].split("_")[0], V)
        if rechts:
            w = {(n[:-2] + "_r" if n.endswith("_l") else n): g for n, g in w.items()}
        W = np.zeros((len(V), len(NAMEN)))
        for n, g in w.items():
            W[:, NR[n]] = np.clip(g, 0, 1)
        k = t["kanten"].reshape(-1, 2)                      # ueber die Kanten glaetten
        grad = np.bincount(k.reshape(-1), minlength=len(V))[:, None] + 1e-9
        for _ in range(glatt):
            S_ = np.zeros_like(W)
            np.add.at(S_, k[:, 0], W[k[:, 1]])
            np.add.at(S_, k[:, 1], W[k[:, 0]])
            W = 0.5 * W + 0.5 * S_ / grad
        # Punkte am selben Ort (Naht der Abwicklung) bekommen dieselben Gewichte, sonst reisst die Naht beim Verbiegen
        _, erste, zu = np.unique(np.round(t["v"], 5), axis=0, return_index=True, return_inverse=True)
        summe = np.zeros((len(erste), W.shape[1]))
        np.add.at(summe, zu.reshape(-1), W)
        W = summe[zu.reshape(-1)]
        idx = np.argsort(-W, axis=1)[:, :4]
        g = np.take_along_axis(W, idx, 1)
        g = g / g.sum(1, keepdims=True)
        idx[g < 1e-4] = 0
        g[g < 1e-4] = 0
        t["j"], t["w"] = idx.astype(np.uint8), (g / g.sum(1, keepdims=True)).astype(F)
    return teile


def haut(g, acc, teile, wurzel=0):
    """Haengt Knochen und Haut an ein glTF (g) an: Knoten je Knochen, inverse Bindematrizen, Verweis je Netzknoten."""
    erster = len(g["nodes"])
    for n in NAMEN:
        e = ELTER[n]
        g["nodes"].append({"name": n, "translation": [float(x) for x in (ORT[n] - (ORT[e] if e else 0))]})
    for n in NAMEN:
        if ELTER[n]:
            g["nodes"][erster + NR[ELTER[n]]].setdefault("children", []).append(erster + NR[n])
    g["nodes"][wurzel]["children"].append(erster)
    ibm = np.tile(np.eye(4, dtype=F), (len(NAMEN), 1, 1))
    for i, n in enumerate(NAMEN):
        ibm[i, 3, :3] = -ORT[n]                             # glTF speichert spaltenweise: die Verschiebung steht in der vierten Spalte
    g["skins"] = [{"name": "Skelett", "joints": [erster + i for i in range(len(NAMEN))], "skeleton": erster, "inverseBindMatrices": acc(ibm.reshape(-1, 16), "MAT4", 5126)}]
    return erster


# ---------------------------------------------------------------------------------------------- Posen zum Pruefen
def drehung(achse, grad):
    a, (x, y, z) = np.radians(grad), norm(achse)
    c, s = np.cos(a), np.sin(a)
    return np.array([[c + x * x * (1 - c), x * y * (1 - c) - z * s, x * z * (1 - c) + y * s], [y * x * (1 - c) + z * s, c + y * y * (1 - c), y * z * (1 - c) - x * s],
                     [z * x * (1 - c) - y * s, z * y * (1 - c) + x * s, c + z * z * (1 - c)]])


def verbiege(teile, pose, versatz=None):
    """Lineare Haut: pose = {Knochen: 3x3-Drehung gegenueber dem Elternknochen}, versatz = {Knochen: Verschiebung}. Gibt die Orte je Teil zurueck."""
    R, T = {}, {}
    for n in NAMEN:
        e = ELTER[n]
        lok = pose.get(n, np.eye(3))
        ab = ORT[n] - (ORT[e] if e else 0) + (versatz or {}).get(n, 0)
        R[n] = (R[e] @ lok) if e else lok
        T[n] = (T[e] + R[e] @ ab) if e else ab
    M = np.stack([R[n] for n in NAMEN])
    O = np.stack([T[n] - R[n] @ ORT[n] for n in NAMEN])
    aus = []
    for t in teile:
        v = t["v"].astype(np.float64)
        p = np.zeros_like(v)
        for k in range(4):
            j = t["j"][:, k]
            p += t["w"][:, k:k + 1] * (np.einsum("nij,nj->ni", M[j], v) + O[j])
        aus.append(p)
    return aus
