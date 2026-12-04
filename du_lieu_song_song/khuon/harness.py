"""Harness nháp cho 7 khuôn (nhánh C2): script.json (trường `dung` mỗi cảnh, cùng định dạng ENGINE.md của lesson2)
→ video nháp CHƯA GIỌNG, mốc thời gian ước từ lời đọc.

  python3 harness.py <script.json> still t1 t2 …   # ảnh tĩnh
  python3 harness.py <script.json> sheet           # tờ 12 khung
  python3 harness.py <script.json> all             # video nháp + tờ 12 khung

Vật thể trong `dung`: {"loai": tên primitive trong /home/claude/lesson2/prims (C2) hoặc nv|chu|cau_hoi|hoi|dung_roi,
 "luc": giây | "@cụm từ" | "@cụm từ+0.4" | "het" | "dau", "den": (lúc biến mất), "o": tên ô | [x,y,w,h], các khoá luc_* khác}.
Ước mốc: 15 kí tự lời mỗi giây (như máy kiểm của skill), cụm "@…" nội suy theo vị trí kí tự.
"""
import sys, os, json, math, re, subprocess, copy, importlib, importlib.util, unicodedata
from multiprocessing import Pool
import cairo

sys.path.insert(0, '/home/claude/lesson2')                     # để nạp package prims (primitive C2)
spec_ = importlib.util.spec_from_file_location('lesson_goc', '/home/claude/lesson/lesson.py')
L = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(L)   # lesson.py gốc, chỉ đọc
from prims import _kit as K

W, H, FPS = 1920, 1080, 30
CPS = 15.0; XF = 0.22; GAP = 0.35; Q_SIL = 3.0; TAIL = 0.8; LEAD = 0.5
SLOTS = {
    'trai': (190, 190, 740, 720), 'phai': (850, 190, 740, 720), 'giua': (420, 170, 1000, 740),
    'giua_rong': (130, 170, 1460, 740), 'tren': (130, 100, 1460, 150), 'duoi': (130, 790, 1460, 150),
    'nv': (1500, 300, 400, 665), 'nv_trai': (60, 300, 400, 665),
    'tren_trai': (190, 190, 740, 330), 'duoi_trai': (190, 540, 740, 330),
    'tren_phai': (850, 190, 740, 330), 'duoi_phai': (850, 540, 740, 330),
    'hoi': (360, 300, 1000, 440), 'giua_t': (420, 150, 1000, 620), 'duoi_cao': (130, 760, 1460, 150),
    'chinh': (110, 250, 1340, 680), 'chinh_hep': (110, 250, 1100, 680),
}

def norm(s):
    s = unicodedata.normalize('NFC', s.lower()); return re.sub(r'[^\w\s]', ' ', s)

