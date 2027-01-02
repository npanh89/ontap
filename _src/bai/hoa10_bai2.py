from h10 import bai
B = bai(2, "Nguyên tố hóa học", "🏷️", """
🏷️ | Nguyên tố hóa học | Số hiệu nguyên tử, số khối, kí hiệu nguyên tử
👯 | Đồng vị | Cùng proton, khác neutron
⚖️ | Nguyên tử khối trung bình | Tính từ phần trăm các đồng vị
📊 | Phổ khối lượng | Đọc phổ, tính tỉ lệ đồng vị
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Nguyên tố hóa học, số hiệu nguyên tử
: a) Nguyên tố hóa học là tập hợp những nguyên tử có cùng [[số đơn vị điện tích hạt nhân|số neutron|khối lượng|số khối]].
: b) Số hiệu nguyên tử (Z) bằng số [[proton|neutron]] trong hạt nhân và bằng số [[electron|neutron]] của nguyên tử.
: c) Nguyên tử có 16 proton thuộc nguyên tố có Z = [[16|8|32]], dù số neutron là 16, 17 hay 18.
! các nguyên tử cùng Z có tính chất hóa học giống nhau.
@ Hoạt động 2. Số khối và kí hiệu nguyên tử
Kí hiệu nguyên tử: $^{A}_{Z}\text{X}$
: a) Số khối A = [[Z + N|Z − N|2Z + N]].
: b) Trong kí hiệu, A viết ở phía [[trên|dưới]], Z viết ở phía [[dưới|trên]] bên trái kí hiệu nguyên tố.
: c) Nguyên tử «23/11 Na» có [[11|23|12]] proton, [[12|11|23]] neutron, [[11|12|23]] electron.
: d) Nguyên tử có 20 proton, 20 neutron có kí hiệu là [[⁴⁰₂₀Ca|²⁰₂₀Ca|⁴⁰₂₀Ar|²⁰₄₀Ca]].
@ Hoạt động 3. Đồng vị
: a) Đồng vị là những nguyên tử có cùng số [[proton|neutron]] nhưng khác nhau về số [[neutron|proton|electron]], do đó khác nhau về [[số khối|điện tích hạt nhân]].
: b) Hydrogen có ba đồng vị ¹H, ²H, ³H, số neutron lần lượt là [[0, 1, 2|1, 2, 3|1, 1, 1]].
: c) Các đồng vị của một nguyên tố có tính chất hóa học [[giống nhau|khác nhau hoàn toàn]].
: d) Hai nguyên tử «40/18 Ar» và «40/20 Ca» [[không phải|là]] đồng vị của nhau vì khác số [[proton|khối]].
@ Hoạt động 4. Nguyên tử khối và nguyên tử khối trung bình
: a) Nguyên tử khối là khối lượng [[tương đối|tuyệt đối tính bằng gam]] của nguyên tử, cho biết nguyên tử nặng gấp bao nhiêu lần [[1 amu|1 gam|1 proton và 1 electron]].
: b) Nguyên tử khối xấp xỉ bằng [[số khối|số hiệu nguyên tử|số neutron]].
: c) Chlorine có 75,77% ³⁵Cl và 24,23% ³⁷Cl. Nguyên tử khối trung bình là (75,77 · 35 + 24,23 · [[37|35|36]]) : 100 ≈ [[35,48|36,00|36,52]].
! $\overline{A}=\dfrac{x_1A_1+x_2A_2+\ldots}{100}$, với x₁, x₂ là phần trăm số nguyên tử các đồng vị.
@@ II. Luyện tập
@ Bài 1. Hoàn thành bảng
: «27/13 Al»: p = [[13|27|14]], n = [[14|13|27]], e = [[13|14|27]].
: «56/26 Fe»: p = [[26|56|30]], n = [[30|26|56]], e = [[26|30|56]].
: «35/17 Cl» khi thành ion `Cl^-`: p = [[17|18|35]], n = [[18|17|35]], e = [[18|17|16]].
@w Bài 2. Tính phần trăm đồng vị
Đồng có hai đồng vị bền ⁶³Cu và ⁶⁵Cu, nguyên tử khối trung bình 63,54. Tính phần trăm số nguyên tử mỗi đồng vị.
> Gọi x% là phần trăm ⁶³Cu: 63x + 65(100 − x) = 6 354.<br>−2x = 6 354 − 6 500 = −146 nên x = 73.<br>⁶³Cu chiếm 73%, ⁶⁵Cu chiếm 27%.
@@ III. Vận dụng
@w Bài 3. Đồng vị trong y học và khảo cổ
Nêu ứng dụng của một đồng vị phóng xạ trong y học hoặc khảo cổ.
> Ví dụ: ¹⁴C dùng xác định tuổi cổ vật có nguồn gốc sinh vật; ¹³¹I dùng chẩn đoán và điều trị bệnh tuyến giáp; ⁶⁰Co phát tia gamma dùng xạ trị ung thư, khử trùng dụng cụ.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Nguyên tố hóa học là tập hợp các nguyên tử có cùng
= số đơn vị điện tích hạt nhân
- số neutron
- số khối
- nguyên tử khối
> Các nguyên tử cùng số proton thuộc cùng một nguyên tố.
? Số khối của nguyên tử bằng
= tổng số proton và neutron
- tổng số proton và electron
- tổng số hạt p, n, e
- hiệu số neutron và proton
> A = Z + N.
? Nguyên tử có 9 proton và 10 neutron có số khối là
= 19
- 9
- 10
- 28
> 9 + 10 = 19.
? Trong kí hiệu «39/19 K», số 19 cho biết
= số hiệu nguyên tử
- số khối
- số neutron
- nguyên tử khối
> Số ở dưới là Z = 19.
? Số neutron của nguyên tử «39/19 K» là
= 20
- 19
- 39
- 58
> N = 39 − 19 = 20.
? Đồng vị là những nguyên tử có cùng
= số proton, khác số neutron
- số neutron, khác số proton
- số khối, khác số proton
- số khối, khác số electron
> Theo định nghĩa đồng vị.
? Cặp nguyên tử nào sau đây là đồng vị của nhau?
= «16/8 O» và «18/8 O»
- «14/6 C» và «14/7 N»
- «40/18 Ar» và «40/20 Ca»
- «19/9 F» và «20/10 Ne»
> Cùng Z = 8, khác số khối.
? Nguyên tử nào sau đây không có neutron?
= ¹H
- ²H
- ³H
- ⁴He
> ¹H có 1 proton, A = 1 nên N = 0.
? Số electron của nguyên tử «32/16 S» là
= 16
- 32
- 48
- 8
> Số electron bằng Z.
? Nguyên tử có 12 proton, 12 neutron, 12 electron có kí hiệu là
= $^{24}_{12}\text{Mg}$
- $^{12}_{12}\text{Mg}$
- $^{12}_{24}\text{Mg}$
- $^{36}_{12}\text{Mg}$
> A = 24, Z = 12.
? Nguyên tử khối của một nguyên tử cho biết
= nguyên tử đó nặng gấp bao nhiêu lần 1 amu
- khối lượng của nguyên tử tính bằng gam
- số hạt proton trong nguyên tử
- số nguyên tử trong 1 mol
> Nguyên tử khối là khối lượng tương đối.
? Các đồng vị của cùng một nguyên tố có tính chất hóa học giống nhau vì có cùng
= số electron và số proton
- số neutron
- số khối
- khối lượng riêng
> Tính chất hóa học do điện tích hạt nhân và cấu tạo vỏ electron quyết định.
? Số hiệu nguyên tử của nguyên tố có 35 electron trong nguyên tử là
= 35
- 80
- 45
- 70
> Z = số e = 35 (bromine).
? Nguyên tử «235/92 U» có số neutron là
= 143
- 92
- 235
- 327
> 235 − 92 = 143.
? Nguyên tử nào có cùng số neutron với «14/6 C»?
= «16/8 O»
- «12/6 C»
- «14/7 N»
- «20/10 Ne»
> ¹⁴C có 8 neutron; ¹⁶O có 16 − 8 = 8 neutron.
?ds Cho ba nguyên tử: «35/17 X», «37/17 Y», «37/18 T».
+ X và Y là đồng vị của nhau. > Cùng Z = 17.
- Y và T là đồng vị của nhau vì cùng số khối. > Đồng vị phải cùng số proton.
+ Y có nhiều hơn X 2 neutron. > 20 so với 18.
- T và X có cùng số neutron. > T có 19 neutron, X có 18 neutron.
?ds Xét nguyên tử «31/15 P».
+ Số đơn vị điện tích hạt nhân là 15. > Z = 15.
+ Tổng số hạt p, n, e là 46. > 15 + 15 + 16 = 46.
- Số neutron bằng số proton. > N = 16, Z = 15.
- Ion `P^3-` có 12 electron. > Nhận thêm 3e nên có 18 electron.
?tl Viết kí hiệu nguyên tử của X biết X có 17 electron và 20 neutron. X thuộc nguyên tố nào?
> Z = 17, A = 17 + 20 = 37: «37/17 Cl», nguyên tố chlorine.
?tl Phân biệt số khối và nguyên tử khối.
> Số khối A là tổng số proton và neutron, là số nguyên. Nguyên tử khối là khối lượng tương đối của nguyên tử (tính theo amu), xấp xỉ bằng số khối vì khối lượng p, n gần bằng 1 amu và khối lượng electron không đáng kể.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Boron có hai đồng vị: ¹⁰B (19,9%) và ¹¹B (80,1%). Nguyên tử khối trung bình của boron là
= 10,80
- 10,50
- 10,20
- 11,00
> (19,9 · 10 + 80,1 · 11) : 100 = 10,801.
? Nguyên tử khối trung bình của gallium là 69,80; có hai đồng vị ⁶⁹Ga và ⁷¹Ga. Phần trăm của ⁶⁹Ga là
= 60%
- 40%
- 50%
- 80%
> 69x + 71(100 − x) = 6 980 nên x = 60.
? Magnesium có ba đồng vị: ²⁴Mg (78,99%), ²⁵Mg (10,00%), ²⁶Mg (11,01%). Nguyên tử khối trung bình là
= 24,32
- 25,00
- 24,00
- 24,55
> (78,99 · 24 + 10 · 25 + 11,01 · 26) : 100 ≈ 24,32.
? Hydrogen có 3 đồng vị ¹H, ²H, ³H; oxygen có 3 đồng vị ¹⁶O, ¹⁷O, ¹⁸O. Số loại phân tử `H2O` khác nhau có thể tạo thành là
= 18
- 9
- 12
- 6
> Số cách chọn 2 nguyên tử H (không kể thứ tự): 6; nhân 3 loại O được 18.
? Phân tử `H2O` nặng nhất tạo từ các đồng vị ¹H, ²H, ³H và ¹⁶O, ¹⁷O, ¹⁸O có phân tử khối khoảng
= 24
- 20
- 22
- 18
> 3 + 3 + 18 = 24.
? Nguyên tử X có tổng số hạt là 36, số hạt mang điện gấp đôi số hạt không mang điện. Kí hiệu nguyên tử của X là
= $^{24}_{12}\text{Mg}$
- $^{36}_{12}\text{Mg}$
- $^{24}_{11}\text{Na}$
- $^{26}_{12}\text{Mg}$
> 2Z = 2N và 2Z + N = 36 nên Z = N = 12, A = 24.
? Ion `X^2+` có 18 electron, hạt nhân có 20 neutron. Số khối của X là
= 40
- 38
- 36
- 42
> Z = 18 + 2 = 20, A = 20 + 20 = 40.
? Phổ khối lượng của neon có ba tín hiệu ứng với ²⁰Ne (90,48%), ²¹Ne (0,27%), ²²Ne (9,25%). Nguyên tử khối trung bình của neon khoảng
= 20,19
- 21,00
- 20,00
- 20,90
> (90,48 · 20 + 0,27 · 21 + 9,25 · 22) : 100 ≈ 20,19.
? Trong dãy «20/10 Ne», «22/10 Ne», «23/11 Na», «24/12 Mg», «22/11 Na», số nguyên tố hóa học là
= 3
- 2
- 4
- 5
> Ba giá trị Z khác nhau: 10, 11, 12.
? Trong tự nhiên, ³⁵Cl và ³⁷Cl có tỉ lệ số nguyên tử khoảng 3 : 1. Trong 1 mol nguyên tử Cl có bao nhiêu mol ³⁵Cl?
= 0,75 mol
- 0,25 mol
- 0,35 mol
- 3 mol
> 3 : (3 + 1) = 0,75.
? Đồng vị phóng xạ được dùng để xác định niên đại cổ vật là
= ¹⁴C
- ¹²C
- ¹³¹I
- ⁶⁰Co
> ¹⁴C có trong mọi sinh vật và giảm dần rất chậm sau khi sinh vật chết.
? Tổng số proton, neutron, electron trong ion «40/20 Ca²⁺» là
= 58
- 60
- 62
- 40
> 20 + 20 + 18 = 58.
?ds Nguyên tố X có hai đồng vị X₁ (chiếm 75%) và X₂. Số khối của X₁ là 35, hạt nhân X₂ nhiều hơn X₁ 2 neutron, Z = 17.
+ Số khối của X₂ là 37. > 35 + 2 = 37.
+ X₁ có 18 neutron. > 35 − 17 = 18.
- Nguyên tử khối trung bình của X là 36. > 35 · 0,75 + 37 · 0,25 = 35,5.
- X₂ có nhiều electron hơn X₁. > Hai đồng vị có cùng số electron là 17.
?ds Phổ khối lượng của nguyên tố Zr cho kết quả: ⁹⁰Zr 51,5%; ⁹¹Zr 11,2%; ⁹²Zr 17,1%; ⁹⁴Zr 17,4%; ⁹⁶Zr 2,8%.
+ Nguyên tố Zr có 5 đồng vị trong mẫu. > Có 5 tín hiệu.
+ Nguyên tử khối trung bình khoảng 91,3. > (90 · 51,5 + 91 · 11,2 + 92 · 17,1 + 94 · 17,4 + 96 · 2,8) : 100 ≈ 91,32.
- Đồng vị nặng nhất là đồng vị phổ biến nhất. > ⁹⁰Zr phổ biến nhất (51,5%).
- Các đồng vị này có số proton khác nhau. > Cùng số proton, khác số neutron.
?so Nguyên tử khối trung bình của bromine là 79,90, gồm ⁷⁹Br và ⁸¹Br. Tính phần trăm số nguyên tử của ⁷⁹Br. | 55 | %
> 79x + 81(100 − x) = 7 990 nên 2x = 110, x = 55.
?so Nguyên tử «63/29 Cu» có bao nhiêu hạt mang điện nhiều hơn hạt không mang điện? | 24 |
> 2 · 29 − (63 − 29) = 58 − 34 = 24.
?so Nguyên tố X có hai đồng vị tỉ lệ số nguyên tử 27 : 23. Đồng vị 1 có 35 proton và 44 neutron, đồng vị 2 nhiều hơn 2 neutron. Tính nguyên tử khối trung bình của X. | 79.92 |
> A₁ = 79, A₂ = 81; (27 · 79 + 23 · 81) : 50 = 79,92.
?so Silver có hai đồng vị ¹⁰⁷Ag (51,84%) và ¹⁰⁹Ag. Tính nguyên tử khối trung bình (làm tròn đến hàng phần trăm). | 107.96 |
> (107 · 51,84 + 109 · 48,16) : 100 = 107,9632 ≈ 107,96.
?tl Nguyên tử X có tổng số hạt 52, số khối 35. Viết kí hiệu nguyên tử của X.
> 2Z + N = 52 và Z + N = 35 nên Z = 17, N = 18. Kí hiệu: «35/17 Cl».
?tl Trong tự nhiên argon có ³⁶Ar (0,34%), ³⁸Ar (0,06%) và ⁴⁰Ar (99,60%). a) Tính nguyên tử khối trung bình. b) Tính thể tích ở đkc của 20 g argon.
> a) (36 · 0,34 + 38 · 0,06 + 40 · 99,60) : 100 ≈ 39,99.<br>b) n = 20 : 39,99 ≈ 0,5 mol; V ≈ 0,5 · 24,79 ≈ 12,4 (L).
# nc | Bài tập vận dụng | Nâng cao | 40
? Nguyên tử khối trung bình của chlorine là 35,5, gồm ³⁵Cl và ³⁷Cl. Phần trăm khối lượng của ³⁷Cl trong `HClO4` (H = 1, O = 16) là
= 9,20%
- 25,00%
- 8,95%
- 27,61%
> ³⁷Cl chiếm 25% số nguyên tử: 0,25 · 37 : 100,5 · 100% ≈ 9,20%.
? Nguyên tố X có 3 đồng vị với tổng số khối là 87. Đồng vị 2 nhiều hơn đồng vị 1 một neutron; số khối đồng vị 3 nhiều hơn đồng vị 1 là 2. Số khối của đồng vị 1 là
= 28
- 29
- 30
- 27
> A + A + 1 + A + 2 = 87 nên A = 28 (silicon).
? Một mẫu `H2` có phổ khối chỉ gồm ¹H và ²H với nguyên tử khối trung bình 1,008. Trong 1 000 nguyên tử hydrogen số nguyên tử ²H là
= 8
- 80
- 16
- 1
> Gọi y là số nguyên tử ²H: (1 000 − y) + 2y = 1 008 nên y = 8.
? Nguyên tử X có tổng số hạt là 48, số hạt mang điện gấp đôi số hạt không mang điện. X là
= sulfur (Z = 16)
- oxygen (Z = 8)
- phosphorus (Z = 15)
- chlorine (Z = 17)
> Z = N và 3Z = 48 nên Z = 16.
?ds ¹⁴C là đồng vị phóng xạ: cứ sau khoảng 5 730 năm, lượng ¹⁴C trong mẫu gỗ cổ chỉ còn một nửa. Một mẫu gỗ có hàm lượng ¹⁴C bằng 25% so với gỗ tươi.
+ ¹⁴C có 8 neutron. > 14 − 6 = 8.
+ Mẫu gỗ có tuổi khoảng 11 460 năm. > 25% = (1/2)² nên đã qua 2 lần giảm một nửa: 2 · 5 730 = 11 460 năm.
- ¹⁴C và ¹²C có tính chất hóa học khác nhau. > Cùng nguyên tố carbon, tính chất hóa học giống nhau.
- Có thể dùng ¹⁴C để xác định tuổi một bức tượng bằng vàng nguyên chất. > ¹⁴C chỉ dùng cho mẫu có nguồn gốc sinh vật (chứa carbon).
?so Nguyên tố R có hai đồng vị, nguyên tử khối trung bình 79,91. Một đồng vị là ⁷⁹R chiếm 54,5%. Tính số khối của đồng vị còn lại. | 81 |
> (79 · 54,5 + A · 45,5) : 100 = 79,91 nên A = (7 991 − 4 305,5) : 45,5 = 81.
?so Cho 1,2 mol khí `Cl2` tự nhiên (³⁵Cl chiếm 75%, ³⁷Cl chiếm 25% số nguyên tử). Tính số mol nguyên tử ³⁵Cl. | 1.8 | mol
> n(Cl) = 2,4 mol; 2,4 · 75% = 1,8 (mol).
?tl Hợp chất `M2O` có tổng số hạt trong phân tử là 92, số khối của O là 16. Trong M, số neutron nhiều hơn số proton là 1. Viết kí hiệu nguyên tử M.
> O có 8p, 8n, 8e: 24 hạt. Hai nguyên tử M có 92 − 24 = 68 hạt, mỗi nguyên tử 34 hạt.<br>2Z + N = 34, N = Z + 1 nên 3Z = 33, Z = 11, N = 12. M là «23/11 Na».
?tl Trong tự nhiên, copper có hai đồng vị ⁶³Cu và ⁶⁵Cu, nguyên tử khối trung bình 63,54. Tính phần trăm khối lượng của ⁶³Cu trong `CuSO4` (S = 32, O = 16).
> ⁶³Cu chiếm 73% số nguyên tử Cu.<br>M(`CuSO4`) = 63,54 + 96 = 159,54.<br>%m = 0,73 · 63 : 159,54 · 100% ≈ 28,83%.
""")
