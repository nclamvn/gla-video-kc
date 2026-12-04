from _dsl import K, q

F = 'Fraction'


def d(x):
    """Biểu thức Fraction từ chuỗi số thập phân kiểu Việt (dấu phẩy)."""
    return f"Fraction('{x.replace(',', '.')}')"


K('TH_05_SO_STN_ONTAP_DOCVIET')
q('de', 'Số 15 040 300 đọc là gì?', 'mười lăm triệu không trăm bốn mươi nghìn ba trăm', [('một trăm năm mươi tư nghìn ba trăm', 'L1'), ('mười lăm triệu bốn trăm nghìn ba trăm', 'L1')], 'Tách lớp: 15 | 040 | 300.')
q('vua', 'Chọn dấu đúng: 7 089 999 ... 7 090 000', '7 089 999 < 7 090 000', [('7 089 999 > 7 090 000', 'L2'), ('7 089 999 = 7 090 000', 'khac')], 'So từ hàng lớn: đến hàng chục nghìn 8 bé hơn 9.')
q('kho', 'Số lớn nhất trong 3 456 789, 3 465 789, 3 456 879, 3 465 798 là số nào?', '3 465 798', [('3 456 879', 'L2'), ('3 465 789', 'L2'), ('3 456 789', 'khac')], 'So từ hàng triệu xuống: 3 465 798 lớn nhất.', t="f'{max(3456789,3465789,3456879,3465798):,}'.replace(',', ' ')")

K('TH_05_SO_STN_ONTAP_4PHEPTINH')
q('de', 'Tính: 120 + 80 × 5', '520', [('1000', 'L1'), ('600', 'khac')], 'Nhân trước: 80 × 5 = 400; 120 + 400 = 520.', t='120+80*5')
q('vua', 'Tính: 8 160 : 8', '1020', [('102', 'L2'), ('120', 'L2')], '8 : 8 = 1; 1 : 8 được 0; 16 : 8 = 2; 0 : 8 = 0. Được 1020.', t='8160//8')
q('kho', 'Tính hợp lí: 125 × 36 × 8', '36 000', [('4500', 'khac'), ('360 000', 'khac'), ('3600', 'khac')], 'Nhóm 125 × 8 = 1000; 1000 × 36 = 36 000.', t='125*36*8')

K('TH_05_SO_STN_ONTAP_UOCLUONG')
q('de', 'Làm tròn 48 760 đến hàng nghìn được số nào?', '49 000', [('48 800', 'L1'), ('50 000', 'L1')], 'Chữ số hàng trăm 7 lớn hơn 5, làm tròn lên: 49 000.', t='(48760+500)//1000*1000')
q('vua', 'Ước lượng 4 980 × 21 khoảng bao nhiêu?', 'Khoảng 100 000', [('Khoảng 10 000', 'L1'), ('Khoảng 1 000 000', 'L1')], '4 980 gần 5000, 21 gần 20: 5000 × 20 = 100 000.', t="f'Khoảng {round(4980,-3)*round(21,-1):,}'.replace(',', ' ')")
q('kho', 'Làm tròn 1 549 999 đến hàng trăm nghìn được số nào?', '1 500 000', [('1 600 000', 'L1'), ('2 000 000', 'L1'), ('1 550 000', 'L1')], 'Chữ số hàng chục nghìn là 4, làm tròn xuống: 1 500 000.', t="f'{1549999//100000*100000:,}'.replace(',', ' ')")

K('TH_05_SO_BAITOAN_4BUOC')
q('de', 'Cửa hàng có 5 thùng sữa, mỗi thùng 48 hộp. Đã bán 130 hộp, số còn lại chia đều cho 2 quầy. Mỗi quầy có bao nhiêu hộp?', '55 hộp', [('110 hộp', 'L1'), ('240 hộp', 'L1')], 'Có 240 hộp; còn 240 − 130 = 110; mỗi quầy 110 : 2 = 55.', t="f'{(5*48-130)//2} hộp'")
q('vua', 'Mua 4 kg táo giá 35 000 đồng/kg và 3 kg cam giá 28 000 đồng/kg, đưa 300 000 đồng. Được trả lại bao nhiêu?', '76 000 đồng', [('224 000 đồng', 'L1'), ('160 000 đồng', 'L2')], 'Táo 140 000, cam 84 000, tổng 224 000; trả lại 76 000.', t="f'{300000-(4*35000+3*28000):,} đồng'.replace(',', ' ')")
q('kho', '3 người làm xong một việc trong 8 ngày. Muốn xong trong 4 ngày cần bao nhiêu người (sức làm như nhau)?', '6 người', [('24 người', 'L1'), ('1 người', 'L2'), ('12 người', 'khac')], '1 người cần 3 × 8 = 24 ngày; xong trong 4 ngày cần 24 : 4 = 6 người.', t="f'{3*8//4} người'")

K('TH_05_SO_PS_ONTAP_RUTGON')
q('de', 'Rút gọn 18/24 đến tối giản.', '3/4', [('9/12', 'L1'), ('9/8', 'L2')], 'Chia cả tử và mẫu cho 6: 3/4.', t=f'{F}(18,24)')
q('vua', 'Rút gọn 45/60 đến tối giản.', '3/4', [('15/20', 'L1'), ('9/20', 'L2')], 'Chia cả tử và mẫu cho 15: 3/4.', t=f'{F}(45,60)')
q('kho', 'Phân số nào chưa tối giản?', '14/21', [('5/8', 'khac'), ('7/9', 'khac'), ('11/12', 'khac')], '14 và 21 cùng chia hết cho 7.')

K('TH_05_SO_PS_ONTAP_QUYDONG_SS')
q('de', 'Phân số nào lớn hơn: 3/4 hay 5/8?', '3/4', [('5/8 vì mẫu số lớn hơn', 'L1'), ('Bằng nhau', 'khac')], 'Quy đồng: 3/4 = 6/8 > 5/8.', t=f'max({F}(3,4),{F}(5,8))')
q('vua', 'Quy đồng mẫu số 2/5 và 7/15 (mẫu chung 15).', '6/15 và 7/15', [('2/15 và 7/15', 'L2'), ('6/15 và 21/15', 'khac')], '2/5 = 6/15.')
q('kho', 'Xếp từ bé đến lớn: 1/2, 3/8, 3/4.', '3/8, 1/2, 3/4', [('3/4, 3/8, 1/2', 'L1'), ('1/2, 3/8, 3/4', 'khac')], 'Mẫu 8: 4/8, 3/8, 6/8. Thứ tự: 3/8, 4/8, 6/8.')

K('TH_05_SO_PS_CONGTRU_TICH_MS')
q('de', 'Tính: 1/2 + 1/3', '5/6', [('2/6', 'L1'), ('2/5', 'L2')], 'Mẫu chung 2 × 3 = 6: 3/6 + 2/6 = 5/6.', t=f'{F}(1,2)+{F}(1,3)')
q('vua', 'Tính: 3/4 − 2/5', '7/20', [('1/20', 'L1'), ('5/20', 'khac')], 'Mẫu chung 20: 15/20 − 8/20 = 7/20.', t=f'{F}(3,4)-{F}(2,5)')
q('kho', 'Tính: 2/3 + 1/4', '11/12', [('3/12', 'L1'), ('3/7', 'L2'), ('8/12', 'khac')], 'Mẫu chung 12: 8/12 + 3/12 = 11/12.', t=f'{F}(2,3)+{F}(1,4)')

