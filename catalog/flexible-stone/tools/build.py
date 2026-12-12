import sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

B = sys.argv[1]; OUT = sys.argv[2]
DOC = "PAC-CAT-002 Rev 0"
GREEN = RGBColor(0x07, 0x3E, 0x30); MINT = RGBColor(0xA9, 0xC9, 0xBD)
WHITE = RGBColor(255, 255, 255); BLACK = RGBColor(0x1A, 0x1A, 0x1A); INK = RGBColor(0x26, 0x31, 0x2E)
FONT = "Calibri"
P = lambda v: Inches(v / 108.0)   # PDF points (1440 x 810 page) -> slide units

FIN = {  # code: (finish description, application shown)
 "T-01":  ("Warm sand, fine even grain", "Monolithic wall and soffit"),
 "T-05":  ("Terracotta, strong banding", None),
 "T-010+":("Charcoal grey, dense figure", "Dark feature volume, panelised facade"),
 "T-018": ("Greige, tight linear grain", "Courtyard elevation, jointed"),
 "T-019": ("Pale cream, open pore", "Villa elevation, entrance portal"),
 "N-03":  ("Silver grey, heavily mottled", "Large-format panelised facade"),
}

prs = Presentation(); prs.slide_width = Inches(13.3333); prs.slide_height = Inches(7.5)
BL = prs.slide_layouts[6]

def text(sl, x, y, w, h, s, size, color, bold=False, align=PP_ALIGN.LEFT, spc=None, anchor=MSO_ANCHOR.TOP, italic=False, name=None):
    tb = sl.shapes.add_textbox(x, y, w, h)
    if name: tb.name = name
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    lines = s if isinstance(s, list) else [s]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align
        runs = ln if isinstance(ln, list) else [(ln, bold)]
        for t, b in runs:
            r = p.add_run(); r.text = t; f = r.font
            f.name = FONT; f.size = Pt(size); f.bold = b; f.italic = italic; f.color.rgb = color
            if spc: r._r.get_or_add_rPr().set("spc", str(spc))
    return tb

def bg(sl, i):
    sl.shapes.add_picture(f"{B}/bg-{i:02d}.jpg", 0, 0, prs.slide_width, prs.slide_height).name = "Background image"

def footer(sl, n):
    h = Inches(0.34); y = prs.slide_height - h
    r = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, y, prs.slide_width, h)
    r.fill.solid(); r.fill.fore_color.rgb = GREEN; r.line.fill.background(); r.name = "Footer band"
    sl.shapes.add_picture(f"{B}/logo_white.png", Inches(0.35), y + Inches(0.07), height=Inches(0.2)).name = "PLASTBAU logo"
    text(sl, Inches(1.35), y, Inches(6), h, "PLASTBAU ARABIA CO. LTD.  ·  C.R. 7007848737", 9, WHITE, anchor=MSO_ANCHOR.MIDDLE, name="Footer left")
    text(sl, Inches(6.8), y, Inches(6.18), h, f"Travertine Flexible Stone  ·  {DOC}  ·  Page {n}", 9, MINT, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE, name="Footer right")

def tagline(sl, y, s, color, cx=720):
    text(sl, P(cx - 600), P(y), P(1200), P(34), s.upper(), 15, color, bold=True, align=PP_ALIGN.CENTER, spc=500, name="Tagline")

def code(sl, x, y, c, color, two=False):
    if two:
        text(sl, P(x), P(y), P(260), P(72), [[("CODE", False)], [(c, True)]], 18, color, name="Code label")
    else:
        text(sl, P(x), P(y), P(320), P(38), [[("CODE ", False), (c, True)]], 18, color, name="Code label")

def ref_note(sl, color):
    text(sl, Inches(7.3), Inches(6.82), Inches(5.7), Inches(0.25),
         "Finish reference image supplied by the manufacturer. Not a PLASTBAU project record.",
         9, color, italic=True, align=PP_ALIGN.RIGHT, name="Image note")

def texture(sl, i, c, color):
    bg(sl, i)
    text(sl, P(120), P(317), P(1200), P(70), "PRODUCT TEXTURE", 35, color, align=PP_ALIGN.CENTER, spc=2400, name="Texture title")
    tagline(sl, 410, f"{c}  ·  {FIN[c][0]}", color)
    text(sl, P(120), P(455), P(1200), P(30), "Natural stone: shade and vein vary between blocks. Approve a physical sample.",
         11, color, italic=True, align=PP_ALIGN.CENTER, name="Texture note")

