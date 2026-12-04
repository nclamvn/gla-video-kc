"""Lưới ô vuông đơn vị (diện tích, cm²).
spec:
  cot, hang      : số cột, số hàng của lưới
  hinh           : [[c, r], …] các ô thuộc hình (mặc định: toàn bộ lưới); hoặc "chu_nhat": [c0, r0, so_cot, so_hang]
  dem            : {"at": giây, "step_s": 0.25} — đếm từng ô (số hiện trong ô)
  don_vi         : "cm²" — nhãn một ô ("1 cm²") ở góc
  ket_qua        : giây hiện dòng "= n cm²" (n do code đếm)
"""
try:
    from ._kit import *
except ImportError:
    from _kit import *

def cells(spec):
    if 'chu_nhat' in spec:
        c0, r0, nc, nr = spec['chu_nhat']; return [(c0 + i, r0 + j) for j in range(nr) for i in range(nc)]
    if 'hinh' in spec: return [tuple(p) for p in spec['hinh']]
    return [(i, j) for j in range(spec['hang']) for i in range(spec['cot'])]

def draw(ctx, spec, t, box):
    x, y, w, h = box; a_ = A(spec)
    nc, nr = spec['cot'], spec['hang']
    u = min((w - 20) / nc, (h - 90) / nr); gx = x + (w - u * nc) / 2; gy = y + 10
    S = cells(spec); dm = spec.get('dem') if ('dem' in spec or 'luc_dem' in spec) else None
    dm = {} if dm is None and ('dem' in spec or 'luc_dem' in spec) else dm
    for i, (c, r) in enumerate(S):
        k = 1.0
        if dm is not None: k = back(prog(t, tm(spec, 'dem', .5) + i * dm.get('step_s', .25), .3))
        src(ctx, ACC_L, a_ * (.4 + .6 * clamp(k))); ctx.rectangle(gx + c * u + 2, gy + r * u + 2, u - 4, u - 4); ctx.fill()
        if dm is not None and k > 0: ctext(ctx, i + 1, gx + c * u + u / 2, gy + r * u + u / 2, u * .38, INK, a_ * clamp(k))
    for i in range(nc + 1): line(ctx, gx + i * u, gy, gx + i * u, gy + nr * u, INK2, 2, a_ * .7, cap=0)
    for j in range(nr + 1): line(ctx, gx, gy + j * u, gx + nc * u, gy + j * u, INK2, 2, a_ * .7, cap=0)
    if spec.get('don_vi'):
        text(ctx, f"1 ô = 1 {spec['don_vi']}", x + w / 2, gy + nr * u + 50, 36, BLUE, a_)
    if tm(spec, 'ket_qua') is not None:
        kk = eo(prog(t, tm(spec, 'ket_qua'), .4))
        text(ctx, f"{len(S)} {spec.get('don_vi', 'ô')}", x + w / 2, gy + nr * u + 50, 44, ACC, a_ * kk)
