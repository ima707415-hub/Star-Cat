from pathlib import Path
import base64
import urllib.request

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import newTable
from fontTools.ttLib.tables.S_V_G_ import SVGDocument

SOURCE = "https://raw.githubusercontent.com/ima707415-hub/Star-Cat/main/786630-middle.png"
PNG = Path("786630-middle.png")
OUT = Path("Star-Cat.ttf")

if not PNG.exists():
    urllib.request.urlretrieve(SOURCE, PNG)

png_b64 = base64.b64encode(PNG.read_bytes()).decode("ascii")

# The SVG-in-OpenType glyph embeds the user's original PNG without redrawing it.
svg = f"""<svg xmlns="http://www.w3.org/2000/svg"
 xmlns:xlink="http://www.w3.org/1999/xlink"
 width="1000" height="1000" viewBox="0 0 1000 1000">
 <image x="0" y="24" width="1000" height="952"
  preserveAspectRatio="xMidYMid meet"
  xlink:href="data:image/png;base64,{png_b64}"/>
</svg>""".encode("utf-8")

glyph_order = [".notdef", "starcat"]
fb = FontBuilder(1000, isTTF=True)
fb.setupGlyphOrder(glyph_order)
fb.setupCharacterMap({0xE000: "starcat"})

glyphs = {}
for name in glyph_order:
    pen = TTGlyphPen(None)
    glyphs[name] = pen.glyph()
fb.setupGlyf(glyphs)
fb.setupHorizontalMetrics({".notdef": (1000, 0), "starcat": (1000, 0)})
fb.setupHorizontalHeader(ascent=1000, descent=-200)
fb.setupNameTable({
    "familyName": "Star Cat",
    "styleName": "Regular",
    "uniqueFontIdentifier": "777GDONLINE:Star Cat:1.0",
    "fullName": "Star Cat",
    "psName": "StarCat",
    "version": "Version 1.0",
})
fb.setupOS2(
    sTypoAscender=1000, sTypoDescender=-200, sTypoLineGap=0,
    usWinAscent=1000, usWinDescent=200,
)
fb.setupPost()
fb.setupMaxp()
fb.setupHead()

svg_table = newTable("SVG ")
svg_table.docList = [SVGDocument(svg, 1, 1)]
fb.font["SVG "] = svg_table

fb.save(OUT)
print(f"Built {OUT} ({OUT.stat().st_size} bytes)")
