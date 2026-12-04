from _dsl import K, q

F = 'Fraction'

K('TH_04_SO_DEMVIET_TRIEU')
q('de', 'Số 3 250 000 đọc là gì?', 'ba triệu hai trăm năm mươi nghìn', [('ba trăm hai mươi lăm nghìn', 'L1'), ('ba triệu hai mươi lăm nghìn', 'L1')], 'Tách lớp: 3 | 250 | 000: ba triệu, hai trăm năm mươi nghìn.')
q('vua', 'Số "năm triệu không trăm linh bảy nghìn" viết là gì?', '5 007 000', [('5 700 000', 'khac'), ('57 000', 'L2')], 'Lớp triệu: 5; lớp nghìn: 007; lớp đơn vị: 000.', t='5000000+7000')
q('kho', 'Số gồm 2 chục triệu, 4 trăm nghìn và 6 đơn vị viết là gì?', '20 400 006', [('2 406', 'L2'), ('24 000 006', 'L1'), ('204 006', 'L2')], '20 000 000 + 400 000 + 6 = 20 400 006.', t='20000000+400000+6')

K('TH_04_SO_CAUTAO_TP_GIATRI')
q('de', 'Trong số 3 500, chữ số 5 có giá trị bao nhiêu?', '500', [('5', 'L1'), ('50', 'L2')], 'Chữ số 5 ở hàng trăm nên có giá trị 500.', t='5*100')
q('vua', 'Trong số 47 382, chữ số 7 thuộc hàng nào?', 'Hàng nghìn', [('Hàng chục nghìn', 'L2'), ('Hàng trăm', 'L2')], 'Đếm từ phải sang: đơn vị 2, chục 8, trăm 3, nghìn 7.')
q('kho', 'Trong số 2 093 145, chữ số 9 có giá trị bao nhiêu?', '90 000', [('9', 'L1'), ('900 000', 'L2'), ('9000', 'L2')], 'Chữ số 9 ở hàng chục nghìn: 90 000.', t='9*10000')

K('TH_04_SO_SO_CHANLE')
q('de', 'Số 3 458 là số chẵn hay số lẻ?', 'Số chẵn', [('Số lẻ vì bắt đầu bằng 3', 'L1'), ('Không chẵn không lẻ', 'khac')], 'Xét chữ số tận cùng: 8 là chẵn.')
q('vua', 'Số 0 là số chẵn hay số lẻ?', 'Số chẵn', [('Số lẻ', 'L2'), ('Không chẵn cũng không lẻ', 'khac')], '0 chia hết cho 2 nên là số chẵn.')
q('kho', 'Trong các số 270, 801, 664, 135, có mấy số lẻ?', '2 số', [('1 số', 'L1'), ('3 số', 'L2'), ('4 số', 'khac')], 'Số lẻ có tận cùng 1, 3, 5, 7, 9: 801 và 135.', t="f'{sum(1 for n in [270,801,664,135] if n%2)} số'")

K('TH_04_SO_DAY_STN')
q('de', 'Số tự nhiên bé nhất là số nào?', '0', [('1', 'L1'), ('Không có', 'khac')], 'Dãy số tự nhiên bắt đầu từ 0.')
q('vua', 'Có số tự nhiên lớn nhất không?', 'Không, thêm 1 vào số nào cũng được số lớn hơn', [('Có, đó là 1 000 000 000', 'L2'), ('Có, nhưng rất lớn', 'L2')], 'Dãy số tự nhiên kéo dài mãi.')
q('kho', 'Hai số tự nhiên liên tiếp hơn kém nhau mấy đơn vị?', '1 đơn vị', [('2 đơn vị', 'khac'), ('0 đơn vị', 'khac'), ('10 đơn vị', 'khac')], 'Số liền sau hơn số liền trước 1 đơn vị.')

K('TH_04_SO_SOSANH_TRIEU')
q('de', 'Chọn dấu đúng: 999 999 ... 1 000 000', '999 999 < 1 000 000', [('999 999 > 1 000 000', 'L2'), ('999 999 = 1 000 000', 'khac')], 'Số có 6 chữ số bé hơn số có 7 chữ số.')
q('vua', 'Số nào lớn hơn: 4 523 189 hay 4 532 018?', '4 532 018', [('4 523 189', 'L1'), ('Bằng nhau', 'khac')], 'So từ hàng triệu: 4 = 4, trăm nghìn 5 = 5, chục nghìn 3 lớn hơn 2.', t='max(4523189,4532018)')
q('kho', 'Chọn dấu đúng: 10 000 001 ... 9 999 999', '10 000 001 > 9 999 999', [('10 000 001 < 9 999 999', 'L2'), ('10 000 001 = 9 999 999', 'khac')], 'Số có 8 chữ số lớn hơn số có 7 chữ số.')

K('TH_04_SO_SAPXEP_TRIEU')
q('de', 'Xếp từ bé đến lớn: 2 340 000, 2 304 000, 2 430 000.', '2 304 000, 2 340 000, 2 430 000', [('2 430 000, 2 340 000, 2 304 000', 'L1'), ('2 304 000, 2 430 000', 'L2')], 'So hàng trăm nghìn rồi chục nghìn.', t="', '.join(f'{n:,}'.replace(',', ' ') for n in sorted([2340000,2304000,2430000]))")
q('vua', 'Dân số bốn tỉnh: A 1 250 000, B 1 520 000, C 1 205 000, D 1 502 000. Tỉnh nào đông dân nhất?', 'Tỉnh B', [('Tỉnh A', 'L1'), ('Tỉnh D', 'L2')], '1 520 000 lớn nhất.')
q('kho', 'Xếp từ lớn đến bé: 708 000, 780 000, 7 080 000.', '7 080 000, 780 000, 708 000', [('708 000, 780 000, 7 080 000', 'L1'), ('780 000, 708 000, 7 080 000', 'khac'), ('7 080 000, 708 000', 'L2')], '7 080 000 có 7 chữ số nên lớn nhất; 780 000 > 708 000.', t="', '.join(f'{n:,}'.replace(',', ' ') for n in sorted([708000,780000,7080000],reverse=True))")

K('TH_04_SO_LAMTRON_L4')
q('de', 'Làm tròn số 12 345 đến hàng trăm được số nào?', '12 300', [('12 000', 'L1'), ('12 400', 'khac')], 'Chữ số hàng chục là 4 (bé hơn 5), làm tròn xuống: 12 300.', t='12345//100*100')
q('vua', 'Làm tròn số 56 500 đến hàng nghìn được số nào?', '57 000', [('56 000', 'L2'), ('60 000', 'L1')], 'Chữ số hàng trăm là 5, làm tròn lên: 57 000.', t='(56500+500)//1000*1000')
q('kho', 'Làm tròn số 3 451 200 đến hàng trăm nghìn được số nào?', '3 500 000', [('3 400 000', 'khac'), ('3 000 000', 'L1'), ('3 450 000', 'L1')], 'Chữ số hàng chục nghìn là 5, làm tròn lên: 3 500 000.', t='(3451200+50000)//100000*100000')

K('TH_04_SO_TINHCHAT_CONG_GH_KH')
q('de', 'Tính bằng cách thuận tiện: 37 + 25 + 63', '125', [('100', 'khac'), ('115', 'khac')], 'Nhóm 37 + 63 = 100, rồi 100 + 25 = 125.', t='37+25+63')
q('vua', 'Cách nhóm nào giúp tính nhanh 146 + 78 + 54?', '(146 + 54) + 78', [('(146 + 78) + 54', 'L2'), ('146 + (78 − 54)', 'khac')], '146 + 54 = 200, số tròn trăm nên tính nhanh.')
q('kho', 'Biết a − b = 15. Có thể suy ra b − a = 15 không?', 'Không, phép trừ không có tính chất giao hoán', [('Có, đổi chỗ không đổi kết quả', 'L1'), ('Có nếu a lớn hơn b', 'L1')], 'Giao hoán chỉ có ở phép cộng và phép nhân.')

K('TH_04_SO_TRUNGBINH_CONG')
q('de', 'Tìm số trung bình cộng của 12, 16 và 20.', '16', [('48', 'L1'), ('24', 'L2')], 'Tổng 12 + 16 + 20 = 48; 48 : 3 = 16.', t='(12+16+20)//3')
q('vua', 'Tìm số trung bình cộng của 35 và 45.', '40', [('80', 'L1'), ('20', 'L2')], '(35 + 45) : 2 = 40.', t='(35+45)//2')
q('kho', 'Tìm số trung bình cộng của 10, 20, 30, 40.', '25', [('100', 'L1'), ('50', 'L2'), ('33', 'L2')], '(10 + 20 + 30 + 40) : 4 = 25.', t='(10+20+30+40)//4')

