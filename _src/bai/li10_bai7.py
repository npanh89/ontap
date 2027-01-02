from ly10 import bai
B = bai(7, "Đồ thị độ dịch chuyển – thời gian", "📈", """
🚗 | Chuyển động thẳng | Khi nào d = s, v bằng tốc độ?
📈 | Vẽ đồ thị d – t | Chuyển động thẳng đều là đường thẳng
📐 | Độ dốc | Cho biết vận tốc của chuyển động
🔍 | Đọc đồ thị | Mô tả chuyển động, chỗ gặp nhau
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Chuyển động thẳng
: a) Khi vật chuyển động thẳng theo một chiều không đổi thì độ dịch chuyển và quãng đường có độ lớn [[bằng nhau|khác nhau]], vận tốc và tốc độ có độ lớn [[bằng nhau|khác nhau]].
: b) Khi vật đang chuyển động theo chiều dương mà đổi chiều thì quãng đường vẫn [[tăng|giảm]], còn độ dịch chuyển [[giảm|tăng]]; vận tốc có giá trị [[âm|dương]].
@ Hoạt động 2. Đồ thị của chuyển động thẳng đều
Một người đi xe đạp thẳng đều: {{bang("t (h)|0|1|2|3;;d (km)|0|15|30|45")}}{{dt([("d","",[(0,0),(3,45)])],"t (h)","d (km)",(0,3,1),(0,45,15))}}
: a) Đồ thị d – t của chuyển động thẳng đều là một [[đường thẳng|đường cong|đường tròn]].
: b) Vận tốc của xe là [[15 km/h|45 km/h|30 km/h]]. ~~ 45/3==15
: c) Lúc t = 2,5 h độ dịch chuyển là [[37,5 km|40 km|35 km]]. ~~ 15*2.5==37.5
@ Hoạt động 3. Độ dốc của đồ thị
: a) Độ dốc của đường thẳng: $\dfrac{\Delta d}{\Delta t}$ chính là [[vận tốc|gia tốc|quãng đường]] của vật.
: b) Đồ thị càng dốc thì vật chuyển động càng [[nhanh|chậm]].
: c) Đồ thị nằm ngang (song song trục thời gian) thì vật [[đứng yên|chuyển động đều|chuyển động nhanh dần]].
: d) Đồ thị dốc xuống thì vật chuyển động [[ngược chiều dương|theo chiều dương]], vận tốc [[âm|dương]].
@ Hoạt động 4. Đọc đồ thị của người bơi
{{dt([("d","",[(0,0),(25,50),(35,50),(60,20)])],"t (s)","d (m)",(0,60,10),(0,60,10),diem="A:25,50 B:35,50 C:60,20")}}
: a) Từ O đến A: bơi theo chiều dương với vận tốc [[2 m/s|0,5 m/s|50 m/s]]. ~~ 50/25==2
: b) Từ A đến B: [[nghỉ, không dịch chuyển|bơi đều|bơi nhanh dần]] trong [[10 s|35 s|25 s]].
: c) Từ B đến C: bơi ngược lại với vận tốc [[−1,2 m/s|1,2 m/s|−0,33 m/s]]. ~~ gan((20-50)/25,-1.2)
: d) Cả quá trình: độ dịch chuyển [[20 m|80 m|50 m]], quãng đường [[80 m|20 m|50 m]]. ~~ 50+30==80
@@ II. Luyện tập
@w Bài 1. Trình bày lời giải
Xe A xuất phát từ O lúc t = 0 với vận tốc 40 km/h theo chiều dương. Cùng lúc xe B ở vị trí cách O 100 km chạy về O với tốc độ 60 km/h. Viết phương trình độ dịch chuyển so với O, tìm lúc và nơi gặp nhau.
> d<sub>A</sub> = 40t; d<sub>B</sub> = 100 − 60t (km, h), đều tính từ O.<br>Gặp nhau: 40t = 100 − 60t, t = 1 h, d = 40 km. Trên đồ thị, đó là giao điểm của hai đường thẳng. ~~ 100/(40+60)==1
@@ III. Vận dụng
@w Bài 2. Kể chuyện theo đồ thị
Hãy vẽ phác đồ thị d – t cho câu chuyện: "Em đi bộ đến trường, dừng mua bánh mì, chợt nhớ quên vở nên chạy về nhà."
> Đoạn 1: đường thẳng dốc lên (đi đều tới trường). Đoạn 2: đoạn nằm ngang (dừng mua bánh). Đoạn 3: đường thẳng dốc xuống, dốc hơn đoạn 1 (chạy về nhanh hơn) đến khi d = 0 (về tới nhà).
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Đồ thị độ dịch chuyển – thời gian của chuyển động thẳng đều là
= đường thẳng
- đường parabol ;; đường tròn ;; đường gấp khúc bất kì
> d tỉ lệ bậc nhất với t.
? Độ dốc của đồ thị độ dịch chuyển – thời gian cho biết
= vận tốc của vật
- gia tốc của vật ;; quãng đường của vật ;; khối lượng của vật
> v = Δd/Δt.
? Đồ thị d – t là đường thẳng song song trục thời gian. Vật
= đứng yên
- chuyển động thẳng đều ;; chuyển động nhanh dần ;; chuyển động chậm dần
> d không đổi.
? Đồ thị d – t là đường thẳng dốc xuống. Vận tốc của vật có giá trị
= âm
- dương ;; bằng 0 ;; tăng dần
> Vật đi ngược chiều dương.
? Hai đồ thị d – t của hai vật cắt nhau tại một điểm. Tại thời điểm đó hai vật
= ở cùng một vị trí
- có cùng vận tốc ;; có cùng gia tốc ;; cùng dừng lại
> Có cùng độ dịch chuyển so với gốc (cùng hệ tọa độ, cùng mốc thời gian).
? Vật đi thẳng đều được 12 m trong 4 s. Độ dốc của đồ thị d – t là
= 3 m/s ~~ 12/4
- 48 m/s ;; 0,33 m/s ;; 8 m/s
> 12 : 4.
? Theo đồ thị, vận tốc của vật là
{{dt([("d","",[(0,0),(5,20)])],"t (s)","d (m)",(0,5,1),(0,25,5))}}
= 4 m/s ~~ 20/5
- 20 m/s ;; 0,25 m/s ;; 100 m/s
> 20 : 5.
? Theo đồ thị, vật xuất phát tại vị trí có d bằng
{{dt([("x","",[(0,10),(4,30)])],"t (s)","d (m)",(0,4,1),(0,40,10))}}
= 10 m
- 0 m ;; 30 m ;; 20 m
> Giá trị d khi t = 0.
? Với đồ thị qua hai điểm (0 s; 10 m) và (4 s; 30 m), vận tốc của vật là
= 5 m/s ~~ 20/4
- 7,5 m/s ;; 10 m/s ;; 2,5 m/s
> (30 − 10) : 4.
? Chuyển động có đồ thị d – t dốc hơn thì
= có tốc độ lớn hơn
- có thời gian chuyển động dài hơn ;; có quãng đường ngắn hơn ;; đổi chiều nhiều hơn
> Cùng tỉ lệ trục.
? Phương trình độ dịch chuyển của vật chuyển động thẳng đều từ gốc là d = 6t (m, s). Sau 5 s vật đi được
= 30 m ~~ 6*5
- 11 m ;; 1,2 m ;; 6 m
> 6 · 5.
? Vật chuyển động thẳng theo một chiều không đổi thì
= độ lớn độ dịch chuyển bằng quãng đường
- độ dịch chuyển bằng 0 ;; vận tốc đổi dấu ;; quãng đường giảm dần
> Không đổi chiều.
? Đồ thị d – t của vật <b>không thể</b> có dạng
= đường thẳng vuông góc với trục thời gian
- đường thẳng dốc lên ;; đường nằm ngang ;; đường cong
> Khi đó vật ở nhiều vị trí cùng một lúc, vận tốc vô cùng lớn.
? Vật có vận tốc −2 m/s, xuất phát từ vị trí d = 20 m. Lúc t = 4 s, d bằng
= 12 m ~~ 20-8
- 28 m ;; −8 m ;; 8 m
> 20 − 2 · 4.
? Đồ thị d – t là đường cong có độ dốc tăng dần cho biết vật chuyển động
= nhanh dần
- đều ;; chậm dần ;; đứng yên
> Độ dốc (vận tốc) tăng dần.
?ds Đồ thị d – t của một xe ô tô đồ chơi:
{{dt([("d","",[(0,0),(2,4),(4,4),(8,0)])],"t (s)","d (m)",(0,8,2),(0,6,2))}}
+ Trong 2 s đầu xe có vận tốc 2 m/s. > 4 : 2. ~~ 4/2==2
+ Từ 2 s đến 4 s xe đứng yên. > Đoạn nằm ngang.
- Từ 4 s đến 8 s xe có vận tốc 1 m/s. > −1 m/s, xe đi ngược chiều dương. ~~ (0-4)/4==1
+ Lúc t = 8 s xe về lại vị trí xuất phát. > d = 0.
?ds Xét đồ thị độ dịch chuyển – thời gian.
+ Có thể tìm vận tốc từ đồ thị. > Tính độ dốc.
- Đồ thị chính là hình vẽ đường đi của vật. > Đồ thị biểu diễn mối liên hệ giữa d và t.
+ Đồ thị của vật chuyển động thẳng đều có độ dốc không đổi. > Vận tốc không đổi.
- Hai đường song song ứng với hai vật đứng yên so với mặt đất. > Hai vật có cùng vận tốc.
?ds Xe có d = 5 + 3t (m, s).
+ Lúc t = 0 xe ở vị trí d = 5 m. > Thay t = 0.
+ Vận tốc của xe là 3 m/s. > Hệ số của t.
- Sau 4 s xe ở vị trí d = 12 m. > 5 + 12 = 17 m. ~~ 5+12==12
- Xe chuyển động ngược chiều dương. > v > 0.
?so Đồ thị d – t đi qua (2 s; 8 m) và (6 s; 24 m). Tính vận tốc. | 16/4 | m/s
> (24 − 8) : (6 − 2) = 4 m/s.
?so Vật chuyển động thẳng đều, sau 3 s đi được 4,5 m. Sau 10 s đi được bao nhiêu mét? | 15 | m
> v = 1,5 m/s; d = 15 m. ~~ 4.5/3*10==15
?tl Nêu cách tính vận tốc từ đồ thị độ dịch chuyển – thời gian và ý nghĩa dấu của độ dốc.
> Chọn hai điểm trên đoạn thẳng, $v = \dfrac{d_2 - d_1}{t_2 - t_1}$. Độ dốc dương: vật đi theo chiều dương; âm: đi ngược chiều dương; bằng 0: đứng yên.
?tl Lập bảng và mô tả cách vẽ đồ thị d – t của vật đi thẳng đều với vận tốc 2 m/s trong 5 s từ gốc tọa độ.
> Bảng: t = 0, 1, 2, 3, 4, 5 s; d = 0, 2, 4, 6, 8, 10 m. Vẽ hai trục t và d với tỉ lệ thích hợp, đánh dấu các điểm rồi nối lại được đoạn thẳng qua gốc đến điểm (5; 10).
# lt | Luyện tập tổng hợp | Trung bình | 40
? Đồ thị của hai xe như hình. Hai xe gặp nhau lúc
{{dt([("d","A",[(0,0),(4,80)]),("x","B",[(0,80),(4,0)])],"t (h)","d (km)",(0,4,1),(0,100,20))}}
= t = 2 h, tại d = 40 km ~~ 80/40
- t = 4 h, tại d = 80 km ;; t = 2 h, tại d = 80 km ;; t = 1 h, tại d = 20 km
> Giao điểm hai đường; v<sub>A</sub> = 20, v<sub>B</sub> = −20 km/h.
? Từ đồ thị của người đi bộ: 0–10 phút đi 600 m, 10–15 phút đứng yên, 15–25 phút đi tiếp 400 m cùng chiều. Tốc độ trung bình cả chuyến là
= 40 m/phút ~~ 1000/25
- 50 m/phút ;; 60 m/phút ;; 100 m/phút
> 1 000 m : 25 phút.
? Vật có đồ thị d – t gồm đoạn từ (0; 0) đến (3; 9) rồi đến (6; 3) (s, m). Quãng đường vật đi được trong 6 s là
= 15 m ~~ 9+6
- 3 m ;; 9 m ;; 12 m
> 9 + |3 − 9|.
? Với đồ thị qua (0; 0), (3; 9), (6; 3), độ lớn vận tốc trung bình và tốc độ trung bình lần lượt là
= 0,5 m/s và 2,5 m/s ~~ 3/6
- 2,5 m/s và 0,5 m/s ;; 3 m/s và 2 m/s ;; 0,5 m/s và 0,5 m/s
> 3 : 6 và 15 : 6. ~~ 15/6==2.5
? Hai xe có phương trình d₁ = 20t và d₂ = 60 + 10t (km, h). Xe 1 đuổi kịp xe 2 sau
= 6 h ~~ 60/10
- 2 h ;; 3 h ;; 4 h
> 20t = 60 + 10t.
? Trên đồ thị d – t, đường của xe 1 và xe 2 song song, xe 1 nằm trên. Kết luận là
= hai xe cùng vận tốc, khoảng cách không đổi
- xe 1 nhanh hơn ;; xe 2 sẽ đuổi kịp xe 1 ;; hai xe chạy ngược chiều
> Độ dốc bằng nhau.
? Xe buýt xuất phát lúc 7 h với 40 km/h, xe con xuất phát cùng chỗ lúc 7 h 30 min với 60 km/h cùng chiều. Xe con đuổi kịp lúc
= 8 h 30 min ~~ 8
- 8 h ;; 9 h ;; 8 h 15 min
> 40t = 60(t − 0,5); t = 1,5 h kể từ 7 h. ~~ 60*.5/20==1.5
? Cũng hai xe trên (40 km/h lúc 7 h; 60 km/h lúc 7 h 30 min), nơi gặp cách chỗ xuất phát
= 60 km ~~ 40*1.5
- 90 km ;; 40 km ;; 80 km
> 40 · 1,5.
? Tại thời điểm t, tiếp tuyến của đồ thị d – t cong có độ dốc 8 m/s. Con số này là
= vận tốc tức thời tại thời điểm t
- vận tốc trung bình cả quá trình ;; gia tốc tại t ;; quãng đường đến lúc t
> Độ dốc của tiếp tuyến.
? Bảng số liệu xe chạy thẳng: {{bang("t (s)|0|1|2|3|4;;d (m)|0|2,5|5,0|7,5|7,5")}} Nhận xét đúng là
= xe chạy đều 2,5 m/s trong 3 s đầu rồi dừng
- xe chạy đều suốt 4 s ;; xe chạy nhanh dần ;; xe đổi chiều ở giây thứ 4
> Từ 3 s đến 4 s d không đổi.
?ds Đồ thị hai bạn An và Bình chạy trên đường thẳng:
{{dt([("d","An",[(0,0),(20,100)]),("x","Bình",[(0,20),(20,80)])],"t (s)","d (m)",(0,20,5),(0,120,20))}}
+ An chạy với vận tốc 5 m/s. > 100 : 20. ~~ 100/20==5
+ Bình xuất phát trước An 20 m. > d = 20 m khi t = 0.
- Bình chạy với vận tốc 4 m/s. > (80 − 20) : 20 = 3 m/s. ~~ 60/20==4
+ An đuổi kịp Bình lúc t = 10 s. > 5t = 20 + 3t. ~~ 20/2==10
?ds Một con rùa bò: 0–5 phút từ d = 0 đến 10 m; 5–15 phút nghỉ; 15–20 phút về d = 4 m.
+ Vận tốc trong 5 phút đầu là 2 m/phút. > 10 : 5.
- Quãng đường cả quá trình là 4 m. > 10 + 6 = 16 m. ~~ 10+6==4
+ Vận tốc trong 5 phút cuối là −1,2 m/phút. > −6 : 5. ~~ gan(-6/5,-1.2)
+ Tốc độ trung bình cả quá trình là 0,8 m/phút. > 16 : 20. ~~ gan(16/20,.8)
?so Đồ thị d – t của xe qua (0 s; 30 m) và (10 s; 5 m). Tính vận tốc (nhập số âm nếu ngược chiều dương). | -25/10 | m/s
> (5 − 30) : 10 = −2,5 m/s.
?so Xe 1: d = 15t; xe 2: d = 90 − 30t (km, h). Hai xe gặp nhau sau bao nhiêu giờ? | 90/45 | h
> 45t = 90, t = 2 h.
?so Một xe đi 0–2 h với 45 km/h, nghỉ 0,5 h, rồi đi tiếp cùng chiều 1,5 h với 40 km/h. Tính độ dịch chuyển. | 90+60 | km
> 90 + 60 = 150 km.
?so Với chuyến xe trên (150 km gồm 2 h chạy, 0,5 h nghỉ, 1,5 h chạy), tính tốc độ trung bình cả chuyến. | 150/4 | km/h
> 150 : 4 = 37,5 km/h.
?tl Một người đi từ nhà đến siêu thị cách 1 200 m hết 15 phút, mua đồ 20 phút, rồi về hết 12 phút. Vẽ (mô tả) đồ thị d – t và tính vận tốc từng giai đoạn theo m/s.
> Các điểm: (0; 0), (15 phút; 1 200 m), (35 phút; 1 200 m), (47 phút; 0).<br>Đi: 1 200 : 900 ≈ 1,33 m/s. Mua đồ: 0. Về: −1 200 : 720 ≈ −1,67 m/s. ~~ gan(1200/900,1.333) and gan(1200/720,1.667)
?tl Hai xe cùng xuất phát lúc 6 h từ hai tỉnh A, B cách nhau 240 km, chạy ngược chiều về phía nhau với 50 km/h và 70 km/h. Lập phương trình d theo t, tìm thời điểm và vị trí gặp nhau. Khi nào hai xe cách nhau 60 km?
> Gốc tại A: d₁ = 50t, d₂ = 240 − 70t. Gặp: 120t = 240, t = 2 h, lúc 8 h, cách A 100 km.<br>Cách nhau 60 km: |240 − 120t| = 60, t = 1,5 h (7 h 30 min) hoặc t = 2,5 h (8 h 30 min). ~~ (240-60)/120==1.5 and (240+60)/120==2.5
# nc | Bài tập vận dụng | Nâng cao | 35
? Hai xe xuất phát cùng lúc từ A và B cách nhau 120 km, chạy ngược chiều 40 km/h và 20 km/h. Một con chim bay 80 km/h qua lại giữa hai xe từ đầu đến khi hai xe gặp nhau. Quãng đường chim bay là
= 160 km ~~ 80*120/60
- 120 km ;; 80 km ;; 240 km
> Thời gian 2 h; 80 · 2.
? Đồ thị d – t của vật là parabol d = 2t² (m, s). Vận tốc trung bình từ t = 1 s đến t = 3 s là
= 8 m/s ~~ (18-2)/2
- 4 m/s ;; 6 m/s ;; 16 m/s
> (18 − 2) : 2.
? Xe chạy đều qua các cột mốc: lúc 8 h 00 ở km 20, lúc 8 h 24 ở km 38. Lúc 9 h 00 xe ở km
= 65 ~~ 20+45
- 58 ;; 62 ;; 80
> v = 18 : 0,4 = 45 km/h. ~~ 18/.4==45
? Trên đồ thị d – t, xe A là đường qua gốc có độ dốc 15 m/s; xe B xuất phát trễ 2 s từ cùng vị trí có độ dốc 20 m/s. Hai đường cắt nhau ở d bằng
= 120 m ~~ 15*8
- 60 m ;; 160 m ;; 90 m
> 15t = 20(t − 2), t = 8 s.
?ds Đồ thị của thang máy (chiều dương hướng lên): (0; 0) → (4; 12) → (10; 12) → (16; −6) (s, m).
+ Thang máy đi lên với vận tốc 3 m/s. > 12 : 4.
+ Thang dừng 6 s. > Từ 4 s đến 10 s.
+ Thang đi xuống với vận tốc −3 m/s. > −18 : 6. ~~ -18/6==-3
- Quãng đường thang đi được là 18 m. > 12 + 18 = 30 m. ~~ 12+18==18
?so Hai tàu chạy ngược chiều trên một đường ray, cách nhau 3 km, tốc độ 54 km/h và 36 km/h. Nếu không phanh, sau bao nhiêu giây hai tàu va nhau? | 3000/25 | s
> v tương đối = 15 + 10 = 25 m/s; t = 3 000 : 25 = 120 s.
?so Xe khách rời bến lúc 6 h, chạy 50 km/h. Xe tải rời bến lúc 5 h cùng chiều, chạy 40 km/h. Xe khách đuổi kịp xe tải sau bao nhiêu giờ kể từ lúc xe khách chạy? | 40/10 | h
> Xe tải đi trước 40 km; 40 : (50 − 40) = 4 h.
?tl Từ bảng ghi vị trí của xe buýt mỗi 5 phút, làm thế nào biết đoạn nào xe chạy nhanh nhất, đoạn nào kẹt xe?
> Vẽ đồ thị d – t và nối các điểm. Đoạn có độ dốc lớn nhất là nơi xe chạy nhanh nhất; đoạn gần nằm ngang là lúc kẹt xe hoặc dừng trạm. Có thể tính Δd/Δt của từng khoảng 5 phút để so sánh bằng số.
?tl Một học sinh nói: "Đồ thị d – t dốc lên rồi dốc xuống nghĩa là xe lên dốc rồi xuống dốc." Nhận xét và sửa lại.
> Sai. Đồ thị biểu diễn độ dịch chuyển theo thời gian, không phải hình dạng con đường. Dốc lên nghĩa là xe đi theo chiều dương; dốc xuống nghĩa là xe đi ngược chiều dương, quay về phía xuất phát. Xe có thể chạy trên đường hoàn toàn bằng phẳng.
""")
