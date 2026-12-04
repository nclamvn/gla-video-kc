from _dsl import K, q

K('TH_03_SO_TRONNGHIN')
q('de', 'Số "bảy nghìn" viết là gì?', '7000', [('700', 'L1'), ('70 000', 'L2')], 'Bảy nghìn có ba chữ số 0 sau chữ số 7: 7000.', t='7*1000')
q('vua', 'Số tròn mười nghìn liền sau 30 000 là số nào?', '40 000', [('4000', 'L2'), ('31 000', 'khac')], 'Các số tròn mười nghìn: 30 000, 40 000, 50 000.', t='30000+10000')
q('kho', 'Số nào là số tròn nghìn?', '6000', [('600', 'L1'), ('6100', 'khac'), ('60', 'L2')], 'Số tròn nghìn tận cùng bằng ba chữ số 0: 6000.')

K('TH_03_SO_CAUTAO_TP')
q('de', 'Viết số 45 300 thành tổng.', '40 000 + 5000 + 300', [('4 + 5 + 3', 'L2'), ('40 000 + 500 + 300', 'khac')], '45 300 gồm 4 chục nghìn, 5 nghìn, 3 trăm.')
q('vua', 'Viết số 7 045 thành tổng.', '7000 + 40 + 5', [('7000 + 400 + 5', 'L1'), ('7 + 4 + 5', 'L2')], '7 045 có 7 nghìn, 0 trăm, 4 chục, 5 đơn vị.')
q('kho', '20 000 + 600 + 8 là số nào?', '20 608', [('268', 'L1'), ('2608', 'L1'), ('26 800', 'khac')], '2 chục nghìn, 0 nghìn, 6 trăm, 0 chục, 8 đơn vị: 20 608.', t='20000+600+8')

K('TH_03_SO_SO_LAMA')
q('de', 'Số 4 viết bằng chữ số La Mã là gì?', 'IV', [('IIII', 'L1'), ('VI', 'khac')], 'Số 4 viết là IV: I đứng trước V nghĩa là 5 bớt 1.')
q('vua', 'IX là số mấy?', '9', [('11', 'L2'), ('10', 'khac')], 'I đứng trước X là 10 bớt 1: 9.')
q('kho', 'Số 19 viết bằng chữ số La Mã là gì?', 'XIX', [('XVIIII', 'L1'), ('XXI', 'L2'), ('IXX', 'khac')], '19 = 10 + 9: X và IX, viết XIX.')

K('TH_03_SO_SOSANH100K')
q('de', 'Chọn dấu đúng: 9876 ... 10 234', '9876 < 10 234', [('9876 > 10 234', 'L2'), ('9876 = 10 234', 'khac')], 'Số có 4 chữ số bé hơn số có 5 chữ số.')
q('vua', 'Số nào lớn hơn: 45 129 hay 45 291?', '45 291', [('45 129', 'L1'), ('Bằng nhau', 'khac')], 'So từ hàng lớn nhất: chục nghìn, nghìn bằng nhau; hàng trăm 2 lớn hơn 1.', t='max(45129,45291)')
q('kho', 'Chọn dấu đúng: 70 009 ... 69 999', '70 009 > 69 999', [('70 009 < 69 999', 'L1'), ('70 009 = 69 999', 'khac')], 'Hàng chục nghìn: 7 lớn hơn 6.')

K('TH_03_SO_MIN_MAX_100K')
q('de', 'Số lớn nhất trong các số 36 540, 36 045, 35 640, 36 450 là số nào?', '36 540', [('36 450', 'L1'), ('35 640', 'L2')], 'So hàng chục nghìn, nghìn, rồi hàng trăm: 5 trăm lớn nhất.', t='max(36540,36045,35640,36450)')
q('vua', 'Số bé nhất trong các số 80 100, 81 000, 80 010, 80 001 là số nào?', '80 001', [('80 010', 'L1'), ('81 000', 'L2')], 'Cùng 80 nghìn; so hàng trăm, chục, đơn vị: 80 001 bé nhất.', t='min(80100,81000,80010,80001)')
q('kho', 'Bốn xã thu hoạch lúa (kg): 12 500, 15 200, 12 050, 15 020. Xã nào thu ít nhất?', 'Xã thu 12 050 kg', [('Xã thu 12 500 kg', 'L1'), ('Xã thu 15 200 kg', 'L2'), ('Xã thu 15 020 kg', 'khac')], '12 050 bé nhất vì cùng 12 nghìn nhưng hàng trăm là 0.', t="f'Xã thu {min(12500,15200,12050,15020):,} kg'.replace(',', ' ')")

K('TH_03_SO_SAPXEP_100K')
q('de', 'Xếp các số 5432, 5324, 5243 từ bé đến lớn.', '5243, 5324, 5432', [('5432, 5324, 5243', 'L1'), ('5243, 5432', 'L2')], 'Cùng 5 nghìn; so hàng trăm: 2, 3, 4.', t="', '.join(map(str,sorted([5432,5324,5243])))")
q('vua', 'Xếp các số 21 000, 12 000, 20 100, 10 200 từ lớn đến bé.', '21 000, 20 100, 12 000, 10 200', [('10 200, 12 000, 20 100, 21 000', 'L1'), ('21 000, 20 100, 12 000, 12 000', 'L2')], 'So hàng chục nghìn trước, rồi hàng nghìn.', t="', '.join(f'{n:,}'.replace(',', ' ') for n in sorted([21000,12000,20100,10200],reverse=True))")
q('kho', 'Chiều cao ba ngọn núi (m): Phan Xi Păng 3143, Pu Ta Leng 3049, Bạch Mộc Lương Tử 3046. Xếp từ cao xuống thấp.', 'Phan Xi Păng, Pu Ta Leng, Bạch Mộc Lương Tử', [('Bạch Mộc Lương Tử, Pu Ta Leng, Phan Xi Păng', 'L1'), ('Phan Xi Păng, Bạch Mộc Lương Tử, Pu Ta Leng', 'khac')], '3143 > 3049 > 3046.')

K('TH_03_SO_LAMTRON_L3')
q('de', 'Làm tròn số 1234 đến hàng chục được số nào?', '1230', [('1200', 'L1'), ('1240', 'khac')], 'Chữ số hàng đơn vị là 4 (bé hơn 5) nên làm tròn xuống: 1230.', t='round(1234,-1)')
q('vua', 'Làm tròn số 2650 đến hàng trăm được số nào?', '2700', [('2600', 'L2'), ('3000', 'L1')], 'Chữ số hàng chục là 5 nên làm tròn lên: 2700.', t='(2650+50)//100*100')
q('kho', 'Làm tròn số 46 500 đến hàng nghìn được số nào?', '47 000', [('46 000', 'L2'), ('50 000', 'L1'), ('46 500', 'khac')], 'Chữ số hàng trăm là 5 nên làm tròn lên: 47 000.', t='(46500+500)//1000*1000')

K('TH_03_SO_DEMVIET_10K')
q('de', 'Số "hai nghìn không trăm linh năm" viết là gì?', '2005', [('20005', 'L1'), ('205', 'L2')], '2 nghìn, 0 trăm, 0 chục, 5 đơn vị: 2005.', t='2000+5')
q('vua', 'Số 3050 đọc là gì?', 'ba nghìn không trăm năm mươi', [('ba trăm năm mươi', 'L2'), ('ba nghìn năm mươi lăm', 'khac')], '3050 có 3 nghìn, 0 trăm, 5 chục, 0 đơn vị.')
q('kho', 'Số gồm 8 nghìn, 6 chục viết là gì?', '8060', [('86', 'L2'), ('80 060', 'L1'), ('8600', 'khac')], 'Hàng trăm và đơn vị không có thì viết 0: 8060.', t='8000+60')

K('TH_03_SO_DEMVIET_100K')
q('de', 'Số 45 000 đọc là gì?', 'bốn mươi lăm nghìn', [('bốn nghìn năm trăm', 'L1'), ('bốn trăm năm mươi nghìn', 'khac')], '45 000 có 45 nghìn: bốn mươi lăm nghìn.')
q('vua', 'Số "sáu mươi nghìn không trăm linh bảy" viết là gì?', '60 007', [('6007', 'L2'), ('600 007', 'khac')], '60 nghìn và 7 đơn vị: 60 007.', t='60000+7')
q('kho', 'Số 72 305 đọc là gì?', 'bảy mươi hai nghìn ba trăm linh năm', [('bảy nghìn hai trăm ba mươi lăm', 'L1'), ('bảy mươi hai nghìn ba trăm năm', 'L2'), ('bảy hai ba không năm', 'khac')], 'Đọc lớp nghìn trước: bảy mươi hai nghìn; rồi ba trăm linh năm.')

