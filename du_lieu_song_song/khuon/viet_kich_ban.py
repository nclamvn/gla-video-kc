"""Viết 7 kịch bản mẫu (mỗi khuôn một KC thật) theo schema skill kich-ban-video-kc, kèm trường `dung` cho máy dựng,
rồi chạy máy kiểm của skill (sao từ m13/build.py). Lỗi nào cũng chặn."""
import json, os, re, sys
import openpyxl
from fontTools.ttLib import TTFont
sys.path.insert(0, '/home/claude/lesson2')
from prims import dat_tinh

HERE = os.path.dirname(os.path.abspath(__file__))
G = json.load(open('/home/claude/kc/enrich/kc_graph.json', encoding='utf-8'))
wb = openpyxl.load_workbook('/home/claude/kc/Danh_muc_KC_Toan_lop1-5_ke_hoach_video_v2.xlsx', data_only=True, read_only=True)
YCCD = {r[0]: r[4] for r in wb['Kế hoạch video'].iter_rows(min_row=2, values_only=True) if r[0]}
CMAP = TTFont('/home/claude/poc/fonts/Nunito.ttf').getBestCmap()
VOICE = {'voice_id': '558B1EcdabtcSdleer40', 'model': 'eleven_v4'}
CAM = ['ngốc', 'dở', 'sai bét', 'kém']

def nv(ai, tu_the='dung', bieu_cam='vui', o='nv', co=1.15, doi=None, luc=0, quay=True):
    d = {'loai': 'nv', 'ai': ai, 'tu_the': tu_the, 'bieu_cam': bieu_cam, 'o': o, 'co': co, 'luc': luc, 'quay': quay}
    if doi: d['doi'] = doi
    return d

def chu(s, kieu='bang', o='tren', luc=0, **kw): return dict(loai='chu', s=s, kieu=kieu, o=o, luc=luc, **kw)

K = {}
# ---------------------------------------------------------------- 1. khái niệm số
K['khai_niem_so'] = dict(
    kc='TH_01_SO_CHUC_DONVI', tieu_de='Chục và đơn vị', chip='Chục và đơn vị',
    muc_tieu='Sau video, học sinh đếm được số que theo chục và đơn vị, đọc và viết được số tròn chục.',
    canh=[
        ('tinh_huong', 'Bà nội đưa Tũn một nắm que tính và hỏi: có tất cả bao nhiêu que? Đếm từng que một thì vừa lâu vừa dễ nhầm.',
         'Bà đưa nắm que; Tũn băn khoăn đứng cạnh 13 que rời.', 'Có bao nhiêu que tính?', {'que': 13},
         [chu('Có bao nhiêu que tính?'), {'loai': 'que_tinh', 'le': 13, 'o': (430, 250, 1040, 640), 'luc': 0.3}, nv('ba', 'chi', 'vui', 'nv_trai', 1.0, quay=False),
          nv('tun', 'nghi', 'bankhoan', 'nv', 1.15, [['@dễ nhầm', 'om', 'met']])]),
        ('vat_that', 'Mình đếm đủ mười que rồi buộc lại thành một bó. Một bó mười que gọi là một chục.',
         'Mười que dồn lại, buộc dây cam thành một bó.', 'Mười que là một chục', {'bo': 1, 'le': 3},
         [{'loai': 'que_tinh', 'le': 13, 'o': (110, 250, 1340, 640), 'luc': 0, 'luc_buoc': '@buộc lại'},
          chu('Mười que là một chục', 'dung', luc='@gọi là'), nv('tun', 'chi', 'ngac_nhien', 'nv', 1.15, [['@gọi là', 'like', 'cuoi']])]),
        ('goi_ten', 'Một bó là một chục, ba que lẻ là ba đơn vị. Một chục và ba đơn vị là mười ba.',
         'Bó và que lẻ có nhãn; bảng chục – đơn vị điền 1 và 3.', '1 chục 3 đơn vị: 13', {},
         [{'loai': 'que_tinh', 'bo': 1, 'le': 3, 'label': True, 'o': (110, 230, 760, 600)},
          {'loai': 'bang_gtcs', 'rows': [[1, 3]], 'o': (930, 330, 520, 300), 'luc': '@một chục và', 'at': [0.4, 1.0]},
          chu('Mười ba', 'dung', o=(930, 680, 520, 140), luc='@là mười ba')]),
        ('doi_bieu_dien', 'Bốn bó là bốn chục, ta viết bốn mươi. Trên tia số, bốn mươi nằm sau ba mươi và trước năm mươi.',
         'Bốn bó sáng lần lượt 10, 20, 30, 40; tia số 0–100 đánh dấu 40.', '4 chục = 40', {},
         [{'loai': 'que_tinh', 'bo': 4, 'o': (110, 160, 1340, 470), 'luc_dem': 0.2},
          {'loai': 'tia_so', 'start': 0, 'end': 100, 'step': 10, 'o': (160, 640, 1300, 260), 'luc': '@trên tia số',
           'marks': [{'v': 40, 'col': 'acc', 'label': '40', 'at': 1.0}]}]),
        ('chot', 'Nhớ nhé: mười đơn vị là một chục. Số tròn chục có chữ số không ở hàng đơn vị.',
         'Thẻ chốt; bảng chục – đơn vị: 4 | 0, ô đơn vị sáng.', 'Mười đơn vị là một chục', {},
         [chu('Mười đơn vị là một chục', 'chot'), {'loai': 'bang_gtcs', 'rows': [[4, 0]], 'highlight': 1, 'o': (400, 380, 700, 300), 'luc': 0.8},
          nv('mai', 'like', 'cuoi')]),
        ('cau_hoi', 'Đố con: Mai có hai bó que tính, mỗi bó mười que. Mai có tất cả bao nhiêu que tính?',
         'Hai bó que; thẻ câu hỏi; đồng hồ cát, đếm 3-2-1.', 'Hai bó là bao nhiêu que?', {'bo': 2},
         [{'loai': 'que_tinh', 'bo': 2, 'o': (110, 250, 560, 520)},
          {'loai': 'cau_hoi', 's': '2 bó = ? que', 'o': (640, 300, 700, 400), 'luc': 0.4}, nv('mai', 'nghi', 'bankhoan', 'nv_trai', 1.0, quay=False)]),
    ],
    q=('Hai bó que tính, mỗi bó mười que. Có tất cả bao nhiêu que?', [('20', None), ('2', 'L1')], '20',
       'Hai mươi que. Mỗi bó là một chục; hai bó là hai chục, hai chục là hai mươi que tính.'))

