"""Bộ nhân vật v3 (nét kiểu tranh học sinh vui nhộn): viền nâu mảnh, đổ bóng một tông, đầu to, mắt cười,
áo trắng, khăn quàng đỏ thắt nút trước ngực. Gốc toạ độ ở giữa hai bàn chân, y âm hướng lên, đơn vị cục bộ.
Giữ cùng giao diện với chars3: draw(ctx, who, x, y, s, expr, m, pose, flip, held, seed, a), height(who), ANIM_T."""
import math, cairo

ANIM_T = 0.0

def hx(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

LINE = hx('#5B3A2C'); LW = 3.4
SKIN, SKIN_S = hx('#FFDCBC'), hx('#F2BD97')
BLUSH = hx('#FF8F7A')
SHIRT, SHIRT_S = hx('#FFFFFF'), hx('#D9E3EE')
RED, RED_S = hx('#E33A35'), hx('#B8241F')
NAVY, NAVY_S = hx('#3266B5'), hx('#244E92')
MOUTH, TONGUE = hx('#C8363A'), hx('#F28A8A')
EYE = hx('#3A2418')

def col(ctx, c, a=1.0): ctx.set_source_rgba(c[0], c[1], c[2], a)
def darker(c, k=.16): return tuple(x * (1 - k) for x in c)

def ell(ctx, cx, cy, rx, ry, rot=0.0):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()

def shape(ctx, build, base, shade=None, d=(-5, -6), lw=LW, a=1.0):
    """Tô một tông bóng cứng phía dưới-phải rồi viền nâu."""
    ctx.new_path(); build(ctx); p = ctx.copy_path()
    if base is not None:
        ctx.save(); ctx.new_path(); ctx.append_path(p); ctx.clip()
        col(ctx, shade if shade is not None else darker(base), a); ctx.paint()
        ctx.translate(*d); ctx.new_path(); build(ctx); col(ctx, base, a); ctx.fill()
        ctx.restore()
    if lw:
        ctx.new_path(); ctx.append_path(p); col(ctx, LINE, a); ctx.set_line_width(lw)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def stroke(ctx, build, c=LINE, lw=LW, a=1.0):
    ctx.new_path(); build(ctx); col(ctx, c, a); ctx.set_line_width(lw)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()

def poly(pts):
    def b(ctx):
        ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.close_path()
    return b

def smooth(pts, close=True):
    """Đường cong mượt qua các điểm (Catmull-Rom → Bezier)."""
    def b(ctx):
        n = len(pts); P = pts + pts[:3] if close else [pts[0]] + pts + [pts[-1]]
        rng = range(n) if close else range(n - 1)
        off = 0 if close else 1
        ctx.move_to(*P[off])
        for i in rng:
            p0, p1, p2, p3 = P[i - 1 + off] if (i - 1 + off) >= 0 else P[-1], P[i + off], P[i + 1 + off], P[i + 2 + off]
            c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
            c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
            ctx.curve_to(*c1, *c2, *p2)
        if close: ctx.close_path()
    return b

# ---------------------------------------------------------------- thông số từng nhân vật
G = {
    'tun': dict(top=272, head=(0, -184), rx=66, ry=61, sh_y=-124, sh_x=33, waist=-72, hip_y=-60, hip_x=14,
                leg_w=22, arm_w=20, arm_L=58, torso_w=(40, 43), outfit='hs_nam', hair='tun',
                shoe=hx('#4C4A6B'), sock=SHIRT, hair_c=hx('#4A3324')),
    'mai': dict(top=290, head=(0, -200), rx=62, ry=59, sh_y=-140, sh_x=31, waist=-86, hip_y=-74, hip_x=13,
                leg_w=20, arm_w=18, arm_L=62, torso_w=(37, 40), outfit='hs_nu', hair='mai',
                shoe=hx('#D8424A'), sock=SHIRT, hair_c=hx('#4A3328')),
    'ba': dict(top=330, head=(6, -250), rx=56, ry=55, sh_y=-190, sh_x=34, waist=-120, hip_y=-108, hip_x=14,
               leg_w=21, arm_w=20, arm_L=74, torso_w=(36, 44), outfit='ba_ba', hair='ba',
               shoe=hx('#7A2E2E'), sock=None, hair_c=hx('#C9C6C2'), lean=6, pants=hx('#2E2A2C')),
    'lan': dict(top=372, head=(0, -262), rx=54, ry=56, sh_y=-200, sh_x=36, waist=-128, hip_y=-116, hip_x=15,
                leg_w=21, arm_w=20, arm_L=80, torso_w=(36, 40), outfit='lan', hair='lan',
                shoe=hx('#2A2628'), sock=None, hair_c=hx('#2A1E1A'), pants=hx('#4A3B36')),
}

def height(who): return G[who]['top']

# ---------------------------------------------------------------- tư thế: điểm tay, điểm chân
def pose_targets(g, pose, t, seed):
    sx, sy, L = g['sh_x'], g['sh_y'], g['arm_L']
    hx_, hy = g['head']
    down = lambda sd: (sd * (sx + 10), sy + L * .95)
    R = L_ = None; kind = {1: 'fist', -1: 'fist'}; lift = 0; legs = {1: (g['hip_x'] + 2, 0), -1: (-g['hip_x'] - 2, 0)}
    if pose == 'vay':
        w = math.sin(t * 7 + seed) * 8
        R = (g['rx'] + 36 + w, hy - g['ry'] * .55); L_ = down(-1); kind[1] = 'open'
    elif pose == 'chi':
        R = (sx + L * 1.02, sy + 6); L_ = down(-1); kind[1] = 'point'
    elif pose == 'nghi':
        R = (hx_ + g['rx'] * .7, hy - g['ry'] * .55); L_ = down(-1); kind[1] = 'open'
    elif pose == 'like':
        R = (sx + 18, sy + 22); L_ = down(-1); kind[1] = 'thumb'
    elif pose == 'hoan_ho':
        b = math.sin(t * 6 + seed) * 5
        R = (g['rx'] + 26, hy - g['ry'] * 1.05 + b); L_ = (-g['rx'] - 26, hy - g['ry'] * 1.05 - b); kind = {1: 'open', -1: 'open'}
        lift = 22; legs = {1: (g['hip_x'] + 16, -26), -1: (-g['hip_x'] - 6, 0)}
    elif pose in ('om', 'be', 'xach', 'can'):
        R = (12, sy + 34); L_ = (-12, sy + 34)
    else:
        R = down(1); L_ = down(-1)
    return {1: R, -1: L_}, kind, lift, legs

# ---------------------------------------------------------------- bộ phận
def arm(ctx, g, sd, target, sleeve_c, sleeve_s, long_sleeve=False):
    sx, sy = sd * g['sh_x'], g['sh_y'] + 6
    tx, ty = target
    dx, dy = tx - sx, ty - sy; ln = math.hypot(dx, dy) or 1
    nx, ny = -dy / ln, dx / ln
    bend = 0.12 * ln * sd * (1 if ty > sy else -1)
    cx_, cy_ = sx + dx * .5 + nx * bend, sy + dy * .5 + ny * bend
    if ty < g['head'][1]:            # tay giơ cao: khuỷu bật ra ngoài cạnh má cho thấy cả cánh tay
        cx_, cy_ = sd * (g['rx'] + 22), sy - 8
    def path(c, u0=0.0, u1=1.0):
        pts = []
        for i in range(21):
            u = u0 + (u1 - u0) * i / 20
            pts.append(((1 - u) ** 2 * sx + 2 * (1 - u) * u * cx_ + u * u * tx, (1 - u) ** 2 * sy + 2 * (1 - u) * u * cy_ + u * u * ty))
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
    w = g['arm_w']
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); path(ctx); col(ctx, LINE); ctx.set_line_width(w + 2 * LW); ctx.stroke()
    ctx.new_path(); path(ctx); col(ctx, SKIN); ctx.set_line_width(w); ctx.stroke()
    # tay áo
    u1 = .86 if long_sleeve else .30
    sw = w + (4 if long_sleeve else 12)
    ctx.new_path(); path(ctx, .06, u1); col(ctx, LINE); ctx.set_line_width(sw + 2 * LW); ctx.stroke()
    ctx.new_path(); path(ctx, .06, u1); col(ctx, sleeve_c); ctx.set_line_width(sw); ctx.stroke()

    return (tx, ty), math.atan2(ty - cy_, tx - cx_)