K('TH_05_SO_PS_THAPPHAN')
q('de', 'Phân số nào là phân số thập phân?', '25/100', [('25/40', 'khac'), ('Không có phân số nào', 'L1')], 'Phân số có mẫu số là 10, 100, 1000,... là phân số thập phân.')
q('vua', 'Viết 27/10 dưới dạng hỗn số.', '2 7/10', [('7 2/10', 'L2'), ('27 1/10', 'L2')], '27 : 10 = 2 dư 7: 2 7/10.')
q('kho', 'Viết 315/100 dưới dạng hỗn số.', '3 15/100', [('31 5/100', 'L2'), ('15 3/100', 'L2'), ('3 5/100', 'khac')], '315 : 100 = 3 dư 15.')

K('TH_05_SO_BAITOAN_PS_L5')
q('de', 'Một bể chứa 600 l nước, đã dùng 3/5 lượng nước. Đã dùng bao nhiêu lít?', '360 l', [('1000 l', 'L1'), ('240 l', 'khac')], '600 : 5 × 3 = 360 l.', t="f'{600//5*3} l'")
q('vua', 'Lớp có 35 bạn, 2/7 số bạn là nam. Có bao nhiêu bạn nữ?', '25 bạn', [('10 bạn', 'khac'), ('122 bạn', 'L1')], 'Nam: 35 : 7 × 2 = 10; nữ: 35 − 10 = 25.', t="f'{35-35//7*2} bạn'")
q('kho', 'Quãng đường 48 km, ngày đầu đi 1/4, ngày thứ hai đi 1/3 quãng đường. Còn lại bao nhiêu ki-lô-mét?', '20 km', [('28 km', 'khac'), ('336 km', 'L1'), ('41 km', 'khac')], 'Đã đi 12 + 16 = 28 km; còn 48 − 28 = 20 km.', t="f'{48-48//4-48//3} km'")

K('TH_05_SO_PS_CONG_L5')
q('de', 'Tính: 1/4 + 3/8', '5/8', [('4/12', 'L1'), ('4/8', 'khac')], '1/4 = 2/8; 2/8 + 3/8 = 5/8.', t=f'{F}(1,4)+{F}(3,8)')
q('vua', 'Tính: 1/2 + 1/6 + 1/3', '1', [('3/11', 'L1'), ('5/6', 'khac')], 'Mẫu 6: 3/6 + 1/6 + 2/6 = 6/6 = 1.', t=f'{F}(1,2)+{F}(1,6)+{F}(1,3)')
q('kho', 'Tính: 3/10 + 2/5', '7/10', [('5/15', 'L1'), ('5/10', 'khac'), ('7/5', 'khac')], '2/5 = 4/10; 3/10 + 4/10 = 7/10.', t=f'{F}(3,10)+{F}(2,5)')

K('TH_05_SO_PS_TRU_L5')
q('de', 'Tính: 5/6 − 1/2', '2/6', [('4/4', 'L1'), ('4/6', 'khac')], '1/2 = 3/6; 5/6 − 3/6 = 2/6.', t=f'{F}(5,6)-{F}(1,2)')
q('vua', 'Tính: 7/12 − 1/4', '4/12', [('6/8', 'L1'), ('6/12', 'khac')], '1/4 = 3/12; 7/12 − 3/12 = 4/12.', t=f'{F}(7,12)-{F}(1,4)')
q('kho', 'Tính: 1 − 3/8', '5/8', [('2/8', 'L1'), ('3/8', 'khac'), ('1/8', 'khac')], '1 = 8/8; 8/8 − 3/8 = 5/8.', t=f'1-{F}(3,8)')

K('TH_05_SO_PS_NHAN_L5')
q('de', 'Tính: 1/4 × 3/4', '3/16', [('3/4', 'L1'), ('4/8', 'khac')], 'Tử nhân tử, mẫu nhân mẫu: 3/16. Không giữ nguyên mẫu số.', t=f'{F}(1,4)*{F}(3,4)')
q('vua', 'Tính: 2/3 × 3/4', '6/12', [('6/4', 'L1'), ('8/9', 'khac')], '2 × 3 / 3 × 4 = 6/12.', t=f'{F}(2,3)*{F}(3,4)')
q('kho', 'Tính: 4 × 2/9', '8/9', [('8/36', 'khac'), ('6/9', 'khac'), ('8/9 × 4', 'khac')], '4 × 2/9 = 8/9.', t=f'4*{F}(2,9)')

K('TH_05_SO_PS_CHIA_L5')
q('de', 'Tính: 3/4 : 1/2', '6/4', [('2/3', 'L1'), ('3/8', 'khac')], '3/4 × 2/1 = 6/4.', t=f'{F}(3,4)/{F}(1,2)')
q('vua', 'Tính: 2/5 : 4/3', '6/20', [('20/6', 'L1'), ('8/15', 'khac')], '2/5 × 3/4 = 6/20.', t=f'{F}(2,5)/{F}(4,3)')
q('kho', 'Có 3/2 l nước chia vào các chai 1/4 l. Được mấy chai?', '6 chai', [('1/6 chai', 'L1'), ('3/8 chai', 'khac'), ('4 chai', 'khac')], '3/2 : 1/4 = 3/2 × 4 = 6 chai.', t=f'{F}(3,2)/{F}(1,4)')

K('TH_05_SO_STP_DOCVIET')
q('de', 'Số 3,05 đọc là gì?', 'ba phẩy không năm', [('ba phẩy năm', 'L1'), ('ba mươi lăm', 'khac')], 'Phần thập phân 05: đọc là "không năm".')
q('vua', 'Số "hai phẩy không bảy" viết là gì?', '2,07', [('2,7', 'L2'), ('207', 'khac')], 'Phần thập phân có hai chữ số 0 và 7: 2,07.', t=d('2,07'))
q('kho', 'Số gồm 12 đơn vị, 4 phần trăm viết là gì?', '12,04', [('12,4', 'L2'), ('12,004', 'khac'), ('124', 'khac')], 'Hàng phần mười là 0, hàng phần trăm là 4: 12,04.', t=f"12+{F}(4,100)")

K('TH_05_SO_STP_CAUTAO')
q('de', 'Trong số 45,26, chữ số 2 thuộc hàng nào?', 'Hàng phần mười', [('Hàng chục', 'L1'), ('Hàng phần trăm', 'khac')], 'Chữ số ngay sau dấu phẩy là hàng phần mười.')
q('vua', 'Trong số 0,58, chữ số nào có giá trị lớn hơn: 5 hay 8?', 'Chữ số 5', [('Chữ số 8 vì xa dấu phẩy hơn', 'L2'), ('Bằng nhau', 'khac')], '5 ở hàng phần mười (5/10), 8 ở hàng phần trăm (8/100).', t="f'Chữ số {5 if Fraction(5,10) > Fraction(8,100) else 8}'")
q('kho', 'Số 7,4 có phần nguyên và phần thập phân là gì?', 'Phần nguyên 7, phần thập phân 4 phần mười', [('Phần nguyên 4, phần thập phân 7', 'khac'), ('Phần nguyên 7, phần thập phân 4 chục', 'L1')], 'Bên trái dấu phẩy là phần nguyên, bên phải là phần thập phân.')

