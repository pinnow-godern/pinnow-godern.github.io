# Pinnow & Godern · Dorfwebseite

Dorfwebseite für Pinnow und Godern am Pinnower See (Gemeinde Pinnow, Amt Crivitz). Schwerpunkt Besucher, dazu Bürgerservice. Statische Astro-Seite, zugleich App fürs Handy (PWA).
Kein CMS, keine Datenbank. Inhalte sind Markdown-Dateien in `src/content/`.
Zweisprachig: Deutsch (Standard) an der Wurzel, Englisch unter `/en/`. Wie die Übersetzungen gepflegt werden: [AGENTS.md](AGENTS.md#englisch).

## Pflege

Über Jaide oder direkt im Repo. Regeln und Rezepte: [AGENTS.md](AGENTS.md).

## Lokal ansehen

```bash
npm install
npm run dev -- --host   # http://localhost:4321, im WLAN über die IP des Rechners
```

## Veröffentlichen

Jeder Push auf `main` baut und veröffentlicht automatisch (`.github/workflows/deploy.yml`, GitHub Pages).

Repo-Variablen (Settings › Secrets and variables › Actions › Variables):

| Variable | Wirkung |
|---|---|
| `SITE_INDEX` | `1` = für Suchmaschinen freigeben (erst zum Go-Live) |
| `MATOMO_URL`, `MATOMO_SITE_ID` | Besucherzählung, später |

## Domain www.gemeinde-pinnow.de (zum Go-Live)

1. Settings › Pages › Custom domain: `www.gemeinde-pinnow.de`, dann „Enforce HTTPS“.
2. DNS beim Domain-Anbieter: `www` CNAME → `<konto>.github.io`; Apex A-Records → 185.199.108.153, .109.153, .110.153, .111.153.
3. `SITE_INDEX=1` setzen.

## Fotos

`public/fotos/`: freie Fotos von Wikimedia Commons, Nachweis auf jeder Seite (`bildnachweis`). Liste mit Lizenzen: `research/assets/commons/commons.json`. Fotos aus der Orts-App und von pinnow-godern.de liegen nur in `research/assets/`, Rechte vor Nutzung klären.
Neue Fotos ebenfalls nach `public/fotos/`, Fotograf im Footer bzw. auf der Seite nennen.

## Recherche

`research/`: gesicherte Altseiten (gemeinde-pinnow.de, pinnow-godern.de), Recherche mit Quellen, Seitenbaum mit Inhaltsabgleich (`research/SITEMAP.md`). Wird nicht veröffentlicht.
