# KHTN 8 (KNTT) - Bai 25
from khtn8_lib import *
from mach import mach
from khtn8_bai24 import machV, dongho
A2 = lambda w=340: mach(tren=[("ampe", 80, "A1"), ("den", 170, "Đ"), ("ampe", 260, "A2")], duoi=[("pin", 110, ""), ("ctdong", 235, "K")], w=w)
META, KEY, PHIEU, BAI_TAP = doc(25, r"""
TEN Thực hành đo cường độ dòng điện và hiệu điện thế | 🔬
IC 🧰 | Chuẩn bị và an toàn | Chọn dụng cụ, chọn thang đo, kiểm tra mạch
IC 📏 | Đo cường độ dòng điện | Dòng điện ở trước và sau bóng đèn
IC 🔋 | Đo hiệu điện thế | Giữa hai cực pin, giữa hai đầu đèn
PHAN I. Chuẩn bị
@ dc | Hoạt động 1. Chọn dụng cụ
de: Ghép mỗi dụng cụ với công dụng của nó trong bài thực hành.
= Pin 3 V => Cung cấp dòng điện cho mạch
= Ampe kế => Đo cường độ dòng điện
= Vôn kế => Đo hiệu điện thế
= Công tắc => Đóng, ngắt mạch điện
= Bóng đèn 3 V => Cho biết trong mạch có dòng điện
@ bt | Hoạt động 2. Các bước tiến hành
de: Chọn việc cần làm theo đúng thứ tự khi đo cường độ dòng điện.
Bước 1: [[Vẽ sơ đồ mạch điện, chọn dụng cụ|Đóng công tắc ngay|Đọc số chỉ]].
Bước 2: [[Kiểm tra kim chỉ số 0, chọn thang đo phù hợp|Ghi kết quả vào bảng|Tháo dỡ mạch điện]].
Bước 3: [[Mắc mạch khi công tắc mở|Mắc mạch khi công tắc đóng|Nối ampe kế vào hai cực pin]].
Bước 4: [[Kiểm tra lại mạch rồi đóng công tắc|Đổi chốt của ampe kế|Cất dụng cụ]].
Bước 5: [[Đọc và ghi số chỉ, rồi mở công tắc|Đóng công tắc suốt tiết học|Lấy tay giữ kim]].
ghi: Lưu ý: chỉ đóng công tắc khi đo, đo xong mở ngay để pin lâu hết và dụng cụ không bị nóng.
PHAN II. Thực hành
@ cd | Hoạt động 3. Dòng điện trước và sau bóng đèn
de: Mắc mạch như hình: ampe kế A1 ở trước đèn, A2 ở sau đèn theo chiều dòng điện. Kết quả ba lần đo của một nhóm như sau.{{a2}}<div class="tkwrap"><table class="tk"><tr><th>Lần đo</th><th>Số chỉ A1 (A)</th><th>Số chỉ A2 (A)</th></tr><tr><td>1</td><td>0,22</td><td>0,22</td></tr><tr><td>2</td><td>0,21</td><td>0,21</td></tr><tr><td>3</td><td>0,23</td><td>0,23</td></tr></table></div>
a) Trong mỗi lần đo, số chỉ của hai ampe kế [[bằng nhau|khác nhau nhiều]].
b) Giá trị trung bình của cường độ dòng điện là (0,22 + 0,21 + 0,23) : 3 = [[0,22|0,66|0,21]] A.
c) Cường độ dòng điện trước và sau bóng đèn [[như nhau|khác nhau]], vậy bóng đèn [[không làm mất|làm mất một phần]] dòng điện.
d) Khi đèn sáng, đèn biến [[điện năng|dòng điện|hiệu điện thế]] thành quang năng và nhiệt năng.
ghi: Ghi nhớ: trong mạch chỉ có một vòng, cường độ dòng điện ở mọi vị trí bằng nhau. "Bóng đèn tiêu thụ dòng điện" là cách nói sai.
@ hd | Hoạt động 4. Đo hiệu điện thế
de: Một nhóm đo hiệu điện thế giữa hai cực của nguồn (2 pin 1,5 V nối tiếp) và giữa hai đầu bóng đèn.{{m2}}
a) Khi công tắc mở, vôn kế nối với hai cực của nguồn chỉ khoảng [[3 V|0 V|1,5 V]].
b) Khi công tắc mở, vôn kế nối với hai đầu đèn chỉ [[0 V|3 V|1,5 V]].
c) Khi công tắc đóng, đèn sáng, vôn kế nối với hai đầu đèn chỉ giá trị [[khác 0|bằng 0]].
d) Muốn biết pin còn mới hay đã cũ, ta đo [[hiệu điện thế giữa hai cực của pin|khối lượng của pin|chiều dài của pin]].
@ kt | Hoạt động 5. Xử lí tình huống
de: Chọn nguyên nhân phù hợp với mỗi hiện tượng.
= Kim ampe kế quay ngược => Mắc nhầm chốt dương và chốt âm
= Kim vượt quá vạch cuối cùng => Chọn thang đo quá nhỏ
= Đóng công tắc mà ampe kế chỉ 0 => Mạch bị hở ở đâu đó
= Kim gần như không lệch dù đèn sáng => Chọn thang đo quá lớn
PHAN III. Báo cáo và vận dụng
@ tl | Bài 1. Trả lời một ý kiến
de: Một bạn cho rằng: "Dòng điện chạy qua bóng đèn bị bóng đèn tiêu thụ nên sau khi ra khỏi đèn sẽ yếu đi." Em hãy nêu một thí nghiệm để kiểm tra ý kiến này và rút ra kết luận.
mau: Mắc hai ampe kế giống nhau vào mạch, một ở trước, một ở sau bóng đèn. Đóng công tắc, đọc số chỉ của hai ampe kế; đo nhiều lần.
mau: Hai số chỉ bằng nhau, chứng tỏ cường độ dòng điện không giảm khi đi qua đèn. Ý kiến của bạn là sai. Đèn chỉ biến đổi điện năng thành quang năng và nhiệt năng.
mau: Nếu chỉ có một ampe kế, ta đo ở trước đèn rồi chuyển ampe kế ra sau đèn và đo lại.
@ bc | Bài 2. Báo cáo của em
de: Nếu lớp em đã thực hành, hãy ghi lại kết quả đo của nhóm em (nguồn điện, số chỉ ampe kế, số chỉ vôn kế) và một điều nhóm em cần rút kinh nghiệm. Nếu chưa thực hành, hãy viết bảng số liệu em dự kiến sẽ ghi.
mau: Kết quả của mỗi nhóm khác nhau. Báo cáo cần có: sơ đồ mạch điện; nguồn điện đã dùng; thang đo của ampe kế, vôn kế; bảng kết quả ít nhất ba lần đo kèm đơn vị; giá trị trung bình; nhận xét.
mau: Ví dụ điều cần rút kinh nghiệm: chưa chỉnh kim về số 0, để công tắc đóng quá lâu, nhìn kim bị lệch góc.
=== cb | Bài tập cơ bản | Cơ bản | 30
? Trước khi mắc mạch điện, công tắc cần ở trạng thái nào?
+ Mở
- Đóng
- Đóng mở liên tục
- Trạng thái nào cũng được
> Công tắc mở thì trong mạch chưa có dòng điện, tránh làm hỏng dụng cụ nếu mắc sai.
? Muốn đo dòng điện qua đèn, sau khi chọn thang đo cần kiểm tra điều gì của ampe kế?
+ Kim chỉ đúng vạch số 0
- Kim chỉ đúng giữa mặt đồng hồ
- Kim chỉ ở vạch cuối cùng
- Mặt đồng hồ phải nằm nghiêng
> Nếu kim lệch khỏi số 0 thì cần chỉnh lại, nếu không kết quả bị sai.
? Trong mạch có pin, công tắc đóng, đèn và hai ampe kế mắc nối tiếp, số chỉ hai ampe kế
+ bằng nhau
- cái gần cực dương lớn hơn
- cái gần cực âm lớn hơn
- luôn bằng 0
> Trong mạch một vòng, cường độ dòng điện như nhau ở mọi vị trí.
? Khi đèn sáng, bóng đèn biến đổi điện năng thành
+ quang năng và nhiệt năng
- hóa năng
- dòng điện
- cơ năng và hóa năng
> Đèn vừa phát sáng vừa nóng lên.
? Vì sao nên đo nhiều lần rồi lấy giá trị trung bình?
+ Để giảm sai số
- Để pin lâu hết
- Để tăng dòng điện
- Để đèn sáng hơn
> Mỗi lần đo có thể lệch một chút, lấy trung bình giúp kết quả đáng tin cậy hơn.
? Ba lần đo được 0,30 A; 0,32 A; 0,31 A. Giá trị trung bình là
+ 0,31 A
- 0,30 A
- 0,93 A
- 0,32 A
> (0,30 + 0,32 + 0,31) : 3 = 0,31 (A).
? Số chỉ của vôn kế nối với hai đầu đèn khi công tắc mở là
+ 0 V
- bằng số vôn của pin
- 1,5 V
- 220 V
> Mạch hở, không có dòng điện qua đèn nên hiệu điện thế giữa hai đầu đèn bằng 0.
? Ampe kế nào phù hợp nhất để đo dòng điện khoảng 0,2 A qua bóng đèn pin?
+ Giới hạn đo 0,5 A; độ chia nhỏ nhất 0,01 A
- Giới hạn đo 0,1 A; độ chia nhỏ nhất 0,01 A
- Giới hạn đo 10 A; độ chia nhỏ nhất 0,5 A
- Giới hạn đo 50 mA; độ chia nhỏ nhất 1 mA
> Giới hạn đo phải lớn hơn 0,2 A và độ chia càng nhỏ càng chính xác. Ampe kế 0,1 A và 50 mA không đủ giới hạn, ampe kế 10 A quá thô.
? Hai pin 1,5 V còn mới nối tiếp với nhau. Vôn kế nào phù hợp để đo hiệu điện thế của bộ pin?
+ Giới hạn đo 5 V
- Giới hạn đo 2 V
- Giới hạn đo 100 mV
- Giới hạn đo 1 V
> Bộ pin có hiệu điện thế 3 V nên cần vôn kế có giới hạn đo lớn hơn 3 V.
? Khi đọc số chỉ trên mặt đồng hồ, mắt cần nhìn
+ vuông góc với mặt đồng hồ
- nghiêng từ bên trái
- nghiêng từ bên phải
- từ dưới lên
> Nhìn vuông góc thì vị trí kim trùng với vạch chia thật, tránh đọc lệch.
? Đo xong cần làm gì ngay?
+ Mở công tắc
- Để nguyên mạch
- Tăng số pin
- Nối tắt hai cực pin
> Mở công tắc để ngắt dòng điện, giữ pin và dụng cụ không bị nóng.
? Viên pin 1,5 V đo được 0,8 V. Kết luận phù hợp là
+ pin đã cũ, sắp hết điện
- pin còn rất mới
- vôn kế đo cường độ dòng điện
- pin có 0,8 A
> Hiệu điện thế thấp hơn nhiều so với 1,5 V nên pin đã yếu.
? Đơn vị của kết quả đo bằng vôn kế là
+ V hoặc mV
- A hoặc mA
- N
- °C
> Vôn kế đo hiệu điện thế, đơn vị vôn hoặc milivôn.
? Đóng công tắc, đèn không sáng và ampe kế chỉ 0. Việc nên làm trước tiên là
+ mở công tắc rồi kiểm tra các chỗ nối
- thay ngay nguồn 12 V
- nối ampe kế vào hai cực pin
- đập nhẹ vào ampe kế
> Mạch có thể bị hở ở chỗ nối, đèn đứt dây tóc hoặc pin hết. Cần kiểm tra lần lượt khi đã ngắt mạch.
T Xét mạch điện có hai ampe kế giống nhau, mắc như hình, công tắc đóng.{{a2}}
+ Hai ampe kế và đèn mắc nối tiếp. | Cả ba nằm trên cùng một vòng.
+ Nếu A1 chỉ 0,25 A thì A2 cũng chỉ 0,25 A. | Cường độ dòng điện như nhau ở mọi vị trí trong mạch một vòng.
- A2 chỉ số nhỏ hơn A1 vì đèn đã tiêu thụ dòng điện. | Đèn không làm mất dòng điện, nó biến đổi điện năng.
- Mở công tắc thì A1 chỉ 0 còn A2 giữ nguyên số chỉ. | Mạch hở thì cả hai ampe kế đều chỉ 0.
T Xét an toàn khi thực hành.
+ Chỉ đóng công tắc sau khi giáo viên kiểm tra mạch. | Tránh mắc sai gây hỏng dụng cụ.
- Có thể dùng điện ở ổ cắm 220 V thay cho pin để đèn sáng hơn. | 220 V gây nguy hiểm đến tính mạng và làm cháy dụng cụ.
+ Không nối tắt hai cực của pin bằng dây dẫn. | Dòng điện rất lớn làm pin và dây nóng mạnh, có thể gây bỏng.
- Nên để mạch kín thật lâu để số chỉ chính xác hơn. | Pin yếu dần và dụng cụ nóng lên, kết quả kém chính xác.
T Xét cách xử lí kết quả đo.
+ Kết quả phải ghi kèm đơn vị. | Số 0,3 không có đơn vị thì không rõ là A hay mA.
+ Các lần đo lệch nhau một chút là bình thường. | Phép đo nào cũng có sai số.
- Lần đo nào khác hai lần kia thì tự sửa cho giống. | Phải ghi trung thực rồi đo lại để tìm nguyên nhân.
- Trung bình của 1,4 V; 1,5 V; 1,6 V là 1,6 V. | (1,4 + 1,5 + 1,6) : 3 = 1,5 (V).
E Nêu các bước đo hiệu điện thế giữa hai đầu một bóng đèn đang sáng.
> Bước 1: chọn vôn kế có giới hạn đo lớn hơn số vôn của nguồn, kiểm tra kim chỉ số 0.
> Bước 2: khi công tắc mở, nối hai chốt của vôn kế với hai đầu đèn, chốt dương về phía cực dương của nguồn.
> Bước 3: kiểm tra mạch, đóng công tắc, đọc và ghi số chỉ kèm đơn vị.
> Bước 4: mở công tắc, lặp lại hai lần nữa rồi tính giá trị trung bình.
E Chỉ có một ampe kế, làm thế nào để so sánh dòng điện ở trước và sau bóng đèn?
> Mắc ampe kế ở trước đèn, đóng công tắc, ghi số chỉ. Mở công tắc, chuyển ampe kế ra sau đèn (giữ nguyên pin, đèn, dây dẫn), đóng công tắc và ghi số chỉ. Hai số chỉ bằng nhau.
=== vd | Bài tập vận dụng | Nâng cao | 30
? Một nhóm đo dòng điện qua đèn được 0,24 A; 0,25 A; 0,42 A; 0,23 A. Việc hợp lí là
+ đo lại vì kết quả 0,42 A khác thường
- lấy 0,42 A làm kết quả vì lớn nhất
- lấy trung bình cả bốn số rồi nộp
- sửa 0,42 A thành 0,24 A
> Có thể nhóm đã đọc hoặc ghi nhầm. Cần đo lại, không tự sửa số liệu.
? Mạch điện nào sau đây đo đúng cường độ dòng điện qua đèn?
+ {{d1}}
- {{d2}}
- {{d3}}
- {{d4}}
> Ampe kế phải nối tiếp với đèn, công tắc đóng. Các sơ đồ còn lại dùng vôn kế, có công tắc mở hoặc không có ampe kế.
? Nối hai bóng đèn giống nhau nối tiếp vào mạch. Ampe kế đặt giữa hai đèn chỉ 0,15 A. Dòng điện qua mỗi đèn là
+ 0,15 A
- 0,075 A
- 0,30 A
- 0 A
> Mạch một vòng có cường độ dòng điện như nhau ở mọi vị trí.
? Đèn sáng yếu dần sau nhiều giờ dùng cùng một bộ pin. Nếu đo thì kết quả nào phù hợp?
+ Cả hiệu điện thế của pin và dòng điện đều giảm
- Hiệu điện thế của pin tăng, dòng điện giảm
- Hiệu điện thế của pin giảm, dòng điện tăng
- Cả hai đều không đổi
> Pin yếu đi, hiệu điện thế giảm nên dòng điện qua đèn giảm.
? Một học sinh nối vôn kế nối tiếp với đèn rồi đóng công tắc. Hiện tượng thường thấy là
+ đèn hầu như không sáng
- đèn sáng mạnh hơn bình thường
- vôn kế cháy ngay
- pin bị nổ
> Vôn kế cản trở dòng điện rất mạnh nên dòng điện trong mạch rất nhỏ, đèn không sáng.
? Vôn kế giới hạn đo 3 V có 30 khoảng chia nhỏ. Kim lệch 14 khoảng thì số chỉ là
+ 1,4 V
- 14 V
- 0,14 V
- 2,8 V
> Mỗi khoảng 3 : 30 = 0,1 (V). Số chỉ là 14 · 0,1 = 1,4 (V).
? Để biết một đoạn mạch đang kín hay hở mà không nhìn thấy đèn, có thể dựa vào
+ số chỉ của ampe kế mắc trong mạch
- số vôn ghi trên vỏ pin
- chiều dài của dây dẫn
- màu của dây dẫn
> Ampe kế chỉ khác 0 thì mạch kín, chỉ 0 thì mạch hở (hoặc nguồn đã hết).
? Nhóm Lan đo được dòng điện qua đèn là 180 mA, nhóm Huy đo được 0,2 A với bộ dụng cụ cùng loại. Hai kết quả
+ chênh nhau 20 mA
- chênh nhau 179,8 A
- bằng nhau
- chênh nhau 2 mA
> 0,2 A = 200 mA. Chênh lệch là 200 − 180 = 20 (mA).
T Nhóm của Sơn đo hiệu điện thế giữa hai cực của nguồn khi công tắc mở được 3,0 V; khi công tắc đóng được 2,8 V, đồng thời ampe kế chỉ 0,2 A.
+ Khi công tắc mở, trong mạch không có dòng điện qua đèn. | Mạch hở nên dòng điện bằng 0.
- Khi công tắc mở, nguồn điện không có hiệu điện thế. | Kết quả đo là 3,0 V.
+ Khi đóng công tắc, hiệu điện thế giữa hai cực của nguồn giảm 0,2 V. | 3,0 − 2,8 = 0,2 (V).
- Dòng điện trong mạch là 200 A. | 0,2 A = 200 mA.
T Bạn Quỳnh thay lần lượt 1, 2, 3 pin (mỗi pin 1,5 V, nối tiếp) cho cùng một đèn loại 6 V và đo được dòng điện 0,10 A; 0,16 A; 0,21 A.
+ Nguồn gồm 3 pin có hiệu điện thế 4,5 V. | 3 · 1,5 = 4,5 (V).
+ Số pin tăng thì dòng điện qua đèn tăng. | Dòng điện tăng từ 0,10 A lên 0,21 A.
- Đèn sáng mạnh nhất khi dùng 1 pin. | Dùng 3 pin thì dòng điện lớn nhất, đèn sáng mạnh nhất.
- Dùng 4 pin thì chắc chắn đèn cháy. | 4 · 1,5 = 6 (V), đúng bằng số vôn ghi trên đèn nên đèn sáng bình thường.
S Ba lần đo hiệu điện thế được 2,9 V; 3,0 V; 2,8 V. Tính giá trị trung bình.
= 2,9 | V | (2.9+3+2.8)/3
> (2,9 + 3,0 + 2,8) : 3 = 2,9 (V).
S Ampe kế có giới hạn đo 0,6 A, chia đều thành 30 khoảng nhỏ. Kim lệch 11 khoảng. Dòng điện đo được là bao nhiêu ampe?
= 0,22 | A | 11*0.6/30
> Mỗi khoảng 0,6 : 30 = 0,02 (A). Số chỉ là 11 · 0,02 = 0,22 (A).
S Trong mạch một vòng có ba bóng đèn nối tiếp, ampe kế đặt ở cực âm của nguồn chỉ 0,12 A. Dòng điện qua đèn thứ hai là bao nhiêu miliampe?
= 120 | mA | 0.12*1000
> Dòng điện ở mọi vị trí bằng nhau và bằng 0,12 A. Đổi đơn vị: 0,12 · 1 000 = 120 (mA).
E Nhóm em mắc mạch gồm pin, công tắc, đèn, ampe kế. Đóng công tắc, đèn không sáng, ampe kế chỉ 0. Em có thêm một vôn kế. Hãy nêu cách tìm chỗ hỏng.
> Đo hiệu điện thế giữa hai cực của pin: nếu rất nhỏ thì pin đã hết, cần thay pin.
> Nếu pin tốt, giữ công tắc đóng rồi nối vôn kế vào hai đầu từng bộ phận: dây dẫn, công tắc, đèn. Bộ phận bị đứt là nơi vôn kế chỉ xấp xỉ số vôn của pin, vì hai đầu chỗ hở nối với hai cực của pin.
> Cuối cùng siết lại chỗ nối hoặc thay bộ phận hỏng rồi thử lại.
E Một bạn ghi báo cáo: "Hiệu điện thế qua đèn là 2,7 A, cường độ dòng điện ở hai đầu đèn là 0,2 V." Hãy chỉ ra các lỗi và viết lại cho đúng.
> Bạn ghi nhầm đơn vị: hiệu điện thế có đơn vị V, cường độ dòng điện có đơn vị A. Cách nói cũng chưa đúng: hiệu điện thế là giữa hai đầu đèn, cường độ là của dòng điện chạy qua đèn.
> Viết lại: Hiệu điện thế giữa hai đầu đèn là 2,7 V, cường độ dòng điện qua đèn là 0,2 A.
E Thiết kế bảng ghi kết quả để khảo sát cường độ dòng điện qua một bóng đèn thay đổi thế nào khi tăng số pin từ 1 đến 3.
> Bảng có các cột: số pin; hiệu điện thế của nguồn (V); cường độ dòng điện lần 1, lần 2, lần 3 (A); giá trị trung bình (A); độ sáng của đèn.
> Bảng có ba hàng ứng với 1 pin (1,5 V), 2 pin (3 V), 3 pin (4,5 V). Giữ nguyên đèn, dây dẫn, ampe kế trong tất cả các lần đo. Dùng đèn có số vôn ít nhất 4,5 V để đèn không cháy.
""", hinh=dict(a2=A2(), m2=machV(1, "den"), d1=mach(tren=[("ampe", 100, ""), ("den", 230, "Đ")], duoi=[("pin", 110, ""), ("ctdong", 235, "K")], w=230),
    d2=mach(tren=[("von", 100, ""), ("den", 230, "Đ")], duoi=[("pin", 110, ""), ("ctdong", 235, "K")], w=230), d3=mach(tren=[("ampe", 100, ""), ("den", 230, "Đ")], duoi=[("pin", 110, ""), ("ctmo", 235, "K")], w=230),
    d4=mach(tren=[("dientro", 100, ""), ("den", 230, "Đ")], duoi=[("pin", 110, ""), ("ctdong", 235, "K")], w=230)))
