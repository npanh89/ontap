from h10 import bai
B = bai(11, "Liên kết ion", "🧲", """
⚡ | Ion và sự tạo thành ion | Cation, anion
🧲 | Liên kết ion | Lực hút tĩnh điện giữa các ion trái dấu
🧊 | Tinh thể ion | Cấu trúc và tính chất của hợp chất ion
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Sự tạo thành ion
: a) Nguyên tử kim loại [[nhường|nhận]] electron tạo thành ion mang điện tích [[dương|âm]], gọi là [[cation|anion]].
: b) Nguyên tử phi kim [[nhận|nhường]] electron tạo thành ion mang điện tích [[âm|dương]], gọi là [[anion|cation]].
: c) `Ca ->` [[Ca²⁺ + 2e|Ca²⁻ − 2e|Ca⁺ + 1e]]; `O + 2e ->` [[O²⁻|O²⁺|O⁻]].
: d) Giá trị điện tích của ion bằng [[số electron nhường hoặc nhận|số proton|số neutron]].
@ Hoạt động 2. Sự tạo thành liên kết ion trong NaCl
: a) Na nhường 1 electron cho [[Cl|H|O]], tạo thành hai ion [[Na⁺ và Cl⁻|Na⁻ và Cl⁺|Na²⁺ và Cl²⁻]].
: b) Hai ion mang điện tích [[trái dấu|cùng dấu]] nên hút nhau bằng lực hút [[tĩnh điện|hấp dẫn|từ]], tạo thành liên kết ion.
: c) Liên kết ion thường hình thành giữa [[kim loại điển hình và phi kim điển hình|hai phi kim|hai kim loại]].
! liên kết ion là liên kết được hình thành bởi lực hút tĩnh điện giữa các ion mang điện tích trái dấu.
@ Hoạt động 3. Lập công thức hợp chất ion
Tổng điện tích trong hợp chất bằng 0.
: a) `Mg^2+` và `Cl^-`: [[MgCl₂|MgCl|Mg₂Cl]].
: b) `Al^3+` và `O^2-`: [[Al₂O₃|Al₃O₂|AlO]].
: c) `Na^+` và `SO4^2-`: [[Na₂SO₄|NaSO₄|Na(SO₄)₂]].
: d) `NH4^+` và `NO3^-`: [[NH₄NO₃|(NH₄)₂NO₃|NH₄(NO₃)₂]].
@ Hoạt động 4. Tinh thể ion
{{mang_nacl()}}
: a) Trong tinh thể NaCl, mỗi ion `Na^+` được bao quanh bởi [[6|4|8]] ion `Cl^-` gần nhất (kể cả phía trước và phía sau mặt phẳng hình vẽ).
: b) Ở điều kiện thường, hợp chất ion thường ở thể [[rắn|khí|lỏng]], nhiệt độ nóng chảy và nhiệt độ sôi [[cao|thấp]] vì lực hút giữa các ion [[rất mạnh|rất yếu]].
: c) Hợp chất ion thường [[dễ tan|không tan]] trong nước; [[dẫn điện|không dẫn điện]] khi nóng chảy hoặc tan trong nước, [[không dẫn điện|dẫn điện]] ở trạng thái rắn.
: d) Tinh thể ion cứng nhưng [[giòn|dẻo]], dễ vỡ khi va đập.
@@ II. Luyện tập
@ Bài 1. Hợp chất nào có liên kết ion?
% Có liên kết ion | Không có liên kết ion
* KCl :: Có liên kết ion
* HCl :: Không có liên kết ion
* `CaF2` :: Có liên kết ion
* `CO2` :: Không có liên kết ion
* `Na2O` :: Có liên kết ion
* `N2` :: Không có liên kết ion
@w Bài 2. Mô tả sự tạo thành liên kết
Mô tả sự tạo thành liên kết ion trong phân tử CaO, viết quá trình nhường, nhận electron.
> `Ca -> Ca^2+ + 2e`; `O + 2e -> O^2-`.<br>Nguyên tử Ca nhường 2 electron cho nguyên tử O, tạo thành `Ca^2+` và `O^2-`. Hai ion trái dấu hút nhau bằng lực hút tĩnh điện: `Ca^2+ + O^2- -> CaO`.
@@ III. Vận dụng
@w Bài 3. Vì sao muối ăn giòn?
Khi đập mạnh, hạt muối ăn vỡ vụn chứ không dẹt ra như miếng đồng. Giải thích.
> Trong tinh thể NaCl, các ion dương và âm xếp xen kẽ nhau. Khi bị đập, các lớp ion trượt lên nhau làm các ion cùng dấu đến gần nhau, chúng đẩy nhau mạnh và tinh thể vỡ ra.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Liên kết ion được hình thành bởi
= lực hút tĩnh điện giữa các ion trái dấu
- sự góp chung electron
- lực hút giữa các phân tử
- lực hút giữa electron tự do và ion dương
> Theo định nghĩa liên kết ion.
? Liên kết ion thường hình thành giữa
= kim loại điển hình và phi kim điển hình
- hai phi kim giống nhau
- hai phi kim khác nhau
- hai kim loại
> Kim loại dễ nhường, phi kim dễ nhận electron.
? Khi tạo thành ion, nguyên tử Al
= nhường 3 electron thành `Al^3+`
- nhận 3 electron thành `Al^3-`
- nhường 1 electron thành `Al^+`
- nhận 5 electron
> Al: [Ne]3s²3p¹.
? Hợp chất nào sau đây có liên kết ion?
= `K2O`
- `SO2`
- `NH3`
- `Cl2`
> K là kim loại điển hình, O là phi kim điển hình.
? Ion nào sau đây là cation?
= `Ba^2+`
- `Br^-`
- `S^2-`
- `OH^-`
> Cation mang điện tích dương.
? Ion nào sau đây là ion đa nguyên tử?
= `SO4^2-`
- `Na^+`
- `Cl^-`
- `Mg^2+`
> Gồm nhiều nguyên tử liên kết với nhau.
? Ở điều kiện thường, các hợp chất ion thường ở trạng thái
= rắn
- lỏng
- khí
- hơi
> Lực hút giữa các ion rất mạnh.
? Muối ăn NaCl dẫn điện khi
= nóng chảy hoặc tan trong nước
- ở trạng thái rắn
- ở trạng thái rắn và được nghiền nhỏ
- được làm lạnh
> Khi đó các ion chuyển động tự do.
? Công thức của hợp chất tạo bởi `Ca^2+` và `F^-` là
= `CaF2`
- CaF
- `Ca2F`
- `Ca2F2`
> Tổng điện tích: +2 + 2 · (−1) = 0.
? Trong tinh thể NaCl, xung quanh mỗi ion `Cl^-` có bao nhiêu ion `Na^+` gần nhất?
= 6
- 4
- 8
- 12
> Cấu trúc lập phương của NaCl.
? Trong phân tử MgO, điện tích của các ion là
= `Mg^2+` và `O^2-`
- `Mg^+` và `O^-`
- `Mg^2-` và `O^2+`
- `Mg^3+` và `O^3-`
> Mg nhường 2e, O nhận 2e.
? Phát biểu nào sau đây đúng về hợp chất ion?
= Nhiệt độ nóng chảy cao
- Dễ bay hơi
- Mềm, dễ kéo sợi
- Dẫn điện tốt ở trạng thái rắn
> Do lực hút tĩnh điện mạnh giữa các ion.
? Ion `X^-` có 10 electron. X là
= F
- Ne
- O
- Cl
> 10 − 1 = 9.
?ds Xét sự tạo thành phân tử NaCl.
+ Nguyên tử Na nhường 1 electron. > Trở thành `Na^+`.
+ Ion `Cl^-` có cấu hình giống Ar. > 18 electron.
- Hai nguyên tử góp chung một cặp electron. > Electron được nhường hẳn, không góp chung.
- Ion `Na^+` có nhiều electron hơn nguyên tử Na. > Ít hơn 1 electron.
?ds Xét tính chất của hợp chất ion.
+ Thường tan nhiều trong nước. > Nhiều hợp chất ion như NaCl, KNO₃ tan tốt.
- Nóng chảy ở nhiệt độ thấp dưới 100 °C. > Nhiệt độ nóng chảy cao, NaCl là 801 °C.
+ Dung dịch dẫn được điện. > Có các ion chuyển động tự do.
- Tinh thể gồm các phân tử riêng lẻ. > Tinh thể gồm các ion xếp xen kẽ.
?tl Viết quá trình tạo thành ion và công thức hợp chất tạo bởi: a) K và S; b) Mg và F; c) Al và O.
> a) `K -> K^+ + 1e`; `S + 2e -> S^2-`; `K2S`.<br>b) `Mg -> Mg^2+ + 2e`; `F + 1e -> F^-`; `MgF2`.<br>c) `Al -> Al^3+ + 3e`; `O + 2e -> O^2-`; `Al2O3`.
?tl Vì sao NaCl rắn không dẫn điện nhưng dung dịch NaCl dẫn điện?
> Trong tinh thể rắn, các ion bị giữ chặt ở vị trí cố định. Khi tan trong nước, các ion `Na^+`, `Cl^-` tách ra và chuyển động tự do nên dẫn được điện.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Dãy chất nào đều chứa liên kết ion?
= NaF, CaO, KBr
- HCl, NaCl, `H2O`
- `CO2`, `MgCl2`, `Cl2`
- `NH3`, `K2O`, `CH4`
> Đều tạo bởi kim loại điển hình và phi kim điển hình.
? Cho các ion `Na^+`, `Al^3+`, `SO4^2-`, `NO3^-`. Công thức nào sau đây <b>không</b> đúng?
= `Al(SO4)3`
- `Na2SO4`
- `Al(NO3)3`
- `NaNO3`
> Đúng phải là `Al2(SO4)3`.
? Tổng số electron trong ion `NH4^+` là (N: 7, H: 1)
= 10
- 11
- 9
- 12
> 7 + 4 − 1 = 10.
? Tổng số electron trong ion `CO3^2-` là (C: 6, O: 8)
= 32
- 30
- 28
- 34
> 6 + 24 + 2 = 32.
? Nhiệt độ nóng chảy của MgO (2 852 °C) cao hơn NaCl (801 °C) chủ yếu vì
= điện tích các ion trong MgO lớn hơn
- khối lượng mol của MgO lớn hơn
- MgO có liên kết cộng hóa trị
- NaCl tan trong nước
> Lực hút tĩnh điện tỉ lệ với tích độ lớn điện tích: 2 · 2 so với 1 · 1. Bán kính các ion trong MgO cũng nhỏ hơn.
? Hợp chất ion XY có tổng số electron là 20, số electron của cation bằng của anion. XY có thể là
= NaF
- NaCl
- KF
- KCl
> Mỗi ion có 10 electron: `Na^+` và `F^-` (hoặc MgO).
? X thuộc chu kì 3, nhóm IIA; Y thuộc chu kì 2, nhóm VIIA. Hợp chất ion của X và Y là
= `MgF2`
- NaF
- `MgCl2`
- CaF
> X là Mg, Y là F.
? Hợp chất nào vừa có liên kết ion vừa có liên kết cộng hóa trị?
= `NaNO3`
- NaCl
- `CaF2`
- HCl
> Giữa `Na^+` và `NO3^-` là liên kết ion; trong `NO3^-` có liên kết cộng hóa trị N–O.
? Độ lớn điện tích của ion kim loại nhóm IIA trong hợp chất là
= 2+
- 1+
- 2−
- 3+
> Nhường 2 electron lớp ngoài cùng.
? Cho X (Z = 20), Y (Z = 8). Công thức và loại liên kết là
= XY, liên kết ion
- `X2Y`, liên kết ion
- XY, liên kết cộng hóa trị
- `XY2`, liên kết cộng hóa trị
> CaO.
? Ion `M^+` và `X^2-` đều có cấu hình electron 1s²2s²2p⁶3s²3p⁶. Hợp chất tạo bởi hai ion là
= `K2S`
- `Na2O`
- KCl
- CaS
> M: 19 electron (K); X: 16 electron (S).
?ds Hợp chất ion `M2X`, trong đó mỗi ion đều có 10 electron.
+ M là Na. > `M^+` có 10 electron nên Z = 11.
+ X là O. > `X^2-` có 10 electron nên Z = 8.
- Tổng số proton trong `M2X` là 19. > 11 · 2 + 8 = 30.
- Chất này là chất khí ở điều kiện thường. > `Na2O` là chất rắn.
?ds Cho các chất: KCl, `C6H12O6` (glucose), `MgSO4`, `C2H5OH`.
+ Dung dịch KCl dẫn điện. > Có ion `K^+`, `Cl^-`.
- Dung dịch glucose dẫn điện tốt. > Glucose không phân li thành ion.
+ `MgSO4` là hợp chất ion. > Gồm `Mg^2+` và `SO4^2-`.
- `C2H5OH` có nhiệt độ sôi cao hơn KCl. > `C2H5OH` sôi ở 78 °C, KCl sôi trên 1 400 °C.
?so Tính tổng số electron trong ion `SO4^2-` (S: 16, O: 8). | 50 |
> 16 + 32 + 2 = 50.
?so Khi 4,6 g Na phản ứng hết với `Cl2`, số mol electron Na đã nhường là bao nhiêu? | 0.2 | mol
> n(Na) = 4,6 : 23 = 0,2 mol, mỗi Na nhường 1 electron: 0,2 (mol).
?so Hợp chất ion `MX2` có M là ion `M^2+`, X là ion halide. Biết `MX2` chứa 36,04% M về khối lượng và X là Cl. Tính nguyên tử khối của M (làm tròn đến hàng đơn vị). | 40 |
> M : (M + 71) = 0,3604 nên M = 25,59 : 0,6396 ≈ 40 (Ca).
?so Trong 5,85 g tinh thể NaCl có tổng số mol ion là bao nhiêu? | 0.2 | mol
> n(NaCl) = 0,1 mol gồm 0,1 mol `Na^+` và 0,1 mol `Cl^-`: tổng 0,2 (mol).
?tl Mô tả sự tạo thành liên kết ion trong `MgCl2` từ các nguyên tử Mg (Z = 12) và Cl (Z = 17).
> Mg: [Ne]3s² nhường 2 electron: `Mg -> Mg^2+ + 2e`.<br>Mỗi Cl: [Ne]3s²3p⁵ nhận 1 electron: `Cl + 1e -> Cl^-` (2 nguyên tử Cl).<br>`Mg^2+` hút hai ion `Cl^-` bằng lực hút tĩnh điện tạo `MgCl2`.
?tl Hãy giải thích vì sao nước biển dẫn điện tốt hơn nước cất.
> Nước biển hòa tan nhiều hợp chất ion như NaCl, `MgCl2`, tạo ra nhiều ion chuyển động tự do nên dẫn điện tốt. Nước cất hầu như không có ion nên dẫn điện rất kém.
# nc | Bài tập vận dụng | Nâng cao | 30
? Thứ tự nhiệt độ nóng chảy tăng dần hợp lí của NaF, NaCl, MgO là
= NaCl, NaF, MgO
- MgO, NaF, NaCl
- NaF, MgO, NaCl
- MgO, NaCl, NaF
> Bán kính `F^-` nhỏ hơn `Cl^-` nên NaF bền hơn NaCl; MgO có điện tích ion lớn nhất.
? Một hợp chất ion có công thức `X2Y3`, tổng số proton trong một đơn vị công thức là 50, X thuộc chu kì 3. X và Y là
= Al và O
- Al và S
- Mg và N
- Fe và O
> 2 · 13 + 3 · 8 = 50.
? Ion `XO3^2-` có tổng số electron là 42. X là
= S
- C
- N
- P
> X + 24 + 2 = 42 nên Z = 16.
?ds Muối X gồm cation `NH4^+` và anion `SO4^2-`.
+ Công thức của X là `(NH4)2SO4`. > Hai ion `NH4^+` trung hòa một ion `SO4^2-`.
+ Trong X có cả liên kết ion và liên kết cộng hóa trị. > Liên kết N–H, S–O là cộng hóa trị.
- X là chất khí tan trong nước. > X là chất rắn, dùng làm phân đạm.
- Hòa tan 13,2 g X vào nước được 0,1 mol `NH4^+`. > n(X) = 0,1 mol nên có 0,2 mol `NH4^+`.
?so Hợp chất ion `M2X` có tổng số hạt p, n, e là 92, số hạt mang điện nhiều hơn số hạt không mang điện là 28. Tính tổng số proton trong `M2X`. | 30 |
> 2P + N = 92; 2P − N = 28 nên 4P = 120, P = 30 (`Na2O`).
?tl Cho các ion: `Na^+`, `Mg^2+`, `O^2-`, `Cl^-`. Những ion nào có thể kết hợp với nhau tạo liên kết ion? Viết công thức các hợp chất, tính tổng số electron của các ion trong mỗi đơn vị công thức.
> Chỉ các ion trái dấu kết hợp với nhau, tổng điện tích bằng 0: `Na2O`, NaCl, MgO, `MgCl2`.<br>Số electron: `Na^+`, `Mg^2+`, `O^2-` đều có 10; `Cl^-` có 18.<br>`Na2O`: 30; NaCl: 28; MgO: 20; `MgCl2`: 46.
?tl Một chất rắn X màu trắng, tan trong nước, nóng chảy ở khoảng 770 °C. Một chất rắn Y màu trắng, tan trong nước, nóng chảy ở 146 °C. Chất nào có thể là hợp chất ion? Đề xuất thí nghiệm kiểm tra.
> X có nhiệt độ nóng chảy cao nên có thể là hợp chất ion (ví dụ KCl), Y có thể là hợp chất cộng hóa trị (ví dụ glucose).<br>Kiểm tra: hòa tan mỗi chất vào nước cất, thử tính dẫn điện bằng bộ pin, bóng đèn và hai điện cực. Dung dịch X làm đèn sáng, dung dịch Y không làm đèn sáng.
""")
