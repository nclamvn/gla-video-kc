# -*- coding: utf-8 -*-
"""Dựng SOT thuật ngữ Toán tiểu học (thuat_ngu.json) + luật máy kiểm (thuat_ngu_rules.json) + bảng xlsx.
Nguồn: YCCĐ CT 2018 (Thông tư 32/2018) trong danh mục KC; mục lục 3 bộ sách lấy qua loigiaihay/vietjack (12/2026).
Chạy: python3 build_thuat_ngu.py
"""
import json, re, unicodedata, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = lambda s: unicodedata.normalize('NFC', s)

SOURCES = {
 "S1": ("Chương trình GDPT môn Toán 2018 (Thông tư 32/2018/TT-BGDĐT): yêu cầu cần đạt lớp 1–5, bản đã nhập trong danh mục KC (sheet Nội dung KC)", "Danh_muc_KC_Toan_lop1-5_ke_hoach_video_v2.xlsx"),
 "S2": ("Mục lục SGK Toán 4 Kết nối tri thức", "https://loigiaihay.com/sgk-toan-4-ket-noi-tri-thuc-c1398.html"),
 "S3": ("Mục lục SGK Toán 4 Chân trời sáng tạo", "https://loigiaihay.com/sgk-toan-4-chan-troi-sang-tao-c1399.html"),
 "S4": ("Mục lục SGK Toán 4 Cánh Diều", "https://loigiaihay.com/sgk-toan-4-canh-dieu-c1400.html"),
 "S5": ("Mục lục SGK Toán 5 Kết nối tri thức", "https://loigiaihay.com/sgk-toan-5-ket-noi-tri-thuc-c1728.html"),
 "S6": ("Mục lục SGK Toán 5 Cánh Diều (tập 1, đến bài 21)", "https://loigiaihay.com/sgk-toan-5-canh-dieu-c1730.html"),
 "S7": ("Mục lục SGK Toán 3 cả ba bộ", "https://loigiaihay.com/toan-lop-3-c113.html"),
 "S8": ("Mục lục SGK Toán 2 Chân trời sáng tạo (chương 1–2)", "https://loigiaihay.com/toan-lop-2-c114.html"),
 "S9": ("Toán 4 KNTT Bài 56 Rút gọn phân số (có cụm phân số tối giản)", "https://vietjack.com/toan-4-kn/bai-56-rut-gon-phan-so.jsp"),
 "S10": ("Toán 4 CTST Bài 63 Rút gọn phân số (dùng cụm dạng tối giản)", "https://vietjack.com/toan-4-ct/bai-63-rut-gon-phan-so.jsp"),
 "S11": ("Toán 6 KNTT Bài 9 Dấu hiệu chia hết (nội dung thuộc lớp 6)", "https://vietjack.com/toan-6-ket-noi/trac-nghiem-toan-6-bai-9.jsp"),
 "S12": ("Toán 2 KNTT Bài 42 Số bị chia, số chia, thương", "https://loigiaihay.com/giai-bai-42-so-bi-chia-so-chia-thuong-tiet-2-vo-bai-tap-toan-2-ket-noi-tri-thuc-voi-cuoc-song-a96261.html"),
}

