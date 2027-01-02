from h10 import bai
B = bai(5, "Cấu tạo của bảng tuần hoàn các nguyên tố hóa học", "🗺️", """
📜 | Nguyên tắc sắp xếp | Điện tích hạt nhân, lớp electron, electron hóa trị
🔲 | Ô, chu kì, nhóm | Xác định từ cấu hình electron
🧱 | Khối nguyên tố | Khối s, p, d, f; kim loại, phi kim, khí hiếm
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Nguyên tắc sắp xếp
: a) Năm 1869, nhà bác học [[Mendeleev|Newton|Rutherford]] công bố bảng tuần hoàn, xếp các nguyên tố theo chiều tăng của [[khối lượng nguyên tử|điện tích hạt nhân|độ âm điện]].
: b) Ngày nay, các nguyên tố được xếp theo chiều tăng dần của [[điện tích hạt nhân|nguyên tử khối|số neutron]].
: c) Các nguyên tố có cùng số [[lớp electron|electron hóa trị|neutron]] được xếp vào một hàng (chu kì).
: d) Các nguyên tố có cùng số [[electron hóa trị|lớp electron|proton]] được xếp vào một cột (nhóm), trừ nhóm VIIIB.
! electron hóa trị là electron có khả năng tham gia hình thành liên kết, thường nằm ở lớp ngoài cùng hoặc cả phân lớp sát lớp ngoài cùng chưa bão hòa.
@ Hoạt động 2. Ô nguyên tố
{{o_nt(13, "Al", "Aluminium", "26,98", "[Ne]3s²3p¹", "1,61")}}
: a) Số 13 cho biết [[số hiệu nguyên tử|số khối|nguyên tử khối trung bình]], số 26,98 là [[nguyên tử khối trung bình|số hiệu nguyên tử|độ âm điện]].
: b) Nguyên tử Al có [[13|27|14]] proton, [[3|13|1]] lớp electron và [[3|1|13]] electron lớp ngoài cùng.
: c) Số thứ tự ô nguyên tố = [[số hiệu nguyên tử|số khối|số neutron]].
@ Hoạt động 3. Chu kì
: a) Bảng tuần hoàn có [[7|8|18]] chu kì; chu kì 1, 2, 3 là chu kì [[nhỏ|lớn]].
: b) Số thứ tự chu kì bằng số [[lớp electron|electron lớp ngoài cùng]].
: c) Chu kì 1 có [[2|8|18]] nguyên tố, chu kì 2 và 3 đều có [[8|2|18]] nguyên tố, chu kì 4 và 5 đều có [[18|8|32]] nguyên tố.
: d) Mỗi chu kì (trừ chu kì 1) bắt đầu bằng [[kim loại điển hình|phi kim|khí hiếm]] và kết thúc bằng [[khí hiếm|kim loại|halogen]].
@ Hoạt động 4. Nhóm và khối
: a) Bảng tuần hoàn có [[18|8|16]] cột, chia thành [[8 nhóm A và 8 nhóm B|18 nhóm A|10 nhóm A và 8 nhóm B]].
: b) Với nhóm A, số thứ tự nhóm bằng số electron [[lớp ngoài cùng|độc thân|ở phân lớp p]].
: c) Nhóm IA và IIA thuộc khối [[s|p|d]], nhóm IIIA đến VIIIA (trừ He) thuộc khối [[p|s|d]], các nhóm B gồm nguyên tố khối [[d và f|s và p]].
: d) Các nguyên tố nhóm B đều là [[kim loại|phi kim|khí hiếm]].
! nhóm IA: kim loại kiềm (trừ H); nhóm IIA: kim loại kiềm thổ; nhóm VIIA: halogen; nhóm VIIIA: khí hiếm.
@@ II. Luyện tập
@ Bài 1. Từ cấu hình suy ra vị trí
: a) 1s²2s²2p⁶3s²3p⁴: ô [[16|14|18]], chu kì [[3|2|4]], nhóm [[VIA|IVA|VIIIA]].
: b) 1s²2s²2p⁶3s²3p⁶4s¹: ô [[19|20|11]], chu kì [[4|3|1]], nhóm [[IA|IIA|IB]].
: c) [Ar]3d⁶4s²: ô [[26|24|28]], chu kì [[4|3|8]], nhóm [[VIIIB|IIA|VIIIA]].
: d) [Ar]3d¹⁰4s¹: ô [[29|19|30]], chu kì [[4|3|10]], nhóm [[IB|IA|XIB]].
@w Bài 2. Từ vị trí suy ra cấu hình
Nguyên tố X thuộc chu kì 3, nhóm VA. Viết cấu hình electron, xác định số hiệu nguyên tử, cho biết X là kim loại hay phi kim.
> Chu kì 3: 3 lớp electron. Nhóm VA: 5 electron lớp ngoài cùng, 3s²3p³.<br>Cấu hình: 1s²2s²2p⁶3s²3p³, Z = 15 (phosphorus). Có 5 electron lớp ngoài cùng nên là phi kim.
@@ III. Vận dụng
@w Bài 3. Dự đoán của Mendeleev
Khi lập bảng tuần hoàn, Mendeleev để trống một số ô và dự đoán tính chất của nguyên tố chưa tìm ra, ví dụ germanium (Z = 32). Dựa vào vị trí, hãy dự đoán nguyên tố này giống nguyên tố nào em đã học và giải thích.
> Ge (Z = 32): [Ar]3d¹⁰4s²4p², chu kì 4, nhóm IVA, nằm ngay dưới silicon.<br>Hai nguyên tố cùng nhóm A có cùng số electron lớp ngoài cùng nên tính chất hóa học tương tự nhau: tạo oxide `GeO2` giống `SiO2`, đều là chất bán dẫn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Trong bảng tuần hoàn hiện nay, các nguyên tố được sắp xếp theo chiều tăng dần của
= điện tích hạt nhân
- nguyên tử khối
- số neutron
- độ âm điện
> Số thứ tự ô bằng số hiệu nguyên tử Z.
? Các nguyên tố trong cùng một chu kì có cùng
= số lớp electron
- số electron lớp ngoài cùng
- số neutron
- số proton
> Số thứ tự chu kì bằng số lớp electron.
? Các nguyên tố trong cùng một nhóm A có cùng
= số electron lớp ngoài cùng
- số lớp electron
- số khối
- số neutron
> Vì vậy chúng có tính chất hóa học tương tự nhau (trừ He trong nhóm VIIIA có 2 electron).
? Số chu kì nhỏ trong bảng tuần hoàn là
= 3
- 4
- 7
- 2
> Chu kì 1, 2, 3.
? Chu kì 3 có bao nhiêu nguyên tố?
= 8
- 2
- 18
- 32
> Từ Na (Z = 11) đến Ar (Z = 18).
? Nhóm VIIA còn được gọi là nhóm
= halogen
- khí hiếm
- kim loại kiềm
- kim loại kiềm thổ
> Gồm F, Cl, Br, I, At, Ts.
? Nguyên tố X ở ô số 12 có số electron là
= 12
- 24
- 2
- 6
> Số thứ tự ô = số proton = số electron.
? Nguyên tố có cấu hình electron 1s²2s²2p³ thuộc
= chu kì 2, nhóm VA
- chu kì 2, nhóm IIIA
- chu kì 3, nhóm VA
- chu kì 5, nhóm IIA
> 2 lớp electron, 5 electron lớp ngoài cùng.
? Kim loại kiềm thuộc nhóm
= IA
- IIA
- VIIA
- VIIIA
> Li, Na, K, Rb, Cs, Fr.
? Nguyên tố potassium (Z = 19) thuộc khối nguyên tố
= s
- p
- d
- f
> Electron cuối điền vào phân lớp 4s.
? Các nguyên tố nhóm B đều là
= kim loại
- phi kim
- khí hiếm
- phi kim và kim loại
> Nhóm B gồm các nguyên tố khối d và f.
? Nguyên tố Mg (Z = 12) nằm ở
= chu kì 3, nhóm IIA
- chu kì 2, nhóm IIIA
- chu kì 3, nhóm IIB
- chu kì 2, nhóm IIA
> 1s²2s²2p⁶3s².
? Khí hiếm nằm ở vị trí nào trong mỗi chu kì?
= Cuối chu kì
- Đầu chu kì
- Giữa chu kì
- Không nằm trong chu kì nào
> Nhóm VIIIA là cột cuối cùng.
? Trong ô nguyên tố <b>không</b> nhất thiết cho biết
= số neutron của mọi đồng vị
- kí hiệu hóa học
- số hiệu nguyên tử
- tên nguyên tố
> Một nguyên tố có nhiều đồng vị với số neutron khác nhau.
? Nguyên tố fluorine (Z = 9) cùng nhóm với nguyên tố
= Cl (Z = 17)
- O (Z = 8)
- Ne (Z = 10)
- S (Z = 16)
> F và Cl đều có 7 electron lớp ngoài cùng.
?ds Xét nguyên tố sodium ở ô số 11.
+ Nguyên tử Na có 3 lớp electron. > 1s²2s²2p⁶3s¹, chu kì 3.
+ Na thuộc nhóm IA. > 1 electron lớp ngoài cùng.
- Na là phi kim điển hình. > Na là kim loại kiềm.
- Na và Mg thuộc cùng một nhóm. > Mg thuộc nhóm IIA, cùng chu kì 3 với Na.
?ds Xét cấu tạo bảng tuần hoàn.
+ Chu kì 4 có 18 nguyên tố. > Từ K (Z = 19) đến Kr (Z = 36).
- Bảng tuần hoàn có 18 nhóm A. > Có 8 nhóm A và 8 nhóm B trên 18 cột.
+ Nguyên tố khối p gồm cả kim loại, phi kim và khí hiếm. > Ví dụ Al, S, Ar.
- He thuộc khối p vì nằm ở nhóm VIIIA. > He có cấu hình 1s², thuộc khối s.
?tl Nêu ba nguyên tắc sắp xếp các nguyên tố trong bảng tuần hoàn.
> (1) Các nguyên tố xếp theo chiều tăng dần của điện tích hạt nhân. (2) Các nguyên tố có cùng số lớp electron xếp thành một hàng (chu kì). (3) Các nguyên tố có cùng số electron hóa trị xếp thành một cột (nhóm).
?tl Xác định vị trí (ô, chu kì, nhóm) của nguyên tố có Z = 7, 13, 18, 20.
> Z = 7: 1s²2s²2p³, chu kì 2, nhóm VA.<br>Z = 13: [Ne]3s²3p¹, chu kì 3, nhóm IIIA.<br>Z = 18: [Ne]3s²3p⁶, chu kì 3, nhóm VIIIA.<br>Z = 20: [Ar]4s², chu kì 4, nhóm IIA.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Nguyên tố X có cấu hình electron [Ar]3d¹⁰4s²4p⁵. X thuộc
= chu kì 4, nhóm VIIA
- chu kì 4, nhóm VA
- chu kì 4, nhóm VIIB
- chu kì 5, nhóm IVA
> 4 lớp electron, 7 electron lớp ngoài cùng, khối p (Br).
? Nguyên tố Mn có cấu hình [Ar]3d⁵4s². Vị trí của Mn là
= chu kì 4, nhóm VIIB
- chu kì 4, nhóm VIIA
- chu kì 4, nhóm IIB
- chu kì 4, nhóm IIA
> Khối d, số electron hóa trị 5 + 2 = 7.
? Nguyên tố Zn có cấu hình electron [Ar]3d¹⁰4s². Vị trí của Zn là
= chu kì 4, nhóm IIB
- chu kì 4, nhóm IIA
- chu kì 3, nhóm XIIB
- chu kì 4, nhóm VIIIB
> [Ar]3d¹⁰4s²: phân lớp d bão hòa nên số nhóm bằng số electron lớp ngoài cùng.
? Ion `X^2+` có cấu hình electron 1s²2s²2p⁶. X thuộc
= chu kì 3, nhóm IIA
- chu kì 2, nhóm VIIIA
- chu kì 2, nhóm VIA
- chu kì 3, nhóm IIB
> X có 12 electron: [Ne]3s².
? Ion `Y^-` có cấu hình electron [Ar]. Y thuộc
= chu kì 3, nhóm VIIA
- chu kì 3, nhóm VIIIA
- chu kì 4, nhóm IA
- chu kì 4, nhóm VIIA
> Y có 17 electron: Cl.
? Hai nguyên tố X, Y liên tiếp nhau trong một chu kì, tổng số proton là 25. X và Y là
= Mg và Al
- Na và Mg
- Al và Si
- F và P
> Z và Z + 1: 2Z + 1 = 25 nên Z = 12 và 13.
? Hai nguyên tố cùng nhóm A, ở hai chu kì liên tiếp, tổng số proton là 24 (đều là phi kim). Hai nguyên tố là
= O và S
- N và P
- F và Cl
- C và Si
> Z và Z + 8: 2Z + 8 = 24 nên Z = 8, 16.
? Chu kì 4 có 18 nguyên tố, kết thúc ở Kr (Z = 36, nhóm VIIIA). Nguyên tố thuộc chu kì 4, nhóm VIA có số hiệu nguyên tử là
= 34
- 24
- 36
- 16
> Nhóm VIA cách nhóm VIIIA hai ô: 36 − 2 = 34 (Se).
? Trong các nguyên tố có Z = 3, 11, 12, 19, 37, số nguyên tố thuộc nhóm IA là
= 4
- 3
- 5
- 2
> Z = 3, 11, 19, 37. Z = 12 thuộc nhóm IIA.
? Số nguyên tố trong chu kì 2 và chu kì 3 có 2 electron độc thân ở trạng thái cơ bản là
= 4
- 2
- 6
- 3
> np² (C, Si) và np⁴ (O, S).
? Nguyên tố X có tổng số electron ở phân lớp p là 10. Vị trí của X là
= chu kì 3, nhóm VIA
- chu kì 3, nhóm IVA
- chu kì 2, nhóm VIA
- chu kì 4, nhóm VIA
> 2p⁶3p⁴: [Ne]3s²3p⁴.
? Nguyên tử X có tổng số hạt là 52, số hạt mang điện nhiều hơn không mang điện 16 hạt. X ở vị trí
= chu kì 3, nhóm VIIA
- chu kì 3, nhóm VIA
- chu kì 2, nhóm VIIA
- chu kì 4, nhóm IA
> 4Z = 68, Z = 17: Cl.
?ds Cho nguyên tố Cr có cấu hình electron [Ar]3d⁵4s¹.
+ Cr thuộc chu kì 4. > Có 4 lớp electron.
- Cr thuộc nhóm IA. > Nguyên tố khối d, nhóm VIB.
+ Cr có 6 electron hóa trị. > 5 + 1 = 6.
- Cr là phi kim. > Nguyên tố nhóm B là kim loại.
?ds X ở chu kì 3, nhóm IIIA; Y ở chu kì 3, nhóm VIA.
+ X là aluminium. > [Ne]3s²3p¹.
- Y là oxygen. > Chu kì 3, nhóm VIA là sulfur.
+ Số proton của Y nhiều hơn của X là 3. > 16 − 13 = 3.
- X và Y có cùng số electron hóa trị. > 3 và 6.
?so Nguyên tố X thuộc chu kì 3, nhóm IVA. Tính số hiệu nguyên tử của X. | 14 |
> [Ne]3s²3p²: 10 + 4 = 14.
?so Hai nguyên tố X và Y cùng nhóm A, thuộc hai chu kì liên tiếp, có tổng số hạt mang điện trong hai nguyên tử là 64, Z đều nhỏ hơn 30. Biết Z(Y) − Z(X) = 8. Tính Z(X). | 12 |
> 2(Zx + Zy) = 64 nên Zx + Zy = 32; hiệu 8 nên Zx = 12, Zy = 20 (Mg, Ca).
?so Nguyên tố X thuộc chu kì 4, nhóm IIA. Tính số hiệu nguyên tử của X. | 20 |
> Chu kì 3 kết thúc ở Z = 18, hai nguyên tố tiếp theo là nhóm IA (19) và IIA (20).
?so Từ nguyên tố có Z = 21 đến Z = 30 có bao nhiêu nguyên tố thuộc nhóm VIIIB? | 3 |
> Có 3 nguyên tố: Fe (26), Co (27), Ni (28).
?tl Nguyên tố X có cấu hình electron [Ar]3d⁵4s¹, Y có cấu hình [Ne]3s²3p⁴, đều có 6 electron hóa trị. Vì sao X và Y không cùng nhóm?
> X (Cr): [Ar]3d⁵4s¹, electron cuối điền vào phân lớp d nên thuộc nhóm B: VIB.<br>Y (S): [Ne]3s²3p⁴, electron cuối điền vào phân lớp p nên thuộc nhóm A: VIA.<br>Hai nguyên tố có cùng số electron hóa trị nhưng khác khối nên không cùng nhóm.
?tl A và B là hai nguyên tố ở cùng một nhóm A và thuộc hai chu kì nhỏ liên tiếp. Tổng số proton của chúng là 22. Xác định A, B.
> Hai chu kì nhỏ liên tiếp: chu kì 2 và 3 cách nhau 8 ô. Z + Z + 8 = 22 nên Z = 7.<br>A là nitrogen (Z = 7), B là phosphorus (Z = 15), nhóm VA.
# nc | Bài tập vận dụng | Nâng cao | 40
? Hai nguyên tố X, Y thuộc hai nhóm A liên tiếp, Y ở nhóm VA. Ở trạng thái đơn chất X và Y không phản ứng với nhau. Tổng số proton trong hạt nhân của X và Y là 23. X và Y là
= S và N
- O và P
- C và Al
- Si và F
> Các khả năng: N (7) và S (16), P (15) và O (8). P phản ứng được với O, S không phản ứng trực tiếp với `N2`.
? Nguyên tố sulfur ở chu kì 3, nhóm VIA. Trong các phát biểu: (1) nguyên tử S có 6 electron lớp ngoài cùng; (2) các electron đó thuộc phân lớp 3s và 3p; (3) cấu hình electron là 1s²2s²2p⁶3s²3p⁴; (4) S là kim loại. Số phát biểu đúng là
= 3
- 1
- 2
- 4
> (1), (2), (3) đúng. S có 6 electron lớp ngoài cùng nên là phi kim.
? Ion `M^3+` có cấu hình electron 1s²2s²2p⁶. Nguyên tố đứng ngay sau M trong bảng tuần hoàn ở
= chu kì 3, nhóm IVA
- chu kì 3, nhóm IIIA
- chu kì 2, nhóm VIIIA
- chu kì 3, nhóm IIA
> M có 13 electron (Al, nhóm IIIA); nguyên tố đứng sau có Z = 14, nhóm IVA.
?ds Hợp chất ion tạo từ `M^+` và `X^2-` có tổng số electron trong `M2X` là 30. M thuộc chu kì 3.
+ M là sodium. > `M2X` có 30 electron; M thuộc chu kì 3, nhóm IA: Z = 11.
+ X là oxygen. > 30 − 22 = 8.
- M và X thuộc cùng một chu kì. > Na chu kì 3, O chu kì 2.
- Số electron của `M^+` nhiều hơn của `X^2-`. > Đều có 10 electron.
?so Nguyên tố chưa biết X nằm ngay dưới Ca (Z = 20) trong nhóm IIA. Tính số hiệu nguyên tử của X. | 38 |
> Chu kì 4 có 18 nguyên tố nên Z = 20 + 18 = 38 (Sr).
?so X và Y cùng nhóm A, hai chu kì liên tiếp, tổng số proton là 52 (Z nhỏ hơn 40). Tính số proton của nguyên tố có Z nhỏ hơn. | 17 |
> Nếu cách nhau 18: Z + Z + 18 = 52 nên Z = 17 (Cl) và 35 (Br): cùng nhóm VIIA. Nếu cách nhau 8: Z = 22 là nguyên tố nhóm B, loại.
?tl Bảng tuần hoàn hiện có 118 nguyên tố. Nếu tìm ra nguyên tố Z = 119, hãy dự đoán vị trí và tính chất cơ bản của nó, biết Z = 118 (Og) ở cuối chu kì 7.
> Og có Z = 118 kết thúc chu kì 7, nhóm VIIIA. Nguyên tố 119 mở đầu chu kì 8, cấu hình lớp ngoài cùng 8s¹, thuộc nhóm IA.<br>Dự đoán: là kim loại kiềm hoạt động rất mạnh, phóng xạ, hóa trị I, hydroxide là base mạnh.
?tl Nguyên tố R tạo với chlorine hợp chất `RCl2`, trong nguyên tử R tổng số electron ở các phân lớp s là 6 và không có phân lớp d. Xác định vị trí của R.
> Electron s: 1s²2s²3s² nên R có 3 lớp, chưa có electron 4s. R tạo `RCl2` nên nhường 2 electron: [Ne]3s², Z = 12.<br>R là Mg, ô 12, chu kì 3, nhóm IIA.
""")
