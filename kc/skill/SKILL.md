---
name: kich-ban-video-kc
description: Viết kịch bản video Toán tiểu học theo đơn vị kiến thức (KC) cho dự án GLA: video khái niệm và video lỗi hay gặp, kèm tệp mô tả cho AI dạy kèm, theo 7 khuôn và bộ chuẩn đã chốt.
---

# Kịch bản video theo KC

Dùng khi cần viết kịch bản cho một hay nhiều KC trong danh mục Toán lớp 1–5 (sheet "Kế hoạch video" của tệp danh mục KC). Mỗi KC cho ra một **gói**: 1 video khái niệm, 1 video cho mỗi lỗi hay gặp, 1 câu hỏi chẩn đoán, 2 câu kiểm tra lại và tệp mô tả cho AI. Kịch bản là nguồn sự thật: lời đọc, số đồ vật trên hình và đáp án đều lấy từ đây, không sửa ở bước sau.

## Đầu vào (đọc từ sheet, không tự bịa)
- Mã KC, lớp, mạch, tên KC, yêu cầu cần đạt (YCCD, theo Thông tư 32/2018).
- KC tiên quyết; Lỗi hay gặp 1–3 (cột "Người điền" phải đã chuyển từ "Nháp AI" sang "Giáo viên đã duyệt" trước khi sản xuất hàng loạt; video mẫu được phép dùng nháp nhưng ghi rõ).
- Khuôn của KC (bảng dưới). Nếu sheet chưa ghi khuôn, chọn theo động từ của YCCD và ghi lý do một dòng.

## Bộ chuẩn (đã chốt với Uyên)
- Video khái niệm tối đa 90 giây, 5–6 cảnh. Video lỗi 30–60 giây, 4 nhịp. Đáp án câu hỏi là clip riêng 10–15 giây.
- Một giọng dẫn: Thảo (voice 558B1EcdabtcSdleer40, eleven_v4). Nhân vật (Mai, Tũn, Bà nội, theo cast.json) diễn bằng hình, không nói.
- Mỗi câu hỏi có 3 giây lặng (đồng hồ cát, đếm 3-2-1).
- Giảng bằng hình, không có màn hình chỉ toàn chữ. Tối đa 12 từ trên màn hình mỗi lúc. Đúng/sai luôn có hình đi kèm; cái sai không tô đỏ, không chế giễu nhân vật.
- Kí hiệu Việt Nam: dấu phẩy thập phân (2,5), dấu chia ":", dấu nhân "×", đơn vị viết sau số (15 cm).
- Lời đọc viết số bằng chữ khi dễ đọc nhầm ("mười chia năm bằng hai"; "ba phần năm"), để giọng đọc đúng.
- Bám YCCD, không chép bài tập, tranh hay nhân vật của sách giáo khoa. Ngữ liệu đời sống Việt Nam (chợ, bữa cơm, sân trường, tiền Việt).
- Một video một ý. Không dạy thêm điều YCCD chưa yêu cầu ở lớp đó (ví dụ lớp 4 chỉ quy đồng khi một mẫu số chia hết cho mẫu kia).
- Số đồ vật trên hình phải khớp lời đọc; ghi số vật trong trường `vat` của từng cảnh.

## 7 khuôn video khái niệm (nhịp cảnh)
Video luôn kết thúc ở câu hỏi và 3 giây lặng; đáp án nằm ở clip riêng để AI hoặc giáo viên chủ động mở. Cảnh cuối có `nhip: "cau_hoi"`.

| Khuôn | Dùng cho | Nhịp |
|---|---|---|
| khai_niem_so | đọc, viết, cấu tạo, so sánh số, phân số, số thập phân | tình huống → vật thật đếm/nhóm → gọi tên và kí hiệu → đổi cách biểu diễn (vật ↔ số ↔ tia số) → chốt → câu hỏi |
| quy_trinh_tinh | cộng, trừ, nhân, chia, đặt tính, tính nhẩm, biểu thức | bài toán nhỏ → làm bằng mô hình → từng bước tính khớp với mô hình → thử lại → chốt quy tắc một câu → câu hỏi |
| do_luong | đơn vị đo, đổi đơn vị, đọc giờ, lịch, tiền | so sánh trực tiếp → cần một đơn vị chung → đơn vị gắn vật quen → đo hoặc đổi trên dụng cụ → chốt → câu hỏi |
| hinh_hoc | nhận dạng hình, yếu tố hình, vẽ, chu vi, diện tích, thể tích | vật thật → tách nét thành hình → đánh dấu đặc điểm → ví dụ và phản ví dụ (xoay nghiêng, đổi cỡ) → chốt → câu hỏi |
| giai_toan | bài toán có lời văn, tổng hiệu, rút về đơn vị, chuyển động | câu chuyện → tranh hoặc sơ đồ đoạn thẳng → vì sao chọn phép tính này → tính, trả lời có đơn vị → chốt → câu hỏi |
| thong_ke | kiểm đếm, bảng, biểu đồ, khả năng xảy ra | câu hỏi thật → thu thập → biểu diễn → đọc số liệu, nhận xét có số → chốt → câu hỏi |
| ghi_nho_bang | bảng nhân, bảng chia | quy luật đếm thêm → dựng bảng theo nhóm vật → mẹo cho các tích khó → luyện nhanh, chốt → câu hỏi |

