class_name Werbung
extends Node3D
## Leuchttafeln an den Fassaden der Lichtermeile. Plätze werden beim Start an glatten Wänden gesucht
const T := [["KLOTZ\nSKATEBOARDS", 2], ["LUIS\nHOTDOGS", 0], ["KANTSTEIN\nDAS MAGAZIN", 4], ["LINIE 9\nFÄHRT IMMER", 4], ["OKORO\nBRETTER", 2], ["HEUTE\nTURNIER", 3], ["RADIO\nLETZTER BUS", 1], ["NEW FORK\nNIE LEISE", 1], ["SENF.\nMEHR SENF.", 0], ["RUDIS\nTAXI", 0], ["NORA FLIEGT\nDICH HIN", 3], ["NOCH EIN\nVERSUCH", 1]]
const C := [[Color(1, .32, .10), Color(.16, .02, .10)], [Color(.10, .75, 1), Color(.02, .05, .25)], [Color(1, .78, .10), Color(.45, .06, .02)], [Color(1, .20, .55), Color(.12, .02, .28)], [Color(.30, 1, .50), Color(.01, .14, .12)], [Color(.65, .40, 1), Color(.04, .02, .20)]]
func start(s: Stadt) -> void:
	await get_tree().physics_frame; await get_tree().physics_frame
	if not is_inside_tree(): return
	var W := get_world_3d().direct_space_state; var L: Array[Vector3] = []; var n := 0; var r := RandomNumberGenerator.new(); r.seed = 21
	var hit := func(a: Vector3, d: Vector3) -> Dictionary: return W.intersect_ray(PhysicsRayQueryParameters3D.create(a, a + d * 26.0, 1))
	var P := []
	for z in range(48, 180, 7): P.append([Vector3(180, 0, z), Vector3.RIGHT]); P.append([Vector3(180, 0, z), Vector3.LEFT])
	for x in range(110, 292, 8): for z: int in [60, 120]: P.append([Vector3(x, 0, z), Vector3.FORWARD]); P.append([Vector3(x, 0, z), Vector3.BACK])
	for q: Array in P:
		for y: float in [7.3, 14.2, 22.0]:
			if n >= 44: return
			var g := Vector2(r.randf_range(7.5, 12.0), r.randf_range(4.4, 5.6)); var a: Vector3 = q[0] + Vector3.UP * (y + r.randf_range(0, .8)); var d: Vector3 = q[1]; var h: Dictionary = hit.call(a, d); if h.is_empty() or h.normal.dot(-d) < .98: continue
			var t := Vector3(-d.z, 0, d.x); var ok := true; var vor := 0.0
			for k: Vector2 in [Vector2(-.5, -.5), Vector2(.5, -.5), Vector2(-.5, .5), Vector2(.5, .5), Vector2(0, -.5), Vector2(0, .5), Vector2(-.5, 0), Vector2(.5, 0)]:
				var e: Dictionary = hit.call(a + t * k.x * g.x + Vector3.UP * k.y * g.y, d); if e.is_empty() or e.normal.dot(-d) < .98: ok = false; break
				var f: float = (h.position - e.position).dot(d); if absf(f) > .5: ok = false; break
				vor = maxf(vor, f)
			for o in L: if o.distance_to(h.position) < (6.4 if absf(o.y - h.position.y) > 5.9 else 13.5): ok = false; break
			if ok: L.append(h.position); _tafel(h.position - d * (vor + .28), -d, g, n); n += 1
	print_verbose("Tafeln ", n)
func _tafel(p: Vector3, nn: Vector3, g: Vector2, i: int) -> void:
	var o := Node3D.new(); o.position = p; o.basis = Basis(Vector3.UP, atan2(nn.x, nn.z)); add_child(o); var c: Array = C[(i * 5 + i / 6) % C.size()]; var q: Array = T[(i * 7) % T.size()]
	var k := MeshInstance3D.new(); var b := BoxMesh.new(); b.size = Vector3(g.x + .3, g.y + .3, .5); k.mesh = b; k.position.z = -.27; var dm := StandardMaterial3D.new(); dm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; dm.albedo_color = Color(.025, .025, .03); k.material_override = dm; o.add_child(k)
	var m := MeshInstance3D.new(); var f := QuadMesh.new(); f.size = g; m.mesh = f; var s := ShaderMaterial.new(); s.shader = load("res://shaders/stadt_tafel.gdshader"); s.set_shader_parameter("f1", c[0]); s.set_shader_parameter("f2", c[1]); s.set_shader_parameter("art", float(q[1])); s.set_shader_parameter("phase", i * 1.7); s.set_shader_parameter("mass", g); m.material_override = s; o.add_child(m)
	var l := Label3D.new(); l.text = q[0]; l.font = Ui.fa; l.font_size = 128; l.outline_size = 40; var z: PackedStringArray = String(q[0]).split("\n"); var br := 0.0; for e in z: br = maxf(br, Ui.fa.get_string_size(e, HORIZONTAL_ALIGNMENT_LEFT, -1, 128).x)
	l.pixel_size = minf(g.x * .86 / br, g.y * .80 / (z.size() * 165.0)); l.line_spacing = -22; l.shaded = false; l.modulate = Color(1.0, .97, .88); l.outline_modulate = Color(.02, .02, .05, .95); l.double_sided = false; l.position.z = .22; l.render_priority = 2; l.outline_render_priority = 1; o.add_child(l)
	for e: GeometryInstance3D in [k, m, l]: e.visibility_range_end = 330.0; e.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
