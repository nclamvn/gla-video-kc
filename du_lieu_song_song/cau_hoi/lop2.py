from _dsl import K, q

K('TH_02_SO_DEMVIET1000')
q('de', 'Số "ba trăm linh năm" viết là gì?', '305', [('3005', 'L1'), ('35', 'L2')], 'Ba trăm linh năm: 3 trăm, 0 chục, 5 đơn vị. Viết 305.')
q('vua', 'Số 640 đọc là gì?', 'sáu trăm bốn mươi', [('sáu trăm bốn', 'L2'), ('sáu bốn không', 'khac')], 'Số 640 có 6 trăm, 4 chục, 0 đơn vị: sáu trăm bốn mươi.')
q('kho', 'Số gồm 7 trăm và 8 đơn vị viết là gì?', '708', [('78', 'L2'), ('7008', 'L1'), ('780', 'khac')], 'Không có chục nên viết chữ số 0 ở hàng chục: 708.', t='7*100+8')

K('TH_02_SO_TRONTRAM')
q('de', 'Số nào là số tròn trăm?', '400', [('40', 'L1'), ('410', 'khac')], 'Số tròn trăm có hai chữ số 0 tận cùng: 400.')
q('vua', '4 trăm viết là số nào?', '400', [('40', 'L1'), ('4', 'khac')], '4 trăm là 400.', t='4*100')
q('kho', 'Số tròn trăm liền sau số 600 là số nào?', '700', [('70', 'L1'), ('601', 'khac'), ('610', 'khac')], 'Các số tròn trăm: 600, 700, 800. Liền sau 600 là 700.', t='600+100')

K('TH_02_SO_LIENTRUOC_SAU')
q('de', 'Số liền sau của 199 là số nào?', '200', [('1910', 'L1'), ('198', 'L2')], 'Liền sau là thêm 1: 199 + 1 = 200.', t='199+1')
q('vua', 'Số liền trước của 350 là số nào?', '349', [('351', 'L2'), ('340', 'khac')], 'Liền trước là bớt 1: 350 − 1 = 349.', t='350-1')
q('kho', 'Số liền sau của 509 là số nào?', '510', [('5010', 'L1'), ('508', 'L2'), ('600', 'khac')], '509 + 1 = 510.', t='509+1')

K('TH_02_SO_VIETSO_TONG')
q('de', 'Viết số 352 thành tổng các trăm, chục, đơn vị.', '300 + 50 + 2', [('3 + 5 + 2', 'L1'), ('300 + 5 + 2', 'khac')], '352 có 3 trăm, 5 chục, 2 đơn vị: 300 + 50 + 2.')
q('vua', 'Viết số 405 thành tổng.', '400 + 5', [('40 + 5', 'L2'), ('4 + 0 + 5', 'L1')], '405 có 4 trăm, 0 chục, 5 đơn vị: 400 + 5.')
q('kho', '600 + 70 + 3 là số nào?', '673', [('6 + 7 + 3', 'L1'), ('16', 'L1'), ('6703', 'khac')], '6 trăm, 7 chục, 3 đơn vị là 673.', t='600+70+3')

K('TH_02_SO_TIASO')
q('de', 'Trên tia số, các vạch ghi 0, 10, 20, 30, rồi một vạch bỏ trống. Vạch bỏ trống ghi số mấy?', '40', [('31', 'L1'), ('4', 'khac')], 'Mỗi vạch cách nhau 10 đơn vị: 30 + 10 = 40.', t='30+10')
q('vua', 'Trên tia số, mỗi vạch cách nhau 5 đơn vị, bắt đầu từ 0. Vạch thứ ba sau vạch 0 ghi số mấy?', '15', [('3', 'L1'), ('20', 'L2'), ('10', 'khac')], 'Ba bước, mỗi bước 5: 5, 10, 15.', t='3*5')
q('kho', 'Trên tia số có các vạch 100, 200, 300. Số 250 nằm ở đâu?', 'Giữa vạch 200 và vạch 300', [('Ngay sau vạch 200 một vạch', 'L1'), ('Giữa vạch 100 và vạch 200', 'L2'), ('Sau vạch 300', 'khac')], '250 lớn hơn 200, bé hơn 300 nên nằm giữa hai vạch đó.')

K('TH_02_SO_SOSANH1000')
q('de', 'Chọn dấu đúng: 418 ... 391', '418 > 391', [('418 < 391', 'L1'), ('418 = 391', 'khac')], 'So hàng trăm trước: 4 trăm lớn hơn 3 trăm.')
q('vua', 'Số nào lớn hơn: 509 hay 299?', '509', [('299', 'L2'), ('Bằng nhau', 'khac')], 'So hàng trăm: 5 lớn hơn 2. Tổng các chữ số không dùng để so sánh.', t='max(509,299)')
q('kho', 'Chọn dấu đúng: 680 ... 608', '680 > 608', [('680 < 608', 'L1'), ('680 = 608', 'L2')], 'Hàng trăm bằng nhau (6). Hàng chục: 8 lớn hơn 0. Vậy 680 > 608.')

K('TH_02_SO_LONHON_BENHAT')
q('de', 'Số lớn nhất trong các số 245, 452, 425, 254 là số nào?', '452', [('425', 'L1'), ('245', 'L2')], 'So hàng trăm: 4 lớn nhất; giữa 452 và 425, hàng chục 5 lớn hơn 2.', t='max(245,452,425,254)')
q('vua', 'Số bé nhất trong các số 708, 870, 780, 807 là số nào?', '708', [('870', 'L2'), ('780', 'L1')], 'Hàng trăm 7 bé hơn 8; giữa 708 và 780, hàng chục 0 bé hơn 8.', t='min(708,870,780,807)')
q('kho', 'Trong các số 999, 1000, 990, 909 (thuộc phạm vi 1000), số lớn nhất là số nào?', '1000', [('999', 'L1'), ('909', 'L2'), ('990', 'L1')], '1000 có bốn chữ số nên lớn nhất.', t='max(999,1000,990,909)')

