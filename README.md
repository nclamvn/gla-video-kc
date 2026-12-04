# GLA · Video Toán tiểu học theo đơn vị kiến thức (KC)

Dự án làm video Toán (sau đó Khoa học) lớp 1–5 cho "Đi Học Thời AI" (GLA). Mỗi KC có một video khái niệm (≤90 giây), các video lỗi hay gặp (30–60 giây), câu hỏi chẩn đoán và tệp mô tả cho AI dạy kèm.

Kho này giữ **mã nguồn và dữ liệu gốc (SOT)**. Video, âm thanh và gói gửi đối tác nằm trên Google Drive, thư mục "GLA · Video Toán theo KC".

## Cấu trúc
| Thư mục | Nội dung |
|---|---|
| `kc/` | Danh mục 283 KC (xlsx v2), `enrich/` (tiên quyết và 466 lỗi hay gặp, `kc_graph.json`), `skill/SKILL.md` (chuẩn viết kịch bản 7 khuôn), `m13/` (20 kịch bản mẫu chuỗi phân số lớp 4 và bảng duyệt) |
| `may_dung/` | Máy dựng video theo script.json: `engine.py`, `render2.py`, `build_all.py`, `timing.py`, `prims/` (hình vẽ cho 7 khuôn), `scripts/`, `timing/`. Đọc `ENGINE.md` |
| `nhan_vat/` | Bộ nhân vật đã chốt (v2b): `cast.json` (SOT), `chars3.py` (bộ vẽ chuẩn) |
| `du_lieu_song_song/` | `loi_nguon/` nguồn cho lỗi hay gặp · `thuat_ngu/` thuật ngữ 3 bộ sách và luật kiểm · `cau_hoi/` 849 câu chẩn đoán · `khoa_hoc/` nháp 152 KC Khoa học · `khuon/` kịch bản mẫu 6 khuôn · `phat_am/` thử phát âm · `ERRATA_kich_ban_mau.md` |
| `dashboard/` | Trang bảng tiến độ (artifact) và dữ liệu tĩnh |
| `goi_uyen/` | Trang "Đọc trước" của gói duyệt bộ mẫu |

## Chạy
```bash
cd may_dung
python3 build_all.py                      # dựng cả lô video từ scripts/
python3 render2.py <video_id> sheet       # tờ 12 khung để duyệt nhanh
python3 ../du_lieu_song_song/cau_hoi/check.py
```
Cần: Python 3, pycairo, ffmpeg, font Nunito. Giọng đọc ElevenLabs (eleven_v4, giọng Thảo) chạy riêng, mốc từ ghi vào `may_dung/timing/`.

## Quy ước
- Màu trẻ em: nền #FFF7EA, chữ #3D295C, nhấn #FF7A1F, đúng #1AB36B, chỗ sai tím #8E7CC3 (không dùng đỏ).
- Lỗi hay gặp và câu hỏi là **nháp AI, chờ giáo viên duyệt** cho tới khi bảng duyệt ghi khác.
- Không đưa video, âm thanh hay khoá API vào kho (xem `.gitignore`).
