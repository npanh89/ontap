from thpt import bai
B = bai("sinh11", 11, "Thực hành: Một số thí nghiệm về hệ tuần hoàn", "🐸", """
⏱️ | Nhịp tim | Đếm mạch lúc nghỉ và sau vận động
🩺 | Huyết áp | Đo bằng huyết áp kế điện tử
🐸 | Tim ếch | Tính tự động, thần kinh điều hòa
💉 | Adrenalin | Tác động lên tim tách rời
""", r"""
@@ I. Chuẩn bị
@ Hoạt động 1. Ghép dụng cụ với thí nghiệm
% Đếm nhịp tim | Đo huyết áp | Thí nghiệm trên tim ếch
* Đồng hồ bấm giây :: Đếm nhịp tim
* Huyết áp kế điện tử có bọc hơi :: Đo huyết áp
* Bộ đồ mổ, kim chọc tủy, dung dịch sinh lí, adrenalin :: Thí nghiệm trên tim ếch
! đối xử nhẹ nhàng với ếch, dùng số lượng tối thiểu, thu gom mẫu vật và rửa tay sạch sau khi làm. Chỉ dùng nguồn điện 6 V để kích thích, không dùng điện 220 V.
@@ II. Tiến hành và giải thích
@ Hoạt động 2. Đếm nhịp tim
: a) Đặt ba ngón tay lên [[động mạch quay ở cổ tay|tĩnh mạch ở cổ tay|cơ bắp tay]], đếm số lần mạch đập trong [[1 phút|1 giây|1 giờ]].
: b) Đếm được nhịp tim ở cổ tay vì mỗi lần [[tâm thất co|tâm nhĩ dãn]], máu bị đẩy vào động mạch làm thành mạch [[dãn ra rồi co lại|vỡ ra]].
: c) Sau khi chạy tại chỗ 2 phút, nhịp tim [[tăng|giảm|không đổi]] vì cơ cần nhiều [[O₂ và chất dinh dưỡng|CO₂]] hơn.
@ Hoạt động 3. Đo huyết áp
{{chuoi("Ngồi nghỉ vài phút > Tay duỗi ngang tim, quấn bọc hơi trên khuỷu 1 cm > Bật máy, giữ yên, không nói chuyện > Đọc tâm thu, tâm trương, nhịp tim > Chờ khoảng 3 phút rồi đo lại")}}
: a) Số trên cùng của màn hình thường là huyết áp [[tâm thu|tâm trương]], số ở giữa là huyết áp [[tâm trương|tâm thu]].
: b) Căng thẳng, nói chuyện, vừa vận động làm kết quả thường [[cao hơn|thấp hơn]] lúc nghỉ.
@ Hoạt động 4. Tính tự động của tim ếch
: a) Phải phá tủy sống ếch để ếch [[không cử động, không đau khi mổ|đập tim nhanh hơn|ngừng tuần hoàn]].
: b) Buộc chỉ giữa xoang tĩnh mạch và tim: xoang tĩnh mạch [[vẫn đập bình thường|ngừng đập]], phần tim còn lại [[ngừng hoặc đập chậm hơn|đập nhanh hơn]].
: c) Kết luận: ở ếch, nơi phát nhịp chính của tim nằm ở [[xoang tĩnh mạch|tâm thất|động mạch chủ]].
@ Hoạt động 5. Thần kinh và hormone
% Tim đập chậm lại | Tim đập nhanh, mạnh hơn
* Kích thích dây đối giao cảm đến tim :: Tim đập chậm lại
* Kích thích dây giao cảm đến tim :: Tim đập nhanh, mạnh hơn
* Thay dung dịch sinh lí bằng dung dịch có adrenalin 1/50 000 :: Tim đập nhanh, mạnh hơn
! khi kích thích dây hỗn hợp, tim thường đập chậm lại trước do tác động của dây đối giao cảm, ngừng kích thích thì đập nhanh hơn rồi trở lại bình thường.
: a) Thử adrenalin trên tim tách rời để loại trừ ảnh hưởng của [[thần kinh và các hormone khác trong cơ thể|ánh sáng|thức ăn]].
@@ III. Báo cáo
@ Bài 1. Xử lí số liệu
Nhịp tim của một bạn: lúc nghỉ 72; ngay sau chạy 126; sau nghỉ 5 phút 78 (nhịp/phút, số liệu giả định).
: a) Sau khi chạy, nhịp tim tăng [[54|126|6]] nhịp/phút, tức tăng [[75%|54%|175%]].
: b) Sau 5 phút, nhịp tim [[gần trở lại mức ban đầu|vẫn tăng thêm|bằng 0]].
@w Bài 2. Trả lời câu hỏi
Vì sao nên nghỉ ngơi trước khi đo huyết áp và nên đo nhiều lần?
> Vận động, căng thẳng làm thần kinh giao cảm hoạt động, adrenalin tăng, tim đập nhanh, mạnh, huyết áp tăng nên số đo không phản ánh trạng thái bình thường. Huyết áp dao động và máy có sai số khoảng 5% nên cần đo 2–3 lần cách nhau vài phút rồi lấy trung bình.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Vị trí thường dùng để bắt mạch đếm nhịp tim là
= động mạch quay ở cổ tay
- tĩnh mạch ở mu bàn tay
- mao mạch ở đầu ngón tay
- tĩnh mạch ở chân
> Động mạch nằm nông, dễ cảm nhận nhịp đập.
? Mạch đập ở cổ tay có nhịp bằng nhịp tim vì
= mỗi lần tâm thất co đẩy máu làm động mạch dãn, sóng mạch truyền đến cổ tay
- động mạch tự phát nhịp riêng
- tĩnh mạch co bóp đẩy máu
- máu ở cổ tay chảy ngược về tim
> Mỗi nhịp mạch ứng với một lần tim co.
? Khi đo huyết áp, tay người được đo cần
= duỗi thẳng, đặt ngang mức tim
- giơ cao quá đầu
- nắm chặt và gồng cơ
- buông thõng, lắc nhẹ
> Khác độ cao với tim làm sai số đo.
? Hai trị số huyết áp 120/80 mmHg lần lượt là
= huyết áp tâm thu và huyết áp tâm trương
- huyết áp tâm trương và huyết áp tâm thu
- nhịp tim và huyết áp
- huyết áp động mạch và huyết áp mao mạch
> Tâm thu là trị số lớn.
? Khi người được đo đang nói chuyện, kết quả huyết áp thường
= tăng lên
- giảm về 0
- không hiện số
- luôn chính xác hơn
> Cần giữ yên lặng và thoải mái.
? Muốn đo lại huyết áp nên chờ khoảng
= 3 phút
- 1 giây
- 5 giờ
- 1 ngày
> Để dòng máu ở cánh tay trở lại bình thường.
? Mục đích của việc phá tủy sống ếch trước khi mổ là
= làm mất phản xạ cử động của thân, ếch không giãy
- làm tim ngừng đập
- làm ếch tỉnh táo hơn
- lấy máu làm thí nghiệm
> Tim vẫn đập nhờ tính tự động.
? Dung dịch nhỏ lên tim ếch để tim không bị khô là
= dung dịch sinh lí dùng cho động vật biến nhiệt
- nước vôi trong
- cồn 90°
- dung dịch iodine
> Có nồng độ muối phù hợp với tế bào ếch.
? Sau khi buộc chỉ giữa xoang tĩnh mạch và tim ếch, phần vẫn đập đều như trước là
= xoang tĩnh mạch
- tâm thất
- động mạch chủ
- cả tim ngừng đập
> Đây là nơi phát nhịp chính của tim ếch.
? Kích thích dây thần kinh đối giao cảm làm tim ếch
= đập chậm và yếu
- đập nhanh và mạnh
- không thay đổi
- đổi màu
> Dây giao cảm có tác dụng ngược lại.
? Khi ngâm tim ếch tách rời trong dung dịch có adrenalin, tim
= đập nhanh, mạnh hơn
- đập chậm lại
- ngừng đập ngay
- to gấp đôi
> Adrenalin tác động trực tiếp lên cơ tim và hệ dẫn truyền.
? Người đang nghỉ ngơi bình thường có nhịp tim khoảng
= 60–100 nhịp/phút
- 10–20 nhịp/phút
- 150–200 nhịp/phút
- 300 nhịp/phút
> Trung bình khoảng 75 nhịp/phút.
? Dùng ngón cái để bắt mạch không tốt vì
= ngón cái có mạch đập riêng rõ, dễ đếm nhầm
- ngón cái quá ngắn
- ngón cái không có cảm giác
- ngón cái làm mạch ngừng đập
> Nên dùng ngón trỏ, giữa và áp út.
?ds Xét việc đo huyết áp và nhịp tim.
+ Nên nghỉ vài phút trước khi đo. > Loại ảnh hưởng của vận động.
- Quấn bọc hơi bên ngoài áo khoác dày cho chắc. > Cần xắn tay áo, quấn sát cánh tay.
+ Sau khi chạy, cả nhịp tim và huyết áp tâm thu thường tăng. > Để tăng cung cấp `O2` cho cơ.
- Máy báo "Err" thì vẫn ghi kết quả. > Cần tắt máy và đo lại.
?ds Xét các thí nghiệm trên tim ếch.
+ Tim ếch tách rời vẫn đập chứng tỏ tim có tính tự động. > Không cần tín hiệu từ não.
- Kích thích dây giao cảm làm tim ngừng đập. > Làm tim đập nhanh, mạnh hơn.
+ Cần đếm nhịp tim trước khi tác động để so sánh. > Đây là số liệu đối chứng.
- Có thể thay dung dịch sinh lí bằng nước cất. > Nước cất làm tế bào trương, hỏng.
?tl Nêu cách đếm nhịp tim ở trạng thái nghỉ và sau vận động. Dự đoán kết quả.
> Nghỉ 5 phút, ngồi thoải mái, đặt ba ngón tay (trỏ, giữa, áp út) lên rãnh động mạch quay, đếm số nhịp trong 1 phút. Chạy tại chỗ 2 phút, đếm lại ngay trong 1 phút (hoặc 15 giây nhân 4). Nhịp tim sau vận động tăng rõ, sau đó giảm dần về ban đầu.
?tl Vì sao khi thử tác động của adrenalin phải dùng tim tách rời?
> Trong cơ thể, nhịp tim chịu ảnh hưởng của dây giao cảm, đối giao cảm và các hormone khác. Tim tách rời không còn các tác động đó nên sự thay đổi nhịp tim khi thêm adrenalin chỉ do adrenalin gây ra.
# lt | Luyện tập tổng hợp | Trung bình | 30
? Đếm mạch trong 15 giây được 19 nhịp. Nhịp tim ước tính là
= 76 nhịp/phút
- 19 nhịp/phút
- 57 nhịp/phút
- 95 nhịp/phút
> 19 · 4 = 76.
? Một bạn đo huyết áp ngay sau khi leo cầu thang được 142/88 mmHg, nghỉ 10 phút đo lại 118/76 mmHg. Nhận xét đúng là
= kết quả đầu cao do vận động, kết quả sau phản ánh huyết áp lúc nghỉ
- bạn bị bệnh tăng huyết áp nặng
- máy chắc chắn bị hỏng
- kết quả đầu đáng tin hơn
> Cần đo ở trạng thái nghỉ ngơi.
? Trong thí nghiệm buộc chỉ, xoang tĩnh mạch đập 60 nhịp/phút, tâm thất đập 20 nhịp/phút. Điều này cho thấy
= phần tim dưới nút buộc vẫn có nơi phát nhịp phụ nhưng chậm hơn
- tâm thất là nơi phát nhịp chính
- tim ếch không có tính tự động
- xoang tĩnh mạch ngừng hoạt động
> Hệ dẫn truyền tim có nhiều nơi tự phát nhịp, mạnh nhất là ở xoang.
? Khi ngâm tim ếch ở dung dịch sinh lí 10 °C rồi 25 °C, nhịp tim ở 25 °C cao hơn vì
= nhiệt độ tăng làm phản ứng sinh hóa nhanh hơn
- dung dịch lạnh chứa nhiều adrenalin
- tim hô hấp kị khí ở 25 °C
- tim ếch sợ nóng
> Ếch là động vật biến nhiệt.
? Một số thuốc chữa tăng huyết áp ức chế tác dụng của adrenalin lên tim. Người dùng thuốc này có nhịp tim
= chậm hơn
- nhanh hơn
- bằng 0
- gấp đôi
> Tim đập chậm, yếu hơn, huyết áp giảm.
? Khi hồi hộp trước giờ thi, tim đập nhanh vì
= thần kinh giao cảm hưng phấn, tuyến trên thận tiết adrenalin
- thần kinh đối giao cảm hưng phấn
- máu đặc lại
- phổi ngừng thông khí
> Hít thở sâu, chậm giúp nhịp tim giảm.
? Cách tính nhịp tim đáng tin cậy nhất là
= đo 3 lần ở cùng trạng thái rồi lấy trung bình
- đo một lần rồi làm tròn
- lấy kết quả lớn nhất
- lấy số liệu của bạn khác
> Giảm sai số ngẫu nhiên.
? Sau khi kích thích dây thần kinh hỗn hợp đến tim ếch, nhịp tim: trước 50, trong khi kích thích 32, ngay sau khi ngừng 58 (nhịp/phút). Giải thích phù hợp là
= đối giao cảm tác động nhanh và mạnh trước, tác động giao cảm thể hiện rõ sau đó
- dây giao cảm làm tim đập chậm
- tim bị hỏng do dòng điện
- adrenalin trong cốc tăng lên
> Dây hỗn hợp chứa cả hai loại sợi.
?ds Nhịp tim (nhịp/phút, số liệu giả định) của hai bạn: Nam: nghỉ 64, sau chạy 110, sau 3 phút 68; Tú: nghỉ 82, sau chạy 150, sau 3 phút 112.
+ Nam có thể tập thể thao thường xuyên hơn Tú. > Nhịp nghỉ thấp, hồi phục nhanh.
- Nhịp tim của Tú tăng ít hơn Nam. > Tú tăng 68, Nam tăng 46.
+ Cả hai đều tăng nhịp tim khi vận động. > Đáp ứng nhu cầu `O2`.
- Tú chắc chắn mắc bệnh tim. > Chưa đủ cơ sở, có thể do ít tập luyện.
?ds Nhịp tim ếch tách rời: trong dung dịch sinh lí 48 nhịp/phút; thêm adrenalin 1/100 000: 60; thêm adrenalin 1/50 000: 72 (số liệu giả định).
+ Adrenalin làm tăng nhịp tim. > 48 lên 60, 72.
+ Nồng độ cao hơn (1/50 000) tác động mạnh hơn. > 1/50 000 lớn hơn 1/100 000.
- Kết quả chứng tỏ tim chỉ đập khi có adrenalin. > Trong dung dịch sinh lí tim vẫn đập.
- Số liệu này cho thấy vai trò của dây đối giao cảm. > Tim tách rời không còn dây thần kinh chi phối.
?so Ba lần đo nhịp tim lúc nghỉ: 74, 78, 76 nhịp/phút. Giá trị trung bình là bao nhiêu? | 76 | nhịp/phút
> (74 + 78 + 76) : 3 = 76.
?so Nhịp tim lúc nghỉ 70, sau khi chạy 119 nhịp/phút. Nhịp tim tăng bao nhiêu phần trăm? | 70 | %
> (119 − 70) : 70 · 100% = 70%.
?so Máy đo có sai số khoảng 5%. Nếu máy báo huyết áp tâm thu 120 mmHg thì giá trị thật có thể chênh tối đa bao nhiêu mmHg? | 6 | mmHg
> 120 · 5% = 6 (mmHg).
?tl Trình bày thí nghiệm chứng minh tính tự động của tim ếch và giải thích kết quả.
> Phá tủy sống, ghim ếch nằm ngửa, mổ lộ tim, nhỏ dung dịch sinh lí. Đếm nhịp tim 1 phút. Luồn chỉ, lật tim, buộc chặt giữa xoang tĩnh mạch và tim. Đếm nhịp của xoang và của phần tim còn lại. Kết quả: xoang vẫn đập như cũ, phần còn lại ngừng hoặc đập chậm hơn. Giải thích: nơi phát nhịp chính ở xoang tĩnh mạch, khi bị ngăn cách, xung không truyền xuống; phần dưới chỉ đập nhờ nơi phát nhịp phụ.
?tl Lập bảng kế hoạch khảo sát nhịp tim của nhóm 6 bạn trước và sau khi chống đẩy.
> Cột: họ tên, giới tính, nhịp nghỉ (3 lần, trung bình), nhịp ngay sau chống đẩy 20 lần, nhịp sau 3 phút, phần trăm tăng. Mọi bạn nghỉ 5 phút trước khi đo, chống đẩy cùng số lần, cùng tốc độ, dùng cùng cách đếm. Tính trung bình nhóm, vẽ biểu đồ cột, rút nhận xét về mức tăng và khả năng hồi phục. Bạn có bệnh tim, hen thì không thực hiện phần vận động.
# nc | Bài tập vận dụng | Nâng cao | 20
? Người được ghép tim không còn dây thần kinh nối với tim mới. Khi vận động, nhịp tim của họ vẫn tăng nhưng chậm vì
= adrenalin trong máu tác động lên tim
- tim ghép không có tính tự động
- dây giao cảm truyền xung tức thì
- cơ xương trực tiếp kéo tim
> Cơ chế thể dịch chậm hơn cơ chế thần kinh.
? Một nhóm muốn kiểm tra ảnh hưởng của cà phê đến nhịp tim. Thiết kế tốt nhất là
= đo nhịp tim cùng nhóm người trước và sau khi uống cà phê, có ngày uống nước thường làm đối chứng
- đo một người sau khi uống cà phê
- so sánh người uống cà phê vừa chạy xong với người đang ngủ
- hỏi cảm nhận rồi kết luận
> Có đối chứng và chỉ thay đổi một yếu tố.
?ds Huyết áp tâm thu đo ở cùng một người, tay đặt ngang tim: 120 mmHg; tay giơ cao hơn tim: 105 mmHg; tay thấp hơn tim: 133 mmHg (số liệu giả định).
+ Vị trí tay ảnh hưởng đến kết quả đo. > Do tác dụng của trọng lực lên cột máu.
+ Cần đặt tay ngang tim để có kết quả chuẩn. > Loại trừ ảnh hưởng của độ cao.
- Kết quả ở ba vị trí chứng tỏ tim đập khác nhau. > Tim đập như nhau, khác áp lực cột máu.
- Nên lấy số đo khi giơ tay cao để kết luận bị tụt huyết áp. > Đo sai tư thế không có giá trị kết luận.
?so Lúc nghỉ tim bơm 70 mL mỗi nhịp với 72 nhịp/phút; khi chạy bơm 100 mL mỗi nhịp với 150 nhịp/phút. Lưu lượng tim khi chạy tăng thêm bao nhiêu L/phút? | 9.96 | L/phút
> Nghỉ: 70 · 72 = 5 040 (mL); chạy: 100 · 150 = 15 000 (mL); tăng 9 960 mL = 9,96 (L).
?tl Một bạn cho rằng mổ ếch trong giờ thực hành là không cần thiết vì có thể xem video. Nêu quan điểm của em với hai lí do và đề xuất cách học phù hợp.
> Ví dụ: Video, mô phỏng giúp giảm số động vật bị dùng, quan sát được nhiều lần, an toàn. Thực hành trực tiếp giúp rèn kĩ năng mổ, quan sát, ghi số liệu thật, thấy sự sai khác giữa các mẫu. Cách phù hợp: xem video trước, mỗi lớp chỉ dùng số ếch tối thiểu, làm đúng quy trình để ếch không đau, phân công để ai cũng quan sát; phần còn lại dùng mô phỏng, đo nhịp tim và huyết áp trên người.
?tl Từ các thí nghiệm trong bài, hãy giải thích vì sao khi sơ cứu người ngừng tim cần ép tim ngoài lồng ngực ngay và dùng máy khử rung.
> Não chỉ chịu được thiếu `O2` vài phút; ép tim tạo áp lực đẩy máu từ tim vào động mạch, duy trì tuần hoàn tạm thời. Tim có tính tự động nhờ hệ dẫn truyền; khi loạn nhịp, cơ tim co hỗn loạn không bơm được máu. Máy khử rung phát dòng điện làm đồng loạt các tế bào cơ tim ngừng hoạt động hỗn loạn, để nút xoang nhĩ phát nhịp trở lại. Gọi 115, ép tim 100–120 lần/phút cho đến khi có hỗ trợ.
""")
