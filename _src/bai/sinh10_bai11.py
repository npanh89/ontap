from thpt import bai
B = bai("sinh10", 11, "Thực hành: Thí nghiệm co và phản co nguyên sinh", "🌱", """
🍃 | Mẫu vật | Biểu bì lá thài lài tía
🧂 | Co nguyên sinh | Dung dịch NaCl
💧 | Phản co nguyên sinh | Nước cất
👁️ | Khí khổng | Đóng, mở theo lượng nước
""", r"""
@@ I. Chuẩn bị và tiến hành
@ Hoạt động 1. Dụng cụ, hóa chất, mẫu vật
% Mẫu vật | Gây co nguyên sinh | Gây phản co nguyên sinh | Quan sát
* Lá thài lài tía :: Mẫu vật
* Dung dịch NaCl :: Gây co nguyên sinh
* Nước cất :: Gây phản co nguyên sinh
* Kính hiển vi vật kính 10×, 40× :: Quan sát
@ Hoạt động 2. Thí nghiệm co nguyên sinh
: Bước 1: Dùng lưỡi dao lam tách lớp [[biểu bì mặt dưới lá|gân lá|cuống lá]] thật mỏng.
: Bước 2: Đặt mẫu lên giọt [[dung dịch NaCl|nước cất|dầu ăn]] trên lam kính, đậy lamen, thấm bớt dung dịch thừa.
: Bước 3: Quan sát ở vật kính [[10× rồi 40×|40× rồi 10×]], vẽ tế bào và khí khổng.
@ Hoạt động 3. Thí nghiệm phản co nguyên sinh
: a) Nhỏ [[nước cất|dung dịch NaCl đậm đặc|ethanol]] vào một mép lamen.
: b) Đặt giấy thấm ở mép [[đối diện|cùng phía]] để hút dung dịch cũ ra.
: c) Quan sát thấy chất nguyên sinh [[trở lại sát thành tế bào|co nhỏ hơn nữa|thoát ra khỏi tế bào]].
@@ II. Kết quả
@ Bài 1. Nhận biết trạng thái tế bào
{{te_bao_tv([0,1,2], ["Hình 1", "Hình 2", "Hình 3"])}}
% Bình thường | Bắt đầu co nguyên sinh | Co nguyên sinh mạnh
* Hình 1 :: Bình thường
* Hình 2 :: Bắt đầu co nguyên sinh
* Hình 3 :: Co nguyên sinh mạnh
@ Bài 2. Giải thích
: a) Dung dịch NaCl là môi trường [[ưu trương|nhược trương|đẳng trương]] so với tế bào nên nước đi [[ra khỏi|vào]] tế bào.
: b) Nước cất là môi trường [[nhược trương|ưu trương|đẳng trương]] so với tế bào nên nước đi [[vào|ra khỏi]] tế bào.
: c) Khi tế bào khí khổng mất nước, khí khổng [[đóng|mở]]; khi trương nước, khí khổng [[mở|đóng]].
@@ III. Báo cáo
@w Bài 3. Điều chỉnh tốc độ co nguyên sinh
Nếu chất nguyên sinh co quá nhanh hoặc quá chậm thì cần làm gì?
> Co quá nhanh: dùng dung dịch NaCl loãng hơn để chênh lệch nồng độ giảm, nước ra chậm hơn. Co quá chậm: dùng dung dịch NaCl đậm đặc hơn để nước ra nhanh hơn.
@w Bài 4. Tế bào sống hay đã chết?
Dựa vào thí nghiệm này, nêu cách phân biệt tế bào thực vật còn sống và đã chết.
> Cho cả hai vào dung dịch NaCl ưu trương. Tế bào sống có màng thấm chọn lọc nên co nguyên sinh. Tế bào chết, màng mất tính thấm chọn lọc, muối đi vào tự do nên không co nguyên sinh.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 20
? Mẫu vật phù hợp nhất cho thí nghiệm co nguyên sinh là
= biểu bì lá thài lài tía
- hồng cầu người
- vi khuẩn trong sữa chua
- lát gỗ khô
> Tế bào lớn, có sắc tố tím, dễ quan sát.
? Hóa chất gây co nguyên sinh trong bài là
= dung dịch NaCl
- nước cất
- dung dịch iodine
- dung dịch Benedict
> Dung dịch ưu trương rút nước khỏi tế bào.
? Để quan sát phản co nguyên sinh, ta nhỏ thêm
= nước cất
- NaCl đậm đặc hơn
- ethanol
- acid
> Nước đi vào làm chất nguyên sinh dãn trở lại.
? Khi co nguyên sinh, phần tách ra khỏi thành tế bào là
= màng sinh chất cùng chất nguyên sinh
- chỉ có nhân tế bào
- chỉ có lục lạp
- lớp cutin của lá
> Thành tế bào cứng nên hầu như giữ nguyên hình dạng.
? Khi tế bào co nguyên sinh, khí khổng ở trạng thái
= đóng
- mở to
- mở rồi vỡ
- không liên quan tới nước
> Tế bào khí khổng mất nước nên khe khí khép lại.
? Giấy thấm đặt ở mép đối diện của lamen nhằm
= hút dung dịch cũ, kéo dung dịch mới vào
- làm khô hoàn toàn mẫu vật
- nhuộm màu tế bào
- giữ cho lamen không trượt
> Không cần nhấc lamen ra.
? Vì sao cần tách lớp biểu bì thật mỏng?
= Để ánh sáng xuyên qua, thấy rõ từng tế bào
- Để tế bào co nguyên sinh mạnh hơn
- Để tế bào tự phân chia
- Để dung dịch muối không thấm vào
> Nhiều lớp chồng nhau khó quan sát.
? Hiện tượng phản co nguyên sinh chứng tỏ
= tế bào còn sống, màng còn thấm chọn lọc
- tế bào đã chết
- thành tế bào bị phá hủy
- tế bào không có không bào
> Tế bào chết không thể co và phản co.
?ds Xét thí nghiệm co nguyên sinh.
+ Dung dịch NaCl càng đậm đặc, co nguyên sinh càng nhanh. > Chênh lệch nồng độ lớn hơn.
- Nước đi từ dung dịch NaCl vào tế bào. > Nước đi từ tế bào ra ngoài.
+ Màu tím của không bào đậm lên khi co. > Sắc tố bị cô đặc do mất nước.
- Hồng cầu cũng có hiện tượng co nguyên sinh tách khỏi thành. > Hồng cầu không có thành, chỉ co nhăn lại.
?ds Xét thí nghiệm phản co nguyên sinh.
+ Nước cất là môi trường nhược trương. > Nồng độ chất tan thấp hơn trong tế bào.
+ Khí khổng có thể mở trở lại. > Tế bào khí khổng trương nước.
- Tế bào sẽ vỡ vì nước vào quá nhiều. > Thành tế bào giữ cho không vỡ.
- Cần dùng ATP để đưa nước vào. > Thẩm thấu là thụ động.
?tl Trình bày cách tiến hành thí nghiệm co và phản co nguyên sinh.
> Tách lớp biểu bì mỏng ở mặt dưới lá thài lài tía, đặt lên giọt dung dịch NaCl, đậy lamen, thấm dung dịch thừa, quan sát ở 10× rồi 40× thấy chất nguyên sinh tách dần khỏi thành. Sau đó nhỏ nước cất ở một mép lamen, đặt giấy thấm ở mép kia để thay dung dịch, quan sát thấy chất nguyên sinh dãn ra sát thành trở lại.
?tl Vì sao khi tế bào khí khổng no nước thì khí khổng mở?
> Tế bào khí khổng hình hạt đậu có thành phía trong (sát khe) dày, thành phía ngoài mỏng. Khi no nước, thành mỏng dãn nhiều hơn, tế bào cong lại, kéo thành dày cong theo nên khe khí mở ra.
# lt | Luyện tập tổng hợp | Trung bình | 25
? Đặt tế bào vào dung dịch A thấy co nguyên sinh mạnh, dung dịch B co nhẹ, dung dịch C không co. Thứ tự nồng độ chất tan giảm dần là
= A, B, C
- C, B, A
- B, A, C
- A, C, B
> Co càng mạnh thì nồng độ dung dịch càng cao.
? Bạn Lan làm thí nghiệm với lá đã luộc chín, không thấy co nguyên sinh vì
= tế bào đã chết, màng mất tính thấm chọn lọc
- lá luộc có quá nhiều nước
- lá luộc không còn thành tế bào
- dung dịch muối không tác dụng với tế bào lá
> Chất tan và nước ra vào tự do.
? Giữa chất nguyên sinh đã co và thành tế bào có chứa
= dung dịch NaCl từ bên ngoài
- không khí
- dịch không bào màu tím
- chân không
> Thành tế bào cho nước và muối thấm qua dễ dàng.
? Vào buổi trưa nắng gắt, cây thiếu nước, khí khổng khép lại. Ý nghĩa là
= giảm mất nước qua lá
- tăng hấp thụ `CO2`
- tăng nhiệt độ của lá
- tăng hút nước ở rễ
> Nhưng lượng `CO2` vào lá cũng giảm nên quang hợp giảm.
? Ngâm quá lâu trong dung dịch muối đậm đặc, khi cho nước cất vào tế bào không phản co vì
= tế bào đã chết do mất nước quá nhiều
- nước cất không qua được màng
- thành tế bào đã dày lên
- tế bào đã chuyển sang phân chia
> Cần quan sát và thay nước kịp thời.
?ds Đếm tế bào co nguyên sinh trong 100 tế bào sau 5 phút ở các dung dịch NaCl (số liệu giả định).{{bang("Nồng độ NaCl (%) | 0 | 0,5 | 1 | 2 | 4;;Số tế bào co | 0 | 3 | 48 | 90 | 100")}}
+ Ở 1%, khoảng một nửa số tế bào co nguyên sinh. > 48 trong 100 tế bào.
+ Nồng độ càng cao, số tế bào co càng nhiều. > Tăng dần từ 0 đến 100.
- Dung dịch 4% nhược trương so với tế bào. > Ưu trương.
- Lô 0% không cần thiết. > Đây là lô đối chứng.
?so Quan sát 80 tế bào thấy 60 tế bào co nguyên sinh. Tỉ lệ tế bào co nguyên sinh là bao nhiêu phần trăm? | 75 | %
> 60 : 80 · 100% = 75%.
?so Cần pha 50 mL dung dịch NaCl 2% (khối lượng/thể tích). Cần bao nhiêu gam NaCl? | 1 | g
> 50 · 2 : 100 = 1 g.
?tl Nêu hai nguyên nhân làm thí nghiệm không quan sát được hiện tượng co nguyên sinh và cách khắc phục.
> (1) Dung dịch muối quá loãng: thay bằng dung dịch đậm đặc hơn. (2) Mẫu quá dày hoặc tế bào đã chết do tách mạnh tay: tách lại lớp mỏng từ lá tươi. Ngoài ra có thể chưa lấy nét hoặc chưa đợi đủ vài phút.
?tl So sánh kết quả khi cho tế bào biểu bì lá và hồng cầu vào dung dịch NaCl đậm đặc, rồi chuyển sang nước cất.
> Trong NaCl đậm đặc, cả hai đều mất nước: tế bào lá co nguyên sinh (chất nguyên sinh tách khỏi thành, hình dạng ngoài gần như không đổi), hồng cầu co nhăn lại. Chuyển sang nước cất, cả hai hút nước: tế bào lá phản co và trương lên nhưng không vỡ nhờ thành; hồng cầu trương to và vỡ.
# nc | Bài tập vận dụng | Nâng cao | 15
? Để ước lượng nồng độ chất tan của tế bào lá, người ta tìm dung dịch NaCl
= bắt đầu gây co nguyên sinh ở khoảng một nửa số tế bào
- gây co nguyên sinh mạnh ở mọi tế bào
- làm tế bào trương nước tối đa
- làm tế bào chết hoàn toàn
> Nồng độ đó gần với nồng độ chất tan trung bình trong tế bào.
? Người trồng hoa cắt cành ngâm cuống hoa vào nước sạch ngay sau khi cắt nhằm
= giữ cho tế bào trương nước, hoa lâu héo
- làm tế bào co nguyên sinh, hoa nở chậm
- cung cấp năng lượng cho hoa
- làm chết vi khuẩn trên cánh hoa
> Nước là môi trường nhược trương, tế bào hút nước.
?ds Cùng một mẫu biểu bì được nhỏ lần lượt: (1) NaCl 3%; (2) nước cất; (3) NaCl 3%.
+ Sau bước 1, khí khổng khép lại. > Tế bào khí khổng mất nước.
+ Sau bước 2, tế bào trở lại gần như ban đầu nếu còn sống. > Phản co nguyên sinh.
+ Sau bước 3, tế bào lại co nguyên sinh. > Hiện tượng có thể lặp lại khi tế bào còn sống.
- Nếu ở bước 3 không co nữa, chắc chắn do muối hết tác dụng. > Nhiều khả năng tế bào đã chết.
?tl Thiết kế thí nghiệm xem dung dịch đường có gây co nguyên sinh như dung dịch muối không.
> Lấy các mảnh biểu bì từ cùng một lá. Lô 1: nước cất (đối chứng); lô 2, 3, 4: dung dịch sucrose loãng, vừa, đậm đặc. Để 5 phút, đếm số tế bào co trong 50 tế bào ở mỗi lô, lặp lại 3 lần. Dự đoán: dung dịch đường đậm đặc cũng gây co nguyên sinh vì là môi trường ưu trương. Kiểm tra lại tế bào còn sống bằng cách nhỏ nước cất để xem phản co.
""")
