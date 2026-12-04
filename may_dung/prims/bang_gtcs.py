"""Bảng giá trị chữ số (hàng).
spec:
  cols   : ["Trăm","Chục","Đơn vị"] (mặc định theo số chữ số)
  rows   : [[4, 5, 6]] hoặc ["456"] — mỗi hàng một số; ô None để trống, "?" để hỏi
  at     : mốc giây hiện từng ô (theo hàng, từ trái sang phải)
  highlight : chỉ số cột tô sáng
  wrong  : [[hàng, cột]] ô tô tím (minh hoạ đặt sai hàng)
"""
try:
    from ._kit import *
except ImportError:
    from _kit import *

HEAD = {1: ['Đơn vị'], 2: ['Chục', 'Đơn vị'], 3: ['Trăm', 'Chục', 'Đơn vị'], 4: ['Nghìn', 'Trăm', 'Chục', 'Đơn vị'],
        5: ['Chục nghìn', 'Nghìn', 'Trăm', 'Chục', 'Đơn vị']}

def draw(ctx, spec, t, box):
    x, y, w, h = box; a_ = A(spec)
    rows = [list(r) if not isinstance(r, str) else [int(c) if c.isdigit() else c for c in r] for r in spec.get('rows', [])]
    n = max([len(r) for r in rows] + [len(spec.get('cols', []))] or [3])
    cols = spec.get('cols') or HEAD[n]
    nr = max(1, len(rows))
    cw = w / n; rh = min(130, (h - 90) / nr); hh = 84
    card(ctx, x, y, w, hh + rh * nr, WHITE, INK, 5, 22, a_)
    hl = spec.get('highlight')
    for j, c in enumerate(cols):
        if hl == j:
            src(ctx, ACC_L, .5 * a_); ctx.rectangle(x + j * cw, y + 3, cw, hh + rh * nr - 6); ctx.fill()
        text(ctx, c, x + j * cw + cw / 2, y + 56, min(38, cw * .2), INK, a_)
        if j: line(ctx, x + j * cw, y + 6, x + j * cw, y + hh + rh * nr - 6, INK, 3, a_ * .5)
    line(ctx, x, y + hh, x + w, y + hh, INK, 4, a_)
    at = spec.get('at'); idx = 0
    wrong = {tuple(p) for p in spec.get('wrong', [])}
    for i, r in enumerate(rows):
        r = [None] * (n - len(r)) + r
        for j, v in enumerate(r):
            if v is None: continue
            t0 = at[idx] if at and idx < len(at) else (at[-1] + .5 * (idx - len(at) + 1) if at else 0.3 + idx * .35)
            idx += 1
            k = back(prog(t, t0, .4))
            if k <= 0: continue
            col = HUH if (i, j) in wrong else (HUH if v == '?' else INK)
            ctx.save(); cx, cy = x + j * cw + cw / 2, y + hh + rh * i + rh / 2
            ctx.translate(cx, cy); ctx.scale(k, k); ctext(ctx, str(v), 0, 0, min(72, rh * .62), col, a_); ctx.restore()
