"""Bánh tròn chia phần."""
import math
from lesson import *
from prims._mohinh import fills_for, label, counters, col

LECH = [0.40, 0.14, 0.30, 0.16]   # bánh cắt to nhỏ khác nhau

def _geom(spec, box):
    x, y, w, h = box
    top = 120 if spec.get('nhan') else 0
    r = min(w * .45, (h - top) * .42) * spec.get('co', 1.0)
    return x + w / 2, y + top + (h - top) / 2, r

def draw(ctx, spec, t, box):
    a = spec.get('_a', 1) * eo(prog(t, 0, .35))
    cx, cy, r = _geom(spec, box)
    sc = max(.01, back(prog(t, 0, .45)))
    n = int(spec.get('n', 4)); k = int(spec.get('cat', 1)); kc = eo(prog(t, spec.get('luc_cat', 1e9), 1.0)) if k > 1 else 0
    if spec.get('lech'):
        _lech(ctx, cx, cy, r * sc, spec, t, a); label(ctx, spec, t, cx, box[1] + 70); return
    if kc >= 1:
        sp = dict(spec); sp['to'] = int(spec.get('to', 0)) * k; sp['to2'] = int(spec.get('to2', 0)) * k
        fills = fills_for(sp, t, n * k); pie(ctx, cx, cy, r, n * k, [f if f is None else f for f in fills], a, 1, sc)
    else:
        fills = fills_for(spec, t, n); pie(ctx, cx, cy, r, n, fills, a, 1, sc, k if k > 1 else 0, kc)
    if spec.get('nua'):
        kh = eo(prog(t, spec.get('luc_nua', 0.6), .6))
        if kh > 0:
            ctx.set_dash([18, 12]); ctx.move_to(cx, cy - (r + 20) * kh); ctx.line_to(cx, cy + (r + 20) * kh)
            src(ctx, HUH, a); ctx.set_line_width(8); ctx.stroke(); ctx.set_dash([])
            ctx.arc(cx, cy, r + 32, -math.pi / 2, -math.pi / 2 + math.pi * kh); src(ctx, HUH, .9 * a); ctx.set_line_width(10); ctx.stroke()   # viền nửa bánh
    nn = n * (k if kc >= 1 else 1)
    pts = [(cx + r * .62 * math.cos(-math.pi / 2 + 2 * math.pi * (i + .5) / nn), cy + r * .62 * math.sin(-math.pi / 2 + 2 * math.pi * (i + .5) / nn)) for i in range(nn)]
    counters(ctx, spec, t, pts)
    label(ctx, spec, t, cx, box[1] + 70)

def _lech(ctx, cx, cy, r, spec, t, a):
    ctx.arc(cx + 10, cy + 14, r, 0, 2 * math.pi); src(ctx, INK, .12 * a); ctx.fill()
    ctx.arc(cx, cy, r, 0, 2 * math.pi); src(ctx, CAKE, a); ctx.fill()
    ang = -math.pi / 2
    for f in LECH:
        ctx.move_to(cx, cy); ctx.line_to(cx + r * math.cos(ang), cy + r * math.sin(ang)); ang += 2 * math.pi * f
    src(ctx, INK, a); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(cx, cy, r, 0, 2 * math.pi); src(ctx, CAKE_E, a); ctx.set_line_width(14); ctx.stroke()
    ctx.arc(cx, cy, r + 7, 0, 2 * math.pi); src(ctx, INK, a); ctx.set_line_width(5); ctx.stroke()

def WORDS(spec): return 1 if spec.get('nhan') else 0