# ---------------------------------------------------------------- 2. quy trình tính
QA = dict(a=426, b=158, op='+')
K['quy_trinh_tinh'] = dict(
    kc='TH_02_SO_CONG1000_CN', tieu_de='Cộng có nhớ', chip='Cộng có nhớ',
    muc_tieu='Sau video, học sinh đặt tính và cộng đúng hai số trong phạm vi 1000 có nhớ một lượt.',
    canh=[
        ('bai_toan', 'Thư viện có hai trăm bốn mươi bảy quyển truyện, mua thêm một trăm ba mươi lăm quyển. Có tất cả bao nhiêu quyển?',
         'Mai bên giá sách; phép tính hiện trên thẻ.', '247 + 135 = ?', {},
         [chu('247 + 135 = ?', 'bang', o=(110, 380, 1340, 200), co=90), nv('mai', 'chi', 'vui')]),
        ('mo_hinh', 'Xếp hai số bằng tấm trăm, thanh chục và khối lẻ. Gộp hàng đơn vị: bảy khối với năm khối được mười hai khối.',
         'Khối trăm–chục–đơn vị của 247, nhóm 135 hiện màu cam nhạt rồi nhập.', 'Gộp từng hàng', {},
         [{'loai': 'khoi_dv', 'tram': 2, 'chuc': 4, 'dv': 7, 'them': {'tram': 1, 'chuc': 3, 'dv': 5}, 'luc_them': '@gộp hàng đơn vị',
           'highlight': 'dv', 'o': (110, 170, 1340, 760)}]),
        ('tung_buoc', 'Mười khối lẻ đổi thành một thanh chục. Trên phép tính: bảy cộng năm bằng mười hai, viết hai, nhớ một.',
         '10 khối bay sang cột chục thành 1 thanh; bên phải đặt tính, cột đơn vị viết 2, số nhớ 1 hiện trên cột chục.', 'Đủ mười, nhớ một', {},
         [{'loai': 'khoi_dv', 'tram': 3, 'chuc': 7, 'dv': 12, 'doi_hang': {'tu': 'dv'}, 'luc_doi_hang': 0.3, 'doi_label': False, 'o': (90, 170, 860, 760)},
          {'loai': 'dat_tinh', 'a': 247, 'b': 135, 'op': '+', 'o': (980, 200, 540, 640), 'luc': '@trên phép tính', 'luc_b1': '@bằng mười hai', 'luc_b2': 999, 'luc_b3': 999}]),
        ('tung_buoc', 'Hàng chục: bốn cộng ba bằng bảy, thêm một là tám, viết tám. Hàng trăm: hai cộng một bằng ba. Ta được ba trăm tám mươi hai.',
         'Đặt tính tiếp từng cột, câu nhẩm hiện bên phải.', '247 + 135 = 382', {},
         [{'loai': 'dat_tinh', 'a': 247, 'b': 135, 'op': '+', 'notes': True, 'o': (110, 170, 1340, 760),
           'luc_b1': -5, 'luc_b2': '@hàng chục', 'luc_b3': '@hàng trăm', 'luc_check': '@ta được'}]),
        ('chot', 'Thử lại bằng phép trừ thấy đúng. Nhớ nhé: cộng từ phải sang trái, đủ mười thì nhớ một sang hàng bên trái.',
         'Thẻ chốt; Mai giơ ngón cái.', 'Đủ mười thì nhớ một sang hàng bên trái', {},
         [chu('Đủ mười thì nhớ một sang hàng bên trái', 'chot', o=(110, 330, 1340, 200)),
          chu('382 − 135 = 247', 'dung', o=(110, 620, 1340, 160), luc=0.2), nv('mai', 'like', 'cuoi')]),
        ('cau_hoi', 'Đố con: bốn trăm hai mươi sáu cộng một trăm năm mươi tám bằng bao nhiêu?',
         'Thẻ câu hỏi với phép tính; đồng hồ cát, đếm 3-2-1.', '426 + 158 = ?', {},
         [{'loai': 'cau_hoi', 's': '426 + 158 = ?', 'o': (500, 300, 900, 420)}, nv('tun', 'nghi', 'bankhoan', 'nv_trai', 1.0, quay=False)]),
    ],
    q=('Bốn trăm hai mươi sáu cộng một trăm năm mươi tám bằng bao nhiêu?',
       [(dat_tinh.result(QA), None), (dat_tinh.result({**QA, 'wrong': 'quen_nho'}), 'L1'), (dat_tinh.result({**QA, 'wrong': 'viet_ca_hai'}), 'L2')],
       dat_tinh.result(QA), 'Năm trăm tám mươi tư. Sáu cộng tám bằng mười bốn, viết bốn nhớ một; hai cộng năm thêm một là tám; bốn cộng một là năm.'))