K('TH_02_SO_SAPXEP1000')
q('de', 'Xếp các số 315, 153, 531 theo thứ tự từ bé đến lớn.', '153, 315, 531', [('531, 315, 153', 'L1'), ('153, 531', 'L2')], 'So hàng trăm: 1 bé nhất, rồi 3, rồi 5.', t="', '.join(map(str,sorted([315,153,531])))")
q('vua', 'Xếp các số 640, 604, 460, 406 theo thứ tự từ lớn đến bé.', '640, 604, 460, 406', [('406, 460, 604, 640', 'L1'), ('640, 604, 604, 406', 'L2'), ('640, 460, 604, 406', 'khac')], 'Hàng trăm 6 trước 4; cùng trăm thì so hàng chục.', t="', '.join(map(str,sorted([640,604,460,406],reverse=True)))")
q('kho', 'Chiều cao ba cây: cau 520 cm, dừa 750 cm, chuối 250 cm. Xếp từ thấp đến cao.', 'chuối, cau, dừa', [('dừa, cau, chuối', 'L1'), ('chuối, dừa', 'L2'), ('cau, chuối, dừa', 'khac')], '250 < 520 < 750: chuối thấp nhất, rồi cau, rồi dừa.')

K('TH_02_SO_UOCLUONG_DOVAT')
q('de', 'Cách nào ước lượng nhanh số quả trứng trong khay?', 'Khoanh từng nhóm 10 quả rồi đếm số nhóm', [('Đếm từng quả một', 'L1'), ('Đoán đại một số', 'L2')], 'Nhóm theo chục giúp ước lượng nhanh và gần đúng.')
q('vua', 'Khoanh được 4 nhóm, mỗi nhóm khoảng 10 viên bi, còn ít viên lẻ. Có khoảng bao nhiêu viên bi?', 'Khoảng 40 viên', [('Khoảng 4 viên', 'L2'), ('Khoảng 400 viên', 'L2')], '4 nhóm 10 viên là khoảng 40 viên.', t="f'Khoảng {4*10} viên'")
q('kho', 'Một túi kẹo có khoảng 3 chục cái. Số nào gần đúng nhất?', '32', [('3', 'L2'), ('300', 'L2'), ('13', 'khac')], '3 chục là 30; 32 gần 30 nhất.')

K('TH_02_SO_CONGTRU_THANHPHAN')
q('de', 'Trong phép trừ 85 − 23 = 62, số 23 gọi là gì?', 'Số trừ', [('Số bị trừ', 'L1'), ('Hiệu', 'khac')], 'Số bị trừ là 85, số trừ là 23, hiệu là 62.')
q('vua', 'Trong phép trừ 70 − 30 = 40, số 40 gọi là gì?', 'Hiệu', [('Tổng', 'L2'), ('Số trừ', 'khac')], 'Kết quả phép trừ gọi là hiệu; kết quả phép cộng mới gọi là tổng.')
q('kho', 'Trong phép cộng 45 + 32 = 77, các số 45 và 32 gọi là gì?', 'Số hạng', [('Tổng', 'khac'), ('Số bị trừ và số trừ', 'L1'), ('Hiệu', 'L2')], 'Các số được cộng gọi là số hạng, kết quả 77 là tổng.')

K('TH_02_SO_CONGTRU_2DAU_1000')
q('de', 'Tính: 300 + 200 − 100', '400', [('0', 'L1'), ('600', 'khac')], 'Từ trái sang phải: 300 + 200 = 500; 500 − 100 = 400.', t='300+200-100')
q('vua', 'Tính: 650 − 50 + 20', '620', [('580', 'L1'), ('720', 'khac')], 'Từ trái sang phải: 650 − 50 = 600; 600 + 20 = 620.', t='650-50+20')
q('kho', 'Tính: 900 − 400 − 300', '200', [('800', 'L1'), ('500', 'khac'), ('100', 'khac')], 'Từ trái sang phải: 900 − 400 = 500; 500 − 300 = 200.', t='900-400-300')

K('TH_02_SO_NHANCHIA_YNGHIA')
q('de', 'Có 3 đĩa, mỗi đĩa 4 quả cam. Phép tính nào cho biết có tất cả bao nhiêu quả?', '4 × 3', [('4 + 3', 'L1'), ('4 − 3', 'khac')], '4 quả được lấy 3 lần: 4 × 3.')
q('vua', 'Chia 10 cái bánh cho 2 bạn, mỗi bạn bao nhiêu thì là chia đều?', 'Mỗi bạn 5 cái', [('Một bạn 6 cái, một bạn 4 cái', 'L2'), ('Mỗi bạn 2 cái', 'khac')], 'Chia đều là mỗi phần bằng nhau: 10 : 2 = 5.', t="f'Mỗi bạn {10//2} cái'")
q('kho', '5 + 5 + 5 + 5 viết thành phép nhân nào?', '5 × 4', [('5 + 4', 'L1'), ('4 × 4', 'khac'), ('5 × 5', 'khac')], 'Số 5 được cộng 4 lần: 5 × 4.')

K('TH_02_SO_NHANCHIA_THANHPHAN')
q('de', 'Trong phép chia 10 : 2 = 5, số 10 gọi là gì?', 'Số bị chia', [('Số chia', 'L1'), ('Thương', 'khac')], 'Số bị chia 10, số chia 2, thương 5.')
q('vua', 'Trong phép nhân 2 × 5 = 10, số 10 gọi là gì?', 'Tích', [('Thừa số', 'L2'), ('Thương', 'khac')], 'Hai số được nhân là thừa số; kết quả là tích.')
q('kho', 'Trong phép chia 15 : 5 = 3, số chia là số nào?', '5', [('15', 'L1'), ('3', 'khac')], 'Số chia là số đứng sau dấu chia: 5.', t='15//3')

