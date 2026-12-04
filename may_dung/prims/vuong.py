"""Bánh chưng vuông nhìn từ trên: lưới hàng × cột theo n, viền lá dong, lạt buộc.
Tô theo cột từ trái sang (để n/2 phần tô trùng nửa trái). Khoá như banh: n, to, to2, them, mau, nhan, dem, nua."""
import math
from lesson import *
from prims._mohinh import fills_for, label, counters

LA, LA_E, NEP = hx('#5FAF6E'), hx('#3E8A4E'), hx('#F7EFD6')
GRID = {2: (1, 2), 3: (1, 3), 4: (2, 2), 6: (2, 3), 8: (2, 4), 9: (3, 3), 10: (2, 5), 12: (3, 4), 16: (4, 4)}

def draw(ctx, spec, t, box):
    a = spec.get('_a', 1) * eo(prog(t, 0, .35))
    x, y, w, h = box
    top = 120 if spec.get('nhan') else 0
    n = int(spec.get('n', 4)); rows, cols = GRID.get(n, (1, n))
    cell = min(w * .8 / cols, (h - top) * .8 / rows, 230) * spec.get('co', 1.0)
    cw, ch = cell * cols, cell * rows
    sc = max(.02, back(prog(t, 0, .45)))
    cx, cy = x + w / 2, y + top + (h - top) / 2
    cw *= sc; ch *= sc; gx, gy = cx - cw / 2, cy - ch / 2
    rrect(ctx, gx - 8 + 10, gy - 8 + 12, cw + 16, ch + 16, 18); src(ctx, INK, .12 * a); ctx.fill()
    rrect(ctx, gx - 14, gy - 14, cw + 28, ch + 28, 20); src(ctx, LA, a); ctx.fill_preserve(); src(ctx, LA_E, a); ctx.set_line_width(4); ctx.stroke()
    rrect(ctx, gx, gy, cw, ch, 10); src(ctx, NEP, a); ctx.fill()
    fills = fills_for(spec, t, n)
    sw, sh = cw / cols, ch / rows
    order = [(r, c) for c in range(cols) for r in range(rows)]
    for i, (r, c) in enumerate(order):
        f = fills[i]
        if f is None: continue
        ctx.rectangle(gx + c * sw, gy + r * sh, sw, sh); src(ctx, f[:3], a * f[3]); ctx.fill()
    for c in range(1, cols): ctx.move_to(gx + c * sw, gy); ctx.line_to(gx + c * sw, gy + ch)
    for r in range(1, rows): ctx.move_to(gx, gy + r * sh); ctx.line_to(gx + cw, gy + r * sh)
    src(ctx, INK, a); ctx.set_line_width(5); ctx.stroke()
    rrect(ctx, gx, gy, cw, ch, 10); src(ctx, INK, a); ctx.set_line_width(6); ctx.stroke()
    if spec.get('nua'):
        kh = eo(prog(t, spec.get('luc_nua', .6), .6))
        if kh > 0:
            ctx.set_dash([18, 12]); ctx.move_to(cx, cy - (ch / 2 + 30) * kh); ctx.line_to(cx, cy + (ch / 2 + 30) * kh)
            src(ctx, HUH, a); ctx.set_line_width(8); ctx.stroke(); ctx.set_dash([])
    counters(ctx, spec, t, [(gx + (c + .5) * sw, gy + (r + .5) * sh) for r, c in order])
    label(ctx, spec, t, cx, y + 70)

def WORDS(spec): return 1 if spec.get('nhan') else 0
