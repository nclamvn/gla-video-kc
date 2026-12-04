from _dsl import K, q

K('TH_01_SO_CHUC_DONVI')
q('de', 'Có 3 bó que tính, mỗi bó 10 que. Có tất cả bao nhiêu que tính?', '30', [('3', 'L1'), ('13', 'khac')], 'Mỗi bó là 1 chục que. 3 chục là 30.', t='3*10')
q('vua', 'Số 40 gồm mấy chục và mấy đơn vị?', '4 chục và 0 đơn vị', [('40 chục và 0 đơn vị', 'L2'), ('0 chục và 4 đơn vị', 'L2')], 'Số 40 có chữ số 4 ở hàng chục, chữ số 0 ở hàng đơn vị.')
q('kho', 'Mai có 2 bó que tính, mỗi bó 10 que, và 5 que lẻ. Mai có bao nhiêu que tính?', '25', [('7', 'L1'), ('205', 'khac'), ('52', 'khac')], '2 chục và 5 đơn vị là 25.', t='2*10+5')

K('TH_01_SO_DEMVIET_10')
q('de', 'Trên đĩa có 1, 2, 3, 4, 5, 6 quả cam. Đĩa có bao nhiêu quả cam?', '6', [('5', 'L1'), ('7', 'L1'), ('9', 'L2')], 'Đếm lần lượt mỗi quả một lần: 6 quả.', t='6')
q('vua', 'Tũn đếm 7 bông hoa nhưng đếm bông đầu tiên hai lần. Tũn sẽ nói có mấy bông?', '8', [('7', 'khac'), ('6', 'L1')], 'Đếm lặp một bông thì thừa ra 1: 7 + 1 = 8. Mỗi vật chỉ đếm một lần.', t='7+1')
q('kho', 'Số "chín" viết là số nào?', '9', [('6', 'L2'), ('19', 'khac')], 'Chín viết là 9. Số 6 có nét cong ở dưới, số 9 có nét cong ở trên.')

K('TH_01_SO_DEMVIET_20')
q('de', 'Số "mười lăm" viết là gì?', '15', [('105', 'L1'), ('51', 'L2')], 'Mười lăm gồm 1 chục và 5 đơn vị: 15.')
q('vua', 'Số 18 đọc là gì?', 'mười tám', [('tám mươi mốt', 'L2'), ('một tám', 'khac')], 'Số 18 có 1 chục và 8 đơn vị, đọc là mười tám.')
q('kho', 'Số gồm 1 chục và 2 đơn vị viết là gì?', '12', [('102', 'L1'), ('21', 'L2'), ('3', 'khac')], '1 chục và 2 đơn vị là 12.', t='10+2')

K('TH_01_SO_DEMVIET_100')
q('de', 'Số "ba mươi tư" viết là gì?', '34', [('304', 'L1'), ('43', 'khac')], 'Ba mươi tư gồm 3 chục và 4 đơn vị: 34.')
q('vua', 'Số 55 đọc là gì?', 'năm mươi lăm', [('năm mươi năm', 'L2'), ('năm năm', 'khac')], 'Chữ số 5 ở hàng đơn vị đứng sau "mươi" đọc là "lăm".')
q('kho', 'Số "bảy mươi mốt" viết là gì?', '71', [('701', 'L1'), ('17', 'khac'), ('7001', 'L1')], 'Bảy mươi mốt gồm 7 chục và 1 đơn vị: 71.')

K('TH_01_SO_SOSANH_10')
q('de', 'Đĩa thứ nhất có 3 quả dưa hấu to. Đĩa thứ hai có 5 quả nho nhỏ. Đĩa nào có nhiều quả hơn?', 'Đĩa thứ hai', [('Đĩa thứ nhất', 'L1'), ('Hai đĩa bằng nhau', 'khac')], 'So sánh số quả, không so cỡ quả: 5 nhiều hơn 3.')
q('vua', 'Chọn dấu đúng: 7 ... 4', '7 > 4', [('7 < 4', 'L2'), ('7 = 4', 'khac')], '7 lớn hơn 4 nên viết 7 > 4. Đầu nhọn của dấu chỉ về số bé.')
q('kho', 'Xếp các số 6, 2, 9, 4 theo thứ tự từ bé đến lớn.', '2, 4, 6, 9', [('9, 6, 4, 2', 'khac'), ('2, 6, 4, 9', 'khac'), ('6, 2, 9, 4', 'khac')], 'Số bé nhất là 2, rồi 4, 6, lớn nhất là 9.', t="', '.join(map(str,sorted([6,2,9,4])))")

