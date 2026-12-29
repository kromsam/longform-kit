#!/usr/bin/env python3
"""Build the optional one-page Word reference using only Python's standard library."""
from pathlib import Path
import argparse
import sys
import tempfile
from zipfile import ZipFile

sys.dont_write_bytecode = True
FEATURE = Path(__file__).resolve().parent
sys.path.insert(0, str(FEATURE.parent / '_shared'))
from ooxml import DocxPackage, W, xml, xml_bytes, ensure_style, ensure_child, replace_property


def build(source, output):
    package = DocxPackage(source)
    styles = xml(package.parts['word/styles.xml'])
    # Sizes are half-points; paragraph dimensions are twentieths of a point.
    specifications = [
        ('Normal', 'Normal', 30, 386, 0, 0, False),
        ('BodyText', 'Body Text', 30, 386, 0, 305, False),
        ('FirstParagraph', 'First Paragraph', 30, 386, 0, 0, False),
        ('Title', 'Title', 41, 410, 193, 0, True),
        ('Subtitle', 'Subtitle', 30, 386, 289, 0, True),
        ('Author', 'Author', 30, 386, 96, 0, True),
        ('Affiliation', 'Affiliation', 25, 320, 289, 0, True),
    ]
    for identifier, name, size, leading, after, indent, centered in specifications:
        style = ensure_style(styles, identifier, name)
        if identifier == 'Normal':
            style.remove(style.find(W('basedOn')))
        ppr = ensure_child(style, W('pPr'))
        rpr = ensure_child(style, W('rPr'))
        replace_property(ppr, W('spacing'), {'before': '0', 'after': str(after), 'line': str(leading), 'lineRule': 'exact'})
        replace_property(ppr, W('ind'), {'left': '0', 'right': '0', 'firstLine': str(indent)})
        replace_property(ppr, W('jc'), {'val': 'center' if centered else 'both'})
        for prop, value in [('keepNext', centered), ('keepLines', False), ('pageBreakBefore', False), ('widowControl', True)]:
            replace_property(ppr, W(prop), {'val': '1' if value else '0'})
        font = 'EB Garamond SemiBold' if identifier == 'Title' else 'EB Garamond'
        replace_property(rpr, W('rFonts'), {key: font for key in ('ascii', 'hAnsi', 'cs', 'eastAsia')})
        for prop, value in [('sz', size), ('szCs', size), ('color', '000000'), ('b', '0'), ('bCs', '0'), ('i', '1' if identifier == 'Subtitle' else '0')]:
            replace_property(rpr, W(prop), {'val': str(value)})
    package.parts['word/styles.xml'] = xml_bytes(styles)
    document = xml(package.parts['word/document.xml'])
    for section in document.iter(W('sectPr')):
        for child in list(section):
            if child.tag in (W('headerReference'), W('footerReference'), W('titlePg')):
                section.remove(child)
        replace_property(section, W('pgSz'), {'w': '11906', 'h': '16838'})
        replace_property(section, W('pgMar'), {'top': '1323', 'bottom': '2646', 'left': '1984', 'right': '1984', 'header': '567', 'footer': '567', 'gutter': '0'})
    package.parts['word/document.xml'] = xml_bytes(document)
    settings = xml(package.parts['word/settings.xml'])
    for child in list(settings):
        if child.tag in (W('mirrorMargins'), W('evenAndOddHeaders')):
            settings.remove(child)
    for prop, value in [('autoHyphenation', 'true'), ('doNotHyphenateCaps', 'true'), ('consecutiveHyphenLimit', '2'), ('hyphenationZone', '0')]:
        replace_property(settings, W(prop), {'val': value})
    package.parts['word/settings.xml'] = xml_bytes(settings)
    package.write(output)


def package_contents(path):
    # Python builds compress differently, so compare the parts, not the bytes.
    with ZipFile(path) as archive:
        return [(name, archive.read(name)) for name in archive.namelist()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=FEATURE.parents[2] / 'publishing/docx/reference.docx')
    parser.add_argument('--output', type=Path, default=FEATURE / 'reference.docx')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.check:
        with tempfile.TemporaryDirectory() as directory:
            candidate = Path(directory) / 'reference.docx'
            build(args.source, candidate)
            if not args.output.exists() or package_contents(candidate) != package_contents(args.output):
                raise SystemExit('one-page reference is stale; run publishing/features/one-page-docx/build_reference.py')
    else:
        build(args.source, args.output)


if __name__ == '__main__':
    main()
