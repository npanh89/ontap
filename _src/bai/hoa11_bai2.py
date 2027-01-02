from hoa11 import bai
B = bai(2, "Cân bằng trong dung dịch nước", "💧", """
⚡ | Sự điện li | Chất điện li mạnh, chất điện li yếu
🔄 | Thuyết Brønsted – Lowry | Acid cho proton, base nhận proton
🌈 | pH và chất chỉ thị | Tích số ion của nước, môi trường dung dịch
🧪 | Chuẩn độ, thủy phân ion | Xác định nồng độ, môi trường dung dịch muối
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Sự điện li
: a) Quá trình phân li các chất trong nước tạo thành [[ion|phân tử|nguyên tử]] gọi là sự điện li. Chất tan trong nước phân li ra ion gọi là [[chất điện li|chất xúc tác|dung môi]].
: b) Chất điện li mạnh là chất khi tan trong nước [[hầu hết các phân tử chất tan đều phân li|chỉ một phần nhỏ phân li|không phân li]], phương trình dùng mũi tên [[→|⇌]].
: c) Chất điện li mạnh gồm: acid mạnh, base mạnh và [[hầu hết các muối|nước|mọi acid]].
: d) `CH3COOH` là chất điện li [[yếu|mạnh]], phương trình: `CH3COOH <=> CH3COO^- + H^+`.
: e) Đường saccharose, ethanol là [[chất không điện li|chất điện li mạnh|chất điện li yếu]].
! acid mạnh thường gặp: HCl, HBr, HI, `HNO3`, `HClO4`, `H2SO4`. Base mạnh: NaOH, KOH, `Ba(OH)2`, `Ca(OH)2`.
@ Hoạt động 2. Thuyết Brønsted – Lowry về acid, base
: a) Acid là chất [[cho|nhận]] proton (`H^+`), base là chất [[nhận|cho]] proton.
: b) Trong phản ứng `NH3 + H2O <=> NH4^+ + OH^-`, ở chiều thuận `NH3` là [[base|acid]], `H2O` là [[acid|base]].
: c) Trong phản ứng `HCl + H2O -> H3O^+ + Cl^-`, `H2O` là [[base|acid]].
: d) Chất vừa có thể cho vừa có thể nhận proton, như `H2O`, `HCO3^-`, gọi là chất [[lưỡng tính|trung tính|xúc tác]].
@ Hoạt động 3. pH của dung dịch
: a) Ở 25 °C, tích số ion của nước `[H^+]` · `[OH^-]` bằng [[10⁻¹⁴|10⁻⁷|10¹⁴]].
: b) Nếu `[H^+]` = 10⁻ᵃ M thì pH bằng [[a|−a|14 − a]].
: c) Dung dịch có pH nhỏ hơn 7 có môi trường [[acid|base|trung tính]]; pH lớn hơn 7 có môi trường [[base|acid|trung tính]].
: d) Dung dịch HCl 0,01 M có pH bằng [[2|1|12]]; dung dịch NaOH 0,01 M có pH bằng [[12|2|10]].
: e) Phenolphthalein không màu khi pH nhỏ hơn 8, chuyển sang màu [[hồng|xanh|vàng]] trong dung dịch base.
! $pH = -\lg[H^+]$, từ đó $[H^+] = 10^{-pH}$. Ở 25 °C, $[H^+]\cdot[OH^-] = 10^{-14}$.
@ Hoạt động 4. Chuẩn độ acid – base
Chuẩn độ dung dịch HCl bằng dung dịch NaOH đã biết nồng độ, chỉ thị phenolphthalein.
: a) Dung dịch NaOH được cho vào [[burette|pipette|ống đong]], dung dịch HCl cùng chỉ thị đựng trong [[bình tam giác|burette|phễu chiết]].
: b) Dừng chuẩn độ khi dung dịch trong bình tam giác chuyển từ không màu sang [[hồng nhạt, bền khoảng 30 giây|đỏ đậm|xanh lam]].
: c) Tại điểm tương đương: $C_{HCl}\cdot V_{HCl}$ [[bằng|lớn hơn|nhỏ hơn]] $C_{NaOH}\cdot V_{NaOH}$.
@ Hoạt động 5. Sự thủy phân của ion
% Acid | Base | Trung tính
* Dung dịch `Na2CO3` :: Base
* Dung dịch `AlCl3` :: Acid
* Dung dịch `FeCl3` :: Acid
* Dung dịch NaCl :: Trung tính
! ion `Al^3+`, `Fe^3+` phản ứng với nước cho `H^+`; ion `CO3^2-` phản ứng với nước cho `OH^-`.
@@ II. Luyện tập
@ Bài 1. Phân loại
% Chất điện li mạnh | Chất điện li yếu | Chất không điện li
* `HNO3` :: Chất điện li mạnh
* HF :: Chất điện li yếu
* `C2H5OH` :: Chất không điện li
* `K2SO4` :: Chất điện li mạnh
* `C12H22O11` (đường) :: Chất không điện li
@ Bài 2. Tính nồng độ ion
Hòa tan hoàn toàn 0,1 mol `Al2(SO4)3` vào nước được 1 L dung dịch.
: a) Nồng độ `Al^3+` là [[0,2|0,1|0,3]] M.
: b) Nồng độ `SO4^2-` là [[0,3|0,1|0,2]] M.
@w Bài 3. Phản ứng của ion với nước
Viết phương trình cho thấy dung dịch `Na2CO3` có môi trường base, dung dịch `FeCl3` có môi trường acid.
> `Na2CO3 -> 2Na^+ + CO3^2-`; `CO3^2- + H2O <=> HCO3^- + OH^-`, sinh ra `OH^-` nên môi trường base.<br>`FeCl3 -> Fe^3+ + 3Cl^-`; `Fe^3+ + H2O <=> [Fe(OH)]^2+ + H^+`, sinh ra `H^+` nên môi trường acid.
@@ III. Vận dụng
@w Bài 4. Phèn chua làm trong nước
Giải thích vì sao phèn chua `KAl(SO4)2·12H2O` làm trong nước đục.
> Khi tan trong nước, phèn chua phân li ra ion `Al^3+`. Ion này phản ứng với nước: `Al^3+ + 3H2O <=> Al(OH)3 + 3H^+`.<br>`Al(OH)3` dạng keo có bề mặt lớn, hấp phụ các hạt đất lơ lửng, kéo chúng lắng xuống đáy nên nước trở nên trong.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Chất nào sau đây là chất điện li mạnh?
= `NaNO3`
- `CH3COOH`
- HF
- `H2O`
> Hầu hết các muối tan đều phân li hoàn toàn.
? Chất nào sau đây <b>không</b> phải là chất điện li?
= `C2H5OH`
- NaCl
- HCl
- KOH
> Ethanol tan trong nước dưới dạng phân tử.
? Phương trình điện li viết đúng là
= `H2SO4 -> 2H^+ + SO4^2-`
- `CH3COOH -> CH3COO^- + H^+`
- `NaCl <=> Na^+ + Cl^-`
- `Ca(OH)2 -> Ca^+ + 2OH^-`
> Acid yếu dùng ⇌, muối dùng →, ion calcium là `Ca^2+`. Ở lớp 11, có thể viết gọn `H2SO4` loãng phân li như trên.
? Theo thuyết Brønsted – Lowry, acid là chất
= cho proton
- nhận proton
- cho electron
- nhận electron
> Proton là ion `H^+`.
? Trong phản ứng `CO3^2- + H2O <=> HCO3^- + OH^-`, ion `CO3^2-` đóng vai trò
= base
- acid
- chất oxi hóa
- chất khử
> `CO3^2-` nhận proton từ `H2O`.
? Dung dịch có `[H^+]` = 10⁻³ M thì pH bằng
= 3
- −3
- 11
- 10³
> pH = −lg 10⁻³ = 3.
? Ở 25 °C, dung dịch có pH = 9 thì có môi trường
= base
- acid
- trung tính
- lưỡng tính
> pH lớn hơn 7.
? Dung dịch nào sau đây làm quỳ tím chuyển sang màu xanh?
= `NH3`
- HCl
- NaCl
- `H2SO4`
> Dung dịch ammonia có môi trường base yếu.
? pH của dung dịch HCl 0,1 M là
= 1
- 0
- 13
- 2
> `[H^+]` = 0,1 = 10⁻¹ M.
? pH của dung dịch NaOH 0,001 M (25 °C) là
= 11
- 3
- 13
- 10
> `[OH^-]` = 10⁻³ M nên `[H^+]` = 10⁻¹¹ M.
? Dung dịch muối nào sau đây có môi trường acid?
= `AlCl3`
- NaCl
- `Na2CO3`
- `KNO3`
> Ion `Al^3+` phản ứng với nước tạo `H^+`.
? Trong chuẩn độ HCl bằng NaOH với chỉ thị phenolphthalein, điểm kết thúc là lúc dung dịch trong bình tam giác
= xuất hiện màu hồng nhạt bền khoảng 30 giây
- mất màu hồng
- chuyển sang màu xanh lam
- có kết tủa trắng
> Khi đó NaOH vừa dư một lượng rất nhỏ.
? Dụng cụ dùng để lấy chính xác 10 mL dung dịch cần chuẩn độ là
= pipette
- cốc thủy tinh
- ống nghiệm
- bình tam giác
> Pipette 10 mL có độ chính xác cao.
? Dung dịch dẫn điện được là do trong dung dịch có
= các ion chuyển động tự do
- các phân tử nước
- các electron tự do
- các nguyên tử kim loại
> Ion dương và ion âm là các hạt mang điện.
? Chất nào sau đây là chất lưỡng tính theo thuyết Brønsted – Lowry?
= `HCO3^-`
- `Na^+`
- `Cl^-`
- `CO3^2-`
> `HCO3^-` có thể cho hoặc nhận proton.
? Nước nguyên chất ở 25 °C có nồng độ `H^+` bằng
= 10⁻⁷ M
- 10⁻¹⁴ M
- 7 M
- 0 M
> `[H^+]` = `[OH^-]` = 10⁻⁷ M.
?ds Xét bốn dung dịch cùng nồng độ 0,1 M: HCl, `CH3COOH`, NaCl, `C6H12O6`.
+ Dung dịch HCl dẫn điện tốt hơn dung dịch `CH3COOH`. > HCl phân li hoàn toàn nên nhiều ion hơn.
+ Dung dịch glucose hầu như không dẫn điện. > Glucose là chất không điện li.
- Dung dịch `CH3COOH` có pH bằng 1. > Phân li một phần nên pH lớn hơn 1.
- Dung dịch NaCl làm quỳ tím hóa đỏ. > Môi trường trung tính.
?ds Cho phản ứng: `NH3 + H2O <=> NH4^+ + OH^-`.
+ `NH3` là base. > Nhận proton.
+ Ở chiều nghịch, `NH4^+` là acid. > `NH4^+` cho proton.
- `H2O` là base trong phản ứng này. > `H2O` cho proton nên là acid.
- Thêm NaOH vào làm cân bằng chuyển dịch theo chiều thuận. > Tăng `[OH^-]`, cân bằng chuyển dịch theo chiều nghịch.
?ds Xét ý nghĩa của pH trong thực tiễn. Biết nước nuôi tôm, cá thích hợp có pH khoảng 7,5 – 8,5; đất trồng chè thích hợp có pH khoảng 4,5 – 5,5.
+ Máu người khỏe mạnh có pH khoảng 7,35 – 7,45. > Lệch khỏi khoảng này gây rối loạn.
- Cây chè thích hợp với đất kiềm. > pH 4,5 – 5,5 nhỏ hơn 7 là đất chua.
+ Ao nuôi tôm có pH = 6 thì cần rắc thêm vôi để nâng pH. > Vôi có tính base, làm pH tăng về khoảng thích hợp.
- pH càng lớn thì nồng độ `H^+` càng lớn. > pH càng lớn thì `[H^+]` càng nhỏ.
?tl Viết phương trình điện li của: `H2SO4`, `Ba(OH)2`, `Fe2(SO4)3`, `CH3COOH`, `HClO`.
> `H2SO4 -> 2H^+ + SO4^2-`<br>`Ba(OH)2 -> Ba^2+ + 2OH^-`<br>`Fe2(SO4)3 -> 2Fe^3+ + 3SO4^2-`<br>`CH3COOH <=> CH3COO^- + H^+`<br>`HClO <=> H^+ + ClO^-`
?tl Xác định acid, base trong các phản ứng (chiều thuận): (a) `HF + H2O <=> F^- + H3O^+`; (b) `S^2- + H2O <=> HS^- + OH^-`; (c) `HCO3^- + H3O^+ <=> H2CO3 + H2O`.
> a) Acid: HF; base: `H2O`.<br>b) Acid: `H2O`; base: `S^2-`.<br>c) Acid: `H3O^+`; base: `HCO3^-`.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Cho các chất: `HNO3`, `H2O`, `Na2SO4`, `CH3COOH`, `Ba(OH)2`, HF. Số chất điện li mạnh là
= 3
- 2
- 4
- 5
> `HNO3`, `Na2SO4`, `Ba(OH)2`.
? pH của dung dịch `H2SO4` 0,005 M (phân li hoàn toàn) là
= 2
- 2,3
- 1
- 12
> `[H^+]` = 0,01 M.
? pH của dung dịch `Ba(OH)2` 0,05 M ở 25 °C là
= 13
- 12,7
- 1
- 12
> `[OH^-]` = 0,1 M; `[H^+]` = 10⁻¹³ M.
? Pha loãng dung dịch HCl có pH = 2 thành dung dịch có pH = 3 cần pha loãng
= 10 lần
- 1,5 lần
- 100 lần
- 2 lần
> `[H^+]` giảm từ 10⁻² xuống 10⁻³ M.
? Trộn 100 mL dung dịch HCl 0,1 M với 100 mL dung dịch NaOH 0,1 M thu được dung dịch có pH bằng
= 7
- 1
- 13
- 2
> Trung hòa vừa đủ, chỉ còn NaCl.
? Dãy gồm các dung dịch đều có pH lớn hơn 7 là
= `Na2CO3`, NaOH, `NH3`
- `AlCl3`, `NH4Cl`, HCl
- NaCl, `KNO3`, `Na2SO4`
- `Na2CO3`, NaCl, `FeCl3`
> `CO3^2-`, `NH3` nhận proton từ nước, NaOH là base mạnh.
? Trong 200 mL dung dịch `MgCl2` 0,5 M, số mol ion `Cl^-` là
= 0,2 mol
- 0,1 mol
- 0,05 mol
- 0,4 mol
> n(`MgCl2`) = 0,1 mol; n(`Cl^-`) = 0,2 mol.
? Chuẩn độ 10 mL dung dịch HCl cần 12,5 mL dung dịch NaOH 0,1 M. Nồng độ dung dịch HCl là
= 0,125 M
- 0,08 M
- 0,1 M
- 0,25 M
> C = 12,5 · 0,1 : 10 = 0,125 (M).
? Dung dịch acid HX 0,1 M có pH = 3. Kết luận đúng là
= HX là acid yếu
- HX là acid mạnh
- HX không phân li
- dung dịch có `[H^+]` = 0,1 M
> `[H^+]` = 10⁻³ M nhỏ hơn 0,1 M nên HX chỉ phân li một phần.
? Một mẫu đất có pH = 4,5. Để cải tạo đất nên bón
= vôi bột
- phân `NH4Cl`
- phèn chua
- phân superphosphate
> Vôi có tính base, làm giảm độ chua của đất.
? Để phân biệt ba dung dịch NaCl, `Na2CO3`, `AlCl3` chỉ cần dùng
= quỳ tím
- dung dịch `Na2SO4`
- dung dịch NaCl
- dung dịch `KNO3`
> NaCl không đổi màu, `Na2CO3` hóa xanh, `AlCl3` hóa đỏ.
? Khi thêm HCl vào dung dịch `CH3COOH`, phần `CH3COOH` phân li thành ion
= giảm đi
- tăng lên
- không đổi
- đạt 100%
> Tăng `[H^+]` làm cân bằng `CH3COOH <=> CH3COO^- + H^+` chuyển dịch theo chiều nghịch.
?ds Dung dịch X chứa 0,1 mol `Na^+`; 0,2 mol `Mg^2+`; 0,3 mol `Cl^-` và a mol `SO4^2-`.
+ Giá trị của a là 0,1. > Bảo toàn điện tích: 0,1 + 0,4 = 0,3 + 2a.
+ Khối lượng muối khan khi cô cạn X là 27,35 g. > 2,3 + 4,8 + 10,65 + 9,6 = 27,35 (g).
- Tổng số mol ion trong X là 0,6 mol. > 0,1 + 0,2 + 0,3 + 0,1 = 0,7 (mol).
- Dung dịch X không dẫn điện. > Có các ion nên dẫn điện.
?ds Tiến hành chuẩn độ: lấy 10,00 mL dung dịch HCl vào bình tam giác, thêm 2 giọt phenolphthalein, nhỏ từ từ NaOH 0,100 M từ burette. Ba lần đo hết 9,8 mL; 9,9 mL; 9,7 mL.
+ Thể tích NaOH trung bình là 9,8 mL. > (9,8 + 9,9 + 9,7) : 3 = 9,8 (mL).
+ Nồng độ HCl là 0,098 M. > 9,8 · 0,1 : 10 = 0,098 (M).
- Nếu để lại bọt khí ở đầu burette thì không ảnh hưởng kết quả. > Bọt khí thoát ra làm thể tích đọc được sai lệch.
- Phải tráng bình tam giác bằng dung dịch HCl trước khi cho 10,00 mL HCl vào. > Chỉ tráng bằng nước cất, nếu tráng bằng HCl thì số mol acid bị tăng.
?so Hòa tan 0,4 g NaOH vào nước được 1 L dung dịch. pH của dung dịch ở 25 °C là bao nhiêu? | 12 |
> n = 0,01 mol, `[OH^-]` = 0,01 M, `[H^+]` = 10⁻¹² M, pH = 12.
?so Trung hòa 50 mL dung dịch `H2SO4` 0,1 M cần bao nhiêu mL dung dịch NaOH 0,2 M? | 50 | mL
> n(`H^+`) = 0,05 · 0,1 · 2 = 0,01 (mol); V = 0,01 : 0,2 = 0,05 (L) = 50 (mL).
?so Trộn 200 mL dung dịch HCl 0,15 M với 300 mL dung dịch NaOH 0,2 M. Nồng độ `OH^-` dư là bao nhiêu mol/L? | 0.06 | mol/L
> n(`H^+`) = 0,03 mol; n(`OH^-`) = 0,06 mol; dư 0,03 mol trong 0,5 L: 0,03 : 0,5 = 0,06 (M).
?so Dung dịch có pH = 5 có nồng độ `H^+` gấp bao nhiêu lần dung dịch có pH = 7? | 100 | lần
> 10⁻⁵ : 10⁻⁷ = 100 (lần).
?tl Trộn 100 mL dung dịch HCl 0,3 M với 100 mL dung dịch NaOH 0,1 M. Tính pH của dung dịch thu được.
> n(HCl) = 0,03 mol; n(NaOH) = 0,01 mol. `H^+` dư 0,02 mol.<br>`[H^+]` = 0,02 : 0,2 = 0,1 (M) nên pH = 1.
?tl Giải thích vì sao khi muối dưa, dưa chua dần và bảo quản được lâu hơn. Khi dưa chua, pH của nước dưa thay đổi thế nào?
> Vi khuẩn lactic chuyển đường trong rau thành lactic acid, nồng độ `H^+` tăng nên pH giảm dần (từ khoảng 6 xuống khoảng 3 – 4), dưa có vị chua.<br>Môi trường acid ức chế nhiều vi khuẩn gây thối nên dưa để được lâu hơn.
# nc | Bài tập vận dụng | Nâng cao | 35
? Trộn 300 mL dung dịch HCl 0,05 M với 200 mL dung dịch `Ba(OH)2` a mol/L thu được 500 mL dung dịch có pH = 12. Giá trị của a là
= 0,05
- 0,025
- 0,10
- 0,0375
> `OH^-` dư = 0,01 · 0,5 = 0,005 mol; n(`OH^-`) = 0,015 + 0,005 = 0,02 mol; n(`Ba(OH)2`) = 0,01 mol; a = 0,05.
? Dung dịch `CH3COOH` 0,1 M có 1,3% số phân tử phân li. pH của dung dịch khoảng
= 2,9
- 1,0
- 3,9
- 2,0
> `[H^+]` = 0,1 · 0,013 = 1,3 · 10⁻³ M; pH ≈ 2,9.
? Dạ dày có dịch vị chứa HCl với pH = 2. Uống 0,42 g `NaHCO3` (M = 84) trung hòa được tối đa bao nhiêu lít dịch vị?
= 0,5 L
- 0,05 L
- 5 L
- 0,2 L
> n(`NaHCO3`) = 0,005 mol = n(HCl); V = 0,005 : 0,01 = 0,5 (L).
? Cho 4 dung dịch cùng nồng độ 0,1 M: (1) NaOH, (2) `NH3`, (3) HCl, (4) `CH3COOH`. Thứ tự pH tăng dần là
= (3), (4), (2), (1)
- (1), (2), (4), (3)
- (4), (3), (2), (1)
- (3), (4), (1), (2)
> HCl: pH = 1; `CH3COOH`: pH khoảng 2,9; `NH3`: pH khoảng 11; NaOH: pH = 13.
?ds Nước một hồ bơi có thể tích 400 m³, pH = 8. Người quản lí dùng dung dịch HCl đưa pH về 7 (bỏ qua mọi chất đệm, coi như chỉ trung hòa `OH^-`).
+ Nồng độ `OH^-` ban đầu là 10⁻⁶ M. > `[H^+]` = 10⁻⁸ M.
- Nồng độ `H^+` cần giảm đi 10 lần. > Từ 10⁻⁸ lên 10⁻⁷ M, tăng 10 lần.
+ Số mol `OH^-` ban đầu trong hồ là 0,4 mol. > 400 000 L · 10⁻⁶ = 0,4 (mol).
- Thực tế lượng HCl cần dùng đúng bằng con số tính trên. > Nước hồ có `HCO3^-`, `CO3^2-`... cũng phản ứng với acid nên cần nhiều hơn.
?so Trộn dung dịch HCl có pH = 1 với thể tích bằng nó dung dịch HCl có pH = 3. Nồng độ `H^+` sau trộn là bao nhiêu mol/L? (làm tròn đến hàng phần trăm) | 0.05 | mol/L
> (0,1 + 0,001) : 2 = 0,0505 ≈ 0,05 (M).
?so Chuẩn độ 10 mL dung dịch NaOH (có phenolphthalein) bằng dung dịch HCl 0,1 M đến khi vừa mất màu hồng. Ba lần đo hết 11,9 mL; 12,0 mL; 12,1 mL dung dịch HCl. Nồng độ dung dịch NaOH là bao nhiêu mol/L? | 0.12 | mol/L
> Thể tích HCl trung bình là 12,0 mL. C(NaOH) = 12,0 · 0,1 : 10 = 0,12 (mol/L).
?tl Dung dịch X gồm HCl 0,03 M và `HNO3` 0,02 M; dung dịch Y gồm NaOH 0,02 M và `Ba(OH)2` 0,005 M. Trộn 100 mL X với 100 mL Y. Tính pH dung dịch thu được.
> n(`H^+`) = 0,1 · 0,05 = 0,005 (mol).<br>n(`OH^-`) = 0,1 · (0,02 + 2 · 0,005) = 0,003 (mol).<br>`H^+` dư 0,002 mol trong 0,2 L: `[H^+]` = 0,01 M, pH = 2.
?tl Vì sao khi bảo quản dung dịch `FeCl3` trong phòng thí nghiệm, người ta nhỏ thêm vài giọt HCl?
> Ion `Fe^3+` phản ứng với nước: `Fe^3+ + 3H2O <=> Fe(OH)3 + 3H^+`, làm dung dịch vẩn đục.<br>Thêm HCl làm tăng nồng độ `H^+`, cân bằng chuyển dịch theo chiều nghịch, hạn chế tạo `Fe(OH)3`.
""")
