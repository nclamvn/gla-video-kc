"""M1.3: sinh kịch bản + tệp mô tả cho 20 video mẫu, chạy máy kiểm theo Skill, xuất bảng duyệt kịch bản."""
import json, os, re, sys
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from fontTools.ttLib import TTFont
from data import K

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
G = json.load(open(os.path.join(HERE, '..', 'enrich', 'kc_graph.json'), encoding='utf-8'))
wb0 = openpyxl.load_workbook(os.path.join(HERE, '..', 'Danh_muc_KC_Toan_lop1-5_ke_hoach_video_v2.xlsx'), data_only=True)
YCCD = {r[0]: r[4] for r in wb0['Kế hoạch video'].iter_rows(min_row=2, values_only=True) if r[0]}
CMAP = TTFont('/home/claude/poc/fonts/Nunito.ttf').getBestCmap()
VOICE = {'voice_id': '558B1EcdabtcSdleer40', 'model': 'eleven_v4'}
CAM = ['ngốc', 'dở', 'sai bét', 'kém']

def opts(lst):
    return [{'text': t, 'ma_loi': m} for t, m in lst]

def est(canh):
    return sum(len(c['loi_doc']) for c in canh) / 15 + sum(c['lang_s'] for c in canh) + len(canh)

def mk(kc, d, kind):
    sc = d['kn'] if kind == 'KN' else d['l1']
    q = d['q'] if kind == 'KN' else d['q1']
    canh = [{'id': i + 1, 'nhip': n, 'loi_doc': l, 'hinh': h, 'chu': c, 'vat': v, 'lang_s': 3 if n == 'cau_hoi' else 0}
            for i, (n, l, h, c, v) in enumerate(sc)]
    vid = f'{kc}__{"KN" if kind == "KN" else "L1"}'
    loi = G[kc]['loi']
    script = {
        'video_id': vid, 'kc': kc, 'lop': 4, 'loai': 'khai_niem' if kind == 'KN' else 'loi',
        'ma_loi': None if kind == 'KN' else 'L1', 'ten_loi': None if kind == 'KN' else loi[0],
        'khuon': d['khuon'] if kind == 'KN' else 'video_loi', 'tieu_de': d['tieu_de'] if kind == 'KN' else f'Lỗi hay gặp: {loi[0]}',
        'yccd': YCCD[kc], 'muc_tieu': d['muc_tieu'] if kind == 'KN' else f'Học sinh nhận ra và tránh lỗi "{loi[0]}".',
        'nguon_loi': 'Nháp AI, chờ giáo viên duyệt', 'giong': VOICE, 'canh': canh,
        'cau_hoi': {'hoi': q[0], 'lang_s': 3, 'dap_an': q[2], 'giai': q[3], 'phuong_an': opts(q[1])},
        'chot': next((c['chu'] for c in canh if c['nhip'] == 'chot'), canh[-1]['chu']),
    }
    kt_other = d['q1'] if kind == 'KN' else d['q']
    meta = {
        'video_id': vid, 'kc': kc, 'loai': script['loai'], 'ma_loi': script['ma_loi'], 'ten_loi': script['ten_loi'],
        'muc_tieu': script['muc_tieu'], 'thoi_luong_s': 0,
        'mo_khi': 'học sinh chưa nắm khái niệm (trả lời sai câu hỏi mở đầu hoặc tự yêu cầu xem lại)' if kind == 'KN'
                  else f'học sinh chọn phương án gắn L1 ("{loi[0]}")',
        'cau_kiem_tra_lai': [{'hoi': kt_other[0], 'dap_an': kt_other[2], 'phuong_an': opts(kt_other[1])},
                             {'hoi': d['kt'][0], 'dap_an': d['kt'][2], 'phuong_an': opts(d['kt'][1])}],
        'neu_van_sai': {'mo_video': (G[kc]['tien_quyet'][0] + '__KN') if kind == 'KN' and G[kc]['tien_quyet'] else f'{kc}__KN',
                        'sau_2_video': 'báo giáo viên/phụ huynh'},
        'kc_tien_quyet': G[kc]['tien_quyet'], 'moc': [], 'duyet': {'tu_uyen': None, 'giao_vien': None},
    }
    return script, meta

