from hoa11 import bai
B = bai(9, "Ôn tập chương 2", "🧪", """
🫧 | Nitrogen và ammonia | N₂, NH₃, muối ammonium
🌧️ | Nitric acid, mưa acid | NOₓ, HNO₃, phú dưỡng
🌋 | Sulfur, sulfur dioxide | Tính oxi hóa, tính khử
⚗️ | Sulfuric acid, muối sulfate | Loãng, đặc, nhận biết ion sulfate
""", r"""
@@ I. Hệ thống kiến thức
@ Bảng 1. Nitrogen và hợp chất
% `N2` | `NH3` | `NH4^+` | `HNO3`
* Có liên kết ba, trơ ở nhiệt độ thường :: `N2`
* Phân tử dạng chóp tam giác, có tính base và tính khử :: `NH3`
* Dạng tứ diện, tác dụng với kiềm đun nóng tạo khí mùi khai :: `NH4^+`
* Acid mạnh, có tính oxi hóa mạnh :: `HNO3`
@ Bảng 2. Sulfur và hợp chất
: a) Sulfur: chất rắn màu [[vàng|trắng|đen]], phân tử gồm 8 nguyên tử, vừa có tính oxi hóa vừa có tính [[khử|acid|base]].
: b) `SO2`: khí mùi hắc, độc, là [[acidic oxide|basic oxide]]; là chất oxi hóa khi gặp [[`H2S`|`NO2`|`O2`]], là chất khử khi gặp `NO2`.
: c) `H2SO4` loãng: có tính [[acid mạnh|acid yếu|háo nước]].
: d) `H2SO4` đặc: có tính acid, tính [[oxi hóa mạnh|khử mạnh]] và tính háo nước.
: e) Nhận biết ion `SO4^2-` bằng ion [[`Ba^2+`|`Na^+`|`NH4^+`]], tạo kết tủa trắng.
@ Bảng 3. Sản xuất trong công nghiệp
% Haber | Ostwald | Tiếp xúc
* `N2 + 3H2 <=>[Fe, 400–450 °C, 150–200 bar] 2NH3` :: Haber
* `4NH3 + 5O2 ->[Pt, 800–900 °C] 4NO + 6H2O` :: Ostwald
* `2SO2 + O2 <=>[V2O5, 450 °C] 2SO3` :: Tiếp xúc
@@ II. Luyện tập
@ Bài 1. Số oxi hóa
% –3 | 0 | +2 | +4 | +5 | +6
* N trong `NH4Cl` :: –3
* N trong `N2` :: 0
* N trong NO :: +2
* S trong `SO2` :: +4
* N trong `HNO3` :: +5
* S trong `Na2SO4` :: +6
@ Bài 2. Chuỗi phản ứng
: a) `N2` → [[NO|`N2O4`|`HNO3`]] (tia lửa điện) → `NO2` → `HNO3`.
: b) S → `SO2` → [[`SO3`|`H2S`|S]] → oleum → `H2SO4`.
@w Bài 3. Nhận biết
Có bốn dung dịch mất nhãn: `NH4Cl`, `(NH4)2SO4`, `Na2SO4`, NaCl. Chỉ dùng một thuốc thử, hãy nêu cách nhận biết và viết phương trình hóa học.
> Dùng dung dịch `Ba(OH)2`, đun nhẹ:<br>Chỉ có khí mùi khai: `NH4Cl`: `2NH4Cl + Ba(OH)2 ->[t°] BaCl2 + 2NH3 + 2H2O`.<br>Vừa có khí mùi khai vừa có kết tủa trắng: `(NH4)2SO4`: `(NH4)2SO4 + Ba(OH)2 ->[t°] BaSO4 + 2NH3 + 2H2O`.<br>Chỉ có kết tủa trắng: `Na2SO4`: `Na2SO4 + Ba(OH)2 -> BaSO4 + 2NaOH`.<br>Không hiện tượng: NaCl.
@@ III. Vận dụng
@w Bài 4. Phân đạm và môi trường
Vì sao không nên bón phân đạm ammonium cùng lúc với vôi? Bón thừa phân đạm gây hại gì cho ao, hồ?
> Vôi tạo môi trường kiềm, ion ammonium chuyển thành khí `NH3` bay đi, mất đạm: `NH4^+ + OH^- -> NH3 + H2O`.<br>Phân đạm thừa theo nước mưa chảy xuống ao, hồ làm tăng hàm lượng nitrogen, gây hiện tượng phú dưỡng: tảo phát triển mạnh, nước thiếu oxygen, cá chết.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Trong phân tử `N2`, hai nguyên tử liên kết với nhau bằng
= liên kết ba
- liên kết đôi
- liên kết đơn
- liên kết ion
> Năng lượng liên kết N≡N rất lớn (945 kJ/mol).
? Dạng hình học của phân tử `NH3` là
= chóp tam giác
- tam giác đều
- chữ T
- tứ diện đều
> N còn một cặp electron không liên kết.
? Ammonia thể hiện tính khử khi tác dụng với
= `O2` (Pt, t°)
- HCl
- `H2O`
- `H2SO4`
> N tăng số oxi hóa từ –3 lên +2. Ba chất còn lại phản ứng theo kiểu acid – base.
? Điểm giống nhau giữa `NH3` và `NH4^+` là
= số oxi hóa của nitrogen đều là –3
- cùng dạng hình học
- cùng số liên kết N–H
- cùng có tính base
> `NH3` có 3 liên kết, dạng chóp; `NH4^+` có 4 liên kết, dạng tứ diện và có tính acid.
? Dung dịch `BaCl2` tạo kết tủa trắng với dung dịch
= `Na2SO4`
- NaCl
- `NaNO3`
- `NH4Cl`
> `BaCl2 + Na2SO4 -> BaSO4 + 2NaCl`.
? Cách pha loãng `H2SO4` đặc an toàn là
= rót từ từ acid vào nước và khuấy đều
- rót từ từ nước vào acid và khuấy đều
- rót nhanh nước vào acid
- rót nhanh acid vào nước nóng
> Quá trình tỏa nhiệt mạnh.
? Chất rắn nào bị `H2SO4` đặc oxi hóa?
= KBr
- NaCl
- `CaF2`
- `CaCO3`
> Ion `Br^-` bị oxi hóa thành `Br2`; ba chất còn lại chỉ có phản ứng trao đổi.
? Khí nitrogen được bơm vào bao gói thực phẩm vì
= trơ ở nhiệt độ thường, hạn chế oxi hóa thực phẩm
- làm thực phẩm có mùi thơm
- làm thực phẩm chín nhanh
- diệt được mọi vi khuẩn
> `N2` thay thế không khí chứa oxygen.
? Nhóm khí chủ yếu gây mưa acid là
= `SO2` và `NO_{x}`
- CO và `CO2`
- `N2` và `H2`
- `NH3` và `O2`
> Chúng chuyển thành `H2SO4` và `HNO3`.
? Khi đun nóng `(NH4)2SO4` với dung dịch NaOH, khí thoát ra là
= `NH3`
- `SO2`
- `H2`
- `N2`
> `(NH4)2SO4 + 2NaOH ->[t°] Na2SO4 + 2NH3 + 2H2O`.
? Dung dịch ammonia làm phenolphthalein
= chuyển sang màu hồng
- chuyển sang màu xanh
- chuyển sang màu vàng
- không đổi màu
> Dung dịch ammonia có môi trường base yếu.
? Xúc tác của quá trình Haber là
= Fe
- Pt
- `V2O5`
- `MnO2`
> Pt dùng cho quá trình Ostwald, `V2O5` dùng cho phương pháp tiếp xúc.
? Để thu gom thủy ngân rơi vãi, dùng bột
= sulfur
- than
- nhôm
- vôi
> `Hg + S -> HgS`.
? Chất nào vừa thể hiện tính oxi hóa, vừa thể hiện tính khử?
= `SO2`
- `H2SO4`
- `HNO3`
- `H2S`
> S trong `SO2` có số oxi hóa trung gian +4.
? Nước ao, hồ bị phú dưỡng do dư thừa
= hợp chất chứa nitrogen và phosphorus
- muối ăn
- hợp chất chứa sắt
- oxygen hòa tan
> Tảo và sinh vật phù du phát triển quá mức.
? Muối nào được dùng làm thuốc cản quang khi chụp X-quang dạ dày?
= `BaSO4`
- `BaCl2`
- `Ba(NO3)2`
- `BaCO3`
> `BaSO4` không tan trong nước và trong acid dạ dày.
?ds Xét các quá trình sản xuất trong công nghiệp.
+ Quá trình Haber tổng hợp `NH3` từ `N2` và `H2`. > Xúc tác Fe.
+ `NH3` là nguyên liệu để sản xuất `HNO3`. > Quá trình Ostwald.
- Trong phương pháp tiếp xúc, `SO3` được hấp thụ bằng nước nguyên chất. > Hấp thụ bằng `H2SO4` đặc tạo oleum.
- Chất xúc tác giúp tăng hiệu suất ở trạng thái cân bằng. > Chỉ giúp đạt cân bằng nhanh hơn.
?ds Cho các chất: `NH3`, `HNO3`, `SO2`, `H2SO4`.
+ `NH3` và `HNO3` phản ứng với nhau tạo phân đạm. > `NH3 + HNO3 -> NH4NO3`.
+ `SO2` góp phần gây mưa acid. > Chuyển thành `H2SO4`.
- Cả bốn chất đều là acid. > `NH3` là base, `SO2` là acidic oxide.
- `HNO3` là acid yếu. > `HNO3` là acid mạnh.
?ds Nhỏ `H2SO4` đặc vào đường mía.
+ Đường hóa đen. > `C12H22O11 ->[H2SO4 đặc] 12C + 11H2O`.
+ Có khí thoát ra làm khối chất phồng lên. > `CO2` và `SO2`.
- Hiện tượng trên chứng tỏ `H2SO4` đặc có tính khử. > Chứng tỏ tính háo nước và tính oxi hóa.
- `H2SO4` loãng cũng làm đường hóa đen ngay như vậy. > Acid loãng không có tính háo nước.
?tl Viết phương trình hóa học theo sơ đồ: `N2` → `NH3` → NO → `NO2` → `HNO3` → `NH4NO3`.
> `N2 + 3H2 <=>[Fe, t°, p] 2NH3`<br>`4NH3 + 5O2 ->[Pt, t°] 4NO + 6H2O`<br>`2NO + O2 -> 2NO2`<br>`4NO2 + O2 + 2H2O -> 4HNO3`<br>`HNO3 + NH3 -> NH4NO3`
?tl Viết phương trình hóa học theo sơ đồ: `FeS2` → `SO2` → `SO3` → `H2SO4` → `BaSO4`.
> `4FeS2 + 11O2 ->[t°] 2Fe2O3 + 8SO2`<br>`2SO2 + O2 <=>[V2O5, t°] 2SO3`<br>`SO3 + H2O -> H2SO4` (trong công nghiệp đi qua oleum)<br>`H2SO4 + BaCl2 -> BaSO4 + 2HCl`
# lt | Luyện tập tổng hợp | Trung bình | 45
? Cho các chất: `N2`, `NH3`, S, `SO2`, `HNO3`. Số chất vừa có thể thể hiện tính oxi hóa, vừa có thể thể hiện tính khử (xét nguyên tố N và S) là
= 3
- 2
- 4
- 5
> Đó là `N2` (0), S (0), `SO2` (+4). N trong `NH3` có số oxi hóa thấp nhất, trong `HNO3` có số oxi hóa cao nhất.
? Cho cân bằng `N2(g) + 3H2(g) <=> 2NH3(g)`, $\Delta_rH^o_{298} = -91{,}8$ kJ. Cân bằng chuyển dịch theo chiều thuận khi
= tăng áp suất
- tăng nhiệt độ
- thêm xúc tác
- thêm `NH3`
> Chiều thuận làm giảm số mol khí và tỏa nhiệt.
? Nhiệt lượng tỏa ra khi tạo thành 34 g `NH3` theo phản ứng trên là
= 91,8 kJ
- 45,9 kJ
- 183,6 kJ
- 22,95 kJ
> 34 g ứng với 2 mol `NH3`.
? Thuốc thử để phân biệt hai dung dịch HCl và `H2SO4` loãng là
= dung dịch `BaCl2`
- quỳ tím
- dung dịch NaOH
- bột Mg
> Chỉ `H2SO4` tạo kết tủa trắng `BaSO4`.
? Cho 6,4 g Cu tác dụng hết với `H2SO4` đặc, nóng. Thể tích `SO2` (đkc) thu được là
= 2,479 L
- 4,958 L
- 1,2395 L
- 2,24 L
> n(`SO2`) = n(Cu) = 0,1 mol.
? Trung hòa 100 mL dung dịch `H2SO4` 0,5 M cần V mL dung dịch NaOH 1 M. Giá trị của V là
= 100
- 50
- 200
- 25
> n(NaOH) = 2 · 0,05 = 0,1 (mol).
? Khí X không màu, mùi khai, tan nhiều trong nước. Khí Y không màu, mùi hắc, tan nhiều trong nước. X và Y lần lượt là
= `NH3` và `SO2`
- `SO2` và `NH3`
- `N2` và `SO2`
- `NH3` và `N2`
> Có thể phân biệt bằng quỳ tím ẩm: X làm quỳ hóa xanh, Y làm quỳ hóa đỏ.
? Phản ứng nhiệt phân nào sau đây viết đúng?
= `NH4NO3 ->[t°] N2O + 2H2O`
- `NH4Cl ->[t°] N2 + 4HCl`
- `NH4HCO3 ->[t°] NH3 + CO + H2O`
- `NH4NO3 ->[t°] NH4 + NO3`
> `NH4Cl ->[t°] NH3 + HCl`; `NH4HCO3 ->[t°] NH3 + CO2 + H2O`.
? Khối lượng `(NH4)2SO4` thu được khi cho 3,4 g `NH3` phản ứng hết với `H2SO4` là
= 13,2 g
- 26,4 g
- 11,5 g
- 6,6 g
> n(`NH3`) = 0,2 mol; n(muối) = 0,1 mol; m = 132 · 0,1 = 13,2 (g).
? Phân tử `NH3` tan nhiều trong nước còn `N2` tan rất ít vì
= `NH3` phân cực và tạo được liên kết hydrogen với nước
- `NH3` nhẹ hơn `N2`
- `N2` nặng hơn nước
- `N2` phản ứng với nước
> `N2` không phân cực, không tạo liên kết hydrogen với nước.
? Hàm lượng nitrogen (theo khối lượng) trong `NH4NO3` là
= 35%
- 17,5%
- 21,2%
- 46,7%
> 28 : 80 · 100% = 35%.
? Khí thải nhà máy điện chứa `SO2` được dẫn qua sữa vôi. Phản ứng xảy ra chứng tỏ `SO2` là
= acidic oxide
- chất khử
- chất oxi hóa
- basic oxide
> `SO2 + Ca(OH)2 -> CaSO3 + H2O`, số oxi hóa không đổi.
?ds Cho phản ứng `4NH3(g) + 5O2(g) ->[Pt, t°] 4NO(g) + 6H2O(g)`. Nhiệt tạo thành chuẩn (kJ/mol): `NH3`(g) −45,9; NO(g) 90,3; `H2O`(g) −241,8.
+ `NH3` là chất khử. > N từ –3 lên +2.
+ Biến thiên enthalpy chuẩn của phản ứng là −906 kJ. > 4 · 90,3 + 6 · (−241,8) − 4 · (−45,9) = −906 (kJ).
- Phản ứng thu nhiệt. > Giá trị âm nên phản ứng tỏa nhiệt.
- Nếu không có xúc tác Pt, sản phẩm chứa nitrogen vẫn chủ yếu là NO. > Khi đốt không có xúc tác, sản phẩm chủ yếu là `N2`.
?ds Một học sinh có ba lọ phân bón mất nhãn: `NH4Cl`, `(NH4)2SO4`, `KNO3`.
+ Đun với dung dịch NaOH thì `KNO3` không tạo khí mùi khai. > Không có ion `NH4^+`.
+ Dùng `BaCl2` phân biệt được `(NH4)2SO4` với `NH4Cl`. > Chỉ `(NH4)2SO4` tạo kết tủa trắng.
- Cả ba đều là phân đạm ammonium. > `KNO3` chứa nitrogen ở dạng nitrate.
- Có thể trộn hai loại phân ammonium với vôi bột trước khi bón. > Sẽ mất đạm do tạo khí `NH3`.
?so Cho 100 mL dung dịch `BaCl2` 0,3 M vào 100 mL dung dịch `H2SO4` 0,2 M. Khối lượng kết tủa thu được là bao nhiêu gam? | 4.66 | g
> `H2SO4` hết (0,02 mol); m = 0,02 · 233 = 4,66 (g).
?so Hòa tan 4,8 g Mg vào `H2SO4` loãng, dư. Thể tích khí `H2` (đkc) thu được là bao nhiêu lít? (làm tròn đến hàng phần trăm) | 4.96 | L
> n = 0,2 mol; V = 0,2 · 24,79 = 4,958 ≈ 4,96 (L).
?so Cho 26,4 g `(NH4)2SO4` tác dụng với dung dịch `BaCl2` dư. Khối lượng kết tủa thu được là bao nhiêu gam? | 46.6 | g
> n = 26,4 : 132 = 0,2 (mol); m = 0,2 · 233 = 46,6 (g).
?so Tổng hợp `NH3` từ 1 mol `N2` và 3 mol `H2`, hiệu suất 20%. Số mol `NH3` thu được là bao nhiêu? | 0.4 | mol
> Theo lí thuyết được 2 mol; thực tế 2 · 20% = 0,4 (mol).
?tl Cho 8,8 g hỗn hợp Mg và Cu tác dụng với `H2SO4` loãng, dư, thu được 2,479 L khí (đkc). Lọc lấy chất rắn không tan rồi hòa tan hết trong `H2SO4` đặc, nóng. Tính khối lượng mỗi kim loại và thể tích `SO2` (đkc) thu được.
> Chỉ Mg tác dụng với acid loãng: n(Mg) = n(`H2`) = 0,1 mol, m(Mg) = 2,4 g; m(Cu) = 8,8 − 2,4 = 6,4 (g), n(Cu) = 0,1 mol.<br>`Cu + 2H2SO4 ->[t°] CuSO4 + SO2 + 2H2O`: n(`SO2`) = 0,1 mol, V = 2,479 L.
?tl Trình bày cách phân biệt ba khí đựng trong ba bình mất nhãn: `N2`, `NH3`, `SO2`.
> Đưa quỳ tím ẩm vào từng bình: quỳ hóa xanh là `NH3`; quỳ hóa đỏ là `SO2`; quỳ không đổi màu là `N2`.<br>`NH3 + H2O <=> NH4^+ + OH^-`; `SO2 + H2O <=> H2SO3`.
# nc | Bài tập vận dụng | Nâng cao | 35
? Cho phản ứng `4NH3(g) + 5O2(g) -> 4NO(g) + 6H2O(g)` có biến thiên enthalpy chuẩn −906 kJ. Biết năng lượng liên kết (kJ/mol): N–H 386; O=O 494; O–H 459. Năng lượng liên kết trong phân tử NO tính được là
= 625 kJ/mol
- 945 kJ/mol
- 312,5 kJ/mol
- 1 250 kJ/mol
> 12 · 386 + 5 · 494 − 4E − 12 · 459 = −906; 7 102 − 5 508 − 4E = −906; E = 625.
? Từ 100 m³ không khí (đkc, chứa 78% thể tích `N2`) điều chế được tối đa khoảng bao nhiêu kg `NH3`?
= 107 kg
- 53,5 kg
- 137 kg
- 214 kg
> n(`N2`) = 78 000 : 24,79 ≈ 3 146 (mol); n(`NH3`) ≈ 6 293 mol; m ≈ 107 000 g = 107 (kg).
? Một cơn mưa acid có pH = 4. Nồng độ `H^+` trong nước mưa này gấp khoảng bao nhiêu lần nước mưa thông thường (pH = 5,6)?
= 40 lần
- 1,4 lần
- 16 lần
- 160 lần
> $10^{-4} : 10^{-5{,}6} = 10^{1{,}6} \approx 40$.
? Trong ba muối `NH4Cl`, `NH4NO3`, `(NH4)2SO4`, muối có hàm lượng nitrogen cao nhất là
= `NH4NO3` (35%)
- `NH4Cl` (35%)
- `(NH4)2SO4` (35%)
- cả ba bằng nhau
> `NH4Cl`: 14 : 53,5 ≈ 26,2%; `(NH4)2SO4`: 28 : 132 ≈ 21,2%; `NH4NO3`: 35%.
?ds Một nhà máy nhiệt điện đốt 1 000 tấn than chứa 2% sulfur mỗi ngày. Khí thải được xử lí bằng sữa vôi với hiệu suất 90%.
+ Khối lượng `SO2` sinh ra mỗi ngày là 40 tấn. > 20 : 32 · 64 = 40 (tấn).
- Mỗi ngày nhà máy còn thải ra 10 tấn `SO2`. > Còn 40 · 10% = 4 (tấn).
+ Khối lượng `CaSO3` tạo ra là 67,5 tấn. > 36 : 64 · 120 = 67,5 (tấn).
- Khí `SO2` thoát ra không ảnh hưởng đến môi trường. > Gây mưa acid, bệnh hô hấp.
?so Một ao 2 000 m³ có hàm lượng nitrogen 0,5 mg/L. Cần thay bao nhiêu m³ nước ao bằng nước sạch (coi như không chứa nitrogen) để hàm lượng giảm còn 0,3 mg/L? | 800 | m³
> Lượng nước ao giữ lại x thỏa mãn 0,5x = 0,3 · 2 000 nên x = 1 200 (m³); thay 2 000 − 1 200 = 800 (m³).
?so Từ 6,4 tấn sulfur sản xuất được bao nhiêu tấn `H2SO4` nguyên chất, biết hiệu suất cả quá trình là 95%? | 18.62 | tấn
> 6,4 : 32 · 98 = 19,6 (tấn); thực tế 19,6 · 95% = 18,62 (tấn).
?tl Cho 200 mL dung dịch X chứa `NH4Cl` và `(NH4)2SO4`. Chia X thành hai phần bằng nhau. Phần 1 tác dụng với NaOH dư, đun nóng thu được 0,15 mol khí. Phần 2 tác dụng với `BaCl2` dư thu được 11,65 g kết tủa. Tính nồng độ mol của mỗi muối trong X.
> Mỗi phần 100 mL. Phần 2: n(`(NH4)2SO4`) = n(`BaSO4`) = 11,65 : 233 = 0,05 (mol).<br>Phần 1: n(`NH4^+`) = 0,15 mol nên n(`NH4Cl`) = 0,15 − 2 · 0,05 = 0,05 (mol).<br>C của mỗi muối = 0,05 : 0,1 = 0,5 (mol/L).
?tl Hãy giải thích vì sao trong quá trình Haber người ta chọn nhiệt độ 400 – 450 °C, áp suất 150 – 200 bar và xúc tác Fe, dù nhiệt độ thấp hơn sẽ cho hiệu suất cân bằng cao hơn.
> Phản ứng thuận tỏa nhiệt nên nhiệt độ thấp có lợi cho hiệu suất, nhưng khi đó phản ứng quá chậm. 400 – 450 °C là mức dung hòa giữa tốc độ và hiệu suất, xúc tác Fe giúp phản ứng nhanh đạt cân bằng.<br>Áp suất cao làm cân bằng chuyển theo chiều thuận (giảm số mol khí), nhưng quá cao thì tốn năng lượng và đòi hỏi thiết bị chịu áp đắt tiền nên chọn 150 – 200 bar.
""")