K('TH_04_SO_NHAN2CS')
q('de', 'Tính: 36 × 12', '432', [('108', 'L1'), ('72', 'L2')], '36 × 2 = 72; 36 × 1 = 36 viết lùi sang trái một cột; 72 + 360 = 432.', t='36*12')
q('vua', 'Tính: 125 × 24', '3000', [('750', 'L1'), ('500', 'L2')], '125 × 4 = 500; 125 × 2 = 250 viết lùi một cột (2500); 500 + 2500 = 3000.', t='125*24')
q('kho', 'Mỗi hộp có 48 cái bút. 35 hộp có bao nhiêu cái bút?', '1680 cái', [('384 cái', 'L1'), ('240 cái', 'L2'), ('83 cái', 'khac')], '48 × 35 = 1680.', t="f'{48*35} cái'")

K('TH_04_SO_CHIA2CS')
q('de', 'Tính: 672 : 21', '32', [('31', 'L1'), ('302', 'khac')], '67 : 21 được 3, dư 4; hạ 2 được 42; 42 : 21 = 2. Được 32.', t='672//21')
q('vua', 'Tính: 1 260 : 12', '105', [('15', 'L2'), ('150', 'khac')], '12 : 12 = 1; hạ 6, 6 : 12 được 0; hạ 0 được 60; 60 : 12 = 5. Được 105.', t='1260//12')
q('kho', 'Tính: 5 704 : 23', '248', [('258', 'L1'), ('24', 'L2'), ('2408', 'khac')], '57 : 23 được 2, dư 11; 110 : 23 được 4, dư 18; 184 : 23 = 8. Được 248.', t='5704//23')

K('TH_04_SO_NHAN_10_100_1K')
q('de', 'Tính: 45 × 100', '4500', [('450', 'L1'), ('45 000', 'L1')], 'Nhân với 100 thì thêm hai chữ số 0: 4500.', t='45*100')
q('vua', 'Tính: 308 × 1000', '308 000', [('30 800', 'L1'), ('3 080 000', 'L1')], 'Nhân với 1000 thì thêm ba chữ số 0.', t='308*1000')
q('kho', 'Tính: 70 × 10', '700', [('70', 'L1'), ('7000', 'L1'), ('80', 'khac')], 'Thêm một chữ số 0: 700.', t='70*10')

K('TH_04_SO_CHIA_10_100_1K')
q('de', 'Tính: 5 600 : 100', '56', [('560', 'L1'), ('5', 'L1')], 'Chia cho 100 thì bớt hai chữ số 0: 56.', t='5600//100')
q('vua', 'Tính: 90 000 : 1000', '90', [('900', 'L1'), ('9', 'L1')], 'Bớt ba chữ số 0: 90.', t='90000//1000')
q('kho', 'Tính: 4 300 : 10', '430', [('43', 'L1'), ('4 290', 'khac'), ('4 300 0', 'khac')], 'Bớt một chữ số 0: 430.', t='4300//10')

K('TH_04_SO_TINHCHAT_NHAN_GH_KH')
q('de', 'Tính bằng cách thuận tiện: 25 × 7 × 4', '700', [('175', 'khac'), ('100', 'khac')], 'Nhóm 25 × 4 = 100; 100 × 7 = 700.', t='25*7*4')
q('vua', 'Cách nhóm nào giúp tính nhanh 5 × 9 × 2?', '(5 × 2) × 9', [('(5 × 9) × 2', 'L2'), ('5 × (9 − 2)', 'khac')], '5 × 2 = 10, nhân với 9 dễ dàng.')
q('kho', 'Biết 48 : 6 = 8. Có thể viết 6 : 48 = 8 không?', 'Không, phép chia không có tính chất giao hoán', [('Có, đổi chỗ không đổi kết quả', 'L1'), ('Có nếu chia hết', 'L1')], 'Giao hoán chỉ có ở phép cộng và phép nhân.')

K('TH_04_SO_TINH_HOPLI')
q('de', 'Tính nhanh: 98 + 47 + 2', '147', [('145', 'khac'), ('143', 'khac')], 'Nhóm 98 + 2 = 100; 100 + 47 = 147.', t='98+47+2')
q('vua', 'Tũn viết 100 − 37 = 37 − 100. Tũn sai ở đâu?', 'Đổi chỗ số bị trừ và số trừ', [('Tũn đúng', 'L1'), ('Sai vì phải nhóm số', 'L2')], 'Phép trừ không đổi chỗ các số được.')
q('kho', 'Cách nhóm nào giúp tính nhanh nhất 4 × 13 × 25?', '(4 × 25) × 13', [('(4 × 13) × 25', 'L2'), ('4 × (13 + 25)', 'khac'), ('(13 − 4) × 25', 'khac')], '4 × 25 = 100, nhân với 13 rất nhanh: 1300.')

K('TH_04_SO_UOCLUONG_TINH')
q('de', 'Ước lượng 572 : 21 khoảng bao nhiêu?', 'Gần 30, nhưng bé hơn 30', [('Khoảng 300', 'L1'), ('Khoảng 3', 'L1')], '21 gần 20, 572 gần 600; 600 : 20 = 30. Vì 21 × 30 = 630 lớn hơn 572 nên thương bé hơn 30.')
q('vua', 'Ước lượng 398 + 203 khoảng bao nhiêu?', 'Khoảng 600', [('Khoảng 500', 'L1'), ('Khoảng 700', 'L1')], '398 gần 400, 203 gần 200: khoảng 600.', t="f'Khoảng {round(398,-2)+round(203,-2)}'")
q('kho', 'Mai mua 3 món giá 19 000, 31 000 và 48 000 đồng. Ước lượng tổng tiền.', 'Khoảng 100 000 đồng', [('Khoảng 70 000 đồng', 'L1'), ('Khoảng 200 000 đồng', 'L1'), ('Khoảng 10 000 đồng', 'L1')], '20 000 + 30 000 + 50 000 = 100 000.', t="f'Khoảng {round(19000,-4)+round(31000,-4)+round(48000,-4):,} đồng'.replace(',', ' ')")

K('TH_04_SO_BTCHU_TINH')
q('de', 'Với a = 5, giá trị của 3 × a là bao nhiêu?', '15', [('35', 'L1'), ('8', 'khac')], '3 × a = 3 × 5 = 15.', t='3*5')
q('vua', 'Với m = 4, n = 6, tính m + n × 2.', '16', [('20', 'L2'), ('46', 'L1')], 'Nhân trước: 6 × 2 = 12; 4 + 12 = 16.', t='4+6*2')
q('kho', 'Với a = 2, b = 3, c = 4, tính a × b + c.', '10', [('14', 'L2'), ('234', 'L1'), ('9', 'khac')], 'a × b = 6; 6 + 4 = 10.', t='2*3+4')

K('TH_04_SO_PHAN_PHOI_NHAN_CONG')
q('de', 'Tính: 3 × (4 + 5)', '27', [('17', 'L1'), ('12', 'khac')], '3 × 4 + 3 × 5 = 12 + 15 = 27.', t='3*(4+5)')
q('vua', 'Biểu thức nào bằng 6 × (10 + 2)?', '6 × 10 + 6 × 2', [('6 × 10 + 2', 'L1'), ('6 + 10 × 2', 'khac')], 'Nhân 6 với từng số hạng rồi cộng.')
q('kho', 'Tính nhanh: 25 × 7 + 25 × 3', '250', [('178', 'L1'), ('100', 'khac'), ('2500', 'khac')], '25 × (7 + 3) = 25 × 10 = 250.', t='25*7+25*3')

K('TH_04_SO_BAITOAN_TBC')
q('de', 'Hai thùng có 40 l và 60 l dầu. Trung bình mỗi thùng có bao nhiêu lít?', '50 l', [('100 l', 'L1'), ('20 l', 'khac')], '(40 + 60) : 2 = 50 l.', t="f'{(40+60)//2} l'")
q('vua', 'Ba ngày bán được 120 kg, 150 kg, 180 kg gạo. Trung bình mỗi ngày bán bao nhiêu?', '150 kg', [('450 kg', 'L1'), ('225 kg', 'L2')], '(120 + 150 + 180) : 3 = 150 kg.', t="f'{(120+150+180)//3} kg'")
q('kho', 'Trung bình cộng hai số là 35, một số là 30. Số kia là bao nhiêu?', '40', [('5', 'khac'), ('70', 'L1'), ('35', 'L2')], 'Tổng hai số: 35 × 2 = 70; số kia: 70 − 30 = 40.', t='35*2-30')

K('TH_04_SO_BAITOAN_TONG_HIEU')
q('de', 'Tổng hai số là 50, hiệu là 10. Số lớn là bao nhiêu?', '30', [('25', 'L1'), ('20', 'L2')], 'Số lớn = (tổng + hiệu) : 2 = (50 + 10) : 2 = 30.', t='(50+10)//2')
q('vua', 'Mai và Tũn có 36 cái kẹo, Mai nhiều hơn Tũn 8 cái. Tũn có mấy cái?', '14 cái', [('18 cái', 'L1'), ('22 cái', 'L2')], 'Số bé = (36 − 8) : 2 = 14.', t="f'{(36-8)//2} cái'")
q('kho', 'Một hình chữ nhật có chu vi 40 cm, chiều dài hơn chiều rộng 4 cm. Chiều dài là bao nhiêu?', '12 cm', [('10 cm', 'L1'), ('8 cm', 'L2'), ('22 cm', 'khac')], 'Nửa chu vi: 20 cm. Chiều dài = (20 + 4) : 2 = 12 cm.', t="f'{(40//2+4)//2} cm'")

