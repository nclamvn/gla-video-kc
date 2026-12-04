"""Khối trăm – chục – đơn vị (mô hình cơ số 10).
spec:
  tram, chuc, dv : số tấm trăm, thanh chục, khối lẻ
  cols    : true → chia 3 cột có nhãn Trăm / Chục / Đơn vị
  doi_hang: {"at": giây, "tu": "dv"} (hoặc luc_doi_hang) — 10 khối của cột "tu" dồn lại thành 1 khối cột trên (đổi 10 lấy 1)
  them    : {"tram":..,"chuc":..,"dv":.., "at": giây} — nhóm thêm vào (phép cộng), hiện màu khác rồi nhập
  highlight: "tram"|"chuc"|"dv"
Đơn vị cạnh khối u tính từ box; thanh chục = 10u, tấm trăm = 10u x 10u, số ô đúng 10 / 100.
"""
import math
try:
    from ._kit import *
except ImportError:
    from _kit import *

C_T, C_C, C_D = hx('#7FC8A9'), hx('#6FA8DC'), hx('#FFB36B')
C_ADD = hx('#F7A1B8')          # nhóm thêm vào (số hạng thứ hai)
EDGE = INK

def unit(ctx, x, y, u, c, a=1.0):
    rrect(ctx, x, y, u, u, u * .18); src(ctx, c, a); ctx.fill_preserve(); src(ctx, EDGE, a); ctx.set_line_width(max(1.5, u * .1)); ctx.stroke()

def rod(ctx, x, y, u, c, a=1.0, vertical=True):
    W_, H_ = (u, 10 * u) if vertical else (10 * u, u)
    rrect(ctx, x, y, W_, H_, u * .2); src(ctx, c, a); ctx.fill_preserve(); src(ctx, EDGE, a); ctx.set_line_width(max(1.5, u * .12)); ctx.stroke()
    for i in range(1, 10):
        if vertical: line(ctx, x, y + i * u, x + u, y + i * u, EDGE, max(1, u * .06), a * .6)
        else: line(ctx, x + i * u, y, x + i * u, y + u, EDGE, max(1, u * .06), a * .6)

def flat(ctx, x, y, u, c, a=1.0):
    rrect(ctx, x, y, 10 * u, 10 * u, u * .3); src(ctx, c, a); ctx.fill_preserve(); src(ctx, EDGE, a); ctx.set_line_width(max(1.5, u * .14)); ctx.stroke()
    for i in range(1, 10):
        line(ctx, x + i * u, y, x + i * u, y + 10 * u, EDGE, max(1, u * .05), a * .5)
        line(ctx, x, y + i * u, x + 10 * u, y + i * u, EDGE, max(1, u * .05), a * .5)

def draw(ctx, spec, t, box):
    x, y, w, h = box
    a_ = A(spec)
    T, Cc, D = spec.get('tram', 0), spec.get('chuc', 0), spec.get('dv', 0)
    th = spec.get('them') or {}
    kt = eo(prog(t, tm(spec, 'them', 0), .8)) if th else 0
    T2, C2, D2 = th.get('tram', 0), th.get('chuc', 0), th.get('dv', 0)
    doi = spec.get('doi_hang')
    kd = eio(prog(t, tm(spec, 'doi_hang', 1.0), 1.4)) if doi else 0
    u = spec.get('u') or min((h - 90) / 11.5, w / 36)
    cols = spec.get('cols', True)
    cw = w / 3
    hl = spec.get('highlight')
    top = y + (80 if cols else 10)
    if cols:
        for i, (nm, key, c) in enumerate([('Trăm', 'tram', C_T), ('Chục', 'chuc', C_C), ('Đơn vị', 'dv', C_D)]):
            cx = x + cw * i
            g = 1.0 if hl == key else 0.0
            rrect(ctx, cx + 8, y, cw - 16, h, 26); src(ctx, c, (.16 + .2 * g) * a_); ctx.fill()
            text(ctx, nm, cx + cw / 2, y + 54, 40, INK, a_)
    # trăm: tấm 10x10 xếp chồng lệch
    for i in range(T + T2):
        c = C_T if i < T else C_ADD
        aa = a_ if i < T else a_ * kt
        off = min(.9 * u, (cw - 26 - 10 * u) / max(1, T + T2 - 1))
        flat(ctx, x + cw / 2 - 5 * u + i * off - (T + T2 - 1) * off / 2, top + 10 + i * off, u, c, aa)
    # chục: thanh dọc
    nC = Cc + C2
    extra_c = 1 if (doi and doi.get('tu', 'dv') == 'dv' and (D + D2) >= 10) else 0   # chừa chỗ cho thanh mới ngay từ đầu
    tot_c = nC + extra_c
    step_c = min(1.6 * u, (cw - 30) / max(1, tot_c))
    for i in range(nC):
        c = C_C if i < Cc else C_ADD
        aa = a_ if i < Cc else a_ * kt
        rod(ctx, x + cw + cw / 2 - tot_c * step_c / 2 + i * step_c, top + 10, u, c, aa)
    # đơn vị: lưới 2 cột x 5 hàng mỗi cụm (dễ đếm theo 10)
    nD = D + D2
    def dpos(j):
        grp, r = divmod(j, 10); col, row = divmod(r, 5)
        return (x + 2 * cw + 30 + grp * 3.2 * u + col * 1.25 * u, top + 10 + row * 1.25 * u + (grp // 4) * 7 * u)
    if doi and doi.get('tu', 'dv') == 'dv' and nD >= 10:
        # 10 khối đầu bay sang cột chục, xếp thành thanh
        tx = x + cw + cw / 2 - tot_c * step_c / 2 + nC * step_c
        for j in range(nD):
            px, py = dpos(j)
            c = C_D if j < D else C_ADD
            aa = a_ if j < D else a_ * kt
            if j < 10 and kd > 0:
                gx, gy = lerp(px, tx, kd), lerp(py, top + 10 + j * u, kd)
                if kd < 1: unit(ctx, gx, gy, u, c, aa)
            else:
                jj = j - (10 if kd >= 1 else 0)
                px, py = dpos(jj) if kd >= 1 else (px, py)
                unit(ctx, px, py, u, c, aa)
        if kd >= 1:
            rod(ctx, tx, top + 10, u, C_C, a_)
            if spec.get('doi_label', True):
                text(ctx, '10 đơn vị = 1 chục', x + cw * 1.5 + cw * .5, y + h - 24, 34, ACC, a_)
    else:
        for j in range(nD):
            px, py = dpos(j)
            unit(ctx, px, py, u, C_D if j < D else C_ADD, a_ if j < D else a_ * kt)
