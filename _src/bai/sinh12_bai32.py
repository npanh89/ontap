from sinh12 import bai
B = bai(32, "Thực hành: Thiết kế một hệ sinh thái nhân tạo", "🐠", """
📐 | Lên ý tưởng | Bể thuỷ sinh, bình kín, vườn mini
🧪 | Chọn thành phần | Sản xuất, tiêu thụ, phân giải, vô sinh
📅 | Theo dõi | Ghi số liệu hằng ngày, điều chỉnh
📝 | Báo cáo | Đánh giá mức cân bằng của hệ
""", r"""
@@ I. Chuẩn bị kiến thức
@ Hoạt động 1. Chọn thành phần cho bể thuỷ sinh
% Thành phần vô sinh | Sinh vật sản xuất | Sinh vật tiêu thụ | Sinh vật phân giải
* Cát, sỏi, nước đã khử chlorine, đèn LED :: Thành phần vô sinh
* Rong đuôi chó, bèo, rêu thuỷ sinh :: Sinh vật sản xuất
* Cá bảy màu, tép, ốc :: Sinh vật tiêu thụ
* Vi khuẩn trong lớp nền và vật liệu lọc :: Sinh vật phân giải
@ Hoạt động 2. Vai trò của từng phần
: a) Rong cung cấp [[oxygen và thức ăn|ammonia|ánh sáng]] cho cá, hấp thụ [[CO2 và muối khoáng|oxygen ban ngày|cá con]].
: b) Cá, tép thải ra CO2 và [[ammonia|glucose|tinh bột]].
: c) Vi khuẩn trong vật liệu lọc chuyển ammonia độc thành nitrite rồi thành [[nitrate|nitrogen lỏng|oxygen]] ít độc hơn.
: d) Đèn cung cấp [[năng lượng|chất khoáng|vi khuẩn]] cho toàn hệ.
! hệ càng cân bằng khi chất thải của nhóm này là nguyên liệu của nhóm kia.
@ Hoạt động 3. Các bước thiết kế
: a) Bước 1: xác định [[mục đích, quy mô, địa điểm|điểm số|tên người mua]].
: b) Bước 2: chọn loài có [[giới hạn sinh thái phù hợp nhau|màu sắc giống nhau|kích thước lớn nhất]].
: c) Bước 3: lắp đặt thành phần vô sinh, cho nước chạy khoảng [[1 – 2 tuần để vi khuẩn phát triển|5 phút|1 năm]] rồi mới thả cá.
: d) Bước 4: theo dõi định kì các chỉ số [[nhiệt độ, pH, độ trong, số sinh vật sống|chiều cao của người nuôi|giá bán của bể]].
@@ II. Xử lí tình huống
@ Bài 1. Bắt bệnh cho bể cá
% Thừa ánh sáng, thừa dinh dưỡng | Thiếu oxygen | Thiếu sinh vật phân giải
* Nước xanh đặc do tảo nổi :: Thừa ánh sáng, thừa dinh dưỡng
* Cá nổi đầu, đớp không khí lúc sáng sớm :: Thiếu oxygen
* Bể mới lắp, ammonia tăng cao, phân cá tích tụ :: Thiếu sinh vật phân giải
@ Bài 2. Tính toán mật độ
Một bể dài 60 cm, rộng 30 cm, mực nước cao 30 cm. Mỗi con cá nhỏ cần tối thiểu 3 lít nước.
: a) Thể tích nước là [[54 lít|5,4 lít|540 lít]].
: b) Số cá tối đa nên thả là [[18 con|54 con|9 con]].
@w Bài 3. Thức ăn thừa
Vì sao không nên cho cá ăn thừa?
> Thức ăn thừa bị vi khuẩn phân giải, tiêu thụ nhiều oxygen và sinh ra ammonia, làm nước đục, cá ngộ độc hoặc ngạt. Chất dinh dưỡng dư còn làm tảo bùng phát. Nên cho ăn lượng cá ăn hết trong vài phút, 1 – 2 lần mỗi ngày.
@@ III. Vận dụng
@w Bài 4. Bản thiết kế của em
Thiết kế một hệ sinh thái trong bình thuỷ tinh kín (terrarium). Nêu thành phần, vai trò và cách theo dõi.
> Thành phần: lớp sỏi thoát nước, than hoạt tính khử mùi, đất mùn có vi sinh vật; cây ưa ẩm, ưa bóng (dương xỉ nhỏ, rêu, cẩm nhung); vài con bọ đuôi bật hoặc giun nhỏ; nước vừa đủ ẩm.<br>Vai trò: cây quang hợp tạo O₂, chất hữu cơ; bọ, vi sinh vật phân giải lá rụng, trả CO₂, khoáng; nước bốc hơi rồi ngưng tụ trên thành bình.<br>Theo dõi: đặt nơi sáng, tránh nắng gắt; ghi độ ẩm, số lá, màu lá mỗi tuần; mở nắp nếu đọng nước quá nhiều.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Để một hệ sinh thái nhân tạo tự duy trì được lâu, tối thiểu cần có
= sinh vật sản xuất, sinh vật phân giải, nguồn năng lượng và chất vô cơ
- sinh vật tiêu thụ bậc 1, bậc 2 và bậc 3 cùng nhiều thức ăn
- thật nhiều cá có màu sắc đẹp và máy sưởi
- chỉ cần nước sạch và ánh sáng
> Vật chất phải được tổng hợp và phân giải để tuần hoàn.
? Trong bể cá cảnh, rong là
= sinh vật sản xuất
- sinh vật tiêu thụ
- sinh vật phân giải
- thành phần vô sinh
> Rong quang hợp.
? Vi khuẩn trong bộ lọc của bể cá có vai trò
= phân giải chất thải, chuyển hoá ammonia
- quang hợp tạo oxygen
- làm thức ăn chính cho cá lớn
- làm tăng nhiệt độ nước
> Ammonia → nitrite → nitrate.
? Nên đặt bể thuỷ sinh ở nơi
= có ánh sáng vừa phải, tránh nắng gắt trực tiếp
- tối hoàn toàn
- nắng gắt cả ngày
- cạnh bếp nấu ăn
> Nắng gắt làm nước nóng và tảo phát triển mạnh.
? Khi chọn các loài cá nuôi chung, cần ưu tiên các loài
= có nhu cầu nhiệt độ, pH giống nhau và không ăn thịt nhau
- có màu sắc khác nhau càng nhiều càng tốt
- có giới hạn sinh thái hoàn toàn khác nhau
- đều là cá dữ kích thước lớn
> Các loài cùng sống được trong một điều kiện.
? Nước máy cần để 1 – 2 ngày trước khi thả cá nhằm
= chlorine bay hơi bớt
- tăng lượng muối
- tạo thêm vi khuẩn gây bệnh
- làm nước lạnh xuống 0 °C
> Chlorine độc với cá và vi khuẩn có ích.
? Cá nổi đầu đớp khí vào sáng sớm là dấu hiệu
= thiếu oxygen hoà tan
- thừa oxygen hoà tan
- cá đói
- nước quá trong
> Ban đêm cả rong và cá đều hô hấp.
? Ốc, tép trong bể thuỷ sinh giúp
= ăn bớt tảo bám, mùn bã, thức ăn thừa
- tổng hợp chất hữu cơ từ CO2
- tạo ra ánh sáng cho rong
- làm tăng độ mặn của nước
> Chúng là sinh vật tiêu thụ ăn tảo, mùn bã.
? Yếu tố nào KHÔNG cần ghi trong nhật kí theo dõi hệ sinh thái nhân tạo?
= Giá tiền của từng viên sỏi
- Nhiệt độ nước
- Số cá thể sống, chết
- Màu nước, mùi nước
> Chỉ ghi các chỉ số phản ánh trạng thái của hệ.
? Nếu thả quá nhiều cá vào một bể nhỏ thì
= chất thải tăng, oxygen giảm, cá dễ bệnh
- cá lớn nhanh nhờ hỗ trợ nhau
- rong phát triển mạnh nên luôn đủ oxygen
- bể ổn định hơn
> Vượt quá sức chứa của hệ.
? Sự khác nhau lớn nhất giữa bể cá và hồ tự nhiên là bể cá
= cần con người bổ sung thức ăn, thay nước, chiếu sáng
- không có thành phần vô sinh
- không có sinh vật nào
- không có trao đổi vật chất
> Bể cá là hệ sinh thái nhân tạo.
? Mô hình aquaponics kết hợp nuôi cá và trồng rau. Rau nhận được từ bể cá
= nitrate do vi khuẩn chuyển hoá từ chất thải của cá
- oxygen do cá thải ra
- glucose do cá tổng hợp
- ánh sáng phản xạ từ vảy cá
> Rau lọc nước, nước sạch quay về bể cá.
?ds Xét bình thuỷ sinh kín có rong, ốc nhỏ, bùn và nước ao.
+ Bình cần được chiếu sáng để tồn tại. > Nguồn năng lượng duy nhất từ bên ngoài.
- Bình là hệ kín hoàn toàn, không trao đổi gì với bên ngoài. > Vẫn trao đổi năng lượng (ánh sáng, nhiệt).
+ Bùn cung cấp vi sinh vật phân giải. > Giúp tuần hoàn vật chất.
- Nên cho thật nhiều ốc để cân bằng. > Quá nhiều ốc ăn hết rong, cạn oxygen.
?ds Xét nguyên tắc thiết kế hệ sinh thái nhân tạo.
+ Số lượng sinh vật sản xuất cần đủ lớn so với sinh vật tiêu thụ. > Do năng lượng hao hụt qua các bậc.
+ Cần kiểm soát các loài ngoại lai, không thả ra tự nhiên. > Tránh xâm hại.
- Càng nhiều loài cá dữ thì hệ càng bền. > Cá dữ ở bậc cao, cần nhiều thức ăn.
- Hệ sinh thái nhân tạo không cần sinh vật phân giải. > Chất thải sẽ tích tụ.
?tl Nêu các bước thiết kế và theo dõi một bể thuỷ sinh trong lớp học.
> Xác định mục đích, kích thước, vị trí đặt; chọn loài, tính số lượng phù hợp; chuẩn bị cát, sỏi, nước khử chlorine, đèn, lọc; trồng cây, chạy bể 1 – 2 tuần; thả tép, ốc rồi cá; cho ăn vừa đủ; ghi nhật kí nhiệt độ, pH, độ trong, số sinh vật; điều chỉnh khi có dấu hiệu mất cân bằng; viết báo cáo.
# lt | Phân tích số liệu | Trung bình | 30
? Nhật kí bể cá cho thấy ammonia: ngày 1: 0; ngày 5: 2,5 mg/L; ngày 12: 0,3 mg/L; nitrate tăng dần từ ngày 8. Điều này cho thấy
= quần thể vi khuẩn nitrate hoá đã phát triển
- cá đã chết hết nên không thải ammonia
- rong thải ra nitrate khi quang hợp
- ammonia đã bay hết vào không khí
> Ammonia giảm đồng thời nitrate tăng chứng tỏ có sự chuyển hoá.
? Theo số liệu trên, thời điểm nguy hiểm nhất cho cá là khoảng
= ngày 5
- ngày 1
- ngày 12
- ngày 20
> Ammonia cao nhất. Vì vậy nên chạy bể trước khi thả cá.
? Hai bình giống nhau đều có rong và ốc: bình 1 đặt ngoài sáng, bình 2 bọc giấy đen. Sau 5 ngày ốc ở bình 2 chết. Biến độc lập của thí nghiệm là
= ánh sáng
- số lượng ốc
- lượng oxygen
- số ốc còn sống
> Ánh sáng là yếu tố được chủ động thay đổi; số ốc còn sống là biến phụ thuộc.
? Trong một hệ thống aquaponics, pH nước giảm dần từ 7,2 xuống 6,0. Nguyên nhân chủ yếu là
= quá trình nitrate hoá sinh ra ion H⁺
- rau quang hợp hấp thụ CO2
- cá thải ra oxygen
- nước bốc hơi bớt
> NH₄⁺ bị oxy hoá thành NO₂⁻, NO₃⁻ giải phóng H⁺. Quang hợp làm pH tăng.
? Muốn hạn chế tảo trong bể mà không dùng hoá chất, nên
= giảm thời gian chiếu sáng, giảm thức ăn, thêm rong và ốc ăn tảo
- tăng thời gian chiếu sáng lên 20 giờ mỗi ngày
- cho cá ăn nhiều hơn để cá ăn tảo
- bón thêm phân cho nước
> Giảm ánh sáng, dinh dưỡng; rong cạnh tranh với tảo.
? Một nhóm thiết kế "vườn trên mái" gồm rau, giàn hoa, thùng ủ phân từ rác bếp và nuôi trùn quế. Trùn quế và vi sinh vật trong thùng ủ là
= nhóm góp phần phân giải chất hữu cơ
- nhóm sinh vật sản xuất
- nhóm động vật ăn thịt
- thành phần vô sinh
> Chúng biến rác hữu cơ thành phân bón cho rau.
?ds Số liệu bốn bình kín có cùng thể tích nước, cùng ánh sáng, theo dõi 30 ngày.{{bang("Bình|Rong (nhánh)|Ốc (con)|Có bùn|Kết quả sau 30 ngày;;1|5|2|có|rong xanh, ốc sống;;2|5|10|có|rong bị ăn hết, ốc chết;;3|0|2|có|ốc chết ngày 6;;4|5|2|không|rong vàng, ốc yếu")}}
+ Bình 1 cân bằng nhất. > Tỉ lệ rong, ốc hợp lí, có vi sinh vật.
+ So sánh bình 1 và 3 cho thấy vai trò của sinh vật sản xuất. > Chỉ khác ở rong.
+ So sánh bình 1 và 4 cho thấy vai trò của bùn (vi sinh vật, khoáng). > Chỉ khác ở bùn.
- So sánh bình 2 và 4 cho biết riêng ảnh hưởng của số lượng ốc. > Hai bình khác nhau cả số ốc và bùn.
?ds Một trang trại tuần hoàn: phân bò → nuôi trùn quế → trùn làm thức ăn cho gà, phân trùn bón cỏ → cỏ nuôi bò.
+ Vật chất được sử dụng lại nhiều lần. > Chất thải trở thành nguyên liệu.
+ Cỏ là sinh vật sản xuất của hệ. > Nhận năng lượng mặt trời.
- Hệ này không cần thêm năng lượng từ bên ngoài. > Cần ánh sáng mặt trời và công chăm sóc.
- Hệ này tạo ra nhiều chất thải hơn nuôi bò riêng lẻ. > Giảm chất thải.
?so Một bể dài 80 cm, rộng 40 cm, mực nước 45 cm. Thể tích nước là bao nhiêu lít? | 144 | lít
> 8 · 4 · 4,5 = 144 dm³ = 144 lít.
?so Mỗi tuần thay 25% lượng nước của bể 144 lít. Mỗi tuần cần chuẩn bị bao nhiêu lít nước? | 36 | lít
> 144 · 25% = 36 lít.
?so Lượng thức ăn mỗi ngày bằng 3% khối lượng cá. Bể có 20 con cá, mỗi con 2,5 g. Mỗi ngày cần bao nhiêu gam thức ăn? | 1.5 | g
> 20 · 2,5 · 3% = 1,5 g.
?tl Vì sao nên thả cá với số lượng tăng dần thay vì thả một lần thật nhiều?
> Vi khuẩn nitrate hoá cần thời gian để tăng số lượng tương ứng với lượng chất thải. Nếu thả nhiều cá cùng lúc, ammonia tăng nhanh vượt khả năng chuyển hoá, gây độc. Thả ít một giúp hệ có thời gian tự điều chỉnh, đồng thời dễ phát hiện sai sót.
# nc | Thiết kế và đánh giá | Nâng cao | 30
? Trong thiết kế aquaponics, nếu số cá tăng gấp đôi nhưng diện tích rau giữ nguyên, dự đoán
= nitrate tích tụ trong nước tăng lên
- rau thiếu đạm trầm trọng
- vi khuẩn nitrate hoá biến mất
- cá nhận được nhiều oxygen hơn
> Lượng chất thải vượt nhu cầu của rau.
? Muốn bình kín có chuỗi thức ăn rong → ốc → cá ăn ốc tồn tại lâu, khó khăn lớn nhất là
= cá ở bậc cao cần lượng năng lượng lớn mà bình nhỏ không cung cấp đủ
- cá không hô hấp được trong nước
- ốc không ăn rong
- rong không quang hợp trong bình kín
> Theo quy tắc 10%, cần rất nhiều rong và ốc để nuôi một con cá.
?ds Nhóm học sinh muốn chứng minh rong làm tăng oxygen trong nước.
+ Cần có bình đối chứng không có rong. > Để so sánh.
+ Hai bình phải cùng thể tích nước, ánh sáng, nhiệt độ. > Kiểm soát biến.
- Chỉ cần đo oxygen một lần ở cuối thí nghiệm là đủ. > Cần đo trước và sau, lặp lại.
- Nên cho thêm cá vào bình có rong để thấy kết quả rõ hơn. > Cá hô hấp làm nhiễu kết quả.
?so Một người cần khoảng 840 g oxygen mỗi ngày. Mỗi m² tảo nuôi trong khoang kín tạo ra 35 g oxygen mỗi ngày. Cần tối thiểu bao nhiêu m² tảo để cung cấp oxygen cho 3 phi hành gia? | 72 | m²
> 840 · 3 : 35 = 72 m².
?tl Thiết kế thí nghiệm kiểm tra ảnh hưởng của số lượng ốc đến độ bền của bình thuỷ sinh kín.
> Chuẩn bị 15 bình giống nhau: cùng 1 lít nước ao, cùng khối lượng rong, cùng lượng bùn. Chia 5 nhóm, mỗi nhóm 3 bình: 0, 1, 3, 6, 10 con ốc. Đặt cùng chỗ sáng, cùng nhiệt độ. Mỗi ngày ghi số ốc sống, màu rong, độ trong; cân rong sau 30 ngày. Tính trung bình mỗi nhóm, vẽ đồ thị, kết luận số ốc phù hợp.
?tl Một bạn muốn thả cá cảnh ngoại nhập ra kênh khi không nuôi nữa. Em khuyên bạn thế nào và vì sao?
> Không nên thả. Cá ngoại lai có thể cạnh tranh, ăn trứng cá bản địa, mang mầm bệnh, sinh sản mạnh khi thiếu thiên địch (ví dụ cá lau kính). Nên tặng lại cho người khác, trả cửa hàng hoặc tiếp tục nuôi có trách nhiệm.
""")
