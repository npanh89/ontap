from thpt import bai
B = bai("sinh11", 8, "Dinh dưỡng và tiêu hóa ở động vật", "🍽️", """
🍽️ | Bốn giai đoạn | Lấy thức ăn, tiêu hóa, hấp thụ, đồng hóa
🐚 | Lấy thức ăn | Ăn lọc, ăn hút, ăn thức ăn rắn
🧫 | Tiêu hóa | Nội bào, túi tiêu hóa, ống tiêu hóa
🥗 | Ứng dụng | Chế độ ăn, phòng bệnh tiêu hóa
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Các giai đoạn của quá trình dinh dưỡng
{{chuoi("Lấy thức ăn > Tiêu hóa thức ăn > Hấp thụ chất dinh dưỡng > Đồng hóa các chất", cot=2)}}
% Lấy thức ăn | Tiêu hóa | Hấp thụ | Đồng hóa
* Hổ săn và xé thịt con mồi :: Lấy thức ăn
* Protein biến đổi thành amino acid trong ruột :: Tiêu hóa
* Glucose đi từ ruột non vào máu :: Hấp thụ
* Tế bào cơ tổng hợp protein từ amino acid :: Đồng hóa
@ Hoạt động 2. Các kiểu lấy thức ăn
% Ăn lọc | Ăn hút | Ăn thức ăn rắn
* Trai, hàu, sò lọc vụn hữu cơ trong nước :: Ăn lọc
* Muỗi hút máu, rệp hút nhựa cây :: Ăn hút
* Voi dùng vòi lấy cỏ, rắn nuốt chuột :: Ăn thức ăn rắn
@ Hoạt động 3. Ba hình thức tiêu hóa
{{bang("Nhóm | Đại diện | Hình thức tiêu hóa;;Chưa có cơ quan tiêu hóa | Thân lỗ (bọt biển) | Nội bào;;Có túi tiêu hóa | Thủy tức, sán lá (Ruột khoang, Giun dẹp) | Ngoại bào và nội bào;;Có ống tiêu hóa | Giun đất, côn trùng, cá, chim, người | Ngoại bào")}}
: a) Tiêu hóa nội bào diễn ra [[bên trong tế bào|trong lòng ống tiêu hóa]], nhờ enzyme của [[lysosome|ribosome|ti thể]].
: b) Túi tiêu hóa có [[một|hai]] lỗ thông ra ngoài, vừa là miệng vừa là nơi thải bã.
: c) Trong ống tiêu hóa, thức ăn đi theo [[một chiều|hai chiều]], không bị trộn với chất thải, [[các đoạn được chuyên hóa|mọi đoạn đều giống nhau]].
! tiêu hóa ngoại bào cho phép động vật ăn thức ăn có kích thước lớn hơn tế bào.
@ Hoạt động 4. Tiêu hóa ở người
% Khoang miệng | Dạ dày | Ruột non | Ruột già
* Amylase nước bọt biến tinh bột chín thành maltose :: Khoang miệng
* HCl và pepsin phân giải protein thành peptide :: Dạ dày
* Dịch tụy, dịch mật, dịch ruột phân giải cả tinh bột, lipid, protein :: Ruột non
* Hấp thụ thêm nước, tạo phân :: Ruột già
: a) Dịch mật do [[gan|tụy|dạ dày]] tiết ra, có vai trò [[chia nhỏ giọt lipid|phân giải protein|phân giải tinh bột]].
: b) Chất dinh dưỡng được hấp thụ chủ yếu ở [[ruột non|dạ dày|ruột già]].
! nếp gấp, lông ruột và vi nhung mao làm diện tích hấp thụ của ruột non tăng lên rất nhiều lần.
@@ II. Ứng dụng
@ Bài 1. Chế độ ăn hợp lí
Biết 1 g carbohydrate hoặc protein cung cấp khoảng 4,1 kcal, 1 g lipid cung cấp khoảng 9,3 kcal.
: a) Chế độ ăn hợp lí phải đủ [[năng lượng và đủ chất|thịt và đủ đường]].
: b) Ăn 10 g lipid cung cấp khoảng [[93 kcal|41 kcal|9,3 kcal]].
: c) Năng lượng nhận vào thường xuyên lớn hơn năng lượng tiêu hao sẽ gây [[béo phì|suy dinh dưỡng]].
: d) Phụ nữ mang thai cần [[nhiều năng lượng và chất hơn|ít chất hơn]] so với bình thường.
@ Bài 2. Bệnh tiêu hóa và cách phòng
% Tiêu chảy | Viêm loét dạ dày – tá tràng | Táo bón
* Ăn uống mất vệ sinh, nhiễm khuẩn; phòng bằng ăn chín, uống sôi, rửa tay :: Tiêu chảy
* Nhiễm vi khuẩn HP, căng thẳng, rượu bia, bỏ bữa :: Viêm loét dạ dày – tá tràng
* Ăn ít rau, uống ít nước, ít vận động :: Táo bón
@w Bài 3. Thực phẩm sạch
Thực phẩm sạch là gì? Nêu hai lợi ích của việc dùng thực phẩm sạch.
> Là thực phẩm không chứa hoặc chứa trong giới hạn cho phép các tác nhân sinh học, hóa học, vật lí gây hại. Lợi ích: cung cấp đủ chất dinh dưỡng, tăng sức khỏe và năng suất lao động; tránh ngộ độc, bệnh tật, giảm chi phí y tế.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Thứ tự các giai đoạn của quá trình dinh dưỡng là
= lấy thức ăn, tiêu hóa, hấp thụ, đồng hóa
- tiêu hóa, lấy thức ăn, đồng hóa, hấp thụ
- lấy thức ăn, hấp thụ, tiêu hóa, đồng hóa
- đồng hóa, hấp thụ, tiêu hóa, lấy thức ăn
> Thức ăn phải được biến đổi thành chất đơn giản rồi mới hấp thụ.
? Tiêu hóa là quá trình
= biến đổi thức ăn phức tạp thành chất đơn giản cơ thể hấp thụ được
- biến chất đơn giản thành chất sống của tế bào
- đưa chất dinh dưỡng từ ruột vào máu
- thải chất cặn bã ra khỏi tế bào
> Gồm tiêu hóa cơ học và tiêu hóa hóa học.
? Trai, hàu lấy thức ăn theo kiểu
= ăn lọc
- ăn hút
- nuốt nguyên con mồi
- cắn xé
> Chúng lọc nước để giữ lại vụn hữu cơ, sinh vật nhỏ.
? Động vật nào lấy thức ăn kiểu ăn hút?
= Muỗi
- Trai
- Hổ
- Voi
> Muỗi có miệng dạng vòi chích hút.
? Tiêu hóa nội bào diễn ra nhờ
= enzyme của lysosome trong không bào tiêu hóa
- enzyme trong lòng ruột
- HCl của dạ dày
- dịch mật
> Tế bào thực bào thức ăn rồi lysosome hòa vào không bào.
? Động vật chưa có cơ quan tiêu hóa là
= bọt biển
- thủy tức
- giun đất
- châu chấu
> Ngành Thân lỗ tiêu hóa nội bào nhờ tế bào cổ áo, tế bào amip.
? Thủy tức tiêu hóa thức ăn bằng
= túi tiêu hóa, vừa ngoại bào vừa nội bào
- ống tiêu hóa, chỉ ngoại bào
- không bào tiêu hóa, chỉ nội bào
- dạ dày bốn ngăn
> Thức ăn được phân giải dở dang trong túi rồi tiếp tục tiêu hóa nội bào.
? Ưu điểm của ống tiêu hóa so với túi tiêu hóa là
= thức ăn đi một chiều, các đoạn được chuyên hóa
- thức ăn và chất thải đi chung một lỗ
- không cần enzyme
- chỉ tiêu hóa được thức ăn nhỏ
> Dịch tiêu hóa không bị hòa loãng, hiệu quả tiêu hóa cao hơn.
? Ở người, tinh bột bắt đầu được tiêu hóa hóa học ở
= khoang miệng
- thực quản
- dạ dày
- ruột già
> Amylase trong nước bọt biến một phần tinh bột thành maltose.
? Trong dạ dày người, chất được tiêu hóa hóa học chủ yếu là
= protein
- tinh bột
- lipid
- cellulose
> Nhờ pepsin trong môi trường HCl.
? Dịch mật có vai trò
= chia nhỏ giọt lipid, tạo điều kiện cho lipase
- phân giải trực tiếp protein
- phân giải tinh bột thành maltose
- diệt toàn bộ vi khuẩn ruột
> Dịch mật không chứa enzyme tiêu hóa.
? Cơ quan hấp thụ chất dinh dưỡng chủ yếu ở người là
= ruột non
- khoang miệng
- dạ dày
- ruột già
> Bề mặt hấp thụ lớn nhờ nếp gấp, lông ruột, vi nhung mao.
? Sản phẩm tiêu hóa cuối cùng của protein được hấp thụ là
= amino acid
- glucose
- acid béo
- glycerol
> Nhờ trypsin, chymotrypsin, peptidase…
? Các nhóm chất cần có trong chế độ ăn hợp lí gồm carbohydrate, lipid, protein, vitamin, khoáng và
= nước
- cellulose duy nhất
- rượu
- chất phụ gia
> Cần cân đối cả 6 nhóm.
? Béo phì thường do
= năng lượng đưa vào thường xuyên lớn hơn năng lượng tiêu hao
- ăn thiếu năng lượng kéo dài
- uống đủ nước
- tập thể dục đều đặn
> Phần dư tích lũy dưới dạng mỡ.
?ds So sánh tiêu hóa nội bào và ngoại bào.
+ Tiêu hóa nội bào chỉ tiêu hóa được thức ăn kích thước nhỏ. > Giới hạn bởi kích thước tế bào.
- Tiêu hóa ngoại bào diễn ra trong lysosome. > Diễn ra trong túi hoặc ống tiêu hóa.
+ Thủy tức có cả hai hình thức. > Ngoại bào trong túi, sau đó nội bào.
- Người tiêu hóa thức ăn chủ yếu bằng nội bào. > Người tiêu hóa ngoại bào trong ống tiêu hóa.
?ds Xét tiêu hóa ở người.
+ Răng nghiền thức ăn là tiêu hóa cơ học. > Làm nhỏ thức ăn, tăng diện tích tiếp xúc với enzyme.
- Pepsin hoạt động tốt trong môi trường kiềm. > Pepsin cần môi trường acid.
+ Dịch tụy chứa enzyme tiêu hóa cả tinh bột, lipid và protein. > Amylase, lipase, trypsin…
- Ruột già là nơi tiêu hóa hóa học mạnh nhất. > Ruột non mới là nơi mạnh nhất.
?ds Xét chế độ ăn uống.
+ Nhu cầu năng lượng phụ thuộc tuổi, giới tính, hoạt động. > Trẻ đang lớn, người lao động nặng cần nhiều hơn.
- Chỉ cần ăn đủ năng lượng, không cần đủ chất. > Phải đủ cả vitamin, khoáng, chất thiết yếu.
+ Rau, trái cây giúp phòng táo bón. > Cung cấp chất xơ, nước, vitamin.
- Nhịn ăn sáng là cách giảm cân tốt nhất. > Dễ gây mệt, hạ đường huyết, viêm dạ dày.
?tl Vì sao ruột non là nơi hấp thụ chất dinh dưỡng chủ yếu?
> Ruột non dài, niêm mạc có nhiều nếp gấp, trên đó có lông ruột và vi nhung mao làm diện tích bề mặt rất lớn. Thành lông ruột mỏng, có mạng mao mạch máu và mạch bạch huyết dày đặc. Thức ăn đến ruột non đã được tiêu hóa thành chất đơn giản. Hấp thụ theo cơ chế thụ động và chủ động.
?tl Trình bày quá trình tiêu hóa của thủy tức.
> Xúc tu bắt mồi đưa qua miệng vào túi tiêu hóa. Tế bào tuyến trên thành túi tiết enzyme phân giải mồi thành mảnh nhỏ (ngoại bào). Tế bào thành túi thực bào các mảnh nhỏ và tiếp tục tiêu hóa nội bào. Chất bã thải qua miệng.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Nhai kĩ cơm thấy có vị ngọt vì
= tinh bột được amylase biến đổi thành maltose
- protein thành amino acid
- lipid thành glycerol
- nước bọt chứa nhiều đường
> Nhai kĩ làm thức ăn nhỏ, thấm đều nước bọt.
? Người bị cắt túi mật nên hạn chế ăn
= nhiều chất béo trong một bữa
- cơm
- rau xanh
- trái cây
> Mật không được dự trữ, cô đặc nên tiêu hóa lipid kém hơn.
? Dạ dày không bị dịch vị phân hủy chủ yếu nhờ
= lớp chất nhầy phủ niêm mạc
- dịch vị không có acid
- dạ dày không có protein
- dịch mật trung hòa trong dạ dày
> Khi lớp nhầy tổn thương (do HP, rượu, thuốc giảm đau) dễ bị loét.
? Người bị nhiễm khuẩn HP thường được khuyên không dùng chung bát đũa vì vi khuẩn này
= có thể lây qua đường ăn uống
- chỉ lây qua máu
- lây qua muỗi
- di truyền từ bố mẹ
> HP là nguyên nhân hàng đầu gây viêm loét dạ dày.
? Một người bị tiêu chảy nhiều lần cần được bổ sung trước hết
= nước và chất điện giải (oresol)
- thật nhiều chất béo
- nước ngọt có ga
- chất xơ liều cao
> Tiêu chảy làm mất nước, Na⁺, K⁺, có thể nguy hiểm tính mạng.
? Khi đồ ăn chứa cellulose qua ống tiêu hóa người, cellulose
= hầu như không được tiêu hóa nhưng giúp nhu động ruột
- được phân giải thành glucose trong dạ dày
- được hấp thụ nguyên vẹn vào máu
- gây độc cho ruột
> Người không có enzyme phân giải cellulose.
? Sán dây kí sinh trong ruột người không có cơ quan tiêu hóa vẫn sống được vì
= hấp thụ chất dinh dưỡng đã tiêu hóa qua bề mặt cơ thể
- tự quang hợp
- không cần năng lượng
- sống bằng khí `O2`
> Chúng lấy chất dinh dưỡng của vật chủ gây suy dinh dưỡng.
? So với uống thuốc viên, ăn rau quả tươi để có vitamin tốt hơn vì rau quả
= còn cung cấp chất xơ, khoáng, nước và ít nguy cơ thừa chất
- không chứa vitamin
- chứa toàn lipid
- không cần tiêu hóa
> Chỉ dùng thuốc bổ khi có chỉ định.
? Trong bốn loại thực phẩm cùng khối lượng 100 g, loại cho nhiều năng lượng nhất là
= dầu ăn
- cơm trắng
- thịt nạc
- rau cải
> 1 g lipid cho khoảng 9,3 kcal, gấp hơn hai lần carbohydrate, protein.
?ds Cho thông tin: học sinh A (nam, 16 tuổi) cần 2 800 kcal/ngày, ăn vào 3 500 kcal/ngày trong nhiều tháng, ít vận động.
+ A có nguy cơ béo phì. > Dư 700 kcal mỗi ngày.
+ A nên giảm đồ chiên, nước ngọt và tăng vận động. > Giảm năng lượng vào, tăng tiêu hao.
- A nên nhịn ăn hoàn toàn để giảm cân nhanh. > Gây thiếu chất, hại sức khỏe.
- Phần năng lượng dư được thải hết qua phân. > Phần lớn tích lũy thành mỡ.
?ds Thí nghiệm với ba ống nghiệm ở 37 °C: ống 1: hồ tinh bột + nước bọt; ống 2: hồ tinh bột + nước bọt đã đun sôi; ống 3: hồ tinh bột + nước bọt + HCl. Sau 15 phút nhỏ iodine.
+ Ống 1 không có màu xanh tím rõ. > Tinh bột đã bị amylase phân giải.
+ Ống 2 có màu xanh tím. > Enzyme bị nhiệt làm mất hoạt tính.
- Ống 3 không có màu xanh tím. > Môi trường acid làm amylase ngừng hoạt động, tinh bột còn nguyên.
- Thí nghiệm chứng tỏ amylase phân giải được protein. > Chỉ cho thấy tác dụng lên tinh bột.
?so Một bữa ăn có 100 g carbohydrate, 30 g protein, 20 g lipid. Tính năng lượng (kcal), biết 1 g carbohydrate hoặc protein cho 4,1 kcal; 1 g lipid cho 9,3 kcal. | 719 | kcal
> (100 + 30) · 4,1 + 20 · 9,3 = 533 + 186 = 719 (kcal).
?so Chỉ số khối cơ thể BMI = khối lượng (kg) : bình phương chiều cao (m). Một người nặng 64 kg, cao 1,6 m có BMI bằng bao nhiêu? | 25 |
> 64 : 1,6² = 64 : 2,56 = 25.
?so Một người cần 2 050 kcal/ngày, trong đó 20% từ protein. Cần bao nhiêu gam protein mỗi ngày? (1 g protein cho 4,1 kcal) | 100 | g
> 2 050 · 20% = 410 (kcal); 410 : 4,1 = 100 (g).
?tl So sánh tiêu hóa ở động vật có túi tiêu hóa và động vật có ống tiêu hóa.
> Giống: đều có tiêu hóa ngoại bào nhờ enzyme, tiêu hóa được thức ăn lớn. Khác: túi tiêu hóa có một lỗ thông, thức ăn lẫn chất thải, dịch tiêu hóa bị loãng, ít chuyên hóa, có thêm tiêu hóa nội bào. Ống tiêu hóa có miệng và hậu môn, thức ăn đi một chiều, dịch tiêu hóa không bị loãng, mỗi đoạn chuyên hóa một chức năng nên hiệu quả cao hơn.
?tl Đề xuất năm việc học sinh nên làm để phòng bệnh tiêu hóa.
> Ăn chín, uống sôi, rửa tay trước khi ăn. Ăn đúng bữa, nhai kĩ, không vừa ăn vừa xem điện thoại. Ăn đủ nhóm chất, nhiều rau quả, hạn chế đồ cay, mặn, chiên rán, nước ngọt. Không vận động mạnh ngay sau ăn. Tẩy giun định kì, khám khi đau bụng kéo dài, không tự ý dùng thuốc giảm đau.
# nc | Bài tập vận dụng | Nâng cao | 30
? Một chất ức chế lipase được dùng làm thuốc giảm cân. Tác dụng phụ dễ gặp là
= phân có nhiều mỡ, thiếu vitamin A, D, E, K
- đường huyết tăng cao
- protein không được tiêu hóa
- tinh bột không được tiêu hóa
> Các vitamin này tan trong lipid, hấp thụ cùng lipid.
? Trẻ bị bệnh làm lông ruột teo phẳng (ví dụ khi không dung nạp gluten) thường còi cọc vì
= diện tích hấp thụ của ruột non giảm mạnh
- dạ dày không tiết acid
- gan không tiết mật
- thực quản không có nhu động
> Chất dinh dưỡng không được hấp thụ dù ăn đủ.
?ds Hoạt tính của ba enzyme tiêu hóa X, Y, Z đạt cực đại ở pH lần lượt 2; 7; 8 (số liệu giả định).
+ X có thể là pepsin. > Hoạt động trong dịch vị acid.
+ Y có thể là amylase nước bọt. > Nước bọt gần trung tính.
- Z hoạt động tốt nhất trong dạ dày. > pH 8 phù hợp ruột non, ví dụ trypsin.
- Uống nhiều thuốc trung hòa acid sẽ làm X hoạt động mạnh hơn. > pH dạ dày tăng làm pepsin giảm hoạt tính.
?so Một học sinh dư 310 kcal mỗi ngày. Nếu toàn bộ tích lũy thành mỡ (9,3 kcal/g) thì sau 30 ngày tăng bao nhiêu kg mỡ? | 1 | kg
> 310 · 30 : 9,3 = 1 000 (g) = 1 (kg).
?tl Một bạn nữ 16 tuổi muốn giảm cân nên chỉ ăn rau và uống nước trong một tháng. Phân tích hậu quả và đề xuất kế hoạch hợp lí.
> Hậu quả: thiếu năng lượng, protein, lipid, sắt, calcium, vitamin tan trong lipid; cơ thể phân giải cơ, mệt mỏi, rối loạn kinh nguyệt, giảm miễn dịch, chậm phát triển chiều cao, dễ tăng cân lại. Kế hoạch: tính BMI trước để biết có cần giảm không; ăn đủ nhóm chất, giảm đường, đồ chiên, giữ protein, rau; chia 3 bữa chính; vận động 60 phút mỗi ngày, ngủ đủ; giảm chậm; hỏi ý kiến bác sĩ dinh dưỡng.
?tl Giải thích vì sao phần lớn thuốc tiêm insulin (một loại protein) không dùng theo đường uống.
> Insulin là protein. Nếu uống, nó bị pepsin, trypsin, peptidase trong ống tiêu hóa phân giải thành peptide, amino acid, mất tác dụng; phân tử lớn cũng khó hấp thụ nguyên vẹn qua ruột. Vì vậy phải tiêm để insulin vào máu ở dạng còn hoạt tính.
""")
