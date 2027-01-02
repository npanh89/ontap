from thpt import bai
B = bai("sinh11", 26, "Thực hành: Nhân giống vô tính và thụ phấn cho cây", "🪴", """
🪴 | Giâm cành | Cắt, xử lí, cắm vào giá thể
🌳 | Chiết cành | Khoanh vỏ, bó bầu, cắt trồng
🔧 | Ghép | Ghép mắt, ghép cành
🌽 | Thụ phấn cho ngô | Thu phấn, rắc lên râu ngô
""", r"""
@@ I. Chuẩn bị và tiến hành
@ Hoạt động 1. Giâm cành
Sắp xếp các bước theo thứ tự.
% Bước 1 | Bước 2 | Bước 3 | Bước 4
* Chọn cành bánh tẻ khỏe, không sâu bệnh :: Bước 1
* Cắt đoạn 10–15 cm có 2–4 mắt, tỉa bớt lá, cắt vát gốc :: Bước 2
* Nhúng gốc vào dung dịch kích thích ra rễ, cắm nghiêng vào giá thể ẩm :: Bước 3
* Tưới giữ ẩm, che nắng, theo dõi đến khi ra rễ, nảy chồi :: Bước 4
! chú ý chiều của cành: đầu gốc cắm xuống đất, đầu ngọn hướng lên.
@ Hoạt động 2. Chiết cành
: a) Chọn cành [[khỏe, có nhiều ánh sáng, không quá già hay non|già, đã khô|non nhất ở ngọn]].
: b) Bóc khoanh vỏ dài khoảng [[1,5–3 cm|10–15 cm|20–30 cm]], cạo sạch lớp nhớt để loại bỏ [[tầng sinh mạch|mạch gỗ|lõi]], tránh vỏ liền lại.
: c) Bó bầu bằng đất trộn mùn ẩm, bọc nilon, buộc chặt [[hai đầu|ở giữa]].
: d) Khi rễ trong bầu chuyển màu [[vàng ngà|đen thối]] thì cắt cành đem trồng.
! rễ mọc từ mép vỏ phía trên vì chất hữu cơ và auxin từ lá xuống bị ứ lại ở đó.
@ Hoạt động 3. Ghép
% Ghép mắt | Ghép cành
* Rạch vỏ gốc ghép hình chữ T, luồn mắt ghép vào :: Ghép mắt
* Vót đoạn cành thành hình nêm, cắm vào khe chẻ của gốc :: Ghép cành
* Vật liệu ghép là một chồi kèm mảnh vỏ nhỏ :: Ghép mắt
* Cần áp khớp tầng sinh mạch của hai đoạn thân :: Ghép cành
! buộc chặt bằng dây ghép nhưng không quấn trùm lên mắt ghép.
@ Hoạt động 4. Thụ phấn cho ngô
Ngô có hoa đực (bông cờ) ở ngọn và hoa cái (bắp non có râu) ở nách lá.
% Bước 1 | Bước 2 | Bước 3
* Chọn thời điểm bông cờ tung phấn, râu ngô đã phun ra :: Bước 1
* Thu hạt phấn bằng cách rung bông cờ vào phễu hoặc túi giấy :: Bước 2
* Rắc hạt phấn lên râu ngô, bao bắp lại, ghi nhãn :: Bước 3
! nên thụ phấn vào khoảng 8–10 giờ sáng, trời khô ráo, lúc hạt phấn có sức sống tốt.
@@ II. Ghi kết quả và giải thích
@ Bài 1. Đọc bảng kết quả
Kết quả thụ phấn ngô (số liệu giả định).{{bang("Nhóm | Số bắp | Số hạt trung bình mỗi bắp;;Thụ phấn bổ sung | 10 | 420;;Thụ phấn tự nhiên | 10 | 350;;Bao kín bắp, không thụ phấn | 10 | 0")}}
: a) Nhóm bao kín không có hạt vì [[hạt phấn không đến được râu ngô|ngô không có hoa cái|noãn bị mất hết]].
: b) Thụ phấn bổ sung làm số hạt tăng [[20%|70%|12%]] so với tự nhiên.
: c) Mỗi sợi râu ngô là [[vòi nhụy|nhị|cánh hoa]] của một hoa cái. Mỗi hạt ngô ứng với [[một|hai|bốn]] noãn được thụ tinh.
@w Bài 2. Vì sao cành giâm bị héo?
Một nhóm giâm 20 cành, sau 5 ngày 15 cành bị héo. Nêu ít nhất ba nguyên nhân có thể và cách khắc phục.
> Để quá nhiều lá nên mất nước nhanh: tỉa bớt lá. Đặt nơi nắng gắt: che nắng, phun sương. Giá thể khô hoặc úng: tưới đủ ẩm, dùng giá thể thoát nước. Cành quá non hoặc quá già: chọn cành bánh tẻ. Cắm ngược chiều cành hoặc vết cắt dập: cắt bằng dao sắc, cắm đúng chiều.
@@ III. Vận dụng
@w Bài 3. Thu hạt phấn ngô ít bị thất thoát
Đề xuất một cách thu hạt phấn ngô hạn chế rơi vãi.
> Dùng túi giấy trùm kín bông cờ từ chiều hôm trước, buộc miệng túi. Sáng hôm sau uốn nhẹ bông cờ, rung để phấn rơi vào túi rồi mới cắt hoặc tháo túi. Cũng có thể rung bông cờ trên phễu bìa cứng có bịt vải thưa ở đáy để rắc trực tiếp lên râu ngô. Dùng phấn ngay, tránh để ẩm.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Khi giâm cành, đầu cành cắm vào đất phải là
= đầu gần gốc cây mẹ
- đầu gần ngọn
- đầu nào cũng được, kết quả như nhau
- phần giữa của cành
> Rễ hình thành ở đầu gốc, chồi ở đầu ngọn do tính phân cực của cành.
? Giá thể phù hợp để giâm cành là
= cát ẩm trộn tro trấu hoặc xơ dừa, thoát nước tốt
- đất sét nén chặt
- phân hóa học nguyên chất
- nước muối
> Giá thể cần tơi xốp, sạch, ẩm.
? Khi chiết cành, cần cạo sạch lớp tế bào bám trên lõi gỗ sau khi bóc vỏ để
= ngăn tầng sinh mạch tạo vỏ mới nối liền vết khoanh
- lấy hết nước trong mạch gỗ
- làm cành khô nhanh
- kích thích cành ra hoa
> Nếu vỏ liền lại, chất hữu cơ đi xuống bình thường và cành khó ra rễ.
? Rễ của cành chiết xuất hiện ở
= mép vỏ phía trên vết khoanh
- mép vỏ phía dưới vết khoanh
- đỉnh ngọn cành
- cuống lá
> Chất hữu cơ, auxin từ trên đi xuống bị giữ lại ở mép trên.
? Trong thời gian bầu chiết chưa ra rễ, cành vẫn sống nhờ
= mạch gỗ còn nguyên dẫn nước và khoáng từ cây mẹ
- mạch rây dẫn chất hữu cơ từ rễ lên
- bầu đất cung cấp toàn bộ nước
- lá ngừng thoát hơi nước
> Chỉ phần vỏ (có mạch rây) bị bóc.
? Khi ghép mắt, phần được ghép vào gốc là
= một chồi (mắt) kèm mảnh vỏ
- một đoạn rễ
- một bông hoa
- một chiếc lá không có chồi
> Mắt ghép phát triển thành cành mới mang đặc tính của cây cho mắt.
? Buộc chặt vị trí ghép nhằm
= giúp mô dẫn hai bên áp sát, mau liền
- ngăn nước từ gốc lên cành ghép
- làm chết phần gốc ghép
- ngăn quang hợp của gốc ghép
> Khi mô nối liền thì nước, khoáng, chất hữu cơ lưu thông được.
? Hoa đực của cây ngô tập trung ở
= bông cờ trên ngọn
- bắp non
- gốc thân
- râu ngô
> Ngô là cây đơn tính cùng gốc.
? Râu ngô là
= vòi nhụy và đầu nhụy của hoa cái
- nhị của hoa đực
- cánh hoa biến dạng
- rễ phụ
> Hạt phấn rơi trên râu ngô, nảy mầm và ống phấn đi dọc râu đến noãn.
? Thời điểm thích hợp để thụ phấn cho ngô là
= sáng sớm khô ráo, khoảng 8–10 giờ
- giữa trưa nắng gắt
- lúc trời mưa to
- nửa đêm
> Nắng nóng làm hạt phấn mất sức sống, mưa làm phấn vón, trôi.
? Cây thường được nhân giống bằng giâm cành là
= sắn
- ngô
- lúa
- đậu xanh
> Trồng sắn bằng đoạn thân (hom sắn).
? Yêu cầu an toàn khi dùng dao ghép là
= cắt theo hướng ra xa cơ thể, đeo găng bảo hộ
- để lưỡi dao hướng vào lòng bàn tay
- dùng dao cùn để không bị thương
- chuyền dao cho bạn bằng cách ném
> Dao cùn dễ trượt và làm dập mô.
?ds Xét kĩ thuật giâm và chiết cành.
+ Cành giâm cần tỉa bớt lá. > Giảm mất nước khi chưa có rễ.
- Cành chiết được cắt khỏi cây mẹ rồi mới cho ra rễ. > Đó là cách làm của giâm cành.
+ Kích thích tố ra rễ dùng được cho cả hai phương pháp. > Auxin kích thích hình thành rễ bất định.
- Cành càng già thì càng dễ ra rễ. > Cành quá già khả năng phân chia kém.
?ds Xét thụ phấn cho ngô.
+ Một hạt phấn rơi lên râu ngô có thể tạo một hạt ngô. > Mỗi râu dẫn tới một noãn.
+ Thụ phấn bổ sung có ích khi trời lặng gió. > Ngô thụ phấn chủ yếu nhờ gió.
- Bắp ngô thiếu hạt ở đầu bắp do quá nhiều hạt phấn. > Thường do các râu phun muộn không nhận được phấn.
- Hoa đực và hoa cái của ngô mọc trên hai cây khác nhau. > Chúng ở trên cùng một cây.
?tl Trình bày các bước chiết cành.
> Chọn cành khỏe, đường kính khoảng 1–2 cm. Khoanh và bóc vỏ dài 1,5–3 cm, cạo sạch tầng sinh mạch, để khô bớt nhựa, có thể bôi thuốc kích thích ra rễ ở mép trên. Bó bầu đất trộn mùn ẩm quanh vết khoanh, bọc nilon, buộc chặt hai đầu. Khi rễ dài, màu vàng ngà thì cưa dưới bầu, tỉa bớt lá, trồng vào chậu hoặc vườn ươm.
?tl Nêu các bước ghép mắt chữ T.
> Rạch vỏ gốc ghép hình chữ T ở đoạn thân nhẵn, tách nhẹ vỏ. Cắt mắt ghép gồm chồi và một mảnh vỏ hình khiên. Luồn mắt ghép vào khe chữ T cho khít. Quấn dây từ dưới lên, chừa mắt ghép. Sau 15–20 ngày mở dây kiểm tra, nếu mắt còn xanh thì cắt ngọn gốc ghép phía trên vết ghép.
# lt | Luyện tập tổng hợp | Trung bình | 30
? Một cành chiết sau 2 tháng không ra rễ, bóc ra thấy vỏ đã nối liền. Lỗi kĩ thuật là
= không cạo sạch tầng sinh mạch hoặc khoanh vỏ quá ngắn
- bó bầu quá chặt ở hai đầu
- chọn cành có nhiều lá
- bôi kích thích tố ở mép trên
> Vỏ liền lại thì chất hữu cơ không ứ lại để tạo rễ.
? Sau khi ghép mắt 20 ngày, mắt ghép chuyển màu đen, khô. Kết luận là
= mắt ghép đã chết, cần ghép lại ở vị trí khác
- mắt ghép sắp nảy chồi
- cần cắt bỏ gốc ghép ngay
- gốc ghép đã đổi gene
> Mắt sống có màu xanh tươi, cuống lá còn lại dễ rụng khi chạm nhẹ.
? Muốn lai ngô giống A (làm mẹ) với ngô giống B (làm bố), cần
= cắt bỏ bông cờ cây A, bao bắp A, rồi rắc phấn của B lên râu A
- cắt bỏ bắp của cây A và bông cờ của cây B
- trồng lẫn A và B để gió tự thụ phấn
- rắc phấn của A lên râu của A
> Loại bỏ nguồn phấn của A để tránh tự thụ phấn.
? Với cây khó ra rễ khi giâm, biện pháp hiệu quả hơn là
= xử lí auxin hoặc chuyển sang chiết, ghép
- tăng lượng phân đạm vào gốc cành giâm
- để cành khô một tuần trước khi cắm
- cắm cành vào nước nóng
> Auxin kích thích tạo rễ bất định.
? Vì sao bao bắp ngô lại sau khi thụ phấn bằng tay?
= Tránh hạt phấn lạ rơi vào, bảo đảm nguồn phấn đã chọn
- Giúp râu ngô quang hợp
- Ngăn thụ tinh xảy ra
- Giảm nước trong hạt
> Quan trọng khi lai giống có chủ đích.
? Chỉ tiêu phù hợp để đánh giá thí nghiệm giâm cành là
= tỉ lệ cành sống, tỉ lệ ra rễ, số chồi mới
- chiều cao cây mẹ
- màu sắc của chậu
- số quả trên cây mẹ
> Chỉ tiêu phải phản ánh kết quả nhân giống.
? Dùng thân hành tây, lá cây sống đời trong bài thực hành cho thấy
= cây con có thể mọc từ nhiều cơ quan sinh dưỡng khác nhau
- mọi cây đều phải nhân giống bằng lá
- chỉ rễ mới tạo được cây con
- lá là cơ quan sinh sản hữu tính
> Tế bào ở nhiều cơ quan có khả năng phân chia, phân hóa lại.
? Thời vụ giâm, chiết cành thường chọn mùa xuân hoặc đầu mùa mưa vì
= nhiệt độ, độ ẩm thuận lợi cho ra rễ
- cây không quang hợp vào mùa này
- cây đang ngủ nghỉ sâu
- không có sâu bệnh vào mùa này
> Cành ít mất nước, tế bào phân chia mạnh.
?ds Một nhóm so sánh giâm cành và chiết cành ở cây chanh, mỗi cách 30 cành. Kết quả: giâm 15 cành sống, chiết 27 cành sống.
+ Tỉ lệ thành công của giâm cành là 50%. > 15 : 30 = 50%.
+ Tỉ lệ thành công của chiết cành là 90%. > 27 : 30 = 90%.
- Cây con từ giâm cành có kiểu gene khác cây chiết từ cùng cây mẹ. > Cả hai đều giống cây mẹ.
+ Chiết cành có tỉ lệ sống cao hơn vì cành vẫn được cây mẹ cấp nước. > Mạch gỗ còn nguyên trong khi chờ ra rễ.
?ds Xét vườn ngô bị mưa kéo dài đúng lúc trổ cờ, phun râu.
+ Bắp ngô có thể bị khuyết hạt. > Nhiều noãn không được thụ tinh.
+ Có thể khắc phục bằng cách thụ phấn bổ sung khi tạnh ráo. > Thu phấn rồi rắc lên râu.
- Nên phun thêm nước lên bông cờ để tăng tung phấn. > Phấn ẩm bị vón cục, vỡ.
- Hạt ngô vẫn hình thành đầy đủ nhờ sinh sản vô tính. > Hạt ngô cần thụ tinh.
?so Một bông cờ tung khoảng 20 triệu hạt phấn. Một bắp có 400 noãn. Về lí thuyết, số hạt phấn của một bông cờ gấp số noãn của một bắp bao nhiêu nghìn lần? | 50 | nghìn lần
> 20 000 000 : 400 = 50 000 = 50 nghìn (lần).
?so Cần 360 cây giống bằng cách giâm cành với tỉ lệ thành công 80%. Phải giâm ít nhất bao nhiêu cành? | 450 | cành
> 360 : 80% = 450 (cành).
?tl So sánh ưu, nhược điểm của giâm cành và ghép cành.
> Giâm cành: đơn giản, rẻ, nhanh tạo nhiều cây; nhưng bộ rễ nông, không áp dụng được cho cây khó ra rễ. Ghép cành: kết hợp rễ khỏe của gốc ghép với đặc tính tốt của cành ghép, nhanh ra quả; nhưng cần kĩ thuật, cần gốc ghép cùng loài hoặc họ hàng gần, tốn công hơn.
?tl Vì sao thụ phấn nhân tạo giúp tăng năng suất cây trồng?
> Thụ phấn tự nhiên phụ thuộc gió, côn trùng, thời tiết nên nhiều noãn không được thụ tinh. Thụ phấn nhân tạo đưa đủ hạt phấn có sức sống tốt đến đầu nhụy đúng lúc, tăng số noãn được thụ tinh, tăng tỉ lệ đậu quả, số hạt và chất lượng quả. Ngoài ra còn chủ động chọn nguồn phấn để lai tạo giống.
# nc | Bài tập vận dụng | Nâng cao | 20
? Cành xoài cát ghép trên gốc xoài rừng. Mục đích của việc dùng gốc xoài rừng là
= tận dụng bộ rễ khỏe, chịu hạn, kháng bệnh
- làm quả mang vị của xoài rừng
- tạo giống lai giữa hai loại xoài
- giúp cành ghép không cần lá
> Gốc ghép ảnh hưởng đến sức sống, không làm đổi kiểu gene cành ghép.
? Một cây hồng có ba màu hoa trên cùng một gốc được tạo ra dễ nhất bằng cách
= ghép mắt của ba giống hoa khác màu lên cùng một gốc
- tưới ba loại phân khác nhau
- giâm ba cành cùng giống vào một chậu
- thụ phấn bằng ba loại hạt phấn cho một hoa
> Mỗi mắt ghép giữ kiểu gene riêng nên cho màu hoa riêng.
?ds Một nhóm thử ba chiều dài khoanh vỏ khi chiết ổi: 0,5 cm; 2 cm; 6 cm. Tỉ lệ ra rễ sau 45 ngày: 20%; 85%; 60% (số liệu giả định).
+ Khoanh vỏ 2 cm cho kết quả tốt nhất trong ba mức. > 85% là cao nhất.
+ Khoanh 0,5 cm cho kết quả thấp có thể do vỏ liền lại. > Khoảng cách ngắn nên mô sẹo dễ nối hai mép.
- Kết quả chứng tỏ 2 cm là chiều dài tối ưu cho mọi loài cây. > Chỉ thử với ổi và ba mức chiều dài.
- Chênh lệch giữa mức cao nhất và thấp nhất là 40 điểm phần trăm. > 85 − 20 = 65 (điểm phần trăm).
?so Một cây mẹ có 24 cành đủ tiêu chuẩn chiết, mỗi lần chỉ nên chiết không quá 25% số cành để cây không suy yếu, tỉ lệ ra rễ trung bình cho phép thu trọn số cành. Một năm chiết 2 lần (mỗi lần cây lại có 24 cành đạt chuẩn) thì thu được tối đa bao nhiêu cây giống? | 12 | cây
> Mỗi lần: 24 · 25% = 6 (cành). Hai lần: 6 · 2 = 12 (cây).
?tl Thiết kế thí nghiệm chứng minh auxin giúp cành giâm hoa hồng ra rễ nhanh hơn. Nêu rõ biến độc lập, biến phụ thuộc, biến kiểm soát.
> Biến độc lập: nồng độ auxin (0 và một số nồng độ, ví dụ 50, 100, 200 mg/L). Biến phụ thuộc: tỉ lệ cành ra rễ, số rễ, chiều dài rễ sau 3 tuần. Biến kiểm soát: giống cây, tuổi và chiều dài cành, số lá, giá thể, độ ẩm, ánh sáng, thời gian ngâm. Mỗi lô ít nhất 20 cành, lặp lại 3 lần; so sánh trung bình giữa các lô với đối chứng 0 mg/L.
?tl Trường em có vườn cây ăn quả ít hoa đậu quả. Lập kế hoạch tìm nguyên nhân và biện pháp cải thiện liên quan đến thụ phấn.
> Khảo sát: số hoa, tỉ lệ đậu quả, số lượt côn trùng đến hoa, thời tiết khi hoa nở, hoa đơn tính hay lưỡng tính, có cây cho phấn hay không. Thử nghiệm: đánh dấu hai nhóm hoa, một nhóm thụ phấn bằng tay, một nhóm để tự nhiên, so sánh tỉ lệ đậu quả. Nếu nhóm thụ phấn tay cao hơn rõ rệt thì nguyên nhân là thiếu thụ phấn. Biện pháp: trồng hoa thu hút ong, không phun thuốc trừ sâu khi hoa nở, đặt tổ ong, trồng xen cây cho phấn, thụ phấn bổ sung.
""")