# ---------------------------------------------------------------- 3. đo lường
K['do_luong'] = dict(
    kc='TH_02_HH_DL_DOCGIO_KIM', tieu_de='Đọc giờ: kim phút chỉ số 3, số 6', chip='Xem đồng hồ',
    muc_tieu='Sau video, học sinh đọc đúng giờ trên đồng hồ khi kim phút chỉ số 3 hoặc số 6.',
    canh=[
        ('tinh_huong', 'Bà hẹn Tũn tám giờ mười lăm phút cùng ra chợ. Nhìn đồng hồ thế nào để biết đã đến giờ chưa?',
         'Đồng hồ 8 giờ; bà và Tũn.', '8 giờ 15 phút?', {},
         [{'loai': 'dong_ho', 'h': 8, 'm': 0, 'o': (330, 200, 700, 700)}, nv('ba', 'chi', 'vui', 'nv_trai', 1.0, quay=False),
          nv('tun', 'nghi', 'bankhoan')]),
        ('don_vi', 'Kim ngắn chỉ giờ, kim dài chỉ phút. Kim dài đi hết một vòng là sáu mươi phút, tức là một giờ.',
         'Kim ngắn sáng rồi kim dài sáng; kim dài quay đủ một vòng từ 8 giờ tới 9 giờ.', 'Một vòng kim dài: 60 phút', {},
         [{'loai': 'dong_ho', 'h': 9, 'm': 0, 'tu': {'h': 8, 'm': 0, 'dur': 3.0}, 'luc_tu': '@đi hết một vòng', 'o': (330, 180, 700, 740),
           'hl': 'phut'}, chu('Một vòng kim dài: 60 phút', 'dung', o=(1040, 380, 660, 150), luc='@sáu mươi phút', co=42)]),
        ('vat_quen', 'Mỗi số trên mặt đồng hồ ứng với năm phút. Kim dài chỉ số ba là ba lần năm, mười lăm phút, chứ không phải ba phút.',
         'Vòng số phút 5, 10, … quanh mặt; kim dài chạy tới số 3, quạt cam một phần tư mặt.', 'Số 3 là 15 phút', {},
         [{'loai': 'dong_ho', 'h': 8, 'm': 15, 'tu': {'h': 8, 'm': 0, 'dur': 1.5}, 'luc_tu': '@kim dài chỉ số ba', 'phut_ring': True,
           'quat': True, 'label': '8 giờ 15 phút', 'luc_label': '@mười lăm phút', 'o': (300, 170, 760, 780)},
          nv('tun', 'chi', 'ngac_nhien', doi=[['@chứ không phải', 'like', 'cuoi']])]),
        ('do', 'Kim dài chỉ số sáu là ba mươi phút, đúng nửa vòng. Kim ngắn nằm giữa số tám và số chín, ta vẫn đọc là tám giờ.',
         'Kim dài tới số 6, quạt nửa mặt; kim ngắn sáng, nằm giữa 8 và 9.', '8 giờ 30 phút', {},
         [{'loai': 'dong_ho', 'h': 8, 'm': 30, 'tu': {'h': 8, 'm': 15, 'dur': 1.5}, 'luc_tu': 0.2, 'phut_ring': True, 'quat': True,
           'label': '8 giờ 30 phút', 'luc_label': '@nửa vòng', 'o': (300, 170, 760, 780)},
          {'loai': 'dong_ho', 'h': 8, 'm': 30, 'hl': 'gio', 'o': (1110, 300, 420, 420), 'luc': '@kim ngắn'}]),
        ('chot', 'Nhớ nhé: kim dài chỉ số ba là mười lăm phút, chỉ số sáu là ba mươi phút.',
         'Hai đồng hồ nhỏ 8:15 và 8:30, thẻ chốt.', 'Số 3: 15 phút. Số 6: 30 phút', {},
         [chu('Số 3: 15 phút. Số 6: 30 phút', 'chot'),
          {'loai': 'dong_ho', 'h': 8, 'm': 15, 'quat': True, 'label': '8 giờ 15 phút', 'o': (200, 300, 560, 620), 'luc': 0.3},
          {'loai': 'dong_ho', 'h': 8, 'm': 30, 'quat': True, 'label': '8 giờ 30 phút', 'o': (820, 300, 560, 620), 'luc': '@chỉ số sáu'}]),
        ('cau_hoi', 'Đố con: kim ngắn chỉ quá số bốn một chút, kim dài chỉ số ba. Đồng hồ chỉ mấy giờ?',
         'Đồng hồ 4 giờ 15 phút; đồng hồ cát, đếm 3-2-1.', 'Đồng hồ chỉ mấy giờ?', {},
         [{'loai': 'dong_ho', 'h': 4, 'm': 15, 'o': (250, 200, 700, 700)}, chu('Mấy giờ?', 'bang', o=(1000, 420, 380, 150))]),
    ],
    q=('Kim ngắn chỉ quá số bốn một chút, kim dài chỉ số ba. Đồng hồ chỉ mấy giờ?',
       [('4 giờ 15 phút', None), ('4 giờ 3 phút', 'L1'), ('5 giờ 15 phút', 'L2')], '4 giờ 15 phút',
       'Bốn giờ mười lăm phút. Kim dài chỉ số ba là mười lăm phút; kim ngắn mới qua số bốn nên là bốn giờ.'))

