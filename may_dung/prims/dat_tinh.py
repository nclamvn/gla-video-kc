"""Đặt tính rồi tính theo cột dọc (cộng / trừ, có nhớ).
spec:
  a, b    : hai số tự nhiên;  op: "+" | "-"
  at      : mốc giây cho từng cột (từ hàng đơn vị sang trái); thiếu thì 2,2 s mỗi cột bắt đầu ở 1,0 s
  layout_at: giây hiện đề (mặc định 0)
  wrong   : None | "quen_nho" (cộng/trừ không nhớ) | "viet_ca_hai" (viết cả hai chữ số tổng một cột) | "lech_hang" (đặt số thứ hai lệch trái 1 hàng)
  notes   : true → bên phải ghi câu nhẩm của cột đang làm ("6 cộng 8 bằng 14, viết 4 nhớ 1")
  check   : giây hiện dấu tích ở kết quả (khi đúng)
Mọi chữ số kết quả, số nhớ do code tính; các chữ số cùng hàng thẳng cột tuyệt đối (xem layout()).
"""
try:
    from ._kit import *
except ImportError:
    from _kit import *

def digits(n): return [int(c) for c in str(n)]

def solve(a, b, op, wrong=None):
    """trả về (res_digits theo cột từ phải, carries[i] = nhớ đưa vào cột i, notes[i])"""
    da, db = digits(a)[::-1], digits(b)[::-1]
    n = max(len(da), len(db)); res = []; car = [0] * (n + 2); notes = []
    for i in range(n):
        x = da[i] if i < len(da) else 0; y = db[i] if i < len(db) else 0
        if op == '+':
            c = car[i] if wrong != 'quen_nho' else 0
            s = x + y + c
            if wrong == 'viet_ca_hai':
                res.append(str(s)); notes.append(f'{x} cộng {y} bằng {s}, viết {s}'); continue
            res.append(str(s % 10))
            if s >= 10 and wrong != 'quen_nho': car[i + 1] = 1
            if c: notes.append(f'{x} cộng {y} bằng {x + y}, thêm 1 bằng {s}' + (f', viết {s % 10} nhớ 1' if s >= 10 else f', viết {s}'))
            else: notes.append(f'{x} cộng {y} bằng {s}' + (f', viết {s % 10} nhớ 1' if s >= 10 and wrong != 'quen_nho' else (f', viết {s % 10}' if s >= 10 else f', viết {s}')))
        else:
            c = car[i] if wrong != 'quen_nho' else 0
            yy = y + c
            if wrong == 'quen_nho' and x < y:
                res.append(str(y - x)); notes.append(f'{y} trừ {x} bằng {y - x}'); continue
            if x < yy:
                res.append(str(x + 10 - yy)); car[i + 1] = 1
                notes.append(f'{x} không trừ được {yy}, lấy {x + 10} trừ {yy} bằng {x + 10 - yy}, viết {x + 10 - yy} nhớ 1')
            else:
                res.append(str(x - yy)); notes.append(f'{x} trừ {yy} bằng {x - yy}, viết {x - yy}')
    if op == '+' and car[n] and wrong != 'quen_nho':
        res.append('1'); notes.append('hạ 1')
    while op == '-' and len(res) > 1 and res[-1] == '0': res.pop(); notes.pop()
    return res, car, notes

def layout(spec, box):
    a, b = spec['a'], spec['b']
    n = max(len(str(a)), len(str(b))) + 1
    x, y, w, h = box
    cw = min(120, w * (.5 if spec.get('notes') else .8) / (n + 1)); size = cw * 1.05
    xr = x + w * (.42 if spec.get('notes') else .78)              # mép phải cột đơn vị
    colx = lambda i: xr - cw * (i + .5)                             # tâm cột i (0 = đơn vị)
    rows = [y + h * .22, y + h * .22 + size * 1.25, y + h * .22 + size * 2.75]
    return cw, size, xr, colx, rows