class Draft:
    def __init__(self, path):
        self.s = json.load(open(path, encoding='utf-8')); self.id = self.s['video_id']
        self.t0s, self.speech, self.dur = [], [], []
        t = LEAD
        for i, c in enumerate(self.s['canh']):
            sp = max(2.5, len(c['loi_doc']) / CPS)
            d = sp + 1.0 + (c.get('lang_s', 0) + .3 if c['nhip'] == 'cau_hoi' else 0)
            self.t0s.append(t); self.speech.append(sp); self.dur.append(d); t += d
        self.END = t + TAIL
        last = len(self.s['canh']) - 1
        self.sil0 = self.t0s[last] + self.speech[last] + .6; self.sil1 = self.sil0 + Q_SIL
        self.scenes = [[self.resolve(it, i) for it in c.get('dung', [])] for i, c in enumerate(self.s['canh'])]

    def at(self, i, v):
        """mốc (giây từ đầu cảnh i) của v."""
        if isinstance(v, (int, float)): return float(v)
        if v in (None, 'dau'): return 0.0
        if v == 'het': return self.speech[i]
        m = re.match(r'@(.+?)([+-][\d.]+)?$', v)
        if not m: raise ValueError(v)
        txt = norm(self.s['canh'][i]['loi_doc']); ph = norm(m.group(1)).strip()
        pos = txt.find(ph)
        if pos < 0: raise ValueError(f'cảnh {i + 1}: không thấy cụm "{m.group(1)}"')
        return self.speech[i] * pos / max(1, len(txt)) + float(m.group(2) or 0)

    def resolve(self, it, i):
        it = copy.deepcopy(it); base = self.t0s[i]
        it['_t0'] = base + self.at(i, it.get('luc', 0))
        for k in list(it):
            if k.startswith('luc_'): it[k] = base + self.at(i, it[k]) - it['_t0']
        if 'doi' in it: it['doi'] = [[base + self.at(i, d[0]) - it['_t0'], *d[1:]] for d in it['doi']]
        if 'den' in it: it['_t1'] = base + self.at(i, it['den'])
        o = it.get('o', 'giua'); it['_box'] = SLOTS[o] if isinstance(o, str) else tuple(o)
        return it

    def scene_index(self, t):
        return max(j for j in range(len(self.t0s)) if self.t0s[j] - (LEAD if j == 0 else 0) <= t)

    # ---------- vật thể dựng sẵn trong harness (khoá giống prims của C1)
    def builtin(self, ctx, it, lt, T, a):
        x, y, w, h = it['_box']; kind = it['loai']
        if kind == 'nv':
            pose, expr = it.get('tu_the', 'dung'), it.get('bieu_cam', 'vui')
            for d in it.get('doi', []):
                if lt >= d[0]: pose, expr = d[1] or pose, d[2] or expr
            L.char(ctx, it.get('ai', 'tun'), x + w / 2, it.get('chan', 965), it.get('co', 1.15), expr, pose, T,
                   it.get('seed', 1), a * K.eo(K.prog(lt, 0, .3)), flip=it.get('quay', True))
        elif kind == 'chu':
            s = it['s']; kieu = it.get('kieu', 'bang'); aa = a * K.clamp(K.back(K.prog(lt, 0, .45)) * 1.4)
            size = it.get('co', {'bang': 54, 'dung': 54, 'chot': 58, 'tron': 50, 'nho': 38, 'sai': 54}[kieu])
            while K.tw(ctx, s, size) > w - 110 and size > 26: size -= 2
            cx, cy = x + w / 2, y + h / 2
            if kieu in ('bang', 'dung', 'chot', 'sai'):
                fill = {'bang': K.WHITE, 'dung': K.OK_L, 'chot': K.OK_L, 'sai': K.WHITE}[kieu]
                ww = K.tw(ctx, s, size) + 96; hh = size * 1.9
                K.card(ctx, cx - ww / 2, cy - hh / 2, ww, hh, fill, K.HUH if kieu == 'sai' else K.INK, 5, size * .95, aa)
                K.text(ctx, s, cx, cy + size * .36, size, K.HUH if kieu == 'sai' else K.INK, aa)
            else:
                K.text(ctx, s, cx, cy + size * .36, size, K.INK2 if kieu == 'nho' else K.INK, aa)
        elif kind == 'cau_hoi':
            aa = a * K.clamp(K.back(K.prog(lt, 0, .5)) * 1.4)
            K.card(ctx, x, y, w, h, K.WHITE, K.INK, 6, 40, aa)
            K.text(ctx, 'Đố con', x + w / 2, y + 86, 50, K.INK2, aa)
            if it.get('s'):
                size = it.get('co', 96)
                while K.tw(ctx, it['s'], size) > w - 80 and size > 40: size -= 4
                K.ctext(ctx, it['s'], x + w / 2, y + h * .5 + 10, size, K.INK, aa)
            if it.get('chu'):
                size = it.get('co_chu', 48)
                while K.tw(ctx, it['chu'], size) > w - 80 and size > 28: size -= 2
                K.text(ctx, it['chu'], x + w / 2, y + h - 60, size, K.INK, aa)
        elif kind == 'hoi':
            L.qmark(ctx, it.get('x', x + w / 2), it.get('y', y + h / 2), it.get('co', 1.0), K.HUH, a * K.eo(K.prog(lt, 0, .3)), T)
        elif kind == 'dung_roi':
            K.check(ctx, it.get('x', x + w / 2), it.get('y', y + h / 2), it.get('co', 120), K.eo(K.prog(lt, 0, .5)), K.OK, a)
        else:
            return False
        return True

    def draw_scene(self, ctx, i, t):
        L.background(ctx)
        chipname = self.s.get('chip') or self.s.get('tieu_de_ngan')
        if chipname: L.chip(ctx, chipname)
        for it in self.scenes[i]:
            lt = t - it['_t0']
            if lt < 0: continue
            a = 1.0
            if '_t1' in it:
                if t > it['_t1'] + .35: continue
                a = 1 - K.clamp((t - it['_t1']) / .35)
            if not self.builtin(ctx, it, lt, t, a):
                sp = dict(it); sp['_T'] = t; sp['_a'] = a
                importlib.import_module('prims.' + it['loai']).draw(ctx, sp, lt, it['_box'])
        if i == len(self.scenes) - 1: self.timer(ctx, t)

    def timer(self, ctx, t):
        kh = K.eo(K.prog(t, self.sil0 - .3, .3))
        if kh <= 0: return
        x, y = self.s.get('dong_ho', (1500, 540))
        L.hourglass(ctx, x, y, .95, K.clamp((t - self.sil0) / Q_SIL), t, kh)
        if self.sil0 <= t < self.sil1:
            n = 3 - int(K.clamp(t - self.sil0, 0, 2.999)); ph = (t - self.sil0) % 1.0; s = 1.25 - .25 * K.eo(ph * 3)
            ctx.save(); ctx.translate(x, y + 260); ctx.scale(s, s); K.text(ctx, str(n), 0, 30, 96, K.ACC, 1 - .4 * ph); ctx.restore()

    def overlay(self, ctx, t, i):
        # nhãn nháp + lời đọc (để người duyệt theo dõi khi chưa có giọng)
        K.rrect(ctx, W - 64 - 330, 56, 330, 58, 29); K.src(ctx, K.HUH_L); ctx.fill()
        K.text(ctx, 'NHÁP · chưa có giọng', W - 64 - 165, 96, 28, K.INK)
        c = self.s['canh'][i]; t_in = t - self.t0s[i]
        if 0 <= t_in <= self.speech[i] + .6:
            s = c['loi_doc']; size = 27; maxw = W - 220
            words = s.split(); lines, cur = [], ''
            for wd in words:
                if K.tw(ctx, (cur + ' ' + wd).strip(), size, False) > maxw: lines.append(cur); cur = wd
                else: cur = (cur + ' ' + wd).strip()
            lines.append(cur)
            lines = lines[-3:]
            hh = 16 + 36 * len(lines)
            K.rrect(ctx, 110, H - 16 - hh, W - 220, hh, 16); K.src(ctx, K.INK, .72); ctx.fill()
            for j, ln in enumerate(lines): K.text(ctx, ln, W / 2, H - 16 - hh + 38 + 36 * j, size, K.WHITE, 1, 'c', False)

    def frame(self, ctx, t):
        i = self.scene_index(t)
        self.draw_scene(ctx, i, t)
        if i < len(self.scenes) - 1 and t > self.t0s[i + 1] - XF:
            k = (t - (self.t0s[i + 1] - XF)) / XF
            ctx.push_group(); self.draw_scene(ctx, i + 1, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(K.clamp(k))
        self.overlay(ctx, t, i)
        if t < .35: K.src(ctx, K.BG, 1 - t / .35); ctx.paint()
        if t > self.END - .45: K.src(ctx, K.BG, K.clamp((t - (self.END - .45)) / .45)); ctx.paint()

def surf(d, t):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); d.frame(c, t); return s

