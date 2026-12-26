extends Node
## Sichtbar, aber nicht da: tastet die sichtbaren Flächen aller Netze ab und meldet Stellen, an denen kein Strahl hängen bleibt (keine Kollision).
## Je Dreieck (ab 0,04 m²) ein Strahl von 0,5 m davor bis 0,35 m dahinter. Fundstellen werden in Würfeln von 3 m gesammelt, sortiert nach Fläche.
## Gewertet wird nur, was ein Skater erreicht: höchstens 3,5 m über einem Boden mit Kollision. Durchsichtiges, Markierungen am Boden und Kulisse (weiter als `weit` vom Start) zählen nicht.
## Mit `backen` werden die Dreiecke der Fundstellen nach assets/luft_<welt>.bin geschrieben; game.gd (_luft) macht daraus beim Laden einen festen Körper.
## Netze, die sich bewegen (nach 90 Bildern woanders), werden dabei ausgelassen und als BEWEGT gemeldet.
## Aufruf: godot --headless --fixed-fps 60 res://tests/luft.tscn -- <welt> [weit=120] [ab=1.5] [backen]     (welt: halle, park, mall, …)
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var w: String = a[0]; var weit := 120.0; var ab := 1.5
	for q: String in a:
		if q.begins_with("weit="): weit = float(q.substr(5))
		if q.begins_with("ab="): ab = float(q.substr(3))
	var m: Node3D = load("res://scenes/main.tscn").instantiate(); add_child(m); await get_tree().process_frame
	var back := "backen" in a; var ziel := "res://assets/luft_%s.bin" % w
	if back and FileAccess.file_exists(ziel): DirAccess.remove_absolute(ProjectSettings.globalize_path(ziel))
	if w != "halle": await m.set_world(w)
	elif back and m.level.has_node("Luft"): m.level.get_node("Luft").free()
	m.start(true)
	for i in 6: await get_tree().physics_frame
	var vorher := {}
	for mi: MeshInstance3D in m.level.find_children("*", "MeshInstance3D", true, false): vorher[mi] = mi.global_transform
	for i in 90: await get_tree().physics_frame
	var dreiecke := {}; var bewegt := {}
	var sk: Skater = m.sk; var mitte := sk.position; var zellen := {}; var n := 0
	for mi: MeshInstance3D in m.level.find_children("*", "MeshInstance3D", true, false):
		if not mi.is_visible_in_tree() or mi.mesh == null or mi.get_parent() is RigidBody3D: continue
		var durch := false
		for s in mi.mesh.get_surface_count():
			var mat := mi.get_active_material(s)
			if mat is ShaderMaterial and (mat as ShaderMaterial).shader and ("blend_add" in (mat as ShaderMaterial).shader.code or "ALPHA" in (mat as ShaderMaterial).shader.code): durch = true
			if mat is BaseMaterial3D and (mat as BaseMaterial3D).transparency != BaseMaterial3D.TRANSPARENCY_DISABLED: durch = true
		if durch: continue
		var ruht: bool = vorher.has(mi) and vorher[mi].is_equal_approx(mi.global_transform)
		var f := mi.mesh.get_faces(); var t := mi.global_transform
		var ab_k: AABB = t * mi.mesh.get_aabb()
		for i in range(0, f.size(), 3):
			var p0 := t * f[i]; var p1 := t * f[i + 1]; var p2 := t * f[i + 2]; var nn := (p1 - p0).cross(p2 - p0); var fl := nn.length() * .5
			if fl < .04: continue
			var c := (p0 + p1 + p2) / 3.0
			if c.distance_to(mitte) > weit: continue
			nn = nn.normalized(); n += 1
			var h := sk.ray(c + nn * .5, c - nn * .35); var h2 := sk.ray(c - nn * .5, c + nn * .35)
			if (h and h.position.distance_to(c) < .3) or (h2 and h2.position.distance_to(c) < .3): continue
			var bo := sk.ray(c + Vector3(0, .2, 0), c - Vector3(0, 3.5, 0))
			if not bo: continue                                    # hängt unerreichbar hoch oder liegt draußen
			if absf(nn.y) > .9 and bo.position.distance_to(c) < .12: continue   # flach knapp über dem Boden: Markierung, Teppich
			var k := Vector3i(floori(c.x / 3.0), floori(c.y / 3.0), floori(c.z / 3.0))
			if not zellen.has(k): zellen[k] = [0.0, Vector3.ZERO, str(mi.name).left(18), 9e9, -9e9]
			if ruht and maxf(ab_k.size.x, maxf(ab_k.size.y, ab_k.size.z)) < 30.0 and not str(mi.name).begins_with("L"):   # einzelnes Ding (geparktes Fahrzeug, Fahrgeschäft): nicht backen, nur melden
				var ek := "EINZELN %s, %.1f×%.1f×%.1f bei (%.0f %.0f %.0f)" % [mi.name, ab_k.size.x, ab_k.size.y, ab_k.size.z, ab_k.get_center().x, ab_k.get_center().y, ab_k.get_center().z]
				bewegt[ek] = bewegt.get(ek, 0.0) + fl; continue
			if not ruht:
				var bk := "%s unter %s, %.1f×%.1f×%.1f bei (%.0f %.0f %.0f)" % [mi.name, mi.get_parent().name, (t * mi.mesh.get_aabb()).size.x, (t * mi.mesh.get_aabb()).size.y, (t * mi.mesh.get_aabb()).size.z, t.origin.x, t.origin.y, t.origin.z]
				bewegt[bk] = bewegt.get(bk, 0.0) + fl; continue
			if not dreiecke.has(k): dreiecke[k] = PackedVector3Array()
			dreiecke[k].append_array([p0, p1, p2])
			var z: Array = zellen[k]; z[0] += fl; z[1] += c * fl; z[3] = minf(z[3], c.y); z[4] = maxf(z[4], c.y)
	var l := []
	for k in zellen: if zellen[k][0] >= ab: l.append(zellen[k])
	l.sort_custom(func(x, y): return x[0] > y[0])
	print(w, ": ", n, " Flächen geprüft, ", l.size(), " Stellen ohne Kollision (ab ", ab, " m²)")
	for z in l.slice(0, 40): var p: Vector3 = z[1] / z[0]; print("  FUND %5.1f m²  bei (%6.1f %5.1f %6.1f)  Höhe %.1f–%.1f  %s" % [z[0], p.x, p.y, p.z, z[3], z[4], z[2]])
	for b in bewegt: if bewegt[b] >= ab: print("  BEWEGT %5.1f m²  %s" % [bewegt[b], b])
	if back:
		var alle := PackedFloat32Array()
		for k in zellen:
			if zellen[k][0] >= ab:
				for v: Vector3 in dreiecke[k]: alle.append_array([v.x, v.y, v.z])
		if alle.size() > 0: var f := FileAccess.open(ziel, FileAccess.WRITE); f.store_buffer(alle.to_byte_array()); f.close()
		print("  gebacken: ", alle.size() / 9, " Dreiecke nach ", ziel)
	get_tree().quit()
