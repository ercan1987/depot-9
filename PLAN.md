# Fahrplan (Stand 25.12.2026)

1. **Level 10, das Finale: Riesiges Kinderzimmer „Kuddelmuddel“** (Version 17). Der Skater ist so groß wie eine Spielfigur.
   Acht Ebenen: Mausgang unter den Dielen, Zimmerboden, Puppenhaus, Bett, Schreibtisch mit Fensterbank, Regal, Kleiderschrank, Krakelland (gemalte Welt hinter einer Kinderzeichnung).
   Selbst fahren: ferngesteuertes Auto, Papierflieger, Spielzeugeisenbahn, Glasmurmel in der Murmelbahn, Mobile, Lineal-Katapult.
2. **Fertig in Version 18: Adventure-Modus in einer offenen Großstadt im New-York-Stil** (eigener Modus neben den Levels).
   - Geschichte: „Vom Nobody zum Profi“ – ohne alles ankommen, Leute treffen, Aufträge, Sponsoren, Viertel freischalten.
   - Fortbewegung und Möglichkeiten, Wunsch des Nutzers: zu Fuß gehen, Autos und Taxis fahren, U-Bahn und Busse, Boot und Hubschrauber und alles, was man sonst in einer Großstadt machen kann. Nichts künstlich begrenzen.

3. **Läuft: Charakterdesign für einen Charakter-Builder im Sprühdosen-Look (Bild A2, entschieden am 25.12.2026).** Der Nutzer will erst nur Charakterdesign; Spielszenen und Look-Test im Spiel sind zurückgestellt. Figur 01 (der Mann als 3D-Objekt ohne Skelett), siebte Fassung: Netz und gemalte Textur des Körpers sind abgenommen; das Gesicht wurde in Fassung 6 neu gemalt (`tools/figur/gesicht.py`), danach wollte der Nutzer „die Abweichung gleich null setzen und perfektionieren“. Erledigt in Fassung 7: A2 mit Messgitter vermessen, Mütze (33 cm breit, höher in der Stirn), Haare (hinter den Ohren, Spitzen schwingen nach außen, Strähnen in der Stirn als Form), Ohr, Hals und Gesichtszüge danach neu; Kopf, Haare und Mütze neu vernetzt, Shirt, Arme, Hose und Schuhe Punkt für Punkt wie zuvor (21.672 Vierecke = 43.344 Dreiecke, `tools/figur/stand/mann_netz.npz`); Textur 2560 × 2560 mit mehr Dichte für Gesicht und Mütze. Ergebnis `docs/figur/`, Ansicht https://ercan1987.github.io/depot-9/figur/ . Bisherige Rückmeldungen: erste Fassung „sehr schlecht“, Netz der zweiten „Müll“, dritte „Netz ganz ok“, Handgelenke merkwürdig, vierte „Texturen eine Katastrophe“ (aus fünf Zeichnungen zusammengerechnet; verworfen), fünfte „viel besser, nur Gesicht komplett neu“, sechste „Abweichung gleich null setzen“. Offen: Rückmeldung zum Kopf, dann Bausteine für den Builder, Skelett mit Kantenringen an den Gelenken, die Frau. Alles Weitere: `konzept/charaktere/README.md`.

Grundsätze aus den bisherigen Runden: Spielspaß und Abwechslung zuerst, viele Ebenen, logisch aufgebaut, Rampen mit Anlauf, Landung und Luft nach oben, alles fest, kein Durchsehen, keine unsichtbaren Grenzen, viele Fahrzeuge und Interaktionen.

## Entwurf Adventure-Modus: „New Fork City“ (erfundene Stadt)
- **Welt**: Insel, rund 900 × 620 m, Straßenraster mit Avenues und Streets, eine schräge Hauptstraße, großer Park in der Mitte, Leuchtreklame-Platz, Bankenviertel mit Hochhäusern, Backstein-Viertel mit Feuerleitern und Dächern, Hafen mit Pier und Hubschrauberplatz, Hängebrücke zur Vorstadt. U-Bahn mit echten Stationen unter der Erde. Rand: Wasser mit sichtbarer Kaimauer, keine unsichtbaren Grenzen.
- **Licht**: kein Einbacken wie in den Leveln (zu groß), sondern Tag und Nacht mit Sonne, Himmelslicht, vorberechneter Umgebungsverdeckung je Eckpunkt und Fensterlichtern.
- **Bewegen**: Skaten mit der bekannten Physik, absteigen und laufen, Autos und Taxis, Busse, U-Bahn, Boot, Hubschrauber.
- **Geschichte in Kapiteln**: 1 Ankunft (Nobody, geliehenes Board), 2 Kiez (Leute treffen, erste Aufträge, eigenes Zimmer), 3 erster Sponsor, 4 Vorstadt und Hafen, 5 Turnier auf dem Leuchtreklame-Platz, 6 Profi. Jedes Kapitel schaltet ein Viertel frei; gesperrte Viertel haben sichtbare Baustellenzäune.
- **Aufträge**: Lieferfahrten, Rennen, Foto- und Videospots, S-K-A-T-E gegen Rivalen, Suchen, Verfolgen, Taxi fahren, Hubschrauber-Shooting.
- **Alltag**: Geld, Läden (Bretter, Rollen, Kleidung), Imbiss, Basketballkorb, Spielhalle, Graffiti, Angeln, Straßenmusik, Wohnung einrichten.
- **Technik**: eigene Skripte unter `scripts/stadt/`, eigenes Paket `docs/stadt.pck`, Generator unter `tools/stadt/`.
