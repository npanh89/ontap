from ly11 import bai
B = bai(24, "Nguồn điện", "🔋", """
🔋 | Nguồn điện | Duy trì hiệu điện thế giữa hai cực
⚙️ | Suất điện động | ℰ = A/q, công của lực lạ
🧱 | Điện trở trong | Làm giảm hiệu điện thế hai cực khi có dòng điện
🔌 | Hiệu điện thế hai cực | U = ℰ − Ir
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Điều kiện duy trì dòng điện
: a) Nối hai vật dẫn có điện thế khác nhau bằng dây kim loại, dòng điện chỉ tồn tại trong thời gian rất ngắn vì điện thế hai vật nhanh chóng trở nên [[bằng nhau|khác nhau nhiều hơn|bằng vô cùng]].
: b) Để duy trì dòng điện phải duy trì [[hiệu điện thế|nhiệt độ|khối lượng]] giữa hai đầu vật dẫn. Thiết bị làm việc này là [[nguồn điện|ampe kế|điện trở]].
: c) Bên trong nguồn điện có các lực bản chất khác lực điện, gọi là [[lực lạ|lực hấp dẫn|lực đàn hồi]], tách electron ra khỏi nguyên tử và đưa các hạt mang điện về hai cực.
: d) Trong pin, lực lạ có nguồn gốc [[hóa học|hấp dẫn|cơ học]]; trong máy phát điện là lực từ.
@ Hoạt động 2. Suất điện động
$\mathcal{E} = \dfrac{A}{q}$
: a) Suất điện động đặc trưng cho khả năng [[thực hiện công của nguồn điện|tích điện của nguồn điện|cản trở dòng điện của nguồn điện]].
: b) A là công của [[lực lạ|lực điện|trọng lực]] khi dịch chuyển điện tích dương q từ cực [[âm đến cực dương|dương đến cực âm]] bên trong nguồn.
: c) Đơn vị của suất điện động là [[vôn (V)|jun (J)|ampe (A)]].
: d) Pin 1,5 V dịch chuyển điện lượng 4 C thì lực lạ thực hiện công [[6 J|2,7 J|0,375 J]].
! số vôn ghi trên pin, ắc quy cho biết suất điện động, bằng hiệu điện thế hai cực khi mạch ngoài hở.
@ Hoạt động 3. Điện trở trong
{{mach_er("nt","R",von=True,ampe=True)}}
: a) Dòng điện chạy trong mạch kín đi qua cả nguồn. Nguồn cũng cản trở dòng điện, đại lượng này gọi là [[điện trở trong r|suất điện động|điện dung]].
: b) Hiệu điện thế giữa hai cực nguồn (mạch kín): U = [[ℰ − Ir|ℰ + Ir|Ir]].
: c) Với mạch ngoài có điện trở R: I = [[ℰ/(R + r)|ℰ/R|ℰ/r|ℰ(R + r)]].
: d) Khi I tăng thì U [[giảm|tăng|không đổi]]; khi mạch hở (I = 0) thì U [[bằng ℰ|bằng 0|bằng Ir]].
@ Hoạt động 4. Đoản mạch
: a) Nối tắt hai cực của nguồn bằng dây dẫn có điện trở rất nhỏ (R ≈ 0) thì I ≈ [[ℰ/r|ℰ·r|0]], dòng điện [[rất lớn|rất nhỏ]].
: b) Đoản mạch với ắc quy rất nguy hiểm vì điện trở trong của ắc quy [[rất nhỏ|rất lớn]].
: c) Thiết bị ngắt mạch khi đoản mạch là [[cầu chì, cầu dao tự động|công tắc đèn|vôn kế]].
@@ II. Luyện tập
@ Bài 1. Tính theo từng bước
Nguồn có ℰ = 12 V, r = 1 Ω nối với R = 5 Ω.{{mach_er("nt","R = 5 Ω",E="12 V; 1 Ω")}}
: a) I = [[2 A|2,4 A|12 A]].
: b) Hiệu điện thế hai đầu R (bằng hiệu điện thế hai cực): U = [[10 V|12 V|2 V]].
: c) Độ giảm thế bên trong nguồn Ir = [[2 V|10 V|1 V]].
: d) Nếu đoản mạch: I = [[12 A|2 A|2,4 A]].
@ Bài 2. Đọc đồ thị U theo I của một pin
{{dt([(DO,"",[(0,1.5),(2,.5)])],(0,2.5,.5),(0,1.5,.5),"I (A)","U (V)")}}
~ gan((1.5-.5)/2, .5)
: a) Suất điện động của pin là [[1,5 V|0,5 V|1 V]] (đọc tại I = [[0|2 A|1 A]]).
: b) Khi I = 2 A, U = [[0,5 V|1,5 V|1 V]].
: c) Điện trở trong r = (1,5 − 0,5) : 2 = [[0,5 Ω|1 Ω|2 Ω]].
@w Bài 3. Trình bày lời giải
Khi mắc điện trở 4 Ω vào hai cực một nguồn thì I = 1,2 A; khi mắc điện trở 9 Ω thì I = 0,6 A. Tính suất điện động và điện trở trong.
> ℰ = 1,2(4 + r) = 0,6(9 + r). Suy ra 4,8 + 1,2r = 5,4 + 0,6r, r = 1 Ω. ℰ = 1,2·5 = 6 V.
@@ III. Vận dụng
@w Bài 4. Đèn xe mờ khi đề máy
Khi đề máy ô tô mà đang bật đèn, đèn tối đi một chút. Giải thích bằng công thức U = ℰ − Ir.
> Động cơ đề cần dòng điện rất lớn, I qua ắc quy tăng mạnh, độ giảm thế Ir trong ắc quy tăng, hiệu điện thế hai cực U = ℰ − Ir giảm nên đèn tối đi. Khi đề xong, I giảm, đèn sáng lại.
@w Bài 5. Pin cũ
Một pin cũ đo bằng vôn kế vẫn gần 1,5 V nhưng lắp vào đồ chơi thì không chạy. Vì sao?
> Vôn kế có điện trở rất lớn nên I rất nhỏ, số đo gần bằng suất điện động. Pin cũ có điện trở trong lớn; khi nối với động cơ, I lớn hơn nhiều, độ giảm thế Ir lớn làm U còn rất nhỏ, không đủ cho động cơ quay.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Nguồn điện có tác dụng
= tạo ra và duy trì hiệu điện thế giữa hai cực của nó
- tạo ra các electron trong mạch
- làm giảm điện trở của mạch
- chuyển điện năng thành nhiệt năng
> Nhờ vậy duy trì được dòng điện.
? Suất điện động của nguồn điện được tính bằng
= $\mathcal{E} = \dfrac{A}{q}$
- $\mathcal{E} = Aq$
- $\mathcal{E} = \dfrac{q}{A}$
- $\mathcal{E} = \dfrac{A}{I}$
> A là công của lực lạ.
? Đơn vị của suất điện động là
= vôn
- jun
- culông
- ôm
> J/C = V.
? Lực lạ bên trong nguồn điện có tác dụng
= tách và đưa các điện tích về hai cực của nguồn
- làm điện tích dương chạy từ cực dương sang cực âm ở mạch ngoài
- làm nóng dây dẫn
- làm giảm suất điện động
> Nhờ đó một cực thừa, một cực thiếu electron.
? Hiệu điện thế giữa hai cực nguồn khi phát dòng điện I là
= $U = \mathcal{E} - Ir$
- $U = \mathcal{E} + Ir$
- $U = Ir$
- $U = \mathcal{E}I$
> Một phần suất điện động bị sụt trên điện trở trong.
? Khi mạch ngoài hở, hiệu điện thế hai cực nguồn
= bằng suất điện động
- bằng 0
- lớn hơn suất điện động
- bằng một nửa suất điện động
> I = 0 nên U = ℰ.
? Cường độ dòng điện trong mạch kín gồm nguồn (ℰ, r) và điện trở R là
= $I = \dfrac{\mathcal{E}}{R + r}$
- $I = \dfrac{\mathcal{E}}{R}$
- $I = \dfrac{\mathcal{E}}{R - r}$
- $I = \mathcal{E}(R + r)$
> Từ ℰ = IR + Ir.
? Hiện tượng đoản mạch xảy ra khi
= hai cực nguồn được nối bằng dây có điện trở rất nhỏ
- mạch ngoài bị hở
- điện trở mạch ngoài rất lớn
- dùng pin để lâu ngày
> Khi đó I = ℰ/r rất lớn.
? Pin có suất điện động 1,5 V. Khi dịch chuyển điện lượng 10 C bên trong nguồn, lực lạ thực hiện công
= 15 J
- 6,7 J
- 0,15 J
- 150 J
> A = ℰq.
? Nguồn điện 9 V, điện trở trong 1 Ω nối với R = 8 Ω. Cường độ dòng điện là
= 1 A
- 1,125 A
- 9 A
- 0,9 A
> 9 : (8 + 1).
? Nguồn 6 V, r = 0,5 Ω phát dòng 2 A. Hiệu điện thế hai cực là
= 5 V
- 6 V
- 7 V
- 1 V
> 6 − 2·0,5.
? Nguồn điện nào sau đây biến năng lượng hóa học thành điện năng?
= Pin Zn – Cu
- Pin mặt trời
- Máy phát điện gió
- Đinamô xe đạp
> Pin hoạt động nhờ phản ứng hóa học.
? Bên trong nguồn điện, các điện tích dương dịch chuyển
= từ cực âm đến cực dương dưới tác dụng của lực lạ
- từ cực dương đến cực âm dưới tác dụng của lực lạ
- từ cực âm đến cực dương dưới tác dụng của lực điện
- hỗn loạn theo mọi hướng
> Ngược chiều điện trường trong nguồn.
? Với một nguồn cho trước, khi điện trở mạch ngoài tăng thì hiệu điện thế hai cực nguồn
= tăng
- giảm
- không đổi
- bằng 0
> R tăng thì I giảm, U = ℰ − Ir tăng.
? Trên vỏ pin ghi 1,5 V. Con số này là
= suất điện động của pin
- điện trở trong của pin
- điện lượng của pin
- công suất của pin
> Bằng hiệu điện thế hai cực khi mạch hở.
?ds Nguồn điện ℰ = 4,5 V, r = 0,5 Ω nối với điện trở R = 4 Ω.
+ Cường độ dòng điện trong mạch là 1 A. > 4,5 : 4,5.
+ Hiệu điện thế hai cực là 4 V. > 4,5 − 0,5.
- Khi ngắt mạch, vôn kế nối hai cực chỉ 0. > Chỉ 4,5 V.
+ Dòng điện đoản mạch là 9 A. > 4,5 : 0,5.
?ds Xét suất điện động và hiệu điện thế.
+ Suất điện động là đặc trưng của nguồn, không phụ thuộc mạch ngoài. > Đúng.
- Hiệu điện thế hai cực luôn bằng suất điện động. > Chỉ khi I = 0 hoặc r = 0.
+ Hai đại lượng có cùng đơn vị. > Vôn.
+ Nguồn có điện trở trong càng nhỏ thì khi dùng, hiệu điện thế hai cực càng ít sụt. > Ir nhỏ.
?ds Các loại nguồn điện.
+ Ắc quy có thể nạp điện lại. > Phản ứng hóa học thuận nghịch.
+ Pin mặt trời biến đổi năng lượng ánh sáng thành điện năng. > Đúng nguyên lí.
- Pin Zn – C dùng một lần có thể sạc nhiều lần như pin lithium. > Không được sạc pin dùng một lần.
- Dùng pin hết rồi có thể vứt vào thùng rác sinh hoạt. > Pin chứa chất độc hại, cần thu gom riêng.
?so Lực lạ thực hiện công 36 J khi dịch chuyển điện lượng 3 C trong nguồn. Suất điện động là bao nhiêu? | 12 | V
> 36 : 3 = 12 V.
?so Nguồn 12 V, r = 2 Ω mắc với R = 22 Ω. Cường độ dòng điện là bao nhiêu? | .5 | A
> 12 : 24 = 0,5 A.
?so Nguồn có ℰ = 9 V. Khi I = 1,5 A, hiệu điện thế hai cực là 7,5 V. Tính điện trở trong. | 1 | Ω
> r = (9 − 7,5) : 1,5 = 1 Ω.
# vd | Bài tập vận dụng | Trung bình | 45
? Mạch ngoài gồm R₁ = 3 Ω nối tiếp R₂ = 6 Ω, nguồn ℰ = 10 V, r = 1 Ω. Hiệu điện thế hai đầu R₂ là
= 6 V
- 3 V
- 9 V
- 10 V
> I = 1 A, U₂ = 6 V.
? Mạch ngoài như hình với R₁ = R₂ = 6 Ω, nguồn 8 V, r = 1 Ω. Cường độ dòng điện qua nguồn là{{mach_er("ss","R₁","R₂")}}
= 2 A
- 0,62 A
- 1 A
- 8 A
> R = 3 Ω, I = 8 : 4.
? Khi đoản mạch nguồn có ℰ = 6 V thì dòng điện là 12 A. Điện trở trong là
= 0,5 Ω
- 2 Ω
- 72 Ω
- 6 Ω
> r = ℰ : I.
? Nguồn có ℰ = 12 V, r = 2 Ω. Để hiệu điện thế hai cực là 10 V thì điện trở mạch ngoài là
= 10 Ω
- 5 Ω
- 12 Ω
- 20 Ω
> I = 1 A, R = 10 : 1.
? Đồ thị U theo I của nguồn như hình. Suất điện động và điện trở trong là{{dt([(DO,"",[(0,6),(3,3)])],(0,4,1),(0,6,1),"I (A)","U (V)")}}
= 6 V; 1 Ω
- 6 V; 3 Ω
- 3 V; 1 Ω
- 6 V; 2 Ω
> U(0) = 6 V; r = (6 − 3) : 3.
? Đồ thị U theo I của hai nguồn cắt trục U tại cùng một điểm, đường của nguồn 1 dốc hơn. Kết luận đúng là
= hai nguồn có cùng suất điện động, r₁ > r₂
- hai nguồn có cùng suất điện động, r₁ < r₂
- ℰ₁ > ℰ₂, r₁ = r₂
- ℰ₁ < ℰ₂, r₁ = r₂
> Độ dốc (độ lớn) chính là r.
? Ắc quy 12 V, r = 0,02 Ω cung cấp dòng đề máy 200 A. Hiệu điện thế hai cực lúc đó là
= 8 V
- 12 V
- 4 V
- 11,6 V
> 12 − 200·0,02.
? Mắc vôn kế điện trở rất lớn vào hai cực của pin chỉ 1,5 V; mắc thêm điện trở 2 Ω vào hai cực thì vôn kế chỉ 1,2 V. Điện trở trong của pin là
= 0,5 Ω
- 0,3 Ω
- 0,6 Ω
- 1 Ω
> I = 1,2 : 2 = 0,6 A; r = 0,3 : 0,6.
? Mạch ngoài gồm biến trở R. Khi R tăng dần từ 0 thì cường độ dòng điện
= giảm dần từ ℰ/r
- tăng dần từ 0
- không đổi
- giảm dần từ ℰ/R
> I = ℰ : (R + r).
? Suất điện động của một ắc quy là 6 V. Ắc quy phát dòng 0,5 A trong 1 giờ thì lực lạ thực hiện công
= 10 800 J
- 3 J
- 180 J
- 1080 J
~ gan(6*.5*3600, 10800)
> A = ℰIt.
?ds Mạch điện gồm R₁ = 2 Ω nối tiếp cụm (R₂ = 6 Ω song song R₃ = 3 Ω), nguồn ℰ = 9 V, r = 0,5 Ω.{{mach_er("hh","R₁","R₂","R₃")}}
+ Điện trở mạch ngoài bằng 4 Ω. > 2 + 2.
+ Cường độ dòng điện qua nguồn là 2 A. > 9 : 4,5.
- Hiệu điện thế hai cực nguồn là 9 V. > 9 − 1 = 8 V.
- Cường độ dòng điện qua R₂ là 4/3 A. > U₂₃ = 4 V, I₂ = 4 : 6 = 2/3 A.
?ds Một pin khi nối với R = 1 Ω thì I = 1 A, khi nối với R = 2,5 Ω thì I = 0,5 A.
+ Điện trở trong của pin là 0,5 Ω. > 1 + r = 0,5(2,5 + r).
+ Suất điện động của pin là 1,5 V. > 1·(1 + 0,5).
- Khi nối với R = 1 Ω, hiệu điện thế hai cực là 1,5 V. > 1 V.
+ Dòng đoản mạch là 3 A. > 1,5 : 0,5.
?so Nguồn có ℰ = 15 V, r = 1 Ω; mạch ngoài có R₁ = 6 Ω song song R₂ = 12 Ω. Hiệu điện thế hai cực nguồn là bao nhiêu? | 12 | V
> R = 4 Ω; I = 3 A; U = 3·4 = 12 V.
?so Khi I = 2 A thì U = 11 V, khi I = 5 A thì U = 9,5 V. Suất điện động của nguồn là bao nhiêu? | 12 | V
> r = (11 − 9,5) : 3 = 0,5 Ω; ℰ = 11 + 2·0,5 = 12 V.
?so Một đèn 6 V – 0,5 A sáng bình thường khi mắc trực tiếp vào nguồn có điện trở trong 2 Ω. Suất điện động của nguồn là bao nhiêu? | 7 | V
> ℰ = U + Ir = 6 + 0,5·2 = 7 V.
?tl Cho mạch: nguồn ℰ = 12 V, r = 1 Ω; R₁ = 3 Ω nối tiếp cụm (R₂ = 4 Ω song song R₃ = 4 Ω). Tính cường độ dòng điện mạch chính, hiệu điện thế hai cực nguồn, cường độ dòng điện qua R₃.
> R₂₃ = 2 Ω; R = 5 Ω; I = 12 : 6 = 2 A.<br>U = 12 − 2·1 = 10 V.<br>U₂₃ = 2·2 = 4 V; I₃ = 4 : 4 = 1 A.
?tl Một nguồn có ℰ = 9 V, r = 1,5 Ω. Đèn loại 6 V – 1 A cần mắc thêm điện trở R_x thế nào và có giá trị bao nhiêu để sáng bình thường?
> Đèn có R_đ = 6 Ω. Nếu mắc trực tiếp: I = 9 : 7,5 = 1,2 A > 1 A, đèn sáng quá mức.<br>Cách 1: mắc R_x nối tiếp: I = 1 A nên 9 = 1·(6 + R_x + 1,5), R_x = 1,5 Ω.<br>Cách 2: mắc R_x song song với đèn: U = 6 V thì I = (9 − 6) : 1,5 = 2 A, dòng qua R_x là 1 A, R_x = 6 Ω.
# nc | Bài tập nâng cao | Nâng cao | 40
? Vôn kế có điện trở 1000 Ω nối vào hai cực nguồn ℰ = 6 V, r = 2 Ω. Số chỉ của vôn kế khoảng
= 5,99 V
- 6,01 V
- 5,5 V
- 6,00 V đúng bằng suất điện động
~ gan(6*1000/1002, 5.988, .0005)
> U = 6·1000 : 1002.
? Mạch ngoài có biến trở R. Khi R = r thì hiệu điện thế hai cực nguồn bằng
= ℰ/2
- ℰ
- ℰ/4
- 0
> U = ℰR : (R + r).
? Nguồn nối với R thì U = 0,8ℰ. Khi thay bằng điện trở 2R thì hiệu điện thế hai cực bằng
= (8/9)ℰ
- 0,9ℰ
- 0,4ℰ
- (4/5)ℰ
> 0,8 = R/(R + r) nên r = R/4; 2R : (2,25R) = 8/9.
? Mạch kín có ℰ, r không đổi, mạch ngoài gồm hai điện trở R giống nhau. Khi chúng nối tiếp và khi chúng song song, cường độ dòng điện qua **mỗi** điện trở bằng nhau. Khi đó
= R = r
- R = 2r
- r = 2R
- R = 4r
> ℰ/(2R + r) = ½·ℰ/(R/2 + r) nên 2R + r = R + 2r.
?ds Cho nguồn ℰ = 24 V, r = 2 Ω, biến trở R ở mạch ngoài.
+ Khi R = 10 Ω thì U = 20 V. > I = 2 A.
+ Khi R tăng thì U tăng. > I giảm.
- Dòng điện trong mạch có thể đạt 15 A khi chỉnh R. > Lớn nhất là ℰ/r = 12 A.
+ Khi U = 18 V thì I = 3 A. > (24 − 18) : 2.
?so Nguồn ℰ, r nối với biến trở. Khi R = 2 Ω thì U = 4 V; khi R = 8 Ω thì U = 6,4 V. Suất điện động của nguồn là bao nhiêu? | 8 | V
> I₁ = 2 A, I₂ = 0,8 A; r = (6,4 − 4) : (2 − 0,8) = 2 Ω; ℰ = 4 + 2·2 = 8 V.
?so Mạch: nguồn ℰ = 10 V, r = 1 Ω, R₁ = 4 Ω nối tiếp R₂ = 5 Ω, tụ điện C = 2 μF mắc song song với R₂. Khi dòng điện ổn định, điện tích của tụ là bao nhiêu μC? | 10 | μC
> Dòng không đổi không qua tụ: I = 10 : 10 = 1 A; U₂ = 5 V; Q = 2·5 = 10 μC.
?tl Mạch gồm nguồn ℰ = 6 V, r = 1 Ω; R₁ = 2 Ω nối tiếp với biến trở R_x; ampe kế có điện trở không đáng kể, vôn kế lí tưởng mắc vào hai cực nguồn. Khi R_x tăng từ 0 đến rất lớn, số chỉ ampe kế và vôn kế thay đổi thế nào? Tính các giá trị tại R_x = 0 và R_x = 9 Ω.
> I = 6 : (3 + R_x) giảm dần; U = 6 − I tăng dần đến 6 V.<br>R_x = 0: I = 2 A, U = 4 V.<br>R_x = 9 Ω: I = 0,5 A, U = 5,5 V.
?tl Hai pin giống nhau, mỗi pin ℰ = 1,5 V, r = 0,5 Ω, mắc nối tiếp (cực dương pin này nối cực âm pin kia) rồi nối với đèn có điện trở 5 Ω. Xem bộ pin như một nguồn có suất điện động và điện trở trong bằng tổng. Tính cường độ dòng điện. Nếu lắp ngược một pin thì sao?
> Bộ nguồn: ℰ_b = 3 V, r_b = 1 Ω. I = 3 : 6 = 0,5 A.<br>Lắp ngược một pin: hai suất điện động triệt tiêu, ℰ_b = 0 nên I = 0, đèn không sáng. Vì vậy phải lắp pin đúng cực ghi trên thiết bị.
""")
