"""Biểu thức phân số: "1/2 + 1/4 = 2/6 ?", "4/8 -> 2/4 -> 1/2", "1/4 = ?/8", có chữ xen ("6/9 thành 3/3").
Token: a/b (a, b là số hoặc ?), toán tử + − - × : = > < ? ->, còn lại là chữ."""
import math, re
from lesson import *

OPS = {'+', '−', '-', '×', ':', '=', '>', '<', '?', '->'}
FR = re.compile(r'^(\d+|\?)/(\d+|\?)$')

def parse(s):
    out = []
    for tk in s.split():
        m = FR.match(tk)
        if m: out.append(('f', m.group(1), m.group(2)))
        elif tk in OPS: out.append(('o', '−' if tk == '-' else tk))
        else: out.append(('w', tk))
    return out

def _w(ctx, tok, size):
    if tok[0] == 'f': return frac_w(ctx, tok[1], tok[2], size)
    if tok[0] == 'o': return size * .9 if tok[1] == '->' else tw(ctx, tok[1], size)
    return tw(ctx, tok[1], size * .5)

def layout(ctx, toks, cx, size, maxw):
    gap = size * .34
    ws = [_w(ctx, t, size) for t in toks]; tot = sum(ws) + gap * (len(toks) - 1)
    if tot > maxw:
        size *= maxw / tot; return layout(ctx, toks, cx, size, maxw)
    x = cx - tot / 2; pos = []
    for w in ws: pos.append(x + w / 2); x += w + gap
    return pos, ws, size

def arrow(ctx, x0, x1, y, col, a, lw=7):
    ctx.move_to(x0, y); ctx.line_to(x1, y); src(ctx, col, a); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    for s in (-1, 1):
        ctx.move_to(x1, y); ctx.line_to(x1 - 22, y + s * 16)
    ctx.stroke()

