"""Một phân số lớn, hiện theo từng phần (gạch ngang → mẫu → tử), có nhãn tử số / mẫu số bên phải
và cách đọc "ba – phần – năm" từ trên xuống.
Khoá: n, d, co, luc_gach, luc_mau, luc_tu, nhan_tu, nhan_mau, luc_nhan_tu, luc_nhan_mau,
doc (True: mũi tên đọc), doc_chu (danh sách 3 chữ, mặc định không có), luc_doc0..2, the, sai, tieu_de."""
from lesson import *
from prims.bt import arrow

def draw(ctx, spec, t, box):
    x, y, w, h = box; a = spec.get('_a', 1)
    size = spec.get('co', 220); n, d = str(spec['n']), str(spec['d'])
    has_lab = spec.get('nhan_tu') or spec.get('nhan_mau') or spec.get('doc_chu')
    cx = x + w * (.36 if has_lab else .5); cy = y + h / 2 - size * .2
    if spec.get('tieu_de'):
        text(ctx, spec['tieu_de'], x + w / 2, y + 60, 52, INK2, a * eo(prog(t, 0, .4)))
    col = HUH if spec.get('sai') else INK
    fw = frac_w(ctx, n, d, size)
    if spec.get('the'):
        card(ctx, cx - fw / 2 - 60, cy - size * 1.15, fw + 120, size * 2.35, WHITE, INK, 6, 36, a * eo(prog(t, 0, .4)))
    kg = eo(prog(t, spec.get('luc_gach', 0), .45)); km = eo(prog(t, spec.get('luc_mau', 0), .4)); kt = eo(prog(t, spec.get('luc_tu', 0), .4))
    if kg > 0:
        ctx.move_to(cx - fw / 2, cy); ctx.line_to(cx - fw / 2 + fw * kg, cy); src(ctx, col, a); ctx.set_line_width(size * .075)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    text(ctx, n, cx, cy - size * .16, size, ACC if spec.get('cam_tu') else col, a * kt)
    text(ctx, d, cx, cy + size * .80, size, col, a * km)
    lx = cx + fw / 2 + 50
    for key, yy in (('tu', cy - size * .45), ('mau', cy + size * .52)):
        s = spec.get('nhan_' + key)
        if not s: continue
        k = eo(prog(t, spec.get('luc_nhan_' + key, .6), .45))
        if k <= 0: continue
        arrow(ctx, lx + 70, lx, yy, ACC, a * k, 6)
        sz = 52
        while tw(ctx, s, sz) > x + w - (lx + 90) and sz > 26: sz -= 2
        text(ctx, s, lx + 90, yy + sz * .36, sz, INK, a * k, 'l')
    if spec.get('doc'):
        kd = eo(prog(t, spec.get('luc_doc0', .6), 1.2))
        ax = cx - fw / 2 - 60
        if kd > 0:
            y0, y1 = cy - size * .9, cy + size * .9
            ctx.move_to(ax, y0); ctx.line_to(ax, y0 + (y1 - y0) * kd); src(ctx, ACC, a); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
            if kd >= .98:
                for s_ in (-1, 1): ctx.move_to(ax, y1); ctx.line_to(ax + s_ * 16, y1 - 22)
                ctx.stroke()
        words = spec.get('doc_chu') or []
        ys = [cy - size * .45, cy + size * .05, cy + size * .52]
        for i, wd in enumerate(words):
            k = back(prog(t, spec.get(f'luc_doc{i}', spec.get('luc_doc0', .6) + i * .35), .35))
            if k > 0: text(ctx, wd, lx + 20, ys[i] + 22, 60, ACC if i != 1 else INK2, a * clamp(k), 'l')

def WORDS(spec):
    return 1 + sum(len(str(spec.get(k, '')).split()) for k in ('nhan_tu', 'nhan_mau', 'tieu_de') if spec.get(k)) + len(spec.get('doc_chu') or [])
