#!/usr/bin/env python3
"""Statischer HTML-Build für das Subprojekt MahishasuraMardini (DE + EN).
Liest ../input/strophen.json, validiert alle 21 Strophen und erzeugt ../docs/index.html sowie ../docs/en/index.html."""
import html
import json
import os
import re
import shutil
import subprocess

os.chdir(os.path.dirname(os.path.abspath(__file__)))

INPUT_PATH = os.path.join('..', 'input', 'strophen.json')

DEVA_DIGITS = str.maketrans('0123456789', '०१२३४५६७८९')
CYRILLIC_RE = re.compile(r'[\u0400-\u04FF]')
YOUTUBE_ID_RE = re.compile(r'^[A-Za-z0-9_-]{11}$')

LANG_CFG = {
    'de': dict(
        out_path=os.path.join('..', 'docs', 'index.html'),
        prefix='',
        title='Mahiṣāsuramardini Stotram – Chandas',
        brand='Mahiṣāsuramardini Stotram',
        crest_alt='Birchville Wappen',
        breadcrumb_aria='Brotkrümel',
        root_href='../',
        lang_href='en/',
        lang_code='EN',
        lang_attr='en',
        lang_aria='Switch to English',
        theme_label='Zwischen heller und dunkler Ansicht wechseln',
        controls_aria='Anzeige und Navigation',
        layers_aria='Textebenen ein- oder ausblenden',
        layers_label='Ebenen:',
        trans_btn='Deutsch',
        strophe_nav_aria='Strophen-Schnellnavigation',
        strophe_label='Strophe:',
        strophe_word='Strophe',
        perf_title='Beispiel-Performance',
        source_label='Quelle:',
        colophon_aria='Schlussformel',
        play_label='▶ Abspielen',
        analyse_btn='Analyse',
        analyse_all_btn='Analyse aller Strophen',
        analyse_title='Grammatische Analyse',
        analyse_all_title='Grammatische Analyse aller Strophen',
        analyse_dl='DOCX herunterladen',
        analyse_close='Schliessen',
        analyse_aria_tmpl='Grammatische Analyse zu Strophe {num}',
        analyse_suffix='',
        stop_label='■ Stopp',
        play_aria_tmpl='Strophe {num} abspielen',
        footer='Birchville Scholarly Synthesis · Mahiṣāsuramardini Stotram',
        desc_key='description_de',
        sub_key='subtitle_de',
        trans_key='de',
    ),
    'en': dict(
        out_path=os.path.join('..', 'docs', 'en', 'index.html'),
        prefix='../',
        title='Mahiṣāsuramardini Stotram – Chandas',
        brand='Mahiṣāsuramardini Stotram',
        crest_alt='Birchville Crest',
        breadcrumb_aria='Breadcrumb',
        root_href='../../en/',
        lang_href='../',
        lang_code='DE',
        lang_attr='de',
        lang_aria='Auf Deutsch wechseln',
        theme_label='Toggle light and dark theme',
        controls_aria='Display and Navigation',
        layers_aria='Show or hide text layers',
        layers_label='Layers:',
        trans_btn='English',
        strophe_nav_aria='Stanza quick navigation',
        strophe_label='Stanza:',
        strophe_word='Stanza',
        perf_title='Example Performance',
        source_label='Source:',
        colophon_aria='Closing formula',
        play_label='▶ Play',
        analyse_btn='Analysis',
        analyse_all_btn='Analysis of all stanzas',
        analyse_title='Grammatical analysis',
        analyse_all_title='Grammatical analysis of all stanzas',
        analyse_dl='Download DOCX',
        analyse_close='Close',
        analyse_aria_tmpl='Grammatical analysis of stanza {num}',
        analyse_suffix='_en',
        stop_label='■ Stop',
        play_aria_tmpl='Play stanza {num}',
        footer='Birchville Scholarly Synthesis · Mahiṣāsuramardini Stotram',
        desc_key='description_en',
        sub_key='subtitle_en',
        trans_key='en',
    ),
}


