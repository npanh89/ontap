from hoa11 import bai
B = bai(18, "Ôn tập chương 4: Hydrocarbon", "🧩", """
🗂️ | Hệ thống kiến thức | So sánh alkane, alkene, alkyne, arene
🧪 | Nhận biết và tách chất | Nước bromine, thuốc tím, thuốc thử Tollens
🔗 | Chuỗi phản ứng | Mối liên hệ giữa các hydrocarbon
🧮 | Bài toán tổng hợp | Đốt cháy, cộng bromine, hiệu suất
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. So sánh bốn loại hydrocarbon
% `C_{n}H_{2n+2}` (n ≥ 1) | `C_{n}H_{2n}` (n ≥ 2) | `C_{n}H_{2n-2}` (n ≥ 2) | `C_{n}H_{2n-6}` (n ≥ 6)
* Alkane :: `C_{n}H_{2n+2}` (n ≥ 1)
* Alkene :: `C_{n}H_{2n}` (n ≥ 2)
* Alkyne :: `C_{n}H_{2n-2}` (n ≥ 2)
* Dãy đồng đẳng benzene :: `C_{n}H_{2n-6}` (n ≥ 6)
! alkane có phản ứng thế; alkene, alkyne có phản ứng cộng, trùng hợp, oxi hóa; arene dễ thế, khó cộng, vòng bền với chất oxi hóa.
@ Hoạt động 2. Phản ứng với thuốc thử
: a) Nước bromine ở điều kiện thường bị mất màu bởi [[ethylene và acetylene|ethane và benzene|propane và toluene]].
: b) Dung dịch `KMnO4` ở điều kiện thường bị mất màu bởi [[propene|toluene|benzene]]; khi đun nóng bị mất màu bởi [[toluene|benzene|hexane]].
: c) Dung dịch `AgNO3` trong `NH3` tạo kết tủa với [[propyne|propene|but-2-yne]].
: d) Bromine có xúc tác `FeBr3`, đun nóng phản ứng thế ở vòng của [[benzene|ethane|ethylene]].
@ Hoạt động 3. Phản ứng đốt cháy
So sánh số mol `H2O` và `CO2` khi đốt cháy hoàn toàn.
% n(`H2O`) > n(`CO2`) | n(`H2O`) = n(`CO2`) | n(`H2O`) < n(`CO2`)
* Alkane :: n(`H2O`) > n(`CO2`)
* Alkene :: n(`H2O`) = n(`CO2`)
* Alkyne :: n(`H2O`) < n(`CO2`)
* Arene :: n(`H2O`) < n(`CO2`)
! với alkane: n(alkane) = n(`H2O`) − n(`CO2`); với alkyne: n(alkyne) = n(`CO2`) − n(`H2O`).
@@ II. Luyện tập
@ Bài 1. Hoàn thành chuỗi phản ứng
`CH4` → X → Y → `C2H5OH`, biết X làm vẩn vàng dung dịch `AgNO3` trong `NH3`.
: a) X là [[`C2H2`|`C2H4`|`C2H6`]], điều kiện phản ứng tạo X từ methane là [[1 500 °C, làm lạnh nhanh|ánh sáng|Ni, 150 °C]].
: b) Y là [[`C2H4`|`C2H6`|`CH3CHO`]], điều kiện tạo Y từ X là [[`H2`, xúc tác Lindlar, t°|`H2`, Ni, dư|`HgSO4`, `H2SO4`]].
: c) Phản ứng tạo ethanol từ Y thuộc loại phản ứng [[cộng|thế|tách]].
@ Bài 2. Gọi tên
% 2-methylbut-2-ene | 4-methylpent-2-yne | 2,3-dimethylbutane | 1,2-dimethylbenzene
* `(CH3)2C=CHCH3` :: 2-methylbut-2-ene
* `CH3C≡CCH(CH3)2` :: 4-methylpent-2-yne
* `(CH3)2CHCH(CH3)2` :: 2,3-dimethylbutane
* o-xylene :: 1,2-dimethylbenzene
@w Bài 3. Nhận biết bốn chất lỏng
Trình bày cách phân biệt: hex-1-yne, hex-1-ene, toluene, benzene.
> Cho từng chất tác dụng với dung dịch `AgNO3` trong `NH3`: có kết tủa vàng nhạt là hex-1-yne.<br>Cho ba chất còn lại vào dung dịch `KMnO4` ở nhiệt độ thường: mất màu ngay là hex-1-ene.<br>Đun nóng hai ống còn lại: mất màu tím là toluene; không mất màu là benzene.
@@ III. Vận dụng
@w Bài 4. Sơ đồ tư duy
Em hãy tóm tắt chương Hydrocarbon bằng một sơ đồ hoặc bảng gồm: loại chất, đặc điểm cấu tạo, phản ứng đặc trưng, một ứng dụng.
> Gợi ý: Alkane: chỉ có liên kết đơn; phản ứng thế; nhiên liệu.<br>Alkene: một C=C; cộng, trùng hợp, oxi hóa; sản xuất nhựa PE, PP.<br>Alkyne: một C≡C; cộng, thế H đầu mạch bằng Ag; hàn cắt kim loại.<br>Arene: vòng benzene; thế ở vòng, cộng khó, oxi hóa nhánh; sản xuất phẩm nhuộm, thuốc nổ, nhựa PS.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Hydrocarbon nào sau đây là hydrocarbon no?
= Propane
- Propene
- Propyne
- Toluene
> Propane chỉ chứa liên kết đơn.
? Chất nào sau đây là đồng đẳng của ethylene?
= `CH2=CH-CH3`
- `CH≡CH`
- `CH3-CH3`
- `CH2=CH-CH=CH2`
> Propene cũng là alkene, hơn ethylene một nhóm `CH2`.
? Phản ứng nào sau đây là phản ứng thế?
= `CH4 + Cl2 -> CH3Cl + HCl` (ánh sáng)
- `C2H4 + Br2 -> C2H4Br2`
- `C2H2 + 2H2 -> C2H6` (Ni, t°)
- `C2H4 + H2O -> C2H5OH` (acid, t°)
> Một nguyên tử H của methane bị thay bằng Cl.
? Chất nào sau đây có đồng phân hình học?
= But-2-ene
- But-1-ene
- 2-methylpropene
- Propene
> Hai carbon của C=C trong but-2-ene đều gắn với H và `CH3`.
? Trùng hợp `CH2=CH2` thu được polymer có công thức
= `(-CH2-CH2-)_{n}`
- `(-CH=CH-)_{n}`
- `(-CH2-CH(CH3)-)_{n}`
- `(-CH3-CH3-)_{n}`
> Liên kết π bị phá vỡ, các phân tử ethylene nối với nhau.
? Ở điều kiện thường, chất nào sau đây là chất lỏng?
= Benzene
- Propane
- Ethylene
- Acetylene
> Benzene sôi ở 80 °C.
? Chất nào sau đây tạo kết tủa với dung dịch `AgNO3` trong `NH3`?
= Propyne
- Propene
- But-2-yne
- Styrene
> Propyne có nguyên tử H liên kết với C≡C đầu mạch.
? Thuốc thử dùng để phân biệt ethane với ethylene là
= nước bromine
- nước vôi trong
- quỳ tím
- dung dịch NaCl
> Ethylene làm mất màu nước bromine, ethane thì không.
? Tên của chất `CH≡C-CH2-CH3` là
= but-1-yne
- but-2-yne
- but-1-ene
- butane
> Mạch 4C, C≡C ở vị trí 1.
? Khi có mặt `FeCl3` và đun nóng, toluene phản ứng với `Cl2` (1 : 1) tạo sản phẩm chính là
= hỗn hợp o-chlorotoluene và p-chlorotoluene
- m-chlorotoluene
- benzyl chloride
- hexachlorocyclohexane
> Nhóm methyl định hướng thế ở vị trí ortho và para của vòng.
? Hydrocarbon X cháy cho số mol `H2O` lớn hơn số mol `CO2`. X là
= alkane
- alkene
- alkyne
- arene
> Chỉ alkane có số nguyên tử H lớn hơn 2 lần số nguyên tử C.
? Chất nào sau đây dùng làm monomer để sản xuất PVC?
= `CH2=CHCl`
- `CH2=CH2`
- `CH2=CH-CH3`
- `C6H5CH=CH2`
> Vinyl chloride trùng hợp tạo poly(vinyl chloride).
? Số liên kết π trong phân tử acetylene là
= 2
- 1
- 3
- 0
> Liên kết ba gồm một liên kết σ và hai liên kết π.
? Thành phần chính của khí biogas là
= methane
- acetylene
- ethylene
- butane
> Biogas sinh ra khi chất hữu cơ bị phân hủy trong điều kiện không có oxygen, chứa chủ yếu `CH4` và `CO2`.
? Khí gây hiệu ứng nhà kính sinh ra khi đốt cháy mọi hydrocarbon là
= `CO2`
- `O2`
- `N2`
- `H2`
> Mọi hydrocarbon đều chứa carbon nên cháy hoàn toàn đều sinh ra `CO2`.
?ds So sánh ethane, ethylene và acetylene.
+ Cả ba đều là chất khí ở điều kiện thường, rất ít tan trong nước. > Phân tử không phân cực, khối lượng phân tử nhỏ.
- Cả ba đều làm mất màu nước bromine. > Ethane không có liên kết π nên không phản ứng.
+ Cộng hydrogen dư (Ni, t°) vào ethylene hay acetylene đều thu được ethane. > Các liên kết π bị phá vỡ hết.
- Độ dài liên kết giữa hai carbon tăng dần theo thứ tự ethane, ethylene, acetylene. > Độ dài giảm dần: 154 pm, 134 pm, 120 pm.
?ds Xét các phản ứng của benzene và toluene.
+ Cả hai đều tham gia phản ứng nitro hóa. > Đều có vòng benzene.
+ Toluene làm mất màu dung dịch `KMnO4` khi đun nóng. > Nhóm methyl bị oxi hóa.
- Benzene phản ứng thế dễ hơn toluene. > Nhóm `CH3` làm toluene dễ thế hơn.
- Cả hai đều cộng bromine trong nước ở điều kiện thường. > Vòng benzene không cộng bromine trong điều kiện này.
?ds Xét nguồn hydrocarbon và môi trường.
+ Dầu mỏ là hỗn hợp nhiều hydrocarbon. > Gồm alkane, cycloalkane, arene và một số tạp chất.
+ Methane là một khí nhà kính. > Khả năng giữ nhiệt tính theo phân tử lớn hơn `CO2`.
- Dầu tràn trên biển chìm ngay xuống đáy. > Dầu nhẹ hơn nước, nổi và loang rộng trên mặt biển.
+ Dùng xăng E5 giúp giảm một phần lượng nhiên liệu hóa thạch sử dụng. > Một phần xăng được thay bằng ethanol sinh học.
?tl Viết phương trình hóa học theo sơ đồ: ethanol → ethylene → 1,2-dibromoethane.
> `C2H5OH ->[H2SO4 đặc, 180 °C] CH2=CH2 + H2O`<br>`CH2=CH2 + Br2 -> CH2Br-CH2Br`
?tl Viết công thức cấu tạo của: 3-methylpent-2-ene, 4,4-dimethylpent-2-yne, 1,3,5-trimethylbenzene, 2-chloro-2-methylpropane.
> `CH3-CH=C(CH3)-CH2-CH3`; `CH3-C≡C-C(CH3)3`; {{benz("1:CH3;3:CH3;5:CH3")}} `(CH3)3CCl`.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Cho các chất: propane, propene, propyne, benzene, toluene, styrene. Số chất làm mất màu dung dịch `KMnO4` ở điều kiện thường là
= 3
- 2
- 4
- 5
> Propene, propyne, styrene. Toluene chỉ phản ứng khi đun nóng.
? Hydrocarbon X có 85,71% C về khối lượng và M = 56. Số công thức cấu tạo mạch hở của X là
= 3
- 2
- 4
- 5
> X là `C4H8`: but-1-ene, but-2-ene, 2-methylpropene.
? Cộng HBr vào 2-methylbut-2-ene, sản phẩm chính là
= 2-bromo-2-methylbutane
- 2-bromo-3-methylbutane
- 1-bromo-2-methylbutane
- 1-bromo-3-methylbutane
> Br cộng vào carbon bậc cao hơn (ít H hơn), tức C2.
? Dãy chất nào sau đây đều cộng hydrogen (Ni, t°) tạo thành butane?
= But-1-ene, but-2-ene, but-1-yne
- But-1-ene, 2-methylpropene, but-2-yne
- 2-methylpropene, but-1-yne, but-2-yne
- Propene, but-1-ene, but-2-yne
> Cần có mạch carbon 4C không phân nhánh.
? Đốt cháy hoàn toàn 0,1 mol hydrocarbon X thu được 0,4 mol `CO2` và 0,4 mol `H2O`. Công thức của X là
= `C4H8`
- `C4H10`
- `C4H6`
- `C2H4`
> Số C = 4, số H = 0,8 : 0,1 = 8.
? Cho 0,1 mol mỗi chất sau tác dụng với nước bromine dư, chất nào phản ứng với nhiều bromine nhất?
= Acetylene
- Ethylene
- Styrene
- Propene
> Acetylene có 2 liên kết π phản ứng được với bromine, ba chất còn lại chỉ có 1.
? Để thu được methane tinh khiết từ hỗn hợp `CH4`, `C2H4`, `C2H2`, ta dẫn hỗn hợp qua lượng dư
= nước bromine
- nước cất
- dung dịch NaCl
- dung dịch `H2SO4` loãng, nguội
> Ethylene và acetylene phản ứng với bromine và bị giữ lại.
? Khi cho toluene tác dụng với bromine, điều kiện để thế vào nhánh và vào vòng lần lượt là
= ánh sáng; `FeBr3`, t°
- `FeBr3`, t°; ánh sáng
- dung dịch NaOH; ánh sáng
- bóng tối; `FeBr3`, t°
> Thế nhánh theo cơ chế gốc cần ánh sáng; thế ở vòng cần xúc tác `FeBr3`.
? Nhiệt độ sôi của các chất: methane, butane, pentane, 2-methylbutane. Chất có nhiệt độ sôi cao nhất là
= pentane
- methane
- butane
- 2-methylbutane
> Cùng 5C thì mạch không phân nhánh có nhiệt độ sôi cao hơn: pentane 36 °C, 2-methylbutane 28 °C.
? Thể tích không khí (đkc, chứa 20% oxygen về thể tích) cần để đốt cháy hoàn toàn 1 L khí propane (đkc) là
= 25 L
- 5 L
- 15 L
- 20 L
> `C3H8 + 5O2 -> 3CO2 + 4H2O`: cần 5 L `O2`, tức 25 L không khí.
? Chất X mạch hở có công thức `C5H8`, tác dụng với `H2` (Ni) tạo 2-methylbutane và tạo kết tủa với `AgNO3`/`NH3`. X là
= 3-methylbut-1-yne
- pent-2-yne
- pent-1-yne
- 2-methylbuta-1,3-diene
> Mạch nhánh và có C≡C đầu mạch: `CH≡C-CH(CH3)2`.
? Phát biểu nào sau đây đúng?
= Hydrocarbon đều không tan hoặc rất ít tan trong nước
- Mọi hydrocarbon đều là chất khí ở điều kiện thường
- Mọi hydrocarbon đều cộng được hydrogen
- Hydrocarbon thơm đều có mùi thơm dễ chịu và không độc
> Phân tử hydrocarbon không phân cực hoặc kém phân cực nên ít tan trong nước.
?ds Hydrocarbon X là chất khí, mạch hở. Đốt cháy hoàn toàn 2,7 g X thu được 8,8 g `CO2`. Biết M(X) = 54.
+ Công thức phân tử của X là `C4H6`. > n(X) = 0,05; n(C) = 0,2 nên có 4C; H = 54 − 48 = 6.
+ Đốt cháy 2,7 g X tạo 2,7 g `H2O`. > n(`H2O`) = 0,05 · 3 = 0,15 (mol); m = 2,7 (g).
- X chắc chắn là một alkyne. > `C4H6` mạch hở còn có thể là diene như buta-1,3-diene.
- 0,05 mol X phản ứng tối đa với 0,05 mol `Br2`. > X có 2 liên kết π nên phản ứng tối đa 0,1 mol `Br2`.
?ds Dẫn hỗn hợp khí gồm ethane, ethylene, acetylene lần lượt qua bình (1) đựng dung dịch `AgNO3`/`NH3` dư, bình (2) đựng nước bromine dư.
+ Ở bình (1) có kết tủa vàng nhạt. > Acetylene tạo `Ag2C2`.
+ Ở bình (2), nước bromine nhạt màu. > Do phản ứng với ethylene.
- Khí thoát ra khỏi bình (2) là ethylene. > Khí thoát ra là ethane.
- Có thể đổi thứ tự hai bình mà vẫn giữ riêng được từng khí. > Nếu qua nước bromine trước thì cả ethylene và acetylene đều bị giữ lại.
?so Đốt cháy hoàn toàn 2,24 g hỗn hợp gồm ethylene, propene và but-1-ene thu được bao nhiêu mol `CO2`? | 0.16 | mol
> Mọi alkene đều có dạng `(CH2)_{n}` nên n(`CO2`) = n(C) = 2,24 : 14 = 0,16 (mol).
?so Cho 8,4 g alkene X phản ứng vừa đủ với 32 g bromine. Phân tử khối của X là bao nhiêu? | 42 | amu
> n(X) = 32 : 160 = 0,2 (mol); M = 8,4 : 0,2 = 42. X là `C3H6`.
?so Cho 0,2 mol hỗn hợp propane và propyne đi qua dung dịch `AgNO3`/`NH3` dư thu được 14,7 g kết tủa. Phần trăm thể tích của propyne là bao nhiêu? | 50 | %
> n(`C3H3Ag`) = 14,7 : 147 = 0,1 (mol); %V = 0,1 : 0,2 = 50%.
?so Số đồng phân cấu tạo của alkane `C5H12` là bao nhiêu? | 3 |
> Pentane, 2-methylbutane, 2,2-dimethylpropane: 3 chất.
?tl Viết phương trình hóa học thực hiện chuỗi: hexane → benzene → ethylbenzene → styrene → polystyrene.
> `CH3[CH2]4CH3 ->[xt, t°] C6H6 + 4H2` (reforming)<br>`C6H6 + CH2=CH2 ->[xt, t°] C6H5-CH2-CH3`<br>`C6H5-CH2-CH3 ->[xt, t°] C6H5-CH=CH2 + H2`<br>n`C6H5-CH=CH2` → `(-CH(C6H5)-CH2-)_{n}` (xúc tác, t°, p)
?tl Hỗn hợp X gồm một alkane và một alkene có cùng số nguyên tử C. Đốt cháy hoàn toàn 0,3 mol X thu được 0,9 mol `CO2` và 1,0 mol `H2O`. Xác định công thức và số mol mỗi chất.
> Số C = 0,9 : 0,3 = 3, vậy hai chất là `C3H8` và `C3H6`.<br>n(`C3H8`) = n(`H2O`) − n(`CO2`) = 0,1 (mol); n(`C3H6`) = 0,3 − 0,1 = 0,2 (mol).
# nc | Bài tập vận dụng | Nâng cao | 35
? Nung nóng hỗn hợp gồm 0,1 mol `C2H2` và 0,3 mol `H2` với Ni một thời gian thu được hỗn hợp Y. Dẫn Y qua nước bromine dư thì còn lại hỗn hợp khí Z thoát ra. Khối lượng bình tăng 1,34 g. Khối lượng của Z là
= 1,86 g
- 3,20 g
- 1,34 g
- 2,60 g
> m(Y) = 2,6 + 0,6 = 3,2 (g); m(Z) = 3,2 − 1,34 = 1,86 (g).
? Cho 5 chất lỏng riêng biệt: hexane, hex-1-ene, hex-1-yne, benzene, toluene. Chỉ dùng dung dịch `AgNO3`/`NH3` và dung dịch `KMnO4` (có thể đun nóng) thì phân biệt được nhiều nhất bao nhiêu chất?
= 3 chất
- 5 chất
- 4 chất
- 2 chất
> Nhận ra hex-1-yne, hex-1-ene, toluene. Hexane và benzene đều không có hiện tượng nên chưa phân biệt được.
? Cracking 5,8 g butane thu được hỗn hợp khí X. Đốt cháy hoàn toàn X cần bao nhiêu mol `O2`?
= 0,65 mol
- 0,50 mol
- 0,40 mol
- 1,30 mol
> Đốt X cần lượng oxygen bằng đốt butane ban đầu: 0,1 · 6,5 = 0,65 (mol).
? X, Y, Z là ba hydrocarbon khí có cùng số nguyên tử C. Đốt cháy 1 mol mỗi chất: X cho 3 mol `H2O`, Y cho 2 mol `H2O`, Z cho 1 mol `H2O`, và đều cho 2 mol `CO2`. Chất có phản ứng với `AgNO3`/`NH3` là
= Z
- X
- Y
- X và Z
> X là `C2H6`, Y là `C2H4`, Z là `C2H2`.
?ds Một nhà máy sản xuất 840 tấn polyethylene từ ethylene với hiệu suất 84%.
+ Khối lượng ethylene cần dùng là 1 000 tấn. > 840 : 0,84 = 1 000 (tấn).
- Phản ứng trùng hợp ethylene giải phóng nhiều khí hydrogen. > Trùng hợp chỉ cộng hợp liên tiếp, không tạo chất khác.
+ Ethylene làm nguyên liệu có thể lấy từ quá trình cracking dầu mỏ. > Cracking alkane tạo alkene.
- Túi nhựa PE phân hủy hết trong đất sau vài tháng. > PE rất khó phân hủy, có thể tồn tại hàng trăm năm.
?so Hỗn hợp X gồm `C2H2` và `C2H4` có tỉ khối so với `H2` là 13,4. Phần trăm thể tích `C2H4` trong X là bao nhiêu? | 40 | %
> M trung bình = 26,8; 28a + 26(1 − a) = 26,8 nên a = 0,4, tức 40%.
?so Hỗn hợp gồm 0,15 mol `C2H2` và 0,25 mol `H2` đi qua Ni nung nóng thu được hỗn hợp Y có tổng số mol 0,2 mol. Y phản ứng tối đa với bao nhiêu mol `Br2` trong dung dịch? | 0.1 | mol
> n(`H2`) phản ứng = 0,4 − 0,2 = 0,2 (mol). Số mol π ban đầu 0,3; còn lại 0,3 − 0,2 = 0,1 (mol).
?tl Hỗn hợp X gồm `C2H6`, `C3H6`, `C2H2`. Chứng minh rằng có thể tính số mol `O2` cần đốt cháy X khi biết số mol `CO2` và `H2O`. Áp dụng khi n(`CO2`) = 0,7 mol, n(`H2O`) = 0,7 mol.
> Bảo toàn nguyên tố O: 2n(`O2`) = 2n(`CO2`) + n(`H2O`), nên n(`O2`) = n(`CO2`) + n(`H2O`) : 2.<br>Áp dụng: n(`O2`) = 0,7 + 0,35 = 1,05 (mol).
?tl Một bình gas 12 kg chứa propane và butane có tỉ lệ khối lượng 2 : 3. Khi cháy, 1 kg propane tỏa 50 MJ, 1 kg butane tỏa 49 MJ. Mỗi ngày gia đình dùng 9,9 MJ nhiệt có ích, hiệu suất bếp 50%. Hỏi bình gas dùng được khoảng bao nhiêu ngày?
> m(propane) = 4,8 kg; m(butane) = 7,2 kg.<br>Nhiệt tỏa ra: 4,8 · 50 + 7,2 · 49 = 240 + 352,8 = 592,8 (MJ).<br>Nhiệt có ích: 592,8 · 50% = 296,4 (MJ).<br>Số ngày: 296,4 : 9,9 ≈ 29,9, khoảng 30 ngày.
""")
