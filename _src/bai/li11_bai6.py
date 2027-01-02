from ly11 import bai
B = bai(6, "Dao động tắt dần. Dao động cưỡng bức. Hiện tượng cộng hưởng", "🌉", """
📉 | Dao động tắt dần | Biên độ giảm dần do lực cản
🔁 | Dao động cưỡng bức | Tần số bằng tần số ngoại lực
🎯 | Cộng hưởng | f = f₀, biên độ cực đại
🌉 | Có lợi và có hại | Cầu, nhà cao tầng, hộp đàn
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Dao động tắt dần
{{dt([(DO,"",lambda s: 4*exp(-.35*s)*cos(2*pi*s))],(0,6,1),(-4,4,2))}}
: a) Dao động tắt dần có [[biên độ|tần số góc|pha ban đầu]] giảm dần theo thời gian.
: b) Nguyên nhân là lực [[cản (ma sát, lực cản môi trường)|đàn hồi|hấp dẫn]] làm cơ năng chuyển hóa dần thành [[nhiệt năng|điện năng|hóa năng]].
: c) Lực cản càng lớn thì dao động tắt càng [[nhanh|chậm]].
: d) Bộ giảm xóc xe máy ứng dụng dao động [[tắt dần|cưỡng bức|duy trì]].
@ Hoạt động 2. Dao động cưỡng bức
Tác dụng vào hệ một ngoại lực biến thiên điều hòa F = F₀cosΩt.
: a) Sau giai đoạn chuyển tiếp, hệ dao động với tần số bằng tần số [[của ngoại lực|riêng của hệ|trung bình của hai tần số]].
: b) Biên độ dao động cưỡng bức khi đã ổn định [[không đổi|giảm dần|tăng mãi]].
: c) Biên độ này phụ thuộc vào biên độ ngoại lực, lực cản và [[độ chênh lệch giữa tần số ngoại lực và tần số riêng|pha ban đầu của ngoại lực|màu sắc của vật]].
@ Hoạt động 3. Hiện tượng cộng hưởng
{{dt([(DO,"(1)",lambda f: 1/sqrt((1-(f/2)**2)**2+(.2*f/2)**2)),(XA,"(2)",lambda f: 1/sqrt((1-(f/2)**2)**2+(.5*f/2)**2))],(0,4,1),(0,5,1),"f (Hz)","A (cm)")}}
: a) Biên độ dao động cưỡng bức đạt cực đại khi tần số ngoại lực [[bằng tần số riêng của hệ|rất lớn|bằng 0]]. Hiện tượng đó gọi là [[cộng hưởng|tắt dần|giao thoa]].
: b) Từ đồ thị, tần số riêng của hệ khoảng [[2 Hz|1 Hz|4 Hz|5 Hz]].
: c) Đường (1) có đỉnh nhọn và cao hơn nên ứng với lực cản [[nhỏ hơn|lớn hơn]].
@ Hoạt động 4. Cộng hưởng có lợi hay có hại?
% Có lợi | Có hại
* Hộp đàn ghi ta làm âm thanh to hơn :: Có lợi
* Đoàn quân đi đều bước qua cầu :: Có hại
* Lò vi sóng làm nóng thức ăn nhờ làm phân tử nước dao động mạnh :: Có lợi
* Khung xe rung mạnh ở một tốc độ máy nhất định :: Có hại
* Tòa nhà rung mạnh khi động đất có tần số gần tần số riêng :: Có hại
@@ II. Luyện tập
@ Bài 1. Tính biên độ giảm dần
Một con lắc dao động tắt dần, biên độ giảm 5% sau mỗi chu kì, biên độ đầu 10 cm.
~ gan(1-.95**2, .0975) and gan(10*.95**2, 9.025)
: a) Sau 1 chu kì biên độ còn [[9,5 cm|9 cm|5 cm]].
: b) Sau 2 chu kì biên độ còn khoảng [[9,03 cm|9 cm|8,5 cm]].
: c) Cơ năng mất đi sau 1 chu kì khoảng [[9,75%|5%|10,25%]].
@ Bài 2. Cộng hưởng với con lắc lò xo
m = 250 g, k = 100 N/m, ngoại lực F = F₀cosΩt.
~ gan(sqrt(100/.25), 20) and gan(20/2/pi, 3.18)
: a) Tần số góc riêng ω₀ = [[20 rad/s|400 rad/s|10 rad/s]].
: b) Biên độ dao động lớn nhất khi Ω = [[20 rad/s|10 rad/s|40 rad/s]], tức là f ≈ [[3,2 Hz|20 Hz|0,3 Hz]].
: c) Khi Ω tăng từ 20 rad/s đến 30 rad/s thì biên độ [[giảm|tăng|không đổi]].
@w Bài 3. Trình bày lời giải
Một người xách xô nước, mỗi bước đi dài 45 cm. Chu kì dao động riêng của nước trong xô là 0,3 s. Người đó đi với tốc độ nào thì nước sóng sánh mạnh nhất?
> Mỗi bước tác dụng lên xô một lần: chu kì ngoại lực T = s/v. Cộng hưởng khi T = T₀: v = 0,45 : 0,3 = 1,5 m/s.
@@ III. Vận dụng
@w Bài 4. Đẩy xích đu
Muốn xích đu lên cao dần mà tốn ít sức, người đẩy phải đẩy như thế nào? Giải thích.
> Đẩy đều đặn mỗi khi xích đu vừa đến biên phía người đẩy và bắt đầu đi ra, tức là với tần số bằng tần số riêng của xích đu. Khi đó xảy ra cộng hưởng, mỗi lần đẩy đều bổ sung năng lượng nên biên độ tăng dần.
@w Bài 5. Con lắc giảm chấn trong nhà cao tầng
Tòa tháp Taipei 101 có quả cầu thép nặng 660 tấn treo gần đỉnh. Nó có tác dụng gì khi có gió mạnh, động đất?
> Quả cầu là hệ giảm chấn: khi tòa nhà lắc, quả cầu dao động lệch pha, kéo tòa nhà ngược lại và các bộ giảm xóc gắn với nó biến cơ năng thành nhiệt. Nhờ đó biên độ dao động của tòa nhà giảm, tránh cộng hưởng nguy hiểm.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Dao động tắt dần là dao động có
= biên độ giảm dần theo thời gian
- tần số giảm dần đến 0 rồi tăng lại
- li độ luôn giảm theo thời gian
- biên độ không đổi
> Theo định nghĩa.
? Nguyên nhân làm dao động tắt dần là
= lực cản của môi trường
- lực đàn hồi của lò xo
- trọng lực của vật
- khối lượng của vật
> Lực cản làm tiêu hao cơ năng.
? Dao động cưỡng bức ổn định có tần số bằng
= tần số của ngoại lực cưỡng bức
- tần số riêng của hệ
- tổng tần số riêng và tần số ngoại lực
- hiệu tần số riêng và tần số ngoại lực
> Hệ bị buộc dao động theo ngoại lực.
? Hiện tượng cộng hưởng xảy ra khi
= tần số ngoại lực bằng tần số riêng của hệ
- tần số ngoại lực lớn hơn nhiều tần số riêng
- lực cản rất lớn
- biên độ ngoại lực bằng 0
> Khi đó biên độ dao động cưỡng bức cực đại.
? Biên độ dao động cưỡng bức **không** phụ thuộc vào
= pha ban đầu của ngoại lực
- biên độ ngoại lực
- tần số ngoại lực
- lực cản của môi trường
> Pha ban đầu chỉ phụ thuộc cách chọn gốc thời gian.
? Ứng dụng của dao động tắt dần là
= bộ giảm xóc của xe
- đồng hồ quả lắc
- hộp đàn ghi ta
- lò vi sóng
> Cần dao động tắt nhanh để xe êm.
? Ví dụ nào là cộng hưởng có lợi?
= Hộp cộng hưởng của đàn
- Cầu rung mạnh do gió
- Máy giặt rung mạnh khi vắt
- Nhà rung mạnh do động đất
> Hộp đàn làm âm to hơn.
? Trong dao động tắt dần, đại lượng giảm dần theo thời gian là
= cơ năng và biên độ
- khối lượng
- tần số riêng
- gia tốc trọng trường
> Cơ năng chuyển thành nhiệt.
? Vì sao khi qua cầu đoàn quân không được đi đều bước?
= Để tránh cộng hưởng làm cầu rung mạnh
- Để giảm khối lượng đoàn quân
- Để tăng ma sát với mặt cầu
- Để đi nhanh hơn
> Tần số bước chân có thể trùng tần số riêng của cầu.
? Khi lực cản của môi trường nhỏ thì hiện tượng cộng hưởng
= rõ nét hơn
- kém rõ nét hơn
- không xảy ra
- không thay đổi
> Đỉnh đồ thị cao và nhọn hơn.
? Một hệ có tần số riêng 5 Hz chịu ngoại lực tần số 8 Hz. Khi ổn định hệ dao động với tần số
= 8 Hz
- 5 Hz
- 3 Hz
- 13 Hz
> Bằng tần số ngoại lực.
? Để duy trì dao động của con lắc đồng hồ người ta
= bổ sung năng lượng cho con lắc đúng bằng phần mất đi sau mỗi chu kì
- làm mất hẳn lực cản
- tăng khối lượng con lắc
- giảm chiều dài con lắc liên tục
> Năng lượng lấy từ dây cót hoặc pin.
? Con lắc đơn dao động trong không khí, trong nước và trong dầu nhớt. Dao động tắt nhanh nhất trong
= dầu nhớt
- không khí
- nước
- cả ba như nhau
> Lực cản của dầu nhớt lớn nhất.
? Một hệ có tần số riêng f₀. Khi tăng dần tần số f của ngoại lực từ 0 đến lớn hơn f₀ rất nhiều, biên độ dao động
= tăng đến cực đại rồi giảm
- luôn tăng
- luôn giảm
- không đổi
> Cực đại khi f gần bằng f₀.
? Dao động của thân xe buýt khi dừng chờ mà máy vẫn nổ là
= dao động cưỡng bức
- dao động tự do
- dao động tắt dần
- dao động điều hòa tự do
> Do động cơ tác dụng lực tuần hoàn.
?ds Về dao động tắt dần.
+ Cơ năng của vật giảm dần. > Chuyển thành nhiệt.
- Dao động tắt dần luôn có hại. > Giảm xóc là ứng dụng có lợi.
+ Lực cản càng lớn thì tắt càng nhanh. > Cơ năng tiêu hao nhanh hơn.
- Dao động tắt dần là dao động điều hòa. > Biên độ thay đổi nên không điều hòa.
?ds Về dao động cưỡng bức và cộng hưởng.
+ Dao động cưỡng bức ổn định có biên độ không đổi. > Năng lượng bổ sung bù phần hao phí.
+ Khi cộng hưởng, biên độ dao động cưỡng bức lớn nhất. > Theo định nghĩa.
- Tần số dao động cưỡng bức luôn bằng tần số riêng. > Bằng tần số ngoại lực.
- Cộng hưởng chỉ xảy ra với dao động cơ. > Còn có cộng hưởng điện, cộng hưởng từ…
?ds Một chiếc cầu có tần số dao động riêng 2 Hz.
+ Nếu đoàn người bước đều 120 bước mỗi phút thì có nguy cơ cộng hưởng. > 120 : 60 = 2 Hz.
- Nếu bước đều 60 bước mỗi phút thì biên độ dao động là lớn nhất. > 1 Hz, khác tần số riêng.
+ Bước không đều thì nguy cơ cộng hưởng giảm. > Không còn ngoại lực tuần hoàn ổn định.
+ Lắp bộ giảm chấn giúp giảm biên độ rung khi cộng hưởng. > Tăng lực cản.
?so Con lắc có chu kì dao động riêng 0,8 s. Để cộng hưởng, tần số ngoại lực phải là bao nhiêu? | 1.25 | Hz
> f = 1 : 0,8 = 1,25 Hz.
?so Nước trong xô có chu kì dao động riêng 0,5 s, mỗi bước đi dài 50 cm. Tốc độ đi làm nước sánh mạnh nhất là bao nhiêu m/s? | 1 | m/s
> v = 0,5 : 0,5 = 1 m/s.
?so Cơ năng ban đầu của con lắc là 0,4 J, sau một thời gian còn 0,15 J. Phần cơ năng đã chuyển thành nhiệt là bao nhiêu? | .25 | J
> 0,4 − 0,15 = 0,25 J.
# vd | Bài tập vận dụng | Trung bình | 40
? Dao động tắt dần có biên độ giảm 2% sau mỗi chu kì. Phần trăm cơ năng mất đi sau mỗi chu kì khoảng
= 4%
- 2%
- 1%
- 8%
~ gan(1-.98**2, .0396)
> 1 − 0,98² ≈ 3,96%.
? Con lắc đơn dài 1 m treo trong toa tàu, mỗi thanh ray dài 12,5 m. Lấy g = π² m/s². Con lắc dao động mạnh nhất khi tàu chạy với tốc độ
= 22,5 km/h
- 6,25 km/h
- 45 km/h
- 90 km/h
~ gan(12.5/2*3.6, 22.5)
> T₀ = 2 s; v = 12,5 : 2 = 6,25 m/s.
? Con lắc lò xo có m = 100 g, k = 40 N/m chịu ngoại lực tuần hoàn. Để biên độ lớn nhất, tần số góc ngoại lực là
= 20 rad/s
- 400 rad/s
- 0,05 rad/s
- 10 rad/s
> ω₀ = √(40 : 0,1).
? Con lắc lò xo có k = 10 N/m, khi ngoại lực có ω = 10 rad/s thì biên độ cực đại. Khối lượng vật là
= 100 g
- 1 kg
- 10 g
- 200 g
> m = k : ω².
? Bốn con lắc đơn dài 0,25 m; 0,5 m; 1 m; 2 m cùng treo trên một thanh ngang cùng với con lắc điều khiển dài 1 m. Khi con lắc điều khiển dao động, con lắc dao động mạnh nhất có chiều dài
= 1 m
- 2 m
- 0,25 m
- 0,5 m
> Cùng chiều dài nên cùng tần số riêng.
? Đồ thị biên độ dao động cưỡng bức theo tần số như hình. Tần số riêng của hệ khoảng{{dt([(DO,"",lambda f: 1/sqrt((1-(f/6)**2)**2+(.22*f/6)**2))],(0,12,2),(0,5,1),"f (Hz)","A (cm)")}}
= 6 Hz
- 4,5 Hz
- 12 Hz
- 2 Hz
> Ứng với đỉnh đồ thị.
? Ngoại lực có tần số 4 Hz và 6 Hz (cùng biên độ) lần lượt tác dụng lên hệ có tần số riêng 7 Hz. Biên độ tương ứng A₁, A₂ thỏa
= A₁ < A₂
- A₁ > A₂
- A₁ = A₂
- A₁ = 1,5A₂
> 6 Hz gần tần số riêng hơn.
? Một xe máy chạy trên đường lát gạch, cứ 9 m có một rãnh nhỏ. Chu kì dao động riêng của khung xe trên giảm xóc là 1,5 s. Xe bị xóc mạnh nhất khi chạy với tốc độ
= 21,6 km/h
- 6 km/h
- 13,5 km/h
- 48,6 km/h
> 9 : 1,5 = 6 m/s.
? Con lắc dao động tắt dần, ban đầu biên độ 10 cm, sau 5 chu kì còn 8 cm. Phần trăm cơ năng mất đi sau 5 chu kì là
= 36%
- 20%
- 64%
- 4%
> 1 − 0,8².
? Ly rượu có thể vỡ khi ca sĩ hát một nốt cao kéo dài vì
= tần số âm trùng tần số riêng của ly gây cộng hưởng
- âm thanh làm ly nóng lên
- âm thanh làm áp suất khí quyển giảm
- ly tự dao động tắt dần
> Biên độ dao động của thành ly vượt giới hạn bền.
?ds Con lắc lò xo nằm ngang k = 50 N/m, m = 500 g dao động tắt dần với biên độ đầu 10 cm.
+ Cơ năng ban đầu là 0,25 J. > ½·50·0,01.
+ Khi dừng hẳn, nhiệt lượng tỏa ra khoảng 0,25 J. > Coi như vật dừng ở vị trí cân bằng.
- Tần số góc riêng là 100 rad/s. > √(50 : 0,5) = 10 rad/s.
- Muốn dao động không tắt chỉ cần tăng khối lượng vật. > Phải bổ sung năng lượng bù hao phí.
?ds Một hệ chịu ngoại lực F = 2cos(10πt) (N).
+ Tần số ngoại lực là 5 Hz. > 10π : 2π.
+ Khi ổn định, hệ dao động với chu kì 0,2 s. > Bằng chu kì ngoại lực.
- Hệ luôn cộng hưởng với ngoại lực này. > Chỉ khi tần số riêng bằng 5 Hz.
+ Nếu tăng biên độ ngoại lực lên 4 N thì biên độ dao động tăng. > Biên độ dao động phụ thuộc biên độ ngoại lực.
?so Con lắc đơn có chiều dài 64 cm, g = π² m/s², chịu ngoại lực tuần hoàn. Chu kì ngoại lực để cộng hưởng là bao nhiêu? | 1.6 | s
> T = 2π√(0,64 : π²) = 1,6 s.
?so Mỗi chu kì, con lắc đồng hồ mất 0,2 mJ. Con lắc có chu kì 2 s. Trong 1 giờ phải bổ sung bao nhiêu jun? | 1800*.2e-3 | J
> Số chu kì 3600 : 2 = 1800; 1800·0,2 mJ = 360 mJ = 0,36 J.
?so Biên độ dao động tắt dần giảm 10% mỗi chu kì. Sau 2 chu kì, cơ năng còn bao nhiêu phần trăm so với ban đầu? | .9**4*100 | %
> A₂ = 0,81A; W₂ = 0,81² W = 0,6561W, tức 65,61%.
?tl Một con lắc đơn dài 50 cm treo trên trần một toa tàu. Con lắc bị kích thích mỗi khi bánh xe qua chỗ nối hai thanh ray, mỗi thanh dài 12 m. Lấy g = 9,8 m/s². Tính tốc độ tàu để con lắc dao động mạnh nhất.
~ gan(2*pi*sqrt(.5/9.8), 1.42) and gan(12/1.419, 8.46) and gan(8.46*3.6, 30.4)
> T₀ = 2π√(0,5 : 9,8) ≈ 1,42 s. Cộng hưởng khi thời gian đi qua một thanh ray bằng T₀: v = 12 : 1,42 ≈ 8,5 m/s ≈ 30,4 km/h.
?tl Nêu hai cách để giảm rung cho máy giặt khi vắt và giải thích dựa vào kiến thức về dao động cưỡng bức.
> 1) Kê máy chắc, cân bằng, xếp quần áo đều trong lồng: giảm biên độ ngoại lực do khối lượng lệch tâm.<br>2) Dùng chân đế cao su, bộ giảm chấn: tăng lực cản làm giảm biên độ.<br>Ngoài ra nhà sản xuất chọn tốc độ vắt khác xa tần số riêng của máy để tránh cộng hưởng.
# nc | Bài tập nâng cao | Nâng cao | 35
? Con lắc lò xo nằm ngang k, m, hệ số ma sát trượt μ. Độ giảm biên độ sau mỗi nửa chu kì là
= $\dfrac{2\mu mg}{k}$
- $\dfrac{4\mu mg}{k}$
- $\dfrac{\mu mg}{k}$
- $\dfrac{\mu mg}{2k}$
> ½k(A₁² − A₂²) = μmg(A₁ + A₂).
? Con lắc lò xo k = 100 N/m, m = 100 g, μ = 0,1, g = 10 m/s², biên độ đầu 5 cm. Độ giảm biên độ sau mỗi chu kì là
= 4 mm
- 2 mm
- 1 mm
- 8 mm
~ gan(4*.1*.1*10/100, .004)
> 4μmg/k.
? Với con lắc ở câu trên, tổng quãng đường vật đi được đến khi dừng (coi dừng ở vị trí cân bằng) khoảng
= 1,25 m
- 0,125 m
- 2,5 m
- 12,5 m
~ gan(.5*100*.0025/(.1*.1*10), 1.25)
> ½kA² = μmg·s.
? Khi tần số ngoại lực là f₁ = 3 Hz hoặc f₂ = 7 Hz thì biên độ dao động bằng nhau. Tần số riêng f₀ của hệ
= nằm trong khoảng từ 3 Hz đến 7 Hz
- nhỏ hơn 3 Hz
- lớn hơn 7 Hz
- bằng 3 Hz
> Đỉnh cộng hưởng nằm giữa hai giá trị có cùng biên độ.
?ds Đồ thị biên độ theo tần số của hai hệ giống nhau đặt trong không khí (1) và trong nước (2).
+ Đỉnh của đồ thị (1) cao hơn đỉnh của đồ thị (2). > Lực cản không khí nhỏ hơn.
- Khi cộng hưởng trong không khí không có lực cản nên biên độ vô hạn. > Vẫn có lực cản nên biên độ hữu hạn.
+ Trong nước, hiện tượng cộng hưởng kém rõ nét hơn. > Đỉnh thấp và tù.
+ Khi ổn định, hai hệ chịu cùng ngoại lực dao động cùng tần số. > Bằng tần số ngoại lực.
?so Con lắc đơn có cơ năng đầu 0,5 J, dao động tắt dần, sau 100 s thì dừng. Để duy trì dao động với biên độ đầu, cần công suất trung bình khoảng bao nhiêu mW (ước tính bằng công suất hao phí trung bình)? | 5 | mW
> P = 0,5 : 100 = 0,005 W = 5 mW.
?so Một tấm ván có tần số riêng 2,5 Hz bắc qua mương. Bé đi mỗi bước 40 cm qua ván. Bé phải tránh tốc độ bao nhiêu m/s? | 1 | m/s
> v = 0,4·2,5 = 1 m/s.
?tl Con lắc lò xo nằm ngang k = 40 N/m, m = 200 g, μ = 0,05, g = 10 m/s². Kéo vật lệch 6 cm rồi thả nhẹ. Tính tốc độ lớn nhất của vật.
~ gan(.05*.2*10/40, .0025) and gan(sqrt(200)*.0575, .813)
> Tốc độ lớn nhất khi lực đàn hồi cân bằng với ma sát lần đầu: kx₀ = μmg nên x₀ = 0,1 : 40 = 2,5 mm.<br>½kA² − ½kx₀² − μmg(A − x₀) = ½mv². Biến đổi: v = ω(A − x₀) = √200·(0,06 − 0,0025) ≈ 0,81 m/s.
?tl Thiết kế một thí nghiệm đơn giản cho thấy hiện tượng cộng hưởng với các con lắc đơn. Nêu dụng cụ, cách làm, kết quả dự kiến.
> Dụng cụ: một sợi dây căng ngang giữa hai giá, 4 con lắc đơn có chiều dài khác nhau, trong đó có hai con lắc cùng chiều dài.<br>Cách làm: treo các con lắc vào dây ngang; kéo lệch một trong hai con lắc cùng chiều dài rồi thả.<br>Kết quả: dao động truyền qua dây ngang, con lắc cùng chiều dài (cùng tần số riêng) dao động mạnh dần lên rõ rệt, các con lắc khác chỉ dao động nhẹ.
""")
