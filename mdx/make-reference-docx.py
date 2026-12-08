#!/usr/bin/env python3
"""Izrađuje reference.docx stilova, Pandocove referentne dokumente za DOCX izvoz.

Pandoc iz referentnog dokumenta preuzima stilove (Title, Heading 1, Body Text,
Table, Source Code ...), veličinu stranice, margine i podnožje. Ova skripta
uzima Pandocov zadani referentni dokument i u njemu zamjenjuje stilove
vrijednostima iz styles/STIL/docx.json (boje, fontovi, tekst podnožja), pa ih
sprema u styles/STIL/reference.docx.

Pokretanje (iz mape predloška):
  python3 make-reference-docx.py              # svi stilovi koji imaju docx.json
  python3 make-reference-docx.py tokyo  # samo navedeni stilovi
Nakon promjene docx.json ponovno pokreni skriptu.
"""
import json
from types import SimpleNamespace
from xml.sax.saxutils import escape
import re
import subprocess
import sys
import zipfile
from pathlib import Path

STYLES_DIR = Path(__file__).resolve().parent / "styles"

# Ključevi u docx.json. Boje su heksadecimalne, bez #.
REQUIRED = ("font", "mono", "lang", "ink", "heading", "accent", "muted", "tint",
            "rule", "code_bg", "table_head_bg", "table_head_text", "footer")

# Neobavezni ključevi i njihove zadane vrijednosti (None: izvodi se iz drugog ključa).
OPTIONAL = {
    "page_bg": None,        # boja stranice
    "heading_font": None,   # font naslova (zadano: font)
    "body_size": 21,        # veličina teksta u polovinama točke (21 = 10,5 pt)
    "line": 343,            # prored u 240-tinama (343 = 1,43)
    "margins_mm": [15, 18, 17, 18],  # gore, desno, dolje, lijevo
    "h1_rule": 30,          # debljina crte iznad naslova i H1, u osminama točke
    "h1_rule_color": None,  # zadano: accent
    "h2_rule": 6,           # debljina crte iznad H2; 0 = bez crte
    "h2_rule_color": None,  # zadano: rule
    "h2": None,             # boja H2 (zadano: heading)
    "h3": None,             # boja H3 (zadano: heading)
    "link": None,           # boja poveznica (zadano: accent)
    "stripe": None,         # obojeni retci tablice (zadano: tint)
}

# Jedinice: veličina fonta u polovinama točke, razmaci u twipovima
# (1 pt = 20, 1 mm ~ 57), debljina crte u osminama točke, razmak crte u točkama.
A4_WIDTH = 11906


def mm(v):
    return round(v * 1440 / 25.4)