K('TH_05_SO_STP_DOLUONG')
q('de', 'Viết 2 m 5 cm dưới dạng số đo bằng mét.', '2,05 m', [('2,5 m', 'L1'), ('25 m', 'khac')], '5 cm = 0,05 m nên 2 m 5 cm = 2,05 m.', t=f"2+{F}(5,100)")
q('vua', 'Viết 3 kg 250 g dưới dạng số đo bằng ki-lô-gam.', '3,25 kg', [('3,250 g', 'khac'), ('32,5 kg', 'khac')], '250 g = 0,25 kg.', t=f"3+{F}(250,1000)")
q('kho', 'Viết 4 m 7 dm dưới dạng số đo bằng mét.', '4,7 m', [('4,07 m', 'L1'), ('47 m', 'khac'), ('4,007 m', 'khac')], '7 dm = 0,7 m.', t=f"4+{F}(7,10)")

K('TH_05_SO_STP_SOSANH')
q('de', 'Chọn dấu đúng: 2,15 ... 2,5', '2,15 < 2,5', [('2,15 > 2,5', 'L1'), ('2,15 = 2,5', 'khac')], 'So hàng phần mười: 1 < 5. Số chữ số thập phân nhiều hơn không có nghĩa là lớn hơn.')
q('vua', 'Số nào lớn hơn: 0,9 hay 0,85?', '0,9', [('0,85', 'L2'), ('Bằng nhau', 'khac')], '0,9 = 0,90 > 0,85.', t=f"max({d('0,9')},{d('0,85')})")
q('kho', 'Chọn dấu đúng: 3,40 ... 3,4', '3,40 = 3,4', [('3,40 > 3,4', 'L1'), ('3,40 < 3,4', 'khac')], 'Thêm chữ số 0 ở tận cùng phần thập phân không đổi giá trị.')

K('TH_05_SO_STP_SAPXEP')
q('de', 'Xếp từ bé đến lớn: 4,5; 4,05; 4,15.', '4,05; 4,15; 4,5', [('4,5; 4,05; 4,15', 'L1'), ('4,5; 4,15; 4,05', 'khac')], 'Viết cùng số chữ số: 4,50; 4,05; 4,15.')
q('vua', 'Xếp từ lớn đến bé: 0,7; 0,65; 0,8; 0,75.', '0,8; 0,75; 0,7; 0,65', [('0,75; 0,65; 0,8; 0,7', 'L1'), ('0,65; 0,7; 0,75; 0,8', 'khac')], 'Viết thành 0,70; 0,65; 0,80; 0,75 rồi so.')
q('kho', 'Chiều cao (m) của 4 bạn: 1,4; 1,38; 1,45; 1,5. Ai cao nhất có chiều cao bao nhiêu?', '1,5 m', [('1,45 m', 'L1'), ('1,38 m', 'L1'), ('1,4 m', 'khac')], '1,50 > 1,45 > 1,40 > 1,38.', t=f"max({d('1,4')},{d('1,38')},{d('1,45')},{d('1,5')})")

K('TH_05_SO_STP_LAMTRON')
q('de', 'Làm tròn 7,6 đến số tự nhiên gần nhất.', '8', [('7', 'L1'), ('7,6', 'khac')], 'Chữ số phần mười 6 lớn hơn 5, làm tròn lên: 8.', t="int(Fraction('7.6')+Fraction(1,2))")
q('vua', 'Làm tròn 3,45 đến hàng phần mười.', '3,5', [('3,4', 'L2'), ('3', 'L1')], 'Chữ số hàng phần trăm là 5, làm tròn lên: 3,5.', t="Fraction(int(Fraction('3.45')*10+Fraction(1,2)),10)")
q('kho', 'Làm tròn 12,348 đến hàng phần trăm.', '12,35', [('12,34', 'L1'), ('12,3', 'L1'), ('12,4', 'khac')], 'Chữ số hàng phần nghìn là 8, làm tròn lên: 12,35.', t="Fraction(int(Fraction('12.348')*100+Fraction(1,2)),100)")

K('TH_05_SO_STP_NHAN')
q('de', 'Tính: 2,5 × 3', '7,5', [('75', 'L1'), ('0,75', 'L1')], '25 × 3 = 75, có một chữ số thập phân: 7,5.', t=f"{d('2,5')}*3")
q('vua', 'Tính: 1,2 × 0,4', '0,48', [('4,8', 'L1'), ('1,6', 'khac')], '12 × 4 = 48; tổng hai chữ số thập phân: 0,48.', t=f"{d('1,2')}*{d('0,4')}")
q('kho', 'Tính: 1,25 × 0,4', '0,5', [('5', 'L2'), ('50', 'L1'), ('0,05', 'khac')], '125 × 4 = 500; tổng ba chữ số thập phân: 0,500 = 0,5.', t=f"{d('1,25')}*{d('0,4')}")

K('TH_05_SO_STP_CHIA')
q('de', 'Tính: 7,2 : 3', '2,4', [('24', 'L2'), ('0,24', 'L2')], '72 : 3 = 24; số bị chia có một chữ số thập phân: 2,4.', t=f"{d('7,2')}/3")
q('vua', 'Tính: 4,8 : 0,4', '12', [('1,2', 'L1'), ('0,12', 'L2')], 'Dời dấu phẩy cả hai số sang phải một chữ số: 48 : 4 = 12.', t=f"{d('4,8')}/{d('0,4')}")
q('kho', 'Tính: 9 : 0,25', '36', [('3,6', 'L1'), ('0,36', 'L2'), ('2,25', 'khac')], '9 : 0,25 = 900 : 25 = 36.', t=f"9/{d('0,25')}")

K('TH_05_SO_STP_TINHCHAT')
q('de', 'Tính nhanh: 2,5 × 7 × 4', '70', [('17,5', 'khac'), ('7', 'khac')], '2,5 × 4 = 10; 10 × 7 = 70.', t=f"{d('2,5')}*7*4")
q('vua', 'Có thể viết 5,6 − 2,3 = 2,3 − 5,6 không?', 'Không', [('Có, vì đổi chỗ không đổi kết quả', 'L1'), ('Có nếu là số thập phân', 'L1')], 'Phép trừ không có tính chất giao hoán.')
q('kho', 'Tính nhanh: 3,7 × 6 + 3,7 × 4', '37', [('25,8', 'khac'), ('370', 'khac'), ('3,7', 'khac')], '3,7 × (6 + 4) = 3,7 × 10 = 37.', t=f"{d('3,7')}*6+{d('3,7')}*4")

K('TH_05_SO_STP_NHAMNHAN_10')
q('de', 'Tính nhẩm: 3,25 × 10', '32,5', [('3,250', 'L1'), ('0,325', 'L2')], 'Nhân với 10: dời dấu phẩy sang phải một chữ số.', t=f"{d('3,25')}*10")
q('vua', 'Tính nhẩm: 4,7 × 100', '470', [('4,700', 'L1'), ('0,047', 'L2')], 'Dời dấu phẩy sang phải hai chữ số: 470.', t=f"{d('4,7')}*100")
q('kho', 'Tính nhẩm: 56 × 0,1', '5,6', [('560', 'L2'), ('56,1', 'khac'), ('0,56', 'khac')], 'Nhân với 0,1: dời dấu phẩy sang trái một chữ số.', t=f"56*{d('0,1')}")

