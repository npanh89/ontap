from hoa11 import bai
B = bai(17, "Arene (hydrocarbon thơm)", "⌬", """
⌬ | Cấu tạo và danh pháp | Vòng benzene, vị trí ortho, meta, para
🧊 | Tính chất vật lí | Thể, màu, mùi, tính độc
⚗️ | Phản ứng thế | Halogen hóa, nitro hóa, quy tắc thế
🔥 | Cộng, oxi hóa và ứng dụng | Cộng chlorine, hydrogen; oxi hóa nhánh alkyl
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Cấu tạo của benzene
Công thức cấu tạo của benzene thường được biểu diễn như sau: {{benz()}}
: a) Benzene có công thức phân tử [[`C6H6`|`C6H12`|`C7H8`]]; sáu nguyên tử C tạo thành hình [[lục giác đều|ngũ giác đều|tam giác đều]].
: b) Tất cả nguyên tử C và H trong phân tử benzene nằm trên [[cùng một mặt phẳng|hai mặt phẳng vuông góc]].
: c) Sáu liên kết C–C trong vòng có độ dài [[bằng nhau|khác nhau xen kẽ]].
: d) Arene là hydrocarbon trong phân tử có chứa một hay nhiều [[vòng benzene|liên kết ba|mạch nhánh]]. Dãy đồng đẳng của benzene có công thức chung [[`C_{n}H_{2n-6}` (n ≥ 6)|`C_{n}H_{2n}` (n ≥ 3)|`C_{n}H_{2n-2}` (n ≥ 2)]].
! hệ 6 electron π trải đều trên vòng nên vòng benzene bền, khó cộng, khó bị oxi hóa.
@ Hoạt động 2. Danh pháp
Xét bốn chất: {{benz("1:CH3","(1)")}} {{benz("1:CH3;2:CH3","(2)")}} {{benz("1:CH3;3:CH3","(3)")}} {{benz("1:CH3;4:CH3","(4)")}}
: a) Chất (1) có tên thông thường là [[toluene|styrene|xylene]], tên thay thế là [[methylbenzene|ethylbenzene|vinylbenzene]].
: b) Chất (2) là [[o-xylene|m-xylene|p-xylene]], hai nhóm methyl ở vị trí 1,2.
: c) Chất (3) là [[m-xylene|o-xylene|p-xylene]], hai nhóm methyl ở vị trí 1,3.
: d) Chất (4) là [[p-xylene|o-xylene|m-xylene]], hai nhóm methyl ở vị trí 1,4.
: e) `C6H5-CH=CH2` có tên thông thường là [[styrene|cumene|naphthalene]].
! ortho (o-) là vị trí 1,2; meta (m-) là 1,3; para (p-) là 1,4. Nhóm `C6H5-` gọi là phenyl, `C6H5CH2-` gọi là benzyl.
@ Hoạt động 3. Phản ứng thế ở vòng benzene
: a) Benzene phản ứng với bromine khi có xúc tác [[`FeBr3`, đun nóng|nước|NaOH]], tạo bromobenzene và [[HBr|`H2`|`H2O`]].
: b) Nitro hóa benzene dùng hỗn hợp [[`HNO3` đặc và `H2SO4` đặc|`HNO3` loãng|`NaNO3` và NaOH]], tạo [[nitrobenzene|aniline|phenol]] là chất lỏng màu vàng nhạt, mùi hạnh nhân đắng.
: c) Toluene tham gia phản ứng thế ở vòng [[dễ hơn|khó hơn]] benzene, ưu tiên thế ở vị trí [[ortho và para|meta]] so với nhóm methyl.
: d) Ethylbenzene tác dụng với `Br2` (`FeBr3`, t°) tạo sản phẩm chính là o-bromoethylbenzene và [[p-bromoethylbenzene|m-bromoethylbenzene]].
! nếu chiếu sáng hoặc đun nóng mà không có xúc tác `FeCl3`, chlorine thế H ở nhóm `CH3` của toluene, không thế ở vòng.
@ Hoạt động 4. Phản ứng cộng và oxi hóa
: a) Benzene cộng chlorine khi chiếu tia tử ngoại tạo [[`C6H6Cl6`|`C6H5Cl`|`C6Cl6`]].
: b) Benzene cộng `H2` (Ni, t°, áp suất cao) tạo [[cyclohexane|hexane|cyclohexene]].
: c) Benzene [[không làm mất màu|làm mất màu]] dung dịch `KMnO4` kể cả khi đun nóng.
: d) Toluene [[làm mất màu|không làm mất màu]] dung dịch `KMnO4` khi đun nóng, nhóm `CH3` bị oxi hóa thành [[nhóm COOK|nhóm OH|nhóm CHO]].
! `C6H5CH3 + 2KMnO4 ->[t°] C6H5COOK + 2MnO2 + KOH + H2O`
@@ II. Luyện tập
@ Bài 1. Phân biệt benzene, toluene, styrene
Dùng dung dịch `KMnO4` làm thuốc thử.
: a) Chất làm mất màu dung dịch `KMnO4` ngay ở nhiệt độ thường là [[styrene|toluene|benzene]].
: b) Chất chỉ làm mất màu dung dịch `KMnO4` khi đun nóng là [[toluene|styrene|benzene]].
: c) Chất không làm mất màu dung dịch `KMnO4` là [[benzene|toluene|styrene]].
@ Bài 2. Ghép phản ứng với sản phẩm chính
% `C6H5Br` | `C6H5NO2` | `C6H12` | `C6H5CH2Cl` | `C6H5COOK`
* Benzene + `Br2` (`FeBr3`, t°) :: `C6H5Br`
* Benzene + `HNO3` đặc (`H2SO4` đặc, t°) :: `C6H5NO2`
* Benzene + `3H2` (Ni, t°, p) :: `C6H12`
* Toluene + `Cl2` (ánh sáng, 1 : 1) :: `C6H5CH2Cl`
* Toluene + `KMnO4` (t°) :: `C6H5COOK`
@w Bài 3. Viết phương trình nitro hóa toluene
Viết phương trình hóa học khi cho toluene tác dụng với `HNO3` đặc (`H2SO4` đặc, đun nóng nhẹ) theo tỉ lệ mol 1 : 1, nêu hai sản phẩm chính.
> `C6H5CH3 + HNO3 ->[H2SO4 đặc, t°] CH3C6H4NO2 + H2O`.<br>Hai sản phẩm chính: <i>o</i>-nitrotoluene và <i>p</i>-nitrotoluene, vì nhóm `CH3` định hướng thế vào vị trí ortho, para.
@@ III. Vận dụng
@w Bài 4. Dùng dung môi an toàn
Trước đây benzene được dùng làm dung môi pha sơn, keo dán; nay được thay bằng dung môi khác. Vì sao? Nêu hai biện pháp bảo vệ khi làm việc với dung môi hữu cơ.
> Benzene độc, hít thở lâu ngày có thể gây hại tủy xương, gây ung thư máu. Vì vậy benzene bị hạn chế làm dung môi, thay bằng chất ít độc hơn.<br>Biện pháp: làm việc nơi thông thoáng hoặc trong tủ hút; đeo khẩu trang có than hoạt tính, găng tay, kính; đậy kín bình chứa; tránh xa nguồn lửa; thu gom chất thải đúng nơi quy định.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Dãy đồng đẳng của benzene có công thức chung là
= `C_{n}H_{2n-6}` (n ≥ 6)
- `C_{n}H_{2n}` (n ≥ 6)
- `C_{n}H_{2n-2}` (n ≥ 6)
- `C_{n}H_{2n+2}` (n ≥ 6)
> Benzene `C6H6`: n = 6, 2n − 6 = 6.
? Toluene có công thức phân tử là
= `C7H8`
- `C6H6`
- `C8H10`
- `C8H8`
> Toluene là `C6H5CH3`.
? Chất nào sau đây là arene?
= `C6H5-C2H5`
- `CH2=CH-CH=CH2`
- cyclohexane
- `CH≡C-CH3`
> Arene chứa vòng benzene trong phân tử.
? Tên thay thế của `C6H5-C2H5` là
= ethylbenzene
- methylbenzene
- vinylbenzene
- phenylethene
> Nhóm ethyl gắn vào vòng benzene.
? Chất sau đây có tên là {{benz("1:CH3;4:CH3")}}
= p-xylene
- o-xylene
- m-xylene
- toluene
> Hai nhóm methyl ở vị trí 1,4 (para).
? Naphthalene có công thức phân tử là
= `C10H8`
- `C10H10`
- `C8H8`
- `C12H10`
> Naphthalene gồm hai vòng benzene có chung một cạnh.
? Tính chất vật lí nào sau đây của benzene là đúng?
= Chất lỏng không màu, không tan trong nước, nhẹ hơn nước
- Chất khí không màu, tan tốt trong nước
- Chất rắn màu trắng, nặng hơn nước
- Chất lỏng màu vàng, tan vô hạn trong nước
> Benzene là chất lỏng, sôi ở 80 °C, mùi đặc trưng, độc, là dung môi tốt của nhiều chất hữu cơ.
? Benzene tác dụng với `Br2` (xúc tác `FeBr3`, t°) tạo sản phẩm hữu cơ là
= `C6H5Br`
- `C6H6Br6`
- `C6H6Br2`
- `C6H11Br`
> `C6H6 + Br2 ->[FeBr3, t°] C6H5Br + HBr`.
? Sản phẩm của phản ứng nitro hóa benzene (tỉ lệ mol 1 : 1) là
= nitrobenzene
- aniline
- o-nitrotoluene
- m-dinitrobenzene
> `C6H6 + HNO3 ->[H2SO4 đặc, t°] C6H5NO2 + H2O`.
? Vai trò của `H2SO4` đặc trong phản ứng nitro hóa benzene là
= chất xúc tác
- chất bị khử
- dung môi trơ, không có vai trò gì
- chất cung cấp nhóm nitro
> `H2SO4` đặc giúp tạo ion `NO2^+` và không bị tiêu hao sau phản ứng.
? Chất nào sau đây làm mất màu nước bromine ở điều kiện thường?
= Styrene
- Benzene
- Toluene
- p-xylene
> Styrene có liên kết C=C ở nhánh nên cộng bromine dễ dàng.
? Chất nào sau đây <b>không</b> làm mất màu dung dịch `KMnO4` ngay cả khi đun nóng?
= Benzene
- Toluene
- Ethylbenzene
- Styrene
> Vòng benzene bền với chất oxi hóa; benzene không có nhánh alkyl.
? Benzene cộng `H2` dư (xúc tác Ni, t°, áp suất cao) thu được
= cyclohexane
- hexane
- cyclohexene
- toluene
> `C6H6 + 3H2 ->[Ni, t°] C6H12`.
? Cho toluene tác dụng với `Cl2` khi chiếu sáng (tỉ lệ mol 1 : 1), sản phẩm chính là
= benzyl chloride `C6H5CH2Cl`
- o-chlorotoluene
- p-chlorotoluene
- m-chlorotoluene
> Khi chiếu sáng, chlorine thế H ở nhánh methyl (giống alkane).
? Trùng hợp styrene thu được polymer dùng làm hộp xốp, vỏ nhựa là
= polystyrene (PS)
- polyethylene (PE)
- poly(vinyl chloride) (PVC)
- polypropylene (PP)
> Styrene có C=C nên trùng hợp được.
? Nguồn cung cấp arene chủ yếu trong công nghiệp hiện nay là
= dầu mỏ (qua quá trình reforming) và nhựa than đá
- khí thiên nhiên
- dầu thực vật và mỡ động vật
- đá vôi và than cốc
> Ví dụ: `C6H14 ->[xt, t°] C6H6 + 4H2`.
?ds Xét cấu tạo của benzene.
+ Các góc liên kết trong vòng đều bằng 120°. > Vòng là lục giác đều.
- Trong phân tử có ba liên kết đơn dài và ba liên kết đôi ngắn. > Sáu liên kết C–C dài bằng nhau (139 pm), trung gian giữa C–C và C=C.
+ 12 nguyên tử của phân tử nằm trên một mặt phẳng. > 6 C và 6 H đồng phẳng.
- Benzene làm mất màu nước bromine như ethylene. > Hệ π của benzene bền nên không cộng bromine ở điều kiện thường.
?ds Cho 1 mL benzene vào ống nghiệm đựng 2 mL nước bromine, lắc kĩ rồi để yên.
+ Chất lỏng tách thành hai lớp. > Benzene không tan trong nước.
+ Lớp trên có màu vàng nâu đậm hơn, lớp nước nhạt màu dần. > Bromine tan trong benzene tốt hơn trong nước nên chuyển lên lớp benzene.
- Bromine đã phản ứng hết với benzene. > Cần xúc tác `FeBr3` và đun nóng mới phản ứng; đây chỉ là sự hòa tan.
- Lớp benzene nằm ở dưới. > Benzene nhẹ hơn nước (D khoảng 0,88 g/mL).
?ds Xét quy tắc thế vào vòng benzene.
+ Nhóm `CH3` làm phản ứng thế ở vòng dễ hơn so với benzene. > Nhóm alkyl đẩy electron vào vòng.
- Toluene ưu tiên thế ở vị trí meta. > Ưu tiên thế ở vị trí ortho và para so với nhóm `CH3`.
+ Bromine hóa toluene (`FeBr3`, t°, tỉ lệ 1 : 1) cho chủ yếu o- và p-bromotoluene. > Theo định hướng của nhóm methyl.
+ Nitro hóa toluene (tỉ lệ 1 : 1) cho chủ yếu o- và p-nitrotoluene. > Cũng theo quy tắc thế ở vòng của alkylbenzene.
?tl Viết công thức cấu tạo và gọi tên các arene có công thức phân tử `C8H10`.
> Có 4 chất: ethylbenzene `C6H5-C2H5`; o-xylene (1,2-dimethylbenzene); m-xylene (1,3-dimethylbenzene); p-xylene (1,4-dimethylbenzene).<br>{{benz("1:C2H5","ethylbenzene")}} {{benz("1:CH3;2:CH3","o-xylene")}} {{benz("1:CH3;3:CH3","m-xylene")}} {{benz("1:CH3;4:CH3","p-xylene")}}
?tl Viết phương trình hóa học khi cho benzene tác dụng với: (a) `Cl2` (`FeCl3`, t°); (b) `Cl2` (tia tử ngoại, t°); (c) oxygen (cháy hoàn toàn).
> a) `C6H6 + Cl2 ->[FeCl3, t°] C6H5Cl + HCl`<br>b) `C6H6 + 3Cl2 ->[UV, t°] C6H6Cl6`<br>c) `2C6H6 + 15O2 ->[t°] 12CO2 + 6H2O`
# lt | Luyện tập tổng hợp | Trung bình | 45
? Số đồng phân arene có công thức phân tử `C9H12` là
= 8
- 7
- 6
- 9
> Propylbenzene, cumene (isopropylbenzene), 3 chất ethylmethylbenzene (o, m, p), 3 chất trimethylbenzene (1,2,3; 1,2,4; 1,3,5): tổng 8.
? Phân biệt benzene, toluene và styrene chỉ bằng một thuốc thử. Thuốc thử đó là
= dung dịch `KMnO4`
- nước bromine
- dung dịch NaOH
- dung dịch `AgNO3` trong `NH3`
> Styrene làm mất màu ngay ở nhiệt độ thường, toluene khi đun nóng, benzene không làm mất màu.
? Arene X có công thức `C8H10`, khi tác dụng với `Br2` (`FeBr3`, t°) chỉ tạo một sản phẩm thế monobromo ở vòng. X là
= p-xylene
- o-xylene
- m-xylene
- ethylbenzene
> Bốn vị trí còn lại trên vòng của p-xylene tương đương nhau.
? Nitro hóa toluene bằng lượng dư `HNO3` đặc (`H2SO4` đặc, đun nóng mạnh) thu được thuốc nổ TNT. Tên của TNT là
= 2,4,6-trinitrotoluene
- 1,3,5-trinitrobenzene
- 3,5-dinitrotoluene
- 2,3,4-trinitrotoluene
> Nhóm `CH3` định hướng thế vào hai vị trí ortho (2, 6) và vị trí para (4).
? Cho các chất: benzene, toluene, styrene, ethylene, hexane, acetylene. Số chất làm mất màu nước bromine ở điều kiện thường là
= 3
- 2
- 4
- 5
> Styrene, ethylene, acetylene.
? Phần trăm khối lượng carbon trong benzene là
= 92,31%
- 91,30%
- 85,71%
- 90,57%
> %C = 72 : 78 ≈ 92,31%. Hàm lượng C cao nên benzene cháy sinh nhiều muội than.
? Trong công nghiệp, oxi hóa hai nhóm `CH3` của p-xylene thành hai nhóm COOH thu được
= terephthalic acid, nguyên liệu sản xuất tơ polyester
- benzoic acid, chất bảo quản thực phẩm
- polystyrene, nguyên liệu làm hộp xốp
- TNT, dùng làm thuốc nổ
> Vòng benzene bền, chỉ hai nhóm `CH3` ở vị trí para bị oxi hóa, tạo `HOOC-C6H4-COOH`.
? Đun nóng toluene với dung dịch `KMnO4`, sau đó acid hóa bằng HCl thì thu được acid nào?
= Benzoic acid
- Acetic acid
- Phthalic acid
- Salicylic acid
> `C6H5CH3` bị oxi hóa thành `C6H5COOK`, tác dụng với HCl cho `C6H5COOH`.
? Cho 0,1 mol styrene phản ứng với nước bromine dư. Khối lượng bromine phản ứng là
= 16 g
- 32 g
- 48 g
- 64 g
> Chỉ C=C ở nhánh cộng bromine: 0,1 · 160 = 16 (g). Vòng benzene không cộng.
? Đốt cháy hoàn toàn 0,1 mol arene X thuộc dãy đồng đẳng benzene thu được 0,8 mol `CO2`. Số mol `H2O` thu được là
= 0,5 mol
- 0,8 mol
- 0,4 mol
- 1,0 mol
> n = 8: X là `C8H10` nên n(`H2O`) = 0,1 · 5 = 0,5 (mol).
? Khi chlorine hóa, nitro hóa ở vòng, chất nào sau đây phản ứng dễ nhất?
= Toluene
- Benzene
- Cả hai như nhau
- Cả hai đều không phản ứng
> Nhóm alkyl làm phản ứng thế ở vòng dễ hơn so với benzene.
? Hóa chất hỏng chứa benzene cần được xử lí bằng cách
= thu gom vào bình chứa chất thải hữu cơ
- đổ xuống bồn rửa
- đổ ra sân trường
- đun cho bay hơi hết trong phòng
> Benzene độc, dễ cháy và gây ô nhiễm nguồn nước, không khí.
?ds Cho 2 mL benzene vào ống nghiệm chứa hỗn hợp `HNO3` đặc và `H2SO4` đặc, lắc đều, đun cách thủy ở khoảng 60 °C, rồi rót sản phẩm vào cốc nước lạnh.
+ Xuất hiện chất lỏng màu vàng nhạt, mùi hạnh nhân đắng. > Đó là nitrobenzene.
+ Nitrobenzene chìm xuống đáy cốc nước. > Nitrobenzene nặng hơn nước (D khoảng 1,2 g/mL) và không tan trong nước.
- Phản ứng xảy ra là phản ứng cộng. > Là phản ứng thế H của vòng bằng nhóm `NO2`.
- Nên đun ở nhiệt độ thật cao để phản ứng nhanh. > Nhiệt độ cao làm tăng sản phẩm thế nhiều lần, `HNO3` bị phân hủy, nguy hiểm.
?ds Cho 15,6 g benzene tác dụng với `Br2` (`FeBr3`, t°), thu được 25,12 g bromobenzene.
+ Số mol benzene ban đầu là 0,2 mol. > 15,6 : 78 = 0,2 (mol).
+ Số mol bromobenzene thu được là 0,16 mol. > 25,12 : 157 = 0,16 (mol).
- Hiệu suất phản ứng là 62,1%. > H = 0,16 : 0,2 = 80%.
- Khí thoát ra làm quỳ tím ẩm chuyển sang màu xanh. > Khí HBr là acid, làm quỳ tím ẩm hóa đỏ.
?so Có bao nhiêu đồng phân arene ứng với công thức `C8H10`? | 4 |
> Ethylbenzene, o-xylene, m-xylene, p-xylene: 4 chất.
?so Nitro hóa 7,8 g benzene với hiệu suất 80%. Khối lượng nitrobenzene thu được là bao nhiêu gam? | 9.84 | g
> n(benzene) = 0,1 mol; n(nitrobenzene) = 0,08 mol; m = 0,08 · 123 = 9,84 (g).
?so Hydrogen hóa hoàn toàn 0,05 mol styrene thành ethylcyclohexane cần bao nhiêu mol `H2`? | 0.2 | mol
> Styrene có 1 liên kết C=C ở nhánh và vòng benzene cộng 3 `H2`: 4 · 0,05 = 0,2 (mol).
?so Arene X trong dãy đồng đẳng của benzene có 9,434% khối lượng hydrogen. Số nguyên tử C trong phân tử X là bao nhiêu? | 8 |
> (2n − 6) : (14n − 6) = 0,09434; 2n − 6 = 1,32076n − 0,566 nên 0,67924n = 5,434 và n = 8. X là `C8H10`.
?tl Nêu hiện tượng và viết phương trình hóa học khi đun nóng toluene với dung dịch `KMnO4`.
> Màu tím của dung dịch nhạt dần rồi mất, xuất hiện kết tủa nâu đen `MnO2`.<br>`C6H5CH3 + 2KMnO4 ->[t°] C6H5COOK + 2MnO2 + KOH + H2O`
?tl Viết sơ đồ phản ứng điều chế polystyrene từ benzene và ethylene.
> `C6H6 + CH2=CH2 ->[xt, t°] C6H5-CH2-CH3`<br>`C6H5-CH2-CH3 ->[xt, t°] C6H5-CH=CH2 + H2`<br>n`C6H5-CH=CH2` → `(-CH(C6H5)-CH2-)_{n}` (xúc tác, t°, p)
# nc | Bài tập vận dụng | Nâng cao | 35
? Hydrocarbon thơm X có công thức `C8H8`. X làm mất màu nước bromine, 1 mol X cộng tối đa 4 mol `H2`. X là
= styrene
- ethylbenzene
- p-xylene
- phenylacetylene
> Styrene `C6H5CH=CH2` có 3 liên kết π ở vòng và 1 liên kết π ở nhánh. Phenylacetylene là `C8H6`.
? Từ 1 tấn toluene sản xuất được bao nhiêu tấn TNT nếu hiệu suất cả quá trình là 70%?
= 1,73 tấn
- 2,47 tấn
- 0,70 tấn
- 3,52 tấn
> M(toluene) = 92, M(TNT) = 227. m = 227 : 92 · 70% ≈ 1,73 (tấn).
? Cho A (`C9H12`) tác dụng với `Br2` (`FeBr3`, t°) chỉ tạo một dẫn xuất monobromo ở vòng. A là
= 1,3,5-trimethylbenzene
- 1,2,4-trimethylbenzene
- propylbenzene
- isopropylbenzene
> Ba H còn lại trên vòng của 1,3,5-trimethylbenzene tương đương nhau.
? Hỗn hợp benzene và styrene nặng 18,2 g làm mất màu vừa đủ dung dịch chứa 16 g bromine. Phần trăm khối lượng benzene trong hỗn hợp là
= 42,86%
- 57,14%
- 50,00%
- 37,50%
> n(styrene) = 16 : 160 = 0,1 (mol), m = 10,4 g; m(benzene) = 7,8 g; % = 7,8 : 18,2 ≈ 42,86%.
?ds Một kho chứa sơn có hơi toluene trong không khí. Giới hạn tiếp xúc cho phép trong 8 giờ được giả định là 100 mg/m³. Thể tích kho là 200 m³.
+ Khối lượng toluene tối đa trong kho để không vượt giới hạn là 20 g. > 100 · 200 = 20 000 (mg) = 20 (g).
- Nếu 50 mL toluene (D = 0,87 g/mL) bay hơi hết thì nồng độ vẫn dưới giới hạn. > m = 43,5 g, nồng độ 217,5 mg/m³, vượt giới hạn.
+ Mở quạt thông gió giúp giảm nồng độ hơi toluene. > Không khí sạch pha loãng và đẩy hơi toluene ra ngoài.
- Hơi toluene nhẹ hơn không khí nên chỉ tập trung ở gần trần nhà. > M = 92 lớn hơn 29, hơi toluene nặng hơn không khí.
?so Đốt cháy hoàn toàn 10,6 g hỗn hợp các xylene `C8H10` thu được bao nhiêu gam `CO2`? | 35.2 | g
> n(`C8H10`) = 10,6 : 106 = 0,1 (mol); n(`CO2`) = 0,8 mol; m = 0,8 · 44 = 35,2 (g).
?so Sản xuất 1 040 kg styrene từ ethylbenzene với hiệu suất 80% cần bao nhiêu kg ethylbenzene? | 1325 | kg
> n(styrene) = 1 040 : 104 = 10 (kmol); cần 10 : 0,8 = 12,5 (kmol) ethylbenzene; m = 12,5 · 106 = 1325 (kg).
?tl Một arene X chứa 91,3% C về khối lượng, phân tử khối 92. (a) Xác định công thức phân tử, công thức cấu tạo của X. (b) Viết phương trình hóa học của X với `Br2` (`FeBr3`, t°, 1 : 1) và với `Br2` (ánh sáng, 1 : 1).
> a) Số C = 92 · 0,913 : 12 = 7; số H = 92 − 84 = 8. X là `C7H8`, `C6H5CH3` (toluene).<br>b) `C6H5CH3 + Br2 ->[FeBr3, t°] CH3C6H4Br + HBr` (chủ yếu o- và p-bromotoluene)<br>`C6H5CH3 + Br2 ->[ánh sáng] C6H5CH2Br + HBr` (benzyl bromide)
?tl Giải thích vì sao benzene dễ tham gia phản ứng thế hơn phản ứng cộng, mặc dù công thức có ba liên kết đôi.
> Ba liên kết π trong vòng liên hợp với nhau tạo hệ 6 electron π phân bố đều trên cả vòng, làm vòng benzene rất bền. Phản ứng cộng sẽ phá vỡ hệ này nên khó xảy ra, cần điều kiện mạnh. Phản ứng thế thay H bằng nguyên tử hoặc nhóm khác mà vẫn giữ được hệ electron bền của vòng nên dễ xảy ra hơn.
""")
