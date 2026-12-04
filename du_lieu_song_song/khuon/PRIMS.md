# Bộ hình vẽ cho 6 khuôn còn lại (nhánh C2)

Mã nguồn: `/home/claude/lesson2/prims/`, mỗi primitive một tệp, đúng giao diện `draw(ctx, spec, t, box)` trong `lesson2/ENGINE.md`. Bỏ tệp vào `prims/` là engine tự nạp theo `loai`.

## Quy ước chung (`_kit.py`)
- **Độ mờ:** đọc từ `spec['_a']`, do engine truyền khi mờ chéo.
- **Mốc thời gian:**
  - Khoá `luc_<tên>` (engine đổi "@cụm từ" thành số giây tính từ lúc vật xuất hiện) được ưu tiên.
  - Sau đó đến `spec[<tên>]['at']`, rồi `spec[<tên>]` nếu là số.
  - Phép tính nhiều bước dùng `luc_b1`, `luc_b2`, … hoặc `luc_dau` + `buoc_s`.
- **Không đặt khoá trùng khoá engine dành riêng:** `luc`, `o`, `doi`, `den`, `thay`. Vì vậy khối đổi hàng dùng `doi_hang`, bảng nhân dùng `tu_so` / `den_so`.
- **Mốc lồng trong danh sách** (`hops`, `marks`, `shapes[i].at`) là giây tương đối, engine không quy đổi. Với hình, `luc_s1`, `luc_s2`, … đặt mốc từng shape; `luc_eke`, `luc_eke1`, … đặt lúc đưa ê ke vào.
- **Màu:** INK, ACC, OK, HUH (tím nhạt cho chỗ sai, không dùng đỏ), BG, kèm BLUE, YEL và hồng cho cột, khối, nhóm cần nhiều màu.
  - Đây là chỗ lệch so với quy tắc "chỉ màu trong lesson.py" của ENGINE.md.
- Chữ dùng Nunito. Hàm thuần, không lưu trạng thái giữa các khung.

## Danh mục

| loai | Khuôn | Khoá chính |
|---|---|---|
| `tia_so` | khái niệm số, bảng nhân | `start`, `end`, `step`, `label_every`, `marks[{v, col, label, at}]`, `hops[{from, to, label, at}]`, `hide_labels`, `q`, `luc_ve` |
| `que_tinh` | khái niệm số | `bo`, `le`, `luc_buoc` (10 que lẻ dồn lại buộc thành bó), `label` ("x chục / y đơn vị"), `luc_dem` (đếm 10, 20, …), `wrong_bo` (bó bị đếm là 1, tô tím), `co` |
| `khoi_dv` | khái niệm số, quy trình tính | `tram`, `chuc`, `dv`, `them{tram, chuc, dv}` + `luc_them` (số hạng thứ hai, màu hồng), `doi_hang{tu: "dv"}` + `luc_doi_hang` (10 khối bay sang thành 1 thanh), `highlight`, `cols`, `doi_label` |
| `bang_gtcs` | khái niệm số | `rows` (["456"] hoặc [[4, 5, 6]]; "?" để hỏi), `cols`, `at` (mốc từng ô), `highlight` (cột), `wrong[[hàng, cột]]` |
| `dat_tinh` | quy trình tính | `a`, `b`, `op` (+ hoặc −), `luc_b1…` (mỗi cột một bước, từ hàng đơn vị), `notes` (câu nhẩm bên phải), `luc_check`, `wrong` (`quen_nho`, `viet_ca_hai`, `lech_hang`, tô tím); `result(spec)` trả kết quả, kể cả kết quả của lỗi |
| `chia_cot` | quy trình tính | `a`, `b` (số chia 1 chữ số), cách viết chia cột của sách Việt Nam, `notes`; `result(spec)` |
| `thuoc` | đo lường | `cm`, `mm`, `vat{dai, kieu: but_chi/thanh/la}` + `luc_vat`, `luc_doc` (nhãn số đo), `wrong_tu` (vật đặt từ vạch 1, tô tím) |
| `dong_ho` | đo lường | `h`, `m`, `tu{h, m, dur}` + `luc_tu` (kim chạy, kim giờ chạy theo), `phut_ring` (5, 10, … 55), `quat` (tô quạt từ số 12), `hl` (phut hoặc gio), `label` + `luc_label`; `angles(h, m)` |
| `can` | đo lường | `kieu` (dia hoặc dong_ho); cân đĩa: `trai`/`phai` [{ten, kg, kieu: qua/qua_can}] + `luc_nghieng`, bên nặng hạ xuống; cân đồng hồ: `kg`, `max_kg`, `vat`, `luc_kim` |
| `lich` | đo lường | `thang`, `nam` (thứ của ngày do module calendar tính, tuần bắt đầu thứ Hai), `hl`, `hl_ok`, `hl_col`, `dem{tu, den}` + `luc_dem` |
| `tien` | đo lường | `to` [1000, 2000, …], `hl`, `tong`. Tờ tiền vẽ cách điệu (mệnh giá, chữ "đồng", màu gợi ý), không chép mẫu tiền thật |
| `o_vuong` | đo lường, hình học | `cot`, `hang`, `chu_nhat[c0, r0, so_cot, so_hang]` hoặc `hinh[[c, r]]`, `dem` + `luc_dem` (đánh số từng ô), `don_vi` ("cm²"), `luc_ket_qua` |
| `hinh` | hình học | `shapes[{kind: diem/doan/goc/tam_giac/tu_giac/tron/hop/lap_phuong, …}]`, toạ độ (u, v) trong ô vuông giữa box. `goc`: `dinh`, `deg`, `rot`, `l1`, `l2`, `mark` (auto/cung/vuong), `labels`, `eke{}` (khít thì có dấu tích xanh, hở thì tô tím phần hở). Đa giác tự đánh dấu góc 90° (tính bằng tích vô hướng); hình hộp vẽ xiên, cạnh khuất nét đứt. `angle_at()` |
| `thong_ke` | thống kê | `kieu: kiem_dem` (rows[{ten, so, icon}], nhóm 5 vạch có vạch chéo), `kieu: tranh` (rows, icon, moi_hinh), `kieu: cot` (cats, vals, buoc, ymax, hl, ten_truc_y, don_vi, `doc{i}` + `luc_doc` kẻ vạch dóng; `sai: true` minh hoạ lỗi đọc mỗi vạch là 1). `bar_geom()`, `bar_h()` |
| `bang_nhan` | ghi nhớ bảng | `kieu: the` (n, tu_so, den_so, phep × hoặc :, `lat{step_s}` + `luc_lat` lật thẻ, `an`, `hl`, `sai{thừa số: kết quả sai}`, hai_cot); `kieu: nhom` (so_nhom, moi_nhom, icon: cham/tay/tao/sao/hoa/bong, dem, step_s, luc_ve) |
| `so_do_doan` | giải toán | mặc định tổng–hiệu: `lon`, `be` (độ dài tỉ lệ đúng), `ten`, `tong` + `luc_tong`, `hieu` + `luc_hieu`, `nhan_tong`, `nhan_hieu`, `bot_hieu{}` + `luc_bot_hieu` (phần hơn mờ đi, còn hai đoạn bằng nhau), `them_hieu`, `nhan_be`; `kieu: tom_tat` (`dong` [...], dòng có "?" tô cam); `kieu: phan` (đoạn chia phần bằng nhau, cho bài rút về đơn vị và gấp mấy lần). `doan_px()` |

