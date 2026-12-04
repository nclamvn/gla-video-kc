import shutil, openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment

SRC = '/mnt/user-data/uploads/18ce63a9-Danh_muc_va_noi_dung_KC_Toan_lop1-5.xlsx'
OUT = '/home/claude/kc/Danh_muc_KC_Toan_lop1-5_ke_hoach_video.xlsx'
shutil.copy(SRC, OUT)
wb = openpyxl.load_workbook(OUT)
a = [r for r in wb['Danh mục KC'].iter_rows(min_row=2, values_only=True) if r[1]]
b = {r[1]: r for r in wb['Nội dung KC'].iter_rows(min_row=2, values_only=True) if r[1]}

GOP = {
 'TH_01_SO_DEMVIET': ['TH_01_SO_DEMVIET_10','TH_01_SO_DEMVIET_20','TH_01_SO_DEMVIET_100'],
 'TH_01_SO_SOSANH100': ['TH_01_SO_SOSANH_10','TH_01_SO_SOSANH_100'],
 'TH_01_SO_CONGTRU100_KOMUO': ['TH_01_SO_CONG100_KN','TH_01_SO_TRU100_KN'],
 'TH_01_SO_NHAMCT10': ['TH_01_SO_NHAMCONG10','TH_01_SO_NHAMTRU10'],
 'TH_01_SO_NHAMCT_TRONCHUC': ['TH_01_SO_NHAMCONG_TRONCHUC','TH_01_SO_NHAMTRU_TRONCHUC'],
 'TH_02_SO_CONGTRU1000': ['TH_02_SO_CONG1000_KN','TH_02_SO_TRU1000_KN','TH_02_SO_CONG1000_CN','TH_02_SO_TRU1000_CN'],
 'TH_02_SO_NHAMCT20': ['TH_02_SO_NHAMCONG20','TH_02_SO_NHAMTRU20'],
 'TH_02_SO_NHAMCT_TRONCHUC_TRAM': ['TH_02_SO_NHAMCONG_TRONCHUC_TRAM','TH_02_SO_NHAMTRU_TRONCHUC_TRAM'],
 'TH_03_SO_DEMVIET100K': ['TH_03_SO_DEMVIET_10K','TH_03_SO_DEMVIET_100K'],
 'TH_03_SO_CONGTRU_5CS': ['TH_03_SO_CONG_5CS','TH_03_SO_TRU_5CS'],
 'TH_03_SO_BANGNHAN_3_4_9': ['TH_03_SO_BANGNHAN_3','TH_03_SO_BANGNHAN_4','TH_03_SO_BANGNHAN_9'],
 'TH_03_SO_BANGNHAN_6_7_8': ['TH_03_SO_BANGNHAN_6','TH_03_SO_BANGNHAN_7','TH_03_SO_BANGNHAN_8'],
 'TH_03_SO_BANGCHIA_3_4_9': ['TH_03_SO_BANGCHIA_3','TH_03_SO_BANGCHIA_4','TH_03_SO_BANGCHIA_9'],
 'TH_03_SO_BANGCHIA_6_7_8': ['TH_03_SO_BANGCHIA_6','TH_03_SO_BANGCHIA_7','TH_03_SO_BANGCHIA_8'],
 'TH_04_SO_CONGTRU_NHIEU_CS': ['TH_04_SO_CONG_NHIEU_CS','TH_04_SO_TRU_NHIEU_CS'],
 'TH_04_SO_PS_SOSANH_L4': ['TH_04_SO_PS_SOSANH_CUNGMAU','TH_04_SO_PS_SOSANH_KHACMAU'],
 'TH_04_SO_PS_MIN_MAX_L4': ['TH_04_SO_PS_MIN_MAX_CUNGMAU','TH_04_SO_PS_MIN_MAX_KHACMAU'],
 'TH_04_SO_PS_CONGTRU_L4': ['TH_04_SO_PS_CONG_CUNGMAU','TH_04_SO_PS_TRU_CUNGMAU','TH_04_SO_PS_CONG_KHACMAU','TH_04_SO_PS_TRU_KHACMAU'],
 'TH_04_SO_PS_NHANCHIA_L4': ['TH_04_SO_PS_NHAN','TH_04_SO_PS_CHIA'],
 'TH_05_SO_PS_4PT': ['TH_05_SO_PS_CONG_L5','TH_05_SO_PS_TRU_L5','TH_05_SO_PS_NHAN_L5','TH_05_SO_PS_CHIA_L5'],
 'TH_05_SO_STP_CONGTRU': ['TH_05_SO_STP_CONG','TH_05_SO_STP_TRU'],
}
ids = {r[1] for r in a}
for k, v in GOP.items():
    assert k in ids, k
    for c in v: assert c in ids, c

