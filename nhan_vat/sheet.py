"""Bảng mẫu nhân vật (model sheet) từ cast.json."""
import cairo, sys, math, json
sys.path.insert(0, '/home/claude/qb/cast'); sys.path.insert(0, '/home/claude/qb')
import chars2 as C2
from lib import text, font
W, H = 2400, 2200
sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(sf)
ctx.set_source_rgb(1, 0.975, 0.94); ctx.paint()
INK = (0.23, 0.16, 0.16)
def T(s, x, y, size, col=INK, align="c", bold=True): text(ctx, s, x, y, size, col, 1, align, bold)
T("Bộ nhân vật chuẩn: Quả bưởi nặng nhất", 80, 70, 54, align="l")
T("SOT: cast.json  ·  ánh sáng trên-trái, bóng cứng phải-dưới  ·  viền nâu #3B2A2A  ·  trẻ em tay không khuỷu, người lớn tay hai khớp", 80, 125, 26, (0.45, 0.38, 0.36), "l", False)
# --- hàng 1: dáng chuẩn + thước đầu
base = 900; S = 1.32
xs = [("mai", 330), ("tun", 760), ("ba", 1300), ("lan", 1850)]
for who, x in xs:
    hh = C2.GEO[who]["ry"] * 2 * S; top = base + C2.GEO[who]["top"] * S
    n = int(round(-C2.GEO[who]["top"] * S / hh * 10)) / 10
    k = 0
    while top + k * hh < base - 1:
        y0 = top + k * hh; y1 = min(base, y0 + hh)
        ctx.rectangle(x - 260 if who != "lan" else x - 300, y0, 14, y1 - y0)
        ctx.set_source_rgba(*(0.93, 0.55, 0.40) if k % 2 == 0 else (0.98, 0.80, 0.70)); ctx.fill(); k += 1
    T(f"{n} đầu", x - 230 if who != "lan" else x - 270, base + 34, 22, (0.85, 0.40, 0.30), "l")
for i, (who, x) in enumerate(xs):
    C2.draw(ctx, who, x, base, S, "vui", 0, "dung", seed=i)
    cc = C2.C[who]
    T(cc["ten"], x, base + 80, 40)
    sub = {"mai": "10 tuổi, lớp 5", "tun": "7 tuổi, lớp 2, em trai Mai", "ba": "65 tuổi, bà nội", "lan": "bán hoa quả"}[who]
    T(sub, x, base + 120, 24, (0.45, 0.38, 0.36), bold=False)
ctx.set_source_rgba(0.6, 0.5, 0.45, 0.5); ctx.set_line_width(2); ctx.move_to(60, base + 6); ctx.line_to(W - 60, base + 6); ctx.stroke()
# --- hàng 2: biểu cảm
y2 = 1180
T("Biểu cảm", 80, y2, 36, align="l")
exprs = [("vui", "vui"), ("cuoi", "cười"), ("ngac_nhien", "ngạc nhiên"), ("bankhoan", "băn khoăn"), ("venh", "vênh"), ("met", "mệt")]
for r, who in enumerate(["mai", "tun", "ba", "lan"]):
    yy = y2 + 130 + r * 0 
for j, (ex, lab) in enumerate(exprs):
    T(lab, 470 + j * 330, y2 + 50, 24, (0.45, 0.38, 0.36), bold=False)
rows = ["mai", "tun", "ba", "lan"]
for r, who in enumerate(rows):
    yy = y2 + 150 + r * 0
cols_y = y2 + 160
for r, who in enumerate(["mai", "tun"]):
    for j, (ex, lab) in enumerate(exprs):
        cx, cy = C2.head_center(who)
        ctx.save(); ctx.translate(470 + j * 330, cols_y + r * 230); ctx.scale(1.25, 1.25); ctx.translate(-cx, -cy)
        C2.face_and_head(ctx, who, ex, 0.0, seed=j); ctx.restore()
    T(C2.C[who]["ten"], 120, cols_y + r * 230, 30, align="l")
for r, who in enumerate(["ba", "lan"]):
    for j, (ex, lab) in enumerate(exprs):
        cx, cy = C2.head_center(who)
        ctx.save(); ctx.translate(470 + j * 330, cols_y + 460 + r * 230 + (20 if who == "lan" else 0)); ctx.scale(1.3, 1.3); ctx.translate(-cx, -cy)
        C2.face_and_head(ctx, who, ex, 0.0, seed=j); ctx.restore()
    T(C2.C[who]["ten"], 120, cols_y + 460 + r * 230, 30, align="l")
# --- cột phải: bảng màu
px = 2080; py = 250
T("Bảng màu", px, py - 40, 30, align="l")
sw = [("Da", "#FFDCC2"), ("Viền", "#3B2A2A"), ("Khăn quàng", "#E02424"), ("Váy Mai", "#27335E"), ("Áo Tũn", "#9ED3F7"),
      ("Áo bà", "#C9A27E"), ("Áo cô Lan", "#B8344A"), ("Nón lá", "#EBD7A0"), ("Tóc bạc", "#E3E0DC")]
for i, (n, h) in enumerate(sw):
    c = C2.hexc(h); y = py + i * 70
    ctx.new_path(); ctx.arc(px + 26, y + 10, 24, 0, 2 * math.pi); ctx.set_source_rgb(*c); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    T(n, px + 66, y + 2, 22, align="l"); T(h, px + 66, y + 28, 18, (0.5, 0.45, 0.42), "l", False)
sf.write_to_png('/home/claude/qb/cast/sheet_a.png')
