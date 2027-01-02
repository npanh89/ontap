from h10 import bai
B = bai(9, "Ôn tập chương 2", "🎓", """
🗂️ | Hệ thống kiến thức | Cấu tạo bảng tuần hoàn, định luật tuần hoàn
📶 | Các xu hướng biến đổi | Bán kính, độ âm điện, kim loại, phi kim, acid, base
🔍 | Xác định nguyên tố | Từ số hạt, từ oxide, từ phản ứng
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Bảng xu hướng
Điền chiều biến đổi theo chiều tăng của điện tích hạt nhân.
: a) Trong một chu kì: bán kính nguyên tử [[giảm|tăng]], độ âm điện [[tăng|giảm]], tính kim loại [[giảm|tăng]], tính phi kim [[tăng|giảm]].
: b) Trong một nhóm A: bán kính nguyên tử [[tăng|giảm]], độ âm điện [[giảm|tăng]], tính kim loại [[tăng|giảm]], tính phi kim [[giảm|tăng]].
: c) Trong một chu kì, tính acid của oxide, hydroxide [[tăng|giảm]], tính base [[giảm|tăng]].
@ Hoạt động 2. Vị trí, cấu tạo, tính chất
: a) Nguyên tố có 4 lớp electron, 2 electron lớp ngoài cùng (4s²), không có electron ở phân lớp d: [[Ca|Mg|Zn]].
: b) Nguyên tố phi kim mạnh nhất: [[F|Cl|O]]. Kim loại mạnh nhất trong chu kì 3: [[Na|Mg|Al]].
: c) Nguyên tố nhóm A có oxide cao nhất `RO3` thuộc nhóm [[VIA|IVA|IIA]].
@ Hoạt động 3. Ghép nguyên tố với khối
% Khối s | Khối p | Khối d
* K (Z = 19) :: Khối s
* Cl (Z = 17) :: Khối p
* Fe (Z = 26) :: Khối d
* He (Z = 2) :: Khối s
* Al (Z = 13) :: Khối p
@@ II. Luyện tập
@ Bài 1. Giải từng bước
X và Y là hai nguyên tố cùng nhóm A, thuộc hai chu kì liên tiếp, tổng số proton là 30.
: a) Nếu Z(Y) − Z(X) = 8 thì Z(X) = [[11|15|19]], Z(Y) = [[19|15|23]].
: b) X là [[Na|Mg|P]], Y là [[K|Ca|V]], đều thuộc nhóm [[IA|IIA|VA]].
: c) Kim loại mạnh hơn là [[Y|X]], hydroxide có tính base mạnh hơn là của [[Y|X]].
@w Bài 2. Xác định nguyên tố
Hòa tan hoàn toàn 6,0 g kim loại M nhóm IIA vào dung dịch HCl dư thu được 6,1975 L khí `H2` (đkc). Xác định M và vị trí trong bảng tuần hoàn.
> `M + 2HCl -> MCl2 + H2`<br>n(`H2`) = 6,1975 : 24,79 = 0,25 mol = n(M).<br>M = 6,0 : 0,25 = 24: magnesium, Z = 12, chu kì 3, nhóm IIA.
@@ III. Vận dụng
@w Bài 3. Nguyên tố trong pin
Lithium (Z = 3) được dùng làm pin sạc vì là kim loại nhẹ nhất và dễ nhường electron. Dựa vào bảng tuần hoàn, hãy cho biết vì sao Li nhường electron dễ hơn Be nhưng khó hơn Na (xét nguyên tử tự do).
> Li và Be cùng chu kì 2: Li có điện tích hạt nhân nhỏ hơn, bán kính lớn hơn nên electron lớp ngoài cùng bị hút yếu hơn, dễ nhường hơn.<br>Li và Na cùng nhóm IA: Na có nhiều lớp electron hơn, bán kính lớn hơn nên nhường electron dễ hơn Li.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Số thứ tự của chu kì cho biết
= số lớp electron của nguyên tử
- số electron lớp ngoài cùng
- số proton
- hóa trị cao nhất với oxygen
> Các nguyên tố cùng chu kì có cùng số lớp electron.
? Nguyên tố ở chu kì 2, nhóm IVA là
= carbon
- silicon
- beryllium
- oxygen
> 1s²2s²2p².
? Trong nhóm IA, từ Li đến Cs, khả năng nhường electron
= tăng dần
- giảm dần
- không đổi
- tăng rồi giảm
> Bán kính tăng, lực hút của hạt nhân với electron ngoài cùng giảm.
? Nguyên tố nào sau đây là phi kim?
= Br (Z = 35)
- Ca (Z = 20)
- Cu (Z = 29)
- Rb (Z = 37)
> Br thuộc nhóm VIIA.
? Oxide nào có tính acid mạnh nhất?
= `Cl2O7`
- `SO3`
- `P2O5`
- `SiO2`
> Trong chu kì 3 tính acid của oxide cao nhất tăng dần.
? Nguyên tử của nguyên tố nào có bán kính nhỏ nhất?
= F
- Cl
- O
- N
> F ở cuối chu kì 2 (không xét Ne).
? Nguyên tố X có Z = 16. X ở nhóm
= VIA
- IVA
- IIA
- VIIIA
> [Ne]3s²3p⁴.
? Nguyên tố có cấu hình electron [Ar]3d⁶4s² thuộc loại
= nguyên tố d, kim loại
- nguyên tố s, kim loại
- nguyên tố p, phi kim
- nguyên tố f, kim loại
> Electron cuối cùng điền vào phân lớp 3d (Fe).
? Hydroxide nào sau đây lưỡng tính?
= `Al(OH)3`
- NaOH
- `Mg(OH)2`
- `H3PO4`
> Tác dụng được với cả acid và base mạnh.
? Chu kì 4 bắt đầu và kết thúc bằng nguyên tố có Z là
= 19 và 36
- 11 và 18
- 19 và 30
- 20 và 36
> K và Kr.
? Nguyên tố nhóm A có 5 electron lớp ngoài cùng có hóa trị cao nhất với oxygen là
= V
- III
- II
- VIII
> Bằng số thứ tự nhóm.
? Trong bảng tuần hoàn, các kim loại mạnh nhất tập trung ở
= góc dưới bên trái
- góc trên bên phải
- cột cuối cùng
- giữa bảng
> Tính kim loại tăng từ trên xuống và giảm từ trái sang phải.
?ds Xét nguyên tố Si (Z = 14).
+ Si thuộc chu kì 3, nhóm IVA. > [Ne]3s²3p².
+ Oxide cao nhất là `SiO2`. > Hóa trị IV.
- Độ âm điện của Si lớn hơn P. > Cùng chu kì, Si đứng trước nên nhỏ hơn.
- Bán kính nguyên tử Si nhỏ hơn C. > Si ở dưới C trong nhóm IVA nên lớn hơn.
?ds Xét bảng tuần hoàn các nguyên tố.
+ Các nguyên tố được xếp theo chiều tăng điện tích hạt nhân. > Nguyên tắc thứ nhất.
- Nhóm A chỉ gồm các nguyên tố khối s. > Gồm khối s và p.
+ Chu kì 7 là chu kì lớn. > Chu kì 4 đến 7 là chu kì lớn.
- Các nguyên tố cùng chu kì có tính chất hóa học giống nhau. > Cùng nhóm A mới có tính chất tương tự.
?tl Cho Na (Z = 11), Si (Z = 14), Cl (Z = 17). Viết cấu hình electron, xác định vị trí và sắp xếp theo chiều tăng độ âm điện.
> Na: [Ne]3s¹, chu kì 3, nhóm IA. Si: [Ne]3s²3p², chu kì 3, nhóm IVA. Cl: [Ne]3s²3p⁵, chu kì 3, nhóm VIIA.<br>Cùng chu kì, độ âm điện tăng dần: Na, Si, Cl.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Nguyên tố X có tổng số hạt p, n, e là 40, số khối 27. Vị trí của X là
= chu kì 3, nhóm IIIA
- chu kì 3, nhóm IA
- chu kì 2, nhóm IIIA
- chu kì 4, nhóm IIIB
> Z = 40 − 27 = 13: Al.
? Ion `X^2-` có cấu hình electron lớp ngoài cùng 3s²3p⁶. Vị trí của X là
= chu kì 3, nhóm VIA
- chu kì 3, nhóm VIIIA
- chu kì 4, nhóm IIA
- chu kì 3, nhóm IVA
> X có 18 − 2 = 16 electron.
? Cho X (Z = 6), Y (Z = 9), T (Z = 14). Thứ tự bán kính nguyên tử tăng dần là
= Y, X, T
- X, Y, T
- T, X, Y
- Y, T, X
> F nhỏ hơn C (chu kì 2); C nhỏ hơn Si (nhóm IVA).
? Hai nguyên tố M và X tạo hợp chất `M2X3`, trong đó M ở chu kì 3, X là oxygen. M là
= Al
- Mg
- Na
- P
> M hóa trị III.
? Cho 9,2 g kim loại kiềm R tác dụng hết với nước thu được 4,958 L `H2` (đkc). R là
= Na
- Li
- K
- Rb
> n(`H2`) = 0,2 mol, n(R) = 0,4 mol, R = 23.
? Công thức chung của oxide cao nhất của nguyên tố có phân lớp ngoài cùng np² là
= `RO2`
- `R2O`
- `RO3`
- `R2O5`
> Cấu hình lớp ngoài cùng ns²np²: nhóm IVA.
? Nguyên tố X thuộc nhóm VIIA, oxide cao nhất có phân tử khối 183. X là
= Cl
- Br
- F
- I
> `X2O7`: 2X + 112 = 183 nên X = 35,5.
? Số nguyên tố ở chu kì 3 có hydroxide là acid là
= 4
- 3
- 5
- 2
> Si, P, S, Cl.
? Hai nguyên tố X và Y đứng kế tiếp trong một chu kì có tổng số electron là 33. X và Y là
= S và Cl
- P và S
- Cl và Ar
- O và Mn
> Z + Z + 1 = 33 nên Z = 16.
? Nguyên tố nào có tính phi kim mạnh nhất trong các nguyên tố C, N, P, Si?
= N
- C
- P
- Si
> N ở phía trên bên phải của nhóm bốn nguyên tố này.
?ds Hai kim loại X, Y nhóm IIA, hai chu kì liên tiếp, có khối lượng hỗn hợp 6,4 g; hòa tan hết trong HCl dư thu được 0,2 mol `H2`.
+ Tổng số mol hai kim loại là 0,2 mol. > Tỉ lệ 1 : 1 với `H2`.
+ Khối lượng mol trung bình là 32 g/mol. > 6,4 : 0,2 = 32.
+ Hai kim loại là Mg và Ca. > 24 và 40.
- Số mol hai kim loại khác nhau. > 24x + 40y = 6,4; x + y = 0,2 cho x = y = 0,1.
?ds Cho X: [Ar]4s¹, Y: [Ar]4s², T: [Ne]3s¹.
+ X và T cùng nhóm. > Nhóm IA.
+ X và Y cùng chu kì. > Chu kì 4.
- Tính kim loại tăng dần theo thứ tự X, Y, T. > X (K) mạnh nhất.
- Y có bán kính nguyên tử lớn hơn X. > Cùng chu kì, Y đứng sau nên nhỏ hơn.
?so Nguyên tố X có Z = 17, Y nằm cùng nhóm ở chu kì kế tiếp. Tính Z của Y. | 35 |
> 17 + 18 = 35.
?so Oxide cao nhất của R nhóm VA chứa 43,66% R về khối lượng. Tính nguyên tử khối của R (làm tròn đến hàng đơn vị). | 31 |
> `R2O5`: 2R : (2R + 80) = 0,4366 nên 2R ≈ 62, R = 31 (P).
?so Cho 8 g oxide MO của kim loại nhóm IIA tác dụng vừa đủ với 0,4 mol HCl. Tính nguyên tử khối của M. | 24 |
> n(MO) = 0,2 mol, M(MO) = 40, M = 24 (Mg).
?so Hợp kim nhẹ chứa hai kim loại A, B kế tiếp nhau trong một chu kì, tổng số đơn vị điện tích hạt nhân là 25. Tính số hiệu nguyên tử của kim loại có tính kim loại mạnh hơn. | 12 |
> Z + Z + 1 = 25 nên Z = 12 (Mg) và 13 (Al). Cùng chu kì, Mg (Z = 12) có tính kim loại mạnh hơn.
?tl Cho 3 nguyên tố: A (Z = 11), B (Z = 13), C (Z = 17). Viết công thức hydroxide cao nhất của chúng, so sánh tính acid, base và viết phương trình phản ứng giữa hydroxide của A với hydroxide của B và của C.
> NaOH: base mạnh; `Al(OH)3`: lưỡng tính; `HClO4`: acid rất mạnh.<br>`NaOH + Al(OH)3 -> NaAlO2 + 2H2O`<br>`NaOH + HClO4 -> NaClO4 + H2O`
# nc | Bài tập vận dụng | Nâng cao | 40
? X và Y là hai nguyên tố cùng chu kì 3. X nhường 1 electron, Y nhận 2 electron để đạt cấu hình khí hiếm. Hợp chất của X, Y và oxygen trong đó Y có hóa trị cao nhất là
= `X2YO4`
- `XYO4`
- `X2YO3`
- `X2Y`
> X là Na, Y là S: `Na2SO4`.
? Tổng số proton của ba nguyên tố X, Y, T thuộc ba ô liên tiếp trong một chu kì là 39. Nguyên tố có tính kim loại mạnh nhất là
= Mg
- Al
- Si
- Na
> 3Z + 3 = 39 nên Z = 12, 13, 14; Mg mạnh nhất.
? Hỗn hợp X gồm hai muối carbonate của hai kim loại nhóm IIA ở hai chu kì liên tiếp. Cho 7,2 g X tác dụng với HCl dư thu được 0,08 mol `CO2`. Hai kim loại là
= Mg và Ca
- Be và Mg
- Ca và Sr
- Sr và Ba
> M trung bình = 7,2 : 0,08 = 90; trừ 60 còn 30: giữa 24 và 40.
?ds X, Y là hai nguyên tố thuộc cùng chu kì 3. Oxide cao nhất của X tác dụng với nước tạo dung dịch làm xanh quỳ tím; của Y tạo dung dịch làm đỏ quỳ tím. Hợp chất của X và Y trong nước không làm đổi màu quỳ tím, tổng số electron hóa trị của X và Y là 8.
+ X là Na. > `Na2O` tan tạo NaOH.
+ Y là Cl. > 8 − 1 = 7 electron hóa trị.
- Hợp chất của X và Y là liên kết giữa hai phi kim. > NaCl là hợp chất của kim loại điển hình với phi kim điển hình.
- Oxide cao nhất của Y là `YO3`. > `Cl2O7`.
?so Một kim loại M nhóm A có hydroxide `M(OH)2` chứa 55,17% oxygen về khối lượng. Tính nguyên tử khối của M. | 24 |
> 32 : (M + 34) = 0,5517 nên M + 34 ≈ 58, M = 24 (Mg).
?so Nguyên tố X chu kì 3 có độ âm điện lớn nhất (không xét khí hiếm), Y chu kì 3 có bán kính lớn nhất. Tính phân tử khối của hợp chất YX (Na = 23, Cl = 35,5). | 58.5 |
> X là Cl, Y là Na: NaCl, 23 + 35,5 = 58,5.
?tl Borax có công thức `Na2B4O7.10H2O`. a) Nêu vị trí của các nguyên tố tạo nên borax (H: Z = 1; B: Z = 5; O: Z = 8; Na: Z = 11). b) Sắp xếp B, O, Na theo chiều bán kính nguyên tử tăng dần và độ âm điện giảm dần.
> a) H: ô 1, chu kì 1, nhóm IA. B: ô 5, chu kì 2, nhóm IIIA. O: ô 8, chu kì 2, nhóm VIA. Na: ô 11, chu kì 3, nhóm IA.<br>b) B và O cùng chu kì 2 nên bán kính O nhỏ hơn B, độ âm điện O lớn hơn B. Na ở chu kì 3, nhóm IA, có nhiều lớp electron hơn, bán kính lớn nhất, độ âm điện nhỏ nhất (dùng Li làm trung gian).<br>Bán kính tăng dần: O, B, Na. Độ âm điện giảm dần: O, B, Na.
""")
