#!/usr/bin/env python3
"""Zeitstempel-Werkzeug für MahishasuraMardini.

Standardaufruf (ohne Argumente):
  Erzeugt ../work/editor/timestamps.html zur lokalen Zeitstempel-Erfassung direkt
  am eingebetteten YouTube-Video (inkl. Speichern nach strophen.json oder TSV-Export).

Audacity-Import:
  python3 timestamps.py --audacity <Marken.txt>
  Liest eine Audacity-Textmarken-Datei (start<TAB>end<TAB>label) und übernimmt die
  21 Zeitstempel nach ../input/strophen.json (Feld "time": {"start": ..., "end": ...}).
"""
import argparse
import html
import json
import os
import re
import sys

WORK_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_PATH = os.path.normpath(os.path.join(WORK_DIR, '..', 'input', 'strophen.json'))
EDITOR_PATH = os.path.normpath(os.path.join(WORK_DIR, 'editor', 'timestamps.html'))


def load_data(path: str = INPUT_PATH) -> dict:
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def parse_audacity_labels(label_path: str) -> dict[int, dict[str, float]]:
    """Parses an Audacity label track (start<TAB>end<TAB>label) into {1..21: {start, end}}."""
    rows = []
    with open(label_path, encoding='utf-8') as f:
        for line_no, raw in enumerate(f, 1):
            line = raw.strip()
            if not line or line.startswith('#'):
                continue
            parts = line.split('\t')
            assert len(parts) >= 2, f'Zeile {line_no}: mindestens Start und Ende per Tab getrennt erwartet.'
            start = round(float(parts[0]), 2)
            end = round(float(parts[1]), 2)
            assert 0 <= start < end, f'Zeile {line_no}: ungültiger Bereich {start}..{end}.'
            label = parts[2].strip() if len(parts) > 2 else ''
            rows.append((start, end, label))

    assert 1 <= len(rows) <= 21, f'Es werden 1 bis 21 Strophen-Marken erwartet, gefunden: {len(rows)}.'

    # Wenn alle Labels eine eindeutige Strophennummer 1..21 tragen, danach zuordnen; sonst der Reihe nach.
    parsed_nums = []
    for _, _, label in rows:
        m = re.search(r'\b([1-9]|1[0-9]|2[01])\b', label)
        parsed_nums.append(int(m.group(1)) if m else None)

    if all(n is not None for n in parsed_nums) and len(set(parsed_nums)) == len(parsed_nums):
        return {num: {'start': start, 'end': end} for (start, end, _), num in zip(rows, parsed_nums)}

    return {idx: {'start': start, 'end': end} for idx, (start, end, _) in enumerate(rows, 1)}


def import_audacity(label_path: str, input_path: str = INPUT_PATH) -> None:
    times = parse_audacity_labels(label_path)
    data = load_data(input_path)
    for strophe in data['strophes']:
        num = strophe['number']
        if num in times:
            strophe['time'] = times[num]
        else:
            strophe.pop('time', None)
    with open(input_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(f'{input_path} um {len(times)} Zeitstempel aktualisiert.')
    print('Nächster Schritt: python3 MahishasuraMardini/work/build.py')


def build_editor(input_path: str = INPUT_PATH, editor_path: str = EDITOR_PATH) -> None:
    data = load_data(input_path)
    youtube_id = next((p.get('youtube_id', '') for p in data.get('performances', []) if p.get('youtube_id')), '')
    assert youtube_id, 'Keine youtube_id in strophen.json -> performances gefunden.'

    rows_html = []
    for s in data['strophes']:
        num = s['number']
        t = s.get('time', {})
        start_val = f'{t["start"]:.2f}' if isinstance(t.get('start'), (int, float)) else ''
        end_val = f'{t["end"]:.2f}' if isinstance(t.get('end'), (int, float)) else ''
        incipit = html.escape(s['padas'][0]['iast'])
        rows_html.append(
            f'<tr data-num="{num}">'
            f'<td>{num}</td>'
            f'<td class="incipit" lang="sa-Latn">{incipit}</td>'
            f'<td><input type="number" step="0.01" min="0" class="in-start" value="{start_val}" aria-label="Strophe {num} Start"></td>'
            f'<td><input type="number" step="0.01" min="0" class="in-end" value="{end_val}" aria-label="Strophe {num} Ende"></td>'
            f'<td class="row-actions">'
            f'<button type="button" class="btn-mark-start">Start</button> '
            f'<button type="button" class="btn-mark-end">Ende</button> '
            f'<button type="button" class="btn-test">▶ Test</button>'
            f'</td>'
            f'</tr>'
        )

    page = f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="color-scheme" content="light dark">
<title>Zeitstempel-Editor – Mahiṣāsuramardini Stotram</title>
<link rel="stylesheet" href="../../docs/birchville.css">
<style>
  .editor-toolbar {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.6rem;
    margin: 1rem 0;
    padding: 0.85rem 1rem;
    background: var(--bg-alt);
    border: 1px solid var(--border);
    border-radius: 8px;
    font-family: var(--bp-font-ui);
  }}
  .yt-box {{
    aspect-ratio: 16 / 9;
    max-width: 560px;
    border-radius: 8px;
    overflow: hidden;
    border: 1px solid var(--border);
    background: #000;
  }}
  .yt-box iframe {{ width: 100%; height: 100%; border: 0; display: block; }}
  .time-readout {{
    margin-left: auto;
    font-family: var(--bp-font-mono);
    font-size: 0.95rem;
    color: var(--accent);
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin-top: 1rem;
    font-family: var(--bp-font-ui);
    font-size: 0.9rem;
  }}
  th, td {{
    padding: 0.45rem 0.5rem;
    border-bottom: 1px solid var(--border);
    text-align: left;
    vertical-align: middle;
  }}
  .incipit {{
    font-family: var(--bp-font-scholarly);
    font-style: italic;
    color: var(--text-2);
  }}
  input[type="number"] {{
    width: 5.8rem;
    padding: 0.25rem 0.4rem;
    font-family: var(--bp-font-mono);
    font-size: 0.85rem;
    background: var(--bg);
    color: var(--text-1);
    border: 1px solid var(--border);
    border-radius: 4px;
  }}
  .row-actions {{ white-space: nowrap; }}
  .hint {{ font-family: var(--bp-font-ui); font-size: 0.88rem; color: var(--text-3); }}
