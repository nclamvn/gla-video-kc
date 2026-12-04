"""Bảng nhân / bảng chia: thẻ lật và nhóm vật.
spec:
  kieu  : "the" (mặc định, cột thẻ lật) | "nhom" (các nhóm vật bằng nhau)
  -- the --
  n (thừa số thứ nhất, ví dụ 5), tu_so=1, den_so=10 (không dùng 'den': engine dành cho lúc biến mất), phep: "×" | ":"
  lat  : {"at": giây, "step_s": 0.5} — lật lần lượt từng thẻ để hiện kết quả
  an   : [thừa số] thẻ úp (hỏi);  hl: [thừa số] tô cam;  sai: {thừa số: kết quả sai} tô tím
  -- nhom --
  so_nhom, moi_nhom, icon ("cham"|"tay"|"tao"|…), at (nhóm hiện lần lượt), dem: true → dưới mỗi nhóm ghi tổng dồn 5, 10, 15…
Mọi tích do code tính.
"""
import math
try:
    from ._kit import *
except ImportError:
    from _kit import *

def card_flip(ctx, cx, cy, w, h, front, back_txt, k, a=1.0, col=INK, fill=WHITE, size=44):
    """k: 0 = mặt trước (phép tính có "?"), 1 = mặt sau (có kết quả). Lật quanh trục dọc."""
    sx = abs(math.cos(math.pi * clamp(k)))
    show_back = k > .5
    ctx.save(); ctx.translate(cx, cy); ctx.scale(max(.02, sx), 1)
    card(ctx, -w / 2, -h / 2, w, h, OK_L if show_back and col == INK else fill, col, 4, 18, a, shadow=sx > .3)
    ctext(ctx, back_txt if show_back else front, 0, 0, size, col if col != INK else INK, a)
    ctx.restore()

def draw(ctx, spec, t, box):
    x, y, w, h = box; a_ = A(spec)
    if spec.get('kieu') == 'nhom':
        G, per, ic = spec['so_nhom'], spec['moi_nhom'], spec.get('icon', 'cham')
        cols_in = 1 if per <= 5 else 2
        gw = min(w / max(1, G), 240); s = min(gw * .7 / cols_in, (h - 100) / min(per, 5) * .9)
        x0 = x + (w - gw * G) / 2
        for g in range(G):
            kk = back(prog(t, spec.get('luc_ve', spec.get('at', .3)) + g * spec.get('step_s', .6), .4))
            if kk <= 0: continue
            gx = x0 + gw * g
            rrect(ctx, gx + 8, y + 10, gw - 16, h - 90, 22); src(ctx, WHITE, a_ * clamp(kk)); ctx.fill_preserve(); src(ctx, INK, a_ * clamp(kk)); ctx.set_line_width(4); ctx.stroke()
            if ic == 'tay':
                icon(ctx, 'tay', gx + gw / 2, y + 10 + (h - 90) / 2, min(gw * .8, h - 120) * kk, a_)
            else:
                for j in range(per):
                    c, r = divmod(j, 5) if cols_in == 2 else (0, j)
                    icon(ctx, ic, gx + gw / 2 + (c - (cols_in - 1) / 2) * s * 1.05, y + 10 + 30 + s / 2 + r * s * 1.0, s * .9 * kk, a_)
            if spec.get('dem'):
                text(ctx, (g + 1) * per, gx + gw / 2, y + h - 22, 48, ACC, a_ * clamp(kk))
        return
    n, a, b = spec.get('n', 5), spec.get('tu_so', 1), spec.get('den_so', 10)
    ph = spec.get('phep', '×'); rows = list(range(a, b + 1))
    two = len(rows) > 5 and spec.get('hai_cot', True)
    per_col = math.ceil(len(rows) / 2) if two else len(rows)
    cw = (w - 40) / (2 if two else 1); ch = min(90 if two else 120, (h - 10) / per_col - 12)
    lat = spec.get('lat') if ('lat' in spec or 'luc_lat' in spec) else None
    if lat is None and 'luc_lat' in spec: lat = {}
    an = set(spec.get('an', [])); hl = set(spec.get('hl', [])); sai = {int(k_): v for k_, v in spec.get('sai', {}).items()}
    for i, m in enumerate(rows):
        c, r = divmod(i, per_col)
        cx = x + 20 + cw * c + cw / 2; cy = y + r * (ch + 12) + ch / 2 + 5
        if ph == '×': front, res = f'{n} × {m} = ?', f'{n} × {m} = {n * m}'
        else: front, res = f'{n * m} : {n} = ?', f'{n * m} : {n} = {m}'
        k = 1.0
        if lat is not None: k = eio(prog(t, tm(spec, 'lat', .5) + i * lat.get('step_s', .5), .5))
        if m in an: k = 0.0
        col = HUH if m in sai else (ACC if m in hl else INK)
        if m in sai: res = f'{n} × {m} = {sai[m]}'
        card_flip(ctx, cx, cy, cw - 30, ch, front, res, k, a_, col, WHITE, min(44 if two else 58, ch * .48))
