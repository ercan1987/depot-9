class_name Combo
extends RefCounted
## Punkte, Multiplikator, Wiederholungsabzug, Special-Leiste

signal banked(points: int, base: int, mult: int, text: String)
signal lost(points: int)
signal added(gap: bool)
signal changed

var items: Array[Dictionary] = []
var score := 0
var best := 0
var special := 0.0
var used := {}
var live := 0.0          ## laufende Punkte (Grind, Manual, Grab)
const DECAY := [1.0, .75, .5, .25, .1]

func reset() -> void:
	items.clear(); score = 0; best = 0; special = 0; used.clear(); rails.clear(); boost = 1.0; live = 0; changed.emit()

## tag = Schiene bzw. Kante: dieselbe Stelle bringt in einer Combo nur einmal einen Multiplikator
func add(name: String, pts: float, gap := false, tag := "") -> void:
	var n: int = used.get(name, 0); used[name] = n + 1; var m := 1; var same := 0
	for i in items:
		if tag != "" and i.tag == tag: m = 0
		if i.name.ends_with(name): same += 1
	if same >= 3 and not gap: m = 0
	if m == 0: pts *= .25
	items.append({name = name, pts = pts * (1.0 if gap else DECAY[mini(n, 4)]) * boost, gap = gap, spin = 0, tag = tag, m = m}); added.emit(gap); changed.emit()

var boost := 1.0             ## Bonus „Doppelte Punkte“
var rails := {}              ## Abnutzung je Schiene: 0 frisch … 1 ausgelutscht
const RAIL_REST := 40.0      ## Sekunden, bis eine Schiene wieder voll zählt
func rail_factor(g: String) -> float:
	var w: float = rails.get(g, 0.0); var k := clampf(1.0 - w, .05, 1.0); rails[g] = clampf(w + .45, 0, 1.6); return k * k
func wear(g: String, dt: float) -> void: rails[g] = minf(rails.get(g, 0.0) + dt * .10, 1.6)
var _fade := 0.0
func tick(dt: float) -> void:
	_fade += dt
	if _fade > 10.0:   # abgenutzte Tricks erholen sich langsam
		_fade = 0
		for k: String in used: used[k] = maxi(0, used[k] - 1)
	for g: String in rails: rails[g] = maxf(0.0, rails[g] - dt / RAIL_REST)

func grow(pts: float) -> void:
	if items: items[-1].pts += pts * boost

## Drehung veredelt den letzten Trick (oder zählt allein)
func spin(half_turns: int, from: int) -> void:
	if half_turns <= 0: return
	var deg := half_turns * 180; var m := 1.0 + half_turns * .5
	for i in range(items.size() - 1, from - 1, -1):
		if not items[i].gap: items[i].pts *= m; items[i].name = "%d %s" % [deg, items[i].name]; items[i].spin = deg; changed.emit(); return
	add("%d" % deg, 100 * half_turns)

func rename_last(name: String, pts: float) -> void:
	if items: items[-1].name = name; items[-1].pts = pts; changed.emit()

func base() -> int:
	var s := 0.0
	for i in items: s += i.pts
	return int(s / 10.0) * 10

func mult() -> int:
	var m := 0
	for i in items: m += i.m
	return maxi(m, 1)
func active() -> bool: return not items.is_empty()

func text() -> String:
	var a := PackedStringArray()
	for i in items: a.append(i.name if i.m > 0 else "(" + i.name + ")")
	return " + ".join(a)

func bank() -> int:
	if items.is_empty(): return 0
	var b := base(); var m := mult(); var p := b * m; score += p; best = maxi(best, p); special = clampf(special + p / 9000.0 + m * .02, 0, 1); var t := text(); items.clear(); banked.emit(p, b, m, t); changed.emit(); return p

func fail() -> void:
	var had := active(); var worth := base() * mult(); items.clear(); special = 0
	if had: lost.emit(worth)
	changed.emit()
