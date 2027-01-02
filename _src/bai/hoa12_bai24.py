from thpt import bai
B = bai("hoa12", 24, "Nguyên tố nhóm IA", "🧂", """
🔥 | Kim loại kiềm | Mềm, nhẹ, tính khử mạnh, bảo quản trong dầu hỏa
🎨 | Màu ngọn lửa | Li đỏ tía, Na vàng, K tím
🧂 | Sodium chloride | Nguyên liệu sản xuất xút, chlorine, nước Javel
🧁 | Baking soda và soda | Phương pháp Solvay, ứng dụng
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Đơn chất nhóm IA
{{bang('Kim loại|Li|Na|K|Rb|Cs;;Nhiệt độ nóng chảy (°C)|180|98|64|39|28;;Khối lượng riêng (g/cm³)|0,53|0,97|0,86|1,53|1,87;;E° (V)|–3,040|–2,713|–2,924|–2,924|–2,923')}}
: a) Nguyên tử kim loại kiềm có [[1|2|7]] electron hóa trị, cấu hình lớp ngoài cùng [[ns¹|ns²|ns²np¹]].
: b) Từ Li đến Cs, nhiệt độ nóng chảy [[giảm dần|tăng dần|không đổi]].
: c) Kim loại kiềm [[mềm, nhẹ|cứng, nặng]] vì bán kính nguyên tử lớn và mạng tinh thể kém đặc khít.
: d) Thế điện cực chuẩn rất [[âm|dương]] nên kim loại kiềm có tính [[khử|oxi hóa]] rất mạnh.
: e) Trong hợp chất, kim loại kiềm luôn có số oxi hóa [[+1|+2|–1]].
@ Hoạt động 2. Phản ứng với nước và bảo quản
: a) `2Na + 2H2O ->` [[`2NaOH + H2`|`Na2O + H2`|`2NaOH + O2`]]. Mức độ phản ứng từ Li đến K [[mạnh dần|yếu dần]].
: b) Bảo quản Na, K bằng cách ngâm trong [[dầu hỏa khan|nước|cồn]].
@ Hoạt động 3. Màu ngọn lửa
% Đỏ tía | Vàng | Tím
* Hợp chất của lithium :: Đỏ tía
* Hợp chất của sodium :: Vàng
* Hợp chất của potassium :: Tím
! hầu hết hợp chất của kim loại nhóm IA tan tốt trong nước và là chất điện li mạnh.
@ Hoạt động 4. Hợp chất quan trọng của sodium
: a) `NaHCO3` có tên thường gọi là [[baking soda|soda|xút]]; `Na2CO3` là [[soda|baking soda|xút]].
: b) Thuốc giảm đau dạ dày chứa `NaHCO3` vì: `HCO3^- + H^+ ->` [[`CO2 + H2O`|`CO3^2- + H2`|`H2CO3 + O2`]].
: c) Phương pháp Solvay, giai đoạn 1: `NaCl + NH3 + CO2 + H2O` ⇌ [[`NaHCO3`|`Na2CO3`|NaOH]] + `NH4Cl`.
: d) Giai đoạn 2: `2NaHCO3 ->[t°]` [[`Na2CO3 + CO2 + H2O`|`Na2O + 2CO2 + H2`|`2NaOH + 2CO2`]].
@@ II. Luyện tập
@ Bài 1. Chọn chất phù hợp với ứng dụng
% NaCl | `NaHCO3` | `Na2CO3` | NaOH
* Bột nở làm bánh, thuốc dạ dày :: `NaHCO3`
* Nước muối sinh lí 0,9% :: NaCl
* Sản xuất thủy tinh, chất tẩy rửa :: `Na2CO3`
* Thông tắc cống, nấu xà phòng :: NaOH
@w Bài 2. Viết phương trình
Viết phương trình: a) điện phân dung dịch NaCl có màng ngăn; b) `NaHCO3` tác dụng với HCl; c) `NaHCO3` tác dụng với NaOH.
> a) `2NaCl + 2H2O -> 2NaOH + H2 + Cl2`<br>b) `NaHCO3 + HCl -> NaCl + CO2 + H2O`<br>c) `NaHCO3 + NaOH -> Na2CO3 + H2O`
@@ III. Vận dụng
@w Bài 3. Bột nở trong bánh
Vì sao khi nướng, bánh có bột nở `NaHCO3` lại xốp? Vì sao cho quá nhiều bột nở thì bánh có vị nồng, hơi đắng?
> Khi đun nóng, `2NaHCO3 -> Na2CO3 + CO2 + H2O`, khí `CO2` và hơi nước thoát ra làm bánh phồng, xốp. Cho quá nhiều thì còn nhiều `Na2CO3` có tính kiềm, gây vị nồng.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Cấu hình electron lớp ngoài cùng của nguyên tử kim loại kiềm là
= ns¹
- ns²
- ns²np¹
- ns²np⁵
> Kim loại kiềm thuộc nhóm IA.
? Kim loại nào là kim loại kiềm?
= K
- Ca
- Al
- Fe
> Nhóm IA gồm Li, Na, K, Rb, Cs, Fr.
? Số oxi hóa của kim loại kiềm trong hợp chất là
= +1
- +2
- –1
- 0
> Nguyên tử nhường 1 electron hóa trị.
? Trong phòng thí nghiệm, kim loại Na được bảo quản bằng cách ngâm trong
= dầu hỏa khan
- nước cất
- dung dịch NaOH
- giấm ăn
> Dầu hỏa ngăn Na tiếp xúc với không khí và hơi nước.
? Cho mẩu Na vào nước có vài giọt phenolphthalein, dung dịch chuyển sang màu
= hồng
- xanh
- vàng
- không đổi màu
> Tạo NaOH có tính base.
? Hợp chất của potassium khi đốt cho ngọn lửa màu
= tím
- vàng
- đỏ tía
- lục
> Na cho màu vàng, Li cho màu đỏ tía.
? Kim loại kiềm có nhiệt độ nóng chảy cao nhất là
= Li
- Na
- K
- Cs
> Nhiệt độ nóng chảy giảm dần từ Li đến Cs.
? Công thức hóa học của baking soda là
= `NaHCO3`
- `Na2CO3`
- NaCl
- NaOH
> Tên gọi: sodium hydrogencarbonate.
? Nguyên liệu của phương pháp Solvay sản xuất soda là
= đá vôi, muối ăn, ammonia, nước
- đá vôi, than, oxygen
- muối ăn, sulfuric acid, than
- xút, chlorine, nước
> Đá vôi nung cho `CO2`.
? Trong tự nhiên, sodium có nhiều nhất trong
= nước biển, muối mỏ dưới dạng NaCl
- không khí dưới dạng đơn chất
- quặng bauxite
- đá vôi
> Kim loại kiềm chỉ tồn tại ở dạng hợp chất.
? Nước muối sinh lí là dung dịch NaCl có nồng độ khoảng
= 0,9%
- 9%
- 26%
- 0,09%
> Nồng độ này phù hợp với dịch cơ thể.
? Muối nào bị phân hủy khi đun nóng nhẹ, giải phóng `CO2`?
= `NaHCO3`
- NaCl
- `Na2CO3`
- `Na2SO4`
> `2NaHCO3 ->[t°] Na2CO3 + CO2 + H2O`.
? Điện phân dung dịch NaCl bão hòa có màng ngăn để sản xuất
= NaOH và `Cl2`
- Na và `Cl2`
- `NaHCO3`
- nước Javel
> Ngoài ra còn thu được `H2`.
? Kim loại kiềm mềm, có thể cắt bằng dao vì
= liên kết kim loại yếu
- có lớp oxide bảo vệ
- có nhiều electron hóa trị
- có mạng tinh thể phân tử
> Mỗi nguyên tử chỉ góp 1 electron, bán kính lớn.
? Chất nào dùng làm thuốc giảm acid dạ dày?
= `NaHCO3`
- NaOH
- `Na2SO4`
- NaCl
> NaOH ăn mòn mạnh, không dùng được.
? Khi cho kim loại kiềm tác dụng với nước, khí thoát ra là
= `H2`
- `O2`
- `CO2`
- `Cl2`
> `2M + 2H2O -> 2MOH + H2`.
? Thành phần chính của khoáng vật halite (muối mỏ) là
= NaCl
- `NaHCO3`
- `Na2SO4`
- KCl
> Halite là NaCl; sylvinite là hỗn hợp NaCl và KCl.
?ds Xét kim loại kiềm.
+ Là các nguyên tố s. > Electron cuối điền vào phân lớp s.
+ Có tính khử mạnh. > Thế điện cực chuẩn rất âm.
- Gặp ở dạng đơn chất trong tự nhiên. > Chỉ ở dạng hợp chất.
- Có khối lượng riêng lớn. > Khối lượng riêng nhỏ; Li, Na, K nhẹ hơn nước.
?ds Xét muối ăn NaCl.
+ Dùng để bảo quản thực phẩm. > Muối mặn kìm hãm vi khuẩn.
+ Là nguyên liệu sản xuất xút, chlorine. > Bằng cách điện phân dung dịch.
- Không tan trong nước. > Tan tốt.
- Dung dịch NaCl làm quỳ tím hóa đỏ. > Môi trường trung tính.
?ds Xét `NaHCO3` và `Na2CO3`.
+ Cả hai đều tác dụng với HCl tạo `CO2`. > Đều chứa gốc acid yếu.
- Cả hai đều bị phân hủy khi đun nóng nhẹ. > `Na2CO3` bền nhiệt.
+ Dung dịch `Na2CO3` có môi trường base. > Ion `CO3^2-` nhận proton của nước.
+ `NaHCO3` tác dụng được với dung dịch NaOH. > Tạo `Na2CO3`.
?tl Vì sao kim loại kiềm có tính khử mạnh nhất trong các kim loại cùng chu kì?
> Nguyên tử kim loại kiềm có 1 electron hóa trị, bán kính lớn nhất và điện tích hạt nhân nhỏ nhất trong chu kì nên dễ nhường electron; thế điện cực chuẩn rất âm.
?tl Nêu cách nhận biết ba chất rắn LiCl, NaCl, KCl bằng thí nghiệm đốt.
> Nhúng dây platinum (hoặc nichrome) sạch vào từng mẫu rồi đốt trên ngọn lửa không màu: ngọn lửa đỏ tía là LiCl, vàng là NaCl, tím là KCl.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Cho 4,6 g Na vào nước dư, thể tích `H2` thu được (đkc) là
= 2,479 L
- 4,958 L
- 1,2395 L
- 9,916 L
> n(Na) = 0,2 mol, n(`H2`) = 0,1 mol.
? Hòa tan 3,9 g K vào 100 g nước dư. Khối lượng dung dịch thu được là (K = 39)
= 103,8 g
- 103,9 g
- 104,0 g
- 105,6 g
> n(`H2`) = 0,05 mol, m = 3,9 + 100 – 0,1 = 103,8 g.
? Nung 16,8 g `NaHCO3` đến khối lượng không đổi, khối lượng chất rắn thu được là
= 10,6 g
- 5,3 g
- 12,4 g
- 6,2 g
> n(`NaHCO3`) = 0,2 mol, n(`Na2CO3`) = 0,1 mol, m = 10,6 g.
? Cho dung dịch chứa 0,1 mol `NaHCO3` tác dụng với HCl dư, thể tích `CO2` (đkc) là
= 2,479 L
- 1,2395 L
- 4,958 L
- 2,24 L
> n(`CO2`) = 0,1 mol.
? Để phân biệt dung dịch `NaHCO3` và dung dịch `Na2CO3`, dùng dung dịch
= `CaCl2` (ở nhiệt độ thường)
- NaCl
- NaOH
- `KNO3`
> `Na2CO3` tạo kết tủa `CaCO3`, `NaHCO3` không tạo kết tủa.
? Trong phương pháp Solvay, `NaHCO3` tách ra khỏi dung dịch được là vì
= có độ tan nhỏ hơn khi làm lạnh
- là chất khí
- nhẹ hơn nước
- bị phân hủy
> `NaHCO3` kết tinh khi làm lạnh dung dịch, rồi lọc tách.
? Phát biểu nào đúng khi so sánh phản ứng của Li, Na, K với nước?
= K phản ứng mạnh nhất, có thể bốc cháy
- Li phản ứng mạnh nhất vì E° nhỏ nhất
- Na không phản ứng
- Cả ba phản ứng với mức độ như nhau
> K nóng chảy ở nhiệt độ thấp, khí `H2` sinh ra tự bốc cháy. Mức độ phản ứng tăng dần từ Li đến Cs.
? Điện phân dung dịch chứa 11,7 g NaCl có màng ngăn đến khi hết `Cl^-`. Khối lượng NaOH tối đa thu được là
= 8 g
- 4 g
- 16 g
- 11,7 g
> n(NaCl) = 0,2 mol = n(NaOH), m = 8 g.
? Kim loại kiềm M có 4,6 g tác dụng với `Cl2` dư thu được 11,7 g muối. M là
= Na
- K
- Li
- Rb
> m(Cl) = 7,1 g, n = 0,2 mol, M = 4,6/0,2 = 23.
? Dập đám cháy kim loại Na nên dùng
= cát khô
- nước
- bình khí `CO2`
- khăn ướt
> Na phản ứng mạnh với nước và cháy được trong `CO2`.
?ds Cho 2,3 g Na vào 200 mL nước thu được dung dịch X (thể tích coi như không đổi).
+ Nồng độ NaOH trong X là 0,5 M. > 0,1/0,2 = 0,5 M.
- X có pH nhỏ hơn 7. > pH lớn hơn 7.
+ Cần 100 mL dung dịch HCl 1 M để trung hòa X. > n(HCl) = 0,1 mol.
- Thể tích `H2` thu được là 2,479 L (đkc). > 0,05 mol, là 1,2395 L.
?ds Một học sinh pha thuốc dạ dày chứa `NaHCO3` vào nước.
+ Uống thuốc thì có thể bị ợ hơi. > Sinh ra khí `CO2`.
+ 0,84 g `NaHCO3` trung hòa được 0,01 mol HCl. > n = 0,84/84 = 0,01 mol.
- Uống càng nhiều càng tốt. > Dùng quá liều gây rối loạn kiềm, thừa natri, phải theo chỉ dẫn của bác sĩ.
- Có thể thay bằng `Na2CO3` cho mạnh hơn. > `Na2CO3` có tính kiềm mạnh, gây tổn thương niêm mạc.
?so Cho 7,8 g K tác dụng hết với nước. Số mol KOH tạo ra là bao nhiêu? (K = 39) | 0.2 | mol
> n(KOH) = n(K) = 7,8/39 = 0,2 mol.
?so Pha 500 g nước muối sinh lí 0,9% cần bao nhiêu gam NaCl? | 4.5 | g
> 500·0,009 = 4,5 g.
?so Nung m gam `NaHCO3` thu được 2,479 L `CO2` (đkc). Giá trị của m là bao nhiêu? (Na = 23, H = 1, C = 12, O = 16) | 16.8 | g
> n(`CO2`) = 0,1 mol, n(`NaHCO3`) = 0,2 mol, m = 16,8 g.
?so Từ 117 kg NaCl sản xuất được tối đa bao nhiêu kg `Na2CO3` theo phương pháp Solvay? (Na = 23, Cl = 35,5) | 106 | kg
> 2 mol NaCl cho 1 mol `Na2CO3`: n(NaCl) = 2 kmol, m = 106 kg.
?tl Cho 20 g hỗn hợp `Na2CO3` và NaCl tác dụng với dung dịch HCl dư thu được 2,479 L `CO2` (đkc). Tính phần trăm khối lượng mỗi chất trong hỗn hợp.
> n(`Na2CO3`) = 0,1 mol, m = 10,6 g, chiếm 53%; NaCl 9,4 g, chiếm 47%.
# nc | Vận dụng, nâng cao | Nâng cao | 30
? Cho từ từ dung dịch chứa 0,15 mol HCl vào dung dịch chứa 0,1 mol `Na2CO3`. Số mol `CO2` thoát ra là
= 0,05 mol
- 0,075 mol
- 0,1 mol
- 0,15 mol
> Trước hết 0,1 mol `H^+` chuyển `CO3^2-` thành `HCO3^-`; còn 0,05 mol `H^+` tạo 0,05 mol `CO2`.
? Sục 0,15 mol `CO2` vào dung dịch chứa 0,2 mol NaOH. Dung dịch thu được chứa
= 0,05 mol `Na2CO3` và 0,1 mol `NaHCO3`
- 0,1 mol `Na2CO3` và 0,05 mol `NaHCO3`
- 0,15 mol `Na2CO3`
- 0,15 mol `NaHCO3` và NaOH dư
> x + y = 0,15; 2x + y = 0,2. Suy ra x = 0,05 mol `Na2CO3`, y = 0,1 mol `NaHCO3`.
? Hỗn hợp hai kim loại kiềm ở hai chu kì liên tiếp nặng 6,2 g tác dụng với nước dư tạo 0,1 mol `H2`. Hai kim loại là
= Na và K
- Li và Na
- K và Rb
- Rb và Cs
> n(M) = 0,2 mol, khối lượng mol trung bình 31, nằm giữa 23 và 39.
?ds Trong một quy trình Solvay, từ 1 tấn NaCl thu được 0,65 tấn `Na2CO3`.
- Hiệu suất tính theo NaCl là 65%. > Theo lí thuyết được 1·106/117 = 0,906 tấn, H = 71,7%.
+ `CO2` sinh ra khi nung `NaHCO3` được dùng lại. > Giúp giảm đá vôi và giảm phát thải.
+ `NH3` được thu hồi từ `NH4Cl` bằng `Ca(OH)2`. > `2NH4Cl + Ca(OH)2 -> CaCl2 + 2NH3 + 2H2O`.
- Chất thải của quy trình không chứa chloride. > Có `CaCl2`.
?so Hòa tan hết 3,1 g hỗn hợp Na và K vào nước thu được 1,2395 L `H2` (đkc). Khối lượng Na trong hỗn hợp là bao nhiêu gam? (Na = 23, K = 39) | 1.15 | g
> n(hỗn hợp) = 0,1 mol; 23x + 39y = 3,1, x + y = 0,1. Giải ra x = 0,05; m(Na) = 1,15 g.
?tl Trên nhãn một gói oresol có ghi NaCl, KCl, trisodium citrate, glucose. Vì sao người bị tiêu chảy cần uống đúng lượng nước pha theo hướng dẫn, không pha đặc hơn?
> Tiêu chảy làm mất nước và các ion `Na^+`, `K^+`, oresol bù nước và chất điện giải. Nếu pha đặc, nồng độ ion cao làm nước đi ra khỏi tế bào, cơ thể mất nước nặng thêm, có thể gây tăng natri máu, co giật. Vì vậy phải pha đúng thể tích nước ghi trên nhãn.
""")