Biểu tượng nhỏ trong `_kit.icon()`: tao, sao, hoa, bong, cham, tay.

## Kiểm tra
- `test_hinh_hoc.py` kiểm tự động, hiện sạch:
  - tia số và thước chia đều;
  - góc kim đồng hồ ở 5 thời điểm;
  - góc vuông và góc 55–120° ở 7 hướng xoay;
  - hình chữ nhật đủ 4 góc vuông, hệ toạ độ hình không méo;
  - cột tỉ lệ số liệu (10 bạn đúng 5 vạch khi mỗi vạch 2 bạn);
  - 400 phép cộng, trừ và 300 phép chia đúng, kết quả của hai lỗi đúng, các cột đặt tính cách đều;
  - lịch đúng thứ;
  - sơ đồ đoạn thẳng tỉ lệ đúng.
- Cố ý làm sai công thức kim giờ và chiều cao cột thì test báo lỗi (thoát mã 1).
- `gallery.png`: tờ trưng bày 24 cách dùng primitive (`python3 gallery.py`).

## 7 video nháp (harness riêng, chưa có giọng)
`harness.py` đọc đúng định dạng `dung` của ENGINE.md (`loai`, `luc`, `luc_*`, `o`, `den`, nhân vật `nv`, `chu`, `cau_hoi`). Mốc thời gian ước theo 15 kí tự lời mỗi giây. Lời đọc hiện thành dải chữ dưới khung, có nhãn "NHÁP · chưa có giọng".

| Khuôn | KC | Video |
|---|---|---|
| khai_niem_so | TH_01_SO_CHUC_DONVI (chục và đơn vị) | khai_niem_so_nhap.mp4, 45 s |
| quy_trinh_tinh | TH_02_SO_CONG1000_CN (cộng có nhớ trong phạm vi 1000) | quy_trinh_tinh_nhap.mp4, 52 s |
| do_luong | TH_02_HH_DL_DOCGIO_KIM (kim phút chỉ số 3, số 6) | do_luong_nhap.mp4, 48 s |
| hinh_hoc | TH_03_HH_DL_GOC_VUONG (góc vuông, kiểm bằng ê ke) | hinh_hoc_nhap.mp4, 47 s |
| thong_ke | TH_04_TK_XS_BDCOT_DOC (đọc biểu đồ cột) | thong_ke_nhap.mp4, 44 s |
| ghi_nho_bang | TH_02_SO_BANGNHAN_5 (bảng nhân 5) | ghi_nho_bang_nhap.mp4, 43 s |
| giai_toan | TH_04_SO_BAITOAN_TONG_HIEU (tổng – hiệu) | giai_toan_nhap.mp4, 52 s |

- Kịch bản `<khuôn>.script.json` sinh từ `viet_kich_ban.py` và qua máy kiểm của skill: YCCĐ trùng sheet, 6 cảnh, không chữ số trong lời đọc, font đủ kí tự, mỗi phương án sai gắn mã lỗi có trong sheet.
- Đáp án của phép cộng do `dat_tinh.result` tính, kể cả hai phương án lỗi.
- Mỗi video có tờ `<khuôn>_12khung.png`.
