from thpt import bai
B = bai("hoa12", 28, "Sơ lược về phức chất", "💠", """
💠 | Thành phần phức chất | Nguyên tử trung tâm và phối tử
📐 | Dạng hình học | Tứ diện, vuông phẳng, bát diện
🔗 | Liên kết cho – nhận | Phối tử cho cặp electron vào orbital trống
💧 | Phức chất aqua | Ion kim loại chuyển tiếp trong nước
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Thành phần của phức chất
{{phuc('Co³⁺','NH₃')}}
Hình trên là phức chất `[Co(NH3)6]^3+`.
: a) Nguyên tử trung tâm là [[`Co^3+`|`NH3`|`N^3-`]], phối tử là [[`NH3`|`Co^3+`|`H2`]].
: b) Số phối tử trong phức chất là [[6|3|4]], điện tích của phức chất là [[+3|+6|0]].
: c) Nguyên tử trung tâm là [[cation hoặc nguyên tử kim loại|anion phi kim|phân tử nước]]; phối tử là [[anion hoặc phân tử|cation kim loại|electron tự do]].
: d) Điện tích của phức chất bằng [[tổng điện tích của nguyên tử trung tâm và các phối tử|số phối tử|điện tích của phối tử]].
@ Hoạt động 2. Tính điện tích của phức chất
: a) `[Zn(OH)4]` gồm `Zn^2+` và 4 `OH^-` nên điện tích là [[2–|2+|4–]].
: b) `[Ag(NH3)2]` gồm `Ag^+` và 2 `NH3` nên điện tích là [[1+|0|2+]].
: c) `[PtCl4]^2-` có nguyên tử trung tâm là platinum với số oxi hóa [[+2|+4|–2]].
: d) `[Fe(CO)5]` trung hòa điện nên sắt có số oxi hóa [[0|+2|+3]].
@ Hoạt động 3. Dạng hình học
{{phuc('Zn²⁺','OH⁻','td')}}{{phuc('Pt²⁺','Cl⁻,Cl⁻,NH₃,NH₃','vp')}}
% Tứ diện | Vuông phẳng | Bát diện
* `[Zn(OH)4]^2-` (hình thứ nhất) :: Tứ diện
* `[PtCl2(NH3)2]` (hình thứ hai) :: Vuông phẳng
* `[Co(NH3)6]^3+` (hình ở hoạt động 1) :: Bát diện
* `[Fe(H2O)6]^2+` :: Bát diện
! phức chất có 6 phối tử thường có dạng bát diện; có 4 phối tử có dạng tứ diện hoặc vuông phẳng.
@ Hoạt động 4. Liên kết trong phức chất
: a) Phối tử có cặp electron hóa trị [[chưa liên kết|đã liên kết với kim loại|độc thân]] để cho vào orbital trống của nguyên tử trung tâm.
: b) Liên kết giữa nguyên tử trung tâm và phối tử là liên kết [[cho – nhận|ion|kim loại]].
: c) Trong nước, ion kim loại chuyển tiếp thường tồn tại ở dạng phức chất aqua `[M(H2O)6]`, nguyên tử [[O|H]] của nước cho cặp electron.
@@ II. Luyện tập
@ Bài 1. Xác định phối tử
% `NH3` | `Cl^-` | `CN^-` | `H2O`
* `[Cu(NH3)4(H2O)2]^2+` có 4 phối tử này :: `NH3`
* `[CuCl4]^2-` :: `Cl^-`
* `[Fe(CN)6]^4-` :: `CN^-`
* `[Ni(H2O)6]^2+` :: `H2O`
@w Bài 2. Mô tả phức chất
Cho phức chất `[CoCl2(NH3)4]^+`. Xác định nguyên tử trung tâm, số oxi hóa của nó, các phối tử, số lượng phối tử và dự đoán dạng hình học.
> Nguyên tử trung tâm cobalt, số oxi hóa x: x + 2·(–1) + 4·0 = +1 nên x = +3, tức `Co^3+`. Phối tử: 2 `Cl^-` và 4 `NH3`, tổng cộng 6 phối tử. Dạng bát diện.
@@ III. Vận dụng
@w Bài 3. Thuốc thử Tollens
Trong thuốc thử Tollens, ion `Ag^+` nằm trong phức chất nào? Vì sao phải thêm dung dịch `NH3` đến dư khi pha thuốc thử?
> Phức chất `[Ag(NH3)2]^+`. Khi nhỏ `NH3`, lúc đầu tạo kết tủa nâu `Ag2O`; thêm `NH3` dư, kết tủa tan do tạo phức chất tan `[Ag(NH3)2]^+`. Nhờ vậy `Ag^+` không bị kết tủa trong môi trường kiềm và phản ứng chậm, đều với aldehyde tạo lớp bạc sáng.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Phức chất gồm hai thành phần chính là
= nguyên tử trung tâm và phối tử
- cation và anion đơn nguyên tử
- acid và base
- kim loại và oxygen
> Cầu nội viết trong dấu ngoặc vuông.
? Nguyên tử trung tâm trong phức chất là
= cation hoặc nguyên tử kim loại
- anion phi kim
- phân tử trung hòa như `NH3`
- electron
> Ví dụ `Cu^2+`, `Co^3+`, Fe.
? Phối tử trong phức chất có thể là
= anion hoặc phân tử trung hòa
- chỉ cation
- chỉ nguyên tử kim loại
- chỉ phân tử nước
> Ví dụ `OH^-`, `Cl^-`, `NH3`, `H2O`.
? Trong phức chất `[Cu(NH3)4]^2+`, phối tử là
= `NH3`
- `Cu^2+`
- `NH4^+`
- `N2`
> Có 4 phối tử `NH3`.
? Nguyên tử trung tâm của phức chất `[Fe(CN)6]^4-` là
= `Fe^2+`
- `Fe^3+`
- `CN^-`
- `Fe^4+`
> x + 6·(–1) = –4 nên x = +2.
? Liên kết giữa phối tử và nguyên tử trung tâm là
= liên kết cho – nhận
- liên kết ion
- liên kết kim loại
- liên kết hydrogen
> Phối tử cho cặp electron chưa liên kết vào orbital trống.
? Dạng hình học của phức chất có 6 phối tử `[ML6]` thường là
= bát diện
- tứ diện
- vuông phẳng
- đường thẳng
> Sáu phối tử nằm ở 6 đỉnh của hình bát diện.
? Phức chất có 4 phối tử `[ML4]` có thể có dạng
= tứ diện hoặc vuông phẳng
- bát diện
- chỉ đường thẳng
- lập phương
> Ví dụ `[Zn(OH)4]^2-` tứ diện, `[PtCl4]^2-` vuông phẳng.
? Số phối tử trong `[Ag(NH3)2]^+` là
= 2
- 1
- 3
- 6
> 2 phân tử `NH3`.
? Điện tích của phức chất tạo bởi `Al^3+` và 4 ion `OH^-` là
= 1–
- 1+
- 3+
- 4–
> +3 + 4·(–1) = –1: `[Al(OH)4]^-`.
? Phức chất nào <b>không</b> mang điện?
= `[PtCl2(NH3)2]`
- `[Zn(OH)4]^2-`
- `[Co(NH3)6]^3+`
- `[Ag(NH3)2]^+`
> +2 + 2·(–1) + 0 = 0.
? Trong phức chất aqua `[Cu(H2O)6]^2+`, nguyên tử cho cặp electron là
= O
- H
- Cu
- cả O và H
> O còn cặp electron chưa liên kết.
? Trong dung dịch nước, ion `Fe^3+` tồn tại chủ yếu dạng phức chất aqua nào (môi trường acid mạnh)?
= `[Fe(H2O)6]^3+`
- `[Fe(H2O)2]^3+`
- `[Fe(H2O)6]^2+`
- `[Fe(OH)6]^3+`
> Phức chất aqua của ion kim loại chuyển tiếp thường có 6 phối tử nước.
? Phân tử hoặc ion nào <b>không</b> thể làm phối tử?
= `NH4^+`
- `NH3`
- `Cl^-`
- `H2O`
> `NH4^+` không còn cặp electron chưa liên kết.
? Phối tử trong phức chất `[Fe(CO)5]` là
= CO
- Fe
- `CO2`
- `O^2-`
> Có 5 phối tử CO.
? Khi tạo phức chất, nguyên tử trung tâm phải có
= orbital trống
- cặp electron chưa liên kết để cho
- điện tích âm
- độ âm điện rất lớn
> Để nhận cặp electron từ phối tử.
?ds Xét phức chất `[Zn(OH)4]^2-`.
+ Nguyên tử trung tâm là `Zn^2+`. > –2 = x – 4 nên x = +2.
- Có 2 phối tử. > Có 4 phối tử `OH^-`.
+ Có dạng tứ diện. > Theo hình trong SGK.
- Liên kết giữa `Zn^2+` và `OH^-` là liên kết kim loại. > Là liên kết cho – nhận.
?ds Xét các phức chất.
+ Phức chất có thể mang điện dương, âm hoặc không mang điện. > Ví dụ `[Co(NH3)6]^3+`, `[PtCl4]^2-`, `[Fe(CO)5]`.
+ Một phức chất có thể chứa nhiều loại phối tử. > Ví dụ `[PtCl2(NH3)2]`.
- Nguyên tử trung tâm luôn là ion dương. > Trong `[Fe(CO)5]` là nguyên tử Fe.
- Mọi phức chất 4 phối tử đều là tứ diện. > Còn có vuông phẳng.
?ds Xét phức chất `[Ni(H2O)6]^2+`.
+ Là phức chất aqua. > Phối tử là `H2O`.
+ Có dạng bát diện. > Có 6 phối tử.
+ Số oxi hóa của Ni là +2. > Nước trung hòa điện.
- Nguyên tử H của nước liên kết với `Ni^2+`. > Nguyên tử O.
?tl Phức chất là gì? Cho ví dụ và chỉ rõ nguyên tử trung tâm, phối tử.
> Phức chất là hợp chất có chứa nguyên tử trung tâm (cation hoặc nguyên tử kim loại) liên kết với các phối tử (anion hoặc phân tử). Ví dụ `[Cu(NH3)4(H2O)2]^2+`: nguyên tử trung tâm `Cu^2+`, phối tử `NH3` và `H2O`.
?tl Vẽ (mô tả) dạng hình học của `[CuCl4]^2-` (tứ diện), `[PtCl4]^2-` (vuông phẳng), `[Co(NH3)6]^3+` (bát diện).
> Tứ diện: `Cu^2+` ở tâm, 4 `Cl^-` ở 4 đỉnh tứ diện. Vuông phẳng: `Pt^2+` ở tâm hình vuông, 4 `Cl^-` ở 4 đỉnh, tất cả cùng một mặt phẳng. Bát diện: `Co^3+` ở tâm, 4 `NH3` ở 4 đỉnh hình vuông, 2 `NH3` còn lại ở phía trên và dưới mặt phẳng hình vuông.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Số oxi hóa của nguyên tử trung tâm trong `[CoCl2(NH3)4]^+` là
= +3
- +2
- +1
- +4
> x – 2 = +1.
? Điện tích n của phức chất [Cr(OH)₆]ⁿ, biết nguyên tử trung tâm là `Cr^3+`, là
= 3–
- 3+
- 6–
- 0
> 3 – 6 = –3.
? Công thức phức chất gồm `Pt^2+`, hai phối tử `Cl^-`, hai phối tử `NH3` là
= `[PtCl2(NH3)2]`
- `[PtCl2(NH3)2]^2+`
- `[PtCl2(NH3)2]^2-`
- `[PtCl4(NH3)2]`
> Điện tích: 2 – 2 + 0 = 0.
? Cặp phức chất nào có cùng dạng hình học?
= `[Co(NH3)6]^3+` và `[Fe(CN)6]^4-`
- `[Zn(OH)4]^2-` và `[PtCl4]^2-`
- `[Ag(NH3)2]^+` và `[Ni(H2O)6]^2+`
- `[CuCl4]^2-` và `[Co(NH3)6]^3+`
> Đều bát diện.
? Liên kết trong ion `[Cu(NH3)4]^2+` giữa N và `Cu^2+` được hình thành do
= N cho cặp electron chưa liên kết vào orbital trống của `Cu^2+`
- `Cu^2+` cho cặp electron vào orbital trống của N
- N và `Cu^2+` mỗi bên góp 1 electron
- lực hút giữa `Cu^2+` và `N^3-`
> Liên kết cho – nhận.
? Nguyên tử trung tâm trong phức chất của vitamin B12 và hemoglobin lần lượt là ion của
= cobalt và iron
- iron và magnesium
- magnesium và cobalt
- copper và iron
> Chlorophyll thì chứa magnesium.
? Hợp chất `K4[Fe(CN)6]` khi tan trong nước phân li thành
= `K^+` và `[Fe(CN)6]^4-`
- `K^+`, `Fe^2+` và `CN^-`
- `K^+` và `[Fe(CN)6]^3-`
- `K4Fe` và `CN^-`
> Cầu nội giữ nguyên, cầu ngoại là `K^+`.
? Trong `[Cu(NH3)4(H2O)2]^2+`, tổng số phối tử và dạng hình học là
= 6, bát diện
- 4, tứ diện
- 2, đường thẳng
- 6, vuông phẳng
> 4 `NH3` và 2 `H2O`.
? Dãy gồm các phức chất mà nguyên tử trung tâm có số oxi hóa +2 là
= `[Zn(OH)4]^2-`, `[PtCl4]^2-`, `[Fe(CN)6]^4-`
- `[Ag(NH3)2]^+`, `[PtCl4]^2-`, `[CuCl4]^2-`
- `[Co(NH3)6]^3+`, `[Zn(OH)4]^2-`, `[CuCl4]^2-`
- `[Al(OH)4]^-`, `[CuCl4]^2-`, `[Fe(CN)6]^4-`
> Ag là +1, Co và Al là +3.
?ds Cho phức chất `[Cr(H2O)6]^3+`.
+ Nguyên tử trung tâm có cấu hình electron [Ar]3d³. > `Cr^3+`.
+ Có 6 liên kết cho – nhận giữa phối tử và nguyên tử trung tâm. > Mỗi phân tử nước một liên kết.
- Có tổng cộng 6 nguyên tử oxygen và 6 nguyên tử hydrogen. > 6 O và 12 H.
- Thay một phối tử nước bằng `OH^-` thì điện tích vẫn là 3+. > Còn 2+: `[Cr(OH)(H2O)5]^2+`.
?ds Hợp chất X có công thức `[Co(NH3)6]Cl3`.
+ Cầu nội là `[Co(NH3)6]^3+`. > Trong dấu ngoặc vuông.
+ Trong nước, 1 mol X cho 3 mol `Cl^-`. > `Cl^-` ở cầu ngoại.
+ Cho X tác dụng với `AgNO3` dư tạo 3 mol AgCl trên 1 mol X. > Ba ion `Cl^-` tự do.
- `NH3` dễ dàng thoát ra khi hòa tan X vào nước lạnh. > `NH3` liên kết bền trong cầu nội.
?so Trong phức chất `[Co(NH3)5Cl]^2+`, số oxi hóa của cobalt là bao nhiêu? | 3 |
> x – 1 = 2 nên x = +3.
?so Số liên kết cho – nhận giữa nguyên tử trung tâm và các phối tử trong `[PtCl3(NH3)]^-` là bao nhiêu? | 4 |
> Có 3 `Cl^-` và 1 `NH3`, tổng 4 liên kết.
?so Hòa tan 0,02 mol `[CoCl(NH3)5]Cl2` vào nước rồi cho `AgNO3` dư vào. Khối lượng AgCl thu được là bao nhiêu gam? (Ag = 108, Cl = 35,5; chỉ `Cl^-` cầu ngoại phản ứng) | 5.74 | g
> n(AgCl) = 2·0,02 = 0,04 mol, m = 0,04·143,5 = 5,74 g.
?tl Xác định số oxi hóa của nguyên tử trung tâm và số phối tử trong: `[Fe(CN)6]^3-`, `[Ni(CO)4]`, `[Cu(NH3)4(H2O)2]^2+`, `[Ag(CN)2]^-`.
> `[Fe(CN)6]^3-`: Fe +3, 6 phối tử. `[Ni(CO)4]`: Ni 0, 4 phối tử. `[Cu(NH3)4(H2O)2]^2+`: Cu +2, 6 phối tử. `[Ag(CN)2]^-`: Ag +1, 2 phối tử.
# nc | Vận dụng, nâng cao | Nâng cao | 30
? Hợp chất `CrCl3·6H2O` có nhiều dạng. Dạng màu lục tác dụng với `AgNO3` dư theo tỉ lệ 1 mol hợp chất tạo 1 mol AgCl. Công thức của dạng này là
= `[CrCl2(H2O)4]Cl·2H2O`
- `[Cr(H2O)6]Cl3`
- `[CrCl(H2O)5]Cl2·H2O`
- `[CrCl3(H2O)3]·3H2O`
> Chỉ 1 ion `Cl^-` ở cầu ngoại.
? Nguyên tử trung tâm có số oxi hóa cao nhất trong phức chất nào?
= `[CoF6]^3-`
- `[PtCl4]^2-`
- `[Ag(NH3)2]^+`
- `[Ni(CO)4]`
> `[CoF6]^3-`: Co +3; `[PtCl4]^2-`: Pt +2; `[Ag(NH3)2]^+`: Ag +1; `[Ni(CO)4]`: Ni 0.
? Phức chất X dạng vuông phẳng, không mang điện, tạo bởi `Pt^2+` với các phối tử `NH3` và `Cl^-`. Phân tử khối của X là (Pt = 195, Cl = 35,5, N = 14, H = 1)
= 300
- 266
- 229
- 337
> X không mang điện nên có 2 phối tử `Cl^-`; dạng vuông phẳng có 4 phối tử nên còn 2 `NH3`. X là `[PtCl2(NH3)2]`, M = 195 + 71 + 34 = 300.
?ds Hai phức chất: X là `[CoCl(NH3)5]SO4`, Y là `[Co(SO4)(NH3)5]Cl`.
+ X tạo kết tủa với `BaCl2`. > `SO4^2-` ở cầu ngoại.
+ Y tạo kết tủa với `AgNO3`. > `Cl^-` ở cầu ngoại.
- X và Y có cùng cầu nội. > Cầu nội khác nhau.
+ Cobalt trong X và Y có cùng số oxi hóa +3. > X: x – 1 – 2 = 0; Y: x – 2 – 1 = 0.
?so Phần trăm khối lượng chromium trong phức chất `[Cr(H2O)6]^3+` là bao nhiêu? (Cr = 52, H = 1, O = 16) | 32.5 | %
> M = 52 + 6·18 = 160; 52/160 = 32,5%.
?tl Một học sinh viết công thức phức chất của `Fe^3+` với 6 ion `F^-` là `[FeF6]^3+`. Chỉ ra lỗi sai và viết lại cho đúng, nêu số oxi hóa, dạng hình học dự đoán.
> Điện tích phải bằng +3 + 6·(–1) = –3, nên công thức đúng là `[FeF6]^3-`. Fe có số oxi hóa +3, 6 phối tử `F^-`, dạng bát diện.
""")
