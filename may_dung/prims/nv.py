"""Nhân vật (bộ chars3 đã chốt). doi: [[luc, tu_the, bieu_cam], ...] đổi tư thế theo lời."""
from lesson import *

def draw(ctx, spec, t, box):
    x, y, w, h = box
    pose, expr = spec.get('tu_the', 'dung'), spec.get('bieu_cam', 'vui')
    for lt, p, e in spec.get('doi', []):
        if t >= lt: pose, expr = p or pose, e or expr
    a = spec.get('_a', 1) * eo(prog(t, 0, .3))
    s = spec.get('co', 1.25)
    char(ctx, spec.get('ai', 'tun'), x + w / 2, spec.get('chan', 965), s, expr, pose, spec['_T'], spec.get('seed', 1), a, flip=spec.get('quay', True))