K('TH_03_SO_TINHCHAT_CONGTRU')
q('de', 'Biết 245 + 136 = 381. Vậy 136 + 245 bằng bao nhiêu?', '381', [('Phải tính lại mới biết', 'khac'), ('109', 'khac')], 'Đổi chỗ các số hạng thì tổng không đổi.', t='136+245')
q('vua', 'Biết 10 − 4 = 6. Có thể viết 4 − 10 = 6 không?', 'Không, phép trừ không đổi chỗ được', [('Có, vì đổi chỗ không đổi kết quả', 'L1'), ('Có, nhưng phải thêm 1', 'khac')], 'Tính chất giao hoán chỉ có ở phép cộng, phép nhân.')
q('kho', 'Tũn tính 527 − 285 = 242. Cách thử lại nhanh nhất là gì?', 'Tính 242 + 285 xem có bằng 527', [('Tính lại 527 − 285 lần nữa', 'L2'), ('Tính 285 − 242', 'khac'), ('Tính 527 + 285', 'khac')], 'Lấy hiệu cộng số trừ, được số bị trừ thì đúng.')

K('TH_03_SO_NHAN1CS')
q('de', 'Tính: 24 × 3', '72', [('62', 'L1'), ('612', 'khac')], '3 × 4 = 12, viết 2 nhớ 1. 3 × 2 = 6, thêm 1 là 7. Được 72.', t='24*3')
q('vua', 'Tính: 135 × 4', '540', [('420', 'L1'), ('120', 'L2')], '4 × 5 = 20, viết 0 nhớ 2. 4 × 3 = 12, thêm 2 là 14, viết 4 nhớ 1. 4 × 1 = 4, thêm 1 là 5. Được 540.', t='135*4')
q('kho', 'Mỗi thùng có 1208 chai nước. 3 thùng có bao nhiêu chai?', '3624 chai', [('3604 chai', 'L1'), ('1211 chai', 'khac'), ('3600 chai', 'L2')], '1208 × 3: 3 × 8 = 24, viết 4 nhớ 2; 3 × 0 + 2 = 2; 3 × 2 = 6; 3 × 1 = 3. Được 3624.', t="f'{1208*3} chai'")

K('TH_03_SO_CHIA1CS')
q('de', 'Tính: 612 : 6', '102', [('12', 'L1'), ('120', 'khac')], '6 : 6 = 1; 1 : 6 được 0, viết 0; 12 : 6 = 2. Được 102.', t='612//6')
q('vua', 'Tính: 848 : 4', '212', [('22', 'L1'), ('221', 'khac')], 'Chia từ hàng trăm: 8 : 4 = 2; 4 : 4 = 1; 8 : 4 = 2. Được 212.', t='848//4')
q('kho', 'Tính: 936 : 3', '312', [('213', 'L2'), ('32', 'L1'), ('302', 'khac')], 'Chia từ trái sang phải: 9 : 3 = 3; 3 : 3 = 1; 6 : 3 = 2. Được 312.', t='936//3')

K('TH_03_SO_CHIA_HETDU')
q('de', 'Tính: 17 : 5', '3, dư 2', [('2, dư 7', 'L1'), ('3', 'L2')], '5 × 3 = 15, 17 − 15 = 2. Số dư 2 bé hơn số chia 5.', t="f'{17//5}, dư {17%5}'")
q('vua', 'Chia 29 quả cam vào các túi, mỗi túi 4 quả. Được mấy túi, thừa mấy quả?', '7 túi, thừa 1 quả', [('6 túi, thừa 5 quả', 'L1'), ('7 túi', 'L2')], '29 : 4 = 7, dư 1.', t="f'{29//4} túi, thừa {29%4} quả'")
q('kho', 'Phép chia nào là phép chia hết?', '36 : 4', [('37 : 4', 'L2'), ('38 : 4', 'L2'), ('35 : 4', 'L2')], '36 : 4 = 9, không dư. Các phép còn lại đều có dư.')

K('TH_03_SO_TINHCHAT_NHANCHIA')
q('de', 'Biết 7 × 8 = 56. Vậy 8 × 7 bằng bao nhiêu?', '56', [('15', 'khac'), ('Phải tính lại', 'khac')], 'Đổi chỗ các thừa số thì tích không đổi.', t='8*7')
q('vua', 'Biết 12 : 3 = 4. Có thể viết 3 : 12 = 4 không?', 'Không, phép chia không đổi chỗ được', [('Có, vì đổi chỗ không đổi kết quả', 'L1'), ('Có nếu số nhỏ', 'khac')], 'Giao hoán chỉ dùng cho phép cộng và phép nhân.')
q('kho', 'Tũn tính 84 : 7 = 12. Cách thử lại đúng là gì?', 'Tính 12 × 7 xem có bằng 84', [('Tính lại 84 : 7', 'L2'), ('Tính 84 × 7', 'khac'), ('Tính 12 : 7', 'khac')], 'Lấy thương nhân số chia, được số bị chia thì đúng.')

K('TH_03_SO_NHAM_DGIAN')
q('de', 'Tính nhẩm: 3000 × 2', '6000', [('600', 'L1'), ('60 000', 'L1')], '3 nghìn × 2 = 6 nghìn.', t='3000*2')
q('vua', 'Tính nhẩm: 8000 : 4', '2000', [('200', 'L1'), ('7996', 'L2')], '8 nghìn : 4 = 2 nghìn.', t='8000//4')
q('kho', 'Tính nhẩm: 50 000 − 20 000', '30 000', [('3000', 'L1'), ('70 000', 'L2'), ('300 000', 'L1')], '5 chục nghìn − 2 chục nghìn = 3 chục nghìn.', t='50000-20000')

K('TH_03_SO_BTSO_KHAINIEM')
q('de', 'Cái nào là một biểu thức số?', '45 + 12', [('45', 'khac'), ('Không có cái nào vì thiếu dấu bằng', 'L1')], 'Biểu thức số gồm các số nối với nhau bởi dấu phép tính; không cần dấu bằng.')
q('vua', 'Biểu thức 30 − 5 có giá trị là bao nhiêu?', '25', [('30 − 5', 'L2'), ('35', 'khac')], 'Giá trị của biểu thức là kết quả tính: 30 − 5 = 25.', t='30-5')
q('kho', '"Giá trị của biểu thức 6 × 3" là gì?', 'Số 18', [('Chính là 6 × 3', 'L2'), ('Số 9', 'khac'), ('Biểu thức phải viết thêm "= 18" mới có giá trị', 'L1')], 'Giá trị là kết quả: 6 × 3 = 18.', t="f'Số {6*3}'")

K('TH_03_SO_BTSO_KOTH_NGOAC')
q('de', 'Tính giá trị biểu thức: 2 + 3 × 4', '14', [('20', 'L1'), ('24', 'khac')], 'Nhân trước, cộng sau: 3 × 4 = 12; 2 + 12 = 14.', t='2+3*4')
q('vua', 'Tính giá trị biểu thức: 20 − 12 : 4', '17', [('2', 'L1'), ('8', 'khac')], 'Chia trước: 12 : 4 = 3; 20 − 3 = 17.', t='20-12//4')
q('kho', 'Tính giá trị biểu thức: 35 : 5 × 2', '14', [('3', 'khac'), ('70', 'khac'), ('17', 'khac')], 'Chỉ có nhân và chia thì tính từ trái sang phải: 35 : 5 = 7; 7 × 2 = 14.', t='35//5*2')

K('TH_03_SO_BTSO_NGOAC')
q('de', 'Tính giá trị biểu thức: (5 + 3) × 2', '16', [('11', 'L1'), ('10', 'khac')], 'Trong ngoặc trước: 5 + 3 = 8; 8 × 2 = 16.', t='(5+3)*2')
q('vua', 'Tính giá trị biểu thức: 40 : (4 + 4)', '5', [('14', 'L1'), ('18', 'khac')], 'Trong ngoặc: 4 + 4 = 8; 40 : 8 = 5.', t='40//(4+4)')
q('kho', 'Tính giá trị biểu thức: 50 − (20 − 5)', '35', [('25', 'L1'), ('15', 'khac'), ('45', 'khac')], 'Trong ngoặc: 20 − 5 = 15; 50 − 15 = 35.', t='50-(20-5)')

