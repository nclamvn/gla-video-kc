"""Kiểm độc lập loi_hay_gap_nguon.json so với kc_graph.json (chỉ đọc). Thoát mã 1 nếu có lỗi."""
import json, sys, hashlib, collections, re

G = '/home/claude/kc/enrich/kc_graph.json'
S = '/home/claude/kc/par/loi_nguon/loi_hay_gap_nguon.json'
raw = open(G, 'rb').read(); g = json.loads(raw); d = json.load(open(S))
err = []
ST = {'co_nguon', 'nguon_gan', 'chua_co_nguon'}

if d['_meta']['sha256_dau_vao'] != hashlib.sha256(raw).hexdigest():
    err.append('kc_graph.json đã đổi sau khi dựng SOT: dựng lại')

# 1. phủ đủ, không trùng, không thừa
want = collections.Counter((kc, l) for kc, v in g.items() for l in v['loi'])
have = collections.Counter((r['kc'], r['loi']) for r in d['loi'])
if want != have:
    miss = want - have; extra = have - want
    err.append(f'lệch danh sách: thiếu {sum(miss.values())}, thừa {sum(extra.values())}')
ids = [r['id'] for r in d['loi']]
if len(ids) != len(set(ids)): err.append('trùng id dòng')

# 2. từng dòng
for r in d['loi']:
    if r['kc'] not in g: err.append(f"{r['id']}: KC không tồn tại")
    elif g[r['kc']]['lop'] != r['lop']: err.append(f"{r['id']}: sai lớp")
    if r['trang_thai'] not in ST: err.append(f"{r['id']}: trạng thái lạ")
    for s in r['nguon']:
        if s not in d['nguon']: err.append(f"{r['id']}: mã nguồn {s} không có")
    if r['trang_thai'] == 'co_nguon':
        if not r['nguon']: err.append(f"{r['id']}: co_nguon nhưng không có nguồn")
        if not any(re.match(r'^https?://', d['nguon'][s]['url']) for s in r['nguon'] if s in d['nguon']):
            err.append(f"{r['id']}: co_nguon nhưng nguồn không có URL")
    if r['trang_thai'] == 'nguon_gan' and not r['nguon']: err.append(f"{r['id']}: nguon_gan nhưng không có nguồn")
    if r['trang_thai'] == 'chua_co_nguon' and (r['nguon'] or r['can_cu']): err.append(f"{r['id']}: chưa có nguồn mà vẫn ghi nguồn")
    if r['trang_thai'] != 'chua_co_nguon' and not r['can_cu']: err.append(f"{r['id']}: thiếu căn cứ")

# 3. nguồn: đủ trường, có URL, tóm tắt không quá dài (giảm rủi ro chép nguyên văn)
for k, s in d['nguon'].items():
    for f in ('tac_gia', 'nam', 'ten', 'url', 'tang', 'tom_tat'):
        if not s.get(f): err.append(f'nguồn {k}: thiếu {f}')
    if s.get('tang') not in ('A', 'B', 'C'): err.append(f'nguồn {k}: tầng lạ')
    if len(s.get('tom_tat', '').split()) > 140: err.append(f'nguồn {k}: tóm tắt quá dài')
used = {s for r in d['loi'] for s in r['nguon']} | {s for x in d['de_xuat_them'] for s in x['nguon']}
for k in d['nguon']:
    if k not in used: err.append(f'nguồn {k} không được dùng')

# 4. đề xuất thêm: KC tồn tại, không trùng lỗi đã có
for x in d['de_xuat_them']:
    if x['kc'] not in g: err.append(f"đề xuất: KC {x['kc']} không tồn tại")
    if x['loi'] in g.get(x['kc'], {}).get('loi', []): err.append(f"đề xuất trùng lỗi đã có: {x['loi']}")
    for s in x['nguon']:
        if s not in d['nguon']: err.append(f'đề xuất: mã nguồn {s} không có')

# thống kê
rows = d['loi']
print(f"Tổng dòng lỗi: {len(rows)} (lỗi khác nhau: {len({r['loi'] for r in rows})}) · KC: {len({r['kc'] for r in rows})} · nguồn: {len(d['nguon'])} · đề xuất thêm: {len(d['de_xuat_them'])}")
tot = collections.Counter(r['trang_thai'] for r in rows)
print('Theo trạng thái:', dict(tot))
print('Lớp | co_nguon | nguon_gan | chua_co_nguon | tổng')
for lop in sorted({r['lop'] for r in rows}):
    c = collections.Counter(r['trang_thai'] for r in rows if r['lop'] == lop)
    print(f"{lop} | {c['co_nguon']} | {c['nguon_gan']} | {c['chua_co_nguon']} | {sum(c.values())}")
print('Theo mạch:')
for m in sorted({r['mach'] for r in rows}):
    c = collections.Counter(r['trang_thai'] for r in rows if r['mach'] == m)
    print(f"  {m}: {dict(c)}")
print('Dòng có nguồn Việt Nam:', sum(r['nguon_viet_nam'] for r in rows))
tang = collections.Counter(d['nguon'][s]['tang'] for s in d['nguon'])
print('Nguồn theo tầng:', dict(tang))
print('KẾT QUẢ:', 'ĐẠT' if not err else f'{len(err)} LỖI')
for e in err[:50]: print('  -', e)
sys.exit(1 if err else 0)
