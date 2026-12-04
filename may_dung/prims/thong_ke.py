"""Thống kê: bảng kiểm đếm, biểu đồ tranh, biểu đồ cột (ba primitive trong một module, chọn bằng spec["kieu"]).

kieu = "kiem_dem":
  rows: [{"ten": "Táo", "so": 7, "icon": "tao"}]; at: giây bắt đầu gạch; step_s: giây mỗi vạch
  Vạch nhóm 5 (4 vạch đứng + 1 vạch chéo); cột "Số" hiện khi gạch xong hàng.
kieu = "tranh":
  rows: [{"ten":..,"so":..}], icon, moi_hinh (mỗi hình ứng với mấy đơn vị, mặc định 1); at
kieu = "cot":
  cats: ["Táo","Cam",…], vals: [..], buoc (khoảng chia trục, mặc định 1), ymax, at (cột mọc dần), don_vi
  doc: {"i": 2, "at": giây, "sai": false} — kẻ vạch đứt từ đỉnh cột i sang trục; sai=true đọc theo số vạch (lỗi coi mỗi vạch là 1)
  hl: chỉ số cột tô cam; ten_truc_y
Chiều cao cột = val / ymax * chiều cao trục (xem bar_h()).
"""
import math
try:
    from ._kit import *
except ImportError:
    from _kit import *

def bar_geom(spec, box):
    x, y, w, h = box
    vals = spec['vals']; st = spec.get('buoc', 1)
    ymax = spec.get('ymax') or (math.ceil(max(vals) / st) * st)
    left, bottom, top = x + 110, y + h - 80, y + 60
    return ymax, st, left, bottom, top, (x + w - 30 - left) / len(vals)

def bar_h(spec, box, v):
    ymax, st, left, bottom, top, bw = bar_geom(spec, box); return (bottom - top) * v / ymax

