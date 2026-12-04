# Bài kiểm "răng": luật phải cắn đúng chỗ và không cắn nhầm. Chạy: python3 tu_kiem_rang.py
from kiem_thuat_ngu import kiem
cases = [
 # (lớp, câu, phải có khớp (nhóm, chữ) , không được có khớp chữ)
 (3, "Một phần hai chiếc bánh. Vẽ trên tia số.", [], ["tia số", "tia"]),
 (3, "Diện tích 6 xăng-ti-mét vuông.", [], ["mét vuông"]),
 (3, "Tử số là 1, đây là phân số.", [("thay_theo_lop", "Tử số"), ("thay_theo_lop", "phân số")], []),
 (4, "Khối hộp chữ nhật, còn gọi hình hộp chữ nhật.", [("thay_theo_lop", "hình hộp chữ nhật")], []),
 (5, "Thể tích hình hộp chữ nhật.", [], ["hình hộp chữ nhật"]),
 (4, "Tìm ƯCLN rồi rút gọn.", [("cam_tieu_hoc", "ƯCLN")], []),
 (4, "Một thế kỷ có 100 năm, đo bằng xen-ti-mét.", [("chinh_ta", "thế kỷ"), ("chinh_ta", "xen-ti-mét")], []),
 (2, "Vẽ một tia từ điểm A.", [("cam_tieu_hoc", "tia")], []),
 (4, "Tìm x biết x + 3 = 7.", [("nen_thay", "Tìm x")], []),
 (4, "Quy đồng mẫu số chung nhỏ nhất.", [("cam_tieu_hoc", "mẫu số chung nhỏ nhất")], []),
 (4, "Cộng tử số với tử số.", [], ["Cộng tử"]),
]
ok = True
for lop, txt, must, mustnot in cases:
    kq = kiem({"lop": lop, "canh": [{"id": 1, "loi_doc": txt}]})
    got = {(x['nhom'], x['khop']) for x in kq}; texts = {x['khop'] for x in kq}
    miss = [m for m in must if m not in got]; bad = [b for b in mustnot if b in texts]
    st = "ĐẠT" if not miss and not bad else "HỎNG"; ok &= st == "ĐẠT"
    print(f"[{st}] lớp {lop}: {txt}" + (f" | thiếu {miss}" if miss else "") + (f" | cắn nhầm {bad}" if bad else ""))
print("Tất cả đạt" if ok else "CÓ CA HỎNG"); raise SystemExit(0 if ok else 1)
