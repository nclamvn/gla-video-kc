from lesson import *
def draw(ctx, spec, t, box):
    x, y, w, h = box
    check(ctx, x + w / 2, y + h / 2, spec.get('co', 70), eo(prog(t, 0, .5)), OK, spec.get('_a', 1))
