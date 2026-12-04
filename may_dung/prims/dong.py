"""Đường dóng dọc nét đứt (so mép hai vật)."""
from lesson import *
def draw(ctx, spec, t, box):
    x, y, w, h = box; k = eo(prog(t, 0, .6)); a = spec.get('_a', 1)
    xx = spec.get('x', x + w / 2); y0 = spec.get('y0', y); y1 = spec.get('y1', y + h)
    ctx.set_dash([18, 12]); ctx.move_to(xx, y0); ctx.line_to(xx, y0 + (y1 - y0) * k)
    src(ctx, OK if spec.get('mau') == 'xanh' else HUH, a); ctx.set_line_width(7); ctx.stroke(); ctx.set_dash([])