K('TH_04_SO_BAITOAN_RUTVEDONVI')
q('de', '3 quyển vở giá 24 000 đồng. 5 quyển như thế giá bao nhiêu?', '40 000 đồng', [('120 000 đồng', 'L1'), ('360 000 đồng', 'L2')], 'Một quyển: 24 000 : 3 = 8000. Năm quyển: 8000 × 5 = 40 000.', t="f'{24000//3*5:,} đồng'.replace(',', ' ')")
q('vua', '4 xe chở 32 tạ gạo. 7 xe như thế chở bao nhiêu tạ?', '56 tạ', [('224 tạ', 'L1'), ('896 tạ', 'L2')], 'Một xe: 32 : 4 = 8 tạ. Bảy xe: 8 × 7 = 56 tạ.', t="f'{32//4*7} tạ'")
q('kho', '6 bao như nhau nặng 300 kg. 9 bao nặng bao nhiêu?', '450 kg', [('2700 kg', 'L1'), ('16 200 kg', 'L2'), ('303 kg', 'khac')], 'Một bao: 300 : 6 = 50 kg. Chín bao: 50 × 9 = 450 kg.', t="f'{300//6*9} kg'")

K('TH_04_SO_CONG_NHIEU_CS')
q('de', 'Tính: 352 718 + 46 150', '398 868', [('814 218', 'L1'), ('398 858', 'khac')], 'Đặt thẳng cột từ hàng đơn vị rồi cộng: 398 868.', t='352718+46150')
q('vua', 'Tính: 2 458 376 + 1 325 948', '3 784 324', [('3 773 214', 'L2'), ('3 783 324', 'L2')], 'Cộng từ phải sang, nhớ đúng mỗi lượt: 3 784 324.', t='2458376+1325948')
q('kho', 'Năm ngoái huyện trồng 125 480 cây, năm nay trồng 97 650 cây. Cả hai năm trồng bao nhiêu cây?', '223 130 cây', [('1 101 980 cây', 'L1'), ('212 030 cây', 'L2'), ('222 130 cây', 'L2')], '125 480 + 97 650 = 223 130.', t="f'{125480+97650:,} cây'.replace(',', ' ')")

K('TH_04_SO_TRU_NHIEU_CS')
q('de', 'Tính: 500 000 − 123 456', '376 544', [('487 654', 'L1'), ('423 456', 'L2')], 'Mượn liên tiếp qua các chữ số 0: 376 544.', t='500000-123456')
q('vua', 'Tính: 4 052 318 − 1 237 105', '2 815 213', [('3 225 213', 'L2'), ('2 825 213', 'L1')], 'Trừ từ phải sang, mượn đúng: 2 815 213.', t='4052318-1237105')
q('kho', 'Quãng đường dài 1 200 000 m, đã đi 485 300 m. Còn lại bao nhiêu mét?', '714 700 m', [('724 700 m', 'L1'), ('1 285 300 m', 'L2'), ('815 300 m', 'khac')], '1 200 000 − 485 300 = 714 700 m.', t="f'{1200000-485300:,} m'.replace(',', ' ')")

K('TH_04_SO_PS_KHAINIEM')
q('de', 'Thanh kẹo chia 5 phần bằng nhau, Mai ăn 3 phần. Mai ăn mấy phần thanh kẹo?', '3/5', [('5/3', 'L1'), ('3/8', 'khac')], 'Mẫu số 5 là số phần bằng nhau, tử số 3 là số phần đã lấy.', t=f'{F}(3,5)')
q('vua', 'Trong phân số 4/7, số nào là mẫu số?', '7', [('4', 'L1'), ('11', 'khac')], 'Mẫu số là số viết dưới gạch ngang: 7.')
q('kho', 'Cái bánh cắt thành 4 miếng to nhỏ khác nhau, Tũn lấy 1 miếng. Có viết được Tũn lấy 1/4 cái bánh không?', 'Không, vì các miếng không bằng nhau', [('Có, vì có 4 miếng', 'L2'), ('Có, Tũn lấy 4/1', 'L1')], 'Chỉ viết phân số khi chia thành các phần bằng nhau.')

K('TH_04_SO_PS_DOCVIET')
q('de', 'Phân số 3/5 đọc là gì?', 'ba phần năm', [('năm phần ba', 'L1'), ('ba năm', 'khac')], 'Đọc tử số trước, rồi "phần", rồi mẫu số.')
q('vua', 'Phân số "bảy phần mười" viết là gì?', '7/10', [('10/7', 'L2'), ('1/7', 'khac')], 'Tử số 7 ở trên, mẫu số 10 ở dưới.', t=f'{F}(7,10)')
q('kho', 'Phân số có tử số 4, mẫu số 9 đọc là gì?', 'bốn phần chín', [('chín phần bốn', 'L1'), ('bốn chín', 'khac'), ('chín bốn', 'L2')], 'Tử số 4, mẫu số 9: bốn phần chín.')

K('TH_04_SO_PS_TINHCHAT')
q('de', 'Nhân cả tử và mẫu của 2/3 với 2 được phân số nào?', '4/6', [('4/3', 'L1'), ('4/5', 'L2')], 'Nhân cả tử và mẫu với cùng một số: 2 × 2 / 3 × 2 = 4/6.', t=f'{F}(4,6)')
q('vua', 'Phân số nào bằng 1/2?', '3/6', [('3/2', 'L1'), ('2/3', 'L2')], 'Nhân cả tử và mẫu của 1/2 với 3: 3/6.', t=f'{F}(1,2)')
q('kho', 'Cộng 1 vào cả tử và mẫu của 1/2 được 2/3. 2/3 có bằng 1/2 không?', 'Không, vì cộng cùng số vào tử và mẫu làm thay đổi phân số', [('Có, vì làm giống nhau cả tử và mẫu', 'L2'), ('Có, vì đã nhân', 'L1')], 'Chỉ nhân hoặc chia cả tử và mẫu cho cùng một số mới được phân số bằng nó.')

K('TH_04_SO_PS_RUTGON_L4')
q('de', 'Rút gọn phân số 6/8 đến tối giản.', '3/4', [('3/8', 'L1'), ('6/4', 'L1')], 'Chia cả tử và mẫu cho 2: 3/4.', t=f'{F}(6,8)')
q('vua', 'Rút gọn phân số 12/18 đến tối giản.', '2/3', [('6/9', 'L2'), ('4/9', 'L1')], 'Chia cả tử và mẫu cho 6: 2/3. 6/9 chưa tối giản.', t=f'{F}(12,18)')
q('kho', 'Phân số nào là phân số tối giản?', '5/7', [('10/14', 'L2'), ('4/6', 'L2'), ('9/12', 'L2')], '5 và 7 không cùng chia hết cho số nào lớn hơn 1.')

K('TH_04_SO_PS_QUYDONG_L4')
q('de', 'Quy đồng mẫu số 1/2 và 3/4 (mẫu chung 4).', '2/4 và 3/4', [('1/4 và 3/4', 'L1'), ('3/4 và 3/4', 'L2')], '1/2 = 1 × 2 / 2 × 2 = 2/4; giữ 3/4.')
q('vua', 'Quy đồng mẫu số 2/3 và 5/6 (mẫu chung 6).', '4/6 và 5/6', [('2/6 và 5/6', 'L1'), ('6/6 và 5/6', 'L2')], '2/3 = 4/6 (nhân cả tử và mẫu với 2).')
q('kho', 'Quy đồng mẫu số 3/5 và 7/10 (mẫu chung 10).', '6/10 và 7/10', [('3/10 và 7/10', 'L1'), ('8/10 và 7/10', 'L2'), ('3/5 và 7/5', 'khac')], '3/5 = 6/10 (nhân cả tử và mẫu với 2).')

K('TH_04_SO_BAITOAN_PS')
q('de', 'Lớp có 30 bạn, 2/3 số bạn thích bơi. Có bao nhiêu bạn thích bơi?', '20 bạn', [('10 bạn', 'khac'), ('45 bạn', 'L1')], '30 : 3 × 2 = 20 bạn.', t="f'{30//3*2} bạn'")
q('vua', 'Mai đọc 1/4 quyển sách hôm qua và 2/4 hôm nay. Mai đã đọc mấy phần quyển sách?', '3/4', [('3/8', 'khac'), ('1/2', 'khac')], '1/4 + 2/4 = 3/4.', t=f'{F}(1,4)+{F}(2,4)')
q('kho', 'Tính: 2 + 1/3', '7/3', [('3/5', 'L2'), ('3/3', 'khac'), ('2/3', 'khac')], 'Viết 2 = 6/3; 6/3 + 1/3 = 7/3. Không cộng 2 vào cả tử và mẫu.', t=f'2+{F}(1,3)')