def render(ctx, s, spec, t, box, a_all=1.0):
    x, y, w, h = box
    toks = parse(s)
    size0 = spec.get('co', 120)
    pos, ws, size = layout(ctx, toks, x + w / 2, size0, w * .96)
    yb = y + h / 2 - size * .2           # vạch ngang phân số
    nf = [i for i, tk in enumerate(toks) if tk[0] == 'f']
    lan = spec.get('hien') == 'lan_luot'; t_end = spec.get('luc_het', 1.6)
    knm = eo(prog(t, spec.get('luc_nm', 1e9), .5))
    eq_i = next((i for i, tk in enumerate(toks) if tk[0] == 'o' and tk[1] in ('=', '>', '<', '->')), len(toks))
    if spec.get('the'):
        tot = sum(ws) + size * .34 * (len(toks) - 1)
        ex = size * .75 if (spec.get('cung') or spec.get('nhan')) else 0      # chừa chỗ cho mũi tên cong trên và dưới
        card(ctx, x + w / 2 - tot / 2 - 60, yb - size * 1.25 - ex, tot + 120, size * 2.5 + 2 * ex, WHITE, INK, 6, 36, a_all * eo(prog(t, 0, .4)))
    def tok_t0(i):
        t0 = (t_end * i / max(1, len(toks) - 1)) if lan else 0
        if 'luc_kq' in spec and i >= eq_i: t0 = spec['luc_kq']
        return t0
    for i, (tk, cx) in enumerate(zip(toks, pos)):
        t0 = tok_t0(i)
        k = eo(prog(t, t0, .35)); a = a_all * k
        if a <= 0: continue
        col = INK
        if i in spec.get('cam', []): col = ACC
        if i in spec.get('xanh', []): col = OK
        if i in spec.get('tim', []): col = HUH
        is_last_f = nf and i == nf[-1]
        if spec.get('sai') and is_last_f: col = HUH
        if spec.get('dung') and is_last_f: col = OK
        if tk[0] == 'f':
            ncol = ACC if knm > 0 and spec.get('nm') in ('tu', 'tu_cam') else None
            da = 1 - .7 * knm if spec.get('nm') == 'tu' else None
            if ncol:
                ctx.save(); frac(ctx, tk[1], tk[2], cx, yb, size, col, a, ncol, None, None, da); ctx.restore()
            else:
                frac(ctx, tk[1], tk[2], cx, yb, size, col, a, ACC if tk[1] == '?' else None, ACC if tk[2] == '?' else None)
        elif tk[0] == 'o':
            if tk[1] == '->': arrow(ctx, cx - ws[i] / 2, cx + ws[i] / 2, yb, INK2, a)
            else: text(ctx, tk[1], cx, yb + size * .33, size, HUH if (tk[1] == '?' and (spec.get('sai') or spec.get('hoi_tim'))) else (ACC if tk[1] == '?' else col), a)
        else:
            text(ctx, tk[1], cx, yb + size * .18, size * .5, INK2, a)
    # mũi tên cong ở tử và mẫu (lỗi cộng cả tử và mẫu)
    if spec.get('cung') and len(nf) >= 2:
        kc = eo(prog(t, spec.get('luc_cung', .6), .6)); lab = spec['cung'].split(':')[-1]
        x0, x1 = pos[nf[0]], pos[nf[1]]
        arc_arrow(ctx, x0, x1, yb - size * 1.05, -size * .5, kc, ACC, a_all, 7, lab)
        arc_arrow(ctx, x0, x1, yb + size * 1.15, size * .5, eo(prog(t, spec.get('luc_cung2', spec.get('luc_cung', .6) + .5), .6)), ACC, a_all, 7, lab)
    # nhãn ×2 / :3 trên và dưới giữa các cặp phân số liền nhau
    if spec.get('nhan'):
        labs = spec['nhan'] if isinstance(spec['nhan'], list) else [spec['nhan']] * (len(nf) - 1)
        for j in range(min(len(labs), len(nf) - 1)):
            lab = labs[j]
            if not lab: continue
            kn = eo(prog(t, max(spec.get(f'luc_nhan{j}', spec.get('luc_nhan', .6) + j * .9), tok_t0(nf[j + 1])), .6))   # mũi tên không hiện trước phân số đích
            x0, x1 = pos[nf[j]] + 20, pos[nf[j + 1]] - 20
            parts = lab.split('|') if '|' in lab else [lab, lab]
            if parts[0]: arc_arrow(ctx, x0, x1, yb - size * 1.05, -size * .45, kn, ACC, a_all, 6, parts[0].replace('x', '×'))
            if parts[1]: arc_arrow(ctx, x0, x1, yb + size * 1.15, size * .45, kn, ACC, a_all, 6, parts[1].replace('x', '×'))
    # khoanh tròn các mẫu số (lỗi nhìn mẫu số)
    if spec.get('khoanh_mau'):
        kk = eo(prog(t, spec.get('luc_khoanh', .6), .5))
        if kk > 0:
            for i in nf:
                ctx.new_sub_path(); ctx.arc(pos[i], yb + size * .5, size * .52, -1.6, -1.6 + 6.283 * kk)
                src(ctx, HUH, a_all); ctx.set_line_width(7); ctx.stroke()
    return pos, size, yb

def draw(ctx, spec, t, box):
    a = spec.get('_a', 1)
    thay = spec.get('thay', [])
    cur = spec['s']; prev = None; tc = None; opt = {}
    for lt, s2, *o in thay:
        if t >= lt: prev, cur, tc, opt = cur, s2, lt, (o[0] if o else {})
    if prev is not None:
        # sau khi đổi biểu thức: bỏ mũi tên và mốc kết quả của bản cũ, áp tuỳ chọn riêng của bản mới
        spec = {k: v for k, v in spec.items() if k not in ('nhan', 'cung', 'luc_kq')}; spec.update(opt)
    if prev is not None and t - tc < .5:
        # mờ hẳn bản cũ rồi mới hiện bản mới, tránh hai biểu thức chồng nhau
        sp = dict(spec); sp['hien'] = 'ca'; sp.pop('luc_kq', None)
        if t - tc < .2: render(ctx, prev, {**sp, **{k: v for k, v in sp.items()}}, 10, box, a * (1 - eo((t - tc) / .2)))
        else: render(ctx, cur, sp, 10, box, a * eo((t - tc - .2) / .3))
    else:
        sp = spec if prev is None else {k: v for k, v in dict(spec, hien='ca').items() if k != 'luc_kq'}
        render(ctx, cur, sp, t if prev is None else 10, box, a)

def WORDS(spec):
    s = spec['s']
    for _, s2, *o in spec.get('thay', []): s = s2
    return len([tk for tk in parse(s) if tk[0] in 'fw'])
