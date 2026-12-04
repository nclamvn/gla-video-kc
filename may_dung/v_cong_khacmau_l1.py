"""TH_04_SO_PS_CONG_KHACMAU__L1 · Lỗi: cộng tử với tử, mẫu với mẫu. Mốc thời gian lấy từ căn từ của bản giọng A."""
AUDIO = "audio/CONG_KHACMAU_L1.mp3"
import math
from lesson import *

VO = 0.6                       # giọng bắt đầu sau 0,6 s
def T(x): return x + VO
VOICE_END = T(29.2)
Q_SIL0, Q_SIL1 = VOICE_END + 0.3, VOICE_END + 3.3      # 3 giây lặng của câu hỏi
END = Q_SIL1 + 0.8
CUTS = [0, T(6.75), T(14.45), T(23.0), END]            # ranh giới 4 cảnh
XF = 0.22
CHIP = 'Lỗi hay gặp'
SUBS = [(0.07, 5.04, 'Tũn tính một phần hai cộng một phần tư: cộng tử được hai, cộng mẫu được sáu.'),
        (5.28, 6.6, 'Tũn viết hai phần sáu.'),
        (6.94, 9.84, 'Trên hình: riêng một phần hai đã là nửa cái bánh.'),
        (10.08, 11.76, 'Còn hai phần sáu chưa tới nửa.'),
        (12.0, 14.36, 'Cộng thêm mà lại nhỏ đi, vô lý.'),
        (14.63, 17.64, 'Quy đồng trước: một phần hai bằng hai phần tư.'),
        (17.92, 22.84, 'Rồi cộng tử, giữ mẫu: hai phần tư cộng một phần tư bằng ba phần tư.'),
        (23.12, 25.8, 'Nhớ nhé: quy đồng trước, cộng tử sau.'),
        (26.08, 29.2, 'Đố con: một phần ba cộng một phần sáu bằng bao nhiêu?')]
MOC = [(0.0, 'thay_loi'), (CUTS[1], 'kiem_hinh'), (CUTS[2], 'cach_dung'), (CUTS[3], 'cau_hoi'), (Q_SIL0, 'lang_3s')]

# ---------------- cảnh 1: Tũn làm sai
def s1(ctx, t):
    background(ctx); chip(ctx, CHIP)
    ka = eo(prog(t, T(0.2), .5))
    card(ctx, 250, 230, 980, 520, WHITE, INK, 6, 36, ka)
    k_eq = back(prog(t, T(0.25), .45)); k_n = eo(prog(t, T(2.56), .6)); k_d = eo(prog(t, T(3.84), .6))
    toks = [('f', 1, 2, {}), ('o', '+', {}), ('f', 1, 4, {}), ('o', '=', {'a': clamp(k_n * 3)}),
            ('f', 2, 6, {'ncol': ACC, 'dcol': ACC, 'na': clamp(k_n * 2), 'da': clamp(k_d * 2), 'col': INK, 'a': clamp(k_n * 3)})]
    if ka > 0:
        ctx.save(); ctx.translate(740, 520); s = .9 + .1 * k_eq; ctx.scale(s, s); ctx.translate(-740, -520)
        pos, _ = eq(ctx, toks, 740, 500, 120, ka)
        arc_arrow(ctx, pos[0], pos[2], 375, -60, k_n, ACC, ka, 7, '+')
        arc_arrow(ctx, pos[0], pos[2], 640, 60, k_d, ACC, ka, 7, '+')
        ctx.restore()
        qa = eo(prog(t, T(6.0), .4)); qmark(ctx, 1150, 330, .55, HUH, qa, t)
    writing = T(5.28) <= t
    char(ctx, 'tun', 1520, 965, 1.75, 'venh' if writing else 'cuoi', 'like' if writing else 'chi', t, 1, flip=True)

# ---------------- cảnh 2: kiểm bằng hình
def s2(ctx, t):
    background(ctx); chip(ctx, CHIP)
    kl = back(prog(t, T(6.94), .5)); kr = back(prog(t, T(10.08), .5))
    pie(ctx, 560, 560, 230, 2, sectors(2, 1), clamp(kl * 1.5), 1, max(.01, kl))
    frac(ctx, 1, 2, 560, 225, 96, INK, clamp(kl * 1.5))
    pie(ctx, 1220, 560, 230, 6, sectors(6, 2), clamp(kr * 1.5), 1, max(.01, kr))
    frac(ctx, 2, 6, 1220, 225, 96, ACC, clamp(kr * 1.5))
    kh = eo(prog(t, T(10.88), .6))            # vạch nửa bánh trên bánh phải
    if kh > 0:
        ctx.set_dash([18, 12]); ctx.move_to(1220, 560 - 250 * kh); ctx.line_to(1220, 560 + 250 * kh)
        src(ctx, HUH); ctx.set_line_width(8); ctx.stroke(); ctx.set_dash([])
        # nửa bánh: viền tím nhạt ôm nửa phải
        ctx.arc(1220, 560, 262, -math.pi / 2, -math.pi / 2 + math.pi * kh); src(ctx, HUH, .9); ctx.set_line_width(10); ctx.stroke()
    kb = back(prog(t, T(12.0), .45))
    if kb > 0: banner(ctx, 'Cộng thêm mà lại nhỏ đi?', 838, clamp(kb * 1.4), 56, INK)
    qmark(ctx, 890, 600, .8, HUH, eo(prog(t, T(13.6), .4)), t)
    char(ctx, 'tun', 1690, 965, 1.25, 'bankhoan' if t > T(12.0) else 'ngac_nhien', 'nghi', t, 1, flip=True)

