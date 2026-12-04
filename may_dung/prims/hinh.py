"""Hình học phẳng và hình khối.
spec: {"shapes": [ {...}, … ]} hoặc một shape đơn. Toạ độ (u, v) trong [0, 1] của hình vuông lớn nhất đặt giữa box.
Mỗi shape:
  kind: "diem" | "doan" | "goc" | "tam_giac" | "tu_giac" | "tron" | "hop" | "lap_phuong"
  at  : giây bắt đầu vẽ (nét chạy dần 0,8 s);  col: "ink"|"acc"|"ok"|"huh"|"blue";  fill: true
  diem    : p, label
  doan    : p, q, labels: ["A","B"], do_dai: "4 cm"
  goc     : dinh (u,v), deg (độ mở), rot (độ, hướng tia thứ nhất, 0 = sang phải, dương = quay ngược kim đồng hồ),
            l1, l2 (độ dài tia), mark: "auto" (vuông nếu 90°, cung nếu khác) | "cung" | None,
            eke: {"at": giây} — đặt ê-ke vào đỉnh: khít (góc vuông, dấu tích xanh) hoặc hở (tô tím phần hở)
  tam_giac / tu_giac: pts [(u,v)…], labels, mark_vuong: true → tự đánh dấu mọi góc 90° (code tính tích vô hướng)
  tron    : tam (u,v), r, ban_kinh: true
  hop     : dai, rong, cao (đơn vị tương đối), lap_phuong: cạnh — phối cảnh xiên 45°, cạnh khuất nét đứt
"""
import math
try:
    from ._kit import *
except ImportError:
    from _kit import *

COLS = {'ink': INK, 'acc': ACC, 'ok': OK, 'huh': HUH, 'blue': BLUE}

class M:
    def __init__(self, box):
        x, y, w, h = box; self.s = min(w, h); self.ox = x + w / 2 - self.s / 2; self.oy = y + h / 2 - self.s / 2
    def __call__(self, p): return (self.ox + p[0] * self.s, self.oy + p[1] * self.s)

def ray_pts(V, rot, L):
    a = math.radians(rot); return (V[0] + L * math.cos(a), V[1] - L * math.sin(a))

def angle_at(P, Q, R):
    """góc PQR (độ) — dùng cho test và tự đánh dấu góc vuông."""
    v1 = (P[0] - Q[0], P[1] - Q[1]); v2 = (R[0] - Q[0], R[1] - Q[1])
    d = v1[0] * v2[0] + v1[1] * v2[1]; n = math.hypot(*v1) * math.hypot(*v2)
    return math.degrees(math.acos(max(-1, min(1, d / n))))

def polyline(ctx, pts, k, closed=False):
    P = pts + ([pts[0]] if closed else [])
    seg = [math.dist(P[i], P[i + 1]) for i in range(len(P) - 1)]; tot = sum(seg); left = tot * clamp(k)
    ctx.move_to(*P[0])
    for i, L in enumerate(seg):
        if left <= 0: break
        u = min(1, left / L); ctx.line_to(lerp(P[i][0], P[i + 1][0], u), lerp(P[i][1], P[i + 1][1], u)); left -= L

def right_mark(ctx, Q, P, R, s, col, a):
    ux, uy = (P[0] - Q[0]), (P[1] - Q[1]); n = math.hypot(ux, uy); ux, uy = ux / n * s, uy / n * s
    vx, vy = (R[0] - Q[0]), (R[1] - Q[1]); n = math.hypot(vx, vy); vx, vy = vx / n * s, vy / n * s
    ctx.move_to(Q[0] + ux, Q[1] + uy); ctx.line_to(Q[0] + ux + vx, Q[1] + uy + vy); ctx.line_to(Q[0] + vx, Q[1] + vy)
    src(ctx, col, a); ctx.set_line_width(4); ctx.stroke()

def arc_mark(ctx, Q, a0, a1, r, col, a):
    ctx.arc_negative(Q[0], Q[1], r, -math.radians(a0), -math.radians(a1)) if a1 > a0 else ctx.arc(Q[0], Q[1], r, -math.radians(a0), -math.radians(a1))
    src(ctx, col, a); ctx.set_line_width(4); ctx.stroke()