# Nháp AI: chuỗi phân số lớp 3-4 (tiên quyết; lỗi 1; lỗi 2; lỗi 3)
DRAFT = {
 'TH_03_SO_PS_1_PHAN_N': ('TH_02_SO_NHANCHIA_YNGHIA', 'Chia hình thành các phần không bằng nhau vẫn gọi là 1/n', 'Cho rằng 1/4 lớn hơn 1/3 vì 4 lớn hơn 3', ''),
 'TH_03_SO_PS_LAYRA': ('TH_03_SO_PS_1_PHAN_N; TH_02_SO_BANGCHIA_2', 'Lấy ra n đồ vật thay vì chia nhóm thành n phần đều nhau', 'Lấy số phần (n) làm kết quả thay vì số đồ vật trong một phần', ''),
 'TH_04_SO_PS_KHAINIEM': ('TH_03_SO_PS_1_PHAN_N', 'Lấy số phần không tô màu làm mẫu số', 'Gọi là phân số dù các phần không bằng nhau', ''),
 'TH_04_SO_PS_DOCVIET': ('TH_04_SO_PS_KHAINIEM', 'Viết ngược tử số và mẫu số', '', ''),
 'TH_04_SO_PS_TINHCHAT': ('TH_04_SO_PS_KHAINIEM', 'Nhân tử số và mẫu số với hai số khác nhau', 'Cho rằng nhân cả tử và mẫu làm phân số lớn hơn', 'Cộng cùng một số vào tử và mẫu'),
 'TH_04_SO_PS_RUTGON_L4': ('TH_04_SO_PS_TINHCHAT', 'Chia tử số và mẫu số cho hai số khác nhau', 'Dừng khi phân số chưa tối giản', ''),
 'TH_04_SO_PS_QUYDONG_L4': ('TH_04_SO_PS_TINHCHAT', 'Chỉ nhân mẫu số, quên nhân tử số', 'Quy đồng cả phân số đã có sẵn mẫu chung', ''),
 'TH_04_SO_PS_SOSANH_CUNGMAU': ('TH_04_SO_PS_KHAINIEM', 'Cho rằng hai phân số bằng nhau vì cùng mẫu số', '', ''),
 'TH_04_SO_PS_SOSANH_KHACMAU': ('TH_04_SO_PS_QUYDONG_L4; TH_04_SO_PS_SOSANH_CUNGMAU', 'Mẫu số lớn hơn thì phân số lớn hơn (1/8 > 1/4)', 'So sánh tử số luôn mà không quy đồng', ''),
 'TH_04_SO_PS_MIN_MAX_CUNGMAU': ('TH_04_SO_PS_SOSANH_CUNGMAU', 'So sánh từng cặp nhưng bỏ sót một phân số trong nhóm', '', ''),
 'TH_04_SO_PS_MIN_MAX_KHACMAU': ('TH_04_SO_PS_SOSANH_KHACMAU', 'Chọn phân số có mẫu số lớn nhất là phân số lớn nhất', 'Quy đồng sai một phân số rồi chọn sai', ''),
 'TH_04_SO_PS_CONG_CUNGMAU': ('TH_04_SO_PS_KHAINIEM', 'Cộng cả mẫu số (2/5 + 1/5 = 3/10)', '', ''),
 'TH_04_SO_PS_TRU_CUNGMAU': ('TH_04_SO_PS_KHAINIEM', 'Trừ cả mẫu số (3/5 − 1/5 = 2/0)', '', ''),
 'TH_04_SO_PS_CONG_KHACMAU': ('TH_04_SO_PS_QUYDONG_L4; TH_04_SO_PS_CONG_CUNGMAU', 'Cộng tử với tử, mẫu với mẫu', 'Đổi mẫu số khi quy đồng nhưng giữ nguyên tử số', ''),
 'TH_04_SO_PS_TRU_KHACMAU': ('TH_04_SO_PS_QUYDONG_L4; TH_04_SO_PS_TRU_CUNGMAU', 'Trừ tử với tử, mẫu với mẫu', 'Đổi mẫu số khi quy đồng nhưng giữ nguyên tử số', ''),
 'TH_04_SO_PS_NHAN': ('TH_04_SO_PS_KHAINIEM', 'Giữ nguyên mẫu số, chỉ nhân tử số', 'Nhân chéo tử số với mẫu số', ''),
 'TH_04_SO_PS_CHIA': ('TH_04_SO_PS_NHAN', 'Nhân thẳng, không đảo ngược phân số thứ hai', 'Đảo ngược phân số thứ nhất thay vì thứ hai', ''),
 'TH_04_SO_BAITOAN_PS': ('TH_04_SO_PS_CONG_KHACMAU; TH_04_SO_PS_NHAN; TH_04_SO_PS_CHIA', 'Tìm phân số của một số bằng cách chia cho tử số', 'Chọn sai phép tính cho tình huống', ''),
}
for k in DRAFT: assert k in ids, k
for v in DRAFT.values():
    for p in v[0].split('; '): assert p in ids, p