K('TH_03_SO_TIMX')
q('de', 'Tìm số bị trừ: ? − 25 = 40', '65', [('15', 'L1'), ('25', 'khac')], 'Số bị trừ = hiệu + số trừ: 40 + 25 = 65.', t='40+25')
q('vua', 'Tìm số bị chia: ? : 6 = 7', '42', [('1', 'L2'), ('13', 'khac')], 'Số bị chia = thương × số chia: 7 × 6 = 42.', t='7*6')
q('kho', 'Tìm số chia: 56 : ? = 8', '7', [('448', 'khac'), ('64', 'khac'), ('48', 'khac')], 'Số chia = số bị chia : thương: 56 : 8 = 7.', t='56//8')

K('TH_03_SO_BAITOAN_2BUOC')
q('de', 'Mai có 15 cái kẹo, Tũn có nhiều hơn Mai 5 cái. Cả hai có bao nhiêu cái kẹo?', '35 cái', [('20 cái', 'L1'), ('10 cái', 'L2')], 'Bước 1: Tũn có 15 + 5 = 20. Bước 2: cả hai 15 + 20 = 35.', t="f'{15+(15+5)} cái'")
q('vua', 'Một thùng có 4 hộp, mỗi hộp 6 cái bánh. Đã bán 10 cái. Còn lại bao nhiêu cái?', '14 cái', [('24 cái', 'L1'), ('20 cái', 'L2')], 'Bước 1: 6 × 4 = 24 cái. Bước 2: 24 − 10 = 14 cái.', t="f'{6*4-10} cái'")
q('kho', 'Bà có 48 quả trứng, xếp đều vào 6 khay, rồi bán đi 2 khay. Bà còn bao nhiêu quả?', '32 quả', [('8 quả', 'L1'), ('46 quả', 'L2'), ('4 khay', 'L1')], 'Bước 1: mỗi khay 48 : 6 = 8 quả. Bước 2: còn 4 khay, 8 × 4 = 32 quả.', t="f'{48//6*(6-2)} quả'")


K('TH_03_SO_BANGNHAN_3')
q('de', 'Tính: 3 × 6', '18', [('9', 'L1'), ('21', 'L2')], '3 × 6 = 18.', t='3*6')
q('vua', 'Tính: 3 × 8', '24', [('11', 'L1'), ('27', 'L2')], '3 × 8 = 24.', t='3*8')
q('kho', 'Mỗi chiếc xích lô có 3 bánh. 7 chiếc có bao nhiêu bánh?', '21 bánh', [('10 bánh', 'L1'), ('24 bánh', 'L2'), ('18 bánh', 'L2')], '3 × 7 = 21 bánh.', t="f'{3*7} bánh'")

K('TH_03_SO_BANGNHAN_4')
q('de', 'Tính: 4 × 7', '28', [('11', 'L1'), ('24', 'L2')], '4 × 7 = 28.', t='4*7')
q('vua', 'Tính: 4 × 9', '36', [('13', 'L1'), ('32', 'L2')], '4 × 9 = 36.', t='4*9')
q('kho', 'Mỗi cái bàn có 4 chân. 8 cái bàn có bao nhiêu chân?', '32 chân', [('12 chân', 'L1'), ('36 chân', 'L2'), ('28 chân', 'L2')], '4 × 8 = 32 chân.', t="f'{4*8} chân'")

K('TH_03_SO_BANGNHAN_9')
q('de', 'Tính: 9 × 7', '63', [('64', 'L1'), ('16', 'khac')], '9 × 7 = 63.', t='9*7')
q('vua', 'Tính: 9 × 6', '54', [('56', 'L1'), ('15', 'khac')], '9 × 6 = 54.', t='9*6')
q('kho', 'Mỗi hộp có 9 cái bánh. 8 hộp có bao nhiêu cái?', '72 cái', [('63 cái', 'L1'), ('17 cái', 'khac'), ('81 cái', 'L1')], '9 × 8 = 72.', t="f'{9*8} cái'")

K('TH_03_SO_BANGNHAN_6')
q('de', 'Tính: 6 × 7', '42', [('48', 'L1'), ('13', 'khac')], '6 × 7 = 42; 6 × 8 mới là 48.', t='6*7')
q('vua', 'Tính: 6 × 8', '48', [('42', 'L1'), ('14', 'khac')], '6 × 8 = 48.', t='6*8')
q('kho', 'Mỗi tuần Mai tưới cây 6 lần. Trong 7 tuần, Mai tưới bao nhiêu lần?', '42 lần', [('48 lần', 'L1'), ('13 lần', 'khac'), ('36 lần', 'khac')], '6 × 7 = 42 lần.', t="f'{6*7} lần'")

K('TH_03_SO_BANGNHAN_7')
q('de', 'Tính: 7 × 8', '56', [('42', 'L1'), ('15', 'khac')], '7 × 8 = 56; 7 × 6 = 42.', t='7*8')
q('vua', 'Tính: 7 × 6', '42', [('56', 'L1'), ('13', 'khac')], '7 × 6 = 42.', t='7*6')
q('kho', 'Một tuần có 7 ngày. 8 tuần có bao nhiêu ngày?', '56 ngày', [('42 ngày', 'L1'), ('15 ngày', 'khac'), ('63 ngày', 'khac')], '7 × 8 = 56 ngày.', t="f'{7*8} ngày'")

K('TH_03_SO_BANGNHAN_8')
q('de', 'Tính: 8 × 7', '56', [('48', 'L1'), ('15', 'khac')], '8 × 7 = 56; 8 × 6 = 48.', t='8*7')
q('vua', 'Tính: 8 × 6', '48', [('56', 'L1'), ('14', 'khac')], '8 × 6 = 48.', t='8*6')
q('kho', 'Con nhện có 8 chân. 7 con nhện có bao nhiêu chân?', '56 chân', [('48 chân', 'L1'), ('15 chân', 'khac'), ('64 chân', 'khac')], '8 × 7 = 56 chân.', t="f'{8*7} chân'")

K('TH_03_SO_BANGCHIA_3')
q('de', 'Tính: 21 : 3', '7', [('6', 'L1'), ('18', 'khac')], 'Vì 3 × 7 = 21 nên 21 : 3 = 7.', t='21//3')
q('vua', 'Tính: 27 : 3', '9', [('8', 'L1'), ('24', 'khac')], '3 × 9 = 27.', t='27//3')
q('kho', 'Chia đều 24 quyển vở cho 3 bạn. Mỗi bạn mấy quyển?', '8 quyển', [('7 quyển', 'L1'), ('21 quyển', 'khac'), ('9 quyển', 'L1')], '3 × 8 = 24 nên 24 : 3 = 8.', t="f'{24//3} quyển'")

K('TH_03_SO_BANGCHIA_4')
q('de', 'Tính: 32 : 4', '8', [('7', 'L1'), ('28', 'khac')], 'Vì 4 × 8 = 32.', t='32//4')
q('vua', 'Tính: 36 : 4', '9', [('8', 'L1'), ('32', 'khac')], '4 × 9 = 36.', t='36//4')
q('kho', 'Có 28 cái bánh xe, mỗi xe ô tô đồ chơi cần 4 bánh. Lắp được mấy xe?', '7 xe', [('6 xe', 'L1'), ('24 xe', 'khac'), ('8 xe', 'L1')], '4 × 7 = 28 nên 28 : 4 = 7.', t="f'{28//4} xe'")

K('TH_03_SO_BANGCHIA_9')
q('de', 'Tính: 63 : 9', '7', [('6', 'L1'), ('54', 'khac')], '9 × 7 = 63.', t='63//9')
q('vua', 'Tính: 81 : 9', '9', [('8', 'L1'), ('72', 'khac')], '9 × 9 = 81.', t='81//9')
q('kho', 'Có 54 học sinh xếp đều thành 9 hàng. Mỗi hàng mấy bạn?', '6 bạn', [('7 bạn', 'L1'), ('45 bạn', 'khac'), ('5 bạn', 'L1')], '9 × 6 = 54.', t="f'{54//9} bạn'")

