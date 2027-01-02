# KHTN 8 (KNTT) - Bai 33
from khtn8_lib import *
def th():
    R, B = "#dc2626", "#2563eb"
    g = hcn(140, 12, 150, 34, "#fef3c7", r=8) + chu(215, 34, "Mao mạch phổi") + hcn(140, 264, 150, 34, "#fef3c7", r=8) + chu(215, 286, "Mao mạch cơ thể")
    for x, t, y, c in ((150, "Tâm nhĩ phải", 110, "#bfdbfe"), (218, "Tâm nhĩ trái", 110, "#fecaca"), (150, "Tâm thất phải", 155, "#93c5fd"), (218, "Tâm thất trái", 155, "#fca5a5")):
        g += hcn(x, y, 64, 42, c) + chu(x + 32, y + 18, t[:7], s=12) + chu(x + 32, y + 33, t[8:], s=12)
    g += duong("M150 176H95V29", B, 3) + ten(95, 29, 138, 29, B, 3) + duong("M290 29H335V131", R, 3) + ten(335, 131, 284, 131, R, 3)
    g += duong("M282 176H375V281", R, 3) + ten(375, 281, 292, 281, R, 3) + duong("M140 281H55V131", B, 3) + ten(55, 131, 148, 131, B, 3)
    return svg(430, 310, g + chu(78, 90, "(1)", B) + chu(352, 80, "(2)", R) + chu(394, 230, "(3)", R) + chu(36, 210, "(4)", B))
