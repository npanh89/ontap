from ly10 import bai
B = bai(34, "Khối lượng riêng. Áp suất chất lỏng", "🌊", """
⚖️ | Khối lượng riêng | ρ = m/V
👣 | Áp lực và áp suất | p = F/S
🌊 | Áp suất chất lỏng | p = pₐ + ρgh
➖ | Độ chênh lệch áp suất | Δp = ρgΔh
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khối lượng riêng
: a) Khối lượng riêng của một chất là khối lượng của [[một đơn vị thể tích|toàn bộ vật|một đơn vị diện tích]] chất đó: ρ = [[m/V|V/m|m·V]].
: b) Đơn vị SI là [[kg/m³|kg/m²|N/m³]]. 1 g/cm³ = [[1 000 kg/m³|100 kg/m³|1 kg/m³]].
: c) Một khối nhôm 54 g có thể tích 20 cm³ thì khối lượng riêng là [[2,7 g/cm³|0,37 g/cm³|1 080 g/cm³]]. ~~ gan(54/20,2.7)
@ Hoạt động 2. Áp lực và áp suất
: a) Áp lực là lực ép có phương [[vuông góc|song song]] với mặt bị ép.
: b) Áp suất p = [[F/S|F·S|S/F]], đơn vị Pa, 1 Pa = [[1 N/m²|1 N·m²|1 N/m]].
: c) Muốn tăng áp suất thì tăng áp lực hoặc [[giảm|tăng]] diện tích bị ép.
@ Hoạt động 3. Áp suất của chất lỏng
{{binh_nuoc("A,0.25,90 B,0.25,150 C,0.75,120",nhan="nước")}}
: a) Chất lỏng gây áp suất [[theo mọi hướng|chỉ hướng xuống]] lên đáy bình, thành bình và các vật trong lòng nó.
: b) Ở hai điểm A và B cùng độ sâu, áp suất [[bằng nhau|khác nhau]]; ở điểm C sâu hơn, áp suất [[lớn hơn|nhỏ hơn|bằng nhau]].
: c) Áp suất do cột chất lỏng cao h gây ra: p = [[ρgh|ρg/h|ρh/g]].
: d) Kể cả áp suất khí quyển pₐ ở mặt thoáng: p = [[pₐ + ρgh|pₐ − ρgh|pₐ·ρgh]].
@ Hoạt động 4. Phương trình cơ bản của chất lưu đứng yên
Hai điểm M, N trong chất lỏng đứng yên cách nhau độ sâu Δh.
: a) Xét cột chất lỏng giữa hai điểm, lực ép lên hai đáy và trọng lượng cột chất lỏng [[cân bằng|không cân bằng]].
: b) Suy ra độ chênh lệch áp suất Δp = [[ρgΔh|ρg/Δh|gΔh]], chỉ phụ thuộc [[độ chênh lệch độ sâu và khối lượng riêng|hình dạng bình|diện tích đáy bình]].
! trong cùng chất lỏng đứng yên, các điểm trên cùng mặt phẳng ngang có áp suất bằng nhau.
@@ II. Luyện tập
@ Bài 1. Thợ lặn
Thợ lặn ở độ sâu 15 m trong nước biển (ρ = 1 030 kg/m³), g = 10 m/s², áp suất khí quyển 1,0 · 10⁵ Pa.
: a) Áp suất do nước biển gây ra là [[154 500 Pa|15 450 Pa|1 545 000 Pa]]. ~~ 1030*10*15==154500
: b) Áp suất tổng cộng là [[254 500 Pa|54 500 Pa|154 500 Pa]]. ~~ 154500+100000==254500
: c) Lên đến độ sâu 5 m, áp suất giảm [[103 000 Pa|51 500 Pa|154 500 Pa]]. ~~ 1030*10*10==103000
@w Bài 2. Trình bày lời giải
Một khối gỗ hình hộp kích thước 20 cm × 10 cm × 5 cm, khối lượng 800 g. Tính khối lượng riêng của gỗ và áp suất lớn nhất khối gỗ gây ra trên mặt bàn ngang, g = 10 m/s².
> V = 20 · 10 · 5 = 1 000 cm³ = 10⁻³ m³; ρ = 0,8 : 10⁻³ = 800 kg/m³.<br>Áp suất lớn nhất khi mặt tiếp xúc nhỏ nhất: S = 10 · 5 = 50 cm² = 5 · 10⁻³ m²; p = 8 : 0,005 = 1 600 Pa. ~~ gan(8/.005,1600)
@@ III. Vận dụng
@w Bài 3. Đập thủy điện
Vì sao thân đập thủy điện được xây phía chân dày hơn phía đỉnh?
> Áp suất nước p = ρgh tăng theo độ sâu, nên phần chân đập chịu áp suất và áp lực lớn hơn nhiều so với phần đỉnh. Xây chân đập dày hơn để chịu được áp lực lớn đó; cũng giúp đập vững hơn, tiết kiệm vật liệu ở phía trên.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Khối lượng riêng của một chất được tính bằng
= $\rho = \dfrac{m}{V}$
- $\rho = mV$ ;; $\rho = \dfrac{V}{m}$ ;; $\rho = \dfrac{P}{S}$
> Khối lượng của một đơn vị thể tích.
? Đơn vị của áp suất là
= pascal (Pa)
- newton (N) ;; joule (J) ;; kg/m³
> 1 Pa = 1 N/m².
? Công thức tính áp suất là
= $p = \dfrac{F}{S}$
- $p = FS$ ;; $p = \dfrac{S}{F}$ ;; $p = \dfrac{F}{V}$
> F là áp lực, S là diện tích bị ép.
? Áp suất do cột chất lỏng cao h, khối lượng riêng ρ gây ra là
= $p = \rho g h$
- $p = \rho g V$ ;; $p = \dfrac{\rho g}{h}$ ;; $p = \rho h$
> Không phụ thuộc diện tích đáy.
? 7 800 kg/m³ bằng
= 7,8 g/cm³ ~~ 7800/1000
- 78 g/cm³ ;; 0,78 g/cm³ ;; 7 800 g/cm³
> 1 g/cm³ = 1 000 kg/m³.
? Vật 540 g có thể tích 200 cm³. Khối lượng riêng của vật là
= 2 700 kg/m³ ~~ 540/200*1000
- 270 kg/m³ ;; 370 kg/m³ ;; 1 080 kg/m³
> 2,7 g/cm³.
? Áp lực 300 N tác dụng lên diện tích 0,02 m² gây áp suất
= 15 000 Pa ~~ 300/.02
- 6 Pa ;; 1 500 Pa ;; 150 Pa
> 300 : 0,02.
? Áp suất của nước (ρ = 1 000 kg/m³, g = 10 m/s²) ở độ sâu 2 m, không kể khí quyển, là
= 20 000 Pa ~~ 1000*10*2
- 2 000 Pa ;; 200 Pa ;; 5 000 Pa
> ρgh.
? Trong cùng một chất lỏng đứng yên, áp suất tại các điểm trên cùng mặt phẳng nằm ngang
= bằng nhau
- tăng từ trái sang phải ;; phụ thuộc hình dạng bình ;; bằng 0
> Cùng độ sâu.
? Chất lỏng gây áp suất
= theo mọi hướng
- chỉ lên đáy bình ;; chỉ lên thành bình ;; chỉ theo phương thẳng đứng
> Lên đáy, thành bình và vật nhúng trong nó.
? Cách nào làm <b>giảm</b> áp suất?
= Giữ nguyên áp lực, tăng diện tích bị ép
- Giữ nguyên áp lực, giảm diện tích bị ép ;; Tăng áp lực, giữ nguyên diện tích ;; Tăng áp lực, giảm diện tích bị ép
> p = F/S.
? Độ chênh lệch áp suất giữa hai điểm trong chất lỏng đứng yên được tính bằng
= $\Delta p = \rho g \Delta h$
- $\Delta p = \dfrac{\rho g}{\Delta h}$ ;; $\Delta p = \rho\Delta h$ ;; $\Delta p = g\Delta h$
> Phương trình cơ bản của chất lưu đứng yên.
? Khối lượng riêng của một chất phụ thuộc chủ yếu vào
= bản chất của chất (và nhiệt độ)
- hình dạng của vật ;; khối lượng của vật ;; nơi đặt vật
> Mỗi chất có khối lượng riêng xác định ở điều kiện xác định.
? Ở cùng độ sâu, áp suất gây bởi nước biển so với nước ngọt
= lớn hơn
- nhỏ hơn ;; bằng nhau ;; bằng 0
> Khối lượng riêng nước biển lớn hơn.
? Lưỡi dao mài sắc thì cắt dễ hơn vì
= diện tích tiếp xúc nhỏ nên áp suất lớn
- áp lực tăng lên ;; khối lượng riêng của dao giảm ;; diện tích tiếp xúc lớn
> Cùng lực, S nhỏ thì p lớn.
?ds Xét khối lượng riêng.
+ 1 m³ nước có khối lượng 1 000 kg. > ρ = 1 000 kg/m³.
- Cắt đôi thanh sắt thì khối lượng riêng giảm một nửa. > m và V cùng giảm một nửa, ρ không đổi.
+ Cùng thể tích, khối chì nặng hơn khối nhôm. > ρ của chì lớn hơn.
- Khối lượng riêng có đơn vị N/m³. > kg/m³.
?ds Một bể nước sâu 3 m, ρ = 1 000 kg/m³, g = 10 m/s², áp suất khí quyển 100 kPa.
+ Áp suất do nước gây ra ở đáy là 30 kPa. > 1 000 · 10 · 3. ~~ 1000*10*3==30000
+ Áp suất tổng cộng ở đáy là 130 kPa. > 100 + 30.
- Ở độ sâu 1,5 m áp suất tổng cộng là 65 kPa. > 100 + 15 = 115 kPa. ~~ 100+15==65
- Bể rộng gấp đôi thì áp suất ở đáy gấp đôi. > Không phụ thuộc diện tích.
?ds Một người 60 kg đứng bằng hai chân, diện tích mỗi bàn chân 150 cm², g = 10 m/s².
+ Áp lực lên sàn là 600 N. > Bằng trọng lượng.
+ Áp suất lên sàn là 20 000 Pa. > 600 : 0,03. ~~ gan(600/.03,20000)
- Khi co một chân, áp suất giảm một nửa. > S giảm một nửa nên p tăng gấp đôi.
+ Nằm xuống sàn thì áp suất nhỏ hơn khi đứng. > Diện tích tiếp xúc lớn hơn.
?so Một viên gạch 2,4 kg có thể tích 1 200 cm³. Tính khối lượng riêng. | 2.4/.0012 | kg/m³
> ρ = 2,4 : 0,0012 = 2 000 kg/m³.
?so Tính áp suất do nước gây ra ở độ sâu 8 m theo kPa (ρ = 1 000 kg/m³, g = 10 m/s²). | 80 | kPa
> 1 000 · 10 · 8 = 80 000 Pa = 80 kPa.
?tl Viết công thức tính áp suất tại một điểm ở độ sâu h trong chất lỏng có mặt thoáng tiếp xúc khí quyển, nêu tên và đơn vị các đại lượng.
> $p = p_a + \rho g h$: pₐ là áp suất khí quyển (Pa), ρ là khối lượng riêng chất lỏng (kg/m³), g là gia tốc rơi tự do (m/s²), h là độ sâu (m), p là áp suất (Pa).
?tl Vì sao xe tăng nặng hàng chục tấn có thể chạy trên đất mềm còn ô tô con lại dễ bị lún?
> Xe tăng dùng xích có diện tích tiếp xúc rất lớn nên áp suất p = F/S nhỏ. Ô tô nhẹ hơn nhưng bốn bánh tiếp xúc trên diện tích nhỏ nên áp suất có thể lớn hơn, dễ làm đất lún.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Ở độ sâu nào trong nước ngọt (ρ = 1 000 kg/m³, g = 10 m/s²) áp suất tổng cộng gấp đôi áp suất khí quyển 10⁵ Pa?
= 10 m ~~ 1e5/1e4
- 20 m ;; 1 m ;; 5 m
> ρgh = 10⁵.
? Bình chứa lớp nước cao 20 cm, trên là lớp dầu cao 10 cm (ρ dầu = 800 kg/m³), g = 10 m/s². Áp suất do hai chất lỏng gây ra ở đáy là
= 2 800 Pa ~~ 1000*10*.2+800*10*.1
- 3 000 Pa ;; 2 400 Pa ;; 2 000 Pa
> 2 000 + 800.
? Hợp kim gồm 200 g đồng (8,9 g/cm³) và 100 g kẽm (7,1 g/cm³), coi thể tích không hao hụt. Khối lượng riêng hợp kim khoảng
= 8,2 g/cm³ ~~ 300/(200/8.9+100/7.1)
- 8,0 g/cm³ ;; 8,9 g/cm³ ;; 16 g/cm³
> V = 22,5 + 14,1 = 36,6 cm³.
? Tàu ngầm ở độ sâu 200 m trong nước biển (ρ = 1 030 kg/m³), g = 10 m/s². Áp lực của nước biển lên cửa sổ 0,1 m² là
= 206 000 N ~~ 1030*10*200*.1
- 2 060 000 N ;; 20 600 N ;; 103 000 N
> p = 2 060 000 Pa; F = p·S.
? Áp kế đo ở hai độ sâu cách nhau 4 m trong một chất lỏng cho độ chênh lệch 32 kPa, g = 10 m/s². Khối lượng riêng chất lỏng là
= 800 kg/m³ ~~ 32000/40
- 1 280 kg/m³ ;; 8 000 kg/m³ ;; 1 000 kg/m³
> ρ = 32 000 : (10 · 4).
? Đồ thị áp suất theo độ sâu của hồ nước như hình. Áp suất khí quyển ở mặt hồ là
{{dt([("d","p",[(0,90),(8,170)])],"h (m)","p (kPa)",(0,8,2),(0,200,50))}}
= 90 kPa
- 170 kPa ;; 0 kPa ;; 80 kPa
> Giá trị p khi h = 0 trên đồ thị nằm giữa 50 và 100 kPa, tại h = 8 m là 170 kPa; nước gây thêm 80 kPa nên pₐ = 170 − 80 = 90 kPa (ρ = 1 000 kg/m³, g = 10 m/s²). ~~ 170-80==90
? Máy ép thủy lực có pit-tông nhỏ 5 cm², pit-tông lớn 200 cm². Tác dụng lên pit-tông nhỏ lực 100 N thì pit-tông lớn nâng được lực
= 4 000 N ~~ 100*200/5
- 2,5 N ;; 1 000 N ;; 20 000 N
> Áp suất truyền nguyên vẹn: F/S không đổi.
? Khối lập phương cạnh 20 cm, ρ = 2 500 kg/m³ đặt trên sàn ngang, g = 10 m/s². Áp suất lên sàn là
= 5 000 Pa ~~ 2500*10*.2
- 500 Pa ;; 20 000 Pa ;; 2 500 Pa
> p = ρga với vật hình trụ, hộp đặt đứng.
? Cột thủy ngân cao 760 mm (ρ = 13 600 kg/m³, g = 9,8 m/s²) gây áp suất khoảng
= 101 300 Pa ~~ 13600*9.8*.76
- 7 600 Pa ;; 133 000 Pa ;; 10 130 Pa
> Bằng áp suất khí quyển tiêu chuẩn.
? Nếu thay thủy ngân bằng nước để đo áp suất khí quyển 101 300 Pa (g = 9,8 m/s²) thì cột nước cao khoảng
= 10,3 m ~~ 101300/9800
- 0,76 m ;; 1,03 m ;; 13,6 m
> h = 101 300 : 9 800.
?ds Ống chữ U hai nhánh giống nhau chứa nước (ρ = 1 000 kg/m³). Đổ dầu (ρ = 800 kg/m³) vào nhánh trái thành cột cao 15 cm.
+ Tại mặt phân cách nước và dầu, áp suất bằng áp suất ở điểm cùng độ cao trong nhánh phải. > Cùng mặt phẳng ngang trong cùng chất lỏng nước.
+ Cột nước bên phải cao hơn mặt phân cách 12 cm. > 800 · 15 : 1 000. ~~ gan(800*15/1000,12)
- Mặt thoáng hai nhánh ngang nhau. > Dầu cao hơn 3 cm.
+ Nếu dùng chất lỏng nhẹ hơn dầu, cùng cột 15 cm, cột nước bên phải thấp hơn 12 cm. > h nước tỉ lệ với ρ.
?ds Một phiến đá 50 cm × 40 cm × 10 cm, khối lượng 52 kg, g = 10 m/s².
+ Thể tích là 0,02 m³. > 0,5 · 0,4 · 0,1. ~~ gan(.5*.4*.1,.02)
+ Khối lượng riêng là 2 600 kg/m³. > 52 : 0,02. ~~ gan(52/.02,2600)
+ Áp suất nhỏ nhất lên nền là 2 600 Pa. > 520 : 0,2. ~~ gan(520/.2,2600)
- Áp suất lớn nhất lên nền là 10 400 Pa. > 520 : (0,4 · 0,1) = 13 000 Pa. ~~ gan(520/.04,10400)
?so Người thợ lặn chịu áp suất do nước tối đa 300 kPa (không kể khí quyển), ρ = 1 000 kg/m³, g = 10 m/s². Độ sâu tối đa là bao nhiêu mét? | 300/10 | m
> h = 300 000 : 10 000 = 30 m.
?so Một thỏi vàng 1 kg, ρ = 19 300 kg/m³. Tính thể tích theo cm³, làm tròn đến hàng phần mười. | round(1/19300*1e6,1) | cm³
> V = 1 : 19 300 ≈ 5,18 · 10⁻⁵ m³ ≈ 51,8 cm³.
?so Bàn 4 chân nặng 20 kg, trên có vật 12 kg, mỗi chân tiếp xúc 8 cm², g = 10 m/s². Tính áp suất lên sàn theo kPa. | 320/.0032/1000 | kPa
> p = 320 : 0,0032 = 100 000 Pa = 100 kPa.
?so Áp suất khí quyển 100 kPa, ρ nước = 1 000 kg/m³, g = 10 m/s². Tính áp suất tổng cộng ở độ sâu 25 m theo kPa. | 100+250 | kPa
> 100 + 250 = 350 kPa.
?tl Người ta hòa 1 lít rượu (800 kg/m³) với 4 lít nước (1 000 kg/m³), giả sử thể tích không hao hụt. Tính khối lượng riêng hỗn hợp. Thực tế thể tích hỗn hợp hơi nhỏ hơn 5 lít, khi đó khối lượng riêng thay đổi thế nào?
> m = 0,8 + 4 = 4,8 kg; V = 5 lít = 0,005 m³; ρ = 960 kg/m³.<br>Thể tích thực nhỏ hơn mà khối lượng không đổi nên khối lượng riêng lớn hơn 960 kg/m³ một chút. ~~ gan(4.8/.005,960)
?tl Một ngôi nhà có bể nước trên mái, mặt nước cách vòi tầng trệt 12 m và cách vòi tầng 3 là 4 m. Tính áp suất do nước ở hai vòi khi khóa (ρ = 1 000 kg/m³, g = 10 m/s²). Vòi nào chảy mạnh hơn?
> Tầng trệt: 1 000 · 10 · 12 = 120 kPa; tầng 3: 40 kPa. Vòi tầng trệt chảy mạnh hơn vì áp suất lớn hơn. Vòi tầng cao chảy yếu, thường phải lắp bơm tăng áp. ~~ 1000*10*12==120000
# nc | Bài tập vận dụng | Nâng cao | 35
? Bình hình trụ có diện tích đáy 50 cm² chứa nước. Thả khối gỗ 200 g nổi trên mặt nước, g = 10 m/s². Áp suất ở đáy bình tăng thêm
= 400 Pa ~~ 2/.005
- 40 Pa ;; 200 Pa ;; 0 Pa
> Áp lực lên đáy tăng thêm đúng bằng trọng lượng khối gỗ: 2 : 0,005.
? Quả cầu đồng bề ngoài thể tích 100 cm³, khối lượng 445 g, ρ đồng = 8,9 g/cm³. Thể tích phần rỗng là
= 50 cm³ ~~ 100-445/8.9
- 100 cm³ ;; 45 cm³ ;; 25 cm³
> Thể tích đồng 445 : 8,9 = 50 cm³.
? Áp lực của nước lên một mặt bên hình chữ nhật của bể, rộng 2 m, nước sâu 1 m, ρ = 1 000 kg/m³, g = 10 m/s² (không kể khí quyển) là
= 10 000 N ~~ .5*10000*1*2
- 20 000 N ;; 5 000 N ;; 40 000 N
> Áp suất tăng đều từ 0 đến 10 000 Pa, trung bình 5 000 Pa trên 2 m².
? Trong ống chữ U chứa thủy ngân, một nhánh nối với bình khí, nhánh kia hở. Mực thủy ngân nhánh hở cao hơn 10 cm, pₐ = 76 cmHg. Áp suất khí trong bình là
= 86 cmHg ~~ 76+10
- 66 cmHg ;; 76 cmHg ;; 10 cmHg
> p = pₐ + 10 cmHg.
?ds Bể cá kính dài 1 m, rộng 0,5 m, chứa nước cao 0,6 m, ρ = 1 000 kg/m³, g = 10 m/s², chỉ xét áp suất của nước.
+ Áp suất ở đáy là 6 000 Pa. > 1 000 · 10 · 0,6. ~~ gan(1000*10*.6,6000)
+ Áp lực lên đáy là 3 000 N. > 6 000 · 0,5. ~~ gan(6000*.5,3000)
+ Áp lực lên mặt kính dài 1 m là 1 800 N. > 3 000 · 0,6 · 1. ~~ gan(3000*.6,1800)
- Nếu nước cao gấp đôi thì áp lực lên mặt kính này gấp đôi. > Cả áp suất trung bình và diện tích đều gấp đôi nên áp lực gấp 4.
?so Một chất lỏng có áp suất tại độ sâu 1,5 m là 118 kPa và tại độ sâu 4 m là 138 kPa, g = 10 m/s². Tính khối lượng riêng của chất lỏng. | 20000/25 | kg/m³
> ρ = 20 000 : (10 · 2,5) = 800 kg/m³.
?so Kích thủy lực: pit-tông nhỏ bán kính 1 cm, pit-tông lớn bán kính 10 cm. Cần lực bao nhiêu N ở pit-tông nhỏ để nâng xe 1 500 kg, g = 10 m/s²? | 15000/100 | N
> Tỉ số diện tích 100; F = 15 000 : 100 = 150 N.
?tl Chứng minh công thức Δp = ρgΔh bằng cách xét cân bằng của một khối chất lỏng hình trụ thẳng đứng.
> Xét khối trụ diện tích đáy S, cao Δh trong chất lỏng đứng yên. Các lực theo phương thẳng đứng: áp lực lên đáy trên p₁S hướng xuống, áp lực lên đáy dưới p₂S hướng lên, trọng lực mg = ρSΔh·g hướng xuống.<br>Cân bằng: p₂S = p₁S + ρSΔh·g nên p₂ − p₁ = ρgΔh.
?tl Khi truyền dịch cho bệnh nhân, vì sao phải treo chai dịch cao hơn tay người bệnh? Nếu áp suất máu tĩnh mạch lớn hơn áp suất khí quyển 2 kPa, dịch có ρ = 1 020 kg/m³, g = 10 m/s² thì cần treo cao tối thiểu bao nhiêu?
> Cột dịch phải tạo áp suất lớn hơn phần áp suất máu cao hơn khí quyển thì dịch mới chảy vào tĩnh mạch.<br>ρgh ≥ 2 000 Pa, h ≥ 2 000 : 10 200 ≈ 0,196 m, tức khoảng 20 cm. Thực tế treo cao hơn nhiều để dịch chảy đều và bù ma sát trong dây. ~~ gan(2000/10200,.196)
""")
