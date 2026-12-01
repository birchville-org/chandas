"""Korrekturen und gemeinsame Bausteine für die maschinell erzeugten Parts (Review-Befunde, Dezember 2026).
korrigiere(parts) wird von ../analyse_docx.py nach dem Laden der part_*.py angewendet."""
import re

REFRAIN_WORDS = ['jaya', 'jaya', 'he', 'mahiṣāsuramardini', 'ramyakapardini', 'śailasute']
REFRAIN_ROWS = [
    ('jaya',
     'jaya, √ji (1. Kl. P.), Imp. Präs. 2. Sg. „sei siegreich, siege“. Finite Verbform; Anruf an die Göttin (alternativ als Interjektion/Nomen jaya- m. „Sieg!“ gedeutet).',
     'jaya, √ji (cl. 1 P.), imp. pres. 2nd sg. “be victorious, conquer”. Finite verb form; invocation of the goddess (alternatively read as interjection/noun jaya- m. “victory!”).'),
    ('jaya',
     'jaya, Wiederholung (Āmreḍita) zur Verstärkung: „siege, siege“.',
     'jaya, repetition (āmreḍita) for emphasis: “conquer, conquer”.'),
    ('he',
     'he, Vokativpartikel „o!“; leitet die folgende Anrede ein.',
     'he, vocative particle “O!”; introduces the address that follows.'),
    ('mahiṣāsuramardini',
     'mahiṣa-asura-mardinī- f., Vok. Sg. (-ī → -i); Sandhi: mahiṣa + asura → mahiṣāsura (a + a → ā). Tatpuruṣa (Gen.): mahiṣa- m. „Büffel“ + asura- m. „Dämon“ (Mahiṣāsura) + mardinī- „zermalmend“ (√mṛd 9. Kl. + -in, f. -inī). Bedeutung: „(du) Bezwingerin des Büffeldämons“. Anrede an die Göttin.',
     'mahiṣa-asura-mardinī- f., voc. sg. (-ī → -i); sandhi: mahiṣa + asura → mahiṣāsura (a + a → ā). Tatpuruṣa (gen.): mahiṣa- m. “buffalo” + asura- m. “demon” (Mahiṣāsura) + mardinī- “crushing” (√mṛd cl. 9 + -in, f. -inī). Meaning: “(you) slayer of the buffalo demon”. Address to the goddess.'),
    ('ramyakapardini',
     'ramya-kapardinī- f., Vok. Sg. (-ī → -i); Bahuvrīhi: ramya- Adj. „lieblich, reizend“ (√ram 1. Kl., Gerundiv) + kapardinī- „mit einem Haarknoten (kaparda-) versehen“ (kaparda- m. „geflochtener Haarknoten“ + -in). Bedeutung: „(du) mit liebreizendem Haarknoten“. Anrede.',
     'ramya-kapardinī- f., voc. sg. (-ī → -i); bahuvrīhi: ramya- adj. “lovely, charming” (√ram cl. 1, gerundive) + kapardinī- “provided with a hair knot (kaparda-)” (kaparda- m. “braided hair knot” + -in). Meaning: “(you) with the lovely hair knot”. Address.'),
    ('śailasute',
     'śaila-sutā- f., Vok. Sg. auf -e (-ā → -e); Tatpuruṣa (Gen.): śaila- m. „Berg“ (Taddhita von śilā „Fels“) + sutā- f. „Tochter“ (PPP von √sū 2./4. Kl. „gebären“). Bedeutung: „(du) Tochter des Berges“ (Pārvatī). Anrede.',
     'śaila-sutā- f., voc. sg. in -e (-ā → -e); tatpuruṣa (gen.): śaila- m. “mountain” (taddhita of śilā “rock”) + sutā- f. “daughter” (PPP of √sū cl. 2/4 “to bear”). Meaning: “(you) daughter of the mountain” (Pārvatī). Address.'),
]

CHAIN = {  # Glieder von Epitheton-Ketten (keine eigenen Vokative)
    (13, 'bhūtakalānidhi'), (13, 'rūpapayonidhi'), (13, 'tribhuvanabhūṣaṇa'), (13, 'mohana'), (15, 'karamuralīrava'),
}
FORMAL_RE_DE = re.compile(r'Vok\. Sg\.(?: \(Form auf -a, formal m\.(?:; unsicher)?\)| \(formal m\.(?:; [^)]*)?\))')
FORMAL_RE_EN = re.compile(r'voc\. sg\.(?: \(form in -a, formally m\.(?:; uncertain)?\)| \(formally m\.(?:; [^)]*)?\))')


def _sub(text, old, new, ctx):
    assert old in text, f'Korrektur nicht anwendbar: {ctx}: {old!r}'
    return text.replace(old, new)


