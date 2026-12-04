"""Dựng SOT kc_khoa_hoc.json và file Excel nháp từ kc_src.txt."""
import json, re, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))

NGUON = {
 "P_TX": dict(ten="Chương trình môn Tự nhiên và Xã hội (ban hành kèm Thông tư 32/2018/TT-BGDĐT), bản đăng lại", url="https://thuviengiaoan.com/chuong-trinh-giao-duc-pho-thong-mon-tu-nhien-va-xa-hoi-18220/", loai="chương trình", muc_do="đã đọc"),
 "P_KH": dict(ten="Chương trình môn Khoa học (ban hành kèm Thông tư 32/2018/TT-BGDĐT), bản đăng lại", url="https://hoatieu.vn/chuong-trinh-giao-duc-pho-thong-tong-the-mon-khoa-hoc-161498", loai="chương trình", muc_do="đã đọc"),
 "B_KH4": dict(ten="Mục lục Khoa học 4, bộ Kết nối tri thức", url="https://vietjack.com/khoa-hoc-4-kn/index.jsp", loai="mục lục sách", muc_do="đã đọc"),
 "B_KH5": dict(ten="Mục lục Khoa học 5, bộ Kết nối tri thức", url="https://vietjack.com/khoa-hoc-5-kn/index.jsp", loai="mục lục sách", muc_do="đã đọc"),
 "M_MOSART": dict(ten="MOSART: danh sách quan niệm sai phổ biến (Harvard-Smithsonian Center for Astrophysics, tài trợ NSF)", url="https://waps.cfa.harvard.edu/mosart/misconceptions.php", loai="quan niệm sai", muc_do="đã đọc"),
 "M_BP_PLANT": dict(ten="Common Misconceptions about Plants, Beyond Penguins and Polar Bears (Ohio State University), dẫn Barman và cộng sự 2006", url="https://beyondpenguins.ehe.osu.edu/?p=2290", loai="quan niệm sai", muc_do="đã đọc"),
 "M_BP_DAY": dict(ten="Common Misconceptions about Day and Night, Seasons, Beyond Penguins and Polar Bears (Ohio State University), dẫn Baxter 1989", url="https://beyondpenguins.ehe.osu.edu/?p=524", loai="quan niệm sai", muc_do="đã đọc"),
 "M_EARTH": dict(ten="Nobes, Martin, Panagiotaki: Is the world round or flat? Children's understanding of the earth (UEA); dòng nghiên cứu Vosniadou và Brewer 1992", url="https://research-portal.uea.ac.uk/en/publications/is-the-world-round-or-flat-childrens-understanding-of-the-earth/", loai="quan niệm sai", muc_do="gợi ý, chưa đọc toàn văn"),
 "M_DUNLOP": dict(ten="Dunlop 2000, How children observe the universe, PASA 17(2)", url="https://www.atnf.csiro.au/pasa/17_2/dunlop/index.html", loai="quan niệm sai", muc_do="gợi ý, chưa đọc toàn văn"),
 "M_DRIVER": dict(ten="Driver, Squires, Rushworth, Wood-Robinson: Making Sense of Secondary Science: Research into children's ideas (Routledge)", url="https://www.routledge.com/Making-Sense-of-Secondary-Science-Research-into-childrens-ideas/Driver-Squires-Rushworth-Wood-Robinson/p/book/9781138814479", loai="quan niệm sai", muc_do="gợi ý, chưa đối chiếu trang"),
 "M_GLAUERT": dict(ten="Glauert 2009, How young children understand electric circuits (UCL Discovery)", url="https://discovery.ucl.ac.uk/1502790/1/Glauert2009How_children_understand1025.pdf", loai="quan niệm sai", muc_do="gợi ý, chưa đọc toàn văn"),
 "M_EXPLORIFY": dict(ten="Explorify (Wellcome): Electricity, tackle the tricky bits", url="https://explorify.wellcome.ac.uk/teacher-support/science-teaching-support/electricity-tricky-bits", loai="quan niệm sai", muc_do="gợi ý, chưa đọc toàn văn"),
}