K('TH_01_SO_SOSANH_100')
q('de', 'Số nào lớn hơn: 29 hay 31?', '31', [('29', 'L1'), ('Hai số bằng nhau', 'khac')], 'So chữ số hàng chục trước: 3 chục lớn hơn 2 chục, nên 31 lớn hơn 29.', t='max(29,31)')
q('vua', 'Chọn dấu đúng: 45 ... 54', '45 < 54', [('45 > 54', 'L2'), ('45 = 54', 'khac')], 'Hàng chục: 4 bé hơn 5, nên 45 < 54.')
q('kho', 'Số lớn nhất trong các số 68, 86, 79, 59 là số nào?', '86', [('79', 'L1'), ('59', 'L1'), ('68', 'khac')], 'So hàng chục trước: 8 chục là lớn nhất, nên 86 lớn nhất. 79 và 59 có hàng đơn vị lớn nhưng hàng chục nhỏ hơn.', t='max(68,86,79,59)')

K('TH_01_SO_CONGTRU_YNGHIA')
q('de', 'Trong lồng có 4 con gà, bà thả thêm 2 con gà vào. Phép tính nào đúng?', '4 + 2', [('4 − 2', 'L1'), ('2 − 4', 'L2')], '"Thả thêm" là gộp vào, nên dùng phép cộng.')
q('vua', 'Trên cành có 6 con chim, 2 con bay đi. Phép tính nào đúng?', '6 − 2', [('6 + 2', 'L1'), ('2 − 6', 'L2')], '"Bay đi" là bớt đi, lấy số lớn trừ số bị bớt: 6 − 2.')
q('kho', 'Mai có 3 cái kẹo, mẹ cho thêm 5 cái. Mai có tất cả bao nhiêu cái kẹo?', '8', [('2', 'L2'), ('5', 'khac')], 'Mẹ cho thêm nên cộng: 3 + 5 = 8.', t='3+5')

K('TH_01_SO_CONGTRU_2DAU')
q('de', 'Tính: 5 + 3 − 2', '6', [('0', 'L1'), ('10', 'khac')], 'Tính từ trái sang phải: 5 + 3 = 8, 8 − 2 = 6.', t='5+3-2')
q('vua', 'Tính: 9 − 4 + 3', '8', [('2', 'L1'), ('12', 'L2'), ('5', 'L2')], 'Từ trái sang phải: 9 − 4 = 5, 5 + 3 = 8.', t='9-4+3')
q('kho', 'Tính: 10 − 5 − 2', '3', [('7', 'L1'), ('8', 'L2'), ('5', 'khac')], 'Từ trái sang phải: 10 − 5 = 5, 5 − 2 = 3.', t='10-5-2')

K('TH_01_SO_BAITOAN_YN')
q('de', 'Tranh vẽ 7 quả bóng, 3 quả đã bay mất. Phép tính nào hợp với tranh?', '7 − 3 = 4', [('7 + 3 = 10', 'L1'), ('3 + 4 = 7', 'L2')], 'Bóng bay mất là bớt đi: 7 − 3 = 4.')
q('vua', 'Tranh có 5 bạn đang chơi, thêm 2 bạn chạy tới. Phép tính nào hợp với tranh?', '5 + 2 = 7', [('5 − 2 = 3', 'L2'), ('7 − 2 = 5', 'L2')], 'Thêm bạn chạy tới là gộp vào: 5 + 2 = 7.')
q('kho', 'Trong rổ có 8 quả trứng, bà lấy ra 3 quả để luộc. Phép tính nào cho biết số trứng còn trong rổ?', '8 − 3 = 5', [('8 + 3 = 11', 'L1'), ('5 + 3 = 8', 'L2')], 'Lấy ra là bớt đi: 8 − 3 = 5 quả còn lại.')

