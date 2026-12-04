# Máy dựng theo kịch bản (lesson2)

Một video = `script.json` (kịch bản đã duyệt) + trường `dung` của từng cảnh (bố cục máy đọc) + `timing/<video_id>.json` (mốc thời gian). Không có code riêng cho từng video.

```
python3 build_all.py                 # dựng cả lô trong scripts/
python3 render2.py <video_id> [still t... | sheet | all]
```

## 1. Luồng dữ liệu

1. `scripts/<video_id>.script.json`: bản sao kịch bản từ `/home/claude/kc/m13/out`. Mỗi cảnh có thêm `dung` (danh sách vật thể). Thiếu `dung` thì máy tự suy từ `nhip`, `chu`, `vat` (`auto.py`).
2. `timing.py`: nếu có `timing/<video_id>.json` với `"nguon": "elevenlabs"` thì dùng mốc từ thật. Nếu chưa có, ước mốc từ lời đọc (3,85 tiếng/giây, hiệu chỉnh theo giọng thật của video mẫu; nghỉ 0,26 s sau dấu chấm, hai chấm, chấm hỏi; 0,32 s giữa hai cảnh; dấu phẩy đã nằm trong tốc độ đọc) và ghi ra `timing/<video_id>.json` với `"nguon": "uoc_luong"`. Định dạng giống hệt, nên thay bằng mốc thật không phải đổi code.
3. `engine.py`: dựng hàm `frame(ctx, t)` cho cả video, cắt cảnh theo mốc, mờ chéo 0,22 s, cảnh câu hỏi có đồng hồ cát và đếm 3-2-1 trong 3 giây im lặng sau lời đọc.
4. `render2.py`: khung → ffmpeg (libx264 veryfast crf18, 1920x1080, 30 fps) theo từng cảnh, ghép `-c copy`; có giọng thì trộn tiếng, không có thì để im lặng (hoặc nhạc nền với `--nhac`).

### Định dạng timing

```json
{"video_id": "...", "nguon": "uoc_luong | elevenlabs", "vo": 0.6,
 "canh": [{"id": 1, "t0": 0.0, "t1": 5.1,
           "tu": [{"w": "Tũn", "t0": 0.0, "t1": 0.28}, ...]}],
 "giong_het": 29.2}
```
Mốc tính từ lúc giọng bắt đầu; `vo` là độ trễ của giọng so với đầu video.

## 2. Vật thể trong `dung`

Mỗi phần tử là một dict, bắt buộc có `loai` (tên primitive) và `luc` (lúc xuất hiện). Các khoá còn lại do primitive tự đọc.

**Mốc thời gian** (`luc` và mọi khoá bắt đầu bằng `luc_`):
- số: giây tính từ đầu lời đọc của cảnh;
- `"@cụm từ"`: lúc giọng đọc tới cụm từ đó trong lời đọc của cảnh (khớp chữ thường, bỏ dấu câu);
- `"@cụm từ+0.4"`: lệch thêm 0,4 s;
- `"het"`: lúc hết lời đọc của cảnh; `"dau"`: 0.

**Vị trí**: `o` là tên ô dựng sẵn (`trai`, `phai`, `giua`, `tren`, `duoi`, `giua_rong`, `nv`) hoặc `[x, y, w, h]` tính theo điểm ảnh của khung 1920x1080. Vùng an toàn: cách mép 64 px ngang, 56 px dọc; mặt bàn bắt đầu ở y = 960.

## 3. Giao diện primitive (nhánh C2 cắm thêm ở đây)

Mỗi primitive là một module `prims/<ten>.py`:

```python
def draw(ctx, spec, t, box):
    """ctx: cairo.Context của khung 1920x1080.
    spec: dict của vật thể, mọi khoá luc_* đã quy về giây TƯƠNG ĐỐI với lúc vật thể xuất hiện
          (ví dụ spec['luc_cat'] = 1.8 nghĩa là 1,8 s sau khi vật xuất hiện).
          Engine thêm: spec['_T'] (giây toàn video, dùng cho chuyển động lặp như nhịp thở),
          spec['_a'] (độ mờ 0..1 khi cảnh mờ chéo).
    t: giây kể từ lúc vật thể xuất hiện; engine chỉ gọi khi t >= 0.
    box: (x, y, w, h) ô vẽ đã quy ra điểm ảnh."""
```
Tuỳ chọn: `WORDS(spec) -> int` trả số chữ vật thể hiện trên hình, để máy kiểm luật tối đa 12 chữ. Thiếu hàm này thì tính 0.

