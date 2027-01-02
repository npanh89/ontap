from thpt import bai
B = bai("hoa12", 29, "Một số tính chất và ứng dụng của phức chất", "🎨", """
👀 | Dấu hiệu tạo phức chất | Kết tủa tan, xuất hiện kết tủa, đổi màu
🔄 | Phản ứng thế phối tử | Phối tử này thay thế phối tử khác
🎨 | Màu sắc của phức chất | Thay đổi theo kim loại và phối tử
💊 | Ứng dụng | Y học, sinh học, hóa phân tích, xúc tác
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Dấu hiệu của phản ứng tạo phức chất
% Kết tủa tan | Đổi màu dung dịch | Xuất hiện kết tủa
* AgCl tan trong dung dịch `NH3` dư tạo `[Ag(NH3)2]^+` :: Kết tủa tan
* Dung dịch `CuSO4` thêm HCl đặc chuyển từ xanh sang vàng lục :: Đổi màu dung dịch
* `AlCl3` tác dụng với NaOH tạo `[Al(OH)3(H2O)3]` :: Xuất hiện kết tủa
@ Hoạt động 2. Ion `Cu^2+` tạo phức chất
Nhỏ từ từ dung dịch `NH3` đến dư vào dung dịch `CuSO4`.
: a) Lúc đầu xuất hiện kết tủa màu [[xanh nhạt|trắng|nâu đỏ]] là [[`Cu(OH)2`|CuO|`CuSO4`]].
: b) Khi `NH3` dư, kết tủa [[tan|không tan]] và dung dịch có màu [[xanh lam đậm|vàng|không màu]].
: c) Phức chất tạo thành là [[`[Cu(NH3)4(H2O)2]^2+`|`[CuCl4]^2-`|`[Cu(OH)6]^4-`]].
: d) Với HCl đặc, `Cu^2+` tạo phức chất [[`[CuCl4]^2-`|`[Cu(NH3)4]^2+`|`[CuCl6]^2+`]] màu vàng.
@ Hoạt động 3. Phản ứng thế phối tử
: a) Phản ứng trong đó phối tử này được thay bằng phối tử khác gọi là phản ứng [[thế phối tử|trung hòa|trùng hợp]].
: b) `[PtCl4]^2- + NH3 -> [PtCl3(NH3)]^- +` [[`Cl^-`|`Cl2`|`NH4^+`]].
: c) `[Fe(H2O)6]^2+ + 6CN^- ->` [[`[Fe(CN)6]^4-`|`[Fe(CN)6]^2+`|`[Fe(CN)6]^3-`]] `+ 6H2O`.
: d) Phản ứng thuận lợi khi phức chất mới [[bền hơn|kém bền hơn]] phức chất ban đầu.
! màu của phức chất phụ thuộc vào nguyên tử trung tâm và phối tử, nên đổi phối tử thường làm đổi màu.
@ Hoạt động 4. Phức chất trong đời sống
% `Mg^2+` | `Fe^2+` | `Co^3+` | `Pt^2+`
* Chlorophyll (diệp lục), giúp quang hợp :: `Mg^2+`
* Hemoglobin, vận chuyển oxygen trong máu :: `Fe^2+`
* Vitamin B12, cần cho tạo hồng cầu :: `Co^3+`
* Cisplatin, thuốc chữa ung thư :: `Pt^2+`
@@ II. Luyện tập
@w Bài 1. Viết phương trình
Viết phương trình ion khi: a) hòa tan AgCl bằng `NH3` dư; b) hòa tan `Cu(OH)2` bằng `NH3` dư; c) thêm HCl đặc vào dung dịch chứa `[Cu(H2O)6]^2+`.
> a) `AgCl + 2NH3 -> [Ag(NH3)2]^+ + Cl^-`<br>b) `Cu(OH)2 + 4NH3 + 2H2O -> [Cu(NH3)4(H2O)2]^2+ + 2OH^-`<br>c) `[Cu(H2O)6]^2+ + 4Cl^-` ⇌ `[CuCl4]^2- + 6H2O`
@w Bài 2. Thí nghiệm với muối đồng
Mô tả cách làm, hiện tượng của thí nghiệm nhỏ dung dịch `NH3` vào dung dịch `CuSO4`. Nêu dấu hiệu chứng tỏ có phức chất mới tạo thành.
> Cho khoảng 1 mL dung dịch `CuSO4` loãng vào ống nghiệm, nhỏ từ từ dung dịch `NH3` và lắc đều. Lúc đầu có kết tủa xanh nhạt `Cu(OH)2`, thêm `NH3` dư thì kết tủa tan, dung dịch có màu xanh lam đậm. Dấu hiệu: kết tủa tan và màu dung dịch đậm lên, khác màu ban đầu. Làm ở nơi thoáng vì `NH3` có mùi khai.
@@ III. Vận dụng
@w Bài 3. Ngộ độc khí CO
Vì sao hít phải khí CO từ bếp than trong phòng kín có thể gây chết người? Cần làm gì để phòng tránh?
> CO liên kết với `Fe^2+` của hemoglobin bền hơn `O2` rất nhiều lần, thay thế phối tử `O2`, làm máu không vận chuyển được oxygen đến các cơ quan. Phòng tránh: không đốt than, không chạy máy phát điện trong phòng kín; khi có người ngạt phải mở cửa, đưa ra chỗ thoáng và gọi cấp cứu 115.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Dấu hiệu nào <b>không</b> phải là dấu hiệu của phản ứng tạo phức chất trong dung dịch?
= khối lượng dung dịch giảm đột ngột
- kết tủa bị hòa tan
- màu dung dịch thay đổi
- xuất hiện kết tủa
> Ba dấu hiệu còn lại là dấu hiệu thường gặp.
? Cho AgCl vào dung dịch `NH3` dư thì
= kết tủa tan tạo dung dịch không màu
- kết tủa chuyển màu xanh
- có khí thoát ra
- không có hiện tượng
> Tạo phức chất `[Ag(NH3)2]^+` tan, không màu.
? Nhỏ từ từ đến dư dung dịch `NH3` vào dung dịch `CuSO4`, hiện tượng cuối cùng là
= dung dịch màu xanh lam đậm
- kết tủa xanh không tan
- dung dịch không màu
- kết tủa nâu đỏ
> Tạo phức chất của `Cu^2+` với `NH3`.
? Khi thêm HCl đặc vào dung dịch `CuSO4` loãng, dung dịch chuyển dần sang màu
= vàng hoặc vàng lục
- tím
- hồng
- đỏ
> Do tạo `[CuCl4]^2-` màu vàng.
? Phản ứng thế phối tử là phản ứng
= phối tử trong phức chất được thay bằng phối tử khác
- nguyên tử trung tâm bị oxi hóa
- phức chất bị phân hủy bởi nhiệt
- kim loại thay thế nguyên tử trung tâm
> Ví dụ `[Cu(H2O)6]^2+` thành `[CuCl4]^2-`.
? Nguyên tử trung tâm của chlorophyll là ion của
= magnesium
- iron
- cobalt
- copper
> Chlorophyll tham gia quang hợp ở lá cây.
? Hemoglobin chứa nguyên tử trung tâm là
= `Fe^2+`
- `Mg^2+`
- `Co^3+`
- `Zn^2+`
> `Fe^2+` trong nhân heme liên kết thuận nghịch với `O2`.
? Vitamin B12 là phức chất của
= cobalt
- iron
- manganese
- nickel
> Thiếu B12 gây thiếu máu, rối loạn thần kinh.
? Phức chất nào được dùng làm thuốc chữa ung thư?
= `[PtCl2(NH3)2]` (cisplatin)
- `[Ag(NH3)2]^+`
- `[CuCl4]^2-`
- `[Fe(CN)6]^4-`
> Đồng phân cis có tác dụng.
? Phức chất nào dùng để nhận biết aldehyde?
= `[Ag(NH3)2]^+`
- `[PtCl4]^2-`
- `[Zn(OH)4]^2-`
- `[Co(NH3)6]^3+`
> Thuốc thử Tollens.
? Dung dịch chứa `[Cu(H2O)6]^2+` có màu
= xanh
- đỏ
- vàng
- không màu
> Màu của dung dịch muối đồng(II).
? Sản phẩm của phản ứng giữa `[Fe(H2O)6]^2+` với `CN^-` dư là
= `[Fe(CN)6]^4-`
- `[Fe(CN)6]^3-`
- `Fe(CN)2` kết tủa
- `[Fe(H2O)6]^3+`
> Cả 6 phối tử nước bị thay bằng 6 `CN^-`.
? Màu của phức chất phụ thuộc vào
= nguyên tử trung tâm và phối tử
- chỉ nhiệt độ
- chỉ khối lượng mol
- chỉ dung tích bình chứa
> Ví dụ cùng `Cu^2+` nhưng khác phối tử thì khác màu.
? Nhỏ dung dịch `NH3` vào dung dịch `AgNO3` đến dư, cuối cùng thu được
= dung dịch trong suốt không màu
- kết tủa nâu không tan
- kết tủa trắng
- dung dịch màu xanh lam đậm
> Kết tủa `Ag2O` tan trong `NH3` dư tạo `[Ag(NH3)2]^+`.
? Thuốc thử nào hòa tan được `Cu(OH)2` do tạo phức chất với ammonia?
= dung dịch `NH3`
- dung dịch NaCl
- nước cất
- dung dịch `Na2SO4`
> `Cu(OH)2 + 4NH3 + 2H2O -> [Cu(NH3)4(H2O)2]^2+ + 2OH^-`.
? Khí CO gây độc vì
= liên kết bền với `Fe^2+` của hemoglobin, ngăn vận chuyển `O2`
- phản ứng với nước trong máu tạo acid mạnh
- hòa tan hồng cầu
- làm máu đông lại
> CO là phối tử mạnh hơn `O2`.
?ds Nhỏ dung dịch `NH3` từ từ đến dư vào dung dịch `CuSO4`.
+ Lúc đầu có kết tủa xanh nhạt. > `Cu(OH)2`.
+ Khi dư `NH3`, kết tủa tan. > Tạo phức chất tan.
- Dung dịch cuối có màu vàng. > Màu xanh lam đậm.
- Nguyên tử H của `NH3` liên kết với `Cu^2+`. > Nguyên tử N.
?ds Xét ứng dụng của phức chất.
+ Phức chất bạc dùng trong thuốc thử Tollens. > `[Ag(NH3)2]^+`.
+ Một số phức chất kim loại làm xúc tác. > Ví dụ phức chất của Pd, Rh.
- Mọi phức chất platinum đều chữa được ung thư. > Chỉ một số như cisplatin.
- Chlorophyll chứa ion `Fe^2+`. > Chứa `Mg^2+`.
?ds Xét phản ứng `[PtCl4]^2- + 2NH3 -> [PtCl2(NH3)2] + 2Cl^-`.
+ Là phản ứng thế phối tử. > 2 `NH3` thay 2 `Cl^-`.
- Số oxi hóa của Pt thay đổi. > Vẫn là +2.
+ Phức chất sản phẩm không mang điện. > 2 – 2 = 0.
+ Phức chất đầu có dạng vuông phẳng. > Như hầu hết phức chất 4 phối tử của `Pt^2+`.
?tl Nêu ba dấu hiệu của phản ứng tạo phức chất trong dung dịch, mỗi dấu hiệu một ví dụ.
> Kết tủa tan: AgCl tan trong `NH3`. Đổi màu: `CuSO4` từ xanh sang vàng khi thêm HCl đặc. Xuất hiện kết tủa: `AlCl3` với NaOH tạo `[Al(OH)3(H2O)3]`.
?tl Kể bốn ứng dụng của phức chất trong đời sống và sản xuất.
> Y học: cisplatin chữa ung thư. Sinh học: hemoglobin, chlorophyll, vitamin B12. Phân tích: nhận biết ion kim loại, aldehyde (Tollens). Công nghiệp: xúc tác tổng hợp hữu cơ, mạ điện, tách vàng.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Cho các chất kết tủa AgCl, `Cu(OH)2`, `BaSO4`, `Fe(OH)3`. Số chất tan trong dung dịch `NH3` dư là
= 2
- 1
- 3
- 4
> AgCl và `Cu(OH)2` tan do tạo phức chất.
? Để phân biệt kết tủa `Cu(OH)2` và `Ni(OH)2` với `Al(OH)3`, dùng dung dịch `NH3` dư thì
= `Al(OH)3` không tan, hai chất còn lại tan
- `Al(OH)3` tan, hai chất còn lại không tan
- cả ba đều tan
- cả ba đều không tan
> `Cu^2+`, `Ni^2+` tạo phức chất với `NH3`, `Al^3+` thì không.
? Hòa tan hoàn toàn 1,435 g AgCl trong `NH3`, số mol `NH3` đã tham gia tạo phức chất là (Ag = 108, Cl = 35,5)
= 0,02 mol
- 0,01 mol
- 0,04 mol
- 0,06 mol
> n(AgCl) = 0,01 mol, mỗi `Ag^+` cần 2 `NH3`.
? Cho 50 mL dung dịch `CuSO4` 0,1 M tác dụng hết với `NH3` dư tạo `[Cu(NH3)4(H2O)2]^2+`. Số mol `NH3` nằm trong phức chất là
= 0,02 mol
- 0,005 mol
- 0,01 mol
- 0,03 mol
> n(`Cu^2+`) = 0,005 mol, nhân 4.
? Thêm nước vào dung dịch chứa `[CuCl4]^2-` màu vàng, dung dịch chuyển dần sang xanh vì
= cân bằng chuyển sang tạo `[Cu(H2O)6]^2+`
- Cu kết tủa
- `Cu^2+` bị khử thành `Cu^+`
- HCl bị phân hủy
> `[CuCl4]^2- + 6H2O` ⇌ `[Cu(H2O)6]^2+ + 4Cl^-`.
? Cho các ứng dụng: (1) nhận biết ion kim loại; (2) chữa ung thư; (3) xúc tác; (4) làm phân đạm chính. Ứng dụng phù hợp của phức chất là
= (1), (2), (3)
- (1), (4)
- (2), (3), (4)
- cả bốn
> Phân đạm chính là urea, muối ammonium, nitrate, không phải phức chất.
? Dung dịch muối `Fe^3+` tác dụng với ion `SCN^-` cho màu đỏ máu do tạo phức chất. Phản ứng này dùng để
= nhận biết ion `Fe^3+`
- nhận biết ion `Na^+`
- điều chế Fe
- làm mềm nước cứng
> `Fe^3+ + SCN^- -> [Fe(SCN)]^2+` (viết gọn).
? Phức chất nào có nhiều khả năng ít tan trong nước nhất?
= `[PtCl2(NH3)2]`
- `[Ag(NH3)2]OH`
- `[Cu(NH3)4](OH)2`
- `Na2[Zn(OH)4]`
> Phức chất không mang điện thường ít tan trong nước.
?ds Một học sinh thêm dung dịch HCl đặc vào ống nghiệm chứa dung dịch `CuSO4`, rồi pha loãng bằng nước.
+ Sau khi thêm HCl đặc, màu chuyển dần từ xanh sang vàng lục. > Tạo `[CuCl4]^2-`.
+ Sau khi pha loãng, màu chuyển về xanh. > Tạo lại `[Cu(H2O)6]^2+`.
- Thí nghiệm chứng tỏ phản ứng thế phối tử luôn một chiều. > Là phản ứng thuận nghịch.
- Có khí `Cl2` thoát ra. > Không có phản ứng oxi hóa – khử.
?ds Xét hemoglobin.
+ `O2` là một phối tử gắn vào `Fe^2+`. > Gắn thuận nghịch.
- CO liên kết với `Fe^2+` yếu hơn `O2`. > Mạnh hơn nhiều lần.
+ Thiếu sắt có thể gây thiếu máu. > Cơ thể không tạo đủ hemoglobin.
+ Mỗi phân tử hemoglobin chứa 4 nhóm heme. > Nên gắn tối đa 4 phân tử `O2`.
?so Để hòa tan hết 2,45 g `Cu(OH)2` bằng `NH3` tạo phức chất `[Cu(NH3)4(H2O)2]^2+` cần ít nhất bao nhiêu mol `NH3`? (Cu = 64, O = 16, H = 1; coi phản ứng hoàn toàn) | 0.1 | mol
> n(`Cu(OH)2`) = 2,45/98 = 0,025 mol, n(`NH3`) = 0,1 mol.
?so Một phân tử hemoglobin gắn tối đa 4 phân tử `O2`. Số mol `O2` tối đa do 0,005 mol hemoglobin vận chuyển là bao nhiêu? | 0.02 | mol
> 4·0,005 = 0,02 mol.
?so Hòa tan 5 g `CuSO4·5H2O` (M = 250) vào nước rồi thêm `NH3` dư. Khối lượng ion phức chất `[Cu(NH3)4(H2O)2]^2+` tạo thành là bao nhiêu gam? (Cu = 64, N = 14, H = 1, O = 16) | 3.36 | g
> n = 0,02 mol; M = 64 + 68 + 36 = 168; m = 3,36 g.
?tl Có ba ống nghiệm chứa dung dịch `NiSO4`, `AlCl3`, `AgNO3`. Dùng dung dịch `NH3` nhận biết từng dung dịch, mô tả hiện tượng.
> Nhỏ từ từ `NH3` đến dư: `NiSO4` (dung dịch ban đầu màu lục) tạo kết tủa lục rồi tan thành dung dịch xanh tím; `AlCl3` tạo kết tủa keo trắng không tan; `AgNO3` tạo kết tủa nâu rồi tan thành dung dịch không màu.
# nc | Vận dụng, nâng cao | Nâng cao | 30
? Một nữ trang bạc bị xỉn. Người thợ ngâm trong dung dịch chứa `CN^-` để làm sạch vì
= `CN^-` tạo phức chất bền với `Ag^+`, hòa tan lớp `Ag2S`
- `CN^-` khử Ag thành `Ag^+`
- `CN^-` tạo kết tủa che lớp xỉn
- `CN^-` làm bạc nóng chảy
> Cyanide cực độc, chỉ dùng trong cơ sở được cấp phép; ở nhà nên dùng giấy nhôm và dung dịch baking soda.
? Cobalt(II) chloride khan màu xanh, khi hút ẩm chuyển hồng do tạo `[Co(H2O)6]^2+`. Ứng dụng của tính chất này là
= làm giấy, hạt chỉ thị độ ẩm
- làm thuốc nhuộm vải không phai
- làm xúc tác tổng hợp ammonia
- làm phân bón
> Hạt hút ẩm silica gel có chỉ thị dựa vào sự đổi màu này.
? Khi nhỏ dung dịch `NH3` vào hỗn hợp kết tủa AgCl và AgI, AgCl tan còn AgI hầu như không tan vì
= AgI có độ tan nhỏ hơn AgCl rất nhiều
- `I^-` không phải là phối tử
- AgI không chứa ion `Ag^+`
- AgI phản ứng với `NH3` tạo kết tủa mới
> Nồng độ `Ag^+` từ AgI quá nhỏ để tạo đủ phức chất với `NH3`.
?ds Phân tích lượng chloride: cho 20 mL nước mẫu tác dụng với `AgNO3` dư thu được 0,287 g kết tủa AgCl, rồi cho kết tủa vào `NH3` dư (Ag = 108, Cl = 35,5).
+ Số mol `Cl^-` trong mẫu là 0,002 mol. > 0,287/143,5.
+ Nồng độ `Cl^-` là 0,1 M. > 0,002/0,02.
+ Kết tủa tan hết trong `NH3` dư chứng tỏ không lẫn AgI. > AgI hầu như không tan trong `NH3`.
- Cần ít nhất 0,002 mol `NH3` để hòa tan kết tủa. > Cần ít nhất 0,004 mol.
?so Hỗn hợp 4,9 g gồm `Cu(OH)2` và `Al(OH)3`. Cho vào dung dịch `NH3` dư, chất rắn còn lại nặng 3,9 g. Phần trăm khối lượng `Cu(OH)2` là bao nhiêu? (làm tròn đến hàng phần mười) | 20.4 | %
> `Al(OH)3` không tan nên m(`Cu(OH)2`) = 1,0 g, chiếm 1/4,9 = 20,4%.
?tl Viết phương trình thế phối tử khi: a) 6 phối tử `H2O` trong `[Co(H2O)6]^2+` được thay hết bằng `NH3`; b) 2 phối tử `Cl^-` trong `[PtCl4]^2-` được thay bằng `NH3`. Điện tích của phức chất thay đổi thế nào, vì sao?
> a) `[Co(H2O)6]^2+ + 6NH3 -> [Co(NH3)6]^2+ + 6H2O`. Điện tích vẫn là 2+ vì cả hai phối tử đều trung hòa điện.<br>b) `[PtCl4]^2- + 2NH3 -> [PtCl2(NH3)2] + 2Cl^-`. Điện tích từ 2– thành 0 vì mất hai phối tử mang điện 1–, thay bằng hai phối tử trung hòa.
""")