K('TH_01_SO_BAITOANLOIVAN')
q('de', 'Lớp có 20 bạn nam và 15 bạn nữ. Hỏi lớp có tất cả bao nhiêu bạn?', '35 bạn', [('5 bạn', 'L1'), ('35 bạn nam', 'L2')], 'Gộp nam và nữ: 20 + 15 = 35 bạn.', t='20+15')
q('vua', 'Mai có 12 cái nhãn vở, Mai cho Tũn thêm 2 cái. Hỏi Mai còn lại mấy cái?', '10 cái', [('14 cái', 'L1'), ('2 cái', 'L2')], 'Chữ "thêm" ở đây là Tũn được thêm; còn Mai bị bớt đi: 12 − 2 = 10.', t='12-2')
q('kho', 'Bà nuôi 25 con gà và 12 con vịt. Hỏi số gà nhiều hơn số vịt bao nhiêu con?', '13 con', [('37 con', 'L1'), ('13 con vịt', 'L2'), ('25 con', 'khac')], 'Tìm phần nhiều hơn thì lấy số lớn trừ số bé: 25 − 12 = 13 con.', t='25-12')

K('TH_01_SO_CONG100_KN')
q('de', 'Tính: 32 + 5', '37', [('82', 'L1'), ('73', 'L2')], 'Đặt 5 thẳng cột đơn vị với 2: 2 + 5 = 7, hàng chục giữ 3. Được 37.', t='32+5')
q('vua', 'Tính: 41 + 23', '64', [('46', 'L2'), ('19', 'khac')], 'Đơn vị: 1 + 3 = 4. Chục: 4 + 2 = 6. Được 64.', t='41+23')
q('kho', 'Tính: 60 + 7', '67', [('13', 'L1'), ('130', 'L1'), ('76', 'L2')], '60 là 6 chục, 7 là 7 đơn vị. Đặt thẳng cột thì được 67.', t='60+7')

K('TH_01_SO_TRU100_KN')
q('de', 'Tính: 58 − 3', '55', [('28', 'L1'), ('85', 'khac')], 'Đặt 3 thẳng cột đơn vị với 8: 8 − 3 = 5, chục giữ 5. Được 55.', t='58-3')
q('vua', 'Tính: 76 − 24', '52', [('32', 'khac'), ('25', 'khac')], 'Đơn vị: 6 − 4 = 2. Chục: 7 − 2 = 5. Được 52.', t='76-24')
q('kho', 'Tính: 47 − 15', '32', [('22', 'khac'), ('62', 'khac'), ('42', 'L1')], 'Đặt thẳng cột: đơn vị 7 − 5 = 2, chục 4 − 1 = 3. Được 32.', t='47-15')

K('TH_01_SO_NHAMCONG10')
q('de', 'Tính nhẩm: 4 + 3', '7', [('6', 'L1'), ('8', 'khac')], 'Đếm thêm từ 4: năm, sáu, bảy. Được 7.', t='4+3')
q('vua', 'Tính nhẩm: 5 + 4', '9', [('8', 'L1'), ('1', 'khac')], 'Đếm thêm từ 5: sáu, bảy, tám, chín. Được 9.', t='5+4')
q('kho', 'Tính nhẩm: 2 + 6', '8', [('7', 'L1'), ('4', 'khac'), ('9', 'khac')], 'Đếm thêm từ số lớn 6: bảy, tám. Được 8.', t='2+6')

K('TH_01_SO_NHAMTRU10')
q('de', 'Tính nhẩm: 7 − 3', '4', [('5', 'L1'), ('10', 'khac')], 'Đếm lùi từ 7 ba bước: sáu, năm, bốn. Được 4.', t='7-3')
q('vua', 'Tính nhẩm: 9 − 5', '4', [('5', 'L1'), ('14', 'khac')], 'Đếm lùi từ 9 năm bước: tám, bảy, sáu, năm, bốn. Được 4.', t='9-5')
q('kho', 'Tính nhẩm: 10 − 4', '6', [('7', 'L1'), ('14', 'khac'), ('5', 'khac')], 'Mười bớt bốn còn sáu: 10 − 4 = 6.', t='10-4')

