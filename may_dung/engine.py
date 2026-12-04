"""Máy dựng theo kịch bản: script.json (+ dung mỗi cảnh) + timing → frame(ctx, t).
Không có code riêng cho từng video. Xem ENGINE.md."""
import json, os, re, importlib, copy
import cairo
from lesson import *
import timing as TM

HERE = os.path.dirname(os.path.abspath(__file__))
XF = 0.22
Q_SIL = 3.0                     # 3 giây im lặng sau câu hỏi
TAIL = 0.8

SLOTS = {
    'trai': (190, 190, 740, 720), 'phai': (850, 190, 740, 720), 'giua': (420, 170, 1000, 740),
    'giua_rong': (130, 170, 1460, 740), 'tren': (130, 100, 1460, 150), 'duoi': (130, 790, 1460, 150),
    'nv': (1500, 300, 400, 665), 'nv_trai': (60, 300, 400, 665),
    'tren_trai': (190, 190, 740, 330), 'duoi_trai': (190, 540, 740, 330),
    'tren_phai': (850, 190, 740, 330), 'duoi_phai': (850, 540, 740, 330),
    'hoi': (360, 280, 1000, 480),
    'trai_t': (190, 160, 740, 610), 'phai_t': (850, 160, 740, 610), 'giua_t': (420, 150, 1000, 620),
    'duoi_cao': (130, 760, 1460, 150),
}

_prims = {}
def prim(name):
    if name not in _prims:
        _prims[name] = importlib.import_module('prims.' + name)
    return _prims[name]


def box_of(o):
    if o is None: return SLOTS['giua']
    if isinstance(o, str): return SLOTS[o]
    return tuple(o)


class Video:
    def __init__(self, script_path, use_auto=True):
        self.s = json.load(open(script_path, encoding='utf-8'))
        self.id = self.s['video_id']
        self.tm = TM.load(self.s)
        self.vo = self.tm['vo']
        self.loi = self.s.get('loai') == 'loi'
        self.chip = self.s.get('chip', 'Lỗi hay gặp' if self.loi else None)
        tc = self.tm['canh']
        self.starts = [0.0] + [self.vo + c['t0'] - 0.12 for c in tc[1:]]
        self.voice_end = self.vo + self.tm['giong_het']
        self.sil0 = self.voice_end + 0.3
        self.sil1 = self.sil0 + Q_SIL
        self.END = self.sil1 + TAIL
        self.scenes = []
        for c, st in zip(self.s['canh'], tc):
            items = c.get('dung')
            if items is None and use_auto:
                import auto
                items = auto.dung(self.s, c)
            self.scenes.append([self._resolve(it, st) for it in items])
        self.warn = []
        for i, sc in enumerate(self.scenes):
            n = 0                                 # nhãn góc (chip) cố định, không tính
            for it in sc:
                m = prim(it['loai'])
                if hasattr(m, 'WORDS'): n += m.WORDS(it)
            if n > 12: self.warn.append(f'cảnh {i + 1}: {n} chữ trên hình (> 12)')

    def _resolve(self, it, st):
        it = copy.deepcopy(it)
        base = self.vo + st['t0']
        it['_t0'] = base + TM.at(st, it.get('luc', 0))
        for k in list(it.keys()):
            if k.startswith('luc_'):
                it[k] = base + TM.at(st, it[k]) - it['_t0']
        if 'doi' in it:
            it['doi'] = [[base + TM.at(st, d[0]) - it['_t0'], *d[1:]] for d in it['doi']]
        if 'thay' in it:
            it['thay'] = [[base + TM.at(st, d[0]) - it['_t0'], *d[1:]] for d in it['thay']]
        if 'den' in it:                          # lúc biến mất
            it['_t1'] = base + TM.at(st, it['den'])
        it['_box'] = box_of(it.get('o'))
        return it

    # ---------- dựng khung
    def scene_index(self, t):
        return max(j for j in range(len(self.starts)) if self.starts[j] <= t)

    def draw_scene(self, ctx, i, t):
        background(ctx)
        if self.chip: chip(ctx, self.chip)
        for it in self.scenes[i]:
            lt = t - it['_t0']
            if lt < 0: continue
            a = 1.0
            if '_t1' in it:
                if t > it['_t1'] + .35: continue
                a = 1 - clamp((t - it['_t1']) / .35)
            sp = dict(it); sp['_T'] = t; sp['_a'] = a
            prim(it['loai']).draw(ctx, sp, lt, it['_box'])
        if i == len(self.scenes) - 1:
            self.draw_timer(ctx, t)

    def draw_timer(self, ctx, t):
        kh = eo(prog(t, self.sil0 - .3, .3))
        if kh <= 0: return
        x, y = self.s.get('dong_ho', (1500, 540))
        hourglass(ctx, x, y, .95, clamp((t - self.sil0) / Q_SIL), t, kh)
        if self.sil0 <= t < self.sil1:
            n = 3 - int(clamp(t - self.sil0, 0, 2.999)); ph = (t - self.sil0) % 1.0; s = 1.25 - .25 * eo(ph * 3)
            ctx.save(); ctx.translate(x, y + 260); ctx.scale(s, s); text(ctx, str(n), 0, 30, 96, ACC, 1 - .4 * ph); ctx.restore()

    def frame(self, ctx, t):
        i = self.scene_index(t)
        self.draw_scene(ctx, i, t)
        if i < len(self.scenes) - 1 and t > self.starts[i + 1] - XF:
            k = (t - (self.starts[i + 1] - XF)) / XF
            ctx.push_group(); self.draw_scene(ctx, i + 1, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(clamp(k))
        if t < .35: src(ctx, BG, 1 - t / .35); ctx.paint()
        if t > self.END - .45: src(ctx, BG, clamp((t - (self.END - .45)) / .45)); ctx.paint()

    # ---------- phụ đề và mốc
    def subs(self):
        out = []
        for c, st in zip(self.s['canh'], self.tm['canh']):
            ws = st['tu']; raw = c['loi_doc'].split(); cur = []
            for r, w in zip(raw, ws):
                cur.append((r, w))
                if r.endswith(('.', '?', '!', ':')) or len(cur) >= 16:
                    out.append((cur[0][1]['t0'] + self.vo, cur[-1][1]['t1'] + self.vo, ' '.join(x[0] for x in cur))); cur = []
            if cur: out.append((cur[0][1]['t0'] + self.vo, cur[-1][1]['t1'] + self.vo, ' '.join(x[0] for x in cur)))
        return out

    def moc(self):
        m = [{'t': round(s, 2), 'nhip': c['nhip']} for s, c in zip(self.starts, self.s['canh'])]
        m.append({'t': round(self.sil0, 2), 'nhip': 'lang_3s'})
        return m
