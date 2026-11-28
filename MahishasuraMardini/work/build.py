#!/usr/bin/env python3
"""Statischer HTML-Build für das Subprojekt MahishasuraMardini.
Liest ../input/strophen.json, validiert alle 21 Strophen und erzeugt ../docs/index.html."""
import html
import json
import os
import re

os.chdir(os.path.dirname(os.path.abspath(__file__)))

INPUT_PATH = os.path.join('..', 'input', 'strophen.json')
OUTPUT_PATH = os.path.join('..', 'docs', 'index.html')

DEVA_DIGITS = str.maketrans('0123456789', '०१२३४५६७८९')
CYRILLIC_RE = re.compile(r'[\u0400-\u04FF]')


def validate(data: dict) -> None:
    """Validates structure, completeness, numbering, and character integrity of strophen.json."""
    src = data.get('source')
    assert isinstance(src, dict), 'Feld "source" fehlt.'
    assert isinstance(src.get('label'), str) and src['label'].strip(), 'Feld "source.label" leer.'
    assert isinstance(src.get('url'), str) and src['url'].startswith('https://'), 'Feld "source.url" ungültig.'
    perfs = data.get('performances')
    assert isinstance(perfs, list) and perfs, 'Feld "performances" fehlt oder ist leer.'
    for p_idx, perf in enumerate(perfs, 1):
        assert isinstance(perf, dict), f'Performance {p_idx}: Objekt erwartet.'
        assert isinstance(perf.get('label'), str) and perf['label'].strip(), f'Performance {p_idx}: Feld "label" leer.'
        assert isinstance(perf.get('url'), str) and perf['url'].startswith('https://'), f'Performance {p_idx}: Feld "url" ungültig.'
    strophes = data.get('strophes')
    assert isinstance(strophes, list) and len(strophes) == 21, 'Es werden genau 21 Strophen erwartet.'
    for idx, strophe in enumerate(strophes, 1):
        assert strophe.get('number') == idx, f'Unerwartete Strophennummer: {strophe.get("number")} (erwartet {idx})'
        padas = strophe.get('padas')
        assert isinstance(padas, list) and len(padas) == 4, f'Strophe {idx}: genau 4 Pādas erwartet.'
        for p_idx, pada in enumerate(padas, 1):
            for key in ('deva', 'iast', 'de'):
                val = pada.get(key, '')
                assert isinstance(val, str) and val.strip(), f'Strophe {idx}, Pāda {p_idx}: Feld "{key}" leer.'
                assert not CYRILLIC_RE.search(val), f'Strophe {idx}, Pāda {p_idx}: Kyrillisches Zeichen in "{key}".'
        deva_num = str(idx).translate(DEVA_DIGITS)
        assert f'॥ {deva_num} ॥' in padas[3]['deva'], f'Strophe {idx}: Devanāgarī-Ziffer ॥ {deva_num} ॥ fehlt in Pāda 4.'
        assert f'॥ {idx} ॥' in padas[3]['iast'], f'Strophe {idx}: IAST-Nummer {idx} fehlt in Pāda 4.'


def render_strophe(strophe: dict) -> str:
    """Renders a single strophe section with Devanagari, IAST, and German layers."""
    num = strophe['number']
    padas_html = []
    for pada in strophe['padas']:
        padas_html.append(
            '    <div class="pada">\n'
            f'      <p class="deva" lang="sa-Deva">{html.escape(pada["deva"])}</p>\n'
            f'      <p class="iast" lang="sa-Latn">{html.escape(pada["iast"])}</p>\n'
            f'      <p class="trans" lang="de">{html.escape(pada["de"])}</p>\n'
            '    </div>'
        )
    return (
        f'  <section class="strophe" id="strophe-{num}" aria-labelledby="strophe-{num}-title">\n'
        f'    <h2 id="strophe-{num}-title">Strophe {num}</h2>\n'
        + '\n'.join(padas_html)
        + '\n  </section>'
    )


def main() -> None:
    with open(INPUT_PATH, encoding='utf-8') as f:
        data = json.load(f)
    validate(data)

    nav_links = '\n'.join(
        f'        <a href="#strophe-{s["number"]}" aria-label="Strophe {s["number"]}">{s["number"]}</a>'
        for s in data['strophes']
    )
    strophes_html = '\n'.join(render_strophe(s) for s in data['strophes'])
    col = data['colophon']
    src = data['source']
    perfs_html = '\n'.join(
        f'    <p><a href="{html.escape(p["url"], quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(p["label"])}</a></p>'
        for p in data['performances']
    )

    page = f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="color-scheme" content="light dark">
