#!/usr/bin/env python3
"""Verify one-page Word output through Pandoc, without editing its output."""
from pathlib import Path
import subprocess
import sys
import tempfile
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from test_optional_features import QUARTO, ROOT, W

FEATURE = ROOT / 'publishing/features/one-page-docx'


def main():
    subprocess.run([sys.executable, str(FEATURE / 'build_reference.py'), '--check'], check=True)
    with tempfile.TemporaryDirectory() as directory:
        directory = Path(directory)
        for qualification in ('one-page:\n  affiliation: MA Example', ''):
            source = directory / 'fixture.md'
            target = directory / 'fixture.docx'
            source.write_text('---\ntitle: Example\nsubtitle: A subtitle\nauthor: An Author\n' + qualification + '\n---\n\n`<!-- metadata -->`{=html}\n\n::: {.front-matter}\n\n`\\noindent`{=latex} First *Work Title*.\n\nSecond paragraph.\n\n:::')
            subprocess.run([QUARTO, 'pandoc', str(source), '-s', '--lua-filter', str(FEATURE / 'filter.lua'), '--reference-doc', str(FEATURE / 'reference.docx'), '-o', str(target)], check=True)
            with ZipFile(target) as archive:
                document = ET.fromstring(archive.read('word/document.xml'))
                styles = ET.fromstring(archive.read('word/styles.xml'))
                settings = ET.fromstring(archive.read('word/settings.xml'))
            paragraphs = document.findall('.//' + W('p'))
            texts = [''.join(t.text or '' for t in p.iter(W('t'))) for p in paragraphs]
            assert ('MA Example' in texts) == bool(qualification), texts
            first = paragraphs[texts.index('First Work Title.')]
            second = paragraphs[texts.index('Second paragraph.')]
            assert first.find('./' + W('pPr') + '/' + W('pStyle')).get(W('val')) == 'FirstParagraph'
            assert second.find('./' + W('pPr') + '/' + W('pStyle')).get(W('val')) == 'BodyText'
            assert any(r.find('./' + W('rPr') + '/' + W('i')) is not None and 'Work Title' in ''.join(r.itertext()) for r in first.findall(W('r')))
            by_id = {s.get(W('styleId')): s for s in styles.findall(W('style'))}
            for name, indent in [('FirstParagraph', '0'), ('BodyText', '305')]:
                assert by_id[name].find('./' + W('pPr') + '/' + W('ind')).get(W('firstLine')) == indent
            margins = document.find('.//' + W('pgMar'))
            assert margins.get(W('left')) == margins.get(W('right')) == '1984'
            assert not document.findall('.//' + W('headerReference'))
            assert not document.findall('.//' + W('footerReference'))
            assert settings.find(W('mirrorMargins')) is None
        source.write_text('---\none-page: invalid\n---\n\nText.')
        result = subprocess.run([QUARTO, 'pandoc', str(source), '--lua-filter', str(FEATURE / 'filter.lua'), '-o', str(target)], capture_output=True, text=True)
        assert result.returncode != 0 and 'one-page must be a metadata object' in result.stderr
    print('test_one_page_docx: all checks passed')


if __name__ == '__main__':
    main()
