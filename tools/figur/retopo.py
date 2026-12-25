"""Schritt 2 von 3: aus den dichten Formen ein gleichmaessiges Viereck-Netz machen (Blender als Python-Modul).

Aufruf:  python3 tools/figur/retopo.py /tmp/fig/hoch.npz /tmp/fig/netz.npz          (alles)
         python3 tools/figur/retopo.py /tmp/fig/hoch.npz /tmp/fig/netz.npz Kopf     (nur diese Teile neu vernetzen; die
                                                                                      uebrigen kommen aus <Ordner>/teile/)
         python3 tools/figur/retopo.py teil NAME quelle.npz ziel.npz saat            (ein Teil, intern)
         python3 tools/figur/retopo.py uv ordner ziel.npz                            (UVs, intern)
Je Teil: dicht und geschlossen nachvernetzen, QuadriFlow auf die Zielzahl an Vierecken, zurueck auf die
Ausgangsform legen. Danach alle Teile gemeinsam abwickeln. Jedes Teil laeuft in einem eigenen Prozess mit
Zeitgrenze, weil QuadriFlow sich an einzelnen Netzen festfressen kann; dann wird mit anderer Saat wiederholt.
Teile mit _L werden spaeter gespiegelt.
"""
import math
import os
import subprocess
import sys
import time

import numpy as np

#            Vierecke, Voxelgroesse, spiegelsymmetrisch
PLAN = {"Kopf": (4200, 0.0025, True), "Haare": (5200, 0.0020, False), "Muetze": (2400, 0.0030, True), "Shirt": (1900, 0.0040, True),
        "Arm_L": (1500, 0.0016, False), "Hose": (3800, 0.0045, True), "Schuh_L": (850, 0.0030, False)}
MASS = 100.0     # in Zentimetern rechnen: QuadriFlow lehnt Netze mit Kanten unter 0,0001 Einheiten ab
VORLAGE = 24000  # so viele Dreiecke bekommt QuadriFlow hoechstens zu sehen (mehr macht es nur langsam)