Quy tắc cho primitive:
- Chỉ dùng hàm và màu trong `lesson.py`: BG, INK, INK2, ACC, ACC_L, OK, OK_L, HUH (tím nhạt cho chỗ sai, không bao giờ dùng đỏ), CAKE, WHITE; chữ Nunito qua `text()`, `frac()`, `eq()`.
- Hiện dần bằng `eo(prog(t, 0, .45))` hoặc `back(...)`; không nhấp nháy.
- Không vẽ ra ngoài `box` quá 10% và không vẽ ngoài vùng an toàn.
- Nunito không có các ký tự → ≠ ≤ ≥: vẽ mũi tên bằng đường nét (xem `prims/eq.py`, token `->`).
- Hàm phải thuần (không lưu trạng thái giữa các khung), vì khung được dựng song song ở nhiều tiến trình.

Đăng ký: chỉ cần đặt file vào `prims/`; engine nạp theo tên `loai`.

## 4. Primitive có sẵn (khuôn phân số)

| loai | khoá chính |
|---|---|
| `banh` | `n` số phần, `to` số phần tô, `to2` số phần tô màu thứ hai, `mau` (`cam`/`xanh`/`tim`), `nhan` ("3/8" hiện phía trên), `cat` (chia mỗi phần thành k phần nhỏ, kèm `luc_cat`), `dem` (đánh số 1..n), `nua` (vạch nửa bánh), `lech` (bánh cắt to nhỏ khác nhau) |
| `thanh` | thanh kẹo ngang: như `banh`; thêm `dai` (tỉ lệ độ dài 0..1, để so hai thanh) |
| `chai` | chai có `vach` vạch, `muc` mực nước, `muc2` + `luc_muc2` để mực nước đổi |
| `vuon` | vườn nhìn từ trên: `n` luống, `to` luống tô, `cat` |
| `bt` | biểu thức: `s` ("1/2 + 1/4 = 2/6 ?"), `co` cỡ chữ, `hien` (`ca` hoặc `lan_luot`, kèm `luc_het`), `sai` (vế cuối tô tím), `cung` (`"tu_mau:+"` vẽ mũi tên cong ở tử và mẫu giữa hai phân số đầu), `nhan` (`"x2"` / `":3"` vẽ nhãn trên và dưới mũi tên giữa hai phân số), `the` (có thẻ nền) |
| `chu` | dòng chữ: `s`, `co`, `kieu` (`bang` thẻ trắng, `dung` thẻ xanh, `chot` thẻ xanh nhạt lớn, `tron` chữ trơn, `nho` chữ phụ) |
| `buoc` | thẻ tóm tắt các bước: `cac_buoc` ["quy đồng", "cộng tử, giữ mẫu"] |
| `nv` | nhân vật: `ai` (mai/tun/ba/lan), `tu_the`, `bieu_cam`, `doi` [[luc, tu_the, bieu_cam], ...], `quay` (nhìn sang trái), `co` |
| `hoi` | dấu hỏi tím, `x`, `y`, `co` |
| `dung_roi` | dấu tick xanh |
| `dong` | đường dóng dọc nét đứt giữa hai vật: `x`, `y0`, `y1`, `mau` |
| `cau_hoi` | thẻ "Đố con" + biểu thức `s` hoặc chữ `chu`; engine tự thêm đồng hồ cát và đếm 3-2-1 trong 3 giây im lặng |

### Khoá bổ sung của `bt` (thêm khi dựng 20 video mẫu)
`luc_kq` (vế sau dấu = / > / < / -> hiện lúc này; mũi tên ×2, :3 không bao giờ hiện trước phân số đích), `thay` [[luc, "biểu thức mới", {tuỳ chọn riêng}]] (bản cũ mờ hẳn rồi bản mới mới hiện; mũi tên của bản cũ bị bỏ), `nm` (`tu`: tô cam tử số, làm mờ mẫu số; `tu_cam`: chỉ tô cam tử số), `tim` [chỉ số token tô tím], `xanh`, `cam`, `khoanh_mau` + `luc_khoanh` (khoanh các mẫu số), `hoi_tim`, `luc_nhan0`, `luc_nhan1`.

### Primitive thêm: `ps` (một phân số lớn: viết từng phần, nhãn tử số và mẫu số, đọc từ trên xuống), `vuong` (bánh chưng vuông, tô theo cột từ trái).

## 5. Đo đạc
- Ước thời gian khớp giọng thật của video mẫu: mốc cảnh lệch dưới 0,6 s, tổng 29,3 s so với 29,2 s.
- Máy 2 nhân: mỗi video 30–85 s dựng; 19 video khoảng 18 phút.
- `timing/TH_04_SO_PS_CONG_KHACMAU__L1.json` là ví dụ mốc từ giọng thật (`nguon: elevenlabs`, căn theo mốc câu). Có mốc từ ElevenLabs thì gọi `timing.from_alignment(script, words)` rồi `render2.py <id> all --audio <mp3>`.