META, KEY, PHIEU, BAI_TAP = doc(33, r"""
TEN Máu và hệ tuần hoàn của cơ thể người | 🩸
IC 🩸 | Máu | Huyết tương, hồng cầu, bạch cầu, tiểu cầu
IC 🛡️ | Miễn dịch, vaccine, nhóm máu | Kháng nguyên, kháng thể, hệ ABO
IC 🫀 | Hệ tuần hoàn | Tim, mạch máu, hai vòng tuần hoàn
IC 🩹 | Bệnh và sơ cứu | Huyết áp cao, cầm máu, đo huyết áp
PHAN I. Hình thành kiến thức
@ tp | Hoạt động 1. Các thành phần của máu
de: Ghép đặc điểm, chức năng với thành phần của máu.
= Chất lỏng màu vàng nhạt, chiếm khoảng 55% thể tích máu, vận chuyển các chất => Huyết tương
= Hình đĩa lõm hai mặt, màu đỏ, không có nhân, vận chuyển oxygen => Hồng cầu
= Có nhân, tham gia bảo vệ cơ thể => Bạch cầu
= Mảnh tế bào rất nhỏ, tham gia đông máu => Tiểu cầu
ghi: Ghi nhớ: máu gồm huyết tương (khoảng 55%) và các tế bào máu (khoảng 45%).
@ md | Hoạt động 2. Miễn dịch và vaccine
de: Chọn cụm từ thích hợp.
a) Chất lạ khi vào cơ thể kích thích cơ thể tạo ra đáp ứng miễn dịch gọi là [[kháng nguyên|kháng thể|hormone]].
b) Protein do cơ thể tạo ra để chống lại chất lạ tương ứng gọi là [[kháng thể|kháng nguyên|enzyme]].
c) Tiêm vaccine là đưa vào cơ thể [[mầm bệnh đã chết, làm suy yếu hoặc một phần của mầm bệnh|mầm bệnh còn mạnh|thuốc kháng sinh]].
d) Nhờ đó cơ thể tạo ra kháng thể và các tế bào [[ghi nhớ|hồng cầu|mỡ]], khi gặp lại mầm bệnh sẽ phản ứng nhanh và mạnh hơn.
@ nm | Hoạt động 3. Nhóm máu ABO
de: Dựa vào bảng nhóm máu, chọn đáp án đúng.<div class="tkwrap"><table class="tk"><tr><th>Nhóm máu</th><th>Kháng nguyên trên hồng cầu</th><th>Kháng thể trong huyết tương (anti-A còn kí hiệu α, anti-B là β)</th></tr><tr><td>A</td><td>A</td><td>anti-B</td></tr><tr><td>B</td><td>B</td><td>anti-A</td></tr><tr><td>AB</td><td>A và B</td><td>không có</td></tr><tr><td>O</td><td>không có</td><td>anti-A và anti-B</td></tr></table></div>
a) Truyền hồng cầu nhóm A cho người nhóm B thì kháng thể [[anti-A|anti-B]] của người nhận làm hồng cầu [[kết dính|lớn lên|tan đều]], rất nguy hiểm.
b) Người nhóm [[O|AB|A]] có thể cho hồng cầu cho mọi nhóm vì hồng cầu không có kháng nguyên A, B.
c) Người nhóm [[AB|O|B]] có thể nhận hồng cầu từ mọi nhóm vì huyết tương không có kháng thể anti-A, anti-B.
d) Trước khi truyền máu phải [[xét nghiệm nhóm máu|uống nhiều nước|nhịn thở]].
@ vong | Hoạt động 4. Hai vòng tuần hoàn
de: Trong sơ đồ, màu đỏ là máu giàu oxygen, màu xanh là máu nghèo oxygen.{{th}}
a) Mạch (1) là [[động mạch phổi|tĩnh mạch phổi|động mạch chủ]], mạch (2) là [[tĩnh mạch phổi|động mạch phổi|tĩnh mạch chủ]].
b) Mạch (3) là [[động mạch chủ|tĩnh mạch chủ|động mạch phổi]], mạch (4) là [[tĩnh mạch chủ|động mạch chủ|tĩnh mạch phổi]].
c) Vòng tuần hoàn phổi: tâm thất [[phải|trái]] → mạch (1) → mao mạch phổi → mạch (2) → tâm nhĩ [[trái|phải]].
d) Vòng tuần hoàn cơ thể: tâm thất [[trái|phải]] → mạch (3) → mao mạch cơ thể → mạch (4) → tâm nhĩ [[phải|trái]].
e) Ở mao mạch phổi, máu nhận [[oxygen|carbon dioxide]] và thải [[carbon dioxide|oxygen]].
PHAN II. Luyện tập
@ b1 | Bài 1. Ba loại mạch máu
de: Ghép đặc điểm với loại mạch.
= Dẫn máu từ tim đi, thành dày, đàn hồi, máu chảy mạnh => Động mạch
= Thành chỉ một lớp tế bào, nơi trao đổi chất với tế bào => Mao mạch
= Dẫn máu về tim, thành mỏng hơn, nhiều nơi có van => Tĩnh mạch
@ b2 | Bài 2. Sơ cứu chảy máu
de: Chọn cách xử lí phù hợp.
a) Vết thương nhỏ, máu rỉ chậm: [[rửa sạch, ấn nhẹ rồi băng lại|buộc garo thật chặt|để tự khô, không cần rửa]].
b) Máu đỏ tươi phun thành tia ở cổ tay là chảy máu [[động mạch|tĩnh mạch|mao mạch]]: cần [[ấn chặt vào vết thương hoặc động mạch phía trên, gọi 115|rửa vết thương thật lâu|chờ máu tự đông]].
c) Garo chỉ dùng cho vết thương ở [[tay, chân|cổ, đầu|bụng, ngực]], phải ghi giờ buộc và nới ra định kì theo hướng dẫn y tế.
@ b3 | Bài 3. Đọc kết quả đo huyết áp
de: Ông của Nam đo huyết áp được 150/95 mmHg. Bình thường huyết áp người lớn khoảng 120/80 mmHg, từ 140/90 mmHg trở lên là huyết áp cao. Em hiểu hai con số trên thế nào và sẽ khuyên ông điều gì?
mau: 150 là huyết áp tối đa (khi tim co), 95 là huyết áp tối thiểu (khi tim dãn). Cả hai đều vượt 140/90 mmHg nên ông có dấu hiệu huyết áp cao.
mau: Khuyên ông: nghỉ ngơi, đo lại và đi khám bác sĩ; ăn nhạt, ít mỡ động vật, nhiều rau; không hút thuốc, hạn chế rượu bia; tập nhẹ nhàng đều đặn; uống thuốc đúng đơn, theo dõi huyết áp hằng ngày.
@ b4 | Bài 4. Cách đo huyết áp
de: Chọn cụm từ thích hợp khi thực hành đo huyết áp ở cánh tay bằng huyết áp kế đồng hồ.
a) Người được đo phải [[nghỉ ngơi, ngồi hoặc nằm thoải mái|vừa chạy bộ xong|vừa đi vừa đo]].
b) Quấn bao cao su quanh [[cánh tay|cổ tay áo khoác|cẳng chân]], đặt ống nghe lên động mạch cánh tay.
c) Bơm khí vào bao đến khoảng 160–180 mmHg rồi [[xả từ từ|xả thật nhanh|giữ nguyên]].
d) Khi nghe tiếng đập đầu tiên, đọc được huyết áp [[tối đa|tối thiểu]]; khi tiếng đập mất hẳn, đọc được huyết áp [[tối thiểu|tối đa]].
PHAN III. Vận dụng
@ vd | Bài 5. Hiến máu nhân đạo
de: Vì sao người khỏe mạnh đủ 18 tuổi hiến máu đúng quy định không bị hại sức khỏe? Hiến máu có ý nghĩa gì?
mau: Mỗi lần chỉ hiến một lượng nhỏ (250–450 ml trong tổng số khoảng 4–5 lít). Tuỷ xương liên tục tạo tế bào máu mới nên cơ thể bù lại được. Khoảng cách giữa hai lần hiến máu ít nhất là 12 tuần.
mau: Hiến máu cứu sống người bị tai nạn, người mổ, người mắc bệnh về máu vì hiện chưa có chất nào thay thế được hoàn toàn máu người. Người hiến còn được kiểm tra sức khỏe.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Máu gồm
+ huyết tương và các tế bào máu
- hồng cầu và nước
- bạch cầu và tiểu cầu
- huyết tương và nước mô
> Huyết tương chiếm khoảng 55%, tế bào máu khoảng 45% thể tích máu.
? Tế bào máu nào vận chuyển oxygen?
+ Hồng cầu
- Bạch cầu
- Tiểu cầu
- Cả ba loại
> Hồng cầu chứa huyết sắc tố (hemoglobin) kết hợp được với oxygen.
? Thành phần nào giúp máu đông khi bị đứt tay?
+ Tiểu cầu
- Hồng cầu
- Bạch cầu
- Nước
> Tiểu cầu tham gia tạo cục máu đông bịt vết thương.
? Bạch cầu có chức năng
+ bảo vệ cơ thể chống tác nhân gây bệnh
- vận chuyển oxygen
- làm đông máu
- dự trữ chất béo
> Bạch cầu thực bào vi khuẩn, tạo kháng thể, phá huỷ tế bào nhiễm bệnh.
? Kháng thể là
+ protein do cơ thể tạo ra để chống lại kháng nguyên
- chất lạ xâm nhập vào cơ thể
- một loại vi khuẩn có ích
- chất có trong vaccine
> Mỗi loại kháng thể chỉ gắn với một loại kháng nguyên tương ứng.
? Tiêm vaccine giúp cơ thể
+ chủ động tạo miễn dịch phòng bệnh
- chữa khỏi bệnh ngay lập tức
- tăng số lượng hồng cầu
- hạ huyết áp
> Vaccine dùng để phòng bệnh, tiêm trước khi mắc bệnh.
? Người có nhóm máu nào có thể cho hồng cầu cho mọi người trong hệ ABO?
+ O
- A
- B
- AB
> Hồng cầu nhóm O không có kháng nguyên A và B nên không bị kết dính.
? Người nhóm máu A <b>không</b> nhận được hồng cầu từ nhóm nào?
+ B
- A
- O
- Cả A và O
> Người nhóm A có kháng thể anti-B, làm kết dính hồng cầu nhóm B.
? Tim người có mấy ngăn?
+ 4
- 2
- 3
- 5
> Tim có hai tâm nhĩ ở trên và hai tâm thất ở dưới.
? Ngăn tim có thành cơ dày nhất là
+ tâm thất trái
- tâm thất phải
- tâm nhĩ trái
- tâm nhĩ phải
> Tâm thất trái phải đẩy máu đi khắp cơ thể nên cần lực co mạnh nhất.
? Mạch máu dẫn máu từ tim đến các cơ quan gọi là
+ động mạch
- tĩnh mạch
- mao mạch
- mạch bạch huyết
> Động mạch có thành dày, đàn hồi, chịu được áp lực lớn.
? Trao đổi chất giữa máu và tế bào diễn ra ở
+ mao mạch
- động mạch chủ
- tĩnh mạch chủ
- tâm thất
> Thành mao mạch chỉ có một lớp tế bào, máu chảy chậm nên trao đổi chất thuận lợi.
? Vòng tuần hoàn phổi bắt đầu từ
+ tâm thất phải
- tâm thất trái
- tâm nhĩ phải
- tâm nhĩ trái
> Máu nghèo oxygen từ tâm thất phải theo động mạch phổi lên phổi.
? Các van tim giúp máu
+ chảy theo một chiều
- chảy theo hai chiều
- đông nhanh hơn
- giàu oxygen hơn
> Van đóng lại ngăn máu chảy ngược.
? Máu chảy thành tia, đỏ tươi là dấu hiệu chảy máu ở
+ động mạch
- tĩnh mạch
- mao mạch
- mạch bạch huyết
> Máu trong động mạch có áp lực lớn và giàu oxygen.
? Thói quen nào có hại cho tim mạch?
+ Hút thuốc lá
- Ăn nhiều rau
- Tập thể dục đều đặn
- Ngủ đủ giấc
> Khói thuốc làm hẹp mạch máu, tăng huyết áp và nguy cơ xơ vữa động mạch.
? Một người đột ngột méo miệng, yếu nửa người, nói khó. Việc cần làm ngay là
+ gọi 115, cho nằm nghiêng nơi thoáng, không cho ăn uống
- cho uống nhiều nước và thuốc hạ sốt
- để người đó ngủ rồi theo dõi đến hôm sau
- cạo gió và xoa dầu cho tỉnh lại
> Đây là dấu hiệu của đột quỵ, cần cấp cứu càng sớm càng tốt.
T Xét sơ đồ hai vòng tuần hoàn.{{th}}
+ Máu trong mạch (2) giàu oxygen. | Mạch (2) là tĩnh mạch phổi, đưa máu từ phổi về tim.
- Mọi động mạch đều chứa máu giàu oxygen. | Động mạch phổi, mạch (1), chứa máu nghèo oxygen.
+ Máu ở mạch (4) đổ về tâm nhĩ phải. | Mạch (4) là tĩnh mạch chủ.
- Mạch (3) xuất phát từ tâm thất phải. | Mạch (3) là động mạch chủ, xuất phát từ tâm thất trái.
T Xét nhóm máu và truyền máu.
+ Người nhóm AB có cả kháng nguyên A và B trên hồng cầu. | Vì vậy huyết tương của họ không có anti-A, anti-B.
- Người nhóm O nhận được hồng cầu của mọi nhóm. | Huyết tương nhóm O có anti-A và anti-B nên chỉ nhận hồng cầu nhóm O.
+ Phải thử phản ứng giữa máu cho và máu nhận trước khi truyền. | Để tránh hồng cầu bị kết dính.
- Truyền nhầm nhóm máu chỉ gây ngứa nhẹ. | Hồng cầu kết dính làm tắc mạch, có thể tử vong.
T Xét miễn dịch.
+ Da và niêm mạc là hàng rào đầu tiên ngăn mầm bệnh. | Chúng ngăn vi khuẩn, virus xâm nhập vào bên trong.
+ Người từng mắc thuỷ đậu thường ít khi mắc lại. | Cơ thể có tế bào ghi nhớ và kháng thể.
- Kháng sinh tiêu diệt được virus cúm. | Kháng sinh chỉ có tác dụng với vi khuẩn.
- Vaccine bệnh này phòng được mọi bệnh khác. | Kháng thể đặc hiệu với từng loại mầm bệnh.
E Nêu chức năng của hồng cầu, bạch cầu, tiểu cầu và huyết tương.
> Hồng cầu: vận chuyển oxygen và một phần carbon dioxide. Bạch cầu: bảo vệ cơ thể. Tiểu cầu: tham gia đông máu.
> Huyết tương: duy trì máu ở trạng thái lỏng, vận chuyển chất dinh dưỡng, hormone, chất thải.
E Mô tả đường đi của máu trong vòng tuần hoàn cơ thể.
> Tâm thất trái co đẩy máu giàu oxygen vào động mạch chủ, tới mao mạch ở các cơ quan. Tại đây máu trao oxygen, chất dinh dưỡng cho tế bào và nhận carbon dioxide, chất thải. Máu nghèo oxygen theo tĩnh mạch chủ về tâm nhĩ phải.
E Kể năm biện pháp bảo vệ hệ tuần hoàn.
> Ăn nhạt, ít mỡ động vật, nhiều rau quả; tập thể dục đều đặn; không hút thuốc, không uống rượu bia; giữ tinh thần thoải mái, ngủ đủ; khám sức khỏe, kiểm tra huyết áp định kì.
=== vd | Bài tập vận dụng | Nâng cao | 40
? Xét nghiệm máu của bạn Ngọc: trộn với huyết thanh chứa anti-A thì bị kết dính, với huyết thanh chứa anti-B thì không. Nhóm máu của Ngọc là
+ A
- B
- AB
- O
> Hồng cầu bị anti-A làm kết dính chứng tỏ có kháng nguyên A; không kết dính với anti-B nên không có kháng nguyên B.
? Một người có khoảng 70 ml máu cho mỗi kilôgam cơ thể. Người nặng 50 kg có khoảng
+ 3,5 lít máu
- 35 lít máu
- 0,35 lít máu
- 7 lít máu
> 70 · 50 = 3 500 (ml), tức là 3,5 lít.
? Nhịp tim lúc nghỉ của vận động viên khoảng 50 lần/phút, người thường khoảng 75 lần/phút. Cả hai đều được cung cấp đủ máu vì tim vận động viên
+ bơm được nhiều máu hơn trong mỗi nhịp
- bơm ít máu hơn trong mỗi nhịp
- có nhiều ngăn hơn
- không cần nghỉ
> Cơ tim khỏe, mỗi lần co đẩy được nhiều máu hơn nên không cần đập nhanh.
? Người sống ở vùng núi cao thường có số lượng hồng cầu nhiều hơn vì
+ không khí loãng, ít oxygen nên cần nhiều hồng cầu để vận chuyển
- trời lạnh làm hồng cầu sinh sôi
- ăn nhiều thịt hơn
- áp suất cao ép hồng cầu lại
> Lượng oxygen trong mỗi lần thở ít hơn nên cơ thể tăng số hồng cầu để lấy đủ oxygen.
? Một phiếu xét nghiệm: bạch cầu 16 G/L (bình thường 4–10 G/L), hồng cầu và tiểu cầu bình thường. Điều này gợi ý cơ thể có thể đang
+ bị nhiễm khuẩn
- thiếu máu
- khó đông máu
- thiếu calcium
> Khi có mầm bệnh, số lượng bạch cầu thường tăng lên để chống lại. Cần bác sĩ kết luận.
? Đứng lâu một chỗ dễ bị giãn tĩnh mạch ở chân vì
+ máu khó chảy ngược lên tim, ứ lại ở chân
- máu ở chân biến mất
- động mạch chân bị đứt
- tim ngừng bơm máu xuống chân
> Máu về tim từ chân phải đi ngược trọng lực, cần van tĩnh mạch và sự co của cơ chân hỗ trợ.
? Ngồi máy tính nhiều, ăn mặn, hay căng thẳng làm tăng nguy cơ
+ huyết áp cao
- sâu răng
- cận thị bẩm sinh
- bướu cổ
> Ăn mặn, ít vận động, căng thẳng đều làm tăng huyết áp.
? Hai gia đình A, B có người cần truyền máu gấp. Người nhận nhóm B. Người cho phù hợp là
+ nhóm B hoặc O
- nhóm A hoặc O
- nhóm AB hoặc B
- nhóm A hoặc AB
> Người nhóm B có anti-A nên không nhận được hồng cầu có kháng nguyên A (nhóm A, AB).
? Nếu tim đập 75 lần mỗi phút thì một chu kì tim kéo dài
+ 0,8 giây
- 0,75 giây
- 1,25 giây
- 75 giây
> 60 : 75 = 0,8 (giây). Trong đó tim có thời gian nghỉ nên đập suốt đời mà không mỏi.
? Mỡ bám vào thành động mạch làm lòng mạch hẹp lại gây bệnh
+ xơ vữa động mạch
- thiếu máu do thiếu sắt
- suy thận
- hen suyễn
> Lòng mạch hẹp làm máu khó lưu thông, có thể gây nhồi máu cơ tim, đột quỵ.
T Bạn Hà bị đứt tay do dao, máu chảy đỏ thẫm, chảy chậm và đều.
+ Cần rửa sạch tay trước khi sơ cứu cho bạn. | Tránh nhiễm trùng vết thương, nên đeo găng nếu có.
+ Dùng gạc sạch ấn lên vết thương vài phút để cầm máu. | Tiểu cầu có thời gian tạo cục máu đông.
- Nên đắp thuốc lá hoặc đất lên vết thương. | Dễ gây nhiễm trùng, uốn ván.
- Nếu vết thương sâu và bẩn thì chỉ cần dán băng cá nhân. | Cần tới cơ sở y tế để xử lí và tiêm phòng uốn ván.
T Số liệu nhịp tim của một bạn: lúc nghỉ 72 lần/phút; đi bộ 96 lần/phút; chạy 144 lần/phút; nghỉ 5 phút sau khi chạy 84 lần/phút.
+ Khi chạy, nhịp tim gấp đôi lúc nghỉ. | 144 : 72 = 2.
+ Sau khi nghỉ 5 phút, nhịp tim chưa trở về mức ban đầu. | 84 lớn hơn 72.
- Khi đi bộ, nhịp tim tăng 50% so với lúc nghỉ. | (96 − 72) : 72 ≈ 0,33, tức là tăng khoảng 33%.
- Nhịp tim tăng khi chạy là dấu hiệu của bệnh tim. | Đó là phản ứng bình thường để đưa thêm oxygen tới cơ.
T Trong một trường, tỉ lệ tiêm vaccine sởi năm 2022 là 70% và có 30 ca sởi; năm 2024 tỉ lệ tiêm là 96% và có 2 ca.
+ Số ca sởi giảm 28 ca. | 30 − 2 = 28.
+ Số liệu phù hợp với tác dụng phòng bệnh của vaccine. | Tỉ lệ tiêm tăng thì số ca mắc giảm.
- Khi đã có 96% người tiêm thì vaccine không còn cần nữa. | Ngừng tiêm thì bệnh có thể bùng phát trở lại.
- Vaccine làm cơ thể mắc bệnh sởi nặng hơn. | Vaccine chứa mầm bệnh đã suy yếu, giúp cơ thể tạo miễn dịch.
S Mỗi nhịp tim bơm ra 70 ml máu. Tim đập 75 lần/phút. Mỗi phút tim bơm ra bao nhiêu lít máu?
= 5,25 | lít | 70*75/1000
> 70 · 75 = 5 250 (ml), tức là 5,25 lít.
S Một người có 5 lít máu, huyết tương chiếm 55%. Thể tích huyết tương là bao nhiêu lít?
= 2,75 | lít | 5*0.55
> 5 · 55 : 100 = 2,75 (lít).
E Vì sao máu khi truyền cho bệnh nhân phải được xét nghiệm nhóm máu và sàng lọc mầm bệnh?
> Nếu nhóm máu không phù hợp, kháng thể của người nhận làm kết dính hồng cầu người cho, gây tắc mạch, nguy hiểm tính mạng.
> Máu có thể mang virus viêm gan B, viêm gan C, HIV, kí sinh trùng sốt rét. Sàng lọc để không lây bệnh cho người nhận.
E Giải thích vì sao cấu tạo của hồng cầu phù hợp với chức năng vận chuyển oxygen.
> Hồng cầu hình đĩa lõm hai mặt nên diện tích tiếp xúc lớn, trao đổi khí nhanh. Không có nhân nên chứa được nhiều hemoglobin. Kích thước nhỏ, mềm dẻo nên đi qua được mao mạch rất hẹp. Số lượng rất lớn, khoảng 4–5 triệu trong 1 mm³ máu.
E Bạn Bình nói: "Em khỏe rồi nên không cần tiêm vaccine, khi nào bệnh thì uống kháng sinh." Em hãy chỉ ra chỗ sai.
> Vaccine dùng để phòng bệnh nên phải tiêm khi còn khỏe, cơ thể cần thời gian tạo kháng thể và tế bào ghi nhớ.
> Kháng sinh chỉ diệt vi khuẩn, không có tác dụng với virus (cúm, sởi, thuỷ đậu). Tự ý uống kháng sinh còn làm vi khuẩn kháng thuốc.
""", hinh=dict(th=th()))
