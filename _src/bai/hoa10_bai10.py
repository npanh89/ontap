from h10 import bai
B = bai(10, "Quy tắc octet", "8️⃣", """
🔗 | Liên kết hóa học | Vì sao các nguyên tử liên kết với nhau?
8️⃣ | Quy tắc octet | Đạt 8 electron lớp ngoài cùng như khí hiếm
➡️ | Cách đạt octet | Nhường, nhận hoặc góp chung electron
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Liên kết hóa học
: a) Liên kết hóa học là sự kết hợp giữa các [[nguyên tử|neutron|hạt nhân]] tạo thành phân tử hay tinh thể [[bền vững hơn|kém bền hơn]].
: b) Khi tạo liên kết, các nguyên tử có xu hướng đạt cấu hình electron bền vững của [[khí hiếm|kim loại kiềm|halogen]].
: c) Chỉ các electron [[hóa trị|ở lớp trong cùng]] tham gia vào quá trình tạo liên kết.
@ Hoạt động 2. Quy tắc octet
: a) Khi hình thành liên kết, các nguyên tử có xu hướng nhường, nhận hoặc góp chung electron để đạt [[8|6|18]] electron lớp ngoài cùng (trừ trường hợp giống [[helium|neon|argon]] có 2 electron).
: b) Khí hiếm tồn tại ở dạng [[nguyên tử riêng lẻ|phân tử hai nguyên tử]] vì lớp electron ngoài cùng đã [[bền vững|chưa bền vững]].
@ Hoạt động 3. Nhường và nhận electron
{{bohr(11, [2, 8, 1], "Na (Z = 11)")}}
: a) Na có 1 electron lớp ngoài cùng, để đạt octet cần [[nhường 1 electron|nhận 7 electron|nhận 1 electron]], trở thành ion [[Na⁺|Na⁻|Na²⁺]] có cấu hình giống [[Ne|Ar|He]].
: b) Cl có 7 electron lớp ngoài cùng, để đạt octet cần [[nhận 1 electron|nhường 7 electron|nhường 1 electron]], trở thành ion [[Cl⁻|Cl⁺|Cl²⁻]] có cấu hình giống [[Ar|Ne|Kr]].
: c) O cần [[nhận 2 electron|nhường 2 electron|nhận 6 electron]]; Mg cần [[nhường 2 electron|nhận 2 electron|nhận 6 electron]].
@ Hoạt động 4. Góp chung electron
{{lewis("F:0,0:LTB F:1,0:RTB", "0-1")}}
: a) Trong phân tử `F2`, mỗi nguyên tử F góp [[1|2|7]] electron tạo thành [[1|2|3]] cặp electron dùng chung.
: b) Khi đó mỗi nguyên tử F đều có [[8|7|6]] electron lớp ngoài cùng.
: c) Trong phân tử HCl, H đạt cấu hình bền của [[He|Ne|Ar]] với [[2|8|1]] electron, Cl đạt cấu hình bền của [[Ar|Ne|He]].
! kim loại điển hình thường nhường, phi kim thường nhận hoặc góp chung electron.
@@ II. Luyện tập
@ Bài 1. Xu hướng của các nguyên tử
% Nhường electron | Nhận electron | Không nhường, không nhận
* K (Z = 19) :: Nhường electron
* S (Z = 16) :: Nhận electron
* Ar (Z = 18) :: Không nhường, không nhận
* Ca (Z = 20) :: Nhường electron
* F (Z = 9) :: Nhận electron
@w Bài 2. Vẽ sơ đồ
Trình bày bằng lời sự hình thành liên kết trong phân tử `H2O` theo quy tắc octet.
> O có 6 electron lớp ngoài cùng, cần thêm 2 electron. Mỗi H có 1 electron, cần thêm 1 electron.<br>O góp chung với mỗi H một cặp electron, tạo hai liên kết O–H. Khi đó O có 8 electron, mỗi H có 2 electron. {{lewis("H:0,0 O:1,0:TB H:2,0", "0-1 1-2")}}
@@ III. Vận dụng
@w Bài 3. Bóng bay helium
Vì sao người ta bơm bóng bay bằng helium thay vì hydrogen? Giải thích theo quy tắc octet.
> He có lớp electron ngoài cùng bão hòa (1s²) nên rất bền, hầu như không phản ứng, không cháy nổ.<br>H chưa đạt cấu hình bền, `H2` dễ phản ứng với oxygen, gây cháy nổ. Helium vẫn nhẹ hơn không khí nên làm bóng bay được.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Theo quy tắc octet, khi hình thành liên kết, các nguyên tử có xu hướng đạt cấu hình electron bền vững của
= khí hiếm gần nhất
- kim loại kiềm gần nhất
- halogen gần nhất
- nguyên tử carbon
> Lớp ngoài cùng có 8 electron (hoặc 2 như He).
? Nguyên tử nào sau đây đã có cấu hình electron bền vững?
= Ne (Z = 10)
- O (Z = 8)
- Na (Z = 11)
- F (Z = 9)
> Ne có 8 electron lớp ngoài cùng.
? Để đạt quy tắc octet, nguyên tử magnesium (Z = 12) có xu hướng
= nhường 2 electron
- nhận 2 electron
- nhường 1 electron
- nhận 6 electron
> [Ne]3s²: nhường 2 electron thành `Mg^2+`.
? Nguyên tử nitrogen (Z = 7) cần thêm bao nhiêu electron để đạt octet?
= 3
- 2
- 5
- 1
> 8 − 5 = 3.
? Khi nguyên tử K nhường 1 electron, ion `K^+` có cấu hình electron giống
= Ar
- Ne
- Kr
- Cl
> 19 − 1 = 18 electron.
? Liên kết hóa học là sự kết hợp giữa các nguyên tử để tạo thành
= phân tử hoặc tinh thể bền vững hơn
- các hạt nhân mới
- các đồng vị mới
- các hỗn hợp
> Hạt nhân nguyên tử không thay đổi khi tạo liên kết.
? Trong phân tử `Cl2`, mỗi nguyên tử Cl góp chung
= 1 electron
- 2 electron
- 7 electron
- 3 electron
> Cl có 7 electron lớp ngoài cùng, cần thêm 1.
? Nguyên tử nào có xu hướng nhận 2 electron khi hình thành liên kết với kim loại điển hình?
= S (Z = 16)
- Cl (Z = 17)
- Ca (Z = 20)
- P (Z = 15)
> S có 6 electron lớp ngoài cùng.
? Khi tạo liên kết, nguyên tử hydrogen có xu hướng đạt cấu hình của
= helium
- neon
- lithium
- argon
> H cần 2 electron ở lớp thứ nhất.
? Khí hiếm khó tham gia phản ứng hóa học vì
= lớp electron ngoài cùng đã bão hòa, bền vững
- nguyên tử không có electron
- hạt nhân không có proton
- chúng ở thể rắn
> Chúng hầu như không có xu hướng nhường, nhận hay góp electron.
? Ion `O^2-` có số electron lớp ngoài cùng là
= 8
- 6
- 2
- 10
> 6 + 2 = 8.
? Nguyên tử aluminium khi tạo ion thường
= nhường 3 electron
- nhận 3 electron
- nhận 5 electron
- nhường 1 electron
> [Ne]3s²3p¹ thành `Al^3+`.
? Phân tử nào sau đây được tạo thành nhờ sự góp chung electron?
= `N2`
- NaCl
- KBr
- MgO
> Hai nguyên tử N cùng là phi kim, mỗi N góp 3 electron.
?ds Xét nguyên tử Na (Z = 11) và ion `Na^+`.
+ `Na^+` có 10 electron. > 11 − 1.
+ `Na^+` có cấu hình electron giống Ne. > 1s²2s²2p⁶.
- `Na^+` có 10 proton. > Số proton vẫn là 11.
- Na đạt octet bằng cách nhận 7 electron. > Nhường 1 electron thuận lợi hơn rất nhiều.
?ds Xét quy tắc octet.
+ Phi kim có 5, 6, 7 electron lớp ngoài cùng thường nhận thêm hoặc góp chung electron. > Để đủ 8.
- Trong phân tử HCl, nguyên tử H có 8 electron lớp ngoài cùng. > H chỉ cần 2 electron, giống He.
+ Trong phân tử `H2O`, nguyên tử O đạt octet. > 2 cặp dùng chung và 2 cặp riêng.
- Ion `Ca^2+` có cấu hình giống Ne. > Giống Ar (18 electron).
?tl Nêu nội dung quy tắc octet và cho một ví dụ về nhường, một ví dụ về nhận electron.
> Trong quá trình hình thành liên kết hóa học, nguyên tử của các nguyên tố nhóm A có xu hướng nhường, nhận hoặc góp chung electron để đạt cấu hình 8 electron lớp ngoài cùng như khí hiếm (hoặc 2 electron như helium).<br>Ví dụ: `Ca -> Ca^2+ + 2e`; `Br + 1e -> Br^-`.
?tl Viết quá trình tạo ion của Li, Ca, Al, F, S.
> `Li -> Li^+ + 1e`; `Ca -> Ca^2+ + 2e`; `Al -> Al^3+ + 3e`; `F + 1e -> F^-`; `S + 2e -> S^2-`.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Trong phân tử phosphine `PH3`, nguyên tử P góp chung bao nhiêu electron với các nguyên tử H?
= 3
- 5
- 2
- 1
> P có 5 electron hóa trị, cần thêm 3 electron nên góp chung 3 electron với 3 nguyên tử H.
? Trong phân tử `CCl4`, xung quanh nguyên tử C và mỗi nguyên tử Cl lần lượt có bao nhiêu electron lớp ngoài cùng (tính cả electron dùng chung)?
= 8 và 8
- 4 và 7
- 8 và 7
- 4 và 8
> C có 4 electron, góp chung với 4 Cl để có 8; mỗi Cl có 7 electron, thêm 1 electron góp chung là 8.
? Trong phân tử `NF3`, tổng số electron dùng chung giữa N và các nguyên tử F là
= 6
- 3
- 8
- 2
> N góp 3 electron, mỗi F góp 1 electron: 3 cặp dùng chung, gồm 6 electron.
? Dãy nguyên tử nào đều có xu hướng nhường electron khi tạo liên kết ion?
= Na, Mg, Al
- F, Cl, Br
- O, S, N
- Na, Cl, Ca
> Đều là kim loại.
? Hai nguyên tử oxygen liên kết với nhau để mỗi nguyên tử đạt octet thì số cặp electron dùng chung là
= 2
- 1
- 3
- 4
> Mỗi O thiếu 2 electron nên góp 2 electron.
? Trong phân tử `NH3`, nguyên tử N còn mấy cặp electron riêng (chưa tham gia liên kết)?
= 1
- 0
- 2
- 3
> N có 5 electron: 3 electron góp chung, còn 1 cặp.
? Trong phân tử `CO2`, tổng số cặp electron dùng chung là
= 4
- 2
- 3
- 6
> Hai liên kết đôi C=O, mỗi liên kết có 2 cặp.
? Ion nào có cấu hình electron khác với ba ion còn lại?
= `K^+`
- `Na^+`
- `Mg^2+`
- `F^-`
> `K^+` có 18 electron, ba ion kia có 10 electron.
? Nguyên tử X có cấu hình lớp ngoài cùng 3s²3p³. Khi liên kết với H, X góp chung bao nhiêu electron và công thức phân tử là
= 3 electron, `XH3`
- 5 electron, `XH5`
- 2 electron, `H2X`
- 3 electron, `X3H`
> X cần thêm 3 electron.
? Phân tử nào sau đây tổng số electron hóa trị của các nguyên tử là 8?
= `CH4`
- `CO2`
- `N2`
- `Cl2`
> 4 + 4 · 1 = 8. `CO2`: 16; `N2`: 10; `Cl2`: 14.
? Sodium có thể kết hợp với oxygen theo tỉ lệ nào để cả hai đạt octet?
= 2 Na : 1 O
- 1 Na : 1 O
- 1 Na : 2 O
- 3 Na : 2 O
> O nhận 2 electron từ 2 nguyên tử Na.
?ds Cho X (Z = 12), Y (Z = 17).
+ X nhường 2 electron, mỗi Y nhận 1 electron. > `Mg^2+`, `Cl^-`.
+ Hợp chất của X và Y có công thức `XY2`. > `MgCl2`.
- Ion của X và ion của Y có cùng số electron. > `Mg^2+` có 10, `Cl^-` có 18.
- Ion của Y có cấu hình giống Ne. > Giống Ar.
?ds Xét phân tử HCl và `N2`.
+ Trong HCl có 1 cặp electron dùng chung. > H và Cl mỗi bên góp 1 electron.
+ Trong `N2` có 3 cặp electron dùng chung. > Mỗi N góp 3 electron.
- Nguyên tử H trong HCl có 8 electron lớp ngoài cùng. > H có 2 electron.
- Mỗi nguyên tử N trong `N2` không còn cặp electron riêng. > Mỗi N còn 1 cặp riêng.
?so Nguyên tử calcium nhường bao nhiêu electron để đạt cấu hình khí hiếm? | 2 |
> [Ar]4s² nhường 2 electron thành `Ca^2+`.
?so Có bao nhiêu electron được dùng chung trong phân tử `CH4`? | 8 |
> 4 cặp, mỗi cặp 2 electron: 8.
?so Ion `X^3+` có 10 electron. Tính số hiệu nguyên tử của X. | 13 |
> 10 + 3 = 13.
?so Trong phân tử `H2S`, tổng số electron hóa trị của các nguyên tử là bao nhiêu? | 8 |
> 2 · 1 + 6 = 8.
?tl Dựa vào quy tắc octet, giải thích sự hình thành phân tử `NCl3`.
> N có 5 electron lớp ngoài cùng, cần thêm 3; mỗi Cl có 7 electron, cần thêm 1. N góp chung với mỗi nguyên tử Cl một cặp electron, tạo 3 liên kết đơn. Khi đó N và các nguyên tử Cl đều có 8 electron lớp ngoài cùng. {{lewis("Cl:0,1:LTB N:1,1:T Cl:2,1:RTB Cl:1,2:LRB", "0-1 1-2 1-3")}}
?tl Vì sao kim loại kiềm trong tự nhiên chỉ tồn tại ở dạng hợp chất, còn khí hiếm tồn tại ở dạng nguyên tử tự do?
> Kim loại kiềm có 1 electron lớp ngoài cùng, rất dễ nhường electron để đạt octet nên phản ứng ngay với các chất khác tạo hợp chất.<br>Khí hiếm đã có 8 electron lớp ngoài cùng (He có 2), bền vững nên không cần liên kết với nguyên tử khác.
# nc | Bài tập vận dụng | Nâng cao | 30
? Nguyên tử X có cấu hình electron lớp ngoài cùng ns²np⁴, nguyên tử Y có cấu hình lớp ngoài cùng ms¹ (Y là kim loại). Khi X và Y kết hợp để cùng đạt octet, tỉ lệ số nguyên tử X : Y là
= 1 : 2
- 2 : 1
- 1 : 1
- 1 : 4
> X cần nhận 2 electron, mỗi Y nhường 1 electron nên cần 2 nguyên tử Y cho 1 nguyên tử X (ví dụ `Na2O`).
? Hợp chất ion gồm các ion có cấu hình electron giống Ne. Công thức nào phù hợp?
= `Na2O`
- KCl
- CaS
- `CaF2`
> `Na^+` và `O^2-` đều có 10 electron. `CaF2` có `Ca^2+` giống Ar.
? Trong phân tử `C2H6`, hai nguyên tử C liên kết với nhau và mỗi C liên kết với 3 nguyên tử H. Để mọi nguyên tử đều có cấu hình bền, tổng số cặp electron dùng chung trong phân tử là
= 7
- 6
- 8
- 14
> 6 cặp giữa C và H, 1 cặp giữa C và C. Mỗi C có 4 cặp quanh nó (8 electron), mỗi H có 2 electron.
?ds Xét hai cách để nguyên tử O (Z = 8) đạt octet.
+ Nhận 2 electron từ kim loại tạo ion `O^2-`. > Ví dụ trong MgO.
+ Góp chung electron với phi kim. > Ví dụ trong `H2O`, `CO2`.
- Nhường 6 electron để có cấu hình giống He là cách phổ biến. > Cần năng lượng rất lớn, không xảy ra trong phản ứng hóa học thông thường.
- Trong phân tử `O2`, mỗi nguyên tử O góp 1 electron. > Mỗi O góp 2 electron.
?so Một hợp chất ion có công thức `M3N2`, trong đó ion M có cấu hình electron giống Ne. Tính số hiệu nguyên tử của M. | 12 |
> `N^3-` nên M là `M^2+`; 10 + 2 = 12 (Mg).
?tl Nguyên tử C (Z = 6) có 4 electron lớp ngoài cùng. Vì sao C thường đạt octet bằng cách góp chung 4 electron mà không nhường hoặc nhận cả 4 electron?
> Nhường 4 electron tạo ion +4 cần năng lượng rất lớn vì hạt nhân hút electron còn lại ngày càng mạnh; nhận thêm 4 electron tạo ion −4 làm lực đẩy giữa các electron rất lớn. Góp chung electron thuận lợi về năng lượng hơn nên C thường tạo 4 cặp dùng chung, ví dụ `CH4`, `CO2`.
?tl Ba nguyên tố X, Y, T có số hiệu nguyên tử lần lượt là 11, 13, 9. Viết công thức hợp chất tạo bởi X với T, Y với T và kiểm tra quy tắc octet của các ion.
> X (Na) với T (F): NaF gồm `Na^+`, `F^-`.<br>Y (Al) với T: `AlF3` gồm `Al^3+` và 3 `F^-`.<br>Các ion `Na^+`, `Al^3+`, `F^-` đều có 10 electron, cấu hình 1s²2s²2p⁶, lớp ngoài cùng có 8 electron: thỏa mãn quy tắc octet.
""")
