"""Bộ dùng chung cho các primitive: hệ màu trẻ em, chữ Nunito, khung bo góc, nhịp hoạt cảnh, biểu tượng nhỏ.
Tự chứa (không phụ thuộc lesson.py) để máy dựng nào cũng gọi được.

Giao diện chung của mọi primitive:  draw(ctx, spec, t, box)
  ctx  : cairo.Context (khung 1920x1080)
  spec : dict máy đọc (xem docstring từng module và PRIMS.md)
  t    : giây tính từ lúc primitive xuất hiện (dùng cho hoạt cảnh mặc định)
  box  : (x, y, w, h) vùng được vẽ; primitive tự co giãn theo box
Quy ước thời gian: spec["at"] là danh sách mốc giây (tính theo t) cho từng bước; thiếu thì chia đều theo spec["step_s"].
"""
import cairo, math

def hx(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

BG, BG2 = hx('#FFF7EA'), hx('#FDEBD0')
INK, INK2 = hx('#3D295C'), hx('#7A6A92')
ACC, ACC_L = hx('#FF7A1F'), hx('#FFC08F')
OK, OK_L = hx('#1AB36B'), hx('#BDEBD3')
HUH, HUH_L = hx('#8E7CC3'), hx('#DDD5F0')          # chỗ sai: tím nhạt, không dùng đỏ
BLUE, BLUE_L = hx('#3E8EDE'), hx('#CFE4F8')
YEL, YEL_L = hx('#F5B800'), hx('#FFF0B3')
WOOD, WOOD_D = hx('#E8B96A'), hx('#B07A45')
WHITE = (1, 1, 1)
PALETTE = [ACC, BLUE, OK, YEL, HUH, hx('#E86FA0')]

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, t0, d=0.35): return clamp((t - t0) / d) if d > 0 else float(t >= t0)
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return x * x * (3 - 2 * x)
def back(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def lerp(a, b, k): return a + (b - a) * k

def A(spec):
    """độ mờ: engine truyền spec['_a']; harness cũ dùng 'alpha'."""
    return spec.get('_a', spec.get('alpha', 1.0))

def tm(spec, name, default=None):
    """mốc giây của sự kiện `name`: ưu tiên khoá luc_<name> (engine đã quy về giây tương đối), rồi spec[name]['at'],
    rồi spec[name] nếu là số."""
    v = spec.get('luc_' + name)
    if isinstance(v, (int, float)) and not isinstance(v, bool): return v
    v = spec.get(name)
    if isinstance(v, dict): return v.get('at', default)
    if isinstance(v, (int, float)) and not isinstance(v, bool): return v
    return default

def steps(spec, n, t0=0.6, step_s=1.6):
    """Mốc giây của n bước: spec['at'] nếu có, không thì đều nhau."""
    at = spec.get('at')
    if at: out = list(at) + [at[-1] + step_s * (i + 1) for i in range(n - len(at))] if len(at) < n else list(at[:n])
    else:
        s = spec.get('buoc_s', spec.get('step_s', step_s)); t0 = spec.get('luc_dau', spec.get('t0', t0))
        out = [t0 + i * s for i in range(n)]
    for i in range(n):                                  # luc_b1, luc_b2… (engine quy "@cụm từ" về giây) ghi đè từng bước
        v = spec.get(f'luc_b{i + 1}')
        if isinstance(v, (int, float)) and not isinstance(v, bool): out[i] = v
    return out

def src(ctx, c, a=1.0): ctx.set_source_rgba(c[0], c[1], c[2], a)

def font(ctx, size, bold=True):
    ctx.select_font_face('Nunito', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def tw(ctx, s, size, bold=True):
    font(ctx, size, bold); return ctx.text_extents(s).x_advance

def text(ctx, s, x, y, size, col=INK, a=1.0, align='c', bold=True):
    """(x, y) = đường chân chữ."""
    if a <= 0 or s is None or s == '': return 0
    s = str(s); font(ctx, size, bold); w = ctx.text_extents(s).x_advance
    if align == 'c': x -= w / 2
    elif align == 'r': x -= w
    src(ctx, col, a); ctx.move_to(x, y); ctx.show_text(s); ctx.new_path(); return w

def ctext(ctx, s, x, y, size, col=INK, a=1.0, bold=True):
    """chữ căn giữa theo cả hai chiều quanh (x, y)."""
    return text(ctx, s, x, y + size * .35, size, col, a, 'c', bold)

def rrect(ctx, x, y, w, h, r):
    r = max(0, min(r, w / 2, h / 2))
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()

def card(ctx, x, y, w, h, fill=WHITE, stroke=INK, lw=5, r=28, a=1.0, shadow=True):
    if a <= 0: return
    if shadow:
        rrect(ctx, x + 8, y + 10, w, h, r); src(ctx, INK, .12 * a); ctx.fill()
    rrect(ctx, x, y, w, h, r); src(ctx, fill, a); ctx.fill_preserve(); src(ctx, stroke, a); ctx.set_line_width(lw); ctx.stroke()

def line(ctx, x0, y0, x1, y1, col=INK, lw=5, a=1.0, dash=None, cap=cairo.LINE_CAP_ROUND):
    if a <= 0: return
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); src(ctx, col, a); ctx.set_line_width(lw); ctx.set_line_cap(cap)
    if dash: ctx.set_dash(dash)
    ctx.stroke(); ctx.set_dash([])

def arrow_head(ctx, x, y, ang, s=22, col=INK, lw=5, a=1.0):
    for sg in (-1, 1):
        ctx.move_to(x, y); ctx.line_to(x - s * math.cos(ang + sg * .5), y - s * math.sin(ang + sg * .5))
    src(ctx, col, a); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def arrow(ctx, x0, y0, x1, y1, k=1.0, col=INK, lw=5, a=1.0, head=22):
    if k <= 0 or a <= 0: return
    xe, ye = lerp(x0, x1, k), lerp(y0, y1, k)
    line(ctx, x0, y0, xe, ye, col, lw, a)
    if k > .97: arrow_head(ctx, x1, y1, math.atan2(y1 - y0, x1 - x0), head, col, lw, a)

def hop(ctx, x0, x1, y, h, k, col=ACC, a=1.0, lw=6, label=None, size=34):
    """cung nhảy trên trục số (h<0 cong lên)."""
    if k <= 0 or a <= 0: return
    pts = [(x0 + (x1 - x0) * u, y + h * 4 * u * (1 - u)) for u in [i / 40 for i in range(41)]]
    m = max(2, int(round(len(pts) * clamp(k)))); ctx.move_to(*pts[0])
    for p in pts[1:m]: ctx.line_to(*p)
    src(ctx, col, a); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    if k >= .98:
        (px, py), (qx, qy) = pts[-3], pts[-1]; arrow_head(ctx, qx, qy, math.atan2(qy - py, qx - px), 18, col, lw, a)
    if label and k > .5:
        text(ctx, label, (x0 + x1) / 2, y + h - (12 if h < 0 else -size), size, col, a * clamp((k - .5) * 3))

def check(ctx, x, y, s, k, col=OK, a=1.0):
    if k <= 0: return
    pts = [(-0.5, 0.0), (-0.15, 0.35), (0.55, -0.45)]
    ctx.move_to(x + pts[0][0] * s, y + pts[0][1] * s)
    s1 = clamp(k * 2); s2 = clamp(k * 2 - 1)
    ctx.line_to(x + lerp(pts[0][0], pts[1][0], s1) * s, y + lerp(pts[0][1], pts[1][1], s1) * s)
    if s2 > 0: ctx.line_to(x + lerp(pts[1][0], pts[2][0], s2) * s, y + lerp(pts[1][1], pts[2][1], s2) * s)
    src(ctx, col, a); ctx.set_line_width(s * .16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()

def pulse(t, t0, dur=0.9):
    """nhấp 1 lần quanh t0: trả 0..1..0"""
    u = (t - t0) / dur
    return math.sin(math.pi * u) if 0 <= u <= 1 else 0.0

def fit(box, w, h, pad=0):
    """tỉ lệ và gốc để đặt một hình kích thước gốc w x h vào giữa box."""
    x, y, bw, bh = box; s = min((bw - 2 * pad) / w, (bh - 2 * pad) / h)
    return s, x + (bw - w * s) / 2, y + (bh - h * s) / 2

# ---------- biểu tượng nhỏ (vẽ trong hộp vuông cạnh s, tâm x,y) ----------
def icon(ctx, kind, x, y, s, a=1.0, col=None):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s / 100, s / 100)
    lw = 5
    if kind == 'tao':
        c = col or hx('#F26B5B')
        ctx.arc(-16, 6, 34, 0, 2 * math.pi); ctx.arc(16, 6, 34, 0, 2 * math.pi)
        src(ctx, c, a); ctx.fill()
        ctx.arc(-16, 6, 34, math.pi * .55, math.pi * 1.6); src(ctx, INK, a); ctx.set_line_width(lw); ctx.stroke()
        ctx.arc(16, 6, 34, -math.pi * .6, math.pi * .45); ctx.stroke()
        ctx.move_to(0, -24); ctx.curve_to(2, -34, 4, -40, 8, -44); src(ctx, WOOD_D, a); ctx.set_line_width(6); ctx.stroke()
        ctx.save(); ctx.translate(18, -36); ctx.rotate(-.5); ctx.scale(1, .5); ctx.arc(0, 0, 14, 0, 2 * math.pi); ctx.restore()
        src(ctx, OK, a); ctx.fill()
    elif kind == 'sao':
        c = col or YEL
        for i in range(10):
            r = 44 if i % 2 == 0 else 19; ang = -math.pi / 2 + i * math.pi / 5
            (ctx.line_to if i else ctx.move_to)(r * math.cos(ang), r * math.sin(ang) + 4)
        ctx.close_path(); src(ctx, c, a); ctx.fill_preserve(); src(ctx, INK, a); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    elif kind == 'hoa':
        c = col or hx('#E86FA0')
        for i in range(5):
            ang = i * 2 * math.pi / 5 - math.pi / 2
            ctx.arc(22 * math.cos(ang), 22 * math.sin(ang), 18, 0, 2 * math.pi); src(ctx, c, a); ctx.fill_preserve()
            src(ctx, INK, a); ctx.set_line_width(4); ctx.stroke()
        ctx.arc(0, 0, 13, 0, 2 * math.pi); src(ctx, YEL, a); ctx.fill_preserve(); src(ctx, INK, a); ctx.stroke()
    elif kind == 'bong':                                  # bóng tròn
        c = col or BLUE
        ctx.arc(0, 0, 40, 0, 2 * math.pi); src(ctx, c, a); ctx.fill_preserve(); src(ctx, INK, a); ctx.set_line_width(lw); ctx.stroke()
        ctx.arc(-13, -14, 9, 0, 2 * math.pi); src(ctx, WHITE, .7 * a); ctx.fill()
    elif kind == 'cham':                                  # chấm tròn đếm
        c = col or ACC
        ctx.arc(0, 0, 34, 0, 2 * math.pi); src(ctx, c, a); ctx.fill_preserve(); src(ctx, INK, a); ctx.set_line_width(lw); ctx.stroke()
    elif kind == 'tay':                                   # bàn tay 5 ngón (bảng nhân 5)
        c = col or hx('#FFDCC2')
        rrect(ctx, -30, -6, 60, 46, 18); src(ctx, c, a); ctx.fill_preserve(); src(ctx, INK, a); ctx.set_line_width(4); ctx.stroke()
        for i, (dx, L) in enumerate([(-24, 30), (-10, 40), (4, 42), (18, 36)]):
            rrect(ctx, dx - 6, -6 - L, 13, L + 12, 6.5); src(ctx, c, a); ctx.fill_preserve(); src(ctx, INK, a); ctx.stroke()
        ctx.save(); ctx.translate(-30, 14); ctx.rotate(-.9); rrect(ctx, -6, -30, 13, 34, 6.5); ctx.restore()
        src(ctx, c, a); ctx.fill_preserve(); src(ctx, INK, a); ctx.stroke()
    else:
        ctx.arc(0, 0, 36, 0, 2 * math.pi); src(ctx, col or ACC, a); ctx.fill()
    ctx.restore()