K('TH_03_SO_BANGCHIA_6')
q('de', 'Tính: 42 : 6', '7', [('8', 'L1'), ('36', 'khac')], '6 × 7 = 42.', t='42//6')
q('vua', 'Tính: 48 : 6', '8', [('7', 'L1'), ('42', 'khac')], '6 × 8 = 48.', t='48//6')
q('kho', 'Có 54 quả trứng xếp vào các vỉ, mỗi vỉ 6 quả. Được mấy vỉ?', '9 vỉ', [('8 vỉ', 'L1'), ('48 vỉ', 'khac'), ('7 vỉ', 'L1')], '6 × 9 = 54.', t="f'{54//6} vỉ'")

K('TH_03_SO_BANGCHIA_7')
q('de', 'Tính: 56 : 7', '8', [('7', 'L1'), ('49', 'khac')], '7 × 8 = 56.', t='56//7')
q('vua', 'Tính: 42 : 7', '6', [('7', 'L1'), ('35', 'khac')], '7 × 6 = 42.', t='42//7')
q('kho', '63 ngày là mấy tuần?', '9 tuần', [('8 tuần', 'L1'), ('56 tuần', 'khac'), ('7 tuần', 'L1')], 'Mỗi tuần 7 ngày; 7 × 9 = 63.', t="f'{63//7} tuần'")

K('TH_03_SO_BANGCHIA_8')
q('de', 'Tính: 56 : 8', '7', [('6', 'L1'), ('48', 'khac')], '8 × 7 = 56.', t='56//8')
q('vua', 'Tính: 72 : 8', '9', [('8', 'L1'), ('64', 'khac')], '8 × 9 = 72.', t='72//8')
q('kho', 'Có 48 cái chân của những con nhện. Mỗi con nhện có 8 chân. Có mấy con nhện?', '6 con', [('7 con', 'L1'), ('40 con', 'khac'), ('5 con', 'L1')], '8 × 6 = 48.', t="f'{48//8} con'")

K('TH_03_SO_CONG_5CS')
q('de', 'Tính: 23 456 + 1 230', '24 686', [('35 756', 'L1'), ('24 676', 'khac')], 'Đặt thẳng cột từ hàng đơn vị rồi cộng: 24 686.', t='23456+1230')
q('vua', 'Tính: 36 285 + 12 468', '48 753', [('48 643', 'L2'), ('48 743', 'L2')], 'Đơn vị 5 + 8 = 13, nhớ 1. Chục 8 + 6 + 1 = 15, nhớ 1. Trăm 2 + 4 + 1 = 7. Nghìn 6 + 2 = 8. Chục nghìn 3 + 1 = 4.', t='36285+12468')
q('kho', 'Kho có 45 270 kg gạo, nhập thêm 8 650 kg. Kho có bao nhiêu ki-lô-gam gạo?', '53 920 kg', [('131 770 kg', 'L1'), ('52 820 kg', 'L2'), ('53 820 kg', 'L2')], '45 270 + 8 650 = 53 920 kg.', t="f'{45270+8650:,} kg'.replace(',', ' ')")

K('TH_03_SO_TRU_5CS')
q('de', 'Tính: 58 764 − 2 341', '56 423', [('35 354', 'L1'), ('56 433', 'khac')], 'Đặt thẳng cột từ hàng đơn vị: 56 423.', t='58764-2341')
q('vua', 'Tính: 62 534 − 18 216', '44 318', [('54 318', 'L2'), ('44 328', 'L2')], 'Đơn vị 14 − 6 = 8 (mượn). Chục 3 − 1 − 1 = 1. Trăm 5 − 2 = 3. Nghìn 12 − 8 = 4 (mượn). Chục nghìn 6 − 1 − 1 = 4.', t='62534-18216')
q('kho', 'Trường có 1 250 học sinh, 485 bạn đi tham quan. Còn bao nhiêu bạn ở trường?', '765 bạn', [('875 bạn', 'L2'), ('8 600 bạn', 'L1'), ('775 bạn', 'L2')], '1 250 − 485 = 765.', t="f'{1250-485} bạn'")

K('TH_03_SO_PS_1_PHAN_N')
q('de', 'Chiếc bánh chia thành 4 phần bằng nhau, lấy 1 phần. Phần lấy là mấy phần của chiếc bánh?', '1/4', [('1/3', 'khac'), ('1/5', 'khac')], '4 phần bằng nhau, lấy 1 phần: một phần tư, viết 1/4.', t='Fraction(1,4)')
q('vua', 'Hình được chia thành 3 phần to nhỏ khác nhau, tô 1 phần. Có gọi phần tô là 1/3 hình được không?', 'Không, vì các phần không bằng nhau', [('Có, vì có 3 phần', 'L1'), ('Có, vì tô 1 phần', 'L1')], 'Chỉ gọi là 1/3 khi hình được chia thành 3 phần bằng nhau.')
q('kho', 'Phần nào lớn hơn: 1/3 chiếc bánh hay 1/4 chiếc bánh?', '1/3 chiếc bánh', [('1/4 chiếc bánh vì 4 lớn hơn 3', 'L2'), ('Bằng nhau', 'khac')], 'Chia càng nhiều phần thì mỗi phần càng nhỏ. 1/3 lớn hơn 1/4.', t='max(Fraction(1,3),Fraction(1,4))')

K('TH_03_SO_PS_LAYRA')
q('de', 'Có 12 quả cam, lấy 1/3 số cam. Lấy mấy quả?', '4 quả', [('3 quả', 'L1'), ('9 quả', 'khac')], 'Chia 12 quả thành 3 phần đều: 12 : 3 = 4 quả.', t="f'{12//3} quả'")
q('vua', '1/5 của 20 cái kẹo là mấy cái?', '4 cái', [('5 cái', 'L2'), ('15 cái', 'khac')], '20 : 5 = 4 cái.', t="f'{20//5} cái'")
q('kho', 'Lớp có 32 bạn, 1/4 số bạn đi bơi. Có mấy bạn đi bơi?', '8 bạn', [('4 bạn', 'L1'), ('28 bạn', 'khac'), ('1 bạn', 'L2')], 'Chia 32 bạn thành 4 nhóm đều: 32 : 4 = 8 bạn.', t="f'{32//4} bạn'")

K('TH_03_HH_DL_DIEM_TRUNGDIEM')
q('de', 'Đoạn thẳng AB dài 8 cm. Điểm M là trung điểm của AB. AM dài bao nhiêu?', '4 cm', [('8 cm', 'khac'), ('2 cm', 'khac')], 'Trung điểm chia đoạn thẳng thành hai phần bằng nhau: 8 : 2 = 4 cm.', t="f'{8//2} cm'")
q('vua', 'Điểm O nằm giữa A và B, OA = 3 cm, OB = 5 cm. O có phải trung điểm của AB không?', 'Không, vì OA khác OB', [('Có, vì O nằm giữa A và B', 'L1'), ('Có, vì không cần đo', 'L2')], 'Trung điểm phải nằm giữa và cách đều hai đầu.')
q('kho', 'Muốn biết điểm I có phải trung điểm của đoạn CD không, em làm gì?', 'Đo IC và ID xem có bằng nhau không', [('Nhìn thấy I ở giữa là đủ', 'L2'), ('Đo cả đoạn CD', 'khac'), ('Mọi điểm ở giữa đều là trung điểm', 'L1')], 'Phải đo để kiểm tra hai nửa bằng nhau.')

K('TH_03_HH_DL_GOC_VUONG')
q('de', 'Góc ở góc trang vở là góc gì?', 'Góc vuông', [('Góc không vuông', 'khac'), ('Không phải là góc', 'khac')], 'Góc trang vở là góc vuông; dùng êke kiểm tra.')
q('vua', 'Góc A có hai cạnh dài 10 cm, góc B có hai cạnh dài 3 cm, cả hai đều vuông. Góc nào lớn hơn?', 'Hai góc bằng nhau', [('Góc A vì cạnh dài hơn', 'L1'), ('Góc B', 'khac')], 'Độ lớn của góc không phụ thuộc độ dài cạnh.')
q('kho', 'Hình vuông bị xoay nghiêng. Các góc của nó là góc gì?', 'Vẫn là góc vuông', [('Thành góc không vuông', 'L2'), ('Chỉ một góc vuông', 'L2'), ('Không còn góc', 'khac')], 'Xoay hình không làm thay đổi góc.')