def lint(s, m):
    e = []; v = s['video_id']
    if s['kc'] not in G: e.append('mã KC không có trong danh mục')
    if s['yccd'] != YCCD.get(s['kc']): e.append('YCCD không trùng sheet')
    n = len(s['canh']); kn = s['loai'] == 'khai_niem'
    if kn and not 5 <= n <= 6: e.append(f'{n} cảnh (cần 5–6)')
    if not kn and n != 4: e.append(f'{n} cảnh (cần 4)')
    if s['canh'][-1]['nhip'] != 'cau_hoi' or s['canh'][-1]['lang_s'] < 3: e.append('cảnh cuối phải là câu hỏi, lặng 3 s')
    t = est(s['canh'])
    if kn and t > 90: e.append(f'ước {t:.0f} s > 90')
    if not kn and not 30 <= t <= 60: e.append(f'ước {t:.0f} s ngoài 30–60')
    tg = len(s['cau_hoi']['giai']) / 15
    if not 4 <= tg <= 15: e.append(f'lời giải ước {tg:.0f} s')
    for c in s['canh']:
        if len(c['chu'].split()) > 12: e.append(f'cảnh {c["id"]}: chữ {len(c["chu"].split())} từ')
        miss = {ch for ch in c['chu'] if ord(ch) not in CMAP and not ch.isspace()}
        if miss: e.append(f'cảnh {c["id"]}: font thiếu {miss}')
        if re.search(r'\d', c['loi_doc']): e.append(f'cảnh {c["id"]}: lời đọc có chữ số')
        if any(w in c['loi_doc'].lower() for w in CAM): e.append(f'cảnh {c["id"]}: từ cấm')
    if len(s['chot'].split()) > 15: e.append('chốt quá 15 từ')
    po = s['cau_hoi']['phuong_an']; codes = {f'L{i+1}' for i in range(len(G[s['kc']]['loi']))}
    nul = [p for p in po if p['ma_loi'] is None]
    if len(nul) != 1 or nul[0]['text'] != s['cau_hoi']['dap_an']: e.append('cần đúng 1 phương án đúng trùng đáp án')
    if not 2 <= len(po) <= 4: e.append('2–4 phương án')
    for p in po + [p for k in m['cau_kiem_tra_lai'] for p in k['phuong_an']]:
        if p['ma_loi'] and p['ma_loi'] not in codes: e.append(f'mã lỗi {p["ma_loi"]} không có trong sheet')
    for k in m['cau_kiem_tra_lai']:
        if [p['text'] for p in k['phuong_an'] if p['ma_loi'] is None] != [k['dap_an']]: e.append('câu kiểm tra lại: đáp án lệch')
    if not kn and s['ma_loi'] not in codes: e.append('mã lỗi video không có trong sheet')
    return [f'{v}: {x}' for x in e], t

errs, rows = [], []
for kc, d in K.items():
    for kind in ('KN', 'L1'):
        s, m = mk(kc, d, kind)
        e, t = lint(s, m); errs += e
        json.dump(s, open(os.path.join(OUT, s['video_id'] + '.script.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        json.dump(m, open(os.path.join(OUT, s['video_id'] + '.meta.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        rows.append((s, t))
if errs:
    print('\n'.join(errs)); sys.exit(1)

# ---- bảng duyệt kịch bản (duyệt trước khi tạo giọng) ----
wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Duyệt kịch bản'
H = ['STT', 'Mã video', 'KC', 'Loại', 'Mục tiêu', 'Lời đọc (theo cảnh)', 'Câu hỏi cuối video', 'Phương án (mã lỗi)', 'Ước lượng (giây)',
     'Tú Uyên duyệt (Đạt / Sửa)', 'Góp ý Tú Uyên', 'Giáo viên duyệt (Đạt / Sửa)', 'Góp ý giáo viên']
ws.append(H)
thin = Side(style='thin', color='E5E4DF')
for i, (s, t) in enumerate(rows, 1):
    loai = 'Khái niệm' if s['loai'] == 'khai_niem' else 'Lỗi: ' + s['ten_loi']
    ld = '\n'.join(f'{c["id"]}. {c["loi_doc"]}' for c in s['canh'])
    po = '; '.join(f'{p["text"]}' + (f' ({p["ma_loi"]})' if p['ma_loi'] else ' (đúng)') for p in s['cau_hoi']['phuong_an'])
    ws.append([i, s['video_id'], s['tieu_de'] if s['loai'] == 'khai_niem' else s['kc'].replace('TH_04_SO_', ''), loai, s['muc_tieu'],
               ld, s['cau_hoi']['hoi'], po, round(t), None, None, None, None])
W = [5, 30, 22, 26, 34, 80, 34, 24, 10, 14, 26, 14, 26]
for j, w in enumerate(W, 1):
    ws.column_dimensions[openpyxl.utils.get_column_letter(j)].width = w
for row in ws.iter_rows():
    for c in row:
        c.font = Font(name='Arial', size=10, bold=c.row == 1, color='191919')
        c.alignment = Alignment(wrap_text=True, vertical='top')
        c.border = Border(top=thin, bottom=thin, left=thin, right=thin)
        if c.row == 1: c.fill = PatternFill('solid', fgColor='EBDBBC')
        elif c.column >= 10: c.fill = PatternFill('solid', fgColor='FFF4E5')
ws.freeze_panes = 'C2'
g = wb.create_sheet('Hướng dẫn')
for r in [['Bảng duyệt kịch bản 20 video mẫu (chuỗi phân số lớp 4)'],
          ['Duyệt kịch bản trước khi tạo giọng đọc: sửa ở bước này rẻ nhất.'],
          ['Cột vàng nhạt là cột cần điền. Ghi "Đạt" hoặc "Sửa" và góp ý cụ thể (cảnh số mấy, câu nào).'],
          ['Vòng 1: Tú Uyên (đúng mục tiêu, đúng giọng điệu GLA). Vòng 2: giáo viên (đúng kiến thức, đúng lỗi học sinh hay mắc, đúng thuật ngữ sách).'],
          ['Lỗi hay gặp hiện là nháp AI; giáo viên xác nhận hoặc thay ở sheet "Kế hoạch video" của danh mục KC.'],
          ['Ví dụ điền: Sửa · "Cảnh 3: lớp 4 gọi là tử số/mẫu số, bỏ cụm gạch ngang".']]:
    g.append(r)
g.column_dimensions['A'].width = 110
for row in g.iter_rows():
    for c in row: c.font = Font(name='Arial', size=11, bold=c.row == 1)
wb.save(os.path.join(HERE, 'Bang_duyet_kich_ban_20_video_mau.xlsx'))
ts = [t for _, t in rows]
print(f'OK 20 kịch bản sạch · KN {min(ts[0::2]):.0f}–{max(ts[0::2]):.0f} s · lỗi {min(ts[1::2]):.0f}–{max(ts[1::2]):.0f} s')
