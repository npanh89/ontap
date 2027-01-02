# KHTN 8 (KNTT) - Bai 1
from khtn8_lib import *
def _ong(w=360):
    g = f'<g transform="rotate(35 150 110)">' + '<path d="M135 20V175A15 15 0 0 0 165 175V20" fill="#f8fafc" stroke="#0f172a" stroke-width="2.5"/><path d="M136 140V175A14 14 0 0 0 164 175V120Z" fill="#7dd3fc"/>' + hcn(95, 66, 82, 14, "#d6a46a", "#0f172a", 3) + "</g>"
    g += '<path d="M90 222h46l-7-24h-32z" fill="#e0e7ff" stroke="#0f172a" stroke-width="2"/><path d="M113 196C99 183 113 176 113 166C113 176 127 183 113 196Z" fill="#f97316"/>'
    g += chu(215, 105, "kẹp gỗ ở khoảng 1/3", s=13, a="start") + chu(215, 121, "tính từ miệng ống", s=13, a="start") + chu(145, 215, "đèn cồn", s=13, a="start") + chu(215, 60, "miệng ống hướng về", s=13, a="start") + chu(215, 76, "phía không có người", s=13, a="start")
    return svg(370, 235, g, w)
META, KEY, PHIEU, BAI_TAP = doc(1, r"""
TEN Sử dụng một số hóa chất, thiết bị cơ bản trong phòng thí nghiệm | 🧪
IC 🏷️ | Hóa chất | Đọc nhãn, quy tắc lấy và dùng hóa chất an toàn
IC 🧪 | Dụng cụ thủy tinh | Ống nghiệm, cốc, bình tam giác, ống đong, phễu
IC 🔬 | Thiết bị đo | Máy đo pH, huyết áp kế
IC 🔌 | Thiết bị điện | Nguồn điện, biến áp nguồn, ampe kế, vôn kế
PHAN I. Hình thành kiến thức
@ nh | Hoạt động 1. Đọc nhãn hóa chất
de: Trên một lọ hóa chất ghi: “SODIUM HYDROXIDE, NaOH, tinh khiết, khối lượng tịnh 500 g, Mr = 40, nguy hiểm: gây ăn mòn”.
a) Tên hóa chất là [[sodium hydroxide|sodium chloride|calcium hydroxide]], công thức hóa học là [[NaOH|NaCl|KOH]].
b) Khối lượng hóa chất trong lọ lúc chưa mở là [[500|40|540]] g.
c) Kí hiệu cảnh báo cho biết hóa chất này [[gây ăn mòn|dễ cháy|dễ nổ]].
d) Với lọ dung dịch HCl ghi 37%, số 37% là [[nồng độ phần trăm|khối lượng tịnh|hạn sử dụng]].
ghi: Ghi nhớ: không dùng hóa chất không có nhãn hoặc nhãn mờ, mất chữ. Đọc kĩ nhãn trước khi dùng.
@ qt | Hoạt động 2. Nên hay không nên?
de: Xếp mỗi việc làm khi sử dụng hóa chất.
= Dùng thìa xúc hóa chất rắn dạng bột => Nên làm
= Dùng tay lấy hóa chất cho nhanh => Không được làm
= Lấy hóa chất lỏng bằng ống hút nhỏ giọt => Nên làm
= Đổ hóa chất thừa trở lại lọ ban đầu => Không được làm
= Rửa ngay bằng nhiều nước khi hóa chất dính vào da => Nên làm
= Ngửi trực tiếp miệng lọ hóa chất => Không được làm
= Đeo kính, găng tay khi làm với acid đặc => Nên làm
@ dc | Hoạt động 3. Dụng cụ thí nghiệm
de: Ghép dụng cụ với công dụng chính.
= Ống nghiệm => Làm thí nghiệm với lượng nhỏ hóa chất
= Ống đong => Đo thể tích chất lỏng
= Phễu => Rót chất lỏng, lọc
= Đèn cồn => Đun nóng
= Ống hút nhỏ giọt => Lấy từng giọt chất lỏng
= Giá để ống nghiệm => Đặt ống nghiệm thẳng đứng
@ dn | Hoạt động 4. Đun hóa chất trong ống nghiệm
de: Quan sát hình.{{ong}}
a) Kẹp ống nghiệm ở khoảng [[1/3|1/2|sát đáy]] chiều dài ống, tính từ [[miệng|đáy]] ống.
b) Lượng chất lỏng trong ống khi đun không quá [[1/3|đầy ống|3/4]] ống.
c) Hơ nóng [[đều cả ống|chỉ miệng ống]] rồi mới đun tập trung ở chỗ có hóa chất.
d) Hướng miệng ống về phía [[không có người|bạn cùng nhóm|mắt người làm]].
e) Tắt đèn cồn bằng cách [[đậy nắp|thổi|dội nước]].
@ td | Hoạt động 5. Thiết bị đo và thiết bị điện
de: Ghép thiết bị với công dụng.
= Máy đo pH => Đo độ acid, base của dung dịch
= Huyết áp kế => Đo huyết áp
= Ampe kế => Đo cường độ dòng điện
= Vôn kế => Đo hiệu điện thế
= Biến áp nguồn => Đổi 220 V thành điện áp nhỏ an toàn
= Joulemeter => Đo năng lượng điện, công suất
PHAN II. Luyện tập
@ b1 | Bài 1. Xử lí tình huống
de: Chọn cách xử lí đúng.
a) Acid bắn vào tay: [[rửa ngay dưới vòi nước chảy nhiều lần|lau bằng giấy khô rồi làm tiếp]] và báo thầy cô.
b) Cồn đổ ra bàn bị cháy: [[dùng khăn ướt phủ lên|thổi mạnh|đổ thêm cồn]].
c) Ống nghiệm bị vỡ: [[dùng chổi quét, bỏ vào thùng riêng|nhặt bằng tay không]].
d) Muốn nhận biết mùi hóa chất theo yêu cầu của thầy cô: [[dùng tay phẩy nhẹ hơi về phía mũi|kê sát mũi hít sâu]].
@ b2 | Bài 2. Chọn dụng cụ
de: Em cần lấy đúng 25 mL nước, hòa tan 2 g muối, lọc bỏ cặn bẩn. Kể dụng cụ cần dùng và cách đọc thể tích nước trên ống đong.
mau: Dụng cụ: ống đong 50 mL, cốc thủy tinh, đũa thủy tinh, cân, thìa, phễu, giấy lọc, giá đỡ, bình tam giác.
mau: Đặt ống đong thẳng đứng trên mặt bàn, mắt ngang với đáy vòm chất lỏng, đọc vạch trùng với đáy vòm.
PHAN III. Vận dụng
@ vd | Bài 3. Hóa chất trong gia đình
de: Kể ba hóa chất có ở nhà em, thông tin trên nhãn và cách cất giữ an toàn.
mau: Nước tẩy bồn cầu (chứa acid): gây ăn mòn, đeo găng khi dùng, không trộn với nước tẩy quần áo vì sinh khí chlorine độc.
mau: Cồn 90°: dễ cháy, để xa bếp. Thuốc diệt côn trùng: độc, không phun gần thức ăn. Tất cả giữ nguyên nhãn, để nơi cao, có khóa, xa tầm tay trẻ em, không đựng trong chai nước uống.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Việc đầu tiên cần làm trước khi dùng một hóa chất là
+ đọc nhãn để biết tên, tính chất, cảnh báo
- nếm thử một ít để nhận biết
- lắc mạnh lọ hóa chất nhiều lần
- đổ toàn bộ hóa chất ra cốc
> Nhãn cho biết tên, công thức, độ tinh khiết, nồng độ, cảnh báo.
? Gặp lọ hóa chất bị mất nhãn, em nên
+ báo giáo viên và không sử dụng
- ngửi để đoán tên
- dùng thử với lượng nhỏ
- dán nhãn theo phán đoán
> Dùng nhầm hóa chất có thể gây cháy nổ, ngộ độc.
? Lấy hóa chất rắn dạng bột bằng
+ thìa xúc hóa chất
- tay không
- ống hút nhỏ giọt
- phễu
> Ống hút nhỏ giọt dùng cho chất lỏng.
? Hóa chất lấy dư thì
+ không đổ lại lọ, xử lí theo hướng dẫn
- đổ lại vào lọ ban đầu
- đổ xuống bồn rửa ngay
- mang về nhà
> Đổ lại có thể làm bẩn cả lọ hóa chất.
? Khi đun ống nghiệm, kẹp đặt ở
+ khoảng 1/3 ống tính từ miệng
- sát đáy ống
- giữa ống
- khoảng 1/3 ống tính từ đáy
> Xa ngọn lửa và giữ ống chắc chắn.
? Tắt đèn cồn đúng cách là
+ đậy nắp đèn
- dùng miệng thổi
- dội nước
- phẩy tay
> Đậy nắp làm ngọn lửa hết oxygen. Thổi có thể làm lửa bùng vào trong đèn.
? Dụng cụ đo thể tích chất lỏng là
+ ống đong
- ống nghiệm
- bình tam giác
- đèn cồn
> Ống đong có vạch chia thể tích.
? Đọc thể tích trên ống đong, mắt phải đặt
+ ngang đáy vòm chất lỏng
- cao hơn mặt chất lỏng
- thấp hơn mặt chất lỏng
- ở vị trí bất kì
> Đặt mắt lệch gây sai số.
? Thiết bị đo cường độ dòng điện là
+ ampe kế
- vôn kế
- nhiệt kế
- huyết áp kế
> Cường độ dòng điện có đơn vị ampe (A).
? Vôn kế dùng để đo
+ hiệu điện thế
- cường độ dòng điện
- nhiệt độ
- khối lượng
> Đơn vị đo là vôn (V).
? Máy đo pH cho biết
+ dung dịch có tính acid, base hay trung tính
- nhiệt độ sôi của dung dịch
- màu sắc của dung dịch
- khối lượng chất tan
> pH nhỏ hơn 7: acid; bằng 7: trung tính; lớn hơn 7: base.
? Biến áp nguồn dùng để
+ chuyển điện áp 220 V thành điện áp nhỏ
- đo cường độ dòng điện
- tích trữ điện như pin
- biến điện thành nhiệt
> Dùng điện áp nhỏ để học sinh làm thí nghiệm an toàn.
? Khi mắc đèn LED vào mạch, người ta mắc nối tiếp thêm
+ một điện trở
- một vôn kế
- một công tắc hỏng
- một ống đong
> Điện trở giữ cho dòng điện qua LED không quá lớn.
? Hóa chất bị dính vào mắt, việc đầu tiên cần làm là
+ rửa mắt bằng nhiều nước sạch ngay
- dụi mắt thật mạnh
- nhỏ giấm vào mắt
- đợi đến khi hết tiết học
> Rửa liên tục ít nhất 15 phút rồi đi cơ sở y tế.
? Kí hiệu hình ngọn lửa trên nhãn cho biết hóa chất
+ dễ cháy
- gây ăn mòn
- rất độc
- phóng xạ
> Cần để xa nguồn nhiệt.
? Kí hiệu đầu lâu xương chéo cho biết chất
+ rất độc
- dễ cháy
- an toàn
- có thể ăn
> Không để tiếp xúc với da, mắt, không hít.
T Xét cách đun chất lỏng trong ống nghiệm.{{ong}}
+ Cần hơ nóng đều ống trước khi đun. | Tránh ống bị vỡ do giãn nở không đều.
- Để miệng ống hướng về phía mình để dễ quan sát. | Chất lỏng có thể bắn ra gây bỏng.
+ Chất lỏng không nên quá 1/3 ống. | Khi sôi chất lỏng ít bị trào ra.
- Để đáy ống chạm sát vào bấc đèn. | Bấc lạnh hơn, ống dễ nứt, chỗ nóng nhất là khoảng 2/3 ngọn lửa từ dưới lên.
T Xét việc sử dụng hóa chất.
+ Không ăn uống trong phòng thí nghiệm. | Hóa chất có thể lẫn vào thức ăn.
- Được nếm hóa chất nếu biết đó là muối ăn. | Không nếm bất kì hóa chất nào trong phòng thí nghiệm.
+ Nhãn “khối lượng tịnh 500 g” là khối lượng hóa chất, không kể vỏ lọ. | Khối lượng tịnh chỉ tính phần chất bên trong.
- Có thể trộn các hóa chất với nhau để xem có gì xảy ra. | Chỉ làm theo hướng dẫn, trộn tùy ý rất nguy hiểm.
T Xét cách dùng thiết bị điện.
+ Ngắt nguồn trước khi lắp hoặc tháo mạch. | Tránh bị điện giật, hỏng thiết bị.
+ Ampe kế mắc nối tiếp với thiết bị cần đo. | Để dòng điện cần đo đi qua ampe kế.
- Cắm trực tiếp đèn LED 2 V vào ổ điện 220 V. | Đèn cháy và rất nguy hiểm.
- Mắc thẳng ampe kế vào hai cực của nguồn. | Dòng quá lớn làm hỏng ampe kế.
E Nêu những thông tin thường có trên nhãn hóa chất và ý nghĩa.
> Tên, công thức hóa học: biết đó là chất gì. Độ tinh khiết hoặc nồng độ: tính toán khi pha. Khối lượng hoặc thể tích. Khối lượng phân tử. Kí hiệu cảnh báo: biết mức nguy hiểm. Điều kiện bảo quản, hạn dùng, nhà sản xuất.
E Nêu năm quy tắc an toàn khi làm thí nghiệm hóa học.
> Đọc kĩ nhãn; đeo kính, găng, áo choàng khi cần; không nếm, không ngửi trực tiếp; lấy đúng lượng, không đổ hóa chất thừa vào lọ; thu gom chất thải đúng nơi; rửa tay sau khi làm; báo thầy cô khi có sự cố.
E Trình bày cách lấy 5 giọt dung dịch HCl vào ống nghiệm.
> Đọc nhãn lọ. Bóp nhẹ bóp cao su của ống hút nhỏ giọt, nhúng vào dung dịch rồi thả tay từ từ để hút.
> Đưa ống hút lên trên miệng ống nghiệm, không chạm thành ống, bóp nhẹ cho rơi từng giọt, đếm đủ 5 giọt. Đậy lọ, rửa ống hút.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Ống đong có giới hạn đo 100 mL, từ vạch 0 đến 100 có 50 khoảng bằng nhau. Độ chia nhỏ nhất là
+ 2 mL
- 1 mL
- 5 mL
- 0,5 mL
> 100 : 50 = 2 (mL).
? Cần đo 23 mL nước chính xác nhất, nên dùng ống đong
+ 25 mL, độ chia nhỏ nhất 0,5 mL
- 100 mL, độ chia nhỏ nhất 1 mL
- 250 mL, độ chia nhỏ nhất 2 mL
- 20 mL, độ chia nhỏ nhất 0,2 mL
> Ống 25 mL đo được 23 mL trong một lần và có độ chia nhỏ. Ống 20 mL phải đo hai lần.
? Khi pha loãng acid đặc phải
+ rót từ từ acid vào nước và khuấy
- rót nhanh nước vào acid
- rót từ từ nước vào acid
- đun nóng acid rồi thêm nước
> Quá trình tỏa nhiều nhiệt. Rót nước vào acid làm nước sôi, bắn acid ra ngoài.
? Vì sao không dùng ống đong để đun nóng chất lỏng?
+ Thủy tinh dày, dễ nứt và sai lệch vạch chia
- Ống đong quá nhẹ nên dễ bay
- Ống đong hút hết nhiệt của đèn
- Ống đong làm chất lỏng đổi màu
> Dụng cụ đo thể tích không chịu nhiệt tốt.
? Dung dịch nào có thể đựng trong lọ nhựa nhưng không nên đựng trong lọ thủy tinh nút nhám?
+ Dung dịch NaOH đặc
- Nước cất
- Dung dịch muối ăn
- Dung dịch đường
> NaOH ăn mòn thủy tinh, làm nút bị dính chặt.
? Một bạn đo pH ba mẫu: nước chanh 2,4; nước cất 7,0; nước xà phòng 9,8. Mẫu có tính base là
+ nước xà phòng
- nước chanh
- nước cất
- nước chanh và nước cất
> pH lớn hơn 7 là base.
? Để phòng cháy khi dùng đèn cồn, <b>không</b> được
+ mồi lửa từ đèn cồn này sang đèn cồn khác
- châm đèn bằng que đóm
- đặt đèn xa vật dễ cháy
- đậy nắp đèn khi không dùng
> Nghiêng đèn làm cồn đổ ra và bắt cháy.
? Huyết áp kế hiện 118/76 mmHg. Số 118 là
+ huyết áp tối đa
- huyết áp tối thiểu
- nhịp tim
- nhiệt độ cơ thể
> Số lớn là huyết áp tối đa (tâm thu), số nhỏ là huyết áp tối thiểu (tâm trương).
? Pin 1,5 V cần ghép bao nhiêu viên nối tiếp để được nguồn 6 V?
+ 4
- 3
- 5
- 6
> 6 : 1,5 = 4 (viên).
T Nhóm bạn An làm thí nghiệm: An cúi sát miệng cốc để ngửi, Bình đeo kính bảo hộ, Chi đổ acid thừa vào lại lọ, Dũng lau bàn và rửa tay sau khi làm.
- An làm đúng. | Hơi hóa chất có thể gây hại đường hô hấp.
+ Bình làm đúng. | Kính bảo vệ mắt.
- Chi tiết kiệm nên làm đúng. | Có thể làm hỏng cả lọ acid.
+ Dũng làm đúng. | Giữ vệ sinh, an toàn.
T Xét lọ ghi: “Ethanol C₂H₅OH 96°, 500 mL, hình ngọn lửa”.
+ Chất này dễ cháy. | Có kí hiệu ngọn lửa.
+ Thể tích chất lỏng trong lọ mới là 500 mL. | Ghi trên nhãn.
- Có thể đặt lọ cạnh bếp đang đun. | Phải để xa nguồn nhiệt.
- Khi cồn cháy trên bàn nên hắt thật nhiều cồn vào. | Cần phủ khăn ướt hoặc cát để dập lửa.
S Một lọ chứa 250 mL dung dịch. Mỗi nhóm cần 15 mL, lớp có 8 nhóm. Sau tiết học còn lại bao nhiêu mililít?
= 130 | mL | 250-15*8
> 250 − 15 · 8 = 130 (mL).
S Thả một viên đá vào ống đong chứa 40 mL nước, mực nước dâng đến 52 mL. Thể tích viên đá là bao nhiêu cm³?
= 12 | cm³ | 52-40
> 52 − 40 = 12 (mL) = 12 (cm³).
E Một bạn đun nước trong ống nghiệm đầy đến miệng, kẹp sát đáy, miệng ống hướng về phía bạn đối diện. Chỉ ra các lỗi và cách sửa.
> Lỗi 1: nước quá đầy, khi sôi trào ra. Chỉ lấy tối đa 1/3 ống.
> Lỗi 2: kẹp sát đáy, kẹp bị cháy và khó giữ. Kẹp ở 1/3 ống từ miệng.
> Lỗi 3: miệng ống hướng về người khác, dễ gây bỏng. Hướng về phía không có người, hơ nóng đều trước khi đun tập trung.
E Thiết kế bảng nội quy gồm sáu điều cho phòng thực hành KHTN của trường em.
> 1. Chỉ vào phòng khi có giáo viên. 2. Mặc gọn gàng, buộc tóc, đeo kính, găng khi cần. 3. Không ăn uống, đùa nghịch. 4. Đọc kĩ nhãn, chỉ làm theo hướng dẫn. 5. Báo ngay khi có sự cố. 6. Phân loại chất thải, vệ sinh dụng cụ, rửa tay, kiểm tra điện, nước trước khi về.
E Vì sao không được đựng hóa chất (dầu hỏa, thuốc diệt cỏ) trong chai nước uống cũ? Nếu có người uống nhầm thì làm gì?
> Người khác, nhất là trẻ em, dễ tưởng là nước uống, gây ngộ độc nguy hiểm.
> Gọi ngay 115 hoặc đưa đến cơ sở y tế gần nhất, mang theo chai hóa chất. Không tự ý gây nôn với chất ăn mòn hoặc xăng dầu vì làm bỏng, sặc thêm.
""", hinh=dict(ong=_ong()))
