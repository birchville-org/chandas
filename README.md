# Chandas

Sammlung von Subprojekten zur Sanskrit-Metrik (*Chandas*) mit Audiosegmenten, kuratierten Silbennotationen und statischen HTML-Leseseiten für `birchville.org`.

## Verzeichnisstruktur pro Subprojekt

Jedes Subprojekt folgt einer einheitlichen 3-Ordner-Aufteilung:

- `input/` – Quell- und Masterdaten (zugeschnittene Audiosegmente unter `segmente/`, Text- und Übersetzungsdateien unter `texte/`, kuratierte Silben- und Notentabellen unter `silben/`, Schnittmarken).
- `work/` – Analyse-, Editor- und Build-Skripte (`pitch.py`, `silbennoten.py`, `final.py`) sowie HTML-Templates (`editor.html`, `final.html`).
- `docs/` – Eigenständig auslieferbare, statische Publikationsseiten (`index.html`, `<metrum>.html`, `audio/<metrum>.m4a`).

Lokale Rohaufnahmen (`*/input/Original_iPhone/`), Audacity-Arbeitsdateien (`*/work/*.aup4*`, `*/work/*.aiff`) und generierte Editor-HTML-Seiten (`*/work/editor/`) sind über `.gitignore` ausgeschlossen.

## Subprojekte

- `SanskritMetrik/` – 11 klassische Sanskrit-Versmaße (Aufnahme: Prof. Anna Esposito, UZH, 17.11.2026; Bearbeitung: Marco Demarmels, 27.11.2026).