def hand(ctx, p, ang, kind, sd):
    x, y = p; r = 11.5
    if kind == 'point':
        fx, fy = x + 16 * math.cos(ang), y + 16 * math.sin(ang)
        stroke(ctx, lambda c: (c.move_to(x, y), c.line_to(fx, fy)), LINE, 9 + 2 * LW)
        stroke(ctx, lambda c: (c.move_to(x, y), c.line_to(fx, fy)), SKIN, 9)
    if kind == 'thumb':
        stroke(ctx, lambda c: (c.move_to(x, y - 4), c.line_to(x, y - 22)), LINE, 9 + 2 * LW)
        stroke(ctx, lambda c: (c.move_to(x, y - 4), c.line_to(x, y - 22)), SKIN, 9)
    shape(ctx, lambda c: ell(c, x, y, r, r * .95), SKIN, SKIN_S, (-2, -3))
    if kind == 'open':
        for k in (-1, 0, 1):
            a2 = ang + k * .45
            stroke(ctx, lambda c, a2=a2: (c.move_to(x + 6 * math.cos(a2), y + 6 * math.sin(a2)),
                                          c.line_to(x + 13 * math.cos(a2), y + 13 * math.sin(a2))), LINE, 2)

def leg(ctx, g, sd, foot, lift_k):
    hx_, hy = sd * g['hip_x'], g['hip_y']
    fx, fy = foot
    bent = fy < -5
    kx, ky = (hx_ + (fx - hx_) * .5 + sd * 10, hy + (fy - hy) * .45) if bent else ((hx_ + fx) / 2, (hy + fy) / 2)
    w = g['leg_w']
    def path(c):
        c.move_to(hx_, hy); c.line_to(kx, ky); c.line_to(fx, fy - 12)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.new_path(); path(ctx); col(ctx, LINE); ctx.set_line_width(w + 2 * LW); ctx.stroke()
    ctx.new_path(); path(ctx); col(ctx, g.get('pants', SKIN)); ctx.set_line_width(w); ctx.stroke()
    if g.get('pants'):
        ctx.new_path(); ctx.move_to(fx, fy - 18); ctx.line_to(fx, fy - 12); col(ctx, LINE); ctx.set_line_width(w * .7 + 2 * LW); ctx.stroke()
        ctx.new_path(); ctx.move_to(fx, fy - 18); ctx.line_to(fx, fy - 12); col(ctx, SKIN); ctx.set_line_width(w * .7); ctx.stroke()
    if g['sock']:
        ctx.new_path(); ctx.move_to(fx, fy - 26); ctx.line_to(fx, fy - 12)
        col(ctx, LINE); ctx.set_line_width(w + 2 * LW); ctx.stroke(); ctx.new_path(); ctx.move_to(fx, fy - 26); ctx.line_to(fx, fy - 12)
        col(ctx, g['sock']); ctx.set_line_width(w); ctx.stroke()
    # giày
    toe = sd * 10
    shape(ctx, smooth([(fx - 12 + toe * .2, fy - 16), (fx + 6 + toe, fy - 15), (fx + 15 + toe, fy - 5), (fx + 10 + toe, fy + 2),
                       (fx - 14, fy + 2), (fx - 16, fy - 6)]), g['shoe'], darker(g['shoe'], .25), (-2, -3))
    if g['outfit'].startswith('hs'):
        stroke(ctx, lambda c: (c.move_to(fx - 14, fy - 1), c.line_to(fx + 12 + toe, fy - 1)), hx('#F4F1EC'), 3)

