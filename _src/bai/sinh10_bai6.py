from thpt import bai
B = bai("sinh10", 6, "Thực hành: Nhận biết một số phân tử sinh học", "🧪", """
🍇 | Nhận biết glucose | Phép thử Benedict
🥜 | Nhận biết lipid | Phép thử nhũ tương
🥚 | Nhận biết protein | Phép thử Biuret
🥔 | Nhận biết tinh bột | Phản ứng với iodine
""", r"""
@@ I. Chuẩn bị và quy trình
@ Hoạt động 1. Ghép chất với thuốc thử và hiện tượng
% Thuốc thử Benedict, đun nóng, kết tủa đỏ gạch | Lắc với cồn rồi cho vào nước, huyền phù trắng sữa | Thuốc thử Biuret, màu tím | Dung dịch iodine, màu xanh tím
* Glucose :: Thuốc thử Benedict, đun nóng, kết tủa đỏ gạch
* Lipid (dầu ăn) :: Lắc với cồn rồi cho vào nước, huyền phù trắng sữa
* Protein (lòng trắng trứng) :: Thuốc thử Biuret, màu tím
* Tinh bột (hồ bột) :: Dung dịch iodine, màu xanh tím
! thuốc thử Biuret gồm NaOH và `CuSO4` loãng.
@ Hoạt động 2. Phép thử Benedict
: a) Cho dung dịch glucose vào ống nghiệm, thêm thuốc thử Benedict với thể tích [[bằng nhau|gấp 10 lần|gấp 100 lần]].
: b) Đun [[nóng, không để sôi trào|lạnh trong nước đá|khô cạn hoàn toàn]].
: c) Màu đổi dần từ [[xanh sang vàng, cam rồi đỏ gạch|đỏ sang xanh|tím sang không màu]].
: d) Nguyên nhân: glucose khử `Cu^2+` thành [[`Cu2O`|CuO|`Cu(OH)2`]] có màu đỏ gạch.
@ Hoạt động 3. Giải thích phép thử nhũ tương
: a) Dầu ăn [[không tan|tan tốt]] trong nước nhưng [[tan|không tan]] trong ethanol.
: b) Khi đổ dung dịch dầu trong ethanol vào nước, dầu tách ra thành [[các giọt rất nhỏ lơ lửng|kết tủa đỏ gạch|một khối rắn ở đáy]].
: c) Các giọt nhỏ tán xạ ánh sáng nên hỗn hợp có màu [[trắng đục|tím|xanh lam]].
@ Hoạt động 4. Giải thích phép thử Biuret
: a) Trong môi trường [[kiềm|acid|trung tính]], các liên kết [[peptide|glycosidic|hydrogen]] tạo phức với ion [[`Cu^2+`|`Na^+`|`Fe^3+`]].
: b) Dung dịch chuyển từ xanh lam sang [[tím|đỏ gạch|vàng]].
@@ II. Xử lí kết quả
@ Bài 1. Xác định mẫu chưa biết
Kết quả thử bốn mẫu.{{bang("Mẫu | Benedict (đun nóng) | Iodine | Biuret | Nhũ tương;;1 | Đỏ gạch | Không đổi | Không đổi | Không đổi;;2 | Không đổi | Xanh tím | Không đổi | Không đổi;;3 | Không đổi | Không đổi | Tím | Không đổi;;4 | Không đổi | Không đổi | Không đổi | Trắng sữa")}}
% Nước ép nho | Nước vo gạo | Lòng trắng trứng | Dầu đậu nành
* Mẫu 1 :: Nước ép nho
* Mẫu 2 :: Nước vo gạo
* Mẫu 3 :: Lòng trắng trứng
* Mẫu 4 :: Dầu đậu nành
@ Bài 2. Vai trò của ống đối chứng
: a) Ống chỉ có nước cất và thuốc thử dùng để [[so sánh màu khi không có chất cần tìm|tăng tốc độ phản ứng|rửa sạch ống nghiệm]].
: b) Nếu ống đối chứng cũng đổi màu thì có thể [[dụng cụ hoặc thuốc thử bị nhiễm bẩn|thí nghiệm rất thành công|mẫu có nhiều glucose]].
@w Bài 3. Giải thích
Vì sao đường saccharose (đường mía) không tạo kết tủa đỏ gạch với Benedict, nhưng đun với acid loãng rồi trung hòa thì có?
> Saccharose không có tính khử. Khi đun với acid, saccharose bị thủy phân thành glucose và fructose là các đường có tính khử, nên khử được `Cu^2+` tạo `Cu2O` đỏ gạch.
@@ III. Báo cáo
@w Bài 4. Vận dụng
Em được giao ba cốc chất lỏng không nhãn: sữa đậu nành, nước đường glucose, hồ tinh bột loãng. Lập quy trình nhận biết.
> Lấy mẫu mỗi cốc vào ống riêng. Nhỏ iodine: mẫu nào xanh tím là hồ tinh bột. Hai mẫu còn lại thử Biuret: mẫu chuyển tím là sữa đậu nành (giàu protein). Mẫu còn lại thử Benedict, đun nóng: kết tủa đỏ gạch là glucose. Không nếm thử hóa chất; làm kèm ống đối chứng.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 20
? Thuốc thử dùng để nhận biết glucose trong bài là
= Benedict
- iodine
- Biuret
- acetocarmine
> Cần đun nóng để phản ứng xảy ra.
? Khi có glucose, thuốc thử Benedict đun nóng tạo ra
= kết tủa đỏ gạch
- dung dịch xanh tím
- dung dịch màu tím
- huyền phù trắng sữa
> Kết tủa là `Cu2O`.
? Nhỏ dung dịch iodine vào hồ tinh bột, xuất hiện màu
= xanh tím
- đỏ gạch
- vàng chanh
- trắng sữa
> Iodine chui vào vòng xoắn của amylose.
? Phép thử Biuret dùng để nhận biết
= protein
- lipid
- tinh bột
- glucose
> Liên kết peptide tạo phức màu tím với `Cu^2+`.
? Phép thử nhũ tương dùng để nhận biết
= lipid
- protein
- tinh bột
- nucleic acid
> Lipid tan trong cồn, không tan trong nước.
? Trong phép thử nhũ tương, vai trò của ethanol là
= hòa tan dầu
- làm đông tụ protein
- tạo màu xanh tím
- cung cấp ion `Cu^2+`
> Sau đó thêm nước, dầu tách thành giọt nhỏ.
? Thuốc thử Biuret gồm
= NaOH và `CuSO4`
- HCl và `CuSO4`
- iodine và KI
- ethanol và nước
> Môi trường kiềm cần cho phản ứng tạo phức.
? Thực phẩm nào sau đây cho màu tím rõ nhất với thuốc thử Biuret?
= Lòng trắng trứng
- Nước mía
- Dầu mè
- Nước cam
> Lòng trắng trứng giàu albumin.
? Lát khoai tây nhỏ iodine chuyển màu xanh tím chứng tỏ khoai tây có
= tinh bột
- glucose
- protein
- lipid
> Tinh bột dự trữ trong lạp không màu.
? Khi đun ống nghiệm, cần
= hơ nóng đều, hướng miệng ống về phía không có người
- đậy kín miệng ống rồi đun
- cầm trực tiếp bằng tay không
- hướng miệng ống về phía mình để quan sát
> Tránh chất lỏng sôi bắn ra gây bỏng.
? Nếu dung dịch NaOH dính vào tay, việc cần làm trước tiên là
= rửa ngay dưới vòi nước chảy nhiều lần
- lau bằng khăn khô rồi làm tiếp
- bôi kem dưỡng da
- nhỏ iodine lên chỗ bị dính
> Rửa sạch nhanh giúp giảm bỏng kiềm.
?ds Xét các phép thử.
+ Phép thử Benedict cần đun nóng. > Ở nhiệt độ thường phản ứng rất chậm.
- Phép thử iodine với tinh bột cần đun sôi liên tục. > Đun nóng làm mất màu xanh tím.
+ Dùng nước cất làm ống đối chứng. > Để so sánh.
- Mọi loại đường đều cho kết tủa đỏ gạch với Benedict. > Saccharose không có tính khử.
?ds Xét phép thử Biuret.
+ Màu đậm hơn khi dung dịch có nhiều protein hơn. > Nhiều liên kết peptide hơn.
- Amino acid tự do cũng cho màu tím như protein. > Amino acid đơn lẻ không có liên kết peptide.
+ Có thể dùng sữa làm mẫu thử. > Sữa chứa casein.
- Nếu thiếu NaOH phản ứng vẫn xảy ra bình thường. > Cần môi trường kiềm.
?tl Trình bày cách tiến hành, hiện tượng và giải thích phép thử Benedict.
> Cho 2 mL dung dịch mẫu và 2 mL Benedict vào ống nghiệm, lắc đều, đun nóng (cách thủy). Dung dịch từ xanh chuyển sang vàng, cam rồi có kết tủa đỏ gạch nếu có glucose. Giải thích: glucose có tính khử, trong môi trường kiềm khử `Cu^2+` thành `Cu2O` đỏ gạch.
?tl Nêu cách nhận biết lipid trong hạt lạc.
> Giã nhỏ hạt lạc, lắc với vài mL ethanol để hòa tan lipid, để lắng, lấy phần dịch trong nhỏ vào ống nghiệm có nước. Xuất hiện huyền phù trắng sữa chứng tỏ có lipid. Cách khác: ép hạt lên giấy, vết dầu làm giấy trong mờ, không khô.
# lt | Luyện tập tổng hợp | Trung bình | 25
? Một mẫu thực phẩm cho: iodine xanh tím, Biuret tím, Benedict không đổi, nhũ tương trắng sữa. Mẫu chứa
= tinh bột, protein, lipid
- glucose, protein, lipid
- tinh bột, glucose, protein
- chỉ có tinh bột
> Benedict không đổi nên không phát hiện đường khử.
? Nước ép quả chuối xanh và chuối chín được thử với iodine và Benedict. Kết quả dự đoán là
= chuối xanh xanh tím đậm với iodine; chuối chín đỏ gạch nhiều với Benedict
- chuối xanh đỏ gạch nhiều với Benedict; chuối chín xanh tím đậm với iodine
- cả hai đều chỉ phản ứng với iodine
- cả hai đều không phản ứng với thuốc thử nào
> Khi chín, tinh bột chuyển thành đường.
? Bốn ống glucose nồng độ tăng dần được thử Benedict, màu lần lượt: xanh lục, vàng, cam, đỏ gạch. Nhận xét đúng là
= nồng độ glucose càng cao, màu càng ngả về đỏ gạch
- nồng độ glucose càng cao, màu càng ngả về xanh
- màu không phụ thuộc nồng độ glucose
- chỉ ống cuối cùng có glucose
> Lượng `Cu2O` tạo ra nhiều hơn.
? Ống 1: hồ tinh bột và nước bọt; ống 2: hồ tinh bột và nước cất. Sau 15 phút ở 37 °C, thử Benedict. Kết quả là
= ống 1 có kết tủa đỏ gạch, ống 2 không có
- ống 2 có kết tủa đỏ gạch, ống 1 không có
- cả hai ống đều có kết tủa đỏ gạch
- cả hai ống đều không có kết tủa
> Amylase phân giải tinh bột thành maltose, là đường có tính khử.
? Xét nghiệm nhanh đường trong nước tiểu dựa trên phản ứng của glucose. Nước tiểu người khỏe mạnh với Benedict thường
= giữ màu xanh
- có kết tủa đỏ gạch
- chuyển màu tím
- có màu trắng sữa
> Bình thường nước tiểu hầu như không có glucose.
?ds Nhóm học sinh thử sữa tươi không đường với ba thuốc thử.
+ Biuret cho màu tím. > Sữa có protein.
+ Benedict đun nóng cho kết tủa đỏ gạch. > Lactose là đường có tính khử.
- Iodine cho màu xanh tím. > Sữa nguyên chất không có tinh bột.
+ Nếu iodine cho màu xanh tím, có thể sữa bị pha thêm bột. > Đây là cách phát hiện gian lận.
?so Cần pha 200 mL dung dịch glucose 5% (khối lượng/thể tích). Cần bao nhiêu gam glucose? | 10 | g
> 200 · 5 : 100 = 10 g.
?so Có 4 mẫu, mỗi mẫu thử 3 phép thử, mỗi phép thử lặp lại 2 lần, mỗi lần dùng 2 mL mẫu. Tổng thể tích mỗi mẫu cần chuẩn bị ít nhất là bao nhiêu mL? | 12 | mL
> 3 · 2 · 2 = 12 mL cho mỗi mẫu.
?tl Giải thích vì sao khi nhỏ iodine vào hồ tinh bột đun nóng thì màu xanh tím mất, để nguội lại xuất hiện.
> Màu xanh tím do phân tử iodine nằm trong vòng xoắn của amylose. Khi đun nóng, vòng xoắn duỗi ra, iodine thoát ra nên mất màu. Khi nguội, vòng xoắn hình thành lại, giữ iodine nên có màu trở lại.
?tl Vì sao khi chuẩn bị mẫu, glucose và albumin được pha với nước còn dầu ăn phải hòa với cồn?
> Glucose và albumin tan được trong nước nên pha thành dung dịch với nước. Lipid kị nước, không tan trong nước nhưng tan trong dung môi hữu cơ như ethanol, nên phải hòa với cồn trước rồi mới cho vào nước để tạo huyền phù trắng sữa.
?tl Lập bảng kế hoạch thí nghiệm xác định các chất có trong hạt đậu nành.
> Nghiền đậu với nước, lọc lấy dịch. Chia 4 ống: ống 1 + iodine (tinh bột, màu rất nhạt hoặc không đổi); ống 2 + Benedict, đun (đường khử, ít); ống 3 + Biuret (protein, tím đậm); bột đậu lắc với ethanol rồi cho vào nước (lipid, trắng sữa). Mỗi phép thử có ống đối chứng nước cất.
# nc | Bài tập vận dụng | Nâng cao | 15
? Thử Benedict với dung dịch X không đổi màu; đun X với HCl loãng, trung hòa rồi thử lại có kết tủa đỏ gạch; X không đổi màu với iodine. X có thể là
= saccharose
- glucose
- tinh bột
- lòng trắng trứng
> Không có tính khử, không phải tinh bột, thủy phân tạo đường khử.
? Một bạn nhỏ iodine vào ống chứa dịch thử và không thấy đổi màu, kết luận "không có tinh bột". Để chắc chắn iodine còn tốt, cần
= nhỏ iodine vào ống có hồ tinh bột để kiểm tra
- nhỏ iodine vào ống có nước cất để kiểm tra
- đun sôi lọ iodine rồi thử lại
- thay iodine bằng Biuret
> Đây là đối chứng dương, chứng tỏ thuốc thử hoạt động.
?ds Thử 4 loại nước uống không nhãn với Benedict (cùng thể tích, đun cùng thời gian): A giữ màu xanh; B vàng; C đỏ gạch nhiều; D xanh lục.
+ Loại C có hàm lượng đường khử cao nhất. > Nhiều kết tủa đỏ gạch nhất.
- Loại A chắc chắn không có loại đường nào. > Có thể chứa saccharose, chất này không phản ứng.
+ Người bị tiểu đường nên tránh loại C. > Nhiều đường khử như glucose, fructose.
- Loại D có nhiều đường khử hơn loại B. > Thứ tự tăng: xanh lục, vàng, cam, đỏ gạch.
?so Lập đường chuẩn, lượng kết tủa `Cu2O` tỉ lệ thuận với glucose: dung dịch 2% tạo 0,16 g kết tủa. Mẫu nước nho tạo 0,6 g. Nồng độ đường khử (quy ra glucose) là bao nhiêu phần trăm? | 7.5 | %
> 0,6 : 0,16 · 2% = 7,5%.
?tl Thiết kế thí nghiệm kiểm tra giả thuyết "xoài càng chín càng nhiều đường khử và ít tinh bột".
> Chọn xoài cùng giống ở 3 mức: xanh, ương, chín. Lấy khối lượng thịt quả bằng nhau, xay với cùng lượng nước, lọc. Mỗi dịch chia hai ống: thử iodine (so độ đậm xanh tím), thử Benedict cùng thể tích, cùng thời gian đun (so màu, lượng kết tủa). Có ống đối chứng nước cất, lặp lại 3 lần. Dự đoán: iodine nhạt dần, Benedict đỏ gạch tăng dần khi chín.
""")
