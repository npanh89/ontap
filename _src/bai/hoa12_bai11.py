from thpt import bai
B = bai("hoa12", 11, "Ôn tập chương 3", "📚", """
🗂️ | Hệ thống kiến thức | Amine, amino acid, peptide, protein, enzyme
🔍 | Nhận biết | Quỳ tím, nước bromine, Cu(OH)₂ trong kiềm
🧮 | Bài tập tổng hợp | Muối của amine, amino acid, thủy phân peptide
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Nhận ra loại hợp chất
% Amine | Amino acid | Peptide | Protein
* `C2H5NH2` :: Amine
* `H2NCH2COOH` :: Amino acid
* Gly–Ala–Val :: Peptide
* Albumin :: Protein
* Aniline :: Amine
@ Hoạt động 2. So sánh tính chất
: a) Amine có tính [[base|acid|lưỡng tính]], amino acid có tính [[lưỡng tính|base|trung hòa]].
: b) Peptide và protein đều bị [[thủy phân|trùng hợp|ester hóa]] trong môi trường acid, base hoặc nhờ enzyme, tạo ra α-amino acid.
: c) Protein và peptide có từ [[hai|một]] liên kết peptide trở lên có phản ứng màu biuret, tạo màu [[tím|vàng|xanh lam]].
@ Hoạt động 3. Ghép thuốc thử với hiện tượng
% Kết tủa trắng | Quỳ tím hóa xanh | Màu vàng | Khí nitrogen
* Aniline với nước bromine :: Kết tủa trắng
* Dung dịch methylamine với quỳ tím :: Quỳ tím hóa xanh
* Lòng trắng trứng với `HNO3` đặc :: Màu vàng
* Ethylamine với `HNO2` :: Khí nitrogen
@@ II. Luyện tập
@w Bài 1. Viết phương trình
Viết phương trình của: a) aniline với HCl; b) glycine với HCl; c) Ala–Gly với dung dịch NaOH dư, đun nóng.
> a) `C6H5NH2 + HCl -> C6H5NH3Cl`<br>b) `H2NCH2COOH + HCl -> ClH3NCH2COOH`<br>c) Ala–Gly + 2NaOH → `CH3CH(NH2)COONa` + `H2NCH2COONa` + `H2O`
@w Bài 2. Nhận biết
Phân biệt các dung dịch: glycine, ethylamine, glutamic acid, lòng trắng trứng.
> Quỳ tím: ethylamine hóa xanh, glutamic acid hóa đỏ. Hai mẫu còn lại dùng `Cu(OH)2` trong kiềm: lòng trắng trứng tạo màu tím, glycine thì không.
@@ III. Vận dụng
@w Bài 3. Bữa ăn đủ chất
Một học sinh ăn chay trường. Hãy gợi ý cách bổ sung đủ amino acid thiết yếu.
> Phối hợp ngũ cốc (gạo, ngô) với các loại đậu, đậu nành, nấm, hạt; nếu chế độ ăn cho phép thì thêm trứng, sữa. Mỗi nguồn thiếu một số amino acid khác nhau nên phối hợp sẽ bù cho nhau.
""", r"""
# cb | Ôn lý thuyết | Cơ bản | 25
? Số đồng phân amine bậc hai có công thức `C3H9N` là
= 1
- 2
- 3
- 4
> Chỉ có `CH3CH2NHCH3`.
? Chất nào là arylamine?
= `C6H5NH2`
- `CH3NH2`
- `C6H5CH2NH2`
- `(CH3)2NH`
> N gắn trực tiếp vào vòng benzene.
? Dung dịch nào <b>không</b> làm đổi màu quỳ tím?
= Glycine
- Methylamine
- Glutamic acid
- Lysine
> Số nhóm –`NH2` và –COOH bằng nhau.
? Chất vừa tác dụng với HCl vừa tác dụng với NaOH là
= alanine
- aniline
- ethylamine
- acetic acid
> Amino acid có tính lưỡng tính.
? Chất tạo kết tủa trắng với nước bromine là
= aniline
- ethylamine
- glycine
- alanine
> Kết tủa 2,4,6-tribromoaniline.
? Chất có phản ứng màu biuret là
= Ala–Gly–Ala
- Ala–Gly
- glycine
- ethylamine
> Cần ít nhất hai liên kết peptide.
? Amino acid có công thức `(CH3)2CHCH(NH2)COOH` là
= valine
- alanine
- glycine
- lysine
> Kí hiệu Val, M = 117.
? Amino acid đầu N của peptide Val–Ala–Gly là
= valine
- alanine
- glycine
- không xác định được
> Viết bên trái.
? Alkylamine bậc một tác dụng với `HNO2` ở nhiệt độ thường giải phóng
= khí `N2`
- khí `NH3`
- khí `NO2`
- khí `CO2`
> Kèm theo alcohol.
? Thủy phân hoàn toàn protein đơn giản thu được
= α-amino acid
- β-amino acid
- glucose
- amine
> Đơn vị cấu tạo của protein.
? Trong các amine sau, amine có tính base yếu nhất là
= aniline
- methylamine
- ethylamine
- dimethylamine
> Cặp electron trên N bị hút vào vòng benzene.
? Khi cho dung dịch `CuSO4` tác dụng với methylamine dư, sản phẩm chứa đồng là
= phức chất tan màu xanh lam
- kết tủa nâu đỏ
- đồng kim loại
- kết tủa trắng
> `Cu(OH)2` tan trong methylamine dư.
? Enzyme amylase xúc tác thủy phân
= tinh bột
- protein
- chất béo
- cellulose
> Mỗi enzyme có tính chọn lọc cao.
?ds Cho các phát biểu về amine và amino acid.
- Dung dịch aniline làm quỳ tím chuyển xanh. > Tính base rất yếu.
+ Glycine là chất rắn, tan tốt trong nước. > Dạng ion lưỡng cực.
+ Ethylamine tan tốt trong nước. > Tạo liên kết hydrogen.
- Mọi amino acid đều làm đổi màu quỳ tím. > Glycine, alanine, valine thì không.
?ds Cho các phát biểu về peptide, protein.
+ Liên kết peptide có dạng –CO–NH–. > Nối hai đơn vị α-amino acid.
- Tất cả peptide đều có phản ứng màu biuret. > Trừ dipeptide.
+ Protein bị đông tụ khi đun nóng. > Cấu trúc bị biến đổi.
+ Hemoglobin là protein phức tạp. > Có phần phi protein là heme.
# lt | Bài tập tính toán | Trung bình | 40
? Cho 7,5 g glycine tác dụng vừa đủ với NaOH thu được khối lượng muối là
= 9,7 g
- 11,15 g
- 9,5 g
- 7,7 g
> n = 0,1 mol, M muối = 97.
? Trung hòa 23,6 g amine đơn chức cần 400 mL dung dịch HCl 1 M. Công thức phân tử của amine là
= `C3H9N`
- `C2H7N`
- `C4H11N`
- `CH5N`
> M = 23,6/0,4 = 59.
? Thủy phân hoàn toàn 14,6 g Gly–Ala trong dung dịch NaOH dư thu được khối lượng muối là
= 20,8 g
- 18,6 g
- 22,6 g
- 16,8 g
> n = 0,1; muối 9,7 + 11,1 = 20,8 g.
? Cho 18,6 g aniline tác dụng với HCl dư thu được khối lượng muối là
= 25,9 g
- 22,25 g
- 29,55 g
- 18,8 g
> 18,6 + 0,2·36,5 = 25,9 g.
? Khử 12,3 g nitrobenzene với hiệu suất 90% thu được khối lượng aniline là
= 8,37 g
- 9,30 g
- 11,07 g
- 7,44 g
> 0,1·0,9·93 = 8,37 g.
? Thủy phân không hoàn toàn Ala–Gly–Glu–Val thu được tối đa bao nhiêu dipeptide khác nhau?
= 3
- 2
- 4
- 6
> Ala–Gly, Gly–Glu, Glu–Val.
? Amino acid X có dạng `H2N–R–COOH`. Cho 0,1 mol X tác dụng với HCl dư thu được 12,55 g muối. X là
= alanine
- glycine
- valine
- lysine
> M muối = 125,5, M(X) = 89.
? Cho 0,2 mol lysine tác dụng với HCl dư, số mol HCl phản ứng là
= 0,4
- 0,2
- 0,6
- 0,1
> Hai nhóm –`NH2`.
?ds Cho 0,1 mol glycine vào 150 mL dung dịch HCl 1 M được dung dịch X. Cho X tác dụng với dung dịch NaOH dư.
+ Trong X có HCl dư 0,05 mol. > 0,15 − 0,1.
- Số mol NaOH phản ứng là 0,2 mol. > 0,1 + 0,15 = 0,25 mol.
+ Dung dịch thu được chứa `H2NCH2COONa` và NaCl. > Ngoài ra có NaOH dư.
+ Khối lượng NaCl tạo thành là 8,775 g. > 0,15·58,5.
?ds Bốn dung dịch X, Y, Z, T: X làm quỳ tím hóa xanh; Y tạo kết tủa trắng với nước bromine; Z tạo màu tím với `Cu(OH)2` trong kiềm; T không có các hiện tượng trên nhưng tác dụng với cả HCl và NaOH.
+ X có thể là ethylamine. > Tính base.
+ Y có thể là aniline. > Phản ứng thế ở vòng thơm.
- Z có thể là Gly–Ala. > Dipeptide không có phản ứng biuret.
+ T có thể là alanine. > Lưỡng tính, không đổi màu quỳ tím.
?so Đốt cháy hoàn toàn 0,1 mol ethylamine thu được bao nhiêu lít khí `N2` (đkc)? (làm tròn đến hàng phần trăm) | 1.24 | L
> n(`N2`) = 0,05 mol; V = 1,2395 ≈ 1,24 L.
?so Tính khối lượng muối thu được khi cho 26,7 g alanine tác dụng vừa đủ với NaOH (đơn vị gam). | 33.3 | g
> n = 0,3 mol; 0,3·111 = 33,3 g.
?so Cho 20,3 g Gly–Gly–Ala (M = 203) thủy phân hoàn toàn nhờ enzyme. Khối lượng glycine thu được là bao nhiêu gam? | 15 | g
> n = 0,1 mol; glycine 0,2 mol = 15 g.
?tl Cho 16,4 g hỗn hợp glycine và alanine tác dụng vừa đủ với 200 mL dung dịch NaOH 1 M. Tính khối lượng mỗi amino acid và khối lượng muối.
> x + y = 0,2; 75x + 89y = 16,4 ⇒ 14y = 1,4 ⇒ y = 0,1, x = 0,1. Glycine 7,5 g, alanine 8,9 g. Muối: 9,7 + 11,1 = 20,8 g.
# nc | Vận dụng, nâng cao | Nâng cao | 20
? Pentapeptide X (mạch hở) thủy phân hoàn toàn thu được 3 mol Gly, 1 mol Ala, 1 mol Val trên 1 mol X. Phân tử khối của X là
= 359
- 431
- 341
- 377
> 3·75 + 89 + 117 − 4·18 = 359.
? Một α-amino acid X chứa 40,45% C; 7,87% H; 15,73% N về khối lượng, còn lại là O. Công thức phân tử của X trùng với công thức đơn giản nhất là
= `C3H7NO2`
- `C2H5NO2`
- `C5H11NO2`
- `C4H9NO2`
> C : H : N : O = 3,37 : 7,87 : 1,12 : 2,25 = 3 : 7 : 1 : 2.
?ds Để tách riêng hỗn hợp aniline và phenol trong một dung môi hữu cơ, lắc hỗn hợp với dung dịch HCl dư, tách riêng lớp nước và lớp hữu cơ.
+ Aniline chuyển vào lớp nước. > Ở dạng `C6H5NH3Cl`.
+ Phenol ở lại lớp hữu cơ. > Phenol không tác dụng với HCl.
+ Cho NaOH dư vào lớp nước thu lại được aniline. > `C6H5NH3Cl + NaOH -> C6H5NH2 + NaCl + H2O`.
- Thay HCl bằng NaOH dư thì cả hai chất cùng vào lớp nước. > Chỉ phenol tác dụng với NaOH.
?so Cho 0,1 mol Gly–Ala–Val tác dụng với 400 mL dung dịch NaOH 1 M đun nóng, cô cạn dung dịch. Khối lượng chất rắn thu được là bao nhiêu gam? | 38.7 | g
> m peptide 24,5 + NaOH 16 − `H2O` 1,8 = 38,7 g (NaOH dư 0,1 mol nằm trong chất rắn).
?tl Hãy giải thích vì sao khi bị dính `HNO3` đặc vào da thì da có màu vàng và cần xử lí thế nào.
> Da có protein chứa gốc amino acid có vòng benzene, `HNO3` đặc nitro hóa các vòng này tạo sản phẩm màu vàng, đồng thời làm protein đông tụ, gây bỏng. Cần rửa ngay dưới vòi nước chảy ít nhất 15 phút, báo giáo viên và đến cơ sở y tế nếu bỏng nặng.
""")