def validate(data: dict) -> None:
    """Validates structure, completeness, numbering, and character integrity of strophen.json."""
    for key in ('subtitle_de', 'subtitle_en', 'description_de', 'description_en'):
        val = data.get(key, '')
        assert isinstance(val, str) and val.strip(), f'Feld "{key}" leer.'
    col = data.get('colophon')
    assert isinstance(col, dict), 'Feld "colophon" fehlt.'
    for key in ('deva', 'iast', 'de', 'en'):
        val = col.get(key, '')
        assert isinstance(val, str) and val.strip(), f'Feld "colophon.{key}" leer.'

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
        if 'youtube_id' in perf:
            assert isinstance(perf['youtube_id'], str) and YOUTUBE_ID_RE.match(perf['youtube_id']), (
                f'Performance {p_idx}: "youtube_id" ungültig.'
            )

    strophes = data.get('strophes')
    assert isinstance(strophes, list) and len(strophes) == 21, 'Es werden genau 21 Strophen erwartet.'
    for idx, strophe in enumerate(strophes, 1):
        assert strophe.get('number') == idx, f'Unerwartete Strophennummer: {strophe.get("number")} (erwartet {idx})'
        if 'time' in strophe:
            t = strophe['time']
            assert isinstance(t, dict), f'Strophe {idx}: "time" muss ein Objekt sein.'
            start, end = t.get('start'), t.get('end')
            assert isinstance(start, (int, float)) and not isinstance(start, bool), f'Strophe {idx}: "time.start" ungültig.'
            assert isinstance(end, (int, float)) and not isinstance(end, bool), f'Strophe {idx}: "time.end" ungültig.'
            assert 0 <= start < end, f'Strophe {idx}: es muss 0 <= start < end gelten ({start}..{end}).'
        padas = strophe.get('padas')
        assert isinstance(padas, list) and len(padas) == 4, f'Strophe {idx}: genau 4 Pādas erwartet.'
        for p_idx, pada in enumerate(padas, 1):
            for key in ('deva', 'iast', 'de', 'en'):
                val = pada.get(key, '')
                assert isinstance(val, str) and val.strip(), f'Strophe {idx}, Pāda {p_idx}: Feld "{key}" leer.'
                assert not CYRILLIC_RE.search(val), f'Strophe {idx}, Pāda {p_idx}: Kyrillisches Zeichen in "{key}".'
        deva_num = str(idx).translate(DEVA_DIGITS)
        assert f'॥ {deva_num} ॥' in padas[3]['deva'], f'Strophe {idx}: Devanāgarī-Ziffer ॥ {deva_num} ॥ fehlt in Pāda 4.'
        assert f'॥ {idx} ॥' in padas[3]['iast'], f'Strophe {idx}: IAST-Nummer {idx} fehlt in Pāda 4.'


def analyse_assets(cfg: dict) -> tuple:
    """Kopiert das fixe Analyse-DOCX nach docs/analyse/ und liefert (Dateiname, HTML-Abschnitte je Strophe)."""
    assert shutil.which('pandoc'), 'pandoc fehlt im PATH (Voraussetzung für das Analyse-Popup, getestet mit pandoc 3.14)'
    name = f"stotram{cfg['analyse_suffix']}.docx"
    src = os.path.join('..', 'input', 'analysen', name)
    assert os.path.exists(src), f'Analyse-DOCX fehlt: {src}'
    os.makedirs(os.path.join('..', 'docs', 'analyse'), exist_ok=True)
    shutil.copy2(src, os.path.join('..', 'docs', 'analyse', name))
    fragment = subprocess.run(['pandoc', src, '-f', 'docx-auto_identifiers', '-t', 'html5', '--wrap=none'],
                              capture_output=True, check=True, text=True).stdout
    if cfg['analyse_suffix'] == '':          # deutsche Fassung enthält je Strophe einen englischen Übersetzungsabsatz
        fragment = fragment.replace('<p><strong>EN:</strong>', '<p lang="en"><strong>EN:</strong>')
    fragment = re.sub(r'<h3 id="[^"]*"', '<h3', fragment)     # pandoc-Auto-IDs würden mit den Strophen-IDs der Seite kollidieren
    parts = re.split(r'(?=<h3[ >])', fragment)[1:]          # Teil vor der ersten Strophe (Titelzeile) entfällt
    assert len(parts) == 21, f'{name}: {len(parts)} Strophenabschnitte statt 21'
    sections = ''.join(
        f'<section class="analyse-sec" data-strophe="{n}" hidden>\n{part}</section>\n'
        for n, part in enumerate(parts, 1)
    )
    return name, sections


