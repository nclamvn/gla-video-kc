"""Thẻ câu hỏi cuối video: "Đố con" + biểu thức (s) hoặc chữ (chu). Đồng hồ cát do engine vẽ."""
from lesson import *
from prims import bt

def draw(ctx, spec, t, box):
    x, y, w, h = box; a = spec.get('_a', 1) * clamp(back(prog(t, 0, .5)) * 1.4)
    if a <= 0: return
    card(ctx, x, y, w, h, WHITE, INK, 6, 40, a)
    text(ctx, 'Đố con', x + w / 2, y + 86, 50, INK2, a)
    if spec.get('s'):
        sp = dict(spec); sp['hien'] = 'ca'; sp['the'] = False; sp['co'] = spec.get('co', 100 if spec.get('chu') else 110)
        bx = (x + 30, y + 120, w - 60, h - 240) if spec.get('chu') else (x + 30, y + 150, w - 60, h - 170)
        bt.render(ctx, spec['s'], sp, 10, bx, a)
    if spec.get('chu'):
        size = spec.get('co_chu', 52)
        while tw(ctx, spec['chu'], size) > w - 80 and size > 28: size -= 2
        text(ctx, spec['chu'], x + w / 2, y + h - 70, size, INK, a)

def WORDS(spec): return 2 + (bt.WORDS({'s': spec['s']}) if spec.get('s') else 0) + (len(spec['chu'].split()) if spec.get('chu') else 0)
