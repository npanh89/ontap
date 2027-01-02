from h10 import bai
B = bai(14, "Ôn tập chương 3", "🧩", r"""
🧩 | Ba loại liên kết | Ion, cộng hóa trị, hydrogen
⚖️ | Dự đoán bằng độ âm điện | So sánh độ phân cực
🔍 | Từ liên kết đến tính chất | Nhiệt độ sôi, tính tan, tính dẫn điện
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Bảng so sánh
: a) Liên kết ion: lực hút tĩnh điện giữa các [[ion trái dấu|phân tử|electron]], thường gặp giữa [[kim loại và phi kim|hai phi kim|hai kim loại]].
: b) Liên kết cộng hóa trị: tạo bởi các [[cặp electron dùng chung|ion trái dấu|electron tự do]], thường gặp giữa [[các phi kim|kim loại kiềm và halogen]].
: c) Liên kết hydrogen: giữa H (đã liên kết với F, O, N) và nguyên tử [[F, O, N còn cặp electron riêng|C của phân tử khác|kim loại]].
: d) Thứ tự độ bền giảm dần: [[liên kết cộng hóa trị, liên kết hydrogen, tương tác van der Waals|tương tác van der Waals, liên kết hydrogen, liên kết cộng hóa trị|liên kết hydrogen, tương tác van der Waals, liên kết cộng hóa trị]].
@ Hoạt động 2. Từ hiệu độ âm điện đến loại liên kết
: a) Δχ dưới 0,4: liên kết [[cộng hóa trị không phân cực|cộng hóa trị phân cực|ion]].
: b) Δχ từ 0,4 đến dưới 1,7: liên kết [[cộng hóa trị phân cực|cộng hóa trị không phân cực|ion]].
: c) Δχ từ 1,7 trở lên: liên kết [[ion|cộng hóa trị phân cực|cộng hóa trị không phân cực]].
@ Hoạt động 3. Đếm liên kết
: a) `N2` có [[1 σ và 2 π|2 σ và 1 π|3 σ]]; `CO2` có [[2 σ và 2 π|4 σ|1 σ và 3 π]].
: b) `C2H4` có [[5 σ và 1 π|4 σ và 2 π|6 σ]]; `NH3` có [[3 σ|3 π|2 σ và 1 π]].
@@ II. Luyện tập
@ Bài 1. Phân loại
Cho độ âm điện: H 2,20; C 2,55; Br 2,96; Cl 3,16; N 3,04; Ca 1,00.
% Ion | Cộng hóa trị phân cực | Cộng hóa trị không phân cực
* `CaCl2` :: Ion
* `CH4` :: Cộng hóa trị không phân cực
* HBr :: Cộng hóa trị phân cực
* `NH3` :: Cộng hóa trị phân cực
* `Br2` :: Cộng hóa trị không phân cực
@w Bài 2. Oxide của các nguyên tố chu kì 3
Cho dãy `Na2O`, MgO, `Al2O3`, `SiO2`, `P2O5`, `SO3`, `Cl2O7`. Độ âm điện: Na 0,93; Mg 1,31; Al 1,61; Si 1,90; P 2,19; S 2,58; Cl 3,16; O 3,44. Tính hiệu độ âm điện và cho biết loại liên kết, xu hướng phân cực.
> Δχ lần lượt: 2,51; 2,13; 1,83; 1,54; 1,25; 0,86; 0,28.<br>`Na2O`, MgO, `Al2O3`: liên kết ion. `SiO2`, `P2O5`, `SO3`: cộng hóa trị phân cực. `Cl2O7`: cộng hóa trị không phân cực (theo hiệu độ âm điện).<br>Độ phân cực của liên kết giảm dần từ `Na2O` đến `Cl2O7`.
@@ III. Vận dụng
@w Bài 3. Ba lọ mất nhãn
Ba chất rắn màu trắng: muối ăn, đường và nến (paraffin). Dựa vào loại liên kết, đề xuất cách phân biệt an toàn.
> Cho từng chất vào nước: nến không tan (chất không phân cực).<br>Thử tính dẫn điện của hai dung dịch: dung dịch muối ăn dẫn điện (hợp chất ion), dung dịch đường không dẫn điện (chất cộng hóa trị). Không nếm hóa chất trong phòng thí nghiệm.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Dãy nào gồm các chất đều có liên kết ion?
= `K2O`, `CaCl2`, NaF
- HCl, NaCl, KBr
- `Cl2`, `O2`, NaCl
- `H2O`, `CO2`, MgO
> Đều tạo bởi kim loại điển hình và phi kim điển hình.
? Dãy nào gồm các chất đều có liên kết cộng hóa trị không phân cực?
= `H2`, `F2`, `O2`
- `H2`, HF, `O2`
- `N2`, `NH3`, `Cl2`
- `Br2`, HBr, `I2`
> Đều là đơn chất gồm hai nguyên tử giống nhau.
? Phân tử nào có liên kết phân cực mạnh nhất (độ âm điện: H 2,20; P 2,19; O 3,44; C 2,55)?
= `H2O`
- `PH3`
- `C2H6`
- `CH4`
> Hiệu độ âm điện O–H là 1,24, lớn nhất.
? Để đạt octet, nguyên tử sulfur (Z = 16) khi liên kết với hydrogen sẽ
= góp chung 2 electron
- nhường 2 electron
- góp chung 1 electron
- nhận 6 electron
> S có 6 electron hóa trị, tạo `H2S`.
? Ion nào sau đây có cấu hình electron giống Ar?
= `Ca^2+`
- `Mg^2+`
- `F^-`
- `Al^3+`
> 20 − 2 = 18 electron.
? Chất nào sau đây dẫn điện khi nóng chảy?
= NaCl
- Đường
- Iodine
- Nước đá tinh khiết
> Hợp chất ion khi nóng chảy có ion chuyển động tự do.
? Phân tử nào sau đây có cả liên kết σ và liên kết π?
= `C2H2`
- `H2O`
- `NH3`
- HCl
> Liên kết ba C≡C có 2 liên kết π.
? Chất tạo được liên kết hydrogen giữa các phân tử là
= `CH3OH`
- `C2H6`
- `CO2`
- HBr
> Có nhóm O–H.
? Dãy sắp xếp theo chiều tăng dần nhiệt độ sôi là
= `F2`, `Cl2`, `Br2`
- `Br2`, `Cl2`, `F2`
- `Cl2`, `F2`, `Br2`
- `F2`, `Br2`, `Cl2`
> Tương tác van der Waals tăng.
? Công thức nào biểu diễn được cả cặp electron dùng chung (bằng gạch nối) và cặp electron riêng?
= Công thức Lewis
- Công thức phân tử
- Công thức cấu tạo
- Công thức đơn giản nhất
> Công thức cấu tạo không ghi cặp electron riêng.
? Trong tinh thể NaCl, lực giữ các hạt với nhau là
= lực hút tĩnh điện giữa `Na^+` và `Cl^-`
- liên kết hydrogen
- tương tác van der Waals
- các cặp electron dùng chung
> Tinh thể ion.
? Số cặp electron riêng của nguyên tử O trong phân tử `H2O` là
= 2
- 1
- 3
- 4
> 6 electron hóa trị, dùng 2 electron góp chung, còn 4 electron.
?ds Cho các chất NaCl, HCl, `Cl2`.
+ NaCl là chất rắn ở điều kiện thường. > Hợp chất ion.
+ HCl và `Cl2` là chất khí ở điều kiện thường. > Lực hút giữa các phân tử yếu.
- Liên kết trong `Cl2` phân cực hơn trong HCl. > `Cl2` có liên kết không phân cực.
- Trong HCl có ion `H^+` và `Cl^-` liên kết với nhau. > HCl khí gồm các phân tử cộng hóa trị.
?tl Viết công thức Lewis và công thức cấu tạo của `PH3`, `H2O`, `C2H6`.
> `PH3`: P nối đơn với 3 H, còn 1 cặp electron riêng. {{lewis("H:0,1 P:1,1:T H:2,1 H:1,2", "0-1 1-2 1-3")}}`H2O`: O nối đơn với 2 H, còn 2 cặp electron riêng. {{lewis("H:0,0 O:1,0:TB H:2,0", "0-1 1-2")}}`C2H6`: C–C và 6 liên kết C–H, không có cặp electron riêng. {{lewis("H:0,1 C:1,1 C:2,1 H:3,1 H:1,0 H:1,2 H:2,0 H:2,2", "0-1 1-2 2-3 1-4 1-5 2-6 2-7")}}
# lt | Luyện tập tổng hợp | Trung bình | 40
? X có Z = 11, Y có Z = 16. Hợp chất tạo bởi X và Y là
= `X2Y`, liên kết ion
- XY, liên kết ion
- `XY2`, liên kết cộng hóa trị
- `X2Y`, liên kết cộng hóa trị
> `Na2S`.
? A có Z = 6, B có Z = 17. Phân tử `AB4` có
= 4 liên kết đơn
- 2 liên kết đôi
- 4 liên kết ion
- 1 liên kết ba và 1 liên kết đơn
> `CCl4`.
? Cho độ âm điện: Na 0,93; Mg 1,31; Al 1,61; P 2,19; S 2,58; Cl 3,16. Chất có độ phân cực liên kết lớn nhất là
= NaCl
- `MgCl2`
- `AlCl3`
- `PCl3`
> Hiệu độ âm điện 2,23.
? Tổng số liên kết σ trong phân tử `CH3OH` là
= 5
- 4
- 6
- 3
> 3 C–H, 1 C–O, 1 O–H.
? Số electron trong ion `OH^-` là
= 10
- 9
- 8
- 11
> 8 + 1 + 1 = 10.
? Phát biểu nào <b>sai</b>?
= Liên kết π bền hơn liên kết σ.
- Liên kết ba gồm một liên kết σ và hai liên kết π.
- Liên kết đơn luôn là liên kết σ.
- Liên kết đôi gồm một liên kết σ và một liên kết π.
> Liên kết π kém bền hơn liên kết σ.
? Chất X nóng chảy ở 801 °C, tan trong nước tạo dung dịch dẫn điện. Chất Y nóng chảy ở 114 °C, hầu như không tan trong nước. X và Y lần lượt có thể là
= NaCl và `I2`
- `I2` và NaCl
- đường và NaCl
- HCl và `I2`
> X là hợp chất ion, Y là chất cộng hóa trị không phân cực.
? Chất nào sau đây có chứa liên kết cho – nhận?
= `NH4Cl`
- NaCl
- `CH4`
- `H2O`
> Trong ion `NH4^+`.
? Trong các chất `C2H6`, `CH3OH`, `NH3`, số chất tạo được liên kết hydrogen giữa các phân tử của nó là
= 2
- 0
- 1
- 3
> `CH3OH` và `NH3`.
?ds Cho X (Z = 20), Y (Z = 9), T (Z = 7).
+ Hợp chất của X và Y là `XY2` có liên kết ion. > `CaF2`.
+ Phân tử `TY3` có liên kết cộng hóa trị. > `NF3`.
- Phân tử `T2` có liên kết đôi. > `N2` có liên kết ba.
- Ion của X và ion của Y có cùng số electron. > `Ca^2+` có 18, `F^-` có 10.
?ds Cho năng lượng liên kết (kJ/mol): H–F 565; H–Cl 431; H–Br 364; H–I 297.
+ Liên kết H–F bền nhất. > Năng lượng liên kết lớn nhất.
+ Độ bền liên kết H–X giảm dần từ HF đến HI. > Theo số liệu.
- Nhiệt độ sôi của HF cao nhất vì liên kết H–F bền nhất. > Vì giữa các phân tử HF có liên kết hydrogen.
- Phá vỡ 2 mol liên kết H–Cl cần 431 kJ. > Cần 862 kJ.
?so Trong các phân tử `N2`, `O2`, `C2H4`, `C2H2`, `H2O`, `CO2`, có bao nhiêu phân tử có liên kết ba? | 2 |
> Có 2 phân tử: `N2` và `C2H2`.
?so Tổng số cặp electron riêng (chưa liên kết) trong phân tử `Cl2` là bao nhiêu? | 6 |
> Mỗi Cl còn 3 cặp: 2 · 3 = 6.
?so Năng lượng liên kết H–H là 436 kJ/mol. Cần bao nhiêu kJ để phá vỡ hết liên kết trong 2,479 L khí `H2` (đkc)? | 43.6 | kJ
> n = 2,479 : 24,79 = 0,1 mol; 0,1 · 436 = 43,6 (kJ).
?so Tính tổng số electron của các ion trong một đơn vị công thức `CaCl2`. | 54 |
> `Ca^2+` có 18, mỗi `Cl^-` có 18: 18 + 2 · 18 = 54.
?tl Cho các chất `C2H6`, `CH3OH`, `NH3`. Vẽ (mô tả) liên kết hydrogen giữa các phân tử của những chất tạo được liên kết này.
> `CH3OH`: O–H … O, nguyên tử H của nhóm OH phân tử này hút về phía O của phân tử kia.<br>`NH3`: N–H … N, nguyên tử H của phân tử này hút về phía N còn cặp electron riêng của phân tử kia.<br>`C2H6` không tạo được vì H chỉ liên kết với C.
# nc | Bài tập vận dụng | Nâng cao | 30
? X, Y là hai nguyên tố ở chu kì 3; X ở nhóm IA, Y ở nhóm VIIA. T là nguyên tố chu kì 2, nhóm VIIA. So sánh độ phân cực của liên kết trong XY, XT, YT thì lớn nhất là
= XT
- XY
- YT
- bằng nhau
> NaF có hiệu độ âm điện 3,05; NaCl 2,23; ClF 0,82.
? Nhiệt độ nóng chảy của NaCl là 801 °C còn của `SiCl4` là −69 °C. Giải thích đúng là
= NaCl là hợp chất ion, `SiCl4` gồm các phân tử cộng hóa trị
- `SiCl4` có khối lượng phân tử nhỏ hơn NaCl
- liên kết Si–Cl trong phân tử rất yếu
- `SiCl4` có liên kết hydrogen
> Khi `SiCl4` nóng chảy chỉ cần thắng lực hút yếu giữa các phân tử.
?ds Cho phân tử acetylene `C2H2` và ethylene `C2H4`.
+ Mỗi nguyên tử C trong cả hai phân tử đều đạt octet. > Mỗi C có 4 cặp dùng chung.
+ Số liên kết π trong `C2H2` nhiều hơn trong `C2H4`. > 2 so với 1.
- Số liên kết σ trong `C2H2` nhiều hơn trong `C2H4`. > 3 so với 5.
- Liên kết C≡C trong `C2H2` kém bền hơn liên kết C=C. > Liên kết ba có năng lượng liên kết lớn hơn.
?so Hợp chất X tạo bởi hai nguyên tố A (nhóm IIA) và B (nhóm VIIA), trong đó A chiếm 51,28% khối lượng. Biết B là F. Tính nguyên tử khối của A (làm tròn đến hàng đơn vị). | 40 |
> `AF2`: A : (A + 38) = 0,5128 nên A = 19,486 : 0,4872 ≈ 40 (Ca).
?tl Hai nguyên tố X, Y có cấu hình electron lớp ngoài cùng lần lượt là 4s¹ và 3s²3p⁵. Cho biết loại liên kết trong XY, `Y2`, HY và so sánh nhiệt độ nóng chảy của ba chất.
> X là K, Y là Cl.<br>KCl: liên kết ion. `Cl2`: cộng hóa trị không phân cực. HCl: cộng hóa trị phân cực.<br>KCl có nhiệt độ nóng chảy cao nhất vì lực hút tĩnh điện giữa các ion rất mạnh; `Cl2` và HCl gồm các phân tử, lực hút giữa các phân tử yếu nên nhiệt độ nóng chảy thấp, đều là chất khí ở điều kiện thường.
""")
