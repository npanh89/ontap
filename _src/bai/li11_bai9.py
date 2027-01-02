from ly11 import bai
B = bai(9, "Sóng ngang. Sóng dọc. Sự truyền năng lượng của sóng cơ", "〰️", """
↕️ | Sóng ngang | Dao động vuông góc với phương truyền
↔️ | Sóng dọc | Dao động trùng với phương truyền
⚡ | Truyền năng lượng | Không mang theo vật chất
👂 | Giải thích tính chất của âm | To, nhỏ, cao, thấp
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Sóng ngang
Cầm một đầu dây dài, lắc đầu dây lên xuống đều đặn.
: a) Các phần tử dây dao động theo phương [[vuông góc|trùng|song song]] với phương truyền sóng.
: b) Sóng như vậy gọi là [[sóng ngang|sóng dọc]]. Ví dụ: sóng trên [[sợi dây|lò xo bị nén dãn dọc trục|không khí khi có âm thanh]].
@ Hoạt động 2. Sóng dọc
{{loxo_doc(3)}}
Đẩy, kéo đều đặn một đầu lò xo dọc theo trục của nó.
: a) Các vòng lò xo dao động theo phương [[trùng|vuông góc]] với phương truyền sóng. Đó là [[sóng dọc|sóng ngang]].
: b) Khoảng cách giữa tâm hai vùng nén liên tiếp bằng [[một bước sóng|nửa bước sóng|hai bước sóng]].
: c) Sóng âm trong không khí là [[sóng dọc|sóng ngang]].
@ Hoạt động 3. Phân loại sóng
% Sóng ngang | Sóng dọc
* Sóng trên dây đàn khi gảy :: Sóng ngang
* Sóng âm trong không khí :: Sóng dọc
* Sóng trên lò xo bị nén, dãn dọc theo trục :: Sóng dọc
* Sóng trên tấm vải được rung lên xuống :: Sóng ngang
@ Hoạt động 4. Quá trình truyền năng lượng bởi sóng
: a) Khi sóng nước tới, miếng xốp đang đứng yên bắt đầu dao động, chứng tỏ sóng truyền [[năng lượng|nước|miếng xốp]] tới nó.
: b) Các phần tử môi trường [[không|có]] chuyển động đi xa theo sóng.
: c) Trên lò xo có sóng dọc, năng lượng được truyền nhờ các vòng lò xo [[nén, dãn liên tiếp|quay tròn|rơi xuống]].
@ Hoạt động 5. Dùng mô hình sóng giải thích tính chất của âm
: a) Màng loa dao động tạo ra các lớp không khí [[nén và dãn|nóng và lạnh|quay tròn]] lan truyền tới tai làm màng nhĩ dao động.
: b) Âm to hơn ứng với sóng âm có [[biên độ|tần số|bước sóng]] lớn hơn.
: c) Âm cao hơn ứng với sóng âm có [[tần số|biên độ|tốc độ]] lớn hơn.
: d) Tai người nghe được âm có tần số khoảng từ [[16 Hz đến 20 000 Hz|1 Hz đến 100 Hz|20 kHz đến 100 kHz]].
@@ II. Luyện tập
@ Bài 1. Đọc màn hình dao động kí
Mỗi ô ngang ứng với 1 ms. Hình 1 (trái) và hình 2 (phải) là tín hiệu của hai âm.
{{ddk(5,2)}} {{ddk(2.5,1)}}
: a) Chu kì của âm 1: [[5 ms|2,5 ms|10 ms]], tần số [[200 Hz|400 Hz|5 Hz]].
: b) Âm [[1|2]] to hơn vì biên độ lớn hơn.
: c) Âm [[2|1]] cao hơn vì tần số lớn hơn.
@w Bài 2. Trình bày lời giải
Một người nghe được âm có tần số từ 20 Hz đến 17 000 Hz. Tốc độ âm trong không khí 340 m/s. Tính bước sóng dài nhất và ngắn nhất của âm mà người đó nghe được.
> λ = v/f. Dài nhất: 340 : 20 = 17 m. Ngắn nhất: 340 : 17 000 = 0,02 m = 2 cm.
@@ III. Vận dụng
@w Bài 3. Âm trong chân không
Vì sao hai nhà du hành ở ngoài khoảng không vũ trụ không nói chuyện trực tiếp với nhau được mà phải dùng bộ đàm?
> Sóng âm là sóng cơ, cần môi trường vật chất để truyền. Ngoài khoảng không gần như là chân không nên âm không truyền được. Bộ đàm dùng sóng vô tuyến, truyền được trong chân không.
@w Bài 4. Sóng thần
Vì sao sóng thần gây tàn phá lớn dù nước ở giữa đại dương không chảy vào bờ cùng với sóng?
> Sóng truyền năng lượng từ nơi động đất tới bờ mà không mang nước từ giữa đại dương vào. Khi vào vùng nước nông, tốc độ truyền giảm, năng lượng dồn lại làm biên độ sóng tăng rất cao, gây tàn phá.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Sóng ngang là sóng có các phần tử môi trường dao động theo phương
= vuông góc với phương truyền sóng
- trùng với phương truyền sóng
- nằm ngang
- thẳng đứng
> Theo định nghĩa.
? Sóng dọc là sóng có các phần tử môi trường dao động theo phương
= trùng với phương truyền sóng
- vuông góc với phương truyền sóng
- nằm ngang
- thẳng đứng
> Theo định nghĩa.
? Sóng âm trong không khí là
= sóng dọc
- sóng ngang
- sóng điện từ
- vừa là sóng ngang vừa là sóng điện từ
> Các phần tử không khí dao động dọc phương truyền.
? Khi sóng truyền đi, đại lượng được truyền theo sóng là
= năng lượng
- phần tử môi trường
- khối lượng môi trường
- nguồn sóng
> Phần tử chỉ dao động tại chỗ.
? Sóng nào sau đây là sóng ngang?
= Sóng trên sợi dây khi lắc đầu dây lên xuống
- Sóng âm trong nước
- Sóng trên lò xo khi nén, dãn dọc trục
- Sóng âm trong không khí
> Dây dao động vuông góc phương truyền.
? Độ to của âm gắn với
= biên độ của sóng âm
- bước sóng
- chu kì
- tốc độ truyền âm
> Biên độ lớn thì âm to.
? Độ cao của âm gắn với
= tần số của sóng âm
- biên độ
- cường độ
- tốc độ truyền âm
> Tần số lớn thì âm cao.
? Tai người bình thường nghe được âm có tần số
= từ khoảng 16 Hz đến 20 000 Hz
- dưới 16 Hz
- trên 20 000 Hz
- mọi tần số
> Ngoài khoảng này là hạ âm, siêu âm.
? Sóng cơ **không** truyền được trong
= chân không
- chất rắn
- chất lỏng
- chất khí
> Cần môi trường vật chất.
? Trên lò xo có sóng dọc, khoảng cách giữa hai vùng dãn liên tiếp bằng
= một bước sóng
- nửa bước sóng
- một phần tư bước sóng
- hai bước sóng
> Hai vùng dao động cùng pha.
? Loa phát âm làm ngọn nến đặt trước loa lay động chứng tỏ
= sóng âm mang năng lượng
- sóng âm mang không khí từ loa đến nến
- loa thổi ra gió mạnh
- nến hút sóng âm
> Các phần tử không khí dao động làm ngọn nến dao động.
? Âm có tần số 30 kHz là
= siêu âm
- hạ âm
- âm nghe được
- âm trầm
> Trên 20 000 Hz.
? Sóng trên lò xo ở hình là{{loxo_doc(3)}}
= sóng dọc
- sóng ngang
- sóng điện từ
- sóng nước
> Các vòng nén, dãn dọc theo trục.
? Âm có tần số 440 Hz truyền trong không khí tốc độ 330 m/s. Bước sóng là
= 0,75 m
- 1,33 m
- 110 m
- 7,5 m
> 330 : 440.
? Khi vặn to âm lượng của loa (giữ nguyên nốt nhạc), sóng âm phát ra có
= biên độ tăng, tần số không đổi
- tần số tăng, biên độ không đổi
- cả hai đều tăng
- tốc độ truyền tăng
> Nốt nhạc không đổi nên tần số không đổi.
?ds So sánh sóng ngang và sóng dọc.
+ Cả hai đều truyền năng lượng. > Tính chất chung của sóng.
+ Khác nhau ở phương dao động của phần tử so với phương truyền sóng. > Định nghĩa.
- Cả hai đều mang các phần tử môi trường đi xa. > Phần tử chỉ dao động tại chỗ.
- Công thức v = λf chỉ đúng với sóng ngang. > Đúng cho cả hai.
?ds Tín hiệu một âm trên dao động kí như hình, mỗi ô ngang 1 ms.{{ddk(4,2)}}
+ Chu kì của âm là 4 ms. > Một dao động chiếm 4 ô.
+ Tần số của âm là 250 Hz. > 1 : 0,004.
- Tai người không nghe được âm này. > 250 Hz nằm trong vùng nghe được.
+ Nếu âm to hơn thì đồ thị cao hơn. > Biên độ lớn hơn.
?ds Về sự truyền âm.
+ Loa dao động làm không khí trước màng loa nén, dãn. > Tạo sóng dọc.
- Không khí trước loa bay thẳng tới tai người nghe. > Chỉ dao động lan truyền.
+ Sóng âm tới tai làm màng nhĩ dao động. > Nhờ đó nghe được âm.
+ Âm truyền được qua tường. > Tường là chất rắn, sóng cơ truyền được.
?so Sóng dọc trên lò xo có khoảng cách giữa hai vùng nén liên tiếp là 15 cm, tần số 4 Hz. Tốc độ truyền sóng là bao nhiêu xentimét trên giây? | 60 | cm/s
> v = 15·4 = 60 cm/s.
?so Một người thấy tia chớp rồi 4 s sau nghe tiếng sấm. Tốc độ âm là 340 m/s. Nơi có sét cách bao nhiêu mét? | 1360 | m
> d = 340·4 = 1360 m.
?so Âm có chu kì 2,5 ms. Tần số là bao nhiêu? | 400 | Hz
> f = 1 : 0,0025 = 400 Hz.
# vd | Bài tập vận dụng | Trung bình | 40
? Một âm có bước sóng trong không khí 0,5 m (v = 340 m/s). Khi truyền vào nước (v = 1 480 m/s) bước sóng là
= 2,18 m
- 0,5 m
- 0,11 m
- 1,09 m
~ gan(1480/680, 2.18)
> f = 680 Hz không đổi.
? Một con dơi phát siêu âm 50 kHz, tốc độ âm 340 m/s. Bước sóng là
= 6,8 mm
- 6,8 cm
- 14,7 mm
- 0,68 mm
> 340 : 50 000 = 0,0068 m.
? Tàu dùng sóng siêu âm đo độ sâu, tín hiệu phản xạ về sau 0,4 s. Tốc độ âm trong nước 1 500 m/s. Độ sâu là
= 300 m
- 600 m
- 150 m
- 3 750 m
> Quãng đường đi và về.
? Trên lò xo dài 1,2 m quan sát thấy 5 vùng nén liên tiếp, vùng đầu và vùng cuối cách nhau 80 cm. Bước sóng là
= 20 cm
- 16 cm
- 24 cm
- 80 cm
> 4 khoảng.
? Hai âm có cùng biên độ, âm 1 có tần số 200 Hz, âm 2 có tần số 800 Hz. Nhận xét đúng là
= âm 2 cao hơn âm 1
- âm 1 cao hơn âm 2
- âm 2 có bước sóng lớn hơn
- âm 2 truyền nhanh gấp 4 lần
> Tần số lớn hơn thì âm cao hơn.
? Gõ vào đầu một ống thép dài 1 020 m, người ở đầu kia nghe hai tiếng cách nhau 2,8 s. Tốc độ âm trong không khí 340 m/s. Tốc độ âm trong thép khoảng
= 5 100 m/s
- 2 040 m/s
- 364 m/s
- 3 400 m/s
> 1020/340 = 3 s; trong thép 0,2 s.
? Sóng trên một sợi dây lúc sóng vừa truyền tới điểm N cách nguồn 60 cm, trên đoạn đó có đúng 2 bước sóng. Tần số 5 Hz. Tốc độ truyền sóng là
= 1,5 m/s
- 3 m/s
- 6 m/s
- 0,75 m/s
> λ = 30 cm.
? Trong một môi trường, sóng có tần số lớn hơn thì
= bước sóng nhỏ hơn
- bước sóng lớn hơn
- tốc độ truyền lớn hơn
- biên độ lớn hơn
> v không đổi, λ = v/f.
? Trên hình, so với tín hiệu âm (1) bên trái, âm (2) bên phải{{ddk(5,1)}}{{ddk(5,2.5)}}
= to hơn và có cùng độ cao
- cao hơn và có cùng độ to
- nhỏ hơn và trầm hơn
- to hơn và cao hơn
> Cùng chu kì, biên độ lớn hơn.
? Năng lượng của sóng cơ tới một phần tử môi trường làm phần tử đó
= có động năng và thế năng dao động
- chuyển động thẳng đều ra xa nguồn
- tăng khối lượng
- đứng yên
> Phần tử dao động quanh vị trí cân bằng.
?ds Một sóng dọc truyền trên lò xo với tốc độ 2 m/s, tần số 10 Hz, mỗi vòng lò xo dao động với biên độ 1 cm.
+ Bước sóng là 20 cm. > 2 : 10.
+ Hai tâm vùng nén liên tiếp cách nhau 20 cm. > Một bước sóng.
- Các vòng lò xo dao động vuông góc với trục lò xo. > Dao động dọc trục.
- Trong 1 s mỗi vòng lò xo đi được 2 m theo phương truyền sóng. > Mỗi vòng đi 4·1·10 = 40 cm qua lại tại chỗ.
?ds Động đất tạo ra sóng P (sóng dọc, 6 km/s) và sóng S (sóng ngang, 3,5 km/s).
+ Sóng P đến trạm quan sát trước sóng S. > Tốc độ lớn hơn.
+ Trạm cách tâm chấn 42 km nhận hai sóng cách nhau 5 s. > 42/3,5 − 42/6 = 12 − 7.
- Sóng P mang đất đá từ tâm chấn tới trạm. > Chỉ truyền năng lượng.
+ Cả hai sóng đều truyền năng lượng. > Tính chất chung.
?so Dao động kí đặt 0,5 ms/ô, một chu kì âm chiếm 4 ô. Tần số âm là bao nhiêu? | 500 | Hz
> T = 2 ms, f = 1 : 0,002 = 500 Hz.
?so Một người hét về phía vách núi và nghe tiếng vọng sau 1,5 s. Tốc độ âm 340 m/s. Khoảng cách tới vách núi là bao nhiêu? | 255 | m
> d = 340·1,5 : 2 = 255 m.
?so Người nghe được âm đến 15 000 Hz, tốc độ âm 345 m/s. Bước sóng ngắn nhất nghe được là bao nhiêu xentimét? | 2.3 | cm
> λ = 345 : 15 000 = 0,023 m = 2,3 cm.
?tl Một sợi dây rất dài, đầu A dao động lên xuống với tần số 4 Hz. Sau 2 s sóng truyền đi được 3 m. a) Sóng này là sóng ngang hay sóng dọc? b) Tính tốc độ, bước sóng. c) Trên đoạn dây có sóng lúc t = 2 s có bao nhiêu bước sóng?
> a) Sóng ngang vì các phần tử dao động vuông góc với dây.<br>b) v = 3 : 2 = 1,5 m/s; λ = 1,5 : 4 = 0,375 m.<br>c) 3 : 0,375 = 8 bước sóng (bằng số chu kì 2·4 = 8).
?tl Dùng mô hình sóng, giải thích: a) vì sao gảy dây đàn mạnh thì âm to; b) vì sao càng ra xa nguồn âm càng nhỏ.
> a) Gảy mạnh truyền cho dây nhiều năng lượng, dây dao động biên độ lớn, sóng âm phát ra có biên độ lớn nên âm to.<br>b) Ra xa nguồn, năng lượng sóng trải trên diện tích ngày càng lớn và một phần bị môi trường hấp thụ nên cường độ và biên độ sóng giảm, âm nhỏ dần.
# nc | Bài tập nâng cao | Nâng cao | 35
? Sóng dọc có biên độ 3 cm, bước sóng 40 cm truyền dọc lò xo. Vị trí cân bằng của hai điểm B, C cách nhau 20 cm theo phương truyền. Khoảng cách lớn nhất giữa B và C khi có sóng truyền qua là
= 26 cm
- 23 cm
- 20 cm
- 14 cm
> Ngược pha nên khoảng cách lớn nhất 20 + 2·3.
? Với hai điểm B, C ở câu trên, khoảng cách nhỏ nhất là
= 14 cm
- 17 cm
- 20 cm
- 26 cm
> 20 − 2·3.
? Một sóng ngang biên độ 3 cm, hai điểm trên dây cách nhau nửa bước sóng (20 cm). Khoảng cách lớn nhất giữa chúng khi có sóng là
= 20,9 cm
- 26 cm
- 23 cm
- 20 cm
~ gan(sqrt(400+36), 20.9)
> √(20² + 6²).
? Tại một điểm, âm có cường độ I, sóng có biên độ A. Biết cường độ tỉ lệ với bình phương biên độ. Khi biên độ tăng 3 lần thì cường độ
= tăng 9 lần
- tăng 3 lần
- tăng 6 lần
- không đổi
> I tỉ lệ với A².
?ds Hai tín hiệu âm trên dao động kí, cùng đặt 0,2 ms/ô: âm 1 (trái), âm 2 (phải).{{ddk(5,2)}}{{ddk(2.5,1)}}
+ Âm 1 có tần số 1000 Hz. > T = 5·0,2 = 1 ms.
+ Âm 2 có tần số gấp đôi âm 1. > T₂ = 0,5 ms.
- Âm 2 to hơn âm 1. > Biên độ âm 2 nhỏ hơn.
+ Trong cùng môi trường, bước sóng âm 1 gấp đôi bước sóng âm 2. > λ = vT.
?so Trạm địa chấn nhận sóng P (8 km/s) trước sóng S (4,5 km/s) là 70 s. Tâm chấn cách trạm bao nhiêu kilômét? | 720 | km
~ gan(720/4.5-720/8, 70)
> d/4,5 − d/8 = 70 nên d = 70·(4,5·8) : 3,5 = 720 km.
?so Máy siêu âm dùng sóng 3 MHz, tốc độ trong mô 1 540 m/s. Bước sóng là bao nhiêu milimét (làm tròn đến phần trăm)? | .51 | mm
~ gan(1540/3e6*1000, .513)
> λ = 1540 : (3·10⁶) ≈ 5,1·10⁻⁴ m = 0,51 mm.
?tl Thả một hòn đá rơi tự do xuống giếng cạn, sau 2,1 s thì nghe tiếng đá chạm đáy. Cho g = 9,8 m/s², tốc độ âm 340 m/s. Tính độ sâu giếng.
~ gan(20.4/340+sqrt(2*20.4/9.8), 2.1)
> Gọi h là độ sâu: √(2h/g) + h/340 = 2,1.<br>Đặt t₁ là thời gian rơi: 4,9t₁²/340 + t₁ = 2,1, suy ra t₁ ≈ 2,04 s.<br>h = 4,9·2,04² ≈ 20,4 m.
?tl Dùng lò xo mềm hãy đề xuất cách làm cho thấy cả sóng ngang và sóng dọc, chỉ rõ dấu hiệu nhận biết mỗi loại.
> Đặt lò xo dài trên mặt bàn nhẵn, giữ một đầu, buộc một sợi len vào một vòng lò xo để quan sát.<br>Sóng ngang: lắc đầu lò xo sang hai bên vuông góc trục; sợi len dao động vuông góc với trục, lò xo có dạng hình sin.<br>Sóng dọc: đẩy, kéo đầu lò xo dọc theo trục; sợi len dao động dọc trục, xuất hiện các vùng nén và dãn di chuyển.
""")