def torso(ctx, g, outfit):
    sy, wy = g['sh_y'], g['waist']; tw, bw = g['torso_w']
    lean = g.get('lean', 0)
    pts = [(-tw + lean, sy - 2), (tw + lean, sy - 2), (bw, wy + 6), (0, wy + 9), (-bw, wy + 6)]
    if outfit in ('hs_nam', 'hs_nu'):
        shape(ctx, smooth(pts), SHIRT, SHIRT_S, (-6, -6))
        stroke(ctx, lambda c: (c.move_to(2, sy + 16), c.line_to(1, wy + 4)), SHIRT_S, 2.2)
        for yy in (sy + 30, sy + 46):
            ell(ctx, 2, yy, 2.4, 2.4); col(ctx, LINE); ctx.fill()
    elif outfit == 'ba_ba':
        shape(ctx, smooth(pts), hx('#B98A5E'), hx('#9C7049'), (-6, -6))
        for yy in (sy + 18, sy + 34, sy + 50):
            ell(ctx, 4, yy, 3, 3); col(ctx, hx('#E9D9B8')); ctx.fill()
        stroke(ctx, lambda c: (c.move_to(4, sy + 4), c.line_to(4, wy + 6)), hx('#9C7049'), 2.2)
    elif outfit == 'lan':
        shape(ctx, smooth(pts), hx('#B8304A'), hx('#92233A'), (-6, -6))
        for yy in (sy + 16, sy + 32, sy + 48, sy + 64):
            ell(ctx, 3, yy, 3, 3); col(ctx, hx('#F3D9C2')); ctx.fill()
        stroke(ctx, lambda c: (c.move_to(3, sy + 4), c.line_to(3, wy + 6)), hx('#92233A'), 2.2)

