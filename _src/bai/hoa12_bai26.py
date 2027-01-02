from thpt import bai
B = bai("hoa12", 26, "Ôn tập chương 7", "🧂", """
🗺️ | Hệ thống kiến thức | So sánh nhóm IA và nhóm IIA
🧪 | Luyện tập | Phản ứng với nước, muối carbonate, nhận biết ion
🚰 | Vận dụng | Nước cứng, Solvay, vôi trong đời sống
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. So sánh kim loại nhóm IA và IIA
{{bang('Đặc điểm|Nhóm IA|Nhóm IIA;;Cấu hình electron lớp ngoài cùng|ns¹|ns²;;Số oxi hóa trong hợp chất|+1|+2;;Hydroxide|MOH|M(OH)₂')}}
: a) Cả hai nhóm đều gồm các nguyên tố [[s|p|d]], có tính khử [[mạnh|yếu]].
: b) Trong cùng chu kì, kim loại nhóm IA có tính khử [[mạnh hơn|yếu hơn]] kim loại nhóm IIA.
: c) Trong mỗi nhóm, khi điện tích hạt nhân tăng, tính khử [[tăng dần|giảm dần]].
@ Hoạt động 2. Nhận biết
% Ngọn lửa vàng | Ngọn lửa lục | Ngọn lửa tím | Ngọn lửa đỏ cam
* `Na^+` :: Ngọn lửa vàng
* `K^+` :: Ngọn lửa tím
* `Ca^2+` :: Ngọn lửa đỏ cam
* `Ba^2+` :: Ngọn lửa lục
@ Hoạt động 3. Chất và tên thường gọi
% Soda | Baking soda | Vôi sống | Đá vôi | Xút
* `Na2CO3` :: Soda
* `NaHCO3` :: Baking soda
* CaO :: Vôi sống
* `CaCO3` :: Đá vôi
* NaOH :: Xút
@ Hoạt động 4. Nước cứng
: a) Đun sôi, dùng `Ca(OH)2` vừa đủ làm mất tính cứng [[tạm thời|vĩnh cửu]].
: b) `Na2CO3`, `Na3PO4` làm mất tính cứng [[tạm thời và vĩnh cửu|chỉ tạm thời|chỉ vĩnh cửu]].
! ion `CO3^2-` nhận biết bằng acid (sủi bọt khí), ion `SO4^2-` nhận biết bằng `Ba^2+` (kết tủa trắng không tan trong acid).
@@ II. Luyện tập
@w Bài 1. Chuỗi phản ứng
Viết phương trình: `NaCl -> NaOH -> NaHCO3 -> Na2CO3 -> CaCO3 -> CO2`.
> `2NaCl + 2H2O -> 2NaOH + H2 + Cl2` (điện phân có màng ngăn)<br>`NaOH + CO2 -> NaHCO3`<br>`2NaHCO3 ->[t°] Na2CO3 + CO2 + H2O`<br>`Na2CO3 + CaCl2 -> CaCO3 + 2NaCl`<br>`CaCO3 ->[t°] CaO + CO2`
@w Bài 2. Bài toán `CO2` với nước vôi trong
Sục 0,15 mol `CO2` vào dung dịch chứa 0,1 mol `Ca(OH)2`. Tính khối lượng kết tủa.
> Gọi x = n(`CaCO3`), y = n(`Ca(HCO3)2`): x + y = 0,1; x + 2y = 0,15. Suy ra y = 0,05; x = 0,05. m = 5 g.
@@ III. Vận dụng
@w Bài 3. Xử lí nước giếng
Nhà em dùng nước giếng, thấy xà phòng ít bọt, ấm đóng cặn. Hãy đề xuất hai cách làm mềm nước phù hợp cho gia đình và nêu ưu, nhược điểm.
> Đun sôi để lắng rồi lấy nước trong: đơn giản, rẻ, nhưng tốn nhiệt và chỉ hết cứng tạm thời. Dùng cột nhựa trao đổi ion: tiện, hiệu quả với cả hai loại cứng, nhưng phải mua thiết bị và hoàn nguyên bằng nước muối định kì.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Kim loại nào có tính khử mạnh nhất trong dãy Na, Mg, K, Ca?
= K
- Na
- Ca
- Mg
> K nhóm IA, chu kì 4. Xét mức độ phản ứng với nước và khả năng nhường electron, K mạnh nhất.
? Chất tác dụng được với cả dung dịch HCl và dung dịch NaOH là
= `NaHCO3`
- `Na2CO3`
- NaCl
- `CaCO3`
> `NaHCO3` có tính lưỡng tính.
? Kim loại nào sau đây <b>không</b> tác dụng với nước ở nhiệt độ thường?
= Be
- Li
- Ca
- K
> Be bền nhờ lớp oxide bảo vệ.
? Sản phẩm của phản ứng `Na2CO3 + CaCl2` là
= `CaCO3` và NaCl
- `Ca(HCO3)2` và NaCl
- CaO, `CO2` và NaCl
- `NaHCO3` và Ca
> `Na2CO3 + CaCl2 -> CaCO3 + 2NaCl`.
? Nguyên liệu chính để sản xuất xi măng là
= đá vôi, đất sét
- muối ăn, đá vôi
- thạch cao, than
- cát, soda
> Thạch cao chỉ thêm một lượng nhỏ để điều chỉnh thời gian đông cứng.
? Kim loại kiềm được tách bằng phương pháp
= điện phân nóng chảy
- nhiệt luyện
- thủy luyện
- điện phân dung dịch
> Ion kim loại kiềm rất khó bị khử.
? Dung dịch nào làm quỳ tím hóa xanh?
= `Na2CO3`
- NaCl
- `CaCl2`
- `K2SO4`
> Ion `CO3^2-` có tính base.
? Nước Javel chứa các muối
= NaCl và NaClO
- NaCl và `NaClO3`
- `Na2CO3` và NaClO
- NaCl và `NaHCO3`
> Chất tẩy màu, sát khuẩn là NaClO.
? Để khử chua đất trồng, người ta dùng
= CaO hoặc `Ca(OH)2`
- `CaCl2`
- NaCl
- `CaSO4`
> Vôi trung hòa `H^+` trong đất.
? Cho dung dịch `Ba(OH)2` vào dung dịch `MgSO4` thu được kết tủa
= `BaSO4` và `Mg(OH)2`
- chỉ `BaSO4`
- chỉ `Mg(OH)2`
- `Ba(OH)2`
> Cả hai cặp ion đều tạo chất không tan.
? Ở nhiệt độ thường, hợp chất nào là chất rắn, dùng làm chất hút ẩm?
= CaO
- NaCl
- `BaSO4`
- `CaCO3`
> CaO tác dụng với nước tạo `Ca(OH)2`.
? Trong y tế, muối dùng pha nước muối sinh lí là
= NaCl
- `NaHCO3`
- `Na2SO4`
- KCl
> Nồng độ 0,9%.
?ds So sánh Na và Mg.
+ Cả hai đều cháy trong oxygen. > Tạo oxide hoặc peroxide.
+ Na phản ứng với nước mạnh hơn Mg. > Mg phản ứng rất chậm ở nhiệt độ thường.
- Nguyên tử Na có bán kính nhỏ hơn Mg. > Lớn hơn.
- Cả hai đều được tách bằng nhiệt luyện trong công nghiệp hiện nay, không dùng điện phân. > Dùng điện phân nóng chảy muối chloride.
?ds Xét đá vôi và vôi.
+ Nung đá vôi ở nhiệt độ cao thu được vôi sống. > `CaCO3 -> CaO + CO2`.
+ Tôi vôi tỏa nhiều nhiệt. > `CaO + H2O -> Ca(OH)2`.
- Nước vôi trong để lâu trong không khí vẫn trong suốt. > Bị vẩn đục do tạo `CaCO3`.
- `CaCO3` tan nhiều trong nước cất. > Gần như không tan.
?tl Nhận biết bốn dung dịch mất nhãn NaCl, `Na2CO3`, `Na2SO4`, `BaCl2` chỉ dùng thêm dung dịch HCl.
> HCl cho vào từng mẫu: mẫu sủi bọt khí là `Na2CO3`. Lấy `Na2CO3` cho vào ba mẫu còn lại: mẫu có kết tủa là `BaCl2`. Lấy `BaCl2` cho vào hai mẫu còn lại: mẫu có kết tủa là `Na2SO4`, còn lại là NaCl.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Hòa tan hết hỗn hợp 0,1 mol Na và 0,1 mol Ca vào nước, thể tích `H2` (đkc) là
= 3,7185 L
- 2,479 L
- 4,958 L
- 1,2395 L
> n(`H2`) = 0,05 + 0,1 = 0,15 mol.
? Trung hòa dung dịch chứa 0,1 mol NaOH và 0,1 mol `Ba(OH)2` cần thể tích dung dịch HCl 1 M là
= 300 mL
- 200 mL
- 400 mL
- 150 mL
> n(`OH^-`) = 0,1 + 0,2 = 0,3 mol.
? Hòa tan 10 g `CaCO3` bằng giấm dư, thể tích `CO2` (đkc) là
= 2,479 L
- 1,2395 L
- 4,958 L
- 2,24 L
> n = 0,1 mol.
? Dung dịch X chứa `Ca^2+`, `Na^+`, `HCO3^-`, `Cl^-`. Đun sôi kĩ rồi lọc, dung dịch chắc chắn vẫn chứa
= `Na^+`, `Cl^-`
- `Ca^2+`, `HCO3^-`
- `CO3^2-`
- chỉ `Ca^2+`
> `Ca^2+` và `HCO3^-` phản ứng khi đun, `Na^+` và `Cl^-` không đổi.
? Cho a mol `CO2` vào dung dịch chứa b mol `Ca(OH)2` thu được kết tủa, lọc bỏ kết tủa rồi đun nóng nước lọc lại có kết tủa. Quan hệ đúng là
= b nhỏ hơn a và a nhỏ hơn 2b
- a = b
- a lớn hơn 2b
- a nhỏ hơn b
> Dung dịch có `Ca(HCO3)2` và vẫn còn kết tủa `CaCO3` nên a nằm giữa b và 2b.
? Nung 100 g hỗn hợp `Na2CO3` và `NaHCO3` đến khối lượng không đổi còn 69 g. Phần trăm khối lượng `Na2CO3` là
= 16%
- 84%
- 31%
- 69%
> Giảm 31 g gồm `CO2` và `H2O`: 62 g ứng với 168 g `NaHCO3`, nên m(`NaHCO3`) = 84 g; `Na2CO3` chiếm 16%.
? Cho dung dịch `NaHCO3` vào dung dịch `Ca(OH)2` dư, hiện tượng là
= có kết tủa trắng
- có khí thoát ra
- có kết tủa xanh
- không hiện tượng
> `NaHCO3 + Ca(OH)2 -> CaCO3 + NaOH + H2O`.
? Cho mẩu Na vào dung dịch `Ca(HCO3)2`, hiện tượng quan sát được là
= có khí thoát ra và có kết tủa trắng
- chỉ có khí thoát ra
- chỉ có kết tủa trắng
- có kim loại Ca bám trên mẩu Na
> `2Na + 2H2O -> 2NaOH + H2`; `Ca(HCO3)2 + 2NaOH -> CaCO3 + Na2CO3 + 2H2O`.
?ds Cho 13,7 g Ba vào 200 mL dung dịch `CuSO4` 0,5 M (Ba = 137, S = 32, Cu = 64).
+ n(Ba) = 0,1 mol. > 13,7/137.
+ Khí thoát ra có thể tích 2,479 L (đkc). > `Ba + 2H2O -> Ba(OH)2 + H2`.
- Kết tủa chỉ có `BaSO4`. > Có cả `Cu(OH)2`.
+ Khối lượng kết tủa là 33,1 g. > 0,1·233 + 0,1·98 = 33,1 g.
?ds Một cơ sở nung vôi dùng 2 tấn đá vôi chứa 90% `CaCO3`, hiệu suất 80%.
+ Khối lượng `CaCO3` là 1,8 tấn. > 2·0,9.
- Khối lượng CaO thu được là 1,008 tấn. > 1,8·56/100·0,8 = 0,8064 tấn.
+ Khối lượng `CO2` thoát ra từ phản ứng nung là 0,6336 tấn. > 1,8·0,8·44/100.
- Khí lò nung thải ra không cần xử lí. > Có bụi, CO, `CO2`, `SO2` từ than.
?so Cho 0,2 mol `CO2` vào dung dịch chứa 0,15 mol `Ba(OH)2`. Khối lượng kết tủa là bao nhiêu gam? (`BaCO3` = 197) | 19.7 | g
> x + y = 0,15; x + 2y = 0,2; y = 0,05; x = 0,1 mol. m = 19,7 g.
?so Cho 5,3 g `Na2CO3` tác dụng với dung dịch `CaCl2` dư. Khối lượng kết tủa là bao nhiêu gam? (`Na2CO3` = 106, `CaCO3` = 100) | 5 | g
> n = 0,05 mol, m = 5 g.
?so Hòa tan hết 1,44 g kim loại nhóm IIA trong dung dịch HCl dư thu được 0,06 mol `H2`. Nguyên tử khối của kim loại là bao nhiêu? | 24 |
> M = 1,44/0,06 = 24 (Mg).
?so Làm mềm 1 m³ nước chứa 2 mol `CaCl2` cần ít nhất bao nhiêu gam `Na2CO3`? (`Na2CO3` = 106) | 212 | g
> `CaCl2 + Na2CO3 -> CaCO3 + 2NaCl`: 2·106 = 212 g.
?tl Cho 14,2 g hỗn hợp `CaCO3` và `MgCO3` tác dụng với HCl dư thu được 3,7185 L `CO2` (đkc). Tính khối lượng mỗi muối.
> n(`CO2`) = 0,15 mol: 100x + 84y = 14,2; x + y = 0,15. 16x = 1,6, x = 0,1; y = 0,05. m(`CaCO3`) = 10 g; m(`MgCO3`) = 4,2 g.
# nc | Vận dụng, nâng cao | Nâng cao | 30
? Hỗn hợp X gồm Na, Ba tan hết trong nước thu được dung dịch Y và 0,12 mol `H2`. Trung hòa Y cần thể tích dung dịch `H2SO4` 1 M là
= 120 mL
- 240 mL
- 60 mL
- 480 mL
> n(`OH^-`) = 2·0,12 = 0,24 mol, n(`H2SO4`) = 0,12 mol.
? Khi trời mưa, tượng bằng đá vôi, đá cẩm thạch ngoài trời bị mòn nhanh ở nơi ô nhiễm vì
= mưa acid hòa tan `CaCO3`
- `CaCO3` tác dụng với `N2`
- `CaCO3` bị nhiệt phân
- nước mưa chứa nhiều `Ca(OH)2`
> `CaCO3 + H2SO4 -> CaSO4 + CO2 + H2O`.
? Nhỏ từ từ đến dư dung dịch HCl vào dung dịch `Na2CO3`. Hiện tượng là
= lúc đầu chưa có khí, sau đó có khí thoát ra
- có khí thoát ra ngay từ giọt đầu tiên và mạnh nhất
- có kết tủa trắng
- không có hiện tượng
> Ban đầu `CO3^2- + H^+ -> HCO3^-`, sau đó `HCO3^- + H^+ -> CO2 + H2O`.
?ds Dẫn từ từ `CO2` vào dung dịch chứa 0,1 mol `Ca(OH)2`.
+ Khi n(`CO2`) = 0,1 mol, kết tủa đạt cực đại 10 g. > n(`CaCO3`) = 0,1 mol.
+ Khi n(`CO2`) = 0,2 mol, kết tủa vừa tan hết. > Chỉ còn `Ca(HCO3)2`.
- Khi n(`CO2`) = 0,16 mol, có 6 g kết tủa. > Còn 0,2 – 0,16 = 0,04 mol, tức 4 g.
- Có một giá trị n(`CO2`) duy nhất tạo ra 5 g kết tủa. > Có hai giá trị: 0,05 mol và 0,15 mol.
?so Hòa tan hết m gam hỗn hợp Na, K vào nước thu được 200 mL dung dịch có nồng độ `OH^-` 0,5 M. Thể tích `H2` (đkc) thu được là bao nhiêu lít? (làm tròn đến hàng phần trăm) | 1.24 | L
> n(`OH^-`) = 0,1 mol, n(`H2`) = 0,05 mol, V = 1,2395 ≈ 1,24 L.
?tl Trong vỏ trứng có `CaCO3`. Thiết kế thí nghiệm xác định gần đúng hàm lượng `CaCO3` trong vỏ trứng bằng HCl dư và cân, nêu cách tính và một nguồn sai số.
> Rửa sạch, sấy khô, nghiền vỏ trứng, cân m gam; cho vào cốc chứa HCl dư đã cân trước; đợi hết bọt khí rồi cân lại. Độ giảm khối lượng là m(`CO2`). n(`CaCO3`) = m(`CO2`)/44, %`CaCO3` = n·100/m·100%. Sai số: `CO2` tan một phần trong dung dịch, hơi nước và HCl bay theo khí, vỏ trứng còn màng lụa.
""")
