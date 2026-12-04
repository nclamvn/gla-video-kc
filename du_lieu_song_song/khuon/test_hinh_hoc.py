"""Test hình học tự động cho bộ primitive C2: vạch chia đều, góc đúng, cột tỉ lệ, phép tính đúng.
python3 test_hinh_hoc.py  → in từng nhóm, thoát mã 1 nếu có lỗi."""
import sys, math, random, calendar, datetime
sys.path.insert(0, '/home/claude/lesson2')
from prims import tia_so, thuoc, dong_ho, hinh, thong_ke, dat_tinh, chia_cot, so_do_doan, lich, tien, o_vuong, bang_nhan
fails = []
def ok(cond, msg):
    if not cond: fails.append(msg)
BOX = (100, 100, 1400, 700)
EPS = 1e-6

# 1. tia số: vạch cách đều, giá trị đúng
for start, end, step in [(0, 100, 10), (0, 20, 1), (25, 40, 5), (0, 1, .1)]:
    ts, x0, x1 = tia_so.tick_xs({'start': start, 'end': end, 'step': step}, BOX)
    d = [ts[i + 1][1] - ts[i][1] for i in range(len(ts) - 1)]
    ok(max(d) - min(d) < EPS, f'tia số {start}-{end}: vạch không đều')
    ok(abs(ts[-1][0] - end) < EPS and abs(ts[0][1] - x0) < EPS and abs(ts[-1][1] - x1) < EPS, f'tia số {start}-{end}: đầu mút lệch')
    v = (start + end) / 2
    ok(abs(tia_so.vx({'start': start, 'end': end, 'step': step}, BOX, v) - (x0 + x1) / 2) < EPS, 'tia số: điểm giữa lệch')

# 2. thước: mỗi cm cùng số điểm ảnh; vật 7 cm dài đúng 7 khoảng
for n in (10, 12, 15, 20):
    N, x0, ppc = thuoc.geom({'cm': n}, BOX)
    ok(abs(x0 + n * ppc - (BOX[0] + BOX[2] - 40)) < EPS, f'thước {n} cm: vạch cuối lệch mép')

# 3. đồng hồ: góc kim
for (h, m, am, ah) in [(3, 0, 0, 90), (8, 15, 90, 247.5), (8, 30, 180, 255), (12, 45, 270, 22.5), (4, 15, 90, 127.5)]:
    a1, a2 = dong_ho.angles(h, m)
    ok(abs(math.degrees(a1) - am) < EPS and abs(math.degrees(a2) - ah) < EPS, f'đồng hồ {h}:{m:02d}: góc kim sai')

# 4. hình: góc vuông thật sự 90°, ê ke vuông góc, góc vẽ đúng độ mở
for rot in (0, 25, 30, 35, 120, 135, 217):
    V = (500, 500); A = hinh.ray_pts(V, rot, 300); B = hinh.ray_pts(V, rot + 90, 300)
    ok(abs(hinh.angle_at(A, V, B) - 90) < 1e-6, f'góc vuông xoay {rot}°: không 90°')
    for deg in (55, 65, 70, 80, 105, 120):
        B2 = hinh.ray_pts(V, rot + deg, 200)
        ok(abs(hinh.angle_at(A, V, B2) - deg) < 1e-6, f'góc {deg}° xoay {rot}°: đo được sai')
tri = [(.1, .8), (.1, .3), (.45, .8)]
ok(abs(hinh.angle_at(tri[2], tri[0], tri[1]) - 90) < 1e-6, 'tam giác vuông tại A: sai')
rect = [(-.2, .2), (1.15, .2), (1.15, .85), (-.2, .85)]
ok(all(abs(hinh.angle_at(rect[i - 1], rect[i], rect[(i + 1) % 4]) - 90) < 1e-6 for i in range(4)), 'hình chữ nhật: góc không vuông')
m = hinh.M(BOX); ok(abs(m((1, 1))[0] - m((0, 0))[0] - (m((1, 1))[1] - m((0, 0))[1])) < EPS, 'hệ toạ độ hình: tỉ lệ x, y khác nhau (hình bị méo)')

# 5. biểu đồ cột: chiều cao tỉ lệ số liệu
sp = {'cats': list('ABCD'), 'vals': [8, 12, 6, 10], 'buoc': 2}
ymax, st, left, bottom, top, bw = thong_ke.bar_geom(sp, BOX)
ok(abs(thong_ke.bar_h(sp, BOX, ymax) - (bottom - top)) < EPS, 'cột: số lớn nhất không chạm vạch trên cùng')
r = [thong_ke.bar_h(sp, BOX, v) / v for v in sp['vals']]
ok(max(r) - min(r) < EPS, 'cột: chiều cao không tỉ lệ số liệu')
ok(abs(thong_ke.bar_h(sp, BOX, 10) - 5 * (bottom - top) / (ymax / st)) < EPS, 'cột: 10 bạn không đúng 5 vạch khi mỗi vạch 2 bạn')

# 6. đặt tính: kết quả đúng, cột thẳng hàng
random.seed(7)
for _ in range(400):
    a, b = random.randint(100, 999), random.randint(10, 999)
    ok(dat_tinh.result({'a': a, 'b': b, 'op': '+'}) == str(a + b), f'cộng {a}+{b} sai')
    if a >= b: ok(dat_tinh.result({'a': a, 'b': b, 'op': '-'}) == str(a - b), f'trừ {a}-{b} sai')
cw, size, xr, colx, rows = dat_tinh.layout({'a': 247, 'b': 135}, BOX)
d = [colx(i) - colx(i + 1) for i in range(4)]; ok(max(d) - min(d) < EPS and abs(d[0] - cw) < EPS, 'đặt tính: các cột cách không đều')
ok(dat_tinh.result({'a': 426, 'b': 158, 'wrong': 'quen_nho'}) == '574', 'lỗi quên nhớ: sinh sai')
ok(dat_tinh.result({'a': 426, 'b': 158, 'wrong': 'viet_ca_hai'}) == '5714', 'lỗi viết cả hai chữ số: sinh sai')

# 7. chia cột
for _ in range(300):
    a, b = random.randint(10, 9999), random.randint(2, 9)
    ok(chia_cot.result({'a': a, 'b': b}) == divmod(a, b), f'chia {a}:{b} sai')

# 8. sơ đồ đoạn thẳng: độ dài tỉ lệ số
L1, L2 = so_do_doan.doan_px({'lon': 30, 'be': 20}, BOX); ok(abs(L1 / L2 - 1.5) < EPS, 'sơ đồ: đoạn không tỉ lệ 30 : 20')

# 9. lịch: ngày 1 rơi đúng thứ
for y, mo in [(2026, 12), (2027, 1), (2024, 2), (2026, 9)]:
    G = lich.grid(mo, y); col = G[0].index(1)
    ok(col == datetime.date(y, mo, 1).weekday(), f'lịch {mo}/{y}: ngày 1 sai thứ')
    ok(max(max(w) for w in G) == calendar.monthrange(y, mo)[1], f'lịch {mo}/{y}: thiếu ngày')

# 10. tiền, ô vuông
ok(tien.fmt(388000) == '388.000', 'tiền: định dạng nghìn sai')
ok(len(o_vuong.cells({'cot': 6, 'hang': 4, 'chu_nhat': [1, 1, 4, 2]})) == 8, 'ô vuông: đếm sai')

print('test hình học:', 'SẠCH' if not fails else f'{len(fails)} lỗi')
for f in fails: print(' -', f)
sys.exit(1 if fails else 0)