# (thuật ngữ, mạch, lớp bắt đầu, {bộ: cách gọi trong tên bài}, ghi chú, nguồn, độ tin)
# mạch: SO = Số và phép tính, HH = Hình học và đo lường, TK = Thống kê và xác suất
# cách gọi: chuỗi = tên bài/cụm đã thấy; None = chưa đối chiếu được (honest-null)
T = [
 # --- Số và phép tính
 ("chục", "SO", 1, {}, "", ["S1"], "cao"),
 ("đơn vị", "SO", 1, {}, "Cũng là đơn vị đo; phân biệt theo ngữ cảnh.", ["S1"], "cao"),
 ("số tròn chục", "SO", 1, {}, "", ["S1"], "cao"),
 ("phép cộng", "SO", 1, {}, "", ["S1"], "cao"),
 ("phép trừ", "SO", 1, {}, "", ["S1"], "cao"),
 ("không nhớ", "SO", 1, {}, "Phép cộng, trừ (không nhớ) ở lớp 1.", ["S1"], "cao"),
 ("có nhớ", "SO", 2, {}, "Lớp 2 có nhớ không quá một lượt; lớp 3 hai lượt; lớp 4 ba lượt.", ["S1"], "cao"),
 ("tính nhẩm", "SO", 1, {"ctst": "Cộng nhẩm, trừ nhẩm (lớp 3)"}, "", ["S1", "S7"], "cao"),
 ("bài toán có lời văn", "SO", 1, {}, "", ["S1"], "cao"),
 ("số tròn trăm", "SO", 2, {}, "", ["S1"], "cao"),
 ("số liền trước", "SO", 2, {"ctst": "Tia số - Số liền trước, số liền sau"}, "", ["S1", "S8"], "cao"),
 ("số liền sau", "SO", 2, {"ctst": "Tia số - Số liền trước, số liền sau"}, "", ["S1", "S8"], "cao"),
 ("tia số", "SO", 2, {"ctst": "Tia số - Số liền trước, số liền sau"}, "Được dùng từ lớp 2; khác với \"tia\" (hình học lớp 6).", ["S1", "S8"], "cao"),
 ("số hạng", "SO", 2, {"ctst": "Số hạng - Tổng"}, "Thành phần phép cộng (CT: nhận biết thành phần của phép cộng, phép trừ).", ["S1", "S8"], "cao"),
 ("tổng", "SO", 2, {"ctst": "Số hạng - Tổng"}, "", ["S1", "S8"], "cao"),
 ("số bị trừ", "SO", 2, {"ctst": "Số bị trừ - Số trừ - Hiệu"}, "", ["S1", "S8"], "cao"),
 ("số trừ", "SO", 2, {"ctst": "Số bị trừ - Số trừ - Hiệu"}, "", ["S1", "S8"], "cao"),
 ("hiệu", "SO", 2, {"ctst": "Số bị trừ - Số trừ - Hiệu"}, "", ["S1", "S8"], "cao"),
 ("phép nhân", "SO", 2, {}, "", ["S1"], "cao"),
 ("phép chia", "SO", 2, {}, "", ["S1"], "cao"),
 ("thừa số", "SO", 2, {"ctst": "Tìm thừa số (lớp 3)"}, "", ["S1", "S7"], "trung bình"),
 ("tích", "SO", 2, {}, "", ["S1"], "trung bình"),
 ("số bị chia", "SO", 2, {"kntt": "Số bị chia, số chia, thương"}, "", ["S1", "S12"], "cao"),
 ("số chia", "SO", 2, {"kntt": "Số bị chia, số chia, thương"}, "", ["S1", "S12"], "cao"),
 ("thương", "SO", 2, {"kntt": "Số bị chia, số chia, thương"}, "", ["S1", "S12"], "cao"),
 ("bảng nhân", "SO", 2, {}, "Lớp 2: bảng nhân 2, 5; lớp 3: các bảng còn lại.", ["S1"], "cao"),
 ("bảng chia", "SO", 2, {}, "", ["S1"], "cao"),
 ("số tròn nghìn", "SO", 3, {}, "", ["S1"], "cao"),
 ("cấu tạo thập phân", "SO", 3, {}, "", ["S1"], "cao"),
 ("chữ số La Mã", "SO", 3, {"kntt": "Làm quen với chữ số La Mã", "ctst": "Làm quen với chữ số La Mã", "cd": "Làm quen với chữ số La Mã"}, "", ["S1", "S7"], "cao"),
 ("làm tròn số", "SO", 3, {"kntt": "Làm tròn số đến hàng chục, hàng trăm", "ctst": "Làm tròn số", "cd": "Làm tròn số đến hàng chục, hàng trăm"}, "Lớp 3 là làm quen; lớp 4 làm tròn đến hàng trăm nghìn.", ["S1", "S7"], "cao"),
 ("tính chất giao hoán", "SO", 3, {"kntt": "Tính chất giao hoán và kết hợp của phép cộng (lớp 4)", "ctst": "Tính chất giao hoán, tính chất kết hợp của phép cộng (lớp 4)", "cd": "Các tính chất của phép cộng (lớp 4)"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("tính chất kết hợp", "SO", 3, {}, "", ["S1", "S2", "S3"], "cao"),
 ("phép chia hết", "SO", 3, {"kntt": "Phép chia hết, phép chia có dư", "ctst": "Phép chia hết và phép chia có dư", "cd": "Phép chia hết, phép chia có dư"}, "", ["S1", "S7"], "cao"),
 ("phép chia có dư", "SO", 3, {"kntt": "Phép chia hết, phép chia có dư", "ctst": "Phép chia hết và phép chia có dư", "cd": "Phép chia hết, phép chia có dư"}, "", ["S1", "S7"], "cao"),
 ("số dư", "SO", 3, {}, "", ["S1"], "trung bình"),
 ("gấp một số lên một số lần", "SO", 3, {"kntt": "Gấp một số lên một số lần", "ctst": "Gấp một số lên một số lần", "cd": "Gấp một số lên một số lần"}, "", ["S7"], "cao"),
 ("giảm một số đi một số lần", "SO", 3, {"kntt": "Giảm một số đi một số lần", "ctst": "Giảm một số đi một số lần", "cd": "Giảm một số đi một số lần"}, "", ["S7"], "cao"),
 ("biểu thức số", "SO", 3, {"kntt": "Biểu thức số. Tính giá trị của biểu thức số", "ctst": "Làm quen với biểu thức", "cd": "Làm quen với biểu thức số"}, "", ["S1", "S7"], "cao"),
 ("giá trị của biểu thức", "SO", 3, {"ctst": "Tính giá trị của biểu thức", "cd": "Tính giá trị của biểu thức số"}, "", ["S1", "S7"], "cao"),
 ("thành phần chưa biết", "SO", 3, {"kntt": "Tìm thành phần trong phép cộng, phép trừ", "ctst": "Tìm số hạng; Tìm số bị trừ, tìm số trừ; Tìm thừa số"}, "Sách mới không dùng \"tìm x\"; gọi theo tên thành phần.", ["S1", "S7"], "cao"),
 ("một phần mấy", "SO", 3, {"kntt": "Một phần mấy", "ctst": "Một phần hai, một phần ba, một phần tư, một phần năm", "cd": "Một phần hai, một phần tư"}, "Lớp 3 học 1/n nhưng chưa gọi là phân số.", ["S1", "S7"], "cao"),
 ("bài toán giải bằng hai bước tính", "SO", 3, {"kntt": "Bài toán giải bằng hai bước tính", "ctst": "Bài toán giải bằng hai bước tính", "cd": "Giải bài toán có đến hai bước tính"}, "", ["S1", "S7"], "cao"),
 ("so sánh số lớn gấp mấy lần số bé", "SO", 3, {"kntt": "So sánh số lớn gấp mấy lần số bé", "ctst": "So sánh số lớn gấp mấy lần số bé", "cd": "So sánh số lớn gấp mấy lần số bé"}, "", ["S7"], "cao"),
 ("lớp triệu", "SO", 4, {"kntt": "Các số trong phạm vi lớp triệu", "ctst": "Triệu - lớp triệu"}, "", ["S1", "S2", "S3"], "cao"),
 ("hàng và lớp", "SO", 4, {"kntt": "Hàng và lớp", "ctst": "Các số có sáu chữ số - Hàng và lớp"}, "", ["S2", "S3"], "cao"),
 ("số chẵn", "SO", 4, {"kntt": "Số chẵn, số lẻ", "ctst": "Số chẵn, số lẻ"}, "", ["S1", "S2", "S3"], "cao"),
 ("số lẻ", "SO", 4, {"kntt": "Số chẵn, số lẻ", "ctst": "Số chẵn, số lẻ"}, "", ["S1", "S2", "S3"], "cao"),
 ("dãy số tự nhiên", "SO", 4, {"kntt": "Làm quen với dãy số tự nhiên", "ctst": "Dãy số tự nhiên", "cd": "Số tự nhiên. Dãy số tự nhiên"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("số trung bình cộng", "SO", 4, {"kntt": "Tìm số trung bình cộng", "ctst": "Tìm số trung bình cộng", "cd": "Tìm số trung bình cộng"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("biểu thức chứa chữ", "SO", 4, {"kntt": "Biểu thức chứa chữ", "ctst": "Biểu thức có chứa chữ", "cd": "Biểu thức có chứa chữ"}, "Ba bộ gọi hơi khác: KNTT bỏ chữ \"có\".", ["S1", "S2", "S3", "S4"], "cao"),
 ("tính chất phân phối của phép nhân đối với phép cộng", "SO", 4, {"kntt": "Tính chất phân phối của phép nhân đối với phép cộng", "cd": "Các tính chất của phép nhân"}, "", ["S1", "S2", "S4"], "cao"),
 ("tìm hai số khi biết tổng và hiệu của hai số đó", "SO", 4, {"kntt": "Tìm hai số biết tổng và hiệu của hai số đó", "ctst": "Tìm hai số khi biết tổng và hiệu của hai số đó", "cd": "Tìm hai số khi biết tổng và hiệu của hai số đó"}, "KNTT bỏ chữ \"khi\".", ["S1", "S2", "S3", "S4"], "cao"),
 ("rút về đơn vị", "SO", 4, {"kntt": "Bài toán liên quan đến rút về đơn vị", "ctst": "Bài toán liên quan đến rút về đơn vị (lớp 4, tập 1)", "cd": "Bài toán liên quan đến rút về đơn vị"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("ước lượng", "SO", 1, {"kntt": "Thực hành và trải nghiệm ước lượng trong tính toán (lớp 4)", "ctst": "Ước lượng thương trong phép chia (lớp 4)", "cd": "Ước lượng tính (lớp 4)"}, "Lớp 1 ước lượng độ dài; lớp 2 ước lượng số đồ vật; lớp 4 ước lượng trong tính toán.", ["S1", "S2", "S3", "S4"], "cao"),
 ("phân số", "SO", 4, {"kntt": "Khái niệm phân số", "ctst": "Phân số", "cd": "Khái niệm phân số"}, "Lớp 3 chỉ nói \"một phần hai, một phần ba...\", chưa dùng chữ phân số.", ["S1", "S2", "S3", "S4", "S7"], "cao"),
 ("tử số", "SO", 4, {}, "", ["S1"], "cao"),
 ("mẫu số", "SO", 4, {}, "", ["S1"], "cao"),
 ("phân số và phép chia số tự nhiên", "SO", 4, {"kntt": "Phân số và phép chia số tự nhiên", "ctst": "Phân số và phép chia số tự nhiên", "cd": "Phân số và phép chia số tự nhiên"}, "", ["S2", "S3", "S4"], "cao"),
 ("phân số bằng nhau", "SO", 4, {"kntt": None, "ctst": "Phân số bằng nhau", "cd": "Phân số bằng nhau"}, "KNTT gộp vào bài Tính chất cơ bản của phân số. Sách gọi \"phân số bằng nhau\", không thêm chữ \"hai\" trong tên bài.", ["S2", "S3", "S4"], "cao"),
 ("tính chất cơ bản của phân số", "SO", 4, {"kntt": "Tính chất cơ bản của phân số", "ctst": None, "cd": "Tính chất cơ bản của phân số"}, "CTST không có bài mang tên này (dạy trong bài Phân số bằng nhau).", ["S1", "S2", "S3", "S4"], "cao"),
 ("rút gọn phân số", "SO", 4, {"kntt": "Rút gọn phân số", "ctst": "Rút gọn phân số", "cd": "Rút gọn phân số"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("phân số tối giản", "SO", 4, {"kntt": "có trong bài Rút gọn phân số", "ctst": "dùng cụm \"dạng tối giản\"", "cd": None}, "Không có trong YCCĐ CT 2018 nhưng KNTT lớp 4 có dùng.", ["S9", "S10"], "trung bình"),
 ("quy đồng mẫu số", "SO", 4, {"kntt": "Quy đồng mẫu số các phân số", "ctst": "Quy đồng mẫu số các phân số", "cd": "Quy đồng mẫu số các phân số"}, "Lớp 4: chỉ trường hợp một mẫu số chia hết cho mẫu số còn lại.", ["S1", "S2", "S3", "S4"], "cao"),
 ("mẫu số chung", "SO", 5, {}, "CT lớp 5: lấy mẫu số chung là tích của hai mẫu số. Lớp 4 nói \"quy đồng mẫu số\".", ["S1"], "trung bình"),
 ("cùng mẫu số", "SO", 4, {"cd": "Cộng các phân số cùng mẫu số", "ctst": "Cộng hai phân số cùng mẫu số"}, "", ["S1", "S3", "S4"], "cao"),
 ("khác mẫu số", "SO", 4, {"cd": "Cộng các phân số khác mẫu số", "ctst": "Cộng hai phân số khác mẫu số"}, "", ["S3", "S4"], "cao"),
 ("phép cộng phân số", "SO", 4, {"kntt": "Phép cộng phân số", "ctst": "Cộng hai phân số cùng mẫu số; Cộng hai phân số khác mẫu số", "cd": "Cộng các phân số cùng mẫu số; Cộng các phân số khác mẫu số"}, "Ba bộ chia bài khác nhau: KNTT một bài, CTST và CD tách cùng mẫu/khác mẫu; CTST nói \"hai phân số\", CD nói \"các phân số\".", ["S2", "S3", "S4"], "cao"),
 ("phép trừ phân số", "SO", 4, {"kntt": "Phép trừ phân số", "ctst": "Trừ hai phân số cùng mẫu số; Trừ hai phân số khác mẫu số", "cd": "Trừ các phân số cùng mẫu số; Trừ hai phân số khác mẫu số"}, "", ["S2", "S3", "S4"], "cao"),
 ("so sánh phân số", "SO", 4, {"kntt": "So sánh phân số", "ctst": "So sánh hai phân số", "cd": "So sánh hai phân số cùng mẫu số; So sánh hai phân số khác mẫu số"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("phép nhân phân số", "SO", 4, {"kntt": "Phép nhân phân số", "ctst": "Phép nhân phân số", "cd": "Phép nhân phân số"}, "", ["S2", "S3", "S4"], "cao"),
 ("phép chia phân số", "SO", 4, {"kntt": "Phép chia phân số", "ctst": "Phép chia phân số", "cd": "Phép chia phân số"}, "", ["S2", "S3", "S4"], "cao"),
 ("tìm phân số của một số", "SO", 4, {"kntt": "Tìm phân số của một số", "ctst": "Tìm phân số của một số", "cd": "Tìm phân số của một số"}, "", ["S2", "S3", "S4"], "cao"),
 ("phân số thập phân", "SO", 5, {"kntt": "Phân số thập phân", "cd": "Phân số thập phân"}, "", ["S1", "S5", "S6"], "cao"),
 ("hỗn số", "SO", 5, {"kntt": "Hỗn số", "cd": "Hỗn số"}, "", ["S1", "S5", "S6"], "cao"),
 ("số thập phân", "SO", 5, {"kntt": "Khái niệm số thập phân", "cd": "Số thập phân"}, "", ["S1", "S5", "S6"], "cao"),
 ("phần nguyên", "SO", 5, {}, "", ["S1"], "cao"),
 ("phần thập phân", "SO", 5, {}, "", ["S1"], "cao"),
 ("số thập phân bằng nhau", "SO", 5, {"cd": "Số thập phân bằng nhau"}, "", ["S6"], "trung bình"),
 ("làm tròn số thập phân", "SO", 5, {"kntt": "Làm tròn số thập phân", "cd": "Làm tròn số thập phân"}, "", ["S1", "S5", "S6"], "cao"),
 ("tỉ số", "SO", 5, {"kntt": "Tỉ số. Tỉ số phần trăm", "cd": "Giới thiệu về tỉ số"}, "Viết \"tỉ\" (i ngắn) như SGK.", ["S1", "S5", "S6"], "cao"),
 ("tỉ số phần trăm", "SO", 5, {"kntt": "Tỉ số. Tỉ số phần trăm"}, "", ["S1", "S5"], "cao"),
 ("tỉ lệ bản đồ", "SO", 5, {"kntt": "Tỉ lệ bản đồ và ứng dụng"}, "", ["S1", "S5"], "cao"),
 ("tìm hai số khi biết tổng và tỉ số của hai số đó", "SO", 5, {"kntt": "Tìm hai số khi biết tổng và tỉ số của hai số đó", "cd": "Tìm hai số khi biết tổng và tỉ số của hai số đó"}, "", ["S1", "S5", "S6"], "cao"),
 ("máy tính cầm tay", "SO", 5, {"kntt": "Máy tính cầm tay"}, "", ["S1", "S5"], "cao"),
 ("quan hệ phụ thuộc", "SO", 5, {"cd": "Bài toán liên quan đến quan hệ phụ thuộc"}, "CT dùng \"quan hệ phụ thuộc trực tiếp\" (lớp 4–5); tránh gọi \"tỉ lệ thuận, tỉ lệ nghịch\".", ["S1", "S6"], "trung bình"),
 # --- Hình học và đo lường
 ("trên - dưới, phải - trái, trước - sau", "HH", 1, {}, "", ["S1"], "cao"),
 ("hình vuông", "HH", 1, {}, "", ["S1"], "cao"),
 ("hình tròn", "HH", 1, {}, "", ["S1"], "cao"),
 ("hình tam giác", "HH", 1, {"kntt": "Hình tam giác, hình tứ giác (lớp 3)"}, "", ["S1", "S7"], "cao"),
 ("hình chữ nhật", "HH", 1, {}, "", ["S1"], "cao"),
 ("khối lập phương", "HH", 1, {"kntt": "Khối lập phương, khối hộp chữ nhật (lớp 3)", "ctst": "Khối hộp chữ nhật, khối lập phương (lớp 3)", "cd": "Khối hộp chữ nhật, khối lập phương (lớp 3)"}, "Lớp 1–4 gọi \"khối\"; lớp 5 mới gọi \"hình lập phương\".", ["S1", "S7"], "cao"),
 ("khối hộp chữ nhật", "HH", 1, {"kntt": "Khối lập phương, khối hộp chữ nhật (lớp 3)", "ctst": "Khối hộp chữ nhật, khối lập phương (lớp 3)", "cd": "Khối hộp chữ nhật, khối lập phương (lớp 3)"}, "Lớp 1–4 gọi \"khối\"; lớp 5 gọi \"hình hộp chữ nhật\".", ["S1", "S7"], "cao"),
 ("dài hơn, ngắn hơn", "HH", 1, {}, "", ["S1"], "cao"),
 ("xăng-ti-mét", "HH", 1, {}, "Viết có gạch nối như CT; kí hiệu cm.", ["S1"], "cao"),
 ("tuần lễ", "HH", 1, {}, "", ["S1"], "cao"),
 ("giờ đúng", "HH", 1, {}, "", ["S1"], "cao"),
 ("điểm", "HH", 2, {"ctst": "Điểm - Đoạn thẳng"}, "", ["S1", "S8"], "cao"),
 ("đoạn thẳng", "HH", 2, {"ctst": "Điểm - Đoạn thẳng"}, "", ["S1", "S8"], "cao"),
 ("đường thẳng", "HH", 2, {"ctst": "Đường thẳng - Đường cong"}, "", ["S1", "S8"], "cao"),
 ("đường cong", "HH", 2, {"ctst": "Đường thẳng - Đường cong"}, "", ["S1", "S8"], "cao"),
 ("đường gấp khúc", "HH", 2, {"ctst": "Đường gấp khúc"}, "", ["S1", "S8"], "cao"),
 ("ba điểm thẳng hàng", "HH", 2, {"ctst": "Ba điểm thẳng hàng"}, "", ["S1", "S8"], "cao"),
 ("hình tứ giác", "HH", 2, {"kntt": "Hình tam giác, hình tứ giác (lớp 3)", "cd": "Hình tam giác, hình tứ giác (lớp 3)"}, "", ["S1", "S7"], "cao"),
 ("khối trụ", "HH", 2, {}, "Lớp 5 gọi \"hình trụ\".", ["S1"], "cao"),
 ("khối cầu", "HH", 2, {}, "", ["S1"], "cao"),
 ("nặng hơn, nhẹ hơn", "HH", 2, {}, "", ["S1"], "cao"),
 ("ki-lô-gam", "HH", 2, {}, "kg", ["S1"], "cao"),
 ("lít", "HH", 2, {"ctst": "Lít"}, "l", ["S1", "S8"], "cao"),
 ("đề-xi-mét", "HH", 2, {"ctst": "Đề-xi-mét"}, "dm", ["S1", "S8"], "cao"),
 ("mét", "HH", 2, {}, "m", ["S1"], "cao"),
 ("ki-lô-mét", "HH", 2, {}, "km", ["S1"], "cao"),
 ("tiền Việt Nam", "HH", 2, {"kntt": "Tiền Việt Nam (lớp 3)", "cd": "Tiền Việt Nam (lớp 3)"}, "", ["S1", "S7"], "cao"),
 ("dung tích", "HH", 2, {}, "", ["S1"], "cao"),
 ("khối lượng", "HH", 2, {}, "", ["S1"], "cao"),
 ("điểm ở giữa", "HH", 3, {"kntt": "Điểm ở giữa, trung điểm của đoạn thẳng", "ctst": "Điểm ở giữa, trung điểm của đoạn thẳng", "cd": "Điểm ở giữa, trung điểm của đoạn thẳng"}, "", ["S1", "S7"], "cao"),
 ("trung điểm", "HH", 3, {"kntt": "Điểm ở giữa, trung điểm của đoạn thẳng", "ctst": "Điểm ở giữa, trung điểm của đoạn thẳng", "cd": "Điểm ở giữa, trung điểm của đoạn thẳng"}, "", ["S1", "S7"], "cao"),
 ("góc vuông", "HH", 3, {"kntt": "Góc, góc vuông, góc không vuông", "ctst": "Góc vuông, góc không vuông", "cd": "Góc vuông, góc không vuông"}, "", ["S1", "S7"], "cao"),
 ("góc không vuông", "HH", 3, {"kntt": "Góc, góc vuông, góc không vuông", "ctst": "Góc vuông, góc không vuông", "cd": "Góc vuông, góc không vuông"}, "", ["S1", "S7"], "cao"),
 ("tâm", "HH", 3, {"kntt": "Hình tròn. Tâm, bán kính, đường kính của hình tròn", "cd": "Hình tròn, tâm, đường kính, bán kính"}, "", ["S1", "S7"], "cao"),
 ("bán kính", "HH", 3, {"kntt": "Hình tròn. Tâm, bán kính, đường kính của hình tròn", "cd": "Hình tròn, tâm, đường kính, bán kính"}, "", ["S1", "S7"], "cao"),
 ("đường kính", "HH", 3, {"kntt": "Hình tròn. Tâm, bán kính, đường kính của hình tròn", "cd": "Hình tròn, tâm, đường kính, bán kính"}, "", ["S1", "S7"], "cao"),
 ("đường tròn", "HH", 3, {"kntt": "Đường tròn. Chu vi và diện tích hình tròn (lớp 5)"}, "Lớp 3 vẽ đường tròn bằng compa; lớp 5 nhận biết đường tròn.", ["S1", "S5"], "cao"),
 ("đỉnh", "HH", 3, {}, "", ["S1"], "cao"),
 ("cạnh", "HH", 2, {}, "", ["S1"], "cao"),
 ("mặt", "HH", 3, {}, "Mặt của khối lập phương, khối hộp chữ nhật.", ["S1"], "cao"),
 ("êke", "HH", 3, {}, "CT viết \"êke\".", ["S1"], "cao"),
 ("compa", "HH", 3, {}, "CT viết \"compa\".", ["S1"], "cao"),
 ("diện tích", "HH", 3, {"kntt": "Diện tích của một hình. Xăng-ti-mét vuông"}, "", ["S1", "S7"], "cao"),
 ("chu vi", "HH", 3, {"kntt": "Chu vi hình tam giác, hình tứ giác, hình chữ nhật, hình vuông", "ctst": "Chu vi hình tam giác, chu vi hình tứ giác", "cd": "Chu vi hình tam giác, chu vi hình tứ giác"}, "", ["S1", "S7"], "cao"),
 ("xăng-ti-mét vuông", "HH", 3, {"kntt": "Diện tích của một hình. Xăng-ti-mét vuông"}, "cm²", ["S1", "S7"], "cao"),
 ("mi-li-mét", "HH", 3, {"kntt": "Mi-li-mét", "ctst": "Mi-li-mét", "cd": "Mi-li-mét"}, "mm", ["S1", "S7"], "cao"),
 ("gam", "HH", 3, {"kntt": "Gam", "ctst": "Gam", "cd": "Gam"}, "g", ["S1", "S7"], "cao"),
 ("mi-li-lít", "HH", 3, {"kntt": "Mi-li-lít", "ctst": "Mi-li-lít", "cd": "Mi-li-lít"}, "ml", ["S1", "S7"], "cao"),
 ("nhiệt độ", "HH", 3, {"kntt": "Nhiệt độ. Đơn vị đo nhiệt độ", "ctst": "Nhiệt độ. Đo nhiệt độ", "cd": "Nhiệt độ"}, "°C (độ C)", ["S1", "S7"], "cao"),
 ("góc nhọn", "HH", 4, {"kntt": "Góc nhọn, góc tù, góc bẹt", "ctst": "Đo góc - góc nhọn, góc tù, góc bẹt", "cd": "Góc nhọn, góc tù, góc bẹt"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("góc tù", "HH", 4, {"kntt": "Góc nhọn, góc tù, góc bẹt", "ctst": "Đo góc - góc nhọn, góc tù, góc bẹt", "cd": "Góc nhọn, góc tù, góc bẹt"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("góc bẹt", "HH", 4, {"kntt": "Góc nhọn, góc tù, góc bẹt", "ctst": "Đo góc - góc nhọn, góc tù, góc bẹt", "cd": "Góc nhọn, góc tù, góc bẹt"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("độ (đơn vị đo góc)", "HH", 4, {"kntt": "Đo góc, đơn vị đo góc", "cd": "Đơn vị đo góc. Độ"}, "Ba bộ đặt tên bài khác nhau.", ["S1", "S2", "S4"], "cao"),
 ("thước đo góc", "HH", 4, {}, "", ["S1"], "cao"),
 ("hai đường thẳng vuông góc", "HH", 4, {"kntt": "Hai đường thẳng vuông góc", "ctst": "Hai đường thẳng vuông góc", "cd": "Hai đường thẳng vuông góc. Vẽ hai đường thẳng vuông góc"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("hai đường thẳng song song", "HH", 4, {"kntt": "Hai đường thẳng song song", "ctst": "Hai đường thẳng song song", "cd": "Hai đường thẳng song song. Vẽ hai đường thẳng song song"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("hình bình hành", "HH", 4, {"kntt": "Hình bình hành, hình thoi", "ctst": "Hình bình hành", "cd": "Hình bình hành"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("hình thoi", "HH", 4, {"kntt": "Hình bình hành, hình thoi", "ctst": "Hình thoi", "cd": "Hình thoi"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("yến, tạ, tấn", "HH", 4, {"kntt": "Yến, tạ, tấn", "ctst": "Yến, tạ, tấn", "cd": "Yến, tạ, tấn"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("đề-xi-mét vuông", "HH", 4, {"kntt": "Đề-xi-mét vuông, mét vuông, mi-li-mét vuông", "ctst": "Đề-xi-mét vuông", "cd": "Đề-xi-mét vuông"}, "dm²", ["S1", "S2", "S3", "S4"], "cao"),
 ("mét vuông", "HH", 4, {"kntt": "Đề-xi-mét vuông, mét vuông, mi-li-mét vuông", "ctst": "Mét vuông", "cd": "Mét vuông"}, "m²", ["S1", "S2", "S3", "S4"], "cao"),
 ("mi-li-mét vuông", "HH", 4, {"kntt": "Đề-xi-mét vuông, mét vuông, mi-li-mét vuông", "ctst": "Mi-li-mét vuông", "cd": "Mi-li-mét vuông"}, "mm²", ["S1", "S2", "S3", "S4"], "cao"),
 ("giây", "HH", 4, {"kntt": "Giây, thế kỉ", "ctst": "Giây", "cd": "Giây"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("thế kỉ", "HH", 4, {"kntt": "Giây, thế kỉ", "ctst": "Thế kỉ", "cd": "Thế kỉ"}, "Viết \"kỉ\" (i ngắn) như SGK.", ["S1", "S2", "S3", "S4"], "cao"),
 ("hình thang", "HH", 5, {"kntt": "Hình thang. Diện tích hình thang"}, "", ["S1", "S5"], "cao"),
 ("tam giác nhọn, tam giác vuông, tam giác tù, tam giác đều", "HH", 5, {}, "", ["S1"], "cao"),
 ("đường cao", "HH", 5, {}, "Đường cao của hình tam giác.", ["S1"], "cao"),
 ("hình lập phương", "HH", 5, {"kntt": "Hình khai triển của hình lập phương, hình hộp chữ nhật và hình trụ"}, "Trước lớp 5 gọi \"khối lập phương\".", ["S1", "S5"], "cao"),
 ("hình hộp chữ nhật", "HH", 5, {"kntt": "Hình khai triển của hình lập phương, hình hộp chữ nhật và hình trụ"}, "Trước lớp 5 gọi \"khối hộp chữ nhật\".", ["S1", "S5"], "cao"),
 ("hình trụ", "HH", 5, {"kntt": "Hình khai triển của hình lập phương, hình hộp chữ nhật và hình trụ"}, "Trước lớp 5 gọi \"khối trụ\".", ["S1", "S5"], "cao"),
 ("hình khai triển", "HH", 5, {"kntt": "Hình khai triển của hình lập phương, hình hộp chữ nhật và hình trụ"}, "", ["S1", "S5"], "cao"),
 ("ki-lô-mét vuông", "HH", 5, {"kntt": "Ki-lô-mét vuông. Héc-ta"}, "km²", ["S1", "S5"], "cao"),
 ("héc-ta", "HH", 5, {"kntt": "Ki-lô-mét vuông. Héc-ta", "cd": "Héc-ta"}, "ha", ["S1", "S5", "S6"], "cao"),
 ("thể tích", "HH", 5, {"kntt": "Thể tích của một hình"}, "", ["S1", "S5"], "cao"),
 ("xăng-ti-mét khối", "HH", 5, {"kntt": "Xăng-ti-mét khối. Đề-xi-mét khối"}, "cm³", ["S1", "S5"], "cao"),
 ("đề-xi-mét khối", "HH", 5, {"kntt": "Xăng-ti-mét khối. Đề-xi-mét khối"}, "dm³", ["S1", "S5"], "cao"),
 ("mét khối", "HH", 5, {"kntt": "Mét khối"}, "m³", ["S1", "S5"], "cao"),
 ("diện tích xung quanh", "HH", 5, {"kntt": "Diện tích xung quanh và diện tích toàn phần của hình hộp chữ nhật"}, "", ["S1", "S5"], "cao"),
 ("diện tích toàn phần", "HH", 5, {"kntt": "Diện tích xung quanh và diện tích toàn phần của hình hộp chữ nhật"}, "", ["S1", "S5"], "cao"),
 ("vận tốc", "HH", 5, {"kntt": "Vận tốc của một chuyển động đều"}, "km/giờ, m/giây", ["S1", "S5"], "cao"),
 ("chuyển động đều", "HH", 5, {"kntt": "Vận tốc của một chuyển động đều"}, "", ["S1", "S5"], "cao"),
 ("quãng đường", "HH", 5, {"kntt": "Quãng đường, thời gian của một chuyển động đều"}, "", ["S1", "S5"], "cao"),
 # --- Thống kê và xác suất
 ("kiểm đếm", "TK", 2, {"cd": "Kiểm đếm số lần xuất hiện của một sự kiện (lớp 4)"}, "", ["S1", "S4"], "cao"),
 ("biểu đồ tranh", "TK", 2, {}, "", ["S1"], "cao"),
 ("có thể, chắc chắn, không thể", "TK", 2, {"ctst": "Ôn tập thống kê có thể, chắc chắn, không thể (lớp 3)"}, "", ["S1", "S7"], "cao"),
 ("bảng số liệu", "TK", 3, {"kntt": "Thu thập, phân loại, ghi chép số liệu. Bảng số liệu", "ctst": "Bảng thống kê số liệu"}, "", ["S1", "S7"], "cao"),
 ("khả năng xảy ra", "TK", 3, {"kntt": "Khả năng xảy ra của một sự kiện", "ctst": "Các khả năng xảy ra của một sự kiện"}, "", ["S1", "S7"], "cao"),
 ("dãy số liệu thống kê", "TK", 4, {"kntt": "Dãy số liệu thống kê", "ctst": "Dãy số liệu", "cd": "Dãy số liệu thống kê"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("biểu đồ cột", "TK", 4, {"kntt": "Biểu đồ cột", "ctst": "Biểu đồ cột", "cd": "Biểu đồ cột"}, "", ["S1", "S2", "S3", "S4"], "cao"),
 ("số lần lặp lại của một sự kiện", "TK", 4, {"kntt": "Số lần xuất hiện của một sự kiện", "ctst": "Số lần lặp lại của một sự kiện", "cd": "Kiểm đếm số lần xuất hiện của một sự kiện"}, "CT nói \"số lần lặp lại của một khả năng xảy ra\"; KNTT và CD nói \"số lần xuất hiện\".", ["S1", "S2", "S3", "S4"], "cao"),
 ("giá trị trung bình", "TK", 4, {}, "", ["S1"], "cao"),
 ("biểu đồ hình quạt tròn", "TK", 5, {"kntt": "Biểu đồ hình quạt tròn"}, "", ["S1", "S5"], "cao"),
]

# ---- Luật cho máy kiểm
RULES = {
 "_doc": "Luật thuật ngữ cho kịch bản video Toán tiểu học. Áp vào: tieu_de, canh[].loi_doc, canh[].chu, canh[].hinh, cau_hoi.hoi/giai/phuong_an, chot. Khớp không phân biệt hoa thường, theo ranh giới từ. muc: loi = chặn; canh_bao = phải xem lại; goi_y = thông tin.",
 "phien_ban": "1.0 (04/12/2026)",
 "cam_tieu_hoc": [
  {"mau": r"số nguyên", "thay": None, "ly_do": "Nội dung lớp 6.", "muc": "loi"},
  {"mau": r"số âm", "thay": None, "ly_do": "Nội dung lớp 6.", "muc": "loi"},
  {"mau": r"số hữu tỉ", "thay": None, "ly_do": "Nội dung lớp 7.", "muc": "loi"},
  {"mau": r"(ẩn số|phương trình)", "thay": "thành phần chưa biết", "ly_do": "Thuật ngữ trung học.", "muc": "loi"},
  {"mau": r"(lũy|luỹ) thừa", "thay": None, "ly_do": "Nội dung lớp 6.", "muc": "loi"},
  {"mau": r"(ước chung( lớn nhất)?|bội chung( nhỏ nhất)?|ƯCLN|BCNN)", "thay": None, "ly_do": "Nội dung lớp 6; SGK lớp 4 không dùng khi rút gọn, quy đồng.", "muc": "loi"},
  {"mau": r"mẫu số chung nhỏ nhất", "thay": "mẫu số chung", "ly_do": "Tiểu học không dùng; lớp 5 lấy mẫu số chung là tích hai mẫu số.", "muc": "loi"},
  {"mau": r"tập hợp", "thay": None, "ly_do": "Nội dung lớp 6.", "muc": "loi"},
  {"mau": r"dấu hiệu chia hết", "thay": None, "ly_do": "CT 2018 chuyển lên lớp 6 (Toán 6 KNTT Bài 9).", "muc": "loi"},
  {"mau": r"tia(?! số)", "thay": None, "ly_do": "\"Tia\" là hình học lớp 6; tiểu học chỉ có \"tia số\".", "muc": "canh_bao"},
  {"mau": r"(góc đối đỉnh|đường trung trực|cạnh huyền|căn bậc hai)", "thay": None, "ly_do": "Thuật ngữ trung học.", "muc": "loi"},
  {"mau": r"tỉ lệ (thuận|nghịch)", "thay": "quan hệ phụ thuộc", "ly_do": "CT 2018 tiểu học dùng \"quan hệ phụ thuộc trực tiếp\".", "muc": "canh_bao"},
  {"mau": r"tam giác cân", "thay": None, "ly_do": "Không có trong YCCĐ tiểu học (lớp 5 chỉ có tam giác nhọn, vuông, tù, đều).", "muc": "canh_bao"},
 ],
 "theo_lop": [],   # điền tự động từ SOT: thuật ngữ chưa được dùng trước lớp bắt đầu
 "thay_theo_lop": [
  {"mau": r"hình lập phương", "lop_duoi": 5, "thay": "khối lập phương", "ly_do": "Lớp 1–4 gọi \"khối\"; lớp 5 mới gọi \"hình lập phương\".", "muc": "loi"},
  {"mau": r"hình hộp chữ nhật", "lop_duoi": 5, "thay": "khối hộp chữ nhật", "ly_do": "Lớp 1–4 gọi \"khối\".", "muc": "loi"},
  {"mau": r"hình trụ", "lop_duoi": 5, "thay": "khối trụ", "ly_do": "Lớp 2–4 gọi \"khối trụ\".", "muc": "loi"},
  {"mau": r"hình cầu", "lop_duoi": 6, "thay": "khối cầu", "ly_do": "Tiểu học gọi \"khối cầu\".", "muc": "canh_bao"},
  {"mau": r"(phân số|tử số|mẫu số)", "lop_duoi": 4, "thay": "một phần hai, một phần ba... (một phần mấy)", "ly_do": "Lớp 3 học 1/n nhưng chưa gọi là phân số.", "muc": "loi"},
  {"mau": r"mẫu số chung", "lop_duoi": 5, "thay": "quy đồng mẫu số", "ly_do": "Lớp 4 nói quy đồng mẫu số; \"mẫu số chung\" có ở lớp 5.", "muc": "canh_bao"},
  {"mau": r"(nhân|chia)(?! đôi)", "lop_duoi": 2, "thay": None, "ly_do": "Phép nhân, chia bắt đầu ở lớp 2.", "muc": "canh_bao"},
 ],
 "chinh_ta": [
  {"mau": r"thế kỷ", "thay": "thế kỉ", "muc": "canh_bao"},
  {"mau": r"tỷ (số|lệ)", "thay": "tỉ \\1", "muc": "canh_bao"},
  {"mau": r"(xen-?ti-?mét|xentimét|xăngtimét|centimét|centimet|xen ti mét|xăng ti mét)", "thay": "xăng-ti-mét", "muc": "canh_bao"},
  {"mau": r"(kilôgam|ki lô gam|kilogam|ki-lô gam)", "thay": "ki-lô-gam", "muc": "canh_bao"},
  {"mau": r"(kilômét|ki lô mét|kilomet|kilômet)", "thay": "ki-lô-mét", "muc": "canh_bao"},
  {"mau": r"(đềximét|đề xi mét|đêximét|đecimét)", "thay": "đề-xi-mét", "muc": "canh_bao"},
  {"mau": r"(milimét|mi li mét|milimet)", "thay": "mi-li-mét", "muc": "canh_bao"},
  {"mau": r"(mililít|mi li lít|mililit)", "thay": "mi-li-lít", "muc": "canh_bao"},
  {"mau": r"(hécta|héc ta|hecta)", "thay": "héc-ta", "muc": "canh_bao"},
  {"mau": r"(ê-ke|ê ke)", "thay": "êke", "muc": "canh_bao"},
  {"mau": r"(com-pa|com pa)", "thay": "compa", "muc": "canh_bao"},
 ],
 "nen_thay": [
  {"mau": r"tìm x", "thay": "tìm số hạng / số bị trừ / thừa số... (tìm thành phần chưa biết)", "ly_do": "SGK mới gọi theo tên thành phần, không dùng \"tìm x\".", "muc": "canh_bao"},
  {"mau": r"hai phân số bằng nhau", "thay": "phân số bằng nhau", "ly_do": "Tên bài SGK: \"Phân số bằng nhau\" (CTST, CD). Dùng trong câu thì được; tên video nên khớp sách.", "muc": "goi_y", "chi_truong": ["tieu_de"]},
  {"mau": r"(?<!số )(cộng|trừ|nhân|chia|giữ|lấy|đổi|thêm) (tử|mẫu)(?! số)", "thay": "nói đủ \"tử số\", \"mẫu số\"", "ly_do": "SGK luôn nói đủ \"tử số\", \"mẫu số\"; nói tắt \"tử\", \"mẫu\" chỉ nên dùng sau khi đã nói đủ trong cùng video.", "muc": "goi_y"},
  {"mau": r"(tử|mẫu) với (tử|mẫu)", "thay": "tử số với tử số, mẫu số với mẫu số", "ly_do": "Nói đủ thuật ngữ như SGK.", "muc": "goi_y"},
  {"mau": r"phân số tối giản", "thay": None, "ly_do": "Không có trong YCCĐ; KNTT lớp 4 có dùng, CTST dùng \"dạng tối giản\". Được dùng từ lớp 4.", "muc": "goi_y"},
 ],
}

KHAC_THUAT_NGU = {"biểu thức chứa chữ", "tìm hai số khi biết tổng và hiệu của hai số đó", "số lần lặp lại của một sự kiện", "phân số bằng nhau", "tính chất cơ bản của phân số", "phân số tối giản", "phép cộng phân số", "phép trừ phân số", "dãy số liệu thống kê", "bảng số liệu", "độ (đơn vị đo góc)", "ước lượng", "biểu thức số", "thành phần chưa biết", "một phần mấy"}

def main():
    yccd = json.load(open(os.path.join(HERE, '_yccd.json')))
    yt = {g: N(' '.join((o['yccd'] or '') for o in yccd if o['lop'] == g)).lower() for g in range(1, 6)}
    def first_grade_in_ct(term):
        t = N(term).lower()
        # bỏ phần trong ngoặc để khớp
        t = re.sub(r'\s*\(.*?\)', '', t)
        alts = [a.strip() for a in re.split(r',| - ', t) if a.strip()] if (',' in t or ' - ' in t) else [t]
        for g in range(1, 6):
            if all(re.search(r'(?<![\w-])' + re.escape(a) + r'(?![\w-])', yt[g]) for a in alts):
                return g
        return None
    terms = []
    for i, (name, mach, lop, sach, ghi, src, tin) in enumerate(T, 1):
        g_ct = first_grade_in_ct(name)
        known = {k: v for k, v in sach.items() if v}
        vals = [re.sub(r'\s*\(lớp \d.*?\)', '', v) for v in known.values()]
        khac = len(set(vals)) > 1 or any(v is None for v in sach.values())
        terms.append({
            "id": f"TN{i:03d}", "thuat_ngu": name, "mach": {"SO": "Số và phép tính", "HH": "Hình học và đo lường", "TK": "Thống kê và xác suất"}[mach],
            "lop_bat_dau": lop, "lop_trong_yccd": g_ct,
            "cach_goi": {"kntt": sach.get("kntt"), "ctst": sach.get("ctst"), "cd": sach.get("cd")},
            "ba_bo_khac_nhau": bool(khac) if len(sach) >= 2 else None,
            "khac_ve_thuat_ngu": name in KHAC_THUAT_NGU,
            "ghi_chu": ghi, "nguon": src, "do_tin": tin,
            "trang_thai": "Nháp AI, chờ giáo viên xác nhận",
        })
    sot = {"_doc": "SOT thuật ngữ Toán tiểu học theo CT 2018 và ba bộ SGK. lop_bat_dau: lớp đầu tiên được dùng thuật ngữ (theo YCCĐ hoặc tên bài). lop_trong_yccd: lớp đầu tiên thuật ngữ xuất hiện nguyên văn trong YCCĐ (máy dò, null = không xuất hiện nguyên văn). cach_goi: tên bài/cụm đã thấy trong mục lục; null = chưa đối chiếu được. ba_bo_khac_nhau: true khi tên bài các bộ khác nhau hoặc một bộ không có bài mang tên này; null khi đối chiếu dưới 2 bộ.",
           "phien_ban": "1.0 (04/12/2026)", "nguon": {k: {"mo_ta": v[0], "url": v[1]} for k, v in SOURCES.items()}, "thuat_ngu": terms}
    json.dump(sot, open(os.path.join(HERE, 'thuat_ngu.json'), 'w'), ensure_ascii=False, indent=1)

    # luật theo_lop sinh từ SOT: chỉ cho thuật ngữ đặc trưng (lớp >= 3, tên không quá chung)
    generic = {"đơn vị", "tổng", "hiệu", "tích", "thương", "điểm", "cạnh", "mặt", "đỉnh", "tâm", "mét", "lít", "gam", "giây", "chục", "ước lượng", "phép chia", "phép nhân", "số chia", "tính nhẩm", "đường thẳng"}
    tl = []
    for t in terms:
        if t["lop_bat_dau"] >= 3 and t["thuat_ngu"] not in generic and len(t["thuat_ngu"]) <= 40 and ',' not in t["thuat_ngu"] and '(' not in t["thuat_ngu"]:
            tl.append({"mau": re.escape(t["thuat_ngu"]), "lop_bat_dau": t["lop_bat_dau"], "id": t["id"], "muc": "canh_bao",
                       "ly_do": f"Thuật ngữ bắt đầu từ lớp {t['lop_bat_dau']}."})
    RULES["theo_lop"] = tl
    json.dump(RULES, open(os.path.join(HERE, 'thuat_ngu_rules.json'), 'w'), ensure_ascii=False, indent=1)

    # bảng xlsx
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Thuật ngữ"
    F = lambda **k: Font(name="Arial", **k)
    hdr = ["Mã", "Thuật ngữ", "Mạch", "Lớp bắt đầu", "Lớp xuất hiện trong YCCĐ (máy dò)", "Kết nối tri thức", "Chân trời sáng tạo", "Cánh Diều", "Tên bài ba bộ khác nhau", "Khác cả về thuật ngữ", "Ghi chú", "Nguồn", "Độ tin", "Giáo viên xác nhận (Đúng / Sửa)", "Góp ý giáo viên"]
    ws.append(["Bảng thuật ngữ Toán tiểu học theo CT 2018 và ba bộ SGK (nháp AI, chờ giáo viên xác nhận)"])
    ws["A1"].font = F(bold=True, size=13)
    ws.append(["Cột vàng nhạt là cột giáo viên điền. Ô trống ở cột bộ sách = chưa đối chiếu được, không phải là bộ đó không dùng."])
    ws["A2"].font = F(italic=True)
    ws.append(hdr)
    head = PatternFill("solid", fgColor="3D295C"); yel = PatternFill("solid", fgColor="FFF7D6"); diff = PatternFill("solid", fgColor="FFE8D6")
    thin = Side(style="thin", color="CCCCCC")
    for j in range(1, len(hdr) + 1):
        c = ws.cell(3, j); c.font = F(bold=True, color="FFFFFF"); c.fill = head; c.alignment = Alignment(wrap_text=True, vertical="center")
    for t in terms:
        row = [t["id"], t["thuat_ngu"], t["mach"], t["lop_bat_dau"], t["lop_trong_yccd"] if t["lop_trong_yccd"] else "không nguyên văn",
               t["cach_goi"]["kntt"] or "", t["cach_goi"]["ctst"] or "", t["cach_goi"]["cd"] or "",
               {True: "Có", False: "Không", None: "Chưa đủ dữ liệu"}[t["ba_bo_khac_nhau"]], "Có" if t["khac_ve_thuat_ngu"] else "", t["ghi_chu"], ", ".join(t["nguon"]), t["do_tin"], None, None]
        ws.append(row)
        r = ws.max_row
        for j in range(1, len(hdr) + 1):
            c = ws.cell(r, j); c.font = F(bold=(j == 2)); c.alignment = Alignment(wrap_text=True, vertical="top"); c.border = Border(top=thin, bottom=thin, left=thin, right=thin)
            if j >= 14: c.fill = yel
        if t["khac_ve_thuat_ngu"]: ws.cell(r, 10).fill = diff
    for col, w in zip("ABCDEFGHIJKLMNO", [8, 30, 18, 9, 14, 30, 30, 30, 12, 12, 44, 14, 10, 16, 36]):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "C4"; ws.auto_filter.ref = f"A3:O{ws.max_row}"
    ws2 = wb.create_sheet("Luật máy kiểm")
    ws2.append(["Nhóm", "Mẫu", "Thay bằng", "Áp cho lớp", "Lý do", "Mức"])
    for j in range(1, 7): ws2.cell(1, j).font = F(bold=True, color="FFFFFF"); ws2.cell(1, j).fill = head
    for grp, lab in [("cam_tieu_hoc", "Cấm ở tiểu học"), ("thay_theo_lop", "Thay theo lớp"), ("chinh_ta", "Chính tả SGK"), ("nen_thay", "Nên thay / gợi ý")]:
        for r in RULES[grp]:
            ap = f"dưới lớp {r['lop_duoi']}" if 'lop_duoi' in r else "mọi lớp"
            ws2.append([lab, r["mau"], r.get("thay") or "", ap, r.get("ly_do", ""), r["muc"]])
    ws2.append(["Theo lớp (sinh từ SOT)", f"{len(tl)} thuật ngữ có lớp bắt đầu từ 3 trở lên", "", "dưới lớp bắt đầu", "Xem cột Lớp bắt đầu ở sheet Thuật ngữ", "canh_bao"])
    for row in ws2.iter_rows(min_row=2):
        for c in row: c.font = F(); c.alignment = Alignment(wrap_text=True, vertical="top")
    for col, w in zip("ABCDEF", [20, 44, 34, 16, 60, 10]): ws2.column_dimensions[col].width = w
    ws3 = wb.create_sheet("Nguồn")
    ws3.append(["Mã", "Mô tả", "Đường dẫn"])
    for j in range(1, 4): ws3.cell(1, j).font = F(bold=True, color="FFFFFF"); ws3.cell(1, j).fill = head
    for k, (d, u) in SOURCES.items(): ws3.append([k, d, u])
    ws3.append([])
    ws3.append(["", "Ghi chú: mục lục lấy qua trang giải bài tập (loigiaihay, vietjack) ngày 04/12/2026; chỉ ghi tên bài là dữ kiện, không chép nội dung sách. Một số trang bị cắt nên một vài bộ ở lớp 1, 2, 5 chưa đối chiếu được.", ""])
    for row in ws3.iter_rows(min_row=2):
        for c in row: c.font = F(); c.alignment = Alignment(wrap_text=True, vertical="top")
    for col, w in zip("ABC", [8, 70, 70]): ws3.column_dimensions[col].width = w
    wb.save(os.path.join(HERE, 'Bang_thuat_ngu_Toan_tieu_hoc.xlsx'))
    print(len(terms), "thuật ngữ;", sum(1 for t in terms if t["ba_bo_khac_nhau"]), "tên bài khác nhau;", sum(1 for t in terms if t["khac_ve_thuat_ngu"]), "khác về thuật ngữ;", len(tl), "luật theo lớp")
    mism = [(t["thuat_ngu"], t["lop_bat_dau"], t["lop_trong_yccd"]) for t in terms if t["lop_trong_yccd"] and t["lop_trong_yccd"] != t["lop_bat_dau"]]
    print("Lệch lớp bắt đầu với YCCĐ:", mism)

if __name__ == '__main__':
    main()
