"""Máy kiểm tất định cho ngân hàng câu hỏi chẩn đoán.
Chạy: python3 check.py  (đọc lop1..lop5.py, in lỗi; mã thoát 1 nếu còn lỗi chặn)."""
import importlib, json, re, sys
from fractions import Fraction
from math import *  # noqa: F401,F403  (cho biểu thức tinh dùng gcd, lcm...)

sys.path.insert(0, '.')
import _dsl

KC = json.load(open('_kc.json'))
FORBID = '→≠≤≥'
MUC = ('de', 'vua', 'kho')
# Giới hạn số lớn nhất xuất hiện trong câu chữ, theo lớp (chương trình 2018)
MAXN = {1: 100, 2: 1000, 3: 100000, 4: 10 ** 9, 5: 10 ** 12}
OPS = re.compile(r'\d\s*[+\-−×:]\s*\d')
NUM = re.compile(r'(?<![\d,])(\d{1,3}(?: \d{3})+|\d+)(?:,(\d+))?(?:/(\d+))?')


def nums(text):
    out = []
    for m in NUM.finditer(text):
        whole = int(m.group(1).replace(' ', ''))
        if m.group(2):
            v = Fraction(whole) + Fraction(int(m.group(2)), 10 ** len(m.group(2)))
        elif m.group(3):
            v = Fraction(whole, int(m.group(3))) if int(m.group(3)) else None
        else:
            v = Fraction(whole)
        out.append((m, v))
    return out


def val(text):
    """Giá trị số của một phương án nếu phương án là MỘT số (có thể kèm đơn vị chữ)."""
    t = text.strip()
    if t.startswith('Số '):
        t = t[3:]
    n = nums(t)
    if len(n) != 1:
        return None
    m, v = n[0]
    rest = (t[:m.start()] + t[m.end():]).strip()
    if rest and (not re.fullmatch(r'[^\d+\-−×:=<>]*', rest) or len(rest.split()) > 3):
        return None
    return v, rest


def load():
    _dsl.QS.clear()
    for n in range(1, 6):
        try:
            importlib.import_module(f'lop{n}')
        except ModuleNotFoundError as e:
            if e.name != f'lop{n}':
                raise
    return list(_dsl.QS)


def check(qs, strict=True):
    err, warn = [], []
    by = {}
    for x in qs:
        by.setdefault(x['kc'], []).append(x)
    for k in KC:
        got = by.get(k, [])
        if strict and len(got) != 3:
            err.append(f'{k}: có {len(got)} câu, cần 3')
        if got and sorted(x['muc'] for x in got) != sorted(MUC):
            err.append(f'{k}: mức phải gồm de, vua, kho mỗi mức một câu (đang: {[x["muc"] for x in got]})')
    for k in by:
        if k not in KC:
            err.append(f'{k}: mã KC không có trong danh mục')
    for x in qs:
        k = x['kc']
        if k not in KC:
            continue
        info = KC[k]; lop = info['lop']; nloi = len(info['loi'])
        tag = f"{k}/{x['muc']}"
        opts = [x['dung']] + [s for s, _ in x['sai']]
        if not 3 <= len(opts) <= 4:
            err.append(f'{tag}: {len(opts)} phương án, cần 3–4')
        if len(set(o.strip().lower() for o in opts)) != len(opts):
            err.append(f'{tag}: phương án trùng nhau')
        for s, ma in x['sai']:
            if ma != 'khac' and not (re.fullmatch(r'L\d', ma) and 1 <= int(ma[1:]) <= nloi):
                err.append(f'{tag}: mã lỗi {ma} không tồn tại (KC có {nloi} lỗi)')
        texts = [x['hoi'], x['giai']] + opts
        for t in texts:
            bad = [c for c in t if c in FORBID]
            if bad:
                err.append(f'{tag}: ký tự cấm {bad}')
        # kiến thức lớp trên
        for m, v in nums(x['hoi'] + ' | ' + x['dung']):
            if v is not None and v.denominator == 1 and v > MAXN[lop]:
                err.append(f'{tag}: số {v} vượt phạm vi lớp {lop} (câu hỏi hoặc đáp án)')
        for t in [x['hoi']] + opts:
            if lop < 2 and re.search(r'×|\d\s*:\s*\d', t):
                err.append(f'{tag}: phép nhân/chia chưa học ở lớp {lop}')
            if lop < 5 and (re.search(r'\d,\d', t) or '%' in t):
                err.append(f'{tag}: số thập phân / phần trăm chưa học ở lớp {lop}')
            for fm in re.finditer(r'(\d+)/(\d+)', t):
                if lop < 3 or (lop == 3 and fm.group(1) != '1'):
                    err.append(f'{tag}: phân số {fm.group(0)} chưa học ở lớp {lop}')
            if lop < 3 and re.search(r'²|\bmm\b|\bml\b|\d\s?g\b', t):
                err.append(f'{tag}: đơn vị chưa học ở lớp {lop}')
            if lop < 2 and re.search(r'\b(km|dm|kg)\b|\d\s?l\b|\d\s?m\b', t):
                err.append(f'{tag}: đơn vị chưa học ở lớp {lop}')
        # tính lại đáp án
        vd = val(x['dung'])
        need = bool(vd) and (bool(OPS.search(x['hoi'])) or x['hoi'].startswith(('Tính', 'Đặt tính'))
                             or len(nums(x['hoi'])) >= 2)
        if need and not x['tinh']:
            err.append(f'{tag}: câu có phép tính nhưng thiếu biểu thức tính lại (t=)')
        if x['tinh']:
            try:
                r = eval(x['tinh'])
            except Exception as e:  # noqa: BLE001
                err.append(f'{tag}: biểu thức t lỗi: {e}')
                r = None
            if isinstance(r, str):
                if r != x['dung']:
                    err.append(f'{tag}: tính lại ra "{r}" khác đáp án "{x["dung"]}"')
            elif r is not None:
                if not vd:
                    err.append(f'{tag}: t trả số {r} nhưng đáp án "{x["dung"]}" không đọc được thành một số')
                elif Fraction(r).limit_denominator(10 ** 6) != vd[0]:
                    err.append(f'{tag}: tính lại ra {r} khác đáp án {x["dung"]}')
        # phương án sai không được trùng giá trị đáp án
        if vd and not re.search(r'tối giản|quy đồng|mẫu số là|viết dưới dạng', x['hoi']):
            for s, ma in x['sai']:
                vs = val(s)
                if vs and vs[0] == vd[0] and vs[1] == vd[1]:
                    err.append(f'{tag}: phương án sai "{s}" bằng giá trị đáp án')
        if len(x['hoi']) > 260:
            warn.append(f'{tag}: câu hỏi dài {len(x["hoi"])} ký tự')
    # độ phủ mã lỗi
    for k, got in by.items():
        if k not in KC:
            continue
        used = {ma for x in got for _, ma in x['sai']}
        for i in range(len(KC[k]['loi'])):
            if f'L{i+1}' not in used:
                warn.append(f'{k}: chưa có phương án sai cho L{i+1} ({KC[k]["loi"][i]})')
    return err, warn