K('TH_02_SO_YNTHUC_PT')
q('de', 'Có 3 giỏ: giỏ thứ nhất 2 quả, giỏ thứ hai 5 quả, giỏ thứ ba 4 quả. Muốn tìm tất cả số quả, dùng phép tính nào?', '2 + 5 + 4', [('2 × 3', 'L1'), ('5 × 3', 'L1')], 'Các giỏ không bằng nhau nên không dùng phép nhân; cộng từng giỏ.')
q('vua', 'Có 5 hộp, mỗi hộp 2 cái bút. Phép tính nào đúng?', '2 × 5', [('2 + 5', 'L2'), ('5 − 2', 'khac')], 'Các hộp bằng nhau, 2 bút lấy 5 lần: 2 × 5.')
q('kho', 'Mai có 20 cái kẹo, chia đều cho 5 bạn. Mỗi bạn được mấy cái? Chọn phép tính.', '20 : 5', [('20 − 5', 'L2'), ('20 × 5', 'khac'), ('20 + 5', 'L2')], 'Chia đều thành 5 phần: 20 : 5 = 4.')

K('TH_02_SO_BAITOAN_1BUOC')
q('de', 'Mỗi con gà có 2 chân. 5 con gà có bao nhiêu chân?', '10 chân', [('7 chân', 'L1'), ('10', 'L2')], '2 chân lấy 5 lần: 2 × 5 = 10 chân.', t="f'{2*5} chân'")
q('vua', 'Bà có 35 quả trứng, bà cho thêm cô Lan 15 quả. Bà còn lại bao nhiêu quả?', '20 quả', [('50 quả', 'L1'), ('20', 'L2')], 'Bà cho đi nên số trứng của bà bớt: 35 − 15 = 20 quả.', t="f'{35-15} quả'")
q('kho', 'Có 40 l nước chia đều vào 5 can. Mỗi can có bao nhiêu lít?', '8 l', [('35 l', 'L1'), ('8', 'L2'), ('45 l', 'L1')], 'Chia đều: 40 : 5 = 8 l.', t="f'{40//5} l'")

K('TH_02_SO_BANGNHAN_2')
q('de', 'Tính: 2 × 4', '8', [('6', 'L1'), ('10', 'L2')], '2 × 4 = 8.', t='2*4')
q('vua', 'Tính: 2 × 7', '14', [('9', 'L1'), ('16', 'L2')], '2 × 7 = 14.', t='2*7')
q('kho', 'Mỗi đôi đũa có 2 chiếc. 9 đôi đũa có bao nhiêu chiếc?', '18 chiếc', [('11 chiếc', 'L1'), ('16 chiếc', 'L2'), ('20 chiếc', 'L2')], '2 × 9 = 18 chiếc.', t="f'{2*9} chiếc'")

K('TH_02_SO_BANGNHAN_5')
q('de', 'Tính: 5 × 3', '15', [('8', 'L1'), ('20', 'L2')], '5 × 3 = 15.', t='5*3')
q('vua', 'Tính: 5 × 7', '35', [('12', 'L1'), ('30', 'L2')], '5 × 7 = 35.', t='5*7')
q('kho', 'Mỗi bàn tay có 5 ngón. 6 bàn tay có bao nhiêu ngón?', '30 ngón', [('11 ngón', 'L1'), ('35 ngón', 'L2'), ('25 ngón', 'L2')], '5 × 6 = 30 ngón.', t="f'{5*6} ngón'")

K('TH_02_SO_BANGCHIA_2')
q('de', 'Tính: 8 : 2', '4', [('6', 'L2'), ('16', 'L1')], 'Vì 2 × 4 = 8 nên 8 : 2 = 4.', t='8//2')
q('vua', 'Tính: 14 : 2', '7', [('12', 'L2'), ('6', 'L1')], 'Vì 2 × 7 = 14 nên 14 : 2 = 7.', t='14//2')
q('kho', 'Có 18 chiếc dép, mỗi đôi 2 chiếc. Có bao nhiêu đôi dép?', '9 đôi', [('16 đôi', 'L2'), ('8 đôi', 'L1'), ('36 đôi', 'khac')], '18 : 2 = 9 đôi, vì 2 × 9 = 18.', t="f'{18//2} đôi'")

K('TH_02_SO_BANGCHIA_5')
q('de', 'Tính: 15 : 5', '3', [('10', 'L2'), ('4', 'L1')], 'Vì 5 × 3 = 15 nên 15 : 5 = 3.', t='15//5')
q('vua', 'Tính: 40 : 5', '8', [('35', 'L2'), ('7', 'L1')], 'Vì 5 × 8 = 40 nên 40 : 5 = 8.', t='40//5')
q('kho', 'Có 25 bông hoa cắm đều vào 5 lọ. Mỗi lọ có mấy bông?', '5 bông', [('20 bông', 'L2'), ('6 bông', 'L1'), ('30 bông', 'khac')], '25 : 5 = 5 bông.', t="f'{25//5} bông'")

K('TH_02_SO_CONG1000_KN')
q('de', 'Tính: 342 + 25', '367', [('592', 'L1'), ('3425', 'khac')], 'Đặt thẳng cột từ hàng đơn vị: 2 + 5 = 7, 4 + 2 = 6, giữ 3. Được 367.', t='342+25')
q('vua', 'Tính: 503 + 6', '509', [('563', 'L1'), ('1103', 'L1')], '6 đặt thẳng cột đơn vị với 3: 3 + 6 = 9. Được 509.', t='503+6')
q('kho', 'Tính: 214 + 352', '566', [('466', 'khac'), ('5614', 'khac'), ('556', 'khac')], 'Đơn vị 4 + 2 = 6; chục 1 + 5 = 6; trăm 2 + 3 = 5. Được 566.', t='214+352')

K('TH_02_SO_TRU1000_KN')
q('de', 'Tính: 486 − 52', '434', [('446', 'khac'), ('966', 'khac')], 'Đơn vị 6 − 2 = 4; chục 8 − 5 = 3; trăm giữ 4. Được 434.', t='486-52')
q('vua', 'Tính: 758 − 6', '752', [('158', 'L1'), ('698', 'L1')], '6 đặt thẳng cột đơn vị: 8 − 6 = 2. Được 752.', t='758-6')
q('kho', 'Tính: 695 − 243', '452', [('458', 'L2'), ('442', 'khac'), ('938', 'khac')], 'Đơn vị 5 − 3 = 2; chục 9 − 4 = 5; trăm 6 − 2 = 4. Được 452.', t='695-243')

