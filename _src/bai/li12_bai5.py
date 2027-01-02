from li12 import bai
B = bai(5, "Nhiệt nóng chảy riêng", "🫠", """
🧮 | Hệ thức Q = λm | Nhiệt lượng làm vật nóng chảy hoàn toàn
🧊 | Nhiệt nóng chảy riêng | Ý nghĩa, đơn vị J/kg
🏭 | Ứng dụng | Đúc kim loại, chọn vật liệu, giữ lạnh
🔬 | Thực hành | Đo nhiệt nóng chảy riêng của nước đá
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Nhiệt lượng cần để vật nóng chảy
: a) Khi chất rắn kết tinh đang nóng chảy ở nhiệt độ nóng chảy, nó vẫn nhận nhiệt nhưng nhiệt độ [[không đổi|tăng|giảm]].
: b) Khối lượng nước đá càng lớn thì nhiệt lượng cần để làm nó tan hết ở 0 °C càng [[lớn|nhỏ]].
: c) Cùng khối lượng, nhiệt lượng làm nóng chảy hoàn toàn nước đá và chì ở nhiệt độ nóng chảy của chúng là [[khác nhau|bằng nhau]], vì nó còn phụ thuộc [[bản chất của chất|hình dạng của vật]].
@ Hoạt động 2. Nhiệt nóng chảy riêng
: a) Hệ thức: Q = [[λm|λ/m|mcΔT]].
: b) Nhiệt nóng chảy riêng của một chất là nhiệt lượng cần để làm [[1 kg|1 g|1 m³]] chất đó chuyển hoàn toàn từ thể rắn sang thể lỏng [[ở nhiệt độ nóng chảy|ở nhiệt độ bất kì|khi tăng thêm 1 K]].
: c) Đơn vị của λ là [[J/kg|J/(kg·K)|J·kg]].
: d) Nhiệt nóng chảy riêng của nước đá là 3,34·10⁵ J/kg: làm 2 kg nước đá ở 0 °C tan hết cần [[6,68·10⁵ J|1,67·10⁵ J|3,34·10⁵ J]].
@ Hoạt động 3. Nung một vật rắn đến khi nóng chảy hết
{{do_thi2([(DO, "", [(0, 0), (3, 60), (8, 60), (10, 90)])], "nhiệt lượng (kJ)", "t (°C)", (0, 10, 2), (0, 100, 20))}}
% Q = mcΔT (thể rắn) | Q = λm | Q = mcΔT (thể lỏng)
* Từ 0 kJ đến 3 kJ :: Q = mcΔT (thể rắn)
* Từ 3 kJ đến 8 kJ :: Q = λm
* Từ 8 kJ đến 10 kJ :: Q = mcΔT (thể lỏng)
: Nhiệt lượng làm vật nóng chảy hoàn toàn ở nhiệt độ nóng chảy là [[5 kJ|8 kJ|3 kJ|10 kJ]]. ## 8-3
@ Hoạt động 4. Thực hành đo nhiệt nóng chảy riêng của nước đá
{{do_thi2([(DO, "", [(0, 0), (500, 0), (900, 20)])], "τ (s)", "t (°C)", (0, 1000, 250), (-5, 25, 5), diem=[(500, 0, "M")])}}
: a) Cho nước đá và một ít nước ở 0 °C vào nhiệt lượng kế có dây điện trở. Nước đá nhận nhiệt từ [[dây điện trở|nhiệt kế|oát kế]], công suất đo bằng [[oát kế|nhiệt kế|cân điện tử]].
: b) Đoạn nằm ngang của đồ thị ứng với lúc [[nước đá đang tan|nước đang nóng lên]]. Điểm M ứng với lúc nước đá [[vừa tan hết|bắt đầu tan|bắt đầu sôi]].
: c) Với m là khối lượng nước đá, τ là thời gian đến điểm M, P là công suất trung bình: λ = [[Pτ/m|Pm/τ|m/(Pτ)]].
: d) Cần khuấy liên tục để [[nhiệt độ trong bình đồng đều|nước đá tan chậm|tăng công suất dây điện trở]].
! khi đông đặc, 1 kg chất tỏa ra nhiệt lượng đúng bằng nhiệt lượng nó thu vào khi nóng chảy, và nhiệt độ cũng không đổi.
@@ II. Vận dụng
@w Hoạt động 5. Nóng chảy đồng
Một lò nung công suất 20 kW, hiệu suất 50%, làm nóng chảy hoàn toàn 2 kg đồng có nhiệt độ ban đầu 30 °C. Biết đồng nóng chảy ở 1084 °C, nhiệt dung riêng 380 J/(kg·K), nhiệt nóng chảy riêng 1,80·10⁵ J/kg. Tính thời gian cần thiết.
> Nhiệt làm đồng nóng đến 1084 °C: Q₁ = 2 · 380 · 1054 = 801 040 J. Nhiệt làm đồng nóng chảy: Q₂ = 1,80·10⁵ · 2 = 360 000 J. Tổng Q = 1 161 040 J. Công suất có ích 10 000 W nên thời gian khoảng 116 s.
@w Hoạt động 6. Ướp lạnh bằng nước đá
Vì sao ướp cá bằng nước đá 0 °C giữ lạnh được lâu hơn nhiều so với ngâm trong cùng khối lượng nước 0 °C?
> Khi nhận nhiệt, mỗi kilôgam nước đá thu thêm 3,34·10⁵ J để tan hết mà nhiệt độ vẫn ở 0 °C. Nước 0 °C không có phần này, chỉ cần thu 4200 J là 1 kg nước đã nóng thêm 1 °C nên ấm lên nhanh.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Nhiệt lượng cần để làm vật rắn khối lượng m nóng chảy hoàn toàn ở nhiệt độ nóng chảy là
= $Q=\lambda m$.
- $Q=\dfrac{\lambda}{m}$.
- $Q=mc\Delta T$.
- $Q=\lambda m\Delta T$.
> λ là nhiệt nóng chảy riêng. Trong quá trình này nhiệt độ không đổi.
? Đơn vị của nhiệt nóng chảy riêng là
= J/kg.
- J/(kg·K).
- J.
- J/K.
> Suy ra từ λ = Q/m.
? Nhiệt nóng chảy riêng của một chất là nhiệt lượng cần để
= làm nóng chảy hoàn toàn 1 kg chất đó ở nhiệt độ nóng chảy.
- làm 1 kg chất đó nóng thêm 1 K.
- làm 1 kg chất đó nóng từ 0 °C đến nhiệt độ nóng chảy.
- làm nóng chảy một vật bất kì làm bằng chất đó.
> Định nghĩa ứng với 1 kg và tại nhiệt độ nóng chảy.
? Nhiệt nóng chảy riêng của nhôm là 4,00·10⁵ J/kg cho biết
= 1 kg nhôm ở nhiệt độ nóng chảy cần thu 4,00·10⁵ J để chuyển hết sang thể lỏng.
- nhôm nóng chảy ở 4,00·10⁵ °C.
- 1 kg nhôm cần 4,00·10⁵ J để nóng thêm 1 °C.
- 1 kg nhôm tỏa ra 4,00·10⁵ J khi nóng chảy.
> Khi nóng chảy vật thu nhiệt.
? Nhiệt lượng làm nóng chảy hoàn toàn 0,5 kg nước đá ở 0 °C, với λ = 3,34·10⁵ J/kg, là
= 1,67·10⁵ J. ## .5*3.34e5
- 6,68·10⁵ J.
- 3,34·10⁵ J.
- 1,67·10⁴ J.
> Q = 3,34·10⁵ · 0,5 = 1,67·10⁵ J.
? Cần 7,5·10⁴ J để làm nóng chảy hoàn toàn 3 kg chì ở nhiệt độ nóng chảy. Nhiệt nóng chảy riêng của chì là
= 0,25·10⁵ J/kg. ## 7.5e4/3
- 2,25·10⁵ J/kg.
- 7,5·10⁴ J/kg.
- 0,4·10⁵ J/kg.
> λ = 7,5·10⁴ : 3 = 2,5·10⁴ J/kg = 0,25·10⁵ J/kg.
? Nhiệt nóng chảy riêng phụ thuộc vào
= bản chất của chất.
- khối lượng của vật.
- nhiệt lượng cung cấp.
- thời gian đun.
> λ đặc trưng cho chất.
? Trong quá trình nóng chảy của chất rắn kết tinh, nhiệt lượng nhận vào dùng để
= phá vỡ liên kết của mạng tinh thể.
- làm tăng động năng trung bình của các phân tử.
- làm tăng khối lượng của chất.
- làm tăng nhiệt độ của chất.
> Nhiệt độ không đổi nên động năng trung bình không đổi, thế năng phân tử tăng.
? Khi 1 kg nước ở 0 °C đông đặc hoàn toàn thành nước đá ở 0 °C thì nó
= tỏa ra 3,34·10⁵ J.
- thu vào 3,34·10⁵ J.
- không trao đổi nhiệt vì nhiệt độ không đổi.
- tỏa ra 4200 J.
> Nhiệt lượng tỏa ra khi đông đặc bằng nhiệt lượng thu vào khi nóng chảy.
? Trong thí nghiệm đo nhiệt nóng chảy riêng của nước đá bằng dây điện trở, công thức tính λ là
= $\lambda=\dfrac{P\tau}{m}$.
- $\lambda=\dfrac{Pm}{\tau}$.
- $\lambda=\dfrac{m}{P\tau}$.
- $\lambda=Pm\tau$.
> Nhiệt lượng dây tỏa ra Pτ dùng để làm tan khối lượng nước đá m.
? Dụng cụ nào KHÔNG cần khi đo nhiệt nóng chảy riêng của nước đá bằng nhiệt lượng kế có dây điện trở?
= Áp kế.
- Oát kế.
- Cân điện tử.
- Đồng hồ đo thời gian.
> Cần đo khối lượng, công suất, thời gian và theo dõi nhiệt độ.
? Các kim loại như đồng, chì thường được tạo hình bằng cách đúc vì
= có thể nóng chảy thành thể lỏng, rót vào khuôn rồi đông đặc theo hình dạng khuôn.
- chúng không bị nóng chảy.
- chúng có nhiệt nóng chảy riêng bằng 0.
- ở thể lỏng chúng có hình dạng riêng xác định.
> Chất lỏng có hình dạng của bình chứa.
? So với cùng khối lượng nước đá ở 0 °C, nước ở 0 °C có nội năng
= lớn hơn.
- nhỏ hơn.
- bằng nhau.
- bằng 0.
> Nước đá phải thu nhiệt λm mới chuyển thành nước ở cùng nhiệt độ.
? Để biến m kilôgam chất rắn ở nhiệt độ t₁ thành chất lỏng ở nhiệt độ nóng chảy t₂ cần nhiệt lượng
= $Q=mc(t_2-t_1)+\lambda m$.
- $Q=mc(t_2-t_1)$.
- $Q=\lambda m$.
- $Q=mc(t_2-t_1)-\lambda m$.
> Gồm nhiệt lượng nung nóng đến t₂ và nhiệt lượng nóng chảy.
?ds Xét 2 kg nước đá ở 0 °C, λ = 3,34·10⁵ J/kg.
+ Cần 668 kJ để nước đá tan hết. > 3,34·10⁵ · 2 = 668 000 J. ## 3.34e5*2==668000
- Trong khi tan, nhiệt độ của nước đá tăng dần. > Nhiệt độ giữ ở 0 °C.
+ Nếu chỉ cung cấp 167 kJ thì có 0,5 kg nước đá tan. > 167 000 : 334 000 = 0,5 kg. ## 167/334==.5
- Nước vừa tan có nội năng bằng nước đá ban đầu. > Nội năng tăng vì đã thu nhiệt.
?ds So sánh nhiệt dung riêng và nhiệt nóng chảy riêng.
+ Nhiệt dung riêng dùng khi vật thay đổi nhiệt độ mà không chuyển thể. > Q = mcΔT.
+ Nhiệt nóng chảy riêng dùng khi vật nóng chảy ở nhiệt độ không đổi. > Q = λm.
- Hai đại lượng có cùng đơn vị. > Đơn vị là J/(kg·K) và J/kg.
- Chất có nhiệt độ nóng chảy cao hơn luôn có nhiệt nóng chảy riêng lớn hơn. > Ví dụ nước đá nóng chảy ở 0 °C có λ = 3,34·10⁵ J/kg, lớn hơn của đồng (1,80·10⁵ J/kg) nóng chảy ở 1084 °C.
?ds Xét quá trình đúc một bức tượng đồng.
+ Đồng được nung đến nhiệt độ nóng chảy rồi tiếp tục thu nhiệt để chảy lỏng. > Gồm hai giai đoạn.
+ Khi đông đặc trong khuôn, đồng tỏa nhiệt ra khuôn. > Nhiệt tỏa ra là λm.
- Khi đông đặc, nhiệt độ của đồng giảm liên tục. > Nhiệt độ không đổi cho đến khi đông đặc hết.
- Khối lượng đồng tăng khi chuyển sang thể lỏng. > Khối lượng không đổi.
?tl Nêu định nghĩa, đơn vị của nhiệt nóng chảy riêng và viết công thức tính nhiệt lượng làm vật nóng chảy hoàn toàn.
> Nhiệt nóng chảy riêng λ của một chất là nhiệt lượng cần để làm 1 kg chất đó chuyển hoàn toàn từ thể rắn sang thể lỏng ở nhiệt độ nóng chảy. Đơn vị J/kg. Công thức Q = λm, với m là khối lượng (kg).
?tl Trình bày cách xác định nhiệt nóng chảy riêng của nước đá bằng nhiệt lượng kế có dây điện trở, oát kế, nhiệt kế, cân và đồng hồ.
> Cân khối lượng m nước đá ở 0 °C, cho vào nhiệt lượng kế cùng một ít nước ở 0 °C sao cho dây điện trở ngập. Bật nguồn, khuấy liên tục, cứ sau một khoảng thời gian ghi nhiệt độ t và công suất P. Vẽ đồ thị t theo thời gian τ: đoạn đầu nằm ngang ở 0 °C, đoạn sau đi lên. Kéo dài hai đoạn thẳng cắt nhau tại M, đọc thời gian τ khi nước đá vừa tan hết. Tính λ = Pτ/m với P là công suất trung bình.
# lt | Luyện tập: tính nhiệt lượng có chuyển thể | Trung bình | 45
? Nhiệt lượng để biến 1 kg nước đá ở −10 °C thành nước ở 0 °C là bao nhiêu? Biết c nước đá 2100 J/(kg·K), λ = 3,34·10⁵ J/kg.
= 355 kJ. ## (2100*10+3.34e5)/1000
- 334 kJ.
- 313 kJ.
- 21 kJ.
> Q = 1 · 2100 · 10 + 3,34·10⁵ · 1 = 355 000 J.
? Nhiệt lượng để biến 200 g nước đá 0 °C thành nước 20 °C là (λ = 3,34·10⁵ J/kg, c nước 4200 J/(kg·K))
= 83,6 kJ. ## (.2*3.34e5+.2*4200*20)/1000
- 66,8 kJ.
- 16,8 kJ.
- 50,0 kJ.
> 0,2 · 3,34·10⁵ + 0,2 · 4200 · 20 = 66 800 + 16 800 = 83 600 J.
? Đồ thị biểu diễn nhiệt độ của 0,5 kg một chất rắn theo nhiệt lượng nhận được. Nhiệt nóng chảy riêng của chất là{{do_thi2([(DO, "", [(0, 20), (20, 80), (70, 80), (90, 120)])], "Q (kJ)", "t (°C)", (0, 100, 20), (0, 140, 20))}}
= 1,0·10⁵ J/kg. ## 50e3/.5
- 1,4·10⁵ J/kg.
- 0,5·10⁵ J/kg.
- 1,8·10⁵ J/kg.
> Đoạn nằm ngang từ 20 kJ đến 70 kJ: Q = 50 kJ; λ = 50 000 : 0,5 = 1,0·10⁵ J/kg.
? Một chất rắn được đun nóng như sau: nhận 20 kJ thì nhiệt độ 0,5 kg chất tăng từ 20 °C đến nhiệt độ nóng chảy 80 °C. Nhiệt dung riêng của chất ở thể rắn gần bằng
= 667 J/(kg·K). ## 20000/(.5*60)
- 500 J/(kg·K).
- 333 J/(kg·K).
- 1000 J/(kg·K).
> c = 20 000 : (0,5 · 60) ≈ 667 J/(kg·K).
? Thả 100 g nước đá ở 0 °C vào cốc nước 30 °C. Để nước đá tan hết và nhiệt độ cuối là 0 °C, khối lượng nước trong cốc là
= 265 g. ## .1*3.34e5/(4200*30)*1000
- 100 g.
- 334 g.
- 133 g.
> m · 4200 · 30 = 0,1 · 3,34·10⁵ nên m ≈ 0,265 kg.
? Một máy làm đá lấy đi nhiệt lượng 200 W từ nước ở 0 °C. Thời gian để làm đông 1,2 kg nước 0 °C thành nước đá 0 °C là
= 2004 s. ## 1.2*3.34e5/200
- 1670 s.
- 4008 s.
- 1200 s.
> 1,2 · 3,34·10⁵ : 200 = 2004 s, khoảng 33 phút.
? Trong thí nghiệm đo λ của nước đá: m = 0,15 kg, công suất trung bình 50 W, đoạn nằm ngang của đồ thị kết thúc ở τ = 1020 s. Giá trị λ đo được là
= 3,4·10⁵ J/kg. ## 50*1020/.15
- 3,3·10⁴ J/kg.
- 7,7·10³ J/kg.
- 3,4·10⁶ J/kg.
> λ = 50 · 1020 : 0,15 = 3,4·10⁵ J/kg.
? Trong thí nghiệm đo λ của nước đá ở phòng 30 °C, nếu nước đá nhận thêm nhiệt từ môi trường mà ta không tính thì giá trị λ thu được
= nhỏ hơn giá trị thật.
- lớn hơn giá trị thật.
- đúng bằng giá trị thật.
- bằng 0.
> Nước đá tan nhanh hơn, thời gian τ ngắn hơn nên Pτ/m nhỏ hơn.
? Nhiệt nóng chảy riêng của sắt 2,77·10⁵ J/kg, của chì 0,25·10⁵ J/kg. Với cùng nhiệt lượng, khối lượng chì nóng chảy (ở nhiệt độ nóng chảy) gấp khối lượng sắt khoảng
= 11 lần. ## 2.77/.25
- 0,09 lần.
- 2,5 lần.
- 28 lần.
> Tỉ số khối lượng bằng 2,77 : 0,25 ≈ 11.
? Hai khối lượng nước đá bằng nhau ở 0 °C, một để trong phòng kín gió, một trước quạt trong phòng 30 °C. Khối đá trước quạt tan nhanh hơn vì
= nhận nhiệt từ không khí nhanh hơn.
- có nhiệt nóng chảy riêng nhỏ hơn.
- có nhiệt độ nóng chảy thấp hơn.
- có khối lượng giảm do gió thổi.
> λ và nhiệt độ nóng chảy như nhau, chỉ khác tốc độ trao đổi nhiệt.
? Dây chì được dùng làm cầu chì bảo vệ mạch điện vì chì
= nóng chảy ở nhiệt độ thấp và cần ít nhiệt lượng để nóng chảy.
- không dẫn điện.
- có nhiệt nóng chảy riêng rất lớn.
- không bao giờ nóng lên.
> Khi dòng điện quá lớn, dây chì nóng chảy nhanh và ngắt mạch.
? Một cục nước đá 0 °C có khối lượng 2 kg được thả vào thùng cách nhiệt chứa nước ở 0 °C. Sau một thời gian
= khối lượng nước đá không đổi.
- nước đá tan hết.
- nước đông đặc hết.
- nhiệt độ của nước giảm dưới 0 °C.
> Cùng nhiệt độ nên không có truyền nhiệt, không có nhiệt để nước đá tan.
?ds Một học sinh đo nhiệt nóng chảy riêng của nước đá: m = 0,12 kg nước đá ở 0 °C, công suất dây điện trở 40 W. Nhiệt độ theo thời gian như đồ thị.{{do_thi2([(DO, "", [(0, 0), (1000, 0), (1600, 24)])], "τ (s)", "t (°C)", (0, 1750, 250), (-5, 30, 5), diem=[(1000, 0, "M")])}}
+ Nước đá tan hết ở thời điểm 1000 s. > Ứng với điểm M, nhiệt độ bắt đầu tăng.
+ Nhiệt lượng cung cấp để nước đá tan là 40 kJ. > 40 · 1000 = 40 000 J. ## 40*1000==40000
+ Nhiệt nóng chảy riêng đo được khoảng 3,33·10⁵ J/kg. > 40 000 : 0,12 ≈ 3,33·10⁵ J/kg. ## abs(40000/.12-3.33e5)<1e3
- Đồ thị nằm ngang chứng tỏ dây điện trở không tỏa nhiệt trong 1000 s đầu. > Dây vẫn tỏa nhiệt, nhiệt này làm nước đá tan.
?ds Cho 0,2 kg nước đá ở 0 °C vào 0,8 kg nước ở 50 °C trong bình cách nhiệt. λ = 3,34·10⁵ J/kg, c = 4200 J/(kg·K).
+ Nhiệt lượng làm nước đá tan hết là 66,8 kJ. > 0,2 · 3,34·10⁵ = 66 800 J. ## abs(.2*3.34e5-66800)<1e-6
+ Nước nóng khi nguội đến 0 °C có thể tỏa ra 168 kJ nên nước đá tan hết. > 0,8 · 4200 · 50 = 168 000 J, lớn hơn 66 800 J. ## abs(.8*4200*50-168000)<1e-6
- Nhiệt độ cuối là 40 °C. > t = (168 000 − 66 800) : (1 · 4200) ≈ 24,1 °C. ## abs((168000-66800)/4200-40)<1
- Nếu thay nước đá bằng 0,2 kg nước 0 °C thì nhiệt độ cuối thấp hơn. > Khi đó nhiệt độ cuối là 40 °C, cao hơn.
?ds Nung 1,5 kg nhôm từ 20 °C đến khi chảy hết. Nhôm nóng chảy ở 660 °C, c = 880 J/(kg·K), λ = 4,00·10⁵ J/kg.
+ Nhiệt lượng nung đến 660 °C là 844,8 kJ. > 1,5 · 880 · 640 = 844 800 J. ## abs(1.5*880*640-844800)<1e-6
- Nhiệt lượng để nhôm nóng chảy ở 660 °C là 400 kJ. > 1,5 · 4,00·10⁵ = 600 000 J = 600 kJ. ## 1.5*400==400
+ Tổng nhiệt lượng khoảng 1,44 MJ. > 844,8 + 600 = 1444,8 kJ. ## abs(1444.8-1440)<10
- Khi vừa đạt 660 °C, toàn bộ nhôm đã ở thể lỏng. > Phải thu thêm 600 kJ mới chảy hết.
?so Cần bao nhiêu kilôjun để làm nóng chảy hoàn toàn 300 g nước đá ở 0 °C? Lấy λ = 3,34·10⁵ J/kg. | 100.2 | kJ
> 0,3 · 3,34·10⁵ = 100 200 J = 100,2 kJ.
?so Một bếp cung cấp cho nước đá ở 0 °C công suất có ích 835 W. Sau 200 s, có bao nhiêu kilôgam nước đá tan? Lấy λ = 3,34·10⁵ J/kg. | 0.5 | kg
> Q = 835 · 200 = 167 000 J; m = 167 000 : 334 000 = 0,5 kg.
?so Nung 2 kg chì từ 27 °C đến 327 °C (nhiệt độ nóng chảy) rồi làm chảy hết. c = 130 J/(kg·K), λ = 0,25·10⁵ J/kg. Nhiệt lượng cần là bao nhiêu kilôjun? | 128 | kJ
> 2 · 130 · 300 + 2 · 25 000 = 78 000 + 50 000 = 128 000 J = 128 kJ.
?so Một khay chứa 0,5 kg nước 20 °C đặt vào ngăn đông để thành nước đá 0 °C. Nước tỏa ra bao nhiêu kilôjun? Lấy c = 4200 J/(kg·K), λ = 3,34·10⁵ J/kg. | 209 | kJ
> 0,5 · 4200 · 20 + 0,5 · 3,34·10⁵ = 42 000 + 167 000 = 209 000 J = 209 kJ.
# vd | Vận dụng, nâng cao | Nâng cao | 40
? Ở Bắc Cực, người ta tan tuyết lấy nước uống thay vì ăn tuyết trực tiếp, chủ yếu vì khi ăn tuyết
= cơ thể mất nhiều nhiệt để làm tuyết tan và nóng lên.
- tuyết không chứa nước.
- tuyết có nhiệt độ cao hơn cơ thể.
- tuyết làm tăng thân nhiệt.
> Mỗi kilôgam tuyết 0 °C thu 3,34·10⁵ J chỉ để tan.
? Thả 0,4 kg nước đá 0 °C vào 0,5 kg nước 40 °C trong bình cách nhiệt. Khi cân bằng
= nhiệt độ là 0 °C và còn khoảng 0,15 kg nước đá. 
- nhiệt độ là 0 °C và nước đá tan hết.
- nhiệt độ là 17,8 °C.
- nhiệt độ là 22,2 °C.
> Nước nguội đến 0 °C tỏa 84 000 J, chỉ làm tan 84 000 : 334 000 ≈ 0,25 kg nước đá. Còn lại 0,15 kg.
? Một viên đạn chì ở 27 °C bay đến tường cứng và dừng lại. Để viên đạn vừa nóng chảy hết thì tốc độ tối thiểu là bao nhiêu? Giả sử toàn bộ động năng chuyển thành nội năng của đạn; c = 130 J/(kg·K), nhiệt độ nóng chảy 327 °C, λ = 0,25·10⁵ J/kg.
= 358 m/s. ## sqrt(2*(130*300+25000))
- 279 m/s.
- 224 m/s.
- 253 m/s.
> ½v² = 130 · 300 + 25 000 = 64 000 nên v = √128 000 ≈ 358 m/s.
? Vật liệu chuyển thể dùng trong áo giữ mát cần có
= nhiệt độ nóng chảy gần nhiệt độ cơ thể dễ chịu và nhiệt nóng chảy riêng lớn.
- nhiệt độ nóng chảy rất cao và nhiệt nóng chảy riêng nhỏ.
- nhiệt độ nóng chảy rất thấp và nhiệt nóng chảy riêng nhỏ.
- khối lượng riêng bằng 0.
> Khi nóng chảy ở khoảng 20 đến 28 °C, chúng thu nhiều nhiệt của cơ thể mà nhiệt độ không đổi.
?ds Một lò điện công suất 15 kW, hiệu suất 60% dùng để nấu chảy thép vụn. Nhiệt độ ban đầu 30 °C, nóng chảy ở 1530 °C, c = 460 J/(kg·K), λ = 2,77·10⁵ J/kg.
+ Để nấu chảy hoàn toàn 1 kg thép cần 967 kJ. > 460 · 1500 + 277 000 = 967 000 J. ## 460*1500+277000==967000
+ Công suất có ích của lò là 9 kW. > 0,6 · 15 = 9. ## abs(.6*15-9)<1e-9
- Mỗi giờ lò nấu được khoảng 56 kg thép. > 9000 · 3600 : 967 000 ≈ 33,5 kg. ## abs(9000*3600/967000-56)<1
- Phần lớn nhiệt có ích dùng để làm thép nóng chảy ở 1530 °C. > 690 kJ để nung nóng, chỉ 277 kJ để nóng chảy.
?ds Một bình cách nhiệt chứa hỗn hợp nước đá và nước ở 0 °C, tổng khối lượng 1 kg. Thả vào đó thỏi đồng 0,5 kg ở 100 °C (c = 380 J/(kg·K)), sau đó trong bình vẫn còn nước đá.
+ Nhiệt độ cuối cùng là 0 °C. > Còn nước đá thì hỗn hợp ở 0 °C.
+ Đồng tỏa ra 19 kJ. > 0,5 · 380 · 100 = 19 000 J. ## .5*380*100==19000
+ Khoảng 57 g nước đá đã tan. > 19 000 : 334 000 ≈ 0,057 kg. ## abs(19000/334000-.057)<.001
- Nhiệt độ cuối phụ thuộc khối lượng nước đá ban đầu. > Miễn là còn nước đá, nhiệt độ luôn là 0 °C.
?so Ngăn đông hút nhiệt 100 W từ 0,6 kg nước ở 25 °C. Sau bao nhiêu phút nước đông hết thành đá 0 °C? Lấy c = 4200 J/(kg·K), λ = 3,34·10⁵ J/kg. | round((.6*4200*25+.6*3.34e5)/100/60,1) | phút
> 0,6 · 4200 · 25 + 0,6 · 3,34·10⁵ = 63 000 + 200 400 = 263 400 J; thời gian 2634 s = 43,9 phút.
?so Pha trà đá: cho nước đá 0 °C vào 0,3 kg trà nóng 80 °C để được trà 10 °C, nước đá tan hết. Bỏ qua cốc và môi trường, c = 4200 J/(kg·K), λ = 3,34·10⁵ J/kg. Cần bao nhiêu gam nước đá (làm tròn đến hàng đơn vị)? | round(.3*4200*70/(3.34e5+42000)*1000) | g
> m(3,34·10⁵ + 4200 · 10) = 0,3 · 4200 · 70 = 88 200 J nên m = 88 200 : 376 000 ≈ 0,235 kg = 235 g.
?so Mặt sân trượt băng nhận nhiệt từ không khí với công suất 1,67 kW. Nếu hệ thống làm lạnh bị tắt và băng ở 0 °C, mỗi giờ có bao nhiêu kilôgam băng tan? Lấy λ = 3,34·10⁵ J/kg. | 18 | kg
> Q = 1670 · 3600 = 6,012·10⁶ J; m = 6,012·10⁶ : 3,34·10⁵ = 18 kg.
?tl Thả một cục nước đá khối lượng 50 g ở −20 °C vào cốc chứa 250 g nước ở 25 °C. Bỏ qua cốc và môi trường. Tính nhiệt độ cuối. Biết c nước đá 2100, c nước 4200 J/(kg·K), λ = 3,34·10⁵ J/kg.
> Nước đá nóng đến 0 °C: 0,05 · 2100 · 20 = 2100 J. Tan hết: 0,05 · 3,34·10⁵ = 16 700 J. Tổng 18 800 J. Nước nguội đến 0 °C có thể tỏa 0,25 · 4200 · 25 = 26 250 J, lớn hơn 18 800 J nên đá tan hết. Nhiệt độ cuối: t = (26 250 − 18 800) : (0,3 · 4200) ≈ 5,9 °C.
?tl Vì sao trong thí nghiệm đo nhiệt nóng chảy riêng của nước đá, nên đập nhỏ nước đá, dùng nước đá đang tan (0 °C) và khuấy đều? Nêu một cách đánh giá phần nhiệt nước đá nhận từ môi trường.
> Đập nhỏ và khuấy đều để nước đá tiếp xúc tốt với nước, hỗn hợp có nhiệt độ đồng đều 0 °C. Dùng nước đá đang tan để không phải tính nhiệt lượng nung nước đá từ nhiệt độ âm lên 0 °C. Để đánh giá nhiệt từ môi trường: làm thêm một thí nghiệm không bật dây điện trở trong cùng thời gian, cân lượng nước đá tự tan rồi trừ khối lượng này khỏi lượng tan khi có dây điện trở.
""")
