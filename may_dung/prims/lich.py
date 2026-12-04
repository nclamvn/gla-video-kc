"""Tờ lịch tháng (thứ Hai đầu tuần, kiểu lịch Việt Nam).
spec:
  thang, nam   : tháng, năm thật — ngày rơi vào thứ mấy do module calendar tính
  hl           : [ngày] khoanh tròn cam;  hl_ok: [ngày] khoanh xanh;  hl_col: số thứ tự cột (0 = Thứ Hai) tô dải
  dem          : {"tu": 3, "den": 10, "at": giây} — đếm lần lượt các ngày (chấm sáng dần)
"""
import calendar, math
try:
    from ._kit import *
except ImportError:
    from _kit import *

HEAD = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN']

def grid(thang, nam):
    return calendar.Calendar(firstweekday=0).monthdayscalendar(nam, thang)

def draw(ctx, spec, t, box):
    x, y, w, h = box; a_ = A(spec)
    th, nm = spec.get('thang', 12), spec.get('nam', 2026)
    G = grid(th, nm)
    hh = 90; cw = w / 7; rh = (h - hh - 70) / len(G)
    card(ctx, x, y, w, h, WHITE, INK, 5, 26, a_)
    rrect(ctx, x, y, w, hh, 26); src(ctx, ACC, a_); ctx.fill()
    ctx.rectangle(x, y + hh - 26, w, 26); ctx.fill()
    ctext(ctx, f'Tháng {th} năm {nm}', x + w / 2, y + hh / 2, 44, WHITE, a_)
    hc = spec.get('hl_col')
    for j, d in enumerate(HEAD):
        if hc == j:
            src(ctx, ACC_L, .4 * a_); ctx.rectangle(x + j * cw + 4, y + hh + 4, cw - 8, h - hh - 10); ctx.fill()
        ctext(ctx, d, x + j * cw + cw / 2, y + hh + 34, 30, OK if j == 6 else INK2, a_)
    hl = set(spec.get('hl', [])); hok = set(spec.get('hl_ok', []))
    dm = spec.get('dem'); cnt = {}
    if dm and 'tu' in dm:
        for i, d in enumerate(range(dm['tu'], dm['den'] + 1)): cnt[d] = (tm(spec, 'dem', .5) + i * dm.get('step_s', .45), i)
    for i, wk in enumerate(G):
        for j, d in enumerate(wk):
            if not d: continue
            cx, cy = x + j * cw + cw / 2, y + hh + 70 + rh * i + rh / 2
            if d in cnt and t >= cnt[d][0]:
                kk = back(prog(t, cnt[d][0], .3))
                ctx.arc(cx, cy, rh * .4 * kk, 0, 2 * math.pi); src(ctx, BLUE_L, a_); ctx.fill()
            ctext(ctx, d, cx, cy, min(40, rh * .48), OK if j == 6 else INK, a_)
            if d in hl or d in hok:
                ctx.arc(cx, cy, rh * .42, 0, 2 * math.pi); src(ctx, ACC if d in hl else OK, a_); ctx.set_line_width(5); ctx.stroke()
