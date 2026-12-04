"""Một lệnh dựng cả lô: python3 build_all.py [--chi ID ...] [--nhac] [--out DIR]
1) gắn bố cục (dung_phanso.py) vào bản sao kịch bản; 2) kiểm mốc và luật chữ; 3) dựng từng video (mỗi video 4 tiến trình)."""
import os, sys, glob, subprocess, argparse, time, json
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import dung_phanso
from engine import Video

ap = argparse.ArgumentParser(); ap.add_argument('--chi', nargs='*'); ap.add_argument('--bo', nargs='*', default=[])
ap.add_argument('--nhac', action='store_true'); ap.add_argument('--out', default='/home/claude/kc/par/nhap_khong_giong')
a = ap.parse_args()
dung_phanso.build()
ids = [os.path.basename(f)[:-12] for f in sorted(glob.glob('scripts/*.script.json'))]
if a.chi: ids = [i for i in ids if i in a.chi]
ids = [i for i in ids if i not in a.bo]
bad = 0
for i in ids:                               # kiểm trước khi dựng: mốc khớp lời đọc, luật ≤ 12 chữ
    try:
        v = Video(f'scripts/{i}.script.json')
        for w in v.warn: print('CẢNH BÁO', i, w); bad += 1
    except Exception as e:
        print('LỖI', i, e); bad += 1
if bad: sys.exit('Dừng: sửa các lỗi trên trước khi dựng.')
log = []
for i in ids:
    t0 = time.time()
    r = subprocess.run([sys.executable, 'render2.py', i, 'all', '--out', a.out] + (['--nhac'] if a.nhac else []), capture_output=True, text=True)
    if r.returncode: print('LỖI DỰNG', i, r.stderr[-800:]); continue
    out = r.stdout.strip().split('\n')[-1]
    log.append({'video_id': i, 'file': out.split()[0], 'thoi_luong_s': float(out.split()[1]), 'dung_mat_s': round(time.time() - t0, 1)})
    print(f"{i}: {out.split()[1]} s, dựng {time.time() - t0:.0f} s", flush=True)
json.dump(log, open(os.path.join(a.out, 'nhat_ky_dung.json'), 'w'), ensure_ascii=False, indent=1)
