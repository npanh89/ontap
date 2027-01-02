from thpt import bai
B = bai("hoa12", 27, "Đại cương về kim loại chuyển tiếp dãy thứ nhất", "🌈", """
⚛️ | Cấu hình electron | Từ Sc đến Cu, phân lớp 3d được điền dần
🔩 | Tính chất vật lí | Nhiệt độ nóng chảy cao, cứng, ứng dụng rộng
🌈 | Trạng thái oxi hóa và màu sắc | Nhiều số oxi hóa, ion thường có màu
🧪 | Chuẩn độ iron(II) | Dùng thuốc tím KMnO₄
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Cấu hình electron
{{bang('Nguyên tố|Sc|Ti|V|Cr|Mn|Fe|Co|Ni|Cu;;Z|21|22|23|24|25|26|27|28|29;;Electron hóa trị|3d¹4s²|3d²4s²|3d³4s²|3d⁵4s¹|3d⁵4s²|3d⁶4s²|3d⁷4s²|3d⁸4s²|3d¹⁰4s¹')}}
: a) Dãy kim loại chuyển tiếp thứ nhất gồm các nguyên tố từ [[Sc đến Cu|K đến Zn|Ti đến Zn]], thuộc chu kì [[4|3|5]].
: b) Các nguyên tố này là nguyên tố [[d|s|p]], đều thuộc nhóm [[B|A]].
: c) Hai nguyên tố có 1 electron ở phân lớp 4s là [[Cr và Cu|Mn và Fe|Sc và Ni]].
: d) Khi tạo ion dương, nguyên tử nhường electron ở phân lớp [[4s|3d]] trước. Cấu hình của `Fe^2+` là [Ar] [[3d⁶|3d⁴4s²|3d⁵]], của `Fe^3+` là [Ar] [[3d⁵|3d³4s²|3d⁶]].
@ Hoạt động 2. Tính chất vật lí và ứng dụng
% Cr | Cu | Ti | Fe
* Cứng nhất, dùng mạ và làm thép không gỉ :: Cr
* Dẫn điện tốt, làm dây điện :: Cu
* Nhẹ, bền, làm khớp nhân tạo và vật liệu hàng không :: Ti
* Dùng nhiều nhất, làm gang, thép :: Fe
! so với kim loại nhóm IA, IIA, kim loại chuyển tiếp thường có nhiệt độ nóng chảy, khối lượng riêng và độ cứng lớn hơn.
@ Hoạt động 3. Số oxi hóa và màu của ion trong dung dịch
% Xanh lam | Lục nhạt | Vàng nâu | Tím | Hồng
* `Cu^2+` :: Xanh lam
* `Fe^2+` :: Lục nhạt
* `Fe^3+` :: Vàng nâu
* `MnO4^-` :: Tím
* `Co^2+` :: Hồng
@ Hoạt động 4. Chuẩn độ iron(II) sulfate bằng thuốc tím
: a) `KMnO4` là chất [[oxi hóa|khử]], `Fe^2+` là chất [[khử|oxi hóa]].
: b) `MnO4^- + 5Fe^2+ + 8H^+ -> Mn^2+ +` [[`5Fe^3+ + 4H2O`|`5Fe + 4H2O`|`5Fe^3+ + 8OH^-`]].
: c) Thời điểm kết thúc là khi dung dịch trong bình tam giác có màu [[hồng nhạt bền khoảng 20 giây|xanh lam|vàng đậm]].
: d) Acid dùng để tạo môi trường là [[`H2SO4` loãng|HCl|`HNO3`]].
@@ II. Luyện tập
@ Bài 1. Kết tủa hydroxide
% Xanh lam | Nâu đỏ | Trắng xanh
* `Cu(OH)2` :: Xanh lam
* `Fe(OH)3` :: Nâu đỏ
* `Fe(OH)2` :: Trắng xanh
@w Bài 2. Viết cấu hình electron
Viết cấu hình electron của Cr (Z = 24), `Cr^3+`, Cu (Z = 29), `Cu^2+`.
> Cr: [Ar]3d⁵4s¹; `Cr^3+`: [Ar]3d³; Cu: [Ar]3d¹⁰4s¹; `Cu^2+`: [Ar]3d⁹.
@w Bài 3. Tính nồng độ `FeSO4`
Chuẩn độ 10,0 mL dung dịch `FeSO4` (trong `H2SO4` loãng) hết 8,0 mL dung dịch `KMnO4` 0,02 M. Tính nồng độ `FeSO4`.
> n(`KMnO4`) = 1,6·10⁻⁴ mol, n(`Fe^2+`) = 5·1,6·10⁻⁴ = 8·10⁻⁴ mol. C = 8·10⁻⁴/0,01 = 0,08 M.
@@ III. Vận dụng
@w Bài 4. Viên sắt bổ sung
Vì sao viên sắt thường chứa muối iron(II) và hay được khuyên uống cùng vitamin C? Vì sao viên sắt để lâu, hút ẩm có thể chuyển sang màu vàng nâu?
> Cơ thể hấp thu `Fe^2+` tốt hơn `Fe^3+`. Vitamin C có tính khử, giữ sắt ở dạng `Fe^2+`. Để lâu trong không khí ẩm, `Fe^2+` bị `O2` oxi hóa thành `Fe^3+` có màu vàng nâu.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Dãy kim loại chuyển tiếp thứ nhất gồm các nguyên tố
= từ Sc (Z = 21) đến Cu (Z = 29)
- từ K (Z = 19) đến Ca (Z = 20)
- từ Y (Z = 39) đến Ag (Z = 47)
- từ Ga (Z = 31) đến Kr (Z = 36)
> Các nguyên tố này ở chu kì 4, có phân lớp 3d đang hoặc vừa được điền đủ.
? Cấu hình electron của Fe (Z = 26) là
= [Ar]3d⁶4s²
- [Ar]3d⁸
- [Ar]3d⁵4s²4p¹
- [Ar]3d⁷4s¹
> Có 8 electron hóa trị.
? Cấu hình electron của Cr (Z = 24) là
= [Ar]3d⁵4s¹
- [Ar]3d⁴4s²
- [Ar]3d⁶
- [Ar]3d³4s²4p¹
> Phân lớp 3d nửa bão hòa bền hơn.
? Cấu hình electron của ion `Fe^3+` là
= [Ar]3d⁵
- [Ar]3d⁶
- [Ar]3d³4s²
- [Ar]3d⁴4s¹
> Fe nhường 2 electron 4s và 1 electron 3d.
? Kim loại nào sau đây là kim loại chuyển tiếp?
= Ni
- Na
- Mg
- Al
> Ni (Z = 28) thuộc nhóm VIIIB.
? Ion nào trong dung dịch có màu xanh lam?
= `Cu^2+`
- `Na^+`
- `Zn^2+`
- `Al^3+`
> Ba ion còn lại không màu.
? Dung dịch `KMnO4` có màu
= tím
- xanh
- lục
- vàng
> Màu của ion `MnO4^-`.
? Các số oxi hóa phổ biến của sắt trong hợp chất là
= +2 và +3
- +1 và +2
- +3 và +6
- +1 và +3
> Ví dụ `FeCl2`, `FeCl3`.
? Kim loại nào được dùng nhiều làm dây dẫn điện?
= Cu
- Cr
- Mn
- Ti
> Cu dẫn điện chỉ kém Ag.
? Kim loại nào thường dùng mạ lên bề mặt để chống gỉ và làm đẹp vì cứng, sáng?
= Cr
- Sc
- Mn
- V
> Lớp mạ Cr cứng, bóng.
? Nguyên nhân kim loại chuyển tiếp có nhiều số oxi hóa là
= có nhiều electron hóa trị ở phân lớp 3d và 4s
- có bán kính rất lớn
- có độ âm điện lớn
- có lớp vỏ bền như khí hiếm
> Các electron này có năng lượng gần nhau.
? Cho NaOH vào dung dịch `FeCl3` thu được kết tủa màu
= nâu đỏ
- xanh lam
- trắng
- đen
> `Fe(OH)3`.
? Trong phép chuẩn độ `Fe^2+` bằng `KMnO4`, không cần chất chỉ thị vì
= `KMnO4` có màu tím, khi dư một giọt làm dung dịch chuyển hồng nhạt
- `Fe^3+` không có màu
- phản ứng tỏa nhiệt mạnh
- `H2SO4` là chất chỉ thị
> Sản phẩm `Mn^2+` gần như không màu.
? Ion `Mn^2+` có cấu hình electron là
= [Ar]3d⁵
- [Ar]3d³4s²
- [Ar]3d⁶
- [Ar]3d⁴4s¹
> Mn: [Ar]3d⁵4s² nhường 2 electron 4s.
? Dung dịch chứa ion `Fe^2+` tác dụng với NaOH tạo kết tủa
= trắng xanh, chuyển dần nâu đỏ trong không khí
- xanh lam, không đổi màu
- nâu đỏ ngay từ đầu
- vàng
> `4Fe(OH)2 + O2 + 2H2O -> 4Fe(OH)3`.
? Số oxi hóa cao nhất của Mn trong hợp chất là
= +7
- +2
- +4
- +6
> Ví dụ trong `KMnO4`.
?ds Xét kim loại chuyển tiếp dãy thứ nhất.
+ Đều là nguyên tố d. > Thuộc nhóm B.
- Đều có 2 electron ở phân lớp 4s. > Cr và Cu chỉ có 1.
+ Thường có nhiệt độ nóng chảy cao hơn kim loại kiềm. > Liên kết kim loại bền hơn vì có thêm electron 3d.
+ Nhiều ion có màu. > Ví dụ `Cu^2+`, `Fe^3+`, `Ni^2+`.
?ds Xét nguyên tố Cu (Z = 29).
+ Có cấu hình [Ar]3d¹⁰4s¹. > 3d bão hòa.
+ Ion `Cu^2+` có cấu hình [Ar]3d⁹. > Nhường 1 electron 4s và 1 electron 3d.
- Số oxi hóa phổ biến của Cu là +3. > Là +2, ngoài ra có +1.
- Cu tác dụng với HCl giải phóng `H2`. > Cu không khử được `H^+`.
?ds Chuẩn độ dung dịch `FeSO4` bằng `KMnO4` trong môi trường `H2SO4`.
+ Dung dịch `KMnO4` đựng trong burette. > Nhỏ từ từ vào bình tam giác.
- Dùng HCl thay cho `H2SO4` cho kết quả tốt hơn. > `KMnO4` oxi hóa `Cl^-` gây sai số.
+ 1 mol `KMnO4` phản ứng với 5 mol `FeSO4`. > Mn từ +7 xuống +2, Fe từ +2 lên +3.
- Kết thúc chuẩn độ khi dung dịch mất màu hoàn toàn. > Khi xuất hiện màu hồng nhạt bền.
?tl Viết cấu hình electron của V (Z = 23), Mn (Z = 25), Ni (Z = 28) và ion `Ni^2+`.
> V: [Ar]3d³4s²; Mn: [Ar]3d⁵4s²; Ni: [Ar]3d⁸4s²; `Ni^2+`: [Ar]3d⁸.
?tl Nêu cách nhận biết ba dung dịch `FeCl2`, `FeCl3`, `CuCl2` bằng một thuốc thử.
> Dùng dung dịch NaOH: kết tủa trắng xanh rồi chuyển nâu đỏ là `FeCl2`; kết tủa nâu đỏ ngay là `FeCl3`; kết tủa xanh lam là `CuCl2`.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Ion `M^3+` có cấu hình electron [Ar]3d³. M là
= Cr (Z = 24)
- V (Z = 23)
- Fe (Z = 26)
- Co (Z = 27)
> 18 + 3 + 3 = 24.
? Số electron độc thân của ion `Fe^3+` là
= 5
- 3
- 4
- 1
> Cấu hình 3d⁵, mỗi orbital 1 electron.
? Nguyên tử nào có nhiều electron độc thân nhất?
= Cr (Z = 24)
- Mn (Z = 25)
- Fe (Z = 26)
- Cu (Z = 29)
> Cr có 6 (3d⁵4s¹), Mn có 5, Fe có 4, Cu có 1.
? Chuẩn độ 10 mL dung dịch `FeSO4` hết 10 mL dung dịch `KMnO4` 0,01 M (môi trường acid). Nồng độ `FeSO4` là
= 0,05 M
- 0,01 M
- 0,002 M
- 0,1 M
> n(`Fe^2+`) = 5·0,01·10 = 0,5 mmol, chia 10 mL được 0,05 M.
? Cho phản ứng `aFeSO4 + bKMnO4 + cH2SO4 -> dFe2(SO4)3 + eK2SO4 + fMnSO4 + gH2O`. Với hệ số nguyên tối giản, tổng a + b là
= 12
- 10
- 8
- 6
> `10FeSO4 + 2KMnO4 + 8H2SO4 -> 5Fe2(SO4)3 + K2SO4 + 2MnSO4 + 8H2O`.
? Kim loại nào phù hợp nhất để làm khớp xương nhân tạo?
= Ti
- Fe
- Cu
- Mn
> Ti nhẹ, bền, không bị ăn mòn trong cơ thể.
? So với Ca cùng chu kì, kim loại Fe có
= nhiệt độ nóng chảy và khối lượng riêng lớn hơn
- nhiệt độ nóng chảy thấp hơn
- bán kính nguyên tử lớn hơn
- độ cứng nhỏ hơn
> Fe có thêm electron 3d tham gia liên kết kim loại và bán kính nhỏ hơn.
? Dung dịch nào có thể dùng để phân biệt `FeSO4` và `Fe2(SO4)3`?
= `KMnO4` trong `H2SO4` loãng
- `BaCl2`
- NaCl
- `Na2SO4`
> Chỉ `Fe^2+` làm mất màu thuốc tím.
? Để bảo quản dung dịch `FeSO4` không bị chuyển thành muối iron(III), người ta thêm vào dung dịch
= một ít bột sắt hoặc đinh sắt sạch
- một ít `KMnO4`
- vài giọt nước chlorine
- một ít `HNO3`
> `Fe + 2Fe^3+ -> 3Fe^2+`.
? Vanadium có các số oxi hóa +2, +3, +4, +5. Trong `V2O5`, dùng làm xúc tác sản xuất `H2SO4`, V có số oxi hóa
= +5
- +4
- +3
- +2
> 2x = 10 nên x = +5.
?ds Hòa tan 5,6 g Fe trong `H2SO4` loãng dư được 200 mL dung dịch X.
+ Nồng độ `Fe^2+` trong X là 0,5 M. > 0,1/0,2.
+ 10 mL X làm mất màu vừa đủ 10 mL dung dịch `KMnO4` 0,1 M. > n(`Fe^2+`) = 5 mmol cần 1 mmol `KMnO4`.
- X có màu xanh lam. > Màu lục rất nhạt.
- Cho NaOH dư vào X rồi nung kết tủa trong không khí được FeO. > Được `Fe2O3`.
?ds Một ion `M^2+` có tổng số electron là 24.
+ M là Fe. > Z = 24 + 2 = 26.
+ Cấu hình của `M^2+` là [Ar]3d⁶. > 18 + 6.
- `M^2+` có 2 electron ở phân lớp 4s. > Electron 4s đã nhường hết.
+ `M^2+` có 4 electron độc thân. > 3d⁶ có 1 cặp và 4 electron độc thân.
?so Nguyên tử Mn (Z = 25) có bao nhiêu electron độc thân? | 5 |
> 3d⁵4s²: 5 electron độc thân ở 3d.
?so Chuẩn độ 20 mL dung dịch `FeSO4` cần 12 mL dung dịch `KMnO4` 0,02 M. Nồng độ mol của `FeSO4` là bao nhiêu? | 0.06 | M
> n(`Fe^2+`) = 5·0,02·12 = 1,2 mmol; 1,2/20 = 0,06 M.
?so Có bao nhiêu nguyên tố trong dãy Ca, Sc, Cr, Mn, Fe, Ni, Cu, Ga là kim loại chuyển tiếp dãy thứ nhất? | 6 |
> Sc, Cr, Mn, Fe, Ni, Cu: 6 nguyên tố.
?so Một viên sắt được hòa tan thành 100 mL dung dịch trong `H2SO4` loãng. Chuẩn độ 10 mL dung dịch này hết 7,5 mL dung dịch `KMnO4` 0,01 M. Khối lượng `Fe^2+` trong viên sắt là bao nhiêu mg? (Fe = 56) | 210 | mg
> n(`Fe^2+`) trong 10 mL = 5·0,01·7,5 = 0,375 mmol; trong 100 mL là 3,75 mmol; m = 3,75·56 = 210 mg.
?tl Giải thích vì sao kim loại chuyển tiếp dãy thứ nhất có nhiệt độ nóng chảy cao hơn nhiều so với K và Ca cùng chu kì.
> Ngoài electron 4s, các electron 3d cũng tham gia tạo liên kết kim loại, đồng thời bán kính nguyên tử nhỏ hơn nên lực hút giữa ion dương và electron tự do mạnh hơn. K, Ca chỉ có 1, 2 electron hóa trị và bán kính lớn nên liên kết yếu, dễ nóng chảy.
# nc | Vận dụng, nâng cao | Nâng cao | 30
? Hòa tan 2,78 g `FeSO4·7H2O` (M = 278) lẫn tạp chất trơ vào nước có `H2SO4`, chuẩn độ toàn bộ hết 18 mL dung dịch `KMnO4` 0,1 M. Độ tinh khiết của mẫu là
= 90%
- 95%
- 80%
- 100%
> n(`Fe^2+`) = 5·0,1·18 = 9 mmol; khối lượng muối 2,502 g; 2,502/2,78 = 90%.
? Ion `Sc^3+`, `Ti^4+` không màu vì
= không có electron ở phân lớp 3d
- có 10 electron 3d
- có 5 electron 3d
- là ion âm
> Màu của ion kim loại chuyển tiếp liên quan đến phân lớp 3d chưa bão hòa.
? Trong chuẩn độ `Fe^2+`, nếu cho thiếu `H2SO4`, dung dịch có thể xuất hiện kết tủa nâu đen là
= `MnO2`
- `Fe(OH)2`
- `MnSO4`
- `K2SO4`
> `MnO4^-` chỉ bị khử xuống `MnO2` khi môi trường không đủ acid, làm kết quả sai.
?ds Chuẩn độ mẫu nước chứa `Fe^2+` bằng `KMnO4`. Ba lần đọc thể tích: 9,8 mL; 9,9 mL; 9,7 mL dung dịch `KMnO4` 0,002 M, mỗi lần dùng 10 mL mẫu.
+ Thể tích trung bình là 9,8 mL. > (9,8 + 9,9 + 9,7)/3.
+ Nồng độ `Fe^2+` là 0,0098 M. > 5·0,002·9,8/10 = 0,0098.
- Hàm lượng sắt là 98 mg/L. > 0,0098·56 000 ≈ 549 mg/L.
- Chỉ cần làm một lần là đủ tin cậy. > Cần lặp lại ít nhất ba lần để giảm sai số.
?so Cho 2,8 g bột Fe tan hết trong `H2SO4` loãng dư, pha thành 250 mL. Lấy 25 mL chuẩn độ bằng `KMnO4` 0,05 M thì cần bao nhiêu mL? (Fe = 56) | 20 | mL
> n(`Fe^2+`) = 0,05 mol trong 250 mL, 25 mL có 5 mmol, cần 1 mmol `KMnO4`, V = 1/0,05 = 20 mL.
?tl Nước giếng khoan mới bơm lên trong, để ngoài không khí thì có màu vàng và vẩn đục nâu đỏ. Giải thích bằng phương trình và đề xuất cách xử lí đơn giản.
> Nước chứa `Fe(HCO3)2`; `Fe^2+` bị `O2` oxi hóa: `4Fe(HCO3)2 + O2 + 2H2O -> 4Fe(OH)3 + 8CO2`. Xử lí: phun mưa hoặc dùng giàn làm thoáng để tăng tiếp xúc với `O2`, rồi cho lắng và lọc qua bể cát; có thể thêm một ít nước vôi để tăng pH.
""")
