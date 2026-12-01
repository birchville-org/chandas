# Changelog

## v0.7.0 (2026-12-01)

### Datenintegrität & Kernfunktionen
- `SanskritMetrik` auf 12 klassische Sanskrit-Versmaße erweitert (Anuṣṭubh, *Raghuvaṃśa* 1.1 als `01` ergänzt, bestehende Versmaße auf `02`–`12` neunummeriert) und in das separate private Repository `birchville-org/sanskrit-metrik` ausgelagert.
- Startseiten (`index.html`, `en/index.html`) auf die neue Zählung (12 Versmaße) sowie den passwortgeschützten Synology-Zugang (`https://chandas.birchville.org/SanskritMetrik/` bzw. `/en/`) aktualisiert.

### Sicherheit & Sandbox
- `SanskritMetrik` durch Auslagerung und Synology-Basic-Auth vor öffentlichem Zugriff geschützt (`birchville-org/chandas` enthält keine `SanskritMetrik`-Rohdaten oder Audiosegmente mehr).

### Performance & Rendering
- Keine Änderungen am Rendering von `MahishasuraMardini`.

### Plattform- & Backend-Stabilität
- GitHub-Pages-Workflow (`.github/workflows/deploy.yml`) bezieht Root-Assets (`birchville.css`, `theme.js`, `assets/`, `og-icon.png`) direkt aus `MahishasuraMardini/docs/`; `README.md` auf die neue Aufteilung aktualisiert.

## v0.6.0 (2026-12-01)

### Datenintegrität & Kernfunktionen
- Grammatische Tiefenanalysen aller 21 Strophen des Mahiṣāsuramardini Stotram (412 Wortzeilen, Deutsch/Englisch) als ein DOCX für alle Strophen (`MahishasuraMardini/input/analysen/stotram.docx`, `stotram_en.docx`), erzeugt aus `work/analysen/part_*.py` mit `work/analyse_docx.py` und der Vorlage `work/template.docx`; einheitlicher Refrain und Review-Korrekturen in `work/analysen/korrekturen.py`.
- Button „Analyse“ je Strophe und „Analyse aller Strophen“ oben (DE/EN) mit gemeinsamem Popup, das je Button nur den Abschnitt der Strophe bzw. alle Strophen zeigt, sowie DOCX-Download unter `docs/analyse/`.
- Korrektur der Pāda-Übersetzung 21b (`jananī` als Nominativ) in `input/strophen.json` (DE/EN).

### Sicherheit & Sandbox
- Backdrop-Klick schließt das Popup nur bei Druck und Loslassen auf dem Backdrop; keine doppelten HTML-IDs durch pandoc-Überschriften.

### Performance & Rendering
- Popup-Layout im Birchville-Stil (Spaltenbreite per CSS, `lang`-Auszeichnung der englischen Absätze); `docs/birchville.css` des Subprojekts mit SanskritMetrik synchronisiert.

### Plattform- & Backend-Stabilität
- `build.py` prüft die Voraussetzung `pandoc` (getestet mit 3.14) und erzeugt die Analyse-Abschnitte je Sprache; `README.md` aktualisiert.

## v0.5.0 (2026-12-01)

### Datenintegrität & Kernfunktionen
- Grammatische Tiefenanalysen aller 11 Verse von `SanskritMetrik/` (Methodik des Skills `sanskrit-analyzer`: Sandhi-Auflösung, Wurzeln, Verbalklassen, Stammbildung, Syntax) als DOCX in Deutsch (`input/analysen/<name>.docx`) und Englisch (`<name>_en.docx`), erzeugt aus `work/analysen.py` und `work/analysen_en.py` über `work/analyse_docx.py` mit der Vorlage `work/template.docx`.
- Button „Grammatische Analyse (DOCX)“ / „Grammatical analysis (DOCX)“ unter dem IAST-Vers aller 22 Verseseiten (DE/EN) mit Popup (`<dialog>`, per pandoc aus der DOCX erzeugte Tabelle) und DOCX-Download unter `docs/analyse/`.

### Sicherheit & Sandbox
- Backdrop-Klick schließt das Popup nur bei Druck und Loslassen auf dem Backdrop (kein versehentliches Schließen beim Markieren).

### Performance & Rendering
- Popup-Layout im Birchville-Stil (Light/Dark über die vorhandenen Design-Tokens, `.analyse`-Tabellen in `birchville.css`).

### Plattform- & Backend-Stabilität
- `final.py` erzeugt die Analyse-Fragmente je Sprache und kopiert die DOCX nach `docs/analyse/`; `pandoc` ist neue Build-Voraussetzung (`README.md`).

## v0.4.1 (2026-11-29)