def aktiv(bpy, ob):
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def teil(name, quelle, ziel, saat, sym, scharf):
    import bpy
    import bmesh  # noqa: E402  (gibt es erst, wenn bpy geladen ist)
    vierecke, voxel, _ = PLAN[name]
    d = np.load(quelle)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    me = bpy.data.meshes.new(name)
    me.from_pydata((d[name + "_v"] * MASS).tolist(), [], d[name + "_f"].tolist())
    me.update()
    vorbild = bpy.data.objects.new(name + "_hoch", me)
    bpy.context.collection.objects.link(vorbild)
    ob = bpy.data.objects.new(name, me.copy())
    bpy.context.collection.objects.link(ob)
    aktiv(bpy, ob)
    ob.data.remesh_voxel_size = voxel * MASS
    ob.data.remesh_voxel_adaptivity = 0.0
    bpy.ops.object.voxel_remesh()
    bpy.ops.object.mode_set(mode="EDIT")          # nur die groesste Schale behalten
    bpy.ops.mesh.separate(type="LOOSE")
    bpy.ops.object.mode_set(mode="OBJECT")
    stuecke = sorted((o for o in bpy.context.selected_objects), key=lambda o: -len(o.data.polygons))
    for o in stuecke[1:]:
        bpy.data.objects.remove(o)
    ob = stuecke[0]
    ob.name = name
    aktiv(bpy, ob)
    n = len(ob.data.polygons) * 2
    if n > VORLAGE:
        dm = ob.modifiers.new("duenner", "DECIMATE")
        dm.ratio = VORLAGE / n
        dm.use_collapse_triangulate = True
        bpy.ops.object.modifier_apply(modifier="duenner")
    ob.data.use_mirror_x = sym
    erg = bpy.ops.object.quadriflow_remesh(use_mesh_symmetry=sym, use_preserve_sharp=scharf, use_preserve_boundary=False, smooth_normals=True,
                                           mode="FACES", target_faces=vierecke, seed=saat)
    if "FINISHED" not in erg:
        sys.exit(f"{name}: von QuadriFlow abgelehnt")
    if sym:      # Blender laesst die beiden Haelften an der Spiegelebene offen: Naht auf x = 0 legen und verschweissen
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        naht = [v for v in bm.verts if any(e.is_boundary for e in v.link_edges)]
        if not naht or max(abs(v.co.x) for v in naht) > 0.004 * MASS:
            sys.exit(f"{name}: Naht liegt nicht auf der Spiegelebene")
        for v in naht:
            v.co.x = 0.0
        bmesh.ops.remove_doubles(bm, verts=naht, dist=0.00002 * MASS)
        bm.to_mesh(ob.data)
        bm.free()
        ob.data.update()
    sw = ob.modifiers.new("anlegen", "SHRINKWRAP")
    sw.target = vorbild
    sw.wrap_method = "NEAREST_SURFACEPOINT"
    bpy.ops.object.modifier_apply(modifier="anlegen")
    me = ob.data
    v = np.zeros(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("co", v)
    ecken = sorted(set(len(p.vertices) for p in me.polygons))
    if ecken != [4]:
        sys.exit(f"{name}: nicht nur Vierecke ({ecken})")
    q = np.zeros(len(me.polygons) * 4, np.int32)
    me.polygons.foreach_get("vertices", q)
    q = q.reshape(-1, 4)
    kanten = np.sort(np.concatenate([q[:, [0, 1]], q[:, [1, 2]], q[:, [2, 3]], q[:, [3, 0]]]), 1)
    _, wie_oft = np.unique(kanten, axis=0, return_counts=True)
    if not np.isfinite(v).all():
        sys.exit(f"{name}: unbrauchbare Koordinaten")
    if (wie_oft != 2).any():
        sys.exit(f"{name}: Netz ist nicht geschlossen ({int((wie_oft != 2).sum())} Kanten)")
    if len(q) > 1.5 * vierecke:
        sys.exit(f"{name}: {len(q)} statt {vierecke} Vierecke")
    np.savez(ziel, v=v.reshape(-1, 3) / MASS, q=q)
    pole = np.bincount(q.ravel())
    print(f"{name}: {len(q)} Vierecke, {'gespiegelt' if sym else 'frei'}{', Knicke gehalten' if scharf else ''}, {int((pole == 4).mean() * 100)} % regelmaessige Ecken", flush=True)


# Der Kopf wird anders geschnitten, nach Lage statt nach Blickrichtung: die Gesichtsschale reicht bis hinter die Ohren,
# nimmt Kieferunterseite und vordere Halshaelfte mit und endet unter der Muetze. Sie ist das, was man vom Kopf sieht,
# und bekommt in der Textur GESICHT_MASS mal so viele Texel je Meter wie alles andere (sonst waere ein Auge nur gut
# 30 Texel breit). Der Rest: Hinterkopf mit Scheitel (unter Muetze und Haaren) und der Nacken als eigene Schale.
def kopf_vorn(c):
    return c.y < 1.668 and c.z > float(np.interp(c.y, [1.36, 1.50, 1.56], [-0.036, -0.004, -0.050]))


NAHT_KOPF = {"vorn": kopf_vorn, "quer": 1.50}
GESICHT_MASS = 3.0
MUETZE_MASS = 1.6          # auch die Muetze sitzt gross im Bild neben dem Gesicht: mehr Texel fuer Rippen und Glanz
NAHT_ACHSE = {"Kopf": (0, 0, 1), "Haare": (0, 0, 1), "Muetze": (0, 0, 1), "Shirt": (0, 0, 1), "Arm_L": (1, 0, 0.35), "Hose": (0, 0, 1), "Schuh_L": (1, 0, 0)}


def naehte(bm, achse, klein=60, vorn=None, quer=None):
    """Jedes Teil in zwei Schalen schneiden (vorn/hinten, bei Arm und Schuh aussen/innen), wie ein Schnittmuster.
    Die Grenze folgt dem Umriss aus Blickrichtung `achse`; ausgefranste Stellen werden per Mehrheit geglaettet,
    kleine Flecken der Nachbarschale zugeschlagen."""
    from mathutils import Vector
    bm.normal_update()
    bm.faces.ensure_lookup_table()
    a = Vector(achse).normalized()
    seite = [vorn(f.calc_center_median()) if vorn else f.normal.dot(a) >= 0 for f in bm.faces]
    nachbarn = [[g.index for e in f.edges for g in e.link_faces if g is not f] for f in bm.faces]
    for _ in range(6):
        neu = seite[:]
        for i, nb in enumerate(nachbarn):
            k = sum(seite[j] for j in nb)
            if k * 2 > len(nb) + 1:
                neu[i] = True
            elif k * 2 < len(nb) - 1:
                neu[i] = False
        seite = neu
    for _ in range(3):                                   # kleine Flecken umfaerben
        marke, gruppen = [-1] * len(seite), []
        for i in range(len(seite)):
            if marke[i] >= 0:
                continue
            stapel, gruppe = [i], [i]
            marke[i] = len(gruppen)
            while stapel:
                x = stapel.pop()
                for j in nachbarn[x]:
                    if marke[j] < 0 and seite[j] == seite[i]:
                        marke[j] = len(gruppen)
                        stapel.append(j)
                        gruppe.append(j)
            gruppen.append(gruppe)
        gross = max(len(g) for g in gruppen)
        geaendert = False
        for g in gruppen:
            if len(g) < min(klein, gross):
                for i in g:
                    seite[i] = not seite[i]
                geaendert = True
        if not geaendert:
            break
    for e in bm.edges:
        e.seam = len(e.link_faces) == 2 and seite[e.link_faces[0].index] != seite[e.link_faces[1].index]
    if quer is not None:                                 # die hintere Schale auf Hoehe `quer` noch einmal teilen
        for e in bm.edges:
            if len(e.link_faces) == 2 and not any(seite[f.index] for f in e.link_faces):
                h = [f.calc_center_median().y < quer for f in e.link_faces]
                e.seam = e.seam or h[0] != h[1]
    return len(gruppen) + (quer is not None), seite


def uv(ordner, ziel):
    import bpy
    import bmesh  # noqa: E402
    bpy.ops.wm.read_factory_settings(use_empty=True)
    objekte = []
    for name in PLAN:
        d = np.load(f"{ordner}/{name}.npz")
        me = bpy.data.meshes.new(name)
        me.from_pydata(d["v"].tolist(), [], d["q"].tolist())
        me.update()
        bm = bmesh.new()
        bm.from_mesh(me)
        schalen, seite = naehte(bm, NAHT_ACHSE[name], **(NAHT_KOPF if name == "Kopf" else {}))
        if name == "Kopf":
            gesicht = seite
        bm.to_mesh(me)
        bm.free()
        ob = bpy.data.objects.new(name, me)
        bpy.context.collection.objects.link(ob)
        aktiv(bpy, ob)
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.uv.unwrap(method="ANGLE_BASED", margin=0.002)
        bpy.ops.object.mode_set(mode="OBJECT")
        print(f"{name}: {schalen} Schalen", flush=True)
        objekte.append(ob)
    for o in bpy.context.view_layer.objects:      # alle Inseln im gleichen Massstab gemeinsam in ein Quadrat packen
        o.select_set(True)
    bpy.context.view_layer.objects.active = objekte[0]
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.select_all(action="SELECT")
    bpy.ops.uv.average_islands_scale()
    bpy.ops.object.mode_set(mode="OBJECT")               # die Gesichtsschale vergroessern, dann erst packen
    me = bpy.data.objects["Kopf"].data
    lagen = me.uv_layers.active.data
    ecken = [i for f in me.polygons if gesicht[f.index] for i in f.loop_indices]
    t = np.array([lagen[i].uv[:] for i in ecken])
    t = t.mean(0) + (t - t.mean(0)) * GESICHT_MASS
    for i, w in zip(ecken, t):
        lagen[i].uv = w
    lagen = bpy.data.objects["Muetze"].data.uv_layers.active.data
    t = np.array([l.uv[:] for l in lagen])
    t = t.mean(0) + (t - t.mean(0)) * MUETZE_MASS
    for l, w in zip(lagen, t):
        l.uv = w
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.uv.select_all(action="SELECT")
    bpy.ops.uv.pack_islands(margin=0.006, rotate=True)
    bpy.ops.object.mode_set(mode="OBJECT")
    aus = {}
    for ob in objekte:
        me, n = ob.data, ob.name
        v = np.zeros(len(me.vertices) * 3, np.float32)
        me.vertices.foreach_get("co", v)
        lv = np.zeros(len(me.loops), np.int32)
        me.loops.foreach_get("vertex_index", lv)
        ps, pt = np.zeros(len(me.polygons), np.int32), np.zeros(len(me.polygons), np.int32)
        me.polygons.foreach_get("loop_start", ps)
        me.polygons.foreach_get("loop_total", pt)
        t = np.zeros(len(me.loops) * 2, np.float32)
        me.uv_layers.active.data.foreach_get("uv", t)
        e = np.zeros(len(me.edges) * 2, np.int32)
        me.edges.foreach_get("vertices", e)
        aus[n + "_v"], aus[n + "_lv"], aus[n + "_ps"], aus[n + "_pt"], aus[n + "_uv"], aus[n + "_e"] = v.reshape(-1, 3), lv, ps, pt, t.reshape(-1, 2), e.reshape(-1, 2)
    np.savez(ziel, **aus)
    print(f"{ziel}: {sum(len(o.data.polygons) for o in objekte)} Vierecke in {len(objekte)} Teilen", flush=True)


def alles(quelle, ziel, nur=None):
    ordner = os.path.dirname(ziel) + "/teile"
    os.makedirs(ordner, exist_ok=True)
    t0 = time.time()
    offen = [(n, 0) for n in PLAN if not nur or n in nur]
    laeuft = []
    while offen or laeuft:
        while offen and len(laeuft) < 2:
            n, versuch = offen.pop(0)
            sym = PLAN[n][2] and versuch < 2          # zwei Versuche gespiegelt, danach frei
            scharf = versuch % 4 < 2                   # Kanten an scharfen Knicken ausrichten; klappt das nicht, ohne
            p = subprocess.Popen([sys.executable, __file__, "teil", n, quelle, f"{ordner}/{n}.npz", str(versuch), str(int(sym)), str(int(scharf))],
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            laeuft.append((n, versuch, p, time.time()))
        time.sleep(0.5)
        for eintrag in list(laeuft):
            n, versuch, p, start = eintrag
            if p.poll() is None and time.time() - start < 100:
                continue
            laeuft.remove(eintrag)
            if p.poll() is None:
                p.kill()
                print(f"[{time.time() - t0:5.1f}s] {n}: Zeitgrenze bei Versuch {versuch}", flush=True)
            elif p.returncode == 0:
                print(f"[{time.time() - t0:5.1f}s]", p.stdout.read().strip().splitlines()[-1], f"(Versuch {versuch})", flush=True)
                continue
            else:
                grund = [z for z in p.stderr.read().strip().splitlines() if z.startswith(n)]
                print(f"[{time.time() - t0:5.1f}s] {grund[-1] if grund else n + ': abgestuerzt'} (Versuch {versuch})", flush=True)
            if versuch >= 6:
                sys.exit(f"{n}: kein Viereck-Netz nach sieben Versuchen")
            offen.append((n, versuch + 1))
    subprocess.run([sys.executable, __file__, "uv", ordner, ziel], check=True, stderr=subprocess.DEVNULL)


if __name__ == "__main__":
    if sys.argv[1] == "teil":
        teil(sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]), sys.argv[6] == "1", sys.argv[7] == "1")
    elif sys.argv[1] == "uv":
        uv(sys.argv[2], sys.argv[3])
    else:
        alles(sys.argv[1], sys.argv[2], sys.argv[3].split(",") if len(sys.argv) > 3 else None)