K('TH_04_SO_PS_CONG_CUNGMAU')
q('de', 'Tính: 2/7 + 3/7', '5/7', [('5/14', 'L1'), ('6/7', 'khac')], 'Cộng tử, giữ mẫu: 5/7.', t=f'{F}(2,7)+{F}(3,7)')
q('vua', 'Tính: 1/5 + 3/5', '4/5', [('4/10', 'L1'), ('3/5', 'khac')], 'Cộng tử, giữ mẫu: 4/5.', t=f'{F}(1,5)+{F}(3,5)')
q('kho', 'Bà cho Mai 3/8 cái bánh, cho Tũn 4/8 cái bánh. Hai bạn được mấy phần cái bánh?', '7/8', [('7/16', 'L1'), ('1/8', 'khac'), ('12/8', 'khac')], '3/8 + 4/8 = 7/8.', t=f'{F}(3,8)+{F}(4,8)')

K('TH_04_SO_PS_TRU_CUNGMAU')
q('de', 'Tính: 5/9 − 2/9', '3/9', [('3/0', 'L1'), ('7/9', 'khac')], 'Trừ tử, giữ mẫu: 3/9.', t=f'{F}(5,9)-{F}(2,9)')
q('vua', 'Tính: 7/8 − 3/8', '4/8', [('4/0', 'L1'), ('10/8', 'khac')], 'Trừ tử, giữ mẫu: 4/8.', t=f'{F}(7,8)-{F}(3,8)')
q('kho', 'Chai nước đầy 5/6 lít, Tũn uống 2/6 lít. Còn lại bao nhiêu lít?', '3/6 lít', [('3/0 lít', 'L1'), ('7/6 lít', 'khac'), ('3/12 lít', 'khac')], '5/6 − 2/6 = 3/6 lít.', t=f'{F}(5,6)-{F}(2,6)')

K('TH_04_SO_PS_CONG_KHACMAU')
q('de', 'Tính: 1/2 + 1/4', '3/4', [('2/6', 'L1'), ('2/4', 'L2')], 'Quy đồng 1/2 = 2/4; 2/4 + 1/4 = 3/4.', t=f'{F}(1,2)+{F}(1,4)')
q('vua', 'Tính: 1/3 + 1/6', '3/6', [('2/9', 'L1'), ('2/6', 'L2')], 'Quy đồng 1/3 = 2/6; 2/6 + 1/6 = 3/6.', t=f'{F}(1,3)+{F}(1,6)')
q('kho', 'Tính: 2/5 + 3/10', '7/10', [('5/15', 'L1'), ('5/10', 'L2'), ('6/10', 'khac')], 'Quy đồng 2/5 = 4/10; 4/10 + 3/10 = 7/10.', t=f'{F}(2,5)+{F}(3,10)')

K('TH_04_SO_PS_TRU_KHACMAU')
q('de', 'Tính: 3/4 − 1/2', '1/4', [('2/2', 'L1'), ('2/4', 'L2')], 'Quy đồng 1/2 = 2/4; 3/4 − 2/4 = 1/4.', t=f'{F}(3,4)-{F}(1,2)')
q('vua', 'Tính: 5/6 − 1/3', '3/6', [('4/3', 'L1'), ('4/6', 'L2')], 'Quy đồng 1/3 = 2/6; 5/6 − 2/6 = 3/6.', t=f'{F}(5,6)-{F}(1,3)')
q('kho', 'Tính: 9/10 − 2/5', '5/10', [('7/5', 'L1'), ('7/10', 'L2'), ('11/10', 'khac')], 'Quy đồng 2/5 = 4/10; 9/10 − 4/10 = 5/10.', t=f'{F}(9,10)-{F}(2,5)')

K('TH_04_SO_PS_SOSANH_CUNGMAU')
q('de', 'Chọn dấu đúng: 3/7 ... 5/7', '3/7 < 5/7', [('3/7 > 5/7', 'khac'), ('3/7 = 5/7', 'L1')], 'Cùng mẫu số, tử số bé hơn thì phân số bé hơn.')
q('vua', 'Xếp từ bé đến lớn: 4/9, 1/9, 7/9.', '1/9, 4/9, 7/9', [('7/9, 4/9, 1/9', 'khac'), ('4/9, 1/9, 7/9', 'khac')], 'Cùng mẫu, so tử: 1 < 4 < 7.')
q('kho', 'So sánh 6/8 và 3/8.', '6/8 > 3/8', [('6/8 = 3/8 vì cùng mẫu số', 'L1'), ('6/8 < 3/8', 'khac')], 'Cùng mẫu thì so tử số: 6 > 3.')

K('TH_04_SO_PS_SOSANH_KHACMAU')
q('de', 'Chọn dấu đúng: 1/2 ... 3/8', '1/2 > 3/8', [('1/2 < 3/8', 'L2'), ('1/2 = 3/8', 'khac')], 'Quy đồng 1/2 = 4/8; 4/8 > 3/8.')
q('vua', 'Phân số nào lớn hơn: 2/3 hay 5/6?', '5/6', [('2/3', 'khac'), ('Bằng nhau', 'khac')], 'Quy đồng 2/3 = 4/6; 5/6 > 4/6.', t=f'max({F}(2,3),{F}(5,6))')
q('kho', 'Phân số nào lớn hơn: 1/3 hay 1/6?', '1/3', [('1/6 vì mẫu số lớn hơn', 'L1'), ('Bằng nhau vì cùng tử', 'khac')], 'Quy đồng 1/3 = 2/6 > 1/6. Mẫu lớn hơn thì mỗi phần nhỏ hơn.', t=f'max({F}(1,3),{F}(1,6))')

K('TH_04_SO_PS_MIN_MAX_CUNGMAU')
q('de', 'Phân số lớn nhất trong 2/5, 4/5, 1/5, 3/5 là phân số nào?', '4/5', [('1/5', 'khac'), ('2/5', 'khac')], 'Cùng mẫu, tử lớn nhất là 4.', t=f'max({F}(2,5),{F}(4,5),{F}(1,5),{F}(3,5))')
q('vua', 'Phân số bé nhất trong 7/10, 3/10, 9/10 là phân số nào?', '3/10', [('9/10', 'khac'), ('Ba phân số bằng nhau vì cùng mẫu', 'L1')], 'Cùng mẫu, tử bé nhất là 3.', t=f'min({F}(7,10),{F}(3,10),{F}(9,10))')
q('kho', 'Mai, Tũn, Na ăn lần lượt 2/8, 5/8, 3/8 cái bánh. Ai ăn nhiều nhất?', 'Tũn', [('Mai', 'khac'), ('Ba bạn như nhau vì cùng mẫu 8', 'L1')], 'So tử số: 5 lớn nhất.')

K('TH_04_SO_PS_MIN_MAX_KHACMAU')
q('de', 'Phân số lớn nhất trong 1/2, 3/4, 5/8 là phân số nào?', '3/4', [('5/8', 'L1'), ('1/2', 'khac')], 'Quy đồng mẫu 8: 4/8, 6/8, 5/8. Lớn nhất 6/8 = 3/4.', t=f'max({F}(1,2),{F}(3,4),{F}(5,8))')
q('vua', 'Phân số bé nhất trong 2/3, 5/6, 7/12 là phân số nào?', '7/12', [('2/3', 'L1'), ('5/6', 'khac')], 'Mẫu 12: 8/12, 10/12, 7/12. Bé nhất 7/12.', t=f'min({F}(2,3),{F}(5,6),{F}(7,12))')
q('kho', 'Ba bạn chạy 3/5 km, 7/10 km, 1/2 km. Quãng đường dài nhất là bao nhiêu?', '7/10 km', [('3/5 km', 'khac'), ('1/2 km', 'khac')], 'Mẫu 10: 6/10, 7/10, 5/10. Dài nhất 7/10 km.', t=f'max({F}(3,5),{F}(7,10),{F}(1,2))')

K('TH_04_SO_PS_NHAN')
q('de', 'Tính: 2/3 × 4/5', '8/15', [('8/5', 'L1'), ('10/12', 'L2')], 'Tử nhân tử, mẫu nhân mẫu: 8/15.', t=f'{F}(2,3)*{F}(4,5)')
q('vua', 'Tính: 3/4 × 1/2', '3/8', [('3/4', 'L1'), ('6/4', 'L2')], '3 × 1 / 4 × 2 = 3/8.', t=f'{F}(3,4)*{F}(1,2)')
q('kho', 'Tấm kính hình chữ nhật dài 3/4 m, rộng 2/5 m. Diện tích là bao nhiêu mét vuông?', '6/20 m²', [('6/5 m²', 'L1'), ('15/8 m²', 'L2'), ('5/9 m²', 'khac')], '3/4 × 2/5 = 6/20 m².', t=f'{F}(3,4)*{F}(2,5)')

