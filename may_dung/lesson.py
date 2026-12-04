"""Máy dựng video bài học cho học sinh (bộ chuẩn 1000 video): hệ màu trẻ em, Nunito, bánh chia phần, phân số xếp chồng,
đồng hồ cát + đếm 3-2-1. Dùng chung cho mọi video phân số; mỗi video là một tệp cảnh riêng gọi các hàm ở đây."""
import cairo, math, sys
sys.path.insert(0, '/home/claude/qb/cast')
import chars3 as C2

W, H, FPS = 1920, 1080, 30
SAFE_X, SAFE_Y = 64, 56

def hx(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

BG, BG2 = hx('#FFF7EA'), hx('#FDEBD0')
INK, INK2 = hx('#3D295C'), hx('#7A6A92')
ACC, ACC_L = hx('#FF7A1F'), hx('#FFC08F')
OK, OK_L = hx('#1AB36B'), hx('#BDEBD3')
HUH = hx('#8E7CC3')            # màu "khoan đã" cho chỗ sai: tím nhạt, không dùng đỏ
CAKE, CAKE_E = hx('#FBE3B4'), hx('#E8B96A')
WHITE = (1, 1, 1)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, t0, d=0.35): return clamp((t - t0) / d) if d > 0 else float(t >= t0)
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def back(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def lerp(a, b, k): return a + (b - a) * k

def src(ctx, c, a=1.0): ctx.set_source_rgba(c[0], c[1], c[2], a)

def font(ctx, size, bold=True):
    ctx.select_font_face('Nunito', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def tw(ctx, s, size, bold=True):
    font(ctx, size, bold); return ctx.text_extents(s).x_advance

def text(ctx, s, x, y, size, col=INK, a=1.0, align='c', bold=True):
    if a <= 0 or not s: return 0
    font(ctx, size, bold); w = ctx.text_extents(s).x_advance
    if align == 'c': x -= w / 2
    elif align == 'r': x -= w
    src(ctx, col, a); ctx.move_to(x, y); ctx.show_text(s); ctx.new_path(); return w

def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()

def card(ctx, x, y, w, h, fill=WHITE, stroke=INK, lw=5, r=28, a=1.0, shadow=True):
    if a <= 0: return
    if shadow:
        rrect(ctx, x + 8, y + 10, w, h, r); src(ctx, INK, .12 * a); ctx.fill()
    rrect(ctx, x, y, w, h, r); src(ctx, fill, a); ctx.fill_preserve(); src(ctx, stroke, a); ctx.set_line_width(lw); ctx.stroke()

def background(ctx):
    src(ctx, BG); ctx.paint()
    g = cairo.RadialGradient(W * .5, H * .35, 100, W * .5, H * .5, 1200)
    g.add_color_stop_rgba(0, 1, 1, 1, .55); g.add_color_stop_rgba(1, *BG2, 1); ctx.set_source(g); ctx.paint()
    src(ctx, hx('#F3D9B1')); ctx.rectangle(0, 960, W, 120); ctx.fill()          # mặt bàn
    src(ctx, hx('#E9C793')); ctx.rectangle(0, 960, W, 8); ctx.fill()

def chip(ctx, s, a=1.0):
    w = tw(ctx, s, 30) + 84
    rrect(ctx, SAFE_X, SAFE_Y, w, 58, 29); src(ctx, WHITE, a); ctx.fill_preserve(); src(ctx, INK, a); ctx.set_line_width(3); ctx.stroke()
    ctx.arc(SAFE_X + 30, SAFE_Y + 29, 9, 0, 2 * math.pi); src(ctx, HUH, a); ctx.fill()
    text(ctx, s, SAFE_X + 48, SAFE_Y + 40, 30, INK, a, 'l')

# ---------- phân số xếp chồng ----------
def frac_w(ctx, n, d, size):
    return max(tw(ctx, str(n), size), tw(ctx, str(d), size)) + size * .36

def frac(ctx, n, d, x, y, size, col=INK, a=1.0, ncol=None, dcol=None, na=None, da=None):
    """(x, y) = tâm vạch ngang."""
    if a <= 0: return
    w = frac_w(ctx, n, d, size)
    ctx.move_to(x - w / 2, y); ctx.line_to(x + w / 2, y); src(ctx, col, a); ctx.set_line_width(size * .075)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    text(ctx, str(n), x, y - size * .16, size, ncol or col, a * (1 if na is None else na))
    text(ctx, str(d), x, y + size * .80, size, dcol or col, a * (1 if da is None else da))

def eq(ctx, toks, cx, y, size, a=1.0, gap=None):
    """toks: list ('f', n, d, opts) | ('o', s, opts). Trả về vị trí tâm từng token. Căn giữa tại cx."""
    gap = gap or size * .34
    ws = [frac_w(ctx, t[1], t[2], size) if t[0] == 'f' else tw(ctx, t[1], size) for t in toks]
    tot = sum(ws) + gap * (len(toks) - 1); x = cx - tot / 2; pos = []
    for t, w in zip(toks, ws):
        o = t[-1] if isinstance(t[-1], dict) else {}
        c = x + w / 2; pos.append(c); ta = a * o.get('a', 1)
        if t[0] == 'f':
            frac(ctx, t[1], t[2], c, y, size, o.get('col', INK), ta, o.get('ncol'), o.get('dcol'), o.get('na'), o.get('da'))
        else:
            text(ctx, t[1], c, y + size * .33, size, o.get('col', INK), ta)
        x += w + gap
    return pos, ws

# ---------- bánh tròn chia phần ----------
def pie(ctx, cx, cy, r, parts, fills, a=1.0, cut=1.0, scale=1.0, extra_cuts=0, extra_k=0.0):
    """fills: list màu (hoặc None) theo thứ tự phần, bắt đầu từ đỉnh, theo chiều kim đồng hồ.
    extra_cuts: chia mỗi phần thành nhiều phần nhỏ hơn, nét cắt mới hiện dần theo extra_k."""
    if a <= 0: return
    r *= scale
    ctx.arc(cx + 10, cy + 14, r, 0, 2 * math.pi); src(ctx, INK, .12 * a); ctx.fill()
    ctx.arc(cx, cy, r, 0, 2 * math.pi); src(ctx, CAKE, a); ctx.fill()
    n = len(fills)
    for i, f in enumerate(fills):
        if f is None: continue
        a0 = -math.pi / 2 + 2 * math.pi * i / n; a1 = a0 + 2 * math.pi / n
        ctx.move_to(cx, cy); ctx.arc(cx, cy, r, a0, a1); ctx.close_path(); src(ctx, f[:3], a * (f[3] if len(f) > 3 else 1)); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(parts):
        ang = -math.pi / 2 + 2 * math.pi * i / parts
        ctx.move_to(cx, cy); ctx.line_to(cx + r * cut * math.cos(ang), cy + r * cut * math.sin(ang))
    src(ctx, INK, a); ctx.set_line_width(5); ctx.stroke()
    if extra_cuts and extra_k > 0:
        for i in range(parts):
            for j in range(1, extra_cuts):
                ang = -math.pi / 2 + 2 * math.pi * (i + j / extra_cuts) / parts
                ctx.move_to(cx, cy); ctx.line_to(cx + r * extra_k * math.cos(ang), cy + r * extra_k * math.sin(ang))
        src(ctx, INK, a); ctx.set_line_width(4); ctx.set_dash([14, 10]); ctx.stroke(); ctx.set_dash([])
    ctx.arc(cx, cy, r, 0, 2 * math.pi); src(ctx, CAKE_E, a); ctx.set_line_width(14); ctx.stroke()
    ctx.arc(cx, cy, r + 7, 0, 2 * math.pi); src(ctx, INK, a); ctx.set_line_width(5); ctx.stroke()

def sectors(parts, shaded, col=ACC, extra=None):
    out = [col if i < shaded else None for i in range(parts)]
    if extra:
        for i, c in extra.items(): out[i] = c
    return out

# ---------- dấu hiệu ----------
def qmark(ctx, x, y, s, col=HUH, a=1.0, t=0.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(t * 3) * .08); ctx.scale(s, s)
    text(ctx, '?', 0, 0, 160, col, a); ctx.restore()

def check(ctx, x, y, s, k, col=OK, a=1.0):
    if k <= 0: return
    pts = [(-0.5, 0.0), (-0.15, 0.35), (0.55, -0.45)]
    ctx.move_to(x + pts[0][0] * s, y + pts[0][1] * s)
    seg1 = clamp(k * 2); seg2 = clamp(k * 2 - 1)
    ctx.line_to(x + lerp(pts[0][0], pts[1][0], seg1) * s, y + lerp(pts[0][1], pts[1][1], seg1) * s)
    if seg2 > 0: ctx.line_to(x + lerp(pts[1][0], pts[2][0], seg2) * s, y + lerp(pts[1][1], pts[2][1], seg2) * s)
    src(ctx, col, a); ctx.set_line_width(s * .16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()

def arc_arrow(ctx, x0, x1, y, h, k, col=ACC, a=1.0, lw=7, label=None):
    """mũi tên cong nối hai token (h<0: cong lên)."""
    if k <= 0: return
    pts = [(x0 + (x1 - x0) * u, y + h * 4 * u * (1 - u)) for u in [i / 40 for i in range(41)]]
    m = max(2, int(len(pts) * k)); ctx.move_to(*pts[0])
    for p in pts[1:m]: ctx.line_to(*p)
    src(ctx, col, a); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    if k >= .98:
        (px, py), (qx, qy) = pts[-2], pts[-1]; ang = math.atan2(qy - py, qx - px)
        for s in (-1, 1):
            ctx.move_to(qx, qy); ctx.line_to(qx - 22 * math.cos(ang + s * .5), qy - 22 * math.sin(ang + s * .5))
        ctx.stroke()
    if label and k > .5:
        text(ctx, label, (x0 + x1) / 2, y + h - (14 if h < 0 else -44), 46, col, a * clamp((k - .5) * 3))

def hourglass(ctx, x, y, s, k, t, a=1.0):
    """k: 0→1 cát chảy hết."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(t * 2) * .03); ctx.scale(s, s)
    for yy in (-110, 110):
        rrect(ctx, -70, yy - 12, 140, 24, 10); src(ctx, hx('#B07A45'), a); ctx.fill_preserve(); src(ctx, INK, a); ctx.set_line_width(5); ctx.stroke()
    def glass():
        ctx.move_to(-55, -98); ctx.curve_to(-55, -30, -8, -14, -8, 0); ctx.curve_to(-8, 14, -55, 30, -55, 98)
        ctx.line_to(55, 98); ctx.curve_to(55, 30, 8, 14, 8, 0); ctx.curve_to(8, -14, 55, -30, 55, -98); ctx.close_path()
    glass(); src(ctx, WHITE, .85 * a); ctx.fill()
    ctx.save(); glass(); ctx.clip()
    top = 1 - k; src(ctx, ACC_L, a)
    if top > 0: ctx.rectangle(-60, -10 - 80 * top, 120, 80 * top); ctx.fill()
    ctx.rectangle(-60, 96 - 80 * k, 120, 80 * k); ctx.fill()
    if 0 < k < 1: ctx.rectangle(-3, -6, 6, 100); ctx.fill()
    ctx.restore()
    glass(); src(ctx, INK, a); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()

def char(ctx, who, x, y, s, expr='vui', pose='dung', t=0.0, seed=0, a=1.0, flip=False, bob=True):
    C2.ANIM_T = t
    dy = math.sin(t * 2.2 + seed) * 3 * s if bob else 0
    C2.draw(ctx, who, x, y + dy, s, expr, 0.0, pose, flip=flip, seed=seed, a=a)

def banner(ctx, s, y, a=1.0, size=58, col=INK, fill=WHITE, stroke=INK):
    if a <= 0: return
    w = tw(ctx, s, size) + 96
    card(ctx, W / 2 - w / 2, y, w, size * 1.9, fill, stroke, 5, size * .95, a)
    text(ctx, s, W / 2, y + size * 1.28, size, col, a)