ANALYSE_JS = '''
(function () {
  var dlg = document.getElementById('analyse-dialog');
  if (!dlg) return;
  var title = document.getElementById('analyse-title');
  var secs = Array.prototype.slice.call(dlg.querySelectorAll('.analyse-sec'));
  var body = dlg.querySelector('.analyse');
  function show(which) {
    secs.forEach(function (s) { s.hidden = which !== 'all' && s.getAttribute('data-strophe') !== which; });
    title.textContent = which === 'all' ? dlg.getAttribute('data-title-all') : dlg.getAttribute('data-title') + ' ' + which;
    body.scrollTop = 0;
    dlg.showModal();
  }
  Array.prototype.slice.call(document.querySelectorAll('[data-analyse]')).forEach(function (btn) {
    btn.addEventListener('click', function () { show(btn.getAttribute('data-analyse')); });
  });
  document.getElementById('analyse-close').addEventListener('click', function () { dlg.close(); });
  var downOnDlg = false;
  dlg.addEventListener('mousedown', function (e) { downOnDlg = e.target === dlg; });
  dlg.addEventListener('click', function (e) { if (e.target === dlg && downOnDlg) dlg.close(); });
})();
'''


def render_strophe(strophe: dict, cfg: dict, lang: str, has_yt: bool = False) -> str:
    """Renders a single strophe section with Devanagari, IAST, and localized translation layers."""
    num = strophe['number']
    play_btn = ''
    if has_yt and 'time' in strophe:
        t = strophe['time']
        play_aria = html.escape(cfg['play_aria_tmpl'].format(num=num))
        play_btn = (
            f'<button type="button" class="play-btn" data-start="{t["start"]:.2f}" data-end="{t["end"]:.2f}" '
            f'aria-label="{play_aria}">{html.escape(cfg["play_label"])}</button>'
        )
    trans_key = cfg['trans_key']
    padas_html = []
    for pada in strophe['padas']:
        padas_html.append(
            '    <div class="pada">\n'
            f'      <p class="deva" lang="sa-Deva">{html.escape(pada["deva"])}</p>\n'
            f'      <p class="iast" lang="sa-Latn">{html.escape(pada["iast"])}</p>\n'
            f'      <p class="trans" lang="{lang}">{html.escape(pada[trans_key])}</p>\n'
            '    </div>'
        )
    analyse_aria = html.escape(cfg['analyse_aria_tmpl'].format(num=num))
    analyse_btn = (
        f'<button type="button" class="analyse-btn" data-analyse="{num}" aria-haspopup="dialog" '
        f'aria-controls="analyse-dialog" aria-label="{analyse_aria}">{html.escape(cfg["analyse_btn"])}</button>'
    )
    return (
        f'  <section class="strophe" id="strophe-{num}" aria-labelledby="strophe-{num}-title">\n'
        f'    <div class="strophe-head"><h2 id="strophe-{num}-title">{html.escape(cfg["strophe_word"])} {num}</h2>'
        f'<span class="strophe-actions">{play_btn}{analyse_btn}</span></div>\n'
        + '\n'.join(padas_html)
        + '\n  </section>'
    )


