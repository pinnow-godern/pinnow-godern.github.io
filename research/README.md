# Recherche und Rohmaterial

Alles, was für die neue Dorfseite gesammelt wurde. Nicht Teil der gebauten Seite.

| Ordner | Inhalt | Herkunft |
|---|---|---|
| `quellen/gemeinde-pinnow.de/` | Orts-App der Gemeinde (gemeinde-pinnow.orts.app): `scope.json` (Menü, Seitenliste), `text/*.md` (Text je Seite), `html/` (gerendertes DOM), `index.json` (Seiten → Bilder, Dateien, Links), `pdf-text/` (Text der PDFs) | gerendert mit Headless-Chrome, `scripts/crawl_ortsapp.py`, 2026-12-06 |
| `quellen/pinnow-godern.de/` | WordPress der Wählergemeinschaft AKTIVE: `posts*.json`, `pages.json`, `media*.json` (Rohdaten), `beitraege/` (137 Beiträge als Markdown), `seiten/` (7 Seiten) | WordPress-REST-API, 2026-12-06. godern-pinnow.de leitet hierher um. |
| `assets/gemeinde-pinnow.de/dateien/` | 48 PDFs: Petermännchenpost 2010–2025, Leitbild, Verkehrskonzept, Wahlergebnisse, Baumpflegevertrag, Mittagstisch | Liste: `dateien_herkunft.csv` |
| `assets/gemeinde-pinnow.de/bilder/` | 154 Bilder der Orts-App | Liste: `bilder_herkunft.csv` (Bild → Seiten) |
| `assets/pinnow-godern.de/` | 178 Medien (Fotos, Folien Goderner Strand, Novasol-PDFs) | `quellen/pinnow-godern.de/medien.json` |
| `assets/commons/` | freie Fotos von Wikimedia Commons | `commons.json`: Urheber, Lizenz, Quellseite je Datei |
| `recherche/` | Web-Recherche mit Quellen: Geschichte, Kirche, Natur, Wandern, Sagen | |
| `SITEMAP.md` | Seitenbaum und Abgleich Altinhalt → neue Seite | |

## Rechte

- Texte der Altseiten: nur als Grundlage, auf der neuen Seite selbst formuliert.
- Fotos der Orts-App und von pinnow-godern.de: Rechte bei der Gemeinde bzw. den Verfassern. Vor Veröffentlichung klären. Bis dahin liegen sie nur lokal (`public/fotos/` ist gitignored wie bei Raben Steinfeld).
- Commons-Fotos: frei, Urheber und Lizenz auf der Seite nennen.
- Politische Beiträge, Mitgliederfotos und Wahlkampf von pinnow-godern.de: nur Archiv, nicht öffentlich.
