"""python3 render2.py <video_id> [all | sheet | still t1 t2 ...] [--out DIR] [--nhac] [--audio file.mp3]
Mỗi cảnh một file mp4 (dựng song song), ghép -c copy, rồi thêm tiếng bằng -c:v copy."""
import sys, os, subprocess, json, math, argparse
from multiprocessing import Pool
import cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
import lesson as L
from engine import Video

MUSIC = '/home/claude/poc/audio/music.mp3'
_V = None

def V(vid):
    global _V
    if _V is None or _V.id != vid: _V = Video(os.path.join(HERE, 'scripts', vid + '.script.json'))
    return _V

def surf(v, t):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, L.W, L.H); c = cairo.Context(s); v.frame(c, t); return s

def scene_file(args):
    vid, i, f0, f1, tmpdir = args
    v = V(vid)
    out = os.path.join(tmpdir, f'canh{i:02d}.mp4'); tmp = os.path.join(tmpdir, f'canh{i:02d}.tmp.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{L.W}x{L.H}', '-r', str(L.FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-f', 'mp4', tmp], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        s = surf(v, f / L.FPS); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); assert p.wait() == 0
    os.replace(tmp, out); return out

def srt_time(x):
    ms = int(round(x * 1000)); return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'

def sheet_times(v, n=12):
    """Mỗi cảnh ít nhất một khung, chụp lúc vật thể đã hiện (70% cảnh); phần còn lại chia theo độ dài cảnh."""
    ends = v.starts[1:] + [v.END]; lens = [e - s for s, e in zip(v.starts, ends)]
    k = [1] * len(lens); rest = n - len(lens)
    while rest > 0:
        j = max(range(len(lens)), key=lambda j: lens[j] / (k[j] + 1)); k[j] += 1; rest -= 1
    ts = []
    for s, e, kk in zip(v.starts, ends, k):
        for q in range(kk):
            ts.append(s + (e - s) * (0.35 + 0.6 * (q + 1) / (kk + 1)) if kk > 1 else s + (e - s) * .75)
    ts[-1] = min(ts[-1], v.END - .5)
    return ts[:n]

def contact(v, path):
    from PIL import Image, ImageDraw, ImageFont
    ts = sheet_times(v); tw_, th_ = 640, 360
    img = Image.new('RGB', (tw_ * 4, (th_ + 34) * 3), (255, 255, 255)); d = ImageDraw.Draw(img)
    try: fnt = ImageFont.truetype('/root/.fonts/Nunito.ttf', 24)
    except Exception: fnt = None
    for j, t in enumerate(ts):
        s = surf(v, t); im = Image.frombuffer('RGBA', (L.W, L.H), bytes(s.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((tw_, th_))
        x, y = (j % 4) * tw_, (j // 4) * (th_ + 34)
        img.paste(im, (x, y + 34)); d.text((x + 8, y + 4), f'{t:5.2f}s · cảnh {v.scene_index(t) + 1}', fill=(61, 41, 92), font=fnt)
    img.save(path)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('vid'); ap.add_argument('cmd', nargs='?', default='all'); ap.add_argument('ts', nargs='*')
    ap.add_argument('--out', default='/home/claude/kc/par/nhap_khong_giong'); ap.add_argument('--nhac', action='store_true'); ap.add_argument('--audio')
    a = ap.parse_args(); v = V(a.vid); os.makedirs(a.out, exist_ok=True)
    for w in v.warn: print('CẢNH BÁO', a.vid, w)
    if a.cmd == 'still':
        for t in a.ts: surf(v, float(t)).write_to_png(os.path.join(HERE, 'build', f'{a.vid}_{float(t):05.2f}.png'))
        return
    if a.cmd == 'sheet':
        contact(v, os.path.join(a.out, a.vid + '_12khung.png')); return
    tmpdir = os.path.join(HERE, 'build', a.vid); os.makedirs(tmpdir, exist_ok=True)
    edges = v.starts + [v.END]; fr = [int(round(e * L.FPS)) for e in edges]
    jobs = [(a.vid, i, fr[i], fr[i + 1], tmpdir) for i in range(len(v.starts))]
    with Pool(4) as pool: files = pool.map(scene_file, jobs)
    lst = os.path.join(tmpdir, 'list.txt')
    open(lst, 'w').write(''.join(f"file '{os.path.basename(f)}'\n" for f in files))
    silent = os.path.join(tmpdir, 'video.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', silent], check=True)
    final = os.path.join(a.out, a.vid + ('' if a.audio else '__nhap') + '.mp4'); tmpf = final[:-4] + '.tmp.mp4'
    if a.audio:
        vo = int(v.vo * 1000)
        fc = (f"[1:a]adelay={vo}|{vo},apad,asplit=2[vo1][vo2];[2:a]volume=0.10,aloop=loop=-1:size=2e9,atrim=0:{v.END:.2f},afade=t=out:st={v.END - 1.2:.2f}:d=1.2[m];"
              f"[m][vo1]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];[vo2][md]amix=inputs=2:duration=first:normalize=0,atrim=0:{v.END:.2f},loudnorm=I=-16:TP=-1.5:LRA=11[a]")
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', silent, '-i', a.audio, '-i', MUSIC, '-filter_complex', fc, '-map', '0:v', '-map', '[a]']
    elif a.nhac:
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', silent, '-i', MUSIC, '-filter_complex',
               f'[1:a]volume=0.12,aloop=loop=-1:size=2e9,atrim=0:{v.END:.2f},afade=t=out:st={v.END - 1.2:.2f}:d=1.2[a]', '-map', '0:v', '-map', '[a]']
    else:
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', silent, '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v', '-map', '1:a', '-shortest']
    subprocess.run(cmd + ['-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-f', 'mp4', tmpf], check=True); os.replace(tmpf, final)
    with open(final[:-4] + '.srt', 'w', encoding='utf-8') as f:
        for i, (x, y, s) in enumerate(v.subs(), 1): f.write(f'{i}\n{srt_time(x)} --> {srt_time(y)}\n{s}\n\n')
    json.dump({'video_id': v.id, 'thoi_luong_s': round(v.END, 2), 'nguon_moc': v.tm['nguon'], 'moc': v.moc()},
              open(final[:-4] + '.moc.json', 'w'), ensure_ascii=False, indent=1)
    contact(v, os.path.join(a.out, a.vid + '_12khung.png'))
    print(final, round(v.END, 2))

if __name__ == '__main__':
    main()
