"""Phần chung cho các mô hình phân số: màu, tô dần, nhãn phân số phía trên, đếm số."""
import math
from lesson import *

MAU = {'cam': ACC, 'xanh': OK, 'tim': HUH, 'vang': ACC_L, 'xanhnhat': OK_L}

def col(name, default=ACC):
    return MAU.get(name, default) if isinstance(name, str) else default

def fills_for(spec, t, n):
    """Danh sách (màu, alpha) cho n phần theo to / to2 / them, có hiện dần."""
    k_to = eo(prog(t, spec.get('luc_to', 0.25), .45))
    k_to2 = eo(prog(t, spec.get('luc_to2', spec.get('luc_to', 0.25)), .45))
    k_th = eo(prog(t, spec.get('luc_them', 1e9), .45))
    c1, c2 = col(spec.get('mau', 'cam')), col(spec.get('mau2', 'vang'), ACC_L)
    to, to2, th = int(spec.get('to', 0)), int(spec.get('to2', 0)), int(spec.get('them', 0))
    out = []
    for i in range(n):
        if i < to: out.append((*c1, k_to))
        elif i < to + to2: out.append((*c2, k_to2))
        elif i < to + to2 + th: out.append((*OK, k_th))
        else: out.append(None)
    return out

def label(ctx, spec, t, cx, y, size=88):
    s = spec.get('nhan')
    if not s: return
    a = eo(prog(t, spec.get('luc_nhan', 0.2), .4)) * spec.get('_a', 1)
    if '/' in str(s):
        n, d = str(s).split('/')
        c = col(spec.get('mau_nhan'), INK) if spec.get('mau_nhan') else INK
        frac(ctx, n, d, cx, y, size, c, a)
    else:
        text(ctx, str(s), cx, y + size * .35, size * .6, INK, a)

def counters(ctx, spec, t, pts, size=44):
    if not spec.get('dem'): return
    t0 = spec.get('luc_dem', 0.4); step = spec.get('nhip_dem', 0.45)
    upto = int(spec['dem']) if not isinstance(spec['dem'], bool) else len(pts)
    for i, (x, y) in enumerate(pts[:upto]):
        k = back(prog(t, t0 + i * step, .3))
        if k <= 0: continue
        ctx.arc(x, y, 30 * k, 0, 2 * math.pi); src(ctx, WHITE, spec.get('_a', 1)); ctx.fill_preserve()
        src(ctx, INK, spec.get('_a', 1)); ctx.set_line_width(3); ctx.stroke()
        text(ctx, str(i + 1), x, y + 15, size * k, INK, spec.get('_a', 1))
