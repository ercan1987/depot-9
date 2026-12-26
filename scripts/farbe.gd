class_name Farbe
extends Node3D
## Farbkleckse wie in Splatoon: jeder Trick spritzt Farbe auf den Untergrund, je mehr Punkte, desto größer der Klecks.
## Das Revier zählt die Felder des Parks (4 × 4 m je Stockwerk), die Farbe tragen. Jedes neue Feld bringt Punkte,
## und jedes Feld hebt den Aufschlag auf alle Combo-Punkte (game.gd, _banked).
## Ein Klecks ist ein kleines Gitter, dessen Punkte per Strahl auf den Untergrund gelegt werden: so liegt die Farbe
## auch in Rampen, auf Kanten und an Wänden an. Die Form (Zacken, Tropfen, Sprühnebel) zeichnet shaders/klecks.gdshader.
signal neues_feld(anzahl: int, p: Vector3)

const FARBEN := [Color("ff2d95"), Color("19d3ff"), Color("ffe21a"), Color("7dff2a"), Color("ff7a1a"), Color("a44dff")]
const FELD := Vector3(4.0, 3.0, 4.0)
const JE_BLOCK := 36          ## Kleckse je Netz; ein volles Netz wird nicht mehr angefasst
const BLOECKE := 28           ## mehr Netze gibt es nicht: das älteste verschwindet (das Revier bleibt gezählt)
var game: Node3D
var sk: Skater
var stoff: ShaderMaterial
var bloecke: Array[MeshInstance3D] = []
var bv := PackedVector3Array()
var bn := PackedVector3Array()
var bu := PackedVector2Array()
var bu2 := PackedVector2Array()
var bc := PackedColorArray()
var bi := PackedInt32Array()
var im_block := 0
var schmutzig := false
var felder := {}
var nr := 0
var farbe_i := 0
var weg := 0.0
var alt := Vector3.ZERO
var seite := 1.0
var an := true

func setup(g: Node3D) -> void:
	game = g; sk = g.sk; stoff = ShaderMaterial.new(); stoff.shader = load("res://shaders/klecks.gdshader")
	g.combo.added.connect(_trick); g.combo.banked.connect(_gelandet)

func leeren() -> void:
	for m in bloecke: m.queue_free()
	bloecke.clear(); felder.clear(); nr = 0; _block_neu()

func aufschlag() -> float: return minf(felder.size() * .05, 3.0)   ## +5 % je Feld, höchstens +300 %

func _block_neu() -> void:
	bv = PackedVector3Array(); bn = PackedVector3Array(); bu = PackedVector2Array(); bu2 = PackedVector2Array(); bc = PackedColorArray(); bi = PackedInt32Array(); im_block = 0; schmutzig = false

func _bauen() -> void:
	if bloecke.is_empty() or bi.is_empty(): return
	var m: ArrayMesh = bloecke[-1].mesh; m.clear_surfaces(); var a := []; a.resize(Mesh.ARRAY_MAX)
	a[Mesh.ARRAY_VERTEX] = bv; a[Mesh.ARRAY_NORMAL] = bn; a[Mesh.ARRAY_TEX_UV] = bu; a[Mesh.ARRAY_TEX_UV2] = bu2; a[Mesh.ARRAY_COLOR] = bc; a[Mesh.ARRAY_INDEX] = bi
	m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a); m.surface_set_material(0, stoff)

