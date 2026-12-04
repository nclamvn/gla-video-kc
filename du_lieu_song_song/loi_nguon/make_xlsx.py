import json, collections
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

D = json.load(open('/home/claude/kc/par/loi_nguon/loi_hay_gap_nguon.json'))
OUT = '/home/claude/kc/par/loi_nguon/Loi_hay_gap_co_nguon.xlsx'
F = 'Arial'
TH = Side(style='thin', color='C9C9C9'); B = Border(top=TH, bottom=TH, left=TH, right=TH)
HEAD = PatternFill('solid', fgColor='3D295C'); YEL = PatternFill('solid', fgColor='FFF7D6')
STF = {'co_nguon': PatternFill('solid', fgColor='E3F6EC'), 'nguon_gan': PatternFill('solid', fgColor='E6EEFB'), 'chua_co_nguon': PatternFill('solid', fgColor='F1F1F1')}
STL = {'co_nguon': 'Có nguồn', 'nguon_gan': 'Nguồn gần', 'chua_co_nguon': 'Chưa có nguồn'}

def header(ws, row, cols, widths):
    for j, (h, w) in enumerate(zip(cols, widths), 1):
        c = ws.cell(row, j, h); c.font = Font(name=F, bold=True, color='FFFFFF'); c.fill = HEAD
        c.alignment = Alignment(wrap_text=True, vertical='center'); c.border = B
        ws.column_dimensions[c.column_letter].width = w

def cell(ws, r, c, v, bold=False, fill=None, wrap=True):
    x = ws.cell(r, c, v); x.font = Font(name=F, bold=bold); x.alignment = Alignment(wrap_text=wrap, vertical='top'); x.border = B
    if fill: x.fill = fill
    return x

wb = Workbook()
ws = wb.active; ws.title = 'Hướng dẫn'
lines = [
 ('Lỗi hay gặp có nguồn bằng chứng · Toán lớp 1–5 (283 KC, 466 dòng lỗi)', True, 14),
 ('Mục đích: giúp giáo viên duyệt nhanh danh sách lỗi hay gặp dùng cho video và câu hỏi chẩn đoán. Mỗi lỗi đã được dò nguồn nghiên cứu.', False, 11),
 ('', False, 11),
 ('Ba trạng thái nguồn', True, 12),
 ('Có nguồn (xanh lá): ít nhất một nguồn mô tả đúng lỗi này. Giáo viên chỉ cần xác nhận lỗi có hay gặp ở học sinh Việt Nam không.', False, 11),
 ('Nguồn gần (xanh dương): nguồn mô tả lỗi cùng họ, chưa đúng hẳn câu chữ. Giáo viên xác nhận hoặc sửa cho sát.', False, 11),
 ('Chưa có nguồn (xám): chưa tìm được nguồn. Không có nghĩa là lỗi sai; đây là chỗ cần kinh nghiệm lớp học của giáo viên nhất.', False, 11),
 ('', False, 11),
 ('Cách điền', True, 12),
 ('Ở các sheet Lớp 1 đến Lớp 5, cột vàng: chọn Xác nhận, Sửa hoặc Bỏ. Nếu Sửa, ghi câu lỗi mới ở cột bên cạnh. Có thể lọc theo trạng thái để duyệt nhóm "Chưa có nguồn" trước.', False, 11),
 ('Sheet "Đề xuất thêm": lỗi nguồn nghiên cứu có nêu mà danh mục chưa có. Chọn Thêm hoặc Không thêm.', False, 11),
 ('Sheet "Nguồn": danh sách nguồn, tầng tin cậy và tóm tắt. Tóm tắt là lời người tổng hợp, không chép nguyên văn; mở đường dẫn để đọc bản gốc.', False, 11),
 ('Tầng nguồn: A = bài báo khoa học, kỷ yếu có phản biện, báo cáo nghiên cứu; B = tổ chức chuyên môn, cơ quan chương trình, tài liệu bồi dưỡng giáo viên; C = bách khoa hoặc blog tổng hợp nghiên cứu.', False, 11),
 ('', False, 11),
 ('Lưu ý', True, 12),
 ('Phần lớn nguồn là nghiên cứu quốc tế; nguồn Việt Nam mới có 3 bài (phân số lớp 5, ngôn ngữ toán tiểu học, tỉ số phần trăm lớp 6). Lỗi đặc thù tiếng Việt (đọc "lăm", "linh", "mươi") và tiền Việt Nam cần giáo viên xác nhận.', False, 11),
 ('Ví dụ điền: Sửa · "Đọc 55 thành năm mươi năm" → "Đọc 15 thành mười năm, 55 thành năm mươi năm".', False, 11),
]
for i, (t, b, s) in enumerate(lines, 1):
    c = ws.cell(i, 1, t); c.font = Font(name=F, bold=b, size=s); c.alignment = Alignment(wrap_text=True, vertical='top')