</style>
</head>
<body>
<header class="site-header">
  <div class="site-header-inner">
    <span class="brand-link">Zeitstempel-Editor – Mahiṣāsuramardini</span>
    <div class="header-actions">
      <button type="button" class="theme-toggle" id="theme-toggle" aria-label="Zwischen heller und dunkler Ansicht wechseln">
        <span class="icon-light" aria-hidden="true">☾</span>
        <span class="icon-dark" aria-hidden="true">☀</span>
      </button>
    </div>
  </div>
</header>
<main>
  <h1>Zeitstempel erfassen</h1>
  <p class="hint">Video abspielen und Taste <code>m</code> drücken, um fortlaufend den Start der nächsten leeren Strophe (und automatisch das Ende der vorherigen) zu markieren, oder die Buttons pro Zeile nutzen. Danach <strong>strophen.json speichern</strong> und <code>python3 MahishasuraMardini/work/build.py</code> ausführen.</p>
  <div class="yt-box"><div id="yt-player"></div></div>
  <div class="editor-toolbar">
    <button type="button" id="save-json">strophen.json speichern</button>
    <button type="button" id="export-tsv">TSV exportieren</button>
    <span id="status" class="hint"></span>
    <span id="cur-time" class="time-readout">0.00 s</span>
  </div>
  <table>
    <thead>
      <tr><th>#</th><th>Anfang (IAST)</th><th>Start (s)</th><th>Ende (s)</th><th>Aktionen</th></tr>
    </thead>
    <tbody id="rows">
      {''.join(rows_html)}
    </tbody>
  </table>
