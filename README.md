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
| `scripts/combo.gd` | Punkte, Multiplikator, Special-Leiste |
| `scripts/level.gd` | Materialien, Kollision, Rails, Tor, Sammelobjekte |
| `scripts/game.gd` | Run, Ziele, Gaps |
| `scripts/hud.gd` | Anzeige und Menüs |
| `assets/level.json` | Startpunkte, Rails, Gaps, Sammelobjekte (von Hand änderbar) |
| `tools/` | Level-Generator und Licht-Bake (Python + Blender-Modul `bpy`) |
| `tests/` | Automatische Fahrer und Stresstest |

## Online-Version aktualisieren
In Godot *Projekt → Exportieren → Web* nach `docs/index.html` exportieren (Threads aus), dann committen und pushen. GitHub Pages liefert den Ordner `docs/` aus.

## Level ändern
Sammelobjekte, Gaps und Startpunkt: `assets/level.json`.
Rampen, Wände, Rails: `tools/build_level.py`, danach `bake.py`, `post.py`, `pano.py`, `assets.py`. Das Licht ist fest eingebacken, deshalb braucht neue Geometrie einen neuen Bake.

## Herkunft der Inhalte
Leveldesign, Code, Grafiken, Graffiti, Board, Mütze und Geräusche: eigens für dieses Spiel erstellt.
Alles Übrige ist CC0 (gemeinfrei, auch kommerziell nutzbar):
- Texturen, Requisiten, Himmel: Poly Haven (polyhaven.com)
- Körper, Kleidung, Skelett: MakeHuman Community, CC0-Freigabe 2020
- Musik (opengameart.org): „Fast cheerful punk rock (lo-fi)“, „Punk Hardcore – Flesh and Blood“, „Punk Rock Metal Background Music – W4CK“, „Funky Hip Hop Lofi Jam“
- Schriften: Anton, Barlow Condensed (SIL Open Font License)