def bottom(ctx, g, outfit):
    wy, hy = g['waist'], g['hip_y']; bw = g['torso_w'][1]
    if outfit == 'hs_nam':
        shape(ctx, poly([(-bw - 1, wy), (bw + 1, wy), (bw + 4, hy + 18), (3, hy + 18), (0, hy + 6), (-3, hy + 18), (-bw - 4, hy + 18)]), NAVY, NAVY_S)
    elif outfit == 'hs_nu':
        shape(ctx, smooth([(-bw + 2, wy - 2), (bw - 2, wy - 2), (bw + 20, hy + 34), (0, hy + 38), (-bw - 20, hy + 34)]), NAVY, NAVY_S)
        for xx in (-14, 0, 14):
            stroke(ctx, lambda c, xx=xx: (c.move_to(xx * .6, wy + 6), c.line_to(xx * 1.5, hy + 34)), NAVY_S, 2)
    elif outfit in ('ba_ba', 'lan'):
        c = hx('#2E2A2C') if outfit == 'ba_ba' else hx('#4A3B36')
        shape(ctx, poly([(-bw, wy), (bw, wy), (bw + 2, hy + 10), (-bw - 2, hy + 10)]), c, darker(c, .3))

def khan_quang(ctx, g):
    """Khăn quàng đỏ đội viên: dải đỏ vòng cổ dưới cổ áo, nút vuông trước ngực, hai đuôi chéo xuống."""
    sy = g['sh_y']
    # dải vòng cổ lộ hai bên
    shape(ctx, smooth([(-24, sy - 4), (-10, sy + 6), (0, sy + 8), (10, sy + 6), (24, sy - 4), (18, sy - 10), (0, sy - 1), (-18, sy - 10)]), RED, RED_S, (-2, -2))
    # cổ áo trắng đè lên dải
    for sd in (-1, 1):
        shape(ctx, poly([(sd * 4, sy + 2), (sd * 22, sy - 8), (sd * 20, sy + 12)]), SHIRT, SHIRT_S, (-2, -2), lw=2.6)
    # hai đuôi
    shape(ctx, poly([(-6, sy + 14), (2, sy + 15), (-3, sy + 58), (-15, sy + 54)]), RED, RED_S, (-2, -3), lw=2.6)
    shape(ctx, poly([(-1, sy + 15), (7, sy + 13), (19, sy + 50), (8, sy + 56)]), RED, RED_S, (-2, -3), lw=2.6)
    # nút
    shape(ctx, smooth([(-9, sy + 5), (9, sy + 5), (10, sy + 15), (0, sy + 19), (-10, sy + 15)]), RED, RED_S, (-2, -3), lw=2.6)
    stroke(ctx, lambda c: (c.move_to(-4, sy + 9), c.line_to(4, sy + 14)), RED_S, 2)

