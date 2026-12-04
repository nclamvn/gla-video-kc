"""Bố cục máy đọc (`dung`) cho 20 video mẫu chuỗi phân số lớp 4.
Chạy: python3 dung_phanso.py → chép kịch bản từ /home/claude/kc/m13/out sang scripts/ và gắn `dung` vào từng cảnh.
Không sửa kịch bản gốc; chỉ thêm trường máy đọc."""
import json, os, glob
SRC = '/home/claude/kc/m13/out'
HERE = os.path.dirname(os.path.abspath(__file__))

def N(ai='tun', tt='dung', bc='vui', o='nv', co=1.2, doi=None, luc=0, quay=True, seed=1):
    d = {'loai': 'nv', 'ai': ai, 'tu_the': tt, 'bieu_cam': bc, 'o': o, 'co': co, 'luc': luc, 'quay': quay, 'seed': seed}
    if doi: d['doi'] = doi
    return d
def B(n, to=0, o='trai_t', luc=.2, **k): return {'loai': 'banh', 'n': n, 'to': to, 'o': o, 'luc': luc, **k}
def T(n, to=0, o='trai_t', luc=.2, **k): return {'loai': 'thanh', 'n': n, 'to': to, 'o': o, 'luc': luc, **k}
def C(vach, muc, o='trai_t', luc=.2, **k): return {'loai': 'chai', 'vach': vach, 'muc': muc, 'o': o, 'luc': luc, **k}
def V(n, to=0, o='trai_t', luc=.2, **k): return {'loai': 'vuon', 'n': n, 'to': to, 'o': o, 'luc': luc, **k}
def E(s, o='phai_t', luc=.3, **k): return {'loai': 'bt', 's': s, 'o': o, 'luc': luc, **k}
def X(s, kieu='bang', o='duoi', luc=.4, **k): return {'loai': 'chu', 's': s, 'kieu': kieu, 'o': o, 'luc': luc, **k}
def S(steps, o='giua', luc=.3, **k): return {'loai': 'buoc', 'cac_buoc': steps, 'o': o, 'luc': luc, **k}
def H(o, luc, co=.6): return {'loai': 'hoi', 'o': o, 'luc': luc, 'co': co}
def OK(o, luc): return {'loai': 'dung_roi', 'o': o, 'luc': luc}
def Q(s=None, chu=None, luc='@đố con', **k): return {'loai': 'cau_hoi', 's': s, 'chu': chu, 'o': 'hoi', 'luc': luc, **k}
def CHOT(s): return X(s, 'chot', 'tren', 'dau')
def VG(n, to=0, o='trai_t', luc=.2, **k): return {'loai': 'vuong', 'n': n, 'to': to, 'o': o, 'luc': luc, **k}
def P(n, d, o='phai_t', luc=.2, **k): return {'loai': 'ps', 'n': n, 'd': d, 'o': o, 'luc': luc, **k}
def DONG(x, luc, y0=220, y1=700, mau='tim'): return {'loai': 'dong', 'x': x, 'y0': y0, 'y1': y1, 'o': 'giua', 'luc': luc, 'mau': mau}
LOI_BOX = [250, 230, 980, 520]                      # thẻ phép tính sai của cảnh 1 video lỗi
TUN_LON = [1320, 300, 400, 665]                     # Tũn to bên phải cảnh 1
NV_PHAI = [1490, 300, 400, 665]
TOP_BAR, BOT_BAR = [330, 190, 1100, 260], [330, 450, 1100, 260]   # hai thanh trên dưới (vạch 0 ở x = 374, dài 1012)
def bar_x(f): return 374 + 1012 * f
def LOI1(s, anchor_kq, anchor_viet, cung=None, nhan=None, luc_nhan=None):
    e = E(s, LOI_BOX, .2, co=125, the=True, sai=True, luc_kq=anchor_kq)
    if cung: e.update(cung=cung[0], luc_cung=cung[1], luc_cung2=cung[2])
    if nhan: e.update(nhan=nhan, luc_nhan=luc_nhan)
    return [e, H([1060, 240, 200, 200], anchor_viet, .55), N('tun', 'chi', 'cuoi', TUN_LON, 1.6, doi=[['@tũn viết', 'like', 'venh']])]
NV_HOI = lambda ai='mai': N(ai, 'nghi', 'bankhoan', [1560, 300, 400, 665], 1.15, seed=2)
L_HALF = (250, 190, 640, 720)        # nửa trái hẹp (khi có nhân vật bên phải và hình to ở giữa)

D = {}

