# Đề xuất tích hợp máy kiểm thuật ngữ vào skill kịch bản video KC

Chưa sửa `/home/claude/kc/skill/SKILL.md` hay `m13/build.py`. Dưới đây là phần đề xuất để duyệt rồi gắn vào.

## 1. Thêm vào mục "Máy kiểm kịch bản" của SKILL.md
Đặt sau dòng "Không có từ cấm…":

> - Thuật ngữ đúng chương trình 2018 và sách giáo khoa: chạy `kiem_thuat_ngu.py` (luật trong `thuat_ngu_rules.json`, nguồn sự thật `thuat_ngu.json`).
>   Mức `loi` chặn (thuật ngữ trung học; thuật ngữ dùng trước lớp được học, ví dụ "phân số" ở lớp 3, "hình lập phương" trước lớp 5).
>   Mức `canh_bao` phải xem lại (chính tả SGK như "thế kỉ", "xăng-ti-mét"; "mẫu số chung" ở lớp 4; "tìm x").
>   Mức `goi_y` chỉ ghi vào bảng duyệt, không chặn (nói tắt "tử", "mẫu"; tên video khác tên bài SGK).

## 2. Gắn vào máy kiểm hiện có
```python
import sys; sys.path.insert(0, '/home/claude/kc/par/thuat_ngu')
from kiem_thuat_ngu import kiem as kiem_thuat_ngu
loi_tn = [x for x in kiem_thuat_ngu(script) if x['muc'] in ('loi', 'canh_bao')]
# loi -> chặn như các lỗi khác; canh_bao -> chặn trong sản xuất lô, cho qua khi viết nháp
```
Gợi ý: chuyển `thuat_ngu.json`, `thuat_ngu_rules.json`, `kiem_thuat_ngu.py` vào thư mục skill khi giáo viên đã xác nhận bảng, để skill tự đủ.

## 3. Đưa mức `goi_y` vào bảng duyệt
Thêm cột "Gợi ý thuật ngữ" vào bảng duyệt kịch bản (bước 4 quy trình lô), để Tú Uyên và giáo viên quyết theo từng chỗ. Không tự sửa.

## 4. Những điểm cần người quyết (không chặn sản xuất, nhưng nên chốt trước lô lớn)
1. **Nói tắt "cộng tử, giữ mẫu"**: 20 kịch bản mẫu dùng nhiều (51 gợi ý). Câu chốt ngắn dễ nhớ, nhưng SGK luôn nói đủ "tử số", "mẫu số". Đề xuất: lời đọc nói đủ ít nhất lần đầu trong video; câu chốt trên hình được nói tắt. Cần giáo viên chốt.
2. **"Mẫu số chung" ở lớp 4** (TH_04_SO_PS_CONG_KHACMAU__KN cảnh 5): CT lớp 4 chỉ nói "quy đồng mẫu số"; "mẫu số chung" xuất hiện ở YCCĐ lớp 5. Đề xuất đổi thành "giữ nguyên mẫu số sau khi quy đồng".
3. **"Phân số tối giản" ở lớp 4**: không có trong YCCĐ, nhưng KNTT dùng, CTST dùng "dạng tối giản". Để nguyên được; ghi chú cho giáo viên.
4. **Tên video "Hai phân số bằng nhau"**: sách gọi "Phân số bằng nhau" (CTST, CD); KNTT gộp vào "Tính chất cơ bản của phân số". Đề xuất đổi tên video theo sách, giữ "hai phân số bằng nhau" trong lời đọc.
5. **Tên KC lớp 3 "Làm quen với phân số"** (TH_03_SO_PS_1_PHAN_N, TH_03_SO_PS_LAYRA): lấy từ tiêu đề nội dung của CT 2018, nhưng SGK lớp 3 cả ba bộ gọi "Một phần mấy / Một phần hai, một phần ba…". Tên KC giữ được (là mã nội bộ); **lời đọc video lớp 3 không được nói "phân số"** — máy kiểm sẽ chặn.
6. **TH_02_TK_XS_XS_THUATNGU** đặt tên "khả năng xảy ra" ở lớp 2; CT lớp 2 chỉ dùng "có thể, chắc chắn, không thể" ("khả năng xảy ra" từ lớp 3). Đề xuất lời đọc lớp 2 chỉ dùng ba từ đó.

## 5. Giới hạn đã biết
- Máy kiểm làm theo khớp mẫu chữ, không hiểu ngữ cảnh: mô tả lỗi hay gặp (viết cho giáo viên) có thể bị báo nhầm (ví dụ "Tính giờ phút như số thập phân" ở lớp 3). Chỉ chạy luật `theo_lop` trên lời đọc, chữ trên hình, câu hỏi; không chạy trên cột lỗi hay gặp.
- Luật `theo_lop` sinh tự động cho 106 thuật ngữ có lớp bắt đầu từ 3; bỏ các từ quá chung (tổng, hiệu, điểm, cạnh…) để tránh báo nhầm.
- Mục lục 3 bộ đối chiếu đầy đủ ở lớp 3 và 4; lớp 5 đủ KNTT, CD tới bài 21; lớp 2 mới có CTST chương 1–2; lớp 1 chưa đối chiếu tên bài (chỉ theo YCCĐ). Ô trống trong bảng là "chưa đối chiếu", không phải "bộ đó không dùng".
- Bảng là nháp AI: cột "Giáo viên xác nhận" để giáo viên GLA duyệt trước khi chuyển luật `canh_bao` thành chặn cứng.

## 6. Cập nhật
Sửa `build_thuat_ngu.py` (danh sách T, RULES) rồi chạy `python3 build_thuat_ngu.py`; chạy `python3 tu_kiem_rang.py` (11 ca răng phải đạt) và `python3 kiem_thuat_ngu.py /home/claude/kc/m13/out`.