K('TH_05_SO_STP_NHAMCHIA_10')
q('de', 'Tính nhẩm: 45,6 : 10', '4,56', [('456', 'L1'), ('0,456', 'L2')], 'Chia cho 10: dời dấu phẩy sang trái một chữ số.', t=f"{d('45,6')}/10")
q('vua', 'Tính nhẩm: 8,3 : 100', '0,083', [('830', 'L1'), ('0,83', 'L2')], 'Dời dấu phẩy sang trái hai chữ số: 0,083.', t=f"{d('8,3')}/100")
q('kho', 'Tính nhẩm: 2,7 : 0,1', '27', [('0,27', 'L1'), ('270', 'L2'), ('2,8', 'khac')], 'Chia cho 0,1 bằng nhân với 10: 27.', t=f"{d('2,7')}/{d('0,1')}")

K('TH_05_SO_BAITOAN_STP')
q('de', 'Mỗi chai dầu 1,5 l. 6 chai có bao nhiêu lít?', '9 l', [('90 l', 'L1'), ('9', 'L2')], '1,5 × 6 = 9 l.', t=f"{d('1,5')}*6")
q('vua', 'Tấm vải dài 12,6 m cắt thành 3 đoạn bằng nhau. Mỗi đoạn dài bao nhiêu?', '4,2 m', [('42 m', 'L1'), ('4,2', 'L2')], '12,6 : 3 = 4,2 m.', t=f"{d('12,6')}/3")
q('kho', 'Mua 2,5 kg thịt, mỗi kg 120 000 đồng. Hết bao nhiêu tiền?', '300 000 đồng', [('30 000 đồng', 'L1'), ('300 000', 'L2'), ('3 000 000 đồng', 'L1')], '120 000 × 2,5 = 300 000 đồng.', t=f"f'{{int(120000*{d('2,5')}):,}} đồng'.replace(',', ' ')")

K('TH_05_SO_STP_CONG')
q('de', 'Tính: 3,45 + 2,3', '5,75', [('3,68', 'L1'), ('5,48', 'khac')], 'Đặt thẳng dấu phẩy: 3,45 + 2,30 = 5,75.', t=f"{d('3,45')}+{d('2,3')}")
q('vua', 'Tính: 12,5 + 0,75', '13,25', [('2', 'L1'), ('12,80', 'khac')], '12,50 + 0,75 = 13,25.', t=f"{d('12,5')}+{d('0,75')}")
q('kho', 'Tính: 7 + 0,08', '7,08', [('0,15', 'L1'), ('7,8', 'L1'), ('15', 'khac')], '7,00 + 0,08 = 7,08.', t=f"7+{d('0,08')}")

K('TH_05_SO_STP_TRU')
q('de', 'Tính: 5,4 − 2,35', '3,05', [('3,15', 'L1'), ('2,05', 'khac')], 'Viết 5,40 − 2,35 = 3,05.', t=f"{d('5,4')}-{d('2,35')}")
q('vua', 'Tính: 10 − 3,6', '6,4', [('7,6', 'L1'), ('9,64', 'L2')], '10,0 − 3,6 = 6,4.', t=f"10-{d('3,6')}")
q('kho', 'Tính: 8,25 − 4,7', '3,55', [('7,78', 'L2'), ('4,55', 'khac'), ('3,45', 'khac')], '8,25 − 4,70 = 3,55.', t=f"{d('8,25')}-{d('4,7')}")

K('TH_05_SO_TS_PHANTRAM_KHAINIEM')
q('de', 'Lớp có 12 bạn nam và 18 bạn nữ. Tỉ số của số bạn nam và số bạn nữ là bao nhiêu?', '12 : 18', [('18 : 12', 'L1'), ('12 : 30', 'khac')], 'Tỉ số của a và b là a : b, viết theo đúng thứ tự.')
q('vua', 'Viết 1/4 dưới dạng tỉ số phần trăm.', '25%', [('4%', 'L2'), ('14%', 'khac')], '1/4 = 25/100 = 25%.', t=f'{F}(1,4)*100')
q('kho', 'Có 40 cây, 10 cây là cây cam. Cây cam chiếm bao nhiêu phần trăm?', '25%', [('400%', 'L1'), ('10%', 'khac'), ('40%', 'khac')], '10 : 40 = 0,25 = 25%.', t='10*100//40')

K('TH_05_SO_BAITOAN_TONG_HIEU_TI')
q('de', 'Tổng hai số là 60, tỉ số của chúng là 1/2. Số bé là bao nhiêu?', '20', [('30', 'L1'), ('15', 'khac')], 'Tổng số phần 1 + 2 = 3; số bé = 60 : 3 × 1 = 20.', t='60//3')
q('vua', 'Hiệu hai số là 24, số lớn gấp 3 lần số bé. Số bé là bao nhiêu?', '12', [('8', 'L2'), ('36', 'khac')], 'Hiệu số phần 3 − 1 = 2; số bé = 24 : 2 = 12.', t='24//(3-1)')
q('kho', 'Một lớp có 32 bạn, số nữ bằng 3/5 số nam. Có bao nhiêu bạn nữ?', '12 bạn', [('20 bạn', 'khac'), ('4 bạn', 'khac'), ('19 bạn', 'khac')], 'Tổng số phần 3 + 5 = 8; mỗi phần 32 : 8 = 4; nữ: 4 × 3 = 12.', t="f'{32//(3+5)*3} bạn'")

K('TH_05_SO_TI_LE_BANDO')
q('de', 'Bản đồ tỉ lệ 1 : 1000. Đoạn 5 cm trên bản đồ ứng với bao nhiêu xăng-ti-mét thật?', '5000 cm', [('0,005 cm', 'L1'), ('1005 cm', 'khac')], 'Độ dài thật = 5 × 1000 = 5000 cm.', t="f'{5*1000} cm'")
q('vua', 'Bản đồ tỉ lệ 1 : 100 000. Hai địa điểm cách nhau 3 cm trên bản đồ. Khoảng cách thật là bao nhiêu ki-lô-mét?', '3 km', [('300 000 km', 'L2'), ('30 km', 'L2')], '3 × 100 000 = 300 000 cm = 3 km.', t="f'{3*100000//100000} km'")
q('kho', 'Quãng đường thật 20 km. Trên bản đồ tỉ lệ 1 : 500 000 dài bao nhiêu xăng-ti-mét?', '4 cm', [('10 000 000 cm', 'L1'), ('40 cm', 'L2'), ('0,4 cm', 'L2')], '20 km = 2 000 000 cm; 2 000 000 : 500 000 = 4 cm.', t="f'{2000000//500000} cm'")

