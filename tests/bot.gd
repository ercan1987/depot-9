extends Node
## Automatischer Fahrer: Skript aus [Zeit, Eingaben]; protokolliert Zustände und macht Bilder
var main: Node3D
var sk: Skater
var t := 0.0
var plan := []
var shots := []
var name_ := ""
var log_t := 0.0
var last := -1
var fell := false
const SCN := {
	"flat": {pos = [-16, 0, 3], dir = [1, 0, 0], v = 7, plan = [[0.3, {jump = true}], [0.7, {}], [0.8, {flip = true, dir = [-1, 0]}], [0.9, {}], [2.2, {jump = true}], [2.5, {}], [2.6, {grab = true, dir = [1, 0]}], [3.0, {}]], shots = [.65, .95, 1.1, 1.7, 2.7, 2.85], end = 4.5},
	"roll": {pos = [-30, 3, 0], dir = [1, 0, 0], v = 1.5, plan = [[0.1, {}]], shots = [.6, 1.4, 2.2], end = 6.0},
	"vert": {pos = [10, 0, 12.5], dir = [1, 0, 0], v = 7, plan = [[0.0, {jump = true}], [2.15, {}], [2.3, {dir = [1, 0]}], [2.75, {}]], shots = [1.9, 2.3, 2.6, 2.9, 3.3, 3.8], end = 7},
	"vert180": {pos = [10, 0, 12.5], dir = [1, 0, 0], v = 9, plan = [[0.0, {}], [2.2, {grab = true}], [2.9, {}]], shots = [2.0, 2.4, 2.7, 3.2], end = 7},
	"rail": {pos = [-11, 0, 7.45], dir = [1, 0, 0], v = 7, plan = [[0.35, {jump = true}], [0.62, {}], [0.72, {grind = true}], [1.6, {}]], shots = [.8, 1.0, 1.3, 1.7], end = 3.5},
	"ledge": {pos = [-24, 0, -8.2], dir = [1, 0, 0], v = 7, plan = [[0.2, {jump = true}], [0.45, {}], [0.55, {grind = true, dir = [-1, 0]}], [1.2, {}]], shots = [.7, .95, 1.2], end = 3},
	"manual": {pos = [-16, 0, 3], dir = [1, 0, 0], v = 7, plan = [[0.2, {dir = [0, -1]}], [0.3, {dir = [0, 1]}], [0.4, {}]], shots = [.5, .8, 1.2], end = 3},
	"bail": {pos = [-16, 0, 3], dir = [1, 0, 0], v = 8, plan = [[0.1, {jump = true}], [0.5, {}], [1.0, {flip = true}], [1.1, {}]], shots = [1.15, 1.4, 1.6, 1.85, 2.2, 2.8], end = 4.5},
	"pool": {pos = [38, 0, -7], dir = [1, 0, 0], v = 7, plan = [[0.0, {jump = true}], [2.35, {}]], shots = [.6, 1.6, 2.2, 2.5, 2.8, 3.2], end = 7},
	"lip": {pos = [18, 0, 12.5], dir = [1, 0, 0], v = 8, plan = [[0.0, {}], [1.85, {grind = true}], [3.0, {}]], shots = [1.9, 2.2, 2.6, 3.3], end = 4.5},
	"crane": {pos = [-20, 0, 13.3], dir = [-1, 0, 0], v = 9, plan = [[0.0, {jump = true}], [1.0, {jump = true}], [1.25, {}], [2.35, {grind = true}], [2.7, {}]], shots = [1.35, 2.8, 4.0], end = 7},
	"cont": {pos = [34, 0, 9.6], dir = [1, 0, 0], v = 8, plan = [[0.0, {jump = true}], [0.92, {}], [1.1, {grab = true}], [1.4, {}]], shots = [.7, 1.2, 1.9], end = 4},
	"boxcar": {pos = [33.2, 0, 17.6], dir = [1, 0, 0], v = 9, plan = [[0.0, {jump = true}], [0.90, {}], [1.0, {grind = true}], [2.4, {}]], shots = [.8, 1.2, 1.7, 2.2], end = 5},
	"stairs": {pos = [-12, 1.15, -16.3], dir = [1, 0, 0], v = 7, plan = [[0.6, {jump = true}], [1.0, {}], [1.08, {grind = true}], [2.0, {}]], shots = [1.2, 1.5, 1.9], end = 4},
	"stairs0": {pos = [-12, 1.15, -15.3], dir = [1, 0, 0], v = 7, plan = [[0.0, {}]], shots = [1.6], end = 3},
	"kink": {pos = [-14, 0, 1.1], dir = [1, 0, 0], v = 7.5, plan = [[0.9, {jump = true}], [1.42, {}], [1.5, {grind = true}], [3.5, {}]], shots = [1.7, 2.4, 2.9], end = 4.5},
	"wagon": {pos = [3, 0, -15.6], dir = [1, 0, 0], v = 7, plan = [[0.0, {}]], shots = [1.0], end = 5},
	"half": {pos = [0, 0, 14], dir = [1, 0, 0], v = 8, plan = [[0.0, {jump = true}], [.75, {}], [.9, {flip = true}], [1.0, {}], [2.2, {jump = true}], [3.4, {}], [3.5, {grab = true, dir = [0, 1]}], [4.0, {}]], shots = [.9, 1.1, 3.6], end = 8},
	"wallride": {pos = [-10, 1.15, -17], dir = [.9, 0, -.42], v = 8, plan = [[0.0, {jump = true}], [.12, {}], [.2, {grind = true}], [.9, {}]], shots = [.45, .7], end = 2.5},
	"pit": {pos = [8, 0, 2], dir = [1, 0, .1], v = 7, plan = [[0.0, {}]], shots = [1.0], end = 4},
	"air900": {pos = [10, 0, 12.5], dir = [1, 0, 0], v = 9, special = 1, plan = [[0.0, {jump = true}], [2.05, {}], [2.36, {dir = [1, 0]}], [2.44, {dir = [0, 1]}], [2.50, {dir = [0, 1], grab = true}], [2.6, {}]], shots = [2.7, 3.0, 3.3], end = 6},
	"f_vorn": {pos = [-22, 0, 4], dir = [1, 0, 0], v = 9, fall = "vorn", plan = [[0.2, {jump = true}], [0.45, {}]], shots = [.75, .85, .95, 1.1, 1.3, 1.6, 2.0, 2.5, 2.9, 3.1, 3.3, 3.5, 3.7, 3.9, 4.2], end = 5},
	"f_hinten": {pos = [-22, 0, 4], dir = [1, 0, 0], v = 9, fall = "hinten", plan = [[0.2, {jump = true}], [0.45, {}]], shots = [.75, .85, .95, 1.1, 1.3, 1.6, 2.0, 2.5, 2.9, 3.1, 3.3, 3.5, 3.7, 3.9, 4.2], end = 5},
	"f_laufen": {pos = [-24, 0, 10], dir = [1, 0, 0], v = 6, fall = "laufen", plan = [[0.2, {jump = true}], [0.45, {}]], shots = [.72, .8, .9, 1.0, 1.1, 1.2, 1.35, 1.5, 1.65, 1.8, 1.95, 2.2], end = 3},
	"flip": {pos = [-24, 0, 10], dir = [1, 0, 0], v = 7, plan = [[0.2, {jump = true}], [0.55, {}], [0.6, {flip = true}], [0.75, {}]], shots = [.5, .58, .64, .70, .76, .82, .9, 1.0, 1.1, 1.25, 1.4, 1.6], end = 2},
	"grabs": {pos = [0, 0, 14], dir = [1, 0, 0], v = 8, plan = [[0.0, {jump = true}], [.75, {}], [.95, {grab = true, dir = [0, 1]}], [1.9, {}], [3.0, {jump = true}], [3.7, {}], [3.95, {grab = true, dir = [-1, -1]}], [4.8, {}]], shots = [.8, .95, 1.1, 1.4, 1.7, 2.1, 2.6, 3.6, 3.95, 4.3, 4.7, 5.2], end = 6},
	"pipecam": {pos = [0, 0, 14], dir = [1, 0, 0], v = 8, plan = [[0.0, {jump = true}], [.75, {}], [.95, {flip = true}], [1.1, {}]], shots = [.9, 1.3, 1.9, 2.6, 3.0, 3.6], end = 5},
	"push": {pos = [-20, 0, 3], dir = [1, 0, 0], v = 0, plan = [[0.0, {}]], shots = [.1, .6, .75, .9, 1.05, 1.25], end = 2}}
