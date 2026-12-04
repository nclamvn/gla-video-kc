"""DSL viết câu hỏi chẩn đoán. Mỗi file lopN.py gọi K(kc) rồi q(...)."""
QS = []
_CUR = [None]


def K(kc):
    _CUR[0] = kc


def q(muc, hoi, dung, sai, giai, t=None):
    """muc: de | vua | kho; dung: phương án đúng (chữ hiển thị);
    sai: [(chữ, mã lỗi L1..Ln hoặc 'khac')]; t: biểu thức Python tính lại đáp án
    (số, Fraction hoặc chuỗi phải trùng hệt phương án đúng)."""
    QS.append(dict(kc=_CUR[0], muc=muc, hoi=hoi, dung=dung, sai=list(sai), giai=giai, tinh=t))
