# KHTN 8 (KNTT) - Bai 35
from khtn8_lib import *
def bt():
    g = ""
    for s, x in ((1, 120), (-1, 240)):
        g += f'<path d="M{x} 40c{-38*s} 0 {-46*s} 92 {-2*s} 92c{16*s} 0 {14*s} -24 {2*s} -44c{14*s} -16 {12*s} -48 0 -48Z" fill="#b91c1c" stroke="#7f1d1d" stroke-width="2"/>' + duong(f"M{x+4*s} 90C{x+24*s} 120 {x+26*s} 170 {180-16*s} 196", "#d97706", 5)
    g += f'<path d="M150 200h60c16 42 -14 56 -30 56s-46 -14 -30 -56Z" fill="#fde68a" stroke="#b45309" stroke-width="2"/>' + duong("M180 256V282", "#d97706", 7)
    for x, y, x2, y2, t, a in ((40, 60, 88, 75, "(1)", "end"), (320, 150, 212, 155, "(2)", "start"), (320, 230, 212, 232, "(3)", "start"), (320, 275, 186, 272, "(4)", "start")): g += duong(f"M{x} {y}L{x2} {y2}", w=1) + chu(x + (-4 if a == "end" else 4), y + 5, t, a=a)
    return svg(360, 295, g)
