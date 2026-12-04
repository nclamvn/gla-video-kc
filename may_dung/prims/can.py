"""Cân hai đĩa (so sánh nặng nhẹ) hoặc cân đồng hồ (đọc kg).
spec:
  kieu   : "dia" (mặc định) | "dong_ho"
  -- cân đĩa --
  trai, phai : [{"ten": "quả bưởi", "kg": 2, "kieu": "qua"|"qua_can"}] vật trên mỗi đĩa
  at      : giây cân bắt đầu nghiêng (trước đó thăng bằng)
  -- cân đồng hồ --
  kg, max_kg (mặc định 5): kim chỉ kg; vat: tên vật; at: giây kim quay tới kg
Độ nghiêng cân đĩa tỉ lệ hiệu khối lượng, chặn ở ±14°.
"""
import math
try:
    from ._kit import *
except ImportError:
    from _kit import *

def tilt(spec):
    L = sum(o.get('kg', 1) for o in spec.get('trai', [])); R = sum(o.get('kg', 1) for o in spec.get('phai', []))
    return max(-14, min(14, (L - R) * 6))

def obj(ctx, o, cx, base, a=1.0):
    kind = o.get('kieu', 'qua'); kg = o.get('kg', 1)
    if kind == 'qua_can':
        s = 56 + 12 * kg
        ctx.move_to(cx - s * .7, base); ctx.line_to(cx - s * .45, base - s); ctx.line_to(cx + s * .45, base - s); ctx.line_to(cx + s * .7, base); ctx.close_path()
        src(ctx, INK2, a); ctx.fill_preserve(); src(ctx, INK, a); ctx.set_line_width(4); ctx.stroke()
        ctext(ctx, f'{kg} kg', cx, base - s * .42, s * .3, WHITE, a)
    else:
        r = 34 + 10 * kg
        ctx.arc(cx, base - r, r, 0, 2 * math.pi); src(ctx, hx('#9BD36B') if kind == 'qua' else ACC, a); ctx.fill_preserve(); src(ctx, INK, a); ctx.set_line_width(4); ctx.stroke()
        if o.get('ten'): text(ctx, o['ten'], cx, base - 2 * r - 14, 28, INK, a)

def draw(ctx, spec, t, box):
    x, y, w, h = box; a_ = A(spec)
    if spec.get('kieu') == 'dong_ho':
        R = min(w, h) * .32; cx, cy = x + w / 2, y + h * .62
        rrect(ctx, cx - R * 1.3, cy - R * 1.1, R * 2.6, R * 2.4, 40); src(ctx, BLUE_L, a_); ctx.fill_preserve(); src(ctx, INK, a_); ctx.set_line_width(5); ctx.stroke()
        rrect(ctx, cx - R * 1.4, cy - R * 1.35, R * 2.8, 30, 12); src(ctx, INK2, a_); ctx.fill()
        ctx.arc(cx, cy + R * .1, R, 0, 2 * math.pi); src(ctx, WHITE, a_); ctx.fill_preserve(); src(ctx, INK, a_); ctx.set_line_width(4); ctx.stroke()
        mx = spec.get('max_kg', 5)
        for i in range(mx * 2 + 1):
            ang = -math.pi * .75 + 1.5 * math.pi * i / (mx * 2) - math.pi / 2
            r0 = R * (.78 if i % 2 == 0 else .86)
            line(ctx, cx + r0 * math.cos(ang), cy + R * .1 + r0 * math.sin(ang), cx + R * .95 * math.cos(ang), cy + R * .1 + R * .95 * math.sin(ang), INK, 3, a_)
            if i % 2 == 0: ctext(ctx, i // 2, cx + R * .62 * math.cos(ang), cy + R * .1 + R * .62 * math.sin(ang), R * .14, INK, a_)
        k = eio(prog(t, spec.get('luc_kim', spec.get('at', .5)), 1.5)); kg = spec.get('kg', 2) * k
        ang = -math.pi * .75 + 1.5 * math.pi * kg / mx - math.pi / 2
        line(ctx, cx, cy + R * .1, cx + R * .8 * math.cos(ang), cy + R * .1 + R * .8 * math.sin(ang), ACC, 6, a_)
        ctext(ctx, 'kg', cx, cy + R * .55, R * .14, INK2, a_)
        if spec.get('vat'): text(ctx, spec['vat'], cx, cy - R * 1.5, 34, INK, a_)
        return
    cx = x + w / 2; base_y = y + h - 20; top = y + h * .38
    ang = math.radians(tilt(spec)) * eio(prog(t, spec.get('luc_nghieng', spec.get('at', .8)), 1.2))
    arm = w * .36
    ctx.move_to(cx - 110, base_y); ctx.line_to(cx + 110, base_y); ctx.line_to(cx + 60, base_y - 34); ctx.line_to(cx - 60, base_y - 34); ctx.close_path()
    src(ctx, WOOD, a_); ctx.fill_preserve(); src(ctx, INK, a_); ctx.set_line_width(5); ctx.stroke()
    line(ctx, cx, base_y - 34, cx, top, INK, 12, a_)
    lx, ly = cx - arm * math.cos(ang), top + arm * math.sin(ang)       # bên nặng hạ xuống
    rx, ry = cx + arm * math.cos(ang), top - arm * math.sin(ang)
    line(ctx, lx, ly, rx, ry, INK, 12, a_)
    ctx.arc(cx, top, 14, 0, 2 * math.pi); src(ctx, ACC, a_); ctx.fill()
    for px, py, objs in ((lx, ly, spec.get('trai', [])), (rx, ry, spec.get('phai', []))):
        pan_y = py + h * .22
        line(ctx, px, py, px - 90, pan_y, INK, 3, a_); line(ctx, px, py, px + 90, pan_y, INK, 3, a_)
        ctx.save(); ctx.translate(px, pan_y); ctx.scale(1, .3); ctx.arc(0, 0, 120, 0, math.pi); ctx.restore()
        src(ctx, hx('#C9CBD6'), a_); ctx.fill_preserve(); src(ctx, INK, a_); ctx.set_line_width(4); ctx.stroke()
        line(ctx, px - 120, pan_y, px + 120, pan_y, INK, 5, a_)
        n = len(objs)
        for i, o in enumerate(objs): obj(ctx, o, px + (i - (n - 1) / 2) * 80, pan_y - 2, a_)
