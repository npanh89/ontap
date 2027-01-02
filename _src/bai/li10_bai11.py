from ly10 import bai
B = bai(11, "Thực hành: Đo gia tốc rơi tự do", "🧲", """
🧲 | Dụng cụ | Nam châm điện, trụ thép, cổng quang điện, đồng hồ hiện số
📏 | Phương án đo | Đo s và t rồi tính g = 2s/t²
📊 | Xử lí số liệu | Giá trị trung bình, sai số, đồ thị s – t²
✍️ | Báo cáo | Viết kết quả và nhận xét nguyên nhân sai số
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Nguyên tắc đo
: a) Vật rơi tự do không vận tốc đầu: $s = \dfrac{1}{2}gt^2$, suy ra g = [[2s/t²|s/t²|2s/t]].
: b) Cần đo trực tiếp hai đại lượng: [[quãng đường rơi s và thời gian rơi t|khối lượng và thời gian rơi|khối lượng và quãng đường rơi]].
: c) Phép đo g là phép đo [[gián tiếp|trực tiếp]].
@ Hoạt động 2. Dụng cụ thí nghiệm
% Giữ rồi thả vật | Nhận biết vật đi qua | Hiện thời gian | Chỉnh giá thẳng đứng | Vật rơi
* Nam châm điện và công tắc kép :: Giữ rồi thả vật
* Cổng quang điện :: Nhận biết vật đi qua
* Đồng hồ đo thời gian hiện số :: Hiện thời gian
* Dây dọi và vít ở đế ba chân :: Chỉnh giá thẳng đứng
* Trụ thép :: Vật rơi
@ Hoạt động 3. Tiến hành
% Bước 1 | Bước 2 | Bước 3 | Bước 4
* Lắp giá, chỉnh cho giá thẳng đứng, nối nam châm và cổng quang điện với đồng hồ :: Bước 1
* Cho nam châm hút giữ trụ thép, chỉnh đồng hồ về 0,000 :: Bước 2
* Nhấn công tắc cho trụ rơi, đọc thời gian, lặp lại nhiều lần :: Bước 3
* Dời cổng quang điện để đổi quãng đường s rồi đo tiếp :: Bước 4
: Đồng hồ bắt đầu đếm khi [[ngắt điện nam châm, vật bắt đầu rơi|vật chạm đất]] và dừng khi vật [[tới cổng quang điện|rời nam châm]].
@ Hoạt động 4. Xử lí một bảng số liệu (minh họa)
Quãng đường s = 0,600 m, đo 5 lần: {{bang("Lần đo|1|2|3|4|5;;t (s)|0,349|0,351|0,348|0,350|0,352")}}
: a) Thời gian trung bình là [[0,350 s|0,348 s|0,352 s]]. ~~ gan((.349+.351+.348+.35+.352)/5,.35,.0001)
: b) Gia tốc rơi tự do trung bình: 2 · 0,600 : 0,350² ≈ [[9,80 m/s²|4,90 m/s²|3,43 m/s²]]. ~~ gan(1.2/.35**2,9.796,.001)
: c) Sai số tuyệt đối trung bình của thời gian là [[0,0012 s|0,0060 s|0,0040 s]]. ~~ gan((.001+.001+.002+0+.002)/5,.0012)
@ Hoạt động 5. Đồ thị s theo t²
{{dt([("d","",[(0,0),(.25,1.225)])],"t² (s²)","s (m)",(0,.25,.05),(0,1.5,.25),diem="A:0.2,0.98")}}
: a) Đồ thị s theo t² là đường [[thẳng qua gốc tọa độ|cong|nằm ngang]], chứng tỏ s [[tỉ lệ thuận|tỉ lệ nghịch]] với t².
: b) Vậy chuyển động rơi tự do là chuyển động thẳng [[nhanh dần đều|đều|chậm dần đều]].
: c) Độ dốc của đồ thị bằng [[g/2|g|2g]]. Từ điểm A(0,20 s²; 0,98 m) suy ra g = [[9,8 m/s²|4,9 m/s²|19,6 m/s²]]. ~~ gan(2*.98/.2,9.8)
@@ II. Luyện tập
@ Bài 1. Tìm cách giảm sai số
% Nên làm | Không nên làm
* Chỉnh giá thẳng đứng bằng dây dọi :: Nên làm
* Đo nhiều lần rồi lấy trung bình :: Nên làm
* Chỉ đo một lần cho nhanh :: Không nên làm
* Dùng quả bóng xốp to thay trụ thép :: Không nên làm
* Đặt tấm đỡ mềm để hứng trụ thép :: Nên làm
@w Bài 2. Viết kết quả
Từ các lần đo, một nhóm tính được g = 9,85; 9,78; 9,92; 9,85; 9,80 m/s². Tính giá trị trung bình, sai số tuyệt đối trung bình và viết kết quả (chỉ xét sai số ngẫu nhiên).
> $\bar g = 49,20 : 5 = 9,84$ m/s².<br>Các sai số: 0,01; 0,06; 0,08; 0,01; 0,04; trung bình 0,04 m/s².<br>g = 9,84 ± 0,04 (m/s²). ~~ gan((9.85+9.78+9.92+9.85+9.8)/5,9.84,1e-6) and gan((.01+.06+.08+.01+.04)/5,.04,1e-6)
@@ III. Vận dụng
@w Bài 3. Phương án khác
Đề xuất một phương án khác để đo gia tốc rơi tự do bằng điện thoại thông minh.
> Quay video quay chậm (ví dụ 120 hoặc 240 hình/giây) một viên bi rơi trước thước dài đặt thẳng đứng. Xem từng khung hình: số khung hình cho thời gian t, vạch thước cho quãng đường s. Lập bảng s, t, vẽ đồ thị s – t², độ dốc nhân 2 được g. Cần đặt máy vuông góc với thước và đủ xa để giảm sai lệch do góc nhìn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Trong bài thực hành, gia tốc rơi tự do được tính bằng công thức
= $g = \dfrac{2s}{t^2}$
- $g = \dfrac{s}{t^2}$ ;; $g = \dfrac{2s}{t}$ ;; $g = \dfrac{s^2}{2t}$
> Từ s = ½gt².
? Dụng cụ dùng để giữ và thả trụ thép là
= nam châm điện
- cổng quang điện ;; dây dọi ;; thước đo
> Ngắt điện thì nam châm nhả trụ thép.
? Cổng quang điện trong thí nghiệm có vai trò
= phát hiện thời điểm vật đi qua để dừng đồng hồ
- hút vật rơi xuống ;; đo khối lượng vật ;; làm vật rơi thẳng
> Tia hồng ngoại bị chắn thì cổng gửi tín hiệu tới đồng hồ.
? Phép đo nào là phép đo gián tiếp trong bài thực hành này?
= Đo gia tốc g
- Đo quãng đường s ;; Đo thời gian t ;; Đọc số chỉ đồng hồ
> g tính qua s và t.
? Dây dọi được dùng để
= chỉnh giá đỡ thẳng đứng
- đo thời gian rơi ;; treo vật rơi ;; đo lực cản
> Giá thẳng đứng thì vật rơi qua đúng cổng quang điện.
? Dùng trụ thép thay cho quả bóng bay vì
= lực cản không khí không đáng kể so với trọng lượng trụ thép
- trụ thép có gia tốc rơi tự do lớn hơn ;; trụ thép rẻ hơn ;; quả bóng bay không chịu trọng lực
> Ngoài ra trụ thép bị nam châm hút giữ được.
? Trước mỗi lần thả vật cần
= đưa số chỉ đồng hồ về 0,000
- đổi trụ thép khác ;; tắt nguồn đồng hồ ;; đổi vị trí giá đỡ
> Nhấn nút RESET.
? Lặp lại phép đo nhiều lần để
= giảm ảnh hưởng của sai số ngẫu nhiên
- loại bỏ hoàn toàn sai số ;; làm tăng g ;; giảm sai số dụng cụ
> Lấy giá trị trung bình.
? Đo được s = 0,500 m và t = 0,320 s. Giá trị g là
= 9,77 m/s² ~~ 1/.32**2
- 4,88 m/s² ;; 3,13 m/s² ;; 10,24 m/s²
> 2 · 0,5 : 0,1024.
? Đồ thị s theo t² của vật rơi tự do là
= đường thẳng đi qua gốc tọa độ
- đường parabol ;; đường thẳng song song trục t² ;; đường tròn
> s = (g/2)·t².
? Thời gian rơi qua s = 0,4 m đo 3 lần là 0,285 s; 0,286 s; 0,284 s. Giá trị trung bình là
= 0,285 s ~~ .855/3
- 0,284 s ;; 0,286 s ;; 0,855 s
> Tổng 0,855 : 3.
? Sai số dụng cụ của đồng hồ có độ chia nhỏ nhất 0,001 s thường lấy bằng
= 0,0005 s hoặc 0,001 s (nửa hoặc một độ chia nhỏ nhất)
- 0,1 s ;; 0,01 s ;; 1 s
> Quy ước trong bài Sai số.
? Kết quả g = 9,83 ± 0,05 (m/s²) nghĩa là giá trị thực của g nhiều khả năng nằm trong khoảng
= 9,78 đến 9,88 m/s²
- 9,83 đến 9,88 m/s² ;; 9,73 đến 9,93 m/s² ;; 9,80 đến 9,85 m/s²
> 9,83 − 0,05 và 9,83 + 0,05.
? Khi tăng quãng đường s gấp 4 lần thì thời gian rơi
= tăng gấp 2 lần
- tăng gấp 4 lần ;; không đổi ;; giảm 2 lần
> t tỉ lệ với √s.
? Nguyên nhân nào <b>không</b> gây sai số cho phép đo g trong bài?
= Màu sắc của trụ thép
- Giá không thẳng đứng ;; Đọc nhầm vạch thước ;; Nam châm nhả vật chậm
> Màu sắc không ảnh hưởng tới sự rơi.
?ds Xét bộ thí nghiệm đo g bằng trụ thép và một cổng quang điện.
+ Đồng hồ bắt đầu đếm khi ngắt điện nam châm. > Vật bắt đầu rơi.
- Đồng hồ dừng khi trụ thép chạm đất. > Dừng khi trụ thép tới cổng quang điện.
+ Quãng đường s đo từ vị trí đầu của trụ thép đến cổng quang điện. > Đo bằng thước gắn trên giá.
- Cần cân trụ thép để tính g. > Công thức không có khối lượng.
?ds Một nhóm vẽ đồ thị s – t² được đường thẳng qua gốc và điểm (0,16 s²; 0,78 m).
+ Chuyển động rơi có gia tốc không đổi. > s tỉ lệ với t².
+ Độ dốc của đồ thị khoảng 4,9 m/s². > 0,78 : 0,16. ~~ gan(.78/.16,4.9)
- Gia tốc rơi tự do đo được khoảng 4,9 m/s². > g = 2 · độ dốc ≈ 9,8 m/s². ~~ gan(2*.78/.16,4.9)
+ Với t = 0,3 s thì s khoảng 0,44 m. > 4,875 · 0,09. ~~ gan(.78/.16*.09,.44)
?ds Xét sai số của phép đo.
+ Sai số ngẫu nhiên làm kết quả các lần đo hơi khác nhau. > Nên đo nhiều lần.
- Đo nhiều lần thì sai số bằng 0. > Không thể loại bỏ hoàn toàn sai số.
+ Bấm đồng hồ bằng tay gây sai số lớn hơn dùng cổng quang điện. > Do thời gian phản xạ của người.
- Khi viết kết quả không cần ghi sai số. > Cần ghi dạng giá trị trung bình ± sai số.
?so Vật rơi 0,900 m trong 0,430 s. Tính g theo m/s², làm tròn hai chữ số thập phân. | round(1.8/.43**2,2) | m/s²
> 1,8 : 0,1849 ≈ 9,73 m/s².
?so Ba lần đo g được 9,7; 9,9; 9,8 m/s². Tính giá trị trung bình. | 29.4/3 | m/s²
> 29,4 : 3 = 9,8 m/s².
?tl Kể tên các dụng cụ dùng trong thí nghiệm đo gia tốc rơi tự do và nêu vai trò của từng dụng cụ.
> Giá đỡ có dây dọi, vít chỉnh: giữ hệ thẳng đứng. Nam châm điện và công tắc: giữ rồi thả trụ thép. Trụ thép: vật rơi. Cổng quang điện: nhận biết lúc vật đi qua. Đồng hồ hiện số: đo thời gian rơi. Thước: đo quãng đường rơi.
?tl Vì sao dùng trụ thép thì thuận lợi? Nếu dùng viên bi thép thì cần chú ý gì?
> Trụ thép nặng, lực cản không đáng kể, bị nam châm hút, khi rơi chắn tia hồng ngoại của cổng quang điện dễ dàng. Dùng viên bi cũng được nhưng phải chỉnh cho tâm bi rơi đúng qua tia hồng ngoại, nếu lệch thì phần chắn tia không phải đường kính, thời điểm dừng đồng hồ sai lệch.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Đo s = 0,800 ± 0,001 m và t = 0,404 ± 0,001 s. Sai số tỉ đối của g tính bằng
= δs + 2δt
- δs + δt ;; 2δs + δt ;; δs − 2δt
> g = 2s/t², t có lũy thừa 2.
? Với số liệu câu trên, sai số tỉ đối của g khoảng
= 0,62% ~~ (.001/.8+2*.001/.404)*100
- 0,37% ;; 0,12% ;; 2,5%
> 0,125% + 2 · 0,2475%.
? Cũng với số liệu trên, g và sai số tuyệt đối là
= 9,80 ± 0,06 m/s² ~~ 1.6/.404**2
- 9,80 ± 0,62 m/s² ;; 4,90 ± 0,06 m/s² ;; 9,80 ± 0,01 m/s²
> 0,62% · 9,80 ≈ 0,06. ~~ gan(.0062*9.8,.0608)
? Dùng hai cổng quang điện cách nhau đoạn s. Vật được thả <b>phía trên</b> cổng thứ nhất một đoạn. Công thức g = 2s/t² (t đo giữa hai cổng) khi đó
= không dùng được vì vận tốc ở cổng thứ nhất khác 0
- vẫn dùng đúng ;; cho g nhỏ hơn thực ;; cho g bằng một nửa giá trị thực
> Khi đó s = v₀t + ½gt².
? Nếu nam châm nhả vật chậm hơn lúc đồng hồ bắt đầu đếm thì g tính được
= nhỏ hơn giá trị thực
- lớn hơn giá trị thực ;; không thay đổi ;; bằng 0
> Thời gian đo lớn hơn thời gian rơi thực.
? Một nhóm vẽ s – t² được đường thẳng <b>không</b> qua gốc, cắt trục s ở 0,02 m. Nguyên nhân hợp lí là
= đo quãng đường s lớn hơn thực 0,02 m ở mọi lần
- g thay đổi theo thời gian ;; vật có khối lượng quá lớn ;; đồng hồ chạy nhanh gấp đôi
> Sai lệch hệ thống của s, độ dốc vẫn đúng.
? Đồng hồ bấm giây bấm tay có thể sai 0,2 s. Với vật rơi 1 m (t ≈ 0,45 s), sai số tỉ đối của thời gian khoảng
= 44% ~~ .2/.45*100
- 4,4% ;; 2% ;; 20%
> 0,2 : 0,45, quá lớn nên không dùng được.
? Để dùng đồng hồ bấm tay mà sai số tỉ đối của t nhỏ hơn 10% (sai số 0,2 s), độ cao thả vật phải lớn hơn khoảng
= 20 m ~~ 5*4
- 2 m ;; 5 m ;; 10 m
> t > 2 s; h = ½ · 10 · 4.
? Bảng số liệu: {{bang("s (m)|0,4|0,6|0,8|1,0;;t² (s²)|0,081|0,122|0,163|0,203")}} Giá trị s/t² trung bình khoảng
= 4,92 m/s² ~~ (.4/.081+.6/.122+.8/.163+1/.203)/4
- 9,84 m/s² ;; 2,46 m/s² ;; 5,50 m/s²
> Suy ra g ≈ 9,8 m/s².
? Để kiểm tra rơi tự do là chuyển động nhanh dần đều, cách làm đúng là
= đo t ứng với nhiều quãng đường s rồi xét s có tỉ lệ với t² không
- đo một lần với một quãng đường ;; thay vật nặng nhẹ khác nhau ;; đo khối lượng vật nhiều lần
> Cần nhiều cặp số liệu.
?ds Số liệu rơi từ nghỉ: {{bang("s (m)|0,200|0,400|0,600|0,800;;t (s)|0,202|0,286|0,350|0,404")}}
+ Khi s tăng 4 lần (0,2 lên 0,8 m), t tăng 2 lần. > 0,404 : 0,202. ~~ .404/.202==2
+ Tính từ cột cuối, g ≈ 9,80 m/s². > 1,6 : 0,1632. ~~ gan(1.6/.404**2,9.8)
- Đồ thị s theo t là đường thẳng. > Là một phần parabol; s theo t² mới là đường thẳng.
+ Vận tốc khi qua mốc 0,800 m khoảng 3,96 m/s. > v = 2s/t. ~~ gan(1.6/.404,3.96)
?ds Một nhóm đo được g = 9,2 m/s² trong khi giá trị tại địa phương là 9,79 m/s².
+ Độ lệch khoảng 6%. > 0,59 : 9,79. ~~ gan(.59/9.79*100,6.03)
+ Có thể do giá nghiêng hoặc thời gian đo bị dài ra. > Cả hai đều làm g tính được nhỏ hơn.
- Nên sửa số liệu cho khớp 9,79 rồi nộp báo cáo. > Phải báo cáo trung thực, tìm nguyên nhân và đo lại.
- Có thể do trụ thép quá nặng. > Khối lượng không ảnh hưởng tới gia tốc rơi tự do.
?so Năm lần đo thời gian: 0,452; 0,450; 0,451; 0,453; 0,449 s. Tính giá trị trung bình theo mili giây (ms). | 451 | ms
> Tổng 2,255 s; trung bình 0,451 s = 451 ms.
?so Đồ thị s – t² có độ dốc 4,88 m/s². Tính g. | 4.88*2 | m/s²
> g = 2 · 4,88 = 9,76 m/s².
?so Phải đặt cổng quang điện cách vị trí thả bao nhiêu mét để trụ thép rơi tới trong 0,5 s? Lấy g = 9,8 m/s², làm tròn hai chữ số thập phân. | 1.23 | m
> ½ · 9,8 · 0,25 = 1,225 ≈ 1,23 m.
?so Kết quả g = 9,75 ± 0,13 (m/s²). Tính sai số tỉ đối theo %, làm tròn một chữ số thập phân. | round(.13/9.75*100,1) | %
> 0,13 : 9,75 ≈ 1,3%.
?tl Cho s = 0,600 m, t đo được 0,349; 0,351; 0,348; 0,349; 0,353 s; sai số dụng cụ của thước 0,0005 m, của đồng hồ 0,0005 s. Tính g, δg, Δg và viết kết quả.
> $\bar t = 0,350$ s; các độ lệch 0,001; 0,001; 0,002; 0,001; 0,003, trung bình 0,0016 s; Δt = 0,0016 + 0,0005 = 0,0021 s; δt = 0,6%.<br>δs = 0,0005 : 0,600 ≈ 0,08%. $\bar g = 1,2 : 0,1225 ≈ 9,80$ m/s². δg = 0,08% + 2 · 0,6% ≈ 1,3%; Δg ≈ 0,13 m/s².<br>g = 9,80 ± 0,13 (m/s²). ~~ gan((.349+.351+.348+.349+.353)/5,.35,1e-6) and gan(.0021/.35,.006) and gan(.0128*9.8,.125,.05)
?tl Nêu ba nguyên nhân gây sai số trong thí nghiệm và cách khắc phục tương ứng.
> Giá chưa thẳng đứng: chỉnh bằng dây dọi và vít đế. Đọc thước sai: đặt mắt vuông góc với thước, xác định đúng mép dưới trụ thép. Nam châm còn từ dư nên nhả chậm, số đo dao động: đo nhiều lần, chỉnh điện áp nam châm vừa đủ giữ, lấy trung bình và vẽ đồ thị s – t².
# nc | Bài tập vận dụng | Nâng cao | 30
? Vật có vận tốc v₀ khi qua cổng thứ nhất, tới cổng thứ hai cách 0,5 m sau 0,2 s. Với g = 9,8 m/s², v₀ bằng
= 1,52 m/s ~~ (.5-.5*9.8*.04)/.2
- 2,50 m/s ;; 0,98 m/s ;; 3,48 m/s
> 0,5 = 0,2v₀ + 0,196.
? Video 240 khung hình/giây, viên bi rơi từ nghỉ 0,80 m hết 97 khung hình. Gia tốc đo được khoảng
= 9,79 m/s² ~~ 1.6/(97/240)**2
- 4,90 m/s² ;; 10,2 m/s² ;; 9,50 m/s²
> t = 97 : 240 ≈ 0,404 s.
? Nếu giá thí nghiệm bị nghiêng khiến trụ thép không rơi qua tia hồng ngoại của cổng thì
= đồng hồ không dừng, không đọc được thời gian rơi
- g đo được bằng 0 ;; g đo được lớn gấp đôi ;; thời gian đo được vẫn đúng
> Tia không bị chắn nên không có tín hiệu dừng.
? Trụ thép che tia của một cổng quang điện trong 0,010 s, trụ cao 2,0 cm. Vận tốc trung bình của trụ khi qua cổng là
= 2 m/s ~~ .02/.01
- 0,2 m/s ;; 20 m/s ;; 0,5 m/s
> 0,020 : 0,010.
?ds Dùng cách ở câu trên đo vận tốc tại hai cổng: v₁ = 1,98 m/s và v₂ = 3,43 m/s, hai cổng cách nhau 0,400 m.
+ Có thể tính g từ v₂² − v₁² = 2gs. > Chuyển động biến đổi đều.
+ g ≈ 9,8 m/s². > (11,76 − 3,92) : 0,8. ~~ gan((3.43**2-1.98**2)/.8,9.8)
- Vật được thả ngay tại cổng thứ nhất. > v₁ khác 0.
+ Vật được thả phía trên cổng thứ nhất khoảng 0,20 m. > 3,92 : 19,6. ~~ gan(1.98**2/19.6,.2)
?so Với hai cổng quang điện có v₁ = 2,0 m/s, v₂ = 4,4 m/s và thời gian đi giữa hai cổng 0,25 s, tính g. | 2.4/.25 | m/s²
> (4,4 − 2,0) : 0,25 = 9,6 m/s².
?so Cần sai số tỉ đối của g không quá 2%, trong đó sai số tỉ đối của s là 0,4%. Sai số tỉ đối của t tối đa bao nhiêu %? | .8 | %
> 2δt ≤ 2 − 0,4 = 1,6 nên δt ≤ 0,8%.
?tl Lập kế hoạch đo g bằng phương án hai cổng quang điện: bố trí, đại lượng đo, công thức và cách xử lí khi vật đã có vận tốc ở cổng thứ nhất.
> Đặt cổng 1 ngay dưới trụ thép (gần như v₀ = 0) hoặc đặt cách nơi thả một đoạn. Đo khoảng cách s giữa hai cổng và thời gian t đi giữa chúng.<br>Nếu v₀ ≈ 0: g = 2s/t². Nếu v₀ ≠ 0: giữ nguyên cổng 1 và nơi thả, thay đổi s, đo t, khi đó s/t = v₀ + ½gt; vẽ đồ thị s/t theo t được đường thẳng, độ dốc bằng g/2.
?tl Một bạn đo g bằng cách thả quả bóng bàn từ tầng 3 và bấm giờ. Kết quả chỉ khoảng 7 m/s². Phân tích nguyên nhân và đề xuất cải tiến.
> Bóng bàn nhẹ, to nên lực cản không khí đáng kể, rơi chậm hơn rơi tự do, t tăng làm g = 2s/t² giảm. Sai số do phản xạ khi bấm giờ cũng lớn. Cải tiến: dùng vật nặng, nhỏ, gọn; quay video hoặc dùng cổng quang điện; đo nhiều lần; bảo đảm không có người ở dưới.
""")