# ---------------------------------------------------------------- mặt
def face(ctx, g, expr, seed):
    cx, cy = g['head']; rx, ry = g['rx'], g['ry']
    ex, ey = rx * .37, cy + ry * .08
    blink = ((ANIM_T + seed * .7) % 3.4) < .11
    def eye_open(x, big=1.0, lid=0.0):
        if blink: stroke(ctx, lambda c: (c.move_to(x - 7, ey + 1), c.line_to(x + 7, ey + 1)), LINE, 3.2); return
        ell(ctx, x, ey, 7.6 * big, 9.6 * big); col(ctx, EYE); ctx.fill()
        ell(ctx, x - 2.4, ey - 3.6, 2.8 * big, 2.8 * big); col(ctx, (1, 1, 1)); ctx.fill()
        if lid > 0:
            ctx.rectangle(x - 10, ey - 11 * big, 20, 20 * lid); col(ctx, SKIN); ctx.fill()
            stroke(ctx, lambda c: (c.move_to(x - 9, ey - 11 * big + 20 * lid), c.line_to(x + 9, ey - 11 * big + 20 * lid)), LINE, 3)
    def eye_happy(x):
        stroke(ctx, lambda c: c.arc(x, ey + 4, 8, math.pi * 1.12, math.pi * 1.88), LINE, 3.6)
    def brow(x, tilt, dy=-17):
        stroke(ctx, lambda c: (c.move_to(x - 7, ey + dy + tilt), c.line_to(x + 7, ey + dy - tilt)), LINE, 3)
    # má hồng
    for sd in (-1, 1):
        ell(ctx, cx + sd * rx * .58, ey + 15, 10, 6); col(ctx, BLUSH, .45); ctx.fill()
    my = ey + 22
    if expr in ('cuoi', 'hoan_ho'):
        eye_happy(cx - ex); eye_happy(cx + ex)
        shape(ctx, lambda c: (c.move_to(cx - 15, my - 4), c.curve_to(cx - 12, my + 22, cx + 12, my + 22, cx + 15, my - 4), c.close_path()), MOUTH, MOUTH, lw=3)
        ctx.save(); ctx.move_to(cx - 15, my - 4); ctx.curve_to(cx - 12, my + 22, cx + 12, my + 22, cx + 15, my - 4); ctx.close_path(); ctx.clip()
        ell(ctx, cx + 2, my + 14, 9, 6); col(ctx, TONGUE); ctx.fill(); ctx.restore()
    elif expr == 'ngac_nhien':
        eye_open(cx - ex, 1.12); eye_open(cx + ex, 1.12); brow(cx - ex, 0, -21); brow(cx + ex, 0, -21)
        shape(ctx, lambda c: ell(c, cx, my + 4, 6.5, 8), MOUTH, MOUTH, lw=3)
    elif expr == 'bankhoan':
        eye_open(cx - ex); eye_open(cx + ex); brow(cx - ex, -3); brow(cx + ex, 3)
        stroke(ctx, lambda c: (c.move_to(cx - 9, my + 3), c.curve_to(cx - 4, my - 2, cx + 1, my + 6, cx + 9, my + 1)), LINE, 3)
    elif expr == 'venh':
        eye_open(cx - ex, 1, .42); eye_open(cx + ex, 1, .42)
        stroke(ctx, lambda c: (c.move_to(cx - 10, my + 2), c.curve_to(cx - 2, my + 8, cx + 6, my + 6, cx + 11, my - 3)), LINE, 3.2)
    elif expr == 'met':
        eye_open(cx - ex, 1, .5); eye_open(cx + ex, 1, .5); brow(cx - ex, -2); brow(cx + ex, 2)
        stroke(ctx, lambda c: (c.move_to(cx - 8, my + 3), c.line_to(cx + 8, my + 3)), LINE, 3)
    else:   # vui
        eye_open(cx - ex); eye_open(cx + ex)
        shape(ctx, lambda c: (c.move_to(cx - 11, my - 1), c.curve_to(cx - 8, my + 15, cx + 8, my + 15, cx + 11, my - 1), c.close_path()), MOUTH, MOUTH, lw=3)
        ctx.save(); ctx.move_to(cx - 11, my - 1); ctx.curve_to(cx - 8, my + 15, cx + 8, my + 15, cx + 11, my - 1); ctx.close_path(); ctx.clip()
        ell(ctx, cx + 1, my + 10, 7, 4.5); col(ctx, TONGUE); ctx.fill(); ctx.restore()
    stroke(ctx, lambda c: c.arc(cx + 1, ey + 10, 2.4, .2, 2.6), SKIN_S, 2.2)       # mũi

