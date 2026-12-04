"""Sơ đồ đoạn thẳng (giải toán có lời văn) và thẻ tóm tắt.
spec (kieu "tong_hieu", mặc định):
  lon, be     : hai số (số lớn, số bé) — độ dài đoạn tỉ lệ đúng theo số
  ten         : ["Số lớn", "Số bé"] hoặc ["Mai", "Tũn"]
  tong, hieu  : true → vẽ ngoặc tổng (bên phải, ôm cả hai đoạn) và đánh dấu phần hiệu (tô cam trên đoạn lớn)
  at          : giây hiện đoạn;  bot_hieu: {"at": giây} — phần hiệu mờ đi, còn hai đoạn bằng nhau (= hai lần số bé)
  them_hieu: {"at": giây} — đoạn bé kéo dài thêm phần hiệu, thành hai lần số lớn (cách tìm số lớn trước)
  don_vi      : "quyển" …
kieu "tom_tat": dong: ["Tổng: 50 quyển", "Hiệu: 10 quyển", "Mỗi bạn: ? quyển"], at
kieu "phan" (rút về đơn vị / gấp mấy lần): doan: [{"ten": "…", "phan": 3, "gia_tri": "?"}], at — đoạn chia phần bằng nhau
"""
import math
try:
    from ._kit import *
except ImportError:
    from _kit import *

def seg(ctx, x0, y, L, col, a=1.0, h=52):
    rrect(ctx, x0, y - h / 2, L, h, 10); src(ctx, col, a); ctx.fill_preserve(); src(ctx, INK, a); ctx.set_line_width(4); ctx.stroke()

def brace_v(ctx, x, y0, y1, k, col=ACC, a=1.0, label=None, size=46):
    if k <= 0: return
    m = (y0 + y1) / 2; d = 26
    ctx.move_to(x, y0); ctx.curve_to(x + d, y0, x, m, x + d, m); ctx.curve_to(x, m, x + d, y1, x, y1)
    src(ctx, col, a * k); ctx.set_line_width(5); ctx.stroke()
    if label: text(ctx, label, x + d + 16, m + size * .35, size, col, a * k, 'l')

def brace_h(ctx, x0, x1, y, k, col=ACC, a=1.0, label=None, size=44, up=True):
    if k <= 0: return
    s = -1 if up else 1; m = (x0 + x1) / 2; d = 22 * s
    ctx.move_to(x0, y); ctx.curve_to(x0, y + d, m, y, m, y + d); ctx.curve_to(m, y, x1, y + d, x1, y)
    src(ctx, col, a * k); ctx.set_line_width(4); ctx.stroke()
    if label: text(ctx, label, m, y + d * 2.2 + (0 if up else size * .6), size, col, a * k)

def draw(ctx, spec, t, box):
    x, y, w, h = box; a_ = A(spec); kd = spec.get('kieu', 'tong_hieu')
    if kd == 'tom_tat':
        lines = spec['dong']; lh = 70
        card(ctx, x, y, w, 40 + lh * len(lines), WHITE, INK, 5, 24, a_)
        text(ctx, 'Tóm tắt', x + 30, y - 14, 32, INK2, a_, 'l')
        for i, s in enumerate(lines):
            k = eo(prog(t, spec.get('luc_ve', spec.get('at', .3)) + i * .6, .4))
            text(ctx, s, x + 36, y + 20 + lh * i + lh * .62, 44, ACC if '?' in s else INK, a_ * k, 'l')
        return
    if kd == 'phan':
        rows = spec['doan']; u = (w - 360) / max(r['phan'] for r in rows); rh = min(130, h / len(rows))
        for i, r in enumerate(rows):
            k = eo(prog(t, spec.get('luc_ve', spec.get('at', .3)) + i * .7, .6)); yy = y + rh * i + rh / 2
            text(ctx, r['ten'], x + 200, yy + 13, 38, INK, a_, 'r')
            for j in range(r['phan']):
                if j < r['phan'] * k + .001: seg(ctx, x + 230 + j * u, yy, u, PALETTE[i % 4], a_)
            if r.get('gia_tri') and k >= 1: brace_h(ctx, x + 230, x + 230 + u * r['phan'], yy - 24, 1, ACC, a_, r['gia_tri'])
        return
    lon, be = spec['lon'], spec['be']; ten = spec.get('ten', ['Số lớn', 'Số bé'])
    L = w - 420; uL = L / lon
    x0 = x + 210; y1 = y + h * .38; y2 = y + h * .72
    t0 = spec.get('luc_ve', spec.get('at', .3)); k1 = eo(prog(t, t0, .7)); k2 = eo(prog(t, t0 + .6, .7))
    bh = 'bot_hieu' in spec or 'luc_bot_hieu' in spec; th = 'them_hieu' in spec or 'luc_them_hieu' in spec
    kb = eio(prog(t, tm(spec, 'bot_hieu', 1e9), .8)) if bh else 0; kt = eio(prog(t, tm(spec, 'them_hieu', 1e9), .8)) if th else 0
    text(ctx, ten[0], x0 - 28, y1 + 17, 50, INK, a_, 'r'); text(ctx, ten[1], x0 - 28, y2 + 17, 50, INK, a_, 'r')
    seg(ctx, x0, y1, be * uL * k1, BLUE, a_)
    if k1 >= 1:
        hcol = ACC if spec.get('hieu') else BLUE
        seg(ctx, x0 + be * uL, y1, (lon - be) * uL, hcol, a_ * (1 - .8 * kb))
    seg(ctx, x0, y2, be * uL * k2, BLUE, a_)
    if kt > 0: seg(ctx, x0 + be * uL, y2, (lon - be) * uL * kt, ACC_L, a_)
    if spec.get('hieu') and k1 >= 1:
        line(ctx, x0 + be * uL, y1 - 46, x0 + be * uL, y2 + 34, INK2, 3, a_, dash=[8, 8])
        brace_h(ctx, x0 + be * uL, x0 + lon * uL, y1 - 36, eo(prog(t, spec.get('luc_hieu', spec.get('hieu_at', 1.6)), .5)), ACC, a_ * (1 - .7 * kb),
                spec.get('nhan_hieu', 'hiệu'))
    if spec.get('tong'):
        brace_v(ctx, x0 + lon * uL + 30, y1 - 20, y2 + 20, eo(prog(t, spec.get('luc_tong', spec.get('tong_at', 1.2)), .5)), INK, a_, spec.get('nhan_tong', 'tổng'))
    if kb >= 1 and spec.get('nhan_bang', True):
        brace_h(ctx, x0, x0 + be * uL, y2 + 36, 1, OK, a_, spec.get('nhan_be', 'số bé'), up=False)

def doan_px(spec, box):
    """độ dài điểm ảnh của đoạn số lớn và đoạn số bé (dùng cho test tỉ lệ)."""
    x, y, w, h = box; uL = (w - 420) / spec['lon']
    return spec['lon'] * uL, spec['be'] * uL