K('TH_04_SO_PS_CHIA')
q('de', 'Tính: 2/3 : 4/5', '10/12', [('12/10', 'L1'), ('8/15', 'L2')], 'Nhân với phân số thứ hai đảo ngược: 2/3 × 5/4 = 10/12.', t=f'{F}(2,3)/{F}(4,5)')
q('vua', 'Tính: 1/2 : 1/4', '2', [('1/8', 'L2'), ('1/2', 'L1')], '1/2 × 4/1 = 4/2 = 2.', t=f'{F}(1,2)/{F}(1,4)')
q('kho', 'Có 3/4 kg đường chia vào các túi, mỗi túi 1/8 kg. Được mấy túi?', '6 túi', [('3/32 túi', 'L2'), ('1/6 túi', 'L1'), ('4 túi', 'khac')], '3/4 : 1/8 = 3/4 × 8/1 = 24/4 = 6 túi.', t=f'{F}(3,4)/{F}(1,8)')

K('TH_04_HH_DL_GOC_NHON_TU_BET')
q('de', 'Góc có số đo 120° là góc gì?', 'Góc tù', [('Góc nhọn', 'khac'), ('Góc vuông', 'khac')], 'Góc tù lớn hơn góc vuông và bé hơn góc bẹt.')
q('vua', 'Góc A có cạnh dài 2 cm, góc B có cạnh dài 8 cm. Cả hai đều 60°. Góc nào lớn hơn?', 'Hai góc bằng nhau', [('Góc B vì cạnh dài hơn', 'L1'), ('Góc A', 'khac')], 'Độ lớn góc không phụ thuộc độ dài cạnh.')
q('kho', 'Hai cạnh của góc tạo thành một đường thẳng. Đó là góc gì?', 'Góc bẹt', [('Không phải là góc', 'L2'), ('Góc tù', 'khac'), ('Góc vuông', 'khac')], 'Góc bẹt bằng hai góc vuông, hai cạnh thẳng hàng.')

K('TH_04_HH_DL_VE_LAPGHEP_L4')
q('de', 'Ghép hai hình tam giác vuông bằng nhau để được hình chữ nhật, ghép thế nào?', 'Ghép khít cạnh huyền (cạnh dài nhất) vào nhau', [('Đặt chồng một phần', 'L1'), ('Để hở giữa hai hình', 'L1')], 'Hai tam giác vuông bằng nhau ghép theo cạnh dài nhất tạo hình chữ nhật.')
q('vua', 'Vẽ hình vuông cạnh 4 cm trên giấy kẻ ô 1 cm, mỗi cạnh vẽ qua mấy ô?', '4 ô', [('5 ô', 'L2'), ('8 ô', 'L2')], 'Mỗi ô 1 cm, cạnh 4 cm đi qua 4 ô.', t="f'{4//1} ô'")
q('kho', 'Muốn tạo khối lập phương từ giấy, cần mấy hình vuông bằng nhau?', '6 hình vuông', [('4 hình vuông', 'khac'), ('8 hình vuông', 'khac')], 'Khối lập phương có 6 mặt.')

K('TH_04_HH_DL_BAITOAN_HH_L4')
q('de', 'Hình có 4 cạnh bằng nhau nhưng không có góc vuông là hình gì?', 'Hình thoi', [('Hình vuông vì trông giống', 'L1'), ('Hình chữ nhật', 'khac')], 'Bốn cạnh bằng nhau, không có góc vuông: hình thoi.')
q('vua', 'Hình có 2 cặp cạnh đối song song và bằng nhau, đặt nằm nghiêng. Đó là hình gì?', 'Hình bình hành', [('Không xác định vì bị nghiêng', 'L1'), ('Hình tam giác', 'khac')], 'Nhận dạng theo cạnh và góc, không theo dáng.')
q('kho', 'Miếng bìa có 4 góc vuông, 4 cạnh bằng nhau, được xoay 45°. Đó là hình gì?', 'Hình vuông', [('Hình thoi, vì trông như quả trám', 'L1'), ('Hình bình hành', 'L1')], 'Xoay hình không đổi đặc điểm: vẫn là hình vuông.')

K('TH_04_HH_DL_KL_YEN_TA_TAN')
q('de', '1 tạ bằng bao nhiêu ki-lô-gam?', '100 kg', [('10 kg', 'L1'), ('1000 kg', 'khac')], '1 yến = 10 kg; 1 tạ = 100 kg; 1 tấn = 1000 kg.')
q('vua', '1 tấn bằng bao nhiêu ki-lô-gam?', '1000 kg', [('100 kg', 'L2'), ('10 kg', 'khac')], '1 tấn = 1000 kg.')
q('kho', '3 tạ = ... kg', '300 kg', [('30 kg', 'L1'), ('3000 kg', 'L2'), ('3 kg', 'khac')], '3 × 100 = 300 kg.', t="f'{3*100} kg'")

K('TH_04_HH_DL_DT_DM2_M2_MM2')
q('de', '1 dm² bằng bao nhiêu xăng-ti-mét vuông?', '100 cm²', [('10 cm²', 'L1'), ('1000 cm²', 'khac')], 'Hình vuông 1 dm × 1 dm = 10 cm × 10 cm = 100 cm².')
q('vua', '1 m² bằng bao nhiêu đề-xi-mét vuông?', '100 dm²', [('10 dm²', 'L1'), ('1000 dm²', 'khac')], '1 m² = 100 dm².')
q('kho', '5 dm² = ... cm²', '500 cm²', [('50 cm²', 'L1'), ('5000 cm²', 'khac'), ('5 cm²', 'khac')], '5 × 100 = 500 cm².', t="f'{5*100} cm²'")

K('TH_04_HH_DL_TG_GIAY_THEKI')
q('de', 'Năm 2026 thuộc thế kỉ nào?', 'Thế kỉ XXI', [('Thế kỉ XX', 'L1'), ('Thế kỉ XXII', 'khac')], 'Từ năm 2001 đến năm 2100 là thế kỉ XXI.')
q('vua', '1 phút bằng bao nhiêu giây?', '60 giây', [('100 giây', 'L2'), ('10 giây', 'khac')], '1 phút = 60 giây.')
q('kho', '1 thế kỉ bằng bao nhiêu năm?', '100 năm', [('10 năm', 'khac'), ('1000 năm', 'khac'), ('60 năm', 'L2')], '1 thế kỉ = 100 năm.')

K('TH_04_HH_DL_DOGOC_DO')
q('de', 'Góc vuông có số đo bao nhiêu độ?', '90°', [('100°', 'khac'), ('60°', 'khac')], 'Góc vuông bằng 90°.')
q('vua', 'Kéo dài hai cạnh của góc 60° thêm 5 cm. Số đo góc thay đổi thế nào?', 'Vẫn là 60°', [('Lớn hơn 60°', 'L1'), ('Thành 65°', 'L1')], 'Số đo góc không phụ thuộc độ dài cạnh.', t="f'Vẫn là {60}°'")
q('kho', 'Góc bẹt có số đo bao nhiêu độ?', '180°', [('90°', 'khac'), ('360°', 'khac'), ('120°', 'khac')], 'Góc bẹt = 2 góc vuông = 180°.')

K('TH_04_HH_DL_DUNGCU_L4')
q('de', 'Cân chia vạch 5 kg, kim ở vạch thứ 3 sau vạch 0. Vật nặng bao nhiêu?', '15 kg', [('3 kg', 'L1'), ('8 kg', 'L1')], '5 × 3 = 15 kg.', t="f'{5*3} kg'")
q('vua', 'Ca đong chia vạch 100 ml, nước ở vạch thứ 7. Có bao nhiêu nước?', '700 ml', [('7 ml', 'L1'), ('70 ml', 'L1')], '100 × 7 = 700 ml.', t="f'{100*7} ml'")
q('kho', 'Đồng hồ bấm giây: kim chỉ vạch thứ 9 sau vạch 0, mỗi vạch 5 giây. Đã qua bao nhiêu giây?', '45 giây', [('9 giây', 'L1'), ('14 giây', 'L1'), ('90 giây', 'khac')], '5 × 9 = 45 giây.', t="f'{5*9} giây'")

K('TH_04_HH_DL_THUOC_DOGOC')
q('de', 'Đo góc bằng thước đo góc, tâm thước đặt ở đâu?', 'Trùng đỉnh của góc', [('Ở một điểm trên cạnh', 'L2'), ('Ở đầu cạnh', 'L2')], 'Tâm thước trùng đỉnh góc, một cạnh trùng vạch 0.')
q('vua', 'Một cạnh góc đi qua vạch 0 của vòng ngoài. Cạnh kia chỉ 60 ở vòng ngoài, 120 ở vòng trong. Góc bao nhiêu độ?', '60°', [('120°', 'L1'), ('180°', 'khac')], 'Đọc trên cùng vòng có vạch 0 đi qua cạnh thứ nhất: 60°.', t="f'{60}°'")
q('kho', 'Góc tạo bởi kim giờ và kim phút lúc 3 giờ đúng là bao nhiêu độ?', '90°', [('60°', 'L1'), ('30°', 'khac'), ('180°', 'khac')], 'Lúc 3 giờ hai kim tạo góc vuông: 90°.')

