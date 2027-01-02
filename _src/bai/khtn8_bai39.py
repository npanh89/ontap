# KHTN 8 (KNTT) - Bai 39
from khtn8_lib import *
def da():
    g = '<rect x="20" y="40" width="240" height="40" fill="#fcd9bd"/><rect x="20" y="80" width="240" height="90" fill="#f9b89a"/><rect x="20" y="170" width="240" height="50" fill="#fde68a"/>' + duong("M20 40H260M20 80H260M20 170H260", w=1.5)
    g += duong("M90 15C92 60 100 100 96 150", "#78350f", 4) + tron(96, 153, 8, "#92400e") + duong("M180 40C172 60 188 75 180 95V130", "#0369a1", 3) + tron(180, 140, 12, "#7dd3fc", "#0369a1", 2)
    g += duong("M25 185C90 160 130 200 255 160", "#dc2626", 3) + "".join(tron(x, 196, 11, "#fef3c7", "#ca8a04", 1) for x in (50, 120, 200, 240))
    for y, t in ((60, "(1)"), (125, "(2)"), (195, "(3)")): g += duong(f"M262 {y}H285", w=1) + chu(300, y + 5, t)
    return svg(330, 235, g + chu(90, 12, "lông", s=12) + chu(215, 145, "tuyến mồ hôi", "#0369a1", 11, "start").replace('x="215"', 'x="196"'))
