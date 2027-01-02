from thpt import bai
B = bai("sinh10", 2, "Phương pháp nghiên cứu và học tập môn Sinh học", "🔎", """
🔎 | Ba phương pháp | Quan sát, phòng thí nghiệm, thực nghiệm
🔬 | Thiết bị | Kính hiển vi, máy li tâm, pipet
🧭 | Tiến trình nghiên cứu | Từ quan sát tới kết luận
💻 | Tin sinh học | Xử lí dữ liệu sinh học lớn
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Các phương pháp nghiên cứu
% Quan sát | Làm việc trong phòng thí nghiệm | Thực nghiệm khoa học
* Dùng giác quan và ống nhòm ghi chép tập tính của chim :: Quan sát
* Mặc áo choàng, làm tiêu bản, vận hành thiết bị :: Làm việc trong phòng thí nghiệm
* Chủ động thay đổi lượng phân bón để xem ảnh hưởng tới cây :: Thực nghiệm khoa học
@ Hoạt động 2. Sắp xếp tiến trình nghiên cứu khoa học
: Bước 1: [[quan sát, thu thập dữ liệu|rút ra kết luận|thiết kế thí nghiệm]].
: Bước 2: [[đặt câu hỏi|phân tích dữ liệu|rút ra kết luận]].
: Bước 3: [[hình thành giả thuyết|quan sát, thu thập dữ liệu|phân tích dữ liệu]].
: Bước 4: [[thiết kế và tiến hành thí nghiệm|đặt câu hỏi|rút ra kết luận]].
: Bước 5: [[phân tích kết quả|đặt câu hỏi|hình thành giả thuyết]].
: Bước 6: [[rút ra kết luận|quan sát, thu thập dữ liệu|đặt câu hỏi]].
! giả thuyết là câu trả lời tạm thời, phải kiểm chứng được bằng thí nghiệm.
@ Hoạt động 3. Lô đối chứng và lô thí nghiệm
Bạn Mai muốn biết ánh sáng có ảnh hưởng đến sự nảy mầm của hạt đậu không.
: a) Yếu tố cần thay đổi giữa hai lô là [[ánh sáng|lượng nước|loại hạt]].
: b) Các yếu tố như nhiệt độ, nước, loại hạt, số hạt phải [[giống nhau|khác nhau]].
: c) Kết quả cần đo là [[tỉ lệ hạt nảy mầm|cường độ ánh sáng|khối lượng đất]].
: d) Mỗi lô nên dùng [[nhiều hạt|một hạt]] để kết quả đáng tin.
@ Hoạt động 4. Kính hiển vi quang học và kính hiển vi điện tử
% Kính hiển vi quang học | Kính hiển vi điện tử
* Quan sát được mẫu sống, ảnh có màu :: Kính hiển vi quang học
* Độ phóng đại tối đa khoảng 1 500 lần :: Kính hiển vi quang học
* Quan sát được cấu trúc siêu hiển vi của bào quan, virus :: Kính hiển vi điện tử
* Chỉ dùng cho mẫu đã xử lí (chết), ảnh đen trắng :: Kính hiển vi điện tử
@@ II. Luyện tập
@ Bài 1. An toàn phòng thí nghiệm
% Nên làm | Không được làm
* Rót từ từ acid đặc vào nước, khuấy đều :: Nên làm
* Rót nước vào acid đặc :: Không được làm
* Đeo kính, găng tay khi dùng hóa chất :: Nên làm
* Ăn uống trong phòng thí nghiệm :: Không được làm
* Ghi nhật kí sử dụng thiết bị :: Nên làm
@ Bài 2. Chọn thiết bị
% Kính hiển vi quang học | Máy li tâm | Pipet | Kính lúp
* Quan sát tế bào vảy hành :: Kính hiển vi quang học
* Tách ti thể ra khỏi dịch nghiền tế bào :: Máy li tâm
* Lấy chính xác 0,5 mL dung dịch :: Pipet
* Xem râu, chân của con kiến :: Kính lúp
@w Bài 3. Viết giả thuyết
Cây cảnh trong lớp bị vàng lá. Viết một câu hỏi nghiên cứu, một giả thuyết và cách kiểm chứng.
> Câu hỏi: vì sao lá cây bị vàng? Giả thuyết: cây vàng lá do thiếu ánh sáng. Kiểm chứng: lấy các chậu cây cùng loại, cùng tình trạng, chia hai nhóm; nhóm 1 đặt trong góc lớp như cũ, nhóm 2 đặt cạnh cửa sổ; tưới, bón như nhau; sau 3 tuần so sánh số lá xanh mới.
@@ III. Vận dụng
@w Bài 4. Thiết kế thí nghiệm
Nước ngọt có ga có làm cây rau cải lớn nhanh hơn nước máy không? Trình bày theo tiến trình nghiên cứu khoa học.
> Câu hỏi: tưới nước ngọt có ga có ảnh hưởng đến chiều cao cây cải? Giả thuyết: nước ngọt có ga làm cây lớn chậm hơn. Thí nghiệm: 20 chậu cải đồng đều, 10 chậu tưới nước máy (đối chứng), 10 chậu tưới cùng lượng nước ngọt; đất, ánh sáng như nhau; đo chiều cao 3 ngày một lần trong 3 tuần. Phân tích: tính trung bình, vẽ đồ thị. Kết luận: chấp nhận hay bác bỏ giả thuyết.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Bước đầu tiên của tiến trình nghiên cứu khoa học là
= quan sát và thu thập dữ liệu
- hình thành giả thuyết
- thiết kế thí nghiệm
- rút ra kết luận
> Từ quan sát mới nảy sinh câu hỏi.
? Giả thuyết khoa học là
= câu trả lời dự kiến cho câu hỏi nghiên cứu, có thể kiểm chứng
- kết luận đã được mọi người công nhận
- số liệu thu được từ thí nghiệm
- câu hỏi đặt ra khi quan sát
> Giả thuyết có thể được chấp nhận hoặc bị bác bỏ.
? Lô đối chứng khác lô thí nghiệm ở
= yếu tố cần nghiên cứu
- tất cả các yếu tố
- thời gian đo kết quả
- người thực hiện
> Các yếu tố khác phải giữ giống nhau.
? Thiết bị dùng để tách các bào quan theo khối lượng, kích thước là
= máy li tâm
- kính lúp
- tủ sấy
- cân điện tử
> Bào quan nặng lắng trước ở tốc độ thấp.
? Kính hiển vi nào quan sát được tế bào sống đang chuyển động?
= Kính hiển vi quang học
- Kính hiển vi điện tử truyền qua
- Kính hiển vi điện tử quét
- Không loại kính nào
> Mẫu cho kính điện tử phải xử lí, đặt trong chân không.
? Khi pha loãng acid đặc, cần
= rót từ từ acid vào nước, khuấy đều
- rót nhanh nước vào acid
- đổ đồng thời hai chất rồi đậy kín
- rót acid vào nước nóng
> Rót nước vào acid đặc gây bắn acid nguy hiểm.
? Để lấy chính xác 1 mL dung dịch, nên dùng
= pipet
- cốc thủy tinh
- bình tam giác
- thìa nhựa
> Pipet có vạch chia chính xác.
? Phương pháp quan sát cần
= ghi chép trung thực, khách quan, nhiều lần
- chỉ ghi kết quả phù hợp mong muốn
- chỉ dùng mắt thường
- chỉ thực hiện trong phòng thí nghiệm
> Số liệu đủ lớn và khách quan mới có giá trị.
? Tin sinh học là ngành
= dùng công cụ tin học, thống kê để phân tích dữ liệu sinh học
- dạy sinh học bằng máy tính
- chế tạo máy tính từ tế bào
- nghiên cứu cách sinh vật truyền tin bằng âm thanh
> Ví dụ so sánh trình tự hệ gene các loài.
? Kính hiển vi có vật kính 40×, thị kính 15× cho độ phóng đại
= 600 lần
- 55 lần
- 400 lần
- 60 lần
> 40 · 15 = 600.
? Khi làm việc với hóa chất độc dễ bay hơi, cần
= làm trong tủ hút
- làm trong phòng đóng kín cửa
- ngửi trực tiếp để nhận biết
- làm gần ngọn lửa
> Tủ hút đẩy khí độc ra ngoài.
? Tìm hiểu số loài chim ở Vườn quốc gia Tràm Chim bằng ống nhòm, máy ảnh, sổ ghi chép là phương pháp
= quan sát
- nuôi cấy tế bào
- tách chiết
- li tâm
> Nghiên cứu ngoài thực địa, không tác động tới đối tượng.
? Một giả thuyết được nhiều nhà khoa học kiểm chứng nhiều lần và thừa nhận có thể trở thành
= học thuyết khoa học
- câu hỏi nghiên cứu
- lô đối chứng
- dữ liệu thô
> Ví dụ học thuyết tế bào.
?ds Xét việc thiết kế thí nghiệm.
+ Mỗi lô cần nhiều mẫu và lặp lại nhiều lần. > Giảm sai số ngẫu nhiên.
- Nên thay đổi nhiều yếu tố cùng lúc để tiết kiệm thời gian. > Không xác định được yếu tố nào gây ra kết quả.
+ Lô đối chứng giúp so sánh và rút ra kết luận. > Cho biết kết quả khi không có tác động.
- Nếu kết quả trái với giả thuyết thì phải sửa số liệu. > Phải trung thực, xem lại giả thuyết.
?ds Xét kính hiển vi.
+ Kính hiển vi điện tử quan sát được ribosome và virus. > Độ phân giải rất cao.
- Kính hiển vi quang học phóng đại được hàng trăm nghìn lần. > Tối đa khoảng 1 500 lần.
+ Nên quan sát ở vật kính nhỏ trước rồi chuyển sang vật kính lớn. > Dễ tìm mẫu.
- Dùng khăn giấy thô lau thấu kính là tốt nhất. > Phải dùng giấy chuyên dụng để tránh xước.
?tl Nêu các bước của tiến trình nghiên cứu khoa học.
> (1) Quan sát, thu thập dữ liệu; (2) đặt câu hỏi; (3) hình thành giả thuyết; (4) thiết kế và tiến hành thí nghiệm kiểm chứng; (5) phân tích kết quả; (6) rút ra kết luận. Nếu giả thuyết bị bác bỏ thì quay lại bước 3.
?tl Nêu năm quy tắc an toàn trong phòng thí nghiệm sinh học.
> Ví dụ: mặc áo choàng, đeo găng tay, kính; không ăn uống; đọc kĩ nhãn hóa chất và hướng dẫn thiết bị; làm với chất bay hơi trong tủ hút; thu gom chất thải, mẫu vật đúng nơi; rửa tay sau khi làm; biết vị trí bình cứu hỏa, tủ thuốc.
# lt | Luyện tập tổng hợp | Trung bình | 30
? Bạn An thấy cây ở cửa sổ cong về phía ánh sáng. "Có phải cây mọc hướng về ánh sáng?" Đây là bước
= đặt câu hỏi
- hình thành giả thuyết
- phân tích kết quả
- rút ra kết luận
> Câu hỏi nảy sinh từ quan sát.
? Câu nào sau đây là một giả thuyết khoa học tốt?
= "Nếu tăng nhiệt độ từ 20 °C lên 30 °C thì hạt đậu nảy mầm nhanh hơn."
- "Hạt đậu thật đẹp và đáng yêu."
- "Hạt đậu nảy mầm như thế nào?"
- "Hạt đậu có linh hồn không đo được."
> Có thể kiểm chứng bằng thí nghiệm, có biến cụ thể.
? Muốn biết phân NPK có làm cây ngô cao hơn không, thiết kế đúng là
= 20 cây bón NPK, 20 cây không bón, các điều kiện khác giống nhau
- 20 cây bón NPK ở nhà kính, 20 cây không bón ở ngoài đồng
- 1 cây bón NPK, 1 cây không bón
- 20 cây ngô bón NPK, 20 cây lúa không bón
> Chỉ khác nhau ở phân bón và có đủ số mẫu.
? Dịch nghiền tế bào được li tâm lần lượt ở tốc độ tăng dần. Thứ tự các thành phần lắng xuống là
= nhân → ti thể, lục lạp → mảnh màng → ribosome
- ribosome → mảnh màng → ti thể, lục lạp → nhân
- ti thể, lục lạp → ribosome → nhân → mảnh màng
- mảnh màng → nhân → ribosome → ti thể, lục lạp
> Thành phần lớn, nặng lắng ở tốc độ thấp.
? So sánh trình tự một gene của người với tinh tinh bằng phần mềm cho thấy giống nhau khoảng 98%. Đây là ứng dụng của
= tin sinh học trong nghiên cứu quan hệ tiến hóa
- phương pháp li tâm trong tách bào quan
- phương pháp quan sát bằng kính lúp
- phương pháp nuôi cấy mô
> Trình tự càng giống, quan hệ họ hàng càng gần.
? Quan sát một tế bào có kích thước thật 0,05 mm, ảnh thu được dài 20 mm. Độ phóng đại là
= 400 lần
- 100 lần
- 40 lần
- 1 000 lần
> 20 : 0,05 = 400.
? Khi nghiên cứu thuốc mới, người ta cho nhóm đối chứng uống "giả dược" nhằm
= loại trừ ảnh hưởng của tâm lí khi uống thuốc
- làm nhóm đối chứng khỏi bệnh nhanh hơn
- tiết kiệm thuốc thật cho lần sau
- đánh lừa các nhà khoa học
> Nhờ đó biết đúng tác dụng thật của thuốc.
?ds Bảng chiều cao trung bình của 30 cây đậu ở mỗi lô sau 14 ngày (số liệu giả định).{{bang("Lô | Nước tưới mỗi ngày | Chiều cao (cm);;1 | 20 mL | 8;;2 | 50 mL | 15;;3 | 100 mL | 14;;4 | 200 mL | 6")}}
+ Yếu tố được thay đổi trong thí nghiệm là lượng nước tưới. > Các yếu tố khác giữ nguyên.
- Tưới càng nhiều nước cây càng cao. > Lô 4 thấp nhất.
+ Trong các mức đã thử, 50 mL cho chiều cao lớn nhất. > 15 cm.
+ Lô 4 thấp có thể do rễ bị thiếu oxygen vì úng nước. > Đất ngập nước làm rễ khó hô hấp.
?so Đếm số trứng ở 5 tổ chim được: 3, 4, 4, 5, 4. Số trứng trung bình mỗi tổ là bao nhiêu? | 4 | trứng
> (3 + 4 + 4 + 5 + 4) : 5 = 4.
?so Gieo 250 hạt, có 215 hạt nảy mầm. Tỉ lệ nảy mầm là bao nhiêu phần trăm? | 86 | %
> 215 : 250 · 100% = 86%.
? Muốn biết trong một khu rừng có bao nhiêu loài cây gỗ, cách làm phù hợp nhất là
= khảo sát thực địa theo các ô mẫu, ghi chép và thống kê
- nuôi cấy mô cây rừng trong ống nghiệm
- quan sát một cây bằng kính hiển vi điện tử
- hỏi ý kiến một người dân rồi kết luận
> Nhiều ô mẫu đại diện cho kết quả đáng tin cậy hơn.
?tl Thiết kế thí nghiệm kiểm chứng giả thuyết: nhân tế bào quyết định sự sống của tế bào (dùng trùng amip lớn).
> Chia amip thành hai lô, cùng điều kiện nuôi. Lô thí nghiệm: dùng kim cực nhỏ hút bỏ nhân. Lô đối chứng: cũng chọc kim nhưng không lấy nhân. Theo dõi số tế bào sống, khả năng sinh sản. Nếu lô mất nhân chết dần, không sinh sản còn lô đối chứng sống bình thường thì giả thuyết được ủng hộ.
?tl Một bạn kết luận "Nghe nhạc làm cây lớn nhanh" chỉ từ hai chậu cây, một chậu để ở phòng có nhạc, một chậu ngoài sân. Chỉ ra ba điểm chưa hợp lí và sửa lại.
> (1) Số mẫu quá ít, cần ít nhất 10 đến 20 chậu mỗi lô. (2) Hai chậu khác nhau cả ánh sáng, nhiệt độ; cần đặt cùng điều kiện, chỉ khác có hay không có nhạc. (3) Không nói cách đo và số lần lặp; cần đo chiều cao định kì, lặp lại thí nghiệm, xử lí thống kê.
?tl So sánh kính hiển vi quang học và kính hiển vi điện tử.
> Quang học: dùng ánh sáng, phóng đại đến khoảng 1 500 lần, mẫu sống hoặc chết, ảnh màu, giá rẻ. Điện tử: dùng chùm electron, phóng đại hàng trăm nghìn lần trở lên, mẫu phải xử lí (chết), ảnh đen trắng, thấy cấu trúc siêu hiển vi; đắt, cần phòng chuyên dụng.
# nc | Bài tập vận dụng | Nâng cao | 20
? Một khảo sát thấy "nơi nào có nhiều cò thì nơi đó có nhiều trẻ em sinh ra". Kết luận "cò mang trẻ em đến" sai vì
= hai hiện tượng cùng xuất hiện chưa chắc có quan hệ nhân quả
- số liệu điều tra về cò luôn sai
- trẻ em không được đưa vào nghiên cứu
- cần có ít hơn hai biến số
> Có thể có yếu tố thứ ba, ví dụ vùng nông thôn rộng có cả nhiều cò và nhiều dân.
? Redi đặt thịt vào hai bình: một bình để hở, một bình bịt vải màn. Chỉ bình hở có giòi. Kết luận phù hợp là
= giòi sinh ra từ trứng ruồi, không tự sinh ra từ thịt
- thịt tự biến thành giòi khi có không khí
- vải màn có chất diệt giòi
- ruồi được sinh ra từ vải màn
> Không khí vẫn qua được vải màn, chỉ ruồi không vào được.
?ds Thử một loại thuốc hạ sốt: nhóm 1 (50 người) uống thuốc, 40 người hạ sốt sau 1 giờ; nhóm 2 (50 người) uống giả dược, 15 người hạ sốt.
+ Nhóm 2 là nhóm đối chứng. > Không nhận thuốc thật.
+ Tỉ lệ hạ sốt ở nhóm 1 cao hơn nhóm 2 là 50 điểm phần trăm. > 80% − 30%.
- Thuốc không có tác dụng vì nhóm 2 cũng có người hạ sốt. > Chênh lệch rất lớn cho thấy thuốc có tác dụng.
- Có thể chọn nhóm 1 toàn trẻ em, nhóm 2 toàn người già. > Hai nhóm phải tương đồng về tuổi, tình trạng bệnh.
?so Ảnh kính hiển vi có thước tỉ lệ: đoạn 10 mm trên ảnh ứng với 5 µm. Ti thể trên ảnh dài 6 mm. Chiều dài thật của ti thể là bao nhiêu µm? | 3 | µm
> 6 : 10 · 5 = 3 µm.
?tl Đề xuất một đề tài nghiên cứu nhỏ em có thể làm ở trường (câu hỏi, giả thuyết, biến thay đổi, biến đo, biến giữ nguyên).
> Ví dụ: Câu hỏi: nước vo gạo có giúp rau muống lớn nhanh hơn nước máy? Giả thuyết: có, vì chứa khoáng, vitamin. Biến thay đổi: loại nước tưới. Biến đo: chiều cao, số lá sau 3 tuần. Giữ nguyên: giống, số cây, đất, ánh sáng, lượng nước, thời điểm tưới. Lặp lại 3 lần.
""")
