# Depot 9

**Im Browser spielen: https://ercan1987.github.io/depot-9/**

3D-Skatespiel im Stil der Arcade-Klassiker um 2000. Eine alte Lokhalle auf fünf Ebenen: Keller, Halle, Galerie, Dachboden und Dach, dazu der Hof. Godot 4.8, Compatibility-Renderer (läuft im Browser).
Öffnen: `project.godot` in Godot 4.8 laden, F5.

## Aufbau
| Ort | Inhalt |
|---|---|
| `scenes/main.tscn` | Spiel (Kamera, Sonne, Umgebung) |
| `scenes/depot.tscn` | Level (Geometrie + Requisiten) |
| `scripts/skater.gd` | Skate-Physik; Stellschrauben stehen oben als Konstanten |
| `scripts/rig.gd` | Prozedurale Animation, IK, Sturz-Ragdoll |
| `scripts/tricks.gd` | Trickliste, Punkte, Specials |
| `scripts/controls.gd` | Eingabe mit Puffern (Tastatur, Gamepad, Touch) |
| `scripts/fx.gd` | Funken, Staub, Sammel-Effekte |
| `scripts/cam.gd` | Verfolger- und Halfpipe-Kamera |
| `scripts/combo.gd` | Punkte, Multiplikator, Special-Leiste |
| `scripts/level.gd` | Materialien, Kollision, Rails, Tor, Sammelobjekte |
| `scripts/game.gd` | Run, Ziele, Gaps |
| `scripts/hud.gd` | Anzeige und Menüs |
| `assets/level.json` | Startpunkte, Rails, Gaps, Sammelobjekte (von Hand änderbar) |
| `tools/` | Level-Generator und Licht-Bake (Python + Blender-Modul `bpy`) |
| `scripts/sfx.gd` | Musik, Geräusche, Lautstärken |
| `tests/` | Automatische Fahrer und Stresstest |

## Steuerung
| Aktion | Tastatur | Gamepad |
|---|---|---|
| Lenken, in der Luft drehen | Pfeile / WASD, Q / E | Stick, LB / RB |
| Ollie | Leertaste | A |
| Fliptrick (springt am Boden selbst ab) | J + Richtung | X |
| Grab | L + Richtung | B |
| Grind, Lip-Trick, Wallride (springt selbst auf die Kante) | K halten | Y |
| Manual | Shift / O | RT |
| Revert | Q / E nach der Landung | LB / RB |
| Halfpipe-Kamera wechseln | C | – |
| Nächster Titel / Musik an, aus | N / M | – |
| Pause / Neustart | Esc / R | Start / – |

## Fünf Ebenen und Sammelalbum
Rampen, Stiegen, Aufzug (Keller, Halle, Galerie, Dach) und Turbolüfter verbinden die Ebenen. Aufzug und Lüfter lösen beim Drauffahren aus.
Mixtapes, Goldrollen, Spraydosen, Geldbündel, Geheimorte und Gaps bleiben im Album gespeichert. D-E-P-O-T, Uhren und Turbo-, Sprung-, Balance- und X2-Marken gelten für den laufenden Run.

## Punkte beim Grinden
Dieselbe Rail bringt in einer Combo nur beim ersten Mal einen Multiplikator, danach 25 % der Punkte. Sie nutzt sich außerdem ab und erholt sich in etwa 40 Sekunden (`scripts/combo.gd`).

## Tests
Aufruf: `godot --headless --fixed-fps 60 res://tests/<name>.tscn`
- `novice`: fährt wie ein Anfänger, zählt Landungen und Stürze
- `tour`: prüft, ob alle Verbindungen zwischen den Ebenen befahrbar sind
- `fuzz`: zufällige Eingaben auf allen Ebenen, sucht Festhängen und Herausfallen
- `farm`: versucht, an einer Rail endlos Punkte zu sammeln
- `smooth`: misst Rucke von Kamera und Figur

## Online-Version aktualisieren
In Godot *Projekt → Exportieren → Web* nach `docs/index.html` exportieren (Threads aus), dann committen und pushen. GitHub Pages liefert den Ordner `docs/` aus.

## Level ändern
Sammelobjekte, Gaps und Startpunkt: `assets/level.json`.
Rampen, Wände, Rails: `tools/build_level.py` und `tools/level_ext.py` (Keller, Dachboden, Dach), danach `bake.py`, `post.py`, `pano.py`, `assets.py`. Das Licht ist fest eingebacken, deshalb braucht neue Geometrie einen neuen Bake.

## Herkunft der Inhalte
Leveldesign, Code, Grafiken, Graffiti, Board und Mütze: eigens für dieses Spiel erstellt.
Außer den Schriften ist alles Übrige CC0 (gemeinfrei, auch kommerziell nutzbar):
- Texturen, Requisiten, Himmel: Poly Haven (polyhaven.com)
- Körper, Kleidung, Skelett: MakeHuman Community, CC0-Freigabe 2020
- Musik: fünf eigene Titel (`tools/music/`), eingespielt mit den CC0-Samples von Karoryfer Lecolds (big-rusty-drums, emilyguitar, growlybass); dazu „Fast cheerful punk rock (lo-fi)“ und „Punk Hardcore – Flesh and Blood“ (opengameart.org)
- Geräusche (`tools/sfx3.py`) aus CC0-Aufnahmen von opengameart.org: Holzbrüche, Schläge, Metall- und Holztreffer, Schritte, Schwünge, Aufzugtüren, Dampfkessel, Lüfter, Münzen, Power-ups
- Publikum (opengameart.org): „Applause in a large hall or church“, „Cheers“, „Au Yeah“

Schriften: Anton, Barlow Condensed (SIL Open Font License), Permanent Marker (Apache License 2.0)
