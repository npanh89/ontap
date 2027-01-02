from thpt import bai
B = bai("sinh11", 25, "Sinh sản ở thực vật", "🌺", """
🍃 | Sinh sản vô tính | Bằng bào tử, sinh dưỡng
✂️ | Nhân giống vô tính | Giâm, chiết, ghép, nuôi cấy mô
🌺 | Sinh sản hữu tính | Hoa, thụ phấn, thụ tinh kép
🍎 | Quả và hạt | Hình thành, phát tán
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Sinh sản vô tính ở thực vật
% Bào tử | Thân rễ, thân bò | Thân củ | Rễ củ | Lá
* Rêu, dương xỉ :: Bào tử
* Cỏ gấu, gừng, rau má :: Thân rễ, thân bò
* Khoai tây :: Thân củ
* Khoai lang :: Rễ củ
* Cây thuốc bỏng :: Lá
! sinh sản sinh dưỡng tạo cây con từ cơ quan sinh dưỡng (rễ, thân, lá) của cây mẹ, có kiểu gene giống cây mẹ.
@ Hoạt động 2. Các phương pháp nhân giống vô tính
% Giâm | Chiết | Ghép | Nuôi cấy mô
* Cắt đoạn cành cắm xuống đất ẩm cho ra rễ :: Giâm
* Bóc khoanh vỏ, bó bầu đất cho ra rễ khi cành còn trên cây mẹ :: Chiết
* Gắn cành hoặc mắt của cây này lên gốc cây khác :: Ghép
* Nuôi tế bào, mô trong ống nghiệm với môi trường vô trùng :: Nuôi cấy mô
! nuôi cấy mô dựa trên tính toàn năng của tế bào thực vật.
@ Hoạt động 3. Cấu tạo hoa
% Đài hoa | Tràng hoa | Nhị | Nhụy
* Bảo vệ nụ, thường màu xanh :: Đài hoa
* Cánh hoa có màu sắc, hương thơm thu hút côn trùng :: Tràng hoa
* Gồm chỉ nhị và bao phấn, tạo hạt phấn :: Nhị
* Gồm đầu nhụy, vòi nhụy, bầu nhụy chứa noãn :: Nhụy
@ Hoạt động 4. Hình thành giao tử và thụ tinh kép
: a) Tế bào mẹ hạt phấn (2n) giảm phân tạo [[4|1|8]] tiểu bào tử đơn bội, mỗi tiểu bào tử nguyên phân tạo một [[hạt phấn|noãn|hạt]].
: b) Tế bào mẹ đại bào tử giảm phân tạo 4 tế bào, trong đó [[1|4|3]] tế bào sống sót, nguyên phân [[3|1|2]] lần tạo túi phôi 8 nhân.
: c) Hạt phấn nảy mầm tạo ống phấn đưa [[hai tinh tử|một tinh tử|ba tinh tử]] vào túi phôi.
: d) Tinh tử thứ nhất kết hợp với trứng tạo [[hợp tử 2n|nhân tam bội 3n|phôi 3n]]; tinh tử thứ hai kết hợp với nhân cực tạo [[nhân tam bội 3n|hợp tử 2n|giao tử n]].
! thụ tinh kép chỉ có ở thực vật hạt kín.
@ Hoạt động 5. Sau thụ tinh
% Hạt | Quả | Phôi | Nội nhũ
* Noãn đã thụ tinh phát triển thành :: Hạt
* Bầu nhụy phát triển thành :: Quả
* Hợp tử phát triển thành :: Phôi
* Tế bào tam bội phát triển thành mô nuôi phôi :: Nội nhũ
@@ II. Luyện tập
@ Bài 1. Tự thụ phấn và thụ phấn chéo
% Tự thụ phấn | Thụ phấn chéo
* Hạt phấn rơi lên đầu nhụy của chính hoa đó :: Tự thụ phấn
* Ong mang phấn từ cây bưởi này sang cây bưởi khác :: Thụ phấn chéo
* Gió đưa phấn ngô từ cây này sang râu ngô cây khác :: Thụ phấn chéo
* Hạt phấn rơi lên nhụy của hoa khác trên cùng cây :: Tự thụ phấn
@ Bài 2. Hoa thích nghi với cách thụ phấn
% Nhờ sâu bọ | Nhờ gió
* Cánh hoa sặc sỡ, có hương thơm, mật ngọt :: Nhờ sâu bọ
* Hạt phấn nhỏ, nhẹ, nhiều; đầu nhụy dài, có lông :: Nhờ gió
* Hạt phấn to, có gai, dính :: Nhờ sâu bọ
@w Bài 3. Vì sao cần cắt bớt lá và buộc chặt khi ghép?
Giải thích hai thao tác: cắt bỏ lá ở cành ghép và buộc chặt mắt ghép, cành ghép vào gốc ghép.
> Cắt bỏ lá để giảm thoát hơi nước, tập trung nước và chất dinh dưỡng nuôi tế bào ở chỗ ghép. Buộc chặt để mô dẫn (tầng sinh mạch) của hai bên áp sát, tế bào dễ nối liền, dòng nước và chất dinh dưỡng thông suốt, tránh nhiễm bẩn.
@@ III. Vận dụng
@w Bài 4. Nhân giống cây lan quý
Một loài lan quý chỉ còn vài cây trong tự nhiên. Nên chọn phương pháp nhân giống nào? Nêu lí do.
> Nên nuôi cấy mô tế bào. Chỉ cần mẫu mô nhỏ nên không hại cây mẹ, tạo nhanh số lượng lớn cây con sạch bệnh, giữ nguyên kiểu gene. Cần kết hợp bảo vệ nơi sống và nhân giống bằng hạt để duy trì đa dạng di truyền.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Sinh sản sinh dưỡng là hình thức
= tạo cơ thể mới từ cơ quan sinh dưỡng của cây mẹ
- tạo cơ thể mới từ hợp tử
- tạo cơ thể mới từ hạt
- tạo cơ thể mới từ sự kết hợp hai giao tử
> Cơ quan sinh dưỡng gồm rễ, thân, lá.
? Thực vật nào sinh sản bằng bào tử?
= Dương xỉ
- Khoai tây
- Dâu tây
- Cây bưởi
> Rêu, dương xỉ có bào tử phát tán nhờ gió.
? Cây dâu tây sinh sản sinh dưỡng bằng
= thân bò
- rễ củ
- lá
- thân củ
> Mỗi đốt của thân bò chạm đất có thể ra rễ thành cây mới.
? Phương pháp bóc một khoanh vỏ ở cành rồi bó đất ẩm cho ra rễ là
= chiết cành
- giâm cành
- ghép cành
- nuôi cấy mô
> Cành ra rễ khi còn trên cây mẹ, sau đó mới cắt đem trồng.
? Cơ sở khoa học của nuôi cấy mô tế bào thực vật là
= tính toàn năng của tế bào
- khả năng giảm phân của tế bào sinh dưỡng
- khả năng quang hợp của rễ
- thụ tinh kép
> Mỗi tế bào sống chứa đủ thông tin di truyền để phát triển thành cây hoàn chỉnh.
? Cơ quan sinh sản hữu tính của thực vật hạt kín là
= hoa
- rễ
- lá
- thân
> Hoa chứa nhị (tạo hạt phấn) và nhụy (chứa noãn).
? Thụ phấn là
= quá trình hạt phấn từ nhị đến tiếp xúc với đầu nhụy
- sự kết hợp giữa tinh tử và tế bào trứng
- sự hình thành hạt phấn trong bao phấn
- sự phát triển của bầu nhụy thành quả
> Thụ phấn xảy ra trước thụ tinh.
? Thụ tinh kép là hiện tượng
= hai tinh tử cùng tham gia thụ tinh, tạo hợp tử và nhân tam bội
- hai tinh tử cùng kết hợp với một tế bào trứng
- hai hạt phấn cùng nảy mầm trên đầu nhụy
- một tinh tử thụ tinh cho hai trứng
> Một tinh tử kết hợp với trứng (2n), tinh tử kia kết hợp với nhân cực (3n).
? Nội nhũ có vai trò
= cung cấp chất dinh dưỡng cho phôi phát triển
- bảo vệ hạt khỏi va chạm
- phát tán hạt
- hút nước từ đất
> Nội nhũ có bộ nhiễm sắc thể 3n.
? Hạt được hình thành từ
= noãn đã được thụ tinh
- bầu nhụy
- bao phấn
- đầu nhụy
> Bầu nhụy phát triển thành quả.
? Quả có chức năng
= bảo vệ hạt và giúp phát tán hạt
- quang hợp thay lá
- tạo giao tử
- hút nước và khoáng
> Quả chín có màu, mùi, vị hấp dẫn động vật ăn rồi phát tán hạt.
? Hoa đơn tính là hoa
= chỉ có nhị hoặc chỉ có nhụy
- có cả nhị và nhụy
- không có đài và tràng
- chỉ nở một lần trong đời cây
> Ví dụ hoa bí, hoa dưa chuột, hoa ngô.
? Trong hạt phấn trưởng thành của thực vật hạt kín có
= tế bào sinh sản và tế bào ống phấn
- tế bào trứng và nhân cực
- hai tế bào trứng
- tám nhân đơn bội
> Tế bào sinh sản nguyên phân tạo hai tinh tử, tế bào ống phấn tạo ống phấn.
? Túi phôi của đa số thực vật hạt kín gồm
= 7 tế bào với 8 nhân
- 4 tế bào với 4 nhân
- 2 tế bào với 2 nhân
- 8 tế bào với 16 nhân
> Tế bào trung tâm chứa 2 nhân cực nên có 7 tế bào, 8 nhân.
? Ghép cành đòi hỏi cành ghép và gốc ghép
= cùng loài hoặc có quan hệ họ hàng gần
- khác giới, khác lớp
- có cùng chiều cao
- đều đang ra quả
> Quan hệ gần thì mô dễ liền, không bị bài trừ.
? Ưu điểm của chiết cành so với trồng bằng hạt ở cây ăn quả là
= nhanh cho quả và giữ đặc tính cây mẹ
- bộ rễ cọc ăn sâu hơn
- tạo được nhiều cây hơn từ một lần thu hoạch
- tạo nhiều biến dị tổ hợp
> Cành chiết đã trưởng thành nên rút ngắn giai đoạn cây non.
?ds Xét nhân giống vô tính.
+ Cây con có kiểu gene giống cây cho cành, mô. > Hình thành qua nguyên phân.
- Cành chiết có rễ cọc ăn sâu. > Cành chiết có rễ bất định, ăn nông.
+ Nuôi cấy mô có thể tạo cây sạch virus từ đỉnh sinh trưởng. > Mô phân sinh đỉnh thường chưa nhiễm virus.
- Trong ghép cành, quả mang đặc tính của gốc ghép. > Quả mang đặc tính của cành ghép.
?ds Xét quá trình sinh sản hữu tính ở thực vật hạt kín.
+ Giao tử đực là tinh tử. > Mỗi hạt phấn tạo 2 tinh tử.
- Thụ phấn và thụ tinh là một. > Thụ phấn là hạt phấn tới đầu nhụy, thụ tinh là hợp nhất giao tử.
+ Mỗi hạt được tạo ra từ một noãn. > Số hạt phụ thuộc số noãn được thụ tinh.
- Nội nhũ có bộ nhiễm sắc thể 2n. > Nội nhũ là 3n.
?ds Xét sự phát tán quả và hạt.
+ Quả bồ công anh phát tán nhờ gió. > Có chùm lông nhẹ.
+ Quả ké đầu ngựa phát tán nhờ động vật. > Có gai móc bám vào lông thú.
- Quả dừa chỉ phát tán nhờ gió. > Quả dừa phát tán nhờ nước.
+ Phát tán xa giúp cây con giảm cạnh tranh với cây mẹ. > Cây con có chỗ ở và ánh sáng riêng.
?tl Mô tả quá trình thụ tinh kép ở thực vật hạt kín và nêu ý nghĩa.
> Hạt phấn nảy mầm trên đầu nhụy, ống phấn mang 2 tinh tử tới túi phôi. Tinh tử 1 kết hợp với trứng tạo hợp tử 2n, phát triển thành phôi. Tinh tử 2 kết hợp với nhân cực tạo nhân tam bội 3n, phát triển thành nội nhũ. Ý nghĩa: tạo sẵn chất dinh dưỡng nuôi phôi và cây con đến khi tự dưỡng, chỉ hình thành mô dự trữ khi đã có phôi nên tiết kiệm.
?tl Kể tên bốn phương pháp nhân giống vô tính, mỗi phương pháp cho một ví dụ cây trồng phù hợp.
> Giâm cành: mía, sắn, hoa hồng. Chiết cành: nhãn, vải, bưởi. Ghép: xoài, cam, hoa hồng. Nuôi cấy mô: chuối, lan, dứa.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Một hoa có bầu chứa 10 noãn. Để tất cả noãn đều thành hạt, tối thiểu cần bao nhiêu hạt phấn nảy mầm thành công?
= 10
- 5
- 20
- 1
> Mỗi noãn cần một ống phấn với 2 tinh tử, tức là một hạt phấn.
? Loài có 2n = 20. Số nhiễm sắc thể trong tế bào nội nhũ là
= 30
- 20
- 10
- 40
> Nội nhũ 3n = 30.
? Cho cây mẹ có kiểu gene AA thụ phấn bằng cây bố aa. Kiểu gene của phôi và nội nhũ lần lượt là
= Aa và AAa
- Aa và Aaa
- AA và AAa
- aa và AAA
> Trứng A kết hợp tinh tử a tạo Aa. Hai nhân cực A, A kết hợp tinh tử a tạo AAa.
? Nhà vườn nuôi ong trong vườn nhãn vào mùa hoa nhằm
= tăng tỉ lệ thụ phấn, tăng năng suất quả
- giảm số lượng hoa
- ngăn thụ phấn chéo
- làm nhãn không có hạt
> Ong mang phấn từ hoa này sang hoa khác.
? Dưa hấu không hạt được tạo ra chủ yếu vì
= cây tam bội 3n không tạo được giao tử bình thường
- cây không có hoa
- bầu nhụy bị cắt bỏ
- hoa không có nhị
> Bộ nhiễm sắc thể 3n rối loạn giảm phân nên noãn không phát triển thành hạt.
? Phun auxin hoặc gibberellin lên hoa chưa thụ phấn có thể tạo quả không hạt vì
= hormone kích thích bầu nhụy phát triển thành quả khi không có thụ tinh
- hormone phá hủy bầu nhụy
- hormone làm hạt tan thành nước
- hormone biến nhị thành quả
> Bình thường hormone này do phôi và nội nhũ sinh ra.
? Mưa nhiều vào lúc cây vải nở hoa làm giảm năng suất vì
= hạt phấn bị rửa trôi, côn trùng ít hoạt động
- cây quang hợp quá mạnh
- rễ cây hô hấp quá mạnh
- noãn biến thành nhị
> Thụ phấn kém thì ít quả.
? Hoa của nhiều loài có nhị và nhụy chín không cùng lúc. Đặc điểm này giúp
= tăng thụ phấn chéo, tạo đa dạng di truyền
- tăng tự thụ phấn
- hoa nở lâu hơn để quang hợp
- hạn chế côn trùng đến hoa
> Khi nhị chín, nhụy cùng hoa chưa sẵn sàng nên phấn phải đến hoa khác.
? Vì sao cây cam chiết cành chịu hạn kém hơn cây cam mọc từ hạt?
= Cây chiết có bộ rễ ăn nông, không có rễ cọc
- Cây chiết không có mạch gỗ
- Cây chiết không có lá
- Cây chiết quang hợp mạnh hơn
> Vì thế người ta hay ghép cành tốt lên gốc ghép trồng từ hạt có rễ khỏe.
? Hạt của cây Hai lá mầm như đậu không còn nội nhũ khi chín vì
= chất dinh dưỡng đã được chuyển vào lá mầm
- không xảy ra thụ tinh kép
- nội nhũ biến thành vỏ quả
- nội nhũ biến thành rễ
> Thụ tinh kép vẫn xảy ra, nội nhũ bị lá mầm hấp thụ hết trong khi hạt phát triển.
? Trong vòng đời cây dương xỉ, cơ thể mới phát triển từ bào tử có bộ nhiễm sắc thể
= n
- 2n
- 3n
- 4n
> Bào tử hình thành qua giảm phân, phát triển thành thể giao tử (nguyên tản) đơn bội.
? Để quả chuối, xoài chín nhanh và đều, người ta có thể ủ chung với
= quả đã chín
- lá non
- đá lạnh
- hạt giống khô
> Quả chín tạo ethylene.
?ds Một bông hoa có bầu chứa 6 noãn, thu được quả có 4 hạt.
+ Có 4 noãn được thụ tinh và phát triển thành hạt. > Mỗi hạt từ một noãn.
- Có 4 tinh tử đã tham gia thụ tinh. > Mỗi noãn cần 2 tinh tử nên có 8 tinh tử.
+ Hiệu suất thụ tinh của noãn khoảng 66,7%. > 4 : 6 ≈ 66,7%.
- Quả này không thể tự phát tán vì thiếu hai hạt. > Khả năng phát tán phụ thuộc cấu tạo quả, hạt.
?ds So sánh nuôi cấy mô với giâm cành.
+ Nuôi cấy mô cần phòng thí nghiệm vô trùng. > Vi sinh vật nhiễm vào sẽ làm chết mô.
+ Cả hai tạo cây con giống cây mẹ về di truyền. > Đều dựa trên nguyên phân.
- Giâm cành có hệ số nhân giống cao hơn nuôi cấy mô. > Nuôi cấy mô cho hệ số nhân cao hơn nhiều.
- Nuôi cấy mô không cần hormone. > Cần điều chỉnh tỉ lệ auxin và cytokinin.
?so Có 50 tế bào mẹ hạt phấn giảm phân bình thường. Số hạt phấn tạo thành là bao nhiêu? | 200 | hạt phấn
> 50 · 4 = 200.
?so Một quả ổi có 250 hạt. Nếu mọi hạt đều do thụ tinh, số tinh tử đã tham gia thụ tinh là bao nhiêu? | 500 | tinh tử
> 250 · 2 = 500.
?so Loài có 2n = 16. Tổng số nhiễm sắc thể trong 8 nhân đơn bội của một túi phôi chưa thụ tinh là bao nhiêu? | 64 | nhiễm sắc thể
> Mỗi nhân có n = 8; 8 · 8 = 64.
?tl So sánh tự thụ phấn và thụ phấn chéo về khái niệm, tác nhân và ý nghĩa.
> Tự thụ phấn: hạt phấn thụ phấn cho nhụy của cùng hoa hoặc hoa khác trên cùng cây; ít phụ thuộc tác nhân bên ngoài; giữ ổn định đặc tính nhưng lâu dài dễ thoái hóa giống.<br>Thụ phấn chéo: hạt phấn của cây này đến nhụy hoa của cây khác cùng loài; cần gió, nước, động vật hoặc con người; tạo đa dạng di truyền, tăng khả năng thích nghi.
?tl Vì sao gọi hoa là chồi sinh sản? Nêu vai trò của từng bộ phận hoa.
> Hoa là một cành ngắn biến đổi, các bộ phận của hoa là lá biến dạng làm nhiệm vụ sinh sản. Đài bảo vệ nụ; tràng thu hút côn trùng; nhị tạo hạt phấn; nhụy nhận hạt phấn, chứa noãn và là nơi diễn ra thụ tinh, hình thành hạt, quả.
# nc | Bài tập vận dụng | Nâng cao | 30
? Một cây cam ngọt được ghép lên gốc bưởi. Hạt lấy từ quả trên cành ghép đem gieo. Cây con mang gene của
= cam (và cây bố nếu thụ phấn chéo), không mang gene của gốc bưởi
- bưởi vì gốc nuôi cành
- cả cam và bưởi vì hai cây đã hợp nhất
- chỉ bưởi vì rễ hút khoáng
> Ghép không làm trộn gene giữa gốc và cành.
? Một tế bào mẹ đại bào tử của loài 2n = 24 giảm phân, rồi đại bào tử sống sót nguyên phân tạo túi phôi. Số nhiễm sắc thể môi trường cung cấp cho các lần nguyên phân này là
= 84
- 96
- 12
- 168
> Đại bào tử có n = 12, nguyên phân 3 lần: 12 · (2³ − 1) = 84.
? Cây P dị hợp Aa tự thụ phấn. Tỉ lệ cây con có kiểu gene giống P là
= 50%
- 100%
- 25%
- 75%
> Aa × Aa cho 1 AA : 2 Aa : 1 aa. Nhân giống vô tính thì tỉ lệ là 100%.
?ds Trong vườn có 100 hoa bí cái: 50 hoa được thụ phấn bổ sung bằng tay, 50 hoa để tự nhiên. Số quả đậu lần lượt là 45 và 28.
+ Tỉ lệ đậu quả của nhóm thụ phấn bổ sung là 90%. > 45 : 50 = 90%.
+ Tỉ lệ đậu quả của nhóm tự nhiên là 56%. > 28 : 50 = 56%.
- Hoa cái có thể tự thụ phấn vì có nhị. > Hoa bí đơn tính, hoa cái không có nhị.
+ Nên lấy phấn từ hoa đực mới nở vào buổi sáng. > Lúc này hạt phấn còn sức sống tốt.
?so Mỗi chu kì nuôi cấy mô kéo dài 4 tuần và số chồi gấp 5 lần. Từ 2 chồi ban đầu, sau 16 tuần có bao nhiêu chồi? | 1250 | chồi
> Số chu kì: 16 : 4 = 4; số chồi: 2 · 5⁴ = 2 · 625 = 1 250.
?tl Bác Minh có một cây bưởi da xanh ngon và muốn có 30 cây giống trong một năm. Hãy so sánh gieo hạt, chiết cành và ghép mắt, rồi đề xuất phương án.
> Gieo hạt: nhiều cây, rễ khỏe nhưng không chắc giữ đặc tính, lâu cho quả. Chiết cành: giữ đặc tính, nhanh cho quả nhưng số cành có hạn, rễ nông, lấy nhiều làm cây mẹ yếu. Ghép mắt: mỗi cành cho nhiều mắt, giữ đặc tính, dùng gốc từ hạt nên rễ khỏe. Với 30 cây, nên gieo hạt bưởi chua làm gốc ghép rồi ghép mắt từ cây ngon; có thể chiết thêm vài cành để có cây cho quả sớm.
?tl Giải thích vì sao quả khi chín thường đổi màu, mềm, thơm và ngọt. Ý nghĩa của các biến đổi này với cây là gì?
> Khi chín, ethylene tăng kích hoạt enzyme: diệp lục bị phân giải, carotenoid, anthocyanin lộ ra hoặc được tổng hợp nên đổi màu; pectin ở thành tế bào bị phân giải làm quả mềm; tinh bột chuyển thành đường, acid và tannin giảm nên ngọt; chất thơm bay hơi được tạo ra. Các biến đổi này thu hút động vật đến ăn, giúp phát tán hạt đúng lúc hạt đã trưởng thành.
""")
