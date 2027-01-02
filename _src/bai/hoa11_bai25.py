from hoa11 import bai
B = bai(25, "Ôn tập chương 6: Hợp chất carbonyl, carboxylic acid", "🧩", """
🗂️ | Hệ thống kiến thức | So sánh aldehyde, ketone, carboxylic acid
🧪 | Nhận biết chất | Tollens, iodoform, quỳ tím, nước bromine
🔗 | Chuỗi chuyển hóa | Alcohol, aldehyde, acid, ester
🧮 | Bài toán tổng hợp | Tráng bạc, trung hòa, ester hóa
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Nhận diện nhóm chức
% Aldehyde | Ketone | Carboxylic acid | Ester
* `CH3CH2CHO` :: Aldehyde
* `CH3COCH3` :: Ketone
* `HCOOH` :: Carboxylic acid
* `CH3COOC2H5` :: Ester
* `C6H5COOH` :: Carboxylic acid
! C=O có mặt trong cả bốn loại chất; nhóm gắn với C=O quyết định tính chất.
@ Hoạt động 2. Phản ứng đặc trưng
: a) Aldehyde bị khử thành alcohol bậc [[I|II|III]], ketone bị khử thành alcohol bậc [[II|I|III]].
: b) Chất tham gia phản ứng tráng bạc là [[aldehyde|ketone|alcohol]].
: c) Chất có nhóm `CH3CO-` gắn với C hoặc H tác dụng với `I2`/NaOH tạo kết tủa [[vàng `CHI3`|trắng AgCl|đỏ gạch `Cu2O`]].
: d) Carboxylic acid làm quỳ tím hóa [[đỏ|xanh]], tác dụng với muối carbonate giải phóng [[`CO2`|`H2`|`O2`]].
: e) Carboxylic acid tác dụng với alcohol (`H2SO4` đặc) tạo [[ester|ether|aldehyde]].
@ Hoạt động 3. So sánh nhiệt độ sôi
Sắp xếp các chất có phân tử khối gần nhau: acetaldehyde, ethanol, propane, formic acid.
: a) Chất sôi ở nhiệt độ thấp nhất là [[propane|acetaldehyde|ethanol]].
: b) Chất sôi ở nhiệt độ cao nhất là [[formic acid|ethanol|acetaldehyde]].
: c) Acetaldehyde sôi ở nhiệt độ thấp hơn ethanol vì giữa các phân tử acetaldehyde [[không có liên kết hydrogen|có liên kết hydrogen|có liên kết ion]].
@@ II. Luyện tập
@ Bài 1. Hoàn thành sơ đồ
Ethylene → ethanol → X → acetic acid → Y (mùi thơm).
: a) X là [[`CH3CHO`|`CH3COCH3`|`C2H6`]], tạo ra khi ethanol tác dụng với [[CuO, t°|NaOH|`H2`]].
: b) X chuyển thành acetic acid nhờ [[nước bromine hoặc `O2` có xúc tác|`NaBH4`|`H2`, Ni]].
: c) Y là [[ester|aldehyde|ether]], tạo ra khi acetic acid tác dụng với alcohol có [[`H2SO4` đặc|NaOH|CuO]].
@ Bài 2. Chọn thuốc thử
% Quỳ tím | Thuốc thử Tollens | `I2` trong NaOH | Nước bromine
* Nhận ra acetic acid trong nhóm acetic acid, ethanol, acetone :: Quỳ tím
* Nhận ra propanal trong nhóm propanal, acetone (tạo kết tủa bạc) :: Thuốc thử Tollens
* Nhận ra acetone trong nhóm acetone, pentan-3-one :: `I2` trong NaOH
* Nhận ra acrylic acid trong nhóm acrylic acid, propanoic acid :: Nước bromine
@w Bài 3. Nhận biết bốn chất lỏng
Phân biệt: acetic acid, propanal, acetone, propan-1-ol.
> Quỳ tím hóa đỏ: acetic acid.<br>Thuốc thử Tollens, đun nhẹ, có lớp bạc: propanal.<br>`I2` trong NaOH, có kết tủa vàng: acetone.<br>Còn lại là propan-1-ol (kiểm tra bằng Na: có khí `H2`).
@@ III. Vận dụng
@w Bài 4. Làm giấm từ trái cây
Trình bày ngắn gọn quy trình làm giấm từ chuối hoặc dứa, giải thích vai trò của không khí trong từng giai đoạn.
> Rửa sạch, cắt nhỏ trái cây, thêm nước đường, một ít rượu và giấm cái (hoặc nước dừa), đậy bằng vải màn để nơi thoáng mát 2 – 4 tuần.<br>Giai đoạn 1: đường lên men thành ethanol, cần ít oxygen.<br>Giai đoạn 2: ethanol bị oxygen oxi hóa thành acetic acid nhờ men giấm, cần không khí nên chỉ đậy bằng vải thoáng.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Hợp chất nào sau đây là carboxylic acid?
= `C2H5COOH`
- `C2H5CHO`
- `CH3COCH3`
- `HCOOCH3`
> Có nhóm –COOH. `HCOOCH3` là ester.
? Tên thay thế của `CH3COCH2CH2CH3` là
= pentan-2-one
- pentan-4-one
- pentanal
- pentan-3-one
> Đánh số từ phía gần nhóm C=O.
? Chất nào sau đây vừa bị khử, vừa bị oxi hóa dễ dàng?
= `CH3CHO`
- `CH3COOH`
- `C2H6`
- `CH3COCH3`
> Aldehyde bị khử thành alcohol, bị oxi hóa thành carboxylic acid.
? Dung dịch chất nào sau đây làm quỳ tím hóa đỏ?
= HCOOH
- `C2H5OH`
- `CH3CHO`
- `CH3COCH3`
> Formic acid là acid.
? Chất nào sau đây <b>không</b> phản ứng với thuốc thử Tollens?
= Acetone
- Formaldehyde
- Acetaldehyde
- Benzaldehyde
> Acetone là ketone.
? Phản ứng của acetic acid với ethanol tạo ra
= `CH3COOC2H5`
- `C2H5OC2H5`
- `C2H5COOCH3`
- `CH3COCH3`
> Ethyl acetate và nước.
? Oxi hóa propan-2-ol bằng CuO thu được
= acetone
- propanal
- propanoic acid
- propene
> Alcohol bậc II cho ketone.
? Acid nào sau đây mạnh nhất trong nước?
= HCl
- `CH3COOH`
- `H2CO3`
- `C6H5OH`
> HCl là acid mạnh, phân li hoàn toàn; các chất còn lại là acid yếu.
? Khử `CH3COCH2CH3` bằng `NaBH4` thu được
= butan-2-ol
- butan-1-ol
- butane
- butanal
> Ketone bị khử thành alcohol bậc II.
? Công thức phân tử chung của carboxylic acid no, đơn chức, mạch hở là
= `C_{n}H_{2n}O2`
- `C_{n}H_{2n+2}O2`
- `C_{n}H_{2n}O`
- `C_{n}H_{2n-2}O2`
> Ví dụ `CH2O2`, `C2H4O2`.
? Muối `CH3COONa` có tên là
= sodium acetate
- sodium formate
- sodium carbonate
- sodium ethoxide
> Gốc acetate `CH3COO^-`.
? Trên phổ hồng ngoại, nhóm C=O của aldehyde, ketone, carboxylic acid có tín hiệu đặc trưng ở vùng số sóng khoảng
= 1 650 – 1 780 cm⁻¹
- 3 200 – 3 600 cm⁻¹
- 2 200 – 2 300 cm⁻¹
- 600 – 800 cm⁻¹
> Vùng 3 200 – 3 600 cm⁻¹ là tín hiệu O–H của alcohol.
? Chất dùng để sản xuất thủy tinh hữu cơ, có nhóm C=C và là ester của methacrylic acid được tổng hợp từ nguyên liệu đầu là
= acetone
- benzene
- glycerol
- ethanol
> Acetone cộng HCN, sau đó chuyển hóa thành methyl methacrylate, monomer của thủy tinh hữu cơ.
? Acetic acid phản ứng được với tất cả các chất trong dãy
= Mg, CuO, NaOH, `CaCO3`
- Cu, CuO, NaOH, `CaCO3`
- Mg, NaCl, NaOH, `Na2CO3`
- Ag, `Mg(OH)2`, `NaHCO3`, KOH
> Cu, Ag đứng sau H; NaCl không phản ứng với acetic acid.
? Lớp bạc trong phản ứng tráng bạc tạo ra do
= ion `Ag^+` nhận electron
- nguyên tử Ag nhường electron
- aldehyde bị khử
- `NH3` bị khử
> `Ag^+` là chất oxi hóa, bị khử thành Ag.
?ds Xét hợp chất có công thức `CH3CHO`.
+ Tên thông thường là acetaldehyde. > Tên thay thế là ethanal.
+ Tác dụng với `H2` (Ni, t°) tạo ethanol. > Phản ứng khử.
+ Có phản ứng tạo iodoform. > Có nhóm `CH3CO-`.
- Là đồng phân của ethanol. > `C2H4O` khác `C2H6O`.
?ds Xét các phát biểu về acid.
+ Formic acid có phản ứng tráng bạc. > Phân tử chứa nhóm –CHO.
- Benzoic acid là acid béo. > Là acid thơm.
+ Lactic acid có trong sữa chua. > Tạo ra do lên men lactic.
- Mọi carboxylic acid đều tan vô hạn trong nước. > Mạch carbon dài thì tan kém, ví dụ stearic acid không tan.
?ds Cho vào ba ống nghiệm: (1) acetaldehyde, (2) acetone, (3) acetic acid. Thêm `Cu(OH)2` vào từng ống.
+ Ở nhiệt độ thường, kết tủa trong ống (3) tan tạo dung dịch màu xanh. > `2CH3COOH + Cu(OH)2 -> (CH3COO)2Cu + 2H2O`.
+ Thêm NaOH và đun nóng, ống (1) có kết tủa đỏ gạch. > `Cu2O`.
- Thêm NaOH và đun nóng, ống (2) có kết tủa đỏ gạch. > Ketone không phản ứng.
- Chỉ dùng `Cu(OH)2` thì không phân biệt được ba chất này. > Phân biệt được: (3) hòa tan ở nhiệt độ thường, (1) cho đỏ gạch khi đun với kiềm, còn lại (2).
?tl Viết phương trình hóa học theo sơ đồ: propan-1-ol → propanal → propanoic acid → methyl propanoate.
> `C2H5CH2OH + CuO ->[t°] C2H5CHO + Cu + H2O`<br>`C2H5CHO + Br2 + H2O -> C2H5COOH + 2HBr`<br>`C2H5COOH + CH3OH <=>[H2SO4 đặc, t°] C2H5COOCH3 + H2O`
?tl Viết công thức cấu tạo và gọi tên các hợp chất mạch hở, đơn chức có công thức `C3H6O2` tác dụng được với NaOH.
> `CH3CH2COOH`: propanoic acid.<br>`CH3COOCH3`: methyl acetate.<br>`HCOOCH2CH3`: ethyl formate.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Cho các chất: formaldehyde, acetone, formic acid, acetic acid, acetaldehyde. Số chất có phản ứng tráng bạc là
= 3
- 2
- 4
- 5
> Formaldehyde, formic acid, acetaldehyde.
? Chất X có công thức `C4H8O2`, tác dụng với `Na2CO3` tạo khí. Số công thức cấu tạo của X là
= 2
- 1
- 3
- 4
> Butanoic acid và 2-methylpropanoic acid.
? Cho 0,1 mol mỗi chất: acetic acid, phenol, ethanol vào cùng một dung dịch NaOH dư. Số mol NaOH phản ứng là
= 0,2 mol
- 0,1 mol
- 0,3 mol
- 0,4 mol
> Acetic acid và phenol phản ứng, ethanol thì không.
? Trung hòa 50 g dung dịch acetic acid 6% cần bao nhiêu mL dung dịch NaOH 0,5 M?
= 100 mL
- 50 mL
- 200 mL
- 25 mL
> m = 3 g, n = 0,05 mol; V = 0,05 : 0,5 = 0,1 (L).
? Khi đun hỗn hợp acetic acid với hai alcohol methanol và ethanol (`H2SO4` đặc), số ester thu được tối đa là
= 2
- 1
- 3
- 4
> Methyl acetate và ethyl acetate.
? Chất X mạch hở, `C3H6O`. X không làm mất màu nước bromine, không có phản ứng tráng bạc. X là
= acetone
- propanal
- prop-2-en-1-ol
- methoxyethene
> Các chất còn lại đều làm mất màu nước bromine.
? Oxi hóa 0,2 mol alcohol đơn chức bậc I thu được aldehyde X; cho X phản ứng với Tollens dư thu được 86,4 g Ag (các phản ứng hoàn toàn). Alcohol ban đầu là
= methanol
- ethanol
- propan-1-ol
- butan-1-ol
> n(Ag) = 0,8 mol, gấp 4 lần số mol aldehyde nên X là HCHO.
? Acid X đơn chức. Cho 7,2 g X tác dụng với NaOH dư thu được 9,4 g muối. X là
= `CH2=CH-COOH`
- `C2H5COOH`
- `CH3COOH`
- HCOOH
> Khối lượng tăng 2,2 g ứng với 0,1 mol; M = 72.
? Dãy gồm các chất xếp theo chiều tăng dần tính acid là
= `C2H5OH`, `C6H5OH`, `CH3COOH`
- `C6H5OH`, `C2H5OH`, `CH3COOH`
- `CH3COOH`, `C6H5OH`, `C2H5OH`
- `C2H5OH`, `CH3COOH`, `C6H5OH`
> Ethanol không phản ứng với NaOH; phenol phản ứng với NaOH nhưng không phản ứng với `NaHCO3`; acetic acid phản ứng với cả hai.
? Trong công nghiệp, acetic acid được sản xuất theo phương pháp hiện đại bằng phản ứng giữa methanol với
= CO
- `CO2`
- `H2`
- `O2`
> `CH3OH + CO ->[xt, t°] CH3COOH`.
? Chất nào sau đây không tồn tại liên kết hydrogen giữa các phân tử của nó?
= Acetaldehyde
- Ethanol
- Acetic acid
- Nước
> Acetaldehyde không có H liên kết với O.
? Cho 8,8 g acetaldehyde bị oxi hóa bởi oxygen thành acetic acid với hiệu suất 90%. Khối lượng acetic acid thu được là
= 10,8 g
- 12,0 g
- 13,3 g
- 7,92 g
> n = 0,2 mol; n(acid) = 0,18 mol; m = 10,8 (g).
?ds Hỗn hợp X gồm 0,1 mol acetaldehyde và 0,1 mol acetic acid.
+ X tác dụng với thuốc thử Tollens dư, đun nóng, thu được 21,6 g Ag. > Chỉ acetaldehyde cho 0,2 mol Ag.
+ X tác dụng với `NaHCO3` dư thu được 2,479 L khí (đkc). > 0,1 mol `CO2`.
- Đốt cháy hoàn toàn X thu được 0,2 mol `CO2`. > Mỗi chất có 2C nên thu được 0,4 mol `CO2`.
- Cả hai chất đều tác dụng với dung dịch NaOH loãng như acid. > Chỉ acetic acid là acid.
?ds Chuỗi: `C2H2 -> X -> Y -> Z`, biết X có phản ứng tráng bạc, Y làm quỳ tím hóa đỏ, Z là ester no, đơn chức có 4C.
+ X là acetaldehyde. > `C2H2 + H2O -> CH3CHO`.
+ Y là acetic acid. > Oxi hóa acetaldehyde.
- Z là methyl acetate. > Có 4C nên Z là ethyl acetate.
+ Để chuyển Y thành Z cần ethanol và `H2SO4` đặc. > Phản ứng ester hóa.
?so Cho 4,4 g acetaldehyde tác dụng với thuốc thử Tollens dư, hiệu suất 75%. Khối lượng Ag thu được là bao nhiêu gam? | 16.2 | g
> n = 0,1 mol; n(Ag) = 0,1 · 2 · 75% = 0,15 (mol); m = 16,2 (g).
?so Trung hòa 200 mL dung dịch chứa acetic acid 0,1 M và HCl 0,05 M cần bao nhiêu mL dung dịch NaOH 0,1 M? | 300 | mL
> n(acid) = 0,2 · 0,15 = 0,03 (mol); V = 0,03 : 0,1 = 0,3 (L) = 300 (mL).
?so Cho 9 g acetic acid tác dụng với 9,2 g ethanol, hiệu suất 80%. Khối lượng ethyl acetate thu được là bao nhiêu gam? | 10.56 | g
> n(acid) = 0,15 mol (thiếu); n(ester) = 0,12 mol; m = 0,12 · 88 = 10,56 (g).
?so Có bao nhiêu đồng phân cấu tạo đơn chức, mạch hở của `C3H6O2` tác dụng được với NaOH? | 3 |
> Propanoic acid, methyl acetate, ethyl formate: 3 chất.
?tl Hỗn hợp X gồm hai carboxylic acid no, đơn chức, mạch hở kế tiếp. Trung hòa 10,6 g X cần 200 mL dung dịch NaOH 1 M. Xác định công thức và khối lượng mỗi acid.
> n(X) = 0,2 mol; M trung bình = 53, nên hai acid là HCOOH (46) x mol và `CH3COOH` (60) y mol.<br>x + y = 0,2; 46x + 60y = 10,6 nên x = y = 0,1.<br>m(HCOOH) = 4,6 g; m(`CH3COOH`) = 6 g.
?tl Nêu cách làm sạch acetic acid có lẫn ethanol và acetaldehyde bằng phương pháp hóa học.
> Cho hỗn hợp tác dụng với NaOH vừa đủ (hoặc `Na2CO3`): acetic acid chuyển thành `CH3COONa` không bay hơi.<br>Chưng cất đuổi ethanol, acetaldehyde, thu muối khan.<br>Cho muối tác dụng với `H2SO4` đặc vừa đủ rồi chưng cất thu acetic acid: `2CH3COONa + H2SO4 -> 2CH3COOH + Na2SO4`.
# nc | Bài tập vận dụng | Nâng cao | 35
? X mạch hở, `C4H6O2`, làm quỳ tím hóa đỏ và làm mất màu nước bromine. Số đồng phân cấu tạo của X là
= 3
- 2
- 4
- 1
> `CH2=CH-CH2-COOH`, `CH3-CH=CH-COOH`, `CH2=C(CH3)-COOH`.
? Cho m gam ethanol qua ống đựng CuO dư, nung nóng, khối lượng chất rắn giảm 3,2 g. Hơi thoát ra (ethanol hết) cho phản ứng với Tollens dư thu được lượng Ag là
= 43,2 g
- 21,6 g
- 32,4 g
- 86,4 g
> n(O) = 0,2 mol = n(`CH3CHO`); n(Ag) = 0,4 mol; m = 43,2 (g).
? Đốt cháy hoàn toàn hỗn hợp acetic acid, glucose `C6H12O6` và formaldehyde cần 0,5 mol `O2`. Số mol `CO2` thu được là
= 0,5 mol
- 0,25 mol
- 1,0 mol
- 0,75 mol
> Ba chất đều có dạng `C_{n}H_{2n}O_{n}`, hay `C_{n}(H2O)_{n}`, nên n(`CO2`) = n(`O2`) = 0,5 mol.
? Cho acid X: 0,1 mol X tác dụng với `NaHCO3` dư thu được 0,2 mol `CO2`; đốt 0,1 mol X thu được 0,3 mol `CO2`. X là
= `HOOC-CH2-COOH`
- `HOOC-COOH`
- `C2H5COOH`
- `HOOC-CH2-CH2-COOH`
> X có 2 nhóm –COOH và 3C.
?ds Cho K = 4 với phản ứng `CH3COOH + C2H5OH <=> CH3COOC2H5 + H2O`. Ban đầu có 1 mol acid và 3 mol ethanol.
+ Tại cân bằng, hiệu suất tính theo acid khoảng 90%. > x² = 4(1 − x)(3 − x), 3x² − 16x + 12 = 0 nên x ≈ 0,90.
- Dùng dư ethanol làm giá trị K tăng. > K chỉ phụ thuộc vào nhiệt độ.
+ So với khi dùng 1 mol ethanol (hiệu suất 66,7%), hiệu suất tăng. > Nồng độ ethanol tăng, cân bằng chuyển theo chiều thuận.
- Chất xúc tác `H2SO4` loãng làm cân bằng chuyển dịch sang chiều thuận. > Xúc tác không làm chuyển dịch cân bằng, chỉ giúp đạt cân bằng nhanh hơn.
?so Chuẩn độ 10 mL giấm đã pha loãng 5 lần cần 15 mL dung dịch NaOH 0,1 M. Nồng độ acetic acid trong giấm ban đầu là bao nhiêu mol/L? | 0.75 | mol/L
> Nồng độ sau pha loãng: 0,015 · 0,1 : 0,01 = 0,15 (M); ban đầu: 0,15 · 5 = 0,75 (M).
?so Để tráng 100 tấm gương, mỗi tấm cần 1,08 g bạc, người ta dùng acetaldehyde với hiệu suất 80%. Cần bao nhiêu gam acetaldehyde? | 27.5 | g
> m(Ag) = 108 g, n = 1 mol; n(`CH3CHO`) = 0,5 : 0,8 = 0,625 (mol); m = 27,5 (g).
?tl Hợp chất X chứa C, H, O; M = 74. Đốt cháy 3,7 g X thu được 6,6 g `CO2` và 2,7 g `H2O`. X tác dụng với `NaHCO3` giải phóng khí. Xác định công thức cấu tạo của X và tính thể tích khí (đkc) khi cho 3,7 g X tác dụng với `NaHCO3` dư.
> n(X) = 0,05; n(`CO2`) = 0,15; n(`H2O`) = 0,15 nên X có 3C, 6H, số O = (74 − 36 − 6) : 16 = 2. X là `C3H6O2`.<br>X tác dụng với `NaHCO3` nên là `CH3CH2COOH`.<br>n(`CO2`) = 0,05 mol; V = 0,05 · 24,79 = 1,2395 (L).
?tl Một bạn nói: “Mọi chất tác dụng với thuốc thử Tollens tạo Ag đều là aldehyde”. Nhận xét và lấy ví dụ.
> Không đúng. Chất có nhóm –CHO trong phân tử đều có thể phản ứng, nhưng không nhất thiết là aldehyde. Ví dụ formic acid HCOOH, ethyl formate `HCOOC2H5` chứa nhóm –CHO nên cũng tráng bạc; glucose cũng có phản ứng này.
""")
