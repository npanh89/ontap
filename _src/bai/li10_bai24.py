from ly10 import bai
B = bai(24, "Công suất", "⏱️", """
⏱️ | Khái niệm công suất | Tốc độ sinh công: 𝒫 = A/t
🏎️ | Công suất, lực và tốc độ | 𝒫 = F·v khi lực cùng hướng chuyển động
🔌 | Đơn vị | W, kW, mã lực; phân biệt kW và kWh
⚙️ | Vận dụng | Hộp số xe, máy bơm, cần cẩu
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Ai làm việc nhanh hơn?
Anh Hùng và anh Dũng cùng kéo gạch lên tầng bằng ròng rọc. Anh Hùng thực hiện công 4 800 J trong 40 s, anh Dũng thực hiện công 6 000 J trong 60 s.
: a) Trong 1 giây, anh Hùng thực hiện công [[120 J|100 J|80 J]], anh Dũng thực hiện công [[100 J|120 J|150 J]]. ~~ 4800/40==120 and 6000/60==100
: b) Người thực hiện công nhiều hơn là [[anh Dũng|anh Hùng]], người thực hiện công nhanh hơn là [[anh Hùng|anh Dũng]].
@ Hoạt động 2. Khái niệm công suất
: a) Công suất đặc trưng cho [[tốc độ sinh công|độ lớn của công|độ lớn của lực]], được đo bằng công sinh ra trong [[một đơn vị thời gian|một đơn vị quãng đường|toàn bộ thời gian]].
: b) Công thức: $\mathcal P = \dfrac{A}{t}$, với A tính bằng J, t tính bằng [[s|phút|giờ]], 𝒫 tính bằng [[W|J|N]].
: c) 1 W = [[1 J/s|1 J·s|1 N/s]]; 1 kW = [[1 000 W|100 W|3 600 W]]; 1 MW = [[1 000 000 W|1 000 W|10 000 W]].
! 1 mã lực (HP) ≈ 746 W; 1 mã lực (CV) ≈ 736 W.
@ Hoạt động 3. Liên hệ giữa công suất với lực và tốc độ
: a) Khi lực F không đổi cùng hướng với chuyển động thẳng: $\mathcal P = \dfrac{A}{t} = \dfrac{F \cdot s}{t}$, suy ra 𝒫 = [[F·v|F/v|v/F]].
: b) Nếu v là tốc độ trung bình thì 𝒫 là công suất [[trung bình|tức thời]]; nếu v là tốc độ tức thời thì 𝒫 là công suất [[tức thời|trung bình]].
: c) Khi công suất động cơ giữ không đổi, muốn lực kéo tăng thì phải [[giảm|tăng|giữ nguyên]] tốc độ. Vì vậy xe lên dốc phải về [[số nhỏ|số lớn]].
@ Hoạt động 4. kW và kWh
% Đơn vị công suất | Đơn vị công (năng lượng)
* W :: Đơn vị công suất
* kWh :: Đơn vị công (năng lượng)
* HP :: Đơn vị công suất
* J :: Đơn vị công (năng lượng)
* W·s :: Đơn vị công (năng lượng)
* N·m/s :: Đơn vị công suất
@@ II. Luyện tập
@ Bài 1. Cần cẩu
Cần cẩu nâng đều kiện hàng 600 kg lên cao 10 m trong 30 s. Lấy g = 10 m/s².
: a) Công của lực nâng là [[60 000 J|6 000 J|18 000 J]]. ~~ 600*10*10==60000
: b) Công suất trung bình của lực nâng là [[2 000 W|200 W|1 800 000 W]]. ~~ 60000/30==2000
: c) Tốc độ nâng khoảng [[0,33 m/s|3 m/s|0,30 m/s]]. ~~ gan(10/30,.333)
@w Bài 2. Trình bày lời giải
Ô tô chạy thẳng đều với tốc độ 72 km/h, lực kéo của động cơ 1 500 N. Tính công suất của lực kéo và công mà lực kéo thực hiện trong 1 phút.
> v = 72 km/h = 20 m/s.<br>$\mathcal P = F v = 1\,500 \cdot 20 = 30\,000$ W = 30 kW.<br>$A = \mathcal P t = 30\,000 \cdot 60 = 1\,800\,000$ J = 1 800 kJ.
@@ III. Vận dụng
@w Bài 3. Đo công suất của em khi lên cầu thang
Hãy đề xuất cách đo công suất trung bình của em khi đi bộ lên cầu thang: cần dụng cụ gì, đo đại lượng nào, tính ra sao?
> Dụng cụ: cân, thước dây, đồng hồ bấm giờ. Đo khối lượng m của em; đo độ cao mỗi bậc nhân số bậc để có độ cao h; đo thời gian t đi lên.<br>Công để nâng cơ thể: A = mgh; công suất trung bình $\mathcal P = \dfrac{mgh}{t}$.<br>Ví dụ m = 50 kg, h = 6 m, t = 15 s, g = 10 m/s²: $\mathcal P = 3\,000 : 15 = 200$ W. ~~ 50*10*6/15==200
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Đại lượng đặc trưng cho tốc độ sinh công là
= công suất
- công ;; lực ;; năng lượng
> Công suất là công thực hiện trong một đơn vị thời gian.
? Công thức tính công suất trung bình là
= $\mathcal P = \dfrac{A}{t}$
- $\mathcal P = A t$ ;; $\mathcal P = \dfrac{t}{A}$ ;; $\mathcal P = \dfrac{A}{s}$
> A là công (J), t là thời gian (s).
? Đơn vị nào <b>không</b> phải đơn vị công suất?
= kWh
- W ;; J/s ;; HP
> kWh là đơn vị công (năng lượng).
? 1 mã lực (HP) xấp xỉ bằng
= 746 W
- 1 000 W ;; 476 W ;; 74,6 W
> 1 HP ≈ 746 W.
? Một máy thực hiện công 9 000 J trong 1 phút. Công suất của máy là
= 150 W ~~ 9000/60
- 9 000 W ;; 540 000 W ;; 15 W
> 𝒫 = 9 000 : 60 = 150 W.
? Động cơ công suất 2 kW hoạt động trong 5 s thực hiện được công
= 10 000 J ~~ 2000*5
- 10 J ;; 400 J ;; 2 500 J
> A = 2 000 · 5 = 10 000 J.
? Khi lực F cùng hướng với vận tốc v, công suất tức thời của lực là
= $\mathcal P = Fv$
- $\mathcal P = \dfrac{F}{v}$ ;; $\mathcal P = Fv^2$ ;; $\mathcal P = \dfrac{v}{F}$
> Từ A = F·s suy ra 𝒫 = F·v.
? Lực kéo 400 N làm xe chạy đều với tốc độ 5 m/s cùng hướng lực. Công suất của lực kéo là
= 2 000 W ~~ 400*5
- 80 W ;; 405 W ;; 10 000 W
> 𝒫 = 400 · 5 = 2 000 W.
? Máy A và máy B thực hiện cùng một công, máy A mất thời gian bằng một nửa máy B. Công suất của máy A
= gấp 2 lần máy B
- bằng một nửa máy B ;; bằng máy B ;; gấp 4 lần máy B
> Công như nhau, công suất tỉ lệ nghịch với thời gian.
? Ô tô khi lên dốc thường chuyển về số nhỏ để
= giảm tốc độ, tăng lực kéo
- tăng tốc độ, giảm lực kéo ;; tăng cả tốc độ và lực kéo ;; giảm cả tốc độ và lực kéo
> Với công suất gần như không đổi, F = 𝒫/v nên v giảm thì F tăng.
? 0,5 kW bằng
= 500 W ~~ .5*1000
- 50 W ;; 5 000 W ;; 1 800 W
> 1 kW = 1 000 W.
? Một bóng đèn ghi 20 W. Số đó cho biết khi đèn sáng bình thường
= mỗi giây đèn tiêu thụ 20 J điện năng
- mỗi giờ đèn tiêu thụ 20 J điện năng ;; đèn chỉ sáng được 20 giây ;; mỗi giây đèn tạo ra 20 W quang năng
> 20 W = 20 J/s.
? Một học sinh kéo đều gàu nước nặng 60 N từ giếng sâu 6 m trong 30 s. Công suất của lực kéo là
= 12 W ~~ 60*6/30
- 360 W ;; 10 W ;; 300 W
> A = 360 J; 𝒫 = 360 : 30 = 12 W.
? Một động cơ 1 500 W chạy liên tục trong 2 giờ, điện năng tiêu thụ là
= 3 kWh ~~ 1.5*2
- 0,75 kWh ;; 3 000 kWh ;; 750 kWh
> 1,5 kW · 2 h = 3 kWh.
? Công suất của dòng người, máy móc nào sau đây lớn nhất?
= Động cơ tên lửa đẩy khi rời bệ phóng
- Người đi bộ ;; Động cơ xe máy ;; Quạt bàn
> Tên lửa sinh công cực lớn trong thời gian rất ngắn.
?ds Xét khái niệm công suất.
- Máy nào thực hiện công lớn hơn thì công suất lớn hơn. > Còn phụ thuộc thời gian.
+ Công suất là đại lượng vô hướng. > Là thương của công và thời gian.
+ 1 W = 1 N·m/s. > 1 J = 1 N·m.
- kWh là đơn vị đo công suất. > kWh đo năng lượng.
?ds Máy tời kéo đều vật 200 kg lên cao 12 m trong 40 s, g = 10 m/s².
+ Lực kéo bằng 2 000 N. > Kéo đều: F = mg. ~~ 200*10==2000
+ Công của lực kéo là 24 kJ. > 2 000 · 12 = 24 000 J. ~~ 2000*12==24000
- Công suất trung bình của lực kéo là 960 W. > 24 000 : 40 = 600 W. ~~ 24000/40==960
+ Nếu kéo trong 20 s thì công suất tăng gấp đôi. > Cùng công, thời gian giảm một nửa.
?ds Một xe máy chạy thẳng đều 36 km/h, lực kéo 200 N.
+ Tốc độ của xe là 10 m/s. > 36 : 3,6.
+ Công suất của lực kéo là 2 kW. > 200 · 10 = 2 000 W. ~~ 200*10==2000
- Trong 10 s, lực kéo thực hiện công 2 000 J. > 2 000 · 10 = 20 000 J. ~~ 2000*10==2000
+ Lực cản tác dụng lên xe có độ lớn 200 N. > Xe chạy thẳng đều nên hợp lực bằng 0.
?so Một máy thực hiện công 45 kJ trong 1,5 phút. Tính công suất của máy. | 45000/90 | W
> 𝒫 = 45 000 : 90 = 500 W.
?so Động cơ có công suất 3 kW. Cần bao nhiêu giây để thực hiện công 60 kJ? | 60/3 | s
> t = 60 000 : 3 000 = 20 s.
?tl Nêu ý nghĩa vật lí của công suất, viết công thức và đơn vị. Vì sao cần có đại lượng này bên cạnh công?
> Công suất đặc trưng cho tốc độ sinh công, $\mathcal P = \dfrac{A}{t}$, đơn vị W (1 W = 1 J/s).<br>Hai máy có thể thực hiện cùng một công nhưng trong thời gian khác nhau; công không cho biết máy nào làm việc nhanh hơn nên cần công suất để so sánh.
?tl Một người khối lượng 60 kg đi bộ lên cầu thang cao 9 m trong 27 s. Lấy g = 10 m/s². Tính công suất trung bình để nâng cơ thể.
> A = mgh = 60 · 10 · 9 = 5 400 J; 𝒫 = 5 400 : 27 = 200 W. ~~ 5400/27==200
# lt | Luyện tập tổng hợp | Trung bình | 40
? Ô tô có công suất 90 kW chạy đều với tốc độ 108 km/h. Lực kéo của động cơ là
= 3 000 N ~~ 90000/30
- 833 N ;; 2 700 N ;; 300 N
> v = 30 m/s; F = 90 000 : 30 = 3 000 N.
? Máy bơm đưa 6 m³ nước lên bể cao 15 m trong 30 phút; khối lượng riêng của nước 1 000 kg/m³, g = 10 m/s². Công suất có ích của máy bơm là
= 500 W ~~ 6000*10*15/1800
- 30 000 W ;; 50 W ;; 900 W
> A = 6 000 · 10 · 15 = 900 000 J; t = 1 800 s.
? Một xe khối lượng 1 000 kg tăng tốc đều từ nghỉ đến 20 m/s trong 10 s, bỏ qua lực cản. Công suất trung bình của lực kéo là
= 20 kW ~~ 1000*2*(.5*2*100)/10/1000
- 40 kW ;; 2 kW ;; 200 kW
> a = 2 m/s²; F = 2 000 N; s = 100 m; A = 200 000 J; 𝒫 = 20 000 W.
? Cũng với xe ở câu trên, công suất tức thời của lực kéo tại thời điểm t = 10 s là
= 40 kW ~~ 2000*20/1000
- 20 kW ;; 10 kW ;; 80 kW
> 𝒫 = F·v = 2 000 · 20 = 40 000 W, gấp đôi công suất trung bình.
? Một động cơ 2 HP (1 HP = 746 W) làm việc trong 10 phút, công thực hiện được là
= 895,2 kJ ~~ 2*746*600/1000
- 14,92 kJ ;; 89,52 kJ ;; 447,6 kJ
> 1 492 · 600 = 895 200 J.
? Lực kéo 500 N xiên góc 60° so với phương ngang kéo xà lan đi thẳng với tốc độ 2 m/s. Công suất của lực kéo là
= 500 W ~~ 500*2*cd(60)
- 1 000 W ;; 866 W ;; 250 W
> 𝒫 = F·v·cos α = 500 · 2 · 0,5 = 500 W.
? Đồ thị công A theo thời gian t của hai máy như hình. Nhận xét đúng là
{{dt([("d","Máy 1",[(0,0),(4,800)]),("x","Máy 2",[(0,0),(8,800)])],"t (s)","A (J)",(0,8,2),(0,1000,200),w=360)}}
= Công suất máy 1 gấp đôi máy 2
- Công suất hai máy bằng nhau ;; Công suất máy 2 gấp đôi máy 1 ;; Công suất máy 1 là 800 W
> Máy 1: 800 : 4 = 200 W; máy 2: 800 : 8 = 100 W. ~~ 800/4==2*(800/8)
? Giữ nguyên công suất động cơ, xe máy chạy 40 km/h thì lực kéo 300 N. Khi chạy 60 km/h lực kéo là
= 200 N ~~ 300*40/60
- 450 N ;; 300 N ;; 100 N
> F·v không đổi: 300 · 40 = F · 60.
? Một thang máy khối lượng tổng 1 000 kg đi lên đều 3 m/s, g = 10 m/s², lực cản 500 N. Công suất của động cơ kéo là
= 31,5 kW ~~ (10000+500)*3/1000
- 30 kW ;; 28,5 kW ;; 3,5 kW
> F = 10 000 + 500 = 10 500 N; 𝒫 = 10 500 · 3 = 31 500 W.
? Trái tim người bình thường sinh công khoảng 1 J mỗi nhịp, mỗi phút đập 72 nhịp. Công suất trung bình của tim là
= 1,2 W ~~ 72/60
- 72 W ;; 0,83 W ;; 4 320 W
> 72 J trong 60 s.
?ds Ô tô 1 500 kg chạy đều 54 km/h trên đường ngang, lực cản 600 N; sau đó lên dốc nghiêng 5% (sin α = 0,05) với cùng tốc độ, lực cản không đổi, g = 10 m/s².
+ Công suất lực kéo trên đường ngang là 9 kW. > 600 · 15 = 9 000 W. ~~ 600*15==9000
+ Lực kéo khi lên dốc là 1 350 N. > 600 + 15 000 · 0,05 = 1 350 N. ~~ gan(600+750,1350)
- Công suất lực kéo khi lên dốc là 18 kW. > 1 350 · 15 = 20 250 W. ~~ gan(1350*15,18000)
- Nếu động cơ chỉ đạt công suất 9 kW thì xe vẫn lên dốc với tốc độ 54 km/h. > Khi đó tốc độ đều tối đa là 9 000 : 1 350 ≈ 6,7 m/s.
?ds Hai máy bơm: máy 1 công suất 400 W, máy 2 công suất 1 kW, cùng bơm một lượng nước lên cùng độ cao, coi toàn bộ công suất là có ích.
+ Công hai máy thực hiện bằng nhau. > Cùng khối lượng nước, cùng độ cao.
+ Thời gian máy 1 gấp 2,5 lần máy 2. > 1 000 : 400 = 2,5. ~~ 1000/400==2.5
- Máy 2 tiêu thụ năng lượng gấp 2,5 lần máy 1. > Công như nhau nên năng lượng như nhau.
+ Nếu máy 1 mất 25 phút thì máy 2 mất 10 phút. > 25 : 2,5 = 10. ~~ 25/2.5==10
?so Cần cẩu công suất 5 kW nâng đều vật 1 000 kg lên cao 20 m, g = 10 m/s². Tính thời gian nâng (toàn bộ công suất dùng để nâng vật). | 1000*10*20/5000 | s
> A = 200 000 J; t = 200 000 : 5 000 = 40 s.
?so Xe đạp và người có tổng khối lượng 80 kg chạy đều 18 km/h, lực cản 24 N. Tính công suất của người đạp. | 24*5 | W
> v = 5 m/s; 𝒫 = 24 · 5 = 120 W.
?so Tàu thủy chạy đều, động cơ có công suất kéo 300 kW, tốc độ 36 km/h. Tính lực kéo theo kN. | 300/10 | kN
> F = 300 000 : 10 = 30 000 N = 30 kN.
?so Điều hòa công suất 900 W dùng 8 giờ mỗi ngày trong 30 ngày. Tính điện năng tiêu thụ. | .9*8*30 | kWh
> 0,9 · 8 · 30 = 216 kWh.
?tl Một động cơ kéo thùng hàng 100 kg trên sàn ngang, hệ số ma sát trượt 0,3, với tốc độ không đổi 0,5 m/s, g = 10 m/s². a) Tính công suất của lực kéo ngang. b) Nếu động cơ có công suất kéo tối đa 300 W thì kéo đều được với tốc độ lớn nhất bao nhiêu?
> a) F = μmg = 0,3 · 1 000 = 300 N; 𝒫 = 300 · 0,5 = 150 W.<br>b) v = 300 : 300 = 1 m/s. ~~ gan(.3*1000*.5,150)
?tl Một vận động viên cử tạ nâng tạ 120 kg lên cao 2 m trong 1,6 s; một công nhân chuyển 120 kg gạch lên cao 2 m trong 1 phút. So sánh công và công suất của hai người, g = 10 m/s².
> Công của hai người bằng nhau: A = 1 200 · 2 = 2 400 J.<br>Vận động viên: 2 400 : 1,6 = 1 500 W. Công nhân: 2 400 : 60 = 40 W.<br>Công suất của vận động viên lớn gấp 37,5 lần vì thực hiện cùng công trong thời gian ngắn hơn nhiều. ~~ gan(1500/40,37.5)
# nc | Bài tập vận dụng | Nâng cao | 35
? Ô tô 2 000 kg, công suất động cơ không đổi 60 kW, lực cản 1 000 N. Khi tốc độ là 20 m/s, gia tốc của xe là
= 1 m/s² ~~ (60000/20-1000)/2000
- 1,5 m/s² ;; 0,5 m/s² ;; 3 m/s²
> F = 60 000 : 20 = 3 000 N; a = (3 000 − 1 000) : 2 000 = 1 m/s².
? Cũng xe ở câu trên, tốc độ lớn nhất trên đường ngang (lực cản không đổi) là
= 60 m/s ~~ 60000/1000
- 20 m/s ;; 30 m/s ;; 120 m/s
> Khi tốc độ cực đại, F = F<sub>cản</sub>: v = 60 000 : 1 000 = 60 m/s.
? Lực cản không khí tỉ lệ với bình phương tốc độ. Khi tốc độ tăng gấp đôi (chạy đều), công suất để thắng lực cản này tăng
= 8 lần ~~ 2**3
- 2 lần ;; 4 lần ;; 16 lần
> 𝒫 = F·v tỉ lệ với v³.
? Vật 2 kg rơi tự do từ nghỉ, g = 10 m/s². Công suất trung bình của trọng lực trong 2 s đầu và công suất tức thời ở cuối giây thứ 2 lần lượt là
= 200 W và 400 W ~~ 20*20/2
- 400 W và 200 W ;; 200 W và 200 W ;; 100 W và 400 W
> h = 20 m, A = 400 J, trung bình 200 W; v = 20 m/s, tức thời 20 · 20 = 400 W.
?ds Xe máy điện có pin dự trữ 1,8 kWh, chạy đều 36 km/h với lực cản 90 N; 75% điện năng của pin thành công của lực kéo.
+ Công suất của lực kéo là 900 W. > 90 · 10 = 900 W. ~~ 90*10==900
- Công suất điện lấy từ pin là 675 W. > 900 : 0,75 = 1 200 W. ~~ gan(900/.75,675)
+ Thời gian chạy tối đa là 1,5 giờ. > 1,8 kWh : 1,2 kW = 1,5 h. ~~ gan(1.8/1.2,1.5)
+ Quãng đường tối đa là 54 km. > 36 · 1,5. ~~ 36*1.5==54
?so Nước chảy từ độ cao 40 m xuống tua bin với lưu lượng 5 m³ mỗi giây, D = 1 000 kg/m³, g = 10 m/s². Tính công suất của trọng lực theo MW. | 5000*10*40/1e6 | MW
> Mỗi giây 5 000 kg nước: 5 000 · 10 · 40 = 2 000 000 J, tức 𝒫 = 2 MW.
?so Một người chạy lên cầu thang với công suất 420 W, khối lượng 56 kg, g = 10 m/s². Sau 12 s người đó lên cao bao nhiêu mét? | 420*12/560 | m
> A = 420 · 12 = 5 040 J; h = 5 040 : 560 = 9 m.
?tl Ô tô 1 200 kg có công suất kéo tối đa 72 kW. Lực cản không đổi 720 N, g = 10 m/s². a) Tính tốc độ tối đa trên đường ngang. b) Tính tốc độ tối đa khi lên dốc có sin α = 0,09. c) Giải thích vì sao khi lên dốc xe chạy chậm lại.
> a) v = 72 000 : 720 = 100 m/s (trên thực tế lực cản tăng theo tốc độ nên không đạt được).<br>b) F = 720 + 12 000 · 0,09 = 1 800 N; v = 72 000 : 1 800 = 40 m/s.<br>c) Khi lên dốc phải thêm lực để thắng thành phần trọng lực dọc dốc; công suất có giới hạn nên F tăng thì v giảm. ~~ gan(72000/(720+1080),40)
?tl Vì sao khi bắt đầu chuyển bánh, người lái xe để số 1, còn khi chạy nhanh trên đường bằng lại để số cao?
> Lúc khởi hành cần lực kéo lớn để tạo gia tốc và thắng ma sát, tốc độ còn nhỏ; với công suất động cơ cho trước, F = 𝒫/v nên để số 1 cho tốc độ nhỏ, lực kéo lớn. Khi chạy đều trên đường bằng chỉ cần lực kéo cân bằng lực cản, để số cao thì lực kéo nhỏ nhưng tốc độ lớn, máy chạy êm và đỡ tốn nhiên liệu.
""")
