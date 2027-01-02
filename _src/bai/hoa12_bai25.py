from thpt import bai
B = bai("hoa12", 25, "Nguyên tố nhóm IIA", "🦴", """
🎆 | Đơn chất nhóm IIA | Tính khử mạnh, phản ứng với oxygen, nước
🪨 | Hợp chất quan trọng | Đá vôi, vôi, thạch cao; độ tan, màu ngọn lửa
🔍 | Nhận biết ion | Calcium, barium, carbonate, sulfate
🚰 | Nước cứng | Phân loại, tác hại, cách làm mềm
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Đơn chất nhóm IIA
{{bang('Kim loại|Be|Mg|Ca|Sr|Ba;;Bán kính nguyên tử (pm)|112|160|197|215|222;;E° (V)|–1,99|–2,356|–2,84|–2,89|–2,92')}}
: a) Nguyên tử nhóm IIA có [[2|1|3]] electron hóa trị, số oxi hóa đặc trưng là [[+2|+1|+3]].
: b) Từ Be đến Ba, tính khử [[tăng dần|giảm dần]].
: c) Với nước ở nhiệt độ thường: [[Ca, Sr, Ba|Be, Mg|chỉ Be]] phản ứng mạnh, [[Mg|Ba|Ca]] phản ứng rất chậm, [[Be|Ca|Sr]] không phản ứng.
: d) `Ca + 2H2O ->` [[`Ca(OH)2 + H2`|`CaO + H2`|`CaOH + H2`]].
@ Hoạt động 2. Màu ngọn lửa
% Đỏ cam | Đỏ son | Lục
* Hợp chất của calcium :: Đỏ cam
* Hợp chất của strontium :: Đỏ son
* Hợp chất của barium :: Lục
@ Hoạt động 3. Muối carbonate
: a) Ở nhiệt độ cao: `CaCO3 ->[t°]` [[`CaO + CO2`|`Ca + CO2 + O2`|`CaC2 + O2`]].
: b) Tính bền nhiệt của muối carbonate tăng dần từ [[`MgCO3` đến `BaCO3`|`BaCO3` đến `MgCO3`]].
: c) `CaCO3` tan dần trong nước có chứa [[`CO2`|`O2`|`N2`]] do tạo `Ca(HCO3)2`. Phản ứng ngược lại tạo nên [[thạch nhũ|thạch cao|vôi sống]] trong hang động.
@ Hoạt động 4. Nước cứng
: a) Nước cứng là nước chứa nhiều ion [[`Ca^2+, Mg^2+`|`Na^+, K^+`|`Fe^3+, Al^3+`]].
: b) Nước cứng tạm thời chứa anion [[`HCO3^-`|`Cl^-`|`SO4^2-`]].
: c) Nước cứng vĩnh cửu chứa anion [[`Cl^-, SO4^2-`|`HCO3^-`|`OH^-`]].
: d) Đun sôi chỉ làm mất tính cứng [[tạm thời|vĩnh cửu|toàn phần]].
: e) Dùng `Na2CO3`, `Na3PO4` làm mềm được [[cả hai loại nước cứng|chỉ nước cứng tạm thời]].
! nguyên tắc làm mềm nước cứng là làm giảm nồng độ ion `Ca^2+`, `Mg^2+`, bằng phương pháp kết tủa hoặc trao đổi ion.
@@ II. Luyện tập
@ Bài 1. Chọn chất phù hợp
% `CaCO3` | CaO | `Ca(OH)2` | `CaSO4·2H2O`
* Vôi sống :: CaO
* Đá vôi :: `CaCO3`
* Vôi tôi :: `Ca(OH)2`
* Thạch cao sống :: `CaSO4·2H2O`
@w Bài 2. Nhận biết ion
Trình bày cách nhận biết riêng từng ion `Ba^2+`, `CO3^2-`, `SO4^2-` trong ba dung dịch `BaCl2`, `Na2CO3`, `Na2SO4`.
> Nhỏ HCl vào từng mẫu: mẫu sủi bọt khí là `Na2CO3`. Nhỏ dung dịch `Na2CO3` vừa nhận được vào hai mẫu còn lại: mẫu có kết tủa trắng là `BaCl2`, mẫu còn lại là `Na2SO4`.<br>`Na2CO3 + 2HCl -> 2NaCl + CO2 + H2O`; `BaCl2 + Na2CO3 -> BaCO3 + 2NaCl`.
@@ III. Vận dụng
@w Bài 3. Cặn trong ấm nước
Ấm đun nước lâu ngày có lớp cặn trắng cứng ở đáy. Cặn này là gì, hình thành thế nào, tác hại ra sao, tẩy bằng chất gì có sẵn trong bếp?
> Cặn chủ yếu là `CaCO3`, `MgCO3`, sinh ra khi đun nước cứng tạm thời: `Ca(HCO3)2 ->[t°] CaCO3 + CO2 + H2O`. Cặn dẫn nhiệt kém làm tốn điện, ấm nhanh hỏng. Tẩy bằng giấm hoặc nước chanh: ngâm, đun ấm, để một lúc rồi súc sạch: `CaCO3 + 2CH3COOH -> (CH3COO)2Ca + CO2 + H2O`.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Kim loại nào thuộc nhóm IIA?
= Ca
- Na
- Al
- K
> Nhóm IIA gồm Be, Mg, Ca, Sr, Ba, Ra.
? Cấu hình electron lớp ngoài cùng của kim loại nhóm IIA là
= ns²
- ns¹
- ns²np¹
- ns²np²
> Có 2 electron hóa trị.
? Kim loại nào <b>không</b> phản ứng với nước ngay cả khi đun nóng?
= Be
- Ca
- Ba
- Sr
> Be có lớp oxide rất bền bảo vệ.
? Kim loại nào tác dụng mạnh với nước ở nhiệt độ thường?
= Ba
- Mg
- Be
- Zn
> `Ba + 2H2O -> Ba(OH)2 + H2`.
? Hợp chất của barium khi đốt cho ngọn lửa màu
= lục
- đỏ cam
- tím
- vàng
> Calcium cho màu đỏ cam, strontium đỏ son.
? Công thức của vôi tôi là
= `Ca(OH)2`
- CaO
- `CaCO3`
- `CaSO4`
> CaO là vôi sống.
? Nước cứng là nước chứa nhiều ion
= `Ca^2+`, `Mg^2+`
- `Na^+`, `K^+`
- `Cl^-`, `SO4^2-`
- `Fe^2+`, `Fe^3+`
> Nước chứa ít hoặc không chứa hai ion này là nước mềm.
? Nước cứng tạm thời chứa muối nào?
= `Ca(HCO3)2`
- `CaCl2`
- `MgSO4`
- `CaSO4`
> Đun sôi sẽ mất tính cứng.
? Chất có thể làm mềm cả nước cứng tạm thời và vĩnh cửu là
= `Na2CO3`
- NaCl
- HCl
- `CaCl2`
> Kết tủa `Ca^2+`, `Mg^2+` ở dạng muối carbonate.
? Thành phần chính của đá vôi là
= `CaCO3`
- `CaSO4`
- CaO
- `Ca3(PO4)2`
> Đá vôi còn dùng sản xuất vôi sống, xi măng.
? Muối nào của barium không tan trong nước và trong acid mạnh?
= `BaSO4`
- `BaCl2`
- `Ba(NO3)2`
- `BaCO3`
> `BaCO3` không tan trong nước nhưng tan trong acid HCl.
? Nung đá vôi thu được
= CaO và `CO2`
- Ca và `CO2`
- `Ca(OH)2` và CO
- CaO và CO
> `CaCO3 ->[t°] CaO + CO2`.
? Sục từ từ đến dư khí `CO2` vào nước vôi trong, hiện tượng là
= có kết tủa trắng, sau đó kết tủa tan
- có kết tủa trắng không tan
- dung dịch chuyển màu xanh
- không có hiện tượng
> `CaCO3 + CO2 + H2O -> Ca(HCO3)2`.
? Thành phần khoáng chính của men răng, xương là
= hydroxylapatite chứa calcium phosphate
- calcium chloride
- magnesium sulfate
- barium carbonate
> Công thức `Ca10(PO4)6(OH)2`.
? Chất dùng để bó bột khi gãy xương, đúc tượng là
= thạch cao nung
- đá vôi
- vôi sống
- dolomite
> Thạch cao nung trộn với nước thì đông cứng nhanh.
? Phương pháp trao đổi ion làm mềm nước cứng dựa vào
= nhựa cationite giữ `Ca^2+`, `Mg^2+` và nhả `Na^+` hoặc `H^+`
- đun sôi nước để `Ca^2+` bay hơi
- thêm muối calcium vào nước
- lọc nước qua bông để giữ ion
> Thường dùng trong máy lọc nước gia đình.
? Khoáng vật dolomite chứa hai muối nào?
= `CaCO3` và `MgCO3`
- `CaCO3` và `CaSO4`
- `MgCO3` và `BaCO3`
- `Ca3(PO4)2` và `CaF2`
> Dolomite là `CaCO3·MgCO3`; calcite là `CaCO3`.
?ds Xét kim loại nhóm IIA.
+ Đều có 2 electron hóa trị. > Cấu hình ns².
- Đều tác dụng với nước ở nhiệt độ thường. > Be không phản ứng, Mg rất chậm.
+ Tính khử tăng dần từ Be đến Ba. > Bán kính tăng dần.
- Tính khử mạnh hơn kim loại kiềm cùng chu kì. > Yếu hơn.
?ds Xét nước cứng.
+ Làm xà phòng ít bọt, tạo cặn bám vào vải. > Tạo muối calcium của acid béo không tan.
+ Gây đóng cặn trong nồi hơi, ấm đun. > Tốn nhiên liệu, dễ gây nổ nồi hơi.
- Mọi loại nước cứng đều mềm đi khi đun sôi. > Chỉ nước cứng tạm thời.
- Nước mưa là nước cứng. > Nước mưa là nước mềm.
?ds Xét độ tan của một số hợp chất nhóm IIA.
+ Các muối carbonate của Mg, Ca, Sr, Ba đều không tan. > Theo bảng tính tan.
- `BaSO4` tan nhiều trong nước. > Không tan.
+ `Ba(OH)2` tan tốt hơn `Ca(OH)2`. > Độ tan hydroxide tăng từ Mg đến Ba.
+ Các muối nitrate đều tan. > Đúng với mọi muối nitrate.
?tl Viết phương trình chuyển hóa: `CaCO3 -> CaO -> Ca(OH)2 -> CaCO3 -> Ca(HCO3)2`.
> `CaCO3 ->[t°] CaO + CO2`; `CaO + H2O -> Ca(OH)2`; `Ca(OH)2 + CO2 -> CaCO3 + H2O`; `CaCO3 + CO2 + H2O -> Ca(HCO3)2`.
?tl Nêu ba tác hại của nước cứng và hai phương pháp làm mềm nước cứng.
> Tác hại: đóng cặn trong nồi hơi, ấm, đường ống; giặt tốn xà phòng, quần áo mau hỏng; nấu thực phẩm lâu chín, giảm hương vị. Phương pháp: kết tủa (đun sôi, dùng `Ca(OH)2` vừa đủ, `Na2CO3`, `Na3PO4`) và trao đổi ion.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Cho 4 g Ca tác dụng với nước dư, thể tích `H2` (đkc) là
= 2,479 L
- 4,958 L
- 1,2395 L
- 2,24 L
> n(Ca) = 0,1 mol = n(`H2`).
? Sục 0,1 mol `CO2` vào dung dịch chứa 0,15 mol `Ca(OH)2`, khối lượng kết tủa là
= 10 g
- 15 g
- 5 g
- 20 g
> `Ca(OH)2` dư nên n(`CaCO3`) = 0,1 mol.
? Nung 50 g đá vôi chứa 80% `CaCO3` (tạp chất trơ), khối lượng CaO thu được là
= 22,4 g
- 28 g
- 40 g
- 17,6 g
> m(`CaCO3`) = 40 g = 0,4 mol, m(CaO) = 22,4 g.
? Một mẫu nước chứa `Ca^2+`, `Mg^2+`, `HCO3^-`, `Cl^-`, `SO4^2-`. Đây là
= nước cứng toàn phần
- nước cứng tạm thời
- nước cứng vĩnh cửu
- nước mềm
> Có cả `HCO3^-` và `Cl^-`, `SO4^2-`.
? Thuốc thử dùng để nhận ra ion `SO4^2-` trong dung dịch là
= `BaCl2`
- NaCl
- `KNO3`
- HCl
> Tạo kết tủa trắng `BaSO4` không tan trong acid.
? Dãy hydroxide xếp theo độ tan tăng dần là
= `Mg(OH)2`, `Ca(OH)2`, `Ba(OH)2`
- `Ba(OH)2`, `Ca(OH)2`, `Mg(OH)2`
- `Ca(OH)2`, `Mg(OH)2`, `Ba(OH)2`
- `Mg(OH)2`, `Ba(OH)2`, `Ca(OH)2`
> Vì vậy Ba phản ứng với nước mạnh hơn nhiều so với Mg.
? Dùng lượng dư `Ca(OH)2` để làm mềm nước cứng tạm thời thì
= nước vẫn cứng do còn dư ion `Ca^2+`
- nước mềm hoàn toàn
- nước trở thành nước cứng tạm thời hơn
- không có phản ứng
> Vì vậy chỉ dùng lượng vừa đủ.
? Sự tạo thành thạch nhũ trong hang động là do phản ứng
= `Ca(HCO3)2 -> CaCO3 + CO2 + H2O`
- `CaCO3 + CO2 + H2O -> Ca(HCO3)2`
- `CaO + CO2 -> CaCO3`
- `Ca(OH)2 + CO2 -> CaCO3 + H2O`
> Phản ứng ngược lại là sự xâm thực của nước mưa với đá vôi.
? Nung `Mg(NO3)2` ở nhiệt độ cao thu được
= MgO, `NO2`, `O2`
- `Mg(NO2)2`, `O2`
- Mg, `NO2`, `O2`
- MgO, `N2`
> `2Mg(NO3)2 ->[t°] 2MgO + 4NO2 + O2`.
? Cho 100 mL dung dịch `BaCl2` 0,2 M vào dung dịch `Na2SO4` dư, khối lượng kết tủa là (Ba = 137, S = 32)
= 4,66 g
- 2,33 g
- 9,32 g
- 3,94 g
> n = 0,02 mol, m = 0,02·233 = 4,66 g.
?ds Một mẫu nước chứa 0,02 mol `Ca^2+`, 0,01 mol `Mg^2+`, 0,04 mol `HCO3^-`, x mol `Cl^-` trong 1 L.
+ x = 0,02. > 2·0,02 + 2·0,01 = 0,04 + x.
- Là nước cứng tạm thời. > Có cả `HCO3^-` và `Cl^-` nên là nước cứng toàn phần.
+ Đun sôi kĩ vẫn còn tính cứng. > 0,04 mol `HCO3^-` chỉ kết tủa được 0,02 mol ion `M^2+`, còn 0,01 mol.
+ Dùng 0,03 mol `Na2CO3` thì kết tủa vừa đủ các ion `Ca^2+`, `Mg^2+`. > Tổng `M^2+` là 0,03 mol.
?ds Nhiệt phân muối carbonate của nhóm IIA.
+ Sản phẩm là oxide và `CO2`. > `MCO3 -> MO + CO2`.
- `BaCO3` dễ bị phân hủy hơn `MgCO3`. > Độ bền nhiệt tăng dần từ Mg đến Ba.
+ Nung 100 g `CaCO3` hoàn toàn, khối lượng giảm 44 g. > Do `CO2` bay đi.
- Lò nung vôi thủ công không ảnh hưởng đến không khí. > Thải nhiều `CO2`, CO và bụi.
?so Nung hoàn toàn 1 tấn `CaCO3` thu được bao nhiêu kg vôi sống CaO? (Ca = 40, C = 12, O = 16) | 560 | kg
> 1 000·56/100 = 560 kg.
?so Cho 12 g Mg cháy hoàn toàn trong `O2` dư. Khối lượng MgO tạo ra là bao nhiêu gam? (Mg = 24, O = 16) | 20 | g
> n(Mg) = 0,5 mol, m(MgO) = 20 g.
?so Đun sôi kĩ 1 L nước chứa 0,003 mol `Ca(HCO3)2`. Khối lượng kết tủa `CaCO3` tối đa là bao nhiêu gam? | 0.3 | g
> 0,003·100 = 0,3 g.
?so Hòa tan 8,4 g muối carbonate của kim loại nhóm IIA trong HCl dư thu được 0,1 mol `CO2`. Nguyên tử khối của kim loại đó là bao nhiêu? (C = 12, O = 16) | 24 |
> M(muối) = 84, M(kim loại) = 84 – 60 = 24 (Mg).
?tl Sục V lít `CO2` (đkc) vào 500 mL dung dịch `Ca(OH)2` 0,1 M thu được 3 g kết tủa. Tính các giá trị có thể có của V.
> n(`Ca(OH)2`) = 0,05; n(`CaCO3`) = 0,03 mol. Trường hợp 1, `Ca(OH)2` dư: n(`CO2`) = 0,03 mol, V = 0,744 L. Trường hợp 2, kết tủa tan một phần: n(`Ca(HCO3)2`) = 0,02 mol, n(`CO2`) = 0,03 + 0,04 = 0,07 mol, V = 1,735 L.
# nc | Vận dụng, nâng cao | Nâng cao | 30
? Cho 10 g hỗn hợp `CaCO3` và `CaSO4` tác dụng với HCl dư thu được 0,06 mol `CO2`. Phần trăm khối lượng `CaCO3` là
= 60%
- 40%
- 6%
- 30%
> m(`CaCO3`) = 6 g.
? Barium sulfate được uống trước khi chụp X-quang dạ dày mà không gây độc vì
= không tan trong nước và trong acid dạ dày
- không chứa ion `Ba^2+`
- tác dụng với HCl tạo chất không độc
- bị tiêu hóa thành vitamin
> Các muối barium tan như `BaCl2`, kể cả `BaCO3` tan trong acid dạ dày, đều rất độc.
? Hỗn hợp gồm 0,01 mol Ca và 0,02 mol Ba tác dụng hết với nước. Khối lượng hỗn hợp và số mol `H2` thu được lần lượt là (Ca = 40, Ba = 137)
= 3,14 g và 0,03 mol
- 3,42 g và 0,03 mol
- 3,14 g và 0,06 mol
- 1,77 g và 0,03 mol
> m = 0,4 + 2,74 = 3,14 g; n(`H2`) = 0,01 + 0,02 = 0,03 mol.
?ds Một gia đình dùng máy làm mềm nước bằng nhựa cationite dạng `Na^+`. Nước nguồn chứa 2 mmol/L `Ca^2+` và 1 mmol/L `Mg^2+`.
+ Nước sau xử lí chứa thêm 6 mmol/L `Na^+`. > Mỗi ion `M^2+` đổi lấy 2 ion `Na^+`: 2·3 = 6.
+ Hoàn nguyên nhựa bằng dung dịch NaCl đặc. > `Na^+` đẩy `Ca^2+`, `Mg^2+` ra khỏi nhựa.
- Nhựa dùng mãi không cần hoàn nguyên. > Nhựa bão hòa thì mất tác dụng.
- Phương pháp này tạo nhiều kết tủa `CaCO3`. > Không tạo kết tủa.
?so Độ cứng của nước có thể tính bằng số mg `CaCO3` tương ứng với tổng `Ca^2+`, `Mg^2+` trong 1 L. Nước chứa 0,0015 mol/L `Ca^2+` và 0,0005 mol/L `Mg^2+` có độ cứng bao nhiêu mg `CaCO3`/L? | 200 | mg/L
> Tổng 0,002 mol/L, tương ứng 0,002·100 g = 0,2 g = 200 mg.
?tl Bón vôi cho đất chua ngay cùng lúc với phân đạm ammonium là sai. Giải thích bằng phương trình và đề xuất cách làm đúng.
> Vôi tác dụng với muối ammonium: `2NH4^+ + Ca(OH)2 -> Ca^2+ + 2NH3 + 2H2O`, làm mất đạm dưới dạng khí `NH3`. Cách đúng: bón vôi khử chua trước, khoảng một đến hai tuần sau khi đất ổn định mới bón phân đạm.
""")