def head(ctx, g, who, expr, seed):
    cx, cy = g['head']; rx, ry = g['rx'], g['ry']
    hc = g['hair_c']
    # tóc sau
    if who == 'mai':
        shape(ctx, smooth([(cx - rx * 1.02, cy - 10), (cx - rx * 1.06, cy + ry * .9), (cx - rx * .75, cy + ry * 1.2),
                           (cx + rx * .75, cy + ry * 1.2), (cx + rx * 1.06, cy + ry * .9), (cx + rx * 1.02, cy - 10),
                           (cx, cy - ry * 1.1)]), hc, darker(hc, .3), (-4, -5))
    if who == 'ba':
        shape(ctx, lambda c: ell(c, cx - rx * .15, cy - ry * 1.02, rx * .42, ry * .34), hc, darker(hc, .18), (-3, -3))
    if who == 'lan':
        shape(ctx, lambda c: ell(c, cx - rx * .78, cy - ry * .55, rx * .34, ry * .3), hc, darker(hc, .3), (-3, -3))
    # tai
    for sd in (-1, 1):
        shape(ctx, lambda c, sd=sd: ell(c, cx + sd * rx * .97, cy + ry * .12, 10, 13), SKIN, SKIN_S, (-2, -2))
    # mặt
    shape(ctx, smooth([(cx - rx, cy - ry * .15), (cx - rx * .92, cy + ry * .55), (cx - rx * .5, cy + ry * .95), (cx, cy + ry * 1.02),
                       (cx + rx * .5, cy + ry * .95), (cx + rx * .92, cy + ry * .55), (cx + rx, cy - ry * .15), (cx + rx * .7, cy - ry * .85),
                       (cx, cy - ry * 1.0), (cx - rx * .7, cy - ry * .85)]), SKIN, SKIN_S, (-6, -7))
    face(ctx, g, expr, seed)
    # tóc trước
    if who == 'tun':
        tufts = [(-1.06, .05), (-1.12, -.45), (-1.25, -.72), (-.95, -.92), (-1.05, -1.25), (-.55, -1.18), (-.45, -1.5), (-.05, -1.28),
                 (.25, -1.55), (.45, -1.2), (.85, -1.32), (.92, -.98), (1.12, -.8), (1.04, -.4), (1.06, .02), (.9, -.28),
                 (.6, -.48), (.42, -.3), (.18, -.52), (-.08, -.34), (-.3, -.58), (-.55, -.36), (-.8, -.55), (-.92, -.2)]
        pts = [(cx + a * rx, cy + b * ry) for a, b in tufts]
        shape(ctx, poly(pts), hc, darker(hc, .32), (-4, -6))
        stroke(ctx, lambda c: (c.move_to(cx - rx * .35, cy - ry * 1.05), c.curve_to(cx - rx * .1, cy - ry * 1.18, cx + rx * .25, cy - ry * 1.1, cx + rx * .45, cy - ry * .95)), hx('#7A5A43'), 4)
    elif who == 'mai':
        pts = [(-1.04, .35), (-1.08, -.35), (-.85, -.88), (-.3, -1.12), (.35, -1.1), (.88, -.85), (1.08, -.3), (1.04, .35), (.92, .0),
               (.82, -.42), (.5, -.5), (.32, -.36), (.12, -.55), (-.12, -.38), (-.38, -.56), (-.6, -.4), (-.84, -.48), (-.94, .0)]
        shape(ctx, smooth([(cx + a * rx, cy + b * ry) for a, b in pts]), hc, darker(hc, .3), (-4, -6))
        stroke(ctx, lambda c: (c.move_to(cx - rx * .45, cy - ry * .98), c.curve_to(cx - rx * .1, cy - ry * 1.1, cx + rx * .3, cy - ry * 1.06, cx + rx * .5, cy - ry * .92)), hx('#5E463A'), 4)
        # nơ đỏ
        bx, by = cx + rx * .62, cy - ry * .88
        for sd in (-1, 1):
            shape(ctx, poly([(bx, by), (bx + sd * 22, by - 13), (bx + sd * 24, by + 11)]), RED, RED_S, (-2, -2), lw=2.8)
        shape(ctx, lambda c: ell(c, bx, by, 7, 7), RED, RED_S, (-1, -1), lw=2.8)
    elif who == 'ba':
        pts = [(-1.04, .1), (-1.02, -.5), (-.7, -.95), (0, -1.08), (.7, -.95), (1.02, -.5), (1.04, .1), (.85, -.3), (.4, -.62), (0, -.66), (-.45, -.6), (-.86, -.3)]
        shape(ctx, smooth([(cx + a * rx, cy + b * ry) for a, b in pts]), hc, darker(hc, .18), (-3, -5))
        stroke(ctx, lambda c: (c.move_to(cx - rx * .2, cy - ry * .98), c.curve_to(cx, cy - ry * .7, cx + rx * .2, cy - ry * .66, cx + rx * .5, cy - ry * .6)), darker(hc, .25), 2.4)
        ex = rx * .37; ey = cy + ry * .08
        for sd in (-1, 1):
            stroke(ctx, lambda c, sd=sd: c.arc(cx + sd * ex, ey, 14, 0, 2 * math.pi), hx('#8A5A3C'), 3.2)
        stroke(ctx, lambda c: (c.move_to(cx - ex + 14, ey), c.line_to(cx + ex - 14, ey)), hx('#8A5A3C'), 3)
    elif who == 'lan':
        pts = [(-1.04, .15), (-1.0, -.55), (-.6, -1.0), (.1, -1.08), (.75, -.9), (1.04, -.45), (1.04, .15), (.85, -.25), (.55, -.6),
               (.1, -.7), (-.35, -.55), (-.85, -.25)]
        shape(ctx, smooth([(cx + a * rx, cy + b * ry) for a, b in pts]), hc, darker(hc, .3), (-4, -6))
        NON, NON_S = hx('#EED9A0'), hx('#D2B672')
        shape(ctx, poly([(cx, cy - ry * 1.95), (cx + rx * 1.75, cy - ry * .62), (cx - rx * 1.75, cy - ry * .62)]), NON, NON_S, (-4, -5))
        for k in (.35, .62, .85):
            stroke(ctx, lambda c, k=k: (c.move_to(cx - rx * 1.75 * k, cy - ry * (1.95 - 1.33 * k)), c.line_to(cx + rx * 1.75 * k, cy - ry * (1.95 - 1.33 * k))), NON_S, 2)
        for sd in (-1, 1):
            stroke(ctx, lambda c, sd=sd: (c.move_to(cx + sd * rx * .9, cy - ry * .62), c.curve_to(cx + sd * rx * 1.06, cy + ry * .35, cx + sd * rx * .62, cy + ry * 1.04, cx, cy + ry * 1.07)), hx('#C0392B'), 2.2)

