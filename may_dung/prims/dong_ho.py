"""Đồng hồ kim (mặt 12 số, 60 vạch phút).
spec:
  h, m       : giờ, phút hiển thị
  tu         : {"h":.., "m":.., "at": giây, "dur": 2.0} — kim chạy từ giờ này tới (h, m); kim giờ chạy theo kim phút
  phut_ring  : true → vòng số phút 5, 10, … 55 ngoài mặt
  hl         : "phut" | "gio" — tô sáng một kim (nháy nhẹ)
  quat       : true → tô quạt từ số 12 tới kim phút (thấy "một phần tư", "nửa vòng")
  label      : chuỗi đọc giờ hiện dưới đồng hồ, ví dụ "8 giờ 15 phút"
Góc: kim phút = m·6°, kim giờ = (h mod 12 + m/60)·30°, tính từ số 12 theo chiều kim đồng hồ (xem angles()).
"""
import math
try:
    from ._kit import *
except ImportError:
    from _kit import *

def angles(h, m):
    return math.radians(m * 6), math.radians(((h % 12) + m / 60) * 30)

def draw(ctx, spec, t, box):
    x, y, w, h_ = box; a_ = A(spec)
    lab_h = 80 if spec.get('label') else 0
    R = min(w, h_ - lab_h) / 2 * (.80 if spec.get('phut_ring') else .92)
    cx, cy = x + w / 2, y + (h_ - lab_h) / 2
    H, M = spec.get('h', 3), spec.get('m', 0)
    tu = spec.get('tu')
    if tu:
        k = eio(prog(t, tm(spec, 'tu', .5), tu.get('dur', 2.0)))
        tot0 = tu['h'] * 60 + tu['m']; tot1 = H * 60 + M
        if tot1 < tot0: tot1 += 12 * 60
        tot = lerp(tot0, tot1, k); H, M = int(tot // 60), tot % 60
    am, ah = angles(H, M)
    ctx.arc(cx + 8, cy + 12, R + 16, 0, 2 * math.pi); src(ctx, INK, .12 * a_); ctx.fill()
    ctx.arc(cx, cy, R + 16, 0, 2 * math.pi); src(ctx, hx('#FFB36B'), a_); ctx.fill_preserve(); src(ctx, INK, a_); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(cx, cy, R, 0, 2 * math.pi); src(ctx, WHITE, a_); ctx.fill_preserve(); src(ctx, INK, a_); ctx.set_line_width(4); ctx.stroke()
    if spec.get('quat'):
        ctx.move_to(cx, cy); ctx.arc(cx, cy, R * .86, -math.pi / 2, -math.pi / 2 + am); ctx.close_path(); src(ctx, ACC_L, .45 * a_); ctx.fill()
    for i in range(60):
        ang = math.radians(i * 6) - math.pi / 2; big = i % 5 == 0
        r0 = R * (.86 if big else .92)
        line(ctx, cx + r0 * math.cos(ang), cy + r0 * math.sin(ang), cx + R * .97 * math.cos(ang), cy + R * .97 * math.sin(ang),
             INK, 4 if big else 2, a_, cap=0)
    for i in range(1, 13):
        ang = math.radians(i * 30) - math.pi / 2
        ctext(ctx, i, cx + R * .70 * math.cos(ang), cy + R * .70 * math.sin(ang), R * .17, INK, a_)
    if spec.get('phut_ring'):
        for i in range(1, 12):
            ang = math.radians(i * 30) - math.pi / 2
            ctext(ctx, i * 5, cx + (R + 46) * math.cos(ang), cy + (R + 46) * math.sin(ang), R * .1, BLUE, a_)
    hl = spec.get('hl'); g = .5 + .5 * math.sin(t * 5)
    def hand(ang, L, wd, c):
        ex, ey = cx + L * math.sin(ang), cy - L * math.cos(ang)
        line(ctx, cx - .12 * L * math.sin(ang), cy + .12 * L * math.cos(ang), ex, ey, c, wd, a_)
    hand(ah, R * .5, R * .075, ACC if hl == 'gio' else INK)
    hand(am, R * .78, R * .045, BLUE)
    if hl:
        ang, L = (ah, R * .5) if hl == 'gio' else (am, R * .78)
        ctx.arc(cx + L * math.sin(ang), cy - L * math.cos(ang), 16 + 6 * g, 0, 2 * math.pi)
        src(ctx, ACC if hl == 'gio' else BLUE, .35 * a_); ctx.fill()
    ctx.arc(cx, cy, R * .06, 0, 2 * math.pi); src(ctx, INK, a_); ctx.fill()
    if spec.get('label'):
        kk = eo(prog(t, spec.get('luc_label', spec.get('label_at', 0)), .4))
        card(ctx, cx - 190, y + h_ - lab_h + 4, 380, lab_h - 8, WHITE, INK, 4, 24, a_ * kk, False)
        ctext(ctx, spec['label'], cx, y + h_ - lab_h / 2, 42, INK, a_ * kk)