K('TH_05_SO_MTCT')
q('de', 'Dùng máy tính cầm tay tính 2 + 3 × 4, bấm lần lượt 2 + 3 × 4 =. Máy hiện bao nhiêu?', '14', [('20', 'L1'), ('24', 'khac')], 'Máy tính cầm tay thực hiện nhân trước: 2 + 12 = 14.', t='2+3*4')
q('vua', 'Máy tính hiện 4 567 × 8 = 365 360. Ước lượng để kiểm tra: kết quả đúng phải gần bao nhiêu?', 'Gần 36 000', [('Kết quả máy luôn đúng, không cần kiểm', 'L2'), ('Gần 365 000', 'khac')], '4567 gần 4500; 4500 × 8 = 36 000. Kết quả 365 360 sai, có thể bấm thừa chữ số.', t="f'Gần {4500*8:,}'.replace(',', ' ')")
q('kho', 'Tính 15% của 240 bằng máy tính. Bấm thế nào?', '240 × 15 : 100', [('15 : 240 × 100', 'L1'), ('240 + 15', 'L1'), ('240 : 15', 'L1')], '15% của 240 = 240 × 15 : 100 = 36.')

K('TH_05_HH_DL_HINHTHANG_TRON_TG')
q('de', 'Hình có đúng một cặp cạnh đối song song là hình gì?', 'Hình thang', [('Hình bình hành', 'khac'), ('Hình thoi', 'khac')], 'Hình thang có một cặp cạnh đối song song.')
q('vua', 'Tam giác có một góc 110° là tam giác gì?', 'Tam giác tù', [('Tam giác nhọn', 'L2'), ('Tam giác vuông', 'khac')], 'Có một góc tù (lớn hơn 90°) là tam giác tù.')
q('kho', 'Hình thang đặt đứng, hai đáy song song nằm dọc. Đó vẫn là hình gì?', 'Hình thang', [('Không còn là hình thang', 'L1'), ('Hình chữ nhật', 'khac')], 'Xoay hình không làm đổi tên hình.')

K('TH_05_HH_DL_HINHKHAITRIEN')
q('de', 'Hình khai triển của hình lập phương gồm mấy hình vuông?', '6 hình vuông', [('4 hình vuông', 'khac'), ('8 hình vuông', 'khac')], 'Hình lập phương có 6 mặt.')
q('vua', 'Một hình gồm 6 hình vuông, khi gấp lại có hai mặt chồng lên nhau và một mặt bị hở. Đó có phải hình khai triển của hình lập phương không?', 'Không', [('Có, vì đủ 6 hình vuông', 'L1'), ('Có, vì các hình vuông bằng nhau', 'L1')], 'Gấp lại phải kín, không mặt nào chồng lên mặt khác.')
q('kho', 'Hình khai triển của hình trụ gồm những hình nào?', 'Một hình chữ nhật và hai hình tròn', [('Ba hình tròn', 'khac'), ('Một hình chữ nhật và một hình tròn', 'khac')], 'Mặt xung quanh trải ra là hình chữ nhật, hai đáy là hai hình tròn.')

K('TH_05_HH_DL_VE_THANG_BHANH_THOI')
q('de', 'Vẽ hình bình hành trên lưới ô vuông, cặp cạnh đối phải thế nào?', 'Song song và bằng nhau', [('Chỉ cần bằng nhau, không cần song song', 'L1'), ('Vuông góc', 'khac')], 'Hình bình hành có cạnh đối song song và bằng nhau.')
q('vua', 'Vẽ hình thang trên lưới: đáy lớn 6 ô, đáy bé 3 ô. Hai đáy phải thế nào?', 'Song song với nhau', [('Cắt nhau', 'L1'), ('Bằng nhau', 'khac')], 'Hai đáy của hình thang song song.')
q('kho', 'Vẽ hình thoi trên lưới ô vuông, cần đảm bảo điều gì?', 'Bốn cạnh bằng nhau và cạnh đối song song', [('Chỉ cần bốn đỉnh nằm trên lưới', 'L1'), ('Bốn góc vuông', 'khac')], 'Hình thoi: bốn cạnh bằng nhau, cạnh đối song song.')

K('TH_05_HH_DL_VE_DUONGCAO_TG')
q('de', 'Đường cao của tam giác kẻ từ đỉnh A xuống đáy BC phải thế nào với BC?', 'Vuông góc với BC', [('Song song với BC', 'L1'), ('Đi qua trung điểm BC', 'L1')], 'Đường cao vuông góc với đáy.')
q('vua', 'Tam giác tù tại B, kẻ đường cao từ A xuống đường thẳng BC. Chân đường cao nằm ở đâu?', 'Trên phần kéo dài của BC', [('Luôn ở giữa B và C', 'L2'), ('Tại B', 'khac')], 'Với tam giác tù, phải kéo dài đáy để kẻ đường cao.')
q('kho', 'Dụng cụ nào giúp vẽ đường cao chính xác?', 'Êke', [('Compa', 'khac'), ('Vẽ bằng mắt', 'L1'), ('Thước đo độ dài', 'khac')], 'Êke giúp kẻ đường vuông góc với đáy.')

K('TH_05_HH_DL_VE_DUONGTRON_BK')
q('de', 'Vẽ đường tròn đường kính 8 cm, mở compa bao nhiêu?', '4 cm', [('8 cm', 'L1'), ('16 cm', 'khac')], 'Bán kính = đường kính : 2 = 4 cm.', t="f'{8//2} cm'")
q('vua', 'Vẽ đường tròn bán kính 3 cm, mở compa bao nhiêu?', '3 cm', [('6 cm', 'khac'), ('1,5 cm', 'khac')], 'Mở compa đúng bằng bán kính.')
q('kho', 'Vẽ đường tròn đường kính 5 cm, mở compa bao nhiêu?', '2,5 cm', [('5 cm', 'L1'), ('10 cm', 'khac'), ('2 cm', 'khac')], 'Bán kính = 5 : 2 = 2,5 cm.', t=f"5/2")

K('TH_05_HH_DL_BAITOAN_HH_L5')
q('de', 'Mặt bàn hình chữ nhật dài 1,2 m, rộng 0,8 m. Diện tích mặt bàn là bao nhiêu?', '0,96 m²', [('4 m²', 'khac'), ('2 m²', 'khac')], '1,2 × 0,8 = 0,96 m².', t=f"{d('1,2')}*{d('0,8')}")
q('vua', 'Hình có 4 cạnh bằng nhau, xoay nghiêng giống quả trám nhưng 4 góc đều vuông. Đó là hình gì?', 'Hình vuông', [('Hình thoi vì giống quả trám', 'L1'), ('Hình bình hành', 'L1')], 'Bốn cạnh bằng nhau và bốn góc vuông là hình vuông.')
q('kho', 'Thùng hình hộp chữ nhật dài 0,5 m, rộng 0,4 m, cao 0,3 m. Thể tích là bao nhiêu?', '0,06 m³', [('1,2 m³', 'khac'), ('0,6 m³', 'khac'), ('0,06 m²', 'khac')], '0,5 × 0,4 × 0,3 = 0,06 m³.', t=f"{d('0,5')}*{d('0,4')}*{d('0,3')}")

K('TH_05_HH_DL_DT_KM2_HA')
q('de', '1 ha bằng bao nhiêu mét vuông?', '10 000 m²', [('1000 m²', 'L1'), ('100 m²', 'khac')], '1 ha = 10 000 m².')
q('vua', '1 km² bằng bao nhiêu mét vuông?', '1 000 000 m²', [('1000 m²', 'L2'), ('10 000 m²', 'khac')], '1 km² = 1 000 000 m².')
q('kho', '3 ha = ... m²', '30 000 m²', [('3000 m²', 'L1'), ('300 m²', 'khac'), ('3 000 000 m²', 'L2')], '3 × 10 000 = 30 000 m².', t="f'{3*10000:,} m²'.replace(',', ' ')")

