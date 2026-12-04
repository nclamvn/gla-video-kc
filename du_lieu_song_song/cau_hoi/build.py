"""Dựng SOT cau_hoi_chan_doan.json và bảng duyệt xlsx từ lop1..lop5.py.
Chạy sau khi check.py sạch: python3 check.py && python3 build.py"""
import json, random, sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

import check

qs = check.load()
err, warn = check.check(qs)
if err:
    sys.exit('Máy kiểm còn lỗi chặn, không dựng: ' + err[0])

KC = check.KC
MUC_VI = {'de': 'Dễ', 'vua': 'Vừa', 'kho': 'Khó'}
ORDER = {'de': 1, 'vua': 2, 'kho': 3}

sot = {'_mo_ta': ('Ngân hàng câu hỏi chẩn đoán Toán lớp 1–5 theo KC, cho AI dạy kèm. '
                  'Mỗi phương án sai gắn một mã lỗi của KC (L1..Ln theo danh mục KC v2) hoặc "khac". '
                  'Trạng thái: nháp AI, chờ giáo viên duyệt.'),
       '_phien_ban': '2026-12-04 nháp 1', 'kc': {}}
rows_by_lop = {n: [] for n in range(1, 6)}
for k, info in KC.items():
    items = sorted((x for x in qs if x['kc'] == k), key=lambda x: ORDER[x['muc']])
    out = []
    for i, x in enumerate(items, 1):
        qid = f'{k}__CH{i}'
        opts = [{'text': x['dung'], 'ma_loi': None}] + [{'text': s, 'ma_loi': m} for s, m in x['sai']]
        random.Random(qid).shuffle(opts)
        out.append({'id': qid, 'muc': x['muc'], 'hoi': x['hoi'], 'phuong_an': opts,
                    'dap_an': x['dung'], 'giai': x['giai'], 'tinh_lai': x['tinh'],
                    'trang_thai': 'Nháp AI, chờ giáo viên duyệt'})
        letters = 'ABCD'
        dung = next(letters[j] for j, o in enumerate(opts) if o['ma_loi'] is None)
        def lab(m):
            if m == 'khac':
                return 'nhiễu chung'
            return f'{m} – {info["loi"][int(m[1:]) - 1]}'
        ma = '; '.join(f'{letters[j]}: {lab(o["ma_loi"])}' for j, o in enumerate(opts) if o['ma_loi'])
        rows_by_lop[info['lop']].append([qid, k, info['ten'], MUC_VI[x['muc']], x['hoi'],
                                         *[o['text'] for o in opts] + [''] * (4 - len(opts)),
                                         dung, ma, x['giai']])
    sot['kc'][k] = {'lop': info['lop'], 'ten': info['ten'], 'yccd': info['yccd'],
                    'loi_hay_gap': [{'ma': f'L{i+1}', 'mo_ta': e} for i, e in enumerate(info['loi'])],
                    'cau_hoi': out}
json.dump(sot, open('cau_hoi_chan_doan.json', 'w'), ensure_ascii=False, indent=1)

# ---------- bảng duyệt cho giáo viên
A = 'Arial'
wb = Workbook()
ws = wb.active; ws.title = 'Hướng dẫn'
guide = [
    ('Ngân hàng câu hỏi chẩn đoán Toán lớp 1–5 (nháp AI, chờ giáo viên duyệt)', True, 14),
    (f'{len(qs)} câu cho {len(KC)} KC lá: mỗi KC 3 câu (Dễ, Vừa, Khó), mỗi câu 3–4 phương án.', False, 11),
    ('Mỗi phương án sai gắn một lỗi hay gặp của KC đó (cột "Phương án sai chỉ lỗi gì"). Khi học sinh chọn phương án đó, AI dạy kèm biết em đang mắc lỗi nào và mở đúng video lỗi.', False, 11),
    ('Việc cần làm: mỗi câu ghi Đạt hoặc Sửa ở cột vàng; nếu Sửa, ghi cụ thể (sửa câu chữ, đổi số, đổi phương án, phương án không đúng lỗi đã gắn).', False, 11),
    ('Điểm nên soát kỹ: số liệu có hợp lứa tuổi không; phương án sai có đúng là cách học sinh hay sai không; thuật ngữ có khớp sách giáo khoa đang dùng không.', False, 11),
    (f'Đã kiểm tự động: đáp án tính lại bằng máy cho mọi câu có phép tính ({sum(1 for x in qs if x["tinh"])} câu); không có phương án trùng; phương án sai không trùng giá trị đáp án; mã lỗi tồn tại; số trong câu hỏi không vượt phạm vi lớp; không dùng phân số, số thập phân, đơn vị chưa học.', False, 11),
    ('Thứ tự phương án A–D đã được xáo cố định cho từng câu.', False, 11),
    ('Ví dụ góp ý: Sửa · "Câu hỏi: lớp 2 sách Kết nối gọi là số hạng, không gọi là thành phần".', False, 11),
]
for r, (t, b, s) in enumerate(guide, 1):
    c = ws.cell(r, 1, t); c.font = Font(name=A, bold=b, size=s); c.alignment = Alignment(wrap_text=True, vertical='top')
ws.column_dimensions['A'].width = 120
hdr = ['Mã câu', 'Mã KC', 'Tên KC', 'Mức', 'Câu hỏi', 'A', 'B', 'C', 'D', 'Đáp án đúng',
       'Phương án sai chỉ lỗi gì', 'Lời giải', 'Giáo viên duyệt (Đạt / Sửa)', 'Góp ý giáo viên']
widths = [30, 26, 30, 7, 50, 22, 22, 22, 22, 9, 48, 44, 14, 36]
hfill = PatternFill('solid', fgColor='3D295C'); yel = PatternFill('solid', fgColor='FFF7D6')
thin = Side(style='thin', color='CCCCCC')
for n in range(1, 6):
    s = wb.create_sheet(f'Lớp {n}')
    for j, h in enumerate(hdr, 1):
        c = s.cell(1, j, h); c.font = Font(name=A, bold=True, color='FFFFFF'); c.fill = hfill
        c.alignment = Alignment(wrap_text=True, vertical='center')
        s.column_dimensions[c.column_letter].width = widths[j - 1]
    dv = DataValidation(type='list', formula1='"Đạt,Sửa"', allow_blank=True); s.add_data_validation(dv)
    for r, row in enumerate(rows_by_lop[n], 2):
        for j, v in enumerate(row + ['', ''], 1):
            c = s.cell(r, j, v if v != '' else None)
            c.font = Font(name=A, bold=(j == 10)); c.alignment = Alignment(wrap_text=True, vertical='top')
            c.border = Border(top=thin, bottom=thin, left=thin, right=thin)
            if j >= 13:
                c.fill = yel
        dv.add(f'M{r}')
    s.freeze_panes = 'F2'; s.auto_filter.ref = f'A1:N{len(rows_by_lop[n]) + 1}'
wb.save('Ngan_hang_cau_hoi_chan_doan.xlsx')
print('Đã dựng:', len(qs), 'câu;', {n: len(v) for n, v in rows_by_lop.items()})
