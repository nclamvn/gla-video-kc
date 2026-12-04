"""Dòng chữ trên hình. kieu: bang (thẻ trắng), dung (thẻ xanh nhạt), chot (thẻ chốt lớn), tron (chữ trơn), nho (chữ phụ)."""
from lesson import *

def draw(ctx, spec, t, box):
    x, y, w, h = box
    s = spec['s']; kieu = spec.get('kieu', 'bang'); a = spec.get('_a', 1) * clamp(back(prog(t, 0, .45)) * 1.4)
    size = spec.get('co', {'bang': 54, 'dung': 54, 'chot': 58, 'tron': 50, 'nho': 44, 'sai': 54}[kieu])
    while tw(ctx, s, size) > w - 110 and size > 26: size -= 2
    cx = x + w / 2; cy = y + h / 2
    if kieu in ('bang', 'dung', 'chot', 'sai'):
        fill = {'bang': WHITE, 'dung': OK_L, 'chot': OK_L, 'sai': WHITE}[kieu]
        ww = tw(ctx, s, size) + 96; hh = size * 1.9
        card(ctx, cx - ww / 2, cy - hh / 2, ww, hh, fill, HUH if kieu == 'sai' else INK, 5, size * .95, a)
        text(ctx, s, cx, cy + size * .36, size, HUH if kieu == 'sai' else INK, a)
    else:
        text(ctx, s, cx, cy + size * .36, size, INK, a)

def WORDS(spec): return len(spec['s'].split())