K('TH_04_HH_DL_DOIDONVI_DODAI_L4')
q('de', '7 km = ... m', '7000 m', [('700 m', 'L1'), ('70 000 m', 'L1')], '1 km = 1000 m.', t="f'{7*1000} m'")
q('vua', '45 000 mm = ... m', '45 m', [('45 000 000 m', 'L2'), ('450 m', 'L1')], '1000 mm = 1 m nên chia cho 1000.', t="f'{45000//1000} m'")
q('kho', 'Quãng đường 3 km 250 m bằng bao nhiêu mét?', '3250 m', [('3025 m', 'L1'), ('325 m', 'L1'), ('3 250 000 m', 'L2')], '3 km = 3000 m; 3000 + 250 = 3250 m.', t="f'{3000+250} m'")

K('TH_04_HH_DL_DOIDONVI_DT_L4')
q('de', '3 m² = ... dm²', '300 dm²', [('30 dm²', 'L1'), ('3000 dm²', 'khac')], '1 m² = 100 dm².', t="f'{3*100} dm²'")
q('vua', '800 cm² = ... dm²', '8 dm²', [('80 dm²', 'L1'), ('80 000 dm²', 'khac')], '100 cm² = 1 dm².', t="f'{800//100} dm²'")
q('kho', '2 cm² = ... mm²', '200 mm²', [('20 mm²', 'L1'), ('2000 mm²', 'khac'), ('2 mm²', 'khac')], '1 cm² = 100 mm².', t="f'{2*100} mm²'")

K('TH_04_HH_DL_DOIDONVI_KL_L4')
q('de', '5 yến = ... kg', '50 kg', [('500 kg', 'L1'), ('5000 kg', 'L1')], '1 yến = 10 kg.', t="f'{5*10} kg'")
q('vua', '2 tấn 300 kg = ... kg', '2300 kg', [('2030 kg', 'L1'), ('230 kg', 'L1')], '2 tấn = 2000 kg; 2000 + 300 = 2300 kg.', t="f'{2000+300} kg'")
q('kho', '40 tạ = ... tấn', '4 tấn', [('40 tấn', 'L1'), ('400 tấn', 'L1'), ('0 tấn', 'khac')], '10 tạ = 1 tấn nên 40 tạ = 4 tấn.', t="f'{40//10} tấn'")

K('TH_04_HH_DL_DOIDONVI_DUNGTICH_L4')
q('de', '4 l 250 ml = ... ml', '4250 ml', [('254 ml', 'L1'), ('4025 ml', 'khac')], '4 l = 4000 ml; 4000 + 250 = 4250 ml.', t="f'{4000+250} ml'")
q('vua', 'Bình có 3 l nước, đổ thêm 750 ml. Bình có bao nhiêu mi-li-lít?', '3750 ml', [('753 ml', 'L1'), ('1050 ml', 'L1')], '3000 + 750 = 3750 ml.', t="f'{3000+750} ml'")
q('kho', 'Thùng 20 l rót đều vào các chai 500 ml. Được mấy chai?', '40 chai', [('4 chai', 'khac'), ('25 chai', 'L1'), ('400 chai', 'khac')], '20 l = 20 000 ml; 20 000 : 500 = 40 chai.', t="f'{20000//500} chai'")

K('TH_04_HH_DL_DOIDONVI_TG_L4')
q('de', '3 phút 20 giây = ... giây', '200 giây', [('320 giây', 'L1'), ('23 giây', 'khac')], '3 × 60 + 20 = 200 giây.', t="f'{3*60+20} giây'")
q('vua', '2 giờ 15 phút = ... phút', '135 phút', [('215 phút', 'L1'), ('17 phút', 'khac')], '2 × 60 + 15 = 135 phút.', t="f'{2*60+15} phút'")
q('kho', 'Tũn chạy hết 1 phút 30 giây, Mai chạy hết 95 giây. Ai chạy nhanh hơn?', 'Tũn', [('Mai, vì Tũn chạy 130 giây', 'L1'), ('Bằng nhau', 'khac')], 'Tũn: 60 + 30 = 90 giây, ít hơn 95 giây của Mai nên Tũn nhanh hơn.')

K('TH_04_HH_DL_DOIDONVI_TIEN_L4')
q('de', 'Mua đồ hết 135 000 đồng, đưa 200 000 đồng. Được trả lại bao nhiêu?', '65 000 đồng', [('75 000 đồng', 'L1'), ('65 000', 'L2')], '200 000 − 135 000 = 65 000 đồng.', t="f'{200000-135000:,} đồng'.replace(',', ' ')")
q('vua', 'Mỗi kg táo giá 45 000 đồng. Mua 3 kg hết bao nhiêu?', '135 000 đồng', [('135 000', 'L2'), ('48 000 đồng', 'khac')], '45 000 × 3 = 135 000 đồng.', t="f'{45000*3:,} đồng'.replace(',', ' ')")
q('kho', 'Mẹ đưa 500 000 đồng mua 2 áo, mỗi áo 180 000 đồng. Được trả lại bao nhiêu?', '140 000 đồng', [('320 000 đồng', 'L1'), ('140 000', 'L2'), ('240 000 đồng', 'L1')], '180 000 × 2 = 360 000; 500 000 − 360 000 = 140 000 đồng.', t="f'{500000-180000*2:,} đồng'.replace(',', ' ')")

K('TH_04_HH_DL_UOCLUONG_L4')
q('de', 'Con bò nặng khoảng bao nhiêu?', 'Khoảng 3 tạ', [('Khoảng 3 kg', 'L1'), ('Khoảng 3 yến', 'L1')], 'Con bò nặng khoảng 300 kg, tức 3 tạ.')
q('vua', 'Diện tích một phòng học khoảng bao nhiêu?', 'Khoảng 50 m²', [('Khoảng 50 cm²', 'L1'), ('Khoảng 50 dm²', 'L1')], 'Phòng học khoảng 7 m × 7 m, gần 50 m².')
q('kho', 'Một chiếc xe tải nhỏ chở được khoảng bao nhiêu hàng?', 'Khoảng 2 tấn', [('Khoảng 2 kg', 'L1'), ('Khoảng 2 yến', 'L1'), ('Khoảng 2 g', 'L1')], 'Xe tải nhỏ chở khoảng 2 tấn.')

K('TH_04_HH_DL_BAITOAN_DOLUONG_L4')
q('de', 'Kho có 2 tấn gạo, đã xuất 750 kg. Còn bao nhiêu ki-lô-gam?', '1250 kg', [('748 kg', 'L1'), ('1250', 'L2')], '2 tấn = 2000 kg; 2000 − 750 = 1250 kg.', t="f'{2000-750} kg'")
q('vua', 'Mảnh vườn hình chữ nhật dài 25 m, rộng 12 m. Diện tích là bao nhiêu?', '300 m²', [('74 m', 'khac'), ('300', 'L2')], '25 × 12 = 300 m².', t="f'{25*12} m²'")
q('kho', 'Một bộ phim dài 1 giờ 40 phút, bắt đầu lúc 19 giờ 30 phút. Phim kết thúc lúc mấy giờ?', '21 giờ 10 phút', [('20 giờ 70 phút', 'L1'), ('20 giờ 10 phút', 'khac'), ('21 giờ 10', 'L2')], '19 giờ 30 + 1 giờ 40 = 20 giờ 70 phút = 21 giờ 10 phút.', t="f'{(19*60+30+100)//60} giờ {(19*60+30+100)%60} phút'")

K('TH_04_HH_DL_VUONGGOC')
q('de', 'Hai đường thẳng cắt nhau tạo thành 4 góc vuông. Hai đường thẳng đó thế nào?', 'Vuông góc với nhau', [('Song song', 'khac'), ('Chỉ cắt nhau, không vuông góc', 'khac')], 'Cắt nhau tạo 4 góc vuông là vuông góc.')
q('vua', 'Hai đường thẳng cắt nhau tạo góc 60°. Chúng có vuông góc không?', 'Không, vì góc không phải 90°', [('Có, vì cắt nhau', 'L1'), ('Có, vì là đường thẳng', 'L1')], 'Chỉ vuông góc khi tạo góc 90°.')
q('kho', 'Hình chữ nhật bị xoay nghiêng. Hai cạnh kề nhau có còn vuông góc không?', 'Vẫn vuông góc', [('Không còn vuông góc', 'L2'), ('Thành song song', 'khac')], 'Xoay hình không đổi góc.')

