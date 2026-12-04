"""Chai trong có vạch chia; mực nước muc, đổi sang muc2 lúc luc_muc2."""
import math
from lesson import *
from prims._mohinh import label

NUOC = hx('#9ED8F0'); NUOC_E = hx('#5BB6DE')

def draw(ctx, spec, t, box):
    a = spec.get('_a', 1) * eo(prog(t, 0, .35))
    x, y, w, h = box
    top = 120 if spec.get('nhan') else 0
    bh = (h - top) * .86 * spec.get('co', 1.0); bw = min(w * .55, bh * .48)
    cx = x + w / 2; by = y + top + (h - top - bh) / 2 + 40
    neck = bh * .16; body_y = by + neck
    v = int(spec.get('vach', 6))
    m0 = float(spec.get('muc', 0)); m1 = float(spec.get('muc2', m0))
    k = int(spec.get('cat', 1))
    if k > 1 and t >= spec.get('luc_cat', 1e9): v, m0, m1 = v * k, m0 * k, m1 * k
    km = eo(prog(t, spec.get('luc_muc2', 1e9), 1.4)); level = lerp(m0, m1, km)
    def shape():
        ctx.move_to(cx - bw * .18, by); ctx.line_to(cx - bw * .18, by + neck * .6)
        ctx.curve_to(cx - bw * .5, by + neck * .8, cx - bw * .5, body_y, cx - bw * .5, body_y + 30)
        ctx.line_to(cx - bw * .5, by + bh - 24); ctx.curve_to(cx - bw * .5, by + bh, cx - bw * .5, by + bh, cx - bw * .5 + 24, by + bh)
        ctx.line_to(cx + bw * .5 - 24, by + bh); ctx.curve_to(cx + bw * .5, by + bh, cx + bw * .5, by + bh, cx + bw * .5, by + bh - 24)
        ctx.line_to(cx + bw * .5, body_y + 30); ctx.curve_to(cx + bw * .5, body_y, cx + bw * .5, by + neck * .8, cx + bw * .18, by + neck * .6)
        ctx.line_to(cx + bw * .18, by); ctx.close_path()
    shape(); src(ctx, WHITE, .8 * a); ctx.fill()
    y0, y1 = by + bh - 14, body_y + 40          # vạch 0 và vạch cuối
    ctx.save(); shape(); ctx.clip()
    ly = y0 - (y0 - y1) * level / v if v else y0 + 20
    ctx.rectangle(cx - bw, ly, bw * 2, by + bh - ly); src(ctx, NUOC, a); ctx.fill()
    ctx.move_to(cx - bw, ly); ctx.line_to(cx + bw, ly); src(ctx, NUOC_E, a); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    for i in range(1, v + 1):
        yy = y0 - (y0 - y1) * i / v
        ctx.move_to(cx - bw * .5 + 6, yy); ctx.line_to(cx - bw * .5 + 46, yy)
        src(ctx, INK, a); ctx.set_line_width(4); ctx.stroke()
        if spec.get('so_vach', True): text(ctx, str(i), cx - bw * .5 - 30, yy + 12, 34, INK2, a)
    shape(); src(ctx, INK, a); ctx.set_line_width(6); ctx.stroke()
    rrect(ctx, cx - bw * .24, by - 30, bw * .48, 34, 10); src(ctx, ACC_L, a); ctx.fill_preserve(); src(ctx, INK, a); ctx.set_line_width(4); ctx.stroke()
    label(ctx, spec, t, cx, y + 70)

def WORDS(spec): return 1 if spec.get('nhan') else 0
