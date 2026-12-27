# Redesign it.mazepin.ch

## Ziel
Persönliches Archiv der Schularbeiten von Noah: Dokumente schnell finden.
Die Zugangsdaten in alten Dateien gehören zu Testsystemen, die es nicht mehr gibt. Diese Dateien bleiben.

**Nicht-Ziele:** Portfolio, Blog, CMS, Volltextsuche in PDFs, Umschreiben der Git-Historie.
**Darf nicht passieren:** ein Dokument geht verloren oder ändert seine URL.

## Ansätze
- **A. Eine Seite mit Suche (gewählt):** alles sofort auffindbar, eine HTML-Datei zu pflegen. Nachteil: neue Dateien von Hand eintragen.
- B. Unterseiten mit gemeinsamem CSS: kleinste Änderung, aber mehr Klicks und 28 fast gleiche Dateien.
- C. Jekyll: listet Dateien automatisch, braucht aber Ruby, und Titel bleiben Handarbeit.

## Seite
- Reines HTML, CSS und etwas JavaScript. Keine Abhängigkeiten, kein Build.
- Kopf mit Name und Suchfeld, darunter Sprunglinks: Module, ÜK, ABU, Wirtschaft.
- Pro Modul: Nummer, Titel, Dokumentliste mit Dateityp. Grösse nur ab 5 MB.
- Suche filtert beim Tippen nach Nummer, Titel, Dokumentname und Dateityp. Trifft sie Nummer oder Titel, erscheinen alle Dokumente des Moduls. Bei null Treffern steht ein Hinweis.
- Ohne JavaScript bleibt die ganze Liste sichtbar.
- Hell/Dunkel nach Systemeinstellung, Handy-tauglich, per Tastatur bedienbar.
- Aussehen: ruhig, viel Weissraum, Systemschrift, Salbeigrün der alten Seite als Akzent.

## Aufräumen
- 28 Unterseiten und ihre 28 CSS-Dateien löschen.
- `404.html` leitet alte Adressen weiter (`/Modul/122/` und `/Modul/122/index.html` nach `/#m122`, ÜK nach `/#uk184`).
- Links reparieren: `conf2.conf` (122), `Fallstudie.pptx` (306).
- Modul 114 verlinkt heute die Zusammenfassung von 104. Ersetzen durch das eigene Dokument `QRStrichcode_Gertsch_Baumgartner.pdf`.
- Bisher nicht verlinkte Dokumente aufnehmen: 117 Fallstudie Muster GmbH, 214 Alternativen zu Outlook, ük184 zweite OPNsense-Konfiguration.
- Doppelten Git-Eintrag `Modul/437/Präsentation.pptx` entfernen (gleicher Inhalt, andere Unicode-Schreibweise). Die verlinkte bleibt.
- `favicon.png` von 1024 auf 64 Pixel verkleinern.
- Tippfehler in Linktexten korrigieren. Dateinamen bleiben, damit URLs gleich bleiben.
- `docs/superpowers` vor dem Merge löschen, sonst landet es auf der Webseite.

## Modultitel (aus dem Gedächtnis, nicht online bestätigt, bitte prüfen)
| Nr. | Titel |
|---|---|
| 100 | Daten charakterisieren, aufbereiten und auswerten |
| 104 | Datenmodell implementieren |
| 114 | Codierungs-, Kompressions- und Verschlüsselungsverfahren einsetzen |
| 117 | Informatik- und Netzinfrastruktur für ein kleines Unternehmen realisieren |
| 122 | Abläufe mit Scripts/Makros automatisieren |
| 123 | Serverdienste in Betrieb nehmen |
| 126 | Peripheriegeräte im Netzwerkbetrieb einsetzen |
| 129 | LAN-Komponenten in Betrieb nehmen |
| 133 | Web-Applikation realisieren |
| 141 | Datenbanksystem in Betrieb nehmen |
| 143 | Backup- und Restore-Systeme implementieren |
| 145 | Netzwerk betreiben und erweitern |
| 146 | Internetanbindung für ein Unternehmen realisieren |
| 157 | IT-System-Einführung planen und durchführen |
| 182 | Systemsicherheit implementieren |
| 214 | Benutzer/innen im Umgang mit Informatikmitteln instruieren |
| 239 | Internetserver in Betrieb nehmen |
| 306 | IT-Kleinprojekt abwickeln |
| 403 | Programmabläufe prozedural implementieren |
| 404 | Objektbasiert programmieren nach Vorgabe |
| 431 | Aufträge im IT-Umfeld selbstständig durchführen |
| 437 | Im Support arbeiten |
| ÜK 101 | Webauftritt erstellen und veröffentlichen |
| ÜK 105 | Datenbanken mit SQL bearbeiten |
| ÜK 127 | Server betreiben |
| ÜK 130 | Netzwerke ausmessen und prüfen |
| ÜK 184 | Netzwerksicherheit implementieren |
| ÜK 305 | Betriebssysteme für den Multiuserbetrieb installieren und konfigurieren |

## Prüfen
- Skript: jeder Link zeigt auf eine Datei, jedes Dokument ist verlinkt.
- Vorher/nachher: kein Dokument fehlt, keines ist verändert.
- Im Browser: Suche, Weiterleitungen, Handybreite, hell und dunkel.
- Danach lokal zeigen. Kein Push und kein Merge ohne Freigabe.