# ---------------------------------------------------------------- ráp nhân vật
def draw(ctx, who, x, y, s=1.0, expr='vui', m=0.0, pose='dung', flip=False, held=None, seed=0, a=1.0, look=(0, 0), wob=0.0):
    if a <= 0: return
    g = G[who]
    if a < 1: ctx.push_group()
    hands, kinds, lift, feet = pose_targets(g, pose, ANIM_T, seed)
    if pose == 'hoan_ho' and expr == 'vui': expr = 'cuoi'
    # bóng đổ
    ctx.save(); ctx.translate(x, y + 4 * s); ctx.scale(70 * s * (1 - lift / 120), 10 * s); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(.3, .18, .12, .16); ctx.fill()
    ctx.save(); ctx.translate(x, y - lift * s); ctx.rotate(wob); ctx.scale(-s if flip else s, s)
    # chân
    for sd in (-1, 1): leg(ctx, g, sd, feet[sd], lift)
    bottom(ctx, g, g['outfit'])
    # tóc sau Mai vẽ trước thân để tóc nằm sau lưng
    if who in ('mai', 'lan'):
        head_back(ctx, g, who)
    sleeve = {'hs_nam': (SHIRT, SHIRT_S, False), 'hs_nu': (SHIRT, SHIRT_S, False),
              'ba_ba': (hx('#B98A5E'), hx('#9C7049'), True), 'lan': (hx('#B8304A'), hx('#92233A'), True)}[g['outfit']]
    near_head = {sd: hands[sd][1] < g['sh_y'] - 10 for sd in (-1, 1)}
    torso(ctx, g, g['outfit'])
    ends = {}
    for sd in (-1, 1):
        ends[sd] = arm(ctx, g, sd, hands[sd], *sleeve)
    if g['outfit'].startswith('hs'): khan_quang(ctx, g)
    elif g['outfit'] == 'ba_ba':
        stroke(ctx, lambda c: (c.move_to(-14, g['sh_y'] - 2), c.curve_to(-6, g['sh_y'] + 10, 8, g['sh_y'] + 10, 14, g['sh_y'] - 2)), hx('#9C7049'), 3)
    for sd in (-1, 1):
        if not near_head[sd]: hand(ctx, ends[sd][0], ends[sd][1], kinds[sd], sd)
    head(ctx, g, who, expr, seed)
    for sd in (-1, 1):
        if near_head[sd]: hand(ctx, ends[sd][0], ends[sd][1], kinds[sd], sd)
    ctx.restore()
    if a < 1: ctx.pop_group_to_source(); ctx.paint_with_alpha(a)

def head_back(ctx, g, who):
    """Phần tóc dài sau lưng (Mai, Lan) vẽ trước thân."""
    cx, cy = g['head']; rx, ry = g['rx'], g['ry']; hc = g['hair_c']
    if who == 'mai':
        shape(ctx, smooth([(cx - rx * .9, cy + ry * .5), (cx - rx * .98, cy + ry * 1.35), (cx - rx * .7, cy + ry * 1.75), (cx - rx * .35, cy + ry * 1.5),
                           (cx + rx * .35, cy + ry * 1.5), (cx + rx * .7, cy + ry * 1.75), (cx + rx * .98, cy + ry * 1.35), (cx + rx * .9, cy + ry * .5)]), hc, darker(hc, .3), (-4, -5))