# ---------------------------------------------------------------- CỘNG KHÁC MẪU, video lỗi (dựng lại video viết tay)
D['TH_04_SO_PS_CONG_KHACMAU__L1'] = {
 1: [E('1/2 + 1/4 = 2/6', [250, 230, 980, 520], .2, co=120, the=True, sai=True, luc_kq='@cộng tử', cung='tu_mau:+', luc_cung='@cộng tử', luc_cung2='@cộng mẫu'),
     H([1050, 240, 200, 200], '@viết hai phần sáu+0.6', .55),
     N('tun', 'chi', 'cuoi', [1320, 300, 400, 665], 1.75, doi=[['@tũn viết', 'like', 'venh']])],
 2: [B(2, 1, 'trai_t', '@một phần hai', nhan='1/2'),
     B(6, 2, 'phai_t', '@hai phần sáu', nhan='2/6', mau_nhan='cam', nua=True, luc_nua='@chưa tới nửa'),
     X('Cộng thêm mà lại nhỏ đi?', 'bang', 'duoi_cao', '@cộng thêm'),
     H([790, 430, 200, 200], '@vô lý', .8),
     N('tun', 'nghi', 'ngac_nhien', [1490, 300, 400, 665], 1.25, doi=[['@cộng thêm', None, 'bankhoan']])],
 3: [X('Quy đồng trước', 'bang', 'tren', 'dau'),
     B(2, 1, [230, 240, 740, 700], .1, cat=2, luc_cat='@bằng hai phần tư-0.6', them=1, luc_them='@cộng một phần tư'),
     E('1/2 = 2/4', [880, 280, 760, 420], '@một phần hai bằng', co=120, cam=[2], thay=[['@hai phần tư cộng', '2/4 + 1/4 = 3/4', {'cam': [0], 'xanh': [2]}]], dung=True),
     X('giữ mẫu số 4', 'dung', [900, 690, 720, 120], '@bằng ba phần tư'),
     OK([1660, 250, 160, 160], '@bằng ba phần tư+0.4'),
     N('tun', 'dung', 'vui', [1560, 300, 400, 665], 1.15, doi=[['@bằng ba phần tư', 'like', 'cuoi']])],
 4: [CHOT('Quy đồng trước, cộng tử sau'), Q('1/3 + 1/6 = ?'), NV_HOI()],
}