K('TH_05_HH_DL_THETICH_KHAINIEM')
q('de', 'Hình A gồm 8 hình lập phương nhỏ, hình B gồm 6 hình lập phương nhỏ (cùng cỡ). Hình nào có thể tích lớn hơn?', 'Hình A', [('Hình B', 'khac'), ('Bằng nhau', 'khac')], 'Nhiều hình lập phương nhỏ hơn thì thể tích lớn hơn.')
q('vua', 'Hộp cao gầy chứa 12 khối nhỏ, hộp thấp rộng chứa 18 khối nhỏ. Hộp nào có thể tích lớn hơn?', 'Hộp thấp rộng', [('Hộp cao gầy vì cao hơn', 'L2'), ('Bằng nhau', 'khac')], 'So số khối nhỏ: 18 > 12.')
q('kho', '"Thể tích" của một vật là gì?', 'Phần không gian vật đó chiếm', [('Diện tích các mặt của vật', 'L1'), ('Chiều cao của vật', 'L2')], 'Thể tích là phần không gian vật chiếm.')

K('TH_05_HH_DL_TV_CM3_DM3_M3')
q('de', '1 dm³ bằng bao nhiêu xăng-ti-mét khối?', '1000 cm³', [('10 cm³', 'L1'), ('100 cm³', 'L1')], 'Hình lập phương 1 dm = 10 cm: 10 × 10 × 10 = 1000 cm³.')
q('vua', '1 m³ bằng bao nhiêu đề-xi-mét khối?', '1000 dm³', [('10 dm³', 'L1'), ('100 dm³', 'L1')], '1 m³ = 1000 dm³.')
q('kho', '5 dm³ = ... cm³', '5000 cm³', [('50 cm³', 'L1'), ('500 cm³', 'L1'), ('5 cm³', 'khac')], '5 × 1000 = 5000 cm³.', t="f'{5*1000} cm³'")

K('TH_05_HH_DL_VANTOC_KMH_MS')
q('de', 'Xe đi 120 km trong 3 giờ. Vận tốc của xe là bao nhiêu?', '40 km/giờ', [('40 km', 'L2'), ('360 km/giờ', 'khac')], 'Vận tốc = quãng đường : thời gian = 120 : 3 = 40 km/giờ.', t="f'{120//3} km/giờ'")
q('vua', 'Một người chạy 100 m trong 20 giây. Vận tốc là bao nhiêu?', '5 m/giây', [('0,2 m/giây', 'L1'), ('2000 m/giây', 'khac')], '100 : 20 = 5 m/giây.', t="f'{100//20} m/giây'")
q('kho', 'Kí hiệu km/giờ cho biết gì?', 'Số ki-lô-mét đi được trong một giờ', [('Quãng đường cả chuyến đi', 'L2'), ('Thời gian đi một ki-lô-mét', 'L1')], 'km/giờ là đơn vị vận tốc: số km đi được trong 1 giờ.')

K('TH_05_HH_DL_DUNGCU_L5')
q('de', 'Cân chia vạch 0,1 kg, kim chỉ vạch thứ 7 sau vạch 2 kg. Vật nặng bao nhiêu?', '2,7 kg', [('9 kg', 'L1'), ('2,07 kg', 'L1')], '2 + 0,1 × 7 = 2,7 kg.', t=f"2+{d('0,1')}*7")
q('vua', 'Bình chia vạch 0,2 l, nước ở vạch thứ 4. Có bao nhiêu nước?', '0,8 l', [('4 l', 'L1'), ('0,4 l', 'L1')], '0,2 × 4 = 0,8 l.', t=f"{d('0,2')}*4")
q('kho', 'Đồng hồ bấm giờ hiện 1 phút 15 giây. Đổi ra giây.', '75 giây', [('115 giây', 'L1'), ('1,15 giây', 'L1'), ('65 giây', 'khac')], '60 + 15 = 75 giây.', t="f'{60+15} giây'")

K('TH_05_HH_DL_DOIDONVI_TV_TG')
q('de', '2 m³ = ... dm³', '2000 dm³', [('20 dm³', 'L1'), ('200 dm³', 'L1')], '1 m³ = 1000 dm³.', t="f'{2*1000} dm³'")
q('vua', '3 500 cm³ = ... dm³', '3,5 dm³', [('35 dm³', 'L1'), ('350 dm³', 'L1')], '1000 cm³ = 1 dm³; 3500 : 1000 = 3,5.', t=f"{F}(3500,1000)")
q('kho', '1,5 giờ = ... phút', '90 phút', [('150 phút', 'khac'), ('105 phút', 'khac'), ('15 phút', 'khac')], '1,5 × 60 = 90 phút.', t=f"{d('1,5')}*60")

K('TH_05_HH_DL_DT_TAMGIAC_THANG')
q('de', 'Tam giác có đáy 8 cm, chiều cao 5 cm. Diện tích là bao nhiêu?', '20 cm²', [('40 cm²', 'L1'), ('13 cm²', 'khac')], 'S = đáy × chiều cao : 2 = 8 × 5 : 2 = 20 cm².', t="f'{8*5//2} cm²'")
q('vua', 'Hình thang có hai đáy 6 cm và 4 cm, chiều cao 3 cm. Diện tích là bao nhiêu?', '15 cm²', [('30 cm²', 'L1'), ('72 cm²', 'khac')], 'S = (6 + 4) × 3 : 2 = 15 cm².', t="f'{(6+4)*3//2} cm²'")
q('kho', 'Tam giác vuông có hai cạnh góc vuông 6 cm và 8 cm, cạnh huyền 10 cm. Diện tích là bao nhiêu?', '24 cm²', [('48 cm²', 'L1'), ('40 cm²', 'L2'), ('30 cm²', 'L2')], 'Hai cạnh góc vuông là đáy và chiều cao: 6 × 8 : 2 = 24 cm².', t="f'{6*8//2} cm²'")

K('TH_05_HH_DL_CHUVI_DT_TRON')
q('de', 'Hình tròn bán kính 2 cm. Chu vi là bao nhiêu? (lấy 3,14)', '12,56 cm', [('6,28 cm', 'L1'), ('12,56 cm²', 'L2')], 'C = r × 2 × 3,14 = 2 × 2 × 3,14 = 12,56 cm.', t=f"2*2*{d('3,14')}")
q('vua', 'Hình tròn bán kính 3 cm. Diện tích là bao nhiêu? (lấy 3,14)', '28,26 cm²', [('18,84 cm²', 'L2'), ('113,04 cm²', 'L1')], 'S = r × r × 3,14 = 3 × 3 × 3,14 = 28,26 cm².', t=f"3*3*{d('3,14')}")
q('kho', 'Hình tròn đường kính 10 cm. Diện tích là bao nhiêu? (lấy 3,14)', '78,5 cm²', [('314 cm²', 'L1'), ('31,4 cm²', 'L2'), ('15,7 cm²', 'L2')], 'Bán kính 5 cm: 5 × 5 × 3,14 = 78,5 cm².', t=f"5*5*{d('3,14')}")

