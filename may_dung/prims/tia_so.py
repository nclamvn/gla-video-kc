"""Tia số / trục số.
spec:
  start, end (số), step (khoảng giữa hai vạch, mặc định 1), label_every (ghi số mỗi mấy vạch, mặc định 1)
  k        : 0→1 tia hiện dần (mặc định theo t trong 0,8 s)
  marks    : [{"v": 30, "col": "acc|ok|huh|blue", "label": "30", "at": giây}] chấm đánh dấu
  hops     : [{"from": 20, "to": 30, "label": "+10", "at": giây}] cung nhảy
  hide_labels: [giá trị] ẩn số ở các vạch này (để hỏi "?")
  q        : [giá trị] vẽ dấu ? trên vạch
Hình học: vạch cách đều tuyệt đối (tick_x tính từ v), xem tick_xs().
"""
import math
try:
    from ._kit import *
except ImportError:
    from _kit import *

COLS = {'acc': ACC, 'ok': OK, 'huh': HUH, 'blue': BLUE, 'ink': INK}

def tick_xs(spec, box):
    x, y, w, h = box
    a, b, st = spec['start'], spec['end'], spec.get('step', 1)
    n = int(round((b - a) / st))
    x0, x1 = x + 40, x + w - 70
    return [(a + i * st, x0 + (x1 - x0) * i / n) for i in range(n + 1)], x0, x1

def vx(spec, box, v):
    ts, x0, x1 = tick_xs(spec, box)
    a, b = spec['start'], spec['end']
    return x0 + (x1 - x0) * (v - a) / (b - a)

def draw(ctx, spec, t, box):
    x, y, w, h = box
    ts, x0, x1 = tick_xs(spec, box)
    yl = y + h * .62
    k = spec.get('k', eo(prog(t, spec.get('luc_ve', 0), .8)))
    a_ = A(spec)
    size = spec.get('size', max(26, min(44, h * .2, (x1 - x0) / max(1, len(ts)) * .55)))
    le = spec.get('label_every', 1)
    # trục
    xe = lerp(x0 - 20, x1 + 50, k)
    line(ctx, x0 - 20, yl, xe, yl, INK, 6, a_)
    if k > .97: arrow_head(ctx, x1 + 50, yl, 0, 24, INK, 6, a_)
    hide = set(spec.get('hide_labels', [])); qs = set(spec.get('q', []))
    for i, (v, tx) in enumerate(ts):
        if tx > xe: break
        big = (i % le == 0)
        line(ctx, tx, yl - (18 if big else 11), tx, yl + (18 if big else 11), INK, 5 if big else 3, a_)
        if big and v not in hide:
            lab = int(v) if float(v).is_integer() else str(v).replace('.', ',')
            text(ctx, lab, tx, yl + 26 + size, size, INK, a_)
        if v in qs:
            text(ctx, '?', tx, yl + 26 + size, size * 1.1, HUH, a_)
    for hp in spec.get('hops', []):
        t0 = hp.get('at', 1.0); kk = eo(prog(t, t0, .7))
        xa, xb = vx(spec, box, hp['from']), vx(spec, box, hp['to'])
        hop(ctx, xa, xb, yl - 10, -min(h * .38, abs(xb - xa) * .45 + 30), kk, COLS.get(hp.get('col', 'acc'), ACC), a_, 6,
            hp.get('label'), size * .9)
    for mk in spec.get('marks', []):
        t0 = mk.get('at', 0.6); kk = back(prog(t, t0, .45))
        if kk <= 0: continue
        mx = vx(spec, box, mk['v']); c = COLS.get(mk.get('col', 'acc'), ACC)
        ctx.arc(mx, yl, 14 * kk, 0, 2 * math.pi); src(ctx, c, a_); ctx.fill_preserve(); src(ctx, INK, a_); ctx.set_line_width(4); ctx.stroke()
        if mk.get('label'):
            card(ctx, mx - 60, yl - 120, 120, 70, WHITE, c, 4, 20, a_ * clamp(kk), shadow=False)
            ctext(ctx, mk['label'], mx, yl - 85, 40, c, a_ * clamp(kk))