K('TH_02_SO_CONG1000_CN')
q('de', 'Tính: 38 + 25', '63', [('53', 'L1'), ('513', 'L2')], 'Đơn vị 8 + 5 = 13, viết 3 nhớ 1. Chục 3 + 2 + 1 = 6. Được 63.', t='38+25')
q('vua', 'Tính: 247 + 136', '383', [('373', 'L1'), ('3713', 'L2')], 'Đơn vị 7 + 6 = 13, viết 3 nhớ 1. Chục 4 + 3 + 1 = 8. Trăm 2 + 1 = 3. Được 383.', t='247+136')
q('kho', 'Tính: 465 + 281', '746', [('646', 'L1'), ('6146', 'L2'), ('736', 'khac')], 'Đơn vị 5 + 1 = 6. Chục 6 + 8 = 14, viết 4 nhớ 1. Trăm 4 + 2 + 1 = 7. Được 746.', t='465+281')

K('TH_02_SO_TRU1000_CN')
q('de', 'Tính: 53 − 26', '27', [('33', 'L1'), ('37', 'L2')], 'Đơn vị 3 không trừ được 6, mượn 1 chục: 13 − 6 = 7. Chục 5 − 1 − 2 = 2. Được 27.', t='53-26')
q('vua', 'Tính: 461 − 128', '333', [('347', 'L1'), ('343', 'L2')], 'Đơn vị 11 − 8 = 3 (mượn 1 chục). Chục 6 − 1 − 2 = 3. Trăm 4 − 1 = 3. Được 333.', t='461-128')
q('kho', 'Tính: 740 − 216', '524', [('536', 'L1'), ('534', 'L2'), ('956', 'khac')], 'Đơn vị 10 − 6 = 4 (mượn 1 chục). Chục 4 − 1 − 1 = 2. Trăm 7 − 2 = 5. Được 524.', t='740-216')

K('TH_02_SO_NHAMCONG20')
q('de', 'Tính nhẩm: 9 + 5', '14', [('13', 'L1'), ('15', 'L1')], 'Tách 5 = 1 + 4: 9 + 1 = 10, 10 + 4 = 14.', t='9+5')
q('vua', 'Tính nhẩm: 8 + 6', '14', [('13', 'L1'), ('12', 'khac')], 'Tách 6 = 2 + 4: 8 + 2 = 10, 10 + 4 = 14.', t='8+6')
q('kho', 'Để tính 7 + 5 nhanh, Mai nên tách 5 thế nào?', '5 = 3 + 2, rồi 7 + 3 = 10, 10 + 2 = 12', [('Đếm thêm từng ngón tay từ 1', 'L2'), ('5 = 1 + 4, rồi 7 + 1 = 10', 'L1'), ('5 = 5 + 0', 'L2')], 'Tách để 7 cộng đủ 10 rồi cộng phần còn lại.')

K('TH_02_SO_NHAMTRU20')
q('de', 'Tính nhẩm: 13 − 5', '8', [('9', 'L1'), ('7', 'L1')], 'Tách 5 = 3 + 2: 13 − 3 = 10, 10 − 2 = 8.', t='13-5')
q('vua', 'Tính nhẩm: 15 − 7', '8', [('9', 'L1'), ('12', 'khac')], 'Tách 7 = 5 + 2: 15 − 5 = 10, 10 − 2 = 8.', t='15-7')
q('kho', 'Mai có 12 cái kẹo, ăn hết 4 cái. Mai còn mấy cái?', '8 cái', [('9 cái', 'L1'), ('16 cái', 'khac'), ('7 cái', 'L1')], '12 − 2 = 10, 10 − 2 = 8.', t="f'{12-4} cái'")

K('TH_02_SO_NHAMCONG_TRONCHUC_TRAM')
q('de', 'Tính nhẩm: 300 + 400', '700', [('70', 'L1'), ('7000', 'L1')], '3 trăm + 4 trăm = 7 trăm: 700.', t='300+400')
q('vua', 'Tính nhẩm: 500 + 30', '530', [('800', 'L2'), ('53', 'L1')], '5 trăm và 3 chục là 530; không cộng trăm với chục thành 8.', t='500+30')
q('kho', 'Tính nhẩm: 200 + 60 + 40', '300', [('2100', 'L1'), ('300 chục', 'khac'), ('900', 'L2')], '60 + 40 = 100; 200 + 100 = 300.', t='200+60+40')

K('TH_02_SO_NHAMTRU_TRONCHUC_TRAM')
q('de', 'Tính nhẩm: 800 − 300', '500', [('50', 'L1'), ('5000', 'L1')], '8 trăm − 3 trăm = 5 trăm: 500.', t='800-300')
q('vua', 'Tính nhẩm: 670 − 70', '600', [('0', 'L2'), ('60', 'L1')], '670 bớt 7 chục còn 600.', t='670-70')
q('kho', 'Tính nhẩm: 900 − 50', '850', [('400', 'L2'), ('85', 'L1'), ('950', 'khac')], '900 bớt 50: 850.', t='900-50')

K('TH_02_HH_DL_DIEM_DOANTHANG')
q('de', 'Hình vẽ một đoạn có hai đầu là điểm A và điểm B. Đó là gì?', 'Đoạn thẳng AB', [('Đường thẳng AB', 'L1'), ('Đường cong AB', 'khac')], 'Có hai đầu mút là đoạn thẳng; đường thẳng kéo dài mãi về hai phía.')
q('vua', 'Đường gồm nhiều đoạn thẳng nối tiếp nhau, không cùng hướng, gọi là gì?', 'Đường gấp khúc', [('Đường cong', 'L2'), ('Đường thẳng', 'L1')], 'Các đoạn thẳng nối tiếp nhau tạo thành đường gấp khúc.')
q('kho', 'Ba điểm A, B, C cùng nằm trên một đoạn thẳng kẻ bằng thước. Ta nói gì về ba điểm đó?', 'Ba điểm thẳng hàng', [('Ba điểm tạo đường gấp khúc', 'L2'), ('Ba điểm tạo đường cong', 'khac')], 'Các điểm cùng nằm trên một đường thẳng là thẳng hàng.')

