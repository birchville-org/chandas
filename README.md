# Chandas

Sammlung von Subprojekten zur Sanskrit-Metrik (*Chandas*) mit Audiosegmenten, kuratierten Silbennotationen und statischen HTML-Leseseiten. Die Auslieferung über GitHub Pages erfolgt unter `https://docs.birchville.org/chandas/` (erreichbar über den Traefik-Redirect `https://chandas.birchville.org/`).

## Publikation & Verzeichnisstruktur

- `index.html` und `.github/workflows/deploy.yml` bilden den Einstiegspunkt für GitHub Pages (`_site/` wird beim Workflow-Deploy aus `index.html`, gemeinsamen Assets und jedem `<Subprojekt>/docs/` unter `/<Subprojekt>/` zusammengestellt).
- Jedes Subprojekt folgt einer einheitlichen 3-Ordner-Aufteilung:
  - `input/` – Quell- und Masterdaten (zugeschnittene Audiosegmente unter `segmente/`, Text- und Übersetzungsdateien unter `texte/`, kuratierte Silben- und Notentabellen unter `silben/`, `Marken_alle.txt` als reine Referenzdokumentation der manuellen Schnittmarken – wird von keinem Skript eingelesen).
  - `work/` – Analyse-, Editor- und Build-Skripte (`pitch.py`, `silbennoten.py`, `final.py`) sowie HTML-Templates (`editor.html`, `final.html`).
  - `docs/` – Eigenständig auslieferbare, statische Publikationsseiten (`index.html`, `<metrum>.html`, `birchville.css`, `assets/`, `audio/<metrum>.m4a`) im Birchville-„Scholarly Synthesis“-Design (Light/Dark Mode, responsives Viewport-Layout, Brand- und Link-Preview-Meta-Tags). Die Editionsoberfläche ist bewusst einsprachig Deutsch (`de`) passend zu den deutschen Versübersetzungen unter `input/texte/`.

Lokale Rohaufnahmen (`*/input/Original_iPhone/`), Audacity-Arbeitsdateien (`*/work/*.aup4*`, `*/work/*.aiff`), temporäre Build-Ausgaben (`_site/`) und generierte Editor-HTML-Seiten (`*/work/editor/`) sind über `.gitignore` ausgeschlossen.

## Voraussetzungen & Pipeline (`SanskritMetrik`)

- **Voraussetzungen**: Python 3 (nur Standardbibliothek) sowie `ffmpeg` im `PATH` (nur für `pitch.py` über `silbennoten.py`, falls eine `.tsv`-Datei noch nicht existiert und neu aus Audio berechnet wird).
- **Ablauf**:
  1. `python3 SanskritMetrik/work/silbennoten.py` – erzeugt fehlende `input/silben/<name>_silben.tsv` (vorhandene `.tsv`-Dateien werden **nie** überschrieben; zum Neuberechnen zuerst löschen) und generiert lokale Editor-Seiten unter `SanskritMetrik/work/editor/<name>.html`.
  2. Optionale manuelle Tonhöhen- und Timing-Korrektur im Browser über `SanskritMetrik/work/editor/<name>.html`, anschließend über „TSV speichern“ direkt nach `SanskritMetrik/input/silben/<name>_silben.tsv` sichern.
  3. `python3 SanskritMetrik/work/final.py` – validiert alle `.tsv`-Dateien, kopiert die Audiosegmente nach `SanskritMetrik/docs/audio/` und erzeugt `SanskritMetrik/docs/index.html` sowie alle statischen Leseseiten.

## Subprojekte

- `SanskritMetrik/` – 11 klassische Sanskrit-Versmaße (Aufnahme: Prof. Anna Esposito, UZH, 17.11.2026; Bearbeitung: Marco Demarmels, 27.11.2026). Live unter `https://docs.birchville.org/chandas/SanskritMetrik/` (Redirect von `https://chandas.birchville.org/SanskritMetrik/`).
- `MahishasuraMardini/` – Mahiṣāsuramardini Stotram, 21 Strophen in Devanāgarī, IAST und deutscher Übersetzung (`python3 MahishasuraMardini/work/build.py`). Live unter `https://docs.birchville.org/chandas/MahishasuraMardini/` (Redirect von `https://chandas.birchville.org/MahishasuraMardini/`).