K('TH_03_HH_DL_TAMGIAC_TUGIAC')
q('de', 'Hình tứ giác có mấy cạnh, mấy đỉnh?', '4 cạnh, 4 đỉnh', [('3 cạnh, 4 đỉnh', 'L1'), ('4 cạnh, 3 đỉnh', 'L1')], 'Tứ giác có 4 cạnh và 4 đỉnh.')
q('vua', 'Tam giác bị đặt ngược, đỉnh chúc xuống dưới. Nó là hình gì?', 'Vẫn là tam giác', [('Không còn là tam giác', 'L2'), ('Tứ giác', 'khac')], 'Hình có 3 cạnh, xoay thế nào vẫn là tam giác.')
q('kho', 'Hình có các đỉnh A, B, C, D, các cạnh AB, BC, CD, DA. Đó là hình gì?', 'Tứ giác ABCD', [('Tam giác ABC', 'L1'), ('Hai tam giác', 'khac')], 'Bốn đỉnh, bốn cạnh: tứ giác ABCD.')

K('TH_03_HH_DL_HCN_HV_TRON_YEUTO')
q('de', 'Điểm ở chính giữa hình tròn, cách đều mọi điểm trên đường tròn, gọi là gì?', 'Tâm', [('Một điểm bất kỳ bên trong', 'L1'), ('Bán kính', 'khac')], 'Tâm cách đều mọi điểm trên đường tròn.')
q('vua', 'Hình tròn có bán kính 3 cm. Đường kính dài bao nhiêu?', '6 cm', [('3 cm', 'L2'), ('9 cm', 'khac')], 'Đường kính gấp đôi bán kính: 3 × 2 = 6 cm.', t="f'{3*2} cm'")
q('kho', 'Hình chữ nhật có mấy góc vuông?', '4 góc vuông', [('2 góc vuông', 'khac'), ('Không có góc vuông', 'khac')], 'Hình chữ nhật có 4 góc vuông, 2 cạnh dài bằng nhau, 2 cạnh ngắn bằng nhau.')

K('TH_03_HH_DL_KHOI_YEUTO')
q('de', 'Khối lập phương có mấy mặt?', '6 mặt', [('3 mặt', 'L1'), ('4 mặt', 'L1')], 'Kể cả các mặt bị khuất, khối lập phương có 6 mặt.')
q('vua', 'Khối hộp chữ nhật có mấy đỉnh?', '8 đỉnh', [('4 đỉnh', 'L1'), ('6 đỉnh', 'L2')], 'Khối hộp chữ nhật có 8 đỉnh, 12 cạnh, 6 mặt.')
q('kho', 'Khối lập phương có mấy cạnh?', '12 cạnh', [('6 cạnh', 'L2'), ('9 cạnh', 'L1'), ('8 cạnh', 'khac')], 'Khối lập phương có 12 cạnh bằng nhau.')

K('TH_03_HH_DL_VE_GOCVUONG_TRON')
q('de', 'Vẽ góc vuông đỉnh O bằng êke, ta đặt đỉnh góc vuông của êke ở đâu?', 'Trùng điểm O', [('Lệch khỏi O một chút', 'L1'), ('Ở đầu cạnh', 'khac')], 'Đỉnh góc vuông của êke trùng với đỉnh O.')
q('vua', 'Vẽ đường tròn bán kính 2 cm, mở compa thế nào?', 'Khoảng cách hai đầu compa là 2 cm', [('Khoảng cách hai đầu compa là 4 cm', 'L2'), ('Mở tùy ý', 'L2')], 'Độ mở compa bằng bán kính.')
q('kho', 'Vẽ đường tròn đường kính 6 cm, phải mở compa bao nhiêu?', '3 cm', [('6 cm', 'L2'), ('12 cm', 'L2')], 'Bán kính bằng nửa đường kính: 6 : 2 = 3 cm.', t="f'{6//2} cm'")

K('TH_03_HH_DL_EKE_COMPA')
q('de', 'Kiểm tra góc vuông bằng êke, cần đặt thế nào?', 'Đỉnh và một cạnh êke trùng đỉnh và một cạnh của góc', [('Chỉ cần đặt êke gần góc', 'L1'), ('Đặt cạnh huyền êke lên góc', 'L1')], 'Đặt trùng đỉnh, trùng một cạnh rồi xem cạnh kia có trùng không.')
q('vua', 'Vẽ đường tròn mà kim compa bị xê dịch. Kết quả thế nào?', 'Đường tròn bị méo, không khép kín', [('Đường tròn to hơn nhưng vẫn tròn', 'khac'), ('Không ảnh hưởng gì', 'L2')], 'Kim compa phải giữ cố định ở tâm.')
q('kho', 'Muốn vẽ đường tròn đẹp, Mai giữ phần nào của compa cố định?', 'Đầu kim ở tâm', [('Đầu bút chì', 'L2'), ('Cả hai đầu cùng di chuyển', 'L2')], 'Đầu kim cố định ở tâm, xoay đầu bút chì quanh.')

K('TH_03_HH_DL_VE_HV_HCN_LUOI')
q('de', 'Vẽ hình vuông cạnh 3 ô trên lưới ô vuông. Mỗi cạnh dài bao nhiêu ô?', '3 ô', [('4 ô vì đếm 4 điểm', 'L1'), ('9 ô', 'khac')], 'Đếm số cạnh ô, không đếm điểm: mỗi cạnh 3 ô.')
q('vua', 'Tũn vẽ hình có cạnh 3 ô, 3 ô, 4 ô, 4 ô và gọi là hình vuông. Đúng hay sai?', 'Sai, vì các cạnh không bằng nhau', [('Đúng vì có 4 cạnh', 'L2'), ('Đúng vì có góc vuông', 'L2')], 'Hình vuông có 4 cạnh bằng nhau.')
q('kho', 'Hình chữ nhật trên lưới có chiều dài 5 ô, chiều rộng 2 ô. Cạnh dài đi qua bao nhiêu điểm lưới?', '6 điểm', [('5 điểm', 'L1'), ('7 điểm', 'khac'), ('10 điểm', 'khac')], '5 ô thì có 5 + 1 = 6 điểm lưới.', t="f'{5+1} điểm'")

K('TH_03_HH_DL_BAITOAN_HH_L3')
q('de', 'Ghép 2 hình chữ nhật 2 ô × 1 ô thành hình vuông 2 ô × 2 ô, ghép thế nào?', 'Đặt khít cạnh dài vào nhau', [('Đặt chồng một nửa lên nhau', 'L1'), ('Để hở một khe', 'L1')], 'Hai hình đặt khít cạnh dài tạo thành hình vuông.')
q('vua', 'Muốn cắt một hình vuông từ tờ giấy hình chữ nhật, em làm gì?', 'Gấp một góc cho cạnh ngắn trùng cạnh dài rồi cắt phần thừa', [('Cắt đôi tờ giấy', 'khac'), ('Cắt tùy ý', 'khac')], 'Gấp chéo để cạnh ngắn trùng cạnh dài, phần còn lại là thừa.')
q('kho', 'Ghép 4 hình tam giác giống nhau thành hình vuông, các tam giác phải thế nào?', 'Khít cạnh, không chồng, không hở', [('Chồng lên nhau một chút cho chắc', 'L1'), ('Hở một chút cho dễ', 'L1')], 'Ghép hình phải khít mép.')

K('TH_03_HH_DL_DIENTICH_CM2')
q('de', 'Hình A gồm 6 ô vuông, hình B gồm 4 ô vuông (cùng cỡ). Hình nào có diện tích lớn hơn?', 'Hình A', [('Hình B', 'khac'), ('Bằng nhau', 'khac')], 'Diện tích lớn hơn khi có nhiều ô vuông hơn: 6 > 4.')
q('vua', 'Hình dài 1 hàng 8 ô và hình vuông 3 × 3 ô. Hình nào có diện tích lớn hơn?', 'Hình vuông 3 × 3', [('Hình dài vì dài hơn', 'L2'), ('Bằng nhau', 'khac')], 'Đếm ô: hình dài có 8 ô, hình vuông có 9 ô.', t="f'Hình vuông {3} × {3}'")
q('kho', '"Diện tích" của một hình là gì?', 'Phần mặt phẳng hình đó chiếm', [('Tổng độ dài các cạnh', 'L1'), ('Độ dài cạnh dài nhất', 'L2')], 'Diện tích là phần bề mặt bên trong hình; tổng các cạnh là chu vi.')

