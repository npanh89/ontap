from thpt import bai
B = bai("sinh11", 21, "Thực hành: Bấm ngọn, tỉa cành, xử lí kích thích tố và tính tuổi cây", "✂️", """
✂️ | Bấm ngọn | Phá ưu thế ngọn, cây ra nhiều nhánh
🌲 | Tỉa cành | Tập trung chất dinh dưỡng
💧 | Xử lí kích thích tố | Pha nồng độ, ngâm cành giâm
🪵 | Tính tuổi cây | Đếm vòng gỗ
""", r"""
@@ I. Chuẩn bị và tiến hành
@ Hoạt động 1. Bấm ngọn
Dùng hai nhóm cây rau (mồng tơi, rau đay, bí…) cùng giống, cùng tuổi, trồng trong điều kiện như nhau.
: a) Nhóm thí nghiệm được [[cắt bỏ chồi ngọn|cắt bỏ rễ|che tối]], nhóm đối chứng [[để nguyên|cắt bỏ cả thân|ngừng tưới]].
: b) Cần cắt phía trên một số đốt thân đã có [[chồi nách|hoa|rễ phụ]] để cây ra nhánh.
: c) Sau 1–2 tuần, đếm [[số nhánh mới|số rễ|số hoa bị rụng]] của mỗi cây và lấy trung bình.
: d) Dự đoán: nhóm bấm ngọn có số nhánh [[nhiều hơn|ít hơn|bằng]] nhóm đối chứng.
! dùng kéo sắc, sạch; cắt vát, gọn để cây chóng lành và hạn chế nấm bệnh.
@ Hoạt động 2. Tỉa cành
% Nên tỉa | Nên giữ
* Cành sâu bệnh, cành khô :: Nên tỉa
* Cành khỏe, nhận đủ ánh sáng :: Nên giữ
* Cành mọc dày, che khuất lẫn nhau :: Nên tỉa
* Chồi vượt mọc từ gốc ghép :: Nên tỉa
! tỉa cành giúp tán thông thoáng, chất dinh dưỡng tập trung cho cành mang hoa, quả.
@ Hoạt động 3. Xử lí kích thích tố cho cành giâm
Sắp xếp các bước theo thứ tự.
% Bước 1 | Bước 2 | Bước 3 | Bước 4
* Pha dung dịch auxin theo nồng độ hướng dẫn :: Bước 1
* Cắt cành bánh tẻ 10–15 cm, bỏ bớt lá, cắt vát gốc :: Bước 2
* Ngâm gốc cành vào dung dịch; lô đối chứng ngâm nước sạch :: Bước 3
* Cắm cành vào giá thể ẩm, sau 2–3 tuần đếm số rễ :: Bước 4
! nồng độ cao thì ngâm nhanh, nồng độ thấp thì ngâm lâu hơn. Luôn đọc kĩ hướng dẫn trên bao bì.
@ Hoạt động 4. Tính tuổi cây
: a) Quan sát mặt cắt ngang thân gỗ gần gốc, mỗi vòng gỗ gồm một phần [[sáng|xanh]] và một phần [[sẫm|trong suốt]].
: b) Đếm vòng từ [[tâm ra ngoài|lá xuống rễ|vỏ sang cành]].
: c) Số vòng gỗ xấp xỉ [[số năm tuổi của cây|số cành của cây|số mét chiều cao]].
! dùng giấy nhám mài phẳng mặt cắt, thấm nước và dùng kính lúp để thấy vòng gỗ rõ hơn.
@@ II. Ghi kết quả và giải thích
@ Bài 1. Xử lí số liệu
Kết quả giâm cành hoa hồng sau 3 tuần (số liệu giả định).{{bang("Lô | Số cành | Số cành ra rễ | Số rễ trung bình mỗi cành;;Nước sạch | 20 | 8 | 3;;Auxin nồng độ phù hợp | 20 | 17 | 9;;Auxin nồng độ quá cao | 20 | 2 | 1")}}
: a) Tỉ lệ ra rễ ở lô nước sạch là [[40%|8%|20%]].
: b) Tỉ lệ ra rễ ở lô auxin phù hợp là [[85%|17%|45%]].
: c) So với lô đối chứng, số rễ trung bình ở lô auxin phù hợp gấp [[3 lần|2 lần|6 lần]].
: d) Nồng độ auxin quá cao [[ức chế|kích thích mạnh|không ảnh hưởng]] sự ra rễ.
@w Bài 2. Giải thích kết quả bấm ngọn
Trình bày cơ chế làm cây ra nhiều nhánh sau khi bấm ngọn.
> Chồi ngọn sản sinh auxin, vận chuyển xuống dưới ức chế chồi nách. Khi cắt ngọn, lượng auxin từ trên xuống giảm, cytokinin từ rễ lên phát huy tác dụng, chồi nách phát triển thành nhánh. Chất dinh dưỡng cũng tập trung cho các chồi nách.
@@ III. Vận dụng
@w Bài 3. Bấm ngọn cây mồng tơi
Cây mồng tơi có ba đốt thân tính từ gốc. Bạn Nam bấm sát gốc, dưới cả ba đốt, rồi chờ cây ra nhánh. Kết quả có như mong muốn không? Vì sao?
> Khó có kết quả. Nhánh mọc từ chồi nách ở các đốt thân. Cắt dưới các đốt đã bỏ hết chồi nách và lá nên cây không còn chỗ mọc nhánh và không quang hợp được, có thể chết. Nên cắt phía trên đốt thứ hai hoặc thứ ba để giữ lại chồi nách và vài lá.
@w Bài 4. Đếm vòng gỗ ở thân hay ở cành?
Để xác định tuổi cây, nên đếm vòng gỗ ở gốc thân chính hay ở cành? Giải thích.
> Nên đếm ở gốc thân chính vì phần này hình thành sớm nhất, có đủ số vòng từ khi cây còn nhỏ. Cành mọc sau nên số vòng ít hơn tuổi cây.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Mục đích của bấm ngọn ở cây rau ăn lá là
= kích thích cây ra nhiều nhánh, nhiều lá
- làm cây cao nhanh hơn
- làm cây ra hoa ngay
- giúp rễ hút nhiều nước hơn lá cần
> Loại bỏ ưu thế ngọn để chồi bên phát triển.
? Cơ sở khoa học của bấm ngọn là
= loại bỏ nguồn auxin ở chồi ngọn đang ức chế chồi bên
- bổ sung ethylene cho chồi bên
- tăng cường độ ánh sáng cho rễ
- làm tăng số lượng mô phân sinh bên trong lá
> Auxin từ chồi ngọn gây ưu thế ngọn.
? Khi bấm ngọn, vị trí cắt thích hợp là
= phía trên đốt thân có chồi nách khỏe
- sát mặt đất, dưới mọi đốt thân
- giữa rễ và thân
- ở cuống lá già
> Chồi nách còn lại sẽ phát triển thành nhánh.
? Tỉa cành cho cây ăn quả nhằm
= tạo tán thông thoáng, tập trung dinh dưỡng cho cành quả
- giảm diện tích rễ
- làm cây ngừng sinh trưởng thứ cấp
- tăng số sâu bệnh tự nhiên
> Cành thừa, cành bệnh tiêu tốn chất dinh dưỡng và che ánh sáng.
? Kích thích tố dùng để xử lí cành giâm thường thuộc nhóm
= auxin
- ethylene
- abscisic acid
- chất ức chế sinh trưởng
> Ví dụ IBA, NAA, IAA kích thích tạo rễ bất định.
? Cành dùng để giâm nên là
= cành bánh tẻ, không sâu bệnh
- cành già hóa gỗ hoàn toàn
- ngọn non còn mềm, mọng nước
- cành khô
> Cành bánh tẻ còn khả năng phân chia tốt và đủ chất dự trữ.
? Vì sao cần bỏ bớt lá của cành giâm?
= Giảm thoát hơi nước khi chưa có rễ
- Tăng thoát hơi nước để hút nước nhanh
- Giúp cành không quang hợp nữa
- Tránh ánh sáng chiếu vào đất
> Cành chưa có rễ hút nước kém, nhiều lá thì cành mau héo.
? Lô đối chứng trong thí nghiệm xử lí kích thích tố được ngâm trong
= nước sạch
- dung dịch auxin nồng độ gấp đôi
- cồn 90°
- nước muối bão hòa
> Đối chứng chỉ khác ở chỗ không có kích thích tố.
? Để ước tính tuổi của cây gỗ đã bị cưa, ta đếm
= số vòng gỗ trên mặt cắt gốc thân
- số cành lớn
- số lá trên một cành
- số rễ cọc
> Mỗi năm cây thường tạo một vòng gỗ gồm phần sáng và phần sẫm.
? Vòng gỗ được tạo ra do hoạt động của
= tầng sinh mạch
- tầng sinh bần
- mô phân sinh đỉnh
- mô phân sinh lóng
> Tầng sinh mạch tạo mạch gỗ thứ cấp vào phía trong.
? Loại cây nào không thể tính tuổi bằng cách đếm vòng gỗ?
= Cây dừa
- Cây thông
- Cây bạch đàn
- Cây lim
> Dừa là cây Một lá mầm, không có tầng sinh mạch nên không tạo vòng gỗ.
? Khi làm việc với kích thích tố, biện pháp an toàn cần thực hiện là
= đeo găng tay, pha đúng liều, rửa tay sau khi làm
- nếm thử dung dịch để kiểm tra nồng độ
- đổ dung dịch thừa xuống ao cá
- dùng chai nước uống để đựng, không dán nhãn
> Hóa chất phải có nhãn, để xa thực phẩm và thu gom đúng quy định.
?ds Xét thí nghiệm bấm ngọn.
+ Các cây ở hai nhóm cần cùng giống, cùng tuổi. > Để loại trừ khác biệt ban đầu.
- Nhóm đối chứng cũng được bấm ngọn. > Nhóm đối chứng để nguyên ngọn.
+ Nên đếm số nhánh ở nhiều cây rồi tính trung bình. > Giảm sai số.
- Kết quả có ngay sau một ngày. > Chồi bên cần khoảng 1–2 tuần để phát triển.
?ds Xét cách tính tuổi cây.
+ Nên đếm vòng ở mặt cắt gần gốc. > Phần gốc có đủ số vòng nhất.
- Vòng gỗ rộng chứng tỏ năm đó khô hạn. > Vòng rộng cho thấy điều kiện thuận lợi.
+ Có thể dùng khoan lấy lõi gỗ nhỏ để đếm vòng mà không chặt cây. > Khoan tăng trưởng lấy mẫu từ vỏ vào tâm.
- Cây ở mọi vùng khí hậu đều có vòng gỗ rõ như nhau. > Nơi khí hậu ít thay đổi theo mùa, vòng gỗ khó phân biệt.
?tl Nêu các bước thí nghiệm chứng minh tác dụng của auxin lên sự ra rễ của cành giâm.
> Pha dung dịch auxin đúng nồng độ; cắt các cành bánh tẻ cùng cây, cùng chiều dài, bỏ bớt lá; chia hai lô đều nhau, lô 1 ngâm gốc trong auxin, lô 2 ngâm nước sạch cùng thời gian; cắm vào giá thể ẩm như nhau; sau 2–3 tuần nhổ nhẹ, rửa, đếm số cành ra rễ và số rễ; so sánh, kết luận.
?tl Vì sao cần dùng dụng cụ sắc và sạch khi bấm ngọn, tỉa cành?
> Dụng cụ sắc tạo vết cắt gọn, ít dập mô nên mau liền. Dụng cụ sạch hạn chế lây nấm, vi khuẩn, virus từ cây bệnh sang cây khỏe.
# lt | Luyện tập tổng hợp | Trung bình | 30
? Không nên bấm ngọn cây nào sau đây?
= Cây bạch đàn lấy gỗ
- Cây rau muống
- Cây hoa cúc nhiều bông
- Cây bí lấy ngọn
> Cây lấy gỗ cần thân thẳng, dài nên giữ ngọn.
? Sau khi bấm ngọn, hai chồi nách trên cùng thường mọc mạnh nhất, các chồi phía dưới mọc yếu. Nguyên nhân là
= chồi trên phát triển, lại tạo auxin ức chế chồi dưới
- chồi dưới không có tế bào sống
- chồi trên gần rễ hơn
- chồi dưới nhận quá nhiều ánh sáng
> Ưu thế ngọn được thiết lập lại ở chồi trên cùng.
? Một nhóm ngâm cành giâm vào auxin nồng độ cao gấp 20 lần hướng dẫn, gốc cành thối đen. Giải thích đúng là
= nồng độ auxin quá cao gây ức chế, hại tế bào
- auxin là chất dinh dưỡng nên vi khuẩn phát triển mạnh
- cành giâm không cần auxin nên bị thừa nước
- auxin làm cành ra hoa thay vì ra rễ
> Hormone chỉ có lợi trong khoảng nồng độ thích hợp.
? Từ dung dịch auxin gốc 1 000 mg/L, muốn có 500 mL dung dịch 100 mg/L cần lấy
= 50 mL dung dịch gốc rồi thêm nước đến 500 mL
- 100 mL dung dịch gốc rồi thêm nước đến 500 mL
- 5 mL dung dịch gốc rồi thêm nước đến 500 mL
- 500 mL dung dịch gốc rồi đun cạn
> `V1` = 100 · 500 : 1 000 = 50 (mL).
? Hai cây thông bị cưa ở cùng độ cao sát gốc: cây A có 40 vòng, đường kính 30 cm; cây B có 25 vòng, đường kính 38 cm. Kết luận đúng là
= cây A nhiều tuổi hơn nhưng lớn chậm hơn cây B
- cây B nhiều tuổi hơn vì to hơn
- hai cây bằng tuổi nhau
- cây A lớn nhanh hơn cây B
> Tuổi dựa vào số vòng, không dựa vào đường kính.
? Giá thể giâm cành cần có đặc điểm
= tơi xốp, giữ ẩm, thoát nước tốt
- nén chặt, ngập nước
- khô hoàn toàn
- chứa nhiều phân bón hóa học
> Thoáng khí giúp mô sẹo hô hấp, ẩm giúp cành không héo, tránh thối.
? Nếu bấm ngọn cả hai nhóm cây rồi bôi auxin lên vết cắt của một nhóm thì nhóm bôi auxin
= ra ít nhánh hơn
- ra nhiều nhánh hơn
- có số nhánh như nhau
- mọc ngọn mới ngay tại vết cắt
> Auxin thay thế chồi ngọn, tiếp tục ức chế chồi bên.
? Số liệu cần ghi để so sánh hiệu quả của các nồng độ kích thích tố là
= tỉ lệ cành ra rễ, số rễ và chiều dài rễ trung bình
- màu của chậu trồng
- số lần thay nước trong tuần
- khối lượng của kéo cắt cành
> Chỉ tiêu phải đo được và phản ánh trực tiếp sự ra rễ.
?ds Một nhóm bấm ngọn 10 cây rau đay, để nguyên 10 cây. Sau 2 tuần, số nhánh trung bình: nhóm bấm 4,2; nhóm để nguyên 1,2.
+ Nhóm bấm ngọn có số nhánh gấp 3,5 lần nhóm đối chứng. > 4,2 : 1,2 = 3,5.
+ Tổng số nhánh của nhóm bấm ngọn là 42. > 4,2 · 10 = 42.
- Kết quả chứng tỏ chồi ngọn kích thích chồi bên phát triển. > Ngược lại, chồi ngọn ức chế chồi bên.
- Chiều cao trung bình của nhóm bấm ngọn chắc chắn lớn hơn nhóm đối chứng. > Mất ngọn nên cây thường thấp hơn trong thời gian đầu.
?ds Xét thí nghiệm ngâm cành với 5 nồng độ auxin: 0, 50, 100, 200, 400 mg/L. Số rễ trung bình lần lượt là 3, 6, 10, 7, 2 (số liệu giả định).
+ Nồng độ 100 mg/L cho kết quả tốt nhất trong các nồng độ đã thử. > 10 rễ là giá trị lớn nhất.
+ Lô 0 mg/L là đối chứng. > Lô này không có auxin.
- Càng tăng nồng độ, số rễ càng tăng. > Từ 100 lên 400 mg/L số rễ giảm.
+ Ở 400 mg/L, auxin gây ức chế ra rễ. > 2 rễ, ít hơn cả đối chứng (3 rễ).
?so Cần pha 250 mL dung dịch IBA 200 mg/L từ IBA tinh khiết. Khối lượng IBA cần cân là bao nhiêu mg? | 50 | mg
> 200 · 0,25 = 50 (mg).
?so Một khúc gỗ có bán kính 18 cm với 24 vòng gỗ. Bề rộng trung bình mỗi vòng là bao nhiêu mm? | 7.5 | mm
> 180 : 24 = 7,5 (mm).
?so Giâm 60 cành, có 51 cành ra rễ. Tỉ lệ ra rễ là bao nhiêu phần trăm? | 85 | %
> 51 : 60 · 100% = 85%.
?tl Thiết kế bảng ghi số liệu cho thí nghiệm bấm ngọn trong 3 tuần và nêu cách tính kết quả.
> Bảng có các cột: nhóm (bấm ngọn, đối chứng), số thứ tự cây, số nhánh tuần 1, tuần 2, tuần 3, chiều cao tuần 3. Mỗi nhóm ít nhất 5–10 cây. Tính số nhánh trung bình mỗi nhóm = tổng số nhánh : số cây, rồi so sánh hai nhóm, có thể vẽ biểu đồ cột.
?tl Vì sao nên tỉa cành vào thời điểm trời khô ráo và sau khi thu hoạch quả?
> Trời khô ráo giúp vết cắt mau khô, ít nhiễm nấm, vi khuẩn. Sau thu hoạch, cây không còn nuôi quả, tỉa cành giúp cây tập trung dinh dưỡng tạo cành mới mang hoa, quả cho vụ sau, không làm giảm sản lượng vụ này.
# nc | Bài tập vận dụng | Nâng cao | 20
? Một khúc gỗ có 20 vòng, trong đó vòng thứ 12 đến 14 tính từ tâm rất hẹp. Cây bị chặt năm 2024 (vòng 20 ứng với năm 2024). Đợt hạn hán kéo dài có thể xảy ra vào
= 2016–2018
- 2012–2014
- 2018–2020
- 2004–2006
> Vòng n ứng với năm 2024 − (20 − n). Vòng 12: 2016; vòng 14: 2018.
? Muốn biết bấm ngọn làm tăng năng suất lá hay không, chỉ tiêu cần so sánh là
= tổng khối lượng lá thu được của mỗi nhóm trong cùng thời gian
- chiều cao của cây ngay sau khi bấm
- số nhánh ở một cây bất kì
- màu của lá già
> Nhiều nhánh chưa chắc nhiều lá, cần đo trực tiếp sản phẩm thu hoạch.
?ds So sánh hai cách xử lí cành giâm: (A) nhúng nhanh 5 giây trong auxin 1 000 mg/L; (B) ngâm 12 giờ trong auxin 50 mg/L. Cả hai đều cho tỉ lệ ra rễ 90%.
+ Hiệu quả phụ thuộc cả nồng độ và thời gian xử lí. > Nồng độ cao cần thời gian ngắn.
+ Cách A phù hợp khi cần xử lí nhanh số lượng lớn cành. > Mỗi cành chỉ cần vài giây.
- Ngâm 12 giờ trong auxin 1 000 mg/L sẽ cho kết quả tốt hơn nhiều. > Nồng độ cao, thời gian dài dễ gây độc.
- Không cần lô đối chứng vì hai cách cho kết quả như nhau. > Vẫn cần đối chứng để biết auxin có tác dụng thật.
?so Pha loãng dung dịch A (2 000 mg/L) để có 1 lít dung dịch 50 mg/L. Thể tích dung dịch A cần lấy là bao nhiêu mL? | 25 | mL
> `V1` = 50 · 1 000 : 2 000 = 25 (mL).
?tl Một bạn kết luận "auxin giúp cành giâm ra rễ tốt hơn" khi chỉ làm với 2 cành mỗi lô và cành hai lô lấy từ hai cây khác nhau. Hãy chỉ ra điểm chưa chặt chẽ và cách sửa.
> Số mẫu quá ít nên kết quả có thể do ngẫu nhiên. Cành từ hai cây khác nhau có kiểu gene, tuổi, sức sống khác nhau nên không biết khác biệt do auxin hay do nguồn cành. Sửa: dùng ít nhất 20 cành mỗi lô, lấy từ cùng một cây hoặc trộn đều rồi chia ngẫu nhiên; giữ giá thể, nước, ánh sáng như nhau; lặp lại thí nghiệm ít nhất 3 lần.
?tl Em được giao chăm sóc hàng cây hoa giấy trước cổng trường để có tán tròn, nhiều hoa. Lập kế hoạch bấm ngọn, tỉa cành trong một năm.
> Đầu vụ: cắt tạo khung, bỏ cành khô, cành bệnh, cành mọc ngược vào trong. Khi cành mới dài 20–30 cm thì bấm ngọn để ra nhiều nhánh, lặp lại 2–3 lần cho tán tròn. Trước thời điểm muốn có hoa khoảng 1,5–2 tháng ngừng bấm ngọn, giảm tưới nước và giảm đạm, tăng lân, kali để cây ra hoa. Sau khi hoa tàn, tỉa nhẹ cành đã ra hoa, bón phân phục hồi. Luôn đeo găng tay vì cây có gai, khử trùng kéo.
""")