K('TH_04_HH_DL_SONGSONG')
q('de', 'Hai cạnh đối diện của hình chữ nhật có quan hệ gì?', 'Song song với nhau', [('Vuông góc với nhau', 'L2'), ('Cắt nhau', 'khac')], 'Cạnh đối diện của hình chữ nhật song song.')
q('vua', 'Hai đoạn thẳng ngắn không chạm nhau, nhưng kéo dài thì cắt nhau. Chúng có song song không?', 'Không', [('Có, vì không chạm nhau', 'L1'), ('Có, vì ngắn', 'L1')], 'Song song là kéo dài mãi cũng không cắt nhau.')
q('kho', 'Hai đường ray tàu hỏa minh họa cho hai đường thẳng thế nào?', 'Song song', [('Vuông góc', 'L2'), ('Cắt nhau', 'khac'), ('Trùng nhau', 'khac')], 'Hai ray luôn cách đều, không bao giờ cắt nhau.')

K('TH_04_HH_DL_VE_VUONGGOC')
q('de', 'Vẽ đường thẳng vuông góc với đường AB bằng êke, đặt êke thế nào?', 'Một cạnh góc vuông của êke trùng với AB', [('Đặt êke lệch khỏi AB', 'L1'), ('Đặt cạnh huyền trùng AB', 'L1')], 'Cạnh góc vuông của êke trùng AB, kẻ theo cạnh góc vuông kia.')
q('vua', 'Vẽ xong, làm sao kiểm tra hai đường vuông góc?', 'Dùng êke kiểm tra góc tạo thành là góc vuông', [('Nhìn bằng mắt', 'L1'), ('Đo độ dài hai đường', 'khac')], 'Dùng êke để kiểm tra góc vuông.')
q('kho', 'Kẻ đường vuông góc đi qua điểm M nằm ngoài AB, em làm gì?', 'Đặt một cạnh góc vuông êke trùng AB, trượt êke đến khi cạnh kia đi qua M', [('Nối M với một điểm bất kỳ trên AB', 'L1'), ('Kẻ song song với AB', 'khac')], 'Trượt êke dọc AB cho cạnh góc vuông kia đi qua M.')

K('TH_04_HH_DL_VE_SONGSONG')
q('de', 'Vẽ đường thẳng song song với AB đi qua M, cách làm đúng là gì?', 'Kẻ đường vuông góc với AB qua M, rồi kẻ đường vuông góc với đường đó tại M', [('Ước lượng bằng mắt rồi kẻ', 'L1'), ('Nối M với A', 'khac')], 'Dùng êke vẽ hai lần đường vuông góc.')
q('vua', 'Vì sao không nên vẽ song song bằng mắt?', 'Dễ lệch, kéo dài sẽ cắt nhau', [('Vẽ bằng mắt luôn chính xác', 'L1'), ('Vì tốn thời gian', 'khac')], 'Dùng thước và êke mới đảm bảo song song.')
q('kho', 'Hai đường cùng vuông góc với đường thẳng d thì quan hệ với nhau thế nào?', 'Song song với nhau', [('Vuông góc với nhau', 'khac'), ('Cắt nhau', 'khac')], 'Cùng vuông góc với một đường thẳng thì song song với nhau.')

K('TH_04_HH_DL_HINHBINHHANH')
q('de', 'Hình bình hành có đặc điểm gì?', 'Hai cặp cạnh đối diện song song và bằng nhau', [('Bốn góc vuông bắt buộc', 'L1'), ('Bốn cạnh bằng nhau bắt buộc', 'khac')], 'Hình bình hành có hai cặp cạnh đối song song và bằng nhau.')
q('vua', 'Hình chữ nhật có phải hình bình hành không?', 'Có', [('Không, vì có góc vuông', 'L1'), ('Không, vì không nghiêng', 'L2')], 'Hình chữ nhật có hai cặp cạnh đối song song và bằng nhau.')
q('kho', 'Hình có dáng nghiêng nhưng chỉ có một cặp cạnh song song. Có phải hình bình hành không?', 'Không', [('Có, vì có dáng nghiêng', 'L2'), ('Có, vì có cạnh song song', 'L2')], 'Cần hai cặp cạnh đối song song.')

K('TH_04_HH_DL_HINHTHOI')
q('de', 'Hình thoi có đặc điểm gì?', 'Bốn cạnh bằng nhau, hai cặp cạnh đối song song', [('Bốn góc vuông', 'khac'), ('Chỉ hai cạnh bằng nhau', 'L2')], 'Hình thoi có 4 cạnh bằng nhau.')
q('vua', 'Hình vuông có phải hình thoi không?', 'Có', [('Không, vì có góc vuông', 'L1'), ('Không, vì không nghiêng', 'L1')], 'Hình vuông có 4 cạnh bằng nhau nên cũng là hình thoi.')
q('kho', 'Hình bình hành có các cạnh 5 cm, 3 cm, 5 cm, 3 cm có phải hình thoi không?', 'Không, vì các cạnh không bằng nhau', [('Có, vì là hình bình hành', 'L2'), ('Có, vì có cạnh đối bằng nhau', 'L2')], 'Hình thoi cần 4 cạnh bằng nhau.')

K('TH_04_TK_XS_DAYSL_NHANBIET')
q('de', 'Chiều cao (cm) của 4 bạn: 130, 128, 135, 132. Dãy số liệu có mấy số liệu?', '4 số liệu', [('3 số liệu', 'L1'), ('5 số liệu', 'khac')], 'Có 4 số: 130, 128, 135, 132.', t="f'{len([130,128,135,132])} số liệu'")
q('vua', 'Dãy số liệu: 12, 15, 9, 15, 20. Số liệu thứ ba là số nào?', '9', [('15', 'L1'), ('12', 'khac')], 'Đếm từ trái: 12, 15, 9.', t='[12,15,9,15,20][2]')
q('kho', 'Số kg rác lớp thu gom 5 ngày: 3, 5, 4, 6, 2. Tổng số kg rác là bao nhiêu?', '20 kg', [('18 kg', 'L1'), ('14 kg', 'L1'), ('6 kg', 'khac')], '3 + 5 + 4 + 6 + 2 = 20 kg.', t="f'{3+5+4+6+2} kg'")

K('TH_04_TK_XS_DAYSL_SAPXEP')
q('de', 'Sắp xếp dãy cân nặng (kg) 32, 28, 35, 30 từ bé đến lớn.', '28, 30, 32, 35', [('35, 32, 30, 28', 'L2'), ('32, 28, 35, 30', 'L1')], 'Bé nhất 28, rồi 30, 32, 35.', t="', '.join(map(str,sorted([32,28,35,30])))")
q('vua', 'Sắp xếp số điểm 8, 10, 7, 9 từ cao đến thấp.', '10, 9, 8, 7', [('7, 8, 9, 10', 'L2'), ('8, 10, 7, 9', 'L1')], 'Cao nhất 10, rồi 9, 8, 7.', t="', '.join(map(str,sorted([8,10,7,9],reverse=True)))")
q('kho', 'Thời gian chạy (giây) của 4 bạn: 15, 12, 18, 14. Xếp từ nhanh nhất đến chậm nhất.', '12, 14, 15, 18', [('18, 15, 14, 12', 'L2'), ('15, 12, 18, 14', 'L1')], 'Chạy nhanh hơn là ít giây hơn: 12 nhanh nhất.', t="', '.join(map(str,sorted([15,12,18,14])))")

K('TH_04_TK_XS_BDCOT_DOC')
q('de', 'Biểu đồ cột, mỗi vạch chia là 10 cây. Cột lớp 4A cao đến vạch thứ 5. Lớp 4A trồng bao nhiêu cây?', '50 cây', [('5 cây', 'L1'), ('15 cây', 'L1')], '10 × 5 = 50 cây.', t="f'{10*5} cây'")
q('vua', 'Mỗi vạch là 20 học sinh. Cột khối 4 cao 6 vạch. Khối 4 có bao nhiêu học sinh?', '120 học sinh', [('6 học sinh', 'L1'), ('26 học sinh', 'L1')], '20 × 6 = 120.', t="f'{20*6} học sinh'")
q('kho', 'Mỗi vạch là 5 kg. Cột tháng Ba cao 7 vạch rưỡi. Tháng Ba thu bao nhiêu ki-lô-gam?', '37 kg 500 g', [('7 kg 500 g', 'L1'), ('35 kg', 'L1'), ('75 kg', 'L1')], '7 vạch là 35 kg, nửa vạch là 2 kg 500 g: 37 kg 500 g.')

K('TH_04_TK_XS_BDCOT_SAPXEP')
q('de', 'Số liệu: Cam 20, Táo 35, Ổi 15. Cột nào phải cao nhất?', 'Cột Táo', [('Cột Cam', 'L1'), ('Cột Ổi', 'L1')], '35 lớn nhất nên cột Táo cao nhất.')
q('vua', 'Cột thứ hai ghi "Thứ Ba" nhưng lại vẽ số liệu của thứ Hai. Lỗi gì?', 'Gán số liệu nhầm cột', [('Không có lỗi', 'L1'), ('Vạch chia sai', 'khac')], 'Mỗi số liệu phải đặt đúng cột của nó.')
q('kho', 'Số bạn chọn môn: Bơi 12, Cờ 8, Vẽ 15. Nếu mỗi vạch là 1 bạn, cột Cờ cao mấy vạch?', '8 vạch', [('12 vạch', 'L1'), ('15 vạch', 'L1')], 'Cột Cờ ứng với số liệu 8.', t="f'{8//1} vạch'")