K('TH_03_HH_DL_DT_CM2_DONVI')
q('de', 'Viết đúng: "mười hai xăng-ti-mét vuông".', '12 cm²', [('12 cm', 'L1'), ('12²cm', 'khac')], 'Diện tích viết đơn vị cm².')
q('vua', 'Hình gồm 2 hàng, mỗi hàng 3 ô vuông 1 cm². Diện tích hình là bao nhiêu?', '6 cm²', [('10 cm²', 'L2'), ('6 cm', 'L1')], 'Đếm ô: 3 × 2 = 6 ô, tức 6 cm².', t="f'{3*2} cm²'")
q('kho', 'Hình vuông 1 cm² có cạnh dài bao nhiêu?', '1 cm', [('1 cm²', 'L1'), ('4 cm', 'L2')], 'Ô vuông 1 cm² có cạnh 1 cm.')

K('TH_03_HH_DL_DODAI_MM')
q('de', '1 cm bằng bao nhiêu mi-li-mét?', '10 mm', [('100 mm', 'L1'), ('1000 mm', 'khac')], '1 cm = 10 mm.')
q('vua', 'Cục tẩy dài 3 cm 5 mm. Đổi ra mi-li-mét.', '35 mm', [('305 mm', 'L1'), ('8 mm', 'khac')], '3 cm = 30 mm; 30 + 5 = 35 mm.', t="f'{3*10+5} mm'")
q('kho', 'Con kiến dài từ vạch 0 đến vạch thứ 6 nhỏ sau vạch 0 (mỗi vạch nhỏ 1 mm). Con kiến dài bao nhiêu?', '6 mm', [('6 cm', 'L2'), ('5 mm', 'L2'), ('60 mm', 'L1')], 'Mỗi vạch nhỏ 1 mm, 6 vạch là 6 mm.', t="f'{6*1} mm'")

K('TH_03_HH_DL_KL_GAM')
q('de', '1 kg bằng bao nhiêu gam?', '1000 g', [('100 g', 'L1'), ('10 g', 'khac')], '1 kg = 1000 g.')
q('vua', '2 kg = ... g', '2000 g', [('200 g', 'L1'), ('20 g', 'khac')], '2 × 1000 = 2000 g.', t="f'{2*1000} g'")
q('kho', 'Túi muối 500 g và túi đường 1 kg. Túi nào nặng hơn?', 'Túi đường', [('Túi muối vì 500 lớn hơn 1', 'L1'), ('Bằng nhau', 'L1')], '1 kg = 1000 g, lớn hơn 500 g.')

K('TH_03_HH_DL_DT_ML')
q('de', '1 l bằng bao nhiêu mi-li-lít?', '1000 ml', [('100 ml', 'L1'), ('10 ml', 'khac')], '1 l = 1000 ml.')
q('vua', '3 l = ... ml', '3000 ml', [('300 ml', 'L1'), ('30 ml', 'khac')], '3 × 1000 = 3000 ml.', t="f'{3*1000} ml'")
q('kho', 'Chai nước 500 ml. Mấy chai thì được 1 l?', '2 chai', [('5 chai', 'L1'), ('20 chai', 'L1'), ('1 chai', 'khac')], '1 l = 1000 ml; 1000 : 500 = 2 chai.', t="f'{1000//500} chai'")

K('TH_03_HH_DL_NHIETDO')
q('de', 'Đơn vị đo nhiệt độ viết là gì?', '°C', [('cm', 'khac'), ('kg', 'khac')], 'Nhiệt độ đo bằng độ C, viết °C.')
q('vua', 'Hôm nay 35 °C, hôm qua 25 °C. Hôm nào nóng hơn?', 'Hôm nay', [('Hôm qua', 'L2'), ('Như nhau', 'khac')], 'Số độ càng lớn càng nóng.')
q('kho', 'Nhiệt kế chia vạch 2 °C một vạch. Cột chất lỏng ở vạch thứ 3 trên vạch 30 °C. Nhiệt độ là bao nhiêu?', '36 °C', [('33 °C', 'L1'), ('32 °C', 'L1'), ('30 °C', 'khac')], 'Mỗi vạch 2 °C: 30 + 2 × 3 = 36 °C.', t="f'{30+2*3} °C'")

K('TH_03_HH_DL_TIEN_100K')
q('de', 'Tờ tiền nào có giá trị lớn nhất: 20 000 đồng, 50 000 đồng, 10 000 đồng?', '50 000 đồng', [('20 000 đồng', 'L1'), ('10 000 đồng', 'L1')], 'So số ghi trên tờ tiền: 50 000 lớn nhất.', t="f'{max(20000,50000,10000):,} đồng'.replace(',', ' ')")
q('vua', 'Mai có 4 tờ 10 000 đồng, Tũn có 1 tờ 50 000 đồng. Ai có nhiều tiền hơn?', 'Tũn', [('Mai vì có nhiều tờ hơn', 'L2'), ('Bằng nhau', 'khac')], 'Mai có 40 000 đồng, Tũn có 50 000 đồng.')
q('kho', '2 tờ 20 000 đồng và 1 tờ 10 000 đồng là bao nhiêu tiền?', '50 000 đồng', [('30 000 đồng', 'L2'), ('3 tờ', 'L2'), ('40 000 đồng', 'khac')], '20 000 × 2 + 10 000 = 50 000 đồng.', t="f'{20000*2+10000:,} đồng'.replace(',', ' ')")

K('TH_03_HH_DL_THANG_NAM')
q('de', 'Một năm có bao nhiêu tháng?', '12 tháng', [('10 tháng', 'khac'), ('30 tháng', 'khac')], 'Một năm có 12 tháng.')
q('vua', 'Tháng nào có 31 ngày?', 'Tháng Bảy', [('Tháng Sáu', 'L1'), ('Tháng Tư', 'L1')], 'Tháng Bảy có 31 ngày; tháng Tư, tháng Sáu có 30 ngày.')
q('kho', 'Tháng liền sau tháng Tám là tháng nào?', 'Tháng Chín', [('Tháng Bảy', 'L2'), ('Tháng Mười', 'L2')], 'Thứ tự: tháng Bảy, tháng Tám, tháng Chín.')

K('TH_03_HH_DL_DUNGCU_L3')
q('de', 'Cân đồng hồ chia vạch 100 g, kim chỉ vạch thứ 3 sau vạch 0. Vật nặng bao nhiêu?', '300 g', [('3 g', 'L1'), ('30 g', 'L1')], 'Mỗi vạch 100 g: 100 × 3 = 300 g.', t="f'{100*3} g'")
q('vua', 'Bình chia vạch 50 ml, nước ở vạch thứ 4. Có bao nhiêu nước?', '200 ml', [('4 ml', 'L1'), ('40 ml', 'L1')], '50 × 4 = 200 ml.', t="f'{50*4} ml'")
q('kho', 'Thước chia đến mi-li-mét. Bút chì từ vạch 0 đến vạch 12 cm 4 mm. Bút dài bao nhiêu mi-li-mét?', '124 mm', [('16 mm', 'L1'), ('1204 mm', 'L1'), ('12 mm', 'L1')], '12 cm = 120 mm; 120 + 4 = 124 mm.', t="f'{12*10+4} mm'")

K('TH_03_HH_DL_DOCGIO_PHUT')
q('de', 'Kim giờ chỉ quá số 8 một chút, kim phút chỉ số 4. Đồng hồ chỉ mấy giờ?', '8 giờ 20 phút', [('8 giờ 4 phút', 'L1'), ('4 giờ 8 phút', 'khac')], 'Kim phút chỉ số 4 là 4 × 5 = 20 phút.', t="f'8 giờ {4*5} phút'")
q('vua', 'Kim phút chỉ số 9, kim giờ nằm giữa số 2 và số 3. Đồng hồ chỉ mấy giờ?', '2 giờ 45 phút', [('3 giờ 45 phút', 'L2'), ('2 giờ 9 phút', 'L1')], 'Kim giờ chưa tới số 3: 2 giờ. Kim phút ở số 9: 45 phút.', t="f'2 giờ {9*5} phút'")
q('kho', 'Kim giờ hơi quá số 7, kim phút chỉ quá số 2 đúng 2 vạch nhỏ. Đồng hồ chỉ mấy giờ?', '7 giờ 12 phút', [('7 giờ 2 phút', 'L1'), ('8 giờ 12 phút', 'L2'), ('7 giờ 22 phút', 'khac')], 'Số 2 là 10 phút, thêm 2 vạch nhỏ: 12 phút.', t="f'7 giờ {2*5+2} phút'")