K('TH_01_SO_NHAMCONG_TRONCHUC')
q('de', 'Tính nhẩm: 30 + 20', '50', [('5', 'L1'), ('32', 'khac')], '3 chục cộng 2 chục là 5 chục, tức là 50.', t='30+20')
q('vua', 'Tính nhẩm: 40 + 50', '90', [('9', 'L1'), ('45', 'khac')], '4 chục cộng 5 chục là 9 chục: 90.', t='40+50')
q('kho', 'Tính nhẩm: 10 + 60', '70', [('7', 'L1'), ('16', 'khac'), ('61', 'khac')], '1 chục cộng 6 chục là 7 chục: 70.', t='10+60')

K('TH_01_SO_NHAMTRU_TRONCHUC')
q('de', 'Tính nhẩm: 50 − 20', '30', [('3', 'L1'), ('70', 'khac')], '5 chục bớt 2 chục còn 3 chục: 30.', t='50-20')
q('vua', 'Tính nhẩm: 80 − 30', '50', [('5', 'L1'), ('110', 'khac')], '8 chục bớt 3 chục còn 5 chục: 50.', t='80-30')
q('kho', 'Tính nhẩm: 90 − 60', '30', [('3', 'L1'), ('60', 'khac'), ('15', 'khac')], '9 chục bớt 6 chục còn 3 chục: 30.', t='90-60')

K('TH_01_HH_DL_VITRI_KHONGGIAN')
q('de', 'Mai đứng giữa Tũn và bà. Ai đứng ở giữa?', 'Mai', [('Tũn', 'khac'), ('Bà', 'khac')], 'Người "đứng giữa" hai người khác là Mai.')
q('vua', 'Cô Lan đứng đối diện Tũn và giơ tay phải. Nhìn từ chỗ Tũn, tay đó ở phía nào?', 'Bên trái của Tũn', [('Bên phải của Tũn', 'L1'), ('Ở giữa', 'khac')], 'Khi đứng đối diện, tay phải của cô ở phía bên trái của mình. Muốn chắc, hãy đứng quay cùng hướng với cô.')
q('kho', 'Tũn đứng sau Mai khi xếp hàng. Cả hàng quay ngược lại. Bây giờ Tũn đứng ở đâu so với Mai?', 'Trước Mai', [('Sau Mai', 'L2'), ('Cạnh Mai', 'khac')], 'Quay ngược lại thì phía trước thành phía sau, nên Tũn đứng trước Mai.')

K('TH_01_HH_DL_HINHPHANG_COBAN')
q('de', 'Hình có 4 cạnh bằng nhau và 4 góc vuông, được đặt xoay nghiêng như cái diều. Đó là hình gì?', 'Hình vuông', [('Không phải hình vuông vì bị nghiêng', 'L1'), ('Hình tròn', 'khac')], 'Xoay nghiêng thì hình vẫn là hình vuông.')
q('vua', 'Quyển vở có 2 cạnh dài và 2 cạnh ngắn. Mặt bìa quyển vở có dạng hình gì?', 'Hình chữ nhật', [('Hình vuông', 'L2'), ('Hình tam giác', 'khac')], 'Hai cạnh dài, hai cạnh ngắn là hình chữ nhật; hình vuông có 4 cạnh bằng nhau.')
q('kho', 'Hình có 3 cạnh là hình gì?', 'Hình tam giác', [('Hình vuông', 'khac'), ('Hình chữ nhật', 'L2'), ('Hình tròn', 'khac')], 'Hình tam giác có 3 cạnh, 3 góc.')