def swatch(sl, i, c, x, y, two, tag_y):
    bg(sl, i); code(sl, x, y, c, BLACK, two); tagline(sl, tag_y, f"{c}  ·  {FIN[c][0]}", BLACK)

def photo(sl, i, c, x, y, color_code, tag_color, two=False, tag_y=51, note=WHITE):
    bg(sl, i); code(sl, x, y, c, color_code, two)
    app = FIN[c][1]
    tagline(sl, tag_y, f"{c}  ·  {app}" if app else c, tag_color); ref_note(sl, note)

S = []
def new(): s = prs.slides.add_slide(BL); S.append(s); return s

# 1 Cover
s = new(); bg(s, 1)
s.shapes.add_picture(f"{B}/logo_white.png", Inches(0.55), Inches(0.5), height=Inches(0.62)).name = "PLASTBAU logo"
text(s, P(445), P(58), P(620), P(34), "TRAVERTINE", 17, WHITE, bold=True, align=PP_ALIGN.CENTER, spc=400)
text(s, P(380), P(86), P(750), P(80), "FLEXIBLE STONE", 50, WHITE, bold=True, align=PP_ALIGN.CENTER)
text(s, P(330), P(170), P(850), P(30), "Natural travertine on a flexible backing  ·  Six finishes  ·  Product catalogue, December 2026",
     13, MINT, align=PP_ALIGN.CENTER)
footer(s, 1)

# 2 Sheet size
s = new(); bg(s, 2)
text(s, P(150), P(347), P(170), P(52), "600 mm", 25, BLACK, bold=True, align=PP_ALIGN.RIGHT)
text(s, P(620), P(628), P(260), P(52), "1200 mm", 25, BLACK, bold=True, align=PP_ALIGN.CENTER)
tagline(s, 713, "Sheet size 1200 × 600 mm  ·  0.72 m² per sheet", BLACK)
footer(s, 2)

# 3 Build-up
s = new(); bg(s, 3)
text(s, P(726), P(85), P(560), P(35), "BACK SUPPORT · ADHESIVE-READY", 17, BLACK, bold=True)
text(s, P(1002), P(384), P(420), P(35), "FIBREGLASS + RESIN", 17, BLACK, bold=True)
text(s, P(1019), P(483), P(400), P(35), "NATURAL TRAVERTINE FACE", 17, BLACK, bold=True)
footer(s, 3)

# 4..21
s = new(); photo(s, 4, "T-019", 410, 170, BLACK, WHITE, note=BLACK); footer(s, 4)
s = new(); swatch(s, 5, "T-05", 82, 170, False, 734); footer(s, 5)
s = new(); texture(s, 6, "T-05", WHITE); footer(s, 6)
s = new(); photo(s, 7, "T-010+", 113, 166, WHITE, WHITE, note=BLACK); footer(s, 7)
s = new(); swatch(s, 8, "T-010+", 145, 136, True, 726); footer(s, 8)
s = new(); texture(s, 9, "T-010+", WHITE); footer(s, 9)
s = new(); photo(s, 10, "N-03", 175, 133, WHITE, WHITE, note=BLACK); footer(s, 10)
s = new(); swatch(s, 11, "N-03", 145, 136, False, 726); footer(s, 11)
s = new(); texture(s, 12, "N-03", BLACK); footer(s, 12)
s = new(); photo(s, 13, "T-019", 1014, 126, WHITE, WHITE, two=True); footer(s, 13)
s = new(); swatch(s, 14, "T-019", 145, 136, False, 677); footer(s, 14)
s = new(); texture(s, 15, "T-019", BLACK); footer(s, 15)
s = new(); photo(s, 16, "T-01", 145, 136, BLACK, WHITE, tag_y=700, note=WHITE); footer(s, 16)
s = new(); swatch(s, 17, "T-01", 122, 169, False, 677); footer(s, 17)
s = new(); texture(s, 18, "T-01", BLACK); footer(s, 18)
s = new(); photo(s, 19, "T-018", 244, 126, WHITE, WHITE); footer(s, 19)
s = new(); swatch(s, 20, "T-018", 145, 136, False, 726); footer(s, 20)
s = new(); texture(s, 21, "T-018", BLACK); footer(s, 21)