# ---------------------------------------------------------------- 4. hình học
K['hinh_hoc'] = dict(
    kc='TH_03_HH_DL_GOC_VUONG', tieu_de='Góc vuông, góc không vuông', chip='Góc vuông',
    muc_tieu='Sau video, học sinh dùng ê ke nhận ra góc vuông và góc không vuông, kể cả khi góc xoay nghiêng.',
    canh=[
        ('vat_that', 'Nhìn góc quyển vở, góc bảng, góc cửa sổ. Chỗ hai mép gặp nhau tạo thành một góc.',
         'Quyển vở (hình chữ nhật) hiện, nét góc dưới trái sáng cam.', 'Hai mép gặp nhau tạo thành góc', {},
         [{'loai': 'hinh', 'o': (150, 200, 1200, 720), 'shapes': [
             {'kind': 'tu_giac', 'pts': [(-.2, .2), (1.15, .2), (1.15, .85), (-.2, .85)], 'fill': True, 'col': 'blue', 'mark_vuong': False},
             {'kind': 'goc', 'dinh': (-.2, .85), 'deg': 90, 'rot': 0, 'l1': .3, 'l2': .3, 'col': 'acc', 'at': 2.2, 'mark': None}]},
          nv('mai', 'chi', 'vui')]),
        ('tach_net', 'Góc có một đỉnh và hai cạnh. Đỉnh là điểm chung, hai cạnh là hai đoạn thẳng đi ra từ đỉnh.',
         'Góc đỉnh O, cạnh OA, OB vẽ dần.', 'Góc đỉnh O, cạnh OA và OB', {},
         [{'loai': 'hinh', 'o': (150, 180, 1200, 760), 'shapes': [
             {'kind': 'goc', 'dinh': (.25, .78), 'deg': 55, 'rot': 0, 'l1': .62, 'l2': .62, 'labels': ['A', 'O', 'B'], 'mark': 'cung'}]},
          chu('Góc đỉnh O, cạnh OA và OB', 'dung', o=(800, 250, 640, 140), luc='@hai cạnh là', co=44)]),
        ('dac_diem', 'Dùng ê ke để kiểm tra. Đặt góc vuông của ê ke vào đỉnh, một cạnh trùng một cạnh của góc. Cạnh kia cũng trùng thì đó là góc vuông.',
         'Góc 90°; ê ke trượt vào khít, dấu tích xanh.', 'Khít ê ke: góc vuông', {},
         [{'loai': 'hinh', 'o': (150, 180, 1200, 760), 'shapes': [
             {'kind': 'goc', 'dinh': (.3, .8), 'deg': 90, 'rot': 0, 'l1': .6, 'l2': .6, 'eke': {}}], 'luc_eke': '@đặt góc vuông'},
          nv('tun', 'chi', 'ngac_nhien', doi=[['@đó là góc vuông', 'hoan_ho', 'cuoi']])]),
        ('vi_du', 'Góc này hở so với ê ke: góc không vuông. Còn góc vuông bị xoay nghiêng thì sao? Ê ke vẫn khít, nó vẫn là góc vuông.',
         'Trái: góc 70°, ê ke hở (tô tím). Phải: góc vuông xoay 30°, ê ke khít.', 'Xoay nghiêng vẫn là góc vuông', {},
         [{'loai': 'hinh', 'o': (90, 200, 680, 700), 'shapes': [
             {'kind': 'goc', 'dinh': (.15, .8), 'deg': 70, 'rot': 0, 'l1': .7, 'l2': .7, 'eke': {'at': 1.0}, 'lw': 9}]},
          {'loai': 'hinh', 'o': (800, 200, 680, 700), 'luc': '@xoay nghiêng', 'shapes': [
             {'kind': 'goc', 'dinh': (.3, .85), 'deg': 90, 'rot': 30, 'l1': .62, 'l2': .62, 'eke': {'at': 1.6}, 'lw': 9}]},
          chu('Không vuông', 'sai', o=(90, 120, 680, 130), luc=1.6, co=42),
          chu('Vẫn là góc vuông', 'dung', o=(800, 120, 680, 130), luc='@nó vẫn là', co=42)]),
        ('chot', 'Nhớ nhé: góc khít với góc vuông của ê ke là góc vuông, dù nằm ngang hay xoay nghiêng.',
         'Thẻ chốt; ba góc vuông ở ba hướng khác nhau đều có dấu góc vuông.', 'Khít với ê ke là góc vuông', {},
         [chu('Khít với ê ke là góc vuông', 'chot'), {'loai': 'hinh', 'o': (150, 300, 1200, 600), 'luc': 0.4, 'shapes': [
             {'kind': 'goc', 'dinh': (.05, .85), 'deg': 90, 'rot': 0, 'l1': .3, 'l2': .3, 'col': 'ok', 'lw': 9},
             {'kind': 'goc', 'dinh': (.5, .9), 'deg': 90, 'rot': 25, 'l1': .3, 'l2': .3, 'col': 'ok', 'at': .6, 'lw': 9},
             {'kind': 'goc', 'dinh': (1.05, .5), 'deg': 90, 'rot': 135, 'l1': .3, 'l2': .3, 'col': 'ok', 'at': 1.0, 'lw': 9}]}]),
        ('cau_hoi', 'Đố con: trong ba góc A, B, C, góc nào là góc vuông?',
         'Ba góc: A 65°, B 90° xoay nghiêng, C 120°; đồng hồ cát, đếm 3-2-1.', 'Góc nào là góc vuông?', {},
         [{'loai': 'hinh', 'o': (110, 220, 1240, 600), 'shapes': [
             {'kind': 'goc', 'dinh': (-.15, .75), 'deg': 65, 'rot': 0, 'l1': .38, 'l2': .38, 'mark': None, 'lw': 9},
             {'kind': 'goc', 'dinh': (.42, .82), 'deg': 90, 'rot': 35, 'l1': .32, 'l2': .32, 'mark': None, 'at': .4, 'lw': 9},
             {'kind': 'goc', 'dinh': (.92, .75), 'deg': 120, 'rot': 0, 'l1': .3, 'l2': .3, 'mark': None, 'at': .6, 'lw': 9}]},
          chu('A', 'tron', o=(60, 780, 300, 80)), chu('B', 'tron', o=(500, 800, 300, 80)), chu('C', 'tron', o=(900, 780, 300, 80)),
          chu('Góc nào là góc vuông?', 'bang', o=(110, 110, 1240, 130), co=46)]),
    ],
    q=('Trong ba góc A, B, C, góc nào là góc vuông?', [('Góc B', None), ('Không có góc vuông', 'L2')], 'Góc B',
       'Góc B. Đặt ê ke vào góc B thì khít, dù góc B nằm nghiêng; góc A và góc C đều hở.'))

