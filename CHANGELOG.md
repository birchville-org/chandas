# Changelog

## v0.2.0 (2026-11-27)

### Datenintegrität & Kernfunktionen
- Root-Einstiegsseite (`index.html`) im Birchville-„Scholarly Synthesis“-Design mit Rückverweis auf `https://birchville.org/` und Übersicht der Subprojekte.
- Rückverweis `← Chandas` sowie abgegrenzter „Daily Specials“-Kasten in `SanskritMetrik/docs/index.html` (`final.py`, `birchville.css`).

### Sicherheit & Sandbox
- `.gitignore` um `_site/` ergänzt; GitHub-Actions-Permissions (`contents: read`, `pages: write`, `id-token: write`) für Pages-Deployment ohne `pull_request`-Trigger.

### Performance & Rendering
- `og:image` und `twitter:image` durchgängig auf `https://docs.birchville.org/chandas/og-icon.png` ausgerichtet.

### Struktur & Build
- GitHub-Pages-Workflow `.github/workflows/deploy.yml` zur Auslieferung nach `https://docs.birchville.org/chandas/` (erreichbar über Traefik-Redirect `https://chandas.birchville.org/`).
- `README.md` aktualisiert (Publikations-URL, `_site/`-Build-Dokumentation, Entfernung der ungenutzten `ffprobe`-Angabe).

## v0.1.0 (2026-11-27)

### Datenintegrität & Kernfunktionen
- Initiales Repository `birchville-org/chandas` mit dem Subprojekt `SanskritMetrik/` (11 klassische Sanskrit-Versmaße, gesungen von Prof. Anna Esposito, UZH).
- Verlustfrei mit `faststart` (`moov` vor `mdat`) aufbereitete ASCII-Audiosegmente unter `SanskritMetrik/input/segmente/` sowie kuratierte Silben- und Tonhöhendaten (`SanskritMetrik/input/silben/*_silben.tsv`) inklusive einheitlichem 7-Spalten-Schema und strikter Eingabevalidierung (`load_tsv`).
- Statische Leseseiten unter `SanskritMetrik/docs/` mit SVG-Notensatz, Metrum-Schema, IAST-Text, deutscher Übersetzung und einzelner Pāda-Wiedergabe.

### Sicherheit & Sandbox
- `.gitignore` nach Birchville Security Standard (inkl. `.agents/review-status.json` sowie Ausschluss lokaler Rohaufnahmen, Audacity-Dateien und generierter Editor-Seiten).
- HTML-Escaping für Titel, Metadaten und Textfelder, sichere Modulo- und `localStorage`-Validierung im Editor sowie `rel="noopener noreferrer"` für externe Links.

### Performance & Rendering
- Umsetzung im Birchville-„Scholarly Synthesis“-Design (`birchville.css`, Light/Dark Mode via `color-scheme: light dark`, 3-Säulen-Typografie, responsives Viewport-Layout, Birchville-Wappen und `og-icon.png` / `twitter:card summary`).
- Verzicht auf doppelten Audio-Download und Dauer-`requestAnimationFrame`-Loops.

### Struktur & Build
- Einheitliche 3-Ordner-Struktur (`input/`, `work/`, `docs/`) und Dokumentation der Pipeline in `README.md`.