</main>
<script src="../../docs/theme.js" defer></script>
<script>
(function () {{
  var DATA = {json.dumps(data, ensure_ascii=False)};
  var YT_ID = {json.dumps(youtube_id)};
  var player = null, ready = false, stopAt = 1e9;
  var curTimeEl = document.getElementById('cur-time');
  var statusEl = document.getElementById('status');

  window.onYouTubeIframeAPIReady = function () {{
    player = new window.YT.Player('yt-player', {{
      host: 'https://www.youtube-nocookie.com',
      videoId: YT_ID,
      playerVars: {{ rel: 0, modestbranding: 1 }},
      events: {{
        onReady: function () {{ ready = true; }}
      }}
    }});
  }};
  var api = document.createElement('script');
  api.src = 'https://www.youtube.com/iframe_api';
  document.head.appendChild(api);

  function nowSec() {{
    if (!ready || !player || typeof player.getCurrentTime !== 'function') return 0;
    return Math.round(player.getCurrentTime() * 100) / 100;
  }}

  setInterval(function () {{
    if (!ready || !player || typeof player.getCurrentTime !== 'function') return;
    var t = player.getCurrentTime();
    curTimeEl.textContent = t.toFixed(2) + ' s';
    if (t >= stopAt) {{
      player.pauseVideo();
      stopAt = 1e9;
    }}
  }}, 120);

  document.getElementById('rows').addEventListener('click', function (ev) {{
    var tr = ev.target.closest('tr');
    if (!tr) return;
    var inStart = tr.querySelector('.in-start');
    var inEnd = tr.querySelector('.in-end');
    if (ev.target.classList.contains('btn-mark-start')) {{
      inStart.value = nowSec().toFixed(2);
    }} else if (ev.target.classList.contains('btn-mark-end')) {{
      inEnd.value = nowSec().toFixed(2);
    }} else if (ev.target.classList.contains('btn-test')) {{
      var s = parseFloat(inStart.value), e = parseFloat(inEnd.value);
      if (isFinite(s) && ready) {{
        stopAt = isFinite(e) && e > s ? e : 1e9;
        player.seekTo(s, true);
        player.playVideo();
      }}
    }}
  }});

  document.addEventListener('keydown', function (ev) {{
    if (ev.key !== 'm' && ev.key !== 'M') return;
    if (ev.target.tagName === 'INPUT' || ev.target.tagName === 'TEXTAREA') return;
    var rows = Array.prototype.slice.call(document.querySelectorAll('#rows tr'));
    var idx = rows.findIndex(function (r) {{ return !r.querySelector('.in-start').value; }});
    if (idx < 0) return;
    var t = nowSec().toFixed(2);
    rows[idx].querySelector('.in-start').value = t;
    if (idx > 0 && !rows[idx - 1].querySelector('.in-end').value) {{
      rows[idx - 1].querySelector('.in-end').value = t;
    }}
    statusEl.textContent = 'Strophe ' + (idx + 1) + ' Start: ' + t + ' s';
  }});

  function collectData() {{
    var out = JSON.parse(JSON.stringify(DATA));
    var rows = document.querySelectorAll('#rows tr');
    rows.forEach(function (tr, i) {{
      var s = parseFloat(tr.querySelector('.in-start').value);
      var e = parseFloat(tr.querySelector('.in-end').value);
      if (isFinite(s) && isFinite(e) && e > s && s >= 0) {{
        out.strophes[i].time = {{ start: Math.round(s * 100) / 100, end: Math.round(e * 100) / 100 }};
      }} else {{
        delete out.strophes[i].time;
      }}
    }});
    return out;
  }}

  async function saveFile(filename, text, mime) {{
    if (window.showSaveFilePicker) {{
      try {{
        var handle = await window.showSaveFilePicker({{
          suggestedName: filename,
          types: [{{ accept: {{ [mime]: ['.' + filename.split('.').pop()] }} }}]
        }});
        var w = await handle.createWritable();
        await w.write(text);
        await w.close();
        statusEl.textContent = filename + ' gespeichert.';
        return;
      }} catch (err) {{
        if (err && err.name === 'AbortError') return;
      }}
    }}
    var blob = new Blob([text], {{ type: mime }});
    var a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = filename;
    a.click();
    URL.revokeObjectURL(a.href);
    statusEl.textContent = filename + ' heruntergeladen.';
  }}

  document.getElementById('save-json').addEventListener('click', function () {{
    saveFile('strophen.json', JSON.stringify(collectData(), null, 2) + '\\n', 'application/json');
  }});

  document.getElementById('export-tsv').addEventListener('click', function () {{
    var lines = Array.prototype.slice.call(document.querySelectorAll('#rows tr')).map(function (tr) {{
      return (tr.querySelector('.in-start').value || '0') + '\\t' + (tr.querySelector('.in-end').value || '0') + '\\tStrophe ' + tr.dataset.num;
    }});
    saveFile('strophen_zeiten.tsv', lines.join('\\n') + '\\n', 'text/tab-separated-values');
  }});
}})();
</script>
</body>
</html>
'''
    os.makedirs(os.path.dirname(editor_path), exist_ok=True)
    with open(editor_path, 'w', encoding='utf-8') as f:
        f.write(page)
    print(f'{editor_path} geschrieben')


def main() -> None:
    parser = argparse.ArgumentParser(description='Zeitstempel-Editor und Audacity-Marken-Importer für MahishasuraMardini')
    parser.add_argument('--audacity', metavar='MARKEN_TXT', help='Audacity-Textmarken-Datei importieren (start<TAB>end<TAB>label)')
    args = parser.parse_args()
    if args.audacity:
        import_audacity(args.audacity)
    else:
        build_editor()


if __name__ == '__main__':
    main()
