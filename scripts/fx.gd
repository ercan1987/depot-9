class_name Fx
extends Node3D
## Effekte: Funken, Staub, Sammel-Konfetti, Schockringe

var pool := {}
var rings: Array[Dictionary] = []
var spark: CPUParticles3D
var lux := 1.0                ## Helligkeit der Umgebung für den Staub
var soft: GradientTexture2D
static var _st: GradientTexture2D
static func soft_tex() -> GradientTexture2D:
	if _st == null: _st = GradientTexture2D.new(); var g := Gradient.new(); g.set_color(0, Color.WHITE); g.set_color(1, Color(1, 1, 1, 0)); g.interpolation_mode = Gradient.GRADIENT_INTERPOLATE_CUBIC; _st.gradient = g; _st.fill = GradientTexture2D.FILL_RADIAL; _st.fill_from = Vector2(.5, .5); _st.fill_to = Vector2(1.0, .5); _st.width = 64; _st.height = 64
	return _st

func _ready() -> void:
	soft = Fx.soft_tex()
	spark = _mk(46, .42, _streak(), true); spark.one_shot = false; spark.explosiveness = 0; spark.initial_velocity_min = 2.0; spark.initial_velocity_max = 6.0; spark.spread = 24; spark.gravity = Vector3(0, -9, 0); spark.damping_min = 1; spark.damping_max = 3; spark.scale_amount_min = .5; spark.scale_amount_max = 1.2; spark.color_ramp = _ramp([Color(2.2, 1.35, .5), Color(1.9, .6, .10), Color(.6, .1, .0)]); spark.emitting = false
	pool.burst = []; pool.dust = []
	for i in 3:
		var b := _mk(26, .75, _streak(.05), true); b.initial_velocity_min = 2.0; b.initial_velocity_max = 5.4; b.spread = 180; b.gravity = Vector3(0, -7, 0); b.damping_min = 2; b.damping_max = 4; b.scale_amount_curve = _curve([1, 1, 0]); pool.burst.append(b)
		var d := _mk(14, .85, _puff(), false); d.initial_velocity_min = .5; d.initial_velocity_max = 1.9; d.spread = 80; d.direction = Vector3.UP; d.flatness = .82; d.gravity = Vector3(0, .25, 0); d.damping_min = 2; d.damping_max = 3; d.scale_amount_min = .5; d.scale_amount_max = 1.2; d.scale_amount_curve = _curve([.35, .8, 1]); d.color_ramp = _ramp([Color(1, 1, 1, .0), Color(1, 1, 1, .30), Color(1, 1, 1, 0)]); d.angle_max = 360; pool.dust.append(d)
	for i in 4:
		var m := MeshInstance3D.new(); m.mesh = Fx.halo_mesh(); m.visible = false; add_child(m); m.set_instance_shader_parameter("ring", 1.0); rings.append({n = m, t = 9.0, r = 1.0, c = Color.WHITE})

static var _hm: QuadMesh
static func halo_mesh() -> QuadMesh:
	if _hm == null: _hm = QuadMesh.new(); _hm.size = Vector2.ONE; var m := ShaderMaterial.new(); m.shader = load("res://shaders/halo.gdshader"); _hm.material = m
	return _hm

func _ramp(c: Array) -> Gradient:
	var g := Gradient.new(); g.offsets = PackedFloat32Array([0.0, .35, 1.0]); g.colors = PackedColorArray(c); return g
func _curve(v: Array) -> Curve:
	var c := Curve.new()
	for i in v.size(): c.add_point(Vector2(float(i) / (v.size() - 1), v[i]))
	return c
func _streak(l := .11) -> Mesh:
	var b := BoxMesh.new(); b.size = Vector3(.011, l, .011) if l > .1 else Vector3(.034, l, .010); var m := StandardMaterial3D.new(); m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; m.vertex_color_use_as_albedo = true; m.blend_mode = BaseMaterial3D.BLEND_MODE_ADD; m.disable_fog = true; b.material = m; return b
func _puff() -> Mesh:
	var q := QuadMesh.new(); q.size = Vector2(.55, .55); var m := StandardMaterial3D.new(); m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; m.vertex_color_use_as_albedo = true; m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; m.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES; m.albedo_texture = soft; q.material = m; return q
func _mk(n: int, life: float, mesh: Mesh, along: bool) -> CPUParticles3D:
	var p := CPUParticles3D.new(); p.amount = n; p.lifetime = life; p.lifetime_randomness = .5; p.mesh = mesh; p.one_shot = true; p.explosiveness = 1.0; p.emitting = false; p.local_coords = false; p.particle_flag_align_y = along; p.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; add_child(p); return p

func _next(k: String) -> CPUParticles3D:
	var a: Array = pool[k]; var p: CPUParticles3D = a.pop_front(); a.append(p); return p
func burst(p: Vector3, c: Color) -> void:
	var b := _next("burst"); b.position = p; b.color_ramp = _ramp([c * 2.2, c * 1.2, c * .2]); b.restart(); b.emitting = true
func dust(p: Vector3, k: float) -> void:
	var d := _next("dust"); d.position = p; d.color = Color(.50 * lux, .46 * lux, .40 * lux, clampf(k, 0, 1)); d.restart(); d.emitting = true
func ring(p: Vector3, c: Color, r: float) -> void:
	var g: Dictionary = rings.pop_front(); rings.append(g); g.t = 0.0; g.r = r; g.c = c; g.n.position = p
func grind(on: bool, p: Vector3, v: Vector3) -> void:
	spark.emitting = on
	if on: spark.position = p; spark.direction = (-v.normalized() + Vector3.UP * .55).normalized()

## Einmal unsichtbar zeichnen, damit der Browser die Shader nicht erst mitten im Trick übersetzt
func warm(p: Vector3) -> void:
	burst(p, Color(.002, .002, .002)); dust(p, .01); ring(p, Color(.002, .002, .002), .2); spark.position = p; spark.color = Color(.002, .002, .002); spark.emitting = true; get_tree().create_timer(.4).timeout.connect(func() -> void: spark.emitting = false; spark.restart(); spark.emitting = false; spark.color = Color.WHITE)

func _process(dt: float) -> void:
	for g in rings:
		if g.t > .5: g.n.visible = false; continue
		g.t += dt; var k: float = clampf(g.t / .5, 0, 1); var e := 1.0 - pow(1.0 - k, 3.0); g.n.visible = true; g.n.scale = Vector3.ONE * lerpf(.3, g.r, e); var c: Color = g.c; c.a = (1.0 - k) * 1.3; g.n.set_instance_shader_parameter("col", c)
