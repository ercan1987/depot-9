"""Schritt 2 von 3: aus den dichten Formen ein gleichmaessiges Viereck-Netz machen (Blender als Python-Modul).

Aufruf:  python3 tools/figur/retopo.py /tmp/fig/hoch.npz /tmp/fig/netz.npz          (alles)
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
PLAN = {"Kopf": (2500, 0.0030, True), "Haare": (2400, 0.0022, False), "Muetze": (1000, 0.0035, True), "Shirt": (1900, 0.0040, True),
        "Arm_L": (1500, 0.0016, False), "Hose": (3800, 0.0045, True), "Schuh_L": (850, 0.0030, False)}
MASS = 100.0     # in Zentimetern rechnen: QuadriFlow lehnt Netze mit Kanten unter 0,0001 Einheiten ab
UV_WINKEL = float(os.environ.get("UV_WINKEL", 66))   # Abwicklung: ab diesem Knick beginnt eine neue Insel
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


def uv(ordner, ziel):
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True)
    objekte = []
    for name in PLAN:
        d = np.load(f"{ordner}/{name}.npz")
        me = bpy.data.meshes.new(name)
        me.from_pydata(d["v"].tolist(), [], d["q"].tolist())
        me.update()
        ob = bpy.data.objects.new(name, me)
        bpy.context.collection.objects.link(ob)
        aktiv(bpy, ob)
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.uv.smart_project(angle_limit=math.radians(UV_WINKEL), island_margin=0.01)
        bpy.ops.object.mode_set(mode="OBJECT")
        objekte.append(ob)
    for o in bpy.context.view_layer.objects:      # alle UV-Inseln gemeinsam in ein Quadrat packen
        o.select_set(True)
    bpy.context.view_layer.objects.active = objekte[0]
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.select_all(action="SELECT")
    bpy.ops.uv.pack_islands(margin=0.004, rotate=True)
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