K('TH_03_HH_DL_DOIDONVI_DODAI_L3')
q('de', '3 km = ... m', '3000 m', [('300 m', 'L1'), ('30 m', 'L1')], '1 km = 1000 m.', t="f'{3*1000} m'")
q('vua', '4000 m = ... km', '4 km', [('4 000 000 km', 'L1'), ('40 km', 'khac')], '1000 m = 1 km nên chia cho 1000.', t="f'{4000//1000} km'")
q('kho', 'Sợi dây dài 2 m, cắt đi 50 cm. Còn lại bao nhiêu xăng-ti-mét?', '150 cm', [('48 cm', 'L2'), ('250 cm', 'khac'), ('1 m 50 m', 'khac')], 'Đổi 2 m = 200 cm; 200 − 50 = 150 cm.', t="f'{200-50} cm'")

K('TH_03_HH_DL_DOIDONVI_DT_L3')
q('de', 'Tính: 25 cm² + 15 cm²', '40 cm²', [('40', 'L1'), ('40 cm', 'L1')], '25 + 15 = 40 cm².', t="f'{25+15} cm²'")
q('vua', 'Tính: 60 cm² − 18 cm²', '42 cm²', [('42 cm', 'L1'), ('78 cm²', 'khac')], '60 − 18 = 42 cm².', t="f'{60-18} cm²'")
q('kho', 'Mỗi viên gạch nhỏ có diện tích 9 cm². 4 viên có diện tích bao nhiêu?', '36 cm²', [('36 cm', 'L1'), ('13 cm²', 'khac'), ('36', 'L1')], '9 × 4 = 36 cm².', t="f'{9*4} cm²'")

K('TH_03_HH_DL_DOIDONVI_KL_L3')
q('de', 'Tính: 1 kg + 200 g = ... g', '1200 g', [('201 g', 'L1'), ('300 g', 'khac')], '1 kg = 1000 g; 1000 + 200 = 1200 g.', t="f'{1000+200} g'")
q('vua', 'Túi gạo 2 kg, túi đậu 500 g. Cả hai nặng bao nhiêu gam?', '2500 g', [('502 g', 'L1'), ('700 g', 'khac')], '2 kg = 2000 g; 2000 + 500 = 2500 g.', t="f'{2000+500} g'")
q('kho', 'Quả dưa nặng 1 kg 300 g. Quả bí nặng 900 g. Quả dưa nặng hơn bao nhiêu gam?', '400 g', [('600 g', 'L1'), ('1 kg 600 g', 'khac'), ('2200 g', 'khac')], 'Đổi 1 kg 300 g = 1300 g; 1300 − 900 = 400 g.', t="f'{1300-900} g'")

K('TH_03_HH_DL_DOIDONVI_DUNGTICH_L3')
q('de', 'Tính: 1 l + 500 ml = ... ml', '1500 ml', [('501 ml', 'L1'), ('600 ml', 'khac')], '1 l = 1000 ml; 1000 + 500 = 1500 ml.', t="f'{1000+500} ml'")
q('vua', 'Bình có 2 l nước, rót ra 300 ml. Còn lại bao nhiêu mi-li-lít?', '1700 ml', [('298 ml', 'L1'), ('2300 ml', 'khac')], '2 l = 2000 ml; 2000 − 300 = 1700 ml.', t="f'{2000-300} ml'")
q('kho', 'Mỗi cốc 250 ml. 4 cốc là bao nhiêu lít?', '1 l', [('1000 l', 'khac'), ('4 l', 'L1'), ('10 l', 'khac')], '250 × 4 = 1000 ml = 1 l.', t="f'{250*4//1000} l'")

K('TH_03_HH_DL_DOIDONVI_TG_L3')
q('de', '2 giờ = ... phút', '120 phút', [('200 phút', 'L1'), ('20 phút', 'khac')], '1 giờ = 60 phút nên 2 giờ = 120 phút.', t="f'{2*60} phút'")
q('vua', 'Tũn học từ 7 giờ 45 phút đến 8 giờ 15 phút. Tũn học bao nhiêu phút?', '30 phút', [('70 phút', 'L2'), ('130 phút', 'L1')], 'Từ 7 giờ 45 đến 8 giờ là 15 phút, thêm 15 phút nữa: 30 phút.', t="f'{(8*60+15)-(7*60+45)} phút'")
q('kho', '3 tuần lễ có bao nhiêu ngày?', '21 ngày', [('30 ngày', 'khac'), ('10 ngày', 'khac'), ('15 ngày', 'khac')], 'Mỗi tuần 7 ngày: 7 × 3 = 21 ngày.', t="f'{7*3} ngày'")

K('TH_03_HH_DL_DOIDONVI_TIEN_L3')
q('de', 'Mai mua bút giá 8000 đồng, đưa 10 000 đồng. Được trả lại bao nhiêu?', '2000 đồng', [('18 000 đồng', 'L1'), ('2000', 'L2')], '10 000 − 8000 = 2000 đồng.', t="f'{10000-8000} đồng'")
q('vua', 'Một quyển vở giá 6000 đồng. Mua 3 quyển hết bao nhiêu tiền?', '18 000 đồng', [('18 000', 'L2'), ('9000 đồng', 'khac')], '6000 × 3 = 18 000 đồng.', t="f'{6000*3:,} đồng'.replace(',', ' ')")
q('kho', 'Tũn mua 2 cái bánh, mỗi cái 5000 đồng, đưa tờ 20 000 đồng. Được trả lại bao nhiêu?', '10 000 đồng', [('15 000 đồng', 'L1'), ('10 000', 'L2'), ('30 000 đồng', 'L1')], 'Tiền bánh: 5000 × 2 = 10 000. Trả lại: 20 000 − 10 000 = 10 000 đồng.', t="f'{20000-5000*2:,} đồng'.replace(',', ' ')")

K('TH_03_HH_DL_CHUVI_DAGIAC')
q('de', 'Hình chữ nhật dài 6 cm, rộng 4 cm. Chu vi là bao nhiêu?', '20 cm', [('10 cm', 'L1'), ('24 cm', 'L2')], 'Chu vi = (dài + rộng) × 2 = (6 + 4) × 2 = 20 cm.', t="f'{(6+4)*2} cm'")
q('vua', 'Hình vuông cạnh 5 cm. Chu vi là bao nhiêu?', '20 cm', [('25 cm', 'L2'), ('10 cm', 'L1')], 'Chu vi hình vuông = cạnh × 4 = 20 cm.', t="f'{5*4} cm'")
q('kho', 'Tam giác có các cạnh 3 cm, 4 cm, 5 cm. Chu vi là bao nhiêu?', '12 cm', [('7 cm', 'L1'), ('60 cm', 'L2'), ('9 cm', 'L1')], '3 + 4 + 5 = 12 cm.', t="f'{3+4+5} cm'")

K('TH_03_HH_DL_DIENTICH_HCN_HV')
q('de', 'Hình chữ nhật dài 6 cm, rộng 4 cm. Diện tích là bao nhiêu?', '24 cm²', [('10 cm²', 'L1'), ('24 cm', 'L2')], 'Diện tích = dài × rộng = 6 × 4 = 24 cm².', t="f'{6*4} cm²'")
q('vua', 'Hình vuông cạnh 7 cm. Diện tích là bao nhiêu?', '49 cm²', [('28 cm²', 'khac'), ('49 cm', 'L2')], 'Cạnh × cạnh = 7 × 7 = 49 cm².', t="f'{7*7} cm²'")
q('kho', 'Tấm thiệp hình chữ nhật dài 9 cm, rộng 5 cm. Diện tích là bao nhiêu?', '45 cm²', [('14 cm²', 'L1'), ('45 cm', 'L2'), ('28 cm²', 'khac')], '9 × 5 = 45 cm².', t="f'{9*5} cm²'")

