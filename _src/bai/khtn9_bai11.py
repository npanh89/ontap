from k9 import bai
DT = 'do_thi([(DO,"R₁",[(0,0),(6,.6)]),(XA,"R₂",[(0,0),(6,.3)])],"U (V)","I (A)",6,6,kx=1,ky=.1)'
B = bai(11, "Điện trở. Định luật Ohm", "🔌", """
🚧 | Điện trở | Mức độ cản trở dòng điện của vật dẫn
📈 | Định luật Ohm | I = U/R
📏 | Điện trở của dây dẫn | R = ρℓ/S
🧮 | Bài tập | Đọc đồ thị, tính U, I, R
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Điện trở
Giữ nguyên nguồn điện, lần lượt mắc các vật dẫn khác nhau vào mạch.
: a) Vật dẫn nào làm số chỉ ampe kế nhỏ hơn thì cản trở dòng điện [[nhiều hơn|ít hơn]].
: b) Điện trở đặc trưng cho tác dụng [[cản trở dòng điện|tạo ra dòng điện|tích trữ điện]] của vật dẫn, kí hiệu R, đơn vị là [[ôm (Ω)|vôn (V)|ampe (A)]].
: c) 1 kΩ = [[1 000 Ω|100 Ω|0,001 Ω]]; 2 MΩ = [[2 000 000 Ω|2 000 Ω|0,002 Ω]].
@ Hoạt động 2. Sự phụ thuộc của I vào U
Đồ thị của hai vật dẫn.{{%s}}
: a) Đồ thị I theo U của vật dẫn kim loại (nhiệt độ không đổi) là [[đường thẳng đi qua gốc tọa độ|đường cong|đường nằm ngang]].
: b) Khi U tăng 2 lần thì I [[tăng 2 lần|giảm 2 lần|không đổi]].
: c) Ở U = 6 V: cường độ qua R₁ là [[0,6 A|0,3 A|6 A]], qua R₂ là [[0,3 A|0,6 A|0,5 A]].
: d) R₁ = [[10 Ω|0,1 Ω|3,6 Ω]], R₂ = [[20 Ω|10 Ω|1,8 Ω]]. Đồ thị dốc hơn ứng với điện trở [[nhỏ hơn|lớn hơn]].
! định luật Ohm: cường độ dòng điện chạy qua một đoạn dây dẫn tỉ lệ thuận với hiệu điện thế giữa hai đầu đoạn dây và tỉ lệ nghịch với điện trở của nó: $I = \dfrac{U}{R}$.
@ Hoạt động 3. Điện trở của đoạn dây dẫn
Công thức $R = \rho\dfrac{\ell}{S}$.
%% Điện trở tăng 2 lần | Điện trở giảm 2 lần | Điện trở không đổi
* Tăng chiều dài dây lên 2 lần :: Điện trở tăng 2 lần
* Tăng tiết diện dây lên 2 lần :: Điện trở giảm 2 lần
* Tăng cả chiều dài và tiết diện lên 2 lần :: Điện trở không đổi
! ρ là điện trở suất (Ω·m), đặc trưng cho vật liệu. Bạc, đồng, nhôm có điện trở suất nhỏ nên dẫn điện tốt.
@@ II. Luyện tập
@ Bài 1. Tính nhanh theo định luật Ohm
: a) R = 15 Ω, U = 6 V thì I = [[0,4 A|2,5 A|90 A]].
: b) R = 24 Ω, I = 0,5 A thì U = [[12 V|48 V|24,5 V]].
: c) U = 9 V, I = 0,3 A thì R = [[30 Ω|2,7 Ω|0,03 Ω]].
@ Bài 2. Dây đồng
Dây đồng dài 100 m, tiết diện 1 mm² = 10⁻⁶ m², ρ = 1,7·10⁻⁸ Ω·m.
: a) Điện trở của dây là [[1,7 Ω|17 Ω|0,17 Ω]].
: b) Nếu dùng dây dài 200 m cùng loại, cùng tiết diện thì R = [[3,4 Ω|0,85 Ω|1,7 Ω]].
@w Bài 3. Thí nghiệm
Nêu dụng cụ và các bước đo điện trở của một vật dẫn bằng ampe kế và vôn kế.
> Dụng cụ: nguồn điện thay đổi được, vật dẫn, ampe kế, vôn kế, công tắc, dây nối.<br>Mắc ampe kế nối tiếp, vôn kế song song với vật dẫn. Thay đổi U, đọc I tương ứng (ít nhất 4 lần), tính R = U : I mỗi lần, lấy giá trị trung bình.
@@ III. Vận dụng
@w Bài 4. Biến trở
Nút vặn độ sáng của đèn bàn là một biến trở con chạy. Giải thích vì sao vặn nút thì đèn sáng lên hoặc tối đi.
> Khi vặn, con chạy làm thay đổi chiều dài phần dây có dòng điện đi qua nên điện trở biến trở thay đổi. Điện trở tăng thì cường độ dòng điện giảm, đèn tối; điện trở giảm thì cường độ tăng, đèn sáng hơn.
""" .replace("%%", "%") .replace("{{%s}}", "{{" + DT + "}}"), r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Điện trở của vật dẫn đặc trưng cho
= mức độ cản trở dòng điện của vật dẫn
- khả năng tạo ra dòng điện của vật dẫn
- độ mạnh yếu của dòng điện
- khả năng tích điện của vật dẫn
> Cùng U, R càng lớn thì I càng nhỏ.
? Đơn vị của điện trở là
= ôm (Ω)
- vôn (V)
- ampe (A)
- oát (W)
> 1 Ω = 1 V : 1 A.
? Biểu thức của định luật Ohm là
= $I = \dfrac{U}{R}$
- $I = U \cdot R$
- $I = \dfrac{R}{U}$
- $U = \dfrac{I}{R}$
> I tỉ lệ thuận với U, tỉ lệ nghịch với R.
? Khi hiệu điện thế giữa hai đầu dây dẫn tăng 3 lần thì cường độ dòng điện
= tăng 3 lần
- giảm 3 lần
- tăng 9 lần
- không đổi
> Điện trở không đổi.
? Đồ thị biểu diễn sự phụ thuộc của I vào U của dây dẫn kim loại ở nhiệt độ không đổi là
= đường thẳng đi qua gốc tọa độ
- đường cong khép kín
- đường thẳng song song trục U
- đường tròn
> I tỉ lệ thuận với U.
? Một dây dẫn có điện trở 20 Ω, hiệu điện thế hai đầu 10 V. Cường độ dòng điện là
= 0,5 A
- 2 A
- 200 A
- 30 A
> 10 : 20.
? Dòng điện 0,2 A chạy qua điện trở 45 Ω. Hiệu điện thế hai đầu điện trở là
= 9 V
- 225 V
- 45,2 V
- 0,9 V
> 0,2 · 45.
? Đặt 12 V vào hai đầu vật dẫn, dòng điện là 0,4 A. Điện trở là
= 30 Ω
- 4,8 Ω
- 12,4 Ω
- 0,03 Ω
> 12 : 0,4.
? Điện trở của đoạn dây dẫn <b>không</b> phụ thuộc vào
= màu sắc vỏ dây
- chiều dài dây
- tiết diện dây
- vật liệu làm dây
> R = ρℓ : S.
? Công thức tính điện trở của đoạn dây dẫn là
= $R = \rho \dfrac{\ell}{S}$
- $R = \rho \dfrac{S}{\ell}$
- $R = \dfrac{\ell S}{\rho}$
- $R = \rho \ell S$
> ρ (Ω·m), ℓ (m), S (m²).
? Chiều dài dây tăng 4 lần, các yếu tố khác không đổi thì điện trở
= tăng 4 lần
- giảm 4 lần
- tăng 2 lần
- không đổi
> R tỉ lệ thuận với ℓ.
? Hai dây đồng cùng chiều dài, dây 1 có tiết diện gấp 3 dây 2. So sánh điện trở:
= R₁ = R₂ : 3
- R₁ = 3R₂
- R₁ = R₂
- R₁ = 9R₂
> R tỉ lệ nghịch với S.
? Vật liệu nào dẫn điện tốt nhất?
= Bạc (ρ = 1,6·10⁻⁸ Ω·m)
- Đồng (ρ = 1,7·10⁻⁸ Ω·m)
- Nhôm (ρ = 2,8·10⁻⁸ Ω·m)
- Sắt (ρ = 12·10⁻⁸ Ω·m)
> Điện trở suất nhỏ nhất.
? 0,5 kΩ bằng
= 500 Ω
- 50 Ω
- 5 000 Ω
- 0,0005 Ω
> 0,5 · 1 000.
? Trong sơ đồ, vôn kế V đo{{mach_dt("nt","R",von=True)}}
= hiệu điện thế giữa hai đầu R
- cường độ dòng điện qua R
- điện trở của R
- công suất của nguồn
> Vôn kế mắc song song với R; ampe kế A mắc nối tiếp.
?ds Xét đồ thị I theo U của hai điện trở.{{%s}}
+ Khi U = 3 V, cường độ qua R₁ là 0,3 A. > Đọc trên đồ thị.
- R₁ lớn hơn R₂. > R₁ = 10 Ω, R₂ = 20 Ω.
+ Cường độ qua mỗi điện trở tỉ lệ thuận với U. > Đường thẳng qua gốc.
+ Để I qua R₂ bằng 0,6 A cần U = 12 V. > 0,6 · 20.
?ds Xét điện trở của dây dẫn.
+ Dây càng dài điện trở càng lớn. > R tỉ lệ thuận với chiều dài.
- Dây càng to điện trở càng lớn. > R tỉ lệ nghịch với tiết diện.
+ Dây nikrom có điện trở lớn hơn dây đồng cùng kích thước. > Điện trở suất lớn hơn nhiều.
- Điện trở của dây phụ thuộc vào U đặt vào hai đầu dây. > R là đặc trưng của dây, không phụ thuộc U.
?ds Đặt hiệu điện thế 6 V vào hai đầu điện trở R thì I = 0,25 A.
+ R = 24 Ω. > 6 : 0,25.
+ Khi U = 12 V thì I = 0,5 A. > I tăng 2 lần.
- Khi U = 3 V thì R = 12 Ω. > R không đổi, vẫn 24 Ω.
+ Để I = 0,1 A cần U = 2,4 V. > 0,1 · 24.
?tl Phát biểu định luật Ohm, viết công thức, nêu tên và đơn vị các đại lượng.
> Cường độ dòng điện chạy qua một đoạn dây dẫn tỉ lệ thuận với hiệu điện thế giữa hai đầu đoạn dây và tỉ lệ nghịch với điện trở của nó. $I = \dfrac{U}{R}$: I (A), U (V), R (Ω).
?tl Vì sao dây tải điện thường làm bằng đồng hoặc nhôm mà không làm bằng sắt hay bạc?
> Đồng, nhôm có điện trở suất nhỏ nên điện trở dây nhỏ, ít hao phí; giá vừa phải; nhôm nhẹ, hợp đường dây trên cao. Sắt có điện trở suất lớn và dễ gỉ; bạc dẫn điện tốt nhất nhưng rất đắt.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Khi U = 8 V, I = 0,2 A. Nếu I = 0,5 A thì U bằng
= 20 V
- 3,2 V
- 8,3 V
- 12 V
> R = 40 Ω; 0,5 · 40.
? Tăng hiệu điện thế thêm 3 V thì cường độ qua điện trở tăng từ 0,3 A lên 0,45 A. Hiệu điện thế ban đầu là
= 6 V
- 9 V
- 3 V
- 1,5 V
> R = 3 : 0,15 = 20 Ω; U = 0,3 · 20.
? Dây nhôm dài 200 m, tiết diện 2 mm², ρ = 2,8·10⁻⁸ Ω·m. Điện trở là
= 2,8 Ω
- 28 Ω
- 0,28 Ω
- 5,6 Ω
> 2,8·10⁻⁸ · 200 : (2·10⁻⁶).
? Dây nikrom (ρ = 1,1·10⁻⁶ Ω·m) tiết diện 0,1 mm² cần có điện trở 22 Ω thì chiều dài là
= 2 m
- 0,2 m
- 20 m
- 22 m
> ℓ = R·S : ρ = 22 · 10⁻⁷ : (1,1·10⁻⁶).
? Hai dây cùng vật liệu, dây 1 dài gấp đôi và có tiết diện gấp đôi dây 2. So sánh điện trở:
= R₁ = R₂
- R₁ = 2R₂
- R₁ = 4R₂
- R₁ = R₂ : 4
> ℓ : S không đổi.
? Gập đôi một dây dẫn có điện trở 8 Ω rồi chập làm một dây. Điện trở dây mới là
= 2 Ω
- 4 Ω
- 16 Ω
- 8 Ω
> Chiều dài giảm 2 lần, tiết diện tăng 2 lần nên R giảm 4 lần.
? Đường kính dây tăng gấp đôi, chiều dài không đổi thì điện trở
= giảm 4 lần
- giảm 2 lần
- tăng 2 lần
- tăng 4 lần
> Tiết diện tỉ lệ với bình phương đường kính.
? Người ta tránh để tay ướt chạm vào ổ điện vì
= điện trở của da ướt giảm mạnh nên dòng điện qua người lớn
- nước làm tăng hiệu điện thế của ổ điện
- điện trở của da ướt tăng mạnh gây nóng
- nước làm dòng điện đổi chiều
> Da khô có điện trở hàng chục kΩ, da ướt chỉ khoảng 1 kΩ.
? Một biến trở có ghi 50 Ω – 2 A. Hiệu điện thế lớn nhất được đặt vào hai đầu biến trở (toàn bộ dây) là
= 100 V
- 25 V
- 52 V
- 48 V
> 50 · 2.
? Bảng kết quả đo một điện trở: U = 2, 4, 6, 8 V; I = 0,10; 0,20; 0,31; 0,40 A. Giá trị điện trở gần đúng nhất là
= 20 Ω
- 2 Ω
- 0,05 Ω
- 40 Ω
> U : I ≈ 20.
? Cùng hiệu điện thế, dòng điện qua R₁ gấp 4 lần dòng điện qua R₂ thì
= R₂ = 4R₁
- R₁ = 4R₂
- R₁ = R₂
- R₁ = 16R₂
> I tỉ lệ nghịch với R.
? Bóng đèn dây tóc có điện trở khi sáng lớn hơn nhiều so với khi nguội vì
= điện trở suất của kim loại tăng theo nhiệt độ
- dây tóc dài ra gấp nhiều lần
- dây tóc dày lên
- hiệu điện thế làm dây tóc mất electron
> Với vonfram, điện trở có thể tăng hơn 10 lần.
?ds Dây đồng (ρ = 1,7·10⁻⁸ Ω·m) dài 50 m, tiết diện 0,5 mm².
+ Điện trở của dây là 1,7 Ω. > 1,7·10⁻⁸ · 50 : (0,5·10⁻⁶).
+ Khi có dòng 2 A, hiệu điện thế hai đầu dây là 3,4 V. > 2 · 1,7.
- Cắt dây làm đôi, mỗi nửa có điện trở 3,4 Ω. > 0,85 Ω.
+ Thay bằng dây đồng cùng chiều dài, tiết diện 1 mm² thì R = 0,85 Ω. > S gấp đôi, R giảm một nửa.
?ds Đèn bàn có biến trở mắc nối tiếp với bóng.
+ Tăng điện trở biến trở thì đèn tối đi. > I giảm.
- Di chuyển con chạy làm thay đổi vật liệu dây. > Thay đổi chiều dài dây có dòng điện chạy qua.
+ Biến trở là điện trở thay đổi được trị số. > Định nghĩa.
- Khi biến trở bằng 0, đèn không sáng. > Đèn sáng nhất.
?so Điện trở R = 150 Ω mắc vào hiệu điện thế 9 V. Tính cường độ dòng điện theo mA. | 60 | mA
> 9 : 150 = 0,06 A = 60 mA.
?so Dây constantan (ρ = 0,5·10⁻⁶ Ω·m) dài 4 m, tiết diện 0,2 mm². Tính điện trở. | 10 | Ω
> 0,5·10⁻⁶ · 4 : (0,2·10⁻⁶) = 10.
?so Cuộn dây đồng có điện trở 3,4 Ω, ρ = 1,7·10⁻⁸ Ω·m, tiết diện 1 mm². Tính chiều dài. | 200 | m
> 3,4 · 10⁻⁶ : (1,7·10⁻⁸) = 200.
?so Khi U giảm 4 V thì I qua điện trở giảm 0,1 A. Tính điện trở. | 40 | Ω
> 4 : 0,1 = 40.
?tl Một học sinh đo được bảng số liệu sau. Vẽ đồ thị (mô tả), tính điện trở và dự đoán I khi U = 10 V.{{bang("U (V) | 1,5 | 3,0 | 4,5 | 6,0;;I (A) | 0,10 | 0,20 | 0,30 | 0,40")}}
> Đồ thị là đường thẳng qua gốc tọa độ. R = 1,5 : 0,10 = 15 Ω (các cặp khác cho cùng kết quả). Khi U = 10 V: I = 10 : 15 ≈ 0,67 A.
?tl Đường dây điện từ cột vào nhà dài 40 m gồm hai dây đồng, mỗi dây tiết diện 2 mm², ρ = 1,7·10⁻⁸ Ω·m. a) Tính điện trở cả đường dây. b) Khi dòng điện là 10 A, hiệu điện thế giảm trên dây là bao nhiêu?
> a) Tổng chiều dài 80 m: R = 1,7·10⁻⁸ · 80 : (2·10⁻⁶) = 0,68 Ω.<br>b) U = 10 · 0,68 = 6,8 V.
# nc | Bài tập vận dụng | Nâng cao | 35
? Hai dây đồng có cùng tiết diện. Dây 1 dài 20 m, điện trở 0,4 Ω. Dây 2 dài 50 m có điện trở
= 1 Ω
- 0,16 Ω
- 0,8 Ω
- 2,5 Ω
> Điện trở tỉ lệ thuận với chiều dài: 0,4 · 50 : 20.
? Dây A và dây B cùng làm bằng nhôm. Dây A dài gấp 2 lần và có tiết diện gấp 4 lần dây B. Điện trở dây A so với dây B
= bằng một nửa
- gấp 2 lần
- gấp 8 lần
- bằng nhau
> Dài gấp 2 làm R tăng 2 lần, tiết diện gấp 4 làm R giảm 4 lần.
? Cảm biến lực căng (dán trên cầu) là dây kim loại mảnh. Khi cầu võng, dây bị kéo dãn thì
= điện trở tăng, dòng điện giảm
- điện trở giảm, dòng điện tăng
- điện trở không đổi
- dây ngừng dẫn điện ngay
> Dài hơn và mảnh hơn.
? Cuộn dây đồng dài 100 m, tiết diện 1 mm², ρ = 1,7·10⁻⁸ Ω·m. Điện trở của cuộn dây là
= 1,7 Ω
- 17 Ω
- 0,17 Ω
- 170 Ω
> 1,7·10⁻⁸ · 100 : 10⁻⁶ = 1,7.
?ds Một đèn sợi đốt: ở 1 V dòng điện 0,20 A; ở 6 V dòng điện 0,50 A.
+ Điện trở khi U = 1 V là 5 Ω. > 1 : 0,2.
+ Điện trở khi U = 6 V là 12 Ω. > 6 : 0,5.
- Đồ thị I theo U của đèn là đường thẳng qua gốc. > U : I thay đổi nên đồ thị cong.
+ Nguyên nhân là dây tóc nóng lên. > Điện trở tăng theo nhiệt độ.
?so Dây cáp ngầm đồng chất dài 10 km, điện trở 4 Ω bị chập tại một điểm. Đo từ một đầu đến điểm chập, điện trở đoạn dây là 1,4 Ω. Điểm chập cách đầu đo bao nhiêu km? | 3.5 | km
> 10 · 1,4 : 4 = 3,5.
?tl Thiết kế một bếp điện cần điện trở 44 Ω bằng dây nikrom (ρ = 1,1·10⁻⁶ Ω·m) đường kính 0,4 mm quấn trên lõi sứ đường kính 2 cm. Tính chiều dài dây và số vòng quấn (lấy π = 3,14).
> S = 3,14 · (0,2·10⁻³)² = 1,256·10⁻⁷ m². ℓ = 44 · 1,256·10⁻⁷ : (1,1·10⁻⁶) ≈ 5,02 m.<br>Chu vi lõi: 3,14 · 0,02 = 0,0628 m. Số vòng: 5,02 : 0,0628 ≈ 80 vòng.
?tl Có ba dây cùng vật liệu: dây 1 dài ℓ, tiết diện S, điện trở 6 Ω; dây 2 dài 2ℓ, tiết diện S; dây 3 dài ℓ, tiết diện 3S. Tính điện trở dây 2, dây 3 và cho biết mắc dây nào vào cùng một nguồn thì cường độ dòng điện lớn nhất.
> R₂ = 2 · 6 = 12 Ω; R₃ = 6 : 3 = 2 Ω. Dây 3 có điện trở nhỏ nhất nên cường độ dòng điện lớn nhất.
""".replace("{{%s}}", "{{" + DT + "}}"))
