from li12 import bai
B = bai(7, "Bài tập về vật lí nhiệt", "📝", """
🗺️ | Hệ thống kiến thức | Các công thức của chương I
🧭 | Cách giải | Xác định quá trình, chọn công thức, kiểm tra
⚖️ | Cân bằng nhiệt | Có và không có chuyển thể
📈 | Đồ thị | Đọc đồ thị nhiệt độ theo nhiệt lượng, thời gian
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Chọn đúng công thức
% ΔU = A + Q | Q = mcΔT | Q = λm | Q = Lm
* Tính độ biến thiên nội năng khi khí nhận nhiệt và thực hiện công :: ΔU = A + Q
* Đun nước từ 20 °C lên 90 °C :: Q = mcΔT
* Làm nước đá 0 °C tan hết :: Q = λm
* Làm nước sôi cạn hết ở 100 °C :: Q = Lm
@ Hoạt động 2. Quy ước dấu và đổi đơn vị
: a) Vật nhận công 50 J và tỏa nhiệt 20 J: A = [[+50 J|−50 J]], Q = [[−20 J|+20 J]], ΔU = [[30 J|70 J|−30 J]]. ## 50-20==30
: b) 25 °C = [[298 K|248 K|325 K]]; độ tăng nhiệt độ từ 25 °C đến 75 °C là [[50 K|323 K|348 K]].
: c) 500 g = [[0,5 kg|5 kg|50 kg]]; 2 lít nước có khối lượng [[2 kg|2 g|0,2 kg]].
: d) Hiệu suất H = [[nhiệt lượng có ích chia cho nhiệt lượng toàn phần|nhiệt lượng toàn phần chia cho nhiệt lượng có ích]].
@ Hoạt động 3. Các bước giải bài toán trao đổi nhiệt
% Bước 1 | Bước 2 | Bước 3 | Bước 4
* Xác định các vật trao đổi nhiệt và các quá trình (nóng lên, nguội đi, chuyển thể) :: Bước 1
* Viết công thức nhiệt lượng cho từng quá trình :: Bước 2
* Lập phương trình: tổng nhiệt tỏa ra bằng tổng nhiệt thu vào (hoặc dùng hiệu suất) :: Bước 3
* Tính toán, kiểm tra kết quả có hợp lí không :: Bước 4
@ Hoạt động 4. Ví dụ có hướng dẫn
Một ấm nhôm khối lượng 600 g chứa 1,5 lít nước ở 20 °C được đun bằng bếp điện. Sau 35 phút có 20% lượng nước hóa hơi ở 100 °C. Biết 75% nhiệt lượng bếp tỏa ra dùng để đun ấm nước; c nhôm 880, c nước 4200 J/(kg·K), L = 2,26·10⁶ J/kg.
: a) Nhiệt làm ấm nóng đến 100 °C: 0,6 · 880 · 80 = [[42 240 J|42 420 J|528 J]].
: b) Nhiệt làm nước nóng đến 100 °C: 1,5 · 4200 · 80 = [[504 000 J|126 000 J|630 000 J]].
: c) Khối lượng nước hóa hơi [[0,3 kg|1,2 kg|0,2 kg]], cần nhiệt lượng [[678 000 J|452 000 J|2 712 000 J]].
: d) Nhiệt lượng bếp tỏa ra: 1 224 240 : 0,75 = [[1 632 320 J|918 180 J]]. Công suất bếp khoảng [[777 W|583 W|437 W]]. ## abs(1632320/2100-777.3)<.1
! trước khi dùng phương trình cân bằng nhiệt với nước đá, hãy kiểm tra nước đá có tan hết không.
@@ II. Vận dụng
@w Hoạt động 5. Pha trà
Cho hai túi trà lọc giống nhau vào hai cốc, một cốc nước nóng và một cốc nước lạnh. Mô tả và giải thích hiện tượng bằng mô hình động học phân tử.
> Cốc nước nóng chuyển màu nhanh hơn nhiều. Các phân tử luôn chuyển động hỗn loạn không ngừng, nhiệt độ càng cao thì chuyển động càng nhanh. Vì vậy trong nước nóng, các phân tử chất tan trong trà khuếch tán ra nước nhanh hơn.
@w Hoạt động 6. Tự giải
Một cục sắt khối lượng 0,4 kg được nung đến nhiệt độ t rồi thả vào 1,2 kg nước ở 20 °C, nhiệt độ cân bằng là 32 °C. Tính t, biết c sắt 460, c nước 4200 J/(kg·K). Kết quả thực tế cao hơn hay thấp hơn giá trị tính được?
> 0,4 · 460 · (t − 32) = 1,2 · 4200 · 12 = 60 480 nên t − 32 ≈ 328,7, t ≈ 361 °C. Thực tế cao hơn vì có nước bay hơi khi chạm vào sắt nóng và nhiệt truyền ra bình, môi trường.
""", r"""
# cb | Ôn tập kiến thức | Cơ bản | 25
? Hệ thức ΔU = A + Q của định luật I nhiệt động lực học ứng với quy ước nào?
= Vật nhận công A > 0, vật nhận nhiệt Q > 0.
- Vật nhận công A < 0, vật nhận nhiệt Q < 0.
- Vật thực hiện công A > 0, vật truyền nhiệt Q > 0.
- Vật thực hiện công A > 0, vật truyền nhiệt Q < 0.
> Đại lượng hệ nhận vào có dấu dương.
? Truyền nhiệt lượng cho hai lượng nước và rượu có thể tích bằng nhau để độ tăng nhiệt độ như nhau. Biết khối lượng riêng nước 1000, rượu 800 kg/m³; nhiệt dung riêng nước 4200, rượu 2500 J/(kg·K). Nhiệt lượng cấp cho nước gấp mấy lần cho rượu?
= 2,1 lần. ## 4.2e6/2e6
- 1,25 lần.
- 1,68 lần.
- 1 lần.
> Tỉ số (1000 · 4200) : (800 · 2500) = 2,1.
? Nội năng của vật nào sau đây chắc chắn tăng?
= Khối nước đá đang tan ở 0 °C.
- Khối hơi nước đang ngưng tụ.
- Viên bi đang nguội đi.
- Khối chì lỏng đang đông đặc.
> Nước đá thu nhiệt để tan, nội năng tăng dù nhiệt độ không đổi.
? Nhiệt độ của vật tăng từ 20 °C lên 80 °C. Độ tăng nhiệt độ theo thang Kelvin là
= 60 K. ## 80-20
- 333 K.
- 353 K.
- 293 K.
> Độ biến thiên nhiệt độ trong hai thang bằng nhau.
? Đại lượng nào có đơn vị J/(kg·K)?
= Nhiệt dung riêng.
- Nhiệt nóng chảy riêng.
- Nhiệt hóa hơi riêng.
- Nội năng.
> λ và L có đơn vị J/kg, nội năng có đơn vị J.
? Nhiệt lượng làm 2 kg nước nóng thêm 50 °C (c = 4200 J/(kg·K)) là
= 420 kJ. ## 2*4.2*50
- 210 kJ.
- 840 kJ.
- 42 kJ.
> 2 · 4200 · 50 = 420 000 J.
? Khi chất lỏng bay hơi mà không được cung cấp nhiệt, nhiệt độ phần chất lỏng còn lại giảm vì
= các phân tử có động năng lớn thoát ra khỏi chất lỏng.
- các phân tử có động năng nhỏ thoát ra khỏi chất lỏng.
- số phân tử không đổi.
- lực hút giữa các phân tử biến mất.
> Động năng trung bình của các phân tử còn lại giảm.
? Nén khí trong xilanh cách nhiệt bằng công 300 J. Nội năng của khí
= tăng 300 J. ## 300
- giảm 300 J.
- không đổi.
- tăng 600 J.
> Q = 0 nên ΔU = A = 300 J.
? Để làm nóng chảy hoàn toàn 200 g nước đá ở 0 °C rồi đun nước lên 100 °C và hóa hơi hết, giai đoạn cần nhiều nhiệt lượng nhất là
= hóa hơi nước ở 100 °C.
- làm tan nước đá.
- đun nước từ 0 °C lên 100 °C.
- ba giai đoạn bằng nhau.
> Lần lượt 66,8 kJ; 84 kJ; 452 kJ.
? Hai vật cùng khối lượng, cùng chất, nhiệt độ 20 °C và 60 °C tiếp xúc nhau trong bình cách nhiệt. Nhiệt độ cân bằng là
= 40 °C. ## 40
- 30 °C.
- 50 °C.
- 80 °C.
> Tích mc bằng nhau nên nhiệt độ cân bằng là trung bình cộng.
?ds Một khối chất rắn kết tinh được đun nóng đều đến khi chảy hết rồi tiếp tục đun.
+ Có một khoảng thời gian nhiệt độ không đổi. > Lúc nóng chảy.
+ Nội năng của chất tăng trong suốt quá trình. > Luôn nhận nhiệt.
- Trong lúc nóng chảy, chất không nhận nhiệt. > Nhận nhiệt λm.
- Động năng trung bình của phân tử tăng trong lúc nóng chảy. > Nhiệt độ không đổi nên động năng trung bình không đổi.
?ds Cho các công thức của chương Vật lí nhiệt.
+ Nhiệt lượng tỏa ra khi m kilôgam hơi ngưng tụ hoàn toàn ở nhiệt độ sôi là Lm. > Bằng nhiệt lượng thu vào khi hóa hơi.
- Nhiệt lượng làm vật nóng chảy hoàn toàn là λmΔT. > Là λm, nhiệt độ không đổi.
+ Hiệu suất đun H = Q có ích / Q toàn phần. > Luôn nhỏ hơn 100%.
- Khi vật truyền nhiệt ra ngoài thì Q > 0. > Q < 0.
?tl Lập bảng tóm tắt các công thức tính nhiệt lượng trong chương, ghi rõ trường hợp áp dụng.
> {{bang("Quá trình | Công thức | Ghi chú;;Thay đổi nhiệt độ | Q = mcΔT | không chuyển thể;;Nóng chảy / đông đặc | Q = λm | ở nhiệt độ nóng chảy;;Hóa hơi / ngưng tụ | Q = Lm | ở nhiệt độ hóa hơi xác định;;Hệ nhận công và nhiệt | ΔU = A + Q | chú ý dấu của A, Q")}}
# lt | Luyện tập: bài tập tổng hợp | Trung bình | 50
? Một ấm điện 1000 W đun 300 g nước từ 20 °C đến sôi ở áp suất chuẩn, c = 4200 J/(kg·K). Bỏ qua mất nhiệt, thời gian đun là
= 100,8 s. ## .3*4200*80/1000
- 126 s.
- 80,6 s.
- 336 s.
> Q = 0,3 · 4200 · 80 = 100 800 J; τ = 100,8 s.
? Một ấm điện 1000 W chứa 300 g nước đang sôi. Để sôi tiếp 2 phút thì lượng nước còn lại gần bằng (L = 2,26·10⁶ J/kg)
= 247 g. ## 300-120000/2.26e6*1000
- 53 g.
- 280 g.
- 150 g.
> Hóa hơi 120 000 : 2,26·10⁶ ≈ 0,053 kg, còn 0,247 kg.
? Khí trong xilanh nhận nhiệt lượng 1,2 kJ và dãn nở ở áp suất không đổi 2·10⁵ Pa từ 3 lít đến 5 lít. Nội năng của khí tăng
= 800 J. ## 1200-2e5*2e-3
- 1600 J.
- 400 J.
- 1200 J.
> Khí thực hiện công 2·10⁵ · 2·10⁻³ = 400 J; ΔU = 1200 − 400 = 800 J.
? Một khối 1 kg trượt từ trạng thái nghỉ xuống mặt phẳng nghiêng dài 21 m, góc nghiêng 30°, tới chân dốc có tốc độ 4,1 m/s. Lấy g = 9,8 m/s². Phần cơ năng chuyển thành nội năng là
= 94,5 J. ## 9.8*10.5-.5*4.1**2
- 102,9 J.
- 8,4 J.
- 111,3 J.
> mgh − ½mv² = 1 · 9,8 · 10,5 − 0,5 · 4,1² = 102,9 − 8,4 = 94,5 J.
? Đồ thị biểu diễn nhiệt độ của 0,1 kg nước đá theo nhiệt lượng nhận được. Nhiệt lượng tại điểm B (nước đá vừa tan hết) là{{do_thi2([(XA, "", [(0, -20), (4.2, 0), (37.6, 0), (58.6, 50)])], "Q (kJ)", "t (°C)", (0, 70, 10), (-30, 60, 10), diem=[(37.6, 0, "B")])}}
= 37,6 kJ. ## .1*2.1*20+.1*334
- 33,4 kJ.
- 4,2 kJ.
- 42,0 kJ.
> 0,1 · 2100 · 20 + 0,1 · 3,34·10⁵ = 4200 + 33 400 = 37 600 J.
? Đổ 0,5 kg nước 90 °C vào bình nhôm 0,2 kg ở 20 °C (c nhôm 880, c nước 4200 J/(kg·K)). Nhiệt độ cân bằng gần bằng
= 84,6 °C. ## (2100*90+176*20)/2276
- 55,0 °C.
- 70,0 °C.
- 88,0 °C.
> t = (2100 · 90 + 176 · 20) : (2100 + 176) ≈ 84,6 °C.
? Một bếp gas có hiệu suất 50%, mỗi kilôgam gas tỏa 44 MJ. Để đun 2 kg nước từ 25 °C đến 100 °C cần lượng gas gần bằng
= 28,6 g. ## 2*4200*75/(.5*44e6)*1000
- 14,3 g.
- 57,3 g.
- 7,2 g.
> Q = 630 000 J; gas: 630 000 : (0,5 · 44·10⁶) ≈ 0,0286 kg.
? Một chất lỏng có khối lượng 0,8 kg nhận nhiệt đều với công suất 200 W. Nhiệt độ tăng từ 30 °C đến 78 °C (nhiệt độ sôi) trong 480 s. Nhiệt dung riêng của chất lỏng là
= 2500 J/(kg·K). ## 200*480/(.8*48)
- 2000 J/(kg·K).
- 4200 J/(kg·K).
- 1540 J/(kg·K).
> c = 96 000 : (0,8 · 48) = 2500 J/(kg·K).
? Một chất lỏng 0,8 kg đang sôi nhận nhiệt với công suất 200 W, sau 3600 s thì hóa hơi hết. Nhiệt hóa hơi riêng của chất lỏng là
= 0,9·10⁶ J/kg. ## 200*3600/.8
- 0,72·10⁶ J/kg.
- 0,58·10⁶ J/kg.
- 2,26·10⁶ J/kg.
> L = 720 000 : 0,8 = 9·10⁵ J/kg.
? Phải trộn nước sôi 100 °C với nước 25 °C theo tỉ lệ khối lượng nào để được nước 40 °C?
= 1 : 4. 
- 1 : 3.
- 2 : 5.
- 4 : 1.
> m₁ · 60 = m₂ · 15 nên m₁ : m₂ = 1 : 4.
?ds Một bếp điện 1200 W đun 2 kg nước trong ấm nhôm 0,5 kg từ 25 °C. Sau 11 phút nước sôi. c nước 4200, c nhôm 880 J/(kg·K).
+ Nhiệt lượng ấm và nước nhận được là 663 kJ. > (2 · 4200 + 0,5 · 880) · 75 = 663 000 J. ## (8400+440)*75==663000
+ Điện năng tiêu thụ là 792 kJ. > 1200 · 660 = 792 000 J. ## 1200*660==792000
+ Hiệu suất đun khoảng 84%. > 663 : 792 ≈ 0,84. ## abs(663/792-.84)<.005
- Nhiệt lượng hao phí là 663 kJ. > 792 − 663 = 129 kJ. ## 792-663==663
?ds Đồ thị biểu diễn nhiệt độ của 1 kg một chất theo nhiệt lượng nhận được.{{do_thi2([(DO, "", [(0, 20), (60, 120), (160, 120), (240, 240)])], "Q (kJ)", "t (°C)", (0, 280, 40), (0, 280, 40))}}
+ Nhiệt độ nóng chảy của chất là 120 °C. > Đoạn nằm ngang.
+ Nhiệt nóng chảy riêng là 1,0·10⁵ J/kg. > (160 − 60) kJ cho 1 kg. ## (160-60)*1000==1e5
- Nhiệt dung riêng ở thể rắn lớn hơn ở thể lỏng. > Thể rắn 60 000 : 100 = 600, thể lỏng 80 000 : 120 ≈ 667 J/(kg·K). ## 600>667
- Khi đã nhận 100 kJ, chất ở thể lỏng hoàn toàn. > Mới nóng chảy được 40%.
?ds Khí trong xilanh thực hiện hai quá trình liên tiếp: (1) nhận nhiệt 500 J ở thể tích không đổi; (2) dãn nở không trao đổi nhiệt, thực hiện công 300 J.
+ Trong quá trình (1), nội năng tăng 500 J. > A = 0 nên ΔU = Q.
+ Trong quá trình (2), nội năng giảm 300 J. > Q = 0 nên ΔU = −300 J.
- Sau cả hai quá trình, nội năng tăng 800 J. > Tăng 500 − 300 = 200 J. ## 500-300==800
- Trong quá trình (2), nhiệt độ khí tăng. > Nội năng giảm nên khí lạnh đi.
?so Ấm nhôm 400 g chứa 1,2 kg nước ở 25 °C. Cần bao nhiêu kilôjun để đun sôi nước? c nhôm 880, c nước 4200 J/(kg·K). | 404.4 | kJ
> (0,4 · 880 + 1,2 · 4200) · 75 = 5392 · 75 = 404 400 J = 404,4 kJ.
?so Thả 0,5 kg đồng ở 120 °C (c = 380 J/(kg·K)) vào 0,5 kg nước ở 20 °C (c = 4200 J/(kg·K)). Nhiệt độ cân bằng bằng bao nhiêu độ C (làm tròn đến hàng phần mười)? | round((380*120+4200*20)/4580,1) | °C
> t = (380 · 120 + 4200 · 20) : (380 + 4200) = 129 600 : 4580 ≈ 28,3 °C.
?so Khí trong xilanh nhận công 250 J và nội năng tăng 180 J. Nhiệt lượng khí truyền ra ngoài bằng bao nhiêu jun? | 70 | J
> Q = 180 − 250 = −70 J, khí truyền ra ngoài 70 J.
?so Cần bao nhiêu kilôjun để biến 0,5 kg nước đá ở 0 °C thành nước ở 60 °C? λ = 3,34·10⁵ J/kg, c = 4200 J/(kg·K). | 293 | kJ
> 0,5 · 3,34·10⁵ + 0,5 · 4200 · 60 = 167 000 + 126 000 = 293 000 J = 293 kJ.
# vd | Vận dụng, nâng cao | Nâng cao | 45
? Một ô tô 1500 kg chạy đều trên đường dốc xuống, cứ 1 km hạ độ cao 40 m. Để giữ tốc độ không đổi, phanh và lực cản biến cơ năng thành nhiệt. Trên 1 km nhiệt tỏa ra là bao nhiêu? Lấy g = 10 m/s².
= 600 kJ. ## 1500*10*40/1000
- 60 kJ.
- 1500 kJ.
- 15 000 kJ.
> Động năng không đổi nên nhiệt bằng độ giảm thế năng mgh = 600 000 J.
? Cần bao nhiêu nước đá 0 °C để hạ nhiệt độ 0,5 kg nước từ 30 °C xuống 10 °C, nước đá tan hết?
= 112 g. ## .5*4200*20/(3.34e5+42000)*1000
- 126 g.
- 200 g.
- 56 g.
> m(3,34·10⁵ + 4200 · 10) = 0,5 · 4200 · 20 = 42 000 J nên m ≈ 0,112 kg.
? Bếp cung cấp nhiệt đều. Nồi nước từ 20 °C đến sôi mất 10 phút. Kể từ lúc sôi đến khi nước cạn hết mất khoảng (bỏ qua nồi và mất nhiệt)
= 67 phút. ## 2.26e6/(4200*80)*10
- 10 phút.
- 54 phút.
- 125 phút.
> Tỉ số nhiệt lượng 2,26·10⁶ : (4200 · 80) ≈ 6,7 nên thời gian khoảng 67 phút.
? Ba chất lỏng không hòa lẫn, khối lượng bằng nhau, nhiệt dung riêng 2000, 4000, 2500 J/(kg·K), nhiệt độ 20 °C, 40 °C, 60 °C. Nhiệt độ cân bằng khi trộn là
= 41,2 °C. ## (2000*20+4000*40+2500*60)/8500
- 40,0 °C.
- 45,0 °C.
- 38,5 °C.
> (40 000 + 160 000 + 150 000) : 8500 ≈ 41,2 °C.
?ds Một bình cách nhiệt chứa 0,3 kg nước đá và 0,5 kg nước, tất cả ở 0 °C. Dẫn vào bình 0,04 kg hơi nước 100 °C. λ = 3,34·10⁵ J/kg, L = 2,26·10⁶ J/kg, c = 4200 J/(kg·K).
+ Nhiệt lượng cần để nước đá tan hết là 100,2 kJ. > 0,3 · 334 = 100,2. ## abs(.3*334-100.2)<1e-9
+ Hơi nước ngưng tụ và nguội đến 0 °C tỏa ra 107,2 kJ. > 0,04 · 2260 + 0,04 · 4,2 · 100 = 90,4 + 16,8. ## abs(.04*2260+.04*420-107.2)<1e-9
+ Nhiệt độ cuối khoảng 2 °C. > (107 200 − 100 200) : (0,84 · 4200) ≈ 2,0 °C. ## abs(7000/3528-2)<.05
- Khối lượng nước cuối cùng là 0,8 kg. > 0,3 + 0,5 + 0,04 = 0,84 kg. ## .3+.5+.04==.8
?ds Một hệ thống năng lượng mặt trời có tấm thu 3 m², nhận 800 W trên mỗi mét vuông, hiệu suất 60%, đun 100 kg nước từ 25 °C.
+ Công suất có ích là 1440 W. > 3 · 800 · 0,6. ## abs(3*800*.6-1440)<1e-9
+ Sau 5 giờ nước nóng thêm khoảng 62 °C. > 1440 · 18 000 : 420 000 ≈ 61,7 °C. ## abs(1440*18000/420000-61.7)<.1
- Để nước tới 60 °C cần khoảng 1 giờ. > 100 · 4200 · 35 : 1440 ≈ 10 208 s, khoảng 2,8 giờ. ## abs(100*4200*35/1440/3600-1)<.1
- Nếu chỉ tăng gấp đôi khối lượng nước thì độ tăng nhiệt độ sau 5 giờ cũng tăng gấp đôi. > Giảm còn một nửa.
?so Một bếp đun ấm nhôm 500 g chứa 1,6 kg nước ở 20 °C. Sau 30 phút có 15% lượng nước hóa hơi ở 100 °C. Hiệu suất 70%. Công suất bếp bằng bao nhiêu oát (làm tròn đến hàng đơn vị)? c nhôm 880, c nước 4200 J/(kg·K), L = 2,26·10⁶ J/kg. | round((.5*880*80+1.6*4200*80+.24*2.26e6)/.7/1800) | W
> Q có ích = 35 200 + 537 600 + 542 400 = 1 115 200 J; toàn phần 1 593 143 J; P = 1 593 143 : 1800 ≈ 885 W.
?so Một thác nước cao 126 m. Nếu toàn bộ cơ năng của nước chuyển thành nội năng của nước thì nhiệt độ nước ở chân thác cao hơn ở đỉnh bao nhiêu độ C? g = 10 m/s², c = 4200 J/(kg·K). | 0.3 | °C
> gh/c = 1260 : 4200 = 0,3 °C.
?so Dùng máy khoan công suất 500 W khoan khối nhôm 1 kg trong 88 s, 80% năng lượng làm nóng khối nhôm, c = 880 J/(kg·K). Nhiệt độ khối nhôm tăng bao nhiêu độ C? | 40 | °C
> 0,8 · 500 · 88 = 35 200 J; 35 200 : 880 = 40 °C.
?tl Một bình cách nhiệt chứa 0,4 kg nước ở 20 °C. Thả vào bình 0,1 kg nước đá ở −10 °C. Tính nhiệt độ và khối lượng các thành phần khi cân bằng. c nước 4200, c nước đá 2100 J/(kg·K), λ = 3,34·10⁵ J/kg.
> Nước nguội đến 0 °C tỏa: 0,4 · 4200 · 20 = 33 600 J. Nước đá nóng đến 0 °C thu: 0,1 · 2100 · 10 = 2100 J. Còn lại 31 500 J, trong khi để tan hết cần 0,1 · 3,34·10⁵ = 33 400 J. Vậy nước đá không tan hết, nhiệt độ cuối 0 °C. Nước đá tan: 31 500 : 334 000 ≈ 0,094 kg. Còn khoảng 0,006 kg nước đá và 0,494 kg nước.
?tl Muốn có nước ấm 35 °C để pha sữa từ nước sôi 100 °C và nước ở 25 °C. Cần 300 g nước ấm. Tính khối lượng mỗi loại và nêu lí do thực tế nước pha được thường có nhiệt độ thấp hơn một chút.
> Gọi m là khối lượng nước sôi: m(100 − 35) = (300 − m)(35 − 25), suy ra 75m = 3000, m = 40 g nước sôi và 260 g nước 25 °C. Thực tế thấp hơn vì bình, cốc và không khí thu một phần nhiệt, nước sôi cũng nguội bớt khi rót.
""")