## Ein Klecks mit Halbmesser r um p auf der Fläche mit der Normalen n. false: dort ist kein Untergrund.
func klecks(p: Vector3, n: Vector3, r: float, col: Color) -> bool:
	if im_block == 0:
		var mi := MeshInstance3D.new(); mi.mesh = ArrayMesh.new(); mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; add_child(mi); bloecke.append(mi)
		if bloecke.size() > BLOECKE: bloecke.pop_front().queue_free()
	n = n.normalized(); var t := n.cross(Vector3.RIGHT if absf(n.x) < .8 else Vector3.FORWARD).normalized().rotated(n, randf() * TAU); var b := n.cross(t)
	var N := clampi(int(r * 4.0) + 5, 5, 13); var halb := r * 1.35; var v0 := bv.size(); var ok := PackedByteArray(); ok.resize(N * N); var hoch := .012 + float(nr % 240) * .00005; var treffer := 0
	var c := col; c.a = randf()
	for j in N:
		for i in N:
			var u := float(i) / (N - 1) * 2.0 - 1.0; var w := float(j) / (N - 1) * 2.0 - 1.0; var o := p + (t * u + b * w) * halb; var h := sk.ray(o + n * .5, o - n * (.5 + r * .35))
			if h and h.normal.dot(n) > .3: ok[j * N + i] = 1; treffer += 1; bv.append(h.position + h.normal * hoch); bn.append(h.normal)
			else: bv.append(o); bn.append(n)
			bu.append(Vector2(u, w)); bu2.append(Vector2(r, 0)); bc.append(c)
	if treffer < 4:
		bv.resize(v0); bn.resize(v0); bu.resize(v0); bu2.resize(v0); bc.resize(v0)
		if im_block == 0 and bi.is_empty(): pass
		return false
	for j in N - 1:
		for i in N - 1:
			var a := j * N + i
			if ok[a] and ok[a + 1] and ok[a + N] and ok[a + N + 1]: bi.append_array([v0 + a, v0 + a + N, v0 + a + 1, v0 + a + 1, v0 + a + N, v0 + a + N + 1])
	nr += 1; im_block += 1; _feld(p)
	if r > 1.6:
		for q: Vector3 in [t, -t, b, -b]: _feld(p + q * r * .6)
	if im_block >= JE_BLOCK: _bauen(); _block_neu()
	else: schmutzig = true
	return true

func _feld(p: Vector3) -> void:
	var k := Vector3i(floori(p.x / FELD.x), floori((p.y + .6) / FELD.y), floori(p.z / FELD.z))
	if not felder.has(k): felder[k] = true; neues_feld.emit(felder.size(), p)

## Untergrund unter dem Skater: am Boden, an der Kante und an der Wand die Fläche, auf der er fährt, sonst senkrecht nach unten
func _unter(weit: float) -> Dictionary:
	var d := -sk.up if sk.st in [Skater.S.GROUND, Skater.S.LIP, Skater.S.WALL] else Vector3.DOWN
	var a := sk.position - d * .7; return sk.ray(a, a + d * weit)

## Jeder Trick: ein Klecks unter dem Skater, aus der Luft fällt die Farbe auf den Boden darunter
func _trick(gap: bool) -> void:
	if not an or game.combo.items.is_empty(): return
	var it: Dictionary = game.combo.items[-1]; farbe_i = (farbe_i + 1) % FARBEN.size(); var h := _unter(45.0)
	if h: klecks(h.position, h.normal, clampf(.36 + sqrt(maxf(float(it.pts), 0.0)) / 34.0, .42, 3.2) * (1.4 if gap else 1.0), FARBEN[farbe_i])

## Gelandete Combo: der große Klecks, dazu Spritzer in anderen Farben (mehr mit höherem Multiplikator)
func _gelandet(p: int, _b: int, m: int, _t: String) -> void:
	if not an: return
	var h := _unter(6.0)
	if not h: return
	var r := clampf(.7 + sqrt(float(p)) / 26.0, .9, 5.5); klecks(h.position, h.normal, r, FARBEN[farbe_i]); var n: Vector3 = h.normal
	var t := n.cross(Vector3.RIGHT if absf(n.x) < .8 else Vector3.FORWARD).normalized()
	for i in clampi(m + 1, 2, 9):
		var o: Vector3 = h.position + t.rotated(n, randf() * TAU) * r * randf_range(.75, 1.5); var q := sk.ray(o + n * .8, o - n * 1.2)
		if q: klecks(q.position, q.normal, r * randf_range(.16, .36), FARBEN[(farbe_i + 1 + i) % FARBEN.size()])

## Farbspur bei Grind, Manual, Lip-Trick und Wallride
func _process(_dt: float) -> void:
	if schmutzig: _bauen(); schmutzig = false
	if sk == null or not an: return
	var spur: bool = sk.st in [Skater.S.GRIND, Skater.S.LIP, Skater.S.WALL] or (sk.st == Skater.S.GROUND and sk.manual != 0)
	if not spur: alt = sk.position; weg = 0.0; return
	weg += sk.position.distance_to(alt); alt = sk.position
	if weg < .6: return
	weg = 0.0; seite = -seite; var h: Dictionary
	if sk.st == Skater.S.GRIND: var a := sk.position + sk.right() * .38 * seite + Vector3.UP * .3; h = sk.ray(a, a + Vector3.DOWN * 4.0)   # neben der Schiene auf den Boden oder die Kante
	else: h = _unter(2.0)
	if h: klecks(h.position, h.normal, randf_range(.30, .46) + minf(sk.speed() * .012, .2), FARBEN[farbe_i])