K('TH_04_TK_XS_BDCOT_NHANXET')
q('de', 'Biểu đồ cột số sách: tháng Một 40, tháng Hai 55, tháng Ba 35. Nhận xét nào đúng?', 'Tháng Hai đọc nhiều sách nhất', [('Tháng Một đọc nhiều nhất vì là tháng đầu', 'L1'), ('Ba tháng như nhau', 'khac')], 'Dựa vào số liệu: 55 lớn nhất.')
q('vua', 'Biểu đồ lượng mưa: tháng 6: 200 mm, tháng 7: 250 mm, tháng 8: 300 mm. Nhận xét nào đúng?', 'Lượng mưa tăng dần từ tháng 6 đến tháng 8', [('Tháng 6 mưa nhiều nhất vì đầu hè', 'L1'), ('Lượng mưa giảm dần', 'khac')], '200 < 250 < 300.')
q('kho', 'Biểu đồ điểm trung bình: Tổ 1 8, Tổ 2 7, Tổ 3 9. Nhận xét nào dựa vào số liệu?', 'Tổ 3 có điểm trung bình cao nhất', [('Tổ 1 chăm nhất', 'L1'), ('Tổ 2 không cố gắng', 'L1')], 'Nhận xét phải dựa vào số liệu, không đoán lý do.')

K('TH_04_TK_XS_BDCOT_TRUNGBINH')
q('de', 'Biểu đồ: Thứ Hai 20 kg, Thứ Ba 30 kg, Thứ Tư 40 kg. Trung bình mỗi ngày bao nhiêu?', '30 kg', [('90 kg', 'L1'), ('45 kg', 'khac')], '(20 + 30 + 40) : 3 = 30 kg.', t="f'{(20+30+40)//3} kg'")
q('vua', 'Biểu đồ 4 cột: 15, 25, 20, 40. Trung bình là bao nhiêu?', '25', [('100', 'L1'), ('33', 'khac')], '(15 + 25 + 20 + 40) : 4 = 25.', t='(15+25+20+40)//4')
q('kho', 'Biểu đồ số bạn đi học muộn 5 ngày: 2, 0, 3, 1, 4. Trung bình mỗi ngày mấy bạn?', '2 bạn', [('10 bạn', 'L1'), ('3 bạn', 'khac'), ('5 bạn', 'khac')], '(2 + 0 + 3 + 1 + 4) : 5 = 2 bạn.', t="f'{(2+0+3+1+4)//5} bạn'")

K('TH_04_TK_XS_BDCOT_QUYLUAT')
q('de', 'Biểu đồ chiều cao cây qua các tuần: 5, 8, 11, 14 cm. Quy luật là gì?', 'Mỗi tuần cao thêm 3 cm', [('Tuần đầu 5 cm nên mỗi tuần thêm 5 cm', 'L1'), ('Cây không lớn', 'khac')], 'So các cột liên tiếp: 8 − 5 = 3, 11 − 8 = 3, 14 − 11 = 3.')
q('vua', 'Theo quy luật trên, tuần tiếp theo cây cao bao nhiêu?', '17 cm', [('15 cm', 'L1'), ('19 cm', 'L1')], '14 + 3 = 17 cm.', t="f'{14+3} cm'")
q('kho', 'Biểu đồ số khách: 100, 120, 140, 160. Muốn kết luận quy luật, cần xem gì?', 'Hiệu giữa các cột liên tiếp', [('Chỉ cột đầu tiên', 'L1'), ('Chỉ cột cuối cùng', 'L1')], 'Phải so nhiều cột liên tiếp, không kết luận từ một cột.')

K('TH_04_TK_XS_BDCOT_GIAIVD')
q('de', 'Biểu đồ: Lớp 4A 32 bạn, 4B 28 bạn, 4C 30 bạn. Cả ba lớp có bao nhiêu bạn?', '90 bạn', [('60 bạn', 'L1'), ('62 bạn', 'L1')], '32 + 28 + 30 = 90 bạn.', t="f'{32+28+30} bạn'")
q('vua', 'Theo biểu đồ trên, lớp 4A nhiều hơn lớp 4B mấy bạn?', '4 bạn', [('2 bạn', 'L1'), ('60 bạn', 'khac')], '32 − 28 = 4 bạn.', t="f'{32-28} bạn'")
q('kho', 'Biểu đồ giấy vụn (kg): Tổ 1 15, Tổ 2 20, Tổ 3 25. Mục tiêu cả lớp 80 kg. Còn thiếu bao nhiêu?', '20 kg', [('25 kg', 'L1'), ('60 kg', 'khac'), ('15 kg', 'L1')], 'Đã thu 15 + 20 + 25 = 60 kg; 80 − 60 = 20 kg.', t="f'{80-(15+20+25)} kg'")

K('TH_04_TK_XS_XS_KIEMDEM')
q('de', 'Tung đồng xu 10 lần, ghi: S N S S N S N S S N. Mặt sấp xuất hiện mấy lần?', '6 lần', [('5 lần', 'L1'), ('4 lần', 'khac')], 'Đếm chữ S: 6 lần.', t="f'{\"S N S S N S N S S N\".split().count(\"S\")} lần'")
q('vua', 'Gieo xúc xắc 12 lần, mặt 6 chấm ra 2 lần. Các mặt khác ra mấy lần?', '10 lần', [('12 lần', 'L1'), ('2 lần', 'khac')], '12 − 2 = 10 lần.', t="f'{12-2} lần'")
q('kho', 'Lấy bi có hoàn lại 20 lần: đỏ IIII IIII III, xanh IIII II. Có hợp lệ không?', 'Không, vì tổng chỉ 19 lần', [('Có, vì có cả đỏ và xanh', 'L1'), ('Có, vì đỏ nhiều hơn', 'L1')], 'Đỏ 13, xanh 6: 13 + 6 = 19 khác 20, đã ghi sót một lần.')

K('TH_04_SO_BAITOAN_3BUOCTINH')
q('de', 'Mua 3 kg gạo, mỗi kg 18 000 đồng, và 1 chai dầu 45 000 đồng. Đưa 200 000 đồng. Được trả lại bao nhiêu?', '101 000 đồng', [('99 000 đồng', 'L1'), ('299 000 đồng', 'L2'), ('146 000 đồng', 'L1')], 'Gạo: 54 000. Tổng: 99 000. Trả lại: 200 000 − 99 000 = 101 000.', t="f'{200000-(3*18000+45000):,} đồng'.replace(',', ' ')")
q('vua', 'Một thùng có 4 hộp, mỗi hộp 12 cái bánh. Mua 3 thùng rồi chia đều cho 6 lớp. Mỗi lớp được bao nhiêu cái?', '24 cái', [('144 cái', 'L1'), ('48 cái', 'L1')], 'Mỗi thùng 48 cái; 3 thùng 144 cái; 144 : 6 = 24 cái.', t="f'{4*12*3//6} cái'")
q('kho', 'Bà có 120 quả trứng, bán buổi sáng 1/3 số trứng, buổi chiều bán 25 quả. Bà còn bao nhiêu quả?', '55 quả', [('80 quả', 'L1'), ('95 quả', 'khac'), ('40 quả', 'L1')], 'Sáng bán 40 quả; còn 80 quả; chiều bán 25: còn 55 quả.', t="f'{120-120//3-25} quả'")

K('TH_04_HH_DL_TINHTOAN_TIEN_L4')
q('de', 'Mỗi quyển truyện giá 25 000 đồng. Mua 4 quyển hết bao nhiêu?', '100 000 đồng', [('100 000', 'L2'), ('29 000 đồng', 'khac')], '25 000 × 4 = 100 000 đồng.', t="f'{25000*4:,} đồng'.replace(',', ' ')")
q('vua', 'Mua bút 12 000 đồng và vở 28 000 đồng, đưa 50 000 đồng. Được trả lại bao nhiêu?', '10 000 đồng', [('20 000 đồng', 'L1'), ('10 000', 'L2')], '12 000 + 28 000 = 40 000; 50 000 − 40 000 = 10 000.', t="f'{50000-(12000+28000):,} đồng'.replace(',', ' ')")
q('kho', 'Mai có 3 tờ 50 000 đồng, mua quà hết 128 000 đồng. Còn lại bao nhiêu?', '22 000 đồng', [('78 000 đồng', 'L1'), ('22 000', 'L2'), ('32 000 đồng', 'L1')], '3 × 50 000 = 150 000; 150 000 − 128 000 = 22 000 đồng.', t="f'{3*50000-128000:,} đồng'.replace(',', ' ')")