hdr_font = Font(name='Arial', size=10, bold=True, color='FFFFFF')
hdr_fill = PatternFill('solid', fgColor='1F4E78')
body = Font(name='Arial', size=10)
inp = PatternFill('solid', fgColor='FFF2CC')       # ô giáo viên điền
draft_font = Font(name='Arial', size=10, color='7F6000', italic=True)
gop_fill = PatternFill('solid', fgColor='EDEDED')
wrap = Alignment(wrap_text=True, vertical='top')
thin = Side(style='thin', color='BFBFBF')

ws = wb.create_sheet('Kế hoạch video')
H = ['Mã KC','Lớp','Mạch kiến thức','Tên KC','Yêu cầu cần đạt','Loại dòng','KC con (nếu là dòng gộp)',
     'Cờ dữ liệu','KC tiên quyết','Lỗi hay gặp 1','Lỗi hay gặp 2','Lỗi hay gặp 3',
     'Video khái niệm','Video lỗi hay gặp','Tổng video','Người điền','Ghi chú duyệt']
W = [30,6,22,34,55,11,34,26,36,34,34,30,10,10,9,22,24]
ws.append(H)
for i, w in enumerate(W):
    ws.column_dimensions[openpyxl.utils.get_column_letter(i+1)].width = w
for c in ws[1]:
    c.font, c.fill, c.alignment = hdr_font, hdr_fill, Alignment(wrap_text=True, vertical='center')
ws.row_dimensions[1].height = 30

for r in a:
    k = r[1]; n = b[k]
    flags = []
    if not n[11] or not n[6]: flags.append('Thiếu nguồn hoặc mức độ')
    if not r[5]: flags.append('Thiếu mạch kiến thức')
    if (n[4] or '') != (n[5] or ''): flags.append('Mô tả khác YCCD')
    if r[2] and r[2] == r[2].upper(): flags.append('Tên viết hoa toàn bộ')
    loai = 'Dòng gộp' if k in GOP else 'KC lá'
    d = DRAFT.get(k)
    ws.append([k, r[4], r[5], r[2], n[5] or n[4], loai, '; '.join(GOP.get(k, [])), '; '.join(flags),
               d[0] if d else None, d[1] if d else None, (d[2] or None) if d else None, (d[3] or None) if d else None,
               None, None, None, 'Nháp AI, chờ giáo viên duyệt' if d else None, None])
    row = ws.max_row
    ws[f'M{row}'] = f'=IF(F{row}="KC lá",1,0)'
    ws[f'N{row}'] = f'=IF(F{row}="KC lá",COUNTA(J{row}:L{row}),0)'
    ws[f'O{row}'] = f'=M{row}+N{row}'
    for c in ws[row]:
        c.font, c.alignment = body, wrap
        c.border = Border(bottom=thin)
    for col in 'IJKLQ':
        ws[f'{col}{row}'].fill = inp
        if d and col in 'IJKL': ws[f'{col}{row}'].font = draft_font
    if loai == 'Dòng gộp':
        for col in 'ABCDEFGH': ws[f'{col}{row}'].fill = gop_fill
LAST = ws.max_row
ws.freeze_panes = 'B2'
ws.auto_filter.ref = f'A1:Q{LAST}'
ws['F1'].comment = Comment('Dòng gộp = yêu cầu gốc của Thông tư 32 đã được tách thành các KC lá bên dưới. '
                           'Không làm video riêng cho dòng gộp; nó là danh sách phát gồm video của các KC con.', 'Lâm')
ws['N1'].comment = Comment('Mỗi lỗi hay gặp được điền = 1 video lỗi hay gặp (30–60 giây).', 'Lâm')

