from lesson import *
def draw(ctx, spec, t, box):
    x, y, w, h = box
    qmark(ctx, x + w / 2, y + h / 2 + 50 * spec.get('co', .7), spec.get('co', .7), HUH, spec.get('_a', 1) * eo(prog(t, 0, .4)), spec['_T'])
