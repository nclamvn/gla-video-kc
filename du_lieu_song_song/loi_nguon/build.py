"""Gắn nguồn cho lỗi hay gặp: đọc kc_graph.json (chỉ đọc), áp luật khớp theo họ lỗi, ghi SOT và bảng duyệt.
co_nguon: nguồn mô tả đúng lỗi này. nguon_gan: nguồn mô tả lỗi cùng họ. chua_co_nguon: chưa tìm được, để trống."""
import json, re, hashlib, datetime, sys
sys.path.insert(0, '/home/claude/kc/par/loi_nguon')
from sources import NGUON

SRC = '/home/claude/kc/enrich/kc_graph.json'
OUT = '/home/claude/kc/par/loi_nguon/'
C, G = 'co_nguon', 'nguon_gan'

# (mẫu trên câu lỗi, trạng thái, nguồn, căn cứ ngắn, lọc mã KC tuỳ chọn)
RULES = [
 # đếm
 (r'^Đếm lặp hoặc bỏ sót đồ vật', C, ['S26'], 'Trẻ đếm lặp một vật hoặc mất tương ứng một–một.'),
 (r'(Đếm trùng|Ghi trùng|ghi trùng|Ghi sót).*(bỏ sót|ghi trùng|lần xảy ra|kiểm đếm)', G, ['S26'], 'Cùng họ lỗi đếm lặp, bỏ sót khi đếm đồ vật; nguồn nói về đếm đồ vật, chưa nói về kiểm đếm số liệu.'),
 # viết, đọc số
 (r'(mười lăm" thành 105|ba mươi tư" thành 304|ba trăm linh năm" thành 3005|không trăm linh năm" thành 20005)', C, ['S07'], 'Viết số theo thứ tự đọc và chèn thêm 0 hoặc 100.'),
 (r'199 viết thành 1910', G, ['S07'], 'Cùng họ viết ghép theo cách đọc.'),
 (r'Viết 15 thành 51', G, ['S05'], 'Nguồn liệt kê đảo chữ số như một lỗi giá trị hàng.'),
 (r'^(Viết 352 = 3 \+ 5 \+ 2|Viết 45 300 = 4 \+ 5 \+ 3|Bỏ hàng có chữ số 0|Nhầm giá trị của chữ số|Coi một bó 10 que)', G, ['S05'], 'Nguồn nêu chung nhóm lỗi hiểu sai giá trị hàng.'),
 (r'^(Nhầm số tròn chục 40 với 4|Nhầm 400 với 40|Nhầm 7000 với 700|Đếm sai số chữ số 0)', G, ['S05'], 'Nguồn nêu chung nhóm lỗi hiểu sai giá trị hàng.'),
 (r'^(Đọc 55 thành|Đọc sai lớp|Đọc 3,05 thành|Viết "hai phẩy không bảy"|Đọc 3/5 thành)', G, ['S02'], 'Nguồn Việt Nam ghi nhận học sinh tiểu học đọc sai số (khoảng 25%); chưa tách riêng kiểu lỗi này.'),
 (r'^(Viết thiếu chữ số 0|Viết thiếu hoặc thừa chữ số 0|Thêm sai số chữ số 0|Bớt sai số chữ số 0|Cộng trăm với chục|Trừ trăm với chục|Đếm sai hàng)', G, ['S05'], 'Nguồn nêu chung nhóm lỗi hiểu sai giá trị hàng.'),
 (r'(Chia không đều mà vẫn coi là phép chia|Lấy n đồ vật thay vì chia nhóm thành n phần đều)', G, ['S11'], 'Cùng họ chia mà không bảo đảm các phần bằng nhau.'),
 (r'Đếm điểm lưới thay vì đếm ô', G, ['S08'], 'Cùng họ đếm vạch thay vì đếm khoảng.'),
 (r'Vẽ cạnh đối không song song', G, ['S27'], 'Cùng họ vẽ lệch vẫn cho là song song.'),
 (r'(Dời dấu phẩy sai chiều|Dời sai số chữ số)', G, ['S05'], 'Cùng họ lỗi đặt dấu phẩy khi nhân chia số thập phân.'),
 (r'Không đổi giờ phút ra giờ', G, ['S20'], 'Cùng họ tính thời gian theo hệ 10.'),
 (r'^Quên đổi đơn vị', G, ['S02'], 'Nhầm quan hệ giữa các đơn vị khi tính.'),
 # so sánh
 (r'^So sánh theo cỡ đồ vật thay vì số lượng', C, ['S22'], 'Trẻ chưa bảo toàn số lượng cho rằng hàng trải dài hơn thì nhiều hơn.'),
 (r'(nhiều chữ số thập phân hơn là lớn hơn|So sánh phần thập phân như số tự nhiên|Sắp theo độ dài phần thập phân)', C, ['S06'], 'Kiểu "dài hơn là lớn hơn", gốc tư duy số tự nhiên.'),
 (r'Cho chữ số càng xa dấu phẩy càng lớn', G, ['S06'], 'Cùng họ tư duy số tự nhiên với số thập phân.'),
 # đặt tính, cộng trừ
 (r'^Đặt tính lệch hàng', C, ['S02', 'S04'], 'Khoảng 40% học sinh đặt tính sai hoặc viết sai ký hiệu phép tính (gồm lệch cột); mô hình lỗi căn lề trái.'),
 (r'Ghép sai kết quả các cột', G, ['S04'], 'Cùng họ lỗi thủ tục cộng trừ theo cột.'),
 (r'(Ở mỗi cột lấy số lớn trừ số bé|Lấy chữ số lớn trừ chữ số bé)', C, ['S04', 'S05'], 'Lỗi lấy số lớn trừ số bé ở mỗi cột bất kể trên dưới.'),
 (r'^(Quên nhớ|Quên cộng phần nhớ)', C, ['S05', 'S02'], 'Quên nhớ là mẫu lỗi tính toán được liệt kê; nguồn Việt Nam ghi nhận lỗi cộng có nhớ.'),
 (r'Viết cả hai chữ số của tổng một cột', G, ['S04'], 'Cùng họ lỗi nhớ (số nhớ bị viết thành chữ số của kết quả).'),
 (r'Mượn nhưng quên trừ 1', G, ['S05', 'S04'], 'Cùng họ lỗi mượn khi trừ có nhớ.'),
 (r'Mượn qua chữ số 0 sai', C, ['S05'], 'Mượn qua chữ số 0 sai là mẫu lỗi được liệt kê.'),
 # thứ tự thực hiện, biểu thức
 (r'Tính từ trái sang phải bất kể nhân chia', C, ['S20', 'S02'], 'Tính từ trái sang phải bỏ qua thứ tự thực hiện.'),
 (r'(Bỏ qua dấu ngoặc|Thay số đúng nhưng tính sai thứ tự)', G, ['S20', 'S02'], 'Cùng họ lỗi thứ tự thực hiện phép tính.'),
 (r'(Cho rằng biểu thức phải có dấu bằng|Không phân biệt biểu thức với giá trị)', G, ['S13'], 'Cùng họ quan niệm dấu bằng là "ra kết quả".'),
 (r'Chỉ nhân với số hạng đầu', G, ['S30'], 'Nguồn ghi nhận học sinh hiểu tính chất phân phối yếu.'),
 (r'^Tìm số bị trừ bằng phép trừ', C, ['S02'], 'Tìm thành phần chưa biết bằng phép tính ngược sai.'),
 (r'^Tìm số bị chia bằng phép chia', C, ['S02'], 'Tìm thành phần chưa biết bằng phép tính ngược sai.'),
 # nhân chia
 (r'Viết tích riêng thứ hai không lùi', C, ['S20'], 'Khi nhân nhiều chữ số, đặt chữ số hàng chục như hàng đơn vị.'),
 (r'9 × 7 = 64', G, ['S24'], 'Nguồn mô tả lỗi ra tích liền kề trong bảng của thừa số; 64 không thuộc bảng 9 hay bảng 7 nên chỉ cùng họ lỗi bảng nhân.'),
 (r'(Nhớ sai tích liền kề|Nhầm 6 × 7 với 6 × 8|Nhầm 7 × 8 với 7 × 6|Nhầm 8 × 7 với 8 × 6)', C, ['S24'], 'Lỗi bảng nhân phổ biến là ra một tích liền kề trong bảng của thừa số.'),
 # lời văn
 (r'theo từ khoá', C, ['S15'], 'Chọn phép tính theo từ khoá gây sai khi từ khoá đánh lừa hoặc bài nhiều bước.'),
 (r'(Thấy "thêm" hay "bớt" vẫn chọn sai phép|Thấy hai số là chọn phép cộng)', G, ['S15', 'S02'], 'Cùng họ chọn phép tính không theo nghĩa bài toán.'),
 (r'Câu trả lời không đúng câu hỏi', C, ['S02'], 'Học sinh nhầm câu hỏi với câu lời giải.'),
 (r'Viết phép tính không khớp tranh', G, ['S02'], 'Cùng họ chuyển sơ đồ, hình vẽ sang phép tính sai.'),
 (r'^Chọn sai phép tính$', C, ['S02'], 'Chuyển lời văn sang phép tính sai.'),
 (r'(Nhầm số bị trừ với số trừ|Gọi kết quả phép trừ là tổng|Nhầm số bị chia với số chia|Nhầm thừa số với tích)', G, ['S02'], 'Cùng họ lỗi dùng ngôn ngữ, thuật ngữ toán học.'),
 (r'Tìm phân số của một số bằng phép chia', C, ['S02'], 'Tìm phân số của một số chỉ biết chia.'),
 (r'(Nhầm "gấp lên" với "thêm"|Nhầm "giảm đi" với "bớt")', G, ['S25'], 'Cùng họ so sánh theo hiệu thay vì theo lần.'),
 (r'(Cộng xong quên chia|Chia cho sai số)', G, ['S23'], 'Nguồn ghi nhận học sinh hiểu sai khái niệm trung bình; chưa mô tả đúng lỗi quên chia.'),
 # đơn vị trong đáp số
 (r'(thiếu đơn vị|Thiếu đơn vị|Quên đơn vị|quên đơn vị)', C, ['S02'], 'Học sinh bỏ đơn vị khi tính và trả lời.'),
 # phân số
 (r'(phần không bằng nhau vẫn gọi|Chia hình không đều vẫn viết phân số)', C, ['S11'], 'Gọi phân số khi các phần chưa bằng nhau.'),
 (r'(Cho 1/4 lớn hơn 1/3|Cho phân số có mẫu lớn hơn là lớn hơn|Nhìn mẫu số thay vì tử số|^Chọn theo mẫu số)', C, ['S11', 'S01', 'S10'], 'Mẫu lớn hơn thì cho phân số lớn hơn (thiên lệch số tự nhiên).'),
 (r'(So sánh tử số khi chưa quy đồng|Chọn theo tử số khi chưa quy đồng)', C, ['S01', 'S10'], 'So sánh phân số bằng so riêng tử và mẫu.'),
 (r'(Cộng tử với tử, mẫu với mẫu|Trừ tử với tử, mẫu với mẫu|Trừ cả mẫu số với nhau)', C, ['S01', 'S11', 'S05'], 'Cộng trừ riêng tử với tử, mẫu với mẫu.'),
 (r'Quy đồng rồi nhân tử, giữ nguyên mẫu', C, ['S01'], 'Mang quy tắc cộng (quy đồng) sang phép nhân phân số.'),
 (r'Quên đảo ngược, nhân thẳng', C, ['S01', 'S05'], 'Chia phân số mà nhân thẳng, không đảo phân số chia.'),
 (r'Đảo ngược (phân số bị chia|nhầm phân số bị chia)', G, ['S05'], 'Cùng họ lỗi đảo phân số khi chia.'),
 (r'(Cộng cùng một số vào tử và mẫu|Cộng phân số với số tự nhiên bằng cách cộng vào tử và mẫu)', G, ['S10', 'S11'], 'Cùng họ đem cách nghĩ số tự nhiên sang phân số.'),
 (r'Nhân tử mà không nhân mẫu', G, ['S05'], 'Nguồn liệt kê lỗi nhân phân số không nhân mẫu; ở đây là tính chất phân số bằng nhau.'),
 (r'Viết hỗn số sai phần nguyên', G, ['S05'], 'Nguồn liệt kê lỗi đổi hỗn số.'),
 # số thập phân
 (r'(Đặt dấu phẩy theo một thừa số|Đặt dấu phẩy sai trong thương|Đặt dấu phẩy sai trong đáp số)', C, ['S05'], 'Không đếm tổng chữ số thập phân khi nhân chia.'),
 (r'(Thẳng hàng dấu phẩy như phép cộng|Dời dấu phẩy ở số chia mà quên)', G, ['S05'], 'Cùng họ lỗi đặt dấu phẩy khi nhân chia số thập phân.'),
 (r'(Đặt tính thẳng lề phải thay vì thẳng dấu phẩy|Đặt tính lệch dấu phẩy)', C, ['S05'], 'Không thẳng dấu phẩy khi cộng trừ số thập phân.'),
 (r'Không viết thêm chữ số 0 khi phần thập phân ngắn hơn', G, ['S05'], 'Cùng họ lỗi đặt tính cộng trừ số thập phân.'),
 (r'Thêm chữ số 0 vào cuối thay vì dời dấu phẩy', G, ['S06'], 'Cùng họ đem tư duy số tự nhiên sang số thập phân.'),
 (r'Đổi 1/4 thành 4%', G, ['S03'], 'Nguồn ghi nhận học sinh dùng dấu % sai.'),
 (r'Tính số lượng từ phần trăm sai', G, ['S03'], 'Nhầm bài tìm phần trăm của một số với bài tìm số khi biết phần trăm.'),
 # đo lường cảm tính
 (r'Cho bình cao hơn là chứa nhiều hơn', C, ['S22'], 'Trẻ chưa bảo toàn cho rằng cốc cao hẹp chứa nhiều hơn.'),
 (r'(Cho vật to hơn là dài hơn|Cho vật to hơn là nặng hơn|Cho vật cao hơn là có thể tích lớn hơn)', G, ['S22'], 'Cùng họ phán đoán theo một chiều nhìn thấy (chưa bảo toàn).'),
 # thước, vạch chia
 (r'(Đặt vật không bắt đầu từ vạch 0|Bắt đầu đếm từ vạch 1 thay vì 0|Vẽ bắt đầu từ vạch 1|Đếm vạch thay vì đếm khoảng)', C, ['S08'], 'Đặt vật ở vạch 1 hoặc tính vạch đầu là 1 nên thừa một đơn vị.'),
 (r'So sánh mà không đặt hai vật thẳng một đầu', G, ['S08'], 'Cùng họ lỗi không căn điểm đầu khi đo, so độ dài.'),
 (r'Đọc chiều cao cột sai khi mỗi vạch không là 1 đơn vị', C, ['S21'], 'Lỗi đọc thang chia của biểu đồ (Pereira-Mendoza & Mellor 1991, dẫn trong nguồn).'),
 (r'(mỗi vạch không là 1 đơn vị|Đọc cân sai vạch|Đọc sai vạch chia|Đọc nhiệt kế sai vạch|Đọc thước bỏ sót vạch mm)', G, ['S08', 'S21'], 'Cùng họ lỗi đọc vạch chia, thang đo.'),
 # đổi đơn vị
 (r'Đổi 1 l = 100 ml', C, ['S20'], 'Đổi lít ra mililít nhân 100 thay vì 1000.'),
 (r'(Đổi sai 1 m = 10 cm|Đổi 1 cm = 100 mm|Đổi 1 kg = 100 g|Đổi 1 tạ = 10 kg|Đổi 1 tấn = 100 kg|Đổi sai bậc giữa yến)', G, ['S02', 'S20'], 'Nhầm quan hệ giữa các đơn vị; nguồn có ví dụ lít–mililít.'),
 (r'(Đổi 1 dm² = 10 cm²|Đổi diện tích như độ dài|Đổi 1 ha = 1000|Đổi 1 km² = 1000|Đổi 1 dm³ = 10 cm³|Đổi thể tích gấp 10)', G, ['S12', 'S02'], 'Chưa hiểu thứ nguyên của đơn vị diện tích, thể tích; nhầm quan hệ đơn vị.'),
 (r'(Đổi sai chiều|Đổi sai số chữ số 0)', G, ['S20', 'S02'], 'Đổi đơn vị sai giá trị hàng nên kết quả lệch 10 lần.'),
 (r'(Cộng hai số đo khác đơn vị|Cộng kg với g|Cộng l với ml|Không đổi về cùng đơn vị|Tính với hai số đo khác đơn vị)', G, ['S02'], 'Nhầm quan hệ giữa các đơn vị khi tính.'),
 # thời gian
 (r'(1 giờ có 100 phút|Đổi 1 giờ = 100 phút)', C, ['S20'], 'Cho rằng một giờ có 100 phút.'),
 (r'(Đổi 1 phút = 100 giây|Đổi giờ, phút, giây theo hệ 10|Tính giờ phút như số thập phân)', G, ['S20'], 'Cùng họ tính thời gian theo hệ 10.'),
 (r'tháng nào cũng có 30 ngày', G, ['S20'], 'Nguồn ghi nhận học sinh không nhớ số ngày các tháng.'),
 (r'Nhầm thứ với ngày', G, ['S02'], 'Nguồn ghi nhận học sinh khó với bài toán lịch (ngày ứng với thứ).'),
 (r'Nhầm kim ngắn với kim dài', C, ['S29'], 'Lẫn kim giờ với kim phút.'),
 (r'(Đọc theo kim phút|Đọc kim phút|Đọc sai kim giờ|Đọc sai giờ khi kim giờ)', G, ['S29'], 'Cùng họ lẫn vai trò kim giờ, kim phút.'),
 # chu vi diện tích thể tích
 (r'(Nhầm diện tích với chu vi|Nhầm chu vi với diện tích|Lẫn công thức chu vi và diện tích)', C, ['S12'], 'Lẫn diện tích với chu vi.'),
 (r'(Viết cm thay cho cm²|Ghi đơn vị cm thay vì cm²|Nhầm đơn vị m² với m³|Cho hình dài hơn là có diện tích lớn hơn|Đếm cạnh ô thay vì đếm ô|Cộng dài với rộng thay vì nhân|Chỉ cộng hai cạnh của hình chữ nhật)', G, ['S12'], 'Cùng họ chưa hiểu chu vi là độ dài, diện tích là đơn vị vuông.'),
 (r'Nhầm thể tích với diện tích', G, ['S28'], 'Nguồn ghi nhận học sinh lẫn thể tích với dung tích và đơn vị đo.'),
 (r'Nhầm bán kính với đường kính', C, ['S03'], 'Nhầm đường kính với bán kính (học sinh lớp 6).'),
 (r'Mở compa bằng đường kính', G, ['S03'], 'Cùng họ nhầm đường kính với bán kính.'),
 # hình học
 (r'Không nhận ra hình vuông khi xoay nghiêng', C, ['S09'], 'Không nhận hình vuông đặt nghiêng do phụ thuộc hình mẫu.'),
 (r'(Không nhận hình khi xoay nghiêng|Nhận hình theo dáng nghiêng|Không nhận hình thang khi xoay nghiêng|Nhận dạng hình theo dáng thay vì)', C, ['S09'], 'Nhận dạng hình theo dáng và hướng đặt thay vì đặc điểm.'),
 (r'(Không nhận góc vuông khi xoay nghiêng|Nhận dạng hình theo màu hoặc cỡ)', G, ['S09'], 'Cùng họ phụ thuộc hình mẫu và hướng đặt.'),
 (r'(Không coi hình vuông, hình chữ nhật là tứ giác|Không coi hình chữ nhật là hình bình hành|Không coi hình vuông là hình thoi|Gọi hình chữ nhật là hình vuông)', G, ['S09'], 'Cùng họ không thấy hình đặc biệt vẫn thuộc họ hình rộng hơn.'),
 (r'(Cho góc to hơn khi hai cạnh dài hơn|Cho góc có cạnh dài hơn là góc lớn hơn|Cho số đo góc phụ thuộc độ dài cạnh)', C, ['S18', 'S17'], 'Cho rằng cạnh dài hơn hoặc khoảng trống rộng hơn thì góc lớn hơn.'),
 (r'Không coi góc bẹt là một góc', G, ['S16'], 'Cùng họ quan niệm góc là "góc nhọn" hay "chỗ hai đường gặp nhau".'),
 (r'(Đọc nhầm vòng số|Không đặt tâm thước trùng đỉnh góc)', C, ['S18'], 'Đặt thước đo góc lệch đỉnh hoặc đọc nhầm thang số.'),
 (r'(Đặt êke lệch|Đặt êke không trùng)', G, ['S18', 'S16'], 'Cùng họ đặt dụng cụ lệch đỉnh, lệch cạnh.'),
 (r'(Cho hai đoạn ngắn không cắt nhau là song song|Vẽ bằng mắt, không dùng êke)', G, ['S27'], 'Trẻ nhận nhầm cặp đường không song song và vẽ lệch vẫn cho là song song.'),
 (r'(Cho hai đường cắt nhau là vuông góc|Không nhận khi hình xoay nghiêng)', G, ['S27', 'S09'], 'Cùng họ khó nhận quan hệ đường thẳng khi đặt xiên.'),
 # thống kê, xác suất
 (r'Nhận xét không dựa vào số liệu', C, ['S21'], 'Rút kết luận theo kinh nghiệm riêng thay vì số liệu.'),
 (r'Kết luận quy luật từ một', G, ['S21'], 'Cùng họ kết luận không dựa đủ số liệu.'),
 (r'kết quả vừa ra sẽ không ra lần sau', C, ['S14'], 'Ngộ nhận con bạc (hiệu ứng gần âm).'),
 (r'(Nhầm "có thể" với "chắc chắn"|Cho sự việc hiếm là "không thể")', G, ['S14'], 'Cùng họ ngộ nhận trực giác về khả năng xảy ra.'),
 (r'Không coi 0 là số chẵn', C, ['S19'], 'Khoảng một nửa học sinh lớp 2–6 không xác định 0 là số chẵn.'),
]

