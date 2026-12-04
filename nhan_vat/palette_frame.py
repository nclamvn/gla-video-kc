import cairo, sys, math
sys.path.insert(0, '/home/claude/qb/cast'); sys.path.insert(0, '/home/claude/qb')
import chars3 as C2
from lib import text
def hx(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
W, H = 2400, 2000
sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(sf)
ctx.set_source_rgb(1, 1, 1); ctx.paint()
INK = hx('#191919'); MUT = hx('#6B6A65')
def T(s, x, y, size, col=INK, align="l", bold=True): text(ctx, s, x, y, size, col, 1, align, bold)
def rr(x, y, w, h, r):
    ctx.new_sub_path(); ctx.arc(x+w-r, y+r, r, -math.pi/2, 0); ctx.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    ctx.arc(x+r, y+h-r, r, math.pi/2, math.pi); ctx.arc(x+r, y+r, r, math.pi, 1.5*math.pi); ctx.close_path()
T("Hệ màu", 80, 80, 50)
T("Nền trắng, tông ấm, một màu nhấn chính mỗi khung hình", 80, 130, 28, MUT, bold=False)
rows = [[('Trắng', '#FFFFFF', 'nền'), ('Ngà', '#FAF9F5', 'thẻ, mảng nhẹ'), ('Viền', '#E5E4DF', 'đường kẻ'), ('Mực', '#191919', 'chữ, nét vẽ tay'), ('Xám', '#6B6A65', 'chữ phụ'), ('Nâu viền', '#3B2A2A', 'nét nhân vật')],
        [('Đất nung', '#CC785C', 'nhấn chính'), ('Kraft', '#D4A27F', 'nhấn phụ'), ('Kem', '#EBDBBC', 'mảng sau hình vẽ'), ('Nâu gỉ', '#9C5A43', 'mức đậm, lớp 4'), ('Ô liu', '#788C5D', 'chỉ cho "đúng"'), ('Xanh trời', '#6A9BCC', 'AI, Mây')]]
for r, row in enumerate(rows):
    for i, (n, h, role) in enumerate(row):
        x = 80 + i * 380; y = 190 + r * 300
        rr(x, y, 340, 150, 22); ctx.set_source_rgb(*hx(h)); ctx.fill_preserve(); ctx.set_source_rgb(*hx('#E5E4DF')); ctx.set_line_width(3); ctx.stroke()
        T(n, x + 4, y + 196, 32); T(h + '  ·  ' + role, x + 4, y + 236, 24, MUT, bold=False)
# --- khung mẫu
fy = 860
T("Khung mẫu · cảnh 6, AI mở video lỗi cho Tũn", 80, fy, 40)
fx, fw, fh = 80, 2240, 1060; fy0 = fy + 40
rr(fx, fy0, fw, fh, 26); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*hx('#E5E4DF')); ctx.set_line_width(4); ctx.stroke()
# blob kem sau Tũn
ctx.save(); ctx.translate(fx + 470, fy0 + 640); ctx.scale(360, 300); ctx.arc(0, 0, 1, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(*hx('#EBDBBC'), .6); ctx.fill()
C2.draw(ctx, "tun", fx + 470, fy0 + 930, 1.7, "ngac_nhien", 0, "dung", seed=4)
# tablet Mây (mặt lớn) với video lỗi bên trong
tx, ty, tw, th = fx + 900, fy0 + 160, 820, 600
rr(tx, ty, tw, th, 46); ctx.set_source_rgb(*hx('#6A9BCC')); ctx.fill_preserve(); ctx.set_source_rgb(*hx('#3B2A2A')); ctx.set_line_width(8); ctx.stroke()
rr(tx + 34, ty + 34, tw - 68, th - 68, 26); ctx.set_source_rgb(*hx('#FAF9F5')); ctx.fill_preserve(); ctx.set_line_width(5); ctx.stroke()
# trong màn hình: bánh 4/12 so 3/8
def cake(x, y, s, cols, rows_, shade, colr):
    cw, ch = s / cols, s / rows_
    k = 0
    for rr_ in range(rows_):
        for cc in range(cols):
            if k < shade:
                ctx.rectangle(x + cc*cw, y + rr_*ch, cw, ch); ctx.set_source_rgb(*hx(colr)); ctx.fill()
            k += 1
    ctx.set_source_rgb(*hx('#788C5D')); ctx.set_line_width(2)
    for cc in range(1, cols): ctx.move_to(x + cc*cw, y); ctx.line_to(x + cc*cw, y + s)
    for rr_ in range(1, rows_): ctx.move_to(x, y + rr_*ch); ctx.line_to(x + s, y + rr_*ch)
    ctx.stroke(); ctx.rectangle(x, y, s, s); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
cake(tx + 110, ty + 150, 230, 4, 3, 4, '#CC785C'); cake(tx + 470, ty + 150, 230, 4, 2, 3, '#D4A27F')
T("4/12", tx + 225, ty + 440, 44, hx('#CC785C'), "c"); T("<", tx + 405, ty + 280, 56, INK, "c"); T("3/8", tx + 585, ty + 440, 44, hx('#9C5A43'), "c")
T("phần cả hai ăn lại ít hơn phần Bình ăn?", tx + tw/2, ty + 510, 28, MUT, "c", False)
# chip lỗi và luồng
rr(fx + 1790, fy0 + 200, 400, 90, 45); ctx.set_source_rgb(*hx('#F7E6DF')); ctx.fill_preserve(); ctx.set_source_rgb(*hx('#CC785C')); ctx.set_line_width(4); ctx.stroke()
T("2/9 : lỗi L1", fx + 1990, fy0 + 258, 32, INK, "c")
rr(fx + 1790, fy0 + 330, 400, 90, 45); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*hx('#CFCDC6')); ctx.stroke()
T("mở video L1 · 45s", fx + 1990, fy0 + 388, 30, MUT, "c", False)
rr(fx + 1790, fy0 + 460, 400, 90, 45); ctx.set_source_rgb(*hx('#E9EEDF')); ctx.fill_preserve(); ctx.set_source_rgb(*hx('#788C5D')); ctx.stroke()
T("hỏi lại: 3/6 đúng", fx + 1990, fy0 + 518, 32, INK, "c")
# phụ đề
rr(fx + 560, fy0 + 900, 1120, 96, 18); ctx.set_source_rgba(0.1, 0.1, 0.1, .78); ctx.fill()
T("Đáp án sai cho biết lỗi, lỗi chỉ tới video.", fx + 1120, fy0 + 960, 36, (1, 1, 1), "c", False)
T("Video Toán tiểu học theo KC", fx + 40, fy0 + 60, 28, MUT, bold=False)
sf.write_to_png('/home/claude/qb/cast/he_mau_khung_mau.png'); print('ok')
