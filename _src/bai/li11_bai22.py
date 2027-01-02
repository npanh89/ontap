from ly11 import bai
B = bai(22, "Cường độ dòng điện", "➡️", """
➡️ | Dòng điện | Dòng các điện tích dịch chuyển có hướng
⏱️ | Cường độ dòng điện | I = ΔQ/Δt, đơn vị ampe
🐜 | Tốc độ trôi của electron | I = nSve, chỉ cỡ mm/s
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Ôn lại về dòng điện
: a) Dòng điện là dòng các hạt mang điện [[chuyển động có hướng|chuyển động hỗn loạn|đứng yên]].
: b) Trong kim loại, hạt tải điện là [[electron tự do|proton|ion dương|neutron]].
: c) Chiều dòng điện quy ước là chiều dịch chuyển của các hạt mang điện [[dương|âm]], nên trong dây kim loại electron chuyển động [[ngược chiều|cùng chiều]] dòng điện.
: d) Dụng cụ đo cường độ dòng điện là [[ampe kế|vôn kế|oát kế]], mắc [[nối tiếp|song song]] với đoạn mạch cần đo.
@ Hoạt động 2. Cường độ dòng điện
$I = \dfrac{\Delta Q}{\Delta t}$
: a) Cường độ dòng điện đặc trưng cho [[tác dụng mạnh, yếu của dòng điện|chiều của dòng điện|thời gian dòng điện chạy]].
: b) ΔQ là điện lượng chuyển qua [[tiết diện thẳng của vật dẫn|toàn bộ chiều dài vật dẫn|hai cực của nguồn]] trong thời gian Δt.
: c) 1 A = [[1 C/s|1 C·s|1 J/s]], vì vậy 1 C = [[1 A·s|1 A/s]].
: d) Trong 2 s có 6 C chuyển qua tiết diện dây thì I = [[3 A|12 A|0,33 A]].
! dòng điện có chiều và cường độ không đổi theo thời gian gọi là dòng điện không đổi: I = Q/t.
@ Hoạt động 3. Số electron chuyển qua dây dẫn
: a) Điện tích của mỗi electron có độ lớn e = [[1,6·10⁻¹⁹ C|9,1·10⁻³¹ C|1,6·10¹⁹ C]].
: b) Số electron qua tiết diện dây trong thời gian t: N = [[It/e|Ie/t|It·e|e/(It)]].
: c) Dòng điện 1 A ứng với mỗi giây có [[6,25·10¹⁸|1,6·10¹⁹|6,02·10²³]] electron qua tiết diện dây.
~ gan(1/e_, 6.25e18)
@ Hoạt động 4. Tốc độ chuyển động có hướng của electron
Dây dẫn có tiết diện S, mật độ electron tự do n, tốc độ dịch chuyển có hướng v: $I = nSve$.
: a) n là số electron tự do trong một đơn vị [[thể tích|diện tích|chiều dài]], đơn vị là [[m⁻³|m³|m⁻²]].
: b) Trong thời gian Δt, các electron qua tiết diện S nằm trong phần dây có chiều dài [[v·Δt|S·Δt|v/Δt]].
: c) Giữ nguyên I, dây càng nhỏ thì tốc độ trôi v càng [[lớn|nhỏ]].
: d) Tốc độ trôi của electron trong dây đồng thường cỡ [[dưới 1 mm/s|300 000 km/s|100 m/s]].
@@ II. Luyện tập
@ Bài 1. Tính nhanh
% 0,5 A | 60 C | 5 phút
* Điện lượng 30 C qua tiết diện dây trong 1 phút. I = ? :: 0,5 A
* Dòng điện 2 A chạy trong 30 s. Q = ? :: 60 C
* Dòng điện 0,4 A chuyển 120 C. t = ? :: 5 phút
@ Bài 2. Tốc độ trôi trong dây đồng
Dây đồng tiết diện 1 mm², n = 8,5·10²⁸ electron/m³, I = 1 A.
~ gan(1/(8.5e28*1e-6*e_), 7.35e-5)
: a) Đổi S = 1 mm² = [[10⁻⁶ m²|10⁻³ m²|10⁻⁴ m²]].
: b) Công thức: v = [[I/(nSe)|nSe/I|I·n·S·e]].
: c) v ≈ [[7,4·10⁻⁵ m/s|7,4·10⁵ m/s|3·10⁸ m/s]], tức khoảng [[0,074 mm/s|7,4 mm/s|7,4 cm/s]].
@w Bài 3. Trình bày lời giải
Một pin cung cấp dòng điện 0,32 A trong 5 phút. Tính điện lượng và số electron chuyển qua một tiết diện dây.
~ gan(96/e_, 6e20)
> Q = It = 0,32·300 = 96 C. N = Q : e = 96 : (1,6·10⁻¹⁹) = 6·10²⁰ electron.
@@ III. Vận dụng
@w Bài 4. Bật công tắc, đèn sáng ngay
Electron trong dây chỉ trôi chưa tới 1 mm mỗi giây. Vì sao vừa bật công tắc thì đèn ở xa đã sáng ngay?
> Khi đóng mạch, điện trường được thiết lập dọc theo dây với tốc độ rất lớn (gần tốc độ ánh sáng). Các electron tự do có sẵn ở mọi chỗ trong dây, kể cả trong dây tóc, gần như đồng thời chuyển động có hướng nên đèn sáng ngay.
@w Bài 5. Pin điện thoại
Pin điện thoại ghi 5000 mAh. Số này cho biết điều gì? Nếu máy dùng dòng điện trung bình 250 mA thì pin dùng được bao lâu?
> 5000 mAh là điện lượng pin cung cấp khi phóng hết: 5 A · 3600 s = 18 000 C. Thời gian dùng t = 5000 : 250 = 20 giờ.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Dòng điện trong kim loại là dòng
= các electron tự do dịch chuyển có hướng
- các ion dương dịch chuyển có hướng
- các proton dịch chuyển có hướng
- các nguyên tử dịch chuyển có hướng
> Hạt tải điện trong kim loại là electron tự do.
? Chiều quy ước của dòng điện là chiều dịch chuyển có hướng của
= các điện tích dương
- các electron
- các điện tích âm
- các nguyên tử
> Quy ước.
? Cường độ dòng điện được xác định bằng công thức
= $I = \dfrac{\Delta Q}{\Delta t}$
- $I = \Delta Q\cdot\Delta t$
- $I = \dfrac{\Delta t}{\Delta Q}$
- $I = \dfrac{\Delta Q}{e}$
> Điện lượng qua tiết diện trong một đơn vị thời gian.
? Đơn vị của cường độ dòng điện là
= ampe
- vôn
- ôm
- oát
> Kí hiệu A.
? 1 culông bằng
= 1 A·s
- 1 A/s
- 1 V·s
- 1 J/A
> Q = It.
? Trong 10 s có điện lượng 5 C chuyển qua tiết diện dây. Cường độ dòng điện là
= 0,5 A
- 2 A
- 50 A
- 5 A
> 5 : 10.
? Dòng điện 0,2 A chạy qua dây dẫn trong 1 phút. Điện lượng qua tiết diện dây là
= 12 C
- 0,2 C
- 300 C
- 3,3 C
> 0,2·60.
? Công thức liên hệ cường độ dòng điện với tốc độ trôi của electron trong dây kim loại là
= $I = nSve$
- $I = \dfrac{nSv}{e}$
- $I = \dfrac{nve}{S}$
- $I = nS\dfrac{e}{v}$
> Số hạt qua S trong Δt là nSvΔt.
? Dụng cụ đo cường độ dòng điện là
= ampe kế, mắc nối tiếp
- ampe kế, mắc song song
- vôn kế, mắc nối tiếp
- vôn kế, mắc song song
> Ampe kế mắc nối tiếp để dòng điện cần đo đi qua nó.
? Dòng điện không đổi là dòng điện có
= chiều và cường độ không đổi theo thời gian
- chiều không đổi, cường độ thay đổi
- cường độ không đổi, chiều thay đổi
- điện lượng qua dây bằng 0
> Theo định nghĩa.
? Cường độ dòng điện 250 mA bằng
= 0,25 A
- 2,5 A
- 25 A
- 0,025 A
> 1 A = 1000 mA.
? Trong dung dịch điện phân, hạt tải điện là
= ion dương và ion âm
- electron tự do
- chỉ ion dương
- proton và neutron
> Các ion do phân li mà có.
? Với cùng cường độ dòng điện và cùng vật liệu, khi tiết diện dây tăng gấp đôi thì tốc độ trôi của electron
= giảm một nửa
- tăng gấp đôi
- không đổi
- tăng gấp bốn
> v = I : (nSe).
? Điều kiện để có dòng điện chạy trong vật dẫn là
= có hiệu điện thế giữa hai đầu vật dẫn
- vật dẫn có khối lượng lớn
- vật dẫn phải nóng
- vật dẫn phải đặt nằm ngang
> Có điện trường trong vật dẫn làm điện tích chuyển động có hướng.
? Một chiếc pin ghi 2000 mAh. Đại lượng này là
= điện lượng
- năng lượng
- công suất
- cường độ dòng điện
> mA nhân h là cường độ nhân thời gian.
?ds Một dây dẫn kim loại có dòng điện 1,6 A chạy qua.
+ Mỗi giây có điện lượng 1,6 C qua tiết diện dây. > Q = It.
+ Mỗi giây có 10¹⁹ electron qua tiết diện dây. > 1,6 : 1,6·10⁻¹⁹.
- Electron dịch chuyển cùng chiều dòng điện. > Ngược chiều.
- Trong 1 phút có điện lượng 1,6 C qua tiết diện dây. > 96 C.
~ gan(1.6/e_, 1e19)
?ds Xét dòng điện trong kim loại.
+ Khi chưa có hiệu điện thế, electron tự do chuyển động hỗn loạn. > Không tạo thành dòng điện.
+ Khi có dòng điện, electron vừa chuyển động hỗn loạn vừa trôi theo một hướng. > Chuyển động có hướng chồng lên chuyển động nhiệt.
- Tốc độ trôi của electron xấp xỉ tốc độ ánh sáng. > Chỉ cỡ dưới mm/s.
+ Mật độ electron tự do khác nhau ở các kim loại khác nhau. > n là đặc trưng của vật liệu.
?ds Cho I = nSve với dây đồng đồng chất.
+ Tại chỗ dây nhỏ lại, electron trôi nhanh hơn. > I không đổi dọc theo dây, S giảm.
- Tại chỗ dây nhỏ lại, cường độ dòng điện lớn hơn. > I như nhau ở mọi tiết diện của mạch không phân nhánh.
+ Tăng I gấp đôi thì tốc độ trôi tăng gấp đôi. > v tỉ lệ với I.
+ Đơn vị của n là m⁻³. > Số hạt trên một đơn vị thể tích.
?so Điện lượng 45 C chuyển qua tiết diện dây trong 30 s. Cường độ dòng điện là bao nhiêu? | 1.5 | A
> 45 : 30 = 1,5 A.
?so Dòng điện 0,5 A chạy trong 4 phút. Điện lượng chuyển qua tiết diện dây là bao nhiêu? | 120 | C
> 0,5·240 = 120 C.
?so Một bình ắc quy 60 Ah cung cấp dòng điện không đổi 4 A thì dùng được trong bao nhiêu giờ? | 15 | giờ
> 60 : 4 = 15 giờ.
# vd | Bài tập vận dụng | Trung bình | 45
? Số electron qua tiết diện dây trong 2 s khi I = 3,2 A là
= 4·10¹⁹
- 2·10¹⁹
- 10¹⁹
- 4·10¹⁸
~ gan(6.4/e_, 4e19)
> N = It : e = 6,4 : (1,6·10⁻¹⁹).
? Trong 1 phút có 7,5·10²⁰ electron qua tiết diện dây. Cường độ dòng điện là
= 2 A
- 120 A
- 1,2 A
- 0,5 A
~ gan(7.5e20*e_/60, 2)
> Q = 120 C; I = 120 : 60.
? Một dây dẫn có tiết diện giảm dần từ A đến B. So với ở A, tốc độ trôi của electron ở B
= lớn hơn
- nhỏ hơn
- bằng nhau
- bằng 0
> I không đổi, S nhỏ hơn.
? Dây nhôm tiết diện 2 mm², n = 6·10²⁸ m⁻³, I = 4,8 A. Tốc độ trôi của electron là
= 0,25 mm/s
- 2,5 mm/s
- 0,025 mm/s
- 25 mm/s
~ gan(4.8/(6e28*2e-6*e_), 2.5e-4)
> v = 4,8 : (6·10²⁸·2·10⁻⁶·1,6·10⁻¹⁹) = 2,5·10⁻⁴ m/s.
? Đồ thị cường độ dòng điện theo thời gian như hình. Điện lượng chuyển qua tiết diện dây trong 6 s là{{dt([(DO,"",[(0,2),(6,2)])],(0,6,2),(0,3,1),"t (s)","I (A)")}}
= 12 C
- 3 C
- 6 C
- 8 C
> Q = It = 2·6, bằng diện tích dưới đồ thị.
? Cường độ dòng điện tăng đều từ 0 đến 4 A trong 5 s. Điện lượng chuyển qua tiết diện dây trong thời gian đó là
= 10 C
- 20 C
- 5 C
- 0,8 C
> Diện tích tam giác: ½·5·4.
? Hai dây đồng nối tiếp có đường kính d và 2d. Tỉ số tốc độ trôi của electron trong dây nhỏ và dây lớn là
= 4
- 2
- 1/2
- 1/4
> S tỉ lệ với d², cùng I.
? Tia sét có điện lượng 20 C phóng trong 0,5 ms. Cường độ dòng điện trung bình là
= 40 000 A
- 10 000 A
- 40 A
- 0,01 A
~ gan(20/.5e-3, 4e4)
> 20 : (0,5·10⁻³).
? Pin dự phòng 10 000 mAh tương ứng với điện lượng
= 36 000 C
- 10 000 C
- 600 C
- 3600 C
> 10 A·3600 s.
? Một cục sạc cung cấp dòng điện 2 A cho pin 4000 mAh đã cạn. Bỏ qua hao phí, thời gian sạc đầy là
= 2 giờ
- 0,5 giờ
- 8 giờ
- 4 giờ
> 4 Ah : 2 A.
?ds Dây đồng tiết diện 0,5 mm², n = 8,5·10²⁸ m⁻³, I = 0,68 A.
+ Tốc độ trôi của electron là 10⁻⁴ m/s. > 0,68 : (8,5·10²⁸·0,5·10⁻⁶·1,6·10⁻¹⁹).
+ Thời gian electron trôi được 1 m là khoảng 2,8 giờ. > 10⁴ s.
- Đèn nối với dây dài 1 m phải chờ khoảng 2,8 giờ mới sáng. > Điện trường truyền rất nhanh, electron có sẵn khắp dây.
+ Mỗi phút có 40,8 C qua tiết diện dây. > 0,68·60.
~ gan(.68/(8.5e28*.5e-6*e_), 1e-4)
?ds Cường độ dòng điện qua dây phụ thuộc thời gian như đồ thị.{{dt([(DO,"",[(0,0),(2,4),(6,4)])],(0,6,2),(0,5,1),"t (s)","I (A)")}}
+ Từ 2 s đến 6 s, dòng điện có cường độ không đổi. > Đoạn nằm ngang.
+ Điện lượng qua dây trong 2 s đầu là 4 C. > ½·2·4.
- Điện lượng qua dây trong 6 s là 24 C. > 4 + 16 = 20 C.
+ Cường độ trung bình trong 2 s đầu là 2 A. > 4 C : 2 s.
?so Trong 16 s có 5·10¹⁹ electron qua tiết diện dây. Cường độ dòng điện là bao nhiêu? | 5e19*e_/16 | A
> Q = 5·10¹⁹·1,6·10⁻¹⁹ = 8 C; I = 8 : 16 = 0,5 A.
?so Dây đồng có n = 8·10²⁸ m⁻³, tiết diện 1 mm², tốc độ trôi của electron 0,25 mm/s. Cường độ dòng điện là bao nhiêu? | 8e28*1e-6*.25e-3*e_ | A
> I = 8·10²⁸·10⁻⁶·2,5·10⁻⁴·1,6·10⁻¹⁹ = 3,2 A.
?so Một pin 3000 mAh dùng cho đèn tiêu thụ dòng 150 mA. Đèn sáng được tối đa bao nhiêu giờ? | 20 | giờ
> 3000 : 150 = 20 giờ.
?tl Một dây bạc đường kính 1 mm dẫn dòng điện 2 A. Mật độ electron tự do của bạc là 5,8·10²⁸ m⁻³. Tính tốc độ trôi của electron.
~ gan(pi*.25e-6, 7.85e-7) and gan(2/(5.8e28*7.85e-7*e_), 2.75e-4)
> S = π·(0,5·10⁻³)² ≈ 7,85·10⁻⁷ m².<br>v = I : (nSe) = 2 : (5,8·10²⁸·7,85·10⁻⁷·1,6·10⁻¹⁹) ≈ 2,75·10⁻⁴ m/s ≈ 0,27 mm/s.
?tl Bình ắc quy xe máy 12 V – 5 Ah. Khi đề máy, động cơ đề dùng dòng điện 40 A trong 3 s. Mỗi lần đề dùng bao nhiêu phần trăm điện lượng của bình? Vì sao nếu đề nhiều lần liên tiếp bình dễ yếu đi?
~ gan(120/18000, .0067)
> Q₀ = 5·3600 = 18 000 C. Mỗi lần đề: Q = 40·3 = 120 C, chiếm 120 : 18 000 ≈ 0,67%.<br>Đề nhiều lần liên tiếp với dòng điện rất lớn mà máy chưa nổ để sạc lại thì điện lượng hao nhanh, bình nóng lên và hiệu điện thế giảm.
# nc | Bài tập nâng cao | Nâng cao | 40
? Cường độ dòng điện qua dây dẫn là I = 2 + 0,5t (A, s). Điện lượng qua dây từ t = 0 đến t = 4 s là
= 12 C
- 16 C
- 8 C
- 10 C
> Diện tích hình thang: (2 + 4)·4 : 2.
? Trong nguyên tử hydrogen, electron chuyển động tròn với tần số 6,6·10¹⁵ vòng/s. Dòng điện tương đương có cường độ khoảng
= 1,06 mA
- 1,06 A
- 0,66 mA
- 10,6 mA
~ gan(6.6e15*e_, 1.06e-3)
> I = ef.
? Tụ điện 100 μF tích điện đến 50 V rồi phóng hết trong 2 ms. Cường độ dòng điện trung bình khi phóng là
= 2,5 A
- 5 A
- 0,25 A
- 25 A
~ gan(100e-6*50/2e-3, 2.5)
> Q = 5·10⁻³ C.
? Dây dẫn đồng nặng m, chiều dài L được kéo dài thành 2L (thể tích không đổi). Với cùng cường độ dòng điện, tốc độ trôi của electron
= tăng gấp đôi
- giảm một nửa
- không đổi
- tăng gấp bốn
> Thể tích không đổi nên S giảm một nửa.
?ds Dòng điện trong bình điện phân: mỗi giây có 2·10¹⁸ ion hóa trị I dương và 2·10¹⁸ ion hóa trị I âm qua một tiết diện theo hai chiều ngược nhau.
+ Cả hai loại ion đều góp phần tạo thành dòng điện cùng chiều. > Ion âm đi ngược chiều tương đương điện tích dương đi xuôi chiều.
+ Cường độ dòng điện bằng 0,64 A. > 4·10¹⁸·1,6·10⁻¹⁹.
- Cường độ dòng điện bằng 0 vì hai loại ion trung hòa nhau. > Chúng chuyển động ngược chiều nên không triệt tiêu.
- Nếu chỉ tính ion dương thì cường độ dòng điện cũng là 0,64 A. > Chỉ được 0,32 A.
~ gan(4e18*e_, .64)
?so Cường độ dòng điện giảm đều từ 6 A về 0 trong 10 s. Điện lượng qua tiết diện dây trong 10 s đó là bao nhiêu? | 30 | C
> ½·6·10 = 30 C.
?so Một dây dẫn có I = 1,92 A, tốc độ trôi electron 0,1 mm/s. Trong mỗi mét dây có bao nhiêu electron tự do (đơn vị 10²³)? | 1.92/(1e-4*e_)/1e23 | ·10²³
> Số electron trên 1 m dây: nS = I : (ve) = 1,92 : (10⁻⁴·1,6·10⁻¹⁹) = 1,2·10²³.
?tl Biết khối lượng riêng của đồng 8,9·10³ kg/m³, khối lượng mol 64 g/mol, N_A = 6,02·10²³ mol⁻¹, mỗi nguyên tử đồng đóng góp 1 electron tự do. Tính mật độ electron tự do và tốc độ trôi khi dây đồng tiết diện 1,5 mm² có dòng 3 A.
~ gan(8.9e3/.064*6.02e23, 8.37e28) and gan(3/(8.37e28*1.5e-6*e_), 1.49e-4)
> n = DN_A : M = 8,9·10³·6,02·10²³ : 0,064 ≈ 8,37·10²⁸ m⁻³.<br>v = I : (nSe) = 3 : (8,37·10²⁸·1,5·10⁻⁶·1,6·10⁻¹⁹) ≈ 1,5·10⁻⁴ m/s.
?tl Lập công thức I = nSve từ định nghĩa cường độ dòng điện.
> Trong thời gian Δt, mỗi electron đi được quãng đường vΔt theo hướng trôi. Các electron qua tiết diện S trong thời gian đó nằm trong hình trụ thể tích SvΔt.<br>Số electron: N = nSvΔt. Điện lượng: ΔQ = Ne = nSveΔt.<br>I = ΔQ : Δt = nSve.
""")