K('TH_01_HH_DL_HINHKHOI_COBAN')
q('de', 'Con xúc xắc có 6 mặt đều là hình vuông bằng nhau. Con xúc xắc có dạng gì?', 'Khối lập phương', [('Hình vuông', 'L1'), ('Khối hộp chữ nhật', 'L2')], 'Vật có 6 mặt hình vuông bằng nhau có dạng khối lập phương. Hình vuông chỉ là một mặt phẳng.')
q('vua', 'Hộp bánh dài, các mặt là hình chữ nhật. Hộp bánh có dạng gì?', 'Khối hộp chữ nhật', [('Khối lập phương', 'L2'), ('Hình chữ nhật', 'L1')], 'Hộp có các mặt hình chữ nhật có dạng khối hộp chữ nhật.')
q('kho', 'Vật nào có dạng khối lập phương?', 'Con xúc xắc', [('Quyển vở', 'L1'), ('Hộp bút dài', 'L2'), ('Quả bóng', 'khac')], 'Con xúc xắc có 6 mặt vuông bằng nhau. Hộp bút dài là khối hộp chữ nhật.')

K('TH_01_HH_DL_LAPGHEP')
q('de', 'Ghép 2 hình tam giác giống nhau thế nào để được một hình vuông?', 'Ghép khít cạnh dài của hai hình vào nhau', [('Đặt hình này chồng lên hình kia', 'L1'), ('Đặt hai hình cách xa nhau', 'L1')], 'Hai tam giác vuông bằng nhau ghép khít theo cạnh dài tạo thành hình vuông.')
q('vua', 'Một mảnh tam giác chưa vừa chỗ trống trong bức tranh ghép. Tũn nên làm gì?', 'Xoay mảnh ghép cho tới khi vừa', [('Bỏ mảnh đó đi', 'L2'), ('Đặt chồng lên mảnh bên cạnh', 'L1')], 'Xoay mảnh ghép để các cạnh trùng với chỗ trống.')
q('kho', 'Muốn ghép 4 hình vuông nhỏ bằng nhau thành một hình vuông to, ta xếp thế nào?', 'Xếp 2 hàng, mỗi hàng 2 hình, các cạnh khít nhau', [('Xếp 1 hàng 4 hình', 'khac'), ('Xếp chồng 4 hình lên nhau', 'L1'), ('Xếp 2 hàng nhưng chừa khe hở', 'L1')], 'Hai hàng, mỗi hàng hai hình, khít cạnh thì thành hình vuông to.')

K('TH_01_HH_DL_DAINGAN')
q('de', 'Muốn biết bút chì nào dài hơn, ta đặt hai bút thế nào?', 'Đặt sát nhau, một đầu thẳng hàng', [('Đặt lệch nhau tùy ý', 'L1'), ('Cầm mỗi tay một chiếc', 'khac')], 'Phải để một đầu thẳng hàng rồi so đầu còn lại.')
q('vua', 'Cái thước kẻ mảnh dài 20 cm, cục tẩy to dài 4 cm. Vật nào dài hơn?', 'Thước kẻ', [('Cục tẩy vì to hơn', 'L2'), ('Hai vật dài bằng nhau', 'khac')], 'Dài hơn là so chiều dài, không so độ to: 20 cm dài hơn 4 cm.')
q('kho', 'Hai sợi dây đặt cùng một đầu. Đầu kia, dây đỏ vượt quá dây xanh. Dây nào ngắn hơn?', 'Dây xanh', [('Dây đỏ', 'khac'), ('Không biết được', 'L1')], 'Cùng một đầu, dây nào vượt ra ở đầu kia thì dài hơn; dây xanh ngắn hơn.')

K('TH_01_HH_DL_DODAI_CM')
q('de', 'Viết số đo đúng: cái bút dài mười lăm xăng-ti-mét.', '15 cm', [('15', 'L1'), ('105 cm', 'khac')], 'Số đo độ dài phải có đơn vị: 15 cm.')
q('vua', '"cm" đọc là gì?', 'xăng-ti-mét', [('mét', 'khac'), ('xê em', 'khac')], 'cm đọc là xăng-ti-mét.')
q('kho', 'Gang tay của Mai dài 12 cm, gang tay của Tũn dài 10 cm. Gang tay của ai dài hơn và dài hơn bao nhiêu?', 'Mai, dài hơn 2 cm', [('Mai, dài hơn 2', 'L1'), ('Tũn, dài hơn 2 cm', 'khac'), ('Mai, dài hơn 22 cm', 'khac')], '12 − 10 = 2. Gang tay Mai dài hơn 2 cm.', t="f'Mai, dài hơn {12-10} cm'")

