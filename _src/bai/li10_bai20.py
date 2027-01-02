from ly10 import bai
B = bai(20, "Một số ví dụ về cách giải các bài toán thuộc phần động lực học", "🧩", """
🧭 | Các bước giải | Chọn vật, phân tích lực, chọn trục, viết định luật 2
➡️ | Bài toán thuận | Biết lực, tìm gia tốc và chuyển động
⬅️ | Bài toán ngược | Biết chuyển động, tìm lực
⛷️ | Các mô hình | Sàn ngang, lực xiên, mặt phẳng nghiêng, hệ vật
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Sắp xếp các bước giải bài toán động lực học
% Bước 1 | Bước 2 | Bước 3 | Bước 4
* Chọn vật khảo sát, biểu diễn các lực tác dụng lên vật (coi là chất điểm) :: Bước 1
* Chọn hai trục vuông góc Ox, Oy; Ox cùng hướng chuyển động :: Bước 2
* Viết định luật 2 Newton theo từng trục, phân tích các lực theo hai trục :: Bước 3
* Giải phương trình, tìm gia tốc hoặc lực rồi tính các đại lượng khác :: Bước 4
@ Hoạt động 2. Hai loại bài toán
% Biết lực, tìm chuyển động | Biết chuyển động, tìm lực
* Cho lực kéo và hệ số ma sát, tính gia tốc và quãng đường :: Biết lực, tìm chuyển động
* Cho quãng đường phanh, tính lực hãm :: Biết chuyển động, tìm lực
* Cho gia tốc của thang máy, tính lực căng dây cáp :: Biết chuyển động, tìm lực
* Cho góc dốc và hệ số ma sát, tính tốc độ ở chân dốc :: Biết lực, tìm chuyển động
@ Hoạt động 3. Vật trên sàn ngang, lực kéo xiên
{{vat("35,92,F,d 90,52,N,x 270,64,P,c 180,50,Fₘₛ,l",v="a")}}Lực F chếch lên góc α so với phương ngang.
: a) Theo Oy: N + F·sinα − P = [[0|m·a|F·cosα]], suy ra N = [[P − F·sinα|P|P + F·sinα]].
: b) Theo Ox: [[F·cosα − Fₘₛ = m·a|F − Fₘₛ = 0|F·sinα − Fₘₛ = m·a]].
@ Hoạt động 4. Vật trượt xuống mặt phẳng nghiêng
{{nghieng(30,"270,66,P,c 60,54,N,x 150,40,Fₘₛ,l")}}
: a) Theo phương vuông góc mặt dốc: N = [[m·g·cosα|m·g·sinα|m·g]].
: b) Theo phương song song mặt dốc: m·g·sinα − μ·N = [[m·a|0|m·g]].
: c) Suy ra gia tốc a = [[g(sinα − μcosα)|g(cosα − μsinα)|g·sinα + μ]], [[không phụ thuộc|phụ thuộc]] khối lượng của vật.
@@ II. Luyện tập
@ Bài 1. Đẩy thùng hàng
Đẩy thùng 50 kg trên sàn ngang bằng lực ngang 200 N, μ = 0,3, g = 10 m/s².
: a) Lực ma sát trượt: [[150 N|500 N|60 N]]. ~~ .3*500==150
: b) Gia tốc của thùng: [[1 m/s²|4 m/s²|3 m/s²]]. ~~ (200-150)/50==1
: c) Quãng đường đi được trong 4 s từ nghỉ: [[8 m|16 m|4 m]]. ~~ .5*16==8
@w Bài 2. Trình bày lời giải
Quyển sách trượt từ nghỉ trên mặt bàn nghiêng 35° so với phương ngang, hệ số ma sát trượt 0,5, g = 9,8 m/s². Tính gia tốc và quãng đường đi trong 1 s.
> Theo phương vuông góc mặt bàn: N = mg cos 35°. Theo phương song song: mg sin 35° − μN = ma.<br>a = 9,8(sin 35° − 0,5 cos 35°) = 9,8(0,574 − 0,410) ≈ 1,61 m/s². s = ½ · 1,61 · 1² ≈ 0,80 m. ~~ gan(9.8*(sd(35)-.5*cd(35)),1.607)
@@ III. Vận dụng
@w Bài 3. Kéo hay đẩy?
Chuyển một thùng hàng trên sàn: kéo bằng dây chếch lên hay đẩy chếch xuống với cùng góc thì tốn ít lực hơn? Giải thích bằng phương trình.
> Kéo chếch lên: N = P − F sin α, ma sát giảm. Đẩy chếch xuống: N = P + F sin α, ma sát tăng. Để thùng chuyển động đều: kéo cần F = μP/(cos α + μ sin α); đẩy cần F = μP/(cos α − μ sin α) lớn hơn. Vậy kéo chếch lên tốn ít lực hơn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 40
? Bước đầu tiên khi giải bài toán động lực học là
= chọn vật khảo sát và biểu diễn các lực tác dụng lên vật
- tính ngay gia tốc ;; chọn gốc thời gian ;; đổi đơn vị của lực
> Có hình biểu diễn lực mới viết đúng phương trình.
? Phương trình nền tảng của bài toán động lực học là
= $\vec F_1 + \vec F_2 + \ldots = m\vec a$
- $\vec F_1 + \vec F_2 + \ldots = m\vec v$ ;; $\vec P = \vec N$ ;; $\vec F = \mu\vec N$
> Định luật 2 Newton với hợp lực.
? Khi vật chuyển động trên mặt phẳng, trục Ox thường được chọn
= cùng hướng chuyển động của vật
- luôn thẳng đứng ;; vuông góc hướng chuyển động ;; theo hướng trọng lực
> Để gia tốc chỉ có thành phần trên Ox.
? Vật trượt trên sàn ngang dưới lực kéo ngang F. Áp lực của vật lên sàn là
= N = mg
- N = mg − F ;; N = mg + F ;; N = F
> Lực kéo không có thành phần thẳng đứng.
? Vật trượt không ma sát xuống mặt phẳng nghiêng góc α. Gia tốc của vật là
= $a = g\sin\alpha$
- $a = g\cos\alpha$ ;; $a = g$ ;; $a = g\tan\alpha$
> Chỉ có thành phần P sin α theo mặt dốc.
? Vật 3 kg chịu lực kéo ngang 15 N và lực ma sát 6 N. Gia tốc là
= 3 m/s² ~~ 9/3
- 5 m/s² ;; 7 m/s² ;; 2 m/s²
> (15 − 6) : 3.
? Vật trượt không ma sát trên dốc nghiêng 30°, g = 10 m/s². Gia tốc là
= 5 m/s² ~~ 10*sd(30)
- 8,7 m/s² ;; 10 m/s² ;; 3 m/s²
> g sin 30°.
? Thang máy 1 000 kg đi lên nhanh dần với a = 1 m/s², g = 10 m/s². Lực căng dây cáp là
= 11 000 N ~~ 1000*11
- 10 000 N ;; 9 000 N ;; 1 000 N
> T = m(g + a).
? Cũng thang máy trên đi lên đều. Lực căng dây cáp là
= 10 000 N ~~ 10000
- 11 000 N ;; 9 000 N ;; 0 N
> a = 0.
? Vật trượt đều trên sàn ngang bằng lực kéo ngang F. Khi đó
= F = F<sub>ms</sub>
- F > F<sub>ms</sub> ;; F < F<sub>ms</sub> ;; F = mg
> Hợp lực bằng 0.
? Vật nằm yên trên mặt dốc nhám nghiêng góc α. Lực ma sát nghỉ có độ lớn
= mg sin α
- mg cos α ;; μmg ;; mg
> Cân bằng với thành phần kéo xuống.
? Xe 800 kg từ nghỉ tăng tốc đều đạt 10 m/s sau 5 s, lực cản 400 N. Lực kéo của động cơ là
= 2 000 N ~~ 1600+400
- 1 600 N ;; 1 200 N ;; 400 N
> ma = 1 600 N.
? Vật 2 kg được thả rơi trong không khí với gia tốc 9 m/s², g = 10 m/s². Lực cản là
= 2 N ~~ 2*1
- 18 N ;; 20 N ;; 1 N
> mg − F = ma.
? Trên sàn ngang, sau khi thôi kéo, vật trượt chậm dần với gia tốc có độ lớn (μ = 0,25; g = 10 m/s²)
= 2,5 m/s² ~~ .25*10
- 0,25 m/s² ;; 40 m/s² ;; 10 m/s²
> a = μg.
? Kéo vật nặng 40 N bằng lực 20 N chếch lên góc 30° trên sàn ngang. Áp lực lên sàn là
= 30 N ~~ 40-20*sd(30)
- 40 N ;; 50 N ;; 22,7 N
> N = P − F sin 30°.
?ds Vật 4 kg được kéo ngang bằng lực 20 N trên sàn có μ = 0,2, g = 10 m/s², bắt đầu từ nghỉ.
+ Lực ma sát trượt là 8 N. > 0,2 · 40.
+ Gia tốc là 3 m/s². > (20 − 8) : 4.
+ Sau 2 s vận tốc là 6 m/s. > 3 · 2.
- Sau 2 s quãng đường là 12 m. > ½ · 3 · 4 = 6 m. ~~ .5*3*4==12
?ds Vật trượt từ nghỉ xuống dốc nhẵn dài 10 m, nghiêng 30°, g = 10 m/s².
+ Gia tốc là 5 m/s². > g sin 30°.
+ Thời gian trượt hết dốc là 2 s. > √(20 : 5). ~~ sqrt(20/5)==2
+ Vận tốc ở chân dốc là 10 m/s. > 5 · 2.
- Vật nặng hơn sẽ trượt nhanh hơn. > Gia tốc không phụ thuộc khối lượng.
?ds Xét bài toán người 60 kg trong thang máy, g = 10 m/s².
+ Thang đi lên nhanh dần: áp lực lên sàn lớn hơn 600 N. > N = m(g + a).
- Thang đi xuống đều: áp lực nhỏ hơn 600 N. > Bằng 600 N.
+ Thang đi xuống nhanh dần với a = 2 m/s²: áp lực là 480 N. > 60 · 8. ~~ 60*8==480
- Trọng lượng của người thay đổi theo gia tốc thang máy. > P = mg không đổi.
?so Đẩy thùng 40 kg bằng lực ngang 160 N, lực ma sát 100 N. Tính gia tốc. | 1.5 | m/s²
> 60 : 40 = 1,5 m/s².
?so Xe 1 000 kg đang chạy 20 m/s, phanh dừng sau 40 m. Tính lực hãm. | 5000 | N
> a = 400 : 80 = 5 m/s²; F = 5 000 N.
?tl Nêu các bước giải một bài toán động lực học.
> 1) Chọn vật khảo sát, biểu diễn các lực. 2) Chọn hệ trục Ox cùng hướng chuyển động, Oy vuông góc. 3) Viết định luật 2 Newton theo từng trục: tổng lực trên Ox bằng ma, trên Oy bằng 0. 4) Giải tìm đại lượng cần tính, kiểm tra đơn vị và nhận xét kết quả.
?tl Một người kéo vali 15 kg trên sàn ngang bằng lực ngang 45 N, vali chuyển động với a = 1 m/s², g = 10 m/s². Tính lực ma sát và hệ số ma sát trượt.
> 45 − F<sub>ms</sub> = 15 · 1 ⇒ F<sub>ms</sub> = 30 N; μ = 30 : 150 = 0,2. ~~ (45-15)/150==.2
# lt | Luyện tập tổng hợp | Trung bình | 50
? Đẩy thùng 60 kg bằng lực ngang 250 N, μ = 0,35, g = 9,8 m/s². Gia tốc của thùng khoảng
= 0,74 m/s² ~~ (250-.35*60*9.8)/60
- 4,17 m/s² ;; 3,43 m/s² ;; 1,20 m/s²
> F<sub>ms</sub> = 205,8 N.
? Vật trượt xuống dốc nghiêng 30°, μ = 0,2, g = 10 m/s². Gia tốc của vật là
= 3,27 m/s² ~~ 10*(sd(30)-.2*cd(30))
- 5 m/s² ;; 6,73 m/s² ;; 1,73 m/s²
> 10(0,5 − 0,2 · 0,866).
? Kéo vật 5 kg lên dốc nhẵn nghiêng 30° bằng lực 35 N song song mặt dốc, g = 10 m/s². Gia tốc là
= 2 m/s² ~~ (35-25)/5
- 7 m/s² ;; 5 m/s² ;; 12 m/s²
> (35 − 25) : 5.
? Vật 10 kg được kéo đều trên sàn ngang bằng dây chếch lên góc α (cos α = 0,8; sin α = 0,6), μ = 0,5, g = 10 m/s². Lực kéo là
= 45,5 N ~~ 50/(.8+.3)
- 50 N ;; 62,5 N ;; 100 N
> F = μmg : (cos α + μ sin α).
? Hai vật 2 kg và 3 kg nối bằng dây, đặt trên sàn nhẵn, kéo vật 3 kg bằng lực ngang 15 N. Lực căng của dây nối là
= 6 N ~~ 2*3
- 9 N ;; 15 N ;; 7,5 N
> a = 3 m/s²; T = 2 · 3.
? Hai vật trên đặt trên sàn có μ = 0,1, g = 10 m/s², lực kéo vẫn 15 N. Gia tốc của hệ là
= 2 m/s² ~~ (15-5)/5
- 3 m/s² ;; 1 m/s² ;; 2,5 m/s²
> (15 − 5) : 5.
? Trong câu trên (μ = 0,1), lực căng của dây nối là
= 6 N ~~ 2*2+2
- 4 N ;; 9 N ;; 2 N
> T − 2 = 2 · 2.
? Ô tô 1 500 kg lên dốc nghiêng có sin α = 0,1 với tốc độ không đổi, lực cản 500 N, g = 10 m/s². Lực kéo là
= 2 000 N ~~ 1500+500
- 1 500 N ;; 1 000 N ;; 500 N
> F = mg sin α + F cản.
? Đồ thị v – t của thùng 20 kg được kéo ngang rồi thả như hình. Lực ma sát trượt tác dụng lên thùng là
{{dt([("x","",[(0,0),(4,8),(8,0)])],"t (s)","v (m/s)",(0,8,2),(0,10,2))}}
= 40 N ~~ 20*2
- 80 N ;; 20 N ;; 160 N
> Từ 4 s thôi kéo: |a| = 2 m/s².
? Với thùng ở câu trên, lực kéo ngang trong 4 s đầu là
= 80 N ~~ 20*2+40
- 40 N ;; 120 N ;; 60 N
> F − 40 = 20 · 2.
?ds Vật 2 kg trượt từ đỉnh dốc dài 5 m, nghiêng 37° (sin ≈ 0,6; cos ≈ 0,8), μ = 0,5, g = 10 m/s².
+ Áp lực lên mặt dốc là 16 N. > 20 · 0,8.
+ Lực ma sát là 8 N. > 0,5 · 16.
+ Gia tốc là 2 m/s². > (12 − 8) : 2.
- Vận tốc ở chân dốc là 20 m/s. > √(2 · 2 · 5) ≈ 4,47 m/s. ~~ gan(sqrt(20),20)
?ds Kéo thùng 20 kg bằng lực 100 N chếch lên 30° trên sàn ngang, μ = 0,2, g = 10 m/s².
+ Áp lực lên sàn là 150 N. > 200 − 50. ~~ gan(200-100*sd(30),150)
+ Lực ma sát là 30 N. > 0,2 · 150.
+ Gia tốc khoảng 2,83 m/s². > (86,6 − 30) : 20. ~~ gan((100*cd(30)-30)/20,2.83)
- Nếu kéo ngang cũng với 100 N thì gia tốc nhỏ hơn. > (100 − 40) : 20 = 3 m/s², lớn hơn 2,83 m/s². ~~ 3<2.83
?so Thùng 25 kg trượt trên sàn ngang với vận tốc đầu 8 m/s, μ = 0,4, g = 10 m/s². Tính quãng đường tới khi dừng. | 8 | m
> a = 4 m/s²; s = 64 : 8 = 8 m.
?so Kéo gàu 8 kg từ giếng lên nhanh dần đều từ nghỉ, 2 s đi được 3 m, g = 10 m/s². Tính lực kéo. | 92 | N
> a = 1,5 m/s²; F = 8 · 11,5 = 92 N.
?so Xe trượt tuyết từ đỉnh dốc nhẵn cao 5 m, nghiêng 30°, g = 10 m/s². Tính tốc độ ở chân dốc. | 10 | m/s
> Dốc dài 10 m, a = 5 m/s²; v = √(2 · 5 · 10) = 10 m/s.
?so Sau khi xuống dốc ở câu trên, xe chạy tiếp trên đường ngang có μ = 0,2. Tính quãng đường tới khi dừng. | 25 | m
> a = 2 m/s²; s = 100 : 4 = 25 m.
?tl Hai vật m₁ = 4 kg và m₂ = 6 kg nối bằng dây không dãn trên sàn ngang, μ = 0,2, kéo vật 1 bằng lực ngang 40 N, g = 10 m/s². Tính gia tốc và lực căng dây. Dây chịu tối đa 30 N thì lực kéo lớn nhất là bao nhiêu?
> Hệ: a = (40 − 0,2 · 100) : 10 = 2 m/s². Vật 2: T = 6 · 2 + 12 = 24 N.<br>T = 30 N: a = (30 − 12) : 6 = 3 m/s²; F = 10 · 3 + 20 = 50 N. ~~ (40-20)/10==2 and 6*2+12==24 and 10*3+20==50
?tl Xe 2 000 kg đang chạy 72 km/h thì tắt máy, xuống dốc nghiêng có sin α = 0,05 dài 200 m; lực cản 1 600 N; g = 10 m/s². Xe có tới chân dốc không, tốc độ khi đó?
> mg sin α = 1 000 N; hợp lực = 1 000 − 1 600 = −600 N; a = −0,3 m/s².<br>v² = 400 − 2 · 0,3 · 200 = 280; v ≈ 16,7 m/s > 0 nên xe tới được chân dốc. ~~ gan(sqrt(280),16.73)
# nc | Bài tập vận dụng | Nâng cao | 40
? Vật 3 kg trên bàn nhẵn nối qua ròng rọc nhẹ với vật 2 kg treo thẳng đứng, g = 10 m/s². Gia tốc của hệ là
= 4 m/s² ~~ 20/5
- 10 m/s² ;; 6,7 m/s² ;; 2 m/s²
> 20 : (3 + 2).
? Nếu mặt bàn trong câu trên có μ = 0,2, lực căng dây là
= 14,4 N ~~ 2*(10-14/5)
- 12 N ;; 20 N ;; 6 N
> a = (20 − 6) : 5 = 2,8 m/s²; T = 2(10 − 2,8).
? Xe chở thùng hàng, μ nghỉ cực đại 0,4 (tính theo áp lực), g = 10 m/s². Xe đang chạy 20 m/s, quãng đường phanh ngắn nhất để thùng không trượt là
= 50 m ~~ 400/8
- 25 m ;; 100 m ;; 40 m
> a tối đa 4 m/s².
? Ném vật trượt lên dốc nghiêng 30° với 10 m/s, μ = 0,2, g = 10 m/s². Quãng đường đi lên tối đa là
= 7,43 m ~~ 100/(2*10*(.5+.2*cd(30)))
- 10 m ;; 15,3 m ;; 5 m
> a = 10(0,5 + 0,173) = 6,73 m/s².
?ds Hai vật 1 kg và 2 kg đặt sát nhau trên sàn nhẵn, đẩy vật 1 kg bằng lực ngang 9 N về phía vật 2 kg.
+ Gia tốc của hệ là 3 m/s². > 9 : 3.
+ Vật 1 đẩy vật 2 bằng lực 6 N. > 2 · 3.
+ Vật 2 đẩy lại vật 1 bằng lực 6 N. > Định luật 3.
- Nếu đẩy từ phía vật 2 kg thì lực giữa hai vật vẫn là 6 N. > Khi đó bằng 1 · 3 = 3 N. ~~ 1*3==6
?so Người 50 kg trượt từ nghỉ xuống dốc dài 20 m hết 4 s, dốc nghiêng 30°, g = 10 m/s². Tính lực cản tổng cộng. | 125 | N
> a = 40 : 16 = 2,5 m/s²; F = 250 − 125 = 125 N.
?so Vật 1 kg trượt đều xuống dốc nghiêng có tan α = 0,25. Tính hệ số ma sát trượt. | .25 | 
> μ = tan α = 0,25.
?tl Một chiếc ô tô bị chết máy 1 200 kg được xe cứu hộ kéo bằng dây chếch lên 20°, μ (lực cản quy về áp lực) 0,05, a = 0,5 m/s², g = 10 m/s². Tính lực kéo.
> N = mg − F sin 20°. F cos 20° − 0,05(mg − F sin 20°) = ma ⇒ F = (600 + 600) : (0,940 + 0,017) ≈ 1 254 N. ~~ gan(1200/(cd(20)+.05*sd(20)),1254)
?tl Cho số liệu thực tế: xe máy và người 160 kg, từ 40 km/h phanh dừng trong 8 m. Tính lực hãm và hệ số ma sát tối thiểu giữa lốp và đường, g = 9,8 m/s². Trời mưa μ chỉ còn 0,4 thì quãng đường phanh là bao nhiêu?
> v = 11,1 m/s; a = 123,5 : 16 ≈ 7,7 m/s²; F ≈ 1 235 N; μ ≥ 7,7 : 9,8 ≈ 0,79.<br>μ = 0,4: a = 3,92 m/s²; s = 123,5 : 7,84 ≈ 15,7 m, gần gấp đôi. ~~ gan((40/3.6)**2/16,7.716) and gan(160*7.716,1235) and gan(123.457/7.84,15.75)
""")
