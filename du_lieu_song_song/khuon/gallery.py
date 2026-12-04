"""Tờ trưng bày mọi primitive (kiểm mắt) — python3 gallery.py [t]"""
import sys, cairo, importlib
sys.path.insert(0, '/home/claude/lesson2/prims')
from _kit import *
T = float(sys.argv[1]) if len(sys.argv) > 1 else 30.0
G = [
 ('tia_so', {'start': 0, 'end': 100, 'step': 10, 'marks': [{'v': 40, 'col': 'acc', 'label': '40'}], 'hops': [{'from': 20, 'to': 30, 'label': '+10', 'at': .5}]}),
 ('que_tinh', {'bo': 2, 'le': 3, 'label': True, 'count_at': 0}),
 ('khoi_dv', {'tram': 1, 'chuc': 2, 'dv': 14, 'doi_hang': {'at': .5, 'tu': 'dv'}}),
 ('bang_gtcs', {'rows': ['456', [None, 4, 0]], 'highlight': 1}),
 ('dat_tinh', {'a': 456, 'b': 278, 'op': '+', 'notes': True, 'at': [1, 3, 5]}),
 ('dat_tinh', {'a': 452, 'b': 128, 'op': '-'}),
 ('chia_cot', {'a': 945, 'b': 3}),
 ('thuoc', {'cm': 12, 'mm': True, 'vat': {'dai': 7, 'kieu': 'but_chi'}, 'doc': 1}),
 ('dong_ho', {'h': 8, 'm': 15, 'phut_ring': True, 'quat': True, 'label': '8 giờ 15 phút'}),
 ('can', {'trai': [{'ten': 'bưởi', 'kg': 2}], 'phai': [{'kieu': 'qua_can', 'kg': 1}]}),
 ('can', {'kieu': 'dong_ho', 'kg': 3, 'vat': 'túi gạo'}),
 ('lich', {'thang': 12, 'nam': 2026, 'hl': [4], 'hl_ok': [25]}),
 ('tien', {'to': [1000, 2000, 5000, 10000, 20000, 50000, 100000, 200000], 'tong': True}),
 ('o_vuong', {'cot': 6, 'hang': 4, 'chu_nhat': [1, 1, 4, 2], 'dem': {'at': 0}, 'don_vi': 'cm²'}),
 ('hinh', {'shapes': [{'kind': 'goc', 'dinh': (.2, .8), 'deg': 90, 'rot': 0, 'l1': .5, 'l2': .6, 'eke': {'at': .5}},
                      {'kind': 'goc', 'dinh': (.62, .8), 'deg': 70, 'rot': 15, 'l1': .35, 'l2': .5, 'eke': {'at': .5}}]}),
 ('hinh', {'shapes': [{'kind': 'tam_giac', 'pts': [(.1, .8), (.1, .3), (.45, .8)], 'labels': ['A', 'B', 'C'], 'fill': True, 'col': 'blue'},
                      {'kind': 'tu_giac', 'pts': [(.55, .35), (.9, .3), (.95, .8), (.6, .75)], 'fill': True, 'col': 'ok'}]}),
 ('hinh', {'shapes': [{'kind': 'hop', 'dai': .45, 'rong': .35, 'cao': .3, 'goc': (.05, .8), 'col': 'blue'},
                      {'kind': 'lap_phuong', 'canh': .3, 'goc': (.6, .75), 'col': 'acc'}, {'kind': 'tron', 'tam': (.8, .25), 'r': .15, 'ban_kinh': True}]}),
 ('thong_ke', {'kieu': 'kiem_dem', 'rows': [{'ten': 'Táo', 'so': 7, 'icon': 'tao'}, {'ten': 'Hoa', 'so': 12, 'icon': 'hoa'}, {'ten': 'Sao', 'so': 4, 'icon': 'sao'}]}),
 ('thong_ke', {'kieu': 'tranh', 'rows': [{'ten': 'Lớp 4A', 'so': 6}, {'ten': 'Lớp 4B', 'so': 4}], 'icon': 'sao', 'moi_hinh': 2}),
 ('thong_ke', {'kieu': 'cot', 'cats': ['T2', 'T3', 'T4', 'T5'], 'vals': [8, 12, 6, 10], 'buoc': 2, 'doc': {'i': 1, 'at': 1}, 'hl': 1, 'don_vi': 'bạn'}),
 ('bang_nhan', {'n': 5, 'an': [7], 'hl': [5], 'sai': {'8': 35}}),
 ('bang_nhan', {'kieu': 'nhom', 'so_nhom': 3, 'moi_nhom': 5, 'icon': 'cham', 'dem': True}),
 ('so_do_doan', {'lon': 30, 'be': 20, 'ten': ['Mai', 'Tũn'], 'tong': True, 'hieu': True, 'bot_hieu': {'at': 2}}),
 ('so_do_doan', {'kieu': 'tom_tat', 'dong': ['Tổng: 50 quyển', 'Hiệu: 10 quyển', 'Mai: ? quyển']}),
]
cols = 4; cw, ch = 940, 560; rows = (len(G) + cols - 1) // cols
S = cairo.ImageSurface(cairo.FORMAT_RGB24, cw * cols, ch * rows); c = cairo.Context(S); src(c, BG); c.paint()
for i, (name, spec) in enumerate(G):
    r, k = divmod(i, cols); bx, by = k * cw, r * ch
    c.save(); c.rectangle(bx, by, cw, ch); c.clip()
    src(c, (1, .99, .96)); c.rectangle(bx + 6, by + 6, cw - 12, ch - 12); c.fill()
    text(c, name, bx + 20, by + 34, 26, INK2, 1, 'l')
    importlib.import_module(name).draw(c, spec, T, (bx + 30, by + 50, cw - 60, ch - 70))
    c.restore()
S.write_to_png('/home/claude/kc/par/khuon/gallery.png'); print('ok')