KHUON = {
 "HT": ("Hiện tượng – giải thích", "Mở bằng một hiện tượng quen thuộc và câu hỏi vì sao, kiểm bằng hình hoặc thí nghiệm nhỏ, chốt lời giải thích."),
 "QT": ("Quy trình, vòng đời, chu trình", "Sơ đồ các bước nối bằng mũi tên, hiện dần từng bước; dùng cho vòng tuần hoàn nước, vòng đời, đường đi của thức ăn, máu."),
 "PL": ("Phân loại – so sánh", "Đặt hai hay nhiều nhóm cạnh nhau, đưa từng vật vào đúng nhóm, chốt tiêu chí phân loại."),
 "CT": ("Cấu tạo – chức năng", "Hình vẽ có nhãn, phóng to từng bộ phận và nói nó làm gì; dùng cho cơ thể, cây, mạch điện, quả Địa Cầu."),
 "TN": ("Thí nghiệm an toàn tại nhà", "Dụng cụ có sẵn trong nhà, các bước có số, dự đoán trước rồi xem kết quả; ghi rõ cần người lớn khi có lửa, điện, dao."),
 "AT": ("An toàn và thói quen", "Tình huống có nguy cơ, nhân vật chọn cách làm, so cách nên và không nên, chốt quy tắc dễ nhớ."),
 "XH": ("Đời sống – xã hội", "Kể chuyện qua gia đình Mai, Tũn và bà nội; giới thiệu, nêu ý nghĩa, gợi cách ứng xử; câu hỏi cuối liên hệ bản thân."),
}

LOP_INFO = {1: ("Tự nhiên và Xã hội", "P_TX"), 2: ("Tự nhiên và Xã hội", "P_TX"), 3: ("Tự nhiên và Xã hội", "P_TX"),
            4: ("Khoa học", "P_KH"), 5: ("Khoa học", "P_KH")}
CHUDE = {"GD": "Gia đình", "TR": "Trường học", "CD": "Cộng đồng địa phương", "TV": "Thực vật và động vật",
         "CN": "Con người và sức khỏe", "TD": "Trái Đất và bầu trời",
         "CHAT": "Chất", "NL": "Năng lượng", "TVDV": "Thực vật và động vật", "NAM": "Nấm, vi khuẩn", "VK": "Nấm, vi khuẩn",
         "SVMT": "Sinh vật và môi trường"}

# Tên bài sách Kết nối tri thức (lấy từ mục lục đã đọc). Lớp 4 có số bài; lớp 5 trang mục lục không đánh số nên chỉ ghi tên.
KH4 = {1: "Tính chất của nước và nước với cuộc sống", 2: "Sự chuyển thể của nước và vòng tuần hoàn của nước trong tự nhiên",
       3: "Sự ô nhiễm và bảo vệ nguồn nước. Một số cách làm sạch nước", 4: "Không khí có ở đâu? Tính chất và thành phần của không khí",
       5: "Vai trò của không khí và bảo vệ bầu không khí trong lành", 6: "Gió, bão và phòng chống bão", 8: "Ánh sáng và sự truyền ánh sáng",
       9: "Vai trò của ánh sáng", 10: "Âm thanh và sự truyền âm thanh", 11: "Âm thanh trong cuộc sống", 12: "Nhiệt độ và sự truyền nhiệt",
       13: "Vật dẫn nhiệt tốt, vật dẫn nhiệt kém", 15: "Thực vật cần gì để sống", 16: "Động vật cần gì để sống?", 17: "Chăm sóc cây trồng, vật nuôi",
       19: "Đặc điểm chung của nấm", 20: "Nấm ăn và nấm trong chế biến thực phẩm", 21: "Nấm gây hỏng thực phẩm và nấm độc",
       23: "Vai trò của chất dinh dưỡng với cơ thể", 24: "Chế độ ăn uống cân bằng", 25: "Một số bệnh liên quan đến dinh dưỡng",
       26: "Thực phẩm an toàn", 27: "Phòng tránh đuối nước", 29: "Chuỗi thức ăn trong tự nhiên", 30: "Vai trò của thực vật trong chuỗi thức ăn"}