# ---------------------------------------------------------------- 5. thống kê
BIKE = {'cats': ['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm'], 'vals': [8, 12, 6, 10], 'buoc': 2, 'don_vi': 'bạn', 'ten_truc_y': 'Số bạn'}
K['thong_ke'] = dict(
    kc='TH_04_TK_XS_BDCOT_DOC', tieu_de='Đọc biểu đồ cột', chip='Biểu đồ cột',
    muc_tieu='Sau video, học sinh đọc đúng số liệu của một cột trên biểu đồ cột khi mỗi vạch chia không là một đơn vị.',
    canh=[
        ('cau_hoi_that', 'Lớp bốn A muốn biết mỗi ngày trong tuần có bao nhiêu bạn đi xe đạp đến trường.',
         'Mai cầm sổ; thẻ câu hỏi của lớp.', 'Mỗi ngày bao nhiêu bạn đi xe đạp?', {},
         [chu('Mỗi ngày bao nhiêu bạn đi xe đạp?', 'bang', o=(110, 380, 1340, 200), co=60), nv('mai', 'chi', 'vui')]),
        ('thu_thap', 'Lớp trưởng kiểm đếm mỗi sáng: mỗi bạn một vạch, đủ năm vạch thì gạch chéo một nhóm.',
         'Bảng kiểm đếm bốn ngày gạch dần từng vạch.', 'Kiểm đếm', {},
         [{'loai': 'thong_ke', 'kieu': 'kiem_dem', 'step_s': .12, 'o': (200, 200, 1150, 700),
           'rows': [{'ten': 'Thứ Hai', 'so': 8}, {'ten': 'Thứ Ba', 'so': 12}, {'ten': 'Thứ Tư', 'so': 6}, {'ten': 'Thứ Năm', 'so': 10}]}]),
        ('bieu_dien', 'Từ bảng kiểm đếm, ta vẽ biểu đồ cột. Mỗi ngày một cột, cột càng cao thì càng nhiều bạn.',
         'Bốn cột mọc lên lần lượt.', 'Cột càng cao, càng nhiều bạn', {},
         [{'loai': 'thong_ke', 'kieu': 'cot', **BIKE, 'o': (150, 170, 1250, 760), 'luc_ve': '@mỗi ngày một cột'}]),
        ('doc_so_lieu', 'Nhìn trục bên trái: mỗi vạch là hai bạn, không phải một bạn. Cột thứ Ba lên tới vạch mười hai, vậy thứ Ba có mười hai bạn.',
         'Trục số sáng; vạch đứt từ đỉnh cột thứ Ba sang trục, nhãn 12 bạn.', 'Mỗi vạch là 2 bạn', {},
         [{'loai': 'thong_ke', 'kieu': 'cot', **BIKE, 'hl': 1, 'luc_ve': -5, 'luc_doc': '@cột thứ ba', 'doc': {'i': 1}, 'o': (150, 170, 1250, 760)},
          chu('Mỗi vạch là 2 bạn', 'dung', o=(900, 130, 560, 120), co=40, luc='@mỗi vạch')]),
        ('chot', 'Nhớ nhé: dóng đỉnh cột sang trục, đọc số trên trục, và xem mỗi vạch là bao nhiêu.',
         'Thẻ chốt trên biểu đồ.', 'Dóng đỉnh cột sang trục, xem mỗi vạch bao nhiêu', {},
         [{'loai': 'thong_ke', 'kieu': 'cot', **BIKE, 'luc_ve': -5, 'o': (150, 300, 1250, 640)},
          chu('Dóng đỉnh cột sang trục, xem mỗi vạch bao nhiêu', 'chot', co=46)]),
        ('cau_hoi', 'Đố con: thứ Năm có bao nhiêu bạn đi xe đạp đến trường?',
         'Biểu đồ, cột thứ Năm tô cam; đồng hồ cát, đếm 3-2-1.', 'Thứ Năm có bao nhiêu bạn?', {},
         [{'loai': 'thong_ke', 'kieu': 'cot', **BIKE, 'hl': 3, 'luc_ve': -5, 'o': (110, 220, 1180, 700)},
          chu('Thứ Năm: ? bạn', 'bang', o=(110, 100, 1180, 130), co=46)]),
    ],
    q=('Thứ Năm có bao nhiêu bạn đi xe đạp đến trường?', [('10 bạn', None), ('5 bạn', 'L1')], '10 bạn',
       'Mười bạn. Đỉnh cột thứ Năm dóng sang trục là vạch mười; mỗi vạch là hai bạn nên không đọc là năm.'))

