"""M1.1: gộp nháp tiên quyết + lỗi hay gặp vào sheet 'Kế hoạch video', kèm máy kiểm."""
import openpyxl, sys, json, os
from openpyxl.styles import PatternFill, Font
from openpyxl.comments import Comment

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'Danh_muc_KC_Toan_lop1-5_ke_hoach_video.xlsx')
OUT = os.path.join(HERE, '..', 'Danh_muc_KC_Toan_lop1-5_ke_hoach_video_v2.xlsx')
MACH = {'S': 'SO', 'H': 'HH', 'T': 'TK'}

def full(short):
    g, m, rest = short.strip().split('.', 2)
    return f'TH_0{g}_{MACH[m]}_{rest}'

draft = {}
for f in ('g12.txt', 'g3.txt', 'g45.txt'):
    for ln in open(os.path.join(HERE, f), encoding='utf-8'):
        if not ln.strip():
            continue
        kc, pre, err = [x.strip() for x in ln.split('|')]
        k = full(kc)
        if k in draft:
            sys.exit(f'TRÙNG: {k}')
        draft[k] = ([full(p) for p in pre.split(',') if p.strip()],
                    [e.strip() for e in err.split(';') if e.strip()])

wb = openpyxl.load_workbook(SRC)
ws = wb['Kế hoạch video']
hdr = [c.value for c in ws[1]]
col = {h: i + 1 for i, h in enumerate(hdr)}
leaf, grade = {}, {}
for r in range(2, ws.max_row + 1):
    kid = ws.cell(r, 1).value
    if kid and ws.cell(r, col['Loại dòng']).value == 'KC lá':
        leaf[kid] = r
        grade[kid] = int(ws.cell(r, col['Lớp']).value)

# ---- máy kiểm (fail-loud) ----
errs = []
miss = sorted(set(leaf) - set(draft)); extra = sorted(set(draft) - set(leaf))
if miss: errs.append(f'Thiếu nháp cho {len(miss)} KC: {miss[:8]}')
if extra: errs.append(f'Mã không có trong danh mục: {extra}')
for k, (pre, err) in draft.items():
    for p in pre:
        if p not in leaf: errs.append(f'{k}: tiên quyết không tồn tại {p}')
        elif grade[p] > grade.get(k, 9): errs.append(f'{k}: tiên quyết ở lớp cao hơn {p}')
        if p == k: errs.append(f'{k}: tự trỏ chính mình')
    if not err: errs.append(f'{k}: chưa có lỗi hay gặp')
    if len(err) > 3: errs.append(f'{k}: quá 3 lỗi')
# vòng lặp
state = {}
def dfs(u, path):
    state[u] = 1
    for v in draft.get(u, ([], []))[0]:
        if state.get(v) == 1: errs.append('Vòng: ' + ' → '.join(path + [v]))
        elif not state.get(v): dfs(v, path + [v])
    state[u] = 2
for k in draft:
    if not state.get(k): dfs(k, [k])
if errs:
    print('\n'.join(errs)); sys.exit(1)

# ---- ghi ----
note_fill = PatternFill('solid', fgColor='FFF4E5')
c_pre, c_l1, c_flag = col['KC tiên quyết'], col['Lỗi hay gặp 1'], col['Người điền']
for k, r in leaf.items():
    pre, err = draft[k]
    ws.cell(r, c_pre).value = '; '.join(pre) or None
    for i in range(3):
        ws.cell(r, c_l1 + i).value = err[i] if i < len(err) else None
    ws.cell(r, c_flag, 'Nháp AI, chờ giáo viên duyệt')
    ws.cell(r, c_flag).fill = note_fill
ws.cell(1, c_pre).comment = Comment('Nháp AI (M1.1): đã kiểm máy — mã tồn tại, không vòng, không lấy tiên quyết ở lớp cao hơn. Giáo viên duyệt nội dung.', 'Claude')
wb.save(OUT)

n_err = sum(len(e) for _, e in draft.values())
by_g = {}
for k, (p, e) in draft.items():
    g = grade[k]; by_g.setdefault(g, [0, 0]); by_g[g][0] += 1; by_g[g][1] += len(e)
roots = [k for k, (p, _) in draft.items() if not p]
json.dump({k: {'lop': grade[k], 'tien_quyet': p, 'loi': e} for k, (p, e) in draft.items()},
          open(os.path.join(HERE, 'kc_graph.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'OK {len(draft)} KC · {n_err} lỗi hay gặp (TB {n_err/len(draft):.2f}/KC) · {len(roots)} KC gốc')
for g in sorted(by_g): print(f'  Lớp {g}: {by_g[g][0]} KC, {by_g[g][1]} lỗi')
