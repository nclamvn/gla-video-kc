"""Bảng mẫu B: tư thế dùng trong phim, kèm đạo cụ."""
import cairo, sys, math
sys.path.insert(0, '/home/claude/qb/cast'); sys.path.insert(0, '/home/claude/qb')
import chars2 as C2
from lib import text
from chars import pomelo, watermelon
W, H = 2400, 1000
sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(sf)
ctx.set_source_rgb(1, 0.975, 0.94); ctx.paint()
INK = (0.23, 0.16, 0.16)
def T(s, x, y, size, col=INK, align="c", bold=True): text(ctx, s, x, y, size, col, 1, align, bold)
T("Tư thế dùng trong phim", 80, 70, 50, align="l")
T("Tay trẻ em là một đoạn thẳng xoay quanh vai; tay người lớn gập ở khuỷu. Mỗi tư thế là một mục trong POSES của chars2.py.", 80, 120, 26, (0.45, 0.38, 0.36), "l", False)
def held_pomelo(ctx, hands):
    (x1, y1, *_), (x2, y2, *_) = hands; pomelo(ctx, (x1 + x2) / 2, (y1 + y2) / 2 - 30, 52)
def held_melon(ctx, hands):
    (x1, y1, *_), (x2, y2, *_) = hands; watermelon(ctx, (x1 + x2) / 2, (y1 + y2) / 2 - 10, 62)
items = [
    ("mai", "chi", "vui", None, "Mai chỉ"),
    ("mai", "like", "cuoi", None, "Mai khen"),
    ("tun", "om", "venh", held_pomelo, "Tũn ôm bưởi"),
    ("tun", "nghi", "bankhoan", None, "Tũn gãi đầu"),
    ("tun", "be", "met", held_melon, "Tũn xách dưa"),
    ("tun", "hoan_ho", "cuoi", None, "Tũn hoan hô"),
    ("ba", "chi", "vui", None, "Bà chỉ"),
    ("lan", "can", "cuoi", None, "Cô Lan chống hông"),
]
base = 800
for i, (who, pose, ex, held, lab) in enumerate(items):
    x = 160 + i * 290 + (50 if who == "lan" else 0)
    sc = 1.15 if who in ("mai", "tun") else 1.0
    C2.draw(ctx, who, x, base, sc, ex, 0.0 if ex != "cuoi" else 0.5, pose, held=held, seed=i)
    T(lab, x, base + 70, 28)
    T(pose, x, base + 108, 22, (0.6, 0.5, 0.46), bold=False)
sf.write_to_png('/home/claude/qb/cast/sheet_b.png')