# ---------------------------------------------------------------- 6. ghi nhớ bảng
K['ghi_nho_bang'] = dict(
    kc='TH_02_SO_BANGNHAN_5', tieu_de='Bảng nhân 5', chip='Bảng nhân 5',
    muc_tieu='Sau video, học sinh đọc thuộc và dùng được bảng nhân 5 để tính nhanh.',
    canh=[
        ('quy_luat', 'Mỗi bàn tay có năm ngón. Đếm thêm năm: năm, mười, mười lăm, hai mươi.',
         'Bốn bàn tay hiện lần lượt, dưới mỗi tay tổng dồn 5, 10, 15, 20.', 'Đếm thêm 5', {},
         [{'loai': 'bang_nhan', 'kieu': 'nhom', 'so_nhom': 4, 'moi_nhom': 5, 'icon': 'tay', 'dem': True, 'step_s': 1.0,
           'luc_ve': 0.3, 'o': (150, 180, 1250, 520)},
          {'loai': 'tia_so', 'start': 0, 'end': 25, 'step': 5, 'o': (180, 700, 1220, 220), 'luc': '@đếm thêm năm',
           'hops': [{'from': 0, 'to': 5, 'at': .3}, {'from': 5, 'to': 10, 'at': 1.2}, {'from': 10, 'to': 15, 'at': 2.1}, {'from': 15, 'to': 20, 'at': 3.0}]}]),
        ('dung_bang', 'Năm được lấy ba lần, ta viết năm nhân ba bằng mười lăm. Ba nhóm, mỗi nhóm năm chấm, tất cả mười lăm chấm.',
         'Ba nhóm chấm (5 mỗi nhóm), phép nhân hiện trên thẻ.', '5 × 3 = 15', {},
         [{'loai': 'bang_nhan', 'kieu': 'nhom', 'so_nhom': 3, 'moi_nhom': 5, 'icon': 'cham', 'dem': True, 'o': (160, 250, 820, 640)},
          chu('5 × 3 = 15', 'bang', o=(1000, 430, 460, 200), co=72, luc='@năm nhân ba')]),
        ('meo', 'Mẹo nhớ: tích của bảng năm luôn có tận cùng là không hoặc năm. Nhân với số chẵn thì tận cùng là không.',
         'Bảng nhân 5 đủ 10 thẻ; các thẻ nhân số chẵn sáng cam.', 'Tận cùng là 0 hoặc 5', {},
         [{'loai': 'bang_nhan', 'n': 5, 'lat': {'step_s': .25}, 'luc_lat': 0.2, 'o': (150, 180, 1200, 760)},
          {'loai': 'bang_nhan', 'n': 5, 'hl': [2, 4, 6, 8, 10], 'o': (150, 180, 1200, 760), 'luc': '@số chẵn'}]),
        ('luyen', 'Luyện nhanh nào: năm nhân sáu bằng ba mươi. Năm nhân bảy là ba mươi thêm năm, bằng ba mươi lăm.',
         'Thẻ 5 × 7 úp, lật ra 35; mũi tên "thêm 5" từ 30.', '5 × 7 = 30 + 5 = 35', {},
         [{'loai': 'bang_nhan', 'n': 5, 'tu_so': 5, 'den_so': 8, 'hai_cot': False, 'lat': {'step_s': 0}, 'luc_lat': 99, 'o': (300, 170, 820, 580),
           'hl': [6, 7]},
          {'loai': 'bang_nhan', 'n': 5, 'tu_so': 5, 'den_so': 8, 'hai_cot': False, 'an': [5, 7, 8], 'hl': [6], 'o': (300, 170, 820, 580), 'luc': '@năm nhân sáu'},
          {'loai': 'bang_nhan', 'n': 5, 'tu_so': 5, 'den_so': 8, 'hai_cot': False, 'an': [5, 8], 'hl': [6, 7], 'o': (300, 170, 820, 580), 'luc': '@bằng ba mươi lăm'},
          {'loai': 'tia_so', 'start': 25, 'end': 40, 'step': 5, 'o': (300, 760, 820, 190), 'luc': '@thêm năm',
           'hops': [{'from': 30, 'to': 35, 'label': '+5', 'at': .2}]}]),
        ('chot', 'Nhớ nhé: bảng nhân năm là đếm thêm năm, tích tận cùng là không hoặc năm.',
         'Thẻ chốt; Tũn hoan hô.', 'Đếm thêm 5, tận cùng là 0 hoặc 5', {},
         [chu('Đếm thêm 5, tận cùng là 0 hoặc 5', 'chot', o=(110, 380, 1340, 200)), nv('tun', 'hoan_ho', 'cuoi')]),
        ('cau_hoi', 'Đố con: năm nhân tám bằng bao nhiêu?', 'Thẻ câu hỏi 5 × 8 = ?; đồng hồ cát, đếm 3-2-1.', '5 × 8 = ?', {},
         [{'loai': 'cau_hoi', 's': '5 × 8 = ?', 'o': (500, 300, 900, 420)}, nv('mai', 'nghi', 'bankhoan', 'nv_trai', 1.0, quay=False)]),
    ],
    q=('Năm nhân tám bằng bao nhiêu?', [('40', None), ('13', 'L1'), ('35', 'L2')], '40',
       'Bốn mươi. Năm nhân tám là tám lần năm; đếm thêm năm đến lần thứ tám được bốn mươi, tận cùng là không.'))

