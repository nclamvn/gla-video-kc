"""python3 render.py <module> stills t1 t2 ... | all
Dựng video bài học: khung → ffmpeg (4 tiến trình), ghép -c copy, trộn tiếng −16 LUFS, xuất srt + mốc."""
import sys, os, subprocess, importlib, json, math
from multiprocessing import Pool
import cairo
import lesson as L

mod = importlib.import_module(sys.argv[1]); cmd = sys.argv[2]
NAME = mod.__name__[2:]
OUT = os.path.join('build', NAME); os.makedirs(OUT, exist_ok=True)

def surf(t):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, L.W, L.H); c = cairo.Context(s); mod.frame(c, t); return s

def chunk(args):
    i, f0, f1 = args
    tmp = os.path.join(OUT, f'part{i:02d}.tmp.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{L.W}x{L.H}', '-r', str(L.FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-f', 'mp4', tmp], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        s = surf(f / L.FPS); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); assert p.wait() == 0
    os.replace(tmp, os.path.join(OUT, f'part{i:02d}.mp4'))

def srt_time(x):
    ms = int(round(x * 1000)); return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'

if cmd == 'stills':
    for a in sys.argv[3:]:
        surf(float(a)).write_to_png(os.path.join(OUT, f'still_{float(a):05.2f}.png'))
elif cmd in ('all', 'mix'):
  if cmd == 'all':
    N = int(math.ceil(mod.END * L.FPS)); K = 8; step = math.ceil(N / K)
    with Pool(4) as pool: pool.map(chunk, [(i, i * step, min(N, (i + 1) * step)) for i in range(K)])
    with open(os.path.join(OUT, 'list.txt'), 'w') as f:
        for i in range(K): f.write(f"file 'part{i:02d}.mp4'\n")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', os.path.join(OUT, 'list.txt'), '-c', 'copy', os.path.join(OUT, 'video.mp4')], check=True)
  if True:
    v = os.path.join(OUT, 'video.mp4')
    # tiếng: giọng lệch VO, nhạc nền nhỏ và hạ dưới giọng, chuẩn hoá −16 LUFS
    final = os.path.join('build', NAME + '.mp4')
    vo_ms = int(mod.VO * 1000)
    fc = (f"[1:a]adelay={vo_ms}|{vo_ms},apad,asplit=2[vo1][vo2];"
          f"[2:a]volume=0.10,aloop=loop=-1:size=2e9,atrim=0:{mod.END:.2f},afade=t=out:st={mod.END - 1.2:.2f}:d=1.2[m];"
          f"[m][vo1]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];"
          f"[vo2][md]amix=inputs=2:duration=first:normalize=0,atrim=0:{mod.END:.2f},loudnorm=I=-16:TP=-1.5:LRA=11[a]")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', v, '-i', mod.AUDIO, '-i', '/home/claude/poc/audio/music.mp3',
                    '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', final], check=True)
    with open(os.path.join('build', NAME + '.srt'), 'w', encoding='utf-8') as f:
        for i, (a, b, s) in enumerate(mod.SUBS, 1):
            f.write(f'{i}\n{srt_time(a + mod.VO)} --> {srt_time(b + mod.VO)}\n{s}\n\n')
    json.dump({'thoi_luong_s': round(mod.END, 2), 'moc': [{'t': round(t, 2), 'nhip': n} for t, n in mod.MOC]},
              open(os.path.join('build', NAME + '.moc.json'), 'w'), ensure_ascii=False, indent=1)
    print(final)
