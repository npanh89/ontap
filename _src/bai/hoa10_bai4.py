from h10 import bai
B = bai(4, "Ôn tập chương 1", "🧩", """
🗂️ | Hệ thống kiến thức | Hạt cơ bản, đồng vị, cấu hình electron
🧮 | Dạng bài tính toán | Tổng số hạt, nguyên tử khối trung bình
✍️ | Cấu hình electron | Nguyên tử, ion, electron độc thân
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Tóm tắt về nguyên tử
: a) Số hiệu nguyên tử Z = số [[proton|neutron]] = số [[electron|neutron]].
: b) Số khối A = [[Z + N|Z − N|2Z + N]], xấp xỉ [[nguyên tử khối|số electron]].
: c) Hai nguyên tử là đồng vị khi có cùng [[Z|A|N]], khác [[N|Z|số electron]].
@ Hoạt động 2. Tóm tắt về lớp vỏ
: a) Lớp thứ n có [[n²|2n²|n]] AO, tối đa [[2n²|n²|2n]] electron (n ≤ 4).
: b) Nguyên lí vững bền cho biết [[thứ tự điền electron|số electron tối đa trong một AO|số neutron]]; nguyên lí Pauli cho biết [[số electron tối đa trong một AO|thứ tự điền electron|số lớp electron]].
: c) Quy tắc Hund áp dụng cho phân lớp [[chưa bão hòa|đã bão hòa]], electron phân bố để có nhiều electron [[độc thân|ghép đôi]] nhất.
@ Hoạt động 3. Ghép cấu hình với loại nguyên tố
% Kim loại | Phi kim | Khí hiếm
* 1s²2s²2p⁶3s² :: Kim loại
* 1s²2s²2p⁵ :: Phi kim
* 1s² :: Khí hiếm
* [Ne]3s²3p⁶ :: Khí hiếm
* [Ar]4s¹ :: Kim loại
* [Ne]3s²3p³ :: Phi kim
! He chỉ có 2 electron lớp ngoài cùng nhưng là khí hiếm.
@@ II. Luyện tập
@ Bài 1. Giải từng bước
Nguyên tử X có tổng số hạt là 60, số khối nhỏ hơn 41, số hạt mang điện gấp đôi số hạt không mang điện.
: a) 2Z + N = [[60|41|40]] và 2Z = [[2N|N|3N]] nên Z = [[20|30|15]], N = [[20|30|15]].
: b) X là [[Ca|Ar|K]], số khối [[40|20|60]].
: c) Cấu hình electron của X là [Ar][[4s²|3d²|4s¹]].
@w Bài 2. Nguyên tử khối trung bình
Carbon có hai đồng vị bền ¹²C (98,9%) và ¹³C (1,1%). Tính nguyên tử khối trung bình và số nguyên tử ¹³C trong 1 mol carbon.
> A trung bình = (98,9 · 12 + 1,1 · 13) : 100 = 12,011.<br>Số nguyên tử ¹³C: 6,022 · 10²³ · 1,1% ≈ 6,62 · 10²¹.
@@ III. Vận dụng
@w Bài 3. Vì sao khác nhau?
Sodium (Z = 11) và chlorine (Z = 17) đều có 3 lớp electron nhưng một chất là kim loại mềm, một chất là khí độc. Dựa vào cấu hình electron, hãy giải thích sự khác nhau về tính chất hóa học.
> Na: [Ne]3s¹, có 1 electron lớp ngoài cùng, dễ nhường 1 electron nên là kim loại hoạt động mạnh.<br>Cl: [Ne]3s²3p⁵, có 7 electron lớp ngoài cùng, dễ nhận thêm 1 electron nên là phi kim hoạt động mạnh.<br>Số electron lớp ngoài cùng quyết định tính chất hóa học đặc trưng.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Nguyên tử được cấu tạo bởi
= hạt nhân mang điện dương và vỏ electron mang điện âm
- hạt nhân mang điện âm và vỏ proton mang điện dương
- các hạt neutron và electron
- các hạt proton và neutron
> Hạt nhân gồm p và n, vỏ gồm e.
? Nguyên tử «27/13 Al» có số neutron là
= 14
- 13
- 27
- 40
> 27 − 13 = 14.
? Số electron độc thân của nguyên tử nitrogen (Z = 7) là
= 3
- 1
- 2
- 5
> 2p³ có 3 electron ở 3 AO.
? Phân lớp nào sau đây <b>không</b> tồn tại?
= 1p
- 2s
- 3d
- 4f
> Lớp 1 chỉ có phân lớp 1s.
? Hai nguyên tử «20/10 Ne» và «22/10 Ne» là
= đồng vị của nhau
- hai nguyên tố khác nhau
- hai ion của neon
- có cùng số neutron
> Cùng Z = 10, khác số khối.
? Nguyên tử khối trung bình của một nguyên tố được tính dựa vào
= số khối và phần trăm số nguyên tử của các đồng vị
- số proton của các đồng vị
- số electron của các đồng vị
- khối lượng của electron
> $\overline{A}=\dfrac{\sum x_iA_i}{100}$.
? Nguyên tử có cấu hình electron kết thúc ở 3s¹ là
= Na (Z = 11)
- Mg (Z = 12)
- K (Z = 19)
- Li (Z = 3)
> 1s²2s²2p⁶3s¹: Z = 11.
? Nguyên tử calcium (Z = 20) có số electron lớp ngoài cùng là
= 2
- 8
- 10
- 1
> [Ar]4s².
? Số electron tối đa trong lớp L là
= 8
- 2
- 18
- 32
> 2 · 2² = 8.
? Khi nguyên tử F (Z = 9) nhận thêm 1 electron thì tạo thành
= ion `F^-` có 10 electron
- ion `F^+` có 8 electron
- ion `F^-` có 9 electron
- nguyên tử Ne
> 9 + 1 = 10 electron, hạt nhân vẫn có 9 proton.
? Thí nghiệm bắn phá lá vàng bằng hạt α dẫn đến việc phát hiện ra
= hạt nhân nguyên tử
- electron
- neutron
- đồng vị
> Do Rutherford thực hiện năm 1911.
? Cấu hình electron nào sau đây là của nguyên tử phi kim?
= 1s²2s²2p⁴
- 1s²2s²2p⁶3s¹
- 1s²2s²2p⁶3s²
- 1s²2s²2p⁶
> 6 electron lớp ngoài cùng: oxygen.
?ds Xét nguyên tử «40/20 Ca».
+ Hạt nhân có 20 proton và 20 neutron. > 40 − 20 = 20.
- Nguyên tử có 3 lớp electron. > [Ar]4s²: 4 lớp.
+ Ion `Ca^2+` có cùng số electron với Ar. > 18 electron.
- Ca là phi kim. > 2 electron lớp ngoài cùng: kim loại.
?ds Xét orbital và sự phân bố electron.
+ Một AO chứa 2 electron thì hai electron đó có chiều tự quay ngược nhau. > Nguyên lí Pauli.
- AO 2s có dạng hình số 8 nổi. > AO s hình cầu.
+ AO 3s có kích thước lớn hơn AO 1s. > Lớp càng xa hạt nhân thì AO càng lớn.
- Ở trạng thái cơ bản, nguyên tử C (Z = 6) không có electron độc thân. > 2p² có 2 electron độc thân.
?tl Cho nguyên tử X có 15 proton, 16 neutron. Viết kí hiệu nguyên tử, cấu hình electron và cho biết X là kim loại hay phi kim.
> «31/15 P»; 1s²2s²2p⁶3s²3p³; 5 electron lớp ngoài cùng nên là phi kim.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Nguyên tử X có tổng số hạt là 95, số hạt mang điện nhiều hơn không mang điện là 25. Kí hiệu nguyên tử X là
= $^{65}_{30}\text{Zn}$
- $^{60}_{30}\text{Zn}$
- $^{65}_{35}\text{Br}$
- $^{64}_{29}\text{Cu}$
> 4Z = 120, Z = 30, N = 35, A = 65.
? Nguyên tử khối trung bình của rubidium là 85,47 gồm ⁸⁵Rb và ⁸⁷Rb. Phần trăm số nguyên tử của ⁸⁷Rb là
= 23,5%
- 76,5%
- 47,0%
- 15,3%
> 85(100 − x) + 87x = 8 547 nên 2x = 47, x = 23,5.
? Dãy gồm các ion và nguyên tử có cùng 10 electron là
= `Na^+`, `Mg^2+`, Ne, `F^-`
- `Na^+`, `Cl^-`, Ar
- `K^+`, `Ca^2+`, Ne
- Na, Mg, Al
> Na (11 − 1), Mg (12 − 2), Ne 10, F (9 + 1).
? Cấu hình electron của nguyên tử X là [Ar]4s¹, của Y là [Ne]3s²3p⁴. Số phân lớp có chứa electron của X và Y lần lượt là
= 6 và 5
- 4 và 3
- 5 và 6
- 7 và 5
> X: 1s, 2s, 2p, 3s, 3p, 4s. Y: 1s, 2s, 2p, 3s, 3p.
? Trong các nguyên tử có Z = 6, 8, 11, 17, số nguyên tử có 1 electron độc thân là
= 2
- 1
- 3
- 4
> Z = 11 (3s¹) và Z = 17 (3p⁵). Z = 6 và 8 đều có 2 electron độc thân.
? Cho Z của Li, N, Ne lần lượt là 3, 7, 10. Nguyên tử có số electron lớp ngoài cùng lớn nhất là
= Ne
- N
- Li
- N và Ne bằng nhau
> Li 1, N 5, Ne 8.
? Một nguyên tử có 2 electron lớp K, 8 electron lớp L, 3 electron lớp M. Điện tích hạt nhân là
= +13
- +3
- −13
- +27
> Tổng 13 electron nên có 13 proton. {{bohr(13, [2, 8, 3])}}
? Khối lượng của 1 mol nguyên tử «12/6 C» là 12 g. Khối lượng của một nguyên tử carbon khoảng
= 1,99 · 10⁻²³ g
- 1,99 · 10⁻²⁶ g
- 12 g
- 1,66 · 10⁻²⁴ g
> 12 : (6,022 · 10²³) ≈ 1,99 · 10⁻²³ (g).
? Ở trạng thái cơ bản, nguyên tử potassium (Z = 19) có bao nhiêu orbital chứa electron?
= 10
- 9
- 8
- 11
> 1s (1), 2s (1), 2p (3), 3s (1), 3p (3), 4s (1): tổng 10.
? Nguyên tử X có 8 electron ở các phân lớp p. X là
= Si (Z = 14)
- O (Z = 8)
- S (Z = 16)
- Ar (Z = 18)
> 2p⁶3p²: Z = 14.
?ds Cho hai nguyên tử «63/29 Cu» và «65/29 Cu», nguyên tử khối trung bình của copper là 63,54.
+ Đồng vị ⁶³Cu phổ biến hơn. > Giá trị trung bình gần 63 hơn.
+ Phần trăm ⁶⁵Cu là 27%. > 63 + 2x = 63,54 nên x = 0,27.
- Hai nguyên tử hơn kém nhau 2 proton. > Hơn kém nhau 2 neutron.
- Trong 100 nguyên tử Cu có 27 nguyên tử ⁶³Cu. > Có 73 nguyên tử ⁶³Cu.
?ds Nguyên tử X có cấu hình electron kết thúc ở 3p¹, nguyên tử Y kết thúc ở 3p³.
+ X có Z = 13, Y có Z = 15. > [Ne]3s²3p¹ và [Ne]3s²3p³.
- X và Y đều là phi kim. > X có 3 electron lớp ngoài cùng, là kim loại (Al).
+ Y có 3 electron độc thân. > 3p³ phân bố vào 3 AO.
- X và Y có số lớp electron khác nhau. > Đều có 3 lớp.
?so Nguyên tử X có tổng số hạt là 40, số khối là 27. Tính số proton. | 13 |
> Z = 40 − 27 = 13.
?so Lithium có hai đồng vị ⁶Li (7,5%) và ⁷Li (92,5%). Tính nguyên tử khối trung bình (làm tròn đến hàng phần trăm). | 6.93 |
> (6 · 7,5 + 7 · 92,5) : 100 = 6,925 ≈ 6,93.
?so Ion `X^3-` có 18 electron. Tính số đơn vị điện tích hạt nhân của X. | 15 |
> 18 − 3 = 15 (P).
?so Nguyên tử sulfur (Z = 16) ở trạng thái cơ bản có bao nhiêu electron độc thân? | 2 |
> [Ne]3s²3p⁴: 3p⁴ có 1 cặp và 2 electron độc thân.
?tl Hợp chất MX có tổng số hạt p, n, e là 84, số hạt mang điện nhiều hơn số hạt không mang điện là 28. Số khối của M và X lần lượt là 24 và 32, số neutron bằng số proton trong mỗi nguyên tử. Xác định M, X và kiểm tra dữ kiện.
> N = Z trong mỗi nguyên tử nên Z(M) = 12 (Mg), Z(X) = 16 (S).<br>Tổng số hạt: 3 · 12 + 3 · 16 = 84 (đúng). Hạt mang điện: 2 · 28 = 56, không mang điện 28, hiệu 28 (đúng). Hợp chất MgS.
# nc | Bài tập vận dụng | Nâng cao | 40
? Trong phân tử `M2X` tổng số hạt p, n, e là 116, số hạt mang điện nhiều hơn số hạt không mang điện là 36. Khối lượng nguyên tử X nhiều hơn M là 9. Tổng số hạt trong `X^2-` nhiều hơn trong `M^+` là 17. Số khối của M và X là
= 23 và 32
- 39 và 32
- 23 và 16
- 7 và 16
> 2P + N = 116; 2P − N = 36: P = 38, N = 40, tổng số khối 78 = 2A(M) + A(X); A(X) − A(M) = 9 nên A(M) = 23, A(X) = 32.
? Nguyên tố X có hai đồng vị, tỉ lệ số nguyên tử của đồng vị thứ nhất và thứ hai là 31 : 19. Đồng vị thứ nhất có 51 proton, 70 neutron; đồng vị thứ hai hơn 2 neutron. Nguyên tử khối trung bình của X là
= 121,76
- 122,00
- 121,24
- 122,50
> (31 · 121 + 19 · 123) : 50 = 121,76 (antimony).
? Cation `M^2+` có tổng số electron trên các phân lớp p là 12. M là
= Ca (Z = 20)
- Mg (Z = 12)
- Ar (Z = 18)
- S (Z = 16)
> `M^2+`: 1s²2s²2p⁶3s²3p⁶ có 18 electron nên Z = 20.
?ds Một mẫu chlorine tự nhiên: ³⁵Cl 75,77%; ³⁷Cl 24,23%. Xét phổ khối của phân tử `Cl2`.
+ Có ba loại phân tử với phân tử khối 70, 72, 74. > ³⁵Cl³⁵Cl, ³⁵Cl³⁷Cl, ³⁷Cl³⁷Cl.
+ Phân tử có khối lượng 70 chiếm tỉ lệ lớn nhất. > 0,7577² ≈ 57,4%.
- Phân tử có khối lượng 74 chiếm khoảng 24,23%. > 0,2423² ≈ 5,9%.
- Phân tử khối trung bình của `Cl2` là 72. > 2 · 35,48 ≈ 70,97.
?so Hai nguyên tử X và Y có tổng số proton là 30, Y nhiều hơn X 4 proton. Tính số electron lớp ngoài cùng của Y. | 7 |
> Z(Y) = 17, Z(X) = 13. Y: [Ne]3s²3p⁵ có 7 electron lớp ngoài cùng.
?so Nguyên tử X có tổng số hạt là 54, số hạt mang điện gấp 1,7 lần số hạt không mang điện. Tính số khối của X. | 37 |
> N = 54 : 2,7 = 20; 2Z = 34 nên Z = 17; A = 37.
?tl Nguyên tử khối trung bình của vanadium là 50,9975. Vanadium có hai đồng vị, trong đó ⁵⁰V chiếm 0,25% số nguyên tử. Tìm số khối của đồng vị còn lại và số neutron của mỗi đồng vị (Z = 23).
> Gọi số khối đồng vị còn lại là A: (50 · 0,25 + A · 99,75) : 100 = 50,9975.<br>99,75A = 5 099,75 − 12,5 = 5 087,25 nên A = 51.<br>⁵⁰V có 27 neutron, ⁵¹V có 28 neutron.
?tl X và Y là hai nguyên tố có phân mức năng lượng cao nhất lần lượt là 4sᵃ và 3pᵇ, biết a + b = 7 và Y không phải là khí hiếm. Tìm X, Y, viết cấu hình electron và công thức hợp chất ion tạo bởi X và Y.
> a = 1 thì b = 6, Y là Ar (khí hiếm): loại. Vậy a = 2, b = 5.<br>X: 1s²2s²2p⁶3s²3p⁶4s² (Ca); Y: 1s²2s²2p⁶3s²3p⁵ (Cl).<br>Ca nhường 2 electron, mỗi Cl nhận 1 electron nên hợp chất là `CaCl2`.
""")
