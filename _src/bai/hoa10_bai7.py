from h10 import bai
B = bai(7, "Xu hướng biến đổi thành phần và một số tính chất của hợp chất trong một chu kì", "📐", """
🧾 | Oxide cao nhất | Hóa trị cao nhất với oxygen tăng từ 1 đến 7
⚗️ | Tính acid, base | Oxide và hydroxide trong một chu kì
🔎 | Tìm nguyên tố | Từ công thức và thành phần của oxide
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Thành phần oxide và hydroxide chu kì 3
{{bang("Nhóm|IA|IIA|IIIA|IVA|VA|VIA|VIIA;;Oxide cao nhất|Na₂O|MgO|Al₂O₃|SiO₂|P₂O₅|SO₃|Cl₂O₇;;Hydroxide|NaOH|Mg(OH)₂|Al(OH)₃|H₂SiO₃|H₃PO₄|H₂SO₄|HClO₄")}}
: a) Từ Na đến Cl, hóa trị cao nhất trong oxide tăng từ [[I|II|0]] đến [[VII|V|VIII]].
: b) Hóa trị cao nhất của nguyên tố nhóm A (trừ F) với oxygen bằng [[số thứ tự nhóm|số thứ tự chu kì|số lớp electron]].
: c) Oxide cao nhất của nguyên tố R nhóm VA có công thức [[R₂O₅|RO₅|R₅O₂]], nhóm VIA là [[RO₃|R₂O₃|RO₂]].
@ Hoạt động 2. Tính chất của oxide
: a) `Na2O + H2O -> 2NaOH`: `Na2O` là [[basic oxide|acidic oxide|oxide lưỡng tính]].
: b) `SO3 + H2O -> H2SO4`: `SO3` là [[acidic oxide|basic oxide|oxide lưỡng tính]].
: c) `Al2O3` tác dụng được với cả dung dịch HCl và dung dịch NaOH nên là [[oxide lưỡng tính|basic oxide|acidic oxide]].
: d) MgO tan rất ít trong nước (làm quỳ tím chuyển xanh nhạt) nhưng tan trong dung dịch HCl nên là [[basic oxide|acidic oxide]].
@ Hoạt động 3. Xu hướng biến đổi
: a) Trong một chu kì, theo chiều tăng Z, tính base của oxide và hydroxide [[giảm dần|tăng dần]], tính acid [[tăng dần|giảm dần]].
: b) NaOH là base [[mạnh|yếu]], `Mg(OH)2` là base [[yếu|mạnh]], `Al(OH)3` là hydroxide [[lưỡng tính|mạnh]].
: c) `H2SiO3` là acid [[rất yếu|mạnh]], `H3PO4` là acid [[trung bình|rất mạnh]], `H2SO4` là acid mạnh, `HClO4` là acid [[rất mạnh|yếu]].
: d) Nhỏ dung dịch `HNO3` vào dung dịch `Na2CO3` thấy có bọt khí `CO2`, chứng tỏ tính acid của `HNO3` [[mạnh hơn|yếu hơn]] `H2CO3`.
! NaOH → `Mg(OH)2` → `Al(OH)3` → `H2SiO3` → `H3PO4` → `H2SO4` → `HClO4`: tính base giảm, tính acid tăng.
@@ II. Luyện tập
@ Bài 1. Viết công thức
: a) Ca (nhóm IIA): oxide cao nhất [[CaO|Ca₂O|CaO₂]], hydroxide [[Ca(OH)₂|CaOH|H₂CaO₂]].
: b) C (nhóm IVA): oxide cao nhất [[CO₂|CO|C₂O₃]], hydroxide [[H₂CO₃|C(OH)₂|HCO₃]].
: c) N (nhóm VA): oxide cao nhất [[N₂O₅|NO₂|NO]], hydroxide [[HNO₃|HNO₂|N(OH)₃]].
@w Bài 2. Tìm nguyên tố từ oxide
Oxide cao nhất của nguyên tố R có công thức `RO3`, trong đó oxygen chiếm 60% khối lượng. Xác định R.
> 48 : (R + 48) = 0,6 nên R + 48 = 80, R = 32.<br>R là sulfur (S), nhóm VIA.
@@ III. Vận dụng
@w Bài 3. Khử chua đất, xử lí khí thải
Giải thích vì sao người ta dùng CaO (vôi sống) để khử chua đất và dùng dung dịch `Ca(OH)2` để hấp thụ khí `SO2` trong khí thải nhà máy.
> CaO là basic oxide, tan trong nước tạo base `Ca(OH)2`, trung hòa acid trong đất.<br>`SO2` là acidic oxide nên phản ứng với base: `SO2 + Ca(OH)2 -> CaSO3 + H2O`, nhờ đó khí độc được giữ lại.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Trong chu kì 3, hóa trị cao nhất của các nguyên tố trong oxide (từ nhóm IA đến VIIA)
= tăng từ I đến VII
- giảm từ VII đến I
- không đổi
- tăng từ I đến IV rồi giảm
> Ví dụ `Na2O` đến `Cl2O7`.
? Công thức oxide cao nhất của nguyên tố nhóm IVA (R) là
= `RO2`
- RO
- `R2O3`
- `RO4`
> Hóa trị cao nhất là IV.
? Trong một chu kì, theo chiều tăng điện tích hạt nhân, tính acid của oxide cao nhất và hydroxide tương ứng
= tăng dần
- giảm dần
- không đổi
- giảm rồi tăng
> Đồng thời tính base giảm dần.
? Oxide nào sau đây là oxide lưỡng tính?
= `Al2O3`
- `Na2O`
- `SO3`
- MgO
> `Al2O3` tác dụng với cả acid và base.
? Oxide nào tác dụng với nước tạo dung dịch làm quỳ tím hóa xanh?
= `Na2O`
- `P2O5`
- `SO3`
- `Cl2O7`
> `Na2O + H2O -> 2NaOH`.
? Hydroxide nào có tính base mạnh nhất?
= NaOH
- `Mg(OH)2`
- `Al(OH)3`
- `H2SiO3`
> Na đứng đầu chu kì 3.
? Acid mạnh nhất trong dãy `H2SiO3`, `H3PO4`, `H2SO4`, `HClO4` là
= `HClO4`
- `H2SO4`
- `H3PO4`
- `H2SiO3`
> Cl đứng cuối dãy trong chu kì 3.
? Oxide cao nhất của nguyên tố phosphorus là
= `P2O5`
- `P2O3`
- `PO2`
- `PO3`
> P thuộc nhóm VA.
? Công thức hydroxide của magnesium là
= `Mg(OH)2`
- MgOH
- `Mg(OH)3`
- `H2MgO2`
> Mg hóa trị II.
? Khí `SO3` tan trong nước tạo thành
= `H2SO4`
- `H2SO3`
- `H2S`
- `S(OH)6`
> `SO3 + H2O -> H2SO4`.
? Nguyên tố chu kì 3 tạo được oxide cao nhất dạng `R2O7` là
= Cl
- S
- P
- Al
> Hóa trị VII: nhóm VIIA.
? `SiO2` phản ứng được với
= NaOH nóng chảy
- nước ở nhiệt độ thường
- dung dịch HCl
- dung dịch `H2SO4` loãng
> `SiO2` là acidic oxide: `SiO2 + 2NaOH ->[t°] Na2SiO3 + H2O`.
? Cho quỳ tím vào dung dịch thu được khi hòa tan `P2O5` vào nước thì quỳ tím
= hóa đỏ
- hóa xanh
- không đổi màu
- mất màu
> `P2O5 + 3H2O -> 2H3PO4`.
?ds Cho các oxide: `Na2O`, MgO, `Al2O3`, `SiO2`, `P2O5`, `SO3`, `Cl2O7`.
+ Có 2 basic oxide. > `Na2O`, MgO.
- Tất cả đều tan tốt trong nước. > `Al2O3`, `SiO2` không tan, MgO tan rất ít.
+ `Cl2O7` có tính acid mạnh nhất. > Cuối dãy chu kì 3.
- Hóa trị của S trong `SO3` là III. > S hóa trị VI.
?ds Cho phản ứng: (1) `Al2O3 + 6HCl -> 2AlCl3 + 3H2O`; (2) `Al2O3 + 2NaOH -> 2NaAlO2 + H2O`.
+ Ở (1), `Al2O3` thể hiện tính chất của basic oxide. > Tác dụng với acid tạo muối và nước.
+ Ở (2), `Al2O3` thể hiện tính chất của acidic oxide. > Tác dụng với base.
- `Al2O3` là acidic oxide. > Là oxide lưỡng tính.
- Hai phản ứng trên là phản ứng oxi hóa – khử. > Al giữ số oxi hóa +3.
?tl Viết công thức oxide cao nhất và hydroxide tương ứng của các nguyên tố chu kì 2: Li, C, N.
> `Li2O` – LiOH; `CO2` – `H2CO3`; `N2O5` – `HNO3`.
?tl Viết phương trình hóa học của `Na2O`, `SO3`, `P2O5` với nước.
> `Na2O + H2O -> 2NaOH`<br>`SO3 + H2O -> H2SO4`<br>`P2O5 + 3H2O -> 2H3PO4`
# lt | Luyện tập tổng hợp | Trung bình | 45
? Nguyên tố R thuộc nhóm VIA, oxide cao nhất chứa 60% oxygen về khối lượng. R là
= S
- Se
- O
- Cr
> `RO3`: 48 : 0,6 = 80; R = 32.
? Oxide cao nhất của nguyên tố R nhóm VA chứa 56,34% oxygen về khối lượng. R là
= P
- N
- As
- S
> `R2O5`: 80 : (2R + 80) = 0,5634 nên 2R + 80 ≈ 142, R = 31.
? Thứ tự tính base giảm dần là
= NaOH, `Mg(OH)2`, `Al(OH)3`
- `Al(OH)3`, `Mg(OH)2`, NaOH
- `Mg(OH)2`, NaOH, `Al(OH)3`
- NaOH, `Al(OH)3`, `Mg(OH)2`
> Trong chu kì 3, tính base của hydroxide giảm dần.
? So sánh tính base của KOH, NaOH, `Mg(OH)2`:
= KOH mạnh nhất, `Mg(OH)2` yếu nhất
- `Mg(OH)2` mạnh nhất, KOH yếu nhất
- NaOH mạnh nhất, KOH yếu nhất
- ba base mạnh như nhau
> K và Na cùng nhóm: KOH mạnh hơn NaOH; Na và Mg cùng chu kì: NaOH mạnh hơn `Mg(OH)2`.
? Nguyên tố gallium (Ga) ở nhóm IIIA, selenium (Se) ở nhóm VIA. Công thức oxide cao nhất của chúng lần lượt là
= `Ga2O3` và `SeO3`
- `GaO3` và `SeO2`
- `Ga2O3` và `Se2O6`
- GaO và `SeO6`
> Hóa trị cao nhất với oxygen bằng số thứ tự nhóm A: III và VI.
? Cho 4 g oxide cao nhất của nguyên tố X nhóm IIA tác dụng vừa đủ với 0,2 mol HCl. X là
= Mg
- Ca
- Be
- Ba
> n(XO) = 0,1 mol, M = 40, X = 24.
? Chất nào sau đây tác dụng được với cả dung dịch HCl và dung dịch NaOH?
= `Al(OH)3`
- `Mg(OH)2`
- `H2SO4`
- `H2SiO3`
> `Al(OH)3` là hydroxide lưỡng tính.
? Hòa tan 6,2 g `Na2O` vào nước được 500 mL dung dịch. Nồng độ mol của NaOH là
= 0,4 M
- 0,2 M
- 0,1 M
- 0,8 M
> n(`Na2O`) = 0,1 mol, n(NaOH) = 0,2 mol, C = 0,2 : 0,5 = 0,4 (M).
? X, Y, T là ba nguyên tố liên tiếp trong chu kì 3, oxide cao nhất của Y là `P2O5`. Hydroxide của T là
= `H2SO4`
- `H3PO4`
- `H2SiO3`
- `HClO4`
> T đứng ngay sau P là S.
? Oxide X màu trắng, tan trong nước tạo dung dịch làm quỳ hóa đỏ. X có thể là
= `P2O5`
- MgO
- `Na2O`
- `SiO2`
> `P2O5` tan trong nước tạo `H3PO4`. MgO tan rất ít, tạo môi trường base; `SiO2` không tan.
? Cho các oxide `SO3`, CaO, `Al2O3`, `K2O`, `CO2`. Số oxide tác dụng với dung dịch NaOH là
= 3
- 2
- 4
- 5
> `SO3`, `CO2` (acidic oxide) và `Al2O3` (lưỡng tính). CaO, `K2O` chỉ phản ứng với nước trong dung dịch.
?ds Nguyên tố R ở chu kì 3, nhóm VA.
+ Oxide cao nhất của R có phân tử khối 142. > `P2O5`: 2 · 31 + 5 · 16 = 142.
+ Hydroxide tương ứng là acid. > `H3PO4`.
- Oxide của R là basic oxide. > `P2O5` là acidic oxide.
- Tính acid của hydroxide R mạnh hơn `H2SO4`. > S đứng sau P trong chu kì 3 nên `H2SO4` mạnh hơn.
?ds Đốt 3,1 g phosphorus trong oxygen dư, lấy sản phẩm hòa tan hết vào nước.
+ Khối lượng `P2O5` thu được là 7,1 g. > n(P) = 0,1, n(`P2O5`) = 0,05 mol; 0,05 · 142 = 7,1 (g).
- Dung dịch thu được làm quỳ tím hóa xanh. > Tạo `H3PO4` làm quỳ hóa đỏ.
+ Số mol acid tạo thành là 0,1 mol. > 0,05 · 2 = 0,1.
- Khối lượng oxygen đã phản ứng là 3,2 g. > 7,1 − 3,1 = 4 (g).
?so Oxide cao nhất của nguyên tố R nhóm IIIA chứa 47,06% oxygen về khối lượng. Tính nguyên tử khối của R (làm tròn đến hàng đơn vị). | 27 |
> `R2O3`: 48 : (2R + 48) = 0,4706 nên 2R + 48 = 102, R = 27 (Al).
?so Hòa tan 8 g `SO3` vào nước được 200 mL dung dịch. Tính nồng độ mol của `H2SO4`. | 0.5 | M
> n = 8 : 80 = 0,1 mol; C = 0,1 : 0,2 = 0,5 (M).
?so Oxide cao nhất của nguyên tố R nhóm IVA chứa 53,33% oxygen về khối lượng. Tính nguyên tử khối của R. | 28 |
> `RO2`: 32 : (R + 32) = 0,5333 nên R + 32 = 60, R = 28 (Si).
?so Cho 10,2 g `Al2O3` tác dụng vừa đủ với dung dịch HCl 1 M. Tính thể tích dung dịch HCl cần dùng (mL). | 600 | mL
> n(`Al2O3`) = 0,1 mol, n(HCl) = 0,6 mol, V = 0,6 L = 600 mL.
?tl So sánh tính base của `Be(OH)2`, `Mg(OH)2`, NaOH và giải thích dựa vào vị trí trong bảng tuần hoàn.
> Be và Mg cùng nhóm IIA: tính base của hydroxide tăng theo chiều tăng Z nên `Be(OH)2` yếu hơn `Mg(OH)2`.<br>Na và Mg cùng chu kì 3: tính base giảm theo chiều tăng Z nên NaOH mạnh hơn `Mg(OH)2`.<br>Thứ tự tăng dần: `Be(OH)2`, `Mg(OH)2`, NaOH.
?tl Trình bày cách phân biệt ba chất bột trắng: `Na2O`, `P2O5`, MgO chỉ dùng nước và quỳ tím.
> Cho từng chất vào nước: chất hầu như không tan là MgO.<br>Hai chất tan hết: nhúng quỳ tím, dung dịch làm quỳ hóa xanh là NaOH, chất ban đầu `Na2O`; dung dịch làm quỳ hóa đỏ là `H3PO4`, chất ban đầu `P2O5`.
# nc | Bài tập vận dụng | Nâng cao | 40
? Cho các hydroxide: NaOH, `Mg(OH)2`, `Al(OH)3`, `H2SiO3`, `H3PO4`, `H2SO4`. Số chất tác dụng được với dung dịch NaOH là
= 4
- 3
- 5
- 2
> `Al(OH)3` (lưỡng tính) và ba acid `H2SiO3`, `H3PO4`, `H2SO4`.
? Hòa tan hoàn toàn 2,4 g kim loại R hóa trị II vào 100 mL dung dịch HCl 2,5 M thấy HCl còn dư và 2,479 L khí (đkc). Oxide của R là
= MgO
- CaO
- ZnO
- BaO
> n(R) = 0,1 mol, M = 24. HCl ban đầu 0,25 mol, phản ứng 0,2 mol.
? Nguyên tố X chu kì 3, trong oxide cao nhất tỉ lệ số nguyên tử X : O là 1 : 3. Nguyên tố Y đứng ngay trước X. Hydroxide ứng với hóa trị cao nhất của Y là
= `H3PO4`
- `H2SO4`
- `HClO4`
- `H2SiO3`
> `XO3` nên X thuộc nhóm VIA (S); Y là P, nhóm VA.
?ds Cho 3 nguyên tố X, Y, T thuộc chu kì 3. Oxide của X tan trong nước tạo dung dịch làm hồng phenolphthalein, oxide của Y tan trong nước làm đỏ quỳ tím, oxide của T tan được trong cả HCl và NaOH.
+ X có thể là Na. > `Na2O` tạo NaOH.
+ T là Al. > `Al2O3` lưỡng tính.
- Y có điện tích hạt nhân nhỏ hơn T. > Y là phi kim (P, S, Cl) đứng sau Al.
- Thứ tự tăng dần Z là Y, T, X. > X, T, Y.
?so Oxide cao nhất của nguyên tố R nhóm VIIA chứa 38,80% R về khối lượng. Tính nguyên tử khối của R (làm tròn đến hàng phần mười). | 35.5 |
> `R2O7`: 2R : (2R + 112) = 0,388 nên 2R · 0,612 = 43,456; R ≈ 35,5 (Cl).
?so Hòa tan hết 20 g hỗn hợp MgO và CaO cần vừa đủ 0,8 mol HCl. Tính khối lượng MgO (gam). | 6 | g
> 40x + 56y = 20; x + y = 0,4 nên 16y = 4, y = 0,25; x = 0,15; m(MgO) = 6 (g).
?tl Khí thải của nhà máy nhiệt điện chứa `SO2`. Viết chuỗi phản ứng tạo mưa acid từ `SO2` và giải thích vì sao đá vôi bị mưa acid ăn mòn. Đề xuất một oxide rẻ tiền để hấp thụ `SO2`.
> `2SO2 + O2 ->[xt, t°] 2SO3`; `SO3 + H2O -> H2SO4`; acid trong nước mưa phản ứng với đá vôi: `CaCO3 + H2SO4 -> CaSO4 + CO2 + H2O`.<br>Dùng CaO (vôi sống), là basic oxide, rẻ: `CaO + SO2 -> CaSO3`.
?tl Hydroxide cao nhất của R là acid `HRO4` có phân tử khối 100,5. Xác định R và so sánh tính acid với `H2SO4`.
> 1 + R + 64 = 100,5 nên R = 35,5: Cl, acid `HClO4`.<br>Cl đứng sau S trong chu kì 3 nên tính acid của `HClO4` mạnh hơn `H2SO4`.
""")
