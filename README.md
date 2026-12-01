# Chandas

Sammlung von Subprojekten zur Sanskrit-Metrik (*Chandas*) mit Audiosegmenten, kuratierten Silbennotationen und statischen HTML-Leseseiten. Die Auslieferung über GitHub Pages erfolgt unter `https://docs.birchville.org/chandas/` (erreichbar über den Traefik-Redirect `https://chandas.birchville.org/`).

## Publikation & Verzeichnisstruktur

- `index.html`, `en/index.html` und `.github/workflows/deploy.yml` bilden den zweisprachigen Einstiegspunkt (`de` als Standard unter `/`, `en` unter `/en/`) für GitHub Pages (`_site/` wird beim Workflow-Deploy aus `index.html`, `en/`, gemeinsamen Assets und jedem `<Subprojekt>/docs/` unter `/<Subprojekt>/` zusammengestellt).
- Jedes Subprojekt folgt einer einheitlichen 3-Ordner-Aufteilung:
  - `input/` – Quell- und Masterdaten (bei `SanskritMetrik`: `segmente/`, `texte/`, `texte_en.json`, `silben/`, `Marken_alle.txt`; bei `MahishasuraMardini`: `strophen.json` mit `title_deva`, `title_iast`, `subtitle_de`, `subtitle_en`, `description_de`, `description_en`, `source`, `performances` inkl. optionaler `youtube_id`, `colophon` sowie `strophes[21]` × `padas[4]` mit `deva`/`iast`/`de`/`en` und optionalem `time: {start, end}`).
  - `work/` – Analyse-, Editor- und Build-Skripte (`pitch.py`, `silbennoten.py`, `final.py` bzw. `build.py`, `timestamps.py`) sowie HTML-Templates (`editor.html`, `final.html`).
  - `docs/` – Eigenständig auslieferbare, statische Publikationsseiten in Deutsch (`docs/`) und Englisch (`docs/en/`) (`index.html`, `<metrum>.html`, `birchville.css`, optional subprojektspezifisches CSS wie `stotram.css`, `theme.js` für den Day/Night-Theme-Toggle, `assets/`, optional `audio/`) im Birchville-„Scholarly Synthesis“-Design (Light/Dark Mode, `DE`/`EN`-Sprachumschalter, responsives Viewport-Layout, Brand- und Link-Preview-Meta-Tags).

Lokale Rohaufnahmen (`*/input/Original_iPhone/`), Audacity-Arbeitsdateien (`*/work/*.aup4*`, `*/work/*.aiff`), temporäre Build-Ausgaben (`_site/`) und generierte Editor-HTML-Seiten (`*/work/editor/`) sind über `.gitignore` ausgeschlossen.

## Voraussetzungen & Pipeline (`SanskritMetrik`)

- **Voraussetzungen**: Python 3 (nur Standardbibliothek) sowie `ffmpeg` im `PATH` (nur für `pitch.py` über `silbennoten.py`, falls eine `.tsv`-Datei noch nicht existiert und neu aus Audio berechnet wird) und `pandoc` im `PATH` (getestet mit 3.14; das erzeugte HTML-Fragment ist versionsabhängig) (`final.py` wandelt die DOCX-Analysen in HTML für das Analyse-Popup um). Die DOCX-Analysen werden mit `uv run --with python-docx python3 SanskritMetrik/work/analyse_docx.py` aus `SanskritMetrik/work/analysen.py` und der Vorlage `SanskritMetrik/work/template.docx` (Kopie der Vorlage des Skills `sanskrit-analyzer`; python-docx schreibt bei jedem Lauf neue Zip-Zeitstempel, die DOCX-Bytes sind daher nicht reproduzierbar) erzeugt (Ablage: `SanskritMetrik/input/analysen/<name>.docx` und `<name>_en.docx`; die englische Fassung stammt aus `SanskritMetrik/work/analysen_en.py` und wird auf den EN-Seiten angezeigt).
- **Ablauf**:
  1. `python3 SanskritMetrik/work/silbennoten.py` – erzeugt fehlende `input/silben/<name>_silben.tsv` (vorhandene `.tsv`-Dateien werden **nie** überschrieben; zum Neuberechnen zuerst löschen) und generiert lokale Editor-Seiten unter `SanskritMetrik/work/editor/<name>.html`.
  2. Optionale manuelle Tonhöhen- und Timing-Korrektur im Browser über `SanskritMetrik/work/editor/<name>.html`, anschließend über „TSV speichern“ direkt nach `SanskritMetrik/input/silben/<name>_silben.tsv` sichern.
  3. `python3 SanskritMetrik/work/final.py` – validiert alle `.tsv`-Dateien, kopiert die Audiosegmente nach `SanskritMetrik/docs/audio/` und die Analysen nach `SanskritMetrik/docs/analyse/` und erzeugt `SanskritMetrik/docs/index.html` sowie alle statischen Leseseiten.

## Subprojekte

- `SanskritMetrik/` – 12 klassische Sanskrit-Versmaße (Aufnahme: Prof. Anna Esposito, UZH, 17.11.2026; Bearbeitung: Marco Demarmels, 27.11.2026). Live unter `https://docs.birchville.org/chandas/SanskritMetrik/` (Redirect von `https://chandas.birchville.org/SanskritMetrik/`).
- `MahishasuraMardini/` – Mahiṣāsuramardini Stotram, 21 Strophen × 4 Pādas in Devanāgarī, IAST sowie deutscher und englischer Übersetzung, mit HinduMirror-Quellenangabe und YouTube-Beispiel-Performance samt Strophen-Player für 20 Zeitstempel (Strophen 1–8 und 10–21; Strophe 9 in dieser Einspielung ausgelassen). Quelle: `input/strophen.json`, Zeitstempel-Erfassung: `python3 MahishasuraMardini/work/timestamps.py` für `work/editor/timestamps.html` oder `--audacity <Marken.txt>`, Build: `python3 MahishasuraMardini/work/build.py`, Auslieferung als zweisprachige Ausgabe (`docs/` + `docs/en/`) mit `docs/stotram.css` und `docs/theme.js`. Live unter `https://docs.birchville.org/chandas/MahishasuraMardini/` (Redirect von `https://chandas.birchville.org/MahishasuraMardini/`).

- `MahishasuraMardini/` – Analyse-Popup je Strophe und für alle Strophen: ein fixes DOCX für alle 21 Strophen (`input/analysen/stotram.docx`, englisch `stotram_en.docx`, erzeugt einmalig aus `work/analysen/part_*.py` mit `work/analyse_docx.py` und `work/template.docx`); `work/build.py` wandelt es per `pandoc` um und zeigt beim Klick auf „Analyse“ nur den Abschnitt der jeweiligen Strophe, beim Button oben alle. Die Korrekturen aus dem Review stehen in `work/analysen/korrekturen.py` (u. a. einheitlicher Refrain). `build.py` benötigt `pandoc` (getestet mit 3.14). Die Analysen sind ein maschineller Entwurf (rund ein Drittel der Wortzeilen ist mit „unsicher“ markiert) und sollen in den DOCX von Hand durchgesehen werden.
