"""Bảng nhân vật v3: cũ (v2) và mới (v3), tư thế, biểu cảm."""
import cairo, math, sys, os
import chars4 as C4, chars3 as C3
from PIL import Image
W, H = 2400, 2050
S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
c.set_source_rgb(1, .97, .92); c.paint()
def T(s, x, y, size, bold=True, col=(.1, .1, .1), align='l'):
    c.select_font_face('Be Vietnam Pro', 0, 1 if bold else 0); c.set_font_size(size)
    w = c.text_extents(s).x_advance
    c.set_source_rgb(*col); c.move_to(x - (w / 2 if align == 'c' else 0), y); c.show_text(s); c.new_path()
T('Bộ nhân vật v3 · nét tranh học sinh vui nhộn, khăn quàng đỏ', 70, 90, 58)
T('Cùng tên, cùng vai, cùng giao diện vẽ với bản cũ: chỉ đổi nét. Áo trắng, quần/váy xanh, khăn quàng đỏ thắt nút trước ngực.', 70, 145, 30, False, (.42, .42, .4))
# hàng 1: bộ chính
C4.ANIM_T = C3.ANIM_T = .5
names = [('mai', 'Mai', '10 tuổi · người giải thích', 'vay', 'cuoi'), ('tun', 'Tũn', '7 tuổi · hay đoán sai, hay hỏi', 'hoan_ho', 'cuoi'),
         ('ba', 'Bà nội', 'chia bánh, chốt câu đùa', 'dung', 'vui'), ('lan', 'Cô Lan', 'bán hoa quả, cân và đọc số', 'chi', 'vui')]
for i, (w, n, d, p, e) in enumerate(names):
    x = 300 + i * 560
    C4.draw(c, w, x, 780, 1.8, e, 0, p, seed=i)
    T(n, x, 830, 44, True, (.1, .1, .1), 'c'); T(d, x, 872, 26, False, (.42, .42, .4), 'c')
# hàng 2: bản cũ để so
T('Bản cũ (v2)', 70, 960, 34)
for i, (w, n, d, p, e) in enumerate(names):
    x = 300 + i * 560
    C3.draw(c, w, x, 1290, 1.0, 'vui', 0, 'dung', seed=i)
# hàng 3: biểu cảm
T('Biểu cảm', 70, 1380, 34)
ex = ['vui', 'cuoi', 'ngac_nhien', 'bankhoan', 'venh', 'met']
for j, e in enumerate(ex):
    for k, w in enumerate(('mai', 'tun')):
        x = 150 + (j * 2 + k) * 190
        c.save(); c.rectangle(x - 95, 1400, 190, 280); c.clip()
        C4.draw(c, w, x, 1880, 1.6, e, 0, 'dung', seed=j)
        c.restore()
    T(e.replace('_', ' '), 150 + j * 380 + 95, 1720, 26, False, (.42, .42, .4), 'c')
# hàng 4: tư thế
T('Tư thế: đứng · vẫy · chỉ · nghĩ · like · hoan hô · ôm', 70, 1790, 30, False, (.42, .42, .4))
S.write_to_png('/home/claude/qb/cast/bo_nhan_vat_v3.png')
# bảng tư thế riêng
S2 = cairo.ImageSurface(cairo.FORMAT_RGB24, 2400, 760); c2 = cairo.Context(S2); c2.set_source_rgb(1, .97, .92); c2.paint()
for i, p in enumerate(['dung', 'vay', 'chi', 'nghi', 'like', 'hoan_ho', 'om']):
    for k, w in enumerate(('tun', 'mai')):
        C4.draw(c2, w, 120 + i * 330 + k * 150, 700, 1.1, 'vui' if p != 'nghi' else 'bankhoan', 0, p, seed=i + k)
S2.write_to_png('/home/claude/qb/cast/tu_the_v3.png')