def render_page(data: dict, lang: str, cfg: dict, youtube_id: str, has_timed_strophes: bool) -> str:
    """Renders a complete DE or EN static HTML page for MahishasuraMardini."""
    p = cfg['prefix']
    nav_links = '\n'.join(
        f'        <a href="#strophe-{s["number"]}" aria-label="{html.escape(cfg["strophe_word"])} {s["number"]}">{s["number"]}</a>'
        for s in data['strophes']
    )
    strophes_html = '\n'.join(render_strophe(s, cfg, lang, has_timed_strophes) for s in data['strophes'])
    analyse_name, analyse_sections = analyse_assets(cfg)
    col = data['colophon']
    src = data['source']
    perfs_html = '\n'.join(
        f'    <p><a href="{html.escape(perf["url"], quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(perf["label"])}</a></p>'
        for perf in data['performances']
    )
    yt_wrap_html = '\n    <div id="yt-player-wrap" class="yt-player-wrap" hidden><div id="yt-player"></div></div>' if has_timed_strophes else ''
    yt_script = ''
    if has_timed_strophes:
        yt_script = f'''
<script>
(function () {{
  var YT_ID = {json.dumps(youtube_id)};
  var PLAY_LABEL = {json.dumps(cfg['play_label'])};
  var STOP_LABEL = {json.dumps(cfg['stop_label'])};
  var wrap = document.getElementById('yt-player-wrap');
  var player = null, loading = false, ready = false, pending = null;
  var activeBtn = null, activeStart = 0, activeEnd = 0, timer = 0;
  var enteredClip = false, hasPlayed = false, clipToken = 0;

  function clearWatch() {{
    if (timer) {{ clearInterval(timer); timer = 0; }}
  }}

  function resetBtn() {{
    clearWatch();
    enteredClip = false;
    hasPlayed = false;
    if (activeBtn) {{
      activeBtn.classList.remove('is-playing');
      activeBtn.textContent = PLAY_LABEL;
      activeBtn = null;
    }}
  }}

  function playClip(btn, start, end) {{
    resetBtn();
    if (wrap) wrap.hidden = false;
    clipToken += 1;
    var tok = clipToken;
    activeBtn = btn;
    activeStart = start;
    activeEnd = end;
    enteredClip = false;
    hasPlayed = false;
    btn.classList.add('is-playing');
    btn.textContent = STOP_LABEL;
    player.loadVideoById({{
      videoId: YT_ID,
      startSeconds: start,
      endSeconds: Math.ceil(end)
    }});
    timer = setInterval(function () {{
      if (tok !== clipToken || !player || typeof player.getCurrentTime !== 'function') return;
      var t = player.getCurrentTime();
      if (!enteredClip) {{
        if (hasPlayed && t >= activeStart - 2.0 && t < activeEnd) {{
          enteredClip = true;
        }}
        return;
      }}
      if (t >= activeEnd) {{
        player.pauseVideo();
        resetBtn();
      }}
    }}, 150);
  }}

  function ensurePlayer(cb) {{
    if (ready && player) {{ cb(); return; }}
    pending = cb;
    if (loading) return;
    loading = true;
    if (wrap) wrap.hidden = false;
    window.onYouTubeIframeAPIReady = function () {{
      player = new window.YT.Player('yt-player', {{
        host: 'https://www.youtube-nocookie.com',
        videoId: YT_ID,
        playerVars: {{ rel: 0, modestbranding: 1 }},
        events: {{
          onReady: function () {{
            ready = true;
            if (pending) {{ var fn = pending; pending = null; fn(); }}
          }},
          onStateChange: function (ev) {{
            if (!activeBtn) return;
            if (ev.data === 1) {{
              hasPlayed = true;
            }} else if (ev.data === 0 || (ev.data === 2 && hasPlayed)) {{
              resetBtn();
            }}
          }}
        }}
      }});
    }};
    var s = document.createElement('script');
    s.src = 'https://www.youtube.com/iframe_api';
    document.head.appendChild(s);
  }}

  document.addEventListener('click', function (ev) {{
    var btn = ev.target.closest('.play-btn');
    if (!btn) return;
    if (activeBtn === btn) {{
      if (player && typeof player.pauseVideo === 'function') player.pauseVideo();
      resetBtn();
      return;
    }}
    var start = parseFloat(btn.dataset.start), end = parseFloat(btn.dataset.end);
    ensurePlayer(function () {{ playClip(btn, start, end); }});
  }});
}})();
</script>'''

    desc = data[cfg['desc_key']]
    sub = data[cfg['sub_key']]
    col_trans = col[cfg['trans_key']]

    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="color-scheme" content="light dark">
<script>
(function(){{var m=null,q=matchMedia('(prefers-color-scheme: dark)');try{{m=localStorage.getItem('bv-theme')}}catch(e){{}}if(m!=='light'&&m!=='dark')m=null;var d=m?m==='dark':q.matches,r=document.documentElement;document.querySelector('meta[name="color-scheme"]').content=m||'light dark';r.classList.toggle('dark',d);if(m)r.dataset.theme=m}})();
</script>
<title>{html.escape(cfg['title'])}</title>
<link rel="icon" type="image/png" href="{p}assets/birchville_logo.png">
<link rel="apple-touch-icon" href="{p}assets/og-icon.png">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(cfg['title'])}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://docs.birchville.org/chandas/og-icon.png">
<meta property="og:image:width" content="128">
<meta property="og:image:height" content="128">
<meta name="twitter:card" content="summary">
<meta name="twitter:image" content="https://docs.birchville.org/chandas/og-icon.png">
<link rel="stylesheet" href="{p}birchville.css">
<link rel="stylesheet" href="{p}stotram.css">
</head>
<body>
<header class="site-header">
  <div class="site-header-inner">
    <a class="brand-link" href="index.html">
      <img class="brand-logo" src="{p}assets/birchville_logo.png" alt="{html.escape(cfg['crest_alt'])}" width="34" height="34">
      <span>{html.escape(cfg['brand'])}</span>
    </a>
    <div class="header-actions">
      <nav aria-label="{html.escape(cfg['breadcrumb_aria'])}">
        <a class="nav-back" href="{cfg['root_href']}">← Chandas</a>
      </nav>
      <a class="lang-toggle" href="{cfg['lang_href']}" hreflang="{cfg['lang_attr']}" lang="{cfg['lang_attr']}" aria-label="{html.escape(cfg['lang_aria'])}">{cfg['lang_code']}</a>
      <button type="button" class="theme-toggle" id="theme-toggle" aria-label="{html.escape(cfg['theme_label'])}">
        <span class="icon-light" aria-hidden="true">☾</span>
        <span class="icon-dark" aria-hidden="true">☀</span>
      </button>
    </div>
  </div>
