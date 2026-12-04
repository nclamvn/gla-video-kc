# Thử phát âm số, đơn vị, phân số (04/12/2026)

Giọng Thảo (558B1EcdabtcSdleer40), eleven_v4, 2 lượt, tốn 562 credit; chép lời Scribe 0 credit.
Câu thử: mỗi mục đọc hai lần, lần đầu viết bằng chữ, lần sau viết bằng số (3,5 m; 12 500 đồng; 2/3; 5 cm²; 60 km/giờ; 8 giờ 15 phút; 105; 74%; 1 008).

## Cách kiểm
Cắt đoạn âm theo mốc từ, so đặc trưng MFCC bằng DTW giữa bản chữ và bản số của cùng mục,
và so với bản số của các mục khác làm đối chứng (so_sanh.py, ket_qua_so_sanh.txt).

## Kết quả
- Cả 9 mục: khoảng cách bản chữ–bản số (2,3–3,5) nhỏ hơn rõ mọi cặp đối chứng (≥4,3) → giọng đọc số giống cách viết chữ.
- Ba mục bản số ngắn hơn bản chữ 15–25%: 3,5 m; 12 500 đồng; 74%. Có thể đọc nhanh hơn hoặc rút gọn (ví dụ "mười hai nghìn rưởi"). Cần một người nghe 10 giây để chốt: take1.mp3, giây 1,6; 5,0; 25,2.

## Quy tắc đề xuất cho Mốc 3
- Lời đọc tiếp tục viết bằng chữ (như 20 kịch bản mẫu) để chắc chắn tuyệt đối; chữ trên hình mới viết bằng số.
- Nếu người nghe xác nhận ba mục trên đúng, máy kiểm cho phép số trong lời đọc với số nguyên, giờ phút, phân số và đơn vị.