KH5 = {"KH_05_CHAT_DAT": "Thành phần và vai trò của đất đối với cây trồng", "KH_05_CHAT_DAT_BAOVE": "Ô nhiễm, xói mòn đất và bảo vệ môi trường đất",
       "KH_05_CHAT_HONHOP": "Hỗn hợp và dung dịch", "KH_05_CHAT_TACHMUOI": "Hỗn hợp và dung dịch",
       "KH_05_CHAT_BATRANGTHAI": "Đặc điểm của chất ở trạng thái rắn, lỏng, khí. Sự biến đổi trạng thái của chất",
       "KH_05_CHAT_BIENDOIHOAHOC": "Sự biến đổi hoá học của chất", "KH_05_NL_VAITRO": "Vai trò của năng lượng",
       "KH_05_NL_MACHDIEN": "Mạch điện đơn giản. Vật dẫn điện và vật cách điện", "KH_05_NL_DANDIEN": "Mạch điện đơn giản. Vật dẫn điện và vật cách điện",
       "KH_05_NL_ANTOANDIEN": "Sử dụng năng lượng điện", "KH_05_NL_CHATDOT": "Năng lượng chất đốt", "KH_05_NL_CHATDOT_ANTOAN": "Năng lượng chất đốt",
       "KH_05_NL_MATTROI_GIO_NUOC": "Sử dụng năng lượng mặt trời, năng lượng gió, năng lượng nước chảy",
       "KH_05_TVDV_HOA": "Sinh sản của thực vật có hoa", "KH_05_TVDV_THUPHAN": "Sinh sản của thực vật có hoa", "KH_05_TVDV_SINHDUONG": "Sinh sản của thực vật có hoa",
       "KH_05_TVDV_CAYCON": "Sự phát triển của cây con", "KH_05_TVDV_DV_SINHSAN": "Sinh sản của động vật", "KH_05_TVDV_VONGDOI": "Vòng đời và sự phát triển của động vật",
       "KH_05_VK_DACDIEM": "Vi khuẩn xung quanh chúng ta", "KH_05_VK_COLOI": "Vi khuẩn có ích trong chế biến thực phẩm",
       "KH_05_VK_COHAI": "Vi khuẩn gây bệnh ở người và cách phòng tránh", "KH_05_CN_HINHTHANH": "Sự hình thành cơ thể người",
       "KH_05_CN_GIAIDOAN": "Các giai đoạn phát triển chính của con người", "KH_05_CN_NAMNU": "Nam và nữ", "KH_05_CN_DAYTHI": "Chăm sóc sức khoẻ tuổi dậy thì",
       "KH_05_CN_XAMHAI": "Phòng tránh bị xâm hại", "KH_05_SVMT_CHUCNANG": "Chức năng của môi trường đối với sinh vật",
       "KH_05_SVMT_TACDONG": "Tác động của con người và một số biện pháp bảo vệ môi trường"}

NHAY_CAM = {"TX_01_CN_VUNGRIENGTU", "KH_05_CN_HINHTHANH", "KH_05_CN_DAYTHI", "KH_05_CN_XAMHAI", "TX_03_CN_CHATCOHAI"}
HOAT_DONG = {"TX_03_TR_KHAOSAT_ANTOAN"}  # yêu cầu chủ yếu là hoạt động nhóm; video chỉ hướng dẫn cách làm


def parse():
    kcs = []
    for ln in open(os.path.join(HERE, "kc_src.txt"), encoding="utf-8"):
        ln = ln.rstrip("\n")
        if not ln.strip() or ln.startswith("#"):
            continue
        f = [x.strip() for x in ln.split("|")]
        assert len(f) == 7, (len(f), ln)
        ma, ten, yccd, tq, khuon, bai, loi = f
        m = re.match(r"(TX|KH)_0(\d)_([A-Z]+)_", ma)
        lop = int(m.group(2)); cd = m.group(3)
        mon, nguon_ct = LOP_INFO[lop]
        nguon = [nguon_ct]
        sach = None
        if lop == 4 and bai:
            n = int(bai.split()[1]); sach = f"Bài {n}. {KH4[n]}"; nguon.append("B_KH4")
        if lop == 5:
            sach = KH5.get(ma); nguon.append("B_KH5")
        loi_list = []
        for item in [x.strip() for x in loi.split(";") if x.strip()] if loi else []:
            pass
        # quan niệm sai: tách theo '} ;' để giữ nguồn có dấu ';' bên trong {}
        for mm in re.finditer(r"([^;{}]+?)\s*\{([^}]*)\}", loi):
            txt = mm.group(1).strip(" ;"); src = [s.strip() for s in mm.group(2).split(";") if s.strip()]
            src = [] if src == ["AI"] else src
            loi_list.append(dict(noi_dung=txt, nguon=src, trang_thai="Nháp AI, chờ giáo viên duyệt"))
        kcs.append(dict(ma=ma, ten=ten, mon=mon, lop=lop, chu_de=CHUDE[cd], yccd=yccd,
                        tien_quyet=[x.strip() for x in tq.split(";") if x.strip()], khuon=khuon,
                        bai_sach_kntt=sach, nguon=nguon, quan_niem_sai=loi_list,
                        co=(["nhạy cảm: cần duyệt kĩ lời và hình"] if ma in NHAY_CAM else []) + (["chủ yếu là hoạt động nhóm: video chỉ hướng dẫn cách làm"] if ma in HOAT_DONG else []),
                        nguoi_dien="Nháp AI, chờ Tú Uyên duyệt"))
    return kcs


