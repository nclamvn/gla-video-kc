"""Vườn rau nhìn từ trên: n luống dọc bằng nhau, luống được tô có cây cải."""
import math
from lesson import *
from prims._mohinh import fills_for, label, counters

DAT, DAT_E, CAI = hx('#C99A6B'), hx('#A87A4F'), hx('#3FA36B')

def draw(ctx, spec, t, box):
    a = spec.get('_a', 1) * eo(prog(t, 0, .35))
    x, y, w, h = box
    top = 120 if spec.get('nhan') else 0
    gw = w * .9 * spec.get('co', 1.0); gh = min(h - top - 20, gw * .62)
    gx = x + (w - gw) / 2; gy = y + top + (h - top - gh) / 2
    n = int(spec.get('n', 5)); k = int(spec.get('cat', 1)); kc = eo(prog(t, spec.get('luc_cat', 1e9), .9)) if k > 1 else 0
    nn = n * k if kc >= 1 else n
    sp = dict(spec); sp.setdefault('mau', 'xanh')
    if kc >= 1:
        for f in ('to', 'to2'): sp[f] = int(spec.get(f, 0)) * k
    fills = fills_for(sp, t, nn)
    rrect(ctx, gx + 8, gy + 10, gw, gh, 20); src(ctx, INK, .12 * a); ctx.fill()
    rrect(ctx, gx, gy, gw, gh, 20); src(ctx, hx('#BFE3A4'), a); ctx.fill()
    sw = gw / nn; pad = sw * .12
    for i in range(nn):
        lx = gx + i * sw + pad; lw = sw - 2 * pad
        rrect(ctx, lx, gy + 22, lw, gh - 44, 14); src(ctx, DAT, a); ctx.fill_preserve(); src(ctx, DAT_E, a); ctx.set_line_width(3); ctx.stroke()
        f = fills[i]
        if f is not None:
            rrect(ctx, lx, gy + 22, lw, gh - 44, 14); src(ctx, f[:3], a * f[3] * .35); ctx.fill()
            rows = max(3, int((gh - 60) / 52))
            for r in range(rows):
                cy = gy + 50 + r * (gh - 100) / (rows - 1)
                for dx in (-.22, .22) if lw > 70 else (0,):
                    ctx.arc(lx + lw / 2 + dx * lw, cy, min(16, lw * .18), 0, 2 * math.pi); src(ctx, CAI, a * f[3]); ctx.fill()
    if k > 1 and 0 < kc < 1:
        for i in range(n):
            for j in range(1, k):
                xx = gx + (i + j / k) * gw / n
                ctx.move_to(xx, gy + 10); ctx.line_to(xx, gy + 10 + (gh - 20) * kc)
        src(ctx, INK, a); ctx.set_line_width(4); ctx.set_dash([12, 9]); ctx.stroke(); ctx.set_dash([])
    if kc < 1 and k == 1 or kc >= 1:
        pass
    rrect(ctx, gx, gy, gw, gh, 20); src(ctx, INK, a); ctx.set_line_width(6); ctx.stroke()
    counters(ctx, spec, t, [(gx + (i + .5) * sw, gy + gh / 2) for i in range(nn)])
    label(ctx, spec, t, gx + gw / 2, y + 70)

def WORDS(spec): return 1 if spec.get('nhan') else 0
