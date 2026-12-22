# Depot 9

**Im Browser spielen: https://ercan1987.github.io/depot-9/**

3D-Skatespiel im Stil der Arcade-Klassiker um 2000. Godot 4.8, Compatibility-Renderer (läuft im Browser).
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

`tests/novice.tscn` fährt automatisch wie ein Anfänger und zählt Landungen und Stürze: `godot --headless --fixed-fps 120 res://tests/novice.tscn`

## Online-Version aktualisieren
In Godot *Projekt → Exportieren → Web* nach `docs/index.html` exportieren (Threads aus), dann committen und pushen. GitHub Pages liefert den Ordner `docs/` aus.

## Level ändern
Sammelobjekte, Gaps und Startpunkt: `assets/level.json`.
Rampen, Wände, Rails: `tools/build_level.py`, danach `bake.py`, `post.py`, `pano.py`, `assets.py`. Das Licht ist fest eingebacken, deshalb braucht neue Geometrie einen neuen Bake.

## Herkunft der Inhalte
Leveldesign, Code, Grafiken, Graffiti, Board, Mütze und Geräusche: eigens für dieses Spiel erstellt.
Außer den Schriften ist alles Übrige CC0 (gemeinfrei, auch kommerziell nutzbar):
- Texturen, Requisiten, Himmel: Poly Haven (polyhaven.com)
- Körper, Kleidung, Skelett: MakeHuman Community, CC0-Freigabe 2020
- Musik (opengameart.org): „Fast cheerful punk rock (lo-fi)“, „Punk Hardcore – Flesh and Blood“, „Punk Rock Metal Background Music – W4CK“, „Funky Hip Hop Lofi Jam“
- Publikum (opengameart.org): „Applause in a large hall or church“, „Cheers“, „Au Yeah“

Schriften: Anton, Barlow Condensed (SIL Open Font License), Permanent Marker (Apache License 2.0)
