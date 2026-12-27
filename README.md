# IT.Mazepin.ch

Archiv meiner Dokumentationen und Arbeiten aus der Informatiklehre: <https://it.mazepin.ch>

Statische Seite auf GitHub Pages, ohne Build und ohne Abhängigkeiten.

| Pfad | Inhalt |
|---|---|
| `index.html`, `index.css` | Seite mit Dokumentliste und Suche |
| `404.html` | Leitet alte Adressen wie `/Modul/122/` weiter |
| `Modul/`, `ÜK/`, `ABU/`, `WIR/` | Dokumente |
| `_check.py` | Findet kaputte Links und nicht verlinkte Dokumente |

## Dokument hinzufügen

1. Datei in den passenden Ordner legen, z. B. `Modul/122/`.
2. In `index.html` beim Modul eine Zeile ergänzen:
   ```html
   <li><a href="/Modul/122/Datei.pdf" target="_blank">Name</a> <small>PDF</small></li>
   ```
3. Prüfen: `git add -A && python3 _check.py`

## Lokal ansehen

```sh
python3 -m http.server
```

Dann <http://localhost:8000> öffnen. Die Weiterleitungen aus `404.html` funktionieren nur auf GitHub Pages.