DE_XUAT = [
 dict(kc='TH_05_SO_PS_ONTAP_QUYDONG_SS', loi='Cho rằng giữa hai phân số cùng mẫu liền nhau (2/5 và 4/5) chỉ có một phân số', nguon=['S01']),
 dict(kc='TH_04_SO_PS_CHIA', loi='Chia phân số bằng cách chia riêng tử cho tử, mẫu cho mẫu', nguon=['S01']),
 dict(kc='TH_04_SO_PS_TINHCHAT', loi='Cho rằng hai phân số bằng nhau thì phải cùng mẫu số', nguon=['S11']),
 dict(kc='TH_01_HH_DL_DODAI_THUOC_CM', loi='Vật không đặt ở vạch 0 nhưng chỉ đọc số ở đầu cuối của vật', nguon=['S08']),
 dict(kc='TH_01_SO_DEMVIET_20', loi='Bỏ số khi đọc dãy số (hay bỏ 13, 15)', nguon=['S26']),
 dict(kc='TH_03_SO_BTSO_KHAINIEM', loi='Hiểu dấu bằng là "ra kết quả", điền sai bài dạng 3 + 4 = □ + 5', nguon=['S13']),
 dict(kc='TH_05_SO_TS_PHANTRAM_KHAINIEM', loi='Gắn dấu % vào kết quả như một đơn vị (viết 0,505% thay cho 50,5%)', nguon=['S03']),
 dict(kc='TH_05_SO_TS_PHANTRAM_KHAINIEM', loi='Nhầm bài tìm phần trăm của một số với bài tìm một số khi biết phần trăm của nó', nguon=['S03']),
 dict(kc='TH_05_HH_DL_TV_CM3_DM3_M3', loi='Không nối 1 ml với 1 cm³; cho rằng đơn vị khối chỉ đo được khi xếp vừa khít khối lập phương', nguon=['S28']),
 dict(kc='TH_03_TK_XS_XS_TUNGTHINGHIEM', loi='Cho rằng dãy kết quả "trông ngẫu nhiên" dễ xảy ra hơn dãy đều đặn', nguon=['S14']),
 dict(kc='TH_03_HH_DL_DOCGIO_PHUT', loi='Lúng túng vì 0 phút và 60 phút cùng một vị trí kim phút', nguon=['S29']),
 dict(kc='TH_04_HH_DL_DOIDONVI_TG_L4', loi='Viết giờ theo cách 12 giờ khi đề yêu cầu cách 24 giờ (giờ chiều)', nguon=['S20']),
 dict(kc='TH_04_HH_DL_SONGSONG', loi='Nhận nhầm hai đường xiên gần song song là song song', nguon=['S27']),
]

