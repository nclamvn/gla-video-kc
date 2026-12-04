"""Bộ vẽ nhân vật v2, đọc thông số từ cast.json (SOT).
Gốc toạ độ ở giữa hai bàn chân; đơn vị cục bộ (H = chiều cao đầu). Ánh sáng trên-trái, bóng cứng phải-dưới."""
import math, json, os, cairo

HERE = os.path.dirname(os.path.abspath(__file__))
CAST = json.load(open(os.path.join(HERE, "cast.json")))
ANIM_T = 0.0

def hexc(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
P = {k: hexc(v) for k, v in CAST["palette"].items()}
C = CAST["characters"]
LINE = P["line"]

def col(ctx, c, a=1.0):
    ctx.set_source_rgba(c[0], c[1], c[2], (c[3] if len(c) > 3 else 1.0) * a)

def darker(c, k=0.14): return tuple(x * (1 - k) for x in c[:3])
def lighter(c, k=0.2): return tuple(x + (1 - x) * k for x in c[:3])

# ---------------- tô có bóng cứng + viền
def shape(ctx, build, base, shade=None, d=(7, 5), lw=4.5, line=LINE, a=1.0):
    ctx.new_path(); build(ctx); p = ctx.copy_path()
    if base is not None:
        ctx.save(); ctx.new_path(); ctx.append_path(p); ctx.clip()
        col(ctx, shade if shade is not None else darker(base), a); ctx.paint()
        ctx.translate(-d[0], -d[1]); ctx.new_path(); build(ctx); col(ctx, base, a); ctx.fill()
        ctx.restore()
    if lw:
        ctx.new_path(); ctx.append_path(p); col(ctx, line, a); ctx.set_line_width(lw)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def flat(ctx, build, fill, lw=0, line=LINE, a=1.0):
    ctx.new_path(); build(ctx)
    if fill is not None:
        col(ctx, fill, a); ctx.fill_preserve() if lw else ctx.fill()
    if lw:
        col(ctx, line, a); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def stroke(ctx, build, c=LINE, lw=2.5, a=1.0):
    ctx.new_path(); build(ctx); col(ctx, c, a); ctx.set_line_width(lw)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()

def ell(cx, cy, rx, ry, rot=0.0):
    def b(ctx):
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    return b

def poly(pts, close=True):
    def b(ctx):
        ctx.move_to(*pts[0])
        for q in pts[1:]: ctx.line_to(*q)
        if close: ctx.close_path()
    return b

def taper(x0, y0, x1, y1, w0, w1):
    """Đoạn chi thon dần, hai đầu tròn."""
    def b(ctx):
        ang = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(ang), math.cos(ang)
        ctx.move_to(x0 + nx * w0 / 2, y0 + ny * w0 / 2); ctx.line_to(x1 + nx * w1 / 2, y1 + ny * w1 / 2)
        ctx.arc_negative(x1, y1, w1 / 2, ang + math.pi / 2, ang - math.pi / 2)
        ctx.line_to(x0 - nx * w0 / 2, y0 - ny * w0 / 2)
        ctx.arc_negative(x0, y0, w0 / 2, ang - math.pi / 2, ang + math.pi / 2)
        ctx.close_path()
    return b

def ik(sx, sy, tx, ty, L1, L2, bend):
    dx, dy = tx - sx, ty - sy; d = max(1e-3, math.hypot(dx, dy)); d2 = min(d, (L1 + L2) * 0.985)
    tx, ty = sx + dx / d * d2, sy + dy / d * d2
    a = math.acos(max(-1, min(1, (L1 * L1 + d2 * d2 - L2 * L2) / (2 * L1 * d2)))); b0 = math.atan2(ty - sy, tx - sx)
    sols = [(sx + L1 * math.cos(b0 + k * a), sy + L1 * math.sin(b0 + k * a)) for k in (1, -1)]
    e = min(sols, key=lambda q: q[0]) if bend < 0 else max(sols, key=lambda q: q[0])
    return e, (tx, ty)

# ---------------- hình học từng nhân vật (đơn vị cục bộ)
GEO = {   # chibi thấp (3/12, 20:42): thân và chân ngắn lại, đầu giữ nguyên; tay một đoạn, thả lỏng
    "mai": dict(top=-262, rx=56, ry=50, neck=(-168, -156, 20), sh=(-160, 36), arm=(-152, 34, 74, 21, 17),
                torso_bottom=-76, hip=34, leg=(14, -80, 25, 22)),
    "tun": dict(top=-248, rx=57, ry=50, neck=(-154, -142, 20), sh=(-146, 37), arm=(-138, 35, 70, 21, 17),
                torso_bottom=-66, hip=38, leg=(15, -70, 25, 22)),
    "ba":  dict(top=-306, rx=52, ry=47, neck=(-218, -206, 18), sh=(-210, 46), arm=(-202, 44, 90, 22, 18),
                torso_bottom=-92, hip=46, leg=(17, -96, 28, 24)),
    "lan": dict(top=-322, rx=50, ry=46, neck=(-234, -220, 18), sh=(-224, 46), arm=(-216, 44, 94, 22, 18),
                torso_bottom=-102, hip=46, leg=(17, -106, 28, 24)),
}

def head_center(who):
    g = GEO[who]; return 0, g["top"] + g["ry"]

# ---------------- khuôn mặt
def blink_k(seed):
    if ANIM_T <= 0: return 1.0
    t = (ANIM_T + seed * 1.37) % 3.9
    return 0.08 if t < 0.11 else 1.0

def eyes(ctx, cx, cy, rx, ry, who, expr, seed, look=(0, 0)):
    kid = who in ("mai", "tun")
    ex, ey = rx * 0.40, cy + ry * 0.22
    erx, ery = (rx * 0.19, ry * 0.27) if kid else (rx * 0.155, ry * 0.21)
    bl = blink_k(seed)
    brow_c = darker(hexc(C[who]["toc"]["mau"]), 0.0) if who not in ("ba",) else hexc("#9C948C")
    for s in (-1, 1):
        x = cx + s * ex
        if expr == "cuoi":
            stroke(ctx, lambda c: (c.arc(x, ey + ery * 0.5, erx * 1.05, math.pi * 1.12, math.pi * 1.88)), LINE, 4.2)
        elif bl < 0.5 or expr == "met" and False:
            stroke(ctx, lambda c: (c.move_to(x - erx, ey), c.curve_to(x - erx * 0.4, ey + ery * 0.35, x + erx * 0.4, ey + ery * 0.35, x + erx, ey)), LINE, 4)
        else:
            k = 1.18 if expr == "ngac_nhien" else 1.0
            # lòng trắng mỏng + tròng
            flat(ctx, ell(x, ey, erx * k, ery * k), (1, 1, 1), lw=0)
            pr = 0.62 if expr == "ngac_nhien" else 0.92
            ix, iy = x + look[0] * erx * 0.25, ey + look[1] * ery * 0.2
            g = cairo.LinearGradient(0, iy - ery, 0, iy + ery)
            g.add_color_stop_rgb(0, *P["eye"]); g.add_color_stop_rgb(0.65, *P["eye"]); g.add_color_stop_rgb(1, *P["eye_low"])
            ctx.new_path(); ell(ix, iy, erx * pr * k, ery * pr * k)(ctx); ctx.set_source(g); ctx.fill()
            flat(ctx, ell(ix + erx * 0.28, iy - ery * 0.32, erx * 0.30, erx * 0.30), (1, 1, 1))
            flat(ctx, ell(ix - erx * 0.30, iy + ery * 0.35, erx * 0.14, erx * 0.14), (1, 1, 1))
            # mí trên
            if expr in ("venh", "met"):
                lid = ey - ery * (0.05 if expr == "venh" else 0.15)
                flat(ctx, poly([(x - erx * 1.4, ey - ery * 1.6), (x + erx * 1.4, ey - ery * 1.6), (x + erx * 1.4, lid + (s * 2)), (x - erx * 1.4, lid - (s * 2))]), P["skin"])
                stroke(ctx, lambda c: (c.move_to(x - erx * 1.05, lid - s * 2), c.line_to(x + erx * 1.05, lid + s * 2)), LINE, 4)
            else:
                stroke(ctx, lambda c: c.arc(x, ey + ery * 0.15, erx * 1.08 * k, math.pi * 1.08, math.pi * 1.92), LINE, 4.4 if who in ("mai", "lan") else 3.6)
                if who == "lan":   # lông mi nhỏ ở đuôi mắt
                    ox = x + s * erx * 1.0
                    stroke(ctx, lambda c: (c.move_to(ox, ey - ery * 0.55), c.line_to(ox + s * erx * 0.45, ey - ery * 0.85)), LINE, 3)
        # lông mày
        by = ey - ery * (1.9 if kid else 2.2)
        lift = {"ngac_nhien": -ery * 0.6, "bankhoan": -ery * 0.25, "met": ery * 0.15}.get(expr, 0)
        tilt = {"bankhoan": -1, "met": -0.6, "venh": 0.9 if s > 0 else -0.4}.get(expr, 0) * ery * 0.35 * s
        stroke(ctx, lambda c: (c.move_to(x - erx * 1.0, by + lift + tilt), c.curve_to(x - erx * 0.3, by + lift - ery * 0.25, x + erx * 0.3, by + lift - ery * 0.25, x + erx * 1.0, by + lift - tilt)),
               brow_c, 4.2 if kid else 3.4)

def mouth(ctx, cx, cy, rx, ry, who, expr, m):
    my = cy + ry * 0.62; w = rx * (0.22 if who in ("mai", "tun") else 0.19)
    if expr == "cuoi": m = max(m, 0.75)
    if expr == "ngac_nhien" and m < 0.3:
        flat(ctx, ell(cx, my + 2, w * 0.45, w * 0.6), P["mouth"], lw=3.5); return
    if m > 0.12:
        h = w * (0.35 + 0.95 * m)
        def b(c):
            c.move_to(cx - w, my - 2); c.curve_to(cx - w * 0.6, my + h * 1.25, cx + w * 0.6, my + h * 1.25, cx + w, my - 2)
            c.curve_to(cx + w * 0.4, my + h * 0.1, cx - w * 0.4, my + h * 0.1, cx - w, my - 2); c.close_path()
        flat(ctx, b, P["mouth"], lw=3.5)
        ctx.save(); ctx.new_path(); b(ctx); ctx.clip()
        flat(ctx, ell(cx, my + h * 0.95, w * 0.55, h * 0.4), P["tongue"]); ctx.restore()
        ctx.new_path(); b(ctx); col(ctx, LINE); ctx.set_line_width(3.5); ctx.stroke()
    elif expr in ("met", "bankhoan"):
        stroke(ctx, lambda c: (c.move_to(cx - w * 0.7, my + 6), c.curve_to(cx - w * 0.3, my - 1, cx + w * 0.3, my - 1, cx + w * 0.7, my + 6)) if expr == "met"
               else (c.move_to(cx - w * 0.6, my + 3), c.curve_to(cx - w * 0.2, my - 3, cx + w * 0.2, my + 7, cx + w * 0.6, my)), LINE, 3.8)
    elif expr == "venh":
        stroke(ctx, lambda c: (c.move_to(cx - w * 0.6, my + 2), c.curve_to(cx - w * 0.1, my + 7, cx + w * 0.4, my + 5, cx + w * 0.8, my - 6)), LINE, 3.8)
    else:
        stroke(ctx, lambda c: (c.move_to(cx - w * 0.7, my - 1), c.curve_to(cx - w * 0.3, my + w * 0.55, cx + w * 0.3, my + w * 0.55, cx + w * 0.7, my - 1)), LINE, 3.8)

def head_shape(cx, cy, rx, ry, who):
    jaw = 0.96 if who in ("mai", "tun") else 0.92
    def b(c):
        c.move_to(cx, cy - ry)
        c.curve_to(cx + rx * 0.62, cy - ry, cx + rx, cy - ry * 0.55, cx + rx, cy - ry * 0.02)
        c.curve_to(cx + rx, cy + ry * 0.5, cx + rx * 0.62, cy + ry * jaw, cx, cy + ry)
        c.curve_to(cx - rx * 0.62, cy + ry * jaw, cx - rx, cy + ry * 0.5, cx - rx, cy - ry * 0.02)
        c.curve_to(cx - rx, cy - ry * 0.55, cx - rx * 0.62, cy - ry, cx, cy - ry); c.close_path()
    return b

# ---------------- tóc
def hair_back(ctx, who, cx, cy, rx, ry):
    h = C[who]["toc"]; hc, hs = hexc(h["mau"]), hexc(h["bong"])
    if who == "mai":
        sw = math.sin(ANIM_T * 2.4) * 0.07
        ctx.save(); ctx.translate(cx + rx * 0.78, cy - ry * 0.72); ctx.rotate(0.15 + sw)
        def b(c):
            c.move_to(-10, -8); c.curve_to(30, -30, 66, -6, 64, 34); c.curve_to(62, 62, 44, 84, 30, 96)
            c.curve_to(34, 70, 26, 46, 10, 30); c.curve_to(0, 20, -10, 10, -10, -8); c.close_path()
        shape(ctx, b, hc, hs, d=(-6, 4))
        stroke(ctx, lambda c: (c.move_to(30, -10), c.curve_to(50, 4, 54, 30, 46, 58)), hexc(h["sang"]), 4)
        ctx.restore()
    elif who == "ba":
        shape(ctx, ell(cx, cy - ry * 1.08, rx * 0.42, ry * 0.36), hc, hs)
        stroke(ctx, lambda c: c.arc(cx, cy - ry * 1.08, rx * 0.22, math.pi * 1.1, math.pi * 1.7), lighter(hc, 0.6), 3)
    elif who == "lan":
        shape(ctx, ell(cx + rx * 0.82, cy + ry * 0.55, rx * 0.26, ry * 0.22), hc, hs)

def hair_front(ctx, who, cx, cy, rx, ry):
    h = C[who]["toc"]; hc, hs, hl = hexc(h["mau"]), hexc(h["bong"]), hexc(h["sang"])
    if who == "mai":
        def b(c):
            c.move_to(cx - rx - 3, cy + ry * 0.42)
            c.curve_to(cx - rx - 8, cy - ry * 0.6, cx - rx * 0.6, cy - ry - 12, cx + rx * 0.05, cy - ry - 10)
            c.curve_to(cx + rx * 0.7, cy - ry - 8, cx + rx + 8, cy - ry * 0.5, cx + rx + 3, cy + ry * 0.35)
            c.curve_to(cx + rx * 0.86, cy + ry * 0.1, cx + rx * 0.78, cy - ry * 0.2, cx + rx * 0.66, cy - ry * 0.32)
            c.curve_to(cx + rx * 0.3, cy - ry * 0.3, cx - rx * 0.2, cy - ry * 0.28, cx - rx * 0.62, cy - ry * 0.02)   # mái lệch mềm
            c.curve_to(cx - rx * 0.4, cy - ry * 0.4, cx - rx * 0.1, cy - ry * 0.52, cx + rx * 0.1, cy - ry * 0.56)
            c.curve_to(cx - rx * 0.35, cy - ry * 0.52, cx - rx * 0.7, cy - ry * 0.3, cx - rx * 0.82, cy + ry * 0.05)
            c.curve_to(cx - rx * 0.86, cy + ry * 0.2, cx - rx * 0.9, cy + ry * 0.32, cx - rx - 3, cy + ry * 0.42); c.close_path()
        shape(ctx, b, hc, hs, d=(5, 4))
        stroke(ctx, lambda c: c.arc(cx - rx * 0.12, cy - ry * 0.18, rx * 0.72, math.pi * 1.18, math.pi * 1.48), hl, 6)
        # nơ đỏ ở chân đuôi ngựa
        rc = hexc(C["mai"]["khan"]["mau"]); bx, by = cx + rx * 0.72, cy - ry * 0.78
        shape(ctx, poly([(bx, by), (bx - 16, by - 13), (bx - 18, by + 9)]), rc, darker(rc), d=(2, 2), lw=3.5)
        shape(ctx, poly([(bx, by), (bx + 16, by - 15), (bx + 19, by + 7)]), rc, darker(rc), d=(2, 2), lw=3.5)
        shape(ctx, ell(bx, by, 6, 6), rc, darker(rc), d=(1, 1), lw=3.5)
    elif who == "tun":
        def b(c):
            c.move_to(cx - rx - 2, cy + ry * 0.12)
            c.curve_to(cx - rx - 6, cy - ry * 0.55, cx - rx * 0.75, cy - ry * 0.95, cx - rx * 0.45, cy - ry * 1.02)
            c.curve_to(cx - rx * 0.2, cy - ry * 1.14, cx + rx * 0.3, cy - ry * 1.16, cx + rx * 0.72, cy - ry * 0.92)
            c.curve_to(cx + rx * 0.95, cy - ry * 0.7, cx + rx + 6, cy - ry * 0.3, cx + rx + 2, cy + ry * 0.1)
            c.curve_to(cx + rx * 0.92, cy - ry * 0.1, cx + rx * 0.82, cy - ry * 0.3, cx + rx * 0.66, cy - ry * 0.42)
            c.curve_to(cx + rx * 0.5, cy - ry * 0.28, cx + rx * 0.36, cy - ry * 0.3, cx + rx * 0.28, cy - ry * 0.48)
            c.curve_to(cx + rx * 0.16, cy - ry * 0.26, cx - rx * 0.04, cy - ry * 0.26, cx - rx * 0.12, cy - ry * 0.46)
            c.curve_to(cx - rx * 0.26, cy - ry * 0.24, cx - rx * 0.48, cy - ry * 0.26, cx - rx * 0.56, cy - ry * 0.42)
            c.curve_to(cx - rx * 0.66, cy - ry * 0.28, cx - rx * 0.74, cy - ry * 0.16, cx - rx * 0.8, cy - ry * 0.12)
            c.curve_to(cx - rx * 0.8, cy - ry * 0.2, cx - rx * 0.86, cy + ry * 0.0, cx - rx - 2, cy + ry * 0.12); c.close_path()
        shape(ctx, b, hc, hs, d=(5, 4))
        # chỏm tóc dựng trên đỉnh
        def ck(c):
            c.move_to(cx + rx * 0.02, cy - ry * 1.12); c.curve_to(cx + rx * 0.1, cy - ry * 1.45, cx + rx * 0.35, cy - ry * 1.5, cx + rx * 0.42, cy - ry * 1.38)
            c.curve_to(cx + rx * 0.28, cy - ry * 1.36, cx + rx * 0.2, cy - ry * 1.25, cx + rx * 0.2, cy - ry * 1.1); c.close_path()
        shape(ctx, ck, hc, hs, d=(2, 2))
        stroke(ctx, lambda c: c.arc(cx - rx * 0.1, cy - ry * 0.35, rx * 0.62, math.pi * 1.22, math.pi * 1.45), hl, 6)
    elif who == "ba":
        def b(c):
            c.move_to(cx - rx - 3, cy + ry * 0.2)
            c.curve_to(cx - rx - 7, cy - ry * 0.7, cx - rx * 0.55, cy - ry - 8, cx, cy - ry - 7)
            c.curve_to(cx + rx * 0.55, cy - ry - 8, cx + rx + 7, cy - ry * 0.7, cx + rx + 3, cy + ry * 0.2)
            c.curve_to(cx + rx * 0.88, cy - ry * 0.05, cx + rx * 0.7, cy - ry * 0.48, cx + rx * 0.05, cy - ry * 0.62)
            c.line_to(cx, cy - ry * 0.55)
            c.curve_to(cx - rx * 0.7, cy - ry * 0.48, cx - rx * 0.88, cy - ry * 0.05, cx - rx - 3, cy + ry * 0.2); c.close_path()
        shape(ctx, b, hc, hs, d=(5, 4))
        stroke(ctx, lambda c: (c.move_to(cx, cy - ry - 6), c.line_to(cx, cy - ry * 0.58)), hs, 2.5)
        for s in (-1, 1):
            stroke(ctx, lambda c: c.arc(cx + s * rx * 0.45, cy - ry * 0.5, rx * 0.35, math.pi * 1.25, math.pi * 1.6), hs, 2.2)
    elif who == "lan":
        def b(c):
            c.move_to(cx - rx - 2, cy + ry * 0.25)
            c.curve_to(cx - rx - 6, cy - ry * 0.7, cx - rx * 0.5, cy - ry - 7, cx, cy - ry - 6)
            c.curve_to(cx + rx * 0.5, cy - ry - 7, cx + rx + 6, cy - ry * 0.7, cx + rx + 2, cy + ry * 0.25)
            c.curve_to(cx + rx * 0.86, cy, cx + rx * 0.62, cy - ry * 0.52, cx + rx * 0.06, cy - ry * 0.6)
            c.line_to(cx, cy - ry * 0.52)
            c.curve_to(cx - rx * 0.62, cy - ry * 0.52, cx - rx * 0.86, cy, cx - rx - 2, cy + ry * 0.25); c.close_path()
        shape(ctx, b, hc, hs, d=(5, 4))

def non_la(ctx, cx, cy, rx, ry):
    n = C["lan"]["non"]; nc, ns = hexc(n["mau"]), hexc(n["bong"])
    rim_y = cy - ry * 0.62; RX = rx * 1.62; RY = ry * 0.2; apex = (cx + 4, rim_y - ry * 1.55)
    def cone(c):
        c.move_to(cx - RX, rim_y); c.line_to(*apex); c.line_to(cx + RX, rim_y)
        c.curve_to(cx + RX * 0.6, rim_y + RY * 1.6, cx - RX * 0.6, rim_y + RY * 1.6, cx - RX, rim_y); c.close_path()
    shape(ctx, cone, nc, ns, d=(10, 0))
    for k in range(1, 5):
        f = k / 5.0
        stroke(ctx, lambda c: (c.move_to(apex[0] + (cx - RX - apex[0]) * f, apex[1] + (rim_y - apex[1]) * f),
                               c.curve_to(apex[0] - RX * 0.5 * f, apex[1] + (rim_y - apex[1]) * f + RY * 1.4 * f,
                                          apex[0] + RX * 0.5 * f, apex[1] + (rim_y - apex[1]) * f + RY * 1.4 * f,
                                          apex[0] + (cx + RX - apex[0]) * f, apex[1] + (rim_y - apex[1]) * f)), ns, 2.2)
    return rim_y

def face_and_head(ctx, who, expr="vui", m=0.0, seed=0, look=(0, 0), cx=None, cy=None):
    g = GEO[who]
    if cx is None: cx, cy = head_center(who)
    rx, ry = g["rx"], g["ry"]
    skin, sks = P["skin"], P["skin_shade"]
    hair_back(ctx, who, cx, cy, rx, ry)
    for s in (-1, 1):                       # tai
        shape(ctx, ell(cx + s * rx * 0.97, cy + ry * 0.16, rx * 0.17, ry * 0.24), skin, sks, d=(2, 2), lw=4)
        stroke(ctx, lambda c: c.arc(cx + s * rx * 0.98, cy + ry * 0.16, rx * 0.08, math.pi * (0.6 if s > 0 else -0.4), math.pi * (1.4 if s > 0 else 0.4)), sks, 2.5)
    shape(ctx, head_shape(cx, cy, rx, ry, who), skin, sks, d=(8, 6), lw=4.5)
    # má hồng, mũi
    for s in (-1, 1):
        flat(ctx, ell(cx + s * rx * 0.6, cy + ry * 0.5, rx * 0.17, ry * 0.1), P["blush"], a=0.55)
    flat(ctx, ell(cx, cy + ry * 0.42, rx * 0.045, ry * 0.03), darker(sks, 0.12))
    if who == "ba":                         # nếp cười
        for s in (-1, 1):
            stroke(ctx, lambda c: c.arc(cx + s * rx * 0.62, cy + ry * 0.12, rx * 0.12, math.pi * (1.6 if s > 0 else 1.0), math.pi * (2.0 if s > 0 else 1.4)), darker(sks, 0.2), 2.2)
    eyes(ctx, cx, cy, rx, ry, who, expr, seed, look)
    mouth(ctx, cx, cy, rx, ry, who, expr, m)
    hair_front(ctx, who, cx, cy, rx, ry)
    if who == "ba":                         # kính tròn
        kc = hexc(C["ba"]["kinh"]); ey = cy + ry * 0.22
        for s in (-1, 1):
            flat(ctx, ell(cx + s * rx * 0.40, ey, rx * 0.25, rx * 0.25), (1, 1, 1, 0.18), lw=3.2, line=kc)
        stroke(ctx, lambda c: (c.move_to(cx - rx * 0.12, ey - 2), c.curve_to(cx - 4, ey - 7, cx + 4, ey - 7, cx + rx * 0.12, ey - 2)), kc, 3)
    if who == "lan":
        rim = non_la(ctx, cx, cy, rx, ry)
        q = hexc(C["lan"]["non"]["quai"])
        for s in (-1, 1):
            stroke(ctx, lambda c: (c.move_to(cx + s * rx * 0.86, cy + ry * 0.5), c.curve_to(cx + s * rx * 0.7, cy + ry * 0.95, cx + s * rx * 0.35, cy + ry * 1.1, cx, cy + ry * 1.1)), darker(q, 0.15), 2.4)

# ---------------- thân, chân, tay
POSES = {   # đích bàn tay (trái, phải): (ra ngoài, xuống) theo tỉ lệ chiều dài tay, tính từ vai; âm = vào trong / lên
    "dung": (None, None),
    "vay": (None, (0.35, -0.85)),
    "chi": (None, (0.9, 0.3)),
    "om": ((-0.5, 0.5), (-0.5, 0.5)),
    "like": (None, (0.1, 0.55)),
    "nghi": (None, (0.22, -0.95)),
    "hoan_ho": ((0.45, -0.85), (0.45, -0.85)),
    "be": ((-0.25, 0.62), (-0.25, 0.62)),
    "xach": ((0.3, 0.92), None),
    "can": (None, (0.05, 0.62)),
}

def hand(ctx, x, y, ang, s=1.0, kind="open", side=1):
    """Bàn tay găng nhỏ có ngón cái, hướng theo cánh tay."""
    skin, sks = P["skin"], P["skin_shade"]
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang - math.pi / 2); ctx.scale(s * side, s)
    if kind == "thumb":
        ctx.restore(); ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
        shape(ctx, lambda c: (c.move_to(-5, -4), c.line_to(-5, -26), c.arc(0, -26, 5, math.pi, 0), c.line_to(5, -4), c.close_path()), skin, sks, d=(1, 1), lw=3.5)
        shape(ctx, lambda c: (c.move_to(-12, -6), c.line_to(12, -6), c.curve_to(14, 10, 8, 16, 0, 16), c.curve_to(-8, 16, -14, 10, -12, -6), c.close_path()), skin, sks, d=(2, 2), lw=3.5)
    elif kind == "point":
        shape(ctx, ell(0, 4, 11, 10), skin, sks, d=(2, 2), lw=3.5)
        shape(ctx, lambda c: (c.move_to(-3, 8), c.line_to(-3, 26), c.arc(0, 26, 3.5, math.pi, 0), c.line_to(4, 8), c.close_path()), skin, sks, d=(1, 1), lw=3.2)
    else:
        shape(ctx, ell(0, 6, 13, 13.5), skin, sks, d=(2, 2), lw=3.8)
        stroke(ctx, lambda c: c.arc(-6, 6, 5, math.pi * 0.6, math.pi * 1.3), darker(sks, 0.15), 2.2)
    ctx.restore()

