class_name Opt
extends RefCounted
## Einstellungen, die der Browser behält
static var cam := 1          ## Kameraabstand: 0 nah, 1 normal, 2 weit
static var pipe := true      ## Halfpipe von der Seite
static var shake := true
static var gfx := 0          ## 0 automatisch, 1 schön, 2 schnell
static var tips := true
static var look := 0         ## 0 real (Foto-Texturen), 1 Cartoon (gemalte Texturen, Licht in Stufen, Konturen); bisher nur in der Lokhalle
const F := "user://einstellungen.cfg"
const K := ["cam", "pipe", "shake", "gfx", "tips", "look"]
static func read() -> void:
	var c := ConfigFile.new()
	if c.load(F) != OK: return
	cam = c.get_value("o", "cam", 1); pipe = c.get_value("o", "pipe", true); shake = c.get_value("o", "shake", true); gfx = c.get_value("o", "gfx", 0); tips = c.get_value("o", "tips", true); look = c.get_value("o", "look", 0)
static func write() -> void:
	var c := ConfigFile.new(); c.set_value("o", "cam", cam); c.set_value("o", "pipe", pipe); c.set_value("o", "shake", shake); c.set_value("o", "gfx", gfx); c.set_value("o", "tips", tips); c.set_value("o", "look", look); c.save(F)
