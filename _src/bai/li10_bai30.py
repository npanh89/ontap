from ly10 import bai
B = bai(30, "Thực hành: Xác định động lượng của vật trước và sau va chạm", "🧪", """
🎯 | Mục đích | Đo động lượng trước và sau va chạm
🛤️ | Dụng cụ | Đệm khí (hoặc giá đỡ, xe lăn), cổng quang điện, đồng hồ đo thời gian
📝 | Xử lí số liệu | v = d/t, p = m·v, so sánh tổng động lượng
⚠️ | Sai số | Nguyên nhân và cách làm giảm
""", r"""
@@ I. Chuẩn bị
@ Hoạt động 1. Vai trò của dụng cụ
% Giảm ma sát | Đo thời gian tấm chắn đi qua | Đo khối lượng xe | Chắn tia hồng ngoại để bấm giờ
* Băng đệm khí :: Giảm ma sát
* Cổng quang điện nối đồng hồ đo thời gian hiện số :: Đo thời gian tấm chắn đi qua
* Cân điện tử :: Đo khối lượng xe
* Tấm chắn sáng gắn trên xe :: Chắn tia hồng ngoại để bấm giờ
@ Hoạt động 2. Nguyên tắc đo
: a) Tấm chắn rộng d đi qua cổng quang trong thời gian t thì tốc độ của xe lúc đó là v = [[d/t|d·t|t/d]].
: b) Độ lớn động lượng của xe: p = [[m·d/t|m·t/d|d/(m·t)]].
: c) Đồng hồ đo thời gian đặt ở chế độ đo [[thời gian vật chắn cổng quang|chu kì dao động|nhiệt độ]].
: d) Khi xe bật ngược lại thì giá trị vận tốc (theo chiều dương ban đầu) mang dấu [[âm|dương]].
@ Hoạt động 3. Trình tự thí nghiệm
: Bước 1: [[cân khối lượng hai xe, đo bề rộng tấm chắn|tính động lượng|so sánh kết quả]].
: Bước 2: chỉnh băng đệm khí [[nằm ngang|nghiêng 30°|thẳng đứng]], bật bơm khí.
: Bước 3: đặt hai cổng quang ở hai bên vị trí va chạm, đẩy xe 1 về phía xe 2 đang đứng yên.
: Bước 4: ghi thời gian chắn cổng trước và sau va chạm, rồi tính [[tốc độ và động lượng|nhiệt độ|khối lượng riêng]].
: Bước 5: lặp lại thí nghiệm [[nhiều lần|một lần duy nhất]] để giảm sai số ngẫu nhiên.
@@ II. Xử lí số liệu
@ Hoạt động 4. Va chạm mềm
Hai xe có m₁ = 0,40 kg, m₂ = 0,40 kg, tấm chắn rộng 10,0 mm. Xe 2 ban đầu đứng yên. Xe 1 đi qua cổng 1 hết 0,020 s; sau va chạm hai xe dính nhau đi qua cổng 2 hết 0,041 s. (Số liệu minh họa)
: a) Tốc độ xe 1 trước va chạm: [[0,500 m/s|0,200 m/s|5,00 m/s]]. ~~ gan(.01/.02,.5)
: b) Tốc độ hai xe sau va chạm: [[0,244 m/s|0,410 m/s|2,44 m/s]]. ~~ gan(.01/.041,.244)
: c) Động lượng trước: [[0,200 kg·m/s|0,400 kg·m/s|0,100 kg·m/s]]; sau: [[0,195 kg·m/s|0,098 kg·m/s|0,390 kg·m/s]]. ~~ gan(.4*.5,.2) and gan(.8*.244,.195)
: d) Độ sai lệch tương đối khoảng [[2,4%|24%|0,24%]]. ~~ gan((.2-.8*.01/.041)/.2*100,2.44,.02)
! nếu độ sai lệch nằm trong phạm vi sai số của phép đo thì kết luận động lượng của hệ được bảo toàn.
@ Hoạt động 5. Va chạm đàn hồi
Hai xe cùng khối lượng 0,40 kg, gắn lò xo ở đầu xe. Xe 1 chạy 0,50 m/s, sau va chạm xe 1 gần như dừng, xe 2 chạy 0,49 m/s.
: a) Động lượng của hệ trước và sau: 0,200 kg·m/s và [[0,196 kg·m/s|0,490 kg·m/s|0,100 kg·m/s]]. ~~ gan(.4*.49,.196)
: b) Động năng trước và sau: 0,050 J và [[0,048 J|0,025 J|0,096 J]]. ~~ gan(.5*.4*.49**2,.048)
: c) Kết luận: động lượng và động năng đều [[gần như không đổi|giảm một nửa|tăng gấp đôi]].
@@ III. Đánh giá
@w Bài 1. Nguyên nhân sai số
Nêu ít nhất ba nguyên nhân gây sai số trong thí nghiệm và cách khắc phục.
> Băng đệm khí chưa nằm ngang: dùng ốc chỉnh, thả xe xem có tự trôi không.<br>Còn ma sát, lực cản không khí: đặt cổng quang gần vị trí va chạm.<br>Sai số khi đo bề rộng tấm chắn: đo bằng thước kẹp, đo nhiều lần.<br>Tấm chắn lệch khỏi phương vuông góc tia hồng ngoại: chỉnh lại trước khi đo.<br>Lực đẩy tay chưa dứt khi xe qua cổng 1: thả tay trước khi xe tới cổng.
@w Bài 2. Phương án khác
Nếu trường không có đệm khí, hãy đề xuất một phương án khác để kiểm tra động lượng trước và sau va chạm.
> Dùng hai xe lăn ma sát nhỏ trên ray nhôm hơi nghiêng để bù ma sát, quay video bằng điện thoại 60 khung hình/giây với thước đặt song song đường đi, rồi dùng phần mềm phân tích video để tính vận tốc từng khung hình trước và sau va chạm. Cân khối lượng hai xe và tính p = mv để so sánh.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Mục đích của việc dùng băng đệm khí trong thí nghiệm va chạm là
= làm giảm ma sát giữa xe và giá đỡ
- làm tăng khối lượng của xe ;; làm tăng tốc độ của xe ;; đo thời gian chuyển động
> Khi ma sát rất nhỏ, hệ hai xe gần đúng là hệ kín.
? Dụng cụ dùng để đo thời gian tấm chắn đi qua một vị trí là
= cổng quang điện và đồng hồ đo thời gian hiện số
- lực kế ;; thước kẹp ;; cân điện tử
> Tấm chắn che tia hồng ngoại làm đồng hồ chạy.
? Tấm chắn rộng 10 mm qua cổng quang hết 0,025 s. Tốc độ của xe là
= 0,4 m/s ~~ .01/.025
- 0,25 m/s ;; 4 m/s ;; 2,5 m/s
> v = 0,010 : 0,025 = 0,4 m/s.
? Để xác định động lượng của xe cần đo trực tiếp các đại lượng nào?
= Khối lượng xe, bề rộng tấm chắn, thời gian chắn cổng
- Khối lượng xe và chiều dài băng đệm khí ;; Lực tác dụng và thời gian va chạm ;; Chỉ khối lượng xe
> p = m·d/t.
? Nên chọn tấm chắn có bề rộng nhỏ vì
= tốc độ trung bình qua cổng gần với tốc độ tức thời hơn
- tấm chắn nhẹ làm xe chạy nhanh hơn ;; cổng quang không đo được tấm rộng ;; động lượng của xe nhỏ đi
> Khoảng thời gian càng ngắn thì d/t càng gần tốc độ tức thời.
? Băng đệm khí phải nằm ngang để
= tổng các ngoại lực theo phương chuyển động gần bằng 0
- xe chuyển động nhanh hơn ;; khí thoát ra đều hơn ;; dễ đọc số trên đồng hồ
> Nếu nghiêng, trọng lực có thành phần dọc theo băng.
? Để tạo va chạm mềm, ở đầu hai xe thường gắn
= miếng dính (khóa dán)
- lò xo lá ;; nam châm đẩy nhau ;; tấm chắn sáng
> Hai xe dính vào nhau sau va chạm.
? Để tạo va chạm gần đàn hồi, ở đầu xe thường gắn
= lò xo (vòng đàn hồi)
- đất nặn ;; miếng dính ;; miếng bọt biển
> Lò xo trả lại gần hết động năng.
? Cần lặp lại mỗi phép đo nhiều lần để
= giảm sai số ngẫu nhiên
- loại bỏ sai số hệ thống ;; tăng khối lượng xe ;; tăng động lượng của hệ
> Lấy giá trị trung bình.
? Xe 0,3 kg qua cổng quang với tốc độ 0,5 m/s có động lượng
= 0,15 kg·m/s ~~ .3*.5
- 0,6 kg·m/s ;; 1,67 kg·m/s ;; 0,0375 kg·m/s
> 0,3 · 0,5.
? Khi xe 1 bật ngược lại và đi qua cổng quang lần hai, đồng hồ đo được thời gian t'. Vận tốc của xe 1 (chiều dương là chiều ban đầu) bằng
= −d/t'
- d/t' ;; 0 ;; d·t'
> Chuyển động ngược chiều dương.
? Kết quả: động lượng trước 0,210 kg·m/s, sau 0,204 kg·m/s. Nhận xét phù hợp là
= động lượng của hệ bảo toàn trong phạm vi sai số
- định luật bảo toàn động lượng sai ;; đã có lực kéo làm động lượng tăng ;; thí nghiệm không có giá trị
> Chênh lệch khoảng 3%, do ma sát và sai số đo. ~~ gan((.21-.204)/.21,.0286)
? Trước khi đo cần kiểm tra băng đệm khí bằng cách
= đặt nhẹ xe lên băng, xe đứng yên thì băng đã nằm ngang
- đẩy mạnh xe xem chạy bao lâu ;; cân lại xe ;; tắt bơm khí
> Nếu xe tự trôi, băng còn nghiêng.
? Khi sử dụng đồng hồ đo thời gian hiện số để đo bề rộng thời gian chắn sáng, nên chọn thang đo
= có độ chia nhỏ 0,001 s
- có độ chia 1 s ;; có độ chia 0,1 s ;; bất kì thang nào
> Thời gian chắn sáng chỉ cỡ vài chục mili giây.
?ds Xét cách bố trí thí nghiệm.
+ Hai cổng quang đặt ở hai bên vị trí va chạm. > Để đo tốc độ trước và sau.
- Xe cần được đẩy liên tục khi đi qua cổng thứ nhất. > Phải thả tay trước khi xe tới cổng, để không có ngoại lực.
+ Cổng quang nên đặt gần vị trí va chạm. > Giảm ảnh hưởng ma sát.
- Không cần bật bơm khí khi đo. > Cần đệm khí để giảm ma sát.
?ds Xe 1 (0,25 kg) chạy 0,80 m/s đến dính vào xe 2 (0,25 kg) đứng yên; sau đó hai xe đi với tốc độ 0,39 m/s.
+ Động lượng trước va chạm là 0,200 kg·m/s. > 0,25 · 0,80. ~~ gan(.25*.8,.2)
+ Động lượng sau va chạm là 0,195 kg·m/s. > 0,50 · 0,39. ~~ gan(.5*.39,.195)
- Sai lệch tương đối là 25%. > 0,005 : 0,200 = 2,5%. ~~ gan(.005/.2,.25)
- Động năng của hệ được bảo toàn. > Giảm từ 0,080 J còn 0,038 J. ~~ gan(.5*.25*.64,.5*.5*.39**2)
?ds Xét các sai số.
+ Băng đệm khí bị nghiêng gây sai số hệ thống. > Kết quả lệch theo một chiều.
- Dùng một lần đo là đủ vì đồng hồ rất chính xác. > Vẫn có sai số ngẫu nhiên từ thao tác.
+ Đo bề rộng tấm chắn bằng thước kẹp chính xác hơn thước thẳng. > Độ chia nhỏ hơn.
- Động lượng sau luôn phải lớn hơn động lượng trước. > Do ma sát nên thường nhỏ hơn một chút.
?so Tấm chắn rộng 12 mm qua cổng hết 0,030 s, xe khối lượng 0,5 kg. Tính động lượng của xe. | .5*.012/.03 | kg·m/s
> v = 0,4 m/s; p = 0,5 · 0,4 = 0,2 kg·m/s.
?so Xe chạy với tốc độ 0,25 m/s, tấm chắn rộng 10 mm. Thời gian chắn cổng là bao nhiêu mili giây? | 10/.25 | ms
> t = 0,010 : 0,25 = 0,04 s = 40 ms.
?tl Trình bày cách xác định tốc độ tức thời của xe bằng cổng quang điện.
> Gắn lên xe tấm chắn có bề rộng d đã biết. Khi tấm chắn đi vào tia hồng ngoại, đồng hồ bắt đầu chạy, khi ra khỏi tia thì dừng, cho thời gian t. Vì d nhỏ nên tốc độ tức thời của xe tại cổng v ≈ d/t.
?tl Vì sao trong thí nghiệm này có thể coi hệ hai xe là hệ kín?
> Trọng lực của xe cân bằng với lực nâng của đệm khí; băng nằm ngang nên theo phương chuyển động chỉ còn ma sát và lực cản rất nhỏ. Lực tương tác khi va chạm lớn hơn nhiều so với các lực cản và thời gian va chạm rất ngắn.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Bảng số liệu va chạm mềm (m₁ = m₂ = 0,30 kg, tấm chắn 10 mm, số liệu minh họa). Tốc độ xe 1 trước va chạm ở lần 2 là
{{bang("Lần đo|t trước (s)|t sau (s);;1|0,020|0,041;;2|0,025|0,051;;3|0,016|0,033")}}
= 0,400 m/s ~~ .01/.025
- 0,250 m/s ;; 0,196 m/s ;; 0,500 m/s
> 0,010 : 0,025.
? Với bảng số liệu sau (m₁ = m₂ = 0,30 kg, tấm chắn 10 mm, hai xe dính nhau sau va chạm), động lượng của hệ sau va chạm ở lần 1 là
{{bang("Lần đo|t trước (s)|t sau (s);;1|0,020|0,041;;2|0,025|0,051")}}
= 0,146 kg·m/s ~~ .6*.01/.041
- 0,073 kg·m/s ;; 0,150 kg·m/s ;; 0,244 kg·m/s
> v = 0,244 m/s; p = 0,60 · 0,244.
? Sai số tỉ đối của d là 1%, của t là 2%, của m là 0,5%. Sai số tỉ đối của p = m·d/t là
= 3,5% ~~ 1+2+.5
- 2% ;; 1% ;; 0,5%
> Cộng các sai số tỉ đối.
? Trong va chạm mềm, xe 1 đi qua cổng 1 hết 0,020 s, hai xe dính nhau đi qua cổng 2 hết 0,060 s (cùng tấm chắn trên xe 1). Tỉ số m₂ : m₁ gần bằng
= 2 ~~ 3-1
- 3 ;; 1 ;; 0,5
> Tốc độ giảm 3 lần nên m₁ + m₂ = 3m₁.
? Xe 1 (0,2 kg, 0,6 m/s) va chạm đàn hồi với xe 2 (0,4 kg, đứng yên). Sau va chạm xe 1 bật lại 0,2 m/s, xe 2 đi 0,4 m/s. Tổng động lượng sau là
= 0,12 kg·m/s ~~ -.2*.2+.4*.4
- 0,20 kg·m/s ;; 0,16 kg·m/s ;; 0,04 kg·m/s
> −0,04 + 0,16 = 0,12, bằng trước va chạm.
? Nếu quên đổi 10 mm ra mét mà dùng 10 để tính v = d/t thì động lượng tính được
= lớn hơn giá trị đúng 1 000 lần
- nhỏ hơn giá trị đúng 1 000 lần ;; vẫn đúng ;; lớn hơn giá trị đúng 10 lần
> 10 mm = 0,010 m.
? Động lượng trước đo được $0,200 \pm 0,006$ kg·m/s, sau $0,196 \pm 0,006$ kg·m/s. Kết luận phù hợp là
= hai giá trị trùng nhau trong phạm vi sai số
- hai giá trị khác nhau rõ rệt ;; phép đo sau sai hoàn toàn ;; động lượng giảm 20%
> Hai khoảng giá trị 0,194–0,206 và 0,190–0,202 giao nhau.
? Nếu băng đệm khí hơi dốc xuống theo chiều chuyển động thì động lượng đo được sau va chạm thường
= lớn hơn so với khi băng nằm ngang
- nhỏ hơn so với khi băng nằm ngang ;; không thay đổi ;; bằng 0
> Thành phần trọng lực dọc băng làm xe nhanh dần.
? Phương pháp nào có thể thay cổng quang để đo tốc độ xe?
= Quay video rồi phân tích từng khung hình
- Dùng lực kế móc vào xe ;; Dùng nhiệt kế ;; Cân lại xe sau va chạm
> Biết vị trí xe theo thời gian thì tính được tốc độ.
? Xe 1 có m₁ = 0,5 kg chạy 0,40 m/s; xe 2 có m₂ = 0,3 kg chạy ngược chiều 0,20 m/s. Tổng động lượng trước va chạm là
= 0,14 kg·m/s ~~ .2-.06
- 0,26 kg·m/s ;; 0,20 kg·m/s ;; 0,48 kg·m/s
> 0,20 − 0,06.
?ds Ba lần đo động lượng trước và sau (kg·m/s, số liệu minh họa) được ghi trong bảng.
{{bang("Lần|p trước|p sau;;1|0,200|0,196;;2|0,240|0,234;;3|0,150|0,147")}}
+ Ở cả ba lần, động lượng sau nhỏ hơn trước một chút. > Do ma sát.
+ Sai lệch tương đối lần 1 là 2%. > 0,004 : 0,200. ~~ gan(.004/.2,.02)
- Sai lệch tương đối lần 2 lớn hơn 5%. > 0,006 : 0,240 = 2,5%. ~~ .006/.24>.05
+ Kết quả phù hợp với định luật bảo toàn động lượng. > Sai lệch chỉ 2–2,5%.
?ds Một nhóm dùng video 50 khung hình mỗi giây để đo tốc độ xe.
+ Khoảng thời gian giữa hai khung hình liên tiếp là 0,02 s. > 1 : 50. ~~ gan(1/50,.02)
+ Xe đi 6 cm trong 10 khoảng thì tốc độ là 0,3 m/s. > 0,06 : 0,2. ~~ gan(.06/.2,.3)
- Không cần đặt thước trong khung hình. > Cần thước để quy đổi kích thước thật.
+ Máy quay nên đặt cố định, vuông góc với đường đi. > Tránh sai lệch do góc nhìn.
?so Xe 0,40 kg đi qua cổng 1 với tấm chắn 10 mm hết 0,016 s. Tính động lượng. | .4*.01/.016 | kg·m/s
> v = 0,625 m/s; p = 0,4 · 0,625 = 0,25 kg·m/s.
?so Xe 1 (0,25 kg) chạy 0,6 m/s dính vào xe 2 (0,35 kg) đứng yên. Theo lí thuyết, tốc độ chung là bao nhiêu? | .15/.6 | m/s
> v = 0,15 : 0,60 = 0,25 m/s.
?so Động lượng trước 0,250 kg·m/s, sau 0,240 kg·m/s. Tính độ sai lệch tương đối theo %. | .01/.25*100 | %
> 0,010 : 0,250 = 4%.
?so Ba lần đo thời gian chắn cổng: 0,020 s; 0,021 s; 0,022 s. Tính giá trị trung bình theo ms. | 21 | ms
> (20 + 21 + 22) : 3 = 21 ms.
?tl Xe 1 có m₁ = 0,20 kg, xe 2 có m₂ = 0,40 kg đứng yên, tấm chắn mỗi xe 10 mm. Xe 1 chắn cổng 1 hết 0,020 s, sau va chạm bật lại chắn cổng 1 hết 0,062 s; xe 2 chắn cổng 2 hết 0,031 s. Tính tổng động lượng trước, sau và nhận xét.
> Trước: v₁ = 0,500 m/s, p = 0,100 kg·m/s.<br>Sau: v₁' = −0,161 m/s, p₁' = −0,032; v₂' = 0,323 m/s, p₂' = 0,129; tổng 0,097 kg·m/s.<br>Sai lệch khoảng 3%, động lượng của hệ bảo toàn trong phạm vi sai số. ~~ gan(-.2*.01/.062+.4*.01/.031,.0968)
?tl Kiểm tra va chạm ở câu trên (m₁ = 0,20 kg, v₁ = 0,500 m/s, v₁' = −0,161 m/s; m₂ = 0,40 kg, v₂' = 0,323 m/s) có gần đàn hồi không.
> Động năng trước: ½ · 0,20 · 0,500² = 0,0250 J.<br>Sau: ½ · 0,20 · 0,161² + ½ · 0,40 · 0,323² ≈ 0,0026 + 0,0209 = 0,0235 J.<br>Giảm khoảng 6%, có thể coi là gần đàn hồi. ~~ gan(.1*.161**2+.2*.323**2,.0235)
# nc | Bài tập vận dụng | Nâng cao | 30
? Bề rộng tấm chắn $10,0 \pm 0,1$ mm, thời gian $20 \pm 1$ ms. Tốc độ của xe được viết đúng là
= $0,50 \pm 0,03$ m/s ~~ .5
- $0,5 \pm 0,001$ m/s ;; $0,50 \pm 0,3$ m/s ;; $2,0 \pm 0,1$ m/s
> Sai số tỉ đối 1% + 5% = 6%; 0,5 · 6% = 0,03.
? Muốn giảm sai số tỉ đối của phép đo thời gian (độ chính xác của đồng hồ không đổi) thì
= tăng bề rộng tấm chắn một cách hợp lí
- giảm khối lượng xe ;; tăng tốc độ xe ;; giảm bề rộng tấm chắn
> t lớn hơn thì Δt/t nhỏ hơn, nhưng tấm chắn không quá rộng để d/t vẫn gần tốc độ tức thời.
? Do ma sát, động lượng xe giảm đều 0,005 kg·m/s mỗi 10 cm đường đi. Hai cổng cách nhau 30 cm thì động lượng của hệ đo được giảm khoảng
= 0,015 kg·m/s ~~ .005*3
- 0,005 kg·m/s ;; 0,15 kg·m/s ;; 0,0017 kg·m/s
> Đặt hai cổng gần nhau hơn để giảm ảnh hưởng này.
? Trong va chạm đàn hồi xe 1 (m) vào xe 2 (m) đứng yên, sau va chạm cổng đo thấy cả hai xe vẫn đi tới, xe 1 đi 0,05 m/s, xe 2 đi 0,45 m/s, ban đầu xe 1 đi 0,50 m/s. Kết luận là
= động lượng bảo toàn, một phần nhỏ động năng đã hao hụt
- động lượng không bảo toàn ;; cả động lượng và động năng tăng ;; va chạm là hoàn toàn mềm
> 0,05 + 0,45 = 0,50; động năng còn (0,05² + 0,45²)/0,5² = 82%. ~~ gan((.05**2+.45**2)/.25,.82)
?ds Một nhóm đo va chạm mềm với m₁ = 0,30 kg, m₂ = 0,20 kg, xe 2 đứng yên; v₁ = 0,50 m/s và v sau = 0,20 m/s.
+ Động lượng trước là 0,15 kg·m/s. > 0,30 · 0,50. ~~ gan(.3*.5,.15)
+ Động lượng sau là 0,10 kg·m/s. > 0,50 · 0,20. ~~ gan(.5*.2,.1)
+ Sai lệch hơn 30%, cần kiểm tra lại thí nghiệm. > 0,05 : 0,15 ≈ 33%. ~~ .05/.15>.3
- Sai lệch này chứng tỏ định luật bảo toàn động lượng không đúng. > Có thể do băng nghiêng, ma sát lớn hoặc đo sai.
?so Theo lí thuyết, trong va chạm mềm m₁ = 0,30 kg (0,50 m/s) và m₂ = 0,20 kg (đứng yên), tấm chắn 12 mm sẽ chắn cổng 2 trong bao nhiêu ms? | 12/.3 | ms
> v = 0,15 : 0,50 = 0,30 m/s; t = 0,012 : 0,30 = 0,040 s = 40 ms.
?so Xe 1 m₁ = 0,2 kg đi 0,45 m/s va chạm, bật lại 0,15 m/s; xe 2 (đứng yên lúc đầu) đi 0,30 m/s. Tính khối lượng xe 2 theo định luật bảo toàn động lượng. | .2*.6/.3 | kg
> 0,09 = −0,03 + 0,30m₂ nên m₂ = 0,4 kg.
?tl Viết dàn ý báo cáo thực hành cho thí nghiệm này (các mục chính và nội dung mỗi mục).
> 1. Mục đích. 2. Cơ sở lí thuyết: p = mv, định luật bảo toàn động lượng, cách đo v = d/t. 3. Dụng cụ. 4. Các bước tiến hành. 5. Bảng số liệu: m₁, m₂, d, thời gian các lần đo. 6. Xử lí: tính v, p trước và sau, sai số. 7. Nhận xét, kết luận. 8. Nguyên nhân sai số và đề xuất cải tiến.
?tl Có bạn nói: "Muốn động lượng trước và sau khớp nhau hơn thì cứ bỏ các lần đo lệch nhiều." Em nhận xét thế nào?
> Không được tự ý bỏ số liệu chỉ vì không đúng mong muốn. Cần tìm nguyên nhân (đẩy tay, xe chạm thành, chỉnh băng chưa ngang); nếu xác định được lỗi thao tác thì ghi chú và đo lại. Nếu không có lỗi, phải giữ số liệu và phản ánh vào sai số. Trung thực với số liệu là yêu cầu cơ bản của thực nghiệm.
""")
