from thpt import bai
B = bai("hoa12", 16, "Điện phân", "⚡", """
⚡ | Hiện tượng điện phân | Dùng dòng điện một chiều gây ra phản ứng oxi hóa – khử
↔️ | Thứ tự điện phân | Ở cathode, ở anode, vai trò của nước
🏭 | Ứng dụng | Sản xuất, tinh chế kim loại, mạ điện
🧮 | Mở rộng: tính lượng chất | Dùng công thức n(e) = I·t/F
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Điện phân là gì?
{{dien_phan('NaCl nóng chảy',k1='Na',k2='Cl₂')}}
: a) Điện phân là quá trình [[oxi hóa – khử|trao đổi ion|trung hòa]] xảy ra ở các điện cực khi có dòng điện [[một chiều|xoay chiều]] đi qua chất điện li nóng chảy hoặc dung dịch chất điện li.
: b) Ion dương (cation) đi về [[cathode|anode]], là cực [[âm|dương]] của bình điện phân.
: c) Ở cathode xảy ra [[sự khử|sự oxi hóa]]: `Na^+ + 1e -> Na`.
: d) Ở anode xảy ra [[sự oxi hóa|sự khử]]: `2Cl^- -> Cl2 + 2e`.
: e) Phương trình chung: 2NaCl –(đpnc)→ [[2Na + `Cl2`|Na + Cl|2NaOH + `Cl2`]].
! điện phân tiêu thụ điện năng; cathode nối cực âm, anode nối cực dương của nguồn.
@ Hoạt động 2. Thứ tự điện phân trong dung dịch
: a) Ở cathode, chất có tính oxi hóa [[mạnh hơn|yếu hơn]] bị khử trước. Ví dụ `Ag^+` bị khử trước [[`Cu^2+`|`Au^3+`]].
: b) Các ion `K^+, Na^+, Ca^2+, Mg^2+, Al^3+` trong dung dịch không bị khử, thay vào đó nước bị khử: `2H2O + 2e ->` [[`H2 + 2OH^-`|`O2 + 4H^+`|`H2 + O2`]].
: c) Ở anode, thứ tự bị oxi hóa là `I^-`, `Br^-`, [[`Cl^-`|`SO4^2-`|`NO3^-`]], rồi đến `H2O`.
: d) Các ion `SO4^2-, NO3^-` không bị oxi hóa, thay vào đó nước bị oxi hóa: `2H2O ->` [[`O2 + 4H^+ + 4e`|`H2 + 2OH^-`|`O2 + 2H2 + 4e`]].
@ Hoạt động 3. Điện phân dung dịch NaCl bão hòa
{{dien_phan('dung dịch NaCl bão hòa',k1='khí H₂',k2='khí Cl₂',ngan=True)}}
: a) Khí thoát ra ở cathode là [[`H2`|`Cl2`|`O2`]], ở anode là [[`Cl2`|`H2`|`O2`]].
: b) Phương trình: `2NaCl + 2H2O -> 2NaOH + H2 + Cl2` (điện phân dung dịch, có [[màng ngăn|xúc tác|đun nóng]]).
: c) Nếu không có màng ngăn, `Cl2` tác dụng với NaOH tạo ra [[nước Javel|nước vôi trong|nước chlorine]].
@ Hoạt động 4. Ứng dụng của điện phân
% Điện phân nóng chảy | Điện phân dung dịch | Mạ điện
* Sản xuất Na, Mg, Al :: Điện phân nóng chảy
* Tinh chế đồng thô thành đồng tinh khiết :: Điện phân dung dịch
* Phủ lớp bạc mỏng lên thìa thép :: Mạ điện
* Sản xuất NaOH và `Cl2` từ nước muối :: Điện phân dung dịch
@@ II. Luyện tập
@ Bài 1. Sản phẩm ở cathode khi điện phân dung dịch (điện cực trơ)
% Cu | `H2` | Ag
* Dung dịch `CuSO4` :: Cu
* Dung dịch `AgNO3` :: Ag
* Dung dịch `Na2SO4` :: `H2`
* Dung dịch `CuCl2` :: Cu
* Dung dịch KCl :: `H2`
@w Bài 2. Điện phân dung dịch `CuSO4`
Viết quá trình ở mỗi điện cực và phương trình điện phân dung dịch `CuSO4` với điện cực trơ. Môi trường dung dịch thay đổi thế nào?
> Cathode: `Cu^2+ + 2e -> Cu`. Anode: `2H2O -> O2 + 4H^+ + 4e`.<br>Phương trình: `2CuSO4 + 2H2O -> 2Cu + O2 + 2H2SO4`. Dung dịch nhạt màu xanh dần và có tính acid, pH giảm.
@w Bài 3. Mở rộng: tính lượng chất khi điện phân
Số mol electron đi qua bình điện phân tính theo công thức n(e) = I·t/F (I: cường độ dòng điện, A; t: thời gian, giây; F = 96 500 C/mol). Áp dụng: điện phân dung dịch `CuSO4` dư với I = 1,93 A trong 1 000 giây. Tính khối lượng Cu thu được (Cu = 64).
> n(e) = I·t/F = 1,93·1 000/96 500 = 0,02 mol. n(Cu) = 0,02/2 = 0,01 mol. m(Cu) = 0,64 g.
@@ III. Vận dụng
@w Bài 4. Mạ bạc chiếc thìa
Muốn mạ bạc cho một chiếc thìa thép thì nối thìa với cực nào của nguồn? Cực còn lại làm bằng gì, dung dịch là gì? Nêu hai lợi ích của việc mạ.
> Thìa nối với cực âm (cathode), anode là thanh bạc, dung dịch chứa ion `Ag^+` (trong thực tế dùng dung dịch phức của bạc). Ở cathode: `Ag^+ + 1e -> Ag` bám lên thìa; ở anode: `Ag -> Ag^+ + 1e`. Lợi ích: làm đẹp và chống ăn mòn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Điện phân là quá trình
= oxi hóa – khử xảy ra ở điện cực nhờ dòng điện một chiều
- oxi hóa – khử tự xảy ra và sinh ra dòng điện
- phân li chất thành ion khi tan trong nước
- phân hủy chất bằng nhiệt
> Điện phân cần cung cấp điện năng, ngược với pin điện hóa.
? Trong bình điện phân, cathode là
= cực âm, xảy ra sự khử
- cực âm, xảy ra sự oxi hóa
- cực dương, xảy ra sự khử
- cực dương, xảy ra sự oxi hóa
> Cathode luôn là nơi xảy ra sự khử; ở bình điện phân nó nối với cực âm của nguồn.
? Khi điện phân NaCl nóng chảy, ở cathode thu được
= Na
- `Cl2`
- NaOH
- `H2`
> `Na^+ + 1e -> Na`. Không có nước nên không tạo NaOH, `H2`.
? Điện phân dung dịch `CuCl2` với điện cực trơ, ở anode thu được
= `Cl2`
- Cu
- `H2`
- `O2`
> `2Cl^- -> Cl2 + 2e`.
? Quá trình nước bị khử ở cathode là
= `2H2O + 2e -> H2 + 2OH^-`
- `2H2O -> O2 + 4H^+ + 4e`
- `H2O -> H^+ + OH^-`
- `2H2O -> 2H2 + O2`
> Sự khử là quá trình nhận electron.
? Điện phân dung dịch NaCl bão hòa có màng ngăn, thu được
= NaOH, `H2`, `Cl2`
- Na, `Cl2`
- NaClO, `H2`
- NaOH, `O2`, `Cl2`
> `2NaCl + 2H2O -> 2NaOH + H2 + Cl2`.
? Nước Javel được tạo ra khi điện phân dung dịch NaCl bão hòa
= không có màng ngăn
- có màng ngăn
- ở trạng thái nóng chảy
- với anode bằng đồng
> `Cl2 + 2NaOH -> NaCl + NaClO + H2O`.
? Ion nào sau đây <b>không</b> bị khử ở cathode khi điện phân dung dịch?
= `K^+`
- `Ag^+`
- `Cu^2+`
- `Au^3+`
> `K^+` có tính oxi hóa rất yếu, nước bị khử thay.
? Ion nào bị oxi hóa trước nhất ở anode trơ khi điện phân dung dịch chứa các ion sau?
= `I^-`
- `Br^-`
- `Cl^-`
- `SO4^2-`
> Thứ tự là `I^-`, `Br^-`, `Cl^-`, rồi đến nước; `SO4^2-` không bị oxi hóa.
? Trong công nghiệp, kim loại nào được sản xuất bằng điện phân nóng chảy?
= Al
- Cu
- Ag
- Fe
> Al là kim loại mạnh, được điện phân từ `Al2O3` nóng chảy.
? Khi mạ kẽm lên đinh thép bằng phương pháp điện phân, đinh thép được
= nối với cực âm của nguồn điện
- nối với cực dương của nguồn điện
- đặt giữa hai điện cực, không nối với nguồn
- nhúng vào kẽm nóng chảy
> Vật cần mạ là cathode để ion `Zn^2+` bị khử thành Zn bám lên.
? Khi tinh chế đồng bằng điện phân, anode làm bằng
= đồng thô
- đồng tinh khiết
- than chì
- platinum
> Đồng thô tan ra ở anode, đồng tinh khiết bám ở cathode.
? Số mol electron trao đổi khi điện phân được tính theo công thức
= n = I·t/F
- n = F/(I·t)
- n = I·F/t
- n = t·F/I
> Điện lượng q = I·t, mỗi mol electron mang điện lượng F.
? Điện phân dung dịch `AgNO3` với điện cực trơ, khí thoát ra ở anode là
= `O2`
- `H2`
- `NO2`
- `N2`
> `NO3^-` không bị oxi hóa nên nước bị oxi hóa: `2H2O -> O2 + 4H^+ + 4e`.
? So với pin điện hóa, bình điện phân khác ở chỗ
= biến điện năng thành hóa năng
- biến hóa năng thành điện năng
- cathode xảy ra sự khử
- anode xảy ra sự oxi hóa
> Hai ý sau giống nhau ở cả pin và bình điện phân.
? Lớp mạ crom trên vòi nước có tác dụng chính là
= chống ăn mòn và làm đẹp
- tăng khả năng dẫn điện
- làm vòi nước nhẹ hơn
- giảm nhiệt độ của nước
> Crom bền, sáng bóng.
?ds Xét bình điện phân đang hoạt động.
+ Anode nối với cực dương của nguồn. > Anion đi về anode.
+ Ở anode xảy ra sự oxi hóa. > Giống như trong pin.
- Cation đi về anode. > Cation mang điện dương nên đi về cathode (cực âm).
- Có thể dùng dòng điện xoay chiều. > Phải dùng dòng một chiều để hai cực không đổi dấu.
?ds Điện phân dung dịch `CuSO4` với điện cực trơ.
+ Ở cathode có lớp kim loại đỏ bám vào. > Đó là Cu.
- Ở anode thoát ra khí `SO2`. > Khí là `O2`.
+ pH của dung dịch giảm dần. > Sinh ra `H^+`.
+ Màu xanh của dung dịch nhạt dần. > Nồng độ `Cu^2+` giảm.
?ds Xét ứng dụng của điện phân.
- Điện phân dung dịch NaCl để sản xuất kim loại Na. > Trong dung dịch, nước bị khử nên không thu được Na.
+ Điện phân nóng chảy `Al2O3` để sản xuất Al. > Có thêm cryolite để hạ nhiệt độ nóng chảy.
+ Mạ điện giúp bảo vệ kim loại khỏi bị ăn mòn. > Lớp mạ ngăn kim loại tiếp xúc với môi trường.
- Mạ điện cần dùng vật cần mạ làm anode. > Vật cần mạ là cathode.
?tl So sánh pin điện hóa và bình điện phân về: sự chuyển hóa năng lượng, dấu của anode và cathode, quá trình ở mỗi điện cực.
> Pin: hóa năng thành điện năng, anode là cực âm, cathode là cực dương. Bình điện phân: điện năng thành hóa năng, anode là cực dương, cathode là cực âm. Giống nhau: anode xảy ra sự oxi hóa, cathode xảy ra sự khử.
?tl Viết các quá trình ở điện cực và phương trình khi điện phân: a) `MgCl2` nóng chảy; b) dung dịch `CuCl2` (điện cực trơ).
> a) Cathode: `Mg^2+ + 2e -> Mg`; anode: `2Cl^- -> Cl2 + 2e`; `MgCl2 -> Mg + Cl2`. b) Cathode: `Cu^2+ + 2e -> Cu`; anode: `2Cl^- -> Cl2 + 2e`; `CuCl2 -> Cu + Cl2`.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Điện phân dung dịch `Na2SO4` với điện cực trơ thực chất là
= điện phân nước
- điện phân thu được Na và `SO2`
- điện phân thu được NaOH và `H2SO4` tách riêng trong bình không ngăn
- phản ứng trao đổi ion
> `Na^+`, `SO4^2-` không tham gia; `2H2O -> 2H2 + O2`.
? Điện phân dung dịch chứa đồng thời `Ag^+`, `Cu^2+`, `Zn^2+` cùng nồng độ. Kim loại bám lên cathode đầu tiên là
= Ag
- Cu
- Zn
- cả ba cùng lúc
> `Ag^+` có tính oxi hóa mạnh nhất nên bị khử trước.
? Dung dịch nào sau khi điện phân một thời gian (điện cực trơ) có pH tăng?
= NaCl (có màng ngăn)
- `CuSO4`
- `AgNO3`
- `Na2SO4`
> Điện phân NaCl tạo NaOH. `CuSO4`, `AgNO3` tạo acid; `Na2SO4` chỉ điện phân nước nên pH không đổi.
? Điện phân dung dịch `AgNO3` với cường độ 0,965 A trong 500 giây (F = 96 500 C/mol). Khối lượng Ag thu được là
= 0,54 g
- 1,08 g
- 0,27 g
- 5,40 g
> n(e) = 0,965·500/96 500 = 0,005 mol = n(Ag). m = 0,005·108 = 0,54 g.
? Điện phân NaCl nóng chảy thu được 2,479 L khí `Cl2` (đkc). Khối lượng Na thu được là
= 4,6 g
- 2,3 g
- 9,2 g
- 1,15 g
> n(`Cl2`) = 0,1 mol, n(Na) = 0,2 mol, m = 4,6 g.
? Khi điện phân dung dịch `CuSO4` với anode bằng đồng thì
= nồng độ `CuSO4` hầu như không đổi
- nồng độ `CuSO4` giảm dần đến hết
- ở anode có khí `O2` thoát ra mạnh
- khối lượng cathode giảm
> Anode tan: `Cu -> Cu^2+ + 2e`, cathode: `Cu^2+ + 2e -> Cu`, lượng `Cu^2+` được bù lại.
? Để sản xuất nhôm, người ta thêm cryolite vào `Al2O3` chủ yếu nhằm
= hạ nhiệt độ nóng chảy của hỗn hợp
- tăng khối lượng nhôm thu được vì cryolite là nguồn nhôm chính
- làm chất khử `Al2O3`
- làm điện cực
> Nhiệt độ nóng chảy giảm từ khoảng 2 000 °C xuống khoảng 1 000 °C, tiết kiệm năng lượng.
? Vì sao phải dùng màng ngăn khi sản xuất NaOH từ dung dịch NaCl?
= Để `Cl2` không tác dụng với NaOH
- Để tăng nhiệt độ dung dịch
- Để `Na^+` không đi về cathode
- Để nước không bị khử
> Không có màng ngăn sẽ tạo nước Javel.
? Điện phân dung dịch X với điện cực trơ thấy khí thoát ra ở cả hai điện cực ngay từ đầu. X có thể là
= dung dịch KCl
- dung dịch `CuSO4`
- dung dịch `AgNO3`
- dung dịch `CuCl2`
> KCl: cathode cho `H2`, anode cho `Cl2`. Ba chất còn lại cho kim loại ở cathode.
? Cùng cho điện lượng 0,2 mol electron đi qua các bình, bình nào thu được khối lượng kim loại lớn nhất? (Cu = 64, Ag = 108, Al = 27, Mg = 24)
= Dung dịch `AgNO3`
- Dung dịch `CuSO4`
- `Al2O3` nóng chảy
- `MgCl2` nóng chảy
> Ag: 0,2·108 = 21,6 g; Cu: 0,1·64 = 6,4 g; Al: 0,2/3·27 = 1,8 g; Mg: 0,1·24 = 2,4 g.
?ds Điện phân dung dịch NaCl bão hòa, điện cực trơ, có màng ngăn.
+ Khí ở cathode cháy được với ngọn lửa xanh nhạt. > Đó là `H2`.
+ Nhỏ phenolphthalein vào dung dịch gần cathode thấy màu hồng. > Có `OH^-`.
- Thể tích khí ở hai điện cực luôn theo tỉ lệ 2 : 1. > Lí thuyết tỉ lệ `H2` : `Cl2` là 1 : 1.
- Ion `Na^+` bị khử thành Na. > Nước bị khử thay cho `Na^+`.
?ds Điện phân dung dịch `CuSO4` dư bằng dòng điện 9,65 A trong 200 giây (F = 96 500 C/mol, Cu = 64), điện cực trơ.
+ Số mol electron trao đổi là 0,02 mol. > 9,65·200/96 500 = 0,02.
+ Khối lượng Cu bám ở cathode là 0,64 g. > n(Cu) = 0,01 mol.
- Thể tích khí thu được ở anode là 0,2479 L (đkc). > n(`O2`) = 0,02/4 = 0,005 mol, V = 0,124 L.
- Khối lượng dung dịch giảm 0,64 g. > Giảm 0,64 + 0,005·32 = 0,8 g.
?so Điện phân dung dịch `CuSO4` dư với I = 5 A trong 1 930 giây. Khối lượng Cu thu được là bao nhiêu gam? (F = 96 500 C/mol, Cu = 64) | 3.2 | g
> n(e) = 5·1 930/96 500 = 0,1 mol, n(Cu) = 0,05 mol, m = 3,2 g.
?so Muốn mạ 1,08 g Ag lên một vật bằng dòng điện 0,5 A thì cần thời gian bao nhiêu giây? (F = 96 500 C/mol, Ag = 108) | 1930 | giây
> n(e) = n(Ag) = 0,01 mol. t = 0,01·96 500/0,5 = 1930 giây.
?so Điện phân nóng chảy `Al2O3` thu được 5,4 tấn Al. Khối lượng `Al2O3` đã bị điện phân theo lí thuyết là bao nhiêu tấn? (Al = 27, O = 16) | 10.2 | tấn
> Cứ 102 tấn `Al2O3` cho 54 tấn Al. m = 5,4·102/54 = 10,2 tấn.
?so Điện phân dung dịch NaCl có màng ngăn thu được 0,5 mol `H2`. Khối lượng NaOH tạo ra là bao nhiêu gam? (NaOH = 40) | 40 | g
> `2NaCl + 2H2O -> 2NaOH + H2 + Cl2`: n(NaOH) = 2·0,5 = 1 mol, m = 40 g.
?tl Điện phân 200 mL dung dịch `CuSO4` 0,5 M (điện cực trơ) với I = 3,86 A trong 2 500 giây. Tính khối lượng Cu, thể tích khí thu được (đkc) và nồng độ mol các chất trong dung dịch sau điện phân. Coi thể tích dung dịch không đổi, F = 96 500 C/mol.
> n(e) = 3,86·2 500/96 500 = 0,1 mol. n(Cu) = 0,05 mol, m = 3,2 g. n(`O2`) = 0,1/4 = 0,025 mol, V = 0,620 L. `CuSO4` ban đầu 0,1 mol, còn 0,05 mol: 0,25 M. `2CuSO4 + 2H2O -> 2Cu + O2 + 2H2SO4` nên n(`H2SO4`) = 0,05 mol: 0,25 M.
# nc | Vận dụng, nâng cao | Nâng cao | 40
? Mắc nối tiếp hai bình điện phân: bình 1 chứa dung dịch `AgNO3` dư, bình 2 chứa dung dịch `CuSO4` dư. Khi bình 1 thu được 2,16 g Ag thì bình 2 thu được lượng Cu là
= 0,64 g
- 1,28 g
- 0,32 g
- 2,16 g
> Mắc nối tiếp nên số mol electron bằng nhau: 0,02 mol. n(Cu) = 0,01 mol, m = 0,64 g.
? Điện phân dung dịch chứa 0,1 mol `CuSO4` và 0,1 mol NaCl (điện cực trơ). Khí thoát ra đầu tiên ở anode là
= `Cl2`
- `O2`
- `H2`
- `SO2`
> `Cl^-` bị oxi hóa trước nước.
? Khi tinh chế đồng, các kim loại Ag, Au lẫn trong đồng thô sẽ
= rơi xuống đáy bình thành bùn anode
- tan vào dung dịch rồi bám lên cathode
- bay hơi ở anode
- tan vào dung dịch và ở lại dung dịch
> Ag, Au khử yếu hơn Cu nên không bị oxi hóa khi Cu còn tan, chúng tách ra và lắng xuống.
? Một thiết bị sản xuất nước Javel gia đình điện phân nước muối. Phát biểu đúng là
= Cần đặt thiết bị nơi thoáng vì có khí `H2` thoát ra
- Nên dùng giấm pha vào nước muối để tăng hiệu quả
- Sản phẩm có thể trộn với nước tẩy bồn cầu chứa HCl
- Sản phẩm không có tính tẩy màu
> `H2` dễ cháy nổ. Trộn nước Javel với acid giải phóng `Cl2` độc.
?ds Điện phân dung dịch chứa 0,2 mol `CuSO4` và 0,2 mol NaCl (điện cực trơ, không màng ngăn) đến khi `Cu^2+` vừa bị khử hết.
+ Số mol electron trao đổi là 0,4 mol. > `Cu^2+` nhận 2·0,2 = 0,4 mol.
+ Anode thu được cả `Cl2` và `O2`. > `Cl^-` chỉ nhường 0,2 mol electron, phần còn lại do nước nhường.
- Số mol `Cl2` thu được là 0,2 mol. > 0,2 mol `Cl^-` tạo 0,1 mol `Cl2`.
- Dung dịch thu được có pH lớn hơn 7. > Nước bị oxi hóa ở anode sinh ra `H^+` nên pH nhỏ hơn 7.
?ds Một xưởng mạ niken dùng dung dịch `NiSO4`, anode là thanh Ni.
+ Ở cathode: `Ni^2+ + 2e -> Ni`. > Ni bám lên vật cần mạ.
+ Thanh Ni ở anode mòn dần. > `Ni -> Ni^2+ + 2e`.
- Có thể xả thẳng nước thải xưởng mạ ra sông. > Nước thải chứa ion kim loại nặng, phải xử lí trước.
- Mạ càng nhanh bằng dòng điện càng lớn thì lớp mạ càng mịn và bền. > Dòng quá lớn làm lớp mạ xốp, dễ bong.
?so Điện phân dung dịch `CuSO4` (điện cực trơ) thì khối lượng dung dịch giảm 8 g. Khối lượng Cu bám trên cathode là bao nhiêu gam? Biết `CuSO4` còn dư (Cu = 64, O = 16). | 6.4 | g
> Gọi n(Cu) = 2x, n(`O2`) = x: 128x + 32x = 8, x = 0,05. m(Cu) = 0,1·64 = 6,4 g.
?so Một nhà máy nhôm tiêu thụ 13 500 kWh điện để sản xuất 1 tấn nhôm từ quặng, còn tái chế 1 tấn nhôm chỉ cần 5% lượng điện đó (số liệu giả định). Tái chế 1 tấn nhôm tiết kiệm được bao nhiêu kWh? | 12825 | kWh
> Tiết kiệm 95%: 13 500·0,95 = 12825 kWh.
?tl Cần mạ lớp bạc dày 0,01 mm lên một tấm huy chương có tổng diện tích 50 cm² bằng dòng điện 1 A. Tính thời gian mạ. Cho khối lượng riêng của bạc 10,5 g/cm³, hiệu suất 100%, F = 96 500 C/mol, Ag = 108.
> Thể tích lớp mạ: 50·0,001 = 0,05 cm³. m(Ag) = 0,525 g, n(Ag) = 0,525/108 ≈ 0,00486 mol. t = n·F/I ≈ 0,00486·96 500/1 ≈ 469 giây, khoảng 7 phút 49 giây.
?tl Vì sao không thể sản xuất nhôm bằng cách điện phân dung dịch `AlCl3`? Vì sao trong công nghiệp không điện phân `AlCl3` nóng chảy?
> Trong dung dịch, `Al^3+` không bị khử, nước bị khử trước tạo `H2` nên không thu được Al. `AlCl3` là hợp chất có tính cộng hóa trị, dễ thăng hoa khi đun nóng nên không điện phân nóng chảy được thuận lợi; vì vậy người ta điện phân `Al2O3` nóng chảy trong cryolite.
""")