def main():
    raw = open(SRC, 'rb').read()
    g = json.loads(raw)
    rules = [(re.compile(p), st, src, cc) for p, st, src, cc in RULES]
    used_rule = [0] * len(rules)
    rows = []
    for kc, v in g.items():
        m = kc.split('_')
        mach = {'SO': 'Số và phép tính', 'HH': 'Hình học và đo lường', 'TK': 'Thống kê và xác suất'}[m[2]]
        for i, loi in enumerate(v['loi'], 1):
            st, src, cc = 'chua_co_nguon', [], ''
            for k, (rx, s, ss, c) in enumerate(rules):
                if rx.search(loi):
                    st, src, cc = s, ss, c; used_rule[k] += 1; break
            rows.append(dict(id=f'{kc}#L{i}', kc=kc, lop=v['lop'], mach=mach, ma_loi=f'L{i}', loi=loi,
                             trang_thai=st, nguon=src, can_cu=cc,
                             nguon_viet_nam=any(s in ('S01', 'S02', 'S03') for s in src)))
    unused = [RULES[k][0] for k, n in enumerate(used_rule) if n == 0]
    dx = []
    for d in DE_XUAT:
        assert d['kc'] in g, d['kc']
        dx.append(dict(d, ly_do='Nguồn mô tả lỗi này nhưng danh mục chưa có; chờ giáo viên quyết định có thêm hay không.'))
    sot = dict(
        _meta=dict(mo_ta='Nguồn bằng chứng cho lỗi hay gặp của 283 KC Toán lớp 1–5 (nhánh A, chuẩn bị Mốc 3).',
                   dau_vao=SRC, sha256_dau_vao=hashlib.sha256(raw).hexdigest(),
                   ngay=datetime.date(2026, 12, 4).isoformat(),
                   phuong_phap='Cào (WebSearch/WebFetch, khoảng 40 lượt tìm) → đọc trực tiếp từng nguồn → tóm tắt bằng lời mình → gom lỗi theo họ → khớp từng lỗi bằng luật trong build.py → kiểm độc lập bằng check.py.',
                   trang_thai_dinh_nghia=dict(co_nguon='Ít nhất một nguồn mô tả đúng lỗi này.',
                                              nguon_gan='Nguồn mô tả lỗi cùng họ, chưa đúng hẳn lỗi này.',
                                              chua_co_nguon='Chưa tìm được nguồn; để trống, không suy diễn.'),
                   luu_y='Lỗi chưa có nguồn không có nghĩa là lỗi sai; đó là chỗ giáo viên cần dựa vào kinh nghiệm lớp học. Tóm tắt nguồn là lời của người tổng hợp, không chép nguyên văn.',
                   luat_khong_dung=unused),
        nguon=NGUON, loi=rows, de_xuat_them=dx)
    json.dump(sot, open(OUT + 'loi_hay_gap_nguon.json', 'w'), ensure_ascii=False, indent=1)
    print('rows', len(rows), 'unused rules', unused)

if __name__ == '__main__':
    main()