OUTDIR = '/home/claude/kc/par/khuon'

def _chunk(args):
    path, i, f0, f1, tmpdir = args
    d = Draft(path)
    tmp = os.path.join(tmpdir, f'scene{i:02d}.tmp.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-f', 'mp4', tmp], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        s = surf(d, f / FPS); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); assert p.wait() == 0
    os.replace(tmp, os.path.join(tmpdir, f'scene{i:02d}.mp4'))

def sheet(d, name):
    ts = [d.END * (i + .5) / 12 for i in range(12)]
    tw_, th_ = 480, 270; S = cairo.ImageSurface(cairo.FORMAT_RGB24, tw_ * 4, (th_ + 34) * 3); c = cairo.Context(S)
    c.set_source_rgb(1, 1, 1); c.paint()
    for k, t in enumerate(ts):
        r, q = divmod(k, 4); im = surf(d, t)
        c.save(); c.translate(q * tw_, r * (th_ + 34) + 34); c.scale(tw_ / W, th_ / H); c.set_source_surface(im, 0, 0); c.paint(); c.restore()
        K.text(c, f'{t:05.2f} s · cảnh {d.scene_index(t) + 1}', q * tw_ + 10, r * (th_ + 34) + 25, 20, K.INK, 1, 'l')
    S.write_to_png(name)

if __name__ == '__main__':
    path = sys.argv[1]; cmd = sys.argv[2]; d = Draft(path)
    stem = d.s.get('ten_tep') or d.id
    if cmd == 'still':
        for a in sys.argv[3:]: surf(d, float(a)).write_to_png(os.path.join('/tmp', f'{stem}_{float(a):05.2f}.png'))
    elif cmd == 'sheet':
        sheet(d, os.path.join(OUTDIR, f'{stem}_12khung.png'))
    elif cmd == 'all':
        tmpdir = os.path.join(OUTDIR, 'build', stem); os.makedirs(tmpdir, exist_ok=True)
        bounds = [0] + [int(round((d.t0s[j] - XF) * FPS)) for j in range(1, len(d.t0s))] + [int(math.ceil(d.END * FPS))]
        jobs = [(path, j, bounds[j], bounds[j + 1], tmpdir) for j in range(len(bounds) - 1)]
        with Pool(4) as pool: pool.map(_chunk, jobs)
        with open(os.path.join(tmpdir, 'list.txt'), 'w') as f:
            for j in range(len(jobs)): f.write(f"file 'scene{j:02d}.mp4'\n")
        out = os.path.join(OUTDIR, f'{stem}_nhap.mp4'); tmp = out[:-4] + '.tmp.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', os.path.join(tmpdir, 'list.txt'),
                        '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
                        '-shortest', tmp], check=True)
        os.replace(tmp, out)
        sheet(d, os.path.join(OUTDIR, f'{stem}_12khung.png'))
        print(out, round(d.END, 2), 's')
