"""Que tính: bó chục và que lẻ.
spec:
  bo       : số bó 10 que (đã buộc)
  le       : số que lẻ
  buoc     : {"at": giây} — 10 que lẻ đầu tiên dồn lại và buộc thành 1 bó (dùng khi le >= 10)
  label    : true → dưới mỗi nhóm ghi "x chục" / "y đơn vị"
  count_at : giây bắt đầu đếm từng bó (bó sáng lần lượt, kèm số 10, 20, 30…)
  wrong_bo : true → một bó bị đếm là "1" (minh hoạ lỗi coi bó như một que, tô tím)
Mọi số que do code đếm: bó luôn 10 que.
"""
import math
try:
    from ._kit import *
except ImportError:
    from _kit import *

STICK = hx('#F4C04A'); STICK_E = hx('#C98A1E'); BAND = ACC

def stick(ctx, x, y, L, ang=0.0, a=1.0, w=13):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    rrect(ctx, -w / 2, -L / 2, w, L, w / 2); src(ctx, STICK, a); ctx.fill_preserve(); src(ctx, STICK_E, a); ctx.set_line_width(2.5); ctx.stroke()
    ctx.restore()

def bundle(ctx, cx, cy, L, a=1.0, glow=0.0, col_band=BAND, tight=1.0, z=1.0):
    if glow > 0:
        rrect(ctx, cx - 60 * z, cy - L / 2 - 16 * z, 120 * z, L + 32 * z, 26 * z); src(ctx, ACC_L, .45 * glow * a); ctx.fill()
    for i in range(10):
        off = (i - 4.5) * 9 * z * (0.75 + .25 * tight)
        stick(ctx, cx + off, cy, L, (i - 4.5) * .012 * (2 - tight), a, 13 * z)
    rrect(ctx, cx - 52 * z * (0.75 + .25 * tight), cy - 12 * z, 104 * z * (0.75 + .25 * tight), 24 * z, 8 * z)
    src(ctx, col_band, a * clamp(tight * 1.2 - .2)); ctx.fill()

def draw(ctx, spec, t, box):
    x, y, w, h = box
    a_ = A(spec)
    bo, le = spec.get('bo', 0), spec.get('le', 0)
    z = spec.get('co', 1.0) * min(1.6, max(.6, min(h * .62, 360) / 230))
    nmax = bo + 1 + le                                   # co lại nếu không đủ rộng
    need = (bo + 1) * 132 + 60 + max(le, 1) * 34
    z = min(z, (w - 20) / need) if need * z > w - 20 else z
    L = 230 * z
    gap_b, gap_l, sep = 132 * z, 34 * z, 60 * z
    buoc = (spec.get('buoc') or ('luc_buoc' in spec and {})) if le >= 10 else None
    if buoc is not None and buoc is not False and 'luc_buoc' in spec: buoc = buoc or {'at': spec['luc_buoc']}
    kb = eio(prog(t, tm(spec, 'buoc', 1.0), 1.2)) if buoc else 0.0
    def width(nb, nl): return nb * gap_b + (sep if nb and nl else 0) + nl * gap_l
    pre_w, fin_w = width(bo, le), width(bo + (1 if buoc else 0), le - (10 if buoc else 0))
    cy = y + h * .44
    def bpos(i, tot): return x + (w - tot) / 2 + i * gap_b + gap_b / 2
    def lpos(j, nb, nl, tot): return x + (w - tot) / 2 + nb * gap_b + (sep if nb else 0) + j * gap_l + gap_l / 2
    tot = lerp(pre_w, fin_w, kb)
    ca = tm(spec, 'dem', spec.get('count_at'))
    nb_show = bo + (1 if buoc and kb >= 1 else 0)
    for i in range(nb_show):
        bx = lerp(bpos(i, pre_w), bpos(i, fin_w), kb) if buoc else bpos(i, pre_w)
        g = pulse(t, ca + i * 0.8, 0.8) if ca is not None else 0
        bundle(ctx, bx, cy - 18 * g, L, a_, g, z=z)
        if ca is not None and t >= ca + i * .8 + .3:
            wrong = spec.get('wrong_bo') and i == 0
            text(ctx, '1' if wrong else str(10 * (i + 1)), bx, cy - L / 2 - 26 * z, 40 * z, HUH if wrong else ACC, a_)
    if buoc and kb < 1:
        tgt = bpos(bo, fin_w)
        for j in range(le):
            p0 = lpos(j, bo, le, pre_w)
            if j < 10: stick(ctx, lerp(p0, tgt + (j - 4.5) * 9 * z, kb), cy, L, 0, a_, 13 * z)
            else: stick(ctx, lerp(p0, lpos(j - 10, bo + 1, le - 10, fin_w), kb), cy, L, 0, a_, 13 * z)
        if kb > .7:
            rrect(ctx, tgt - 52 * z, cy - 12 * z, 104 * z, 24 * z, 8 * z); src(ctx, BAND, a_ * clamp((kb - .7) / .3)); ctx.fill()
        nb, nl = bo, le
    else:
        nb, nl = nb_show, le - (10 if buoc else 0)
        for j in range(nl): stick(ctx, lpos(j, nb, nl, fin_w if buoc else pre_w), cy, L, 0, a_, 13 * z)
    if spec.get('label') and (not buoc or kb >= 1):
        totw = fin_w if buoc else pre_w; ly = cy + L / 2 + 58 * z; x0 = x + (w - totw) / 2
        if nb: text(ctx, f'{nb} chục', x0 + nb * gap_b / 2, ly, 40 * z, ACC, a_)
        if nl: text(ctx, f'{nl} đơn vị', x0 + nb * gap_b + (sep if nb else 0) + nl * gap_l / 2, ly, 40 * z, BLUE, a_)
