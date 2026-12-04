"""Thước thẳng chia cm (và mm), có thể đặt một vật lên để đo.
spec:
  cm      : độ dài thước (số vạch cm, mặc định 15)
  mm      : true → vạch mm
  vat     : {"dai": 7 (cm), "tu": 0 (vạch bắt đầu), "kieu": "but_chi"|"thanh"|"la", "at": giây}
  doc     : giây hiện nhãn đọc số đo ở đầu vật
  wrong_tu: 1 → vật đặt bắt đầu từ vạch 1 (minh hoạ lỗi không đặt ở vạch 0), tô tím
Vạch cách đều: px_per_cm = (bề rộng thước − 2 lề) / cm.
"""
import math
try:
    from ._kit import *
except ImportError:
    from _kit import *

def geom(spec, box):
    x, y, w, h = box; n = spec.get('cm', 15)
    pad = 40; x0 = x + pad; ppc = (w - 2 * pad) / n
    return n, x0, ppc

def draw(ctx, spec, t, box):
    x, y, w, h = box; a_ = A(spec)
    n, x0, ppc = geom(spec, box)
    rh = min(150, h * .45); ry = y + h - rh - 10
    card(ctx, x, ry, w, rh, hx('#FFE9A8'), INK, 5, 14, a_)
    for i in range(n * 10 + 1 if spec.get('mm') else n * 2 + 1):
        if spec.get('mm'):
            v = i / 10; L = rh * (.42 if i % 10 == 0 else (.3 if i % 5 == 0 else .17)); lw = 4 if i % 10 == 0 else 2
        else:
            v = i / 2; L = rh * (.42 if i % 2 == 0 else .26); lw = 4 if i % 2 == 0 else 2.5
        tx = x0 + v * ppc
        line(ctx, tx, ry, tx, ry + L, INK, lw, a_, cap=0)
        if abs(v - round(v)) < 1e-9:
            text(ctx, int(round(v)), tx, ry + rh * .42 + 40, min(34, ppc * .5), INK, a_)
    text(ctx, 'cm', x + w - 30, ry + rh - 16, 26, INK2, a_)
    vt = spec.get('vat')
    if vt:
        k = eo(prog(t, tm(spec, 'vat', .4), .7))
        tu = spec.get('wrong_tu', vt.get('tu', 0)); L = vt['dai'] * ppc
        vx0 = x0 + tu * ppc; vy = ry - 54
        dy = (1 - k) * -80
        c = HUH if spec.get('wrong_tu') else BLUE
        kind = vt.get('kieu', 'but_chi')
        ctx.save(); ctx.translate(0, dy)
        if kind == 'but_chi':
            rrect(ctx, vx0, vy - 22, L - 40, 44, 6); src(ctx, YEL, a_ * k); ctx.fill_preserve(); src(ctx, INK, a_ * k); ctx.set_line_width(4); ctx.stroke()
            rrect(ctx, vx0, vy - 22, 26, 44, 6); src(ctx, hx('#F7A1B8'), a_ * k); ctx.fill_preserve(); src(ctx, INK, a_ * k); ctx.stroke()
            ctx.move_to(vx0 + L - 40, vy - 22); ctx.line_to(vx0 + L, vy); ctx.line_to(vx0 + L - 40, vy + 22); ctx.close_path()
            src(ctx, WOOD, a_ * k); ctx.fill_preserve(); src(ctx, INK, a_ * k); ctx.stroke()
            ctx.move_to(vx0 + L - 12, vy - 6); ctx.line_to(vx0 + L, vy); ctx.line_to(vx0 + L - 12, vy + 6); ctx.close_path(); src(ctx, INK, a_ * k); ctx.fill()
        else:
            rrect(ctx, vx0, vy - 20, L, 40, 12); src(ctx, c if kind == 'thanh' else OK, a_ * k); ctx.fill_preserve(); src(ctx, INK, a_ * k); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
        if k >= 1:
            line(ctx, vx0, vy + 26, vx0, ry, ACC, 3, a_, dash=[8, 6]); line(ctx, vx0 + L, vy + 26, vx0 + L, ry, ACC, 3, a_, dash=[8, 6])
        dk = tm(spec, 'doc')
        if dk is not None:
            kk = back(prog(t, dk, .4))
            lab = f"{vt['dai'] + tu if spec.get('wrong_tu') else vt['dai']} cm"
            card(ctx, vx0 + L - 80, vy - 140, 160, 70, WHITE, HUH if spec.get('wrong_tu') else ACC, 4, 20, a_ * clamp(kk), False)
            ctext(ctx, lab, vx0 + L, vy - 105, 40, HUH if spec.get('wrong_tu') else ACC, a_ * clamp(kk))
