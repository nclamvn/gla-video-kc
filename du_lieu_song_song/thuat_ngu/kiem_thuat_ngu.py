# -*- coding: utf-8 -*-
"""Máy kiểm thuật ngữ cho kịch bản video Toán tiểu học (script.json).

Dùng:
  python3 kiem_thuat_ngu.py <tệp.script.json | thư mục> [...] [--luat thuat_ngu_rules.json] [--json]
Mã thoát: 0 = không có lỗi chặn; 1 = có ít nhất một lỗi mức "loi"; 2 = lỗi đầu vào.
Có thể import: from kiem_thuat_ngu import kiem; ket_qua = kiem(script_dict)
"""
import json, re, sys, os, glob, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
B_L, B_R = r'(?<![\w-])', r'(?![\w-])'   # ranh giới từ; gạch nối coi là một phần của từ (xăng-ti-mét)
_cache = {}

def _nfc(s):
    return unicodedata.normalize('NFC', s)

def tai_luat(path=None):
    path = path or os.path.join(HERE, 'thuat_ngu_rules.json')
    if path not in _cache:
        _cache[path] = json.load(open(path, encoding='utf-8'))
    return _cache[path]

def cac_truong(sc):
    """Trả (tên trường, mã cảnh, văn bản) cho mọi chỗ có chữ trong kịch bản."""
    out = []
    if sc.get('tieu_de'): out.append(('tieu_de', None, sc['tieu_de']))
    for c in sc.get('canh', []) or []:
        for k in ('loi_doc', 'chu', 'hinh'):
            if c.get(k): out.append((k, c.get('id'), c[k]))
    q = sc.get('cau_hoi') or {}
    for k in ('hoi', 'giai'):
        if q.get(k): out.append(('cau_hoi.' + k, None, q[k]))
    for i, p in enumerate(q.get('phuong_an') or []):
        t = p.get('text') if isinstance(p, dict) else p
        if t: out.append((f'cau_hoi.phuong_an[{i}]', None, str(t)))
    if sc.get('chot'): out.append(('chot', None, sc['chot']))
    return out

def kiem(sc, luat=None):
    L = luat if isinstance(luat, dict) else tai_luat(luat)
    lop = sc.get('lop')
    try: lop = int(lop)
    except (TypeError, ValueError): lop = None
    kq = []
    def chay(nhom, r, ap_dung=True):
        if not ap_dung: return
        pat = re.compile(B_L + r['mau'] + B_R, re.IGNORECASE)
        for truong, canh, txt in cac_truong(sc):
            if r.get('chi_truong') and truong not in r['chi_truong']: continue
            for m in pat.finditer(_nfc(txt)):
                kq.append({'nhom': nhom, 'muc': r['muc'], 'truong': truong, 'canh': canh, 'khop': m.group(0),
                           'thay': r.get('thay'), 'ly_do': r.get('ly_do', ''), 'ngu_canh': _nfc(txt)[max(0, m.start() - 25): m.end() + 25]})
    for r in L.get('cam_tieu_hoc', []): chay('cam_tieu_hoc', r)
    for r in L.get('thay_theo_lop', []): chay('thay_theo_lop', r, lop is not None and lop < r['lop_duoi'])
    for r in L.get('theo_lop', []): chay('theo_lop', r, lop is not None and lop < r['lop_bat_dau'])
    for r in L.get('chinh_ta', []):
        chay('chinh_ta', r)
    for r in L.get('nen_thay', []): chay('nen_thay', r)
    # bỏ trùng: cùng một chỗ chỉ giữ luật mức cao nhất (loi > canh_bao > goi_y)
    rank = {'loi': 0, 'canh_bao': 1, 'goi_y': 2}
    best = {}
    for x in kq:
        key = (x['truong'], x['canh'], x['khop'].lower(), x['ngu_canh'])
        if key not in best or rank[x['muc']] < rank[best[key]['muc']]: best[key] = x
    return [x for x in kq if best.get((x['truong'], x['canh'], x['khop'].lower(), x['ngu_canh'])) is x]

def _in(path, sc, kq):
    lines = [f"== {os.path.basename(path)} (lớp {sc.get('lop')}): " + (
        "sạch" if not kq else ", ".join(f"{sum(1 for x in kq if x['muc']==m)} {m}" for m in ('loi', 'canh_bao', 'goi_y') if any(x['muc']==m for x in kq)))]
    for x in kq:
        where = x['truong'] + (f" cảnh {x['canh']}" if x['canh'] is not None else '')
        lines.append(f"  [{x['muc']}] {where}: \"{x['khop']}\" … {x['ngu_canh']!r}" + (f" → {x['thay']}" if x['thay'] else '') + (f" ({x['ly_do']})" if x['ly_do'] else ''))
    return '\n'.join(lines)

def main(argv):
    args, luat, as_json = [], None, False
    it = iter(argv)
    for a in it:
        if a == '--luat': luat = next(it)
        elif a == '--json': as_json = True
        else: args.append(a)
    if not args:
        print(__doc__); return 2
    files = []
    for a in args:
        files += sorted(glob.glob(os.path.join(a, '*.script.json'))) if os.path.isdir(a) else [a]
    if not files:
        print('Không tìm thấy tệp script.json'); return 2
    co_loi, allres = False, {}
    for f in files:
        sc = json.load(open(f, encoding='utf-8'))
        kq = kiem(sc, luat)
        allres[os.path.basename(f)] = kq
        co_loi |= any(x['muc'] == 'loi' for x in kq)
        if not as_json: print(_in(f, sc, kq))
    if as_json: print(json.dumps(allres, ensure_ascii=False, indent=1))
    else:
        tong = [x for v in allres.values() for x in v]
        print(f"\nTổng: {len(files)} tệp; " + ", ".join(f"{sum(1 for x in tong if x['muc']==m)} {m}" for m in ('loi', 'canh_bao', 'goi_y')))
    return 1 if co_loi else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