# ---------------- cảnh 3: cách đúng
def s3(ctx, t):
    background(ctx); chip(ctx, CHIP)
    kb = back(prog(t, T(14.63), .45)); banner(ctx, 'Quy đồng trước', 120, clamp(kb * 1.4), 52, INK)
    kc = eo(prog(t, T(15.68), 1.0))            # cắt đôi mỗi nửa
    kadd = eo(prog(t, T(20.64), .6))          # thêm một phần tư
    if kc < 1:
        fills = sectors(2, 1); parts, ex = 2, (2, kc)
    else:
        fills = [ACC, ACC, (*OK, kadd) if kadd > 0 else None, None]; parts, ex = 4, (0, 0)
    pie(ctx, 600, 590, 260, parts, fills, 1, 1, 1, ex[0], ex[1])
    # vế phải: các bước
    k1 = eo(prog(t, T(16.48), .5)); k2 = eo(prog(t, T(19.92), .5)); kr = eo(prog(t, T(21.76), .5))
    if k2 <= 0:
        eq(ctx, [('f', 1, 2, {}), ('o', '=', {'a': k1}), ('f', 2, 4, {'a': k1, 'ncol': ACC})], 1370, 520, 120)
    else:
        a0 = 1 - clamp(k2 * 2); k2n = clamp(k2 * 2 - 1)
        if a0 > 0: eq(ctx, [('f', 1, 2, {}), ('o', '=', {}), ('f', 2, 4, {'ncol': ACC})], 1370, 520 - 120 * k2, 120, a0)
        eq(ctx, [('f', 2, 4, {'ncol': ACC}), ('o', '+', {}), ('f', 1, 4, {'ncol': OK}), ('o', '=', {'a': kr}),
                 ('f', 3, 4, {'a': kr, 'col': OK, 'ncol': OK, 'dcol': OK})], 1370, 520 + 40 * (1 - k2n), 110, k2n)
        if kr > 0:
            rrect(ctx, 1180, 760, 380, 76, 38); src(ctx, OK_L, kr); ctx.fill()
            text(ctx, 'giữ mẫu số 4', 1370, 812, 40, INK, kr)
    check(ctx, 1745, 360, 70, eo(prog(t, T(22.2), .5)))
    char(ctx, 'tun', 1760, 965, 1.15, 'cuoi' if t > T(21.76) else 'vui', 'like' if t > T(21.76) else 'dung', t, 1, flip=True)

# ---------------- cảnh 4: chốt + câu hỏi + 3 giây lặng
def s4(ctx, t):
    background(ctx); chip(ctx, CHIP)
    kb = back(prog(t, T(23.36), .45)); banner(ctx, 'Quy đồng trước, cộng tử sau', 120, clamp(kb * 1.4), 58, INK, OK_L, INK)
    kq = back(prog(t, T(26.24), .5))
    if kq > 0:
        a = clamp(kq * 1.4)
        card(ctx, 360, 330, 1000, 420, WHITE, INK, 6, 40, a)
        text(ctx, 'Đố con', 860, 420, 50, INK2, a)
        eq(ctx, [('f', 1, 3, {}), ('o', '+', {}), ('f', 1, 6, {}), ('o', '=', {}), ('o', '?', {'col': ACC})], 860, 560, 120, a)
    kh = eo(prog(t, Q_SIL0 - .3, .3))
    if kh > 0:
        sand = clamp((t - Q_SIL0) / 3.0)
        hourglass(ctx, 1500, 560, 1.0, sand, t, kh)
        n = 3 - int(clamp(t - Q_SIL0, 0, 2.999))
        if Q_SIL0 <= t < Q_SIL1:
            ph = (t - Q_SIL0) % 1.0; s = 1.25 - .25 * eo(ph * 3)
            ctx.save(); ctx.translate(1500, 820); ctx.scale(s, s); text(ctx, str(n), 0, 30, 96, ACC, 1 - .4 * ph); ctx.restore()
    char(ctx, 'mai', 1760, 965, 1.15, 'bankhoan', 'nghi', t, 2, flip=True)

SCENES = [s1, s2, s3, s4]

def frame(ctx, t):
    i = max(j for j in range(4) if CUTS[j] <= t)
    SCENES[i](ctx, t)
    if i < 3 and t > CUTS[i + 1] - XF:          # mờ chéo sang cảnh sau
        k = (t - (CUTS[i + 1] - XF)) / XF
        ctx.push_group(); SCENES[i + 1](ctx, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(clamp(k))
    if t < .35: src(ctx, BG, 1 - t / .35); ctx.paint()
    if t > END - .45: src(ctx, BG, clamp((t - (END - .45)) / .45)); ctx.paint()