## Video lỗi hay gặp (4 nhịp)
1. **Thấy lỗi**: Tũn (hoặc Mai) làm theo đúng lỗi đó, tự tin. Lời dẫn nêu cách làm, chưa phán đúng sai.
2. **Kiểm bằng hình**: đưa về mô hình (vật, hình chia phần, trục số, thước) để chính hình cho thấy kết quả vô lý.
3. **Cách đúng**: làm lại trên cùng mô hình, nói rõ chỗ khác nhau một câu.
4. **Chốt + câu hỏi**: câu nhớ tối đa 15 từ, rồi một câu hỏi cùng dạng và 3 giây lặng.

## Câu hỏi chẩn đoán (trong gói, dùng cho AI)
- 1 câu, 2–4 phương án: một phương án đúng và mỗi lỗi hay gặp của KC sinh ra một phương án sai (`ma_loi` L1/L2/L3). Không có phương án sai "vô cớ". Nếu hai lỗi cho cùng một kết quả, gắn phương án với lỗi đứng trước và để câu kiểm tra lại phân biệt lỗi kia.
- 2 câu kiểm tra lại cùng dạng, khác số, mỗi câu cũng gắn phương án với mã lỗi.

## Đầu ra: hai tệp JSON cho mỗi video
Mã video: `<MãKC>__KN` (khái niệm), `<MãKC>__L1`… (lỗi), `<MãKC>__DA` (đáp án).

Kịch bản `<mã video>.script.json`:
```json
{
  "video_id": "TH_04_SO_PS_CONG_KHACMAU__KN",
  "kc": "TH_04_SO_PS_CONG_KHACMAU", "lop": 4, "loai": "khai_niem", "ma_loi": null,
  "khuon": "quy_trinh_tinh",
  "yccd": "…chép nguyên từ sheet…",
  "muc_tieu": "Sau video, học sinh …(một câu, động từ đo được)",
  "nguon_loi": "Nháp AI, chờ giáo viên duyệt",
  "giong": {"voice_id": "558B1EcdabtcSdleer40", "model": "eleven_v4"},
  "canh": [
    {"id": 1, "nhip": "tinh_huong", "loi_doc": "…", "hinh": "mô tả hình, nhân vật, hành động",
     "chu": "chữ trên màn, tối đa 12 từ", "vat": {"banh": 1, "phan_to_mau": 2}, "lang_s": 0}
  ],
  "cau_hoi": {"hoi": "…", "lang_s": 3, "dap_an": "…", "giai": "lời của clip đáp án",
              "phuong_an": [{"text": "…", "ma_loi": null}, {"text": "…", "ma_loi": "L1"}]},
  "chot": "câu nhớ tối đa 15 từ"
}
```

Tệp mô tả cho AI `<mã video>.meta.json`:
```json
{
  "video_id": "…", "kc": "…", "loai": "khai_niem | loi | dap_an", "ma_loi": "L1 | null",
  "ten_loi": "…", "muc_tieu": "…", "thoi_luong_s": 0,
  "mo_khi": "học sinh chọn phương án gắn L1 | học sinh chưa nắm khái niệm",
  "cau_kiem_tra_lai": [{"hoi": "…", "dap_an": "…", "phuong_an": [{"text": "…", "ma_loi": "L1"}]}],
  "neu_van_sai": {"mo_video": "<MãKC tiên quyết>__KN", "sau_2_video": "báo giáo viên/phụ huynh"},
  "moc": [{"t": 0.0, "nhip": "tinh_huong"}],
  "duyet": {"tu_uyen": null, "giao_vien": null}
}
```
`thoi_luong_s` và `moc` điền sau khi có giọng đọc và căn từ; lúc viết kịch bản để 0 và [].

## Máy kiểm kịch bản (chạy trước khi tạo giọng; lỗi nào cũng chặn)
- Đủ trường theo mẫu; `kc` có trong danh mục; `yccd` trùng nguyên văn sheet.
- Số cảnh: khái niệm 5–6, lỗi đúng 4; cảnh cuối là `cau_hoi` với `lang_s` ≥ 3. Lời `giai` ước lượng 4–12 giây (clip đáp án 10–15 giây tính cả hình mở và kết).
- Ước lượng thời lượng = tổng kí tự lời ÷ 15 + tổng `lang_s` + 1 giây mỗi cảnh: khái niệm ≤ 90, lỗi 30–60.
- `chu` tối đa 12 từ; `chot` tối đa 15 từ.
- Mọi kí tự trong `chu` có trong font Nunito. Nunito thiếu các dấu → ≠ ≤ ≥: viết bằng chữ ("thành", "không phải", "tối đa") hoặc để hình vẽ mũi tên.
- Mỗi phương án sai có `ma_loi` tồn tại trong cột Lỗi hay gặp của KC; đúng một phương án `ma_loi: null` và trùng `dap_an`.
- Video lỗi: `ma_loi` của video có trong sheet; nhịp 1 thể hiện đúng lỗi đó.
- Không có chữ số trong `loi_doc` ở chỗ dễ đọc sai (phân số dạng a/b, số thập phân, phép tính có dấu).
- Không có từ cấm: tên nhân vật hay tên bài của sách giáo khoa, "sai bét", "ngốc", "dở".

## Quy trình cho một lô
1. Lấy danh sách KC của lô từ sheet (lọc theo lớp hoặc chuỗi tiên quyết).
2. Viết video khái niệm trước, rồi các video lỗi, rồi câu hỏi và tệp mô tả.
3. Chạy máy kiểm; sửa đến khi sạch.
4. Xuất bảng duyệt kịch bản (mỗi dòng: mã video, mục tiêu, lời đọc, câu hỏi, cột duyệt Tú Uyên / Giáo viên) để duyệt **trước** khi tạo giọng.
5. Chỉ tạo giọng cho kịch bản đã duyệt; mỗi lời một bản (không tạo 2 bản để chọn).
