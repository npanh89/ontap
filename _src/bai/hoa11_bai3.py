from hoa11 import bai
B = bai(3, "Ôn tập chương 1: Cân bằng hóa học", "🧩", """
🗂️ | Hệ thống kiến thức | Cân bằng hóa học, hằng số cân bằng, Le Chatelier
💧 | Dung dịch nước | Điện li, acid – base, pH
🧪 | Thực nghiệm | Chuẩn độ, thủy phân ion, chất chỉ thị
🧮 | Bài toán tổng hợp | Hằng số cân bằng, pH sau khi trộn, hiệu suất
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Cân bằng hóa học
: a) Ở trạng thái cân bằng, tốc độ phản ứng thuận [[bằng|lớn hơn|nhỏ hơn]] tốc độ phản ứng nghịch và nồng độ các chất [[không đổi|luôn bằng nhau|giảm về 0]].
: b) Hằng số cân bằng thay đổi khi thay đổi [[nhiệt độ|nồng độ|áp suất]].
: c) Tăng nhiệt độ, cân bằng chuyển dịch theo chiều [[thu nhiệt|tỏa nhiệt]].
: d) Giảm áp suất chung, cân bằng chuyển dịch theo chiều [[làm tăng số mol khí|làm giảm số mol khí]].
: e) Chất xúc tác [[không làm chuyển dịch|làm chuyển dịch]] cân bằng.
@ Hoạt động 2. Dung dịch nước
: a) Theo Brønsted – Lowry, acid là chất [[cho|nhận]] `H^+`, base là chất [[nhận|cho]] `H^+`.
: b) Ở 25 °C, dung dịch trung tính có pH [[bằng 7|lớn hơn 7|nhỏ hơn 7]].
: c) Khi pH giảm 1 đơn vị, nồng độ `H^+` [[tăng 10 lần|giảm 10 lần|tăng 1 lần]].
: d) Dung dịch `Na2CO3` có môi trường [[base|acid|trung tính]], dung dịch `Al2(SO4)3` có môi trường [[acid|base|trung tính]].
@ Hoạt động 3. Chất điện li
% Chất điện li mạnh | Chất điện li yếu
* HCl :: Chất điện li mạnh
* `H2CO3` :: Chất điện li yếu
* `NH4NO3` :: Chất điện li mạnh
* `CH3COOH` :: Chất điện li yếu
* `Ca(OH)2` :: Chất điện li mạnh
! chất điện li mạnh dùng mũi tên một chiều, chất điện li yếu dùng mũi tên hai chiều trong phương trình điện li.
@@ II. Luyện tập
@ Bài 1. Cân bằng trong sản xuất sulfuric acid
`2SO2(g) + O2(g) <=> 2SO3(g)`, chiều thuận tỏa nhiệt. Chọn chiều chuyển dịch.
% Chiều thuận | Chiều nghịch | Không chuyển dịch
* Tăng nhiệt độ :: Chiều nghịch
* Dùng dư không khí :: Chiều thuận
* Thêm xúc tác `V2O5` :: Không chuyển dịch
* Giảm áp suất :: Chiều nghịch
@ Bài 2. Tính nhanh pH ở 25 °C
% 1 | 2 | 7 | 12 | 13
* Dung dịch `HNO3` 0,1 M :: 1
* Dung dịch KOH 0,01 M :: 12
* Dung dịch `H2SO4` 0,005 M :: 2
* Dung dịch NaCl 0,1 M :: 7
* Dung dịch `Ba(OH)2` 0,05 M :: 13
@w Bài 3. Sắp xếp pH
Có bốn dung dịch cùng nồng độ 0,1 M: NaOH, `CH3COOH`, HCl, NaCl. Sắp xếp theo thứ tự pH tăng dần và giải thích.
> HCl, `CH3COOH`, NaCl, NaOH.<br>HCl phân li hoàn toàn: pH = 1. `CH3COOH` phân li một phần: pH lớn hơn 1 nhưng nhỏ hơn 7. NaCl trung tính: pH = 7. NaOH là base mạnh: pH = 13.
@@ III. Vận dụng
@w Bài 4. Ảnh hưởng của `CO2` đến đại dương
Khi nồng độ `CO2` trong khí quyển tăng, pH của nước biển thay đổi thế nào? Ảnh hưởng gì tới san hô, sò ốc?
> `CO2` tan vào nước biển: `CO2 + H2O <=> H^+ + HCO3^-`, nồng độ `H^+` tăng nên pH giảm (acid hóa đại dương).<br>`H^+` kết hợp với `CO3^2-` tạo `HCO3^-`, làm giảm lượng `CO3^2-` cần để tạo vỏ, khung xương `CaCO3`, khiến san hô, sò ốc khó phát triển, vỏ dễ bị hòa tan.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Đặc điểm nào sau đây đúng với phản ứng thuận nghịch ở trạng thái cân bằng?
= Nồng độ các chất không thay đổi theo thời gian
- Nồng độ các chất sản phẩm bằng nồng độ chất đầu
- Phản ứng dừng lại hoàn toàn
- Chất đầu đã phản ứng hết
> Tốc độ thuận và nghịch bằng nhau nên lượng mỗi chất không đổi.
? Biểu thức hằng số cân bằng của `2NO(g) + O2(g) <=> 2NO2(g)` là
= $K_C=\dfrac{[NO_2]^2}{[NO]^2[O_2]}$
- $K_C=\dfrac{[NO]^2[O_2]}{[NO_2]^2}$
- $K_C=\dfrac{[NO_2]}{[NO][O_2]}$
- $K_C=\dfrac{2[NO_2]}{2[NO][O_2]}$
> Số mũ bằng hệ số trong phương trình.
? Cho cân bằng `N2(g) + O2(g) <=> 2NO(g)`, $\Delta_rH^o_{298} \gt 0$. Yếu tố làm cân bằng chuyển dịch theo chiều thuận là
= tăng nhiệt độ
- tăng áp suất
- giảm nhiệt độ
- thêm xúc tác
> Chiều thuận thu nhiệt; số mol khí hai vế bằng nhau.
? Dãy chất nào sau đây gồm các chất điện li mạnh?
= NaCl, `HNO3`, KOH
- `CH3COOH`, NaCl, HCl
- HF, NaOH, `K2SO4`
- `H2O`, HCl, `BaCl2`
> Muối, acid mạnh, base mạnh.
? Dung dịch nào sau đây có pH nhỏ hơn 7?
= `FeCl3`
- `Na2CO3`
- NaCl
- KOH
> Ion `Fe^3+` phản ứng với nước tạo `H^+`.
? Theo thuyết Brønsted – Lowry, ion nào sau đây là base?
= `CO3^2-`
- `NH4^+`
- `Al^3+`
- `H3O^+`
> `CO3^2-` nhận proton.
? Dung dịch có pH = 10 thì nồng độ `OH^-` là (25 °C)
= 10⁻⁴ M
- 10⁻¹⁰ M
- 10⁻⁷ M
- 4 M
> `[OH^-]` = 10⁻¹⁴ : 10⁻¹⁰ = 10⁻⁴ (M).
? Trong phép chuẩn độ acid – base, dung dịch chuẩn là dung dịch
= đã biết chính xác nồng độ
- cần xác định nồng độ
- chất chỉ thị
- có pH = 7
> Dùng dung dịch chuẩn để tìm nồng độ dung dịch còn lại.
? Thêm một ít tinh thể `CH3COONa` vào dung dịch `CH3COOH`, pH của dung dịch
= tăng
- giảm
- không đổi
- bằng 0
> Tăng nồng độ `CH3COO^-`, cân bằng điện li chuyển dịch theo chiều nghịch, `[H^+]` giảm.
? Chất chỉ thị phenolphthalein trong dung dịch acid có màu
= không màu
- hồng
- xanh
- vàng
> Phenolphthalein chỉ có màu hồng trong môi trường base.
? Cho cân bằng `2NH3(g) <=> N2(g) + 3H2(g)`. Khi giảm thể tích bình chứa (nén khí), cân bằng chuyển dịch theo chiều
= nghịch
- thuận
- không chuyển dịch
- tạo thêm `H2`
> Nén khí là tăng áp suất, cân bằng chuyển về phía ít mol khí.
? Trong dung dịch `H2SO4` 0,1 M (phân li hoàn toàn), nồng độ `SO4^2-` là
= 0,1 M
- 0,2 M
- 0,05 M
- 0,3 M
> `H2SO4 -> 2H^+ + SO4^2-`.
? Một loại nước ép có pH = 4, nước lọc có pH = 7. Nồng độ `H^+` trong nước ép so với nước lọc
= lớn gấp 1 000 lần
- lớn gấp 3 lần
- nhỏ hơn 1 000 lần
- nhỏ hơn 3 lần
> 10⁻⁴ : 10⁻⁷ = 10³.
? Khi hòa tan vào nước, chất nào sau đây cho dung dịch có khả năng dẫn điện?
= KCl
- Glucose
- Ethanol
- Glycerol
> KCl phân li thành `K^+` và `Cl^-`.
? Trong phản ứng `HCl + NH3 -> NH4Cl`, `NH3` là
= chất nhận proton
- chất cho proton
- chất oxi hóa
- chất nhường electron hoàn toàn
> `NH3` nhận `H^+` tạo `NH4^+` nên là base.
?ds Cho cân bằng `CH3COOH <=> CH3COO^- + H^+` trong dung dịch.
+ Thêm HCl thì cân bằng chuyển dịch theo chiều nghịch. > Tăng `[H^+]`.
+ Thêm NaOH thì cân bằng chuyển dịch theo chiều thuận. > `OH^-` kết hợp với `H^+`.
- Thêm NaOH thì nồng độ `CH3COO^-` giảm. > `CH3COO^-` tăng.
- Dung dịch chỉ chứa ion, không còn phân tử `CH3COOH`. > Acid yếu, phần lớn tồn tại dạng phân tử.
?ds Xét hằng số cân bằng của phản ứng tổng hợp ammonia `N2(g) + 3H2(g) <=> 2NH3(g)` (tỏa nhiệt).
+ Khi tăng nhiệt độ, $K_C$ giảm. > Cân bằng chuyển dịch theo chiều nghịch.
- Khi thêm `N2`, $K_C$ tăng. > $K_C$ chỉ phụ thuộc nhiệt độ.
- Dùng xúc tác Fe thì $K_C$ tăng. > Xúc tác không làm đổi $K_C$.
+ Khi tăng áp suất ở nhiệt độ không đổi, $K_C$ không đổi. > Cân bằng chuyển dịch nhưng $K_C$ giữ nguyên.
?ds Cho các dung dịch: (1) `Na2CO3`; (2) `NH4Cl`; (3) `KNO3`; (4) `H2SO4`.
+ Dung dịch (1) làm phenolphthalein hóa hồng. > Môi trường base.
+ Dung dịch (2) có pH nhỏ hơn 7. > `NH4^+ + H2O <=> NH3 + H3O^+`.
- Dung dịch (3) làm quỳ tím hóa xanh. > Môi trường trung tính.
- Trộn (1) với (4) không có hiện tượng gì. > Có khí `CO2` thoát ra.
?tl Cho phản ứng `2SO2(g) + O2(g) <=> 2SO3(g)` có $\Delta_rH^o_{298} \lt 0$. Cân bằng chuyển dịch thế nào khi: (a) tăng nhiệt độ; (b) tăng áp suất; (c) thêm `O2`; (d) lấy bớt `SO3`?
> a) Chiều nghịch (thu nhiệt).<br>b) Chiều thuận (giảm số mol khí).<br>c) Chiều thuận.<br>d) Chiều thuận.
?tl Tính pH của các dung dịch ở 25 °C: (a) HCl 0,001 M; (b) KOH 0,1 M; (c) 500 mL dung dịch chứa 0,2 g NaOH.
> a) pH = 3.<br>b) `[OH^-]` = 0,1 M nên pH = 13.<br>c) n = 0,005 mol; `[OH^-]` = 0,01 M; pH = 12.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Ở nhiệt độ T, phản ứng `CO(g) + 2H2(g) <=> CH3OH(g)` có `[CO]` = 0,1 M; `[H2]` = 0,2 M; `[CH3OH]` = 0,02 M. $K_C$ bằng
= 5
- 1
- 0,2
- 10
> 0,02 : (0,1 · 0,2²) = 0,02 : 0,004 = 5.
? Cân bằng `CO(g) + 2H2(g) <=> CH3OH(g)`, $\Delta_rH^o_{298} = -90{,}7$ kJ. Để tăng hiệu suất tạo methanol cần
= tăng áp suất, giảm nhiệt độ
- tăng áp suất, tăng nhiệt độ
- giảm áp suất, giảm nhiệt độ
- giảm áp suất, tăng nhiệt độ
> Chiều thuận giảm số mol khí và tỏa nhiệt.
? Trộn V mL dung dịch HCl 0,02 M với V mL dung dịch NaOH 0,04 M. pH của dung dịch thu được (25 °C) là
= 12
- 2
- 13
- 7
> `[OH^-]` dư = (0,04 − 0,02) : 2 = 0,01 (M).
? Dung dịch X chứa `K^+` 0,2 mol; `Ca^2+` 0,1 mol; `NO3^-` 0,3 mol; `Cl^-` x mol. Giá trị của x là
= 0,1
- 0,2
- 0,3
- 0,05
> 0,2 + 0,2 = 0,3 + x.
? Chuẩn độ 20 mL dung dịch `CH3COOH` cần 16 mL dung dịch NaOH 0,1 M. Nồng độ `CH3COOH` là
= 0,08 M
- 0,125 M
- 0,1 M
- 0,8 M
> 16 · 0,1 : 20 = 0,08 (M).
? Cho 0,1 mol `N2O4` vào bình 1 L, khi cân bằng `N2O4(g) <=> 2NO2(g)` có 0,04 mol `NO2`. Giá trị $K_C$ là
= 0,02
- 0,5
- 0,016
- 0,2
> `[N2O4]` = 0,1 − 0,02 = 0,08; $K_C$ = 0,0016 : 0,08 = 0,02.
? Cho cân bằng `Fe2O3(s) + 3CO(g) <=> 2Fe(s) + 3CO2(g)`. Khi tăng áp suất chung của hệ, cân bằng
= không chuyển dịch
- chuyển dịch theo chiều thuận
- chuyển dịch theo chiều nghịch
- chuyển dịch theo chiều tạo thêm Fe
> Chỉ tính số mol khí: hai vế đều có 3 mol khí.
? Dung dịch HCl và dung dịch `CH3COOH` có cùng nồng độ mol, pH lần lượt là x và y. Ta có
= x nhỏ hơn y
- x lớn hơn y
- x bằng y
- x = 2y
> HCl phân li hoàn toàn nên `[H^+]` lớn hơn, pH nhỏ hơn.
? Biết ở nhiệt độ T: `A(g) + B(g) <=> 2C(g)` có $K_C = 9$. Trộn 1 mol A với 1 mol B trong bình 1 L. Số mol C khi cân bằng là
= 1,2 mol
- 0,6 mol
- 0,75 mol
- 1,5 mol
> 2x : (1 − x) = 3 nên x = 0,6; n(C) = 1,2 mol.
? Cho các ion: `HSO3^-`, `HCO3^-`, `HS^-`, `CO3^2-`, `H2PO4^-`. Số ion lưỡng tính là
= 4
- 3
- 5
- 2
> Trừ `CO3^2-` (chỉ là base), các ion còn lại đều vừa cho vừa nhận proton.
? Độ tan của `CO2` trong nước giảm khi
= tăng nhiệt độ
- tăng áp suất `CO2`
- thêm NaOH vào nước
- làm lạnh nước
> Quá trình hòa tan `CO2` tỏa nhiệt nên tăng nhiệt độ làm khí thoát ra.
? Trộn 100 mL dung dịch `BaCl2` 0,1 M với 100 mL dung dịch `Na2SO4` 0,2 M. Nồng độ ion `Na^+` sau khi trộn là
= 0,2 M
- 0,4 M
- 0,1 M
- 0,05 M
> n(`Na^+`) = 0,1 · 0,2 · 2 = 0,04 (mol), trong 0,2 L.
?ds Cho 1 mol `H2` và 1 mol `I2` vào bình kín 5 L, ở nhiệt độ T có cân bằng `H2(g) + I2(g) <=> 2HI(g)` với $K_C = 36$.
+ Số mol HI khi cân bằng là 1,5 mol. > 2x : (1 − x) = 6 nên x = 0,75.
- Hiệu suất phản ứng là 60%. > x : 1 = 75%.
+ Nồng độ `H2` khi cân bằng là 0,05 M. > 0,25 : 5 = 0,05 (M).
- Nếu dùng bình 10 L thì số mol HI thay đổi. > Số mol khí hai vế bằng nhau nên thể tích triệt tiêu, số mol HI không đổi.
?ds Trộn 50 mL dung dịch HCl 0,2 M với 150 mL dung dịch NaOH có pH = 13.
+ Nồng độ dung dịch NaOH là 0,1 M. > pH = 13 thì `[OH^-]` = 0,1 M.
+ Sau phản ứng, NaOH dư 0,005 mol. > 0,015 − 0,01 = 0,005 (mol).
- pH của dung dịch thu được bằng 11. > `[OH^-]` = 0,005 : 0,2 = 0,025 (M); pH ≈ 12,4.
- Khối lượng NaCl thu được là 0,8775 g. > 0,01 · 58,5 = 0,585 (g).
?so Ở nhiệt độ T, phản ứng `2HI(g) <=> H2(g) + I2(g)` có $K_C = 0{,}04$. Nếu `[HI]` = 0,5 M và `[H2]` = `[I2]` khi cân bằng thì `[H2]` bằng bao nhiêu mol/L? | 0.1 | mol/L
> `[H2]`² = 0,04 · 0,25 = 0,01 nên `[H2]` = 0,1 (M).
?so Cần thêm bao nhiêu mL nước vào 10 mL dung dịch HCl có pH = 1 để được dung dịch có pH = 2? | 90 | mL
> Pha loãng 10 lần: thể tích sau là 100 mL, thêm 100 − 10 = 90 (mL).
?so Nung 10 mol hỗn hợp `N2` và `H2` (tỉ lệ 1 : 3) đến cân bằng thu được 8 mol khí. Hiệu suất tổng hợp `NH3` là bao nhiêu phần trăm? | 40 | %
> n(`N2`) = 2,5 mol; số mol giảm 2 mol ứng với 1 mol `N2` phản ứng; H = 1 : 2,5 = 40%.
?so Dung dịch chứa 0,05 mol `H2SO4` trong 1 L (phân li hoàn toàn) có pH bằng bao nhiêu? | 1 |
> `[H^+]` = 0,1 M nên pH = 1.
?tl Một dung dịch NaOH được pha từ 2 g NaOH vào đủ 500 mL. (a) Tính pH. (b) Cần bao nhiêu mL dung dịch HCl 0,2 M để trung hòa 100 mL dung dịch này?
> a) n = 0,05 mol; C = 0,1 M; pH = 13.<br>b) n(NaOH) = 0,01 mol = n(HCl); V = 0,01 : 0,2 = 0,05 (L) = 50 (mL).
?tl Giải thích vì sao trong y học, người bị tăng tiết acid dạ dày có thể dùng thuốc chứa `NaHCO3` hoặc `Al(OH)3`. Viết phương trình hóa học.
> Các chất này có tính base, trung hòa bớt HCl trong dịch vị làm tăng pH, giảm đau.<br>`NaHCO3 + HCl -> NaCl + CO2↑ + H2O`<br>`Al(OH)3 + 3HCl -> AlCl3 + 3H2O`
# nc | Bài tập vận dụng | Nâng cao | 35
? Trộn 250 mL dung dịch gồm HCl 0,08 M và `H2SO4` 0,01 M với 250 mL dung dịch `Ba(OH)2` a M, thu được 500 mL dung dịch có pH = 12. Giá trị a là
= 0,06
- 0,03
- 0,05
- 0,12
> n(`H^+`) = 0,25 · 0,1 = 0,025; `OH^-` dư 0,005; n(`OH^-`) = 0,03 nên n(`Ba(OH)2`) = 0,015; a = 0,06.
? Phản ứng (1) `N2(g) + 3H2(g) <=> 2NH3(g)` có hằng số cân bằng bằng 4. Ở cùng nhiệt độ, hằng số cân bằng của phản ứng (2) `2NH3(g) <=> N2(g) + 3H2(g)` là
= 0,25
- 4
- −4
- 0,5
> Biểu thức của (2) là nghịch đảo biểu thức của (1): 1 : 4 = 0,25.
? Dung dịch acid yếu HX có nồng độ 0,1 M và pH = 3. Phần trăm số phân tử HX phân li thành ion là
= 1%
- 10%
- 3%
- 0,1%
> `[H^+]` = 10⁻³ M; 10⁻³ : 0,1 = 0,01 = 1%.
? Nếu tổng hợp `NH3` từ 1 mol `N2` và 3 mol `H2`, hỗn hợp cân bằng có 20% `NH3` về số mol. Hiệu suất phản ứng là
= 33,3%
- 20,0%
- 25,0%
- 40,0%
> 2x : (4 − 2x) = 0,2 nên 2,4x = 0,8; x = 1/3.
?ds Một mẫu nước thải 10 m³ có pH = 2 (chỉ chứa HCl). Người ta dùng vôi tôi `Ca(OH)2` để trung hòa đến pH = 7.
+ Số mol `H^+` trong nước thải là 100 mol. > 10 000 L · 0,01 = 100 (mol).
+ Khối lượng `Ca(OH)2` cần dùng là 3,7 kg. > 50 mol · 74 = 3 700 (g).
- Có thể thay bằng 50 mol NaOH. > Cần 100 mol NaOH.
- Khi pha loãng mẫu nước thải này 1 000 lần bằng nước cất thì pH tăng lên 7. > 10⁻² : 1 000 = 10⁻⁵ M, pH khoảng 5.
?so Nung `NH3` trong bình kín 1 L: `2NH3(g) <=> N2(g) + 3H2(g)`. Ban đầu có 1 mol `NH3`, khi cân bằng có 0,6 mol `H2`. Tính $K_C$ (làm tròn đến hàng phần trăm). | 0.12 |
> n(`N2`) = 0,2; n(`NH3`) = 1 − 0,4 = 0,6. $K_C$ = 0,2 · 0,6³ : 0,6² = 0,2 · 0,6 = 0,12.
?so Trộn 40 mL dung dịch HCl 0,5 M với 60 mL dung dịch NaOH 0,5 M được dung dịch X. Nồng độ `OH^-` trong X là bao nhiêu mol/L? | 0.1 | mol/L
> Dư: 0,03 − 0,02 = 0,01 (mol); 0,01 : 0,1 = 0,1 (M).
?tl Ở 700 °C, phản ứng `CO(g) + H2O(g) <=> CO2(g) + H2(g)` có $K_C = 8{,}3$. Cho 1 mol CO và 1 mol `H2O` vào bình kín 10 L. Tính nồng độ các chất ở trạng thái cân bằng.
> Nồng độ đầu của CO và `H2O` đều bằng 0,1 M. Gọi nồng độ CO phản ứng là x.<br>$\dfrac{x^2}{(0{,}1-x)^2}=8{,}3$ nên $\dfrac{x}{0{,}1-x}\approx 2{,}88$, x ≈ 0,0742.<br>`[CO2]` = `[H2]` ≈ 0,0742 M; `[CO]` = `[H2O]` ≈ 0,0258 M.
?tl Đề xuất cách dùng bắp cải tím (chất chỉ thị tự nhiên) để nhận biết nước chanh, nước xà phòng, nước muối.
> Thái nhỏ bắp cải tím, ngâm với nước nóng, lọc lấy nước màu tím.<br>Nhỏ nước bắp cải vào từng mẫu: nước chanh (acid) chuyển sang màu đỏ, hồng; nước xà phòng (base) chuyển sang màu xanh lam, xanh lục; nước muối (trung tính) giữ màu tím.
""")