</header>
<main class="stotram-body" id="stotram-body">
  <div class="curation-banner">
    <img src="{p}assets/birchville_logo.png" alt="" width="38" height="38">
    <div>
      <div class="curation-kicker">Birchville Scholarly Synthesis</div>
      <div class="curation-title">{html.escape(desc)}</div>
    </div>
  </div>
  <div class="stotram-header">
    <h1 lang="sa-Deva">{html.escape(data['title_deva'])}</h1>
    <p class="stotram-iast" lang="sa-Latn">{html.escape(data['title_iast'])}</p>
    <p class="stotram-subtitle">{html.escape(sub)}</p>
  </div>
  <aside class="specials-box performance-box" aria-labelledby="beispiel-performance">
    <h2 id="beispiel-performance">{html.escape(cfg['perf_title'])}</h2>
{perfs_html}{yt_wrap_html}
  </aside>
  <section class="controls-bar" aria-label="{html.escape(cfg['controls_aria'])}">
    <div class="layer-toggles" role="group" aria-label="{html.escape(cfg['layers_aria'])}">
      <span class="controls-label">{html.escape(cfg['layers_label'])}</span>
      <button type="button" class="toggle-btn" data-layer="deva" aria-pressed="true">Devanāgarī</button>
      <button type="button" class="toggle-btn" data-layer="iast" aria-pressed="true">IAST</button>
      <button type="button" class="toggle-btn" data-layer="de" aria-pressed="true">{html.escape(cfg['trans_btn'])}</button>
    </div>
    <div class="analyse-all">
      <button type="button" class="analyse-btn" data-analyse="all" aria-haspopup="dialog" aria-controls="analyse-dialog">{html.escape(cfg['analyse_all_btn'])}</button>
    </div>
    <nav class="strophe-nav" aria-label="{html.escape(cfg['strophe_nav_aria'])}">
      <span class="controls-label">{html.escape(cfg['strophe_label'])}</span>
{nav_links}
    </nav>
  </section>
{strophes_html}
  <aside class="colophon" aria-label="{html.escape(cfg['colophon_aria'])}">
    <p class="deva" lang="sa-Deva">{html.escape(col['deva'])}</p>
    <p class="iast" lang="sa-Latn">{html.escape(col['iast'])}</p>
    <p class="trans" lang="{lang}">{html.escape(col_trans)}</p>
  </aside>
  <p class="source-note">{html.escape(cfg['source_label'])} <a href="{html.escape(src['url'], quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(src['label'])}</a></p>
</main>
<dialog id="analyse-dialog" class="analyse-dialog" aria-labelledby="analyse-title" closedby="any" data-title="{html.escape(cfg['analyse_title'])}" data-title-all="{html.escape(cfg['analyse_all_title'])}">
  <header class="analyse-head">
    <h2 id="analyse-title">{html.escape(cfg['analyse_all_title'])}</h2>
    <a class="analyse-download" href="{p}analyse/{analyse_name}" download>{html.escape(cfg['analyse_dl'])}</a>
    <button type="button" class="analyse-close" id="analyse-close" aria-label="{html.escape(cfg['analyse_close'])}">✕</button>
  </header>
  <article class="analyse" lang="{lang}">
{analyse_sections}  </article>
</dialog>
<footer class="site-footer">{html.escape(cfg['footer'])}</footer>
<script src="{p}theme.js" defer></script>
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
<script>{ANALYSE_JS}</script>{yt_script}
</body>
</html>
'''


def main() -> None:
    with open(INPUT_PATH, encoding='utf-8') as f:
        data = json.load(f)
    validate(data)

    youtube_id = next((p.get('youtube_id', '') for p in data['performances'] if p.get('youtube_id')), '')
    has_timed_strophes = bool(youtube_id and any('time' in s for s in data['strophes']))

    for lang, cfg in LANG_CFG.items():
        page = render_page(data, lang, cfg, youtube_id, has_timed_strophes)
        os.makedirs(os.path.dirname(cfg['out_path']), exist_ok=True)
        with open(cfg['out_path'], 'w', encoding='utf-8') as f:
            f.write(page)
        print(f'{cfg["out_path"]} geschrieben ({len(data["strophes"])} Strophen)')


if __name__ == '__main__':
    main()