def run_props(size=None, color=None, bold=False, font=None, spacing=None, shade=None):
    p = []
    if font:
        p.append(f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:cs="{font}" w:eastAsia="{font}"/>')
    if bold:
        p.append("<w:b/><w:bCs/>")
    if color:
        p.append(f'<w:color w:val="{color}"/>')
    if spacing is not None:
        p.append(f'<w:spacing w:val="{spacing}"/>')
    if size:
        p.append(f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/>')
    if shade:
        p.append(f'<w:shd w:val="clear" w:color="auto" w:fill="{shade}"/>')
    return "<w:rPr>" + "".join(p) + "</w:rPr>" if p else ""


def para_style(sid, name, based="Normal", nxt=None, ppr="", rpr="", custom=False, outline=None):
    attrs = ' w:customStyle="1"' if custom else ""
    parts = [f'<w:style w:type="paragraph"{attrs} w:styleId="{sid}">',
             f'<w:name w:val="{name}"/>']
    if based:
        parts.append(f'<w:basedOn w:val="{based}"/>')
    if nxt:
        parts.append(f'<w:next w:val="{nxt}"/>')
    parts.append("<w:qFormat/>")
    if outline is not None:
        ppr += f'<w:outlineLvl w:val="{outline}"/>'
    if ppr:
        parts.append(f"<w:pPr>{ppr}</w:pPr>")
    parts.append(rpr)
    parts.append("</w:style>")
    return "".join(parts)


def char_style(sid, name, rpr, based=None):
    b = f'<w:basedOn w:val="{based}"/>' if based else ""
    return (f'<w:style w:type="character" w:customStyle="1" w:styleId="{sid}">'
            f'<w:name w:val="{name}"/>{b}{rpr}</w:style>')


def spacing(before=0, after=0, line=None):
    ln = f' w:line="{line}" w:lineRule="auto"' if line else ""
    return f'<w:spacing w:before="{before}" w:after="{after}"{ln}/>'


def border(side, color, sz, space):
    return f'<w:{side} w:val="single" w:sz="{sz}" w:space="{space}" w:color="{color}"/>'


# Okvir istaknutog bloka i koda: lijeva crta, pozadina i unutarnji razmak.
def box(fill, left_color):
    return ("<w:pBdr>" + border("top", fill, 4, 6) + border("left", left_color, 24, 11)
            + border("bottom", fill, 4, 6) + border("right", fill, 4, 11) + "</w:pBdr>"
            + f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>'
            + '<w:ind w:left="227" w:right="227"/>')


def build(c):
    """Vraća (STYLES, DOC_DEFAULTS, FOOTER, SECT_PR) za stil s vrijednostima c."""
    STYLES = {
        "Normal": para_style("Normal", "Normal", based=None,
                             ppr=spacing(0, 136, c.line), rpr=run_props(size=c.body_size, color=c.ink)
                             ).replace('w:type="paragraph"', 'w:type="paragraph" w:default="1"', 1),
        "BodyText": para_style("BodyText", "Body Text", ppr=spacing(0, 136)),
        "FirstParagraph": para_style("FirstParagraph", "First Paragraph", "BodyText", "BodyText", custom=True),
        "Compact": para_style("Compact", "Compact", "BodyText", ppr=spacing(0, 20), custom=True),
        "Title": para_style(
            "Title", "Title", nxt="BodyText",
            ppr="<w:keepNext/><w:pBdr>" + border("top", c.h1_rule_color, c.h1_rule, 17) + "</w:pBdr>"
                + spacing(0, 113, 269) + '<w:jc w:val="left"/>',
            rpr=run_props(size=60, color=c.heading, bold=True, spacing=-15, font=c.heading_font)),
        "Subtitle": para_style("Subtitle", "Subtitle", nxt="BodyText",
                               ppr="<w:keepNext/>" + spacing(0, 57),
                               rpr=run_props(size=22, color=c.accent, spacing=8)),
        "Author": para_style("Author", "Author", nxt="BodyText", custom=True,
                             ppr="<w:keepNext/>" + spacing(0, 0),
                             rpr=run_props(size=19, color=c.muted)),
        "Date": para_style("Date", "Date", nxt="BodyText",
                           ppr="<w:keepNext/>" + spacing(0, 340),
                           rpr=run_props(size=19, color=c.muted)),
        "Abstract": para_style("Abstract", "Abstract", "BodyText", "BodyText", custom=True),
        "Heading1": para_style(
            "Heading1", "heading 1", nxt="BodyText", outline=0,
            ppr="<w:keepNext/><w:keepLines/><w:pBdr>" + border("top", c.h1_rule_color, c.h1_rule, 17) + "</w:pBdr>"
                + spacing(227, 170, 269),
            rpr=run_props(size=60, color=c.heading, bold=True, spacing=-15, font=c.heading_font)),
        "Heading2": para_style(
            "Heading2", "heading 2", nxt="BodyText", outline=1,
            ppr="<w:keepNext/><w:keepLines/>"
                + ("<w:pBdr>" + border("top", c.h2_rule_color, c.h2_rule, 6) + "</w:pBdr>" if c.h2_rule else "")
                + spacing(283, 113, 269),
            rpr=run_props(size=30, color=c.h2, bold=True, font=c.heading_font)),
        "Heading3": para_style("Heading3", "heading 3", nxt="BodyText", outline=2,
                               ppr="<w:keepNext/><w:keepLines/>" + spacing(170, 85, 269),
                               rpr=run_props(size=24, color=c.h3, bold=True, font=c.heading_font)),
        "Heading4": para_style("Heading4", "heading 4", nxt="BodyText", outline=3,
                               ppr="<w:keepNext/><w:keepLines/>" + spacing(170, 57),
                               rpr=run_props(size=21, color=c.heading, bold=True, font=c.heading_font)),
        "Heading5": para_style("Heading5", "heading 5", nxt="BodyText", outline=4,
                               ppr="<w:keepNext/><w:keepLines/>" + spacing(113, 57),
                               rpr=run_props(size=21, color=c.heading, bold=True, font=c.heading_font)),
        "Heading6": para_style("Heading6", "heading 6", nxt="BodyText", outline=5,
                               ppr="<w:keepNext/><w:keepLines/>" + spacing(113, 57),
                               rpr=run_props(size=21, color=c.muted, bold=True, font=c.heading_font)),
        "BlockText": para_style("BlockText", "Block Text", "BodyText", "BodyText",
                                ppr=box(c.tint, c.accent) + spacing(0, 113)),
        "Callout": para_style("Callout", "Callout", "BlockText", custom=True),
        "CalloutHeading": para_style("CalloutHeading", "Callout Heading", "Callout", "Callout",
                                     custom=True, ppr="<w:keepNext/>",
                                     rpr=run_props(size=24, color=c.heading, bold=True)),
        "SourceCode": para_style("SourceCode", "Source Code", custom=True,
                                 ppr=box(c.code_bg, c.rule) + '<w:wordWrap w:val="1"/>' + spacing(57, 170, 264),
                                 rpr=run_props(size=18, font=c.mono)),
        "Caption": para_style("Caption", "Caption", ppr=spacing(57, 113),
                              rpr=run_props(size=18, color=c.muted)),
        "TableCaption": para_style("TableCaption", "Table Caption", "Caption", custom=True,
                                   ppr='<w:keepNext/><w:jc w:val="center"/>'),
        "ImageCaption": para_style("ImageCaption", "Image Caption", "Caption", custom=True,
                                   ppr='<w:jc w:val="left"/>'),
        "Figure": para_style("Figure", "Figure", custom=True, ppr="<w:keepNext/>"),
        "CaptionedFigure": para_style("CaptionedFigure", "Captioned Figure", "Figure", custom=True,
                                      ppr="<w:keepNext/>"),
        "DefinitionTerm": para_style("DefinitionTerm", "Definition Term", nxt="Definition", custom=True,
                                     ppr="<w:keepNext/><w:keepLines/>" + spacing(0, 0),
                                     rpr=run_props(color=c.heading, bold=True)),
        "Definition": para_style("Definition", "Definition", custom=True,
                                 ppr='<w:ind w:left="397"/>' + spacing(0, 85)),
        "FootnoteText": para_style("FootnoteText", "Footnote Text", nxt="FootnoteText",
                                   ppr=spacing(0, 40, 260), rpr=run_props(size=17)),
        "Footer": para_style("Footer", "footer",
                             ppr=f'<w:tabs><w:tab w:val="right" w:pos="{c.text_width}"/></w:tabs>' + spacing(0, 0),
                             rpr=run_props(size=16, color=c.muted)),
        "Hyperlink": ('<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/>'
                      + run_props(color=c.link) .replace("</w:rPr>", '<w:u w:val="single"/></w:rPr>')
                      + "</w:style>"),
        "VerbatimChar": char_style("VerbatimChar", "Verbatim Char",
                                   run_props(size=19, font=c.mono, shade=c.tint)),
        "Table": (
            '<w:style w:type="table" w:default="1" w:styleId="Table"><w:name w:val="Table"/>'
            '<w:basedOn w:val="TableNormal"/><w:qFormat/>'
            + "<w:pPr>" + spacing(0, 0, 260) + "</w:pPr>"
            + run_props(size=20)
            + '<w:tblPr><w:tblStyleRowBandSize w:val="1"/><w:tblInd w:w="0" w:type="dxa"/>'
            + "<w:tblBorders>" + border("bottom", c.rule, 4, 0) + border("insideH", c.rule, 4, 0) + "</w:tblBorders>"
            + '<w:tblCellMar><w:top w:w="96" w:type="dxa"/><w:left w:w="170" w:type="dxa"/>'
              '<w:bottom w:w="96" w:type="dxa"/><w:right w:w="170" w:type="dxa"/></w:tblCellMar></w:tblPr>'
            + '<w:tcPr><w:vAlign w:val="center"/></w:tcPr>'
            + '<w:tblStylePr w:type="firstRow">' + run_props(color=c.table_head_text, bold=True)
            + f'<w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="{c.table_head_bg}"/></w:tcPr></w:tblStylePr>'
            + '<w:tblStylePr w:type="band2Horz">'
            + f'<w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="{c.stripe}"/></w:tcPr></w:tblStylePr>'
            + "</w:style>"),
    }

    DOC_DEFAULTS = (
        "<w:docDefaults><w:rPrDefault><w:rPr>"
        f'<w:rFonts w:ascii="{c.font}" w:hAnsi="{c.font}" w:cs="{c.font}" w:eastAsia="{c.font}"/>'
        f'<w:color w:val="{c.ink}"/><w:sz w:val="{c.body_size}"/><w:szCs w:val="{c.body_size}"/>'
        f'<w:lang w:val="{c.lang}" w:eastAsia="{c.lang}" w:bidi="ar-SA"/>'
        "</w:rPr></w:rPrDefault><w:pPrDefault><w:pPr>"
        + spacing(0, 136, c.line) +
        "</w:pPr></w:pPrDefault></w:docDefaults>"
    )

    FOOTER = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        '<w:p><w:pPr><w:pStyle w:val="Footer"/></w:pPr>'
        f'<w:r><w:rPr><w:b/></w:rPr><w:t>{escape(c.footer)}</w:t></w:r><w:r><w:tab/></w:r>'
        + "".join(
            f'<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
            f'<w:r><w:instrText xml:space="preserve"> {field} </w:instrText></w:r>'
            f'<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>1</w:t></w:r>'
            f'<w:r><w:fldChar w:fldCharType="end"/></w:r>'
            + (sep if sep else "")
            for field, sep in (("PAGE", '<w:r><w:t xml:space="preserve"> / </w:t></w:r>'), ("NUMPAGES", ""))
        )
        + "</w:p></w:ftr>"
    )

    # A4, margine 15/18/17/18 mm, podnožje 8 mm od ruba
    SECT_PR = (
        '<w:sectPr><w:footerReference w:type="default" r:id="rIdGartnerFooter"/>'
        '<w:pgSz w:w="11906" w:h="16838"/>'
        f'<w:pgMar w:top="{mm(c.margins_mm[0])}" w:right="{mm(c.margins_mm[1])}" '
        f'w:bottom="{mm(c.margins_mm[2])}" w:left="{mm(c.margins_mm[3])}" '
        'w:header="567" w:footer="454" w:gutter="0"/></w:sectPr>'
    )
    return STYLES, DOC_DEFAULTS, FOOTER, SECT_PR


def replace_style(styles_xml, sid, new):
    pattern = re.compile(r'<w:style [^>]*w:styleId="%s"[^>]*>.*?</w:style>' % re.escape(sid), re.S)
    if pattern.search(styles_xml):
        return pattern.sub(lambda _: new, styles_xml, count=1)
    return styles_xml.replace("</w:styles>", new + "</w:styles>")


def load_config(style_dir):
    cfg = json.loads((style_dir / "docx.json").read_text(encoding="utf-8"))
    missing = [k for k in REQUIRED if k not in cfg]
    if missing:
        sys.exit(f"{style_dir / 'docx.json'}: nedostaju ključevi: {', '.join(missing)}")
    for key, value in OPTIONAL.items():
        cfg.setdefault(key, value)
    for key, base in (("h1_rule_color", "accent"), ("h2_rule_color", "rule"), ("h2", "heading"),
                      ("h3", "heading"), ("link", "accent"), ("stripe", "tint")):
        if cfg[key] is None:
            cfg[key] = cfg[base]
    top, right, bottom, left = cfg["margins_mm"]
    cfg["text_width"] = A4_WIDTH - mm(right) - mm(left)
    return SimpleNamespace(**cfg)


def make(style_dir):
    c = load_config(style_dir)
    styles_def, doc_defaults, footer, sect_pr = build(c)
    out = style_dir / "reference.docx"

    default = subprocess.run(
        ["pandoc", "--print-default-data-file", "reference.docx"],
        check=True, capture_output=True).stdout
    tmp = out.with_suffix(".tmp")
    tmp.write_bytes(default)

    with zipfile.ZipFile(tmp) as zin:
        files = {name: zin.read(name) for name in zin.namelist()}

    styles = files["word/styles.xml"].decode("utf-8")
    styles = re.sub(r"<w:docDefaults>.*?</w:docDefaults>", doc_defaults, styles, flags=re.S)
    for sid, xml in styles_def.items():
        styles = replace_style(styles, sid, xml)
    files["word/styles.xml"] = styles.encode("utf-8")

    doc = files["word/document.xml"].decode("utf-8")
    doc = re.sub(r"<w:sectPr.*?</w:sectPr>", "", doc, flags=re.S)
    doc = doc.replace("</w:body>", sect_pr + "</w:body>")
    if c.page_bg:
        # Boja stranice; Word je prikazuje, a ispisuje samo ako je to uključeno.
        doc = re.sub(r"(<w:document\b[^>]*>)", r'\1<w:background w:color="%s"/>' % c.page_bg, doc, count=1)
        settings = files["word/settings.xml"].decode("utf-8")
        if "displayBackgroundShape" not in settings:
            settings = re.sub(r"(<w:settings\b[^>]*>)", r"\1<w:displayBackgroundShape/>", settings, count=1)
        files["word/settings.xml"] = settings.encode("utf-8")
    files["word/document.xml"] = doc.encode("utf-8")

    files["word/footer1.xml"] = footer.encode("utf-8")

    rels = files["word/_rels/document.xml.rels"].decode("utf-8")
    if "rIdGartnerFooter" not in rels:
        rels = rels.replace(
            "</Relationships>",
            '<Relationship Id="rIdGartnerFooter" '
            'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" '
            'Target="footer1.xml"/></Relationships>')
    files["word/_rels/document.xml.rels"] = rels.encode("utf-8")

    ct = files["[Content_Types].xml"].decode("utf-8")
    if "/word/footer1.xml" not in ct:
        ct = ct.replace(
            "</Types>",
            '<Override PartName="/word/footer1.xml" ContentType='
            '"application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>')
    files["[Content_Types].xml"] = ct.encode("utf-8")

    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        # [Content_Types].xml mora biti prva datoteka u arhivi
        zout.writestr("[Content_Types].xml", files.pop("[Content_Types].xml"))
        for name, data in files.items():
            zout.writestr(name, data)
    tmp.unlink()
    print(out)


def main(argv):
    if argv:
        dirs = [STYLES_DIR / name for name in argv]
        for d in dirs:
            if not (d / "docx.json").is_file():
                sys.exit(f"Stil {d.name} nema docx.json ({d / 'docx.json'}).")
    else:
        dirs = sorted(d for d in STYLES_DIR.iterdir() if (d / "docx.json").is_file())
    for d in dirs:
        make(d)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