K('TH_02_HH_DL_TUGIAC')
q('de', 'Hình chữ nhật có phải là hình tứ giác không?', 'Có, vì có 4 cạnh', [('Không, hình chữ nhật không phải tứ giác', 'L1'), ('Không, vì có góc vuông', 'L1')], 'Hình nào có 4 cạnh, 4 đỉnh là tứ giác; hình chữ nhật và hình vuông cũng là tứ giác.')
q('vua', 'Hình tứ giác có mấy cạnh?', '4 cạnh', [('3 cạnh', 'L2'), ('5 cạnh', 'L2')], 'Tứ giác có 4 cạnh.')
q('kho', 'Trong các hình: tam giác, hình vuông, hình tròn, hình chữ nhật. Có mấy hình là tứ giác?', '2 hình', [('1 hình', 'L1'), ('0 hình', 'L1'), ('3 hình', 'L2')], 'Hình vuông và hình chữ nhật đều có 4 cạnh nên là tứ giác.')

K('TH_02_HH_DL_KHOI_TRU_CAU')
q('de', 'Quả bóng có dạng khối gì?', 'Khối cầu', [('Khối trụ', 'L1'), ('Hình tròn', 'L2')], 'Quả bóng tròn đều mọi phía: khối cầu.')
q('vua', 'Lon sữa có dạng khối gì?', 'Khối trụ', [('Khối cầu', 'L1'), ('Hình chữ nhật', 'khac')], 'Lon sữa có hai mặt đáy tròn, thân tròn dài: khối trụ.')
q('kho', 'Mặt đồng hồ treo tường và quả cam khác nhau thế nào?', 'Mặt đồng hồ là hình tròn, quả cam là khối cầu', [('Cả hai đều là khối cầu', 'L2'), ('Cả hai đều là hình tròn', 'L2'), ('Quả cam là khối trụ', 'L1')], 'Hình tròn là hình phẳng; khối cầu là vật tròn đều mọi phía.')

K('TH_02_HH_DL_VE_DOANTHANG')
q('de', 'Vẽ đoạn thẳng dài 6 cm, ta chấm điểm đầu ở vạch nào của thước?', 'Vạch 0', [('Vạch 1', 'L1'), ('Vạch 6', 'khac')], 'Chấm điểm ở vạch 0 và điểm thứ hai ở vạch 6, rồi nối.')
q('vua', 'Tũn chấm điểm đầu ở vạch 1 và điểm cuối ở vạch 6. Đoạn thẳng dài bao nhiêu?', '5 cm', [('6 cm', 'L1'), ('7 cm', 'khac')], 'Từ vạch 1 đến vạch 6 là 6 − 1 = 5 cm.', t="f'{6-1} cm'")
q('kho', 'Khi nối hai điểm để vẽ đoạn thẳng, Mai nên làm gì?', 'Giữ chặt thước, kẻ sát mép thước', [('Kẻ tay không cho nhanh', 'L2'), ('Bắt đầu từ vạch 1', 'L1'), ('Vừa kẻ vừa xoay thước', 'L2')], 'Giữ thước cố định và kẻ sát mép thì đoạn thẳng mới thẳng.')

K('TH_02_HH_DL_GAPCAT_TAOHINH')
q('de', 'Gấp đôi tờ giấy hình vuông để được hình chữ nhật, ta gấp thế nào?', 'Gấp cho hai mép đối diện trùng khít nhau', [('Gấp lệch tùy ý', 'L1'), ('Gấp một góc', 'khac')], 'Hai mép đối diện trùng nhau thì nếp gấp chia đôi hình vuông.')
q('vua', 'Gấp tờ giấy vuông theo đường chéo, hai góc đối diện trùng nhau. Được hình gì?', 'Hình tam giác', [('Hình chữ nhật', 'khac'), ('Hình không đều do gấp lệch', 'L1')], 'Gấp theo đường chéo được hình tam giác.')
q('kho', 'Gấp xong, hai nửa tờ giấy không trùng nhau. Nguyên nhân là gì?', 'Hai mép chưa được đặt trùng khít trước khi miết', [('Giấy quá mỏng', 'khac'), ('Gấp quá chậm', 'khac')], 'Phải đặt trùng mép rồi mới miết nếp.')

K('TH_02_HH_DL_BAITOAN_HHTQ_L2')
q('de', 'Mai có một tấm bìa màu đỏ có 4 cạnh bằng nhau, 4 góc vuông. Đó là hình gì?', 'Hình vuông', [('Hình đỏ', 'L1'), ('Hình tròn', 'khac')], 'Nhận dạng theo đặc điểm cạnh và góc, không theo màu.')
q('vua', 'Một chiếc hộp to và một chiếc hộp nhỏ đều có 6 mặt là hình vuông. Chúng có dạng gì?', 'Đều là khối lập phương', [('Chỉ hộp to là khối lập phương', 'L1'), ('Hộp nhỏ là hình vuông', 'khac')], 'To hay nhỏ không quan trọng; 6 mặt vuông là khối lập phương.')
q('kho', 'Muốn lăn đồ vật đi xa, Tũn chọn vật dạng nào?', 'Khối cầu', [('Khối hộp chữ nhật', 'khac'), ('Vật màu sáng', 'L1'), ('Khối lập phương', 'khac')], 'Khối cầu lăn được về mọi phía.')

K('TH_02_HH_DL_NANGNHE')
q('de', 'Quả bóng bay to và quả cam nhỏ, vật nào nặng hơn?', 'Quả cam', [('Quả bóng bay vì to hơn', 'L1'), ('Nặng bằng nhau', 'khac')], 'Vật to chưa chắc nặng hơn. Quả bóng bay rất nhẹ.')
q('vua', 'Đặt hai vật lên cân đĩa, đĩa bên trái thấp xuống. Vật nào nặng hơn?', 'Vật ở đĩa bên trái', [('Vật ở đĩa bên phải', 'khac'), ('Vật to hơn', 'L1')], 'Đĩa thấp xuống chứa vật nặng hơn.')
q('kho', 'Gối bông to và cục gạch nhỏ, vật nào nhẹ hơn?', 'Gối bông', [('Cục gạch vì nhỏ hơn', 'L1'), ('Không so được', 'khac')], 'Gối to nhưng làm bằng bông nên nhẹ hơn gạch.')

