# Usage: python scripts/gen_footer_logo.py assets/Playfair_Display/static/PlayfairDisplay-Bold.ttf
# (needs fonttools + uharfbuzz). Prints the viewBox, text path and stroke
# paths/transforms used by the footer logo in src/_includes/base.njk.
# Generates the footer logo SVG: "AJ Weeks" outlines (Playfair Display Bold)
# plus the three mark strokes, with per-stroke transforms that land each stroke
# on a thick diagonal: A's right leg, W's 1st and 3rd strokes.
import math, sys, uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

path = sys.argv[1]
f = TTFont(path); gs = f.getGlyphSet()
face = hb.Face(hb.Blob.from_file_path(path)); font = hb.Font(face)
buf = hb.Buffer(); buf.add_str("AJ Weeks"); buf.guess_segment_properties(); hb.shape(font, buf, {})

def r(v): return f"{v:.1f}".rstrip("0").rstrip(".")

pen = SVGPathPen(gs, ntos=r)
bp = BoundsPen(gs)
x = 0; offsets = {}
for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
    name = f.getGlyphName(info.codepoint)
    offsets.setdefault(name, x)
    if name != "space":
        gs[name].draw(TransformPen(pen, (1, 0, 0, -1, x, 0)))
        gs[name].draw(TransformPen(bp, (1, 0, 0, -1, x, 0)))
    x += pos.x_advance
xmin, ymin, xmax, ymax = bp.bounds
text_d = pen.getCommands()

CAP = 708
# Target parallelograms (font units, y up): top-left x at cap height,
# bottom-left x at baseline, width. Fitted to the stroke edges in the outline.
W = 150
targets = [
    (0 + 213, 0 + 480),               # A right leg
    (offsets["W"] + 34.5, offsets["W"] + 283),   # W stroke 1
    (offsets["W"] + 413, offsets["W"] + 646),    # W stroke 3
]
# Mark strokes (from favicon-lines.svg, y down): TL, TR, BL, BR.
mark = [
    ((11.81, 18.85), (17.43, 18.85), (20.33, 45.15), (26.41, 45.15)),
    ((24.35, 18.85), (30.58, 18.85), (32.18, 45.15), (37.47, 45.15)),
    ((38.52, 18.85), (44.33, 18.85), (46.93, 45.15), (52.19, 45.15)),
]
# Collapsed: mark scaled so its strokes are cap height, centred on the text.
k = CAP / (45.15 - 18.85)
cx = (xmin + xmax) / 2
mcx = (11.31 + 52.69) / 2
def place(p): return (cx + (p[0] - mcx) * k, -CAP + (p[1] - 18.85) * k)

strokes = []
for pts, (tl_x, bl_x) in zip(mark, targets):
    TL, TR, BL, BR = [place(p) for p in pts]
    d = f"M{r(TL[0])} {r(TL[1])}H{r(TR[0])}L{r(BR[0])} {r(BR[1])}H{r(BL[0])}Z"
    tTL = (tl_x, -CAP); tTR = (tl_x + W, -CAP); tBL = (bl_x, 0)
    a = (tTR[0] - tTL[0]) / (TR[0] - TL[0])
    dxs, dys = BL[0] - TL[0], BL[1] - TL[1]
    dxt, dyt = tBL[0] - tTL[0], tBL[1] - tTL[1]
    dd = dyt / dys
    c = (dxt - a * dxs) / dys
    tx = tTL[0] - (a * TL[0] + c * TL[1]); ty = tTL[1] - (dd * TL[1])
    skew = math.degrees(math.atan(c / dd))
    tf = f"translate({tx:.1f}px, {ty:.1f}px) skewX({skew:.3f}deg) scale({a:.4f}, {dd:.4f})"
    strokes.append((d, tf))

pad = 20
vb = (xmin - pad, ymin - pad, xmax - xmin + 2 * pad, ymax - ymin + 2 * pad)
print("VIEWBOX", " ".join(r(v) for v in vb))
print("EM_W", r(vb[2] / 1000), "EM_H", r(vb[3] / 1000))
print("TEXT", text_d)
for i, (d, tf) in enumerate(strokes):
    print(f"STROKE{i}", d)
    print(f"TF{i}", tf)
