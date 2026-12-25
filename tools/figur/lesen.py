"""Zeichnungen einer Figur lesen und ausmessen (Grundlage fuer Form und Bemalung).

lese(name) richtet die fuenf Zeichnungen aneinander aus und liefert Masken, Massstab und Mittellinien.
messe(D) leitet daraus die Masse der Figur in Metern ab (Y nach oben, Blick nach +Z).
"""
import numpy as np
from scipy import ndimage as ndi

from zeichnung import ANSICHTEN, HOEHE, RAND, F, farben, lade, marken, maske, ruhig, schuhmaske, spannen, zeilen_angleichen


def lese(name):
    D = {"name": name}
    bild = {a: lade(name, a) for a in ANSICHTEN}
    bild["hinten"] = bild["hinten"][:, ::-1].copy()
    mk = {a: marken(maske(b), farben(b)) for a, b in bild.items()}
    hoehe, breite = bild["vorne"].shape[:2]
    for a in ANSICHTEN[1:]:
        bild[a] = zeilen_angleichen(bild[a], mk[a][[0, 2, 4]], mk["vorne"][[0, 2, 4]], hoehe)
    M = {a: maske(b) for a, b in bild.items()}
    FA = {a: farben(b) for a, b in bild.items()}
    oben, unten = mk["vorne"][0], mk["vorne"][-1]
    s = (unten - oben) / HOEHE
    eng = {a: ndi.binary_erosion(M[a], iterations=RAND) for a in M}
    schuh = {a: schuhmaske(M[a], FA[a], mk["vorne"]) for a in ("vorne", "seite", "hinten")}
    xc = float(np.argwhere(eng["vorne"])[:, 1].mean())
    kragen = int(unten - HOEHE * 0.795 * s)
    # Seite: Armhaut heraus, Tiefe des Rumpfs je Zeile
    arm_s = FA["seite"]["haut"] & M["seite"]
    arm_s[:kragen] = False
    arm_s[int(mk["vorne"][3]):] = False
    arm_s = ndi.binary_opening(arm_s, iterations=3)
    lab, n = ndi.label(arm_s)
    if n:
        arm_s = lab == 1 + int(np.argmax(ndi.sum(arm_s, lab, np.arange(1, n + 1))))
    weit = ndi.binary_dilation(arm_s, iterations=12)
    rumpf_s = ruhig(eng["seite"] & ~schuh["seite"], 6.0)
    zmin, zmax = np.full(hoehe, np.nan), np.full(hoehe, np.nan)
    for r in range(hoehe):
        sp = spannen(rumpf_s[r])
        if not sp:
            continue
        a0, a1 = min(p[0] for p in sp), max(p[1] for p in sp)
        if weit[r, max(a0 - 1, 0)] or weit[r, min(a1, breite - 1)]:
            continue
        zmin[r], zmax[r] = a0, a1
    ok = ~np.isnan(zmin)
    rr = np.arange(hoehe)
    innen = (rr >= rr[ok][0]) & (rr <= rr[ok][-1])
    zmin = np.where(innen, np.interp(rr, rr[ok], zmin[ok]), np.nan)
    zmax = np.where(innen, np.interp(rr, rr[ok], zmax[ok]), np.nan)
    bein = slice(int(unten - 0.75 * s), int(unten - 0.45 * s))
    zc = float(np.nanmedian((zmin[bein] + zmax[bein]) / 2))
    D.update(bild=bild, M=M, FA=FA, eng=eng, schuh=schuh, mk=mk, hoehe=hoehe, breite=breite, oben=oben, unten=unten, s=s, xc=xc, zc=zc,
             kragen=kragen, arm_s=arm_s, zmin=zmin, zmax=zmax)
    return D