def selftest(qs):
    """Răng của máy kiểm: cố tình làm hỏng bản sao, máy kiểm phải bắt được."""
    import copy
    base = len(check(qs)[0])
    i = next(k for k, x in enumerate(qs) if x['hoi'].startswith('Tính') and x['tinh'])
    j = next(k for k, x in enumerate(qs) if x['kc'] == 'TH_04_SO_PS_CONG_KHACMAU')
    cases = [
        ('đáp án sai', lambda q: q[i].update(dung='999')),
        ('mã lỗi không tồn tại', lambda q: q[i]['sai'].__setitem__(0, (q[i]['sai'][0][0], 'L7'))),
        ('ký tự cấm', lambda q: q[i].update(hoi=q[i]['hoi'] + ' →')),
        ('kiến thức lớp trên (thập phân ở lớp 1)', lambda q: q[0].update(hoi=q[0]['hoi'] + ' 2,5')),
        ('phương án trùng', lambda q: q[i]['sai'].append((q[i]['dung'], 'khac'))),
        ('thiếu câu của một KC', lambda q: q.pop(0)),
        ('phương án sai bằng giá trị đúng', lambda q: q[j]['sai'].__setitem__(0, ('6/8', 'L1'))),
        ('xoá biểu thức tính lại', lambda q: q[i].update(tinh=None)),
    ]
    out = []
    for name, f in cases:
        q2 = copy.deepcopy(qs); f(q2)
        n = len(check(q2)[0]) - base
        out.append(f'  {"CẮN" if n > 0 else "KHÔNG CẮN"}: {name}')
    return out


if __name__ == '__main__':
    qs = load()
    strict = '--partial' not in sys.argv
    err, warn = check(qs, strict)
    lines = [f'Số câu: {len(qs)}; số KC có câu: {len({x["kc"] for x in qs})}/{len(KC)}',
             f'Lỗi chặn: {len(err)}', *('  ' + e for e in err),
             f'Cảnh báo (độ phủ mã lỗi, độ dài): {len(warn)}', *('  ' + w for w in warn),
             f'Số câu có biểu thức tính lại đáp án: {sum(1 for x in qs if x["tinh"])}/{len(qs)}',
             'Tự kiểm răng (làm hỏng bản sao, máy phải bắt):', *selftest(qs)]
    print('\n'.join(lines))
    if strict:
        open('ket_qua_kiem.txt', 'w').write('\n'.join(lines) + '\n')
    sys.exit(1 if err else 0)
