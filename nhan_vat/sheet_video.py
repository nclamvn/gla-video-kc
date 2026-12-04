import cairo, sys, math
sys.path.insert(0, '/home/claude/qb/cast'); sys.path.insert(0, '/home/claude/qb')
import chars3 as C2
from lib import text
W, H = 2400, 1180
sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(sf)
ctx.set_source_rgb(1, 1, 1); ctx.paint()
INK = (0.10, 0.10, 0.10); MUT = (0.42, 0.41, 0.40)
def T(s, x, y, size, col=INK, align="c", bold=True): text(ctx, s, x, y, size, col, 1, align, bold)
def hx(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
base = 900; S = 1.9
C2.draw(ctx, "mai", 330, base, S, "vui", 0, "chi", seed=1)
C2.draw(ctx, "tun", 860, base, S, "bankhoan", 0, "nghi", seed=2)
C2.draw(ctx, "ba", 1400, base, S, "cuoi", 0, "dung", seed=3)
# --- Mây: linh vật AI, máy tính bảng biết cười
mx, my = 1990, base
LINE = hx('#3B2A2A'); SKY = hx('#6A9BCC'); SKYL = hx('#C9DAEC'); SCR = hx('#FAF9F5')
def rr(x, y, w, h, r):
    ctx.new_sub_path(); ctx.arc(x+w-r, y+r, r, -math.pi/2, 0); ctx.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    ctx.arc(x+r, y+h-r, r, math.pi/2, math.pi); ctx.arc(x+r, y+r, r, math.pi, 1.5*math.pi); ctx.close_path()
ctx.save(); ctx.translate(mx, my + 8); ctx.scale(130, 20); ctx.arc(0, 0, 1, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(.25,.15,.15,.18); ctx.fill()
ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
for sx in (-1, 1):  # chân
    ctx.move_to(mx + sx*55, my - 120); ctx.line_to(mx + sx*60, my - 10); ctx.set_source_rgb(*LINE); ctx.stroke()
    ctx.save(); ctx.translate(mx + sx*66, my - 8); ctx.scale(30, 14); ctx.arc(0,0,1,0,2*math.pi); ctx.restore(); ctx.set_source_rgb(*SKY); ctx.fill_preserve(); ctx.set_source_rgb(*LINE); ctx.set_line_width(6); ctx.stroke()
# tay một đoạn
for (a,b,c,d) in ((mx-150,my-330,mx-235,my-255),(mx+150,my-330,mx+240,my-430)):
    ctx.move_to(a,b); ctx.line_to(c,d); ctx.set_source_rgb(*LINE); ctx.set_line_width(30); ctx.stroke()
    ctx.move_to(a,b); ctx.line_to(c,d); ctx.set_source_rgb(*SKY); ctx.set_line_width(18); ctx.stroke()
for (hxp, hyp) in ((mx-240, my-250), (mx+246, my-436)):
    ctx.arc(hxp, hyp, 24, 0, 2*math.pi); ctx.set_source_rgb(*SKYL); ctx.fill_preserve(); ctx.set_source_rgb(*LINE); ctx.set_line_width(6); ctx.stroke()
# thân máy
rr(mx-160, my-560, 320, 450, 46); ctx.set_source_rgb(*SKY); ctx.fill_preserve(); ctx.set_source_rgb(*LINE); ctx.set_line_width(9); ctx.stroke()
rr(mx-128, my-520, 256, 330, 30); ctx.set_source_rgb(*SCR); ctx.fill_preserve(); ctx.set_source_rgb(*LINE); ctx.set_line_width(6); ctx.stroke()
ctx.arc(mx, my-150, 13, 0, 2*math.pi); ctx.set_source_rgb(*SKYL); ctx.fill()
# ăng-ten lá
ctx.move_to(mx, my-560); ctx.curve_to(mx+4, my-600, mx+10, my-620, mx+20, my-640); ctx.set_line_width(7); ctx.set_source_rgb(*LINE); ctx.stroke()
ctx.save(); ctx.translate(mx+36, my-652); ctx.rotate(-0.5); ctx.scale(30, 15); ctx.arc(0,0,1,0,2*math.pi); ctx.restore(); ctx.set_source_rgb(*hx('#788C5D')); ctx.fill_preserve(); ctx.set_source_rgb(*LINE); ctx.set_line_width(5); ctx.stroke()
# mặt trên màn hình
for ex in (-50, 50):
    ctx.save(); ctx.translate(mx+ex, my-380); ctx.scale(22, 30); ctx.arc(0,0,1,0,2*math.pi); ctx.restore(); ctx.set_source_rgb(*hx('#2A2A3A')); ctx.fill()
    ctx.arc(mx+ex-7, my-391, 7, 0, 2*math.pi); ctx.set_source_rgb(1,1,1); ctx.fill()
for ex in (-86, 86):
    ctx.save(); ctx.translate(mx+ex, my-330); ctx.scale(22, 12); ctx.arc(0,0,1,0,2*math.pi); ctx.restore(); ctx.set_source_rgba(1, .56, .56, .55); ctx.fill()
ctx.arc(mx, my-322, 34, 0.15*math.pi, 0.85*math.pi); ctx.set_source_rgb(*LINE); ctx.set_line_width(7); ctx.stroke()
for who, x, sub in (("Mai", 330, "10 tuổi · người giải thích"), ("Tũn", 860, "7 tuổi · người làm sai, hay hỏi"), ("Bà nội", 1400, "chia bánh, chốt câu đùa"), ("Mây", 1990, "linh vật AI dạy kèm · mới, cần duyệt")):
    T(who, x, base + 92, 44); T(sub, x, base + 140, 26, MUT, bold=False)
T("Nhân vật trong video giới thiệu", 80, 70, 46, align="l")
T("Mai, Tũn, Bà nội lấy nguyên từ bộ nhân vật v2 · Mây vẽ cùng nét viền #3B2A2A, tay một đoạn, màu xanh trời của AI", 80, 118, 26, MUT, "l", False)
sf.write_to_png('/home/claude/qb/cast/nhan_vat_video.png'); print('ok')
