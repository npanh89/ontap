from thpt import bai
B = bai("hoa12", 30, "Ôn tập chương 8", "🌈", """
🗺️ | Hệ thống kiến thức | Kim loại chuyển tiếp và phức chất
🧪 | Luyện tập | Cấu hình electron, chuẩn độ, điện tích phức chất
🎨 | Vận dụng | Màu sắc, nhận biết ion, ứng dụng
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Kim loại chuyển tiếp dãy thứ nhất
: a) Gồm các nguyên tố từ Sc (Z = 21) đến [[Cu (Z = 29)|Ca (Z = 20)|Kr (Z = 36)]], đều là nguyên tố [[d|s|p]].
: b) Khi tạo ion, electron ở phân lớp [[4s|3d]] được nhường trước.
: c) Chúng có [[nhiều|chỉ một]] số oxi hóa, ion trong dung dịch thường [[có màu|không màu]].
@ Hoạt động 2. Nhận biết ion bằng dung dịch NaOH
% Kết tủa xanh lam | Kết tủa nâu đỏ | Kết tủa trắng xanh
* `Cu^2+` :: Kết tủa xanh lam
* `Fe^3+` :: Kết tủa nâu đỏ
* `Fe^2+` :: Kết tủa trắng xanh
@ Hoạt động 3. Phức chất
: a) Phức chất gồm nguyên tử trung tâm và [[phối tử|ion đối|cầu muối]].
: b) Liên kết trong phức chất là liên kết [[cho – nhận|ion|hydrogen]].
: c) Trong `[Cu(NH3)4(H2O)2]^2+` có [[2 loại|1 loại|4 loại]] phối tử, tổng cộng [[6|4|2]] phối tử.
! Điện tích phức chất = điện tích nguyên tử trung tâm + tổng điện tích các phối tử.
@ Hoạt động 4. Dấu hiệu tạo phức chất
% Kết tủa tan | Đổi màu
* AgCl và `NH3` dư :: Kết tủa tan
* `CuSO4` loãng và HCl đặc :: Đổi màu
* `Cu(OH)2` và `NH3` dư :: Kết tủa tan
@@ II. Luyện tập
@w Bài 1. Xác định kim loại
Ion `M^3+` có tổng số electron là 23. Viết cấu hình electron của `M^3+` và M, cho biết M là nguyên tố nào.
> Z(M) = 26, M là Fe. `Fe^3+`: [Ar]3d⁵; Fe: [Ar]3d⁶4s².
@w Bài 2. Chuẩn độ
Hòa tan 0,76 g mẫu chứa `FeSO4` trong `H2SO4` loãng. Chuẩn độ hết 9,0 mL dung dịch `KMnO4` 0,1 M. Tính phần trăm khối lượng `FeSO4` (M = 152).
> n(`FeSO4`) = 5·0,1·9 = 4,5 mmol, m = 0,684 g, chiếm 90%.
@@ III. Vận dụng
@w Bài 3. Màu sắc của đá quý và thủy tinh
Hồng ngọc có màu đỏ do lẫn ion `Cr^3+`; thủy tinh xanh lam có cobalt(II); chai thủy tinh xanh lục có iron(II). Vì sao các ion này tạo màu còn ion `Al^3+`, `Na^+` thì không?
> Các ion kim loại chuyển tiếp có phân lớp 3d chưa bão hòa nên hấp thụ một phần ánh sáng nhìn thấy, phần còn lại tạo màu. Màu còn phụ thuộc vào các nguyên tử xung quanh. Ion `Al^3+`, `Na^+` có lớp vỏ bền, không hấp thụ ánh sáng nhìn thấy nên không màu.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 25
? Nguyên tố nào thuộc dãy kim loại chuyển tiếp thứ nhất?
= Mn
- Ag
- Ca
- Al
> Mn (Z = 25). Ag ở dãy thứ hai.
? Cấu hình electron của ion `Cu^2+` là
= [Ar]3d⁹
- [Ar]3d¹⁰
- [Ar]3d⁷4s²
- [Ar]3d⁸4s¹
> Cu: [Ar]3d¹⁰4s¹ nhường electron 4s trước rồi đến 1 electron 3d.
? Kim loại chuyển tiếp dẫn điện tốt thứ hai (sau bạc) là
= Cu
- Fe
- Cr
- Ni
> Vì vậy Cu làm dây điện.
? Phối tử trong phức chất `[CuCl4]^2-` là
= `Cl^-`
- `Cu^2+`
- `Cl2`
- HCl
> Có 4 phối tử `Cl^-`.
? Số oxi hóa của Mn trong `KMnO4` là
= +7
- +5
- +4
- +2
> +1 + x + 4·(–2) = 0.
? Phức chất aqua của `Cr^3+` có công thức
= `[Cr(H2O)6]^3+`
- `[Cr(H2O)3]^3+`
- `[Cr(OH)6]^3+`
- `[Cr(H2O)6]^6+`
> Nước trung hòa điện nên điện tích là 3+.
? Dung dịch `FeCl3` có màu
= vàng nâu
- xanh lam
- hồng
- không màu
> Màu của ion `Fe^3+` trong dung dịch.
? Chất khử trong phản ứng chuẩn độ `FeSO4` bằng `KMnO4` là
= `FeSO4`
- `KMnO4`
- `H2SO4`
- `H2O`
> `Fe^2+` nhường 1 electron.
? Phức chất `[Ni(NH3)6]^2+` có dạng hình học
= bát diện
- tứ diện
- vuông phẳng
- đường thẳng
> Có 6 phối tử.
? Dung dịch nào hòa tan được `Cu(OH)2` tạo dung dịch xanh lam đậm?
= `NH3`
- NaCl
- NaOH loãng
- `Na2SO4`
> Do tạo phức chất.
? Thép không gỉ có chứa kim loại chuyển tiếp nào giúp chống gỉ?
= Cr
- Sc
- Cu
- V
> Cr tạo lớp oxide bảo vệ.
? Phức chất trong máu người có vai trò vận chuyển oxygen là
= hemoglobin
- chlorophyll
- vitamin B12
- cisplatin
> Nguyên tử trung tâm là `Fe^2+`.
?ds Xét nguyên tố Fe (Z = 26).
+ Thuộc chu kì 4, nhóm VIIIB. > Tổng số electron hóa trị là 8.
- Chỉ có số oxi hóa +2. > Còn có +3.
+ Ion `Fe^3+` có 5 electron độc thân. > 3d⁵.
- Dung dịch muối `Fe^2+` bền trong không khí. > Dễ bị oxi hóa thành `Fe^3+`.
?ds Xét phức chất `[Ag(NH3)2]^+`.
+ Nguyên tử trung tâm là `Ag^+`. > Số oxi hóa +1.
+ Có hai liên kết cho – nhận. > Hai phối tử `NH3`.
- Nguyên tử N nhận cặp electron. > N cho cặp electron.
+ Dùng trong thuốc thử Tollens. > Nhận biết aldehyde.
?tl Lập sơ đồ tóm tắt tính chất của kim loại chuyển tiếp dãy thứ nhất (cấu hình, tính chất vật lí, số oxi hóa, màu ion).
> Cấu hình [Ar]3dⁿ4s² (Cr, Cu có 4s¹). Tính chất vật lí: nhiệt độ nóng chảy cao, cứng (Cr cứng nhất), dẫn điện tốt (Cu). Số oxi hóa: nhiều, ví dụ Fe +2, +3; Mn +2, +4, +7. Màu ion: `Cu^2+` xanh, `Fe^2+` lục nhạt, `Fe^3+` vàng nâu, `Co^2+` hồng. Ion dễ tạo phức chất.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Tổng số electron độc thân của `Cr^3+` và `Mn^2+` là
= 8
- 7
- 5
- 10
> 3d³ có 3, 3d⁵ có 5.
? Cho NaOH dư vào dung dịch chứa `FeCl2`, `CuCl2`, lọc kết tủa, nung trong không khí đến khối lượng không đổi được
= `Fe2O3`, CuO
- FeO, CuO
- `Fe3O4`, Cu
- Fe, Cu
> `Fe(OH)2` bị oxi hóa thành `Fe(OH)3` rồi nung được `Fe2O3`.
? Công thức phức chất gồm `Ni^2+`, 4 phối tử `CN^-` là
= `[Ni(CN)4]^2-`
- `[Ni(CN)4]^2+`
- `[Ni(CN)4]`
- `[Ni(CN)4]^4-`
> 2 – 4 = –2.
? Phản ứng nào là phản ứng thế phối tử?
= `[Cu(H2O)6]^2+ + 4Cl^- -> [CuCl4]^2- + 6H2O`
- `Fe + Cu^2+ -> Fe^2+ + Cu`
- `Ag^+ + Cl^- -> AgCl`
- `4Fe(OH)2 + O2 + 2H2O -> 4Fe(OH)3`
> 6 phối tử `H2O` được thay bằng 4 phối tử `Cl^-`.
? Khi chuẩn độ, 25 mL dung dịch `FeSO4` làm mất màu 20 mL dung dịch `KMnO4` 0,02 M. Nồng độ `FeSO4` là
= 0,08 M
- 0,016 M
- 0,1 M
- 0,04 M
> 5·0,02·20/25 = 0,08 M.
? Hợp chất có công thức `CoCl3·5NH3` tác dụng với `AgNO3` dư theo tỉ lệ 1 mol tạo 2 mol AgCl. Công thức phức chất là
= `[CoCl(NH3)5]Cl2`
- `[Co(NH3)5]Cl3`
- `[CoCl2(NH3)5]Cl`
- `[CoCl3(NH3)3]·2NH3`
> Hai `Cl^-` ở cầu ngoại, một `Cl^-` là phối tử.
? Dãy ion đều tạo phức chất tan với `NH3` là
= `Ag^+`, `Cu^2+`, `Ni^2+`
- `Ag^+`, `Al^3+`, `Ba^2+`
- `Na^+`, `Cu^2+`, `Mg^2+`
- `Al^3+`, `Fe^3+`, `Zn^2+`
> `Al^3+`, `Fe^3+` tạo hydroxide không tan trong `NH3`.
? Ở người thiếu máu do thiếu sắt, bác sĩ thường kê thuốc chứa muối
= iron(II)
- copper(II)
- cobalt(III)
- chromium(III)
> Ví dụ iron(II) fumarate, iron(II) sulfate.
?ds Hòa tan 8 g `Fe2(SO4)3` (M = 400) và 3,04 g `FeSO4` (M = 152) vào nước có `H2SO4` thành 200 mL dung dịch.
+ Nồng độ `Fe^3+` là 0,2 M. > 2·0,02/0,2.
+ Nồng độ `Fe^2+` là 0,1 M. > 0,02/0,2.
- 20 mL dung dịch làm mất màu 10 mL dung dịch `KMnO4` 0,1 M. > 2 mmol `Fe^2+` cần 0,4 mmol, tức 4 mL.
+ Cho đinh sắt vào dung dịch, màu vàng nhạt dần. > `Fe + 2Fe^3+ -> 3Fe^2+`.
?ds Xét bốn phức chất `[CuCl4]^2-`, `[Zn(OH)4]^2-`, `[PtCl2(NH3)2]`, `[Co(NH3)6]^3+`.
+ Có hai phức chất mang điện âm. > `[CuCl4]^2-` và `[Zn(OH)4]^2-`.
- Cả bốn có cùng số phối tử. > `[Co(NH3)6]^3+` có 6.
+ `[PtCl2(NH3)2]` có hai loại phối tử. > `Cl^-` và `NH3`.
- Nguyên tử trung tâm đều có số oxi hóa +2. > Co là +3.
?so Cho 0,03 mol `FeSO4` tác dụng vừa đủ với `KMnO4` trong `H2SO4` loãng. Khối lượng `KMnO4` đã dùng là bao nhiêu gam? (`KMnO4` = 158, làm tròn đến hàng phần trăm) | 0.95 | g
> n(`KMnO4`) = 0,006 mol, m = 0,948 ≈ 0,95 g.
?so Nguyên tử khối trung bình của Fe là 56. Một phân tử hemoglobin chứa 4 ion `Fe^2+` và có M = 64 500. Phần trăm khối lượng của Fe là bao nhiêu? (làm tròn đến hàng phần trăm) | 0.35 | %
> 4·56/64 500 = 0,347% ≈ 0,35%.
?so Trong các ion `Sc^3+`, `Cu^2+`, `Zn^2+`, `Fe^3+`, `Ni^2+`, có bao nhiêu ion có màu trong dung dịch nước? | 3 |
> `Cu^2+`, `Fe^3+`, `Ni^2+`: 3 ion. `Sc^3+` (3d⁰), `Zn^2+` (3d¹⁰) không màu.
?tl Phân biệt bốn dung dịch `CuSO4`, `FeSO4`, `Fe2(SO4)3`, `ZnSO4` bằng dung dịch NaOH (nhỏ từ từ đến dư).
> `CuSO4`: kết tủa xanh lam không tan. `FeSO4`: kết tủa trắng xanh, chuyển dần nâu đỏ. `Fe2(SO4)3`: kết tủa nâu đỏ. `ZnSO4`: kết tủa trắng, tan trong NaOH dư tạo `[Zn(OH)4]^2-`.
# nc | Vận dụng, nâng cao | Nâng cao | 30
? Trong các ion `Ti^3+`, `Mn^2+`, `Cu^+`, `Fe^2+`, ion <b>không</b> có electron độc thân là
= `Cu^+`
- `Ti^3+`
- `Mn^2+`
- `Fe^2+`
> `Cu^+` có cấu hình 3d¹⁰.
? Hòa tan một đinh thép nặng 1,14 g trong `H2SO4` loãng dư, pha thành 100 mL. Chuẩn độ 10 mL hết 20 mL dung dịch `KMnO4` 0,02 M. Phần trăm Fe trong đinh gần nhất với (Fe = 56)
= 98,2%
- 95,0%
- 91,5%
- 99,9%
> n(`Fe^2+`) trong 10 mL = 2 mmol, trong 100 mL = 0,02 mol; m = 1,12 g; 1,12/1,14 = 98,2%.
? Cho dung dịch `NH3` dư vào dung dịch chứa `CuSO4` và `Fe2(SO4)3`, lọc. Nung chất rắn thu được
= `Fe2O3`
- CuO
- `Fe2O3` và CuO
- FeO
> `Cu(OH)2` tan trong `NH3` dư, chỉ còn `Fe(OH)3`.
?ds Một phức chất có thành phần khối lượng: 65,0% Pt; 23,7% Cl; 9,3% N; 2,0% H (Pt = 195, Cl = 35,5, N = 14, H = 1).
+ Tỉ lệ số nguyên tử Pt : Cl : N : H là 1 : 2 : 2 : 6. > 0,333 : 0,667 : 0,664 : 2,0.
+ Công thức phù hợp là `[PtCl2(NH3)2]`. > M = 300.
- Phức chất này mang điện tích 2+. > Trung hòa điện.
+ Một đồng phân của chất này là thuốc chữa ung thư. > Cisplatin.
?so Cho 200 mL dung dịch hỗn hợp `AgNO3` 0,1 M và `Cu(NO3)2` 0,1 M tác dụng với `NH3` đến khi chỉ còn các phức chất `[Ag(NH3)2]^+` và `[Cu(NH3)4(H2O)2]^2+`. Số mol `NH3` nằm trong các phức chất là bao nhiêu? | 0.12 | mol
> 0,02·2 + 0,02·4 = 0,12 mol.
?tl Để tái chế dung dịch ăn mòn mạch in chứa `CuCl2`, `FeCl2`, `FeCl3`, một nhóm học sinh cho bột sắt dư vào dung dịch. Viết các phản ứng, nêu chất thu được và cách thu lại dung dịch `FeCl3` để dùng tiếp.
> `Fe + 2FeCl3 -> 3FeCl2`; `Fe + CuCl2 -> FeCl2 + Cu`. Lọc được Cu lẫn Fe dư, dùng HCl loãng hoặc nam châm loại Fe để thu Cu. Dung dịch còn `FeCl2`, sục khí `Cl2` hoặc thêm `H2O2` trong HCl: `2FeCl2 + Cl2 -> 2FeCl3`. Làm nơi thoáng vì `Cl2` độc.
""")
