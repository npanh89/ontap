from thpt import bai
B = bai("sinh10", 10, "Trao đổi chất qua màng tế bào", "🚪", """
🚪 | Khái niệm | Trao đổi chất ở tế bào
⬇️ | Vận chuyển thụ động | Khuếch tán đơn giản, tăng cường, thẩm thấu
⬆️ | Vận chuyển chủ động | Ngược chiều nồng độ, cần ATP
🫧 | Biến dạng màng | Thực bào, ẩm bào, xuất bào
""", r"""
@@ I. Trao đổi chất ở tế bào
@ Hoạt động 1. Khái niệm
: a) Trao đổi chất qua màng là quá trình [[vận chuyển các chất ra, vào tế bào qua màng|tổng hợp chất hữu cơ trong nhân|phân chia tế bào]].
: b) Màng sinh chất có tính thấm [[chọn lọc|hoàn toàn]], chỉ cho một số chất nhất định đi qua.
: c) Các phân tử nhỏ, không phân cực như `O2`, `CO2` đi trực tiếp qua [[lớp kép phospholipid|protein kênh|thành tế bào]].
: d) Các ion, chất phân cực như glucose cần đi qua [[protein vận chuyển|lớp kép phospholipid|cholesterol]].
@@ II. Các cơ chế trao đổi chất qua màng
@ Hoạt động 2. Vận chuyển thụ động
: a) Các chất đi từ nơi có nồng độ [[cao đến thấp|thấp đến cao]], [[không tiêu tốn|tiêu tốn]] năng lượng.
% Khuếch tán đơn giản | Khuếch tán tăng cường | Thẩm thấu
* `O2` từ máu đi qua lớp phospholipid vào tế bào :: Khuếch tán đơn giản
* `K^+` đi qua protein kênh theo chiều nồng độ :: Khuếch tán tăng cường
* Glucose đi qua protein mang theo chiều nồng độ :: Khuếch tán tăng cường
* Các phân tử nước đi qua màng bán thấm :: Thẩm thấu
@ Hoạt động 3. Ba loại môi trường
% Ưu trương | Đẳng trương | Nhược trương
* Nồng độ chất tan bên ngoài cao hơn bên trong tế bào :: Ưu trương
* Nồng độ chất tan bên ngoài bằng bên trong tế bào :: Đẳng trương
* Nồng độ chất tan bên ngoài thấp hơn bên trong tế bào :: Nhược trương
: a) Hồng cầu đặt trong nước cất sẽ [[trương lên rồi vỡ|co lại|không đổi]].
: b) Tế bào thực vật đặt trong nước cất sẽ [[trương lên nhưng không vỡ|vỡ ngay|co nguyên sinh]] nhờ có [[thành tế bào|lục lạp|nhân]].
: c) Tế bào thực vật đặt trong dung dịch muối đậm đặc bị [[co nguyên sinh|vỡ|trương nước]].
@ Hoạt động 4. Vận chuyển chủ động
: a) Các chất đi từ nơi có nồng độ [[thấp đến cao|cao đến thấp]], cần [[protein vận chuyển (bơm) và ATP|lớp phospholipid và ánh sáng|thành tế bào và nước]].
: b) Ví dụ: bơm [[`Na^+` – `K^+`|oxygen|nước]] trên màng tế bào.
! nhờ vận chuyển chủ động, tế bào lấy được chất cần thiết cả khi nồng độ bên ngoài rất thấp.
@ Hoạt động 5. Vận chuyển nhờ biến dạng màng
% Thực bào | Ẩm bào | Xuất bào
* Bạch cầu bao lấy và nuốt vi khuẩn :: Thực bào
* Tế bào lấy vào các giọt dịch ngoại bào có chất tan :: Ẩm bào
* Tế bào tuyến tụy tiết enzyme ra ngoài :: Xuất bào
! cả ba đều tiêu tốn năng lượng. Thực bào và ẩm bào gọi chung là nhập bào.
@@ III. Luyện tập và vận dụng
@ Bài 1. Đọc hình
{{te_bao_tv([0,2,3], ["A", "B", "C"])}}
% Đẳng trương | Ưu trương | Nhược trương
* Tế bào B đang ở môi trường :: Ưu trương
* Tế bào C đang ở môi trường :: Nhược trương
* Tế bào A đang ở môi trường :: Đẳng trương
@w Bài 2. So sánh vận chuyển thụ động và vận chuyển chủ động
Nêu điểm giống và khác nhau.
> Giống: đều đưa chất qua màng mà màng không biến dạng, có thể dùng protein vận chuyển. Khác: thụ động đi từ nơi nồng độ cao đến thấp, không tốn ATP, có thể đi qua lớp phospholipid; chủ động đi từ thấp đến cao, tốn ATP, luôn cần protein vận chuyển.
@w Bài 3. Ướp muối thực phẩm
Vì sao ướp muối thịt, cá bảo quản được lâu?
> Muối tạo môi trường ưu trương, nước từ tế bào thịt, cá và từ tế bào vi sinh vật đi ra ngoài. Vi sinh vật mất nước, không sinh trưởng được nên thực phẩm lâu hỏng.
@w Bài 4. Rau muống chẻ
Vì sao sợi rau muống chẻ ngâm trong nước lại cong ra phía ngoài?
> Nước là môi trường nhược trương nên nước thẩm thấu vào tế bào. Tế bào phía ngoài có thành dày, khó dãn; tế bào phía trong có thành mỏng, dãn nhiều hơn. Mặt trong dài ra nhiều hơn nên sợi rau cong về phía mặt ngoài.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Vận chuyển thụ động có đặc điểm là
= từ nơi nồng độ cao đến thấp, không tốn năng lượng
- từ nơi nồng độ thấp đến cao, không tốn năng lượng
- từ nơi nồng độ cao đến thấp, tốn năng lượng
- từ nơi nồng độ thấp đến cao, tốn năng lượng
> Các chất khuếch tán theo chiều gradient nồng độ.
? Chất nào sau đây khuếch tán trực tiếp qua lớp kép phospholipid?
= `O2`
- `Na^+`
- Glucose
- Protein
> Phân tử nhỏ, không phân cực.
? Ion `Na^+` đi qua màng theo chiều nồng độ nhờ
= protein kênh
- lớp kép phospholipid
- cholesterol
- glycoprotein
> Ion mang điện không qua được phần kị nước của màng.
? Thẩm thấu là sự khuếch tán của
= các phân tử nước qua màng
- các phân tử chất tan qua màng
- các protein qua màng
- các ion qua màng
> Nước đi từ nơi có nồng độ chất tan thấp sang nơi có nồng độ chất tan cao.
? Môi trường có nồng độ chất tan cao hơn trong tế bào là môi trường
= ưu trương
- nhược trương
- đẳng trương
- trung tính
> Nước sẽ đi ra khỏi tế bào.
? Cho hồng cầu vào nước cất thì hồng cầu
= trương lên và vỡ
- co lại
- giữ nguyên hình dạng
- phân chia
> Nước cất là môi trường nhược trương, hồng cầu không có thành tế bào.
? Tế bào thực vật không bị vỡ trong môi trường nhược trương nhờ có
= thành tế bào
- lục lạp
- màng nhân
- lưới nội chất
> Thành cellulose bền chống lại áp lực của nước.
? Hiện tượng co nguyên sinh xảy ra khi đặt tế bào thực vật vào môi trường
= ưu trương
- nhược trương
- đẳng trương
- nước cất
> Nước đi ra, chất nguyên sinh co lại tách khỏi thành tế bào.
? Vận chuyển chủ động cần
= protein vận chuyển và ATP
- lớp kép phospholipid và ánh sáng
- chỉ cần chênh lệch nồng độ
- chỉ cần nước
> Để đưa chất ngược chiều nồng độ.
? Ví dụ về vận chuyển chủ động là
= bơm `Na^+` – `K^+`
- `CO2` ra khỏi tế bào
- nước vào tế bào rễ
- `O2` vào tế bào cơ
> Bơm dùng ATP để vận chuyển hai loại ion ngược chiều nồng độ.
? Bạch cầu tiêu diệt vi khuẩn bằng cách nuốt chúng vào trong gọi là
= thực bào
- ẩm bào
- xuất bào
- thẩm thấu
> Màng biến dạng bao lấy vi khuẩn tạo thành túi.
? Tế bào tiết hormone insulin (protein) ra ngoài bằng
= xuất bào
- khuếch tán đơn giản
- khuếch tán tăng cường
- thẩm thấu
> Protein có kích thước lớn nên được đóng trong túi tiết.
? Nhập bào gồm
= thực bào và ẩm bào
- thực bào và xuất bào
- ẩm bào và thẩm thấu
- khuếch tán và thẩm thấu
> Đều đưa chất vào trong nhờ màng lõm vào.
? Dung dịch truyền tĩnh mạch NaCl 0,9% không làm thay đổi hình dạng hồng cầu vì là dung dịch
= đẳng trương
- ưu trương
- nhược trương
- có tính acid
> Nồng độ chất tan tương đương trong tế bào.
?ds Xét vận chuyển thụ động.
+ Khuếch tán tăng cường cần protein kênh hoặc protein mang. > Dùng cho chất phân cực, ion.
- Khuếch tán tăng cường cần ATP. > Là vận chuyển thụ động nên không cần.
+ Chênh lệch nồng độ càng lớn, khuếch tán đơn giản càng nhanh. > Gradient nồng độ là động lực của khuếch tán.
- Mọi chất đều đi qua được lớp phospholipid. > Chất phân cực, tích điện, kích thước lớn không đi qua được.
?ds Xét vận chuyển nhờ biến dạng màng.
+ Vận chuyển được các phân tử lớn như protein. > Các phân tử này không đi qua được protein vận chuyển.
- Không tiêu tốn năng lượng. > Cần ATP để màng biến dạng.
+ Xuất bào làm túi tiết hòa nhập với màng sinh chất. > Sau đó chất được giải phóng ra ngoài.
- Ẩm bào là lấy vào các tế bào khác. > Đó là thực bào; ẩm bào lấy giọt dịch lỏng.
?ds Ba ống chứa hồng cầu: ống 1 nước cất, ống 2 NaCl 0,9%, ống 3 NaCl 5%.
+ Hồng cầu ở ống 1 bị vỡ. > Môi trường nhược trương.
+ Hồng cầu ở ống 2 giữ hình dạng bình thường. > Môi trường đẳng trương.
- Hồng cầu ở ống 3 trương to. > Môi trường ưu trương làm hồng cầu co lại.
- Ở ống 2 không có phân tử nước nào qua màng. > Nước vẫn ra, vào với lượng bằng nhau.
?tl Phân biệt thực bào, ẩm bào và xuất bào.
> Thực bào: màng bao lấy vật rắn có kích thước lớn hoặc cả tế bào, đưa vào trong túi. Ẩm bào: màng lõm lấy vào giọt dịch ngoại bào có chất tan. Xuất bào: túi mang chất trong tế bào hòa nhập với màng và đưa chất ra ngoài. Cả ba đều làm màng biến dạng và tốn ATP.
?tl Vì sao tế bào lông hút của rễ cây hút được nước từ đất?
> Tế bào lông hút có không bào trung tâm chứa nhiều chất tan nên nồng độ chất tan cao hơn dung dịch đất. Đất là môi trường nhược trương so với tế bào, nước thẩm thấu từ đất vào tế bào.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Nồng độ `K^+` trong tế bào là 140 mM, ngoài tế bào là 5 mM. Tế bào vẫn lấy thêm `K^+` vào bằng
= vận chuyển chủ động
- khuếch tán đơn giản
- khuếch tán tăng cường
- thẩm thấu
> Đi từ nơi nồng độ thấp đến nơi nồng độ cao.
? Khi bị ức chế quá trình tạo ATP, hoạt động của tế bào bị ảnh hưởng trực tiếp là
= hấp thụ chất khoáng ngược chiều nồng độ
- `O2` khuếch tán vào tế bào
- `CO2` khuếch tán ra ngoài
- nước thẩm thấu vào tế bào
> Chỉ vận chuyển chủ động cần ATP.
? Bón phân hóa học quá nhiều cho cây làm cây héo vì
= dung dịch đất ưu trương, nước từ rễ đi ra đất
- dung dịch đất nhược trương, nước vào rễ quá nhiều
- phân bón làm tan thành tế bào rễ
- phân bón làm lục lạp ngừng quang hợp
> Rễ không hút được nước, còn bị mất nước.
? Ngâm rau sống trong nước muối pha loãng vừa phải rồi rửa sạch nhằm
= làm vi sinh vật, trứng giun mất nước, giảm số lượng bám trên rau
- làm rau trương nước và giòn hơn
- bổ sung iodine cho rau
- làm tế bào rau phân chia nhanh hơn
> Nước muối là môi trường ưu trương. Ngâm quá lâu thì rau cũng bị héo.
? Xâm nhập mặn làm cây lúa chết vì
= đất có nồng độ muối cao, rễ không hút được nước
- nước mặn làm lá quang hợp quá mạnh
- muối làm nhiệt độ của đất tăng cao
- muối làm tan cellulose ở thành tế bào
> Môi trường ưu trương còn rút nước khỏi tế bào rễ.
? Trong tế bào cơ và gan, glucose được dự trữ ở dạng glycogen vì glycogen
= là phân tử lớn, ít làm tăng áp suất thẩm thấu của tế bào
- tan tốt trong nước và dễ đi qua màng
- có kích thước nhỏ hơn glucose
- không thể bị phân giải
> Nhiều phân tử glucose tự do sẽ kéo nước vào làm tế bào trương lên.
? Người ta bọc thuốc trong túi phospholipid có gắn phân tử nhận biết để đưa vào đúng tế bào cần chữa. Phân tử gắn trên túi có vai trò
= liên kết đặc hiệu với thụ thể trên màng tế bào đích
- cung cấp ATP cho tế bào đích
- làm tan thành tế bào của tế bào đích
- giúp thuốc đi vào mọi loại tế bào
> Chỉ tế bào có thụ thể phù hợp mới tiếp nhận túi thuốc.
? Đồ thị mô tả tốc độ vận chuyển một chất qua màng theo chênh lệch nồng độ.{{duong(["0,0 20,42 40,65 60,76 80,80 100,80"], "Chênh lệch nồng độ", "Tốc độ vận chuyển")}}Tốc độ không tăng nữa vì
= các protein vận chuyển đều đã hoạt động hết công suất
- lớp phospholipid bị phá hủy hoàn toàn
- chất này là khí không phân cực
- tế bào đã hết ATP
> Đây là khuếch tán tăng cường; số protein vận chuyển trên màng có hạn.
?ds Đặt ba mẫu khoai tây cùng khối lượng 10 g vào ba cốc trong 30 phút.{{bang("Cốc | Dung dịch | Khối lượng sau (g);;1 | Nước cất | 11,2;;2 | NaCl 0,9% | 10,0;;3 | NaCl 10% | 8,1")}}
+ Cốc 1 là môi trường nhược trương so với tế bào khoai tây. > Nước vào làm khối lượng tăng.
+ Ở cốc 2, lượng nước vào và ra bằng nhau. > Khối lượng không đổi.
- Mẫu ở cốc 3 cứng hơn lúc đầu. > Mất nước nên mềm đi.
- Khối lượng giảm ở cốc 3 là do tinh bột tan ra ngoài. > Chủ yếu do mất nước.
?ds So sánh hai chất X và Y khi vào tế bào: X vào khi nồng độ ngoài cao hơn trong, không cần protein; Y vào khi nồng độ ngoài thấp hơn trong, cần protein.
+ X có thể là `O2`. > Khuếch tán đơn giản.
+ Y được vận chuyển chủ động. > Ngược chiều nồng độ.
- X vào tế bào cần ATP. > Là vận chuyển thụ động.
+ Nếu tế bào thiếu ATP, Y vào tế bào giảm mạnh. > Vận chuyển chủ động cần ATP.
?so Mẫu củ cải 20 g đặt trong nước muối đặc còn 17 g. Khối lượng giảm bao nhiêu phần trăm? | 15 | %
> (20 − 17) : 20 · 100% = 15%.
?so Mỗi lần hoạt động, bơm đưa 3 ion `Na^+` ra ngoài và dùng 1 phân tử ATP. Để đưa 600 ion `Na^+` ra ngoài, cần bao nhiêu phân tử ATP? | 200 | phân tử
> 600 : 3 = 200.
?tl Vì sao khi rửa vết thương nên dùng nước muối sinh lí 0,9% mà không dùng nước cất hoặc nước muối thật đặc?
> Nước muối 0,9% đẳng trương, không làm tế bào mô bị tổn thương. Nước cất nhược trương làm tế bào trương lên, có thể vỡ. Nước muối quá đặc rút nước, làm tế bào mô mất nước, đau rát, lâu lành.
?tl Tế bào ống thận phải tiêu tốn nhiều ATP. Giải thích dựa vào kiến thức về vận chuyển các chất.
> Thận lọc máu tạo nước tiểu đầu còn nhiều glucose, amino acid. Cơ thể phải lấy lại các chất này vào máu, kể cả khi nồng độ trong nước tiểu thấp hơn trong máu. Vận chuyển ngược chiều nồng độ là vận chuyển chủ động nên cần nhiều ATP; vì vậy tế bào ống thận có nhiều ti thể.
# nc | Bài tập vận dụng | Nâng cao | 20
? Một người lạc trên biển uống nước biển (nồng độ muối khoảng 3,5%) sẽ
= càng mất nước vì nước biển ưu trương so với tế bào
- hết khát vì nước biển đẳng trương
- hết khát vì nước biển nhược trương
- không bị ảnh hưởng vì muối không vào máu
> Nồng độ muối trong máu tăng, nước từ tế bào đi ra.
? Trùng giày sống ở nước ngọt có không bào co bóp liên tục bơm nước ra ngoài vì
= nước ngọt nhược trương, nước luôn thẩm thấu vào tế bào
- nước ngọt ưu trương, nước luôn đi ra khỏi tế bào
- trùng giày cần thải bớt oxygen
- trùng giày không có màng sinh chất
> Không có thành tế bào, nếu không bơm nước ra thì tế bào vỡ.
? Chuyển trùng giày nói trên sang nước biển loãng đẳng trương, không bào co bóp sẽ
= hoạt động chậm lại
- hoạt động nhanh hơn
- hoạt động như cũ
- vỡ ra ngay
> Lượng nước đi vào giảm nên không cần bơm nhiều.
?ds {{coc("NaCl 0,9%", "NaCl 5%", "NaCl")}}Túi màng bán thấm (chỉ cho nước qua) chứa NaCl 5% đặt trong cốc NaCl 0,9%.
+ Nước đi từ cốc vào túi. > Trong túi có nồng độ chất tan cao hơn.
+ Túi sẽ căng lên. > Thể tích nước trong túi tăng.
- NaCl đi từ túi ra cốc. > Màng chỉ cho nước qua.
- Sự di chuyển của nước ở đây cần ATP. > Thẩm thấu là quá trình thụ động.
?so Ngâm 5 mẫu khoai vào các dung dịch sucrose. Mẫu ở dung dịch 0,2 M tăng 4% khối lượng, mẫu ở dung dịch 0,4 M giảm 4%. Coi khối lượng thay đổi đều theo nồng độ, dung dịch đẳng trương có nồng độ bao nhiêu M? | 0.3 | M
> Thay đổi bằng 0 ở chính giữa: (0,2 + 0,4) : 2 = 0,3 M.
?tl Khi muối dưa, rau cải héo lại rồi nước chảy ra nhiều; khi ngâm vào nước lã, lá rau héo lại tươi. Giải thích hai hiện tượng.
> Khi muối dưa, nước muối ưu trương nên nước từ tế bào rau thẩm thấu ra ngoài, rau mất nước, héo lại. Khi ngâm lá rau héo (tế bào còn sống) trong nước lã nhược trương, nước thẩm thấu vào tế bào, tế bào trương lên, lá tươi lại.
?tl Giải thích vì sao tế bào không thể lấy mọi chất chỉ bằng khuếch tán.
> Khuếch tán chỉ đưa chất theo chiều nồng độ cao đến thấp nên tế bào không thể tích lũy chất có nồng độ bên ngoài thấp. Chất phân cực, ion không qua được lớp phospholipid; phân tử lớn như protein, cả vi khuẩn không qua được protein vận chuyển. Vì vậy cần thêm vận chuyển chủ động và nhập bào, xuất bào.
""")
