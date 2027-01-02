from h10 import bai
B = bai(23, "Ôn tập chương 7", "🏅", """
🗂️ | Hệ thống kiến thức | Đơn chất halogen, hydrogen halide, muối halide
🔍 | Nhận biết và chuỗi phản ứng | Thuốc thử, hiện tượng, phương trình
🧮 | Bài toán halogen | Kết tủa bạc, hỗn hợp, hiệu suất
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Xu hướng biến đổi từ F đến I
: a) Bán kính nguyên tử [[tăng|giảm]], độ âm điện [[giảm|tăng]].
: b) Tính oxi hóa của đơn chất [[giảm|tăng]], tính khử của ion halide [[tăng|giảm]].
: c) Nhiệt độ sôi của đơn chất [[tăng|giảm]].
: d) Tính acid của dãy HF, HCl, HBr, HI [[tăng|giảm]], độ bền liên kết H–X [[giảm|tăng]].
@ Hoạt động 2. Chlorine: một chất, nhiều phản ứng
% Chỉ là chất oxi hóa | Vừa oxi hóa vừa khử
* `Cl2` + Fe :: Chỉ là chất oxi hóa
* `Cl2` + `H2` :: Chỉ là chất oxi hóa
* `Cl2` + dung dịch NaBr :: Chỉ là chất oxi hóa
* `Cl2` + `H2O` :: Vừa oxi hóa vừa khử
* `Cl2` + dung dịch NaOH :: Vừa oxi hóa vừa khử
@ Hoạt động 3. Nhận biết
: a) Dung dịch `AgNO3` tạo với `Cl^-` kết tủa [[trắng|vàng nhạt|vàng đậm|đen]], với `Br^-` kết tủa [[vàng nhạt|trắng|vàng đậm|đen]], với `I^-` kết tủa [[vàng đậm|trắng|vàng nhạt|đen]].
: b) `I2` làm hồ tinh bột chuyển sang màu [[xanh tím|đỏ nâu|vàng]].
: c) Khí `Cl2` làm giấy tẩm KI và hồ tinh bột chuyển [[xanh tím|đỏ|không màu]].
@@ II. Luyện tập
@ Bài 1. Hoàn thành phương trình
: a) `2Al + 3Br2 ->` 2[[AlBr₃|AlBr₂|Al₂Br₃]]
: b) `Cl2 + Ca(OH)2 ->` [[CaOCl₂|CaCl₂|Ca(ClO₃)₂]] `+ H2O` (vôi tôi ẩm hoặc vôi sữa)
: c) `NaClO + CO2 + H2O -> NaHCO3 +` [[HClO|HCl|Cl₂]]
: d) `SiO2 +` [[4|2|1]]HF → `SiF4` + [[2|4|1]]`H2O`
@w Bài 2. Bài toán kết tủa
Cho dung dịch chứa 10,3 g NaBr và 5,85 g NaCl tác dụng với dung dịch `AgNO3` dư. Tính khối lượng kết tủa.
> n(NaBr) = 10,3 : 103 = 0,1 mol; n(NaCl) = 5,85 : 58,5 = 0,1 mol.<br>m = 0,1 · 188 + 0,1 · 143,5 = 18,8 + 14,35 = 33,15 (g).
@@ III. Vận dụng
@w Bài 3. Muối iodine khi nấu ăn
Người ta khuyên nên nêm muối iodine khi món ăn đã chín, không rang muối ở nhiệt độ cao. Giải thích.
> Các hợp chất iodine trong muối (KI, `KIO3`) bị phân hủy hoặc bị oxi hóa ở nhiệt độ cao tạo `I2` dễ thăng hoa, làm thất thoát iodine. Nêm khi món ăn đã chín giữ được nhiều iodine hơn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Đơn chất halogen nào có màu lục nhạt?
= `F2`
- `Cl2`
- `Br2`
- `I2`
> `F2` lục nhạt, `Cl2` vàng lục, `Br2` nâu đỏ, `I2` tím đen.
? Nguyên tử halogen có xu hướng nhận thêm
= 1 electron
- 2 electron
- 3 electron
- 7 electron
> Có 7 electron lớp ngoài cùng, nhận thêm 1 để đủ 8.
? Trong các hợp chất với kim loại, halogen có số oxi hóa
= −1
- +1
- +7
- 0
> Ví dụ NaCl, `FeCl3`, KI.
? Phát biểu nào sau đây đúng về hydrohalic acid?
= HF là acid yếu, HCl, HBr, HI là acid mạnh
- cả bốn acid đều là acid mạnh
- cả bốn acid đều là acid yếu
- HF là acid mạnh nhất
> Tính acid tăng dần từ HF đến HI.
? Halogen được dùng rộng rãi nhất để khử trùng nước sinh hoạt là
= chlorine
- fluorine
- bromine
- iodine
> Dùng `Cl2` hoặc hợp chất chứa chlorine như NaClO.
? Kết tủa nào sau đây có màu vàng đậm?
= AgI
- AgCl
- AgBr
- `BaSO4`
> AgCl trắng, AgBr vàng nhạt, AgI vàng đậm.
? Cho khí `Cl2` tác dụng với dung dịch NaOH ở nhiệt độ thường thu được
= NaCl, NaClO và `H2O`
- NaCl, `NaClO3` và `H2O`
- NaCl và `H2`
- NaClO và `H2`
> `Cl2 + 2NaOH -> NaCl + NaClO + H2O`.
? Phản ứng giữa `H2` và halogen nào là phản ứng thuận nghịch ở điều kiện đun nóng?
= `I2`
- `F2`
- `Cl2`
- `Br2` và `Cl2`
> `H2 + I2 ⇌ 2HI`.
? HCl đặc khi mở nắp lọ trong không khí ẩm thấy “khói” trắng do
= khí HCl bay ra tan vào hơi nước tạo các giọt acid nhỏ
- HCl cháy trong không khí
- HCl phân hủy thành `Cl2`
- HCl tác dụng với `N2` trong không khí
> Khí HCl tan rất nhiều trong nước.
? Để nhận biết khí `Cl2`, có thể dùng
= giấy tẩm dung dịch KI và hồ tinh bột
- giấy quỳ tím khô
- que đóm còn tàn đỏ
- dung dịch NaCl
> `Cl2 + 2KI -> 2KCl + I2`, `I2` làm hồ tinh bột hóa xanh tím.
? Dung dịch chất nào sau đây dùng để khắc chữ lên thủy tinh?
= HF
- HCl
- HBr
- NaF
> HF phản ứng với `SiO2` trong thủy tinh.
? Trong y học, cồn iodine dùng để
= sát trùng vết thương
- hạ sốt
- giảm đau dạ dày
- bổ sung calcium
> `I2` có tính oxi hóa nên diệt được vi khuẩn.
?ds Cho các phát biểu về halogen.
+ Fluorine có độ âm điện lớn nhất trong các nguyên tố. > Độ âm điện của F là 3,98.
+ Bromine là chất lỏng ở điều kiện thường. > Nhiệt độ sôi 59,2 °C.
- Iodine tan tốt trong nước. > `I2` rất ít tan trong nước, tan nhiều trong ethanol, hexane.
- Chlorine đẩy được fluorine ra khỏi dung dịch NaF. > Tính oxi hóa của `Cl2` yếu hơn `F2`.
?ds Cho dung dịch HCl.
+ Hòa tan được đá vôi, sinh khí `CO2`. > `CaCO3 + 2HCl -> CaCl2 + CO2 + H2O`.
- Hòa tan được Ag. > Ag đứng sau H.
+ Tạo kết tủa trắng với dung dịch `AgNO3`. > Tạo AgCl.
- Làm phenolphthalein chuyển hồng. > Phenolphthalein không màu trong dung dịch acid.
?tl Kể tên bốn halogen đã học, trạng thái và màu sắc ở điều kiện thường của đơn chất.
> Fluorine: khí, lục nhạt. Chlorine: khí, vàng lục. Bromine: lỏng, nâu đỏ. Iodine: rắn, tím đen.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Cho các phản ứng: (1) `Cl2` + NaBr; (2) `Br2` + NaCl; (3) `I2` + NaBr; (4) `Br2` + KI. Các phản ứng xảy ra là
= (1), (4)
- (1), (2)
- (2), (3)
- (1), (3), (4)
> Halogen mạnh hơn đẩy halogen yếu hơn: `Cl2` đẩy `Br2`, `Br2` đẩy `I2`.
? Cho 0,2 mol `Cl2` tác dụng với dung dịch KOH đặc, nóng, dư. Khối lượng `KClO3` thu được gần nhất với
= 8,17 g
- 24,5 g
- 4,08 g
- 12,25 g
> n(`KClO3`) = 0,2 : 3 mol; m = 0,2 : 3 · 122,5 ≈ 8,17 (g).
? Hiện tượng nào xảy ra khi nhỏ từ từ nước `Cl2` vào dung dịch KI rồi thêm vài giọt hồ tinh bột?
= Dung dịch có màu xanh tím
- Có kết tủa vàng đậm
- Dung dịch có màu đỏ
- Có khí mùi trứng thối
> `I2` sinh ra tạo màu xanh tím với hồ tinh bột.
? Chia dung dịch HCl thành các phần để tác dụng với Mg, `MnO2`, `NaHCO3`, AgCl. Số trường hợp <b>không</b> có phản ứng là
= 1
- 2
- 3
- 0
> AgCl không tan trong HCl loãng. Các chất còn lại đều phản ứng.
? Cho 1 L khí `H2` tác dụng với 1,2 L khí `Cl2` (cùng điều kiện), hiệu suất 80% tính theo chất thiếu. Thể tích HCl thu được là
= 1,6 L
- 2,0 L
- 1,92 L
- 0,8 L
> `H2` thiếu: 1 · 2 · 80% = 1,6 (L).
? Trộn dung dịch chứa 0,02 mol HCl với dung dịch chứa 0,03 mol NaOH. Dung dịch thu được làm quỳ tím
= chuyển xanh
- chuyển đỏ
- không đổi màu
- mất màu
> NaOH dư 0,01 mol.
? Một chất khí X tan nhiều trong nước tạo dung dịch làm đỏ quỳ tím, tạo kết tủa trắng với `AgNO3`. X là
= HCl
- `NH3`
- HF
- HI
> HI tạo kết tủa vàng đậm, HF không tạo kết tủa, `NH3` làm quỳ hóa xanh.
? Dẫn khí `Cl2` vào nước vôi trong dư, màu vàng lục của khí
= mất đi vì `Cl2` đã phản ứng
- đậm hơn vì `Cl2` tan nhiều
- chuyển thành tím
- không thay đổi
> `2Cl2 + 2Ca(OH)2 -> CaCl2 + Ca(ClO)2 + 2H2O`.
? Dãy gồm các chất đều tác dụng với `Cl2` là
= Na, `H2`, dung dịch NaBr
- Na, `O2`, dung dịch NaF
- Fe, `N2`, dung dịch NaCl
- Cu, `O2`, dung dịch NaI
> `Cl2` không phản ứng trực tiếp với `O2`, `N2`, không đẩy được F khỏi NaF.
? Để thu được muối `FeCl2`, cần cho Fe tác dụng với
= dung dịch HCl
- khí `Cl2` dư, đun nóng
- dung dịch NaCl
- nước chlorine dư
> `Fe + 2HCl -> FeCl2 + H2`; với `Cl2` tạo `FeCl3`.
?ds Cho sơ đồ điều chế và thu khí chlorine: HCl đặc nhỏ vào `MnO2` đun nóng, khí đi qua bình (1), bình (2) rồi vào bình thu.
+ Bình (1) chứa dung dịch NaCl bão hòa để giữ khí HCl. > HCl tan nhiều trong nước, `Cl2` ít tan trong dung dịch NaCl bão hòa.
+ Bình (2) chứa `H2SO4` đặc để làm khô khí. > `H2SO4` đặc hút nước, không phản ứng với `Cl2`.
- Có thể thay `H2SO4` đặc bằng CaO. > CaO (khi có nước tạo `Ca(OH)2`) phản ứng với `Cl2`.
- Thu `Cl2` bằng cách úp ngược bình. > `Cl2` nặng hơn không khí nên phải đặt ngửa bình.
?ds Cho 29,25 g NaCl vào nước được dung dịch X. Cho X tác dụng với dung dịch `AgNO3` dư.
+ Số mol NaCl là 0,5 mol. > 29,25 : 58,5 = 0,5.
+ Khối lượng kết tủa là 71,75 g. > 0,5 · 143,5 = 71,75 (g).
- Kết tủa bền, không bị biến đổi khi để ngoài ánh sáng. > AgCl bị ánh sáng phân hủy thành Ag (xám đen) và `Cl2`.
- Nếu thay NaCl bằng NaF cùng số mol thì khối lượng kết tủa lớn hơn. > AgF tan nên không có kết tủa.
?so Cho 4,8 g kim loại Mg tác dụng với `Br2` dư. Tính khối lượng muối thu được (gam). | 36.8 | g
> n(`MgBr2`) = 0,2 mol; m = 0,2 · 184 = 36,8 (g).
?so Tính thể tích dung dịch HCl 0,5 M (mL) cần để hòa tan vừa hết 4 g CuO. | 200 | mL
> n(CuO) = 0,05 mol; n(HCl) = 0,1 mol; V = 0,1 : 0,5 = 0,2 L = 200 mL.
?so Điện phân dung dịch NaCl (có màng ngăn) thu được 49,58 L khí `Cl2` (đkc). Tính khối lượng NaOH tạo thành (gam). | 160 | g
> n(`Cl2`) = 2 mol; n(NaOH) = 4 mol; m = 4 · 40 = 160 (g).
?so Cho 200 g dung dịch HX (X là halogen) nồng độ 14,6% trung hòa vừa đủ 250 mL dung dịch NaOH 3,2 M. Tính phân tử khối của HX. | 36.5 |
> m(HX) = 29,2 g; n(HX) = n(NaOH) = 0,8 mol; M = 29,2 : 0,8 = 36,5 (HCl).
?tl Viết phương trình hóa học thực hiện chuỗi: `KMnO4 -> Cl2 -> HCl -> FeCl2 -> AgCl`.
> `2KMnO4 + 16HCl -> 2KCl + 2MnCl2 + 5Cl2 + 8H2O`<br>`Cl2 + H2 ->[ánh sáng] 2HCl`<br>`2HCl + Fe -> FeCl2 + H2`<br>Từ `FeCl2` tạo AgCl: cho tác dụng với dung dịch `AgNO3`, ion `Cl^-` kết tủa theo `Ag^+ + Cl^- -> AgCl`.
# nc | Bài tập vận dụng | Nâng cao | 40
? Cho 13,44 g hỗn hợp Fe và Cu có số mol bằng nhau đốt trong khí `Cl2` dư. Khối lượng muối thu được là
= 33,32 g
- 29,35 g
- 26,88 g
- 21,39 g
> 56x + 64x = 13,44 nên x = 0,112 mol; m = 0,112 · (162,5 + 135) = 33,32 (g).
? Một dung dịch chứa NaCl và NaBr. Lấy 100 mL cho tác dụng với `AgNO3` dư thu được 4,75 g kết tủa. Lấy 100 mL khác sục `Cl2` dư, cô cạn được 1,755 g NaCl. Số mol NaCl và NaBr trong 100 mL lần lượt là
= 0,02 và 0,01
- 0,01 và 0,02
- 0,015 và 0,015
- 0,025 và 0,005
> x + y = 1,755 : 58,5 = 0,03; 143,5x + 188y = 4,75 nên x = 0,02; y = 0,01.
? Hòa tan 10 g hỗn hợp hai muối carbonate của kim loại hóa trị II bằng HCl dư thu được 2,479 L khí (đkc). Khối lượng muối chloride thu được là
= 11,1 g
- 13,55 g
- 17,1 g
- 8,9 g
> n(`CO2`) = 0,1 mol, khối lượng tăng 11 · 0,1 = 1,1 g: 10 + 1,1 = 11,1 (g).
?ds Một hộ dân pha nước Javel (chứa 5% NaClO về khối lượng, khối lượng riêng 1,0 g/mL) để khử trùng bề mặt với nồng độ 0,05% NaClO.
+ Cần pha loãng 100 lần. > 5% : 0,05% = 100.
+ 10 mL nước Javel pha được khoảng 1 L dung dịch khử trùng. > 10 mL · 100 = 1 000 mL.
- Nên pha nước Javel với giấm để tăng hiệu quả. > Môi trường acid làm thoát khí `Cl2` độc.
- Dung dịch đã pha để lâu ngoài nắng vẫn giữ nguyên hoạt tính. > NaClO, HClO bị phân hủy dần dưới ánh sáng.
?so Cho dung dịch chứa 15,9 g hỗn hợp NaF và NaCl tác dụng với dung dịch `AgNO3` dư thu được 28,7 g kết tủa. Tính phần trăm khối lượng của NaCl trong hỗn hợp (làm tròn đến hàng phần mười). | 73.6 | %
> AgF tan nên kết tủa chỉ có AgCl: n(AgCl) = 28,7 : 143,5 = 0,2 mol = n(NaCl).<br>m(NaCl) = 0,2 · 58,5 = 11,7 g; %m = 11,7 : 15,9 · 100% ≈ 73,6%.
?so Để sản xuất nước Javel, người ta cho 1 420 g khí `Cl2` tác dụng với dung dịch NaOH dư ở nhiệt độ thường. Tính khối lượng NaClO thu được (kg). | 1.49 | kg
> n(`Cl2`) = 1 420 : 71 = 20 mol = n(NaClO); m = 20 · 74,5 = 1 490 g = 1,49 (kg).
?so Cho 5,1 g hỗn hợp Mg và Al tác dụng vừa đủ với 250 mL dung dịch HCl 2 M. Tính số mol Al trong hỗn hợp. | 0.1 | mol
> 24x + 27y = 5,1 và 2x + 3y = 0,5 nên x = 0,1; y = 0,1. Vậy n(Al) = 0,1 mol.
?tl Một mẫu muối ăn bị lẫn NaI. Nêu phương pháp hóa học để loại NaI, thu được NaCl tinh khiết.
> Hòa tan mẫu muối vào nước, sục khí `Cl2` dư vào: `Cl2 + 2NaI -> 2NaCl + I2`.<br>Cô cạn dung dịch và đun nóng: `I2` thăng hoa, `Cl2` dư bay đi, còn lại NaCl tinh khiết.
?tl Cho 5,4 g Al vào bình chứa 9,916 L khí `Cl2` (đkc), đun nóng đến khi phản ứng hoàn toàn. Cho chất rắn thu được vào dung dịch HCl dư thì có V lít khí `H2` không? Tính khối lượng `AlCl3` tạo thành trong bình.
> n(Al) = 0,2 mol; n(`Cl2`) = 0,4 mol. Cần 0,3 mol `Cl2` cho 0,2 mol Al nên `Cl2` dư 0,1 mol, Al hết.<br>Chất rắn chỉ có `AlCl3` nên cho vào HCl không có khí `H2` (V = 0).<br>m(`AlCl3`) = 0,2 · 133,5 = 26,7 (g).
""")