META, KEY, PHIEU, BAI_TAP = doc(35, r"""
TEN Hệ bài tiết ở người | 🚰
IC 🫘 | Cấu tạo | Thận, ống dẫn nước tiểu, bóng đái, ống đái
IC 🔬 | Chức năng | Lọc máu, tạo và thải nước tiểu
IC 🩺 | Bệnh và phòng bệnh | Sỏi thận, viêm cầu thận, suy thận
IC 🏥 | Ghép thận, chạy thận | Thành tựu của y học
PHAN I. Hình thành kiến thức
@ bt | Hoạt động 1. Bài tiết là gì?
de: Ghép cơ quan với sản phẩm bài tiết chính.
= Phổi => Khí carbon dioxide, hơi nước
= Da => Mồ hôi
= Thận => Nước tiểu
ghi: Ghi nhớ: bài tiết là quá trình cơ thể lọc và thải ra môi trường các chất cặn bã do trao đổi chất tạo ra, các chất dư thừa, chất độc. Phân không phải sản phẩm của bài tiết mà là phần thức ăn không tiêu hóa được.
@ ct | Hoạt động 2. Cấu tạo hệ bài tiết nước tiểu
de: Ghép số trên hình với tên cơ quan.{{h}}
= (1) => Thận
= (2) => Ống dẫn nước tiểu
= (3) => Bóng đái
= (4) => Ống đái
@ th | Hoạt động 3. Cấu tạo của thận
de: Chọn cụm từ thích hợp.
a) Mỗi người thường có [[hai|một|bốn]] quả thận hình hạt đậu nằm ở hai bên cột sống, phía sau khoang [[bụng|ngực]].
b) Mỗi quả thận gồm phần vỏ, phần tuỷ và [[bể thận|tâm thất|phế nang]].
c) Đơn vị chức năng của thận là [[nephron|neuron|phế nang]], mỗi quả thận có khoảng [[1 triệu|1 nghìn|100]] đơn vị.
d) Mỗi đơn vị gồm [[cầu thận và ống thận|tim và mạch|sợi trục và sợi nhánh]].
@ nt | Hoạt động 4. Tạo nước tiểu
de: Chọn cụm từ thích hợp.
a) Ở cầu thận, máu được [[lọc|đông lại|làm ấm]] tạo thành nước tiểu đầu. Tế bào máu và protein kích thước lớn [[được giữ lại trong máu|đi vào nước tiểu]].
b) Ở ống thận, nước và các chất cần thiết như glucose, amino acid được [[hấp thụ lại|thải hết ra ngoài]] vào máu, chất thải được [[tiết thêm|giữ lại trong máu]].
c) Nước tiểu chính thức đổ vào bể thận, theo ống dẫn nước tiểu xuống [[bóng đái|dạ dày|ruột già]] rồi thải ra ngoài qua ống đái.
d) Mỗi ngày tạo khoảng 170–180 lít nước tiểu đầu nhưng chỉ thải khoảng [[1,5|15|150]] lít nước tiểu.
PHAN II. Luyện tập
@ b1 | Bài 1. Bệnh về hệ bài tiết
de: Ghép đặc điểm với tên bệnh.
= Muối khoáng kết tinh trong đường dẫn nước tiểu, gây đau dữ dội => Sỏi thận
= Cầu thận bị viêm, lọc máu kém, có thể phù, nước tiểu có máu => Viêm cầu thận
= Chức năng thận suy giảm, chất độc tích tụ trong máu => Suy thận
= Vi khuẩn xâm nhập, tiểu buốt, tiểu rắt => Viêm đường tiết niệu
@ b2 | Bài 2. Nên hay không nên?
de: Xét các thói quen đối với sức khỏe của thận.
= Uống đủ nước mỗi ngày => Nên
= Nhịn tiểu lâu => Không nên
= Ăn quá mặn => Không nên
= Giữ vệ sinh cơ thể sạch sẽ => Nên
= Tự ý uống thuốc giảm đau kéo dài => Không nên
= Khám sức khỏe định kì => Nên
@ b3 | Bài 3. Vì sao không nên nhịn tiểu?
de: Nhiều bạn nhịn tiểu cả buổi học. Hãy giải thích tác hại của việc này.
mau: Nước tiểu ứ lâu trong bóng đái tạo điều kiện cho vi khuẩn phát triển, gây viêm đường tiết niệu. Muối khoáng dễ lắng đọng tạo thành sỏi. Bóng đái bị căng lâu ngày co bóp kém đi.
PHAN III. Vận dụng
@ vd | Bài 4. Ghép thận và chạy thận nhân tạo
de: Một người bị suy thận nặng có thể chạy thận nhân tạo hoặc ghép thận. So sánh ngắn gọn hai cách và cho biết vì sao người hiến một quả thận vẫn sống khỏe mạnh.
mau: Chạy thận nhân tạo: dùng máy lọc máu, khoảng 3 lần mỗi tuần, mỗi lần vài giờ, phải làm suốt đời hoặc đến khi được ghép.
mau: Ghép thận: lấy thận khỏe của người hiến ghép cho người bệnh, sau đó sinh hoạt gần như bình thường nhưng phải uống thuốc chống thải ghép lâu dài.
mau: Người hiến còn một quả thận khỏe, quả thận này tăng hoạt động để bù lại nên vẫn lọc đủ máu cho cơ thể.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Bài tiết là quá trình cơ thể
+ thải chất cặn bã, chất dư thừa, chất độc ra môi trường
- lấy chất dinh dưỡng từ thức ăn
- lấy oxygen từ không khí
- vận chuyển chất dinh dưỡng
> Nhờ bài tiết, môi trường trong cơ thể được giữ ổn định.
? Cơ quan nào <b>không</b> tham gia bài tiết?
+ Xương
- Da
- Phổi
- Thận
> Da thải mồ hôi, phổi thải CO₂ và hơi nước, thận thải nước tiểu.
? Hệ bài tiết nước tiểu gồm
+ thận, ống dẫn nước tiểu, bóng đái, ống đái
- thận, dạ dày, ruột già, hậu môn
- gan, thận, tụy, bóng đái
- thận, tim, phổi, da
> Bốn bộ phận này tạo thành, dẫn, chứa và thải nước tiểu.
? Đơn vị chức năng của thận là
+ nephron
- neuron
- phế nang
- lông ruột
> Mỗi nephron gồm cầu thận và ống thận, thực hiện lọc máu tạo nước tiểu.
? Nơi chứa nước tiểu trước khi thải ra ngoài là
+ bóng đái
- bể thận
- cầu thận
- ống đái
> Khi lượng nước tiểu trong bóng đái khoảng 200 ml, ta có cảm giác buồn tiểu.
? Nước tiểu đầu được tạo ra ở
+ cầu thận
- ống thận
- bể thận
- bóng đái
> Máu chảy qua cầu thận được lọc thành nước tiểu đầu.
? Chất nào bình thường <b>không</b> có trong nước tiểu đầu?
+ Hồng cầu
- Nước
- Glucose
- Muối khoáng
> Hồng cầu có kích thước lớn, không lọt qua thành mao mạch cầu thận.
? Ở ống thận xảy ra quá trình
+ hấp thụ lại chất cần thiết và tiết thêm chất thải
- lọc máu lần đầu
- trao đổi khí
- tiêu hóa protein
> Nhờ hấp thụ lại, cơ thể không mất nước và chất dinh dưỡng.
? Nước tiểu đổ vào bóng đái nhờ
+ ống dẫn nước tiểu
- ống đái
- động mạch thận
- tĩnh mạch thận
> Có hai ống dẫn nước tiểu nối từ hai bể thận xuống bóng đái.
? Trời nóng, ra nhiều mồ hôi thì lượng nước tiểu thường
+ ít hơn
- nhiều hơn
- không đổi
- bằng 0
> Cơ thể mất nhiều nước qua mồ hôi nên thận hấp thụ lại nhiều nước hơn.
? Sỏi thận hình thành do
+ các chất khoáng và một số chất khác kết tinh trong đường nước tiểu
- nuốt phải sạn trong cơm
- thiếu vitamin C
- vi khuẩn lao
> Uống ít nước, ăn mặn làm nồng độ muối trong nước tiểu cao, dễ kết tinh.
? Thói quen tốt cho hệ bài tiết là
+ uống đủ nước, đi tiểu đúng lúc
- ăn mặn cho ngon miệng
- nhịn tiểu khi bận học
- uống nước ngọt thay nước lọc
> Uống đủ nước giúp thải chất độc và hòa tan muối khoáng.
? Người bị suy thận nặng có thể được điều trị bằng
+ chạy thận nhân tạo hoặc ghép thận
- cắt bỏ cả hai thận
- truyền máu hằng ngày
- uống nhiều kháng sinh
> Máy chạy thận lọc máu thay thận; ghép thận thay quả thận hỏng bằng thận khỏe.
? Vị trí của hai quả thận trong cơ thể là
+ sát thành sau khoang bụng, hai bên cột sống
- trong khoang ngực, hai bên tim
- phía trước dạ dày
- trong hộp sọ
> Thận nằm ở vùng thắt lưng, mỗi bên một quả.
? Da bài tiết chất thải qua
+ mồ hôi
- lông và tóc
- lớp mỡ
- nước mắt
> Mồ hôi chứa nước, muối khoáng và một lượng nhỏ urea.
? Xét nghiệm nước tiểu có nhiều glucose, người đó cần kiểm tra bệnh
+ đái tháo đường
- loãng xương
- viêm phổi
- bướu cổ
> Khi đường huyết quá cao, thận không hấp thụ lại hết glucose nên glucose có trong nước tiểu.
T Xét sơ đồ hệ bài tiết nước tiểu.{{h}}
+ Cơ quan (1) lọc máu tạo nước tiểu. | (1) là thận.
- Cơ quan (2) là nơi chứa nước tiểu lâu nhất. | (2) là ống dẫn nước tiểu, nơi chứa là bóng đái (3).
+ Nước tiểu đi theo thứ tự (1), (2), (3), (4). | Thận, ống dẫn nước tiểu, bóng đái, ống đái.
- Cắt bỏ một quả thận thì người đó chắc chắn không sống được. | Quả thận còn lại có thể làm việc bù.
T Xét quá trình tạo nước tiểu.
+ Nước tiểu đầu có glucose và amino acid. | Các chất này nhỏ nên lọt qua cầu thận, sau đó được hấp thụ lại ở ống thận.
- Nước tiểu đầu và nước tiểu chính thức giống hệt nhau. | Nước tiểu chính thức đậm đặc chất thải hơn, gần như không còn glucose.
+ Phần lớn nước trong nước tiểu đầu được hấp thụ lại. | Từ khoảng 180 lít chỉ còn khoảng 1,5 lít.
- Thận chỉ lọc máu khi ta uống nước. | Thận lọc máu liên tục ngày đêm.
T Xét việc phòng bệnh thận.
+ Nên hạn chế đồ hộp, mì gói vì nhiều muối. | Ăn mặn làm thận làm việc nhiều và tăng huyết áp.
- Uống càng nhiều nước một lúc càng tốt. | Cần uống đủ, chia đều trong ngày. Uống quá nhiều một lúc gây hại.
+ Huyết áp cao lâu ngày có thể làm hỏng thận. | Mạch máu ở cầu thận bị tổn thương.
- Thuốc nam thì uống bao nhiêu cũng an toàn cho thận. | Một số loại có thể gây hại thận, cần theo hướng dẫn của thầy thuốc.
E Trình bày vai trò của hệ bài tiết đối với cơ thể.
> Lọc và thải chất cặn bã, chất độc, chất dư thừa ra khỏi cơ thể.
> Giữ ổn định lượng nước, muối khoáng và các thành phần của máu, giúp cơ thể hoạt động bình thường.
E Mô tả đường đi của nước tiểu từ khi hình thành tới khi ra ngoài.
> Nước tiểu tạo ra ở các nephron trong thận, đổ vào bể thận, theo ống dẫn nước tiểu xuống bóng đái. Khi bóng đái đầy, nước tiểu được thải ra ngoài qua ống đái.
E Nêu bốn biện pháp bảo vệ hệ bài tiết và cơ sở khoa học của từng biện pháp.
> Uống đủ nước: giúp lọc máu thuận lợi, muối khoáng không kết tinh thành sỏi.
> Không ăn quá mặn, quá nhiều chất đạm: giảm gánh nặng cho thận.
> Đi tiểu đúng lúc: tránh vi khuẩn phát triển, tránh tạo sỏi.
> Giữ vệ sinh cơ quan bài tiết nước tiểu: ngăn vi khuẩn gây bệnh xâm nhập.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Mỗi ngày thận tạo 180 lít nước tiểu đầu và thải 1,5 lít nước tiểu. Lượng nước được hấp thụ lại khoảng
+ 178,5 lít
- 181,5 lít
- 120 lít
- 1,5 lít
> 180 − 1,5 = 178,5 (lít), tức là hơn 99%.
? So sánh nồng độ các chất trong máu và trong nước tiểu (g/100 ml): glucose 0,1 và 0; urea 0,03 và 2,0. Kết luận đúng là
+ glucose được hấp thụ lại hết, urea được thải ra ngoài
- glucose được thải hết, urea được giữ lại
- cả hai chất đều được giữ lại
- cả hai chất đều được thải hết
> Nước tiểu không có glucose, còn nồng độ urea cao hơn trong máu rất nhiều.
? Nồng độ urea trong nước tiểu 2,0 g/100 ml, trong máu 0,03 g/100 ml. Urea trong nước tiểu đậm đặc hơn khoảng
+ 67 lần
- 6 lần
- 2 lần
- 670 lần
> 2,0 : 0,03 ≈ 67 (lần).
? Uống nhiều nước thì nước tiểu có màu nhạt vì
+ nước tiểu loãng hơn
- thận ngừng lọc máu
- có nhiều glucose
- có nhiều hồng cầu
> Thận thải bớt nước thừa nên nồng độ các chất trong nước tiểu giảm.
? Người có protein trong nước tiểu kéo dài có thể bị tổn thương ở
+ cầu thận
- bóng đái
- ống đái
- khí quản
> Bình thường cầu thận giữ protein lại trong máu. Cầu thận bị hỏng thì protein lọt vào nước tiểu.
? Một người chạy thận 3 lần mỗi tuần, mỗi lần 4 giờ. Trong 4 tuần, tổng thời gian chạy thận là
+ 48 giờ
- 12 giờ
- 28 giờ
- 84 giờ
> 3 · 4 · 4 = 48 (giờ).
? Sau khi ăn rất mặn, ta khát nước và ít đi tiểu. Đây là cách cơ thể
+ giữ nước để pha loãng bớt lượng muối trong máu
- thải nhiều nước hơn bình thường
- tăng thêm lượng muối trong máu
- ngừng hoạt động của thận
> Nồng độ muối trong máu tăng, cơ thể cần thêm nước và giữ nước lại.
? Nhận định nào đúng về hiến thận?
+ Người hiến cần khỏe mạnh và phù hợp về miễn dịch với người nhận
- Ai cũng có thể hiến cho bất kì ai
- Người nhận không cần uống thuốc sau khi ghép
- Người hiến sẽ phải chạy thận suốt đời
> Cơ thể người nhận có thể thải loại thận ghép nên cần kiểm tra sự phù hợp và dùng thuốc chống thải ghép.
? Lượng nước cần uống khoảng 40 ml cho mỗi kilôgam cơ thể mỗi ngày. Một bạn nặng 45 kg cần khoảng
+ 1,8 lít
- 18 lít
- 0,85 lít
- 4,5 lít
> 40 · 45 = 1 800 (ml), tức là 1,8 lít (gồm cả nước trong canh, trái cây).
? Vì sao phụ nữ thường dễ bị viêm đường tiết niệu hơn nam giới?
+ Ống đái ngắn nên vi khuẩn dễ xâm nhập vào bóng đái
- Thận của nữ nhỏ hơn
- Nữ không có bóng đái
- Nữ uống nhiều nước hơn
> Ống đái nữ ngắn và gần hậu môn nên cần giữ vệ sinh kĩ.
T Kết quả xét nghiệm nước tiểu: bạn P: bình thường; ông Q: có glucose; bà R: có nhiều hồng cầu và protein.
+ Ông Q cần kiểm tra đường huyết. | Glucose trong nước tiểu là dấu hiệu của đái tháo đường.
+ Bà R có thể bị tổn thương ở thận hoặc đường tiết niệu. | Bình thường nước tiểu không có hồng cầu, protein.
- Bạn P không cần giữ gìn vì thận luôn khỏe. | Thói quen xấu lâu ngày vẫn gây bệnh.
- Chỉ dựa vào một lần xét nghiệm nước tiểu là đủ để tự mua thuốc uống. | Cần bác sĩ khám và làm thêm xét nghiệm.
T Cân bằng nước trong một ngày của một người: lấy vào 2 500 ml (uống 1 500, thức ăn 700, tạo ra khi trao đổi chất 300); thải ra qua mồ hôi và hơi thở 900 ml, phân 100 ml, còn lại qua nước tiểu.
+ Lượng nước tiểu khoảng 1 500 ml. | 2 500 − 900 − 100 = 1 500 (ml).
+ Nước tiểu chiếm 60% lượng nước thải ra. | 1 500 : 2 500 = 0,6.
- Nếu đổ thêm 500 ml mồ hôi mà không uống bù thì lượng nước tiểu tăng. | Lượng nước tiểu giảm để giữ cân bằng nước.
- Cơ thể chỉ mất nước qua nước tiểu. | Còn mất qua mồ hôi, hơi thở, phân.
S Mỗi phút có khoảng 1,2 lít máu chảy qua hai thận. Trong 1 giờ có bao nhiêu lít máu chảy qua thận?
= 72 | lít | 1.2*60
> 1,2 · 60 = 72 (lít).
S Mỗi ngày thận tạo 180 lít nước tiểu đầu từ 3 lít huyết tương. Trung bình toàn bộ huyết tương được lọc bao nhiêu lần mỗi ngày?
= 60 | lần | 180/3
> 180 : 3 = 60 (lần).
E Một bạn uống rất ít nước, hay ăn mì gói và nhịn tiểu, gần đây bị đau vùng thắt lưng. Hãy giải thích nguy cơ và đưa ra lời khuyên.
> Uống ít nước và ăn mặn làm nước tiểu đậm đặc, muối khoáng dễ kết tinh; nhịn tiểu làm nước tiểu ứ đọng. Bạn có nguy cơ bị sỏi thận, viêm đường tiết niệu.
> Lời khuyên: đi khám để siêu âm, xét nghiệm; uống đủ nước, chia đều trong ngày; giảm đồ mặn; đi tiểu khi có nhu cầu; vận động thường xuyên.
E Vì sao nói thận là "nhà máy lọc máu" nhưng không phải là "thùng rác" của cơ thể?
> Thận lọc toàn bộ huyết tương nhiều lần mỗi ngày, giữ lại chất cần thiết (glucose, amino acid, phần lớn nước) và chỉ thải chất thừa, chất độc ra ngoài.
> Thận không chứa chất thải lâu dài. Nếu đưa quá nhiều chất độc (rượu, thuốc không theo đơn, thức ăn quá mặn) vào cơ thể, thận bị tổn thương và khó hồi phục.
E Thiết kế phiếu khảo sát nhanh (4 câu hỏi) về thói quen ảnh hưởng đến thận của các bạn trong lớp.
> Ví dụ: 1. Mỗi ngày em uống khoảng bao nhiêu ly nước? 2. Em có hay nhịn tiểu ở trường không? Vì sao? 3. Mỗi tuần em ăn mì gói, đồ ăn vặt mặn mấy lần? 4. Em có hay uống nước ngọt thay nước lọc không?
> Nên để các mức trả lời rõ ràng (không bao giờ, 1–2 lần, trên 3 lần) để dễ tổng hợp, và không yêu cầu ghi tên.
""", hinh=dict(h=bt()))