ws.column_dimensions['A'].width = 120

cols = ['STT', 'Mã KC', 'Mạch', 'Mã lỗi', 'Lỗi hay gặp', 'Trạng thái nguồn', 'Mã nguồn', 'Căn cứ', 'Giáo viên (Xác nhận / Sửa / Bỏ)', 'Sửa thành / góp ý']
widths = [6, 30, 18, 7, 46, 14, 12, 50, 18, 40]
for lop in range(1, 6):
    w = wb.create_sheet(f'Lớp {lop}'); header(w, 1, cols, widths)
    dv = DataValidation(type='list', formula1='"Xác nhận,Sửa,Bỏ"', allow_blank=True); w.add_data_validation(dv)
    rows = [r for r in D['loi'] if r['lop'] == lop]
    for i, r in enumerate(rows, 2):
        vals = [i - 1, r['kc'], r['mach'], r['ma_loi'], r['loi'], STL[r['trang_thai']], ', '.join(r['nguon']), r['can_cu']]
        for j, v in enumerate(vals, 1): cell(w, i, j, v, fill=STF[r['trang_thai']] if j == 6 else None)
        cell(w, i, 9, None, fill=YEL); cell(w, i, 10, None, fill=YEL); dv.add(f'I{i}')
    w.freeze_panes = 'A2'; w.auto_filter.ref = f'A1:J{len(rows) + 1}'

w = wb.create_sheet('Đề xuất thêm')
c2 = ['STT', 'Mã KC', 'Lỗi đề xuất thêm', 'Mã nguồn', 'Lý do', 'Giáo viên (Thêm / Không thêm)', 'Góp ý']
header(w, 1, c2, [6, 32, 60, 10, 50, 18, 40])
dv = DataValidation(type='list', formula1='"Thêm,Không thêm"', allow_blank=True); w.add_data_validation(dv)
for i, x in enumerate(D['de_xuat_them'], 2):
    for j, v in enumerate([i - 1, x['kc'], x['loi'], ', '.join(x['nguon']), x['ly_do']], 1): cell(w, i, j, v)
    cell(w, i, 6, None, fill=YEL); cell(w, i, 7, None, fill=YEL); dv.add(f'F{i}')
w.freeze_panes = 'A2'

w = wb.create_sheet('Nguồn')
c3 = ['Mã', 'Tác giả', 'Năm', 'Tên', 'Nơi đăng', 'Tầng', 'Phạm vi', 'Tóm tắt (lời người tổng hợp)', 'Đường dẫn', 'Số dòng lỗi dùng']
header(w, 1, c3, [6, 30, 7, 46, 34, 6, 22, 70, 50, 10])
cnt = collections.Counter(s for r in D['loi'] for s in r['nguon'])
for i, (k, s) in enumerate(sorted(D['nguon'].items()), 2):
    for j, v in enumerate([k, s['tac_gia'], s['nam'], s['ten'], s['noi_dang'], s['tang'], s['pham_vi'], s['tom_tat'], s['url'], cnt[k]], 1):
        x = cell(w, i, j, v)
        if j == 9: x.hyperlink = s['url']; x.font = Font(name=F, color='1F5FBF', underline='single')
w.freeze_panes = 'A2'

w = wb.create_sheet('Thống kê')
header(w, 1, ['Lớp', 'Có nguồn', 'Nguồn gần', 'Chưa có nguồn', 'Tổng'], [10, 12, 12, 14, 10])
for i, lop in enumerate(range(1, 6), 2):
    c = collections.Counter(r['trang_thai'] for r in D['loi'] if r['lop'] == lop)
    for j, v in enumerate([lop, c['co_nguon'], c['nguon_gan'], c['chua_co_nguon']], 1): cell(w, i, j, v)
    cell(w, i, 5, f'=SUM(B{i}:D{i})')
cell(w, 7, 1, 'Tổng', bold=True)
for j, col in enumerate('BCDE', 2): cell(w, 7, j, f'=SUM({col}2:{col}6)', bold=True)
wb.save(OUT); print('saved', OUT)
