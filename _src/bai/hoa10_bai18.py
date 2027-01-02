from h10 import bai
B = bai(18, "Ôn tập chương 5", "🌋", """
🗂️ | Hệ thống kiến thức | Tỏa nhiệt, thu nhiệt, ý nghĩa của ΔH
🧮 | Hai cách tính ΔH | Theo enthalpy tạo thành và năng lượng liên kết
🍳 | Năng lượng trong đời sống | Nhiên liệu, thực phẩm, túi chườm
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Bảng so sánh
: a) Phản ứng tỏa nhiệt: ΔH [[âm|dương|bằng 0]], enthalpy của sản phẩm [[thấp hơn|cao hơn]] chất đầu.
: b) Phản ứng thu nhiệt: ΔH [[dương|âm|bằng 0]], enthalpy của sản phẩm [[cao hơn|thấp hơn]] chất đầu.
: c) Điều kiện chuẩn: [[1 bar|1 atm]], nồng độ chất tan [[1 mol/L|0,1 mol/L]], nhiệt độ thường chọn [[298 K|273 K]].
@ Hoạt động 2. Chọn công thức
: a) Khi biết enthalpy tạo thành chuẩn của các chất: ΔH = tổng của [[sản phẩm|chất đầu]] − tổng của [[chất đầu|sản phẩm]].
: b) Khi biết năng lượng liên kết (các chất ở thể khí): ΔH = tổng của [[chất đầu|sản phẩm]] − tổng của [[sản phẩm|chất đầu]].
: c) Nếu viết phương trình theo chiều ngược lại thì ΔH [[đổi dấu|giữ nguyên|gấp đôi]].
: d) Nếu nhân các hệ số với 2 thì ΔH [[gấp đôi|đổi dấu|giữ nguyên]].
! luôn kiểm tra: đã nhân hệ số chưa, trạng thái các chất có khớp với bảng số liệu không.
@ Hoạt động 3. Đọc giản đồ
{{enthalpy("2NO₂(g)", "N₂O₄(g)", True, "−57,2 kJ")}}
: a) Phản ứng `2NO2(g) -> N2O4(g)` là phản ứng [[tỏa nhiệt|thu nhiệt]].
: b) `N2O4` có enthalpy [[thấp hơn|cao hơn]] so với 2 mol `NO2` nên bền hơn về mặt năng lượng.
: c) Để 1 mol `N2O4` phân hủy thành `NO2` cần [[thu vào 57,2 kJ|tỏa ra 57,2 kJ|thu vào 28,6 kJ]].
@@ II. Luyện tập
@ Bài 1. Tính nhanh
Cho %fH (kJ/mol): NO(g) +90,3; `NO2(g)` +33,2. Xét phản ứng `2NO(g) + O2(g) -> 2NO2(g)`.
: a) Tổng enthalpy tạo thành của sản phẩm là [[66,4|33,2|180,6]] kJ.
: b) Tổng enthalpy tạo thành của chất đầu là [[180,6|90,3|66,4]] kJ.
: c) ΔH của phản ứng là [[−114,2|+114,2|−57,1]] kJ, phản ứng [[tỏa nhiệt|thu nhiệt]].
@w Bài 2. So sánh hai cách tính
Tính ΔH của phản ứng `H2(g) + F2(g) -> 2HF(g)` bằng hai cách. Cho %fH của HF(g) là −273,3 kJ/mol; năng lượng liên kết (kJ/mol): H–H 436; F–F 159; H–F 565. Nhận xét kết quả.
> Cách 1: ΔH = 2 · (−273,3) − 0 − 0 = −546,6 (kJ).<br>Cách 2: ΔH = 436 + 159 − 2 · 565 = −535 (kJ).<br>Hai kết quả gần nhau, lệch ít vì năng lượng liên kết trong bảng là giá trị trung bình, lấy gần đúng.
@@ III. Vận dụng
@w Bài 3. Bữa sáng và năng lượng
Một cốc sữa có đường chứa 10,8 g glucose. Oxi hóa 1 mol glucose tỏa 2 803 kJ. Một học sinh đi bộ tiêu hao 14 kJ mỗi phút. Năng lượng từ lượng glucose này đủ để đi bộ bao nhiêu phút?
> n(glucose) = 10,8 : 180 = 0,06 mol.<br>Q = 0,06 · 2 803 ≈ 168,2 (kJ).<br>Thời gian: 168,2 : 14 ≈ 12 (phút).
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Phản ứng nào sau đây là phản ứng thu nhiệt?
= `CaCO3(s) -> CaO(s) + CO2(g)`, ΔH = +178,3 kJ
- `C(s) + O2(g) -> CO2(g)`, ΔH = −393,5 kJ
- `H2(g) + F2(g) -> 2HF(g)`, ΔH = −546,6 kJ
- `NaOH(aq) + HCl(aq) -> NaCl(aq) + H2O(l)`, ΔH = −57,9 kJ
> Phản ứng thu nhiệt có ΔH dương.
? Dấu hiệu cho thấy một phản ứng trong cốc thủy tinh là tỏa nhiệt là
= chạm vào thành cốc thấy nóng lên
- chạm vào thành cốc thấy lạnh đi
- dung dịch đổi màu
- có chất kết tủa xuất hiện
> Nhiệt tỏa ra làm dung dịch và cốc nóng lên.
? Enthalpy tạo thành chuẩn của `N2(g)` bằng
= 0 kJ/mol
- 945 kJ/mol
- −945 kJ/mol
- 28 kJ/mol
> `N2(g)` là đơn chất bền vững ở điều kiện chuẩn.
? Phản ứng nào sau đây có biến thiên enthalpy bằng enthalpy tạo thành chuẩn của `NH3(g)`?
= `1/2 N2(g) + 3/2 H2(g) -> NH3(g)`
- `N2(g) + 3H2(g) -> 2NH3(g)`
- `N(g) + 3H(g) -> NH3(g)`
- `NH4Cl(s) -> NH3(g) + HCl(g)`
> Tạo 1 mol `NH3` từ các đơn chất bền vững.
? Cho %rH của phản ứng `2Na(s) + Cl2(g) -> 2NaCl(s)` là −822,4 kJ. Enthalpy tạo thành chuẩn của NaCl(s) là
= −411,2 kJ/mol
- −822,4 kJ/mol
- +411,2 kJ/mol
- −1 644,8 kJ/mol
> Phương trình tạo 2 mol NaCl nên chia đôi.
? Để phá vỡ 1 mol liên kết Cl–Cl cần 243 kJ. Khi 2 mol nguyên tử Cl kết hợp thành 1 mol `Cl2` thì
= tỏa ra 243 kJ
- thu vào 243 kJ
- tỏa ra 486 kJ
- thu vào 121,5 kJ
> Hình thành liên kết giải phóng đúng năng lượng đã dùng để phá vỡ liên kết đó.
? Đồ thị enthalpy của phản ứng tỏa nhiệt có đặc điểm
= mức năng lượng của sản phẩm nằm thấp hơn chất đầu
- mức năng lượng của sản phẩm nằm cao hơn chất đầu
- hai mức năng lượng bằng nhau
- mức năng lượng chất đầu luôn bằng 0
> Hệ mất năng lượng nên enthalpy giảm.
? Trong các quá trình: nước đá tan chảy, đốt nến, nung vôi, tôi vôi, số quá trình thu nhiệt là
= 2
- 1
- 3
- 4
> Nước đá tan chảy và nung vôi thu nhiệt.
? Cho `2C2H2(g) + 5O2(g) -> 4CO2(g) + 2H2O(l)`, %rH = −2 600 kJ. Đốt 1 mol `C2H2` tỏa ra
= 1 300 kJ
- 2 600 kJ
- 5 200 kJ
- 520 kJ
> Phương trình ứng với 2 mol `C2H2`.
? Chất nào sau đây có enthalpy tạo thành chuẩn khác 0?
= `O3(g)`
- `O2(g)`
- `H2(g)`
- Fe(s)
> `O3` không phải dạng bền vững nhất của oxygen.
? Giá trị ΔH của phản ứng `H2O(l) -> H2(g) + 1/2 O2(g)` là bao nhiêu, biết %fH của `H2O(l)` là −285,8 kJ/mol?
= +285,8 kJ
- −285,8 kJ
- +571,6 kJ
- −571,6 kJ
> Phản ứng ngược với phản ứng tạo thành nên đổi dấu.
? Trong phân tử `H2O` có số liên kết O–H là
= 2
- 1
- 3
- 4
> Cấu tạo H–O–H.
?ds Cho phản ứng `N2(g) + 3H2(g) -> 2NH3(g)`, ΔH = −91,8 kJ.
+ Tạo ra 2 mol `NH3` thì tỏa 91,8 kJ. > Theo đúng hệ số phương trình.
- Enthalpy tạo thành của `NH3(g)` là −91,8 kJ/mol. > Chia đôi: −45,9 kJ/mol.
+ Phản ứng phân hủy 1 mol `NH3(g)` thành đơn chất thu vào 45,9 kJ. > Đổi dấu của −45,9 kJ.
- Tổng năng lượng liên kết của chất đầu lớn hơn của sản phẩm. > ΔH âm nên tổng của sản phẩm lớn hơn.
?ds Xét quá trình hòa tan các chất vào nước trong cốc xốp: thí nghiệm (1) hòa tan KCl, nhiệt độ giảm từ 25 °C xuống 21 °C; thí nghiệm (2) hòa tan `CaCl2` khan, nhiệt độ tăng từ 25 °C lên 38 °C.
+ Hòa tan KCl là quá trình thu nhiệt. > Nhiệt độ dung dịch giảm.
+ Hòa tan `CaCl2` khan có ΔH âm. > Nhiệt độ tăng nên tỏa nhiệt.
- Có thể dùng `CaCl2` khan để làm túi chườm lạnh. > Chất này tỏa nhiệt, dùng cho túi chườm nóng.
- Cốc xốp được dùng vì dẫn nhiệt tốt. > Cốc xốp cách nhiệt tốt, hạn chế trao đổi nhiệt với môi trường.
?tl Phát biểu ý nghĩa của phương trình nhiệt hóa học: `C2H4(g) + 3O2(g) -> 2CO2(g) + 2H2O(l)`, %rH = −1 411 kJ.
> Ở điều kiện chuẩn, đốt cháy hoàn toàn 1 mol khí `C2H4` bằng 3 mol khí `O2`, tạo ra 2 mol khí `CO2` và 2 mol nước lỏng thì tỏa ra 1 411 kJ nhiệt.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Cho %fH (kJ/mol): `C2H5OH(l)` −277,6; `CO2(g)` −393,5; `H2O(l)` −285,8. %rH của phản ứng đốt cháy hoàn toàn 1 mol ethanol là
= −1 366,8 kJ
- −401,7 kJ
- −1 922,0 kJ
- +1 366,8 kJ
> 2 · (−393,5) + 3 · (−285,8) − (−277,6) = −787,0 − 857,4 + 277,6 = −1 366,8 (kJ).
? Cho năng lượng liên kết (kJ/mol): N≡N 945; O=O 498; N=O (trong NO) 631. ΔH của phản ứng `N2(g) + O2(g) -> 2NO(g)` là
= +181 kJ
- −181 kJ
- +812 kJ
- −812 kJ
> 945 + 498 − 2 · 631 = +181 (kJ).
? Cho: `S(s) + O2(g) -> SO2(g)`, ΔH₁ = −296,8 kJ; `2SO2(g) + O2(g) -> 2SO3(g)`, ΔH₂ = −197,8 kJ. ΔH của `S(s) + 3/2 O2(g) -> SO3(g)` là
= −395,7 kJ
- −494,6 kJ
- −197,9 kJ
- −98,9 kJ
> %fH của `SO2` là −296,8 kJ/mol. Gọi x là %fH của `SO3`: 2x − 2 · (−296,8) = −197,8 nên x = −395,7 (kJ/mol), cũng là ΔH của phản ứng cần tìm.
? Khi pha loãng 100 mL `H2SO4` đặc bằng nước thấy cốc đựng nóng lên rất mạnh. Cách pha an toàn là
= rót từ từ acid vào nước, khuấy đều
- rót nhanh nước vào acid
- rót từ từ nước vào acid, khuấy đều
- trộn đồng thời hai chất rồi đậy kín
> Quá trình tỏa nhiều nhiệt. Rót nước vào acid làm nước sôi đột ngột, bắn acid ra ngoài.
? Đốt cháy 4,958 L khí `H2` (đkc) tạo nước lỏng tỏa ra bao nhiêu nhiệt? Biết %fH của `H2O(l)` là −285,8 kJ/mol.
= 57,16 kJ
- 285,8 kJ
- 28,58 kJ
- 114,32 kJ
> n(`H2`) = 4,958 : 24,79 = 0,2 mol; Q = 0,2 · 285,8 = 57,16 (kJ).
? Nhiệt tỏa ra khi đốt 1 mol mỗi chất: `CH4` 890 kJ; `C2H6` 1 560 kJ; `C3H8` 2 220 kJ. Nhiệt tỏa ra tính cho 1 gam lớn nhất là của
= `CH4`
- `C2H6`
- `C3H8`
- ba chất bằng nhau
> `CH4`: 55,6; `C2H6`: 52,0; `C3H8`: 50,5 (kJ/g).
? Cho năng lượng liên kết (kJ/mol): C≡C 839; C–C 347; H–H 436; C–H 414. ΔH của phản ứng `C2H2(g) + 2H2(g) -> C2H6(g)` là
= −292 kJ
- +292 kJ
- −1 120 kJ
- −728 kJ
> Phá vỡ: 839 + 2 · 436 = 1 711. Tạo thành: 347 + 4 · 414 = 2 003. ΔH = 1 711 − 2 003 = −292 (kJ).
? Cho hai dạng của carbon: C(graphite) → C(kim cương), ΔH = +1,9 kJ. Phát biểu đúng là
= graphite bền hơn kim cương về mặt năng lượng
- kim cương bền hơn graphite về mặt năng lượng
- enthalpy tạo thành của kim cương bằng 0
- quá trình chuyển graphite thành kim cương tỏa nhiệt
> Kim cương có enthalpy cao hơn graphite 1,9 kJ/mol.
? Trộn 50 mL dung dịch HCl 1 M với 50 mL dung dịch NaOH 1 M. Biết phản ứng `H^+ + OH^- -> H2O` tỏa 56 kJ/mol, khối lượng dung dịch 100 g, nhiệt dung riêng 4,2 J/(g·K). Nhiệt độ dung dịch tăng khoảng
= 6,7 °C
- 13,3 °C
- 3,3 °C
- 0,7 °C
> n = 0,05 mol; Q = 0,05 · 56 000 = 2 800 J; Δt = 2 800 : (100 · 4,2) ≈ 6,7 (°C).
? Cho %fH (kJ/mol): `H2O2(l)` −187,8; `H2O(l)` −285,8. Khi 2 mol `H2O2(l)` phân hủy: `2H2O2(l) -> 2H2O(l) + O2(g)`, nhiệt
= tỏa ra 196,0 kJ
- thu vào 196,0 kJ
- tỏa ra 98,0 kJ
- tỏa ra 947,2 kJ
> 2 · (−285,8) − 2 · (−187,8) = −196,0 (kJ).
?ds Cho phản ứng `CO(g) + H2O(g) -> CO2(g) + H2(g)`. Biết %fH (kJ/mol): CO −110,5; `H2O(g)` −241,8; `CO2` −393,5.
+ %rH = −41,2 kJ. > −393,5 + 0 − (−110,5 − 241,8) = −41,2 (kJ).
+ Phản ứng tỏa nhiệt. > ΔH âm.
- Phản ứng nghịch `CO2(g) + H2(g) -> CO(g) + H2O(g)` tỏa 41,2 kJ. > Phản ứng nghịch thu vào 41,2 kJ.
- Cần dùng giá trị %fH của `H2O(l)` để tính. > Nước trong phương trình ở thể khí nên dùng giá trị của `H2O(g)`.
?ds Một bếp gas dùng khí `C4H10` (tỏa 2 878 kJ/mol khi cháy), mỗi ngày cần 7 195 kJ để nấu ăn, hiệu suất 50%.
+ Mỗi ngày gas phải tỏa ra 14 390 kJ. > 7 195 : 0,5 = 14 390 (kJ).
+ Mỗi ngày cần đốt 5 mol `C4H10`. > 14 390 : 2 878 = 5 (mol).
- Mỗi ngày dùng hết 145 g gas. > 5 · 58 = 290 (g).
- Bình chứa 11,6 kg gas dùng được 80 ngày. > 11 600 : 290 = 40 (ngày).
?so Cho %fH (kJ/mol): `Fe2O3(s)` −825,5; CO(g) −110,5; `CO2(g)` −393,5. Tính %rH (kJ) của phản ứng `Fe2O3(s) + 3CO(g) -> 2Fe(s) + 3CO2(g)`. | -23.5 | kJ
> 3 · (−393,5) − (−825,5) − 3 · (−110,5) = −1 180,5 + 825,5 + 331,5 = −23,5 (kJ).
?so Cho năng lượng liên kết (kJ/mol): H–H 436; Cl–Cl 243; H–Cl 432. Tính nhiệt lượng (kJ) tỏa ra khi tạo thành 0,5 mol HCl từ `H2` và `Cl2`. | 46.25 | kJ
> `H2 + Cl2 -> 2HCl` có ΔH = 436 + 243 − 864 = −185 kJ cho 2 mol HCl; 0,5 mol tỏa 185 : 4 = 46,25 (kJ).
?so Để nung chảy quặng cần 3 935 kJ nhiệt. Cần đốt cháy hoàn toàn bao nhiêu gam carbon (`C + O2 -> CO2` tỏa 393,5 kJ), nếu toàn bộ nhiệt được sử dụng? | 120 | g
> n(C) = 3 935 : 393,5 = 10 mol; m = 10 · 12 = 120 (g).
?so Hòa tan 8 g `NH4NO3` (M = 80 g/mol) vào nước thu vào 2,57 kJ. Tính ΔH (kJ/mol) của quá trình hòa tan. | 25.7 | kJ/mol
> n = 0,1 mol; thu nhiệt nên ΔH = +2,57 : 0,1 = 25,7 (kJ/mol).
?tl Cho %fH (kJ/mol): `NH3(g)` −45,9; NO(g) +90,3; `H2O(g)` −241,8. Tính %rH của phản ứng `4NH3(g) + 5O2(g) -> 4NO(g) + 6H2O(g)`. Phản ứng tỏa hay thu nhiệt?
> %rH = 4 · 90,3 + 6 · (−241,8) − 4 · (−45,9) = 361,2 − 1 450,8 + 183,6 = −906,0 (kJ).<br>Phản ứng tỏa nhiệt mạnh.
?tl Một học sinh muốn xác định nhiệt tỏa ra của phản ứng giữa Mg và dung dịch HCl bằng cốc xốp và nhiệt kế. Nêu các bước tiến hành và các đại lượng cần đo.
> Đong một thể tích xác định dung dịch HCl dư vào cốc xốp, đo nhiệt độ ban đầu t₁.<br>Cân m gam Mg, cho vào cốc, đậy nắp, khuấy nhẹ, theo dõi và ghi nhiệt độ cao nhất t₂.<br>Tính Q = m(dd) · c · (t₂ − t₁), số mol Mg phản ứng, rồi ΔH = −Q : n(Mg).<br>Cần đo: thể tích (khối lượng) dung dịch, khối lượng Mg, nhiệt độ t₁, t₂.
# nc | Bài tập vận dụng | Nâng cao | 40
? Cho năng lượng liên kết (kJ/mol): C–H 414; C–C 347; O=O 498; C=O 799; O–H 464. ΔH của phản ứng `C3H8(g) + 5O2(g) -> 3CO2(g) + 4H2O(g)` tính được là
= −2 010 kJ
- −2 220 kJ
- +2 010 kJ
- −1 212 kJ
> Phá vỡ: 2 · 347 + 8 · 414 + 5 · 498 = 6 496. Tạo thành: 6 · 799 + 8 · 464 = 8 506. ΔH = 6 496 − 8 506 = −2 010 (kJ).
? Cho %rH của phản ứng `2Al(s) + 3/2 O2(g) -> Al2O3(s)` là −1 676,0 kJ và `Mg(s) + 1/2 O2(g) -> MgO(s)` là −601,6 kJ. ΔH của phản ứng `3Mg(s) + Al2O3(s) -> 3MgO(s) + 2Al(s)` là
= −128,8 kJ
- +1 074,4 kJ
- −1 074,4 kJ
- +128,8 kJ
> Hai giá trị đã cho là %fH của `Al2O3` và MgO. ΔH = 3 · (−601,6) − (−1 676,0) = −128,8 (kJ).
? Để giữ ấm một căn phòng cần 17 800 kJ mỗi giờ. Nếu dùng khí thiên nhiên (coi là `CH4`, tỏa 890 kJ/mol) với hiệu suất 80% thì thể tích khí (đkc) cần mỗi giờ là
= khoảng 619,8 L
- khoảng 495,8 L
- khoảng 396,6 L
- khoảng 309,9 L
> n = 17 800 : 0,8 : 890 = 25 mol; V = 25 · 24,79 = 619,75 (L).
?ds Đốt cháy hoàn toàn 12 g hỗn hợp X gồm `CH4` và `C2H6` (tỉ lệ mol 1 : 1,5 tức có a mol `CH4` và 1,5a mol `C2H6`). Nhiệt tỏa ra: `CH4` 890 kJ/mol; `C2H6` 1 560 kJ/mol.
- Giá trị của a là 0,1. > 16a + 30 · 1,5a = 61a = 12 nên a ≈ 0,197.
+ Khối lượng `C2H6` lớn hơn khối lượng `CH4`. > 45a lớn hơn 16a.
+ Nhiệt tỏa ra khoảng 635 kJ. > a(890 + 1,5 · 1 560) = 0,1967 · 3 230 ≈ 635 (kJ).
- Nếu thay X bằng 12 g `CH4` thì nhiệt tỏa ra ít hơn. > 12 g `CH4` là 0,75 mol, tỏa 667,5 kJ, nhiều hơn.
?so Một mẫu than chứa 90% khối lượng carbon, phần còn lại không cháy. Đốt cháy hoàn toàn 1 kg than này (chỉ tạo `CO2`, tỏa 393,5 kJ/mol C) có thể làm nóng bao nhiêu kg nước từ 25 °C lên 100 °C? Biết nhiệt dung riêng của nước 4,2 kJ/(kg·K), hiệu suất 40% (làm tròn đến hàng phần mười). | 37.5 | kg
> n(C) = 900 : 12 = 75 mol; Q có ích = 75 · 393,5 · 0,4 = 11 805 kJ; m = 11 805 : (4,2 · 75) ≈ 37,5 (kg).
?so Cho %fH (kJ/mol): `C6H12O6(s)` −1 273,3; `CO2(g)` −393,5; `H2O(l)` −285,8. Tính nhiệt (kJ) tỏa ra khi oxi hóa hoàn toàn 18 g glucose (làm tròn đến hàng phần mười). | 280.3 | kJ
> 1 mol: 6 · (−393,5) + 6 · (−285,8) + 1 273,3 = −2 802,5 kJ; 0,1 mol tỏa 280,25 ≈ 280,3 (kJ).
?tl Hỗn hợp nhiệt nhôm gồm 54 g Al và 160 g `Fe2O3` phản ứng hoàn toàn: `2Al + Fe2O3 -> Al2O3 + 2Fe`, %rH = −850,5 kJ. Nếu 30% nhiệt tỏa ra dùng để làm nóng chảy sắt, biết cần khoảng 1,1 kJ để đun nóng và làm chảy 1 g sắt từ nhiệt độ phòng, thì nóng chảy được bao nhiêu gam sắt?
> n(Al) = 2 mol, n(`Fe2O3`) = 1 mol: vừa đủ, tỏa 850,5 kJ.<br>Nhiệt dùng cho sắt: 850,5 · 30% ≈ 255,2 kJ.<br>m(Fe) ≈ 255,2 : 1,1 ≈ 232 (g).
?tl Hydrogen được xem là nhiên liệu của tương lai. Biết đốt 1 g `H2` tỏa khoảng 142 kJ, 1 g xăng tỏa khoảng 46 kJ. Nêu hai ưu điểm và hai khó khăn khi dùng hydrogen làm nhiên liệu cho ô tô.
> Ưu điểm: (1) nhiệt tỏa ra trên 1 gam gấp khoảng 3 lần xăng; (2) sản phẩm cháy là nước, không thải `CO2`.<br>Khó khăn: (1) `H2` rất nhẹ, thể tích lớn nên phải nén ở áp suất cao hoặc hóa lỏng, khó lưu trữ; (2) dễ cháy nổ khi rò rỉ, chi phí sản xuất và xây trạm nạp còn cao.
""")
