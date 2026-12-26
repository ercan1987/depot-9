# Fahrplan (Stand 26.12.2026)

1. **Level 10, das Finale: Riesiges Kinderzimmer „Kuddelmuddel“** (Version 17). Der Skater ist so groß wie eine Spielfigur.
   Acht Ebenen: Mausgang unter den Dielen, Zimmerboden, Puppenhaus, Bett, Schreibtisch mit Fensterbank, Regal, Kleiderschrank, Krakelland (gemalte Welt hinter einer Kinderzeichnung).
   Selbst fahren: ferngesteuertes Auto, Papierflieger, Spielzeugeisenbahn, Glasmurmel in der Murmelbahn, Mobile, Lineal-Katapult.
2. **Fertig in Version 18: Adventure-Modus in einer offenen Großstadt im New-York-Stil** (eigener Modus neben den Levels).
   - Geschichte: „Vom Nobody zum Profi“ – ohne alles ankommen, Leute treffen, Aufträge, Sponsoren, Viertel freischalten.
   - Fortbewegung und Möglichkeiten, Wunsch des Nutzers: zu Fuß gehen, Autos und Taxis fahren, U-Bahn und Busse, Boot und Hubschrauber und alles, was man sonst in einer Großstadt machen kann. Nichts künstlich begrenzen.

3. **Läuft: Charakterdesign für einen Charakter-Builder im Sprühdosen-Look (Bild A2, entschieden am 25.12.2026).** Figur 01 (der Mann) ist seit Version 19 (26.12.2026) **mit Skelett im Spiel**: 26 Knochen, angetrieben von `scripts/rig.gd`, gemalte Textur ohne Licht plus schwarze und weiße Kontur-Hülle, Bewegung an die Figur angepasst und belebt (Strecken/Stauchen, Schweben, Haare, Kopf waagerecht). Die Level bleiben auf Wunsch des Nutzers vorerst realistisch. Einzelheiten, Prüfungen und offene Punkte: `konzept/charaktere/README.md`, Abschnitt „Skelett und Spiel“; Kurzfassung im `README.md`, Abschnitt „Neue Figur“. **Nächste sinnvolle Schritte** (noch nicht beauftragt): Rückmeldung des Nutzers zu den Animationen (Video `Figur 01 Animationen.mp4` ging am 26.12. raus), Fingerknochen und Gesichtsausdrücke, Brett im Sprühdosen-Look, die Frau aus A2, Builder-Teile, Look-Test eines Levels (Lokhalle) mit Stufenlicht und Konturen.
4. **Seit Version 20 (26.12.2026): die ganze Grafik im Graffiti-Look und Farbkleckse mit Revier** (Wunsch des Nutzers: „bunt, schrill, verrückt“, Kleckse „im Sinne von Splatoon“, mehr Punkte für mehr markierte Bereiche). Stand, Technik und Regeln: `README.md`, Abschnitt „Graffiti-Look, Farbkleckse und Revier“. Erste Fassung, Rückmeldung des Nutzers steht aus. **Offen / nächste Schritte:** Look je Level abstimmen (bisher ein Rezept für alle), Wände mit echten Graffiti-Motiven statt Kreisen, Revier in Prozent des Parks und als eigenes Ziel, Revier im Adventure werten, Farbwahl im Builder, Kleckse auf bewegten Dingen, Tempo auf dem Handy messen.

Grundsätze aus den bisherigen Runden: Spielspaß und Abwechslung zuerst, viele Ebenen, logisch aufgebaut, Rampen mit Anlauf, Landung und Luft nach oben, alles fest, kein Durchsehen, keine unsichtbaren Grenzen, viele Fahrzeuge und Interaktionen.

## Entwurf Adventure-Modus: „New Fork City“ (erfundene Stadt)
- **Welt**: Insel, rund 900 × 620 m, Straßenraster mit Avenues und Streets, eine schräge Hauptstraße, großer Park in der Mitte, Leuchtreklame-Platz, Bankenviertel mit Hochhäusern, Backstein-Viertel mit Feuerleitern und Dächern, Hafen mit Pier und Hubschrauberplatz, Hängebrücke zur Vorstadt. U-Bahn mit echten Stationen unter der Erde. Rand: Wasser mit sichtbarer Kaimauer, keine unsichtbaren Grenzen.
- **Licht**: kein Einbacken wie in den Leveln (zu groß), sondern Tag und Nacht mit Sonne, Himmelslicht, vorberechneter Umgebungsverdeckung je Eckpunkt und Fensterlichtern.
- **Bewegen**: Skaten mit der bekannten Physik, absteigen und laufen, Autos und Taxis, Busse, U-Bahn, Boot, Hubschrauber.
- **Geschichte in Kapiteln**: 1 Ankunft (Nobody, geliehenes Board), 2 Kiez (Leute treffen, erste Aufträge, eigenes Zimmer), 3 erster Sponsor, 4 Vorstadt und Hafen, 5 Turnier auf dem Leuchtreklame-Platz, 6 Profi. Jedes Kapitel schaltet ein Viertel frei; gesperrte Viertel haben sichtbare Baustellenzäune.
- **Aufträge**: Lieferfahrten, Rennen, Foto- und Videospots, S-K-A-T-E gegen Rivalen, Suchen, Verfolgen, Taxi fahren, Hubschrauber-Shooting.
- **Alltag**: Geld, Läden (Bretter, Rollen, Kleidung), Imbiss, Basketballkorb, Spielhalle, Graffiti, Angeln, Straßenmusik, Wohnung einrichten.
- **Technik**: eigene Skripte unter `scripts/stadt/`, eigenes Paket `docs/stadt.pck`, Generator unter `tools/stadt/`.