def tally(ctx, x, y, n, k, h=64, gap=18, a=1.0):
    lw = max(5, gap * .32)
    drawn = n * k; xs = x
    for g in range((n + 4) // 5):
        for i in range(5):
            idx = g * 5 + i
            if idx >= n or idx >= drawn: return
            u = clamp(drawn - idx)
            if i < 4:
                line(ctx, xs + i * gap, y, xs + i * gap, y - h * u, INK, lw, a)
            else:
                line(ctx, xs - gap * .5, y - h * .15, lerp(xs - gap * .5, xs + 3.5 * gap, u), lerp(y - h * .15, y - h * .85, u), ACC, lw, a)
        xs += 5 * gap + gap * 1.4

def draw(ctx, spec, t, box):
    x, y, w, h = box; a_ = A(spec); kd = spec.get('kieu', 'cot')
    if kd == 'kiem_dem':
        rows = spec['rows']; rh = min(150, (h - 90) / len(rows)); c1, c2 = w * .28, w * .57; fs = min(46, rh * .36)
        card(ctx, x, y, w, 80 + rh * len(rows), WHITE, INK, 5, 22, a_)
        for j, (lab, xx) in enumerate([('Loại', x + c1 / 2), ('Kiểm đếm', x + c1 + c2 / 2), ('Số', x + c1 + c2 + (w - c1 - c2) / 2)]):
            ctext(ctx, lab, xx, y + 42, fs, INK, a_)
        line(ctx, x, y + 80, x + w, y + 80, INK, 4, a_); line(ctx, x + c1, y + 8, x + c1, y + 80 + rh * len(rows) - 8, INK, 3, a_ * .5)
        line(ctx, x + c1 + c2, y + 8, x + c1 + c2, y + 80 + rh * len(rows) - 8, INK, 3, a_ * .5)
        t0 = spec.get('luc_ve', spec.get('at', .5)); ss = spec.get('step_s', .25)
        for i, r in enumerate(rows):
            ry = y + 80 + rh * i
            if r.get('icon'): icon(ctx, r['icon'], x + 50, ry + rh / 2, rh * .6, a_)
            text(ctx, r['ten'], x + (95 if r.get('icon') else c1 / 2), ry + rh / 2 + fs * .35, fs, INK, a_, 'l' if r.get('icon') else 'c')
            k = clamp((t - t0) / (ss * r['so'])) if r['so'] else 1
            tally(ctx, x + c1 + 44, ry + rh / 2 + rh * .3, r['so'], k, rh * .6, rh * .17, a_)
            if k >= 1: ctext(ctx, r['so'], x + c1 + c2 + (w - c1 - c2) / 2, ry + rh / 2, fs * 1.25, ACC, a_ * eo(prog(t, t0 + ss * r['so'], .3)))
            t0 += ss * r['so'] + .4
            if i: line(ctx, x + 10, ry, x + w - 10, ry, INK, 2, a_ * .25)
        return
    if kd == 'tranh':
        rows = spec['rows']; rh = min(120, (h - 40) / len(rows)); per = spec.get('moi_hinh', 1)
        t0 = spec.get('luc_ve', spec.get('at', .4))
        for i, r in enumerate(rows):
            ry = y + 20 + rh * i
            text(ctx, r['ten'], x + 170, ry + rh / 2 + 14, 38, INK, a_, 'r')
            n = math.ceil(r['so'] / per)
            for j in range(n):
                kk = back(prog(t, t0 + j * .15, .3))
                if kk > 0: icon(ctx, spec.get('icon', 'tao'), x + 240 + j * rh * .95, ry + rh / 2, rh * .8 * kk, a_)
            t0 += n * .15 + .2
            line(ctx, x + 200, ry + rh, x + w, ry + rh, INK, 2, a_ * .25)
        if per != 1:
            icon(ctx, spec.get('icon', 'tao'), x + w - 260, y + h - 20, 50, a_); text(ctx, f'= {per}', x + w - 220, y + h - 6, 36, INK, a_, 'l')
        return
    # ---- biểu đồ cột ----
    vals = spec['vals']; cats = spec['cats']
    ymax, st, left, bottom, top, bw = bar_geom(spec, box)
    line(ctx, left, bottom, x + w - 20, bottom, INK, 5, a_); line(ctx, left, bottom, left, top - 30, INK, 5, a_)
    arrow_head(ctx, left, top - 34, -math.pi / 2, 20, INK, 5, a_)
    nt = int(round(ymax / st))
    for i in range(nt + 1):
        yy = bottom - (bottom - top) * i / nt
        if i: line(ctx, left, yy, x + w - 20, yy, INK2, 2, a_ * .35, dash=[6, 8])
        line(ctx, left - 12, yy, left, yy, INK, 4, a_)
        text(ctx, int(i * st) if float(i * st).is_integer() else i * st, left - 22, yy + 13, 36, INK, a_, 'r')
    if spec.get('ten_truc_y'): text(ctx, spec['ten_truc_y'], left - 10, top - 46, 30, INK2, a_, 'l')
    t0 = spec.get('luc_ve', spec.get('at', .4)); hl = spec.get('hl')
    for i, (c, v) in enumerate(zip(cats, vals)):
        k = eo(prog(t, t0 + i * .35, .7))
        bh = (bottom - top) * v / ymax * k; bx = left + bw * i + bw * .2
        col = ACC if hl == i else [BLUE, OK, YEL, hx('#E86FA0')][i % 4]
        rrect(ctx, bx, bottom - bh, bw * .6, bh + 8, 10); src(ctx, col, a_); ctx.fill_preserve(); src(ctx, INK, a_); ctx.set_line_width(4); ctx.stroke()
        line(ctx, left, bottom, x + w - 20, bottom, INK, 5, a_)
        text(ctx, c, bx + bw * .3, bottom + 48, min(40, bw * .3), INK, a_)
    dc = spec.get('doc')
    if dc:
        i = dc['i']; kk = eo(prog(t, tm(spec, 'doc', 2), .7)); v = vals[i]
        bx = left + bw * i + bw * .2; yy = bottom - (bottom - top) * v / ymax
        line(ctx, bx, yy, lerp(bx, left, kk), yy, HUH if dc.get('sai') else ACC, 4, a_, dash=[10, 8])
        if kk >= 1:
            shown = round(v / st) if dc.get('sai') else v
            lab = int(shown) if float(shown).is_integer() else shown
            card(ctx, bx + bw * .3 - 70, yy - 92, 140, 66, WHITE, HUH if dc.get('sai') else ACC, 4, 20, a_, False)
            ctext(ctx, f"{lab}" + (f" {spec['don_vi']}" if spec.get('don_vi') and not dc.get('sai') else ''), bx + bw * .3, yy - 59, 38,
                  HUH if dc.get('sai') else ACC, a_)