### Performance & Rendering
- Zuverlässiger Auto-Stopp am Strophenende im YouTube-Player (`MahishasuraMardini/work/build.py`, `docs/index.html`, `docs/en/index.html`): Umstellung auf `loadVideoById({ videoId, startSeconds, endSeconds: Math.ceil(end) })` als native Endbegrenzung sowie `hasPlayed`-Guard gegen vorzeitiges Abbrechen des 150-ms-Timers durch `PAUSED`-Ereignisse während Pufferung/Seek.

## v0.4.0 (2026-11-29)

### Datenintegrität & Kernfunktionen
- Vollständige zweisprachige DE/EN-Edition aller 28 HTML-Seiten (`index.html` ↔ `en/index.html`, `SanskritMetrik/docs/en/` mit `texte_en.json` und englischen Notennamen `C, C♯, D, E♭ … B♭, B`, `MahishasuraMardini/docs/en/` mit englischen Übersetzungen aller 84 Pādas in `strophen.json`, `.lang-toggle`-Umschalter im Header).
- YouTube-IFrame-Strophenplayer (`youtube-nocookie.com`) für `MahishasuraMardini/` mit 20 verifizierten Strophen-Zeitstempeln (Strophen 1–8 und 10–21; Strophe 9 in der Einspielung ausgelassen), direktem Strophenwechsel ohne Zwischenstopp (`enteredClip`/`clipToken`) sowie lokalem Zeitstempel-Werkzeug `MahishasuraMardini/work/timestamps.py` (Browser-Editor und Audacity-Import).
- Quellenangabe (`HinduMirror`) und Beispiel-Performance-Box (`Rajalakshmee Sanjay – Aigiri Nandini`) auf `MahishasuraMardini/` sowie Präzisierung der Laghu/Guru-Notenlängen auf der Einstiegsseite von `SanskritMetrik/`.
- Dokumentation in `README.md` auf die zweisprachige Ausgabe, die neuen Datenfelder und das Zeitstempel-Werkzeug aktualisiert.

### Sicherheit & Sandbox
- Lazy-Loading der YouTube-IFrame-API erst beim Klick über `youtube-nocookie.com`, Regex-Prüfung der `youtube_id` (`^[A-Za-z0-9_-]{11}$`), `https://`-Prüfung aller Quell-/Performance-URLs sowie Bereichsprüfung `0 <= start < end`.

### Performance & Rendering
- Gemeinsame Medien-, CSS-, JS- und Bild-Assets ohne Duplizierung zwischen `docs/` und `docs/en/`; vorzeitiges Einblenden von `#yt-player-wrap` vor Player-Initialisierung.

### Struktur & Build
- `.github/workflows/deploy.yml` um `en/` erweitert; lokale Test- und Pages-Simulation über alle 28 HTML-Seiten und relativen Links verifiziert.

## v0.3.0 (2026-11-27)

### Datenintegrität & Kernfunktionen
- Neues Subprojekt `MahishasuraMardini/` mit allen 21 Strophen × 4 Pādas des *Mahiṣāsuramardini Stotram* in Devanāgarī, IAST und deutscher Übersetzung (`MahishasuraMardini/input/strophen.json`, `MahishasuraMardini/work/build.py`) inklusive Korrektur von drei Fehlern aus der Textvorlage (kyrillische Zeichen in Strophe 15 Pāda 3, `jaducitamatra` -> `yaducitamatra` und Strophennummer `10` -> `21` in Strophe 21) sowie einheitlichem Daṇḍa-Abstand.
- Interaktive Leseoberfläche unter `MahishasuraMardini/docs/index.html` (`stotram.css`) mit Ebenen-Toggles (`Devanāgarī`, `IAST`, `Deutsch`) und Strophen-Schnellnavigation (`1`–`21`).
- Landingpage `index.html` um den Eintrag `MahishasuraMardini/` neben `SanskritMetrik` erweitert; `README.md` auf vollständige Doku-Parität aktualisiert.

### Sicherheit & Sandbox
- Strikte Eingabe- und UTF-8/Ziffern-Validierung in `MahishasuraMardini/work/build.py`, HTML-Escaping über `html.escape` sowie Ausschluss kyrillischer Zeichen.

### Performance & Rendering
- Einheitlicher Birchville-Standard Day/Night-Theme-Toggle (`theme.js`, inline FOUC-Prävention, `:has`-Meta-Sync und `light-dark()`) über die Root-Landingpage sowie alle Seiten von `SanskritMetrik/` und `MahishasuraMardini/`.

### Struktur & Build
- Eigenständig auslieferbare `MahishasuraMardini/docs/`-Struktur im Birchville-„Scholarly Synthesis“-Design, automatisch durch `.github/workflows/deploy.yml` (`for dir in */docs`) in das GitHub-Pages-Artefakt integriert.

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