<script>
(function(){{var m=null,q=matchMedia('(prefers-color-scheme: dark)');try{{m=localStorage.getItem('bv-theme')}}catch(e){{}}if(m!=='light'&&m!=='dark')m=null;var d=m?m==='dark':q.matches,r=document.documentElement;document.querySelector('meta[name="color-scheme"]').content=m||'light dark';r.classList.toggle('dark',d);if(m)r.dataset.theme=m}})();
</script>
<title>Mahiṣāsuramardini Stotram – Chandas</title>
<link rel="icon" type="image/png" href="assets/birchville_logo.png">
<link rel="apple-touch-icon" href="assets/og-icon.png">
<meta property="og:type" content="website">
<meta property="og:title" content="Mahiṣāsuramardini Stotram – Chandas">
<meta property="og:description" content="{html.escape(data['description_de'])}">
<meta property="og:image" content="https://docs.birchville.org/chandas/og-icon.png">
<meta property="og:image:width" content="128">
<meta property="og:image:height" content="128">
<meta name="twitter:card" content="summary">
<meta name="twitter:image" content="https://docs.birchville.org/chandas/og-icon.png">
<link rel="stylesheet" href="birchville.css">
<link rel="stylesheet" href="stotram.css">
</head>
<body>
<header class="site-header">
  <div class="site-header-inner">
    <a class="brand-link" href="index.html">
      <img class="brand-logo" src="assets/birchville_logo.png" alt="Birchville Wappen" width="34" height="34">
      <span>Mahiṣāsuramardini Stotram</span>
    </a>
    <div class="header-actions">
      <nav aria-label="Brotkrümel">
        <a class="nav-back" href="../">← Chandas</a>
      </nav>
      <button type="button" class="theme-toggle" id="theme-toggle" aria-label="Zwischen heller und dunkler Ansicht wechseln">
        <span class="icon-light" aria-hidden="true">☾</span>
        <span class="icon-dark" aria-hidden="true">☀</span>
      </button>
    </div>
  </div>
</header>
<main class="stotram-body" id="stotram-body">
  <div class="curation-banner">
    <img src="assets/birchville_logo.png" alt="" width="38" height="38">
    <div>
      <div class="curation-kicker">Birchville Scholarly Synthesis</div>
      <div class="curation-title">{html.escape(data['description_de'])}</div>
    </div>
  </div>
  <div class="stotram-header">
    <h1 lang="sa-Deva">{html.escape(data['title_deva'])}</h1>
    <p class="stotram-iast" lang="sa-Latn">{html.escape(data['title_iast'])}</p>
    <p class="stotram-subtitle">{html.escape(data['subtitle_de'])}</p>
  </div>
  <aside class="specials-box performance-box" aria-labelledby="beispiel-performance">
    <h2 id="beispiel-performance">Beispiel-Performance</h2>
{perfs_html}
  </aside>
  <section class="controls-bar" aria-label="Anzeige und Navigation">
    <div class="layer-toggles" role="group" aria-label="Textebenen ein- oder ausblenden">
      <span class="controls-label">Ebenen:</span>
      <button type="button" class="toggle-btn" data-layer="deva" aria-pressed="true">Devanāgarī</button>
      <button type="button" class="toggle-btn" data-layer="iast" aria-pressed="true">IAST</button>
      <button type="button" class="toggle-btn" data-layer="de" aria-pressed="true">Deutsch</button>
    </div>
    <nav class="strophe-nav" aria-label="Strophen-Schnellnavigation">
      <span class="controls-label">Strophe:</span>
{nav_links}
    </nav>
  </section>
{strophes_html}
  <aside class="colophon" aria-label="Schlussformel">
    <p class="deva" lang="sa-Deva">{html.escape(col['deva'])}</p>
    <p class="iast" lang="sa-Latn">{html.escape(col['iast'])}</p>
    <p class="trans" lang="de">{html.escape(col['de'])}</p>
  </aside>
  <p class="source-note">Quelle: <a href="{html.escape(src['url'], quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(src['label'])}</a></p>
</main>
<footer class="site-footer">Birchville Scholarly Synthesis · Mahiṣāsuramardini Stotram</footer>
<script src="theme.js" defer></script>
<script>
(function () {{
  var body = document.getElementById('stotram-body');
  var buttons = Array.prototype.slice.call(document.querySelectorAll('.toggle-btn[data-layer]'));
  if (!body || !buttons.length) return;
  buttons.forEach(function (btn) {{
    btn.addEventListener('click', function () {{
      var activeCount = buttons.filter(function (b) {{ return b.getAttribute('aria-pressed') === 'true'; }}).length;
      var pressed = btn.getAttribute('aria-pressed') === 'true';
      if (pressed && activeCount <= 1) return;
      var next = !pressed;
      btn.setAttribute('aria-pressed', String(next));
      var attr = 'data-hide-' + btn.dataset.layer;
      if (next) body.removeAttribute(attr);
      else body.setAttribute(attr, 'true');
    }});
  }});
}})();
</script>
</body>
</html>
'''
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, 'w', encoding='utf-8') as f:
        f.write(page)
    print(f'{OUTPUT_PATH} geschrieben ({len(data["strophes"])} Strophen)')


if __name__ == '__main__':
    main()
