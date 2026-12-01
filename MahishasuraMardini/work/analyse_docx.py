#!/usr/bin/env python3
"""Erzeugt ein DOCX mit den grammatischen Analysen aller 21 Strophen (Deutsch: stotram.docx, Englisch: stotram_en.docx)
nach ../input/analysen/ auf Basis der Skill-Vorlage (template.docx) aus work/analysen/part_*.py und input/strophen.json.
Aufruf: uv run --with python-docx python3 analyse_docx.py
Hinweis: überschreibt vorhandene DOCX; nur einmalig bzw. bewusst starten, wenn die DOCX von Hand gepflegt werden."""
import copy, glob, json, os, runpy
import docx
from analysen.korrekturen import korrigiere
from docx.table import Table, _Row
from docx.text.paragraph import Paragraph
os.chdir(os.path.dirname(os.path.abspath(__file__)))

TEMPLATE = 'template.docx'          # Kopie von ~/.gemini/config/skills/sanskrit-analyzer/assets/template.docx
FONT = 'STIX Two Text'
TXT = {
    'de': dict(title='Mahiṣāsuramardini Stotram - Strophen 1–21 Grammatische Analyse', head='Strophe', cols=('Pāda / Wort', 'Grammatische Detailanalyse'), suffix=''),
    'en': dict(title='Mahiṣāsuramardini Stotram - Stanzas 1–21 Grammatical Analysis', head='Stanza', cols=('Pāda / Word', 'Grammatical analysis'), suffix='_en'),
}

def set_text(par, text, run_idx=0):
    runs = par.runs
    runs[run_idx].text = text
    for r in runs[run_idx + 1:]:
        r._r.getparent().remove(r._r)
    r = runs[run_idx]
    rpr = r._r.get_or_add_rPr()
    rf = rpr.find(docx.oxml.ns.qn('w:rFonts'))
    if rf is None:
        rf = docx.oxml.OxmlElement('w:rFonts'); rpr.insert(0, rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs'):
        rf.set(docx.oxml.ns.qn(a), FONT)

def set_cell(cell, text):
    par = cell.paragraphs[0]
    if not par.runs:
        par.add_run('')
    set_text(par, text)

def load_parts():
    parts = {}
    for f in sorted(glob.glob('analysen/part_*.py')):
        parts.update(runpy.run_path(f)['PART'])
    assert sorted(parts) == list(range(1, 22)), f'Strophen fehlen: {sorted(parts)}'
    return korrigiere(parts)

def build(lang, parts, data):
    t = TXT[lang]
    d = docx.Document(TEMPLATE)
    body = d.element.body
    sect = body.find(docx.oxml.ns.qn('w:sectPr'))
    title, h3, dep, enp = d.paragraphs[0], d.paragraphs[1], d.paragraphs[2], d.paragraphs[3]
    tbl = d.tables[0]
    tpl = {k: copy.deepcopy(v._p) for k, v in (('h3', h3), ('dep', dep), ('enp', enp))}
    tpl['tbl'] = copy.deepcopy(tbl._tbl)
    for el in (h3._p, dep._p, enp._p, tbl._tbl):
        body.remove(el)
    set_text(title, t['title'])
    for n in range(1, 22):
        strophe = data['strophes'][n - 1]
        h = copy.deepcopy(tpl['h3']); sect.addprevious(h)
        set_text(Paragraph(h, d._body), f"{t['head']} {n}")
        tb = copy.deepcopy(tpl['tbl']); sect.addprevious(tb)
        table = Table(tb, d._body)
        rows = table.rows
        prow, wrow = copy.deepcopy(rows[1]._tr), copy.deepcopy(rows[2]._tr)
        for r in list(table._tbl.tr_lst)[1:]:
            table._tbl.remove(r)
        set_cell(table.rows[0].cells[0], t['cols'][0]); set_cell(table.rows[0].cells[1], t['cols'][1])
        for label, iast, words in parts[n]:
            tr = copy.deepcopy(prow); table._tbl.append(tr)
            set_cell(_Row(tr, table).cells[0], f'{label}. {iast}')
            for w, de, en in words:
                tr = copy.deepcopy(wrow); table._tbl.append(tr)
                row = _Row(tr, table)
                set_cell(row.cells[0], w); set_cell(row.cells[1], de if lang == 'de' else en)
        if lang == 'de':
            p = copy.deepcopy(tpl['dep']); sect.addprevious(p)
            set_text(Paragraph(p, d._body), ' ' + ' '.join(x['de'] for x in strophe['padas']), 1)
        p = copy.deepcopy(tpl['enp']); sect.addprevious(p)
        set_text(Paragraph(p, d._body), ' ' + ' '.join(x['en'] for x in strophe['padas']), 1)
    out = f"../input/analysen/stotram{t['suffix']}.docx"
    os.makedirs('../input/analysen', exist_ok=True)
    d.save(out)
    print(out, sum(len(w) for n in parts for _, _, w in parts[n]), 'Wortzeilen')

if __name__ == '__main__':
    parts = load_parts()
    data = json.load(open('../input/strophen.json', encoding='utf-8'))
    for lang in ('de', 'en'):
        build(lang, parts, data)