def draw(ctx, spec, t, box):
    x, y, w, h = box; a_ = A(spec)
    va, vb, op = spec['a'], spec['b'], spec.get('op', '+')
    wrong = spec.get('wrong')
    res, car, notes = solve(va, vb, op, wrong)
    cw, size, xr, colx, rows = layout(spec, box)
    k0 = eo(prog(t, spec.get('luc_de', spec.get('layout_at', 0)), .6))
    da, db = digits(va)[::-1], digits(vb)[::-1]
    shift = 1 if wrong == 'lech_hang' else 0
    nsteps = len(res)
    at = steps(spec, nsteps, 1.0, 2.2)
    cur = max([i for i in range(nsteps) if t >= at[i]], default=-1)
    # dải cột đang làm
    if 0 <= cur < nsteps and t < at[cur] + 2.0:
        kk = clamp((t - at[cur]) / .3) * clamp((at[cur] + 2.0 - t) / .3)
        rrect(ctx, colx(cur) - cw * .48, rows[0] - size * .95, cw * .96, rows[2] - rows[0] + size * 1.2, 18)
        src(ctx, ACC_L, .35 * kk * a_); ctx.fill()
    for i, d in enumerate(da): ctext(ctx, d, colx(i), rows[0] - size * .35, size, INK, a_ * k0)
    for i, d in enumerate(db):
        ctext(ctx, d, colx(i + shift), rows[1] - size * .35, size, HUH if shift else INK, a_ * k0)
    ctext(ctx, '+' if op == '+' else '−', colx(max(len(da), len(db) + shift)) - cw * .2, rows[0] + size * .4, size, INK, a_ * k0)
    nw = max(len(da), len(db) + shift, len(''.join(res)))
    line(ctx, colx(nw - 1) - cw * .5 - cw * .3, rows[1] + size * .25, xr + cw * .1, rows[1] + size * .25, INK, 6, a_ * k0)
    # số nhớ (nhỏ, cam, trên cột kế)
    for i in range(1, nsteps + 1):
        if car[i] and i - 1 <= cur and i < len(da) + 1 and not (op == '+' and i >= max(len(da), len(db))):
            kk = back(prog(t, at[i - 1] + .9, .35))
            if op == '+':
                ctext(ctx, '1', colx(i), rows[0] - size * 1.12, size * .46, ACC, a_ * clamp(kk))
            else:
                ctext(ctx, '1', colx(i) - cw * .36, rows[1] - size * .78, size * .42, ACC, a_ * clamp(kk))
    # kết quả: mỗi bước viết chữ số của cột đó (viết cả hai: chuỗi 2 chữ số tràn sang trái)
    xcur = 0
    for i, s in enumerate(res):
        if i > cur: break
        kk = back(prog(t, at[i] + .5, .4))
        bad = wrong in ('viet_ca_hai', 'quen_nho', 'lech_hang') and spec.get('tint_wrong', True)
        for j, ch in enumerate(reversed(s)):
            ctx.save(); cx = colx(xcur + j); cy = rows[2] - size * .35
            ctx.translate(cx, cy); ctx.scale(kk, kk); ctext(ctx, ch, 0, 0, size, HUH if bad else OK, a_); ctx.restore()
        xcur += len(s)
    if spec.get('notes') and 0 <= cur < len(notes) and t < at[cur] + 2.1:
        kk = clamp((t - at[cur] - .2) / .3) * clamp((at[cur] + 2.1 - t) / .3)
        nx = xr + cw * .9
        words = notes[cur].split(', ')
        for j, ln in enumerate(words):
            text(ctx, ln, nx, rows[0] - size * .2 + j * size * .62, size * .42, INK, a_ * kk, 'l')
    ck = tm(spec, 'check')
    if ck is not None and not wrong:
        check(ctx, xr + cw * .9, rows[2] - size * .35, size * .9, eo(prog(t, ck, .5)), OK, a_)

def result(spec):
    res, _, _ = solve(spec['a'], spec['b'], spec.get('op', '+'), spec.get('wrong'))
    return ''.join(reversed(res))