func _ready() -> void:
	name_ = OS.get_cmdline_user_args()[0]; var draw := not DisplayServer.get_name() == "headless"
	main = load("res://scenes/main.tscn").instantiate(); add_child(main); await get_tree().process_frame; await get_tree().process_frame
	main.start(true); sk = main.sk; var s: Dictionary = SCN[name_]; plan = s.plan.duplicate(); shots = s.shots.duplicate(); sk.spawn(Vector3(s.pos[0], s.pos[1], s.pos[2]), Vector3(s.dir[0], 0, s.dir[2])); sk.vel = sk.fwd * s.v; main.cam.snap(); main.amb = main.level.ambient(sk.position + Vector3.UP); main.inp.bot = {x = 1}
	if s.has("special"): main.combo.special = 1.0
	sk.event.connect(func(k: String, v: Variant) -> void: print("  %.2f EVENT %s %s" % [t, k, "" if v == null or v is Object else str(v)])); main.combo.banked.connect(func(p: int, b: int, m: int, x: String) -> void: print("  %.2f BANK %d = %d x %d  %s" % [t, p, b, m, x]))
	Engine.max_fps = 0; RenderingServer.render_loop_enabled = false; var i := 0; var n := 0; main.expo = .8 if s.pos[0] > 32 else 1.9
	while t < s.end:
		get_tree().paused = false
		await get_tree().physics_frame
		t += 1.0 / 120
		while plan and plan[0][0] <= t:
			var d: Dictionary = plan.pop_front()[1].duplicate(); if d.has("dir"): d.dir = Vector2(d.dir[0], d.dir[1])
			d.x = 1; main.inp.bot = d
		if s.has("fall") and t > .7 and not fell: fell = true; sk.bail(s.fall)
		if sk.st != last or t - log_t > .5: last = sk.st; log_t = t; print("%.2f %s pos(%.1f %.2f %.1f) v%.1f vy%.1f up%.2f sw%s bal%.2f %s" % [t, Skater.S.keys()[sk.st], sk.position.x, sk.position.y, sk.position.z, sk.speed(), sk.vel.y, sk.up.y, sk.switch, sk.bal, sk.trick.get("name", "")])
		if draw and shots and shots[0] <= t:
			shots.pop_front(); get_tree().paused = true; RenderingServer.render_loop_enabled = true
			if OS.has_environment("CLOSE"): var c: Vector3 = main.rig.rag_center() if main.rig.rag_on else sk.position + sk.up * .75; var r := sk.right(); main.cam.set_process(false); main.cam.look_at_from_position(c + r * 2.0 + sk.fwd * .5 + Vector3.UP * .35, c); main.cam.fov = 52
			await get_tree().process_frame; await get_tree().process_frame; await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("/tmp/b_%s_%d.jpg" % [name_, n], .9); n += 1; RenderingServer.render_loop_enabled = false; get_tree().paused = false
	get_tree().quit()
