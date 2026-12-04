"""Bố cục mặc định khi cảnh chưa có `dung`: suy từ nhip, chu, vat. Dùng cho bản nháp nhanh; video thật nên có dung."""
import re
from prims.bt import FR

def _is_expr(s):
    toks = s.replace('?', ' ? ').split()
    return sum(1 for t in toks if FR.match(t)) >= 1 and all(FR.match(t) or t in '+−-=><?×:' for t in toks)

def dung(script, c):
    nh, chu, vat = c['nhip'], c.get('chu', ''), c.get('vat', {})
    loi = script.get('loai') == 'loi'
    ai = 'tun' if loi else 'mai'
    items = []
    if nh == 'cau_hoi':
        m = re.search(r'Thẻ ([0-9/?+−\-= ]+?)(?:\.|$)', c.get('hinh', ''))
        s = m.group(1).strip() if m else None
        items.append({'loai': 'chu', 's': script.get('chot') or chu, 'kieu': 'chot', 'o': 'tren', 'luc': 'dau'})
        items.append({'loai': 'cau_hoi', 's': s, 'chu': None if s else chu, 'o': 'hoi', 'luc': '@đố con' if 'đố con' in c['loi_doc'].lower() else 0})
        items.append({'loai': 'nv', 'ai': 'mai', 'tu_the': 'nghi', 'bieu_cam': 'bankhoan', 'o': [1560, 300, 400, 665], 'co': 1.15})
        return items
    model = None
    n = vat.get('phan') or vat.get('luong') or vat.get('vach')
    if n:
        kind = 'chai' if 'vach' in vat else ('vuon' if 'luong' in vat else 'banh')
        model = {'loai': kind, 'n': n, 'to': vat.get('to_mau', 0), 'o': 'trai_t', 'luc': .2}
        if kind == 'chai': model = {'loai': 'chai', 'vach': n, 'muc': vat.get('co', vat.get('con', 0)), 'o': 'trai_t', 'luc': .2}
        items.append(model)
    if _is_expr(chu):
        items.append({'loai': 'bt', 's': chu, 'o': 'phai_t' if model else 'giua_t', 'the': True, 'luc': .4, 'sai': nh == 'thay_loi'})
    else:
        items.append({'loai': 'chu', 's': chu, 'kieu': 'chot' if nh == 'chot' else 'bang', 'o': 'duoi' if model else 'giua', 'luc': .5})
    items.append({'loai': 'nv', 'ai': ai, 'tu_the': 'chi' if nh in ('thay_loi', 'tinh_huong') else 'dung', 'bieu_cam': 'vui', 'o': 'nv', 'co': 1.2})
    return items