def korrigiere(parts):
    out = {}
    for n, padas in parts.items():
        new_padas = []
        for i, (label, iast, rows) in enumerate(padas):
            rows = [list(r) for r in rows]
            if i == 3:       # Refrain einheitlich
                assert [r[0] for r in rows] == REFRAIN_WORDS, (n, [r[0] for r in rows])
                rows = [list(r) for r in REFRAIN_ROWS]
            for r in rows:
                w, de, en = r
                de = de.replace('unsicher (unsicher)', 'unsicher')
                en = en.replace('uncertain (uncertain)', 'uncertain')
                de = de.replace('√sū 2./6. Kl.', '√sū 2./4. Kl.').replace('√sū Kl. 2/6', '√sū Kl. 2/4')
                en = en.replace('√sū cl. 2/6', '√sū cl. 2/4')
                de = de.replace('Taddhita von śila „', 'Taddhita von śilā „').replace('Taddhita von śila)', 'Taddhita von śilā)')
                en = en.replace('taddhita of śila ', 'taddhita of śilā ')
                if (n, w) in CHAIN:
                    de = de.replace(', Vok. Sg. (m./f. Attribut zur Anrede)', ', Kompositionsglied (Stammform, kein Vokativ)').replace(', Vok. Sg.', ', Kompositionsglied (Stammform, kein Vokativ)')
                    en = en.replace(', voc. sg. (m./f. attribute of the address)', ', compound member (stem form, not a vocative)').replace(', voc. sg.', ', compound member (stem form, not a vocative)')
                    de = de.replace('Vok. Sg.;', 'Kompositionsglied (Stammform, kein Vokativ);').replace('Vok. Sg. (Anrede, Adj.)', 'Kompositionsglied (Stammform, kein Vokativ)')
                    en = en.replace('voc. sg.;', 'compound member (stem form, not a vocative);').replace('voc. sg. (address, adj.)', 'compound member (stem form, not a vocative)')
                    assert 'Vok. Sg.' not in de.split(';')[0], (n, w, de[:120])
                if n in (4, 5, 6, 17):
                    de = FORMAL_RE_DE.sub('Kompositionsglied (Stammform, kein eigener Vokativ)', de)
                    en = FORMAL_RE_EN.sub('compound member (stem form, not a separate vocative)', en)
                if w == 'kimuta':
                    de = 'kim-uta, Partikelverbindung: kim „was?“ + uta „oder; auch“; Bedeutung „wie viel mehr“ (rhetorische Steigerungspartikel; im Kontext unsicher).'
                    en = 'kim-uta, particle combination: kim “what?” + uta “or; also”; meaning “how much more” (rhetorical particle of intensification; uncertain in context).'
                if w == 'vimalendukulaṃ':
                    de = de.replace('„makellos“, vi-√mṛj/mala + vi-', '„makellos, rein“, vi- + mala „Schmutz“')
                    en = re.sub(r'“(?:spotless|stainless)”, vi-√mṛj/mala \+ vi-', '“spotless, pure”, vi- + mala “dirt”', en)
                if w == 'dhūmravilocana':
                    de = _sub(de, 'Eigenname des Asura Dhūmralocana (hier Kurzform „Dhūmravilocana“)', 'Name des Asura (Namensvariante zu Dhūmralocana mit vi-locana „Auge“)', (n, w))
                    en = _sub(en, 'proper name of the asura Dhūmralocana (here the form “Dhūmravilocana”)', 'name of the asura (name variant of Dhūmralocana with vi-locana “eye”)', (n, w))
                if w == 'jananī':
                    de = 'jananī- f. (√jan 4. Kl. Ā., Kaus. janayati + -ī), Nom. Sg. „Mutter, Gebärerin“ (langes -ī: kein Vokativ, der wäre janani); Prädikatsnomen zu asi (2b): „du bist die Mutter der Welt“.'
                    en = 'jananī- f. (√jan cl. 4 Ā., caus. janayati + -ī), nom. sg. “mother, begetter” (long -ī: not a vocative, which would be janani); predicate nominal with asi (2b): “you are the mother of the world”.'
                if w == 'bhavatyurarīkurutādurutāpamapākurute':
                    de = _sub(de, '(1) bhavatī: bhavat- f., Nom. Sg. „du (höflich)“; Subjekt.', '(1) bhavatī: bhavat- f., Nom. Sg. „du (höflich)“ (unsicher: Nom. bhavatī oder Vok. bhavati; Sandhi lässt beides zu); Subjekt.', (n, w))
                    en = _sub(en, '(1) bhavatī: bhavat- f., nom. sg. “you (honorific)”; subject.', '(1) bhavatī: bhavat- f., nom. sg. “you (honorific)” (uncertain: nom. bhavatī or voc. bhavati; sandhi allows both); subject.', (n, w))
                if w == 'vimukhīkriyate':
                    de += ' Hinweis: Die Pādaübersetzung in strophen.json gibt die Konstruktion frei (aktiv/plural) wieder; die Passivlesung ist unsicher.'
                    en += ' Note: the pāda translation in strophen.json renders the construction freely (active/plural); the passive reading is uncertain.'
                if (n, w) == (4, 'śatakhaṇḍa'):
                    de = _sub(de, 'Vok. Sg.; Bahuvrīhi/Karmadhāraya „(die) hundert Stücke (macht)“: Epitheton im Vok. mit Maskulinform (Genus formal m., die Anrede gilt der Göttin; unsicher).', 'Kompositionsglied (Stammform, kein eigener Vokativ); Bahuvrīhi/Karmadhāraya „(die) hundert Stücke (macht)“ (Glied der Kette; Genus formal m., die Anrede gilt der Göttin; unsicher).', (n, w))
                    en = _sub(en, 'voc. sg.; bahuvrīhi/karmadhāraya “(who makes) a hundred pieces”: epithet in the voc., formally masculine though addressed to the goddess (uncertain).', 'compound member (stem form, not a separate vocative); bahuvrīhi/karmadhāraya “(who makes) a hundred pieces” (member of the chain; formally masculine though addressed to the goddess; uncertain).', (n, w))
                if (n, w) == (4, 'vikhaṇḍitaruṇḍa'):
                    en = _sub(en, 'voc. sg. (a-form, formally m.; uncertain)', 'compound member (stem form, not a separate vocative)', (n, w))
                if (n, w) == (15, 'karamuralīrava'):
                    de = _sub(de, ' (Anrede, Adj.), Glied der Kette', ', Glied der Kette', (n, w))
                    en = _sub(en, ' (address, adj.), member of the chain', ', member of the chain', (n, w))
                r[1], r[2] = de, en
            new_padas.append((label, iast, [tuple(r) for r in rows]))
        out[n] = new_padas
    return out
