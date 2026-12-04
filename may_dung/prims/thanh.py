"""Thanh kẹo ngang chia phần; dai < 1 để so độ dài hai thanh."""
from lesson import *
from prims._mohinh import fills_for, label, counters

KEO, KEO_E = hx('#F1C98A'), hx('#C98F45')

def draw(ctx, spec, t, box):
    a = spec.get('_a', 1) * eo(prog(t, 0, .35))
    x, y, w, h = box
    top = 120 if (spec.get('nhan') and not spec.get('nhan_trai')) else 0
    bw = w * .92 * spec.get('dai', 1.0) * spec.get('co', 1.0); bh = min(130, (h - top) * .55) * spec.get('co', 1.0)
    bx = x + (w - w * .92 * spec.get('co', 1.0)) / 2 if spec.get('trai_thang', True) else x + (w - bw) / 2
    by = y + top + (h - top - bh) / 2
    grow = eo(prog(t, 0, .45)); bw_g = bw * max(.02, grow)
    n = int(spec.get('n', 4)); k = int(spec.get('cat', 1)); kc = eo(prog(t, spec.get('luc_cat', 1e9), .9)) if k > 1 else 0
    nn = n * k if kc >= 1 else n
    sp = dict(spec)
    if kc >= 1:
        for f in ('to', 'to2'): sp[f] = int(spec.get(f, 0)) * k
    fills = fills_for(sp, t, nn)
    rrect(ctx, bx + 8, by + 10, bw_g, bh, 22); src(ctx, INK, .12 * a); ctx.fill()
    rrect(ctx, bx, by, bw_g, bh, 22); src(ctx, KEO, a); ctx.fill()
    ctx.save(); rrect(ctx, bx, by, bw_g, bh, 22); ctx.clip()
    sw = bw / nn
    for i, f in enumerate(fills):
        if f is None: continue
        ctx.rectangle(bx + i * sw, by, sw, bh); src(ctx, f[:3], a * f[3]); ctx.fill()
    ctx.restore()
    for i in range(1, n):
        xx = bx + i * bw / n
        if xx < bx + bw_g: ctx.move_to(xx, by); ctx.line_to(xx, by + bh)
    src(ctx, INK, a); ctx.set_line_width(5); ctx.stroke()
    if k > 1 and 0 < kc:
        for i in range(n):
            for j in range(1, k):
                xx = bx + (i + j / k) * bw / n
                ctx.move_to(xx, by + bh * (1 - kc) / 2); ctx.line_to(xx, by + bh - bh * (1 - kc) / 2)
        src(ctx, INK, a); ctx.set_line_width(4); ctx.set_dash([12, 9]); ctx.stroke(); ctx.set_dash([])
    rrect(ctx, bx, by, bw_g, bh, 22); src(ctx, INK, a); ctx.set_line_width(6); ctx.stroke()
    counters(ctx, spec, t, [(bx + (i + .5) * sw, by + bh / 2) for i in range(nn)])
    label(ctx, spec, t, bx + bw / 2 if not spec.get('nhan_trai') else bx - 90, y + 70 if not spec.get('nhan_trai') else by + bh / 2)

def WORDS(spec): return 1 if spec.get('nhan') else 0