K('TH_05_HH_DL_DT_TV_HOPCN_LP')
q('de', 'Hình lập phương cạnh 3 cm. Diện tích toàn phần là bao nhiêu?', '54 cm²', [('36 cm²', 'L1'), ('27 cm³', 'L2')], 'Mỗi mặt 3 × 3 = 9 cm²; 6 mặt: 54 cm².', t="f'{3*3*6} cm²'")
q('vua', 'Hình hộp chữ nhật dài 5 cm, rộng 4 cm, cao 3 cm. Thể tích là bao nhiêu?', '60 cm³', [('60 cm²', 'L2'), ('12 cm³', 'khac')], 'V = 5 × 4 × 3 = 60 cm³.', t="f'{5*4*3} cm³'")
q('kho', 'Hình hộp chữ nhật dài 5 cm, rộng 4 cm, cao 3 cm. Diện tích toàn phần là bao nhiêu?', '94 cm²', [('54 cm²', 'L1'), ('60 cm³', 'L2'), ('74 cm²', 'L1')], 'Xung quanh: (5 + 4) × 2 × 3 = 54; hai đáy: 5 × 4 × 2 = 40; toàn phần: 94 cm².', t="f'{(5+4)*2*3+5*4*2} cm²'")

K('TH_05_HH_DL_UOCLUONG_TV')
q('de', 'Thể tích một hộp phấn viết bảng khoảng bao nhiêu?', 'Khoảng 500 cm³', [('Khoảng 500 m³', 'L1'), ('Khoảng 500 dm³', 'L1')], 'Hộp phấn khoảng 10 cm × 7 cm × 7 cm, gần 500 cm³.')
q('vua', 'Thể tích một phòng học khoảng bao nhiêu?', 'Khoảng 200 m³', [('Khoảng 200 cm³', 'L1'), ('Khoảng 200 dm³', 'L1')], 'Phòng khoảng 8 m × 7 m × 3,5 m, gần 200 m³.')
q('kho', 'Thể tích một viên xúc xắc khoảng bao nhiêu?', 'Khoảng 3 cm³', [('Khoảng 3 dm³', 'L1'), ('Khoảng 3 m³', 'L1'), ('Khoảng 300 cm³', 'L1')], 'Xúc xắc cạnh khoảng 1,5 cm: gần 3 cm³.')

K('TH_05_HH_DL_BAITOAN_TV_TG_DT')
q('de', 'Bể dạng hình hộp chữ nhật chứa được 1,2 m³ nước. Bể chứa được bao nhiêu lít? (1 dm³ = 1 l)', '1200 l', [('1,2 l', 'L1'), ('120 l', 'L1')], '1,2 m³ = 1200 dm³ = 1200 l.', t=f"f'{{int({d('1,2')}*1000)}} l'")
q('vua', 'Tàu khởi hành lúc 7 giờ 45 phút, đi hết 2 giờ 30 phút. Tàu đến lúc mấy giờ?', '10 giờ 15 phút', [('9 giờ 75 phút', 'L1'), ('9 giờ 15 phút', 'khac')], '7 giờ 45 + 2 giờ 30 = 9 giờ 75 phút = 10 giờ 15 phút.', t="f'{(7*60+45+150)//60} giờ {(7*60+45+150)%60} phút'")
q('kho', 'Can 5 l nước rót vào các cốc 250 ml. Được mấy cốc?', '20 cốc', [('2 cốc', 'L1'), ('50 cốc', 'khac'), ('200 cốc', 'khac')], '5 l = 5000 ml; 5000 : 250 = 20 cốc.', t="f'{5000//250} cốc'")

K('TH_05_HH_DL_BAITOAN_CHUYENDONG')
q('de', 'Xe máy đi với vận tốc 40 km/giờ trong 2 giờ 30 phút. Quãng đường là bao nhiêu?', '100 km', [('92 km', 'L1'), ('120 km', 'L1')], '2 giờ 30 phút = 2,5 giờ; 40 × 2,5 = 100 km.', t=f"f'{{int(40*{d('2,5')})}} km'")
q('vua', 'Quãng đường 150 km, ô tô đi với vận tốc 50 km/giờ. Thời gian đi là bao nhiêu?', '3 giờ', [('7500 giờ', 'khac'), ('1/3 giờ', 'khac')], 't = s : v = 150 : 50 = 3 giờ.', t="f'{150//50} giờ'")
q('kho', 'Hai xe cùng xuất phát, cùng chiều, xe A 50 km/giờ, xe B 40 km/giờ. Sau 1 giờ hai xe cách nhau bao nhiêu?', '10 km', [('90 km', 'L2'), ('50 km', 'khac'), ('0 km', 'khac')], 'Cùng chiều: mỗi giờ cách thêm 50 − 40 = 10 km.', t="f'{(50-40)*1} km'")

K('TH_05_TK_XS_TKE_THUTHAP_L5')
q('de', 'Phân loại 20 loại quả theo màu vỏ. Quả xoài vàng xanh nên xếp thế nào?', 'Vào một nhóm theo tiêu chí đã định', [('Vào cả nhóm vàng và nhóm xanh', 'L1'), ('Bỏ ra ngoài', 'L2')], 'Mỗi đối tượng chỉ thuộc một nhóm.')
q('vua', 'Thu thập điểm 10 bạn nhưng bảng chỉ ghi 9 số liệu. Lỗi gì?', 'Ghi sót số liệu', [('Phân loại trùng', 'L1'), ('Không có lỗi', 'khac')], '10 bạn phải có 10 số liệu.')
q('kho', 'Nhiệt độ 4 ngày: 30; 32; 28; 31 °C. Sắp xếp từ thấp đến cao.', '28; 30; 31; 32', [('32; 31; 30; 28', 'khac'), ('28; 30; 32', 'L2')], 'Thấp nhất 28, rồi 30, 31, 32.', t="'; '.join(map(str,sorted([30,32,28,31])))")

K('TH_05_TK_XS_BDQUAT_DOC')
q('de', 'Biểu đồ quạt: Bóng đá 40%, Cầu lông 25%, Bơi 35%. Môn nào được chọn nhiều nhất?', 'Bóng đá', [('Bơi vì phần trông to hơn', 'L1'), ('Cầu lông', 'khac')], 'So phần trăm: 40% lớn nhất.')
q('vua', 'Biểu đồ quạt ghi: A 30%, B 45%, C 30%. Có điều gì sai?', 'Tổng là 105%, vượt 100%', [('Không có gì sai', 'L2'), ('A và C trùng nhau', 'khac')], 'Tổng các phần của biểu đồ quạt phải là 100%.')
q('kho', 'Biểu đồ quạt chi tiêu: Ăn uống 50%, Học tập 20%, còn lại là Đi lại. Đi lại chiếm bao nhiêu phần trăm?', '30%', [('70%', 'L2'), ('20%', 'L1'), ('50%', 'khac')], '100% − 50% − 20% = 30%.', t='100-50-20')