# 22 Specification + contact
s = new()
s.background.fill.solid(); s.background.fill.fore_color.rgb = GREEN
s.shapes.add_picture(f"{B}/logo_white.png", Inches(0.6), Inches(0.5), height=Inches(0.5))
text(s, Inches(0.6), Inches(1.35), Inches(6.4), Inches(0.5), "Specification summary", 26, WHITE, bold=True)
rows = [("Product", "Travertine flexible stone, natural veneer"),
        ("Face", "Quarried travertine on fibreglass + resin"),
        ("Sheet size", "1200 × 600 mm  (0.72 m² per sheet)"),
        ("Finishes", "T-01, T-05, T-010+, T-018, T-019, N-03"),
        ("Fixing", "Stone bonding mortar on a prepared substrate"),
        ("Insulated option", "Factory-bonded to a PLASTBAU EPS core as the Stone-Faced Panel (SFP), see PAC-CAT-001")]
tbl = s.shapes.add_table(len(rows), 2, Inches(0.6), Inches(2.0), Inches(6.4), Inches(2.6)).table
tbl.columns[0].width = Inches(1.7); tbl.columns[1].width = Inches(4.7)
for r, (k, v) in enumerate(rows):
    for c, t in enumerate((k, v)):
        cell = tbl.cell(r, c); cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor(0x0B, 0x4D, 0x3C) if r % 2 == 0 else RGBColor(0x09, 0x45, 0x36)
        cell.margin_left = cell.margin_right = Inches(0.08)
        p = cell.text_frame.paragraphs[0]; run = p.add_run(); run.text = t
        run.font.name = FONT; run.font.size = Pt(11); run.font.bold = (c == 0); run.font.color.rgb = MINT if c == 0 else WHITE
text(s, Inches(0.6), Inches(4.95), Inches(6.4), Inches(1.5), [
    [("Ordering and approval", True)],
    [("1  Approve a physical sample. Printed and on-screen colour is indicative only.", False)],
    [("2  Order each elevation from one batch, with an allowance for cuts and repair.", False)],
    [("3  Set out a trial panel on site and agree the joint pattern before release.", False)]], 11, WHITE)
text(s, Inches(0.6), Inches(6.45), Inches(6.4), Inches(0.5),
     "Product images are finish reference renders supplied by the manufacturer, not PLASTBAU project records. Natural stone varies in shade and vein between blocks.",
     8.5, MINT, italic=True)
text(s, Inches(7.7), Inches(1.35), Inches(5.2), Inches(1.0), ["Talk to us about", "your elevation"], 26, WHITE, bold=True)
text(s, Inches(7.7), Inches(2.45), Inches(5.0), Inches(0.9),
     "Send the elevation drawings and the finishes on your shortlist. We will come back with a sheet layout, a quantity take-off and physical samples.", 11, MINT)
text(s, Inches(7.7), Inches(3.55), Inches(5.0), Inches(3.0), [
    [("HEAD OFFICE & FACTORY", True)],
    [("PLASTBAU ARABIA CO. LTD.", False)],
    [("Building No. 6564, 39 Street, 2nd Industrial City", False)],
    [("Dammam 34325, Kingdom of Saudi Arabia", False)],
    [("", False)],
    [("Tel  +966 13 812 2323", False)],
    [("Mobile  +966 56 279 7143", False)],
    [("m.kettani@plastbauarabia.com", False)],
    [("www.plastbauarabia.com", False)],
    [("", False)],
    [("C.R. 7007848737  ·  Sunday – Thursday, 08:00 – 18:00", False)]], 12, WHITE)
text(s, Inches(7.7), Inches(6.55), Inches(5.2), Inches(0.4), [[("A better way to build", True)], [(f"{DOC}  ·  December 2026  ·  Page 22", False)]], 10, MINT)

prs.core_properties.title = "PLASTBAU Travertine Flexible Stone Catalogue"
prs.core_properties.author = "PLASTBAU Arabia Contracting (PAC)"
prs.core_properties.subject = DOC
prs.save(OUT); print("saved", len(prs.slides._sldIdLst))
