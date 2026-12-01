# Chandas

Sammlung von Subprojekten zur Sanskrit-Metrik (*Chandas*) und klassischen Sanskrit-Texten mit kuratierten statischen HTML-Leseseiten. Die Auslieferung über GitHub Pages erfolgt unter `https://docs.birchville.org/chandas/` (erreichbar über den Traefik-Redirect `https://chandas.birchville.org/`).

## Publikation & Verzeichnisstruktur

- `index.html`, `en/index.html` und `.github/workflows/deploy.yml` bilden den zweisprachigen Einstiegspunkt (`de` als Standard unter `/`, `en` unter `/en/`) für GitHub Pages (`_site/` wird beim Workflow-Deploy aus `index.html`, `en/`, gemeinsamen Assets aus `MahishasuraMardini/docs/` und jedem `<Subprojekt>/docs/` unter `/<Subprojekt>/` zusammengestellt).
- Jedes Subprojekt folgt einer einheitlichen 3-Ordner-Aufteilung:
  - `input/` – Quell- und Masterdaten (bei `MahishasuraMardini`: `strophen.json` mit `title_deva`, `title_iast`, `subtitle_de`, `subtitle_en`, `description_de`, `description_en`, `source`, `performances` inkl. optionaler `youtube_id`, `colophon` sowie `strophes[21]` × `padas[4]` mit `deva`/`iast`/`de`/`en` und optionalem `time: {start, end}`, sowie `analysen/stotram.docx` und `stotram_en.docx`).
  - `work/` – Analyse-, Editor- und Build-Skripte (`build.py`, `timestamps.py`, `analyse_docx.py`) sowie HTML-Templates.
  - `docs/` – Eigenständig auslieferbare, statische Publikationsseiten in Deutsch (`docs/`) und Englisch (`docs/en/`) im Birchville-„Scholarly Synthesis“-Design (Light/Dark Mode, `DE`/`EN`-Sprachumschalter, responsives Viewport-Layout, Brand- und Link-Preview-Meta-Tags).

## Subprojekte

- `MahishasuraMardini/` – Mahiṣāsuramardini Stotram, 21 Strophen × 4 Pādas in Devanāgarī, IAST sowie deutscher und englischer Übersetzung, mit HinduMirror-Quellenangabe, YouTube-Beispiel-Performance samt Strophen-Player für 20 Zeitstempel (Strophen 1–8 und 10–21; Strophe 9 in dieser Einspielung ausgelassen) und Analyse-Popup je Strophe sowie für alle Strophen (`input/analysen/stotram.docx` / `stotram_en.docx`). Build: `python3 MahishasuraMardini/work/build.py` (benötigt `pandoc`). Live unter `https://docs.birchville.org/chandas/MahishasuraMardini/` (Redirect von `https://chandas.birchville.org/MahishasuraMardini/`).
- **SanskritMetrik** (separates privates Repository `birchville-org/sanskrit-metrik`) – 12 klassische Sanskrit-Versmaße (Aufnahme: Prof. Anna Esposito, UZH, 17.11.2026). Auslieferung erfolgt nicht über GitHub Pages, sondern passwortgeschützt (HTTP Basic Auth) für Kursteilnehmende über `https://chandas.birchville.org/SanskritMetrik/`.
