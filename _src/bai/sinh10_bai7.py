from thpt import bai
B = bai("sinh10", 7, "Tế bào nhân sơ", "🦠", """
📏 | Đặc điểm chung | Kích thước nhỏ, chưa có nhân hoàn chỉnh
🧱 | Thành và màng | Peptidoglycan, Gram dương, Gram âm
🧬 | Vùng nhân và plasmid | DNA vòng, kép
⚡ | Lợi thế kích thước nhỏ | Tỉ lệ S/V lớn, sinh sản nhanh
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Đặc điểm chung của tế bào nhân sơ
: a) Tế bào nhân sơ có kích thước khoảng [[1 – 5 µm|10 – 100 µm|1 – 5 mm]].
: b) Tế bào nhân sơ [[chưa có màng nhân|có màng nhân kép]], vật chất di truyền nằm ở vùng nhân.
: c) Trong tế bào chất [[không có bào quan có màng bao bọc|có ti thể và lục lạp]], chỉ có ribosome loại [[70S|80S]].
: d) Hình dạng phổ biến của vi khuẩn là hình [[cầu, que, xoắn|đa giác, lăng trụ|sao, hình đĩa]].
@ Hoạt động 2. Chú thích hình tế bào vi khuẩn
{{nhan_so()}}
% Vỏ nhầy | Thành tế bào | Màng sinh chất | DNA vùng nhân | Plasmid | Ribosome | Roi
* Số 1 :: Vỏ nhầy
* Số 2 :: Thành tế bào
* Số 3 :: Màng sinh chất
* Số 4 :: DNA vùng nhân
* Số 5 :: Plasmid
* Số 6 :: Ribosome
* Số 7 :: Roi
@ Hoạt động 3. Cấu trúc và chức năng
% Thành tế bào | Màng sinh chất | Ribosome | Vùng nhân | Lông | Roi
* Giữ hình dạng, bảo vệ tế bào khỏi bị vỡ :: Thành tế bào
* Kiểm soát trao đổi chất; ở vi khuẩn hiếu khí còn là nơi hô hấp :: Màng sinh chất
* Tổng hợp protein :: Ribosome
* Mang thông tin di truyền, điều khiển hoạt động sống :: Vùng nhân
* Giúp bám vào bề mặt, tiếp hợp :: Lông
* Giúp tế bào di chuyển :: Roi
@ Hoạt động 4. Gram dương và Gram âm
% Gram dương | Gram âm
* Lớp peptidoglycan dày :: Gram dương
* Lớp peptidoglycan mỏng, bên ngoài có màng ngoài :: Gram âm
* Nhuộm Gram có màu tím :: Gram dương
* Nhuộm Gram có màu đỏ (hồng) :: Gram âm
! nhờ sự khác nhau này, bác sĩ chọn được loại kháng sinh đặc hiệu với từng nhóm.
@@ II. Luyện tập
@ Bài 1. Tỉ lệ diện tích bề mặt trên thể tích (S/V)
Coi tế bào là hình lập phương cạnh a, S/V = 6/a.
: a) Cạnh 1 µm: S/V = [[6|3|1]].
: b) Cạnh 3 µm: S/V = [[2|6|3]].
: c) Tế bào càng nhỏ thì S/V càng [[lớn|nhỏ]], trao đổi chất với môi trường càng [[nhanh|chậm]].
@ Bài 2. Vùng nhân hay plasmid?
% DNA vùng nhân | Plasmid
* Bắt buộc phải có để tế bào tồn tại :: DNA vùng nhân
* DNA vòng nhỏ, có thể có nhiều bản sao, có thể không có :: Plasmid
* Thường mang gene kháng kháng sinh :: Plasmid
* Là phân tử DNA vòng, kép, kích thước lớn :: DNA vùng nhân
@w Bài 3. Vì sao gọi là tế bào nhân sơ?
Trả lời ngắn gọn.
> Vì tế bào chưa có nhân hoàn chỉnh: vật chất di truyền là phân tử DNA dạng vòng nằm ở vùng nhân trong tế bào chất, không có màng bao bọc.
@@ III. Vận dụng
@w Bài 4. Kháng sinh penicillin
Penicillin ức chế tổng hợp peptidoglycan. Vì sao thuốc diệt được vi khuẩn nhưng ít hại tế bào người?
> Thiếu peptidoglycan, thành tế bào vi khuẩn yếu, nước đi vào làm tế bào vỡ. Tế bào người không có thành tế bào và không có peptidoglycan nên không bị tác động (trừ người dị ứng thuốc).
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Đặc điểm của tế bào nhân sơ là
= chưa có màng nhân
- có nhiều bào quan có màng
- có hệ thống nội màng
- có kích thước lớn hơn tế bào nhân thực
> Vật chất di truyền nằm ở vùng nhân.
? Sinh vật nào sau đây có cấu tạo tế bào nhân sơ?
= Vi khuẩn lam
- Nấm men
- Trùng roi
- Tảo lục
> Các sinh vật còn lại là nhân thực.
? Kích thước phổ biến của tế bào nhân sơ là
= 1 – 5 µm
- 10 – 100 µm
- 1 – 5 nm
- 0,1 – 0,5 mm
> Nhỏ hơn tế bào nhân thực khoảng 10 lần.
? Thành tế bào vi khuẩn được cấu tạo chủ yếu từ
= peptidoglycan
- cellulose
- chitin
- phospholipid
> Cellulose ở thực vật, chitin ở nấm.
? Bào quan duy nhất có ở tế bào nhân sơ là
= ribosome
- ti thể
- lysosome
- bộ máy Golgi
> Ribosome 70S, không có màng bao bọc.
? Vật chất di truyền ở vùng nhân của vi khuẩn thường là
= một phân tử DNA vòng, mạch kép
- nhiều phân tử DNA thẳng
- một phân tử RNA vòng
- nhiều phân tử protein
> Nằm trực tiếp trong tế bào chất.
? Plasmid là
= phân tử DNA vòng nhỏ nằm ngoài vùng nhân
- bào quan tổng hợp protein
- lớp vỏ nhầy bên ngoài
- phân tử RNA trong ribosome
> Plasmid nhân đôi độc lập.
? Cấu trúc giúp vi khuẩn di chuyển là
= roi
- lông
- plasmid
- thành tế bào
> Lông chủ yếu giúp bám dính.
? Vỏ nhầy giúp vi khuẩn
= bám dính, tránh bị bạch cầu tiêu diệt
- tổng hợp protein
- quang hợp
- nhân đôi DNA
> Vi khuẩn gây bệnh có vỏ nhầy thường độc hơn.
? Khi nhuộm Gram, vi khuẩn Gram dương có màu
= tím
- đỏ
- vàng
- không màu
> Lớp peptidoglycan dày giữ phức chất tím.
? Chức năng của thành tế bào vi khuẩn là
= giữ ổn định hình dạng và bảo vệ tế bào
- tổng hợp ATP
- điều khiển hoạt động tế bào
- tổng hợp protein
> Chống lại áp lực nước từ trong ra ngoài.
? Ở vi khuẩn, màng sinh chất được cấu tạo từ
= lớp kép phospholipid và protein
- cellulose và pectin
- peptidoglycan và chitin
- DNA và protein histone
> Giống nguyên tắc chung của màng tế bào.
? Kích thước nhỏ giúp tế bào nhân sơ
= trao đổi chất nhanh, sinh trưởng và sinh sản nhanh
- dự trữ được nhiều chất hơn
- có nhiều bào quan hơn
- không cần lấy chất dinh dưỡng
> Nhờ tỉ lệ S/V lớn.
?ds Xét cấu tạo tế bào nhân sơ.
+ Tế bào chất có ribosome và hạt dự trữ. > Không có bào quan có màng.
- Vi khuẩn có ti thể để hô hấp. > Enzyme hô hấp nằm trên màng sinh chất.
+ Nhiều vi khuẩn có plasmid. > Có thể mang gene kháng thuốc.
- Mọi vi khuẩn đều có roi. > Nhiều loài không có roi.
?ds Xét vi khuẩn Gram dương và Gram âm.
+ Vi khuẩn Gram âm có lớp peptidoglycan mỏng hơn. > Có thêm màng ngoài.
- Vi khuẩn Gram dương có màng ngoài chứa lipopolysaccharide. > Đó là đặc điểm của Gram âm.
+ Xác định nhóm Gram giúp chọn kháng sinh phù hợp. > Độ nhạy với kháng sinh khác nhau.
- Chỉ vi khuẩn Gram âm mới gây bệnh. > Cả hai nhóm đều có loài gây bệnh.
?ds Xét vùng nhân và plasmid.
+ DNA vùng nhân quyết định các đặc điểm chính của vi khuẩn. > Chứa phần lớn gene.
- Mất plasmid thì vi khuẩn chắc chắn chết. > Plasmid không bắt buộc trong điều kiện thường.
+ Plasmid được dùng làm vector chuyển gene. > Ứng dụng trong công nghệ gene.
- Vùng nhân được bao bởi hai lớp màng. > Vùng nhân không có màng bao.
?tl Nêu các thành phần cấu tạo của tế bào nhân sơ và chức năng của từng thành phần.
> Màng sinh chất: trao đổi chất có chọn lọc, nơi hô hấp ở vi khuẩn hiếu khí. Tế bào chất: nơi diễn ra phản ứng chuyển hóa, có ribosome tổng hợp protein, hạt dự trữ. Vùng nhân: DNA vòng mang thông tin di truyền. Ngoài ra thường có thành tế bào (bảo vệ, giữ hình dạng), vỏ nhầy, lông, roi, plasmid.
?tl Lập bảng so sánh thành tế bào vi khuẩn Gram dương và Gram âm.
> Gram dương: peptidoglycan dày, không có màng ngoài, nhuộm tím. Gram âm: peptidoglycan mỏng, có màng ngoài chứa lipopolysaccharide, nhuộm đỏ.
# lt | Luyện tập tổng hợp | Trung bình | 30
? Loại bỏ thành tế bào của vi khuẩn hình que rồi đặt vào dung dịch đẳng trương, tế bào sẽ có dạng
= hình cầu
- hình que như cũ
- hình xoắn
- hình sao
> Thành tế bào quy định hình dạng.
? Khối thịt được thái nhỏ sẽ ngấm gia vị nhanh hơn. Hiện tượng này tương tự
= tế bào nhỏ có S/V lớn nên trao đổi chất nhanh
- tế bào lớn có S/V lớn nên trao đổi chất nhanh
- tế bào nhân sơ có nhiều bào quan
- thành tế bào làm tăng thể tích
> Chia nhỏ làm tăng tổng diện tích bề mặt.
? Ribosome của vi khuẩn là loại 70S, ribosome trong tế bào chất của người là loại 80S. Một số kháng sinh ức chế ribosome 70S. Thuốc ít ảnh hưởng tới quá trình tổng hợp protein ở tế bào chất của người vì
= ribosome trong tế bào chất của người khác loại với ribosome vi khuẩn
- tế bào người không có ribosome
- tế bào người có thành tế bào bảo vệ
- thuốc không đi vào được máu người
> Kháng sinh tác động chọn lọc lên 70S.
? Gene kháng kháng sinh nhanh chóng lan từ vi khuẩn này sang vi khuẩn khác chủ yếu nhờ
= plasmid được truyền qua tiếp hợp
- ribosome được truyền qua roi
- thành tế bào bị hòa tan
- vỏ nhầy dính các tế bào lại
> Lông tiếp hợp tạo cầu nối cho plasmid đi qua.
? Vi khuẩn không có ti thể vẫn hô hấp hiếu khí được vì
= màng sinh chất có enzyme và chuỗi truyền electron
- ribosome chứa enzyme hô hấp
- plasmid thay thế cho ti thể
- thành tế bào tạo ra ATP
> Màng sinh chất gấp nếp có vai trò như màng trong ti thể.
? Vi khuẩn lam quang hợp được vì
= có sắc tố quang hợp trên các màng trong tế bào chất
- có lục lạp như thực vật
- sống cộng sinh với tảo
- có ti thể chứa diệp lục
> Vi khuẩn lam là nhân sơ, không có lục lạp.
? Tế bào nhân sơ không thể có kích thước quá lớn chủ yếu vì
= không có nội màng, chất khuếch tán chậm khi khoảng cách lớn
- thành tế bào rất mềm
- không có ribosome
- DNA không chứa đủ nucleotide
> S/V giảm khi kích thước tăng, trao đổi chất không đáp ứng kịp.
?ds Một mẫu vi khuẩn được nhuộm Gram cho màu đỏ, có roi, không có vỏ nhầy.
+ Đây là vi khuẩn Gram âm. > Nhuộm đỏ.
+ Vi khuẩn có khả năng di chuyển. > Có roi.
- Lớp peptidoglycan của vi khuẩn này rất dày. > Gram âm có lớp mỏng.
- Vi khuẩn này có màng nhân. > Mọi vi khuẩn đều là nhân sơ.
?ds Hai tế bào hình cầu: X có đường kính 2 µm, Y có đường kính 20 µm. Cho S/V = 6/d.
+ S/V của X bằng 3. > 6 : 2 = 3.
- S/V của Y lớn hơn X. > 6 : 20 = 0,3.
+ X trao đổi chất với môi trường hiệu quả hơn tính trên một đơn vị thể tích. > S/V lớn gấp 10 lần.
- Thể tích Y gấp 10 lần thể tích X. > Gấp 1 000 lần.
?so Vi khuẩn E. coli dài 2 µm. Xếp thẳng hàng bao nhiêu vi khuẩn để được chiều dài 1 mm? | 500 | vi khuẩn
> 1 mm = 1 000 µm; 1 000 : 2 = 500.
?so Quan sát vi khuẩn dài 2 µm ở độ phóng đại 1 000 lần. Ảnh dài bao nhiêu mm? | 2 | mm
> 2 µm · 1 000 = 2 000 µm = 2 mm.
?so Tế bào vi khuẩn phân chia 20 phút một lần. Từ 1 tế bào, sau 3 giờ có bao nhiêu tế bào (điều kiện tối ưu)? | 512 | tế bào
> 180 : 20 = 9 lần; 2⁹ = 512.
?tl Vì sao cùng có DNA làm vật chất di truyền nhưng vi khuẩn phân chia 20 phút một lần, tế bào người cần khoảng 24 giờ?
> Vi khuẩn nhỏ, S/V lớn, trao đổi chất và tổng hợp nhanh; chỉ có một phân tử DNA vòng nhỏ nên nhân đôi nhanh; cấu tạo đơn giản, không phải nhân đôi bào quan, không có nguyên phân phức tạp. Tế bào người lớn, nhiều DNA, nhiều bào quan, chu kì được kiểm soát qua nhiều điểm.
?tl Vì sao không nên tự ý mua kháng sinh khi chưa biết loại vi khuẩn gây bệnh?
> Vi khuẩn Gram dương, Gram âm nhạy với các thuốc khác nhau; dùng sai loại không khỏi bệnh, giết vi khuẩn có lợi, tạo điều kiện cho vi khuẩn kháng thuốc (có gene kháng thuốc trên plasmid) phát triển và lan truyền. Ngoài ra bệnh do virus thì kháng sinh không có tác dụng.
# nc | Bài tập vận dụng | Nâng cao | 20
? Đưa một plasmid mang gene insulin người vào E. coli để sản xuất insulin. Người ta chọn E. coli vì
= sinh sản nhanh, dễ nuôi, plasmid nhân lên nhiều bản sao
- có ti thể cung cấp nhiều ATP
- có nhân hoàn chỉnh giống tế bào người
- có bộ máy Golgi để đóng gói insulin
> Từ ít tế bào ban đầu thu được lượng lớn sản phẩm.
? Penicillin hiệu quả với vi khuẩn đang phân chia hơn vi khuẩn đang nghỉ vì
= khi phân chia, tế bào cần tổng hợp thành mới
- khi phân chia, tế bào mất màng sinh chất
- khi nghỉ, tế bào không có thành tế bào
- khi nghỉ, tế bào có nhiều plasmid hơn
> Thuốc chặn khâu tổng hợp peptidoglycan.
?ds Thí nghiệm: nuôi vi khuẩn trong ba môi trường: (1) không kháng sinh; (2) có ampicillin; (3) có ampicillin, vi khuẩn được chuyển plasmid kháng ampicillin.{{bang("Môi trường | Số khuẩn lạc;;(1) | 300;;(2) | 0;;(3) | 120")}}
+ Gene kháng ampicillin nằm trên plasmid. > Chỉ vi khuẩn có plasmid mới sống ở môi trường có thuốc.
+ Không phải mọi tế bào ở (3) đều nhận được plasmid. > Số khuẩn lạc ít hơn (1), tế bào không nhận plasmid bị chết.
- Ampicillin giúp vi khuẩn sinh sản nhanh hơn. > Ở (2) không có khuẩn lạc nào.
- Môi trường (1) không có ý nghĩa gì. > Là đối chứng, chứng tỏ vi khuẩn sống khỏe.
?so Một khối lập phương cạnh 6 µm được chia thành các khối nhỏ cạnh 2 µm. Tổng diện tích bề mặt tăng bao nhiêu lần? | 3 | lần
> Ban đầu 6 · 36 = 216; có 27 khối, mỗi khối 6 · 4 = 24, tổng 648; 648 : 216 = 3.
?tl Vì sao trong kĩ thuật chuyển gene, người ta thường gắn gene vào plasmid mà không gắn vào DNA vùng nhân?
> Plasmid là DNA vòng nhỏ, dễ tách ra khỏi tế bào, dễ gắn thêm gene và dễ đưa trở lại tế bào. Plasmid nhân đôi độc lập với DNA vùng nhân, tạo nhiều bản sao nên gene được nhân lên nhiều. Plasmid không bắt buộc với sự sống của vi khuẩn nên thay đổi ít gây hại cho tế bào.
""")
