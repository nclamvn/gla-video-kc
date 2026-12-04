"""Tiền Việt Nam vẽ cách điệu (KHÔNG chép mẫu tiền thật: không chân dung, không quốc huy, không hoa văn gốc).
Mỗi tờ chỉ có mệnh giá lớn, chữ "đồng", một màu nền gợi màu tờ thật để học sinh nhận ra.
spec:
  to   : [1000, 2000, 5000, 10000, …] các tờ, xếp hàng ngang (tự xuống dòng)
  at   : mốc giây hiện từng tờ
  hl   : [chỉ số] tô viền cam;  tong: true → dưới cùng ghi tổng (code cộng)
"""
try:
    from ._kit import *
except ImportError:
    from _kit import *

COL = {100: hx('#C9B48A'), 200: hx('#C7A98B'), 500: hx('#B9C8A8'), 1000: hx('#CDB98F'), 2000: hx('#C2A68E'),
       5000: hx('#9DB6D6'), 10000: hx('#D9C27A'), 20000: hx('#8FB3D9'), 50000: hx('#E3A3B8'),
       100000: hx('#9CCB95'), 200000: hx('#E0A57E'), 500000: hx('#8FC7D6')}

def fmt(v): return f'{v:,}'.replace(',', '.')

def note(ctx, v, x, y, w, h, a=1.0, hl=False):
    c = COL.get(v, YEL_L)
    rrect(ctx, x + 6, y + 8, w, h, 14); src(ctx, INK, .12 * a); ctx.fill()
    rrect(ctx, x, y, w, h, 14); src(ctx, c, a); ctx.fill_preserve(); src(ctx, ACC if hl else INK, a); ctx.set_line_width(7 if hl else 4); ctx.stroke()
    rrect(ctx, x + 14, y + 14, w - 28, h - 28, 10); src(ctx, WHITE, .35 * a); ctx.fill()
    for i in range(5):                                      # hoa văn sóng đơn giản, tự vẽ
        ctx.move_to(x + 20, y + h * .7 + i * 7)
        for s in range(8): ctx.rel_curve_to(w / 32, -8, w / 16, 8, (w - 40) / 8, 0)
        src(ctx, INK, .08 * a); ctx.set_line_width(2); ctx.stroke()
    ctext(ctx, fmt(v), x + w / 2, y + h * .42, h * .3, INK, a)
    ctext(ctx, 'đồng', x + w / 2, y + h * .74, h * .17, INK, a)

def draw(ctx, spec, t, box):
    x, y, w, h = box; a_ = A(spec)
    vs = spec.get('to', [])
    n = len(vs); per = min(n, spec.get('per_row', 4)); rows = (n + per - 1) // per
    nw = min(320, (w - (per - 1) * 30) / max(1, per)); nh = nw * .5
    tot_h = rows * nh + (rows - 1) * 30 + (70 if spec.get('tong') else 0)
    y0 = y + (h - tot_h) / 2
    at = steps(spec, n, .3, .5); hl = set(spec.get('hl', []))
    for i, v in enumerate(vs):
        r, c = divmod(i, per); cnt = min(per, n - r * per)
        x0 = x + (w - (cnt * nw + (cnt - 1) * 30)) / 2
        k = back(prog(t, at[i], .4))
        if k <= 0: continue
        ctx.save(); cx, cy = x0 + c * (nw + 30) + nw / 2, y0 + r * (nh + 30) + nh / 2
        ctx.translate(cx, cy); ctx.scale(k, k); note(ctx, v, -nw / 2, -nh / 2, nw, nh, a_, i in hl); ctx.restore()
    if spec.get('tong') and t >= at[-1] + .6:
        kk = eo(prog(t, at[-1] + .6, .4))
        ctext(ctx, f'Tổng: {fmt(sum(vs))} đồng', x + w / 2, y0 + tot_h - 30, 46, ACC, a_ * kk)
