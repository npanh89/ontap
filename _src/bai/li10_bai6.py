from ly10 import bai
B = bai(6, "Thực hành: Đo tốc độ của vật chuyển động", "⏲️", """
⏲️ | Dụng cụ | Đồng hồ đo thời gian hiện số, cổng quang điện
🎚️ | Chế độ đo | MODE A, B, A+B, A↔B, T
🧪 | Tiến hành | Đo tốc độ trung bình và tốc độ tức thời
📝 | Xử lí số liệu | Giá trị trung bình, sai số
""", r"""
@@ I. Chuẩn bị
@ Hoạt động 1. Cách đo tốc độ
: a) Muốn đo tốc độ của vật cần đo [[quãng đường và thời gian|khối lượng và thời gian|lực và quãng đường]] rồi tính v = s/t.
: b) Cổng quang điện (nhận tia hồng ngoại) giúp đồng hồ [[tự động bắt đầu và dừng đo|đo khối lượng vật|giữ vật lại]].
: c) So với đồng hồ bấm giây, cổng quang điện cho kết quả [[chính xác hơn|kém chính xác hơn]] vì không phụ thuộc [[phản xạ của người đo|độ dài máng|khối lượng viên bi]].
@ Hoạt động 2. Chế độ làm việc của đồng hồ đo thời gian hiện số
% Thời gian vật chắn cổng A | Thời gian vật đi từ cổng A đến cổng B | Chu kì dao động
* MODE A :: Thời gian vật chắn cổng A
* MODE A ↔ B :: Thời gian vật đi từ cổng A đến cổng B
* MODE T :: Chu kì dao động
! có hai thang đo: 9,999 s (độ chia nhỏ nhất 0,001 s) và 99,99 s (độ chia nhỏ nhất 0,01 s).
@ Hoạt động 3. Chọn cách đo
: a) Đo tốc độ trung bình giữa A và B: dùng [[MODE A ↔ B|MODE A|MODE T]], quãng đường là [[khoảng cách hai cổng|đường kính viên bi|chiều dài máng]].
: b) Đo tốc độ tức thời tại cổng A: dùng [[MODE A|MODE A ↔ B|MODE T]], quãng đường là [[đường kính viên bi|khoảng cách hai cổng|chiều dài máng]].
@@ II. Xử lí số liệu
@ Hoạt động 4. Tốc độ trung bình
Hai cổng cách nhau s = 0,500 m. Thời gian đo ba lần (số liệu minh họa): {{bang("Lần đo|1|2|3;;t (s)|0,777|0,780|0,776")}}
: a) Thời gian trung bình là [[0,778 s|0,777 s|2,333 s]]. ~~ gan((.777+.78+.776)/3,.7777,.001)
: b) Tốc độ trung bình là [[0,643 m/s|0,389 m/s|1,556 m/s]]. ~~ gan(.5/.7777,.643,.002)
@ Hoạt động 5. Tốc độ tức thời
Viên bi thép đường kính d = 2,00 cm đi qua cổng A (số liệu minh họa): {{bang("Lần đo|1|2|3;;t (s)|0,032|0,031|0,033")}}
: a) Thời gian trung bình là [[0,032 s|0,096 s|0,031 s]]. ~~ gan(.096/3,.032)
: b) Tốc độ tức thời tại A: [[0,625 m/s|62,5 m/s|0,064 m/s]]. ~~ gan(.02/.032,.625)
: c) Coi đây là tốc độ tức thời vì khoảng thời gian chắn sáng [[rất nhỏ|rất lớn]].
@@ III. Đánh giá
@w Bài 1. Sai số
Nêu các nguyên nhân gây sai số khi đo tốc độ viên bi và cách khắc phục.
> Đặt viên bi lệch làm tia hồng ngoại không đi qua đúng đường kính: chỉnh độ cao cổng quang.<br>Vị trí thả và cách thả mỗi lần khác nhau: dùng nam châm điện giữ và thả bi.<br>Đọc sai khoảng cách hai cổng: nhìn vuông góc thước.<br>Máng bị lệch, ma sát: kiểm tra máng, đo nhiều lần.
@w Bài 2. Đo tốc độ của bạn em
Lập phương án đo tốc độ chạy của một bạn trên sân trường chỉ với thước dây và đồng hồ bấm giây.
> Đo đoạn đường thẳng 50 m bằng thước dây, đánh dấu hai vạch. Một bạn ra hiệu, ba bạn cùng bấm giờ ở vạch đích. Lấy trung bình thời gian, tính v = 50/t. Chạy lấy đà trước vạch đầu để tốc độ ổn định. Lặp lại 3 lần, nghỉ giữa các lần, tính sai số (phản xạ khoảng 0,1–0,2 s).
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Để xác định tốc độ trung bình của viên bi giữa hai cổng quang cần đo
= khoảng cách hai cổng và thời gian bi đi qua hai cổng
- khối lượng bi và khoảng cách hai cổng ;; đường kính bi và khối lượng bi ;; chỉ thời gian
> v = s/t.
? Dụng cụ đo thời gian chính xác nhất trong phòng thực hành với chuyển động ngắn là
= đồng hồ đo thời gian hiện số dùng cổng quang điện
- đồng hồ treo tường ;; đồng hồ bấm giây cơ học ;; đồng hồ đeo tay
> Độ chia nhỏ nhất đến 0,001 s, không phụ thuộc phản xạ.
? Trong đồng hồ đo thời gian hiện số, MODE A ↔ B dùng để đo
= thời gian vật đi từ cổng A đến cổng B
- thời gian vật chắn cổng A ;; chu kì dao động ;; tổng thời gian chắn của hai cổng
> Dùng tính tốc độ trung bình.
? MODE T dùng để đo
= chu kì dao động
- thời gian chắn cổng B ;; nhiệt độ ;; tốc độ
> T là chu kì.
? Viên bi đường kính 2 cm chắn cổng quang 0,04 s. Tốc độ tức thời tại cổng là
= 0,5 m/s ~~ .02/.04
- 50 m/s ;; 0,08 m/s ;; 2 m/s
> 0,02 : 0,04.
? Hai cổng quang cách nhau 40 cm, thời gian bi đi qua là 0,5 s. Tốc độ trung bình là
= 0,8 m/s ~~ .4/.5
- 80 m/s ;; 0,2 m/s ;; 1,25 m/s
> 0,4 : 0,5.
? Nam châm điện trong bộ thí nghiệm có tác dụng
= giữ viên bi thép và thả khi ngắt điện
- làm bi chuyển động nhanh hơn ;; đo thời gian ;; làm máng nhẵn hơn
> Giúp các lần thả giống nhau.
? Nên dùng thang đo nào để đo thời gian cỡ vài chục mili giây?
= 9,999 s (độ chia 0,001 s)
- 99,99 s (độ chia 0,01 s) ;; thang phút ;; thang nào cũng được
> Độ chia nhỏ hơn, chính xác hơn.
? Trước mỗi lần đo cần nhấn nút RESET để
= đưa số chỉ đồng hồ về 0
- tắt đồng hồ ;; đổi thang đo ;; thả viên bi
> Tránh cộng dồn thời gian lần trước.
? Đường kính viên bi nên đo bằng
= thước kẹp
- thước dây ;; cân ;; nhiệt kế
> Chính xác đến 0,1 mm hoặc 0,02 mm, 0,05 mm tùy loại.
? Khi đo tốc độ tức thời bằng cổng quang, nếu tia hồng ngoại đi qua phần không phải đường kính bi thì tốc độ tính được
= lớn hơn giá trị thực
- nhỏ hơn giá trị thực ;; không đổi ;; bằng 0
> Thời gian chắn ngắn hơn trong khi vẫn dùng d là đường kính.
? Thiết bị "bắn tốc độ" của cảnh sát giao thông đo
= tốc độ tức thời của xe
- tốc độ trung bình cả chuyến đi ;; quãng đường xe đi ;; gia tốc của xe
> Dựa trên sóng phản xạ từ xe.
? Kết quả đo thời gian: 0,251 s; 0,249 s; 0,250 s. Giá trị trung bình là
= 0,250 s ~~ .75/3
- 0,251 s ;; 0,750 s ;; 0,249 s
> Tổng 0,750 : 3.
? Ưu điểm của cổng quang điện so với bấm giờ tay là
= loại bỏ sai số do phản xạ người đo
- rẻ hơn ;; không cần điện ;; đo được khối lượng
> Nhược điểm là lắp đặt phức tạp hơn, giá cao hơn.
?ds Xét bộ thí nghiệm đo tốc độ viên bi trên máng.
+ Cổng quang nối với ổ cắm A hoặc B của đồng hồ. > Để nhận tín hiệu.
- MODE A cho tốc độ trực tiếp bằng m/s. > Chỉ cho thời gian chắn, phải tính v = d/t.
+ Thả bi từ cùng vị trí trong các lần đo. > Bảo đảm điều kiện giống nhau.
- Chỉ cần đo một lần vì đồng hồ rất chính xác. > Vẫn cần đo nhiều lần.
?ds Viên bi đường kính 1,5 cm chắn cổng A 0,030 s, chắn cổng B 0,020 s.
+ Tốc độ tại A là 0,5 m/s. > 0,015 : 0,030. ~~ gan(.015/.03,.5)
+ Tốc độ tại B là 0,75 m/s. > 0,015 : 0,020. ~~ gan(.015/.02,.75)
- Viên bi chuyển động chậm dần từ A đến B. > Nhanh dần.
- Tốc độ trung bình giữa A và B chắc chắn bằng 0,625 m/s. > Chỉ đúng nếu chuyển động biến đổi đều.
?ds So sánh các phương pháp đo tốc độ.
+ Đồng hồ bấm giây đơn giản, dễ thực hiện. > Chỉ cần thước và đồng hồ.
+ Cổng quang điện phù hợp với quãng đường ngắn. > Thời gian rất nhỏ.
- Đồng hồ bấm giây phù hợp để đo thời gian cỡ 0,01 s. > Phản xạ người khoảng 0,1–0,2 s.
+ Máy bắn tốc độ dùng được khi xe đang chạy trên đường. > Không cần gắn thiết bị lên xe.
?so Hai cổng cách nhau 0,60 m, thời gian 0,75 s. Tính tốc độ trung bình. | .6/.75 | m/s
> 0,60 : 0,75 = 0,8 m/s.
?so Viên bi đường kính 20 mm có tốc độ 0,8 m/s khi qua cổng. Tính thời gian chắn sáng theo ms. | 20/.8 | ms
> t = 0,020 : 0,8 = 0,025 s = 25 ms.
?tl Trình bày các bước đo tốc độ trung bình của viên bi trên máng nhôm bằng hai cổng quang điện.
> 1. Lắp máng, nam châm điện, hai cổng quang cách nhau s, nối với đồng hồ. 2. Chọn MODE A ↔ B, thang 9,999 s, RESET về 0. 3. Giữ bi bằng nam châm, ngắt điện cho bi lăn. 4. Ghi thời gian, lặp lại ít nhất 3 lần. 5. Tính trung bình, v = s/t và sai số.
?tl Vì sao khi đo tốc độ tức thời phải dùng vật nhỏ hoặc tấm chắn hẹp?
> Tốc độ tính được là d/t, tức tốc độ trung bình trên đoạn d. d càng nhỏ thì thời gian càng ngắn, tốc độ trong khoảng đó thay đổi rất ít nên d/t gần đúng bằng tốc độ tức thời tại cổng.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Bảng số liệu (minh họa) với s = 0,50 m. Tốc độ trung bình của bi là
{{bang("Lần đo|1|2|3;;t (s)|0,398|0,402|0,400")}}
= 1,25 m/s ~~ .5/.4
- 0,80 m/s ;; 0,42 m/s ;; 2,00 m/s
> t̄ = 0,400 s.
? Quãng đường $s = 0,500 \pm 0,001$ m, thời gian $t = 0,400 \pm 0,004$ s. Sai số tỉ đối của tốc độ là
= 1,2% ~~ (.001/.5+.004/.4)*100
- 1,0% ;; 0,2% ;; 0,8%
> 0,2% + 1%.
? Kết quả tốc độ với số liệu $s = 0,500 \pm 0,001$ m; $t = 0,400 \pm 0,004$ s là
= $1,25 \pm 0,02$ m/s ~~ .5/.4
- $1,25 \pm 0,2$ m/s ;; $1,250 \pm 0,001$ m/s ;; $0,80 \pm 0,02$ m/s
> Δv = 1,25 · 1,2% = 0,015 ≈ 0,02.
? Người bấm đồng hồ trễ đều 0,2 s cả lúc bắt đầu và lúc kết thúc. Sai số của thời gian đo được là
= gần bằng 0 vì hai lần trễ bù nhau
- 0,4 s ;; 0,2 s ;; 0,1 s
> Khoảng thời gian bằng hiệu hai thời điểm.
? Đo tốc độ xe trên đoạn đường 100 m bằng đồng hồ bấm giây, sai số thời gian khoảng 0,2 s. Với xe chạy 10 m/s, sai số tỉ đối của thời gian là
= 2% ~~ .2/10*100
- 20% ;; 0,2% ;; 5%
> t = 10 s.
? Cũng cách đo đó (100 m, sai số 0,2 s) với xe chạy 40 m/s thì sai số tỉ đối của thời gian là
= 8% ~~ .2/2.5*100
- 2% ;; 0,5% ;; 4%
> t = 2,5 s. Vật càng nhanh, cách bấm tay càng kém chính xác.
? Camera đặt ở hai trạm cách nhau 20 km ghi xe qua trạm 1 lúc 8 h 00 và trạm 2 lúc 8 h 10. Tốc độ trung bình của xe là
= 120 km/h ~~ 20/(10/60)
- 200 km/h ;; 100 km/h ;; 20 km/h
> 20 : (1/6).
? Xe ở câu trên (qua 20 km trong 10 phút) chạy trên đường giới hạn 100 km/h. Kết luận là
= chắc chắn có lúc xe vượt quá tốc độ cho phép
- xe không vi phạm ;; không thể kết luận gì ;; xe luôn chạy đúng 120 km/h
> Tốc độ trung bình 120 km/h > 100 km/h.
? Quay video 30 hình/giây, quả bóng đi 1,2 m trong 6 khoảng hình. Tốc độ của bóng là
= 6 m/s ~~ 1.2/(6/30)
- 0,2 m/s ;; 36 m/s ;; 7,2 m/s
> t = 6 : 30 = 0,2 s.
? Nếu đo bề rộng tấm chắn được 1,00 cm trong khi giá trị thật là 1,05 cm, tốc độ tính được
= nhỏ hơn giá trị thật khoảng 5% ~~ (1-1/1.05)*100+.2
- lớn hơn giá trị thật khoảng 5% ;; đúng giá trị thật ;; nhỏ hơn 50%
> v tỉ lệ với d: 1,00/1,05 ≈ 0,95.
?ds Một nhóm đo thời gian bi qua hai cổng cách 0,40 m: 0,500; 0,504; 0,496 (s).
+ Thời gian trung bình là 0,500 s. > Tổng 1,500 : 3. ~~ gan(1.5/3,.5)
+ Sai số ngẫu nhiên khoảng 0,003 s. > (0 + 0,004 + 0,004) : 3 ≈ 0,0027. ~~ gan(.008/3,.0027,.02)
+ Tốc độ trung bình là 0,80 m/s. > 0,40 : 0,500. ~~ gan(.4/.5,.8)
- Kết quả này chứng tỏ bi chuyển động đều. > Chưa đủ, phải đo thêm nhiều quãng đường khác nhau.
?ds Dùng điện thoại quay video chậm để đo tốc độ xe đồ chơi.
+ Cần biết số khung hình mỗi giây. > Để tính thời gian.
+ Cần có vật làm thước đo trong khung hình. > Quy đổi kích thước.
- Đặt máy càng nghiêng so với đường đi càng tốt. > Phải vuông góc để tránh méo.
+ Số khung hình mỗi giây càng lớn, phép đo thời gian càng chính xác. > Khoảng thời gian giữa hai hình nhỏ hơn.
?so Cổng quang đo 0,016 s khi tấm chắn 12 mm đi qua. Tính tốc độ. | .012/.016 | m/s
> 0,012 : 0,016 = 0,75 m/s.
?so Ba lần đo thời gian chạy 60 m: 9,8 s; 10,2 s; 10,0 s. Tính tốc độ trung bình ứng với thời gian trung bình. | 6 | m/s
> t̄ = 10,0 s; v = 60 : 10,0 = 6 m/s.
?so Video 60 hình/giây, xe đi 0,45 m trong 15 khoảng hình. Tính tốc độ. | .45/(15/60) | m/s
> t = 0,25 s; v = 0,45 : 0,25 = 1,8 m/s.
?so δs = 0,5%, δt = 1,5%. Tốc độ trung bình 2,0 m/s. Tính sai số tuyệt đối của tốc độ. | 2*.02 | m/s
> δv = 2%; Δv = 2,0 · 2% = 0,04 m/s.
?tl Viên bi đường kính $d = 2,00 \pm 0,01$ cm, thời gian chắn $t = 0,040 \pm 0,001$ s. Tính và viết kết quả tốc độ.
> v̄ = 0,0200 : 0,040 = 0,50 m/s; δv = 0,5% + 2,5% = 3%; Δv = 0,015 ≈ 0,02 m/s.<br>$v = 0,50 \pm 0,02$ m/s. ~~ gan((.01/2+.001/.04)*.5,.015)
?tl So sánh ưu, nhược điểm của ba cách đo tốc độ: bấm giờ tay, cổng quang điện, quay video.
> Bấm tay: đơn giản, rẻ; sai số lớn do phản xạ, không dùng được khi thời gian quá ngắn.<br>Cổng quang: chính xác, tự động; thiết bị đắt, lắp đặt phức tạp, chỉ đo ở vị trí cố định.<br>Quay video: thấy toàn bộ chuyển động, dùng điện thoại; cần phần mềm, bị méo hình nếu đặt máy không đúng.
# nc | Bài tập vận dụng | Nâng cao | 30
? Phản xạ người đo khiến sai số thời gian 0,2 s. Muốn sai số tỉ đối của t dưới 1% khi đo xe chạy 15 m/s thì quãng đường tối thiểu là
= 300 m ~~ 15*.2/.01
- 30 m ;; 150 m ;; 3 km
> t ≥ 20 s; s ≥ 15 · 20.
? Viên bi lăn nhanh dần đều qua A với tốc độ 0,40 m/s và qua B với 0,60 m/s. Hai cổng cách nhau 25 cm. Thời gian đi từ A đến B là
= 0,50 s ~~ .25/.5
- 0,42 s ;; 0,63 s ;; 0,25 s
> Với chuyển động biến đổi đều, v trung bình = 0,50 m/s.
? Trong phép đo tốc độ tức thời, thay viên bi 2 cm bằng viên bi 1 cm thì
= d/t gần với tốc độ tức thời hơn, nhưng sai số tỉ đối của d và t lớn hơn
- mọi sai số đều giảm ;; tốc độ giảm một nửa ;; không có gì thay đổi
> Phải cân đối giữa hai yếu tố.
? Máy đo bằng sóng siêu âm phát xung, nhận âm phản xạ sau 0,200 s; xung thứ hai phát sau xung đầu 1,00 s, nhận lại sau 0,180 s. Tốc độ âm 340 m/s. Xe chạy lại gần với tốc độ khoảng
= 3,4 m/s ~~ (.1-.09)*340/(1-.01)
- 6,8 m/s ;; 34 m/s ;; 1,7 m/s
> Khoảng cách 34 m rồi 30,6 m, giảm 3,4 m trong khoảng 1 s.
?ds Một bạn đo được tốc độ trung bình giữa hai cổng theo khoảng cách (thả bi từ cùng vị trí, cổng A cố định): {{bang("s (m)|0,20|0,40|0,60;;t (s)|0,40|0,68|0,91")}}
+ Tốc độ trung bình trên 0,20 m đầu là 0,50 m/s. > 0,20 : 0,40. ~~ gan(.2/.4,.5)
+ Tốc độ trung bình trên 0,60 m khoảng 0,66 m/s. > 0,60 : 0,91. ~~ gan(.6/.91,.66)
+ Bi chuyển động nhanh dần. > Tốc độ trung bình tăng theo quãng đường.
- Đoạn từ 0,40 m đến 0,60 m bi đi mất 0,91 s. > 0,91 − 0,68 = 0,23 s.
?so Xe điều khiển chạy qua hai vạch cách nhau 2 m. Hai bạn bấm giờ: 1,6 s và 1,64 s; một bạn nữa: 1,56 s. Tính tốc độ trung bình. | 2/1.6 | m/s
> t̄ = 1,60 s; v = 2 : 1,60 = 1,25 m/s.
?so Bánh xe đạp chu vi 2,1 m, cảm biến đếm 20 vòng trong 6 s. Tính tốc độ xe. | 42/6 | m/s
> s = 42 m; v = 42 : 6 = 7 m/s.
?tl Thiết kế phương án đo tốc độ trung bình của các xe qua cổng trường giờ tan học để đánh giá an toàn. Nêu vị trí, dụng cụ, số liệu, cách kết luận.
> Chọn đoạn thẳng 30 m trước cổng, đánh dấu bằng vạch phấn hoặc cột có sẵn; đứng trên vỉa hè, quay video có cả hai vạch. Đếm khung hình để có thời gian mỗi xe, tính v = 30/t, ghi cho ít nhất 30 xe. So sánh với giới hạn tốc độ, tính tỉ lệ xe vượt quá, nêu sai số. Kết luận và đề xuất gờ giảm tốc nếu cần.
?tl Vì sao khi đo bằng cổng quang, giá trị đo của các lần có thể khác nhau dù thả bi cùng vị trí? Cách báo cáo kết quả trung thực là gì?
> Do rung động, bi lăn hơi lệch, dòng nam châm ngắt không hoàn toàn giống nhau, bụi trên máng, giới hạn 0,001 s của đồng hồ.<br>Cần ghi lại mọi giá trị đo được, tính trung bình và sai số, ghi kết quả dạng v = v̄ ± Δv, nêu rõ điều kiện thí nghiệm, không tự sửa số liệu.
""")