K('TH_02_HH_DL_KHOILUONG_KG')
q('de', 'Viết số đo đúng: bao gạo nặng hai mươi lăm ki-lô-gam.', '25 kg', [('25', 'L1'), ('205 kg', 'khac')], 'Số đo khối lượng phải có đơn vị kg.')
q('vua', 'Kim cân chỉ vạch 3, mỗi vạch là 1 kg. Quả dưa nặng bao nhiêu?', '3 kg', [('4 kg', 'L2'), ('3', 'L1')], 'Kim chỉ đúng vạch 3: 3 kg.', t="f'{3*1} kg'")
q('kho', 'Trên cân, mỗi vạch là 2 kg, kim chỉ vạch thứ tư sau vạch 0. Túi khoai nặng bao nhiêu?', '8 kg', [('4 kg', 'L2'), ('8', 'L1'), ('6 kg', 'L2')], 'Bốn vạch, mỗi vạch 2 kg: 2 × 4 = 8 kg.', t="f'{2*4} kg'")

K('TH_02_HH_DL_DUNGTICH_LIT')
q('de', 'Viết số đo đúng: can chứa năm lít nước.', '5 l', [('5', 'L2'), ('5 kg', 'khac')], 'Dung tích đo bằng lít, viết 5 l.')
q('vua', 'Chai cao gầy chứa 1 l, bình thấp rộng chứa 3 l. Bình nào chứa nhiều hơn?', 'Bình thấp rộng', [('Chai cao gầy vì cao hơn', 'L1'), ('Bằng nhau', 'khac')], 'So số lít, không so chiều cao: 3 l nhiều hơn 1 l.')
q('kho', 'Rót đầy 4 ca, mỗi ca 2 l, vào xô. Xô có bao nhiêu lít?', '8 l', [('6 l', 'khac'), ('8', 'L2'), ('2 l', 'khac')], '2 l × 4 = 8 l.', t="f'{2*4} l'")

K('TH_02_HH_DL_DODAI_DM_M_KM')
q('de', '1 m bằng bao nhiêu xăng-ti-mét?', '100 cm', [('10 cm', 'L1'), ('1000 cm', 'khac')], '1 m = 100 cm; 1 dm = 10 cm.')
q('vua', 'Cái bút chì dài khoảng bao nhiêu?', '15 cm', [('15 m', 'L2'), ('15 km', 'L2')], 'Bút chì dài khoảng 15 cm.')
q('kho', '3 dm bằng bao nhiêu xăng-ti-mét?', '30 cm', [('3 cm', 'L1'), ('300 cm', 'L1'), ('13 cm', 'khac')], '1 dm = 10 cm nên 3 dm = 30 cm.', t="f'{3*10} cm'")

K('TH_02_HH_DL_NGAYGIO')
q('de', 'Một ngày có bao nhiêu giờ?', '24 giờ', [('12 giờ', 'khac'), ('100 giờ', 'L1')], 'Một ngày có 24 giờ.')
q('vua', 'Một giờ có bao nhiêu phút?', '60 phút', [('100 phút', 'L1'), ('24 phút', 'khac')], '1 giờ = 60 phút.')
q('kho', 'Tũn đọc truyện từ 8 giờ đến 9 giờ. Tũn đọc bao nhiêu phút?', '60 phút', [('100 phút', 'L1'), ('1 phút', 'khac'), ('10 phút', 'khac')], 'Từ 8 giờ đến 9 giờ là 1 giờ, tức là 60 phút.', t="f'{(9-8)*60} phút'")

K('TH_02_HH_DL_NGAYTHANG')
q('de', 'Tháng Ba có bao nhiêu ngày?', '31 ngày', [('30 ngày', 'L1'), ('28 ngày', 'khac')], 'Tháng Ba có 31 ngày.')
q('vua', 'Sinh nhật Bác Hồ là ngày nào?', 'Ngày 19 tháng 5', [('Ngày 5 tháng 19', 'khac'), ('Ngày 2 tháng 9', 'khac')], 'Sinh nhật Bác Hồ là ngày 19 tháng 5.')
q('kho', 'Hôm nay là ngày 30 tháng Năm. Tháng Năm có 31 ngày. Ngày mai là ngày nào?', 'Ngày 31 tháng Năm', [('Ngày 1 tháng Sáu', 'L1'), ('Ngày 30 tháng Sáu', 'khac')], 'Tháng Năm có 31 ngày nên sau ngày 30 là ngày 31 tháng Năm.', t="f'Ngày {30+1} tháng Năm'")

K('TH_02_HH_DL_TIEN_VN')
q('de', 'Tờ tiền nào có giá trị lớn hơn: tờ 1000 đồng hay tờ 500 đồng?', 'Tờ 1000 đồng', [('Tờ 500 đồng', 'L1'), ('Bằng nhau', 'khac')], 'So số ghi trên tờ tiền, không so màu: 1000 lớn hơn 500.', t="f'Tờ {max(1000,500)} đồng'")
q('vua', 'Mai có 3 tờ 200 đồng, Tũn có 1 tờ 1000 đồng. Ai có nhiều tiền hơn?', 'Tũn', [('Mai vì có nhiều tờ hơn', 'L2'), ('Bằng nhau', 'khac')], 'Mai có 600 đồng, Tũn có 1000 đồng. Nhiều tờ chưa chắc nhiều tiền.')
q('kho', 'Muốn biết tờ tiền có giá bao nhiêu, ta nhìn vào đâu?', 'Số ghi trên tờ tiền', [('Màu của tờ tiền', 'L1'), ('Kích thước tờ tiền', 'khac'), ('Số tờ tiền', 'L2')], 'Mệnh giá được in bằng số trên tờ tiền.')