def messe(D):
    """Masse in Metern. Alles Wichtige fuer die Form; Zeilenwerte sind ueber ein paar Zentimeter gemittelt."""
    s, xc, zc, unten, hoehe = D["s"], D["xc"], D["zc"], D["unten"], D["hoehe"]
    y_von = lambda r: (unten - r) / s
    r_von = lambda y: int(round(unten - y * s))
    X = lambda c: (c - xc) / s
    Z = lambda c: -(c - zc) / s
    eng, FA, M = D["eng"], D["FA"], D["M"]
    rumpf = eng["vorne"] & ~D["schuh"]["vorne"]
    m = {}
    # Schritt
    mitte = int(round(xc))
    frei = ~rumpf[:, mitte - 3:mitte + 4].any(1)
    r_schritt = next(r for r in range(r_von(0.25), r_von(1.2), -1) if not frei[r - 6:r].any())
    m["schritt"] = y_von(r_schritt)

    def spannen_m(r):
        return [(X(a), X(b)) for a, b in spannen(rumpf[r])]

    def mittel(fn, y, d=0.012):
        w = [fn(r) for r in range(r_von(y + d), r_von(y - d) + 1)]
        w = [x for x in w if x is not None]
        return [float(np.median([x[i] for x in w])) for i in range(len(w[0]))] if w else None

    def bein(r):      # rechtes Bein im Bild = x > 0
        sp = [p for p in spannen_m(r) if (p[0] + p[1]) / 2 > 0]
        if not sp:
            return None
        p = min(sp, key=lambda q: abs((q[0] + q[1]) / 2))
        zr = (D["zmin"][r], D["zmax"][r])
        return ((p[0] + p[1]) / 2, (p[1] - p[0]) / 2, Z((zr[0] + zr[1]) / 2), (zr[1] - zr[0]) / 2 / s)

    def mittig(r):
        sp = spannen_m(r)
        if not sp:
            return None
        p = min(sp, key=lambda q: abs((q[0] + q[1]) / 2))
        zr = (D["zmin"][r], D["zmax"][r])
        return ((p[0] + p[1]) / 2, (p[1] - p[0]) / 2, Z((zr[0] + zr[1]) / 2), (zr[1] - zr[0]) / 2 / s)

    m["bein"] = [[y] + mittel(bein, y) for y in np.round(np.linspace(0.10, m["schritt"] - 0.03, 8), 3)]
    m["rumpf"] = [[y] + mittel(mittig, y) for y in np.round(np.linspace(m["schritt"] + 0.03, 1.60, 22), 3)]
    # Arme: aeussere Stuecke rechts im Bild
    def arm(r):
        sp = spannen_m(r)
        if len(sp) < 2:
            return None
        p = sp[-1]
        if (p[0] + p[1]) / 2 < 0.2:
            return None
        return ((p[0] + p[1]) / 2, (p[1] - p[0]) / 2)

    zeilen = [(y_von(r), arm(r)) for r in range(r_von(1.45), r_von(0.55))]
    zeilen = [(y, a) for y, a in zeilen if a]
    m["arm_oben"], m["arm_unten"] = zeilen[0][0], zeilen[-1][0]
    m["arm"] = [[float(y), float(a[0]), float(a[1])] for y, a in zeilen[::25]]
    haut = FA["vorne"]["haut"] & M["vorne"]
    rechts = haut[:, int(xc + 0.2 * s):]
    hz = np.flatnonzero(rechts[:D["kragen"] + 2000].sum(1) > 6)
    hz = hz[hz > D["kragen"]]
    m["aermel_ende"] = y_von(hz[0])                # ab hier nackter Arm
    # Kopf
    orange = FA["vorne"]["orange"] & M["vorne"]
    oz = np.flatnonzero(orange.sum(1) > 25)
    oc = np.flatnonzero(orange.any(0))
    m["muetze"] = dict(oben=y_von(oz[0]), unten=y_von(oz[-1]), breite=float(X(oc[-1]) - X(oc[0])), mitte=float((X(oc[-1]) + X(oc[0])) / 2))
    os_ = FA["seite"]["orange"] & M["seite"]
    oc = np.flatnonzero(os_.any(0))
    oz2 = np.flatnonzero(os_.sum(1) > 25)
    m["muetze"].update(vorn=float(Z(oc[0])), hinten=float(Z(oc[-1])), unten_seite=y_von(oz2[-1]))
    gesicht = ndi.binary_opening(haut, iterations=2)
    gesicht[:int(oz[0])] = False
    gesicht[D["kragen"]:] = False
    br = np.array([(X(np.flatnonzero(z)[-1]) - X(np.flatnonzero(z)[0])) if z.any() else 0 for z in gesicht])
    gz = np.flatnonzero(br > 0.02)
    m["gesicht"] = dict(oben=y_von(gz[0]), breite=float(br.max()), bei=y_von(int(np.argmax(br))))
    schmal = [r for r in gz if r > int(np.argmax(br)) and br[r] < 0.5 * br.max()]
    m["kinn"] = y_von(schmal[0]) if schmal else None
    hals = [br[r] for r in gz if y_von(r) < (m["kinn"] or 1.5) - 0.01]
    m["hals_breite"] = float(np.median(hals)) if hals else None
    kopf = eng["vorne"][:D["kragen"]]
    kc = np.flatnonzero(kopf[int(oz[-1]):].any(0))
    m["haar_breite"] = float(X(kc[-1]) - X(kc[0]))
    seite = eng["seite"][:D["kragen"]]
    sc = np.flatnonzero(seite.any(0))
    m["kopf_seite"] = dict(vorn=float(Z(sc[0])), hinten=float(Z(sc[-1])))
    gs = ndi.binary_opening(FA["seite"]["haut"] & M["seite"], iterations=2)
    gs[D["kragen"]:] = False
    gc = np.flatnonzero(gs.any(0))
    m["gesicht_seite"] = dict(vorn=float(Z(gc[0])), hinten=float(Z(gc[-1])))
    # Schuhe
    sv = D["schuh"]["vorne"]
    lab, n = ndi.label(sv[:, int(xc):])
    k = 1 + int(np.argmax(ndi.sum(sv[:, int(xc):], lab, np.arange(1, n + 1))))
    yy, xx = np.nonzero(lab == k)
    m["schuh_vorne"] = dict(mitte=float(X(xx.mean() + int(xc))), breite=float((xx.max() - xx.min()) / s), oben=y_von(yy.min()))
    yy, xx = np.nonzero(D["schuh"]["seite"])
    m["schuh_seite"] = dict(spitze=float(Z(xx.min())), hinten_sichtbar=float(Z(xx.max())), oben=y_von(yy.min()))
    creme = FA["seite"]["creme"] & D["schuh"]["seite"]
    cz = np.flatnonzero(creme.sum(1) > 0.5 * creme.sum(1).max())
    m["sohle_hoehe"] = y_von(cz[0])
    m["saum"] = dict(vorne=y_von(D["mk"]["vorne"][3]), seite=y_von(D["mk"]["seite"][3] * 0 + np.flatnonzero((FA["seite"]["blau"] & M["seite"]).sum(1) > 20)[-1]))
    m["shirt_saum"] = y_von(D["mk"]["vorne"][2])
    return m


if __name__ == "__main__":
    import json
    import sys
    D = lese(sys.argv[1] if len(sys.argv) > 1 else "mann")
    m = messe(D)
    print(json.dumps(m, indent=None, default=lambda x: round(float(x), 4)))
    json.dump(m, open("/tmp/fig/masse.json", "w"), default=float)
