from thpt import bai
B = bai("sinh10", 15, "Thực hành: Các yếu tố ảnh hưởng đến enzyme, kiểm tra hoạt tính amylase", "🍍", """
🍍 | Enzyme phân giải protein | Lõi dứa hoặc đu đủ xanh
🌱 | Amylase | Mầm lúa, mầm ngô
🌡️ | Nhiệt độ | Nhiệt độ phòng, đun sôi, nước đá
🧪 | pH | Nước vôi trong
""", r"""
@@ I. Chuẩn bị và tiến hành
@ Hoạt động 1. Nguồn enzyme và cơ chất
% Enzyme phân giải protein | Enzyme amylase | Cơ chất protein | Cơ chất tinh bột
* Nước ép lõi dứa, đu đủ xanh :: Enzyme phân giải protein
* Dịch nghiền mầm lúa, mầm ngô :: Enzyme amylase
* Dung dịch lòng trắng trứng loãng :: Cơ chất protein
* Đĩa bột lọc nấu chín :: Cơ chất tinh bột
@ Hoạt động 2. Xử lí bốn ống nước ép dứa
% Ống 1 | Ống 2 | Ống 3 | Ống 4
* Thêm nước cất, để ở nhiệt độ phòng (đối chứng) :: Ống 1
* Thêm nước vôi trong, để ở nhiệt độ phòng :: Ống 2
* Thêm nước cất, đun sôi 10 phút :: Ống 3
* Thêm nước cất, để trong nước đá :: Ống 4
: a) Yếu tố được nghiên cứu khi so ống 1 với ống 2 là [[pH|nhiệt độ|nồng độ cơ chất]].
: b) Yếu tố được nghiên cứu khi so ống 1 với ống 3, ống 4 là [[nhiệt độ|pH|loại enzyme]].
: c) Sau đó thêm vào mỗi ống [[cùng|khác]] lượng dung dịch lòng trắng trứng, so sánh [[thời gian dung dịch trở nên trong|khối lượng ống nghiệm|màu của nước vôi]].
@ Hoạt động 3. Thí nghiệm với amylase
: a) Nấu bột lọc với nước, đổ ra đĩa Petri, để nguội tạo lớp [[tinh bột đông mỏng|protein mỏng|đường mỏng]].
: b) Nhỏ dịch enzyme của từng ống lên các vị trí khác nhau, đợi khoảng 15 phút rồi đo [[đường kính vết lõm|nhiệt độ đĩa|độ cứng của đĩa]].
: c) Vết lõm càng rộng, tinh bột bị phân giải càng [[nhiều|ít]], hoạt tính enzyme càng [[cao|thấp]].
@@ II. Phân tích kết quả
@ Bài 1. Giải thích
% Enzyme hoạt động tốt | Enzyme hoạt động rất chậm | Enzyme bị biến tính, mất hoạt tính
* Ống 1, nhiệt độ phòng :: Enzyme hoạt động tốt
* Ống 3, đã đun sôi 10 phút :: Enzyme bị biến tính, mất hoạt tính
* Ống 4, ngâm nước đá :: Enzyme hoạt động rất chậm
: Ống 2 có nước vôi trong là môi trường [[kiềm|acid|trung tính]] nên enzyme trong nước ép dứa hoạt động [[kém hơn ống 1|tốt hơn ống 1|giống ống 1]].
@ Bài 2. Đun sôi hay ngâm đá?
: a) Đưa ống đã ngâm đá về nhiệt độ phòng, enzyme [[hoạt động trở lại|mất hoạt tính vĩnh viễn]].
: b) Để ống đã đun sôi nguội đi, enzyme [[không hoạt động trở lại|hoạt động trở lại]] vì cấu trúc không gian đã bị phá hủy.
@@ III. Báo cáo
@w Bài 3. Ăn dứa bị rát lưỡi
Vì sao ăn nhiều dứa tươi bị rát lưỡi? Nêu một cách làm giảm.
> Dứa tươi, nhất là phần lõi, có enzyme phân giải protein tác động lên bề mặt niêm mạc lưỡi gây rát. Có thể bỏ lõi, chấm muối hoặc ngâm nước muối loãng, hoặc nấu chín để enzyme bị biến tính.
@w Bài 4. Cháo bị loãng
Vì sao bát cháo ăn dở để một lúc thì bị loãng, còn cháo trong nồi vẫn đặc?
> Thìa mang theo nước bọt có amylase vào bát cháo. Amylase phân giải tinh bột thành đường làm cháo mất độ sánh. Cháo trong nồi không có amylase nên vẫn đặc.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 20
? Nước ép lõi dứa trong thí nghiệm cung cấp
= enzyme phân giải protein
- enzyme phân giải tinh bột
- cơ chất protein
- cơ chất tinh bột
> Tương tự nhựa đu đủ xanh.
? Cơ chất của thí nghiệm với nước ép dứa là
= protein trong lòng trắng trứng
- tinh bột trong bột lọc
- lipid trong dầu ăn
- glucose
> Chủ yếu là albumin.
? Dấu hiệu cho thấy protein bị phân giải là
= dung dịch đục trở nên trong dần
- dung dịch trong trở nên đục dần
- xuất hiện kết tủa đỏ gạch
- xuất hiện màu xanh tím
> Protein lớn bị cắt thành các phân tử nhỏ, tan.
? Amylase trong bài được lấy từ
= mầm lúa hoặc mầm ngô
- lõi dứa
- lòng trắng trứng
- lá trà
> Khi nảy mầm, hạt tạo nhiều amylase để phân giải tinh bột.
? Nhỏ dịch amylase lên đĩa tinh bột đông, sau 15 phút thấy
= vết lõm do tinh bột bị phân giải
- vết phồng do tinh bột tăng lên
- màu tím do protein
- bọt khí `O2`
> Đo đường kính vết lõm để so sánh hoạt tính.
? Ống đối chứng trong thí nghiệm là ống
= thêm nước cất, để ở nhiệt độ phòng
- thêm nước vôi trong
- đun sôi 10 phút
- ngâm nước đá
> Để so sánh với các ống đã thay đổi một yếu tố.
? Dùng nước vôi trong nhằm khảo sát ảnh hưởng của
= pH
- nhiệt độ
- nồng độ cơ chất
- ánh sáng
> Nước vôi trong có tính kiềm.
? Đun sôi dịch enzyme 10 phút làm
= enzyme biến tính, mất hoạt tính
- enzyme hoạt động mạnh nhất
- tăng số lượng enzyme
- enzyme biến thành tinh bột
> Nhiệt độ quá cao phá hủy cấu trúc không gian của protein.
?ds Xét thí nghiệm với nước ép dứa.
+ Cần thêm lượng lòng trắng trứng bằng nhau vào các ống. > Chỉ thay đổi yếu tố đang nghiên cứu.
- Ống đun sôi làm lòng trắng trứng trong nhanh nhất. > Enzyme đã biến tính nên không phân giải protein.
+ Ống ngâm đá phân giải chậm hơn ống ở nhiệt độ phòng. > Nhiệt độ thấp làm giảm hoạt tính.
- Ống ngâm đá mất hoạt tính vĩnh viễn. > Khi ấm lên, enzyme hoạt động trở lại.
?ds Xét thí nghiệm với amylase.
+ Vết lõm rộng hơn ứng với hoạt tính cao hơn. > Nhiều tinh bột bị phân giải hơn.
+ Có thể nhỏ iodine lên đĩa để thấy rõ vùng mất tinh bột. > Vùng còn tinh bột có màu xanh tím.
- Dịch mầm lúa đã đun sôi tạo vết lõm lớn nhất. > Amylase đã bị biến tính.
- Hạt lúa khô có nhiều amylase hoạt động hơn hạt nảy mầm. > Hạt nảy mầm có nhiều hơn.
?tl Trình bày các bước thí nghiệm kiểm tra ảnh hưởng của nhiệt độ đến enzyme trong nước ép dứa.
> Lấy ba ống, mỗi ống 0,5 mL nước ép lõi dứa và lượng nước cất bằng nhau. Ống 1 để nhiệt độ phòng, ống 2 đun sôi 10 phút rồi để nguội, ống 3 ngâm nước đá. Thêm vào mỗi ống 1 mL dung dịch lòng trắng trứng loãng, lắc đều, ống 3 vẫn giữ trong đá. Quan sát thời gian dung dịch trở nên trong ở từng ống.
?tl Vì sao phải dùng hạt đã nảy mầm để tách amylase?
> Khi nảy mầm, phôi cần đường để lấy năng lượng và nguyên liệu nên hạt tạo nhiều amylase để phân giải tinh bột dự trữ. Hạt khô có chuyển hóa rất yếu, ít amylase hoạt động.
# lt | Luyện tập tổng hợp | Trung bình | 25
? Đường kính vết lõm: ống A 12 mm, ống B 5 mm, ống C 0 mm. Ống nhiều khả năng đã bị đun sôi là
= ống C
- ống A
- ống B
- cả A và B
> Không có hoạt tính enzyme.
? Khi khảo sát ảnh hưởng của pH, yếu tố cần giữ giống nhau KHÔNG gồm
= pH của các ống
- nhiệt độ
- lượng enzyme
- lượng cơ chất
> pH là yếu tố được thay đổi.
? Thạch làm từ gelatin (protein) không đông khi cho dứa tươi vào, nhưng đông bình thường với dứa đóng hộp vì
= enzyme trong dứa đóng hộp đã bị biến tính khi xử lí nhiệt
- dứa đóng hộp có nhiều enzyme hơn
- dứa tươi chứa nhiều nước hơn dứa đóng hộp
- đường trong dứa đóng hộp phân giải gelatin
> Dứa tươi có enzyme cắt protein gelatin.
? Sau khi ngâm đá, đưa ống về 37 °C, dung dịch lòng trắng trứng trong dần. Kết luận đúng là
= nhiệt độ thấp chỉ làm giảm hoạt tính enzyme tạm thời
- nhiệt độ thấp phá hủy cấu trúc enzyme
- enzyme được tạo mới trong ống nghiệm
- lòng trắng trứng tự phân giải ở mọi nhiệt độ
> Khác với tác động của đun sôi.
? Nhai kĩ cơm thấy ngọt. Để chứng minh do enzyme chứ không do cơm có sẵn nhiều đường, cần thêm lô
= cơm nghiền với nước bọt đã đun sôi
- cơm nghiền với nước bọt tươi gấp đôi
- cơm nghiền với đường glucose
- cơm để trong tủ lạnh một ngày
> Nếu lô này không tạo đường thì chính enzyme (bị biến tính khi đun sôi) gây ra vị ngọt.
?ds Kết quả thời gian để dung dịch lòng trắng trứng trong hoàn toàn (số liệu giả định).{{bang("Ống | 1 (phòng) | 2 (nước vôi) | 3 (đun sôi) | 4 (nước đá);;Thời gian (phút) | 8 | 25 | Không trong | 40")}}
+ Enzyme hoạt động tốt nhất ở ống 1. > Thời gian ngắn nhất.
+ Môi trường kiềm làm giảm hoạt tính enzyme này. > 25 phút so với 8 phút.
- Ở ống 4, enzyme mất hoàn toàn hoạt tính. > Vẫn hoạt động nhưng chậm.
+ Ở ống 3, enzyme đã bị biến tính. > Protein không bị phân giải.
?so Đo đường kính vết lõm của một ống ở 4 vị trí: 10, 12, 11, 11 mm. Giá trị trung bình là bao nhiêu mm? | 11 | mm
> (10 + 12 + 11 + 11) : 4 = 11.
?so Nấu đĩa tinh bột theo tỉ lệ 2 g bột lọc với 100 mL nước. Cần 250 mL nước thì dùng bao nhiêu gam bột? | 5 | g
> 2 · 250 : 100 = 5 g.
?tl Một nhóm thấy cả bốn ống đều không trong lại. Nêu ba nguyên nhân có thể và cách kiểm tra.
> (1) Dùng dứa đã nấu hoặc dứa đóng hộp, enzyme mất hoạt tính: thay bằng lõi dứa tươi. (2) Dung dịch lòng trắng trứng quá đậm đặc so với lượng enzyme: pha loãng hơn. (3) Chưa chờ đủ thời gian hoặc nhiệt độ phòng quá thấp: để lâu hơn, ủ ấm khoảng 37 °C.
?tl Giải thích vì sao bột giặt chứa enzyme thường khuyên không giặt bằng nước sôi.
> Enzyme là protein, ở nhiệt độ sôi bị biến tính, mất khả năng phân giải vết bẩn protein, tinh bột, mỡ. Nên dùng nước ấm theo nhiệt độ ghi trên bao bì để enzyme hoạt động tốt nhất.
# nc | Bài tập vận dụng | Nâng cao | 15
? Muốn tìm nhiệt độ tối ưu của amylase mầm lúa, thiết kế phù hợp nhất là
= ủ các ống cùng lượng enzyme, tinh bột, cùng pH ở nhiều mức nhiệt độ
- ủ hai ống ở 0 °C và 100 °C
- ủ các ống ở cùng nhiệt độ với pH khác nhau
- ủ các ống ở nhiều nhiệt độ với lượng enzyme khác nhau
> Chỉ thay đổi nhiệt độ với nhiều mức đủ gần nhau.
? Nhỏ dịch mầm lúa lên đĩa tinh bột, nhỏ iodine lên thấy vùng giữa không màu, xung quanh xanh tím. Vùng giữa
= tinh bột đã bị amylase phân giải
- tinh bột tích tụ nhiều nhất
- iodine bị amylase phân giải
- có nhiều protein
> Không còn tinh bột nên iodine không đổi màu.
?ds Đường kính vết lõm theo nhiệt độ ủ (số liệu giả định).{{bang("Nhiệt độ (°C) | 0 | 20 | 40 | 60 | 80 | 100;;Đường kính (mm) | 1 | 6 | 12 | 10 | 2 | 0")}}
+ Trong các mức đã thử, hoạt tính cao nhất ở 40 °C. > 12 mm.
- Có thể khẳng định nhiệt độ tối ưu chính xác là 40 °C. > Cần thử thêm các mức quanh 40 °C, ví dụ 45, 50 °C.
+ Từ 60 °C đến 80 °C, hoạt tính giảm mạnh do enzyme bị biến tính. > Từ 10 xuống 2 mm.
- Ở 0 °C, enzyme đã bị biến tính hoàn toàn. > Hoạt tính thấp nhưng vẫn còn.
?tl Thiết kế thí nghiệm kiểm tra ảnh hưởng của nồng độ enzyme đến tốc độ phân giải tinh bột.
> Pha dịch mầm lúa thành các nồng độ 100%, 50%, 25%, 12,5% và 0% (nước cất, đối chứng). Nhỏ cùng thể tích mỗi loại lên các vị trí riêng trên đĩa tinh bột, cùng nhiệt độ, cùng thời gian 15 phút; đo đường kính vết lõm, mỗi nồng độ lặp lại 3 lần. Dự đoán: nồng độ enzyme càng cao, vết lõm càng rộng, đến khi cơ chất trở thành yếu tố giới hạn.
""")