def body(ctx, who, pose="dung", held=None, seed=0):
    g = GEO[who]; c_ = C[who]
    skin, sks = P["skin"], P["skin_shade"]
    shy, shw = g["sh"]; tb = g["torso_bottom"]; hip = g["hip"]
    lx, ltop, lw0, lw1 = g["leg"]
    # chân
    for s in (-1, 1):
        if who in ("mai", "tun"):
            shape(ctx, taper(s * lx, ltop, s * (lx + 1), -16, lw0, lw1), skin, sks, d=(3, 0))
            if who == "mai":
                shape(ctx, taper(s * (lx + 0.5), -44, s * (lx + 1), -16, lw1 + 2, lw1 + 1), hexc(c_["tat"]), (0.86, 0.87, 0.92), d=(3, 0), lw=3.5)
                sc = hexc(c_["giay"])
                shape(ctx, ell(s * (lx + 7), -9, 19, 10), sc, darker(sc), d=(2, 3), lw=4)
                stroke(ctx, lambda c: (c.move_to(s * (lx - 4), -16), c.line_to(s * (lx + 12), -16)), darker(sc, 0.3), 2.5)
            else:
                dc = hexc(c_["dep"])
                shape(ctx, ell(s * (lx + 6), -2, 19, 6), dc, darker(dc), d=(1, 2), lw=3.5)
                shape(ctx, ell(s * (lx + 6), -10, 15, 9), skin, sks, d=(2, 2), lw=3.5)
                stroke(ctx, lambda c: (c.move_to(s * (lx - 6), -10), c.line_to(s * (lx + 16), -12)), dc, 5)
                stroke(ctx, lambda c: (c.move_to(s * (lx - 7), -6), c.line_to(s * (lx - 8), -22)), dc, 4.5)
        else:
            q = c_["quan"]; qc, qs = hexc(q["mau"]), hexc(q["bong"])
            shape(ctx, poly([(s * 4, ltop), (s * (lx + lw0 / 2 + 6), ltop), (s * (lx + lw1 / 2 + 4), -14), (s * (lx - lw1 / 2 - 2), -14)]), qc, qs, d=(4, 0), lw=4)
            dc = hexc(c_["dep"])
            shape(ctx, ell(s * (lx + 6), -10, 15, 8), skin, sks, d=(1, 1), lw=3.5)
            shape(ctx, ell(s * (lx + 7), -3, 20, 6.5), dc, darker(dc), d=(1, 2), lw=3.5)
    # váy / quần soóc (trước thân dưới)
    if who == "mai":
        v = c_["vay"]; vc, vs = hexc(v["mau"]), hexc(v["bong"])
        def sk(c):
            c.move_to(-hip + 2, tb - 10); c.line_to(hip - 2, tb - 10); c.line_to(hip + 14, tb + 42)
            for k in range(8): c.line_to(hip + 16 - (k + 1) * (2 * hip + 32) / 8, tb + 42 + (5 if k % 2 == 0 else 0))
            c.close_path()
        shape(ctx, sk, vc, vs, d=(8, 0))
        for k in range(1, 5): stroke(ctx, lambda c: (c.move_to(-hip + 6 + k * (2 * hip - 12) / 5, tb - 4), c.line_to(-hip - 10 + k * (2 * hip + 20) / 5, tb + 40)), vs, 2.5)
    if who == "tun":
        q = c_["quan"]; qc, qs = hexc(q["mau"]), hexc(q["bong"])
        shape(ctx, poly([(-hip + 2, tb - 12), (hip - 2, tb - 12), (hip + 6, tb + 34), (3, tb + 34), (0, tb + 20), (-3, tb + 34), (-hip - 6, tb + 34)]), qc, qs, d=(6, 0))
    # thân áo
    ac = hexc(c_["ao"]["mau"]); asd = hexc(c_["ao"]["bong"])
    nk0, nk1, nkw = g["neck"]
    shape(ctx, poly([(-nkw / 2, nk0), (nkw / 2, nk0), (nkw / 2 + 1, nk1 + 6), (-nkw / 2 - 1, nk1 + 6)]), skin, darker(sks, 0.05), d=(-6, 4), lw=4)
    flare = 6 if who in ("ba", "lan") else 4
    def torso(c):
        c.move_to(-shw + 6, shy); c.curve_to(-shw - 4, shy + 4, -shw - 6, shy + 30, -shw + 2, shy + 60)
        c.curve_to(-hip + 2, (shy + tb) / 2 + 20, -hip - flare, tb - 10, -hip - flare, tb)
        c.line_to(hip + flare, tb); c.curve_to(hip + flare, tb - 10, hip - 2, (shy + tb) / 2 + 20, shw - 2, shy + 60)
        c.curve_to(shw + 6, shy + 30, shw + 4, shy + 4, shw - 6, shy); c.curve_to(shw * 0.4, shy - 6, -shw * 0.4, shy - 6, -shw + 6, shy); c.close_path()
    shape(ctx, torso, ac, asd, d=(9, 0))
    if who == "tun":                        # sọc áo
        ctx.save(); ctx.new_path(); torso(ctx); ctx.clip()
        so = hexc(c_["ao"]["soc"])
        for k in range(7): ctx.rectangle(-80, shy + 18 + k * 13, 160, 6); col(ctx, so, 0.9); ctx.fill()
        ctx.restore(); ctx.new_path(); torso(ctx); col(ctx, LINE); ctx.set_line_width(4.5); ctx.stroke()
        stroke(ctx, lambda c: c.arc(0, shy - 2, 12, 0.15 * math.pi, 0.85 * math.pi), LINE, 3.5)
    if who == "mai":                        # cổ đức + túi + khăn quàng
        for s in (-1, 1):
            shape(ctx, poly([(0, shy + 14), (s * 15, shy - 4), (s * 22, shy + 10), (s * 6, shy + 24)]), (1, 1, 1), (0.88, 0.89, 0.95), d=(1, 1), lw=3.5)
        flat(ctx, poly([(-22, shy + 30), (-8, shy + 30), (-8, shy + 46), (-22, shy + 46)]), None, lw=2.5, line=asd)
        k = c_["khan"]; kc, ks = hexc(k["mau"]), hexc(k["bong"])
        shape(ctx, poly([(-4, shy + 22), (-20, shy + 70), (-8, shy + 66), (0, shy + 30)]), kc, ks, d=(2, 1), lw=3.5)
        shape(ctx, poly([(4, shy + 22), (18, shy + 66), (7, shy + 64), (0, shy + 30)]), kc, ks, d=(2, 1), lw=3.5)
        shape(ctx, ell(0, shy + 20, 8, 7), kc, ks, d=(1, 1), lw=3.5)
        for s in (-1, 1):
            shape(ctx, poly([(s * 6, shy + 16), (s * 18, shy + 0), (s * 22, shy + 5), (s * 9, shy + 22)]), kc, ks, d=(1, 1), lw=3)
    if who in ("ba", "lan"):                # áo cánh: nẹp giữa, khuy, xẻ tà
        kc = hexc(c_["ao"]["khuy"])
        stroke(ctx, lambda c: (c.move_to(0, shy + 10), c.line_to(0, tb)), asd, 3)
        for k in range(5): shape(ctx, ell(0, shy + 24 + k * (tb - shy - 40) / 4, 4.2, 4.2), kc, darker(kc), d=(1, 1), lw=2)
        for s in (-1, 1):
            stroke(ctx, lambda c: (c.move_to(s * (hip + flare - 2), tb), c.line_to(s * (hip + 1), tb - 40)), LINE, 3)
        if who == "lan":
            shape(ctx, poly([(-10, shy - 4), (10, shy - 4), (11, shy + 8), (-11, shy + 8)]), ac, asd, d=(1, 0), lw=3.5)
        else:
            stroke(ctx, lambda c: c.arc(0, shy - 4, 13, 0.1 * math.pi, 0.9 * math.pi), LINE, 3.5)
        for s in (-1, 1):                    # túi áo
            stroke(ctx, lambda c: (c.move_to(s * 14, tb - 44), c.line_to(s * 36, tb - 44)), asd, 3)
    # tay
    ay, ax, L, w0, w1 = g["arm"]
    tL, tR = POSES.get(pose, (None, None))
    kid = True
    Lt = L
    hands = []
    for s, tgt in ((-1, tL), (1, tR)):
        sx, sy = s * ax, ay
        if tgt is None: tx, ty = sx + s * Lt * 0.40, sy + Lt * 0.92   # tay thả lỏng, chếch ra khỏi thân
        else: tx, ty = sx + s * tgt[0] * Lt, sy + tgt[1] * Lt
        if kid:
            dx, dy = tx - sx, ty - sy; d = max(1e-3, math.hypot(dx, dy)); Lk = min(d, L)
            hx, hy = sx + dx / d * Lk, sy + dy / d * Lk
            shape(ctx, taper(sx, sy, hx, hy, w0, w1), skin, sks, d=(2, 2), lw=4)
            fr = {"mai": 0.34, "tun": 0.34, "ba": 0.9, "lan": 0.62}[who]; ex_ = {"mai": 9, "tun": 9, "ba": 3, "lan": 4}[who]
            mx, my = sx + dx / d * Lk * fr, sy + dy / d * Lk * fr
            shape(ctx, taper(sx, sy, mx, my, w0 + ex_, w0 + ex_ - (2 if fr < 0.5 else 4)), ac, asd, d=(2, 2), lw=4)
            if who == "lan":                 # nếp xắn tay áo
                stroke(ctx, lambda c: (c.move_to(mx - 12 * dy / d, my + 12 * dx / d), c.line_to(mx + 12 * dy / d, my - 12 * dx / d)), asd, 3)
            if who == "tun":
                stroke(ctx, lambda c: (c.move_to(sx + dx / d * Lk * 0.17 - 6, sy + dy / d * Lk * 0.17), c.line_to(sx + dx / d * Lk * 0.17 + 6, sy + dy / d * Lk * 0.17)), hexc(c_["ao"]["soc"]), 4)
            ang = math.atan2(dy, dx)
        else:
            (ex, ey), (hx, hy) = ik(sx, sy, tx, ty, L[0], L[1], s)
            shape(ctx, taper(sx, sy, ex, ey, w0 + 6, w0 + 3), ac, asd, d=(2, 2), lw=4)
            if who == "lan":                  # xắn tay áo tới khuỷu
                shape(ctx, taper(ex, ey, hx, hy, w1, w1 - 1), skin, sks, d=(2, 2), lw=4)
                shape(ctx, ell(ex, ey, w0 * 0.62, w0 * 0.42, math.atan2(ey - sy, ex - sx)), ac, asd, d=(1, 1), lw=3.5)
            else:
                shape(ctx, taper(ex, ey, hx, hy, w0 + 3, w1 + 2), ac, asd, d=(2, 2), lw=4)
            ang = math.atan2(hy - ey, hx - ex)
        hands.append((hx, hy, ang, s))
    if held: held(ctx, hands)
    kinds = {"like": "thumb", "chi": "open", "nghi": "open"}
    for hx, hy, ang, s in hands:
        kind = kinds.get(pose, "open") if s > 0 else "open"
        hand(ctx, hx, hy, ang, 1.0, kind, s)
    if who == "ba" and pose in ("dung", "xach") and held is None:
        hx, hy = hands[0][0], hands[0][1]; lc = hexc(C["ba"]["lan_may"])
        stroke(ctx, lambda c: c.arc(hx, hy + 12, 30, math.pi * 1.05, math.pi * 1.95), darker(lc, 0.3), 6)
        shape(ctx, lambda c: (c.move_to(hx - 42, hy + 14), c.line_to(hx + 42, hy + 14), c.curve_to(hx + 38, hy + 60, hx + 26, hy + 72, hx, hy + 72), c.curve_to(hx - 26, hy + 72, hx - 38, hy + 60, hx - 42, hy + 14), c.close_path()), lc, darker(lc), d=(4, 2), lw=4)
        for k in range(1, 4): stroke(ctx, lambda c: (c.move_to(hx - 40 + k * 3, hy + 14 + k * 14), c.line_to(hx + 40 - k * 3, hy + 14 + k * 14)), darker(lc, 0.25), 2.5)
    return hands

def draw(ctx, who, x, y, s=1.0, expr="vui", m=0.0, pose="dung", flip=False, held=None, seed=0, a=1.0, look=(0, 0), wob=0.0):
    if a <= 0: return
    if a < 1: ctx.push_group()
    # bóng đổ dưới chân
    ctx.save(); ctx.translate(x, y + 4 * s); ctx.scale(70 * s, 11 * s); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0.25, 0.15, 0.15, 0.18); ctx.fill()
    ctx.save(); ctx.translate(x, y); ctx.rotate(wob); ctx.scale(-s if flip else s, s)
    hands = body(ctx, who, pose, held, seed)
    g = GEO[who]; cx, cy = head_center(who)
    if who == "ba": cy += 4
    face_and_head(ctx, who, expr, m, seed, look, cx, cy)
    if pose in ("nghi", "vay"):            # bàn tay chạm đầu: vẽ lại trước mặt tóc
        hx, hy, ang, sd = hands[1]; hand(ctx, hx, hy, ang, 1.0, "open", sd)
    ctx.restore()
    if a < 1: ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    return hands

def height(who):
    return -GEO[who]["top"]