META, KEY, PHIEU, BAI_TAP = doc(39, r"""
TEN Da và điều hòa thân nhiệt ở người | 🌡️
IC 🧴 | Cấu tạo, chức năng của da | Lớp biểu bì, lớp bì, lớp mỡ dưới da
IC 🌡️ | Thân nhiệt | Cách đo và cơ chế điều hòa
IC ☀️ | Cảm nóng, cảm lạnh | Phòng chống và sơ cứu
IC 🧼 | Chăm sóc da | Bệnh về da và cách bảo vệ
PHAN I. Hình thành kiến thức
@ ct | Hoạt động 1. Cấu tạo của da
de: Quan sát sơ đồ cắt ngang của da.{{da}}
a) Lớp (1) là [[lớp biểu bì|lớp bì|lớp mỡ dưới da]], lớp (2) là [[lớp bì|lớp biểu bì|lớp mỡ dưới da]], lớp (3) là [[lớp mỡ dưới da|lớp bì|lớp biểu bì]].
b) Tầng sừng ngoài cùng gồm các tế bào [[chết, xếp sít nhau|sống, phân chia mạnh|chứa nhiều mỡ]], dễ bong ra.
c) Lớp bì có tuyến mồ hôi, tuyến nhờn, mạch máu và các [[thụ thể cảm giác|phế nang|nephron]].
d) Lớp mỡ dưới da giúp [[cách nhiệt, dự trữ năng lượng|tạo màu da|tiết mồ hôi]].
@ cn | Hoạt động 2. Chức năng của da
de: Ghép cấu tạo với chức năng.
= Tầng sừng, lớp mỡ, tuyến nhờn => Bảo vệ cơ thể
= Thụ thể đau, nóng, lạnh, áp lực => Cảm nhận kích thích
= Tuyến mồ hôi thải mồ hôi => Bài tiết
= Mạch máu dưới da co, dãn => Điều hòa thân nhiệt
@ tn | Hoạt động 3. Thân nhiệt và điều hòa thân nhiệt
de: Chọn cụm từ thích hợp.
a) Thân nhiệt là [[nhiệt độ của cơ thể|nhiệt độ của không khí|nhiệt lượng của thức ăn]]. Người bình thường có thân nhiệt khoảng [[37|35|39]] °C.
b) Trời nóng: mạch máu dưới da [[dãn|co]], tuyến mồ hôi tiết [[nhiều|ít]] để tăng [[tỏa nhiệt|sinh nhiệt]].
c) Trời lạnh: mạch máu dưới da [[co|dãn]], cơ run để tăng [[sinh nhiệt|tỏa nhiệt]].
d) Bộ phận điều khiển sự điều hòa thân nhiệt là [[não|da|phổi]].
@ cam | Hoạt động 4. Xử lí khi cảm nóng, cảm lạnh
de: Ghép mỗi việc với tình huống phù hợp.
= Đưa vào chỗ mát, nới lỏng quần áo, chườm mát => Cảm nóng, say nắng
= Cho uống nước ấm, đắp chăn, sưởi ấm => Cảm lạnh
= Cho uống nước có pha muối, đường hoặc oresol từng ngụm => Cảm nóng, say nắng
= Giữ ấm cổ, ngực, bàn chân => Cảm lạnh
= Gọi cấp cứu ngay nếu sốt trên 40 °C, lơ mơ, co giật => Cảm nóng, say nắng
PHAN II. Luyện tập
@ b1 | Bài 1. Đo thân nhiệt bằng nhiệt kế điện tử
de: Chọn việc theo đúng thứ tự.
Bước 1: [[Lau sạch nhiệt kế, bật nguồn|Đọc kết quả|Cất nhiệt kế]].
Bước 2: [[Đặt đầu nhiệt kế vào nách, khép tay lại|Nhúng nhiệt kế vào nước nóng|Cầm nhiệt kế trên tay]].
Bước 3: [[Chờ tiếng "bíp" rồi lấy ra|Lấy ra ngay sau 1 giây|Lắc mạnh nhiệt kế]].
Bước 4: [[Đọc, ghi kết quả, lau sạch và cất|Để nhiệt kế ngoài nắng|Đo tiếp cho người khác ngay]].
@ b2 | Bài 2. Bệnh về da
de: Ghép đặc điểm với tên bệnh.
= Da ngứa, có vảy hình tròn do nấm => Hắc lào
= Có từng mảng da nhạt màu do nấm, thường ở lưng, ngực => Lang ben
= Mụn nước nhỏ, ngứa nhiều về đêm do kí sinh trùng đào hang trong da => Ghẻ
= Nang lông bị bít bởi chất nhờn, bụi bẩn, vi khuẩn => Mụn trứng cá
@ b3 | Bài 3. Vì sao da bẩn dễ sinh bệnh?
de: Giải thích vì sao cần tắm rửa thường xuyên, và vì sao không nên nặn mụn trứng cá.
mau: Da bẩn là môi trường cho vi khuẩn, nấm phát triển; chất bẩn bít lỗ chân lông làm tuyến mồ hôi, tuyến nhờn hoạt động kém. Tắm rửa giúp da sạch, tỏa nhiệt tốt.
mau: Nặn mụn làm da bị tổn thương, vi khuẩn xâm nhập gây viêm, để lại sẹo, có thể gây nhiễm trùng nguy hiểm nếu ở vùng quanh mũi, miệng.
PHAN III. Vận dụng
@ vd | Bài 4. Hoạt động ngoài trời mùa nắng nóng
de: Lớp em đi tham quan dưới trời 37 °C. Hãy lập danh sách năm việc cần chuẩn bị để tránh say nắng, hỏng da và giải thích.
mau: 1. Đội mũ rộng vành, mặc áo dài tay sáng màu, thoáng: giảm nắng chiếu trực tiếp, mồ hôi dễ bay hơi.
mau: 2. Mang nhiều nước, uống từng ngụm thường xuyên: bù nước mất qua mồ hôi.
mau: 3. Thoa kem chống nắng trước 20–30 phút: hạn chế tia tử ngoại làm hại da.
mau: 4. Tránh ở ngoài nắng lúc 10–16 giờ, nghỉ trong bóng râm thường xuyên.
mau: 5. Mang oresol, khăn ướt, số điện thoại cấp cứu để xử lí khi có bạn bị say nắng.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Da gồm ba lớp, từ ngoài vào trong là
+ lớp biểu bì, lớp bì, lớp mỡ dưới da
- lớp bì, lớp biểu bì, lớp mỡ dưới da
- lớp mỡ dưới da, lớp bì, lớp biểu bì
- lớp biểu bì, lớp mỡ dưới da, lớp bì
> Biểu bì ở ngoài cùng, có tầng sừng bảo vệ.
? Tuyến mồ hôi nằm ở lớp nào của da?
+ Lớp bì
- Tầng sừng
- Lớp mỡ dưới da
- Trên bề mặt da
> Lớp bì chứa tuyến mồ hôi, tuyến nhờn, mạch máu, thụ thể, bao lông.
? Chức năng nào <b>không</b> phải của da?
+ Tiêu hóa thức ăn
- Bảo vệ cơ thể
- Điều hòa thân nhiệt
- Cảm nhận kích thích
> Tiêu hóa thức ăn là chức năng của hệ tiêu hóa.
? Chất quyết định màu da là
+ melanin
- insulin
- keratin
- hemoglobin
> Melanin còn giúp da chống lại tia tử ngoại.
? Khi trời nóng, da đỏ lên vì
+ mạch máu dưới da dãn ra
- mạch máu dưới da co lại
- hồng cầu tăng gấp đôi
- lớp mỡ tan chảy
> Máu tới da nhiều hơn giúp tỏa nhiệt.
? Mồ hôi bay hơi có tác dụng
+ làm mát cơ thể
- làm nóng cơ thể
- giữ nước cho cơ thể
- tạo vitamin D
> Khi bay hơi, mồ hôi lấy nhiệt của cơ thể.
? Khi trời lạnh, cơ thể run lên để
+ tăng sinh nhiệt
- tăng tỏa nhiệt
- thải chất độc
- giảm nhịp tim
> Cơ co liên tục sinh ra nhiệt.
? Vị trí thường dùng để đo thân nhiệt là
+ nách, miệng, tai, trán
- lòng bàn chân
- khuỷu tay
- tóc
> Các vị trí này gần mạch máu lớn hoặc được che kín nên kết quả ổn định.
? Người bị sốt khi thân nhiệt
+ từ khoảng 38 °C trở lên
- bằng 36,5 °C
- bằng 37 °C
- dưới 36 °C
> Thân nhiệt bình thường khoảng 36,5–37,2 °C.
? Lớp mỡ dưới da có vai trò
+ cách nhiệt, chống va đập, dự trữ năng lượng
- tiết mồ hôi và chất nhờn
- tạo sắc tố da
- cảm nhận nóng, lạnh
> Lớp mỡ giúp giữ ấm khi trời lạnh.
? Trung tâm điều hòa thân nhiệt nằm ở
+ não
- tim
- gan
- da
> Não nhận tín hiệu từ thụ thể ở da và trong cơ thể, sau đó điều khiển mạch máu, tuyến mồ hôi, cơ.
? Bị bỏng nhẹ do nước sôi, việc làm đầu tiên là
+ để chỗ bỏng dưới vòi nước mát 15–20 phút
- bôi kem đánh răng
- chườm đá trực tiếp
- chọc vỡ bọng nước
> Nước mát làm giảm nhiệt, giảm đau. Kem đánh răng, nước mắm làm vết bỏng nặng thêm.
? Bệnh hắc lào, lang ben do
+ nấm
- virus
- thiếu vitamin
- ăn nhiều muối
> Bệnh lây qua dùng chung khăn, quần áo. Cần giữ da sạch, khô.
? Ánh nắng nhẹ buổi sáng giúp da tổng hợp
+ vitamin D
- vitamin C
- insulin
- iodine
> Vitamin D giúp hấp thụ calcium. Nắng gắt lại làm hại da.
? Để da khỏe mạnh, <b>không</b> nên
+ lạm dụng mĩ phẩm, nặn mụn
- tắm rửa hằng ngày
- uống đủ nước
- mặc quần áo sạch
> Mĩ phẩm dày bít lỗ chân lông, nặn mụn gây viêm nhiễm.
? Da sạch có khả năng diệt khoảng 85% vi khuẩn bám trên da, da bẩn chỉ diệt được khoảng 5%. Số liệu này cho thấy
+ giữ da sạch giúp cơ thể chống vi khuẩn tốt hơn
- da bẩn bảo vệ cơ thể tốt hơn da sạch
- vi khuẩn không thể sống trên da
- không cần tắm rửa thường xuyên
> 85 : 5 = 17, da sạch diệt vi khuẩn tốt hơn nhiều lần.
? Chườm cho người sốt cao nên dùng
+ khăn ấm vừa phải ở trán, nách, bẹn
- nước đá đặt khắp người
- cồn thoa toàn thân
- chăn dày trùm kín
> Khăn ấm làm mạch máu dãn, tỏa nhiệt tốt. Nước đá làm mạch máu co, khó tỏa nhiệt.
T Quan sát sơ đồ cấu tạo da.{{da}}
+ Lớp (1) có tầng sừng và tế bào sống. | Tầng tế bào sống phân chia thay thế tế bào sừng bong ra.
- Mạch máu nằm trong lớp (1). | Lớp biểu bì không có mạch máu.
+ Tuyến mồ hôi có ống dẫn lên bề mặt da. | Mồ hôi thoát ra qua lỗ chân lông.
- Lớp (3) là nơi cảm nhận nóng lạnh chủ yếu. | Thụ thể nằm chủ yếu ở lớp bì (2).
T Xét điều hòa thân nhiệt.
+ Cơ thể luôn sinh nhiệt nhờ hoạt động của tế bào. | Nhiệt được tỏa ra qua da, hơi thở, nước tiểu.
- Trời nóng, mạch máu dưới da co lại để tránh mất nước. | Mạch máu dãn ra để tỏa nhiệt.
+ Độ ẩm không khí cao làm ta thấy oi bức hơn. | Mồ hôi khó bay hơi nên tỏa nhiệt kém.
- Nổi da gà khi lạnh là bệnh về da. | Đó là phản xạ bình thường khi cơ chân lông co.
T Xét cách xử lí khi có người say nắng.
+ Đưa ngay vào nơi râm mát, thoáng khí. | Để giảm nguồn nhiệt.
- Cho uống rượu để tăng lưu thông máu. | Rượu làm mất nước và rối loạn điều hòa nhiệt.
+ Lau người bằng khăn mát, quạt nhẹ. | Giúp cơ thể tỏa nhiệt.
- Người bất tỉnh cần được đổ nước vào miệng. | Dễ bị sặc. Phải đặt nằm nghiêng và gọi 115.
E Nêu cấu tạo và chức năng của từng lớp da.
> Lớp biểu bì: tầng sừng và tầng tế bào sống, bảo vệ cơ thể, có sắc tố tạo màu da.
> Lớp bì: có thụ thể, tuyến mồ hôi, tuyến nhờn, mạch máu, bao lông; cảm giác, bài tiết, điều hòa thân nhiệt.
> Lớp mỡ dưới da: cách nhiệt, đệm cơ học, dự trữ năng lượng.
E Giải thích vì sao khi trời lạnh ta hay đi tiểu hơn và khi trời nóng ta khát nước hơn.
> Trời lạnh, cơ thể ít ra mồ hôi nên nước thừa thải nhiều qua nước tiểu.
> Trời nóng, mất nhiều nước qua mồ hôi nên máu cô đặc hơn, não tạo cảm giác khát để ta uống bù nước.
E Nêu năm biện pháp chăm sóc và bảo vệ da.
> Tắm rửa, thay quần áo sạch hằng ngày; che chắn, dùng kem chống nắng khi ra nắng; tránh làm da xây xát; không dùng chung khăn, quần áo; ăn đủ rau quả, uống đủ nước; không lạm dụng mĩ phẩm, không tự ý xăm hình.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Bạn Hùng chạy 20 phút, thân nhiệt tăng nhẹ rồi trở về bình thường sau khi nghỉ. Trong lúc chạy cơ thể chủ yếu tỏa nhiệt bằng
+ bay hơi mồ hôi và dãn mạch dưới da
- run cơ và co mạch dưới da
- tăng lớp mỡ dưới da
- giảm nhịp thở
> Cơ hoạt động sinh nhiều nhiệt nên cơ thể tăng tỏa nhiệt.
? Người béo thường chịu nóng kém hơn người gầy vì
+ lớp mỡ dày cản trở tỏa nhiệt
- không có tuyến mồ hôi
- thân nhiệt luôn là 40 °C
- mạch máu không dãn được
> Mỡ cách nhiệt nên nhiệt khó thoát ra ngoài.
? Vết bỏng diện rộng rất nguy hiểm chủ yếu vì cơ thể
+ mất nước và dễ nhiễm trùng
- mất nhiều xương
- không hô hấp được
- mất thị lực
> Da mất chức năng bảo vệ, dịch thoát ra ngoài, vi khuẩn dễ xâm nhập.
? Ngày nắng, chỉ số tia UV: 7 giờ là 1; 9 giờ là 6; 12 giờ là 11; 17 giờ là 2. Mức từ 6 trở lên có hại cao. Giờ phù hợp để chơi ngoài trời là
+ 7 giờ và 17 giờ
- 9 giờ và 12 giờ
- 12 giờ
- 9 giờ
> Chỉ số UV lúc 7 giờ và 17 giờ thấp hơn 6.
? Khi tắm nước lạnh đột ngột sau khi chơi thể thao ra nhiều mồ hôi, dễ bị cảm vì
+ mạch máu co lại đột ngột, cơ thể rối loạn tỏa nhiệt
- nước lạnh thấm vào máu
- mồ hôi biến thành đá
- da mất hết tế bào sừng
> Cần lau khô mồ hôi, nghỉ 15–30 phút rồi mới tắm.
? Lính cứu hỏa mặc đồ cách nhiệt dày, sau một lúc làm việc dễ bị kiệt sức do nóng vì
+ mồ hôi không bay hơi được nên cơ thể khó tỏa nhiệt
- bộ đồ hút hết oxygen
- cơ không hoạt động
- bộ đồ tự tỏa nhiệt
> Bộ đồ ngăn nhiệt bên ngoài nhưng cũng giữ nhiệt và hơi ẩm bên trong.
? Ba người đo thân nhiệt: M 36,8 °C; N 38,7 °C; P 35,1 °C. Nhận xét đúng là
+ N bị sốt, P bị hạ thân nhiệt
- M bị sốt, N bình thường
- P bình thường, N hạ thân nhiệt
- cả ba đều bình thường
> Mức bình thường khoảng 36,5–37,2 °C.
? Người ta có thể ghép da cho bệnh nhân bỏng bằng cách lấy da ở vùng lành của chính người đó vì
+ cơ thể không đào thải mô của chính mình
- da người khác có màu khác
- da vùng lành không cần thiết
- da ghép không cần máu nuôi
> Mô của người khác có kháng nguyên lạ, dễ bị hệ miễn dịch tấn công.
T Số liệu lượng mồ hôi của một người trong một giờ: ngồi nghỉ ở 25 °C: 30 ml; đi bộ ở 30 °C: 300 ml; chạy ở 35 °C: 1 200 ml.
+ Chạy ở 35 °C tiết mồ hôi gấp 40 lần ngồi nghỉ ở 25 °C. | 1 200 : 30 = 40.
+ Người chạy cần uống bù khoảng 1,2 lít nước mỗi giờ. | 1 200 ml = 1,2 lít, chia thành nhiều lần uống.
- Mồ hôi tiết ra nhiều làm thân nhiệt tăng. | Mồ hôi bay hơi làm giảm thân nhiệt.
- Khi ngồi nghỉ ở 25 °C da không thoát nước. | Da vẫn thoát khoảng 30 ml mỗi giờ.
T Một bạn bị nước sôi đổ vào cánh tay, da đỏ rát, có vài bọng nước nhỏ.
+ Ngâm tay vào nước mát sạch càng sớm càng tốt. | Giảm nhiệt, hạn chế tổn thương sâu.
- Bôi nước mắm cho mau lành. | Làm xót và dễ nhiễm trùng.
+ Che vết bỏng bằng gạc sạch rồi tới cơ sở y tế. | Để tránh nhiễm trùng và được điều trị đúng.
- Chọc vỡ bọng nước để dễ khô. | Bọng nước bảo vệ lớp da non bên dưới.
S Da chiếm khoảng 16% khối lượng cơ thể. Một người nặng 50 kg có khối lượng da khoảng bao nhiêu kilôgam?
= 8 | kg | 50*0.16
> 50 · 16 : 100 = 8 (kg).
E Vì sao mùa hè mặc áo cotton thoáng, sáng màu lại dễ chịu hơn áo nilon đen bó sát?
> Cotton thấm mồ hôi và thoáng khí nên mồ hôi bay hơi dễ, cơ thể tỏa nhiệt tốt; nilon không thấm, giữ hơi ẩm làm da bí.
> Màu sáng phản xạ tia nhiệt, màu đen hấp thụ nhiều nhiệt. Áo rộng cho không khí lưu thông, áo bó cản trở.
E Ông bà thường khuyên "trời rét phải giữ ấm đầu, cổ, bàn chân". Giải thích cơ sở khoa học.
> Đầu, cổ có nhiều mạch máu gần da, lớp mỡ mỏng nên mất nhiệt nhanh; lạnh ở cổ dễ gây viêm họng.
> Bàn chân xa tim, máu tới ít, tiếp xúc nền lạnh nên dễ bị lạnh, gây phản xạ co mạch ở mũi họng, giảm sức chống đỡ. Giữ ấm giúp thân nhiệt ổn định.
E Hãy lập quy trình 5 bước xử lí khi một bạn ngất xỉu do nắng nóng trong giờ thể dục.
> Bước 1: gọi thầy cô, y tế trường; đưa bạn vào chỗ râm mát, thoáng.
> Bước 2: đặt nằm ngửa, kê cao chân, nới lỏng cổ áo, tháo giày.
> Bước 3: lau người, chườm khăn mát ở trán, cổ, nách; quạt nhẹ.
> Bước 4: khi bạn tỉnh, cho uống từng ngụm oresol hoặc nước muối loãng.
> Bước 5: nếu không tỉnh sau vài phút, sốt cao, co giật thì gọi 115; đặt nằm nghiêng để tránh sặc.
""", hinh=dict(da=da()))