K('TH_02_HH_DL_DUNGCU_DODE')
q('de', 'Khi cân, ta đọc số lúc nào?', 'Khi kim đứng yên', [('Ngay khi đặt vật lên', 'L1'), ('Khi kim đang lắc', 'L1')], 'Đợi kim đứng yên rồi mới đọc.')
q('vua', 'Mỗi vạch trên cân là 1 kg. Kim chỉ giữa vạch 4 và vạch 5, gần vạch 5 hơn. Đọc khoảng bao nhiêu?', 'Khoảng 5 kg', [('4 kg', 'L2'), ('45 kg', 'L2')], 'Kim gần vạch 5 hơn nên khoảng 5 kg.', t="f'Khoảng {5} kg'")
q('kho', 'Đo bút chì bằng thước, đầu bút ở vạch 0, đầu kia ở vạch 12. Bút dài bao nhiêu?', '12 cm', [('13 cm', 'L2'), ('11 cm', 'L2'), ('12', 'khac')], 'Đọc số ở đầu kia khi đầu bút đặt ở vạch 0: 12 cm.', t="f'{12-0} cm'")

K('TH_02_HH_DL_DOCGIO_KIM')
q('de', 'Kim giờ chỉ số 7, kim phút chỉ số 3. Đồng hồ chỉ mấy giờ?', '7 giờ 15 phút', [('7 giờ 3 phút', 'L1'), ('3 giờ 7 phút', 'khac')], 'Kim phút chỉ số 3 là 15 phút: 7 giờ 15 phút.', t="f'7 giờ {3*5} phút'")
q('vua', 'Kim phút chỉ số 6, kim giờ nằm giữa số 8 và số 9. Đồng hồ chỉ mấy giờ?', '8 giờ 30 phút', [('9 giờ 30 phút', 'L2'), ('8 giờ 6 phút', 'L1')], 'Kim giờ chưa tới số 9 nên vẫn là 8 giờ; kim phút ở số 6 là 30 phút.', t="f'8 giờ {6*5} phút'")
q('kho', 'Kim phút chỉ số 3, kim giờ hơi quá số 10 một chút. Đồng hồ chỉ mấy giờ?', '10 giờ 15 phút', [('10 giờ 3 phút', 'L1'), ('11 giờ 15 phút', 'L2'), ('3 giờ 10 phút', 'khac')], 'Kim giờ vừa qua số 10: 10 giờ. Kim phút ở số 3: 15 phút.', t="f'10 giờ {3*5} phút'")

K('TH_02_HH_DL_DOIDONVI_DODAI_L2')
q('de', '5 dm = ... cm', '50 cm', [('5 cm', 'L1'), ('500 cm', 'L1')], '1 dm = 10 cm nên 5 dm = 50 cm.', t="f'{5*10} cm'")
q('vua', 'Sợi dây đỏ dài 2 m, sợi dây xanh dài 50 cm. Hai sợi dài bao nhiêu xăng-ti-mét?', '250 cm', [('52 cm', 'L2'), ('70 cm', 'L2')], 'Đổi 2 m = 200 cm; 200 + 50 = 250 cm.', t="f'{2*100+50} cm'")
q('kho', '300 cm = ... m', '3 m', [('30 m', 'L1'), ('3000 m', 'L1'), ('300 m', 'khac')], '100 cm = 1 m nên 300 cm = 3 m.', t="f'{300//100} m'")

K('TH_02_HH_DL_DOIDONVI_KL_L2')
q('de', 'Tính: 15 kg + 20 kg', '35 kg', [('35', 'L1'), ('5 kg', 'khac')], '15 + 20 = 35, viết kèm đơn vị: 35 kg.', t="f'{15+20} kg'")
q('vua', 'Bao gạo nặng 50 kg, đã dùng 15 kg. Còn lại bao nhiêu?', '35 kg', [('35', 'L1'), ('65 kg', 'khac')], '50 − 15 = 35 kg.', t="f'{50-15} kg'")
q('kho', 'Mỗi túi đường nặng 2 kg. 5 túi nặng bao nhiêu?', '10 kg', [('10', 'L1'), ('7 kg', 'khac'), ('25 kg', 'khac')], '2 kg × 5 = 10 kg.', t="f'{2*5} kg'")

K('TH_02_HH_DL_DOIDONVI_DUNGTICH_L2')
q('de', 'Tính: 12 l + 8 l', '20 l', [('20', 'L1'), ('4 l', 'khac')], '12 + 8 = 20 l.', t="f'{12+8} l'")
q('vua', 'Thùng có 45 l nước, dùng hết 20 l. Còn lại bao nhiêu?', '25 l', [('25', 'L1'), ('65 l', 'khac')], '45 − 20 = 25 l.', t="f'{45-20} l'")
q('kho', 'Có 5 can, mỗi can 5 l dầu. Có tất cả bao nhiêu lít dầu?', '25 l', [('25', 'L1'), ('10 l', 'khac'), ('1 l', 'khac')], '5 l × 5 = 25 l.', t="f'{5*5} l'")

K('TH_02_HH_DL_UOCLUONG_L2')
q('de', 'Cửa ra vào lớp học cao khoảng bao nhiêu?', 'Khoảng 2 m', [('Khoảng 2 cm', 'L1'), ('Khoảng 2 km', 'L1')], 'Cửa cao hơn người lớn một chút: khoảng 2 m.')
q('vua', 'Cột cờ trường em cao khoảng bao nhiêu?', 'Khoảng 6 m', [('Khoảng 6 cm', 'L1'), ('Khoảng 60 km', 'L1')], 'Cột cờ cao khoảng vài mét: 6 m.')
q('kho', 'Quãng đường từ nhà Mai đến chợ huyện xa khoảng bao nhiêu?', 'Khoảng 3 km', [('Khoảng 3 cm', 'L1'), ('Khoảng 3 dm', 'L1'), ('Khoảng 3 kg', 'khac')], 'Quãng đường dài đo bằng ki-lô-mét.')

