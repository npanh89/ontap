from li12 import bai
B = bai(25, "Bài tập về vật lí hạt nhân", "🧮", """
⚛️ | Dạng 1. Cấu tạo hạt nhân | Đếm hạt, bán kính, số hạt trong mẫu
🔗 | Dạng 2. Năng lượng liên kết | Độ hụt khối, độ bền vững
💥 | Dạng 3. Phản ứng hạt nhân | Cân bằng phương trình, năng lượng tỏa, thu
⏳ | Dạng 4. Phóng xạ | Số hạt còn lại, độ phóng xạ, tuổi mẫu
""", r"""
@@ I. Ôn lại công thức
@ Hoạt động 1. Ghép đại lượng với công thức
% A − Z | 1,2·10⁻¹⁵·A^(1/3) m | (Z·mₚ + N·mₙ − m)·c² | N₀·2^(−t/T) | λ·N | ln2/T
* Số neutron :: A − Z
* Bán kính hạt nhân :: 1,2·10⁻¹⁵·A^(1/3) m
* Năng lượng liên kết :: (Z·mₚ + N·mₙ − m)·c²
* Số hạt nhân còn lại :: N₀·2^(−t/T)
* Độ phóng xạ :: λ·N
* Hằng số phóng xạ :: ln2/T
@ Hoạt động 2. Ví dụ về năng lượng liên kết
Hạt nhân ⁵⁶Fe (Z = 26) có khối lượng 55,9207 amu; mₚ = 1,0073 amu, mₙ = 1,0087 amu.
: a) Số neutron N = [[30|26|56]]. ## 56-26==30
: b) Tổng khối lượng nucleon riêng rẽ: 26 · 1,0073 + 30 · 1,0087 = [[56,4508 amu|56,4308 amu|55,4508 amu]]. ## abs(26*1.0073+30*1.0087-56.4508)<1e-9
: c) Độ hụt khối Δm = [[0,5301 amu|0,0530 amu|5,301 amu]]. ## abs(56.4508-55.9207-.5301)<1e-9
: d) Năng lượng liên kết riêng = 0,5301 · 931,5 : 56 ≈ [[8,82 MeV/nucleon|19,0 MeV/nucleon|493,8 MeV/nucleon]]. ## abs(.5301*931.5/56-8.82)<.01
@ Hoạt động 3. Ví dụ về phóng xạ
Một mẫu ²²²Rn có chu kì bán rã 3,8 ngày, ban đầu có 8·10¹⁴ hạt nhân.
: a) Sau 11,4 ngày (bằng [[3|2|4]] chu kì) còn [[10¹⁴|2·10¹⁴|4·10¹⁴]] hạt nhân. ## abs(11.4/3.8-3)<1e-9
: b) Số hạt α đã phát ra trong thời gian đó là [[7·10¹⁴|10¹⁴|8·10¹⁴]].
: c) Hằng số phóng xạ λ = 0,693 : (3,8 · 86 400) ≈ [[2,11·10⁻⁶ s⁻¹|0,18 s⁻¹|2,11·10⁻³ s⁻¹]]. ## abs(.693/(3.8*86400)-2.11e-6)<1e-8
: d) Độ phóng xạ ban đầu H₀ = λN₀ ≈ [[1,69·10⁹ Bq|1,69·10⁶ Bq|3,8·10²⁰ Bq]]. ## abs(.693/(3.8*86400)*8e14-1.69e9)<1e7
@ Hoạt động 4. Cân bằng phản ứng
: a) ²³⁵U + n → ¹⁴⁴Ba + ⁸⁹Kr + x n thì x = [[3|2|4]]. ## 236-144-89==3
: b) ²H + ²H → ³He + X thì X là [[neutron|proton|electron]].
: c) ²³⁸U → α + X thì X có A = [[234|236|242]], Z = [[90|88|94]].
: d) ⁶⁰Co (Z = 27) phóng xạ β⁻ tạo thành hạt nhân có Z = [[28|26|27]], A = [[60|59|61]].
@@ II. Tự giải
@w Hoạt động 5. Năng lượng của phản ứng
Cho phản ứng ²H + ²H → ³He + n, khối lượng lần lượt: 2,0136; 2,0136; 3,0150; 1,0087 (amu). Phản ứng tỏa hay thu bao nhiêu năng lượng? (1 amu·c² = 931,5 MeV)
> Khối lượng trước: 4,0272 amu; sau: 4,0237 amu. Δm = 0,0035 amu (giảm) nên phản ứng tỏa năng lượng ΔE = 0,0035 · 931,5 ≈ 3,26 MeV.
@w Hoạt động 6. Lỗi thường gặp
Một bạn tính: "Sau 2 chu kì bán rã, chất phóng xạ hết vì mỗi chu kì mất một nửa". Chỉ ra chỗ sai và sửa lại.
> Mỗi chu kì bán rã mất một nửa số hạt nhân còn lại ở đầu chu kì đó, không phải một nửa số ban đầu. Sau chu kì thứ nhất còn 1/2, sau chu kì thứ hai còn 1/4 số ban đầu. Số hạt nhân giảm dần theo hàm số mũ.
""", r"""
# cb | Dạng cơ bản | Cơ bản | 35
? Hạt nhân $_{82}^{206}\text{Pb}$ có số neutron là
= 124. ## 206-82
- 82.
- 206.
- 288.
> N = 206 − 82 = 124.
? Bán kính hạt nhân $_{4}^{8}\text{Be}$ theo công thức R = 1,2·10⁻¹⁵·A^(1/3) m là
= 2,4·10⁻¹⁵ m. ## 1.2e-15*2
- 9,6·10⁻¹⁵ m.
- 3,2·10⁻¹⁵ m.
- 1,9·10⁻¹⁵ m.
> $\sqrt[3]8=2$.
? Hạt nhân A có năng lượng liên kết riêng 7,1 MeV/nucleon, B là 8,5 MeV/nucleon, C là 7,6 MeV/nucleon. Thứ tự bền vững giảm dần là
= B, C, A.
- A, C, B.
- B, A, C.
- C, B, A.
> Năng lượng liên kết riêng càng lớn thì càng bền vững.
? Độ hụt khối của hạt nhân là 0,5 amu. Năng lượng liên kết của nó khoảng
= 466 MeV. ## .5*931.5
- 46,6 MeV.
- 931,5 MeV.
- 1863 MeV.
> 0,5 · 931,5 = 465,75 MeV.
? Cho phản ứng $_{12}^{25}\text{Mg}+{}_1^1\text{H}\to{}_{11}^{22}\text{Na}+\text{X}$. X là
= hạt α.
- neutron.
- proton.
- deuterium.
> A = 25 + 1 − 22 = 4; Z = 12 + 1 − 11 = 2.
? Chất phóng xạ có chu kì bán rã 12 giờ. Sau 2 ngày, phần trăm số hạt nhân còn lại là
= 6,25%. ## 100/16
- 25%.
- 12,5%.
- 3,125%.
> 48 giờ = 4T, còn 1/16.
? Trong các tia α, β⁻, γ, tia gây ion hóa không khí mạnh nhất là
= tia α.
- tia β⁻.
- tia γ.
- cả ba như nhau.
> Hạt α có điện tích lớn và chuyển động chậm hơn nên ion hóa mạnh, mất năng lượng nhanh.
? Hạt nhân con trong phóng xạ α của $_{92}^{234}\text{U}$ là
= $_{90}^{230}\text{Th}$.
- $_{88}^{230}\text{Ra}$.
- $_{90}^{232}\text{Th}$.
- $_{93}^{234}\text{Np}$.
> A giảm 4, Z giảm 2.
? Phản ứng phân hạch và phản ứng tổng hợp hạt nhân giống nhau ở điểm
= đều tỏa năng lượng.
- đều cần nhiệt độ hàng trăm triệu độ.
- đều dùng hạt nhân nặng.
- đều tự xảy ra ở điều kiện thường.
> Tổng khối lượng nghỉ sau phản ứng đều giảm.
? Một mẫu có 10²⁰ hạt nhân với hằng số phóng xạ 2·10⁻⁸ s⁻¹ có độ phóng xạ
= 2·10¹² Bq. ## 2e-8*1e20
- 5·10²⁷ Bq.
- 2·10¹⁰ Bq.
- 2·10⁻¹² Bq.
> H = λN.
? Trong phản ứng hạt nhân, tổng số neutron trước và sau phản ứng
= có thể khác nhau.
- luôn bằng nhau.
- luôn tăng.
- luôn giảm.
> Ví dụ trong phóng xạ β⁻, neutron biến thành proton. Chỉ có số nucleon và điện tích được bảo toàn.
? Số nguyên tử trong 1 μg $_{53}^{131}\text{I}$ khoảng (N_A = 6,02·10²³ mol⁻¹)
= 4,6·10¹⁵. ## 1e-6/131*6.02e23
- 4,6·10²¹.
- 7,9·10¹⁹.
- 6,0·10¹⁷.
> 10⁻⁶ : 131 · 6,02·10²³ ≈ 4,6·10¹⁵.
?ds Xét hạt nhân $_{15}^{32}\text{P}$, phóng xạ β⁻, chu kì bán rã 14 ngày.
+ Hạt nhân có 17 neutron. > 32 − 15. ## 32-15==17
+ Hạt nhân con là $_{16}^{32}\text{S}$. > Z tăng 1, A không đổi.
- Sau 28 ngày, 25% số hạt nhân đã phân rã. > 75% đã phân rã, 25% còn lại.
- Hạt nhân con có 17 neutron. > 32 − 16 = 16 neutron. ## 32-16==17
?ds Cho phản ứng $_0^1\text{n}+{}_3^6\text{Li}\to{}_1^3\text{H}+\text{X}$, tỏa năng lượng 4,8 MeV.
+ X là hạt α. > A = 4, Z = 2.
+ Tổng khối lượng nghỉ sau phản ứng nhỏ hơn trước phản ứng khoảng 0,0052 amu. > 4,8 : 931,5. ## abs(4.8/931.5-.00515)<1e-4
- Năng lượng 4,8 MeV bằng 7,68·10⁻¹⁹ J. > 4,8 · 1,6·10⁻¹³ = 7,68·10⁻¹³ J. ## abs(4.8*1.6e-13-7.68e-19)<1e-20
- Đây là phản ứng phân hạch dây chuyền. > Phản ứng không sinh ra neutron mới. Nó được dùng để tạo tritium.
?ds So sánh hạt nhân $_2^4\text{He}$ (năng lượng liên kết 28,3 MeV) và $_{92}^{235}\text{U}$ (1784 MeV).
+ Năng lượng liên kết của uranium lớn hơn của heli. > 1784 so với 28,3.
- Uranium bền vững hơn vì có năng lượng liên kết lớn hơn nhiều. > Phải so sánh năng lượng liên kết riêng.
+ Năng lượng liên kết riêng của uranium khoảng 7,6 MeV/nucleon. > 1784 : 235. ## abs(1784/235-7.59)<.01
- Năng lượng liên kết riêng của heli khoảng 14 MeV/nucleon. > 28,3 : 4 ≈ 7,1. ## abs(28.3/4-14)<.5
?tl Hạt nhân $_{6}^{12}\text{C}$ có khối lượng hạt nhân 11,9967 amu, mₚ = 1,0073 amu, mₙ = 1,0087 amu. Tính năng lượng liên kết riêng.
> Δm = 6 · 1,0073 + 6 · 1,0087 − 11,9967 = 12,0960 − 11,9967 = 0,0993 amu. E_lk = 0,0993 · 931,5 ≈ 92,5 MeV. Năng lượng liên kết riêng ≈ 92,5 : 12 ≈ 7,71 MeV/nucleon.
# lt | Dạng tổng hợp | Trung bình | 45
? Đồ thị độ phóng xạ theo thời gian của một mẫu như hình. Độ phóng xạ của mẫu lúc t = 30 giờ là{{do_thi2([(XA, "", lambda x: 640*2**(-x/6))], "t (giờ)", "H (Bq)", (0, 24, 3), (0, 800, 160))}}
= 20 Bq. ## 640/2**5
- 40 Bq.
- 80 Bq.
- 10 Bq.
> Từ đồ thị, H giảm từ 640 Bq xuống 320 Bq sau 6 giờ nên T = 6 giờ. 30 giờ = 5T: 640 : 32 = 20 Bq.
? Trong chuỗi phân rã từ $_{92}^{235}\text{U}$ đến $_{82}^{207}\text{Pb}$, số hạt α và β⁻ phát ra là
= 7 và 4. ## (235-207)/4
- 7 và 10.
- 4 và 7.
- 8 và 6.
> 4x = 28, x = 7; 92 − 14 + y = 82, y = 4.
? Năng lượng cần thiết để tách một neutron khỏi $_{6}^{13}\text{C}$ (E_lk = 97,1 MeV) thành $_{6}^{12}\text{C}$ (E_lk = 92,2 MeV) là
= 4,9 MeV. ## 97.1-92.2
- 7,5 MeV.
- 7,7 MeV.
- 189,3 MeV.
> Hiệu hai năng lượng liên kết.
? Cho phản ứng $_1^2\text{H}+{}_1^2\text{H}\to{}_2^3\text{He}+{}_0^1\text{n}$ tỏa 3,25 MeV. Biết năng lượng liên kết của ²H là 2,22 MeV. Năng lượng liên kết của ³He là
= 7,69 MeV. ## 3.25+4.44
- 5,47 MeV.
- 1,19 MeV.
- 4,44 MeV.
> ΔE = E_lk(He) − 2E_lk(H) nên E_lk(He) = 3,25 + 4,44 = 7,69 MeV.
? Một mẫu chất phóng xạ X sau 10 ngày còn 50 g, sau 20 ngày còn 12,5 g. Khối lượng ban đầu của X là
= 200 g. ## 50*4
- 100 g.
- 150 g.
- 400 g.
> Trong 10 ngày, khối lượng giảm 4 lần nên T = 5 ngày. Ban đầu: 50 · 4 = 200 g.
? Chất phóng xạ A có chu kì bán rã gấp đôi chất B. Hai mẫu có cùng độ phóng xạ thì số hạt nhân của A so với B
= gấp 2 lần.
- bằng một nửa.
- bằng nhau.
- gấp 4 lần.
> N = HT/ln2, N tỉ lệ với T khi H như nhau.
? Hạt nhân $_{84}^{210}\text{Po}$ đứng yên phóng xạ α. So với động năng của hạt nhân con Pb (khối lượng khoảng 206 amu), động năng của hạt α
= lớn hơn khoảng 51,5 lần. ## 206/4
- bằng nhau.
- nhỏ hơn khoảng 51,5 lần.
- lớn hơn khoảng 2 lần.
> Động lượng hai hạt bằng nhau về độ lớn, động năng $K=\dfrac{p^2}{2m}$ tỉ lệ nghịch với khối lượng: 206 : 4 = 51,5.
? Dùng 1 g hỗn hợp ²H và ³H (mỗi phản ứng dùng 5 amu, tỏa 17,6 MeV) phản ứng hết, năng lượng tỏa ra khoảng
= 3,4·10¹¹ J. ## 6.02e23/5*17.6*1.6e-13
- 1,7·10¹² J.
- 3,4·10⁸ J.
- 8,2·10¹⁰ J.
> Số phản ứng: 6,02·10²³ : 5 = 1,204·10²³; nhân với 17,6 · 1,6·10⁻¹³ J ≈ 3,4·10¹¹ J, gấp khoảng 4 lần 1 g ²³⁵U phân hạch.
? Một mẫu đá chứa ⁴⁰K và ⁴⁰Ar. Giả sử toàn bộ ⁴⁰Ar sinh ra từ ⁴⁰K, cứ 100 hạt ⁴⁰K phân rã thì có 11 hạt ⁴⁰Ar. Số hạt ⁴⁰K đã phân rã khi có 5,5·10¹⁵ hạt ⁴⁰Ar là
= 5·10¹⁶. ## 5.5e15/.11
- 5,5·10¹⁵.
- 6·10¹⁴.
- 5·10¹⁷.
> 5,5·10¹⁵ : 0,11 = 5·10¹⁶.
?ds Một mẫu ⁶⁰Co (T = 5,27 năm) có khối lượng 1 mg, N_A = 6,02·10²³ mol⁻¹, 1 năm = 3,156·10⁷ s.
+ Số hạt nhân khoảng 10¹⁹. > 10⁻³/60 · 6,02·10²³. ## abs(1e-3/60*6.02e23-1e19)<1e17
+ Độ phóng xạ khoảng 4,2·10¹⁰ Bq. > λ = 0,693 : 1,663·10⁸ ≈ 4,17·10⁻⁹ s⁻¹. ## abs(.693/(5.27*3.156e7)*1.003e19-4.18e10)<2e8
- Sau 10,54 năm, khối lượng ⁶⁰Co còn 0,5 mg. > 2 chu kì bán rã, còn 0,25 mg. ## 1/4==.5
- Hạt nhân con (phóng xạ β⁻) là ⁶⁰Fe. > Là ⁶⁰Ni (Z = 28).
?ds Phản ứng $_2^4\text{He}+{}_7^{14}\text{N}\to{}_1^1\text{H}+{}_8^{17}\text{O}$. Cho khối lượng: 4,0015; 13,9992; 1,0073; 16,9947 (amu).
+ Tổng khối lượng trước phản ứng là 18,0007 amu. > 4,0015 + 13,9992. ## abs(4.0015+13.9992-18.0007)<1e-9
+ Phản ứng thu năng lượng. > Tổng khối lượng sau 18,0020 amu lớn hơn trước. ## 1.0073+16.9947>18.0007
- Năng lượng thu vào khoảng 12 MeV. > 0,0013 · 931,5 ≈ 1,21 MeV. ## .0013*931.5>10
- Phản ứng tự xảy ra được khi hạt α có động năng bằng 0. > Hạt α phải có động năng đủ lớn để bù năng lượng thu vào và thắng lực đẩy tĩnh điện.
?ds Từ một mẫu chất phóng xạ, người ta đo số hạt β⁻ phát ra: trong 1 phút đầu là 360 hạt; sau 2 giờ kể từ lúc bắt đầu, trong 1 phút có 90 hạt. Coi 1 phút rất nhỏ so với T.
+ Chu kì bán rã là 1 giờ. > 90/360 = 1/4 nên 2 giờ = 2T.
+ Độ phóng xạ ban đầu khoảng 6 Bq (nếu đếm được mọi hạt). > 360 : 60. ## 360/60==6
- Sau 3 giờ, trong 1 phút có khoảng 60 hạt. > Khoảng 45 hạt. ## 360/8==60
+ Số hạt nhân ban đầu khoảng 31 000. > N = HT/ln2 = 6 · 3600 : 0,693. ## abs(6*3600/.693-31169)<10
?so Một mẫu phóng xạ ban đầu có 4,8·10²⁰ hạt nhân, chu kì bán rã 2 giờ. Sau 6 giờ, số hạt nhân đã phân rã bằng x·10²⁰. Tìm x. | 4.8*7/8 |
> Đã phân rã 7/8: 4,8 · 7/8 = 4,2.
?so Hạt nhân $_{20}^{40}\text{Ca}$ có khối lượng 39,9515 amu, mₚ = 1,0073 amu, mₙ = 1,0087 amu, 1 amu·c² = 931,5 MeV. Năng lượng liên kết riêng bằng bao nhiêu MeV/nucleon (làm tròn đến hàng phần trăm)? | round((20*2.016-39.9515)*931.5/40,2) | MeV/nucleon
> Δm = 20 · 2,0160 − 39,9515 = 0,3685 amu; E_lk = 343,26 MeV; chia 40 được 8,58 MeV/nucleon.
?so Trong phản ứng $_0^1\text{n}+{}_{92}^{235}\text{U}\to{}_{42}^{95}\text{Mo}+{}_{57}^{139}\text{La}+2\,{}_0^1\text{n}+y\,{}_{-1}^{0}\text{e}$, y bằng bao nhiêu? | 42+57-92 |
> Bảo toàn điện tích: 92 = 42 + 57 − y nên y = 7.
?so Ban đầu có 100 g ²²⁶Ra (T = 1600 năm). Sau 800 năm khối lượng ²²⁶Ra còn lại bằng bao nhiêu gam (làm tròn đến hàng phần mười)? | round(100/2**.5,1) | g
> m = 100 · 2^(−0,5) ≈ 70,7 g.
?tl Mẫu gỗ cổ có độ phóng xạ ¹⁴C là 6,0 phân rã/phút cho mỗi gam carbon. Gỗ mới là 15,3 phân rã/phút cho mỗi gam. T = 5730 năm. Tính tuổi mẫu gỗ.
> 15,3/6,0 = 2,55 = 2^(t/T) nên t = T·log₂2,55 ≈ 5730 · 1,35 ≈ 7740 năm.
# vd | Dạng nâng cao | Nâng cao | 40
? Ban đầu có mẫu X nguyên chất (T), biến thành Y bền. Ở thời điểm t₁ tỉ số N_Y/N_X = 1, ở thời điểm t₂ tỉ số là 7. Khi đó t₂ bằng
= 3t₁.
- 7t₁.
- 2t₁.
- 4t₁.
> Ở t₁ còn 1/2 nên t₁ = T. Ở t₂ còn 1/8 nên t₂ = 3T.
? Hạt nhân mẹ X đứng yên phân rã α: X → Y + α, năng lượng tỏa ra là Q (toàn bộ là động năng), m_Y = 222 amu, m_α = 4 amu. Động năng của hạt α là
= $\dfrac{222}{226}Q$.
- $\dfrac{4}{226}Q$.
- $\dfrac{Q}{2}$.
- $\dfrac{4}{222}Q$.
> $K_\alpha=\dfrac{m_Y}{m_Y+m_\alpha}Q$.
? Ngày nay trong quặng uranium tự nhiên, tỉ lệ số hạt ²³⁵U/²³⁸U là 0,0072. Chu kì bán rã: ²³⁵U 7,04·10⁸ năm, ²³⁸U 4,47·10⁹ năm. Cách đây 2 tỉ năm, tỉ lệ này khoảng
= 0,038. ## .0072*2**(2e9/7.04e8-2e9/4.47e9)
- 0,0072.
- 0,052.
- 0,0014.
> Nhân với $2^{2/0,704}:2^{2/4,47}\approx7,16:1,36\approx5,25$, được 0,0072 · 5,25 ≈ 0,038. Tỉ lệ này đủ cao để từng có lò phản ứng tự nhiên ở Oklo (Gabon).
? Một phản ứng dây chuyền có k = 1,5. Từ 1 phân hạch ban đầu, số phân hạch ở thế hệ thứ 20 khoảng
= 3 300. ## 1.5**20
- 30.
- 1 048 576.
- 300.
> 1,5²⁰ ≈ 3325.
?ds Bắn proton động năng 5,45 MeV vào $_4^9\text{Be}$ đứng yên: $\text{p}+{}_4^9\text{Be}\to\alpha+{}_3^6\text{Li}$. Hạt α có động năng 4,0 MeV, bay theo phương vuông góc với phương của proton. Lấy khối lượng các hạt (amu) bằng số khối.
+ Động năng của hạt Li khoảng 3,575 MeV. > Động lượng: p_Li² = p_p² + p_α²; 2·6·K = 2·1·5,45 + 2·4·4 nên K = (5,45 + 16) : 6. ## abs((5.45+16)/6-3.575)<1e-6
+ Phản ứng tỏa năng lượng khoảng 2,125 MeV. > 4 + 3,575 − 5,45. ## abs(4+3.575-5.45-2.125)<1e-6
- Tổng động năng các hạt sau phản ứng bằng động năng của proton. > Lớn hơn 2,125 MeV.
- Động lượng của hệ không bảo toàn vì có năng lượng tỏa ra. > Động lượng luôn được bảo toàn trong phản ứng hạt nhân.
?ds Một bệnh viện mua nguồn ⁹⁹Mo (T = 66 giờ) để tạo ⁹⁹ᵐTc (T = 6 giờ).
+ Sau 132 giờ, độ phóng xạ của ⁹⁹Mo còn 25%. > 2 chu kì bán rã.
+ ⁹⁹Mo (Z = 42) phóng xạ β⁻ tạo thành Tc (Z = 43). > Z tăng 1.
- ⁹⁹ᵐTc phát tia γ biến thành nguyên tố khác. > Phát tia γ không làm đổi Z, A.
- Nên vận chuyển trực tiếp ⁹⁹ᵐTc từ nước ngoài bằng tàu biển trong vài tuần. > Sau vài tuần ⁹⁹ᵐTc gần như phân rã hết, vì vậy mới vận chuyển ⁹⁹Mo.
?so Hai chất phóng xạ X (T₁ = 2 ngày) và Y (T₂ = 4 ngày). Ban đầu số hạt nhân X gấp 4 lần Y. Sau bao nhiêu ngày số hạt nhân hai chất bằng nhau? | 8 | ngày
> 4 · 2^(−t/2) = 2^(−t/4) nên 2 − t/2 = −t/4, t = 8 ngày.
?so Lò phản ứng nghiên cứu công suất 500 kW dùng ²³⁵U, mỗi phân hạch tỏa 3,2·10⁻¹¹ J. Khối lượng ²³⁵U phân hạch trong 100 ngày bằng bao nhiêu gam (làm tròn đến hàng phần mười)? N_A = 6,02·10²³ mol⁻¹. | round(5e5*8.64e6/3.2e-11/6.02e23*235,1) | g
> E = 5·10⁵ · 8,64·10⁶ = 4,32·10¹² J; số phân hạch 1,35·10²³; m = 1,35·10²³ : 6,02·10²³ · 235 ≈ 52,7 g.
?so Tiêm vào máu một bệnh nhân 10 cm³ dung dịch ²⁴Na (T = 15 giờ) có tổng độ phóng xạ 48 kBq. Sau 7,5 giờ, 5 cm³ máu có độ phóng xạ 34 Bq. Thể tích máu bằng bao nhiêu lít (làm tròn đến hàng phần mười)? | round(48000/2**.5/34*5/1000,1) | lít
> Sau 7,5 giờ tổng độ phóng xạ: 48 000 : √2 ≈ 33 941 Bq. V = 33 941 : 34 · 5 ≈ 4991 cm³ ≈ 5 lít (làm tròn đến hàng phần mười là 5,0).
?so Phản ứng $_1^1\text{p}+{}_3^7\text{Li}\to2\alpha$ tỏa 17,4 MeV. Proton có động năng 1,6 MeV, hai hạt α có cùng động năng. Động năng mỗi hạt α bằng bao nhiêu MeV? | (17.4+1.6)/2 | MeV
> K = (17,4 + 1,6) : 2 = 9,5 MeV.
?tl Một mẫu đá chứa 2,0 mg ²³⁸U và 0,5 mg ²⁰⁶Pb. Giả sử ban đầu không có chì và mọi hạt ²³⁸U phân rã đều thành ²⁰⁶Pb. T = 4,47·10⁹ năm. Tính tuổi của đá.
> Tỉ số số hạt: N_Pb/N_U = (0,5/206) : (2,0/238) ≈ 2,427·10⁻³ : 8,403·10⁻³ ≈ 0,289. N₀/N = 1,289 = 2^(t/T). t = T·log₂1,289 ≈ 4,47·10⁹ · 0,366 ≈ 1,64·10⁹ năm.
?tl Tính năng lượng tỏa ra khi tổng hợp 1 g heli từ phản ứng $_1^2\text{H}+{}_1^3\text{H}\to{}_2^4\text{He}+{}_0^1\text{n}$ (17,6 MeV mỗi phản ứng) và so sánh với năng lượng khi đốt 1 tấn than (2,7·10¹⁰ J).
> Số hạt heli: 1/4 · 6,02·10²³ = 1,505·10²³. E = 1,505·10²³ · 17,6 · 1,6·10⁻¹³ ≈ 4,24·10¹¹ J. So với 1 tấn than: 4,24·10¹¹ : 2,7·10¹⁰ ≈ 15,7. Vậy tương đương đốt khoảng 16 tấn than.
""")