# ---------------------------------------------------------------- CỘNG CÙNG MẪU
D['TH_04_SO_PS_CONG_CUNGMAU__KN'] = {
 1: [VG(8, 3, 'trai_t', .2, co=.9, luc_to='@buổi sáng', to2=2, luc_to2='@buổi trưa'),
     E('Sáng 3/8 · Trưa 2/8', [900, 300, 620, 360], '@buổi sáng', co=95, the=True, hien='lan_luot', luc_het='@buổi trưa'),
     N('ba', 'chi', 'vui', 'nv', 1.15)],
 2: [VG(8, 3, 'giua_t', .1, luc_to=.1, to2=2, luc_to2='@thêm hai phần', dem=5, luc_dem='@tất cả', nhip_dem=.3),
     X('3 phần + 2 phần = 5 phần, vẫn chia 8', 'bang', 'duoi_cao', '@tất cả'), N('mai', 'chi', 'vui')],
 3: [E('3/8 + 2/8 = 5/8', 'giua_t', '@ba phần tám', co=140, the=True, hien='lan_luot', luc_het='@năm phần tám', dung=True, nm='tu_cam', luc_nm='@cộng hai tử số'),
     X('Cộng tử số, giữ nguyên mẫu số', 'dung', 'duoi_cao', '@cộng hai tử số'), N('mai', 'chi', 'vui')],
 4: [VG(8, 5, 'giua_t', .1, nhan='8 phần', dem=8, luc_dem='@chia mấy phần', nhip_dem=.22),
     X('Mẫu số giữ nguyên', 'bang', 'duoi_cao', '@ăn thêm'),
     N('tun', 'nghi', 'bankhoan', doi=[['@mẫu số cho biết', 'dung', 'vui']])],
 5: [E('3/8 + 2/8 = 5/8', 'giua_t', .2, co=130, nm='tu_cam', luc_nm='@cộng tử số'),
     X('Cộng tử số, giữ nguyên mẫu số', 'chot', 'duoi_cao', '@cộng tử số'), N('mai', 'like', 'cuoi')],
 6: [CHOT('Cộng tử số, giữ nguyên mẫu số'), Q('2/7 + 3/7 = ?'), NV_HOI('tun')],
}
D['TH_04_SO_PS_CONG_CUNGMAU__L1'] = {
 1: LOI1('2/5 + 1/5 = 3/10', '@cộng tử', '@viết ba phần mười+0.5', cung=('tu_mau:+', '@cộng tử', '@cộng mẫu')),
 2: [T(5, 2, TOP_BAR, '@hai phần năm', nhan='2/5', nhan_trai=True),
     T(10, 3, BOT_BAR, '@ba phần mười', nhan='3/10', nhan_trai=True, mau_nhan='tim'),
     DONG(bar_x(.4), '@còn nhỏ hơn'),
     X('Cộng thêm mà lại ít đi?', 'bang', 'duoi_cao', '@ăn thêm'),
     N('tun', 'nghi', 'ngac_nhien', NV_PHAI, 1.2, doi=[['@ăn thêm', None, 'bankhoan']])],
 3: [T(5, 2, [190, 190, 1100, 300], .1, them=1, luc_them='@cộng một phần năm', dem=5, luc_dem='@chia mấy phần', nhip_dem=.3),
     E('2/5 + 1/5 = 3/5', [190, 500, 1100, 300], '@hai phần năm cộng', co=110, the=True, dung=True, hien='lan_luot', luc_het='@bằng ba phần năm'),
     N('tun', 'dung', 'vui', doi=[['@bằng ba phần năm', 'like', 'cuoi']])],
 4: [CHOT('Cộng tử, giữ mẫu'), Q('3/8 + 4/8 = ?'), NV_HOI()],
}
# ---------------------------------------------------------------- CỘNG KHÁC MẪU, khái niệm
D['TH_04_SO_PS_CONG_KHACMAU__KN'] = {
 1: [V(8, 2, 'giua_t', .2, luc_to='@mai tưới', mau='xanh', to2=3, mau2='cam', luc_to2='@tũn tưới'),
     E('Mai: 1/4 · Tũn: 3/8', 'duoi_cao', '@mai tưới', co=78, hien='lan_luot', luc_het='@tũn tưới'),
     N('mai', 'chi', 'vui', 'nv_trai', 1.1, quay=False), N('tun', 'chi', 'vui', 'nv', 1.1)],
 2: [V(4, 1, 'giua_t', .1, mau='xanh', cat=2, luc_cat='@chia mỗi phần tư'),
     E('1/4 = 2/8', 'duoi_cao', '@phần của mai', co=78, dung=True), N('mai', 'chi', 'vui')],
 3: [E('1/4 + 3/8', 'giua_t', .1, co=125, the=True, thay=[['@hai phần tám cộng', '2/8 + 3/8 = 5/8']], dung=True), N('mai', 'chi', 'vui')],
 4: [V(8, 2, 'giua_t', .1, mau='xanh', to2=3, mau2='cam', dem=5, luc_dem='@đếm các luống', nhip_dem=.4),
     X('5 luống trong 8', 'bang', 'duoi_cao', '@đúng năm luống'), N('tun', 'dung', 'vui', doi=[['@đúng năm luống', 'like', 'cuoi']])],
 5: [S(['quy đồng', 'cộng tử, giữ mẫu'], 'giua_rong', '@quy đồng trước', nhip=1.4),
     X('Quy đồng trước, cộng tử sau', 'chot', 'duoi_cao', '@giữ mẫu số chung'), N('mai', 'like', 'cuoi')],
 6: [CHOT('Quy đồng trước, cộng tử sau'), Q('1/2 + 1/4 = ?'), NV_HOI('tun')],
}
# ---------------------------------------------------------------- ĐỌC VIẾT
D['TH_04_SO_PS_DOCVIET__KN'] = {
 1: [V(5, 3, 'giua_t', .2, luc_to='@bà trồng cải', mau='xanh'),
     X('Vườn 5 luống, 3 luống cải', 'bang', 'duoi_cao', '@bà trồng cải'), N('ba', 'chi', 'vui')],
 2: [V(5, 3, 'trai_t', .1, mau='xanh'),
     P(3, 5, [900, 200, 560, 560], '@kẻ gạch ngang', co=230, luc_mau='@viết số năm', luc_tu='@viết số ba'),
     X('Gạch ngang · 5 dưới · 3 trên', 'nho', 'duoi_cao', '@kẻ gạch ngang'), N('mai', 'chi', 'vui', 'nv', 1.1)],
 3: [P(3, 5, 'giua_t', .1, co=250, doc=True, doc_chu=['ba', 'phần', 'năm'], luc_doc0='@tử số trước', luc_doc1='@chữ phần', luc_doc2='@rồi mẫu số'),
     N('mai', 'chi', 'vui')],
 4: [P(7, 10, 'trai_t', '@bảy trên', co=190, doc=True, doc_chu=['bảy', 'phần', 'mười'], luc_doc0='@đọc là bảy'),
     P(9, 2, 'phai_t', '@chín trên', co=190, doc=True, doc_chu=['chín', 'phần', 'hai'], luc_doc0='@đọc là chín')],
 5: [P(3, 5, 'trai_t', .2, co=190, tieu_de='Viết', nhan_tu='tử số', nhan_mau='mẫu số', luc_nhan_mau='@mẫu số dưới', luc_nhan_tu='@tử số trên'),
     P(3, 5, 'phai_t', '@đọc', co=190, tieu_de='Đọc', doc=True, luc_doc0='@từ trên xuống')],
 6: [CHOT('Đọc từ trên xuống'), Q('4/7', chu='đọc là gì?'), NV_HOI('tun')],
}
D['TH_04_SO_PS_DOCVIET__L1'] = {
 1: [P(3, 5, [300, 190, 800, 560], .2, co=220, the=True),
     X('Tũn đọc: năm phần ba', 'sai', [300, 780, 800, 130], '@tũn đọc to'),
     H([1060, 230, 200, 200], 'het', .55),
     N('tun', 'chi', 'venh', TUN_LON, 1.6, doi=[['@tũn đọc to', 'like', 'cuoi']])],
 2: [T(3, 3, [190, 190, 720, 330], '@chia ba phần', nhan='5/3', mau_nhan='tim', luc_to='@lấy năm phần'),
     H([780, 200, 200, 200], '@lấy năm phần+0.6', .6),
     T(5, 3, [960, 190, 720, 330], '@chia năm phần', nhan='3/5', luc_to='@chỉ lấy ba'),
     X('Năm phần ba không phải 3/5', 'bang', 'duoi_cao', '@hình không khớp')],
 3: [P(3, 5, 'giua_t', .1, co=250, doc=True, doc_chu=['ba', 'phần', 'năm'], luc_doc0='@tử số trước', luc_doc1='@chữ phần', luc_doc2='@rồi mẫu số'),
     N('tun', 'dung', 'vui', doi=[['@đọc là ba phần năm', 'like', 'cuoi']])],
 4: [CHOT('Đọc từ trên xuống'), Q('7/9', chu='đọc là gì?'), NV_HOI()],
}
# ---------------------------------------------------------------- KHÁI NIỆM PHÂN SỐ
D['TH_04_SO_PS_KHAINIEM__KN'] = {
 1: [VG(4, 1, 'giua_t', .2, mau='vang', luc_to='@mai lấy', to2=2, mau2='cam', luc_to2='@tũn lấy'),
     X('Bánh chia 4 phần bằng nhau', 'bang', 'duoi_cao', '@bốn phần bằng nhau'),
     N('ba', 'chi', 'vui', 'nv_trai', 1.1, quay=False), N('tun', 'dung', 'vui', 'nv', 1.15, doi=[['@tũn lấy', 'like', 'cuoi']])],
 2: [VG(4, 2, 'giua_t', .1, luc_to='@tũn lấy hai phần', dem=4, luc_dem='@ta đếm', nhip_dem=.45),
     X('4 phần bằng nhau, Tũn lấy 2', 'bang', 'duoi_cao', '@tũn lấy hai phần'),
     N('tun', 'nghi', 'bankhoan', doi=[['@tũn lấy hai phần', 'like', 'cuoi']])],
 3: [VG(4, 2, 'trai_t', .1),
     P(2, 4, 'phai_t', '@ta viết', co=230, nhan_mau='mẫu số', luc_nhan_mau='@là mẫu số', nhan_tu='tử số', luc_nhan_tu='@là tử số')],
 4: [VG(4, 1, 'trai_t', .1, mau='vang', nhan='1/4'),
     B(4, 0, 'phai_t', '@bánh cắt to nhỏ', lech=True),
     H([1120, 300, 200, 200], '@chưa viết được', .7),
     X('Các phần phải bằng nhau', 'bang', 'duoi_cao', '@các phần phải bằng nhau')],
 5: [P(2, 4, 'giua_t', .1, co=250, nhan_mau='chia mấy phần', luc_nhan_mau='@chia mấy phần', nhan_tu='lấy mấy phần', luc_nhan_tu='@lấy mấy phần'),
     N('mai', 'like', 'cuoi')],
 6: [Q(chu='? phần ? thanh kẹo'), T(5, 3, [470, 400, 780, 200], '@thanh kẹo lạc', luc_to='@mai ăn ba phần'), NV_HOI()],
}
D['TH_04_SO_PS_KHAINIEM__L1'] = {
 1: [T(5, 2, [190, 190, 1000, 300], .2, luc_to='@tũn ăn hai phần'),
     E('5/2 ?', [400, 520, 600, 330], '@tũn viết ngay', co=130, the=True, sai=True),
     N('tun', 'chi', 'cuoi', TUN_LON, 1.6, doi=[['@tũn viết', 'like', 'venh']])],
 2: [T(2, 2, [190, 220, 1000, 360], '@chia thành hai phần', nhan='5/2', mau_nhan='tim', luc_to='@rồi lấy năm phần'),
     H([1160, 250, 200, 200], '@lấy đâu ra', .7),
     X('Chia 2 phần mà lấy 5 phần?', 'bang', 'duoi_cao', '@lấy đâu ra'),
     N('tun', 'nghi', 'bankhoan', NV_PHAI, 1.2)],
 3: [T(5, 2, [160, 220, 820, 300], .1),
     P(2, 5, [990, 160, 560, 600], '@số dưới gạch', co=200, luc_mau='@số dưới gạch', luc_tu='@số trên', nhan_mau='chia 5', luc_nhan_mau='@ở đây là năm', nhan_tu='lấy 2', luc_nhan_tu='@ở đây là hai'),
     OK([500, 600, 160, 160], '@tũn ăn hai phần năm')],
 4: [CHOT('Chia ở dưới, lấy ở trên'), Q(), B(6, 1, [560, 400, 600, 330], '@chiếc bánh chia sáu', luc_to='@mai lấy một phần'), NV_HOI()],
}
# ---------------------------------------------------------------- QUY ĐỒNG
D['TH_04_SO_PS_QUYDONG_L4__KN'] = {
 1: [B(3, 1, 'trai_t', '@mai có', nhan='1/3'), B(6, 5, 'phai_t', '@tũn có', nhan='5/6'),
     X('Mai', 'nho', [190, 790, 740, 90], '@mai có'), X('Tũn', 'nho', [850, 790, 740, 90], '@tũn có')],
 2: [B(3, 1, 'giua_t', .1, cat=2, luc_cat='@cắt đôi'),
     E('1/3 = 2/6', 'duoi_cao', '@thành hai phần', co=78, dung=True), N('mai', 'chi', 'vui')],
 3: [X('6 : 3 = 2', 'bang', 'tren', '@sáu chia ba'),
     E('1/3 = 2/6', [190, 300, 900, 480], '@ta nhân', co=130, nhan='x2', luc_nhan='@với hai', luc_kq='@bằng hai phần sáu', dung=True),
     E('5/6', [1080, 300, 420, 480], '@cùng mẫu số sáu', co=130)],
 4: [B(3, 1, 'trai_t', .1, nhan='1/3'),
     B(6, 2, 'phai_t', .3, nhan='2/6', den='@nếu đổi mẫu'),
     B(6, 1, 'phai_t', '@nếu đổi mẫu', nhan='1/6', mau='tim', mau_nhan='tim'),
     H([1110, 280, 200, 200], '@nhỏ đi một nửa', .6),
     X('Phần tô màu phải giữ nguyên', 'bang', 'duoi_cao', '@không đổi')],
 5: [E('1/3 = 2/6', 'giua_t', .2, co=130, nhan='x2', luc_nhan=.8),
     X('Mẫu nhân mấy, tử nhân bấy nhiêu', 'chot', 'duoi_cao', '@rồi nhân'), N('mai', 'like', 'cuoi')],
 6: [CHOT('Mẫu nhân mấy, tử nhân bấy nhiêu'), Q('1/4 = ?/8'), NV_HOI('tun')],
}
D['TH_04_SO_PS_QUYDONG_L4__L1'] = {
 1: [E('1/2 và 3/4', LOI_BOX, .2, co=125, the=True, den='@tũn đổi'),
     E('1/2 -> 1/4 ?', LOI_BOX, '@tũn đổi', co=125, the=True, sai=True),
     H([1060, 240, 200, 200], '@thành một phần tư+0.4', .55),
     N('tun', 'chi', 'cuoi', TUN_LON, 1.6, doi=[['@tũn đổi', 'like', 'venh']])],
 2: [B(2, 1, 'trai_t', '@một phần hai là', nhan='1/2'), B(4, 1, 'phai_t', '@một phần tư chỉ', nhan='1/4', mau_nhan='tim'),
     X('Nửa bánh không bằng một góc', 'bang', 'duoi_cao', '@nhỏ đi một nửa'),
     N('tun', 'nghi', 'ngac_nhien', NV_PHAI, 1.2, doi=[['@nhỏ đi một nửa', None, 'bankhoan']])],
 3: [B(2, 1, 'trai_t', .1, cat=2, luc_cat='@chỉ cắt'),
     E('1/2 = 2/4', 'phai_t', '@mẫu số nhân hai', co=130, nhan='x2', luc_nhan='@tử số cũng nhân', luc_kq='@bằng hai phần tư', dung=True),
     OK([1580, 250, 160, 160], '@phần bánh giữ nguyên')],
 4: [CHOT('Mẫu nhân mấy, tử nhân bấy nhiêu'), Q('2/3 -> ?/9'), NV_HOI()],
}
# ---------------------------------------------------------------- RÚT GỌN
D['TH_04_SO_PS_RUTGON_L4__KN'] = {
 1: [VG(8, 4, 'trai_t', .2, luc_to='@tũn ăn bốn phần'),
     E('4/8', [850, 260, 600, 440], '@bốn phần tám', co=150, the=True),
     N('tun', 'like', 'cuoi', 'nv', 1.15)],
 2: [VG(8, 4, 'trai_t', .1, nua=True, luc_nua='@một nửa'),
     E('4/8 = 1/2', [850, 260, 640, 440], '@bốn phần tám bằng', co=125, the=True, dung=True)],
 3: [X('Chia cả tử và mẫu cho cùng một số', 'bang', 'tren', 'dau'),
     E('4/8 -> 2/4 -> 1/2', 'giua_rong', '@bốn và tám', co=135, hien='lan_luot', luc_het='@được một phần hai',
       nhan=[':2', ':2'], luc_nhan0='@bốn và tám cùng', luc_nhan1='@lại cùng chia hết')],
 4: [E('1/2', [190, 200, 700, 420], .1, co=150, the=True, dung=True),
     X('Tối giản', 'dung', [190, 640, 700, 120], '@phân số tối giản'),
     E('4/8 = 1/2', [930, 200, 660, 420], '@muốn nhanh hơn', co=120, nhan=':4', luc_nhan='@cho bốn')],
 5: [E('4/8 -> 2/4 -> 1/2', 'giua_rong', .2, co=125, nhan=[':2', ':2'], luc_nhan=.6),
     X('Cùng chia tử và mẫu, đến khi tối giản', 'chot', 'duoi_cao', '@đến khi')],
 6: [CHOT('Cùng chia tử và mẫu, đến khi tối giản'), Q('6/12'), NV_HOI()],
}
D['TH_04_SO_PS_RUTGON_L4__L1'] = {
 1: LOI1('6/9 -> 3/3 ?', '@chia tử số', '@viết ba phần ba+0.5', nhan=[':2|:3'], luc_nhan='@chia tử số'),
 2: [B(3, 3, 'trai_t', '@ba phần ba là', nhan='3/3', mau_nhan='tim'), B(9, 6, 'phai_t', '@mà sáu phần chín', nhan='6/9'),
     X('6/9 chưa tới cả bánh', 'bang', 'duoi_cao', '@chưa tới'),
     N('tun', 'nghi', 'ngac_nhien', [1520, 300, 400, 665], 1.15)],
 3: [B(9, 6, 'trai_t', .1, den='@được hai phần ba'),
     B(3, 2, 'trai_t', '@được hai phần ba'),
     E('6/9 = 2/3', 'phai_t', '@sáu và chín', co=130, nhan=':3', luc_nhan='@chia hết cho ba', luc_kq='@được hai phần ba', dung=True),
     X('Cùng chia cho 3', 'dung', 'duoi_cao', '@chia hết cho ba')],
 4: [CHOT('Cùng một số chia trên và dưới'), Q('8/12'), NV_HOI()],
}
# ---------------------------------------------------------------- SO SÁNH CÙNG MẪU
D['TH_04_SO_PS_SOSANH_CUNGMAU__KN'] = {
 1: [T(5, 2, TOP_BAR, .2, luc_to='@mai ăn hai', nhan='Mai', nhan_trai=True),
     T(5, 4, BOT_BAR, .4, luc_to='@tũn ăn bốn', nhan='Tũn', nhan_trai=True),
     N('mai', 'nghi', 'bankhoan', 'nv', 1.1)],
 2: [T(5, 2, TOP_BAR, .1, nhan='2/5', nhan_trai=True, luc_nhan='@hai phần năm'),
     T(5, 4, BOT_BAR, .1, nhan='4/5', nhan_trai=True, luc_nhan='@bốn phần năm'),
     X('Cùng mẫu: khoanh to bằng nhau', 'bang', 'duoi_cao', '@các khoanh'), N('mai', 'chi', 'vui', 'nv', 1.1)],
 3: [E('4/5 > 2/5', 'giua_t', '@hai phân số', co=150, the=True, nm='tu', luc_nm='@so tử số', luc_kq='@nên bốn phần năm'), N('mai', 'chi', 'vui')],
 4: [E('1/5 4/5 3/5', 'giua_t', '@xếp ba phân số', co=130, thay=[['@từ bé đến lớn', '1/5 < 3/5 < 4/5']], nm='tu_cam', luc_nm='@nhìn tử số'),
     N('mai', 'chi', 'vui')],
 5: [E('4/5 > 2/5', 'giua_t', .2, co=140, nm='tu', luc_nm='@tử số lớn hơn'),
     X('Cùng mẫu: so tử số', 'chot', 'duoi_cao', '@tử số lớn hơn'), N('mai', 'like', 'cuoi')],
 6: [CHOT('Cùng mẫu: so tử số'), Q('3/7 5/7', chu='Lớn hơn?'), NV_HOI('tun')],
}
D['TH_04_SO_PS_SOSANH_CUNGMAU__L1'] = {
 1: [E('2/7 và 5/7', LOI_BOX, .2, co=125, the=True, khoanh_mau=True, luc_khoanh='@nhìn mẫu số', thay=[['@tũn kết luận', '2/7 = 5/7 ?']], tim=[1], hoi_tim=True),
     H([1060, 240, 200, 200], '@bằng nhau', .55),
     N('tun', 'chi', 'cuoi', TUN_LON, 1.6, doi=[['@tũn kết luận', 'like', 'venh']])],
 2: [T(7, 2, TOP_BAR, .2, luc_to='@tô hai phần', nhan='2/7', nhan_trai=True),
     T(7, 5, BOT_BAR, .3, luc_to='@tô năm phần', nhan='5/7', nhan_trai=True),
     DONG(bar_x(2 / 7), '@rõ ràng'), DONG(bar_x(5 / 7), '@rõ ràng'),
     X('Tô 2 phần và tô 5 phần', 'bang', 'duoi_cao', '@rõ ràng'), N('tun', 'nghi', 'ngac_nhien', NV_PHAI, 1.15)],
 3: [E('2/7 = 5/7', 'giua_t', .1, co=140, nm='tu', luc_nm='@phải so tử số', thay=[['@nên năm phần bảy', '5/7 > 2/7']]),
     X('Cùng mẫu: so tử', 'dung', 'duoi_cao', '@phải so tử số'),
     N('tun', 'dung', 'vui', doi=[['@nên năm phần bảy', 'like', 'cuoi']])],
 4: [CHOT('Cùng mẫu, so tử'), Q('4/9 6/9', chu='Bé hơn?'), NV_HOI()],
}
# ---------------------------------------------------------------- SO SÁNH KHÁC MẪU
D['TH_04_SO_PS_SOSANH_KHACMAU__KN'] = {
 1: [C(3, 3, 'trai_t', .2, co=.9, muc2=1, luc_muc2='@mai uống', nhan='Mai'),
     C(6, 6, 'phai_t', .2, co=.9, muc2=1, luc_muc2='@tũn uống', nhan='Tũn'),
     E('Mai: 2/3 · Tũn: 5/6', 'duoi_cao', '@mai uống', co=72, hien='lan_luot', luc_het='@tũn uống')],
 2: [C(3, 1, 'trai_t', .1, co=.9, nhan='1/3'), C(6, 1, 'phai_t', .1, co=.9, nhan='1/6'),
     X('Khác mẫu: các phần không bằng nhau', 'bang', 'duoi_cao', '@chưa so tử số')],
 3: [C(3, 2, 'trai_t', .1, co=.9, nhan='2/3', cat=2, luc_cat='@được bốn phần sáu'),
     E('2/3 = 4/6', 'phai_t', '@quy đồng', co=130, nhan='x2', luc_nhan='@với hai', luc_kq='@được bốn phần sáu', dung=True)],
 4: [C(6, 4, 'trai_t', .1, co=.9, nhan='4/6'), C(6, 5, 'phai_t', .1, co=.9, nhan='5/6'),
     E('5/6 > 4/6', 'duoi_cao', '@năm lớn hơn bốn', co=78, thay=[['@vậy năm phần sáu', '5/6 > 2/3']])],
 5: [S(['quy đồng', 'so tử'], 'giua_rong', '@quy đồng trước', nhip=1.3),
     X('Quy đồng trước, so tử sau', 'chot', 'duoi_cao', '@rồi mới so'), N('mai', 'like', 'cuoi')],
 6: [CHOT('Quy đồng trước, so tử sau'), Q('1/2 3/8', chu='Lớn hơn?'), NV_HOI('tun')],
}
D['TH_04_SO_PS_SOSANH_KHACMAU__L1'] = {
 1: [E('1/2 và 1/8', LOI_BOX, .2, co=125, the=True, khoanh_mau=True, luc_khoanh='@tám lớn hơn hai', thay=[['@vậy một phần tám', '1/8 > 1/2 ?']], tim=[1], hoi_tim=True),
     H([1060, 240, 200, 200], 'het', .55),
     N('tun', 'nghi', 'venh', TUN_LON, 1.6, doi=[['@vậy một phần tám', 'like', 'venh']])],
 2: [B(2, 1, 'trai_t', '@một cái chia đôi', nhan='1/2'), B(8, 1, 'phai_t', '@một cái chia tám', nhan='1/8'),
     X('Chia càng nhiều, miếng càng nhỏ', 'bang', 'duoi_cao', '@nhỏ hơn hẳn'),
     N('tun', 'nghi', 'ngac_nhien', NV_PHAI, 1.15)],
 3: [B(2, 1, 'trai_t', .1, cat=4, luc_cat='@một phần hai bằng'),
     E('1/2 = 4/8', 'phai_t', '@một phần hai bằng', co=120, nhan='x4', luc_kq='@bằng bốn phần tám', thay=[['@bốn phần tám lớn hơn', '4/8 > 1/8', {'dung': False, 'xanh': [0]}]], dung=True)],
 4: [CHOT('Quy đồng rồi mới so'), Q('3/4 5/8', chu='Lớn hơn?'), NV_HOI()],
}
# ---------------------------------------------------------------- TÍNH CHẤT CƠ BẢN
D['TH_04_SO_PS_TINHCHAT__KN'] = {
 1: [T(2, 1, TOP_BAR, '@mai bẻ', luc_to='@ăn một phần', nhan='Mai', nhan_trai=True),
     T(4, 2, BOT_BAR, '@tũn bẻ', luc_to='@ăn hai phần', nhan='Tũn', nhan_trai=True),
     E('Mai: 1/2 · Tũn: 2/4', 'duoi_cao', '@ăn hai phần', co=72)],
 2: [T(2, 1, TOP_BAR, .1, nhan='1/2', nhan_trai=True), T(4, 2, BOT_BAR, .1, nhan='2/4', nhan_trai=True),
     DONG(bar_x(.5), '@phần đã ăn', mau='xanh'),
     E('1/2 = 2/4', 'duoi_cao', '@vậy một phần hai', co=78, dung=True)],
 3: [T(2, 1, [160, 220, 820, 300], .1, cat=2, luc_cat='@mỗi phần được bẻ đôi'),
     E('1/2 = 2/4', [1000, 200, 560, 480], .3, co=120, nhan='x2', luc_nhan='@ta nhân'),
     X('Nhân cả tử và mẫu với 2', 'bang', 'duoi_cao', '@ta nhân')],
 4: [E('2/4 = 1/2', [160, 170, 760, 400], '@gom từng cặp', co=110, nhan=':2', luc_nhan='@cho hai'),
     T(2, 1, [1000, 200, 600, 230], '@nếu chỉ nhân', nhan='1/2', nhan_trai=True),
     T(2, 2, [1000, 440, 600, 230], '@phần kẹo sẽ dài ra', nhan='2/2', nhan_trai=True, mau='tim', mau_nhan='tim'),
     H([1620, 300, 160, 160], '@không còn bằng', .5),
     X('Chỉ nhân tử: phần kẹo thay đổi', 'bang', 'duoi_cao', '@nếu chỉ nhân')],
 5: [E('1/2 = 2/4', 'giua_t', .2, co=130, nhan='x2', luc_nhan=.8),
     X('Cả tử và mẫu: cùng nhân, cùng chia', 'chot', 'duoi_cao', '@ta được'), N('mai', 'like', 'cuoi')],
 6: [CHOT('Cả tử và mẫu: cùng nhân, cùng chia'), Q('2/3 = ?/?', nhan='x2'), NV_HOI('tun')],
}
D['TH_04_SO_PS_TINHCHAT__L1'] = {
 1: [E('1/3 = 2/3 ?', LOI_BOX, .2, co=125, the=True, sai=True, luc_kq='@được hai phần ba', nhan='x2|', luc_nhan='@nhân tử số'),
     H([1060, 240, 200, 200], '@được hai phần ba+0.5', .55),
     N('tun', 'chi', 'cuoi', TUN_LON, 1.6, doi=[['@được hai phần ba', 'like', 'venh']])],
 2: [T(3, 1, TOP_BAR, '@một phần ba là', nhan='1/3', nhan_trai=True),
     T(3, 2, BOT_BAR, '@hai phần ba là', nhan='2/3', nhan_trai=True, mau_nhan='tim'),
     DONG(bar_x(1 / 3), '@dài gấp đôi'), DONG(bar_x(2 / 3), '@dài gấp đôi'),
     X('1/3 và 2/3 khác nhau', 'bang', 'duoi_cao', '@đâu có bằng'), N('tun', 'nghi', 'ngac_nhien', NV_PHAI, 1.15)],
 3: [T(3, 1, TOP_BAR, .1, nhan='1/3', nhan_trai=True),
     T(3, 1, BOT_BAR, .1, cat=2, luc_cat='@mỗi khúc cắt đôi', nhan='2/6', nhan_trai=True, luc_nhan='@bằng hai phần sáu'),
     DONG(bar_x(1 / 3), '@phần kẹo vẫn', mau='xanh'),
     E('1/3 = 2/6', 'duoi_cao', '@nhân cả tử số', co=78, dung=True)],
 4: [Q('6/10 6/5 5/7', chu='Phân số nào bằng 3/5?'), NV_HOI()],
}
# ---------------------------------------------------------------- TRỪ CÙNG MẪU
D['TH_04_SO_PS_TRU_CUNGMAU__KN'] = {
 1: [C(6, 5, 'trai_t', .2, muc2=3, luc_muc2='@tũn rót ra', nhan='5/6', luc_nhan='@năm phần sáu chai'),
     E('Có 5/6 chai · rót ra 2/6', [850, 300, 640, 300], '@năm phần sáu chai', co=90, the=True, hien='lan_luot', luc_het='@rót ra hai vạch'),
     N('tun', 'chi', 'vui', 'nv', 1.1)],
 2: [C(6, 5, 'trai_t', .1, muc2=3, luc_muc2='@bớt hai vạch'),
     X('5 vạch − 2 vạch = 3 vạch', 'bang', [850, 300, 720, 140], '@còn ba vạch'),
     X('Vẫn chia 6 vạch', 'dung', [850, 500, 720, 140], '@vẫn là sáu')],
 3: [E('5/6 − 2/6 = 3/6', 'giua_t', '@năm phần sáu', co=140, the=True, hien='lan_luot', luc_het='@bằng ba phần sáu', dung=True),
     X('Trừ tử số, giữ nguyên mẫu số', 'dung', 'duoi_cao', '@trừ tử số'), N('mai', 'chi', 'vui')],
 4: [E('3/0 ?', 'trai_t', '@ba phần không', co=160, the=True, sai=True),
     C(0, 0, 'phai_t', '@không có cái chai', so_vach=False),
     H([1300, 240, 200, 200], '@không phần cả', .6),
     X('Trừ cả mẫu: 3/0 vô lý', 'bang', 'duoi_cao', '@nếu trừ cả mẫu')],
 5: [E('5/6 − 2/6 = 3/6', 'giua_t', .2, co=120, nm='tu_cam', luc_nm='@trừ tử số'),
     X('Trừ tử số, giữ nguyên mẫu số', 'chot', 'duoi_cao', '@trừ tử số'), N('mai', 'like', 'cuoi')],
 6: [CHOT('Trừ tử số, giữ nguyên mẫu số'), Q('7/9 − 4/9 = ?'), NV_HOI('tun')],
}
D['TH_04_SO_PS_TRU_CUNGMAU__L1'] = {
 1: LOI1('4/7 − 1/7 = 3/6', '@trừ tử', '@viết ba phần sáu+0.5', cung=('tu_mau:−', '@trừ tử', '@trừ mẫu')),
 2: [C(7, 4, 'trai_t', .1, muc2=3, luc_muc2='@rót ra một vạch', nhan='7 vạch'),
     X('Chai vẫn chia 7 vạch', 'bang', [850, 330, 700, 140], '@chai vẫn chia'),
     H([1100, 520, 200, 200], '@đâu thành sáu', .6),
     N('tun', 'nghi', 'ngac_nhien', [1530, 300, 400, 665], 1.15)],
 3: [E('4/7 − 1/7 = 3/7', 'giua_t', '@bốn phần bảy', co=140, the=True, hien='lan_luot', luc_het='@bằng ba phần bảy', dung=True),
     X('Mẫu số giữ nguyên', 'dung', 'duoi_cao', '@bằng ba phần bảy'),
     N('tun', 'dung', 'vui', doi=[['@bằng ba phần bảy', 'like', 'cuoi']])],
 4: [CHOT('Trừ tử, giữ mẫu'), Q('5/9 − 2/9 = ?'), NV_HOI()],
}

def build():
    os.makedirs(os.path.join(HERE, 'scripts'), exist_ok=True)
    n = 0
    for f in sorted(glob.glob(os.path.join(SRC, '*.script.json'))):
        s = json.load(open(f, encoding='utf-8')); vid = s['video_id']
        if vid in D:
            for c in s['canh']:
                if c['id'] in D[vid]: c['dung'] = D[vid][c['id']]
        json.dump(s, open(os.path.join(HERE, 'scripts', vid + '.script.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        n += 1
    print(n, 'kịch bản;', len(D), 'có dung')

if __name__ == '__main__':
    build()
