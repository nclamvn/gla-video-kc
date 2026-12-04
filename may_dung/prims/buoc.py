"""Thẻ tóm tắt các bước: hộp nối bằng mũi tên."""
from lesson import *
from prims.bt import arrow

def draw(ctx, spec, t, box):
    x, y, w, h = box; steps = spec['cac_buoc']; a0 = spec.get('_a', 1)
    n = len(steps); size = spec.get('co', 52)
    gap = 110; bw = min(560, (w - gap * (n - 1)) / n)
    while max(tw(ctx, s, size) for s in steps) > bw - 120 and size > 26: size -= 2
    tot = n * bw + (n - 1) * gap; x0 = x + (w - tot) / 2; bh = size * 2.6; by = y + (h - bh) / 2
    for i, s in enumerate(steps):
        k = back(prog(t, i * spec.get('nhip', .7), .45)); a = a0 * clamp(k * 1.4)
        if a <= 0: continue
        bx = x0 + i * (bw + gap)
        card(ctx, bx, by, bw, bh, OK_L if i == n - 1 else WHITE, INK, 5, 30, a)
        ctx.arc(bx + 46, by + bh / 2, 26, 0, 6.2832); src(ctx, ACC, a); ctx.fill()
        text(ctx, str(i + 1), bx + 46, by + bh / 2 + 14, 36, WHITE, a)
        text(ctx, s, bx + 46 + (bw - 46) / 2 + 10, by + bh / 2 + size * .36, size, INK, a)
        if i < n - 1:
            ka = eo(prog(t, (i + 1) * spec.get('nhip', .7) - .2, .3))
            if ka > 0: arrow(ctx, bx + bw + 18, bx + bw + gap - 18, by + bh / 2, ACC, a0 * ka)

def WORDS(spec): return sum(len(s.split()) for s in spec['cac_buoc'])
