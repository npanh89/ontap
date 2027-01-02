from h10 import bai
B = bai(8, "Định luật tuần hoàn. Ý nghĩa của bảng tuần hoàn các nguyên tố hóa học", "🔮", """
📜 | Định luật tuần hoàn | Nội dung và nguyên nhân
🔮 | Từ vị trí suy ra cấu tạo, tính chất | Ô, chu kì, nhóm nói lên điều gì?
🆚 | So sánh tính chất | Với các nguyên tố lân cận
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Định luật tuần hoàn
: a) Tính chất của các nguyên tố và đơn chất, cũng như thành phần và tính chất của các hợp chất tạo nên từ các nguyên tố đó biến đổi [[tuần hoàn|liên tục tăng|liên tục giảm]] theo chiều tăng của [[điện tích hạt nhân|nguyên tử khối|số neutron]].
: b) Những đại lượng biến đổi tuần hoàn gồm [[bán kính nguyên tử, độ âm điện|số proton, số khối|số hiệu nguyên tử]].
: c) Đại lượng không biến đổi tuần hoàn là [[điện tích hạt nhân|độ âm điện|tính kim loại]].
@ Hoạt động 2. Mối liên hệ giữa vị trí và cấu tạo
% Số proton, số electron | Số lớp electron | Số electron lớp ngoài cùng (nhóm A)
* Số thứ tự ô nguyên tố :: Số proton, số electron
* Số thứ tự chu kì :: Số lớp electron
* Số thứ tự nhóm A :: Số electron lớp ngoài cùng (nhóm A)
@ Hoạt động 3. Từ vị trí suy ra tính chất
Nguyên tố sulfur (S) ở ô 16, chu kì 3, nhóm VIA.
: a) Nguyên tử S có [[3|6|16]] lớp electron, [[6|3|16]] electron lớp ngoài cùng, là [[phi kim|kim loại|khí hiếm]].
: b) Hóa trị cao nhất với oxygen là [[VI|II|III]], oxide cao nhất là [[SO₃|SO₂|S₂O₃]], là [[acidic oxide|basic oxide]].
: c) Hydroxide tương ứng là [[H₂SO₄|H₂SO₃|S(OH)₂]], có tính [[acid mạnh|base mạnh]].
: d) Để đạt cấu hình electron của khí hiếm, nguyên tử S cần [[nhận 2 electron|nhường 2 electron|nhận 6 electron]].
! biết vị trí của nguyên tố, ta suy ra được cấu tạo nguyên tử, từ đó dự đoán tính chất, và ngược lại.
@ Hoạt động 4. So sánh với nguyên tố lân cận
: a) Trong chu kì 3: tính phi kim của S [[mạnh hơn|yếu hơn]] P và [[yếu hơn|mạnh hơn]] Cl.
: b) Trong nhóm VIA: tính phi kim của S [[yếu hơn|mạnh hơn]] O và [[mạnh hơn|yếu hơn]] Se.
: c) Tính acid: `H2SO4` [[mạnh hơn|yếu hơn]] `H3PO4`, [[yếu hơn|mạnh hơn]] `HClO4`.
@@ II. Luyện tập
@ Bài 1. Hồ sơ nguyên tố magnesium
Magnesium ở ô 12, chu kì 3, nhóm IIA.
: a) Cấu hình electron: 1s²2s²2p⁶[[3s²|3p²|3s¹3p¹]].
: b) Oxide cao nhất: [[MgO|Mg₂O|MgO₂]]; hydroxide: [[Mg(OH)₂|MgOH|H₂MgO₂]], có tính [[base yếu|acid mạnh|base mạnh]].
: c) Tính kim loại của Mg [[yếu hơn|mạnh hơn]] Na, [[mạnh hơn|yếu hơn]] Al.
@w Bài 2. Dự đoán tính chất
Nguyên tố X có cấu hình electron [Ar]3d¹⁰4s²4p⁵. Không tra cứu, hãy cho biết vị trí, tính chất cơ bản, công thức oxide cao nhất của X và so sánh tính phi kim với Cl (Z = 17).
> 18 + 10 + 2 + 5 = 35 electron: ô 35, chu kì 4, nhóm VIIA, là phi kim (bromine).<br>Oxide cao nhất: `X2O7`.<br>Cùng nhóm VIIA và đứng dưới Cl nên tính phi kim yếu hơn Cl.
@@ III. Vận dụng
@w Bài 3. Calcium và xương
Calcium (Z = 20) là nguyên tố quan trọng của xương. Dựa vào vị trí trong bảng tuần hoàn, hãy cho biết calcium thường tồn tại ở dạng ion nào trong cơ thể và vì sao không thể bổ sung calcium bằng kim loại Ca.
> Ca ở nhóm IIA, có 2 electron lớp ngoài cùng, dễ nhường 2 electron tạo ion `Ca^2+`. Trong cơ thể Ca tồn tại ở dạng `Ca^2+` trong máu và muối calcium phosphate trong xương.<br>Kim loại Ca phản ứng mãnh liệt với nước tạo `Ca(OH)2` có tính kiềm mạnh và khí `H2`, tỏa nhiều nhiệt nên rất nguy hiểm.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Theo định luật tuần hoàn, tính chất của các nguyên tố biến đổi tuần hoàn theo chiều tăng của
= điện tích hạt nhân
- nguyên tử khối
- số neutron
- bán kính nguyên tử
> Đó là nội dung định luật tuần hoàn.
? Đại lượng nào sau đây biến đổi tuần hoàn theo chiều tăng điện tích hạt nhân?
= Số electron lớp ngoài cùng
- Số proton
- Số khối
- Tổng số electron
> Số electron lớp ngoài cùng lặp lại từ 1 đến 8 sau mỗi chu kì.
? Biết nguyên tố ở chu kì 3, nhóm IA có thể suy ra nguyên tử có
= 3 lớp electron và 1 electron lớp ngoài cùng
- 1 lớp electron và 3 electron lớp ngoài cùng
- 3 lớp electron và 3 electron lớp ngoài cùng
- 4 lớp electron và 1 electron lớp ngoài cùng
> Chu kì cho số lớp, nhóm A cho số electron lớp ngoài cùng.
? Nguyên tố ở nhóm VIIA (trừ F) có hóa trị cao nhất với oxygen là
= VII
- I
- V
- VIII
> Bằng số thứ tự nhóm A.
? Nguyên tố K (Z = 19) có tính chất hóa học giống nhất với
= Na (Z = 11)
- Ca (Z = 20)
- Ar (Z = 18)
- Mg (Z = 12)
> Cùng nhóm IA.
? Nguyên tố X ở chu kì 2, nhóm VIA. X là
= oxygen
- sulfur
- carbon
- nitrogen
> 1s²2s²2p⁴, Z = 8.
? Nguyên tố chu kì 3, nhóm IIIA là
= kim loại Al
- phi kim P
- kim loại Mg
- phi kim B
> [Ne]3s²3p¹.
? Hydroxide của nguyên tố chu kì 3, nhóm IA có tính chất
= base mạnh
- base yếu
- lưỡng tính
- acid mạnh
> NaOH.
? Nguyên tố Cl (ô 17) có oxide cao nhất là
= `Cl2O7`
- `Cl2O`
- `ClO2`
- `Cl2O5`
> Hóa trị cao nhất với O là VII.
? Nguyên tố X có Z = 20. Phát biểu đúng là
= X là kim loại, nhường 2 electron khi phản ứng
- X là phi kim, nhận 2 electron khi phản ứng
- X là khí hiếm, bền vững
- X thuộc chu kì 3
> [Ar]4s²: chu kì 4, nhóm IIA.
? Công thức oxide cao nhất của nguyên tố nhóm VA (R) là
= `R2O5`
- `R2O3`
- `RO5`
- `RO2`
> Hóa trị cao nhất với oxygen là V.
? Nguyên nhân của sự biến đổi tuần hoàn tính chất các nguyên tố là
= sự lặp lại cấu hình electron lớp ngoài cùng sau mỗi chu kì
- sự tăng liên tục của nguyên tử khối
- sự tăng liên tục của số lớp electron
- sự giảm liên tục của số neutron
> Cấu hình electron lớp ngoài cùng quyết định tính chất hóa học.
?ds Nguyên tố X ở ô 19 trong bảng tuần hoàn.
+ X thuộc chu kì 4, nhóm IA. > [Ar]4s¹.
+ Oxide cao nhất của X là `X2O`. > Hóa trị I.
- Hydroxide của X có tính acid mạnh. > XOH là base mạnh.
- Tính kim loại của X yếu hơn nguyên tố ô 11. > K mạnh hơn Na.
?ds Nguyên tố P ở ô 15.
+ Có hóa trị cao nhất với oxygen là V. > Nhóm VA.
+ Hydroxide ứng với hóa trị cao nhất là `H3PO4`. > Có tính acid.
- Tính phi kim mạnh hơn S. > P đứng trước S trong chu kì 3.
- Oxide cao nhất là basic oxide. > `P2O5` là acidic oxide.
?tl Phát biểu định luật tuần hoàn và nêu nguyên nhân của sự biến đổi tuần hoàn.
> Tính chất của các nguyên tố và đơn chất, cũng như thành phần và tính chất của các hợp chất tạo nên từ các nguyên tố đó biến đổi tuần hoàn theo chiều tăng của điện tích hạt nhân nguyên tử.<br>Nguyên nhân: sự biến đổi tuần hoàn của cấu hình electron lớp ngoài cùng.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Nguyên tố R ở chu kì 3 có công thức oxide cao nhất `R2O5`. Phát biểu nào đúng?
= R là phosphorus, hydroxide `H3PO4` có tính acid
- R là nitrogen, hydroxide `HNO3` có tính acid
- R là aluminium, hydroxide lưỡng tính
- R là sulfur, hydroxide `H2SO4` có tính acid
> Chu kì 3, nhóm VA.
? Nguyên tố selenium (Se) ở chu kì 4, nhóm VIA. Công thức oxide cao nhất và hydroxide tương ứng là
= `SeO3` và `H2SeO4`
- `SeO2` và `H2SeO3`
- `Se2O3` và `Se(OH)3`
- `SeO3` và `Se(OH)6`
> Tương tự sulfur: `SO3`, `H2SO4`.
? Cho X (Z = 11), Y (Z = 12), T (Z = 19). Thứ tự tính base của hydroxide tăng dần là
= `Y(OH)2`, XOH, TOH
- TOH, XOH, `Y(OH)2`
- XOH, `Y(OH)2`, TOH
- `Y(OH)2`, TOH, XOH
> Mg yếu hơn Na (chu kì 3), Na yếu hơn K (nhóm IA).
? Nguyên tố X có Z = 7, Y có Z = 15. Nhận xét nào đúng?
= X có độ âm điện lớn hơn Y
- X có bán kính nguyên tử lớn hơn Y
- X và Y cùng chu kì
- X có tính phi kim yếu hơn Y
> Cùng nhóm VA, N đứng trên P.
? Nguyên tố X thuộc nhóm VIA, chu kì 3; Y đứng ngay trên X trong cùng nhóm; T đứng ngay sau X trong cùng chu kì. Tính phi kim của X
= yếu hơn cả Y và T
- mạnh hơn cả Y và T
- mạnh hơn Y, yếu hơn T
- yếu hơn Y, mạnh hơn T
> X là S, Y là O, T là Cl.
? Nguyên tử X có tổng số electron là 14. Tính chất nào của X được dự đoán đúng?
= Oxide cao nhất `XO2` là acidic oxide
- X là kim loại điển hình
- X có độ âm điện lớn hơn Cl
- Hydroxide của X là base mạnh
> Si: `SiO2`, `H2SiO3`.
? Nguyên tố có tính chất hóa học tương tự calcium là
= Sr (Z = 38)
- K (Z = 19)
- Sc (Z = 21)
- Kr (Z = 36)
> Sr nằm dưới Ca trong nhóm IIA.
? Cho các tính chất: (1) nguyên tử khối, (2) bán kính nguyên tử, (3) số lớp electron, (4) độ âm điện, (5) tính kim loại, phi kim. Các tính chất biến đổi tuần hoàn là
= (2), (4), (5)
- (1), (2), (3)
- (1), (3)
- (2), (3), (4), (5)
> (1) và (3) tăng dần, không lặp lại.
? Nguyên tố X ở chu kì 4, nhóm IIA; Y ở chu kì 3, nhóm VIIA. Hợp chất tạo bởi X và Y có công thức
= `XY2`
- XY
- `X2Y`
- `X2Y7`
> X nhường 2e, Y nhận 1e: `CaCl2`.
? Dãy nào xếp theo chiều tính acid tăng dần?
= `H2SiO3`, `H3PO4`, `H2SO4`
- `H2SO4`, `H3PO4`, `H2SiO3`
- `H3PO4`, `H2SiO3`, `H2SO4`
- `H2SO4`, `H2SiO3`, `H3PO4`
> Trong chu kì 3 tính acid của hydroxide tăng dần.
?ds Nguyên tố Ba (Z = 56) ở chu kì 6, nhóm IIA.
+ Tính kim loại của Ba mạnh hơn Ca. > Cùng nhóm, Ba đứng dưới.
+ `Ba(OH)2` là base mạnh. > Tính base tăng trong nhóm IIA.
- Ba có 6 electron lớp ngoài cùng. > 2 electron lớp ngoài cùng, 6 lớp electron.
- Ba có độ âm điện lớn hơn Mg. > Độ âm điện giảm dần từ trên xuống.
?ds Cho X: [Ne]3s²3p¹ và Y: [Ne]3s²3p⁵.
+ X tạo oxide `X2O3`, Y tạo oxide cao nhất `Y2O7`. > Nhóm IIIA và VIIA.
- X có bán kính nguyên tử nhỏ hơn Y. > X đứng trước Y nên lớn hơn.
+ Hợp chất của X và Y là `XY3`. > `AlCl3`.
- Hydroxide của X là acid mạnh. > `Al(OH)3` lưỡng tính.
?so Nguyên tố X ở chu kì 3 có oxide cao nhất `XO2`. Tính số hiệu nguyên tử của X. | 14 |
> Hóa trị IV nên X thuộc nhóm IVA: [Ne]3s²3p², Z = 14 (Si).
?so Nguyên tố R thuộc nhóm VA, trong oxide cao nhất R chiếm 25,93% khối lượng. Tính nguyên tử khối của R (làm tròn đến hàng đơn vị). | 14 |
> `R2O5`: 2R : (2R + 80) = 0,2593 nên 2R ≈ 28, R = 14 (N).
?so Cho 4,0 g kim loại X nhóm IIA, chu kì 4 tác dụng với nước dư thu được bao nhiêu mol `H2`? | 0.1 | mol
> X là Ca: n = 4 : 40 = 0,1 mol; `Ca + 2H2O -> Ca(OH)2 + H2` nên n(`H2`) = 0,1 (mol).
?so Trong các nguyên tố Z = 3, 9, 11, 16, 17, 19, 20 có bao nhiêu phi kim? | 3 |
> Có 3 phi kim: F (9), S (16), Cl (17).
?tl Nguyên tố A ở chu kì 3, nhóm VIIA. a) Viết cấu hình electron. b) Viết công thức oxide cao nhất và hydroxide tương ứng. c) So sánh tính phi kim với các nguyên tố lân cận trong chu kì và nhóm.
> a) 1s²2s²2p⁶3s²3p⁵ (Cl, Z = 17).<br>b) `Cl2O7`, `HClO4`.<br>c) Tính phi kim mạnh hơn S (cùng chu kì), yếu hơn F và mạnh hơn Br (cùng nhóm).
?tl Vì sao khi biết tính chất của chlorine ta có thể dự đoán tính chất của iodine?
> Hai nguyên tố cùng nhóm VIIA, đều có 7 electron lớp ngoài cùng nên có tính chất hóa học tương tự: là phi kim, dễ nhận 1 electron, tác dụng với kim loại tạo muối, với hydrogen tạo HX. Iodine đứng dưới nên tính phi kim yếu hơn chlorine.
# nc | Bài tập vận dụng | Nâng cao | 40
? X và Y là hai kim loại kế tiếp nhau trong chu kì 3. Hỗn hợp gồm 0,1 mol X và 0,2 mol Y nặng 7,8 g, tan hết trong dung dịch HCl dư tạo 0,4 mol `H2`. X và Y lần lượt là
= Mg và Al
- Na và Mg
- Al và Mg
- Mg và Na
> 0,1 · 24 + 0,2 · 27 = 7,8 (g); n(`H2`) = 0,1 + 0,3 = 0,4 (mol).
? Nguyên tố R thuộc chu kì 3, oxide cao nhất có phân tử khối 102. Hydroxide của R có tính
= lưỡng tính
- base mạnh
- acid mạnh
- acid yếu
> `Al2O3`: 2 · 27 + 48 = 102. Hydroxide là `Al(OH)3`.
? Hòa tan 11,7 g kim loại X nhóm IA vào nước thu được dung dịch chứa 16,8 g hydroxide. X ở chu kì
= 4
- 3
- 2
- 5
> Tăng 17 g mỗi mol: (16,8 − 11,7) : 17 = 0,3 mol; M = 39: K, chu kì 4.
?ds Ba nguyên tố X, Y, T có Z lần lượt là a, a + 1, a + 2, trong đó X là halogen.
+ Y là khí hiếm. > Ngay sau halogen là khí hiếm.
+ T là kim loại kiềm. > Mở đầu chu kì tiếp theo.
- X và T cùng chu kì. > T ở chu kì kế tiếp.
- Hợp chất của T và X có dạng `TX2`. > T hóa trị I: TX, ví dụ NaF.
?so Hợp chất của kim loại M (nhóm A) với chlorine là `MCl2`, chứa 63,96% Cl về khối lượng. Tính nguyên tử khối của M. | 40 |
> 71 : (M + 71) = 0,6396 nên M + 71 ≈ 111, M = 40 (Ca).
?so Trong hydroxide của kim loại kiềm R, oxygen chiếm 40% khối lượng. Tính nguyên tử khối của R. | 23 |
> 16 : (R + 17) = 0,4 nên R + 17 = 40, R = 23 (Na).
?tl Một nhà khoa học tìm thấy nguyên tố X có đơn chất là kim loại mềm, phản ứng mãnh liệt với nước tạo khí `H2` và dung dịch kiềm; muối chloride có công thức XCl. Dự đoán nhóm của X, công thức oxide, hydroxide và cách bảo quản.
> X có hóa trị I, tính kim loại rất mạnh nên thuộc nhóm IA (kim loại kiềm).<br>Oxide `X2O`, hydroxide XOH (base mạnh).<br>Bảo quản trong dầu hỏa hoặc ống kín, tránh không khí và hơi nước.
?tl Nguyên tố potassium (Z = 19) rất cần cho cây trồng. a) Nêu vị trí của potassium trong bảng tuần hoàn. b) Nêu một số tính chất cơ bản của đơn chất và hợp chất của potassium, so sánh với sodium.
> a) 1s²2s²2p⁶3s²3p⁶4s¹: ô 19, chu kì 4, nhóm IA.<br>b) Là kim loại hoạt động rất mạnh, mạnh hơn sodium (potassium đứng dưới sodium trong nhóm IA); dễ nhường 1 electron tạo `K^+`. Oxide `K2O` là basic oxide, tan trong nước tạo KOH là base mạnh: `K2O + H2O -> 2KOH`.
""")
