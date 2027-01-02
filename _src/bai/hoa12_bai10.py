from thpt import bai
B = bai("hoa12", 10, "Protein và enzyme", "🥚", """
🧬 | Protein | Khái niệm, đặc điểm cấu tạo, dạng sợi và dạng cầu
🧪 | Tính chất hóa học | Thủy phân, phản ứng màu, đông tụ
❤️ | Vai trò của protein | Với cơ thể và sự sống
⚙️ | Enzyme | Xúc tác sinh học, ứng dụng trong công nghệ sinh học
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm và cấu tạo protein
: a) Protein là hợp chất [[cao phân tử|có phân tử khối nhỏ|vô cơ]], tạo thành từ một hay nhiều chuỗi [[polypeptide|polysaccharide|polyester]].
: b) Insulin gồm hai chuỗi polypeptide nối với nhau bằng liên kết [[disulfide|glycoside|ester]] (–S–S–).
: c) Protein đơn giản khi thủy phân chỉ cho các [[α-amino acid|monosaccharide|acid béo]]. Protein phức tạp còn có thêm thành phần [["phi protein"|glucose tự do|nước]] như nucleic acid, lipid.
@ Hoạt động 2. Tính tan của protein
% Không tan trong nước | Tan tạo dung dịch keo
* Keratin ở tóc, móng :: Không tan trong nước
* Collagen ở da, sụn :: Không tan trong nước
* Hemoglobin trong máu :: Tan tạo dung dịch keo
* Albumin trong lòng trắng trứng :: Tan tạo dung dịch keo
! protein dạng sợi không tan trong nước, nhiều protein dạng cầu tan được.
@ Hoạt động 3. Thí nghiệm với dung dịch lòng trắng trứng
% Đông tụ màu trắng | Màu tím | Chất rắn màu vàng
* Đun nóng :: Đông tụ màu trắng
* Cho vào `Cu(OH)2` trong môi trường kiềm :: Màu tím
* Thêm dung dịch `HNO3` đặc :: Chất rắn màu vàng
: Protein còn bị đông tụ bởi acid, base và ion kim loại [[nặng|kiềm]] như `Pb^2+`, `Hg^2+`.
@ Hoạt động 4. Vai trò của protein
: Protein tham gia xây dựng [[tế bào|phân tử nước|muối khoáng]], vận chuyển các chất, điều hòa trao đổi chất, xúc tác phản ứng sinh hóa và [[bảo vệ cơ thể|tạo ra khí oxygen]]. Thức ăn giàu protein cung cấp các amino acid [[thiết yếu|không cần thiết]].
@ Hoạt động 5. Enzyme
: a) Phần lớn enzyme là [[protein|lipid|carbohydrate]] có khả năng xúc tác cho các phản ứng hóa học và sinh hóa.
: b) Mỗi enzyme chỉ xúc tác cho một hoặc một số phản ứng nhất định, tức là có tính chọn lọc [[cao|thấp]].
: c) Phản ứng có enzyme thường [[nhanh hơn|chậm hơn]] nhiều lần so với dùng xúc tác hóa học.
@@ II. Luyện tập
@ Bài 1. Ghép enzyme với phản ứng
% Amylase | Protease | Lipase
* Thủy phân tinh bột :: Amylase
* Thủy phân protein :: Protease
* Thủy phân chất béo :: Lipase
@w Bài 2. Viết phản ứng có enzyme xúc tác
Viết hai phương trình hóa học của phản ứng có enzyme xúc tác mà em biết.
> `C6H12O6 ->[enzyme] 2C2H5OH + 2CO2`<br>(C₆H₁₀O₅)ₙ + n`H2O` → n`C6H12O6` (enzyme amylase). Có thể nêu: thủy phân saccharose, oxi hóa ethanol thành acetic acid nhờ men giấm.
@@ III. Vận dụng
@w Bài 3. Giải thích hiện tượng
a) Vì sao nước cua khi đun nóng nổi lên từng mảng gạch cua? b) Vì sao khi ngộ độc chì hay thủy ngân qua đường ăn uống, người ta cho uống lòng trắng trứng hoặc sữa trước khi đưa đi cấp cứu?
> a) Protein trong nước cua bị đông tụ bởi nhiệt. b) Ion kim loại nặng làm protein trong sữa, trứng đông tụ, tạo chất không tan nên giảm hấp thụ vào cơ thể. Sau đó phải đưa ngay đến cơ sở y tế.
@w Bài 4. Giặt áo lụa
Vì sao không nên giặt áo len, áo lụa tơ tằm bằng xà phòng có tính kiềm mạnh và nước nóng?
> Len, tơ tằm có thành phần chính là protein. Kiềm và nhiệt độ cao làm protein bị thủy phân, biến đổi cấu trúc nên vải nhanh hỏng, co rút.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Protein được tạo thành từ các đơn vị
= α-amino acid
- monosaccharide
- acid béo
- alkene
> Nối với nhau bằng liên kết peptide.
? Khi thủy phân hoàn toàn một protein đơn giản thu được
= hỗn hợp các α-amino acid
- glucose
- glycerol và acid béo
- nucleic acid
> Protein đơn giản không có phần phi protein.
? Protein nào tan được trong nước tạo dung dịch keo?
= Albumin
- Keratin
- Collagen
- Myosin
> Albumin là protein dạng cầu trong lòng trắng trứng.
? Protein có nhiều ở tóc, móng là
= keratin
- albumin
- hemoglobin
- insulin
> Là protein dạng sợi.
? Protein tác dụng với `Cu(OH)2` trong môi trường kiềm tạo màu
= tím
- xanh lam
- vàng
- đỏ gạch
> Phản ứng màu biuret.
? Nhỏ `HNO3` đặc vào dung dịch lòng trắng trứng tạo thành
= chất rắn màu vàng
- dung dịch màu tím
- kết tủa đen
- khí không màu
> Do nitro hóa vòng benzene trong một số gốc amino acid và protein đông tụ.
? Khi đun nóng dung dịch lòng trắng trứng, protein
= đông tụ
- thăng hoa
- tan tốt hơn
- chuyển thành glucose
> Cấu trúc ban đầu của protein bị biến đổi.
? Sữa tươi để lâu ngoài không khí bị vón cục do
= protein trong sữa bị đông tụ bởi acid
- chất béo bị oxi hóa
- đường lactose kết tủa
- nước bay hơi hết
> Vi khuẩn lên men tạo lactic acid.
? Bản chất của phần lớn enzyme là
= protein
- lipid
- carbohydrate
- muối vô cơ
> Nên enzyme mất hoạt tính khi bị đun nóng mạnh.
? Đặc điểm của xúc tác enzyme là
= tính chọn lọc cao, tốc độ phản ứng lớn
- xúc tác được cho mọi phản ứng
- chỉ hoạt động ở nhiệt độ rất cao
- bị tiêu hao hết sau phản ứng
> Mỗi enzyme chỉ xúc tác cho một hoặc một số phản ứng.
? Enzyme có trong nước bọt giúp thủy phân tinh bột là
= amylase
- pepsin
- lipase
- cellulase
> Pepsin ở dạ dày, thủy phân protein.
? Protein trong hồng cầu làm nhiệm vụ vận chuyển oxygen là
= hemoglobin
- collagen
- insulin
- albumin
> Thuộc loại protein phức tạp, có nhóm heme.
? Thực phẩm nào giàu protein nhất?
= Thịt, cá, trứng
- Gạo, khoai
- Mía, mật ong
- Dầu ăn
> Các loại đậu cũng giàu protein.
? Để phân biệt lụa tơ tằm và vải sợi bông, người ta đốt thử. Khi cháy, tơ tằm có mùi
= khét như tóc cháy
- thơm trái cây
- giống giấy cháy
- hắc của khí chlorine
> Tơ tằm là protein, sợi bông là cellulose.
?ds Xét tính chất của protein.
+ Bị thủy phân bởi acid, base hoặc enzyme. > Cắt liên kết peptide.
+ Có phản ứng màu biuret. > Chứa nhiều liên kết peptide.
- Tất cả protein đều tan tốt trong nước. > Protein dạng sợi không tan.
+ Bị đông tụ bởi ion kim loại nặng. > Ví dụ `Pb^2+`, `Hg^2+`.
?ds Xét enzyme.
+ Là chất xúc tác sinh học. > Làm tăng tốc độ phản ứng.
- Một enzyme xúc tác cho mọi phản ứng trong cơ thể. > Tính chọn lọc cao.
+ Nhiệt độ quá cao làm enzyme mất hoạt tính. > Protein bị biến tính.
+ Được dùng trong sản xuất thực phẩm, dược phẩm. > Ứng dụng công nghệ sinh học.
?tl Phân biệt ba dung dịch: glucose, lòng trắng trứng, hồ tinh bột bằng phương pháp hóa học.
> Nhỏ dung dịch iodine: hồ tinh bột có màu xanh tím. Hai mẫu còn lại cho vào `Cu(OH)2` trong kiềm ở nhiệt độ thường: lòng trắng trứng tạo màu tím, glucose tạo dung dịch xanh lam.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Cho các chất: Gly–Ala, Gly–Ala–Val, albumin, glucose. Số chất tạo màu tím với `Cu(OH)2` trong kiềm là
= 2
- 1
- 3
- 4
> Gly–Ala–Val và albumin; glucose tạo dung dịch xanh lam.
? Hemoglobin chứa 0,34% khối lượng Fe. Biết mỗi phân tử có 4 nguyên tử Fe (M = 56), phân tử khối của hemoglobin khoảng
= 65 900
- 16 500
- 32 900
- 131 800
> 4·56/0,0034 = 65 882.
? Khi nấu canh cua, protein nổi lên là do
= sự đông tụ
- sự thủy phân hoàn toàn
- sự đốt cháy
- sự hòa tan
> Nhiệt làm protein đông tụ.
? Trong quá trình làm đậu phụ, người ta thêm nước chua hoặc thạch cao vào sữa đậu nành nóng để
= làm đông tụ protein
- thủy phân tinh bột
- xà phòng hóa chất béo
- diệt khuẩn
> Acid hoặc ion `Ca^2+` làm protein đậu nành đông tụ.
? Cho protein X có 1 nguyên tử S trong mỗi phân tử và chứa 0,25% S về khối lượng. Phân tử khối của X là
= 12 800
- 8 000
- 25 600
- 6 400
> 32/0,0025 = 12 800.
? Dứa chứa enzyme bromelain, khi ướp thịt với dứa thì thịt mềm nhanh vì enzyme này
= thủy phân một phần protein của thịt
- làm đông tụ protein của thịt
- hòa tan chất béo
- tạo thêm protein mới
> Bromelain là một protease.
? So với xúc tác `H2SO4` loãng, việc dùng enzyme để thủy phân tinh bột có ưu điểm
= điều kiện êm dịu, chọn lọc cao
- không cần nước
- dùng được ở 200 °C
- xúc tác được mọi phản ứng
> Enzyme hoạt động ở nhiệt độ gần nhiệt độ cơ thể, pH thích hợp.
? Phát biểu nào <b>sai</b>?
= Protein phản ứng với `Cu(OH)2` trong kiềm tạo màu xanh lam
- Protein dạng sợi không tan trong nước
- Protein là polymer thiên nhiên
- Thủy phân protein thu được α-amino acid
> Màu đặc trưng là màu tím.
?ds Chia dung dịch lòng trắng trứng vào bốn ống nghiệm. Ống 1 đun nóng, ống 2 thêm `HNO3` đặc, ống 3 thêm `CuSO4` và NaOH, ống 4 thêm dung dịch `Pb(NO3)2`.
+ Ống 1 xuất hiện chất rắn màu trắng. > Protein đông tụ.
- Ống 2 xuất hiện màu tím. > Chất rắn màu vàng.
+ Ống 3 có màu tím. > Phản ứng màu biuret.
+ Ống 4 có kết tủa. > Ion kim loại nặng làm protein đông tụ.
?ds Bột giặt sinh học chứa protease, lipase.
+ Protease giúp làm sạch vết máu, vết sữa. > Thủy phân protein.
+ Lipase giúp làm sạch vết dầu mỡ. > Thủy phân chất béo.
- Nên giặt với nước sôi để enzyme hoạt động mạnh nhất. > Enzyme mất hoạt tính.
- Nên dùng bột giặt này cho áo len. > Protease làm hỏng sợi protein.
?so Một quả trứng có khoảng 6,5 g protein. Người nặng 60 kg cần khoảng 0,8 g protein cho mỗi kg cơ thể mỗi ngày. Lượng protein cần mỗi ngày là bao nhiêu gam? | 48 | g
> 60·0,8 = 48 g, tương đương hơn 7 quả trứng nên cần ăn nhiều loại thực phẩm khác nhau.
?so Thủy phân hoàn toàn 500 g protein X thu được 178 g alanine. Nếu phân tử khối của X là 50 000 thì số đơn vị alanine trong một phân tử X là bao nhiêu? | 200 | đơn vị
> n(X) = 0,01 mol, n(Ala) = 2 mol, tỉ lệ 200.
?tl Giải thích vì sao cồn 70° được dùng để sát khuẩn.
> Ethanol thấm qua màng tế bào vi khuẩn, làm đông tụ protein khiến vi khuẩn chết. Cồn quá đặc (trên 90°) làm protein lớp ngoài đông tụ quá nhanh, tạo lớp ngăn cản cồn thấm sâu nên hiệu quả kém hơn.
# nc | Vận dụng, nâng cao | Nâng cao | 20
? Một enzyme hoạt động tốt nhất ở 37 °C, pH = 2. Enzyme này nhiều khả năng có ở
= dạ dày
- khoang miệng
- ruột non
- máu
> Dịch vị có môi trường acid mạnh, ví dụ pepsin.
? Một mẫu 40,6 g tripeptide mạch hở X (chỉ tạo từ glycine và alanine) có số mol là 0,2 mol. Thành phần của X là
= 2 Gly, 1 Ala
- 1 Gly, 2 Ala
- 3 Gly
- 3 Ala
> M(X) = 203 = 2·75 + 89 − 36.
?ds Khảo sát một enzyme ở các nhiệt độ 20, 37, 50, 80 °C, tốc độ phản ứng tương đối lần lượt là 30, 100, 60, 0.
+ Trong các nhiệt độ đã thử, enzyme hoạt động tốt nhất ở 37 °C. > Tốc độ lớn nhất.
- Tốc độ phản ứng luôn tăng khi nhiệt độ tăng. > Giảm từ 50 °C.
+ Ở 80 °C enzyme mất hoạt tính. > Protein đã biến tính.
- Làm nguội từ 80 °C về 37 °C thì enzyme chắc chắn hoạt động lại như cũ. > Sự đông tụ thường không thuận nghịch.
?so Mỗi phân tử enzyme catalase có thể phân hủy 5 triệu phân tử `H2O2` trong 1 phút. Trong 2 phút, 3 phân tử enzyme phân hủy được bao nhiêu triệu phân tử? | 30 | triệu
> 5·2·3 = 30 triệu.
?tl Nêu ba ứng dụng của enzyme trong thực phẩm, dược phẩm, kĩ thuật di truyền và lợi ích so với xúc tác hóa học.
> Thực phẩm: amylase sản xuất glucose, mạch nha; rennin làm phô mai. Dược phẩm: enzyme tiêu hóa bổ sung, enzyme trong sản xuất thuốc kháng sinh. Kĩ thuật di truyền: enzyme cắt, nối DNA. Lợi ích: điều kiện êm dịu, chọn lọc cao, ít sản phẩm phụ, ít ô nhiễm.
""")
