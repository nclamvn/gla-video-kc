"""Phép chia đặt tính (số chia một chữ số), cách viết của sách Việt Nam: số bị chia bên trái, số chia bên phải,
thương dưới số chia, số dư từng lượt viết dưới số bị chia rồi hạ chữ số tiếp theo.
spec:
  a (số bị chia), b (số chia 1 chữ số)
  at   : mốc giây cho từng lượt chia
  notes: true → ghi câu nhẩm từng lượt ("9 chia 3 được 3, viết 3; 3 nhân 3 bằng 9, 9 trừ 9 bằng 0")
"""
try:
    from ._kit import *
except ImportError:
    from _kit import *

def solve(a, b):
    ds = [int(c) for c in str(a)]; i = 0; cur = 0; out = []
    while i < len(ds):
        cur = cur * 10 + ds[i]; i += 1
        if cur < b and not out and i < len(ds): continue
        q = cur // b; r = cur - q * b
        out.append({'end': i - 1, 'cur': cur, 'q': q, 'r': r}); cur = r
    return out

def draw(ctx, spec, t, box):
    x, y, w, h = box; a_ = A(spec)
    va, Bv = spec['a'], spec['b']
    L = solve(va, Bv); ds = str(va); n = len(ds)
    cw = min(90, w * .4 / (n + 2)); size = cw * 1.1
    xl = x + w * .12; xbar = xl + cw * (n + .4)
    y0 = y + h * .2
    at = steps(spec, len(L), 1.0, 3.0)
    ctx_x = lambda i: xl + cw * (i + .5)
    for i, c in enumerate(ds): ctext(ctx, c, ctx_x(i), y0, size, INK, a_)
    line(ctx, xbar, y0 - size * .7, xbar, y0 + size * (1.5 * len(L) + .6), INK, 5, a_)
    ctext(ctx, Bv, xbar + cw * 1.0, y0, size, INK, a_)
    line(ctx, xbar, y0 + size * .6, xbar + cw * (len(L) + 1.6), y0 + size * .6, INK, 5, a_)
    for s, st in enumerate(L):
        if t < at[s]: break
        kq = back(prog(t, at[s] + .5, .35))
        ctx.save(); ctx.translate(xbar + cw * (.8 + s), y0 + size * 1.25); ctx.scale(kq, kq); ctext(ctx, st['q'], 0, 0, size, OK, a_); ctx.restore()
        kr = back(prog(t, at[s] + 1.4, .35))
        ry = y0 + size * 1.25 * (s + 1)
        rs = str(st['r'])
        nxt = ds[st['end'] + 1] if st['end'] + 1 < n else ''
        for j, ch in enumerate(rs[::-1]):
            ctext(ctx, ch, ctx_x(st['end'] - j), ry, size, INK, a_ * clamp(kr))
        if nxt:
            kn = eo(prog(t, at[s] + 2.0, .4))
            ctext(ctx, nxt, ctx_x(st['end'] + 1), lerp(y0, ry, kn), size, ACC, a_ * clamp(kn))
        if spec.get('notes') and t < (at[s + 1] if s + 1 < len(L) else 1e9):
            kk = clamp((t - at[s] - .2) / .3)
            nx = xbar + cw * (len(L) + 2.4)
            for j, ln in enumerate([f"{st['cur']} chia {Bv} được {st['q']}, viết {st['q']}",
                                    f"{st['q']} nhân {Bv} bằng {st['q'] * Bv}",
                                    f"{st['cur']} trừ {st['q'] * Bv} bằng {st['r']}"]):
                text(ctx, ln, nx, y0 + j * size * .62, size * .42, INK, a_ * kk, 'l')

def result(spec):
    q = ''.join(str(s['q']) for s in solve(spec['a'], spec['b'])); return int(q), spec['a'] % spec['b']