def eke(ctx, V, rot, s, col_fill, a):
    """ê ke: tam giác vuông đặc, góc vuông tại V, một cạnh dọc tia thứ nhất, cạnh kia vuông góc (ngược kim đồng hồ)."""
    p1 = ray_pts(V, rot, s); p2 = ray_pts(V, rot + 90, s)
    ctx.new_path(); ctx.move_to(*V); ctx.line_to(*p1); ctx.line_to(*p2); ctx.close_path()
    src(ctx, col_fill, .55 * a); ctx.fill_preserve(); src(ctx, INK, a); ctx.set_line_width(4); ctx.stroke()
    right_mark(ctx, V, p1, p2, s * .12, INK, a)

def draw_shape(ctx, sh, t, m, box, a_, spec=None, idx=0):
    spec = spec or {}
    t_start = spec.get(f'luc_s{idx + 1}', sh.get('at', spec.get('luc_ve', .2)))
    kind = sh['kind']; c = COLS.get(sh.get('col', 'ink'), INK); k = eio(prog(t, t_start, sh.get('dur', .8)))
    if k <= 0: return
    lw = sh.get('lw', 7)
    if kind == 'diem':
        P = m(sh['p']); ctx.arc(*P, 9 * back(k), 0, 2 * math.pi); src(ctx, c, a_); ctx.fill()
        if sh.get('label'): text(ctx, sh['label'], P[0] + 22, P[1] - 14, 40, c, a_ * k, 'l')
    elif kind == 'doan':
        P, Q = m(sh['p']), m(sh['q']); polyline(ctx, [P, Q], k); src(ctx, c, a_); ctx.set_line_width(lw); ctx.set_line_cap(1); ctx.stroke()
        for pt, lab in zip((P, Q), sh.get('labels', [])):
            ctx.arc(*pt, 8, 0, 2 * math.pi); src(ctx, INK, a_); ctx.fill(); text(ctx, lab, pt[0], pt[1] + 50, 38, INK, a_ * k)
        if sh.get('do_dai') and k >= 1: text(ctx, sh['do_dai'], (P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2 - 22, 36, ACC, a_)
    elif kind == 'goc':
        V = m(sh['dinh']); s = m.s; rot = sh.get('rot', 0); deg = sh['deg']
        A = ray_pts(V, rot, s * sh.get('l1', .4)); B = ray_pts(V, rot + deg, s * sh.get('l2', .4))
        polyline(ctx, [A, V, B], k); src(ctx, c, a_); ctx.set_line_width(lw); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke()
        ctx.arc(*V, 8, 0, 2 * math.pi); src(ctx, INK, a_); ctx.fill()
        mk = sh.get('mark', 'auto')
        if k >= 1 and mk:
            if (mk == 'auto' and abs(deg - 90) < 1e-6) or mk == 'vuong': right_mark(ctx, V, A, B, s * .07, ACC, a_)
            else: arc_mark(ctx, V, rot, rot + deg, s * .09, ACC, a_)
        for pt, lab in zip((A, V, B), sh.get('labels', [])):
            if lab: text(ctx, lab, pt[0], pt[1] + (58 if pt is V else -24), 50, INK, a_ * k)
        ek = sh.get('eke')
        if ek is not None:
            te = spec.get(f'luc_eke{idx + 1}', spec.get('luc_eke', ek.get('at', 1.5))); ke = eo(prog(t, te, .6))
            if ke > 0:
                ss = s * .3; Vd = (V[0] - (1 - ke) * 80, V[1] + (1 - ke) * 80)
                fits = abs(deg - 90) < 1e-6
                eke(ctx, Vd, rot, ss, OK_L if fits else HUH_L, a_ * ke)
                if ke >= 1:
                    if fits: check(ctx, V[0] + ss * .55 * math.cos(math.radians(rot + 45)), V[1] - ss * .55 * math.sin(math.radians(rot + 45)), ss * .35, eo(prog(t, te + .7, .4)), OK, a_)
                    else:
                        # tô phần hở giữa cạnh ê-ke và tia thứ hai
                        P2 = ray_pts(V, rot + 90, ss); P3 = ray_pts(V, rot + deg, ss)
                        ctx.move_to(*V); ctx.line_to(*P2); ctx.line_to(*P3); ctx.close_path(); src(ctx, HUH, .35 * a_); ctx.fill()
    elif kind in ('tam_giac', 'tu_giac'):
        P = [m(p) for p in sh['pts']]
        polyline(ctx, P, k, True)
        if sh.get('fill') and k >= 1:
            ctx.new_path(); ctx.move_to(*P[0]); [ctx.line_to(*p) for p in P[1:]]; ctx.close_path(); src(ctx, c, .18 * a_); ctx.fill()
            polyline(ctx, P, 1, True)
        src(ctx, c, a_); ctx.set_line_width(lw); ctx.set_line_join(1); ctx.set_line_cap(1); ctx.stroke()
        n = len(P)
        if sh.get('mark_vuong', True) and k >= 1:
            for i in range(n):
                if abs(angle_at(sh['pts'][i - 1], sh['pts'][i], sh['pts'][(i + 1) % n]) - 90) < .5:
                    right_mark(ctx, P[i], P[i - 1], P[(i + 1) % n], m.s * .05, ACC, a_)
        cx_ = sum(p[0] for p in P) / n; cy_ = sum(p[1] for p in P) / n
        for p, lab in zip(P, sh.get('labels', [])):
            dx, dy = p[0] - cx_, p[1] - cy_; d = math.hypot(dx, dy) or 1
            ctext(ctx, lab, p[0] + dx / d * 44, p[1] + dy / d * 44, 48, INK, a_ * k)
    elif kind == 'tron':
        Cc = m(sh['tam']); r = sh['r'] * m.s
        ctx.arc(Cc[0], Cc[1], r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * k); src(ctx, c, a_); ctx.set_line_width(lw); ctx.stroke()
        if sh.get('ban_kinh') and k >= 1:
            ctx.arc(*Cc, 8, 0, 2 * math.pi); src(ctx, INK, a_); ctx.fill()
            line(ctx, Cc[0], Cc[1], Cc[0] + r, Cc[1], ACC, 5, a_)
            text(ctx, 'O', Cc[0] - 26, Cc[1] + 12, 34, INK, a_)
    elif kind in ('hop', 'lap_phuong'):
        if kind == 'lap_phuong': L = Wd = Hd = sh.get('canh', .4)
        else: L, Wd, Hd = sh.get('dai', .5), sh.get('rong', .3), sh.get('cao', .3)
        o = sh.get('goc', (.25, .75)); dx, dy = Wd * .5 * math.cos(math.radians(45)), Wd * .5 * math.sin(math.radians(45))
        def P(a, b, cc): return m((o[0] + a * L + b * dx, o[1] - cc * Hd - b * dy))
        V = {(a, b, cc): P(a, b, cc) for a in (0, 1) for b in (0, 1) for cc in (0, 1)}
        edges = [((0,0,0),(1,0,0)),((0,0,1),(1,0,1)),((0,1,1),(1,1,1)),((0,1,0),(1,1,0)),
                 ((0,0,0),(0,0,1)),((1,0,0),(1,0,1)),((1,1,0),(1,1,1)),((0,1,0),(0,1,1)),
                 ((0,0,0),(0,1,0)),((1,0,0),(1,1,0)),((1,0,1),(1,1,1)),((0,0,1),(0,1,1))]
        hidden = {((0,1,0),(1,1,0)), ((0,1,0),(0,1,1)), ((0,0,0),(0,1,0))}
        if sh.get('fill', True) and k >= 1:
            for face, col_ in (([(0,0,0),(1,0,0),(1,0,1),(0,0,1)], .22), ([(0,0,1),(1,0,1),(1,1,1),(0,1,1)], .12), ([(1,0,0),(1,1,0),(1,1,1),(1,0,1)], .32)):
                ctx.move_to(*V[face[0]]); [ctx.line_to(*V[f]) for f in face[1:]]; ctx.close_path(); src(ctx, c if c != INK else BLUE, col_ * a_); ctx.fill()
        n = int(len(edges) * k + .999)
        for e in edges[:n]:
            hd = e in hidden
            line(ctx, *V[e[0]], *V[e[1]], c, lw * (.6 if hd else 1), a_ * (.6 if hd else 1), dash=[14, 12] if hd else None)

def draw(ctx, spec, t, box):
    a_ = A(spec); m = M(box)
    for i, sh in enumerate(spec.get('shapes', [spec] if 'kind' in spec else [])):
        draw_shape(ctx, sh, t, m, box, a_, spec, i)
