from h10 import bai
B = bai(17, "Biến thiên enthalpy trong các phản ứng hóa học", "🔥", """
🌡️ | Phản ứng tỏa nhiệt, thu nhiệt | Nhận biết qua nhiệt độ và dấu của ΔH
📉 | Biến thiên enthalpy | Điều kiện chuẩn, phương trình nhiệt hóa học
🏗️ | Enthalpy tạo thành | Tính ΔH của phản ứng từ nhiệt tạo thành
🔗 | Năng lượng liên kết | Tính ΔH từ liên kết bị phá vỡ và tạo ra
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Phản ứng tỏa nhiệt, phản ứng thu nhiệt
: a) Phản ứng tỏa nhiệt là phản ứng [[giải phóng|hấp thụ]] năng lượng dưới dạng nhiệt, ví dụ [[đốt cháy cồn|nung đá vôi]].
: b) Phản ứng thu nhiệt là phản ứng [[hấp thụ|giải phóng]] năng lượng dưới dạng nhiệt, ví dụ [[nung đá vôi|đốt cháy cồn]].
: c) Cho vôi sống vào nước, nước nóng lên rất mạnh: phản ứng [[tỏa nhiệt|thu nhiệt]].
: d) Hòa viên vitamin C sủi vào cốc nước, nước mát đi: quá trình [[thu nhiệt|tỏa nhiệt]].
@ Hoạt động 2. Biến thiên enthalpy của phản ứng
{{enthalpy("chất phản ứng", "sản phẩm", True, "ΔH = ?")}}
: a) Biến thiên enthalpy (ΔH) là [[nhiệt lượng tỏa ra hoặc thu vào của phản ứng ở áp suất không đổi|nhiệt độ của phản ứng|khối lượng chất tham gia phản ứng]].
: b) Ở hình trên, enthalpy của sản phẩm [[thấp hơn|cao hơn]] của chất phản ứng nên ΔH [[âm|dương]], phản ứng [[tỏa nhiệt|thu nhiệt]].
: c) Với phản ứng thu nhiệt, ΔH [[dương|âm]].
! tỏa nhiệt ΔH âm; thu nhiệt ΔH dương. Giá trị tuyệt đối của ΔH càng lớn thì nhiệt tỏa ra hay thu vào càng nhiều.
@ Hoạt động 3. Điều kiện chuẩn, phương trình nhiệt hóa học
: a) Điều kiện chuẩn: áp suất [[1 bar|1 atm|10 bar]] (với chất khí), nồng độ [[1 mol/L|0,1 mol/L]] (với chất tan) và nhiệt độ thường chọn là [[25 °C (298 K)|0 °C (273 K)|20 °C (293 K)]].
: b) Phương trình nhiệt hóa học là phương trình hóa học có kèm theo [[trạng thái của các chất và giá trị ΔH|chất xúc tác|thời gian phản ứng]].
: c) `CH4(g) + 2O2(g) -> CO2(g) + 2H2O(l)` có ΔH = −890 kJ: đốt 1 mol `CH4` thì [[tỏa ra|thu vào]] [[890 kJ|445 kJ|1 780 kJ]].
: d) Nếu đốt 0,5 mol `CH4` thì nhiệt lượng tỏa ra là [[445 kJ|890 kJ|222,5 kJ]].
! kí hiệu trạng thái: s (rắn), l (lỏng), g (khí), aq (tan trong nước).
@ Hoạt động 4. Enthalpy tạo thành chuẩn
: a) Enthalpy tạo thành của một chất là ΔH của phản ứng tạo thành [[1 mol|1 gam|1 phân tử]] chất đó từ các [[đơn chất bền vững nhất|hợp chất|ion]].
: b) Enthalpy tạo thành chuẩn của đơn chất bền vững (`O2`, `N2`, C graphite...) bằng [[0|1|−1]].
: c) ΔH chuẩn của phản ứng = tổng enthalpy tạo thành của [[sản phẩm|chất đầu]] trừ tổng enthalpy tạo thành của [[chất đầu|sản phẩm]].
! %rH = Σ%fH(sản phẩm) − Σ%fH(chất đầu), nhớ nhân với hệ số của từng chất.
@ Hoạt động 5. Tính theo năng lượng liên kết
: a) Phá vỡ liên kết thì [[cần cung cấp|giải phóng]] năng lượng; hình thành liên kết thì [[giải phóng|cần cung cấp]] năng lượng.
: b) ΔH = tổng năng lượng liên kết của [[chất đầu|sản phẩm]] trừ tổng năng lượng liên kết của [[sản phẩm|chất đầu]] (các chất đều ở thể khí).
: c) Với `H2(g) + Cl2(g) -> 2HCl(g)`, biết E(H–H) = 436, E(Cl–Cl) = 243, E(H–Cl) = 432 kJ/mol: ΔH = 436 + 243 − [[2|1|4]] · 432 = [[−185|+185|+247]] kJ.
! hai công thức ngược thứ tự nhau: theo enthalpy tạo thành lấy sản phẩm trừ chất đầu, theo năng lượng liên kết lấy chất đầu trừ sản phẩm.
@@ II. Luyện tập
@ Bài 1. Tỏa nhiệt hay thu nhiệt?
% Tỏa nhiệt | Thu nhiệt
* Than cháy trong bếp lò :: Tỏa nhiệt
* Nhiệt phân `KClO3` để điều chế `O2` :: Thu nhiệt
* Phản ứng trung hòa giữa NaOH và HCl :: Tỏa nhiệt
* Cây xanh quang hợp :: Thu nhiệt
* Oxi hóa glucose trong cơ thể :: Tỏa nhiệt
@w Bài 2. Tính theo enthalpy tạo thành
Tính %rH của phản ứng `CaCO3(s) -> CaO(s) + CO2(g)`. Cho %fH (kJ/mol): `CaCO3` −1 206,9; CaO −635,1; `CO2` −393,5. Phản ứng tỏa nhiệt hay thu nhiệt?
> %rH = (−635,1) + (−393,5) − (−1 206,9) = +178,3 (kJ).<br>Giá trị dương nên phản ứng thu nhiệt, vì vậy phải cung cấp nhiệt liên tục khi nung vôi.
@w Bài 3. Tính theo năng lượng liên kết
Tính ΔH của phản ứng `N2(g) + 3H2(g) -> 2NH3(g)`. Cho năng lượng liên kết (kJ/mol): N≡N 945; H–H 436; N–H 391.
> ΔH = 945 + 3 · 436 − 2 · 3 · 391 = 2 253 − 2 346 = −93 (kJ).<br>Phản ứng tỏa nhiệt.
@@ III. Vận dụng
@w Bài 4. Túi chườm nóng, túi chườm lạnh
Túi chườm lạnh chứa `NH4NO3` rắn và một túi nước nhỏ. Túi chườm nóng dùng `CaCl2` khan và nước. Khi bóp vỡ túi nước, hãy giải thích vì sao một loại lạnh đi, một loại nóng lên.
> `NH4NO3` tan trong nước là quá trình thu nhiệt (ΔH dương): lấy nhiệt từ nước nên túi lạnh đi.<br>`CaCl2` khan tan trong nước là quá trình tỏa nhiệt (ΔH âm): truyền nhiệt cho nước nên túi nóng lên.
@w Bài 5. So sánh nhiên liệu
Khi đốt cháy hoàn toàn 1 mol propane (`C3H8`) tỏa 2 220 kJ, 1 mol butane (`C4H10`) tỏa 2 878 kJ. Tính nhiệt tỏa ra khi đốt 1 gam mỗi chất và rút ra nhận xét.
> Propane: 2 220 : 44 ≈ 50,5 (kJ/g). Butane: 2 878 : 58 ≈ 49,6 (kJ/g).<br>Tính theo 1 mol thì butane tỏa nhiều nhiệt hơn, nhưng tính theo khối lượng hai chất gần như nhau, propane nhỉnh hơn một chút.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Phản ứng tỏa nhiệt là phản ứng có
= ΔH âm, giải phóng nhiệt ra môi trường
- ΔH dương, giải phóng nhiệt ra môi trường
- ΔH âm, hấp thụ nhiệt từ môi trường
- ΔH dương, hấp thụ nhiệt từ môi trường
> Tỏa nhiệt: enthalpy của hệ giảm nên ΔH âm.
? Quá trình nào sau đây là quá trình thu nhiệt?
= Nung đá vôi thành vôi sống
- Đốt cháy khí gas
- Tôi vôi
- Phản ứng trung hòa acid với base
> Nung vôi cần cung cấp nhiệt liên tục.
? Điều kiện chuẩn của biến thiên enthalpy đối với chất khí là
= áp suất 1 bar, nhiệt độ thường chọn 298 K
- áp suất 1 bar, nhiệt độ thường chọn 273 K
- áp suất 10 bar, nhiệt độ thường chọn 298 K
- áp suất 0 bar, nhiệt độ thường chọn 273 K
> Điều kiện chuẩn: 1 bar, thường chọn 25 °C tức 298 K.
? Đơn vị của enthalpy tạo thành chuẩn thường dùng là
= kJ/mol
- kJ
- g/mol
- mol/L
> Enthalpy tạo thành tính cho 1 mol chất.
? Enthalpy tạo thành chuẩn của chất nào sau đây bằng 0?
= `O2(g)`
- `CO2(g)`
- `H2O(l)`
- NaCl(s)
> Đơn chất ở dạng bền vững nhất có enthalpy tạo thành chuẩn bằng 0.
? Kí hiệu “aq” trong phương trình nhiệt hóa học cho biết chất ở trạng thái
= tan trong nước
- rắn
- lỏng
- khí
> s: rắn, l: lỏng, g: khí, aq: dung dịch trong nước.
? Cho phương trình: `2H2(g) + O2(g) -> 2H2O(l)`, %rH = −571,6 kJ. Phát biểu nào đúng?
= Đốt 2 mol `H2` tỏa ra 571,6 kJ
- Đốt 1 mol `H2` tỏa ra 571,6 kJ
- Đốt 2 mol `H2` thu vào 571,6 kJ
- Tạo 1 mol `H2O` thu vào 285,8 kJ
> Giá trị ΔH ứng với đúng hệ số trong phương trình: 2 mol `H2`.
? Phản ứng nào sau đây có ΔH chính là enthalpy tạo thành của `H2O(l)`?
= `H2(g) + 1/2 O2(g) -> H2O(l)`
- `2H2(g) + O2(g) -> 2H2O(l)`
- `H2(g) + O(g) -> H2O(l)`
- `NaOH(aq) + HCl(aq) -> NaCl(aq) + H2O(l)`
> Tạo 1 mol chất từ các đơn chất bền vững là `H2(g)` và `O2(g)`.
? Khi liên kết hóa học được hình thành, năng lượng được
= giải phóng
- hấp thụ
- giữ nguyên
- chuyển thành khối lượng
> Hình thành liên kết giải phóng năng lượng, phá vỡ liên kết cần năng lượng.
? Với phản ứng thu nhiệt, so với chất đầu thì enthalpy của sản phẩm
= cao hơn
- thấp hơn
- bằng nhau
- luôn bằng 0
> ΔH = H(sản phẩm) − H(chất đầu) dương.
? Công thức tính biến thiên enthalpy chuẩn của phản ứng theo enthalpy tạo thành là
= %rH = Σ%fH(sản phẩm) − Σ%fH(chất đầu)
- %rH = Σ%fH(chất đầu) − Σ%fH(sản phẩm)
- %rH = Σ%fH(sản phẩm) + Σ%fH(chất đầu)
- %rH = Σ%fH(sản phẩm) · Σ%fH(chất đầu)
> Lấy sản phẩm trừ chất đầu, có nhân hệ số.
? Cho phản ứng `N2(g) + O2(g) -> 2NO(g)`, %rH = +180,6 kJ. Phản ứng này
= thu nhiệt, khó xảy ra ở điều kiện thường
- tỏa nhiệt, dễ xảy ra ở điều kiện thường
- không kèm theo sự thay đổi năng lượng
- tỏa nhiệt mạnh nên gây nổ
> ΔH dương nên phản ứng thu nhiệt; cần nhiệt độ rất cao (khoảng 3 000 °C hoặc tia sét).
? Quan sát giản đồ sau. Phản ứng này là phản ứng {{enthalpy("chất đầu", "sản phẩm", False, "ΔH")}}
= thu nhiệt, ΔH dương
- thu nhiệt, ΔH âm
- tỏa nhiệt, ΔH dương
- tỏa nhiệt, ΔH âm
> Mức enthalpy của sản phẩm cao hơn chất đầu.
? Phân tử `CH4` có bao nhiêu liên kết C–H?
= 4
- 1
- 2
- 5
> Nguyên tử C liên kết với 4 nguyên tử H. Khi tính theo năng lượng liên kết phải nhân 4.
? Khi cho NaOH rắn tan vào nước, cốc nước nóng lên. Quá trình này
= tỏa nhiệt
- thu nhiệt
- không có trao đổi nhiệt
- có ΔH dương
> Nước nóng lên vì nhận nhiệt từ quá trình hòa tan.
?ds Xét phản ứng `C(s) + O2(g) -> CO2(g)`, %rH = −393,5 kJ.
+ Phản ứng tỏa nhiệt. > ΔH âm.
+ Enthalpy tạo thành chuẩn của `CO2(g)` là −393,5 kJ/mol (C ở dạng graphite). > Phản ứng tạo 1 mol `CO2` từ các đơn chất bền vững.
- Đốt cháy 0,1 mol C tỏa ra 393,5 kJ. > 0,1 mol tỏa 39,35 kJ.
- Phản ứng phân hủy 1 mol `CO2(g)` thành C(s) và `O2(g)` có ΔH = −393,5 kJ. > Phản ứng ngược lại có ΔH = +393,5 kJ.
?ds Xét các khái niệm về biến thiên enthalpy.
+ ΔH là nhiệt tỏa ra hay thu vào của phản ứng ở áp suất không đổi. > Đúng theo định nghĩa.
- Mọi phản ứng phải đun nóng để khởi đầu đều là phản ứng thu nhiệt. > Đốt than cần mồi lửa nhưng là phản ứng tỏa nhiệt.
+ Giá trị ΔH phụ thuộc vào trạng thái của các chất. > Ví dụ tạo `H2O(l)` tỏa nhiều nhiệt hơn tạo `H2O(g)`.
- Enthalpy tạo thành chuẩn của mọi hợp chất đều âm. > Có hợp chất có giá trị dương, ví dụ NO(g) hoặc `C2H2(g)`.
?ds Cho năng lượng liên kết (kJ/mol): H–F 565; H–Cl 432; H–Br 364; H–I 295.
+ Liên kết H–F bền nhất trong dãy. > Năng lượng liên kết lớn nhất.
- Cần 432 kJ để phá vỡ hết liên kết trong 2 mol HCl(g). > Cần 2 · 432 = 864 kJ.
+ Liên kết H–I dễ bị phá vỡ nhất. > Năng lượng liên kết nhỏ nhất.
- Khi tạo thành 1 mol liên kết H–Br cần cung cấp 364 kJ. > Khi tạo thành liên kết thì giải phóng 364 kJ.
?tl Viết phương trình nhiệt hóa học cho biết: khi 1 mol `C2H5OH(l)` cháy hoàn toàn trong `O2` tạo `CO2(g)` và `H2O(l)` tỏa ra 1 367 kJ ở điều kiện chuẩn.
> `C2H5OH(l) + 3O2(g) -> 2CO2(g) + 3H2O(l)`, %rH = −1 367 kJ.
?tl Vì sao khi nung vôi phải cung cấp nhiệt liên tục, còn khi đốt than chỉ cần mồi lửa ban đầu?
> Nung vôi là phản ứng thu nhiệt, ngừng cấp nhiệt thì phản ứng dừng lại. Đốt than là phản ứng tỏa nhiệt, nhiệt tỏa ra đủ để duy trì phản ứng sau khi đã mồi.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Cho %fH (kJ/mol): CO(g) −110,5; `CO2(g)` −393,5. %rH của phản ứng `2CO(g) + O2(g) -> 2CO2(g)` là
= −566,0 kJ
- −283,0 kJ
- +566,0 kJ
- −1 008,0 kJ
> %rH = 2 · (−393,5) − 2 · (−110,5) − 0 = −566,0 (kJ).
? Cho %rH của phản ứng `H2(g) + I2(g) -> 2HI(g)` là −9,6 kJ. %rH của phản ứng `HI(g) -> 1/2 H2(g) + 1/2 I2(g)` là
= +4,8 kJ
- −4,8 kJ
- +9,6 kJ
- −9,6 kJ
> Đảo chiều thì đổi dấu, hệ số chia đôi thì giá trị chia đôi.
? Đốt cháy hoàn toàn 1,6 g `CH4` (ở điều kiện chuẩn, tạo nước lỏng) tỏa ra 89 kJ. %rH của phản ứng `CH4(g) + 2O2(g) -> CO2(g) + 2H2O(l)` là
= −890 kJ
- −89 kJ
- +890 kJ
- −1 424 kJ
> n(`CH4`) = 0,1 mol tỏa 89 kJ nên 1 mol tỏa 890 kJ.
? Cho năng lượng liên kết (kJ/mol): H–H 436; Br–Br 193; H–Br 364. Biến thiên enthalpy của phản ứng `H2(g) + Br2(g) -> 2HBr(g)` là
= −99 kJ
- +99 kJ
- +265 kJ
- −265 kJ
> ΔH = 436 + 193 − 2 · 364 = −99 (kJ).
? Cho hai phương trình:<br>(1) `H2(g) + 1/2 O2(g) -> H2O(g)`, ΔH = −241,8 kJ<br>(2) `H2(g) + 1/2 O2(g) -> H2O(l)`, ΔH = −285,8 kJ<br>Khi 1 mol hơi nước ngưng tụ thành nước lỏng thì
= tỏa ra 44,0 kJ
- thu vào 44,0 kJ
- tỏa ra 527,6 kJ
- thu vào 527,6 kJ
> ΔH = −285,8 − (−241,8) = −44,0 (kJ).
? Phản ứng nào sau đây tỏa nhiều nhiệt nhất khi 1 mol kim loại phản ứng?
= `Mg(s) + 1/2 O2(g) -> MgO(s)`, ΔH = −601,6 kJ
- `Zn(s) + 1/2 O2(g) -> ZnO(s)`, ΔH = −350,5 kJ
- `Cu(s) + 1/2 O2(g) -> CuO(s)`, ΔH = −157,3 kJ
- `Hg(l) + 1/2 O2(g) -> HgO(s)`, ΔH = −90,8 kJ
> Giá trị tuyệt đối của ΔH âm lớn nhất là 601,6 kJ.
? Cho %fH (kJ/mol): `NH3(g)` −45,9; HCl(g) −92,3; `NH4Cl(s)` −314,4. %rH của phản ứng `NH3(g) + HCl(g) -> NH4Cl(s)` là
= −176,2 kJ
- +176,2 kJ
- −452,6 kJ
- −314,4 kJ
> −314,4 − (−45,9 − 92,3) = −314,4 + 138,2 = −176,2 (kJ).
? Cho 100 mL dung dịch HCl 1 M vào 100 mL dung dịch NaOH 1 M, nhiệt độ tăng từ 25,0 °C lên 31,8 °C. Coi dung dịch có khối lượng 200 g và nhiệt dung riêng 4,2 J/(g·K). Nhiệt lượng tỏa ra khoảng
= 5,7 kJ
- 2,9 kJ
- 57 kJ
- 26,7 kJ
> Q = 200 · 4,2 · 6,8 = 5 712 J ≈ 5,7 kJ.
? Số liên kết cần phá vỡ khi 1 mol `C2H6(g)` bị tách hoàn toàn thành nguyên tử gồm
= 1 mol C–C và 6 mol C–H
- 2 mol C–C và 6 mol C–H
- 1 mol C–C và 3 mol C–H
- 1 mol C=C và 6 mol C–H
> Cấu tạo `CH3–CH3`.
? Cho phản ứng nhiệt nhôm: `2Al(s) + Fe2O3(s) -> Al2O3(s) + 2Fe(s)`. Biết %fH (kJ/mol) của `Fe2O3` là −825,5; `Al2O3` là −1 676,0. Phản ứng này
= tỏa ra 850,5 kJ
- thu vào 850,5 kJ
- tỏa ra 2 501,5 kJ
- tỏa ra 1 676,0 kJ
> %rH = −1 676,0 − (−825,5) = −850,5 (kJ). Nhiệt này đủ làm sắt nóng chảy, dùng để hàn đường ray.
? Phát biểu nào sau đây <b>không</b> đúng?
= Phản ứng có ΔH càng âm thì luôn xảy ra càng nhanh
- Phản ứng tỏa nhiệt có tổng năng lượng liên kết của sản phẩm (khí) lớn hơn của chất đầu (khí)
- Đổi chiều phản ứng thì ΔH đổi dấu
- Nhân đôi hệ số phương trình thì ΔH tăng gấp đôi
> ΔH cho biết nhiệt tỏa ra hay thu vào, không cho biết tốc độ. Nhiều phản ứng tỏa nhiệt mạnh vẫn rất chậm ở nhiệt độ thường.
? Một viên đường glucose chứa 9 g `C6H12O6`. Biết oxi hóa hoàn toàn 1 mol glucose tỏa 2 803 kJ. Năng lượng viên đường cung cấp tối đa khoảng
= 140 kJ
- 280 kJ
- 311 kJ
- 70 kJ
> n = 9 : 180 = 0,05 mol; 0,05 · 2 803 ≈ 140 (kJ).
?ds Cho phản ứng `C2H4(g) + H2(g) -> C2H6(g)`. Năng lượng liên kết (kJ/mol): C=C 611; C–C 347; C–H 414; H–H 436.
+ Liên kết bị phá vỡ gồm 1 mol C=C và 1 mol H–H (bỏ qua các liên kết không đổi). > 4 liên kết C–H trong `C2H4` giữ nguyên.
+ Liên kết mới tạo ra gồm 1 mol C–C và 2 mol C–H. > `C2H6` có 6 liên kết C–H, hơn `C2H4` 2 liên kết.
- ΔH của phản ứng là +128 kJ. > 611 + 436 − 347 − 2 · 414 = −128 (kJ).
- Phản ứng thu nhiệt. > ΔH âm nên tỏa nhiệt.
?ds Cho %fH (kJ/mol): `C3H8(g)` −105,0; `CO2(g)` −393,5; `H2O(l)` −285,8. Xét phản ứng đốt cháy hoàn toàn propane.
+ Phương trình là `C3H8(g) + 5O2(g) -> 3CO2(g) + 4H2O(l)`. > 3 C tạo 3 `CO2`, 8 H tạo 4 `H2O`, cần 10 nguyên tử O.
- %rH = −574,3 kJ. > 3 · (−393,5) + 4 · (−285,8) − (−105,0) = −2 218,7 (kJ).
+ Đốt 8,8 g propane tỏa khoảng 443,7 kJ. > 0,2 mol · 2 218,7 = 443,74 (kJ).
- Enthalpy tạo thành của `O2` phải cộng thêm 5 · 16 kJ. > `O2` là đơn chất bền, giá trị bằng 0.
?so Cho %fH (kJ/mol): `SO2(g)` −296,8; `SO3(g)` −395,7. Tính %rH (kJ) của phản ứng `2SO2(g) + O2(g) -> 2SO3(g)`. | -197.8 | kJ
> 2 · (−395,7) − 2 · (−296,8) = −791,4 + 593,6 = −197,8 (kJ).
?so Cho phản ứng `CaCO3(s) -> CaO(s) + CO2(g)`, %rH = +178,3 kJ. Tính nhiệt lượng (kJ) cần để phân hủy hoàn toàn 50 g `CaCO3`. | 89.15 | kJ
> n = 0,5 mol; Q = 0,5 · 178,3 = 89,15 (kJ).
?so Cho năng lượng liên kết (kJ/mol): H–H 436; O=O 498; O–H 464. Tính ΔH (kJ) của phản ứng `2H2(g) + O2(g) -> 2H2O(g)`. | -486 | kJ
> ΔH = 2 · 436 + 498 − 4 · 464 = 1 370 − 1 856 = −486 (kJ).
?so Đốt cháy hoàn toàn 1 mol butane tỏa 2 878 kJ. Một bình gas mini chứa 232 g butane. Nhiệt lượng tỏa ra khi đốt hết bình là bao nhiêu kJ? | 11512 | kJ
> n = 232 : 58 = 4 mol; Q = 4 · 2 878 = 11 512 (kJ).
?tl Cho %fH (kJ/mol): `CH4(g)` −74,6; `CO2(g)` −393,5; `H2O(l)` −285,8. Tính %rH của phản ứng đốt cháy hoàn toàn 1 mol `CH4` và nhiệt tỏa ra khi đốt 24,79 L `CH4` (đkc).
> `CH4(g) + 2O2(g) -> CO2(g) + 2H2O(l)`<br>%rH = −393,5 + 2 · (−285,8) − (−74,6) = −890,5 (kJ).<br>24,79 L ở đkc là 1 mol `CH4` nên tỏa ra 890,5 kJ.
?tl Cho 50 mL dung dịch `CuSO4` 0,2 M vào cốc xốp, thêm bột Zn dư và khuấy đều, nhiệt độ dung dịch tăng 10 °C. Coi khối lượng dung dịch là 50 g, nhiệt dung riêng 4,2 J/(g·K), bỏ qua mất nhiệt. Tính ΔH của phản ứng `Zn + CuSO4 -> ZnSO4 + Cu` theo thí nghiệm này.
> Q = 50 · 4,2 · 10 = 2 100 J = 2,1 kJ.<br>n(`CuSO4`) = 0,05 · 0,2 = 0,01 mol.<br>Nhiệt độ tăng nên phản ứng tỏa nhiệt: ΔH = −2,1 : 0,01 = −210 (kJ).
# nc | Bài tập vận dụng | Nâng cao | 40
? Cho: (1) `C(s) + O2(g) -> CO2(g)`, ΔH₁ = −393,5 kJ; (2) `CO(g) + 1/2 O2(g) -> CO2(g)`, ΔH₂ = −283,0 kJ. Biến thiên enthalpy của phản ứng `C(s) + 1/2 O2(g) -> CO(g)` là
= −110,5 kJ
- +110,5 kJ
- −676,5 kJ
- −55,25 kJ
> (1) cho biết %fH của `CO2` là −393,5 kJ/mol. Áp dụng cho (2): −283,0 = −393,5 − x nên %fH của CO là x = −110,5 (kJ/mol), cũng là ΔH của phản ứng cần tìm.
? Cần đốt bao nhiêu gam `CH4` (tỏa 890 kJ/mol) để đun 2 kg nước từ 25 °C lên 100 °C? Biết nhiệt dung riêng của nước 4,2 kJ/(kg·K), hiệu suất truyền nhiệt 60%.
= khoảng 18,9 g
- khoảng 11,3 g
- khoảng 6,8 g
- khoảng 31,5 g
> Q(nước) = 2 · 4,2 · 75 = 630 kJ; Q(cần) = 630 : 0,6 = 1 050 kJ; n = 1 050 : 890 ≈ 1,18 mol; m ≈ 18,9 g.
? Biết `N2(g) + 3H2(g) -> 2NH3(g)` có ΔH = −91,8 kJ; E(N≡N) = 945; E(H–H) = 436 kJ/mol. Năng lượng liên kết N–H tính được khoảng
= 390,8 kJ/mol
- 360,2 kJ/mol
- 1 172,4 kJ/mol
- 781,6 kJ/mol
> 945 + 3 · 436 − 6x = −91,8 nên x = 2 344,8 : 6 = 390,8 (kJ/mol).
? Cho %fH của `C2H2(g)` là +227,0; `CO2(g)` −393,5; `H2O(g)` −241,8 (kJ/mol). Nhiệt tỏa ra khi đốt 2,6 g acetylene tạo hơi nước là
= 125,58 kJ
- 80,18 kJ
- 1 255,8 kJ
- 251,16 kJ
> 1 mol: 2 · (−393,5) + (−241,8) − 227,0 = −1 255,8 kJ; 2,6 g là 0,1 mol nên tỏa 125,58 kJ.
?ds Một mẫu cồn khô và một mẫu gas có cùng khối lượng 1 kg. Nhiệt tỏa ra khi đốt: cồn (`C2H5OH`) 1 367 kJ/mol; butane (`C4H10`) 2 878 kJ/mol.
+ Đốt 1 kg butane tỏa khoảng 49 621 kJ. > 1 000 : 58 · 2 878 ≈ 49 621 (kJ).
+ Đốt 1 kg ethanol tỏa khoảng 29 717 kJ. > 1 000 : 46 · 1 367 ≈ 29 717 (kJ).
- Với cùng khối lượng, ethanol tỏa nhiều nhiệt hơn butane. > Butane tỏa gấp khoảng 1,67 lần.
- Đốt 1 kg butane tạo ra ít mol `CO2` hơn đốt 1 kg ethanol. > Butane: 4 · 1 000 : 58 ≈ 69,0 mol; ethanol: 2 · 1 000 : 46 ≈ 43,5 mol.
?so Một gói tự làm nóng thực phẩm chứa CaO. Phản ứng `CaO(s) + H2O(l) -> Ca(OH)2(aq)` có ΔH = −82 kJ. Cần bao nhiêu gam CaO để làm nóng 300 g nước từ 25 °C lên 85 °C? Biết nhiệt dung riêng của nước là 4,1 J/(g·K), toàn bộ nhiệt dùng để làm nóng nước (làm tròn đến hàng phần mười). | 50.4 | g
> Q = 300 · 4,1 · 60 = 73 800 J = 73,8 kJ; n(CaO) = 73,8 : 82 = 0,9 mol; m = 0,9 · 56 = 50,4 (g).
?so Trộn bột Al và `Fe3O4` để hàn đường ray: `8Al(s) + 3Fe3O4(s) -> 4Al2O3(s) + 9Fe(s)`. Biết %fH (kJ/mol) của `Fe3O4` là −1 118,0; `Al2O3` là −1 676,0. Tính %rH (kJ). | -3350 | kJ
> 4 · (−1 676,0) − 3 · (−1 118,0) = −6 704 + 3 354 = −3 350 (kJ).
?tl Một người cần đun sôi 3 L nước (3 kg) từ 20 °C bằng khí hóa lỏng gồm 40% propane và 60% butane về số mol. Nhiệt tỏa ra: propane 2 220 kJ/mol, butane 2 878 kJ/mol. Biết nhiệt dung riêng của nước là 4,2 kJ/(kg·K), hiệu suất sử dụng nhiệt 50%. Tính khối lượng khí cần dùng.
> Q(nước) = 3 · 4,2 · 80 = 1 008 kJ; Q(cần) = 2 016 kJ.<br>1 mol hỗn hợp tỏa: 0,4 · 2 220 + 0,6 · 2 878 = 2 614,8 kJ.<br>n = 2 016 : 2 614,8 ≈ 0,771 mol.<br>M trung bình = 0,4 · 44 + 0,6 · 58 = 52,4 (g/mol). m ≈ 0,771 · 52,4 ≈ 40,4 (g).
?tl Nitroglycerin phân hủy: `4C3H5(ONO2)3(l) -> 12CO2(g) + 10H2O(g) + 6N2(g) + O2(g)`. Biết %fH (kJ/mol): nitroglycerin −370,15; `CO2` −393,5; `H2O(g)` −241,8. Tính %rH và giải thích vì sao chất này là thuốc nổ mạnh.
> %rH = 12 · (−393,5) + 10 · (−241,8) − 4 · (−370,15) = −4 722 − 2 418 + 1 480,6 = −5 659,4 (kJ).<br>Phản ứng tỏa nhiệt rất lớn, đồng thời từ chất lỏng sinh ra lượng lớn khí (29 mol khí từ 4 mol chất lỏng). Khí nóng giãn nở đột ngột, áp suất tăng rất nhanh nên gây nổ.
?tl Dùng năng lượng liên kết để tính ΔH của `CH4(g) + Cl2(g) -> CH3Cl(g) + HCl(g)`. Cho (kJ/mol): C–H 414; Cl–Cl 243; C–Cl 339; H–Cl 432. Phản ứng tỏa hay thu nhiệt?
> Phá vỡ: 1 C–H và 1 Cl–Cl (3 liên kết C–H còn lại không đổi): 414 + 243 = 657 kJ.<br>Tạo thành: 1 C–Cl và 1 H–Cl: 339 + 432 = 771 kJ.<br>ΔH = 657 − 771 = −114 (kJ): phản ứng tỏa nhiệt.
""")