# ---------------------------------------------------------------- 7. giải toán
K['giai_toan'] = dict(
    kc='TH_04_SO_BAITOAN_TONG_HIEU', tieu_de='Tìm hai số khi biết tổng và hiệu', chip='Tổng và hiệu',
    muc_tieu='Sau video, học sinh dùng sơ đồ đoạn thẳng tìm được hai số khi biết tổng và hiệu của chúng.',
    canh=[
        ('cau_chuyen', 'Mai và Tũn có tất cả năm mươi quyển truyện. Mai có nhiều hơn Tũn mười quyển. Hỏi mỗi bạn có bao nhiêu quyển?',
         'Mai và Tũn; thẻ tóm tắt hiện từng dòng.', 'Tóm tắt bài toán', {},
         [{'loai': 'so_do_doan', 'kieu': 'tom_tat', 'dong': ['Tổng: 50 quyển', 'Mai hơn Tũn: 10 quyển', 'Mai: ? quyển, Tũn: ? quyển'],
           'o': (160, 280, 1000, 300), 'luc_ve': 0.4, 'at': 0.4},
          nv('mai', 'chi', 'vui', 'nv_trai', 1.0, quay=False), nv('tun', 'nghi', 'bankhoan')]),
        ('so_do', 'Vẽ sơ đồ: đoạn của Mai dài hơn đoạn của Tũn một phần, phần đó là mười quyển. Cả hai đoạn là năm mươi quyển.',
         'Sơ đồ đoạn thẳng, phần hơn tô cam, ngoặc tổng bên phải.', 'Sơ đồ đoạn thẳng', {},
         [{'loai': 'so_do_doan', 'lon': 30, 'be': 20, 'ten': ['Mai', 'Tũn'], 'hieu': True, 'tong': True, 'nhan_hieu': '10 quyển',
           'nhan_tong': '50 quyển', 'luc_hieu': '@phần đó', 'luc_tong': '@cả hai đoạn', 'o': (110, 220, 1380, 640)}]),
        ('vi_sao', 'Bớt phần hơn của Mai đi thì hai đoạn bằng nhau, mỗi đoạn là số truyện của Tũn. Năm mươi trừ mười còn bốn mươi.',
         'Phần cam mờ đi, hai đoạn bằng nhau; ngoặc dưới ghi Tũn.', 'Bớt phần hơn: hai đoạn bằng nhau', {},
         [{'loai': 'so_do_doan', 'lon': 30, 'be': 20, 'ten': ['Mai', 'Tũn'], 'hieu': True, 'tong': True, 'nhan_hieu': '10 quyển',
           'nhan_tong': '50 quyển', 'luc_ve': -5, 'luc_hieu': -5, 'luc_tong': -5, 'bot_hieu': {}, 'luc_bot_hieu': '@bớt phần hơn',
           'nhan_be': 'Tũn', 'o': (110, 220, 1380, 560)},
          chu('50 − 10 = 40', 'dung', o=(110, 790, 1380, 140), luc='@năm mươi trừ mười', co=56)]),
        ('tinh', 'Số truyện của Tũn là bốn mươi chia hai, bằng hai mươi quyển. Số truyện của Mai là hai mươi cộng mười, bằng ba mươi quyển.',
         'Hai dòng phép tính hiện lần lượt, đáp số.', 'Tũn 20 quyển, Mai 30 quyển', {},
         [chu('Tũn: 40 : 2 = 20 (quyển)', 'bang', o=(110, 300, 1340, 180), co=64),
          chu('Mai: 20 + 10 = 30 (quyển)', 'bang', o=(110, 560, 1340, 180), co=64, luc='@số truyện của mai'),
          nv('tun', 'hoan_ho', 'cuoi', luc='@bằng ba mươi')]),
        ('chot', 'Nhớ nhé: số bé bằng tổng trừ hiệu rồi chia hai. Số lớn bằng số bé cộng hiệu.',
         'Thẻ chốt hai dòng.', 'Số bé = (tổng − hiệu) : 2', {},
         [chu('Số bé = (tổng − hiệu) : 2', 'chot', o=(110, 300, 1340, 200)),
          chu('Số lớn = số bé + hiệu', 'dung', o=(110, 580, 1340, 180), luc='@số lớn')]),
        ('cau_hoi', 'Đố con: hai túi có tất cả ba mươi quả cam, túi to nhiều hơn túi nhỏ sáu quả. Túi to có mấy quả?',
         'Thẻ tóm tắt câu hỏi; đồng hồ cát, đếm 3-2-1.', 'Túi to có mấy quả?', {},
         [{'loai': 'so_do_doan', 'kieu': 'tom_tat', 'dong': ['Tổng: 30 quả', 'Túi to hơn: 6 quả', 'Túi to: ? quả'], 'o': (160, 300, 1000, 300)}]),
    ],
    q=('Hai túi có tất cả ba mươi quả cam, túi to nhiều hơn túi nhỏ sáu quả. Túi to có mấy quả?',
       [('18 quả', None), ('15 quả', 'L1'), ('6 quả', 'L2')], '18 quả',
       'Mười tám quả. Túi nhỏ: ba mươi trừ sáu, chia hai, được mười hai; túi to: mười hai cộng sáu bằng mười tám.'))

