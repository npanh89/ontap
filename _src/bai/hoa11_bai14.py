from hoa11 import bai
B = bai(14, "Ôn tập chương 3", "📚", """
🧬 | Hợp chất hữu cơ | Khái niệm, phân loại, nhóm chức
⚗️ | Tách biệt, tinh chế | Chưng cất, chiết, kết tinh, sắc kí
🧮 | Công thức phân tử | Phân tích nguyên tố và phổ MS
🧩 | Cấu tạo hóa học | Đồng phân, đồng đẳng, phổ IR
""", r"""
@@ I. Hệ thống kiến thức
@ Bảng 1. Khái niệm
% Hydrocarbon | Nhóm chức | Đồng phân | Đồng đẳng
* Hợp chất chỉ chứa C và H :: Hydrocarbon
* Nguyên tử, nhóm nguyên tử gây ra tính chất hóa học đặc trưng :: Nhóm chức
* Cùng công thức phân tử, khác cấu tạo :: Đồng phân
* Hơn kém nhau một hay nhiều nhóm `CH2`, tính chất tương tự :: Đồng đẳng
@ Bảng 2. Phương pháp tách biệt, tinh chế
% Chưng cất | Chiết | Kết tinh | Sắc kí cột
* Dựa vào nhiệt độ sôi khác nhau :: Chưng cất
* Dựa vào độ tan trong hai môi trường không trộn lẫn :: Chiết
* Dựa vào độ tan thay đổi theo nhiệt độ :: Kết tinh
* Dựa vào sự phân bố giữa pha động và pha tĩnh :: Sắc kí cột
@ Bảng 3. Công cụ xác định công thức
: a) Phổ khối lượng (MS) dùng để xác định [[phân tử khối|nhóm chức|nhiệt độ sôi]].
: b) Phổ hồng ngoại (IR) dùng để dự đoán [[nhóm chức|phân tử khối|độ tan]].
: c) Phân tích nguyên tố cho biết [[phần trăm khối lượng các nguyên tố|thứ tự liên kết|màu sắc]], từ đó tìm được công thức [[đơn giản nhất|cấu tạo]].
@@ II. Luyện tập
@ Bài 1. Xác định công thức
Chất X chứa 69,77% C; 11,63% H; còn lại là O. Phổ MS có `[M^+]` với m/z = 86. Phổ IR có tín hiệu 1 715 `cm^-1`, không có tín hiệu O–H.
: a) %O = [[18,60%|30,23%|11,63%]].
: b) Tỉ lệ C : H : O = [[5 : 10 : 1|4 : 8 : 1|5 : 12 : 1]], công thức phân tử là [[`C5H10O`|`C4H6O2`|`C6H14`]].
: c) X chứa nhóm [[C=O|O–H|–COOH]].
@ Bài 2. Cặp chất
% Đồng phân | Đồng đẳng
* `CH3CH2CHO` và `CH3COCH3` :: Đồng phân
* `HCOOH` và `CH3COOH` :: Đồng đẳng
* `CH3COOH` và `HCOOCH3` :: Đồng phân
* `C2H5OH` và `C3H7OH` :: Đồng đẳng
@w Bài 3. Đường bị cháy
Vì sao khi đun nóng, đường kính trắng chảy ra, chuyển sang màu nâu rồi thành màu đen?
> Đường là hợp chất hữu cơ, liên kết cộng hóa trị, nhiệt độ nóng chảy thấp và kém bền nhiệt. Khi đun nóng, đường nóng chảy rồi bị phân hủy dần, mất nước tạo sản phẩm màu nâu (caramel), cuối cùng còn lại carbon màu đen.
@@ III. Vận dụng
@w Bài 4. Tách dầu gấc
Dầu gấc (chứa carotenoid) tan trong hexane, không tan trong nước. Đề xuất cách tách dầu gấc từ màng đỏ hạt gấc đã sấy khô.
> Nghiền nhỏ màng gấc khô, ngâm với hexane, khuấy rồi lọc lấy dung dịch màu đỏ cam (chiết lỏng – rắn), lặp lại vài lần.<br>Gộp dịch lọc, chưng cất thu hồi hexane (sôi khoảng 69 °C), phần còn lại là dầu gấc. Làm ở nơi thoáng, tránh xa lửa vì hexane dễ cháy.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Dãy chất nào sau đây đều là hợp chất hữu cơ?
= `CH4`, `C2H5OH`, `CH3COOH`
- `CO2`, `CH4`, `C2H6`
- `CaCO3`, `C2H4`, `C6H6`
- `NaHCO3`, `CO`, `C2H2`
> `CO2`, CO, muối carbonate là hợp chất vô cơ.
? Chất nào sau đây là hydrocarbon?
= `C4H10`
- `C2H6O`
- `CH3Cl`
- `C2H7N`
> Chỉ chứa C và H.
? Nhóm –CHO là nhóm chức của
= aldehyde
- alcohol
- carboxylic acid
- amine
> Ví dụ `CH3CHO`.
? Để tách tinh dầu sả khỏi lá sả, dùng phương pháp
= chưng cất lôi cuốn hơi nước
- kết tinh
- lọc nóng
- sắc kí cột
> Tinh dầu sôi cao, không tan trong nước.
? Để tinh chế một chất rắn có độ tan tăng mạnh theo nhiệt độ, nên dùng
= kết tinh
- chưng cất thường
- phễu chiết
- chưng cất phân đoạn
> Hòa tan khi nóng, kết tinh khi lạnh.
? Phổ nào cho biết phân tử khối của chất?
= Phổ khối lượng (MS)
- Phổ hồng ngoại (IR)
- Cả hai đều không
- Chỉ phổ IR
> Dựa vào m/z của ion phân tử.
? Tín hiệu rộng ở vùng 3 500 – 3 200 `cm^-1` trên phổ IR của một alcohol là của liên kết
= O–H
- C=O
- C–C
- C–O
> C=O hấp thụ ở khoảng 1 700 `cm^-1`.
? Công thức đơn giản nhất của `C4H8O2` là
= `C2H4O`
- `CH2O`
- `C4H8O2`
- `CH4O`
> Chia các chỉ số cho 2.
? Chất có công thức đơn giản nhất `CH2` và phân tử khối 56 là
= `C4H8`
- `C3H6`
- `C5H10`
- `C4H10`
> 56 : 14 = 4.
? Số đồng phân cấu tạo mạch hở của `C3H8O` là
= 3
- 2
- 1
- 4
> `CH3CH2CH2OH`, `CH3CH(OH)CH3`, `CH3OCH2CH3`.
? Chất nào là đồng đẳng của `CH3COOH`?
= `C2H5COOH`
- `HCOOCH3`
- `CH3CHO`
- `C2H5OH`
> Cùng nhóm –COOH, hơn một nhóm `CH2`.
? Liên kết hóa học chủ yếu trong hợp chất hữu cơ là
= cộng hóa trị
- ion
- kim loại
- cho – nhận
> Hợp chất tạo chủ yếu từ phi kim.
? Dụng cụ không dùng khi chưng cất là
= phễu chiết
- bình cầu có nhánh
- ống sinh hàn
- nhiệt kế
> Phễu chiết dùng để tách hai chất lỏng không trộn lẫn.
? Trong phân tử `CH3–CH2–CH2–CH3`, mạch carbon là
= mạch hở không phân nhánh
- mạch hở phân nhánh
- mạch vòng
- mạch vòng có nhánh
> Các C nối tiếp nhau thành một dãy.
? Ngâm tỏi với rượu để lấy hoạt chất là phương pháp
= chiết
- chưng cất
- kết tinh
- sắc kí
> Chiết lỏng – rắn.
? Hai chất `CH3CH2CH2CH3` và `(CH3)2CHCH3` khác nhau về
= mạch carbon
- phân tử khối
- thành phần nguyên tố
- loại nhóm chức
> Mạch thẳng và mạch nhánh.
?ds Cho hai chất `CH3CHO` và `CH3CH2CHO`.
+ Là hai chất đồng đẳng. > Hơn kém một nhóm `CH2`, cùng nhóm –CHO.
+ Phổ IR của cả hai đều có tín hiệu quanh 1 700 `cm^-1`. > Của C=O.
- Là hai chất đồng phân. > Khác công thức phân tử.
- Có cùng giá trị m/z của `[M^+]`. > 44 và 58.
?ds Xét các phương pháp tách biệt, tinh chế.
+ Chưng cất phân đoạn dùng tách các phân đoạn dầu mỏ. > Nhiệt độ sôi khác nhau.
- Dùng phễu chiết tách được hỗn hợp ethanol và nước. > Hai chất tan vô hạn vào nhau.
+ Làm đường từ nước mía có giai đoạn kết tinh. > Đường tách ra thành tinh thể.
- Sắc kí cột dựa vào sự khác nhau về nhiệt độ sôi. > Dựa vào sự phân bố giữa hai pha.
?ds Xét hợp chất có công thức `C6H12O6`.
+ Là dẫn xuất của hydrocarbon. > Có oxygen.
+ Có cùng công thức đơn giản nhất với `CH3COOH`. > `CH2O`.
- Có phân tử khối bằng 90. > Bằng 180.
- Là hydrocarbon vì khi cháy chỉ tạo `CO2` và `H2O`. > Phân tử có oxygen nên không phải hydrocarbon.
?tl Viết công thức cấu tạo các đồng phân của `C4H10` và `C2H4O2` (mạch hở, mỗi chất chỉ cần có nhóm –COOH hoặc –COO–).
> `C4H10`: `CH3CH2CH2CH3`; `(CH3)2CHCH3`.<br>`C2H4O2`: `CH3COOH`; `HCOOCH3`.
?tl Hợp chất X chứa 62,07% C; 10,34% H; 27,59% O, phổ MS có `[M^+]` với m/z = 58. Lập công thức phân tử của X.
> x : y : z = 62,07/12 : 10,34/1 : 27,59/16 = 5,17 : 10,34 : 1,724 = 3 : 6 : 1.<br>`C3H6O` có phân tử khối 58 nên n = 1. Công thức phân tử: `C3H6O`.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Chất X chứa C, H, O, N với %C = 34,29%; %H = 6,67%; %N = 13,33%. Công thức phân tử trùng với công thức đơn giản nhất. X là
= `C3H7NO3`
- `C3H7NO2`
- `C2H5NO2`
- `C3H9NO3`
> %O = 45,71%; tỉ lệ 2,857 : 6,67 : 0,952 : 2,857 = 3 : 7 : 1 : 3.
? Chất A có công thức `C3H6O`, phổ IR có tín hiệu 1 730, 2 820 và 2 720 `cm^-1`. A là
= `CH3CH2CHO`
- `CH3COCH3`
- `CH2=CHCH2OH`
- `CH3OCH=CH2`
> Có C=O và hai tín hiệu C–H của nhóm –CHO.
? Vitamin A có công thức `C20H30O`. Phần trăm khối lượng carbon là
= 83,9%
- 76,0%
- 90,2%
- 60,0%
> M = 286; 240 : 286 ≈ 83,9%.
? Hỗn hợp gồm ba chất lỏng tan vào nhau, sôi ở 56 °C, 78 °C, 118 °C. Khi chưng cất, chất thu được đầu tiên có nhiệt độ sôi
= 56 °C
- 78 °C
- 118 °C
- 84 °C
> Chất sôi thấp nhất bay hơi trước.
? Số công thức cấu tạo alcohol ứng với `C4H10O` là
= 4
- 7
- 3
- 2
> Butan-1-ol, butan-2-ol, 2-methylpropan-1-ol, 2-methylpropan-2-ol.
? Chất nào sau đây có phổ MS với `[M^+]` tại m/z = 60 và phổ IR có tín hiệu C=O cùng tín hiệu rộng 3 300 – 2 500 `cm^-1`?
= `CH3COOH`
- `CH3CH2CH2OH`
- `HCOOCH3`
- `CH3COCH3`
> `CH3COOH`: M = 60, có nhóm –COOH. `HCOOCH3` không có O–H.
? Đốt cháy hoàn toàn 2,9 g chất X (C, H, O) thu được 6,6 g `CO2` và 2,7 g `H2O`. Công thức đơn giản nhất của X là
= `C3H6O`
- `C2H4O`
- `C3H8O`
- `C4H8O`
> C: 0,15 mol; H: 0,3 mol; O: (2,9 − 1,8 − 0,3) : 16 = 0,05 mol; tỉ lệ 3 : 6 : 1.
? Cặp chất nào sau đây <b>không</b> là đồng phân của nhau?
= `CH3CH2OH` và `CH3CHO`
- `CH3COCH3` và `CH3CH2CHO`
- `CH3COOH` và `HCOOCH3`
- `CH3OCH3` và `CH3CH2OH`
> `C2H6O` và `C2H4O` khác công thức phân tử.
? Chiết iodine từ dung dịch nước bằng hexane, hiện tượng đúng là
= lớp hexane ở trên có màu tím
- lớp nước ở trên có màu tím
- hai lớp tan vào nhau
- iodine kết tủa trắng
> Iodine tan tốt trong hexane, hexane nhẹ hơn nước.
? Hydrocarbon X có `[M^+]` với m/z = 86. Công thức phân tử của X là
= `C6H14`
- `C5H12`
- `C7H2`
- `C6H12`
> 72 + 14 = 86. `C7H2` không phù hợp với hydrocarbon bền thông thường; `C6H12`: 84.
? Nhóm chức nào có trong phân tử alanine `CH3–CH(NH2)–COOH`?
= Amine và carboxyl
- Aldehyde và amine
- Hydroxyl và ketone
- Ester và amine
> `–NH2` và –COOH.
? Để tách hỗn hợp benzoic acid (chất rắn) bị lẫn một ít muối ăn, cách làm phù hợp là
= kết tinh lại từ nước nóng
- chưng cất phân đoạn
- dùng nam châm
- để bay hơi tự nhiên
> Benzoic acid tan nhiều trong nước nóng, ít tan trong nước lạnh; muối ăn vẫn ở lại trong nước.
?ds Vitamin C chứa 40,91% C; 4,55% H; 54,54% O, `[M^+]` có m/z = 176.
+ Công thức đơn giản nhất là `C3H4O3`. > 3,409 : 4,55 : 3,409 = 3 : 4 : 3.
+ Công thức phân tử là `C6H8O6`. > 88n = 176, n = 2.
- 1 viên chứa 500 mg vitamin C có 0,5 mol vitamin C. > 0,5 : 176 ≈ 0,00284 (mol).
- Vitamin C là hydrocarbon. > Có oxygen.
?ds Chất X có công thức `C4H8O2`, phổ IR có tín hiệu mạnh gần 1 740 `cm^-1`, không có tín hiệu vùng O–H.
+ X có thể là ester. > Có C=O, không có O–H.
- X có thể là butanoic acid. > Acid có tín hiệu rộng của O–H.
+ X có thể là `CH3COOC2H5`. > Ethyl acetate có công thức `C4H8O2`.
- X là đồng đẳng của `CH3COOH`. > Khác nhóm chức.
?so Chưng cất 1 L rượu 12° thu được 250 mL rượu 42°. Bao nhiêu phần trăm ethanol được thu hồi? | 87.5 | %
> Ban đầu 120 mL; thu được 250 · 42% = 105 (mL); 105 : 120 = 87,5%.
?so Hydrocarbon X chứa 85,71% C, phân tử khối 84. Số nguyên tử C trong phân tử là bao nhiêu? | 6 |
> 84 · 85,71% : 12 = 6.
?so Có bao nhiêu chất trong dãy `CH4`, `CO2`, `C2H5OH`, `Na2CO3`, `CH3COOH`, HCN, `C6H6` là hợp chất hữu cơ? | 4 |
> `CH4`, `C2H5OH`, `CH3COOH`, `C6H6`: 4 chất (`CO2`, `Na2CO3` và hợp chất cyanide không xếp vào hữu cơ).
?so Chất béo lỏng chiếm 20% khối lượng hạt đậu nành. Chiết 500 g bột đậu nành bằng hexane với hiệu suất 90% thu được bao nhiêu gam chất béo? | 90 | g
> 500 · 20% · 90% = 90 (g).
?tl Hợp chất X chứa 48,65% C; 8,11% H; 43,24% O, phổ MS có `[M^+]` với m/z = 74. Phổ IR có tín hiệu rộng 3 300 – 2 500 `cm^-1` và tín hiệu 1 715 `cm^-1`. Xác định công thức cấu tạo của X.
> x : y : z = 4,054 : 8,11 : 2,7025 = 3 : 6 : 2. `C3H6O2` có phân tử khối 74 nên là công thức phân tử.<br>Phổ IR cho biết có nhóm –COOH. X là `CH3CH2COOH`.
?tl Trình bày cách tách riêng ethanol, dầu ăn và nước muối từ hỗn hợp gồm dầu ăn, nước, muối ăn và ethanol.
> Cho hỗn hợp vào phễu chiết, để yên: dầu ăn nổi ở trên, lớp dưới gồm nước, muối ăn, ethanol. Tách lấy từng lớp.<br>Chưng cất lớp dưới, hứng phần sôi khoảng 78 – 85 °C được ethanol (còn lẫn ít nước). Phần còn lại trong bình là nước muối.
# nc | Bài tập vận dụng | Nâng cao | 35
? Chất X mạch hở có công thức `C4H8O`, phổ IR có tín hiệu C=O nhưng không có tín hiệu C–H của nhóm –CHO. Số công thức cấu tạo của X là
= 1
- 2
- 3
- 4
> X là ketone: `CH3COCH2CH3`.
? Đốt cháy hoàn toàn 0,1 mol X (C, H, O, N) thu được 0,2 mol `CO2`, 0,25 mol `H2O` và 0,05 mol `N2`. Khối lượng 0,1 mol X là 7,5 g. Công thức phân tử của X là
= `C2H5NO2`
- `C2H5N2O`
- `C3H9NO`
- `C2H7NO`
> C: 2; H: 5; N: 1; O: (75 − 24 − 5 − 14) : 16 = 2.
? Chất X chứa C, H, O, có 1 nguyên tử O trong phân tử, %O = 21,62%. X có số đồng phân cấu tạo là alcohol bằng
= 4
- 7
- 3
- 2
> M = 16 : 0,2162 = 74; 74 − 16 = 58 ứng với `C4H10`, X là `C4H10O`.
? Một học sinh chưng cất hỗn hợp acetone (56 °C) và nước, ghi nhận nhiệt độ hơi giữ ở 56 – 58 °C một thời gian rồi tăng nhanh. Lúc nhiệt độ tăng nhanh, nên
= thay bình hứng khác
- tiếp tục hứng vào bình cũ
- đun mạnh hơn để thu thêm acetone
- thêm hexane vào bình cầu
> Nhiệt độ tăng nhanh cho biết acetone gần hết, phần hơi sau chủ yếu là nước.
?ds Nicotine được tách từ lá thuốc lá bằng cách ngâm với dung dịch kiềm rồi chiết bằng ether. Nicotine chứa 74,07% C; 8,64% H; 17,29% N; `[M^+]` có m/z = 162.
+ Công thức đơn giản nhất của nicotine là `C5H7N`. > 6,17 : 8,64 : 1,235 = 5 : 7 : 1.
- Công thức phân tử của nicotine là `C5H7N`. > 81n = 162, n = 2: `C10H14N2`.
+ Bước dùng ether là chiết lỏng – lỏng. > Ether ít tan trong nước, hòa tan nicotine.
- Phổ IR của nicotine có tín hiệu mạnh của nhóm C=O. > Phân tử không có oxygen.
?so Đốt cháy hoàn toàn 3,7 g chất X (C, H, O) thu được 6,6 g `CO2` và 2,7 g `H2O`. Khi hóa hơi, 3,7 g X chiếm thể tích bằng thể tích của 1,6 g `O2` cùng điều kiện. Phân tử khối của X là bao nhiêu? | 74 |
> n(X) = 1,6 : 32 = 0,05 (mol); M = 3,7 : 0,05 = 74.
?so Chất hữu cơ Y chứa C, H, O có phân tử khối 90, trong đó oxygen chiếm 53,33% khối lượng. Số nguyên tử O trong phân tử Y là bao nhiêu? | 3 |
> 90 · 53,33% : 16 = 3.
?tl Methyl salicylate trong dầu gió có %C = 63,16%; %H = 5,26%; còn lại là O; phân tử khối 152. Lập công thức phân tử. Nêu cách tách chất này từ lá cây châu thụ, biết chất này là chất lỏng, sôi ở 223 °C, không tan trong nước.
> %O = 31,58%. Số C = 152 · 63,16% : 12 = 8; số H = 152 · 5,26% : 1 = 8; số O = 152 · 31,58% : 16 = 3. Công thức `C8H8O3`.<br>Dùng chưng cất lôi cuốn hơi nước: đun lá với nước, ngưng tụ hơi, thu hỗn hợp hai lớp rồi dùng phễu chiết tách lớp tinh dầu (methyl salicylate nặng hơn nước nên ở lớp dưới).
?tl Hợp chất X có công thức `C3H6O2`. Hãy viết các công thức cấu tạo mạch hở có nhóm –COOH hoặc –COO– và nêu cách dùng phổ IR, phổ MS để nhận ra acid. Phổ MS có phân biệt được các đồng phân này qua `[M^+]` không?
> Công thức cấu tạo: `CH3CH2COOH`; `CH3COOCH3`; `HCOOCH2CH3`.<br>Phổ IR: acid có tín hiệu rộng của O–H ở 3 300 – 2 500 `cm^-1` và C=O; hai ester chỉ có C=O, không có O–H.<br>Giá trị m/z của `[M^+]` đều là 74 nên không phân biệt được bằng peak ion phân tử.
""")