K('TH_01_HH_DL_TUANLE')
q('de', 'Một tuần lễ có mấy ngày?', '7 ngày', [('5 ngày', 'L1'), ('6 ngày', 'L1')], 'Một tuần có 7 ngày: thứ Hai đến thứ Bảy và Chủ nhật.', t="f'{7} ngày'")
q('vua', 'Ngày tiếp theo sau thứ Năm là ngày nào?', 'Thứ Sáu', [('Thứ Tư', 'L2'), ('Thứ Bảy', 'L2')], 'Thứ tự: thứ Năm, thứ Sáu, thứ Bảy.')
q('kho', 'Hôm nay là thứ Bảy. Ngày mai là ngày nào?', 'Chủ nhật', [('Thứ Hai', 'L1'), ('Thứ Sáu', 'L2')], 'Sau thứ Bảy là Chủ nhật. Chủ nhật vẫn là một ngày trong tuần dù không đi học.')

K('TH_01_HH_DL_GIODUNG')
q('de', 'Kim ngắn chỉ số 3, kim dài chỉ số 12. Đồng hồ chỉ mấy giờ?', '3 giờ', [('12 giờ', 'L2'), ('12 giờ 3 phút', 'L1')], 'Kim ngắn chỉ giờ: số 3. Kim dài chỉ số 12 là giờ đúng.', t="'3 giờ'")
q('vua', 'Trên đồng hồ, kim nào chỉ giờ?', 'Kim ngắn', [('Kim dài', 'L1'), ('Cả hai kim', 'khac')], 'Kim ngắn chỉ giờ, kim dài chỉ phút.', t="'Kim ngắn'")
q('kho', 'Kim dài chỉ số 12, kim ngắn chỉ số 7. Đồng hồ chỉ mấy giờ?', '7 giờ', [('12 giờ', 'L2'), ('12 giờ 7 phút', 'L1'), ('7 giờ 12 phút', 'L1')], 'Đọc giờ theo kim ngắn: 7 giờ.', t="'7 giờ'")

K('TH_01_HH_DL_DODAI_TUQUOC')
q('de', 'Đo chiều dài bàn bằng gang tay, Tũn nên đặt các gang tay thế nào?', 'Nối tiếp nhau, không chồng, không hở', [('Đặt chồng lên nhau một chút', 'L1'), ('Đặt cách nhau một khoảng', 'L1')], 'Mỗi gang tay nối tiếp ngay chỗ gang trước kết thúc.')
q('vua', 'Mai đo chiều dài lớp học được 9 bước chân. Kết quả đo viết thế nào?', 'Lớp dài khoảng 9 bước chân', [('Lớp dài 9', 'L2'), ('Lớp dài 9 cm', 'khac')], 'Ghi số lần đo kèm đơn vị đã dùng: 9 bước chân.')
q('kho', 'Mai đo cái bàn được 5 gang tay, Tũn đo cùng cái bàn được 6 gang tay. Vì sao kết quả khác nhau?', 'Vì gang tay của Tũn ngắn hơn', [('Vì gang tay của Tũn dài hơn', 'khac'), ('Vì cái bàn dài ra', 'khac'), ('Vì Tũn đếm sai', 'L2')], 'Cùng một chiều dài, gang tay ngắn hơn thì phải đo nhiều lần hơn.')

