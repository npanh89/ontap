from hoa11 import bai
B = bai(12, "Công thức phân tử hợp chất hữu cơ", "🧮", """
🧮 | Các loại công thức | Tổng quát, đơn giản nhất, phân tử
📊 | Phổ khối lượng | Xác định phân tử khối từ peak ion phân tử
⚖️ | Lập công thức phân tử | Từ phần trăm khối lượng và phân tử khối
🔬 | Ứng dụng | Tìm công thức các chất trong tự nhiên
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Công thức phân tử
: a) Công thức phân tử cho biết [[thành phần nguyên tố và số nguyên tử của mỗi nguyên tố|thứ tự liên kết các nguyên tử|hình dạng phân tử]].
: b) Phân tử ethanol có 2 nguyên tử C, 6 nguyên tử H, 1 nguyên tử O. Công thức phân tử là [[`C2H6O`|`C2H5O`|`CH3O`]].
: c) Hợp chất chứa ba nguyên tố C, H, O có công thức tổng quát [[`C_{x}H_{y}O_{z}`|`C_{x}H_{y}`|`C_{x}O_{z}`]].
@ Hoạt động 2. Công thức đơn giản nhất
Công thức đơn giản nhất cho biết tỉ lệ tối giản số nguyên tử của các nguyên tố trong phân tử.
% `CH2O` | CH | `CH2` | `C3H8O`
* Acetic acid `C2H4O2` :: `CH2O`
* Glucose `C6H12O6` :: `CH2O`
* Benzene `C6H6` :: CH
* Propylene `C3H6` :: `CH2`
* Propan-1-ol `C3H8O` :: `C3H8O`
! công thức phân tử = (công thức đơn giản nhất)ₙ, với n là số nguyên dương. Nhiều chất khác nhau có thể có cùng công thức đơn giản nhất.
@ Hoạt động 3. Xác định phân tử khối bằng phổ khối lượng
{{pho_ms("29,25;31,100;45,60;46,35;27,20",60)}}
: a) Trên phổ khối lượng (MS), với hợp chất đơn giản, peak ion phân tử `[M^+]` thường có giá trị m/z [[lớn nhất|nhỏ nhất|bằng 1]].
: b) Hình trên là phổ khối lượng của ethanol. Giá trị m/z của `[M^+]` là [[46|31|29]].
: c) Giá trị m/z của `[M^+]` bằng [[phân tử khối|số nguyên tử|nhiệt độ sôi]] của chất nghiên cứu.
@ Hoạt động 4. Lập công thức phân tử
Chất X chứa 40,00% C; 6,67% H; còn lại là O. Phổ MS cho `[M^+]` có m/z = 60.
: a) %O = [[53,33%|46,67%|60,00%]].
: b) $x : y : z = \dfrac{40}{12} : \dfrac{6{,}67}{1} : \dfrac{53{,}33}{16}$ = 3,33 : 6,67 : 3,33 = [[1 : 2 : 1|1 : 1 : 2|2 : 1 : 1]].
: c) Công thức đơn giản nhất là [[`CH2O`|`C2HO`|CHO]].
: d) `(CH2O)_{n}` có phân tử khối 30n = 60 nên n = [[2|1|3]]. Công thức phân tử là [[`C2H4O2`|`CH2O`|`C3H6O3`]].
! $x : y : z = \dfrac{\%m_C}{12} : \dfrac{\%m_H}{1} : \dfrac{\%m_O}{16} = p : q : r$ (số nguyên tối giản)
@@ II. Luyện tập
@ Bài 1. Từ công thức phân tử đến công thức đơn giản nhất
% Giống công thức phân tử | Khác công thức phân tử
* `C3H8` :: Giống công thức phân tử
* `C4H8O2` :: Khác công thức phân tử
* `C4H10O` :: Giống công thức phân tử
* `C2H6O2` :: Khác công thức phân tử
@ Bài 2. Ghép phổ khối lượng
Ba chất có phân tử khối xác định từ phổ MS lần lượt là 60, 78, 88.
% m/z = 60 | m/z = 78 | m/z = 88
* `C6H6` :: m/z = 78
* `C3H8O` :: m/z = 60
* `C4H8O2` :: m/z = 88
@w Bài 3. Naphthalene
Naphthalene chứa 93,75% C và 6,25% H, phổ MS có `[M^+]` với m/z = 128. Lập công thức phân tử.
> x : y = 93,75/12 : 6,25/1 = 7,8125 : 6,25 = 5 : 4. Công thức đơn giản nhất `C5H4`.<br>`(C5H4)_{n}` có phân tử khối 64n = 128 nên n = 2.<br>Công thức phân tử: `C10H8`.
@@ III. Vận dụng
@w Bài 4. Nicotine
Nicotine trong thuốc lá chứa 74,07% C; 8,64% H; 17,29% N; phân tử khối 162. Lập công thức phân tử và nêu một tác hại của nicotine.
> x : y : t = 74,07/12 : 8,64/1 : 17,29/14 = 6,17 : 8,64 : 1,235 = 5 : 7 : 1. Công thức đơn giản nhất `C5H7N` (81).<br>81n = 162 nên n = 2: `C10H14N2`.<br>Nicotine gây nghiện, làm tăng nhịp tim, tăng huyết áp, tăng nguy cơ bệnh tim mạch.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Công thức phân tử cho biết
= số nguyên tử của mỗi nguyên tố trong phân tử
- thứ tự liên kết giữa các nguyên tử
- nhiệt độ sôi của chất
- màu sắc của chất
> Thứ tự liên kết được biểu diễn bằng công thức cấu tạo.
? Công thức đơn giản nhất của `C2H4O2` là
= `CH2O`
- `C2H4O2`
- CHO
- `C2H2O`
> Chia các chỉ số cho 2.
? Chất nào sau đây có công thức đơn giản nhất trùng với công thức phân tử?
= `C3H8O`
- `C2H4`
- `C6H6`
- `C6H12O6`
> Các chỉ số 3, 8, 1 không có ước chung lớn hơn 1.
? Hai chất có cùng công thức đơn giản nhất là
= `C2H2` và `C6H6`
- `CH4` và `C2H6`
- `C2H4` và `C2H6`
- `C2H6O` và `C2H4O2`
> Đều là CH.
? Phổ khối lượng được dùng để xác định
= phân tử khối
- nhiệt độ nóng chảy
- độ tan
- màu sắc
> Dựa vào giá trị m/z của peak ion phân tử.
? Phổ khối lượng của một hợp chất đơn giản có các peak m/z: 15, 29, 43, 58. Phân tử khối của chất là
= 58
- 43
- 29
- 15
> Peak ion phân tử thường có m/z lớn nhất.
? Kí hiệu `[M^+]` trên phổ khối lượng chỉ
= ion phân tử
- ion hydrogen
- nguyên tử kim loại
- proton
> Phân tử mất một electron tạo `M^+`.
? Chất có công thức đơn giản nhất `CH2O` và phân tử khối 180. Công thức phân tử là
= `C6H12O6`
- `C3H6O3`
- `C5H10O5`
- `C2H4O2`
> n = 180 : 30 = 6.
? Hydrocarbon X có phân tử khối 28. Công thức phân tử của X là
= `C2H4`
- `C2H6`
- `C2H2`
- `C3H8`
> 2 · 12 + 4 = 28.
? Hợp chất chứa C, H, O có %C = 52,17%; %H = 13,04%. Phần trăm khối lượng O là
= 34,79%
- 65,21%
- 47,83%
- 86,96%
> 100 − 52,17 − 13,04 = 34,79.
? Công thức tổng quát của hydrocarbon là
= `C_{x}H_{y}`
- `C_{x}H_{y}O_{z}`
- `C_{x}H_{y}N_{t}`
- `C_{x}O_{z}`
> Chỉ chứa C và H.
? Phân tử khối của `C4H8O2` là
= 88
- 72
- 60
- 74
> 48 + 8 + 32 = 88.
? Phân tử một chất có 3 nguyên tử C, 7 nguyên tử H, 1 nguyên tử N và 2 nguyên tử O. Công thức phân tử là
= `C3H7NO2`
- `C3H7N2O`
- `CH7NO2`
- `C3HNO2`
> Ghi chỉ số dưới chân kí hiệu mỗi nguyên tố.
? Trong phương pháp phổ khối lượng, chất nghiên cứu bị bắn phá bởi
= dòng electron
- dòng nước nóng
- ánh sáng hồng ngoại
- khí chlorine
> Tạo ra ion phân tử và các mảnh ion.
? Tỉ lệ số nguyên tử C : H trong phân tử `C4H10` là
= 2 : 5
- 4 : 5
- 1 : 2
- 5 : 2
> 4 : 10 = 2 : 5.
? Muốn xác định công thức phân tử từ công thức đơn giản nhất, cần biết thêm
= phân tử khối
- nhiệt độ sôi
- màu sắc
- khối lượng riêng ở thể rắn
> Từ phân tử khối tìm được hệ số n.
?ds Cho chất X có công thức phân tử `C6H12O6`.
+ Công thức đơn giản nhất của X là `CH2O`. > Chia cho 6.
+ Phân tử khối của X là 180. > 72 + 12 + 96 = 180.
- Mọi chất có công thức đơn giản nhất `CH2O` đều là X. > Ví dụ `C2H4O2`, `C3H6O3`.
- Phần trăm khối lượng carbon trong X là 72%. > 72 : 180 = 40%.
?ds Xét phổ khối lượng của propane `C3H8`.
+ Peak ion phân tử có m/z = 44. > M = 44.
+ Có thể có peak m/z = 29 ứng với mảnh `C2H5^+`. > 24 + 5 = 29.
- Peak có cường độ lớn nhất luôn là peak ion phân tử. > Peak cao nhất có thể là một mảnh ion khác.
- Từ phổ khối lượng suy ra ngay được nhiệt độ sôi. > Phổ khối lượng cho biết phân tử khối.
?ds Hai chất `C2H4` và `C4H8`.
+ Có cùng công thức đơn giản nhất. > Đều là `CH2`.
+ Có cùng phần trăm khối lượng carbon. > Cùng tỉ lệ C : H, %C = 85,7%.
- Có cùng phân tử khối. > 28 và 56.
- Có cùng số nguyên tử trong phân tử. > 6 và 12 nguyên tử.
?tl Viết công thức đơn giản nhất của: `C2H6`, `C4H10O2`, `C3H6O2`, `C8H8`, `C10H8`.
> `C2H6`: `CH3`; `C4H10O2`: `C2H5O`; `C3H6O2`: `C3H6O2`; `C8H8`: CH; `C10H8`: `C5H4`.
?tl Một hợp chất chứa 52,17% C; 13,04% H; 34,79% O, phổ MS có `[M^+]` với m/z = 46. Lập công thức phân tử.
> x : y : z = 52,17/12 : 13,04/1 : 34,79/16 = 4,35 : 13,04 : 2,17 = 2 : 6 : 1.<br>Công thức đơn giản nhất `C2H6O` có phân tử khối 46 nên n = 1. Công thức phân tử: `C2H6O`.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Hydrocarbon X chứa 92,31% C, phân tử khối 78. Công thức phân tử của X là
= `C6H6`
- `C2H2`
- `C4H4`
- `C6H12`
> x : y = 7,69 : 7,69 = 1 : 1; 13n = 78, n = 6.
? Chất X chứa 54,55% C; 9,09% H; 36,36% O và phân tử khối 88. Công thức phân tử là
= `C4H8O2`
- `C2H4O`
- `C5H12O`
- `C3H4O3`
> Tỉ lệ 2 : 4 : 1; 44n = 88, n = 2.
? Hợp chất X chứa C, H, N, trong đó %C = 77,42%; %H = 7,53%; phân tử khối 93. Công thức phân tử là
= `C6H7N`
- `C5H5N`
- `C7H9`
- `C6H8N2`
> %N = 15,05%; tỉ lệ 6,45 : 7,53 : 1,075 = 6 : 7 : 1, phân tử khối 93.
? Glycerol chứa 39,13% C; 8,70% H; 52,17% O, phân tử khối 92. Công thức phân tử là
= `C3H8O3`
- `C2H6O2`
- `C3H6O3`
- `C4H12O2`
> Tỉ lệ 3,26 : 8,70 : 3,26 = 3 : 8 : 3.
? Hydrocarbon Y có tỉ lệ khối lượng C : H = 4 : 1. Công thức đơn giản nhất của Y là
= `CH3`
- `CH4`
- `CH2`
- CH
> n(C) : n(H) = 4/12 : 1/1 = 1 : 3.
? Hợp chất có công thức đơn giản nhất `CH3O`. Phân tử khối nào sau đây phù hợp?
= 62
- 31
- 93
- 45
> Công thức `CH3O` (31) không phải một phân tử bền vì số H lẻ với hợp chất chỉ có C, H, O; n = 2 cho `C2H6O2` (62).
? Vitamin C có công thức `C6H8O6`. Công thức đơn giản nhất là
= `C3H4O3`
- `CH2O`
- `C6H8O6`
- `C2H3O2`
> Chia các chỉ số cho 2.
? Peak ion phân tử trên phổ MS của chất X ở m/z = 72. X có thể là
= `C5H12`
- `C4H10`
- `C6H14`
- `C3H8O`
> 60 + 12 = 72. `C4H10`: 58; `C6H14`: 86; `C3H8O`: 60.
? Đốt cháy hoàn toàn 0,1 mol hydrocarbon X thu được 0,4 mol `CO2` và 0,5 mol `H2O`. Công thức phân tử của X là
= `C4H10`
- `C4H8`
- `C4H5`
- `C5H8`
> Số C = 4; số H = 2 · 0,5 : 0,1 = 10.
? Chất X chứa 63,16% C; 5,26% H; 31,58% O, phân tử khối 152. Số nguyên tử trong một phân tử X là
= 19
- 16
- 18
- 21
> C: 152 · 63,16% : 12 = 8; H: 8; O: 3. `C8H8O3` có 19 nguyên tử.
? Hai chất X, Y cùng có công thức đơn giản nhất `CH2`. Phân tử khối của Y gấp 2 lần X và của X là 42. Công thức của Y là
= `C6H12`
- `C3H6`
- `C4H8`
- `C5H10`
> M(Y) = 84; n = 84 : 14 = 6.
? Trong phân tử chất X có %C = 60%, %H = 13,33%, còn lại là O. Công thức đơn giản nhất là
= `C3H8O`
- `C2H6O`
- `C3H6O`
- `C4H8O`
> 60/12 : 13,33/1 : 26,67/16 = 5 : 13,33 : 1,667 = 3 : 8 : 1.
?ds Cumene là nguyên liệu sản xuất phenol, chứa 90% C và 10% H, phổ MS có `[M^+]` với m/z = 120.
+ Cumene là hydrocarbon. > %C + %H = 100%.
+ Công thức đơn giản nhất là `C3H4`. > 7,5 : 10 = 3 : 4.
- Công thức phân tử là `C6H8`. > 40n = 120, n = 3: `C9H12`.
- Đốt cháy 1 mol cumene thu được 12 mol `H2O`. > Thu được 6 mol `H2O`.
?ds Phân tích chất X (chứa C, H, O): 7,4 g X có 3,6 g C; 0,6 g H. Phổ MS có `[M^+]` với m/z = 74.
+ Khối lượng O trong 7,4 g X là 3,2 g. > 7,4 − 3,6 − 0,6 = 3,2 (g).
+ Tỉ lệ số mol C : H : O là 3 : 6 : 2. > 0,3 : 0,6 : 0,2.
- Công thức phân tử của X là `C4H10O`. > `C3H6O2` (74).
- X có thể là `CH3CH2CH2CH2OH`. > Chất này là `C4H10O`.
?so Một hydrocarbon có công thức đơn giản nhất `C2H5`, phân tử khối 58. Số nguyên tử H trong phân tử là bao nhiêu? | 10 |
> 29n = 58, n = 2: `C4H10` có 10 nguyên tử H.
?so Urea `(NH2)2CO` chứa bao nhiêu phần trăm khối lượng carbon? | 20 | %
> 12 : 60 · 100% = 20%.
?so Menthol (trong tinh dầu bạc hà) chứa 76,92% C; 12,82% H; còn lại là O, phân tử khối 156. Số nguyên tử C trong phân tử là bao nhiêu? | 10 |
> 156 · 76,92% : 12 = 10; công thức `C10H20O`.
?so Đốt cháy hoàn toàn 4,4 g chất X (chứa C, H, O) thu được 8,8 g `CO2` và 3,6 g `H2O`. Khối lượng O trong 4,4 g X là bao nhiêu gam? | 1.6 | g
> m(C) = 2,4 g; m(H) = 0,4 g; m(O) = 4,4 − 2,8 = 1,6 (g).
?tl Ethylene glycol là thành phần của chất chống đông, chứa 38,71% C; 9,68% H; 51,61% O. Phổ MS có `[M^+]` với m/z = 62. Lập công thức phân tử.
> x : y : z = 38,71/12 : 9,68/1 : 51,61/16 = 3,226 : 9,68 : 3,226 = 1 : 3 : 1.<br>`(CH3O)_{n}`: 31n = 62, n = 2. Công thức phân tử: `C2H6O2`.
?tl Đốt cháy hoàn toàn 6 g chất hữu cơ X chỉ thu được 8,8 g `CO2` và 3,6 g `H2O`. Phân tử khối của X là 60. Lập công thức phân tử của X.
> m(C) = 8,8 : 44 · 12 = 2,4 (g); m(H) = 3,6 : 18 · 2 = 0,4 (g); m(O) = 6 − 2,8 = 3,2 (g).<br>Tỉ lệ mol C : H : O = 0,2 : 0,4 : 0,2 = 1 : 2 : 1, công thức đơn giản nhất `CH2O`.<br>30n = 60, n = 2: `C2H4O2`.
# nc | Bài tập vận dụng | Nâng cao | 35
? Chất X chứa 20,00% C; 6,67% H; 46,67% N; 26,66% O, phổ MS có `[M^+]` với m/z = 60. Công thức phân tử của X là
= `CH4N2O`
- `C2H4O2`
- `CH6N2O`
- `C2H8N2`
> Tỉ lệ 1,667 : 6,67 : 3,334 : 1,667 = 1 : 4 : 2 : 1. Đây là urea.
? Phổ khối lượng của hydrocarbon X có `[M^+]` với m/z = 70. Công thức phân tử của X là
= `C5H10`
- `C4H6O`
- `C5H12`
- `C6H6`
> Hydrocarbon có 12x + y = 70 với y ≤ 2x + 2: x = 5, y = 10.
? Chất X chứa C, H, O có %O = 34,78% và phân tử khối 46. Cần thêm dữ kiện nào để xác định chắc chắn công thức phân tử?
= Không cần thêm dữ kiện nào
- Nhiệt độ sôi
- Phần trăm khối lượng H
- Màu sắc
> Số O = 46 · 34,78% : 16 = 1; còn lại 30 cho C và H: chỉ có `C2H6` thỏa mãn (12x + y = 30, y ≤ 2x + 2) nên X là `C2H6O`.
? Oxi hóa hoàn toàn 0,1 mol chất X (chứa C, H, O) cần 0,3 mol `O2`, thu được 0,2 mol `CO2` và 0,3 mol `H2O`. Công thức phân tử của X là
= `C2H6O`
- `C2H6O2`
- `C2H4O2`
- `C2H6`
> Bảo toàn O: n(O trong X) = 0,4 + 0,3 − 0,6 = 0,1 mol, tức 1 nguyên tử O.
?ds Chất thơm vanillin có %C = 63,16%; %H = 5,26%; %O = 31,58%; phổ MS có `[M^+]` với m/z = 152.
+ Công thức phân tử là `C8H8O3`. > 96 + 8 + 48 = 152.
+ Công thức đơn giản nhất trùng với công thức phân tử. > 8 : 8 : 3 đã tối giản.
- Trong 1,52 g vanillin có 0,1 mol nguyên tử C. > 0,01 · 8 = 0,08 (mol).
- Đốt cháy 0,1 mol vanillin cần 1 mol `O2`. > `C8H8O3 + 8,5O2 -> 8CO2 + 4H2O`: cần 0,85 mol.
?so Hydrocarbon X ở thể khí. Đốt cháy hoàn toàn 1 thể tích X cần 5 thể tích `O2`, tạo 3 thể tích `CO2` (cùng điều kiện). Số nguyên tử H trong phân tử X là bao nhiêu? | 8 |
> Số C = 3; 3 + y/4 = 5 nên y = 8: `C3H8`.
?so Cholesterol có công thức `C27H46O` (M = 386). Một người có 1,93 g cholesterol trong 1 L máu. Nồng độ cholesterol là bao nhiêu mmol/L? | 5 | mmol/L
> 1,93 : 386 = 0,005 (mol) = 5 (mmol).
?tl Phân tích 1,8 g chất hữu cơ X (chứa C, H, O) thu được 2,64 g `CO2` và 1,08 g `H2O`. Phổ MS cho `[M^+]` có m/z = 90. Lập công thức phân tử của X.
> m(C) = 2,64 : 44 · 12 = 0,72 (g); m(H) = 1,08 : 18 · 2 = 0,12 (g); m(O) = 1,8 − 0,84 = 0,96 (g).<br>C : H : O = 0,06 : 0,12 : 0,06 = 1 : 2 : 1, công thức đơn giản nhất `CH2O`.<br>30n = 90, n = 3: `C3H6O3` (ví dụ lactic acid trong sữa chua).
?tl Hợp chất X chứa 32,00% C; 6,67% H; 18,67% N và O, phổ MS có `[M^+]` với m/z = 75. Lập công thức phân tử và viết công thức một chất quen thuộc trong cơ thể sống ứng với công thức đó.
> %O = 100 − 32,00 − 6,67 − 18,67 = 42,66%.<br>x : y : t : z = 2,667 : 6,67 : 1,333 : 2,667 = 2 : 5 : 1 : 2. Công thức đơn giản nhất `C2H5NO2` có phân tử khối 75 nên n = 1.<br>Chất quen thuộc: glycine `H2N–CH2–COOH`.
""")