def main():
    kcs = parse()
    sot = dict(_doc="SOT danh mục KC Khoa học tiểu học (Tự nhiên và Xã hội lớp 1–3, Khoa học lớp 4–5). Nháp AI, chờ Tú Uyên duyệt. Dựng từ kc_src.txt bằng build.py.",
               ngay="2026-12-04", khuon={k: dict(ten=v[0], mo_ta=v[1]) for k, v in KHUON.items()}, nguon=NGUON, kc=kcs)
    json.dump(sot, open(os.path.join(HERE, "kc_khoa_hoc.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    A = "Arial"; H = Font(name=A, bold=True, color="FFFFFF"); HF = PatternFill("solid", fgColor="3D295C")
    N = Font(name=A); B = Font(name=A, bold=True); WR = Alignment(wrap_text=True, vertical="top")
    YEL = PatternFill("solid", fgColor="FFF7D6")
    wb = Workbook()

    ws = wb.active; ws.title = "Hướng dẫn"
    rows = ["Danh mục KC Khoa học tiểu học: NHÁP AI, CHỜ TÚ UYÊN DUYỆT",
            "Phạm vi: Tự nhiên và Xã hội lớp 1–3, Khoa học lớp 4–5 theo Chương trình GDPT 2018. Lịch sử và Địa lí lớp 4–5 là môn khác, không có ở đây.",
            "Mỗi dòng ở sheet 'Danh mục KC' là một KC lá, vừa một video khái niệm ≤90 giây. Mỗi quan niệm sai là thêm một video lỗi 30–60 giây.",
            "Cột vàng là cột cần điền: Duyệt (Đạt / Sửa / Bỏ / Gộp) và Góp ý.",
            "Quan niệm sai có nguồn ghi mã nguồn (xem sheet Nguồn). 'Nháp AI' nghĩa là chưa tìm được tài liệu; giáo viên xác nhận theo kinh nghiệm hoặc bỏ.",
            "Mức độ nguồn: 'đã đọc' là trang đã mở và thấy ý đó; 'gợi ý' là tài liệu nghiên cứu quen biết nhưng chưa đối chiếu trang.",
            "Cột Cờ: KC nhạy cảm (vùng riêng tư, sinh sản, dậy thì, xâm hại, chất gây nghiện) cần duyệt kĩ lời và hình trước khi dựng.",
            "Bài sách: lớp 4–5 ghi tên bài bộ Kết nối tri thức để đối chiếu; lớp 1–3 và hai bộ sách còn lại chưa đối chiếu.",
            "SOT là kc_khoa_hoc.json; file Excel này dựng lại từ SOT, sửa ở SOT rồi chạy build.py."]
    for i, r in enumerate(rows, 1):
        c = ws.cell(i, 1, r); c.font = Font(name=A, bold=(i == 1), size=13 if i == 1 else 11); c.alignment = WR
    ws.column_dimensions["A"].width = 120

    ws = wb.create_sheet("Danh mục KC")
    hdr = ["STT", "Mã KC", "Môn", "Lớp", "Chủ đề", "Tên KC", "Yêu cầu cần đạt (tóm tắt)", "KC tiên quyết", "Khuôn video",
           "Quan niệm sai 1", "Nguồn 1", "Quan niệm sai 2", "Nguồn 2", "Quan niệm sai 3", "Nguồn 3",
           "Bài sách KNTT", "Nguồn chương trình", "Cờ", "Video khái niệm", "Video lỗi", "Tổng video", "Người điền", "Duyệt (Đạt/Sửa/Bỏ/Gộp)", "Góp ý"]
    for j, h in enumerate(hdr, 1):
        c = ws.cell(1, j, h); c.font = H; c.fill = HF; c.alignment = Alignment(wrap_text=True, vertical="center")
    for i, k in enumerate(kcs, 2):
        q = k["quan_niem_sai"] + [None] * 3
        vals = [i - 1, k["ma"], k["mon"], k["lop"], k["chu_de"], k["ten"], k["yccd"], "; ".join(k["tien_quyet"]),
                f'{k["khuon"]} · {KHUON[k["khuon"]][0]}']
        for t in q[:3]:
            vals += [t["noi_dung"], ("; ".join(t["nguon"]) if t["nguon"] else "Nháp AI")] if t else [None, None]
        vals += [k["bai_sach_kntt"], k["nguon"][0], "; ".join(k["co"]) or None, 1,
                 f'=COUNTA(J{i},L{i},N{i})', f"=S{i}+T{i}", k["nguoi_dien"], None, None]
        for j, v in enumerate(vals, 1):
            c = ws.cell(i, j, v); c.font = N; c.alignment = WR
            if j >= 23: c.fill = YEL
    widths = [5, 30, 14, 5, 18, 34, 54, 30, 22, 34, 14, 34, 14, 34, 14, 34, 10, 26, 9, 8, 8, 22, 14, 34]
    for j, w in enumerate(widths, 1): ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = "C2"; ws.auto_filter.ref = f"A1:{get_column_letter(len(hdr))}{len(kcs)+1}"
    last = len(kcs) + 1

    ws = wb.create_sheet("Tổng hợp", 1)
    ws["A1"] = "Tổng hợp danh mục KC Khoa học (công thức đếm từ sheet Danh mục KC)"; ws["A1"].font = Font(name=A, bold=True, size=13)
    hdr2 = ["Lớp", "Môn", "Số KC", "Số quan niệm sai", "Tổng video ước tính"]
    for j, h in enumerate(hdr2, 1):
        c = ws.cell(3, j, h); c.font = H; c.fill = HF
    D = "'Danh mục KC'"
    for i, lop in enumerate(range(1, 6), 4):
        for j, v in enumerate([lop, LOP_INFO[lop][0], f'=COUNTIF({D}!D2:D{last},A{i})', f'=SUMIF({D}!D2:D{last},A{i},{D}!T2:T{last})', f"=C{i}+D{i}"], 1):
            c = ws.cell(i, j, v); c.font = N
    for j, v in enumerate(["Cộng", None, "=SUM(C4:C8)", "=SUM(D4:D8)", "=SUM(E4:E8)"], 1):
        c = ws.cell(9, j, v); c.font = B
    ws.cell(11, 1, "Khuôn video").font = B; ws.cell(11, 2, "Mô tả").font = B; ws.cell(11, 3, "Số KC").font = B
    for i, (k, v) in enumerate(KHUON.items(), 12):
        ws.cell(i, 1, f"{k} · {v[0]}").font = N; c = ws.cell(i, 2, v[1]); c.font = N; c.alignment = WR
        ws.cell(i, 3, f'=COUNTIF({D}!I2:I{last},"{k} ·*")').font = N
    for col, w in zip("ABCDE", [30, 70, 10, 16, 20]): ws.column_dimensions[col].width = w

    ws = wb.create_sheet("Nguồn")
    for j, h in enumerate(["Mã nguồn", "Tên", "Loại", "Mức độ", "Đường dẫn"], 1):
        c = ws.cell(1, j, h); c.font = H; c.fill = HF
    for i, (k, v) in enumerate(NGUON.items(), 2):
        for j, x in enumerate([k, v["ten"], v["loai"], v["muc_do"], v["url"]], 1):
            c = ws.cell(i, j, x); c.font = N; c.alignment = WR
    for col, w in zip("ABCDE", [14, 70, 16, 24, 70]): ws.column_dimensions[col].width = w

    wb.move_sheet("Hướng dẫn", -10)
    wb.save(os.path.join(HERE, "Danh_muc_KC_Khoa_hoc_lop1-5_nhap.xlsx"))
    print("KC:", len(kcs))


if __name__ == "__main__":
    main()