def est(canh):
    return sum(len(c['loi_doc']) for c in canh) / 15 + sum(c['lang_s'] for c in canh) + len(canh)

def lint(s):
    e = []
    if s['kc'] not in G: e.append('mã KC không có trong danh mục')
    if s['yccd'] != YCCD.get(s['kc']): e.append('YCCD không trùng sheet')
    n = len(s['canh'])
    if not 5 <= n <= 6: e.append(f'{n} cảnh (cần 5–6)')
    if s['canh'][-1]['nhip'] != 'cau_hoi' or s['canh'][-1]['lang_s'] < 3: e.append('cảnh cuối phải là câu hỏi, lặng 3 s')
    t = est(s['canh'])
    if t > 90: e.append(f'ước {t:.0f} s > 90')
    tg = len(s['cau_hoi']['giai']) / 15
    if not 4 <= tg <= 15: e.append(f'lời giải ước {tg:.0f} s')
    for c in s['canh']:
        if len(c['chu'].split()) > 12: e.append(f'cảnh {c["id"]}: chữ {len(c["chu"].split())} từ')
        for it in c['dung']:
            if it['loai'] in ('chu', 'cau_hoi'):
                for k in ('s', 'chu'):
                    if it.get(k):
                        miss = {ch for ch in it[k] if ord(ch) not in CMAP and not ch.isspace()}
                        if miss: e.append(f'cảnh {c["id"]}: font thiếu {miss}')
        miss = {ch for ch in c['chu'] if ord(ch) not in CMAP and not ch.isspace()}
        if miss: e.append(f'cảnh {c["id"]}: font thiếu {miss}')
        if re.search(r'\d', c['loi_doc']): e.append(f'cảnh {c["id"]}: lời đọc có chữ số')
        if any(w in c['loi_doc'].lower() for w in CAM): e.append(f'cảnh {c["id"]}: từ cấm')
    if len(s['chot'].split()) > 15: e.append('chốt quá 15 từ')
    po = s['cau_hoi']['phuong_an']; codes = {f'L{i + 1}' for i in range(len(G[s['kc']]['loi']))}
    nul = [p for p in po if p['ma_loi'] is None]
    if len(nul) != 1 or nul[0]['text'] != s['cau_hoi']['dap_an']: e.append('cần đúng 1 phương án đúng trùng đáp án')
    if not 2 <= len(po) <= 4: e.append('2–4 phương án')
    if len({p['text'] for p in po}) != len(po): e.append('phương án trùng nhau')
    for p in po:
        if p['ma_loi'] and p['ma_loi'] not in codes: e.append(f'mã lỗi {p["ma_loi"]} không có trong sheet')
    return [f'{s["video_id"]}: {x}' for x in e], t

errs = []
for khuon, d in K.items():
    canh = [{'id': i + 1, 'nhip': n, 'loi_doc': l, 'hinh': h, 'chu': c, 'vat': v, 'lang_s': 3 if n == 'cau_hoi' else 0, 'dung': du}
            for i, (n, l, h, c, v, du) in enumerate(d['canh'])]
    q = d['q']
    s = {'video_id': f"{d['kc']}__KN", 'kc': d['kc'], 'lop': G[d['kc']]['lop'], 'loai': 'khai_niem', 'ma_loi': None, 'ten_loi': None,
         'khuon': khuon, 'tieu_de': d['tieu_de'], 'chip': d['chip'], 'ten_tep': khuon, 'yccd': YCCD[d['kc']], 'muc_tieu': d['muc_tieu'],
         'nguon_loi': 'Nháp AI, chờ giáo viên duyệt', 'giong': VOICE, 'canh': canh,
         'cau_hoi': {'hoi': q[0], 'lang_s': 3, 'dap_an': q[2], 'giai': q[3], 'phuong_an': [{'text': a, 'ma_loi': m} for a, m in q[1]]},
         'chot': next((c['chu'] for c in canh if c['nhip'] == 'chot'), canh[-1]['chu']),
         'ghi_chu': 'Kịch bản mẫu nhánh C2 để thử bộ hình vẽ của khuôn; chưa qua duyệt.'}
    e, t = lint(s); errs += e
    json.dump(s, open(os.path.join(HERE, f'{khuon}.script.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{khuon:15s} {s["video_id"]:36s} ước {t:4.0f} s  đáp án {q[2]}  phương án {[p[0] for p in q[1]]}')
if errs:
    print('\n'.join(errs)); sys.exit(1)
print('máy kiểm: sạch')