K('TH_01_HH_DL_DODAI_THUOC_CM')
q('de', 'Khi đo bằng thước, đầu của vật đặt ở vạch nào?', 'Vạch 0', [('Vạch 1', 'L1'), ('Mép thước', 'L1')], 'Đặt đầu vật trùng vạch 0 rồi đọc số ở đầu kia.')
q('vua', 'Đầu bút chì ở vạch 0, đầu kia ở vạch 8. Bút chì dài bao nhiêu?', '8 cm', [('9 cm', 'L2'), ('8', 'khac')], 'Từ vạch 0 đến vạch 8 có 8 khoảng 1 cm: bút dài 8 cm.', t="f'{8-0} cm'")
q('kho', 'Tũn đặt cục tẩy từ vạch 2 đến vạch 6 trên thước. Cục tẩy dài bao nhiêu?', '4 cm', [('6 cm', 'L1'), ('5 cm', 'L2'), ('2 cm', 'khac')], 'Đếm số khoảng từ vạch 2 đến vạch 6: 6 − 2 = 4 cm.', t="f'{6-2} cm'")

K('TH_01_HH_DL_DOC_GIODUNG')
q('de', 'Kim ngắn chỉ số 9, kim dài chỉ số 12. Em đọc giờ thế nào?', '9 giờ', [('12 giờ', 'L1'), ('9 giờ 12', 'khac')], 'Đọc theo kim ngắn: 9 giờ.', t="'9 giờ'")
q('vua', 'Kim ngắn chỉ số 5, kim dài chỉ số 12. Đồng hồ chỉ mấy giờ?', '5 giờ', [('12 giờ', 'L1'), ('5 giờ 12 phút', 'khac')], 'Kim ngắn chỉ số 5, kim dài ở số 12: 5 giờ đúng.', t="'5 giờ'")
q('kho', 'Tũn ăn sáng lúc kim ngắn chỉ số 6, kim dài chỉ số 12. Tũn ăn sáng lúc mấy giờ?', '6 giờ', [('12 giờ', 'L1'), ('6 giờ 12 phút', 'khac'), ('7 giờ', 'khac')], 'Kim ngắn chỉ số 6: 6 giờ sáng.', t="'6 giờ'")

K('TH_01_HH_DL_XEMLICH_NGAY')
q('de', 'Tờ lịch ghi: "Thứ Ba, ngày 5". Hôm đó là thứ mấy?', 'Thứ Ba', [('Thứ Năm', 'L1'), ('Chủ nhật', 'khac')], 'Thứ ghi bằng chữ "Thứ Ba"; số 5 là ngày.')
q('vua', 'Tờ lịch ghi: "Thứ Sáu, ngày 2". Hôm đó là ngày bao nhiêu?', 'Ngày 2', [('Ngày 6', 'L1'), ('Ngày 8', 'khac')], 'Số in to trên tờ lịch là ngày: ngày 2.')
q('kho', 'Hôm nay là "Thứ Hai, ngày 7". Ngày mai là thứ mấy, ngày bao nhiêu?', 'Thứ Ba, ngày 8', [('Thứ Tám, ngày 8', 'L1'), ('Thứ Ba, ngày 7', 'khac'), ('Thứ Hai, ngày 8', 'khac')], 'Ngày mai: thứ tăng một (thứ Ba), ngày tăng một (ngày 8).')

K('TH_01_HH_DL_BAITOAN_DOLUONG')
q('de', 'Muốn biết cái bàn dài bao nhiêu, ta dùng gì?', 'Thước đo', [('Đồng hồ', 'L1'), ('Tờ lịch', 'L1')], 'Đo độ dài dùng thước.')
q('vua', 'Sợi dây đỏ dài 15 cm, sợi dây xanh dài 10 cm. Hai sợi dài tất cả bao nhiêu?', '25 cm', [('25', 'L2'), ('5 cm', 'khac')], '15 + 10 = 25. Nhớ ghi đơn vị: 25 cm.', t="f'{15+10} cm'")
q('kho', 'Lớp học vẽ bắt đầu lúc 8 giờ. Lúc đó kim ngắn của đồng hồ chỉ số nào?', 'Số 8', [('Số 12', 'khac'), ('8 cm', 'L1'), ('Số 9', 'khac')], 'Giờ đúng: kim ngắn chỉ số giờ là 8, kim dài chỉ số 12.', t="'Số 8'")
