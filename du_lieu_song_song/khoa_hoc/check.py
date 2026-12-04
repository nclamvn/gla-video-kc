"""Kiểm SOT kc_khoa_hoc.json. Lỗi → thoát mã 1. In thống kê."""
import json, os, re, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "kc_khoa_hoc.json"), encoding="utf-8"))
kcs = d["kc"]; by = {k["ma"]: k for k in kcs}
err = []

# 1. mã duy nhất, đúng dạng, lớp khớp mã
cnt = Counter(k["ma"] for k in kcs)
err += [f"Mã trùng: {m}" for m, n in cnt.items() if n > 1]
for k in kcs:
    m = re.fullmatch(r"(TX|KH)_0([1-5])_[A-Z0-9_]+", k["ma"])
    if not m: err.append(f"Mã sai dạng: {k['ma']}"); continue
    if int(m.group(2)) != k["lop"]: err.append(f"Lớp không khớp mã: {k['ma']}")
    if (m.group(1) == "TX") != (k["lop"] <= 3): err.append(f"Môn không khớp lớp: {k['ma']}")

# 2. trường bắt buộc
for k in kcs:
    for f in ("ten", "yccd", "khuon", "chu_de"):
        if not k.get(f): err.append(f"{k['ma']}: thiếu {f}")
    if k["khuon"] not in d["khuon"]: err.append(f"{k['ma']}: khuôn lạ {k['khuon']}")
    if not k["nguon"]: err.append(f"{k['ma']}: thiếu nguồn")
    for s in k["nguon"]:
        if s not in d["nguon"]: err.append(f"{k['ma']}: nguồn lạ {s}")
    if len(k["quan_niem_sai"]) > 3: err.append(f"{k['ma']}: quá 3 quan niệm sai")
    for q in k["quan_niem_sai"]:
        if not q["noi_dung"]: err.append(f"{k['ma']}: quan niệm sai rỗng")
        for s in q["nguon"]:
            if s not in d["nguon"]: err.append(f"{k['ma']}: nguồn quan niệm sai lạ {s}")
    if k["lop"] >= 4 and not k.get("bai_sach_kntt"): err.append(f"{k['ma']}: thiếu bài sách KNTT")

# 3. tiên quyết: tồn tại, không từ lớp cao hơn, không tự trỏ, không vòng
for k in kcs:
    for p in k["tien_quyet"]:
        if p not in by: err.append(f"{k['ma']}: tiên quyết không tồn tại {p}"); continue
        if p == k["ma"]: err.append(f"{k['ma']}: tự trỏ")
        if by[p]["lop"] > k["lop"]: err.append(f"{k['ma']}: tiên quyết từ lớp cao hơn {p}")
color = {}
def dfs(u, path):
    color[u] = 1
    for v in by[u]["tien_quyet"]:
        if v not in by: continue
        if color.get(v) == 1: err.append("Vòng tiên quyết: " + " → ".join(path + [v])); continue
        if not color.get(v): dfs(v, path + [v])
    color[u] = 2
for k in kcs:
    if not color.get(k["ma"]): dfs(k["ma"], [k["ma"]])

# 4. quan niệm sai trùng nguyên văn trong cùng lớp
seen = defaultdict(list)
for k in kcs:
    for q in k["quan_niem_sai"]: seen[(k["lop"], q["noi_dung"].lower())].append(k["ma"])
for (l, t), ms in seen.items():
    if len(ms) > 1: err.append(f"Quan niệm sai lặp trong lớp {l}: '{t}' ở {ms}")

# thống kê
out = []
P = out.append
P(f"Số KC: {len(kcs)}")
qn = sum(len(k["quan_niem_sai"]) for k in kcs)
qn_src = sum(1 for k in kcs for q in k["quan_niem_sai"] if q["nguon"])
qn_doc = sum(1 for k in kcs for q in k["quan_niem_sai"] if any(d["nguon"][s]["muc_do"] == "đã đọc" for s in q["nguon"]))
P(f"Quan niệm sai: {qn} (có nguồn: {qn_src}, trong đó nguồn đã đọc: {qn_doc}; nháp AI chưa có nguồn: {qn - qn_src})")
P(f"Video ước tính: {len(kcs)} khái niệm + {qn} lỗi = {len(kcs) + qn}")
P("")
P("Theo lớp: KC | quan niệm sai | video")
for l in range(1, 6):
    ks = [k for k in kcs if k["lop"] == l]; q = sum(len(k["quan_niem_sai"]) for k in ks)
    P(f"  Lớp {l} ({ks[0]['mon'] if ks else ''}): {len(ks)} | {q} | {len(ks) + q}")
P("")
P("Theo chủ đề (lớp: số KC):")
cd = defaultdict(Counter)
for k in kcs: cd[k["chu_de"]][k["lop"]] += 1
for c, v in cd.items(): P(f"  {c}: " + ", ".join(f"L{l}={n}" for l, n in sorted(v.items())) + f"  (cộng {sum(v.values())})")
P("")
P("Theo khuôn:")
kh = Counter(k["khuon"] for k in kcs)
for c in d["khuon"]: P(f"  {c} · {d['khuon'][c]['ten']}: {kh[c]}")
P("")
P("KC có cờ: " + "; ".join(f"{k['ma']} ({', '.join(k['co'])})" for k in kcs if k["co"]))
P("")
P("Lỗi kiểm: " + ("0" if not err else str(len(err))))
for e in err: P("  - " + e)
txt = "\n".join(out)
print(txt)
open(os.path.join(HERE, "ket_qua_kiem.txt"), "w", encoding="utf-8").write(txt + "\n")
sys.exit(1 if err else 0)