K('TH_03_HH_DL_UOCLUONG_L3')
q('de', 'Một con gà nặng khoảng bao nhiêu?', 'Khoảng 2 kg', [('Khoảng 2 g', 'L1'), ('Khoảng 200 kg', 'L1')], 'Con gà nặng khoảng 2 kg.')
q('vua', 'Một hộp sữa nhỏ chứa khoảng bao nhiêu?', 'Khoảng 180 ml', [('Khoảng 180 l', 'L1'), ('Khoảng 18 ml', 'khac')], 'Hộp sữa nhỏ khoảng 180 ml.')
q('kho', 'Chiều dài một quyển sách giáo khoa khoảng bao nhiêu?', 'Khoảng 25 cm', [('Khoảng 25 m', 'L1'), ('Khoảng 25 mm', 'L1'), ('Khoảng 25 km', 'L1')], 'Sách giáo khoa dài khoảng 25 cm.')

K('TH_03_HH_DL_BAITOAN_DOLUONG_L3')
q('de', 'Đoạn đường dài 1 km, đã đi 400 m. Còn bao nhiêu mét?', '600 m', [('399 m', 'L1'), ('600', 'L2')], '1 km = 1000 m; 1000 − 400 = 600 m.', t="f'{1000-400} m'")
q('vua', 'Mẹ mua 1 kg thịt và 500 g cá. Mẹ mua tất cả bao nhiêu gam?', '1500 g', [('501 g', 'L1'), ('1500', 'L2')], '1000 + 500 = 1500 g.', t="f'{1000+500} g'")
q('kho', 'Bình có 2 l sữa, rót vào các cốc 200 ml. Rót được mấy cốc?', '10 cốc', [('1 cốc', 'L1'), ('10', 'L2'), ('100 cốc', 'khac')], '2 l = 2000 ml; 2000 : 200 = 10 cốc.', t="f'{2000//200} cốc'")

K('TH_03_TK_XS_TKE_THUTHAP_L3')
q('de', 'Đếm xe qua cổng trường, mỗi xe gạch một vạch. Được: xe máy IIII IIII I. Có bao nhiêu xe máy?', '11 xe', [('10 xe', 'L1'), ('12 xe', 'L1')], 'Hai nhóm 5 vạch và 1 vạch: 5 + 5 + 1 = 11.', t="f'{5+5+1} xe'")
q('vua', 'Khi ghi chép số bạn thích từng môn, mỗi bạn chọn mấy môn?', 'Một môn theo tiêu chí cho trước', [('Bao nhiêu môn cũng được', 'L1'), ('Không cần hỏi, tự đoán', 'khac')], 'Mỗi bạn ghi một lần để không trùng.')
q('kho', 'Lớp có 30 bạn. Kiểm đếm được 12 bạn thích bóng đá, 10 bạn thích cầu lông, 9 bạn thích bơi; mỗi bạn chọn một môn. Vì sao biết đã ghi sai?', 'Tổng là 31, nhiều hơn 30 bạn', [('Không sai gì', 'L1'), ('Vì bóng đá nhiều nhất', 'khac')], '12 + 10 + 9 = 31 khác 30: có bạn bị ghi trùng.')

K('TH_03_TK_XS_BANGSL_DOC')
q('de', 'Bảng số cây trồng: Lớp 3A 25 cây, Lớp 3B 30 cây. Lớp 3B trồng bao nhiêu cây?', '30 cây', [('25 cây', 'L1'), ('55 cây', 'khac')], 'Tìm hàng Lớp 3B, đọc số ở cột số cây: 30.', t="f'{30} cây'")
q('vua', 'Bảng: cột là tháng (Một, Hai, Ba), hàng là số ngày mưa (5, 8, 3). Tháng Hai có mấy ngày mưa?', '8 ngày', [('5 ngày', 'L1'), ('3 ngày', 'L1')], 'Tìm cột tháng Hai, đọc số tương ứng: 8.', t="f'{[5,8,3][1]} ngày'")
q('kho', 'Bảng số quả: Cam 12, Bưởi 7, Ổi 15. Bưởi ít hơn ổi bao nhiêu quả?', '8 quả', [('5 quả', 'L1'), ('22 quả', 'khac'), ('3 quả', 'L1')], '15 − 7 = 8 quả.', t="f'{15-7} quả'")

K('TH_03_TK_XS_BANGSL_NHANXET')
q('de', 'Bảng số sách đọc: Mai 8, Tũn 5, Na 6. Nhận xét nào đúng?', 'Mai đọc nhiều sách nhất', [('Tũn đọc nhiều nhất vì Tũn chăm', 'L1'), ('Ba bạn đọc như nhau', 'khac')], 'Dựa vào số liệu: 8 lớn nhất.')
q('vua', 'Bảng số ngày nắng: tháng Năm 20, tháng Sáu 25. Nhận xét nào đúng?', 'Tháng Sáu có nhiều ngày nắng hơn', [('Tháng Năm nóng hơn', 'L1'), ('Hai tháng bằng nhau', 'khac')], 'Nhận xét dựa vào số liệu trong bảng.')
q('kho', 'Bảng cân nặng: Gà 2 kg, Vịt 3 kg, Ngỗng 5 kg. Nhận xét nào đúng?', 'Ngỗng nặng nhất', [('Gà nặng nhất vì gà to', 'L1'), ('Vịt nặng nhất', 'khac')], '5 kg là lớn nhất.')

K('TH_03_TK_XS_XS_TUNGTHINGHIEM')
q('de', 'Tung một đồng xu một lần. Có những khả năng nào?', 'Mặt sấp hoặc mặt ngửa', [('Chỉ có mặt sấp', 'L2'), ('Chỉ có mặt ngửa', 'L2')], 'Tung đồng xu có hai khả năng: sấp, ngửa.')
q('vua', 'Lần trước tung được mặt ngửa. Lần này có thể ra mặt ngửa nữa không?', 'Có thể', [('Không thể, vì vừa ra rồi', 'L1'), ('Chắc chắn ra mặt sấp', 'L1')], 'Mỗi lần tung là ngẫu nhiên; mặt ngửa vẫn có thể ra.')
q('kho', 'Hộp có bi đỏ, bi xanh, bi vàng. Lấy 1 viên, có mấy khả năng về màu?', '3 khả năng', [('2 khả năng', 'L2'), ('1 khả năng', 'L2')], 'Có thể ra đỏ, xanh hoặc vàng.')

K('TH_03_SO_GAPMOTSOLENMOTSOLAN')
q('de', 'Gấp số 6 lên 3 lần được số nào?', '18', [('9', 'L1'), ('3', 'khac')], 'Gấp lên 3 lần là nhân với 3: 6 × 3 = 18.', t='6*3')
q('vua', 'Mai có 4 bông hoa, Tũn có số hoa gấp 2 lần của Mai. Tũn có mấy bông?', '8 bông', [('6 bông', 'L1'), ('2 bông', 'khac')], '4 × 2 = 8 bông.', t="f'{4*2} bông'")
q('kho', 'Đoạn dây xanh dài 5 cm, dây đỏ dài gấp 4 lần dây xanh. Dây đỏ dài bao nhiêu?', '20 cm', [('9 cm', 'L1'), ('1 cm', 'khac'), ('25 cm', 'khac')], '5 × 4 = 20 cm.', t="f'{5*4} cm'")

K('TH_03_SO_GIAMMOTSODIMOTSOLAN')
q('de', 'Giảm số 12 đi 3 lần được số nào?', '4', [('9', 'L1'), ('36', 'khac')], 'Giảm đi 3 lần là chia cho 3: 12 : 3 = 4.', t='12//3')
q('vua', 'Bà có 20 quả trứng, số trứng của cô Lan bằng số trứng của bà giảm đi 2 lần. Cô Lan có mấy quả?', '10 quả', [('18 quả', 'L1'), ('40 quả', 'khac')], '20 : 2 = 10 quả.', t="f'{20//2} quả'")
q('kho', 'Quãng đường 36 km giảm đi 4 lần còn bao nhiêu ki-lô-mét?', '9 km', [('32 km', 'L1'), ('144 km', 'khac'), ('40 km', 'khac')], '36 : 4 = 9 km.', t="f'{36//4} km'")