K('TH_05_TK_XS_BDQUAT_SAPXEP')
q('de', 'Số liệu: Toán 50%, Tiếng Việt 30%, Tiếng Anh 20%. Phần lớn nhất (nửa hình tròn) ứng với môn nào?', 'Toán', [('Tiếng Việt', 'L1'), ('Tiếng Anh', 'L1')], '50% là nửa hình tròn: Toán.')
q('vua', 'Phần 25% của biểu đồ quạt chiếm bao nhiêu hình tròn?', '1/4 hình tròn', [('1/2 hình tròn', 'L1'), ('1/3 hình tròn', 'L1')], '25% = 1/4.', t=f'{F}(25,100)')
q('kho', 'Ghi nhãn "Ổi 10%" vào phần chiếm nửa hình tròn. Lỗi gì?', 'Gán số liệu nhầm phần', [('Không có lỗi', 'L1'), ('Thiếu đơn vị', 'khac')], 'Nửa hình tròn ứng với 50%, không phải 10%.')

K('TH_05_TK_XS_TKE_CHONBIEUDIEN')
q('de', 'Muốn thể hiện nhiệt độ qua 7 ngày trong tuần, chọn cách biểu diễn nào hợp hơn?', 'Biểu đồ cột', [('Biểu đồ hình quạt tròn', 'L1'), ('Không biểu diễn được', 'khac')], 'Số liệu theo thời gian nên dùng biểu đồ cột, không dùng biểu đồ quạt.')
q('vua', 'Muốn thể hiện tỉ lệ phần trăm học sinh thích từng môn trong lớp, chọn cách nào hợp?', 'Biểu đồ hình quạt tròn', [('Dãy số liệu thời gian', 'khac'), ('Biểu đồ cột theo ngày', 'L1')], 'Phần trăm của một tổng thể: biểu đồ quạt.')
q('kho', 'Muốn ghi điểm số 5 bài kiểm tra để xem tăng hay giảm theo thời gian, chọn cách nào?', 'Bảng số liệu hoặc biểu đồ cột theo thứ tự bài', [('Biểu đồ hình quạt tròn', 'L1'), ('Không cần ghi', 'khac')], 'Theo thứ tự thời gian thì dùng bảng hoặc biểu đồ cột.')

K('TH_05_TK_XS_BDQUAT_NHANXET')
q('de', 'Biểu đồ quạt phương tiện đi học: Xe đạp 45%, Đi bộ 30%, Xe máy 25%. Nhận xét nào đúng?', 'Đi xe đạp chiếm tỉ lệ cao nhất', [('Đi bộ khỏe nhất nên chọn nhiều nhất', 'L1'), ('Ba cách bằng nhau', 'khac')], 'Nhận xét dựa vào số liệu: 45% lớn nhất.')
q('vua', 'Theo biểu đồ trên, đi bộ và xe máy cộng lại chiếm bao nhiêu?', '55%', [('Ít hơn xe đạp', 'L1'), ('45%', 'khac')], '30% + 25% = 55%.', t='30+25')
q('kho', 'Biểu đồ quạt lớp 5A: thích đọc sách 60%. Nhận xét nào dựa vào số liệu?', 'Hơn một nửa lớp thích đọc sách', [('Lớp 5A học giỏi nhất trường', 'L1'), ('Cả lớp thích đọc sách', 'L1')], '60% lớn hơn 50%: hơn một nửa.')

K('TH_05_TK_XS_BDQUAT_QUYLUAT')
q('de', 'Ba năm liền, phần trăm học sinh đi xe đạp: 30%, 35%, 40%. Có quy luật gì?', 'Mỗi năm tăng 5%', [('Năm đầu 30% nên tăng 30% mỗi năm', 'L1'), ('Không đổi', 'khac')], 'So các năm liên tiếp: 35 − 30 = 5, 40 − 35 = 5.')
q('vua', 'Theo quy luật trên, năm tiếp theo khoảng bao nhiêu phần trăm?', '45%', [('70%', 'L1'), ('40%', 'khac')], '40% + 5% = 45%.', t='40+5')
q('kho', 'Chỉ thấy một biểu đồ quạt của một năm, có kết luận được xu hướng tăng giảm không?', 'Không, cần số liệu nhiều năm', [('Có, nhìn phần lớn nhất là biết', 'L1'), ('Có, nếu phần đó trên 50%', 'L1')], 'Quy luật cần so sánh nhiều lần đo.')

K('TH_05_TK_XS_BDQUAT_GIAIVD')
q('de', 'Lớp có 40 bạn, biểu đồ quạt cho thấy 25% thích bơi. Có bao nhiêu bạn thích bơi?', '10 bạn', [('25 bạn', 'L1'), ('15 bạn', 'L1')], '40 × 25 : 100 = 10 bạn.', t="f'{40*25//100} bạn'")
q('vua', 'Trường có 600 học sinh, 15% đi xe buýt. Có bao nhiêu học sinh đi xe buýt?', '90 học sinh', [('15 học sinh', 'L1'), ('40 học sinh', 'L1')], '600 × 15 : 100 = 90.', t="f'{600*15//100} học sinh'")
q('kho', 'Gia đình chi 8 000 000 đồng mỗi tháng, 40% cho ăn uống. Tiền ăn uống là bao nhiêu?', '3 200 000 đồng', [('320 000 đồng', 'L1'), ('4 800 000 đồng', 'khac'), ('20 000 000 đồng', 'L1')], '8 000 000 × 40 : 100 = 3 200 000 đồng.', t="f'{8000000*40//100:,} đồng'.replace(',', ' ')")

K('TH_05_TK_XS_TKE_LIENHE')
q('de', 'Biểu đồ quạt ghi 0,25 phần học sinh thích vẽ. Viết dưới dạng tỉ số phần trăm.', '25%', [('0,25%', 'L1'), ('2,5%', 'khac')], '0,25 = 25/100 = 25%.', t=f"{d('0,25')}*100")
q('vua', 'Nhiệt độ trung bình ba ngày 28,5; 30; 31,5 °C. Đây là ứng dụng của kiến thức nào?', 'Số thập phân và trung bình cộng', [('Không liên quan đến Toán', 'L1'), ('Chỉ là môn Khoa học', 'L1')], 'Thống kê dùng số thập phân và trung bình cộng.')
q('kho', 'Tính nhiệt độ trung bình của 3 ngày: 28,5; 30; 31,5 °C.', '30 °C', [('90 °C', 'khac'), ('29,5 °C', 'khac'), ('31 °C', 'khac')], '(28,5 + 30 + 31,5) : 3 = 30 °C.', t=f"({d('28,5')}+30+{d('31,5')})/3")

K('TH_05_TK_XS_XS_TISO')
q('de', 'Tung đồng xu 20 lần, mặt ngửa xuất hiện 9 lần. Tỉ số số lần ngửa so với tổng số lần tung là bao nhiêu?', '9/20', [('20/9', 'L1'), ('9/11', 'khac')], 'Số lần xảy ra trên tổng số lần: 9/20.', t=f'{F}(9,20)')
q('vua', 'Gieo xúc xắc 30 lần, mặt 6 chấm ra 5 lần. Tỉ số mô tả khả năng ra mặt 6 chấm là bao nhiêu?', '5/30', [('30/5', 'L1'), ('5/25', 'khac')], '5 lần trên 30 lần: 5/30.', t=f'{F}(5,30)')
q('kho', 'Lấy bi có hoàn lại 50 lần, được bi đỏ 20 lần. Viết tỉ số dưới dạng phần trăm.', '40%', [('250%', 'L1'), ('20%', 'khac'), ('30%', 'khac')], '20 : 50 = 0,4 = 40%.', t='20*100//50')