K('TH_02_HH_DL_DODAI_GAPKHUC')
q('de', 'Đường gấp khúc có hai đoạn dài 3 cm và 4 cm. Đường gấp khúc dài bao nhiêu?', '7 cm', [('3 cm', 'L1'), ('5 cm', 'L2')], 'Cộng độ dài các đoạn: 3 + 4 = 7 cm.', t="f'{3+4} cm'")
q('vua', 'Đường gấp khúc có ba đoạn: 2 cm, 5 cm, 3 cm. Đường gấp khúc dài bao nhiêu?', '10 cm', [('7 cm', 'L1'), ('8 cm', 'L1')], '2 + 5 + 3 = 10 cm.', t="f'{2+5+3} cm'")
q('kho', 'Con kiến bò theo đường gấp khúc 4 đoạn, mỗi đoạn 5 cm. Con kiến bò bao nhiêu xăng-ti-mét?', '20 cm', [('15 cm', 'L1'), ('9 cm', 'khac'), ('5 cm', 'L2')], '5 cm lấy 4 lần: 5 × 4 = 20 cm.', t="f'{5*4} cm'")

K('TH_02_HH_DL_BAITOAN_DOLUONG_L2')
q('de', 'Mỗi bao gạo nặng 5 kg. 4 bao nặng bao nhiêu?', '20 kg', [('9 kg', 'L1'), ('20', 'L2')], '5 kg × 4 = 20 kg.', t="f'{5*4} kg'")
q('vua', 'Bể có 100 l nước, bà dùng 30 l tưới rau. Bể còn bao nhiêu lít?', '70 l', [('130 l', 'L1'), ('70', 'L2')], 'Dùng đi thì bớt: 100 − 30 = 70 l.', t="f'{100-30} l'")
q('kho', 'Tấm vải dài 20 m, cắt đều thành 5 mảnh. Mỗi mảnh dài bao nhiêu?', '4 m', [('15 m', 'L1'), ('4', 'L2'), ('25 m', 'L1')], 'Chia đều: 20 : 5 = 4 m.', t="f'{20//5} m'")

K('TH_02_TK_XS_THUTHAP_KIEMDEM')
q('de', 'Kiểm đếm bông hoa trong vườn, cách nào tránh đếm trùng?', 'Đếm xong bông nào gạch một vạch, đánh dấu bông đó', [('Đếm nhanh nhiều lần rồi lấy số lớn nhất', 'L1'), ('Đếm theo màu nhưng có bông đếm hai lần', 'L2')], 'Mỗi đối tượng đánh dấu một lần thì không trùng, không sót.')
q('vua', 'Lớp có 5 bạn thích cam, 4 bạn thích xoài. Bạn Na thích cả hai nhưng chỉ được chọn một. Nếu ghi Na vào cả hai nhóm thì sai ở đâu?', 'Một bạn bị đếm hai lần', [('Không sai gì', 'L2'), ('Thiếu một bạn', 'L1')], 'Mỗi bạn chỉ được xếp vào một nhóm.')
q('kho', 'Kiểm đếm được: táo IIII, lê III. Có tất cả bao nhiêu quả?', '7 quả', [('8 quả', 'L1'), ('2 quả', 'khac'), ('6 quả', 'L1')], 'Mỗi vạch là một quả: 4 + 3 = 7 quả.', t="f'{4+3} quả'")

K('TH_02_TK_XS_BDTRANH_DOC')
q('de', 'Biểu đồ tranh: mỗi hình bông hoa ứng với 2 bông. Hàng của Mai có 4 hình. Mai có mấy bông?', '8 bông', [('4 bông', 'L1'), ('6 bông', 'khac')], '4 hình, mỗi hình 2 bông: 2 × 4 = 8.', t="f'{2*4} bông'")
q('vua', 'Biểu đồ tranh: mỗi hình quyển sách ứng với 5 quyển. Lớp 2A có 3 hình. Lớp 2A có bao nhiêu quyển?', '15 quyển', [('3 quyển', 'L1'), ('8 quyển', 'khac')], '5 × 3 = 15 quyển.', t="f'{5*3} quyển'")
q('kho', 'Mỗi hình con gà ứng với 2 con. Nhà bà có 5 hình, nhà cô Lan có 3 hình. Nhà bà nhiều hơn mấy con?', '4 con', [('2 con', 'L1'), ('16 con', 'khac'), ('8 con', 'khac')], 'Bà: 10 con, cô Lan: 6 con. 10 − 6 = 4 con.', t="f'{(5-3)*2} con'")

K('TH_02_TK_XS_BDTRANH_NHANXET')
q('de', 'Biểu đồ tranh: tổ 1 có 6 hình, tổ 2 có 4 hình (mỗi hình 1 bạn). Nhận xét nào đúng?', 'Tổ 1 nhiều hơn tổ 2', [('Tổ 2 nhiều hơn vì tổ 2 học giỏi', 'L1'), ('Hai tổ bằng nhau', 'khac')], 'Dựa vào số hình: 6 nhiều hơn 4.')
q('vua', 'Biểu đồ số quả: cam 5, bưởi 2, ổi 7. Loại quả nào nhiều nhất?', 'Ổi', [('Bưởi vì quả to nhất', 'L1'), ('Cam', 'khac')], 'So số liệu: 7 là lớn nhất.')
q('kho', 'Biểu đồ số bạn chọn trò chơi: nhảy dây 8, đá cầu 8, kéo co 5. Nhận xét nào đúng?', 'Nhảy dây và đá cầu có số bạn bằng nhau', [('Nhảy dây nhiều nhất vì vui nhất', 'L1'), ('Kéo co nhiều nhất', 'khac')], 'Nhận xét phải dựa vào số liệu: 8 bằng 8.')

K('TH_02_TK_XS_XS_THUATNGU')
q('de', 'Trong hộp chỉ có bi đỏ. Lấy ra một viên, viên bi sẽ màu đỏ là:', 'Chắc chắn', [('Có thể', 'L1'), ('Không thể', 'khac')], 'Chỉ có bi đỏ nên chắc chắn lấy được bi đỏ.')
q('vua', 'Hộp có bi đỏ và bi xanh. Lấy ra một viên được bi xanh là:', 'Có thể', [('Chắc chắn', 'L1'), ('Không thể', 'L2')], 'Có cả hai màu nên có thể được bi xanh, cũng có thể không.')
q('kho', 'Hộp chỉ có bi xanh và bi vàng. Lấy ra một viên được bi đỏ là:', 'Không thể', [('Có thể', 'khac'), ('Chắc chắn', 'L1')], 'Trong hộp không có bi đỏ nên không thể lấy được bi đỏ.')
