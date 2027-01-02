from k9 import bai
B = bai(23, "Alkane", "🔥", """
🔗 | Khái niệm alkane | Chỉ có liên kết đơn
🏷️ | Công thức và tên gọi | Methane, ethane, propane, butane
🔥 | Phản ứng cháy | Tỏa nhiều nhiệt, tạo CO₂ và H₂O
⛽ | Ứng dụng | Làm nhiên liệu
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm hydrocarbon và alkane
Quan sát công thức cấu tạo của methane và propane.{{ct('..H.........H.H.H/..|.........|.|.|/H-C-H.....H-C-C-C-H/..|.........|.|.|/..H.........H.H.H')}}
: a) Hydrocarbon là hợp chất hữu cơ chỉ gồm [[C và H|C, H và O]].
: b) Trong phân tử alkane, các nguyên tử C liên kết với nhau bằng liên kết [[đơn|đôi|ba]], mạch [[hở|vòng]].
: c) Công thức chung của alkane là [[CₙH₂ₙ₊₂|CₙH₂ₙ|CₙH₂ₙ₋₂]] (n là số nguyên dương).
: d) Methane có 1 nguyên tử C nên có [[4|2|6]] nguyên tử H.
@ Hoạt động 2. Tên gọi
% Methane | Ethane | Propane | Butane
* `CH4` :: Methane
* `C4H10` :: Butane
* `C2H6` :: Ethane
* `C3H8` :: Propane
! bốn alkane đầu (từ methane đến butane) là chất khí ở điều kiện thường, không màu, hầu như không tan trong nước, nhẹ hơn nước ở thể lỏng.
@ Hoạt động 3. Phản ứng cháy
: a) `CH4 + 2O2 ->[t°] CO2 +` [[2H₂O|H₂O|2H₂]].
: b) Đốt butane, úp ống nghiệm khô lên ngọn lửa thấy thành ống [[mờ đi vì có hơi nước|có kết tủa trắng|chuyển màu xanh]].
: c) Rót nước vôi trong vào ống nghiệm đó, lắc nhẹ, nước vôi trong [[vẩn đục vì có CO₂|trong suốt|chuyển màu hồng]].
: d) Phản ứng cháy của alkane [[tỏa nhiều nhiệt|thu nhiều nhiệt]] nên alkane dùng làm [[nhiên liệu|chất chống cháy]].
@@ II. Luyện tập
@ Bài 1. Có phải alkane không?
% Alkane | Không phải alkane
* `C6H14` :: Alkane
* `C2H4` :: Không phải alkane
* `C2H5OH` :: Không phải alkane
* `C8H18` :: Alkane
* `C3H6` :: Không phải alkane
@w Bài 2. Viết phương trình đốt cháy
Viết phương trình đốt cháy hoàn toàn ethane, propane, butane.
> `2C2H6 + 7O2 ->[t°] 4CO2 + 6H2O`<br>`C3H8 + 5O2 ->[t°] 3CO2 + 4H2O`<br>`2C4H10 + 13O2 ->[t°] 8CO2 + 10H2O`
@ Bài 3. Tính toán
Đốt hoàn toàn 2,479 L khí methane (đkc).
: a) Số mol `CH4` là [[0,1 mol|0,2 mol|1 mol]], khối lượng `CO2` là [[4,4 g|8,8 g|2,2 g]].
: b) Khối lượng nước là [[3,6 g|1,8 g|5,4 g]].
@@ III. Vận dụng
@w Bài 4. An toàn khi dùng bình gas
Gas đun bếp chứa chủ yếu propane và butane. Vì sao gas rò rỉ thường tích tụ ở sát mặt đất? Khi ngửi thấy mùi gas cần làm gì?
> Propane (44 g/mol), butane (58 g/mol) nặng hơn không khí (29 g/mol) nên lắng xuống thấp. Cần khóa van bình, mở cửa thông thoáng, không bật tắt công tắc điện, không châm lửa, dùng quạt tay, báo người lớn và nơi bán gas. Nhà sản xuất thêm chất có mùi để dễ phát hiện rò rỉ.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Trong phân tử alkane, giữa các nguyên tử C chỉ có
= liên kết đơn
- liên kết đôi
- liên kết ba
- liên kết ion
> Alkane là hydrocarbon mạch hở, chỉ có liên kết đơn.
? Công thức chung của alkane là
= $\mathrm{C}_n\mathrm{H}_{2n+2}$
- $\mathrm{C}_n\mathrm{H}_{2n}$
- $\mathrm{C}_n\mathrm{H}_{2n-2}$
- $\mathrm{C}_n\mathrm{H}_{n}$
> n là số nguyên dương.
? Chất nào là alkane?
= `C3H8`
- `C3H6`
- `C2H4`
- `C2H2`
> 2 · 3 + 2 = 8.
? Tên gọi của `C2H6` là
= ethane
- methane
- propane
- ethylene
> Có hai nguyên tử C.
? Butane có công thức phân tử là
= `C4H10`
- `C4H8`
- `C3H8`
- `C5H12`
> 2 · 4 + 2 = 10.
? Thành phần chính của khí thiên nhiên là
= methane
- ethane
- propane
- butane
> Methane cũng có trong biogas.
? Đốt cháy hoàn toàn alkane thu được
= `CO2` và `H2O`
- C và `H2`
- CO và `H2`
- `CO2` và `H2`
> Phản ứng tỏa nhiệt.
? Ở điều kiện thường, methane là
= chất khí không màu, không mùi
- chất lỏng không màu
- chất rắn màu trắng
- chất khí màu vàng lục
> Ít tan trong nước, nhẹ hơn không khí.
? Alkane có 5 nguyên tử C có số nguyên tử H là
= 12
- 10
- 8
- 14
> 2 · 5 + 2.
? Ứng dụng phổ biến của propane và butane là
= làm nhiên liệu trong bình gas
- làm phân bón
- khử trùng nước
- làm chất dẫn điện
> Khí dầu mỏ hóa lỏng LPG.
? Trong phân tử methane, nguyên tử C liên kết với
= 4 nguyên tử H
- 2 nguyên tử H
- 3 nguyên tử H
- 1 nguyên tử H
> Bốn liên kết đơn C–H.
? So với không khí, khí methane
= nhẹ hơn
- nặng hơn
- nặng bằng
- nặng gấp đôi
> 16 nhỏ hơn 29.
? Hóa chất để nhận biết `CO2` trong sản phẩm đốt alkane là
= nước vôi trong
- dung dịch HCl
- dung dịch NaCl
- nước cất
> Tạo kết tủa CaCO₃.
? Phương trình đốt methane đúng là
= `CH4 + 2O2 ->[t°] CO2 + 2H2O`
- `CH4 + O2 ->[t°] CO2 + H2O`
- `CH4 + O2 ->[t°] C + 2H2O`
- `2CH4 + O2 ->[t°] 2CO2 + 4H2`
> Cân bằng đủ C, H, O.
? Khi alkane cháy thiếu oxygen có thể tạo ra khí độc là
= CO
- `N2`
- `H2`
- `O2`
> Cần thông thoáng khi dùng bếp gas.
?ds Xét alkane.
+ Là hydrocarbon mạch hở. > Chỉ có liên kết đơn.
- `C6H12` là alkane. > Alkane 6 C là C₆H₁₄.
+ Cháy tỏa nhiều nhiệt. > Dùng làm nhiên liệu.
- Tan tốt trong nước. > Hầu như không tan.
?ds Xét phản ứng đốt butane.
+ Sản phẩm có hơi nước. > Làm mờ ống nghiệm khô.
+ Sản phẩm làm đục nước vôi trong. > CO₂.
- Phản ứng thu nhiệt. > Tỏa nhiệt.
+ Cần đủ oxygen để cháy hoàn toàn. > Tránh tạo CO.
?ds Xét bình gas gia đình.
+ Chứa propane và butane hóa lỏng. > Nén ở áp suất cao.
- Khí rò rỉ bay lên trần nhà. > Nặng hơn không khí, lắng xuống.
+ Nên đặt bình ở nơi thoáng khí. > Giảm nguy cơ cháy nổ.
- Khi ngửi thấy mùi gas nên bật quạt điện ngay. > Tia lửa điện gây nổ.
?tl Alkane là gì? Viết công thức phân tử, tên của bốn alkane đầu tiên.
> Alkane là hydrocarbon mạch hở, phân tử chỉ có liên kết đơn. `CH4` methane, `C2H6` ethane, `C3H8` propane, `C4H10` butane.
?tl Mô tả thí nghiệm đốt butane và cách nhận biết sản phẩm.
> Dẫn khí butane từ bật lửa vào đầu ống dẫn, châm lửa. Úp ống nghiệm khô lên ngọn lửa: thành ống mờ do hơi nước. Xoay ống lại, rót nước vôi trong, lắc nhẹ: vẩn đục do CO₂. `2C4H10 + 13O2 ->[t°] 8CO2 + 10H2O`.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Đốt hoàn toàn 1,6 g `CH4`, khối lượng `CO2` là
= 4,4 g
- 2,2 g
- 8,8 g
- 3,6 g
> 0,1 mol.
? Đốt 0,1 mol `C3H8` cần thể tích `O2` (đkc) là
= 12,395 L
- 2,479 L
- 11,2 L
- 7,437 L
> 0,5 · 24,79.
? Hệ số của `O2` trong phương trình đốt butane (hệ số nguyên tối giản) là
= 13
- 6
- 8
- 10
> 2C₄H₁₀ + 13O₂.
? Alkane X có khối lượng mol 44 g/mol. X là
= `C3H8`
- `C2H6`
- `C4H10`
- `CH4`
> 14n + 2 = 44.
? Alkane có phần trăm khối lượng C là 80% là
= `C2H6`
- `CH4`
- `C3H8`
- `C4H10`
> 24 : 30.
? Đốt cháy hoàn toàn 0,1 mol propane thu được số mol nước là
= 0,4 mol
- 0,3 mol
- 0,8 mol
- 0,1 mol
> `C3H8 + 5O2 ->[t°] 3CO2 + 4H2O`.
? Trong các khí methane, ethane, propane, butane, số khí nặng hơn không khí (M = 29) là
= 3
- 1
- 2
- 4
> Trừ methane.
? Số công thức cấu tạo của `C4H10` là
= 2
- 1
- 3
- 4
> Butane và 2-methylpropane.
? Đốt 1 mol `CH4` tỏa 890 kJ. Đốt 8 g `CH4` tỏa
= 445 kJ
- 890 kJ
- 1 780 kJ
- 222,5 kJ
> 0,5 mol.
? Thu khí methane trong phòng thí nghiệm bằng cách đẩy nước vì methane
= hầu như không tan trong nước
- tan nhiều trong nước
- nặng hơn nước
- phản ứng với nước
> Cũng có thể úp ngược bình vì nhẹ hơn không khí.
? Để đốt 1 thể tích methane cần bao nhiêu thể tích không khí (`O2` chiếm 20%)?
= 10
- 2
- 5
- 20
> 2 thể tích O₂ : 0,2.
? Hỗn hợp 0,1 mol `CH4` và 0,1 mol `C2H6` cháy hoàn toàn tạo số mol `CO2` là
= 0,3
- 0,2
- 0,4
- 0,1
> 0,1 + 0,2.
?ds Đốt hoàn toàn 5,8 g butane. (C = 12, H = 1)
+ Số mol butane là 0,1. > 5,8 : 58.
+ Thu được 17,6 g `CO2`. > 0,4 · 44.
- Thu được 18 g nước. > 0,5 · 18 = 9 g.
+ Cần 0,65 mol `O2`. > 0,1 · 6,5.
?ds So sánh methane và propane khi đốt: 1 mol `CH4` tỏa 890 kJ, 1 mol `C3H8` tỏa 2 220 kJ.
+ Đốt 1 g methane tỏa khoảng 55,6 kJ. > 890 : 16.
+ Đốt 1 g propane tỏa khoảng 50,5 kJ. > 2 220 : 44.
- Với cùng khối lượng, propane tỏa nhiệt nhiều hơn. > Methane nhiều hơn.
+ Với cùng thể tích khí (cùng điều kiện), propane tỏa nhiệt nhiều hơn. > Cùng số mol.
?so Đốt hoàn toàn 4,958 L khí ethane (đkc) tạo ra bao nhiêu gam nước? | 10.8 | g
> 0,2 mol tạo 0,6 mol H₂O: 0,6 · 18 = 10,8.
?so Alkane X có 14 nguyên tử H. Số nguyên tử C trong X là bao nhiêu? | 6 | nguyên tử
> 2n + 2 = 14 nên n = 6.
?so Phần trăm khối lượng hydrogen trong methane là bao nhiêu? | 25 | %
> 4 : 16 = 25%.
?so Để tỏa 4 450 kJ cần đốt bao nhiêu gam methane, biết 1 mol tỏa 890 kJ? | 80 | g
> 5 mol · 16 = 80.
?tl Đốt cháy hoàn toàn 4,4 g propane. a) Viết phương trình hóa học. b) Tính thể tích khí oxygen (đkc) cần dùng. c) Tính khối lượng CO₂ và nước tạo thành.
> a) `C3H8 + 5O2 ->[t°] 3CO2 + 4H2O`.<br>b) n(propane) = 0,1 mol; n(O₂) = 0,5 mol; V = 12,395 L.<br>c) m(CO₂) = 0,3 · 44 = 13,2 g; m(nước) = 0,4 · 18 = 7,2 g.
?tl Viết công thức phân tử, công thức cấu tạo thu gọn của methane, ethane, propane và butane mạch không phân nhánh. Nhận xét sự khác nhau về thành phần phân tử giữa hai alkane liên tiếp.
> Methane `CH4`; ethane `C2H6`, `CH3-CH3`; propane `C3H8`, `CH3-CH2-CH3`; butane `C4H10`, `CH3-CH2-CH2-CH3`.<br>Hai alkane liên tiếp hơn kém nhau một nhóm `CH2` (1 nguyên tử C và 2 nguyên tử H).
# nc | Bài tập vận dụng | Nâng cao | 35
? Đun 2 kg nước từ 20 °C đến 100 °C cần 672 kJ. Nếu hiệu suất bếp 50% thì cần đốt khối lượng methane (1 mol tỏa 890 kJ) khoảng
= 24,2 g
- 12,1 g
- 48,3 g
- 6,0 g
> 1 344 : 890 = 1,51 mol; · 16.
? Đốt cháy hoàn toàn 1 mol mỗi chất, chất tạo ra nhiều CO₂ nhất là
= butane
- propane
- ethane
- methane
> Phân tử butane có nhiều nguyên tử C nhất (4 nguyên tử).
? Nguyên nhân nổ khí trong mỏ than thường do
= methane trộn với không khí gặp tia lửa
- carbon dioxide tích tụ trong hầm lò
- hơi nước ngưng tụ trên vách hầm
- nitrogen trong không khí tự bốc cháy
> Cần thông gió và đo nồng độ khí mỏ.
? Methane là khí nhà kính. Hoạt động nào làm giảm phát thải methane?
= Thu hồi khí từ bãi rác, chuồng trại để làm biogas
- Chôn lấp nhiều rác hữu cơ hơn
- Để ruộng lúa ngập nước liên tục quanh năm
- Tăng số lượng trâu bò nuôi thả
> Đốt methane tạo CO₂ có tác động yếu hơn nhiều.
?ds Một bình gas chứa 12 kg hỗn hợp, đốt 1 kg tỏa 50 000 kJ. Mỗi ngày gia đình cần 10 000 kJ nhiệt hữu ích, hiệu suất bếp 50%.
+ Mỗi ngày gas phải tỏa ra 20 000 kJ. > 10 000 : 0,5.
+ Mỗi ngày dùng 0,4 kg gas. > 20 000 : 50 000.
+ Bình gas dùng được 30 ngày. > 12 : 0,4.
- Nếu hiệu suất bếp tăng lên 60% thì bình dùng được ít ngày hơn. > Dùng được lâu hơn (36 ngày).
?so Đốt hỗn hợp 0,1 mol `CH4` và 0,2 mol `C4H10`. Khối lượng `CO2` thu được là bao nhiêu gam? | 39.6 | g
> n(CO₂) = 0,1 + 0,8 = 0,9; 0,9 · 44 = 39,6.
?tl Đốt cháy 1 mol methane tỏa khoảng 890 kJ, 1 mol butane tỏa khoảng 2 880 kJ. Để tỏa 1 000 kJ, mỗi chất thải ra bao nhiêu gam CO₂? Nhiên liệu nào thải ít CO₂ hơn?
> 1 mol methane tạo 44 g CO₂: 44 · 1 000 : 890 ≈ 49,4 g.<br>1 mol butane tạo 4 · 44 = 176 g CO₂: 176 · 1 000 : 2 880 ≈ 61,1 g.<br>Với cùng nhiệt lượng, methane thải ít CO₂ hơn.
?tl Gia đình em muốn lắp hầm biogas từ chất thải chăn nuôi. Nêu lợi ích, rủi ro và cách sử dụng an toàn.
> Lợi ích: có khí đốt (chủ yếu methane), giảm mùi, giảm phát thải khí nhà kính, bã làm phân bón. Rủi ro: rò rỉ gây cháy nổ, ngạt khí độc (H₂S) khi xuống hầm. An toàn: kiểm tra đường ống, đặt bếp nơi thoáng, lọc H₂S, không hút thuốc gần hầm, không tự ý xuống hầm khi chưa thông khí.
""")