# Tổng hợp
s = wb.create_sheet('Tổng hợp')
s.column_dimensions['A'].width = 34
for col in 'BCDEFGH': s.column_dimensions[col].width = 14
s['A1'] = 'Tổng hợp kế hoạch video Toán theo KC'; s['A1'].font = Font(name='Arial', size=12, bold=True)
s['A2'] = 'Mọi số dưới đây là công thức đếm từ sheet "Kế hoạch video"; điền thêm lỗi hay gặp là số tự cập nhật.'
s['A2'].font = Font(name='Arial', size=9, italic=True)
th = ['Lớp','Tổng dòng','KC lá','Dòng gộp','Video khái niệm','Video lỗi hay gặp (đã điền)','KC lá đã điền lỗi','Video dự kiến']
for i, t in enumerate(th):
    c = s.cell(row=4, column=i+1, value=t); c.font, c.fill, c.alignment = hdr_font, hdr_fill, Alignment(wrap_text=True)
R = f"'Kế hoạch video'!"
for j, g in enumerate([1,2,3,4,5]):
    r = 5 + j
    s[f'A{r}'] = g
    s[f'B{r}'] = f'=COUNTIFS({R}$B$2:$B${LAST},A{r})'
    s[f'C{r}'] = f'=COUNTIFS({R}$B$2:$B${LAST},A{r},{R}$F$2:$F${LAST},"KC lá")'
    s[f'D{r}'] = f'=COUNTIFS({R}$B$2:$B${LAST},A{r},{R}$F$2:$F${LAST},"Dòng gộp")'
    s[f'E{r}'] = f'=SUMIFS({R}$M$2:$M${LAST},{R}$B$2:$B${LAST},A{r})'
    s[f'F{r}'] = f'=SUMIFS({R}$N$2:$N${LAST},{R}$B$2:$B${LAST},A{r})'
    s[f'G{r}'] = f'=COUNTIFS({R}$B$2:$B${LAST},A{r},{R}$F$2:$F${LAST},"KC lá",{R}$J$2:$J${LAST},"<>")'
    s[f'H{r}'] = f'=E{r}+F{r}+(C{r}-G{r})*$B$13'
s['A10'] = 'Cộng'
for col in 'BCDEFGH':
    s[f'{col}10'] = f'=SUM({col}5:{col}9)'
for r in range(4, 11):
    for c in s[r][:8]:
        c.border = Border(bottom=thin)
        if r > 4: c.font = Font(name='Arial', size=10, bold=(r == 10))
s['A13'] = 'Giả định: số lỗi hay gặp trung bình cho KC lá chưa điền'
s['B13'] = 1.5
s['B13'].font = Font(name='Arial', size=10, color='0000FF'); s['B13'].fill = PatternFill('solid', fgColor='FFFF00')
s['B13'].number_format = '0.0'
s['A13'].font = body
s['B13'].comment = Comment('Ước tính của Lâm, chưa có nguồn. Thay bằng số thật khi giáo viên điền xong cột lỗi hay gặp.', 'Lâm')

s['A16'] = 'Cách dùng'; s['A16'].font = Font(name='Arial', size=10, bold=True)
guide = [
 'Ô nền vàng nhạt ở sheet "Kế hoạch video" (cột I–L, Q) là ô giáo viên điền.',
 'KC tiên quyết: ghi mã KC, cách nhau bằng dấu chấm phẩy. AI dùng cột này để lùi về bài nền khi trẻ chưa hiểu.',
 'Lỗi hay gặp: một lỗi một ô, viết như cách trẻ làm sai. Mỗi ô thành một video lỗi hay gặp và một đáp án nhiễu trong câu hỏi.',
 'Chữ nghiêng màu nâu = nháp AI cho chuỗi phân số lớp 3–4, chờ giáo viên sửa hoặc xoá. Sửa xong thì đổi cột "Người điền".',
 'Dòng nền xám = dòng gộp, không làm video riêng.',
 'Hai sheet gốc "Danh mục KC" và "Nội dung KC" giữ nguyên, không sửa.',
]
for i, t in enumerate(guide):
    c = s.cell(row=17+i, column=1, value=f'{i+1}. {t}'); c.font = body
wb.move_sheet('Tổng hợp', offset=-(len(wb.sheetnames)-1))
wb.active = 0
wb.save(OUT)
print('rows', LAST-1, 'gop', len(GOP), 'draft', len(DRAFT))
