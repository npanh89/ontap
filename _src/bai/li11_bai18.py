from ly11 import bai
B = bai(18, "Điện trường đều", "🟰", """
🟰 | Điện trường đều | Cường độ như nhau tại mọi điểm
🔋 | Hai bản phẳng song song | E = U/d
🏹 | Điện tích bay vào điện trường | Chuyển động giống vật bị ném
🫀 | Ứng dụng | Máy lọc không khí, màng tế bào, ống tia điện tử
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Thế nào là điện trường đều?
{{suc("ban")}}
: a) Điện trường đều có cường độ điện trường tại mọi điểm [[bằng nhau cả hướng lẫn độ lớn|bằng nhau về độ lớn, khác hướng|khác nhau]].
: b) Đường sức của điện trường đều là các đường thẳng [[song song và cách đều nhau|đồng quy tại một điểm|cong, khép kín]].
: c) Hai bản phẳng rộng, song song, tích điện trái dấu, bằng nhau về độ lớn tạo ra ở giữa (không xét gần mép) điện trường [[đều|mạnh dần về bản âm|bằng 0]].
: d) Chiều của đường sức: từ [[bản dương sang bản âm|bản âm sang bản dương]].
@ Hoạt động 2. Cường độ điện trường giữa hai bản
{{ban()}}
Hiệu điện thế giữa hai bản là U, khoảng cách giữa hai bản là d: $E = \dfrac{U}{d}$.
: a) Giữ nguyên d, tăng U gấp đôi thì E [[tăng gấp đôi|giảm một nửa|không đổi]].
: b) Giữ nguyên U, tăng d gấp đôi thì E [[giảm một nửa|tăng gấp đôi|không đổi]].
: c) U = 120 V, d = 4 cm: E = [[3000 V/m|30 V/m|480 V/m|4800 V/m]].
: d) Từ công thức này ta thấy đơn vị của E là [[V/m|V·m|V/m²]].
~ gan(120/.04, 3000)
! khi tính E theo V/m phải đổi d ra mét.
@ Hoạt động 3. Điện tích chuyển động dọc theo đường sức
Điện tích q > 0, khối lượng m được thả không vận tốc đầu trong điện trường đều E (bỏ qua trọng lực).
: a) Lực điện F = qE [[không đổi|tăng dần|giảm dần]], nên gia tốc a = [[qE/m|mE/q|qm/E]] không đổi.
: b) Điện tích chuyển động thẳng [[nhanh dần đều|chậm dần đều|đều]] theo [[chiều|ngược chiều]] đường sức.
: c) Nếu thay bằng electron thì electron chuyển động [[ngược chiều|cùng chiều]] đường sức.
@ Hoạt động 4. Điện tích bay vào theo phương vuông góc với đường sức
{{ban(q="-")}}
Electron bay vào với vận tốc v₀ song song với hai bản, bỏ qua trọng lực.
: a) Theo phương song song với hai bản, electron chuyển động [[thẳng đều|nhanh dần đều|chậm dần đều]]: x = v₀t.
: b) Theo phương vuông góc với hai bản, electron chuyển động [[nhanh dần đều không vận tốc đầu|thẳng đều|chậm dần đều]]: y = at²/2.
: c) Quỹ đạo là một nhánh [[parabol|đường tròn|đường thẳng|hypebol]], lệch về phía bản [[dương|âm]].
: d) Chuyển động này giống với chuyển động của vật [[bị ném ngang|rơi tự do|thẳng đều]] trong trọng trường.
@@ II. Luyện tập
@ Bài 1. Bảng tính nhanh E = U/d
% 2000 V/m | 5 cm | 60 V
* U = 20 V, d = 1 cm. E = ? :: 2000 V/m
* U = 100 V, E = 2000 V/m. d = ? :: 5 cm
* E = 3000 V/m, d = 2 cm. U = ? :: 60 V
@ Bài 2. Electron giữa hai bản
Hai bản phẳng cách nhau 2 cm, hiệu điện thế 91 V. Electron (m = 9,1·10⁻³¹ kg, điện tích −1,6·10⁻¹⁹ C) ở sát bản âm, không vận tốc đầu.
~ gan(91/.02, 4550) and gan(e_*4550, 7.28e-16) and gan(e_*4550/me, 8e14) and gan(sqrt(2*8e14*.02), 5.66e6)
: a) Cường độ điện trường E = [[4550 V/m|1,82 V/m|455 V/m]].
: b) Lực điện F = [[7,28·10⁻¹⁶ N|7,28·10⁻¹⁹ N|1,6·10⁻¹⁹ N]].
: c) Gia tốc a = [[8·10¹⁴ m/s²|8·10¹² m/s²|10 m/s²]], hướng về bản [[dương|âm]].
: d) Tốc độ khi đến bản dương $v = \sqrt{2ad}$ ≈ [[5,7·10⁶ m/s|3,2·10¹³ m/s|3·10⁸ m/s]].
@w Bài 3. Trình bày lời giải
Một hạt bụi khối lượng 10⁻¹¹ g lơ lửng giữa hai bản phẳng nằm ngang cách nhau 5 mm, hiệu điện thế 76,5 V. Lấy g = 9,8 m/s². Tính điện tích của hạt bụi và cho biết hạt thừa hay thiếu bao nhiêu electron, biết bản trên tích điện dương.
~ gan(1e-14*9.8/(76.5/.005), 6.4e-18) and gan(6.4e-18/e_, 40)
> m = 10⁻¹⁴ kg. E = 76,5 : 0,005 = 15 300 V/m. Cân bằng: |q|E = mg nên |q| = 9,8·10⁻¹⁴ : 15 300 ≈ 6,4·10⁻¹⁸ C.<br>Điện trường hướng xuống, lực điện hướng lên nên q âm: hạt bụi thừa 6,4·10⁻¹⁸ : 1,6·10⁻¹⁹ = 40 electron.
@@ III. Vận dụng
@ Bài 4. Màng tế bào
Mặt trong và mặt ngoài của màng tế bào có hiệu điện thế 0,07 V, màng dày 8 nm.
~ gan(.07/8e-9, 8.75e6)
: a) Đổi 8 nm = [[8·10⁻⁹ m|8·10⁻⁶ m|8·10⁻¹² m]].
: b) Cường độ điện trường trong màng bằng [[8,75·10⁶ V/m|8,75·10³ V/m|5,6·10⁻¹⁰ V/m]].
: c) Mặt ngoài tích điện dương, mặt trong tích điện âm nên điện trường hướng [[từ ngoài vào trong|từ trong ra ngoài]].
@w Bài 5. Máy lọc không khí ion âm
Máy tạo ra nhiều ion âm phát vào phòng. Vì sao nhờ vậy mà bụi mịn, vi khuẩn lơ lửng trong không khí giảm đi?
> Ion âm bám vào hạt bụi, vi khuẩn làm chúng tích điện âm. Các hạt này bị hút về bản cực dương của máy, hoặc bị hút vào sàn, tường, đồ vật rồi bám lại, nên không còn lơ lửng trong không khí.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Điện trường đều là điện trường có
= cường độ điện trường tại mọi điểm bằng nhau cả về hướng và độ lớn
- cường độ điện trường tại mọi điểm chỉ bằng nhau về độ lớn
- đường sức là các đường tròn đồng tâm
- cường độ điện trường giảm đều theo khoảng cách
> Theo định nghĩa.
? Đường sức của điện trường đều là những đường thẳng
= song song, cùng chiều và cách đều nhau
- đồng quy
- song song, ngược chiều xen kẽ
- vuông góc với nhau
> Mật độ đường sức như nhau ở mọi nơi.
? Cường độ điện trường giữa hai bản phẳng song song tích điện trái dấu, cách nhau d, hiệu điện thế U là
= $E = \dfrac{U}{d}$
- $E = Ud$
- $E = \dfrac{d}{U}$
- $E = \dfrac{U}{d^2}$
> Công thức SGK.
? Giữa hai bản phẳng tích điện trái dấu, các đường sức điện
= vuông góc với hai bản, hướng từ bản dương sang bản âm
- vuông góc với hai bản, hướng từ bản âm sang bản dương
- song song với hai bản
- là các đường cong nối hai mép bản
> Trừ vùng gần mép.
? Hai bản phẳng cách nhau 2 cm, hiệu điện thế 50 V. Cường độ điện trường giữa hai bản là
= 2500 V/m
- 25 V/m
- 100 V/m
- 1000 V/m
> 50 : 0,02.
? Hai bản phẳng cách nhau 5 mm, cường độ điện trường 4000 V/m. Hiệu điện thế giữa hai bản là
= 20 V
- 200 V
- 2 V
- 800 V
~ gan(4000*.005, 20)
> U = Ed = 4000·0,005.
? Electron đứng yên được thả vào điện trường đều thì
= chuyển động ngược chiều đường sức
- chuyển động cùng chiều đường sức
- chuyển động vuông góc với đường sức
- tiếp tục đứng yên
> Electron mang điện âm.
? Proton đứng yên được thả vào điện trường đều (bỏ qua trọng lực) sẽ chuyển động
= thẳng nhanh dần đều theo chiều đường sức
- thẳng đều theo chiều đường sức
- thẳng nhanh dần đều ngược chiều đường sức
- theo đường parabol
> Lực điện không đổi, cùng chiều E.
? Điện tích bay vào điện trường đều theo phương vuông góc với đường sức (bỏ qua trọng lực) có quỹ đạo là
= một nhánh parabol
- đường thẳng
- đường tròn
- đường elip
> Giống chuyển động ném ngang.
? Khi điện tích bay vuông góc với đường sức trong điện trường đều, thành phần vận tốc theo phương ban đầu
= không đổi
- tăng đều
- giảm đều
- bằng 0
> Không có lực theo phương đó.
? Gia tốc của điện tích q, khối lượng m trong điện trường đều E có độ lớn
= $a = \dfrac{|q|E}{m}$
- $a = \dfrac{mE}{|q|}$
- $a = |q|Em$
- $a = \dfrac{|q|}{mE}$
> a = F : m.
? Giữ nguyên hiệu điện thế giữa hai bản, đưa hai bản lại gần để khoảng cách còn một nửa. Cường độ điện trường
= tăng gấp đôi
- giảm một nửa
- không đổi
- tăng gấp bốn
> E = U : d.
? Chỗ nào sau đây có thể xem là có điện trường đều?
= Vùng giữa hai bản kim loại phẳng rộng, song song, tích điện trái dấu
- Xung quanh một điện tích điểm
- Xung quanh hai điện tích trái dấu
- Bên ngoài một quả cầu tích điện
> Trừ vùng gần mép bản.
? Lực điện tác dụng lên một điện tích khi nó di chuyển trong điện trường đều
= không đổi
- tăng dần
- giảm dần
- đổi chiều liên tục
> F = qE, E không đổi.
? Ứng dụng nào sau đây **không** dựa vào tác dụng của điện trường lên điện tích?
= Đun nước bằng bếp gas
- Lọc bụi tĩnh điện
- Sơn tĩnh điện
- Ống phóng điện tử
> Bếp gas dùng năng lượng hóa học của nhiên liệu.
?ds Hai bản phẳng nằm ngang, cách nhau 4 cm, bản trên tích điện dương, hiệu điện thế 200 V.
+ Cường độ điện trường bằng 5000 V/m. > 200 : 0,04.
+ Vectơ cường độ điện trường hướng thẳng đứng xuống dưới. > Từ bản dương sang bản âm.
- Cường độ điện trường ở sát bản dương lớn hơn ở giữa. > Điện trường đều nên như nhau.
+ Điện tích âm đặt giữa hai bản chịu lực điện hướng lên. > Ngược chiều E.
?ds Một điện tích dương bay vào điện trường đều cùng chiều đường sức, bỏ qua trọng lực.
+ Điện tích chuyển động thẳng nhanh dần đều. > Lực cùng chiều vận tốc.
- Gia tốc của điện tích tăng dần. > Gia tốc không đổi.
+ Nếu bay ngược chiều đường sức, điện tích chuyển động chậm dần đều. > Lực ngược chiều vận tốc.
- Nếu là điện tích âm bay cùng chiều đường sức thì nó cũng nhanh dần đều. > Lực ngược chiều vận tốc nên chậm dần đều.
?ds Xét công thức E = U/d.
+ Áp dụng cho điện trường đều giữa hai bản phẳng song song. > Đúng điều kiện.
- d là độ dày của mỗi bản. > d là khoảng cách giữa hai bản.
- Với U không đổi, E tỉ lệ thuận với d. > Tỉ lệ nghịch.
+ Điện trường đủ mạnh có thể gây phóng điện qua không khí giữa hai bản. > Không khí khô bị đánh thủng ở khoảng 3·10⁶ V/m.
?so Hai bản phẳng cách nhau 8 mm có hiệu điện thế 24 V. Cường độ điện trường bằng bao nhiêu V/m? | 24/.008 | V/m
> E = 24 : 0,008 = 3000 V/m.
?so Trong điện trường đều E = 2500 V/m, điện tích 4 μC chịu lực điện bao nhiêu mN? | 2500*4e-6*1e3 | mN
> F = 4·10⁻⁶·2500 = 0,01 N = 10 mN.
?so Muốn có điện trường 6000 V/m giữa hai bản nối với hiệu điện thế 90 V thì khoảng cách giữa hai bản là bao nhiêu xentimét? | 90/6000*100 | cm
> d = 90 : 6000 = 0,015 m = 1,5 cm.
# vd | Bài tập vận dụng | Trung bình | 45
? Một giọt dầu khối lượng 3,2·10⁻¹⁵ kg có điện tích 3,2·10⁻¹⁸ C nằm cân bằng giữa hai bản nằm ngang cách nhau 1 cm. Lấy g = 10 m/s². Hiệu điện thế giữa hai bản là
= 100 V
- 10 V
- 1000 V
- 10 000 V
~ gan(3.2e-15*10/3.2e-18*.01, 100)
> E = mg : q = 10⁴ V/m, U = Ed = 100 V.
? Electron bay vào điện trường đều E = 910 V/m ngược chiều đường sức. Gia tốc của electron có độ lớn
= 1,6·10¹⁴ m/s²
- 1,6·10¹² m/s²
- 9,1·10¹⁴ m/s²
- 5,7·10⁻⁷ m/s²
~ gan(e_*910/me, 1.6e14)
> a = eE : m = 1,6·10⁻¹⁹·910 : (9,1·10⁻³¹).
? Electron bay theo phương ngang vào giữa hai bản nằm ngang, bản trên dương. Electron sẽ bị lệch{{ban(q="-")}}
= lên trên
- xuống dưới
- vào trong mặt phẳng hình
- không bị lệch
> Lực điện ngược chiều E nên hướng về bản dương ở trên.
? Một proton và một electron cùng đặt trong điện trường đều. So sánh độ lớn lực điện và gia tốc:
= lực bằng nhau, gia tốc electron lớn hơn
- lực bằng nhau, gia tốc bằng nhau
- lực lên electron lớn hơn, gia tốc electron lớn hơn
- lực lên proton lớn hơn, gia tốc bằng nhau
> |q| bằng nhau nên F bằng nhau; electron có khối lượng nhỏ hơn nhiều.
? Điện tích bay vuông góc với đường sức vào giữa hai bản dài L với vận tốc v₀. Thời gian điện tích ở trong điện trường (không chạm bản) là
= $t = \dfrac{L}{v_0}$
- $t = \dfrac{v_0}{L}$
- $t = \sqrt{\dfrac{2L}{a}}$
- $t = \dfrac{2L}{v_0}$
> Theo phương song song với bản, chuyển động thẳng đều.
? Hạt mang điện bay vuông góc với đường sức, tăng v₀ gấp đôi thì độ lệch y khi ra khỏi hai bản
= giảm 4 lần
- giảm 2 lần
- tăng 2 lần
- không đổi
> $y = \dfrac{1}{2}a\dfrac{L^2}{v_0^2}$.
? Hai bản phẳng cách nhau 10 cm, không khí bị đánh thủng khi E đạt 3·10⁶ V/m. Hiệu điện thế lớn nhất đặt được giữa hai bản là
= 3·10⁵ V
- 3·10⁷ V
- 3·10⁴ V
- 3·10⁶ V
~ gan(3e6*.1, 3e5)
> U = Ed.
? Điện trường giữa đám mây và mặt đất được coi là đều, cao 500 m, hiệu điện thế 10⁸ V. Cường độ điện trường là
= 2·10⁵ V/m
- 5·10¹⁰ V/m
- 2·10⁶ V/m
- 5·10⁵ V/m
~ gan(1e8/500, 2e5)
> E = U : d.
? Ion dương bay theo phương ngang với v₀ = 10⁵ m/s qua hai bản dài 10 cm, gia tốc do điện trường gây ra 2·10¹⁰ m/s². Độ lệch khi ra khỏi bản là
= 1 cm
- 2 cm
- 0,1 cm
- 10 cm
~ gan(.5*2e10*(1e-6)**2, .01)
> t = 0,1 : 10⁵ = 10⁻⁶ s; y = ½·2·10¹⁰·10⁻¹² = 0,01 m.
? Hạt bụi mang điện âm nằm cân bằng giữa hai bản nằm ngang. Giảm đột ngột hiệu điện thế giữa hai bản thì hạt bụi
= chuyển động xuống dưới
- chuyển động lên trên
- vẫn đứng yên
- chuyển động ngang
> Lực điện giảm, nhỏ hơn trọng lực.
?ds Hai bản phẳng thẳng đứng cách nhau 3 cm, U = 150 V. Một proton (m = 1,67·10⁻²⁷ kg) được thả không vận tốc đầu sát bản dương.
+ Cường độ điện trường là 5000 V/m. > 150 : 0,03.
+ Lực điện lên proton là 8·10⁻¹⁶ N. > 1,6·10⁻¹⁹·5000.
+ Gia tốc khoảng 4,8·10¹¹ m/s². > 8·10⁻¹⁶ : 1,67·10⁻²⁷.
- Proton đến bản âm với tốc độ khoảng 1,7·10⁷ m/s. > v = √(2ad) ≈ 1,7·10⁵ m/s.
~ gan(8e-16/1.67e-27, 4.8e11) and gan(sqrt(2*4.79e11*.03), 1.7e5, .02)
?ds Electron bay với v₀ = 2·10⁷ m/s song song với hai bản dài 4 cm, điện trường đều có E = 9100 V/m.
+ Thời gian bay qua hai bản là 2·10⁻⁹ s. > 0,04 : 2·10⁷.
+ Gia tốc có độ lớn 1,6·10¹⁵ m/s². > eE : m.
- Độ lệch khi ra khỏi bản là 6,4 mm. > y = ½·1,6·10¹⁵·4·10⁻¹⁸ = 3,2 mm.
+ Sau khi ra khỏi hai bản electron chuyển động thẳng đều. > Không còn lực tác dụng (bỏ qua trọng lực).
~ gan(e_*9100/me, 1.6e15) and gan(.5*1.6e15*4e-18, 3.2e-3)
?so Hạt bụi khối lượng 2·10⁻¹⁰ kg, điện tích −10⁻¹² C cân bằng giữa hai bản nằm ngang cách nhau 5 cm. Lấy g = 10 m/s². Hiệu điện thế giữa hai bản là bao nhiêu vôn? | 2e-10*10/1e-12*.05 | V
> E = mg : |q| = 2000 V/m; U = 2000·0,05 = 100 V.
?so Ion bay vào điện trường đều với v₀ = 2·10⁵ m/s song song với hai bản dài 8 cm. Thời gian ion ở giữa hai bản là bao nhiêu micrô giây? | .08/2e5*1e6 | μs
> t = 0,08 : (2·10⁵) = 4·10⁻⁷ s = 0,4 μs.
?so Điện tích q khối lượng 10⁻⁶ kg, q = 2 μC được thả trong điện trường đều E = 500 V/m nằm ngang. Gia tốc do lực điện gây ra là bao nhiêu m/s²? | 2e-6*500/1e-6 | m/s²
> a = 2·10⁻⁶·500 : 10⁻⁶ = 1000 m/s².
?tl Electron có tốc độ ban đầu 4·10⁶ m/s bay dọc theo chiều đường sức của điện trường đều E = 910 V/m. Electron đi được quãng đường bao nhiêu thì dừng lại? Sau đó chuyển động ra sao?
~ gan(16e12/(2*1.6e14), .05)
> Lực điện ngược chiều đường sức nên ngược chiều vận tốc, electron chậm dần đều với |a| = 1,6·10⁻¹⁹·910 : (9,1·10⁻³¹) = 1,6·10¹⁴ m/s².<br>s = v₀² : (2|a|) = 16·10¹² : (3,2·10¹⁴) = 0,05 m = 5 cm.<br>Sau khi dừng, electron chuyển động nhanh dần đều theo chiều ngược lại (ngược chiều đường sức).
?tl Hai bản phẳng nằm ngang dài 6 cm, cách nhau 2 cm, U = 182 V. Electron bay vào chính giữa theo phương ngang với tốc độ 3·10⁷ m/s. Electron có bay ra khỏi hai bản không? Độ lệch khi ra là bao nhiêu?
~ gan(182/.02, 9100) and gan(.5*1.6e15*4e-18, 3.2e-3)
> E = 182 : 0,02 = 9100 V/m; a = eE : m = 1,6·10¹⁵ m/s².<br>t = 0,06 : (3·10⁷) = 2·10⁻⁹ s; y = ½at² = 3,2·10⁻³ m = 3,2 mm.<br>Vì 3,2 mm < 10 mm nên electron bay ra khỏi hai bản.
# nc | Bài tập nâng cao | Nâng cao | 40
? Ion có điện tích q, khối lượng m, từ trạng thái nghỉ đi hết khoảng cách d giữa hai bản có hiệu điện thế U. Tốc độ khi đến bản kia là
= $v = \sqrt{\dfrac{2qU}{m}}$
- $v = \sqrt{\dfrac{qU}{m}}$
- $v = \sqrt{\dfrac{2qU}{md}}$
- $v = \dfrac{2qU}{m}$
> v² = 2ad = 2·(qU/md)·d.
? Từ kết quả trên, nếu tăng khoảng cách hai bản gấp đôi, giữ nguyên U, thì tốc độ của ion khi tới bản kia
= không đổi
- tăng gấp đôi
- giảm một nửa
- tăng √2 lần
> v chỉ phụ thuộc q, m, U.
? Proton và hạt alpha (điện tích 2e, khối lượng 4 lần proton) cùng được thả từ nghỉ trong một điện trường đều. Tỉ số gia tốc của proton và hạt alpha là
= 2
- 1/2
- 4
- 1
> a = qE/m: (1/1) : (2/4) = 2.
? Giọt dầu cân bằng giữa hai bản nằm ngang hiệu điện thế U₀. Khi hiệu điện thế giảm còn U₀/2 giọt dầu rơi xuống với gia tốc
= g/2
- g
- g/4
- 2g
> Lực điện còn mg/2, hợp lực mg/2.
?ds Một điện tích q > 0, khối lượng m bay vào giữa hai bản nằm ngang dài L, vận tốc v₀ song song với hai bản, điện trường hướng xuống. Bỏ qua trọng lực.
+ Phương trình quỹ đạo: $y = \dfrac{qE}{2mv_0^2}x^2$ (trục y hướng xuống). > Khử t từ x = v₀t, y = at²/2.
+ Khi ra khỏi hai bản, góc lệch α thỏa mãn $\tan\alpha = \dfrac{qEL}{mv_0^2}$. > v_y = aL/v₀.
- Tốc độ khi ra khỏi hai bản bằng v₀. > v = √(v₀² + v_y²) lớn hơn v₀.
+ Tăng E thì góc lệch tăng. > tanα tỉ lệ thuận với E.
?so Electron được tăng tốc từ nghỉ qua hiệu điện thế 455 V. Lấy m = 9,1·10⁻³¹ kg, e = 1,6·10⁻¹⁹ C. Tốc độ electron đạt được bằng bao nhiêu (đơn vị 10⁷ m/s, làm tròn đến hàng phần trăm)? | sqrt(2*e_*455/me)/1e7 | ·10⁷ m/s
> v = √(2eU/m) = √(1,6·10¹⁴) ≈ 1,26·10⁷ m/s.
?so Hạt mang điện bay vào giữa hai bản dài 10 cm với v₀ = 10⁶ m/s song song với bản, gia tốc do điện trường là 4·10¹² m/s². Góc lệch α khi ra khỏi bản có tanα bằng bao nhiêu? | 4e12*.1/1e12 |
> t = 10⁻⁷ s; v_y = at = 4·10⁵ m/s; tanα = 4·10⁵ : 10⁶ = 0,4.
?tl Hai bản phẳng nằm ngang cách nhau d = 2 cm, dài L = 5 cm. Electron bay vào chính giữa theo phương ngang với v₀ = 2·10⁷ m/s. Tính hiệu điện thế lớn nhất để electron vẫn bay ra khỏi hai bản.
~ gan(2*.01/(2.5e-9)**2, 3.2e15) and gan(3.2e15*me*.02/e_, 364)
> t = L : v₀ = 2,5·10⁻⁹ s. Điều kiện: y = ½at² ≤ d/2 = 0,01 m.<br>a ≤ 0,02 : (6,25·10⁻¹⁸) = 3,2·10¹⁵ m/s².<br>a = eU/(md) nên U ≤ amd : e = 3,2·10¹⁵·9,1·10⁻³¹·0,02 : (1,6·10⁻¹⁹) = 364 V.
?tl Trong ống phóng tia điện tử của dao động kí, electron rời cathode không vận tốc đầu, được tăng tốc bởi hiệu điện thế 455 V rồi bay vào chính giữa hai bản lái tia song song, dài 4 cm, cách nhau 1 cm, hiệu điện thế 18,2 V. a) Tính tốc độ electron khi vào hai bản. b) Tính độ lệch khi ra khỏi hai bản. c) Muốn vệt sáng trên màn lệch nhiều hơn thì thay đổi hiệu điện thế giữa hai bản thế nào?
~ gan((2*1.6e-19*455/9.1e-31)**.5, 1.265e7)
~ gan(.5*(1.6e-19*1820/9.1e-31)*(.04**2/1.6e14), 1.6e-3)
> a) Hiệu điện thế 455 V truyền cho electron v₀² = 2eU₀ : m = 2·1,6·10⁻¹⁹·455 : (9,1·10⁻³¹) = 1,6·10¹⁴ nên v₀ ≈ 1,26·10⁷ m/s.<br>b) E = 18,2 : 0,01 = 1820 V/m; a = eE : m = 3,2·10¹⁴ m/s².<br>t² = L² : v₀² = 1,6·10⁻³ : (1,6·10¹⁴) = 10⁻¹⁷ s²; y = ½at² = 1,6·10⁻³ m = 1,6 mm (nhỏ hơn 5 mm nên electron không chạm bản).<br>c) Tăng hiệu điện thế giữa hai bản thì E, a và độ lệch y đều tăng.
""")
