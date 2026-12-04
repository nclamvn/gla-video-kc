"""Mốc thời gian theo từ. Ưu tiên timing/<id>.json do ElevenLabs sinh ("nguon": "elevenlabs");
chưa có thì ước từ lời đọc và ghi file "uoc_luong" cùng định dạng."""
import json, os, re, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
TDIR = os.path.join(HERE, 'timing')
RATE = 3.85           # tiếng mỗi giây, khớp video mẫu CONG_KHACMAU_L1 (giọng thật 29,2 s; sai lệch mốc cảnh < 0,6 s)
P_COMMA, P_STOP, P_SCENE = 0.0, 0.26, 0.32
VO = 0.6


def norm(s):
    s = unicodedata.normalize('NFC', s.lower())
    return re.sub(r'[^\w\s]', ' ', s).split()


def estimate(script):
    t = 0.0; canh = []
    for c in script['canh']:
        t0 = t; tu = []
        for raw in c['loi_doc'].split():
            core = raw.strip('.,:;!?…"“”()')
            n = max(1, len(norm(core)))       # "3/5" đọc thành chữ trong lời nên mỗi từ ~1 tiếng
            d = n / RATE
            tu.append({'w': core, 't0': round(t, 3), 't1': round(t + d, 3)})
            t += d
            if raw.endswith((',', ';')): t += P_COMMA
            elif raw.endswith(('.', ':', '?', '!', '…')): t += P_STOP
        canh.append({'id': c['id'], 't0': round(t0, 3), 't1': round(t, 3), 'tu': tu})
        t += P_SCENE
    return {'video_id': script['video_id'], 'nguon': 'uoc_luong', 'vo': VO, 'canh': canh,
            'giong_het': round(canh[-1]['t1'], 3)}


def load(script, write=True):
    os.makedirs(TDIR, exist_ok=True)
    p = os.path.join(TDIR, script['video_id'] + '.json')
    if os.path.exists(p):
        d = json.load(open(p, encoding='utf-8'))
        if d.get('nguon') == 'elevenlabs':
            return d
    d = estimate(script)
    if write:
        json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return d


def from_alignment(script, words, vo=VO):
    """words: [{'w','t0','t1'}] cả bài theo thứ tự (từ ElevenLabs). Chia về từng cảnh theo số từ của lời đọc."""
    out = []; i = 0
    for c in script['canh']:
        k = len(c['loi_doc'].split()); ws = words[i:i + k]; i += k
        out.append({'id': c['id'], 't0': ws[0]['t0'], 't1': ws[-1]['t1'], 'tu': ws})
    return {'video_id': script['video_id'], 'nguon': 'elevenlabs', 'vo': vo, 'canh': out, 'giong_het': out[-1]['t1']}


def at(scene_timing, spec):
    """Quy một mốc ('@cụm từ+0.3', số, 'het', 'dau') về giây tính từ đầu lời đọc của cảnh."""
    if spec is None or spec == 'dau': return 0.0
    if isinstance(spec, (int, float)): return float(spec)
    if spec == 'het': return scene_timing['t1'] - scene_timing['t0']
    m = re.match(r'^@(.*?)([+-]\d+(?:\.\d+)?)?$', spec)
    if not m: raise ValueError(f'mốc không hiểu: {spec}')
    phrase = norm(m.group(1)); off = float(m.group(2) or 0)
    words = [(norm(w['w']), w) for w in scene_timing['tu']]
    flat = []
    for toks, w in words:
        for tk in toks: flat.append((tk, w))
    for i in range(len(flat) - len(phrase) + 1):
        if [f[0] for f in flat[i:i + len(phrase)]] == phrase:
            return flat[i][1]['t0'] - scene_timing['t0'] + off
    raise ValueError(f'không tìm thấy cụm "{m.group(1)}" trong cảnh {scene_timing["id"]}')
