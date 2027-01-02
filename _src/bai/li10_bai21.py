from ly10 import bai
B = bai(21, "Moment lực. Cân bằng của vật rắn", "🔧", """
🔧 | Moment lực | M = F·d, đặc trưng cho tác dụng làm quay
⚖️ | Quy tắc moment | Cân bằng quanh trục: tổng moment hai chiều bằng nhau
🔄 | Ngẫu lực | Hai lực song song, ngược chiều, bằng nhau
🪜 | Cân bằng của vật rắn | Hợp lực bằng 0 và tổng moment bằng 0
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Tác dụng làm quay của lực
: a) Dùng búa nhổ đinh, tay nên cầm ở [[đuôi cán búa|sát đầu búa]] vì khi đó [[cánh tay đòn lớn|cánh tay đòn nhỏ]], tác dụng làm quay [[mạnh hơn|yếu hơn]].
: b) Cánh tay đòn d là khoảng cách từ [[trục quay đến giá của lực|trục quay đến điểm đặt của lực|hai đầu của vật]].
! moment lực đối với trục quay đặc trưng cho tác dụng làm quay của lực, đo bằng tích của lực với cánh tay đòn: $M = F \cdot d$.
: c) Đơn vị của moment lực là [[N·m|N/m|J/s]].
: d) Lực có giá đi qua trục quay thì moment bằng [[0|F|d]], [[không làm vật quay|làm vật quay mạnh nhất]].
@ Hoạt động 2. Tính moment
Thước OA dài 50 cm quay quanh O, lực đặt ở A.
: a) Lực 6 N vuông góc với thước: M = [[3 N·m|12 N·m|300 N·m]]. ~~ 6*.5==3
: b) Lực 6 N hợp với thước góc 30°: d = 0,5 · sin 30° = [[0,25 m|0,43 m|0,5 m]], M = [[1,5 N·m|2,6 N·m|3 N·m]]. ~~ gan(6*.5*sd(30),1.5)
@ Hoạt động 3. Quy tắc moment lực
{{don(8,"1,-,44,P₁,d 7,-,28,P₂,x",3)}}
! muốn một vật có trục quay cố định ở trạng thái cân bằng thì tổng các moment lực có xu hướng làm vật quay theo chiều kim đồng hồ phải bằng tổng các moment lực có xu hướng làm vật quay ngược chiều kim đồng hồ.
: a) Trên hình, P₁ có xu hướng làm thanh quay [[ngược chiều kim đồng hồ|cùng chiều kim đồng hồ]], P₂ làm thanh quay [[cùng chiều kim đồng hồ|ngược chiều kim đồng hồ]].
: b) Hai cánh tay đòn lần lượt là 2 khoảng và 4 khoảng. Thanh cân bằng khi P₁ = [[2P₂|P₂|P₂/2]].
@ Hoạt động 4. Ngẫu lực
: a) Ngẫu lực là hệ hai lực [[song song, ngược chiều, cùng độ lớn, cùng đặt vào một vật|cùng giá, ngược chiều|song song, cùng chiều]].
: b) Ngẫu lực chỉ làm cho vật [[quay, không tịnh tiến|tịnh tiến, không quay|đứng yên]].
: c) Moment của ngẫu lực: M = F·d, với d là [[khoảng cách giữa hai giá của hai lực|chiều dài của vật|khoảng cách từ trục tới mặt đất]].
: d) Ví dụ ngẫu lực: [[hai tay xoay vô lăng|kéo vali|đẩy tủ]].
@ Hoạt động 5. Điều kiện cân bằng tổng quát của vật rắn
: Vật rắn cân bằng khi hợp lực tác dụng lên vật [[bằng 0|khác 0]] và tổng các moment lực đối với một trục quay bất kì [[bằng 0 (chọn một chiều quay làm chiều dương)|lớn nhất]].
@@ II. Luyện tập
@ Bài 1. Bập bênh
Chị nặng 300 N ngồi cách trục 1,2 m. Em nặng 200 N ngồi phía bên kia, bập bênh nằm ngang cân bằng (bỏ qua trọng lượng tấm ván hoặc trục ở giữa ván).
: a) Moment trọng lực của chị là [[360 N·m|250 N·m|300 N·m]]. ~~ 300*1.2==360
: b) Em ngồi cách trục [[1,8 m|0,8 m|1,2 m]]. ~~ gan(360/200,1.8)
@w Bài 2. Trình bày lời giải
Thanh AB đồng chất dài 2 m, nặng 40 N, đầu A gắn bản lề vào tường, đầu B treo vật 30 N. Thanh được giữ nằm ngang bởi dây thẳng đứng buộc ở điểm C cách A 1,6 m. Tính lực căng của dây.
> Trục quay tại A. Moment làm quay xuống: 40 · 1 + 30 · 2 = 100 N·m. Moment của dây: T · 1,6.<br>T = 100 : 1,6 = 62,5 N. ~~ (40+60)/1.6==62.5
@@ III. Vận dụng
@w Bài 3. Cờ lê dài
Vì sao thợ sửa xe hay nối thêm ống thép vào cán cờ lê khi vặn ốc quá chặt? Có điều gì cần lưu ý?
> Nối dài làm cánh tay đòn tăng, với cùng lực tay thì moment M = F·d tăng, dễ vặn hơn. Lưu ý: moment quá lớn có thể làm hỏng ren, gãy ốc hoặc trượt cờ lê gây tai nạn; khi siết ốc quan trọng phải dùng cờ lê đo moment.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Moment lực đối với một trục quay đặc trưng cho
= tác dụng làm quay của lực
- tác dụng nén của lực ;; tác dụng làm vật tịnh tiến ;; độ lớn của lực
> M = F·d.
? Cánh tay đòn của lực là
= khoảng cách từ trục quay đến giá của lực
- khoảng cách từ trục quay đến điểm đặt của lực ;; chiều dài của vật ;; độ lớn của lực
> Giá của lực là đường thẳng chứa vectơ lực.
? Đơn vị của moment lực là
= N·m
- N/m ;; N ;; kg·m/s
> Tích của lực và độ dài.
? Lực 20 N có cánh tay đòn 0,4 m. Moment lực là
= 8 N·m ~~ 20*.4
- 50 N·m ;; 20,4 N·m ;; 0,8 N·m
> 20 · 0,4.
? Lực <b>không</b> làm vật quay quanh trục khi
= giá của lực đi qua trục quay
- giá của lực vuông góc với vật ;; cánh tay đòn lớn ;; lực có độ lớn nhỏ
> d = 0 nên M = 0.
? Muốn tăng tác dụng làm quay của lực mà giữ nguyên độ lớn lực thì phải
= tăng cánh tay đòn
- giảm cánh tay đòn ;; cho lực đi qua trục quay ;; giảm khối lượng vật
> M = F·d.
? Vật có trục quay cố định cân bằng khi
= tổng moment làm quay cùng chiều kim đồng hồ bằng tổng moment làm quay ngược chiều kim đồng hồ
- các lực bằng nhau ;; các cánh tay đòn bằng nhau ;; chỉ có một lực tác dụng
> Quy tắc moment lực.
? Ngẫu lực là hệ hai lực
= song song, ngược chiều, cùng độ lớn, cùng tác dụng lên một vật
- song song, cùng chiều, cùng độ lớn ;; cùng giá, ngược chiều ;; đặt lên hai vật khác nhau
> Hai giá cách nhau một khoảng d.
? Ngẫu lực làm cho vật
= chỉ quay
- chỉ tịnh tiến ;; vừa quay vừa tịnh tiến ;; đứng yên
> Hợp lực bằng 0 nhưng moment khác 0.
? Hai lực của một ngẫu lực có độ lớn 10 N, khoảng cách giữa hai giá 30 cm. Moment của ngẫu lực là
= 3 N·m ~~ 10*.3
- 6 N·m ;; 300 N·m ;; 1,5 N·m
> M = F·d với d là khoảng cách hai giá.
? Trường hợp nào vật chịu tác dụng của ngẫu lực?
= Dùng hai ngón tay vặn vòi nước
- Dùng búa nhổ đinh ;; Kéo ngăn tủ ;; Xách xô nước
> Hai lực ngược chiều, không cùng giá.
? Tay nắm cửa được đặt xa bản lề để
= cánh tay đòn lớn, mở cửa nhẹ hơn
- cửa đẹp hơn ;; cánh tay đòn nhỏ ;; cửa không quay được
> Cùng moment thì lực nhỏ hơn.
? Điều kiện cân bằng tổng quát của vật rắn là
= hợp lực bằng 0 và tổng moment lực đối với trục bất kì bằng 0
- chỉ cần hợp lực bằng 0 ;; chỉ cần tổng moment bằng 0 ;; vật không chịu lực nào
> Ngẫu lực có hợp lực bằng 0 nhưng vẫn làm vật quay.
? Thước dài 40 cm quay quanh một đầu, lực 5 N đặt ở đầu kia, hợp với thước góc 30°. Moment lực là
= 1 N·m ~~ 5*.4*sd(30)
- 2 N·m ;; 1,73 N·m ;; 200 N·m
> d = 0,4 · sin 30° = 0,2 m.
? Hai bạn nặng 400 N và 320 N chơi bập bênh. Bạn 400 N ngồi cách trục 1,6 m. Để cân bằng bạn kia ngồi cách trục
= 2 m ~~ 640/320
- 1,28 m ;; 1,6 m ;; 2,4 m
> 400 · 1,6 : 320.
?ds Xét moment lực.
+ Cùng một lực, cánh tay đòn càng dài thì moment càng lớn. > Tỉ lệ thuận.
- Lực càng lớn thì luôn làm vật quay càng mạnh. > Nếu giá qua trục quay thì không làm quay.
+ Lực vuông góc cán cờ lê cho moment lớn nhất (cùng điểm đặt). > Cánh tay đòn lớn nhất.
- Moment lực có đơn vị là N/m. > N·m.
?ds Đòn bẩy nằm ngang cân bằng như hình, mỗi khoảng dài 10 cm, P₁ = 6 N, bỏ qua trọng lượng thanh.
{{don(8,"1,-,44,P₁,d 7,-,28,P₂,x",3)}}
+ Cánh tay đòn của P₁ là 20 cm. > 2 khoảng.
+ Moment của P₁ là 1,2 N·m. > 6 · 0,2. ~~ gan(6*.2,1.2)
+ P₂ = 3 N. > 1,2 : 0,4. ~~ gan(1.2/.4,3)
- Lực đỡ của điểm tựa là 3 N. > 6 + 3 = 9 N. ~~ 6+3==3
?ds Tài xế dùng hai tay xoay vô lăng đường kính 40 cm, mỗi tay một lực 15 N tiếp tuyến, ngược chiều.
+ Hai lực tạo thành ngẫu lực. > Song song, ngược chiều, bằng nhau.
+ Moment ngẫu lực là 6 N·m. > 15 · 0,4. ~~ 15*.4==6
- Nếu chỉ dùng một tay 15 N thì moment vẫn là 6 N·m. > Chỉ 15 · 0,2 = 3 N·m. ~~ 15*.2==6
- Vô lăng bị ngẫu lực đẩy tịnh tiến. > Ngẫu lực chỉ làm quay.
?so Lực 25 N vuông góc với cán cờ lê dài 24 cm, đặt ở đầu cán. Tính moment. | 6 | N·m
> 25 · 0,24 = 6 N·m.
?so Ngẫu lực có moment 4 N·m, khoảng cách hai giá 0,2 m. Tính độ lớn mỗi lực. | 20 | N
> 4 : 0,2 = 20 N.
?tl Phát biểu quy tắc moment lực và điều kiện cân bằng tổng quát của vật rắn.
> Vật có trục quay cố định cân bằng khi tổng moment lực làm vật quay cùng chiều kim đồng hồ bằng tổng moment làm vật quay ngược chiều kim đồng hồ. Vật rắn cân bằng khi hợp lực bằng 0 và tổng moment đối với trục quay bất kì bằng 0.
?tl Nêu ba ví dụ dùng cánh tay đòn lớn để giảm lực và một ví dụ về ngẫu lực.
> Cánh tay đòn lớn: búa nhổ đinh cán dài, cờ lê dài, tay nắm cửa xa bản lề. Ngẫu lực: xoay vô lăng bằng hai tay, vặn tuốc nơ vít, vặn nắp chai.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Dùng búa nhổ đinh: lực cản của gỗ lên đinh 900 N, cách trục quay 4 cm; tay tác dụng vuông góc cách trục 30 cm. Lực tay là
= 120 N ~~ 900*.04/.3
- 900 N ;; 36 N ;; 6 750 N
> 900 · 0,04 : 0,30.
? Thanh đồng chất dài 1,2 m nặng 20 N, một đầu gắn bản lề, giữ nằm ngang bằng lực thẳng đứng ở đầu kia. Lực đó là
= 10 N ~~ 20*.6/1.2
- 20 N ;; 40 N ;; 12 N
> Trọng lực đặt ở trung điểm.
? Gánh hàng: đòn gánh dài 1,5 m, hai đầu treo 200 N và 300 N, bỏ qua trọng lượng đòn. Vai đặt cách đầu treo 300 N
= 0,6 m ~~ 1.5*200/500
- 0,9 m ;; 0,75 m ;; 1 m
> 300x = 200(1,5 − x).
? Với đòn gánh ở câu trên, vai chịu lực
= 500 N ~~ 200+300
- 100 N ;; 300 N ;; 250 N
> Cân bằng theo phương thẳng đứng.
? Hai người khiêng vật 600 N bằng đòn dài 2 m, vật cách người thứ nhất 0,8 m. Người thứ nhất chịu lực
= 360 N ~~ 600*1.2/2
- 240 N ;; 300 N ;; 480 N
> 600 · 1,2 : 2; người kia chịu 240 N.
? Cánh cửa chịu lực đẩy 30 N vuông góc, cách bản lề 0,9 m. Để giữ cửa không quay, đặt tay cách bản lề 0,3 m phải đẩy lại lực
= 90 N ~~ 27/.3
- 30 N ;; 10 N ;; 60 N
> 30 · 0,9 : 0,3.
? Thước đồng chất 1 m, nặng 2 N, tựa tại vạch 40 cm. Để thước cân bằng nằm ngang, treo ở vạch 0 vật nặng
= 0,5 N ~~ 2*.1/.4
- 2 N ;; 8 N ;; 1 N
> Trọng tâm ở vạch 50 cm, cách điểm tựa 10 cm.
? Lực F = 10 N đặt ở đầu thanh dài 0,5 m, hợp với thanh góc 60°. Moment đối với đầu kia là
= 4,33 N·m ~~ 10*.5*sd(60)
- 2,5 N·m ;; 5 N·m ;; 8,66 N·m
> d = 0,5 · sin 60°.
? Người thợ dùng xà beng dài 1,5 m bẩy tảng đá, điểm tựa cách tảng đá 15 cm, tay đẩy ở đầu kia lực 200 N. Lực nâng tảng đá là
= 1 800 N ~~ 200*1.35/.15
- 2 000 N ;; 200 N ;; 30 N
> 200 · 1,35 : 0,15.
? Thanh có hai lực song song, ngược chiều, không bằng nhau tác dụng. Thanh (tự do)
= vừa tịnh tiến vừa có thể quay
- chỉ quay ;; đứng yên ;; chịu ngẫu lực
> Hợp lực khác 0.
?ds Thanh AB đồng chất dài 1 m, nặng 10 N, đặt trên hai giá đỡ ở A và B; treo vật 20 N cách A 0,25 m.
+ Tổng lực đỡ ở A và B là 30 N. > Cân bằng lực.
+ Lực đỡ ở B là 10 N. > (20 · 0,25 + 10 · 0,5) : 1. ~~ 20*.25+10*.5==10
+ Lực đỡ ở A là 20 N. > 30 − 10.
- Nếu dời vật 20 N về giữa thanh thì lực đỡ ở A tăng. > Khi đó mỗi giá đỡ 15 N.
?ds Cờ lê dài 25 cm, cần moment 30 N·m để siết ốc.
+ Cần lực vuông góc tối thiểu 120 N ở đầu cán. > 30 : 0,25. ~~ 30/.25==120
+ Nếu nối dài thành 50 cm thì chỉ cần 60 N. > 30 : 0,5. ~~ 30/.5==60
- Nếu lực hợp với cán góc 30° thì vẫn cần 120 N. > Cần 240 N. ~~ gan(30/(.25*sd(30)),120)
+ Cầm càng gần ốc càng phải dùng lực lớn. > d giảm.
?so Bập bênh cân bằng: bé trai 250 N cách trục 1,4 m, bé gái cách trục 1,75 m. Tính trọng lượng bé gái. | 200 | N
> 350 : 1,75 = 200 N.
?so Thanh đồng chất nặng 50 N dài 2 m gắn bản lề ở đầu A, treo thêm vật 20 N ở đầu B, giữ nằm ngang bằng lực thẳng đứng đặt tại B. Tính lực giữ. | 45 | N
> (50 · 1 + 20 · 2) : 2 = 45 N.
?so Một ngẫu lực gồm hai lực 12 N, giá cách nhau 25 cm. Tính moment. | 3 | N·m
> 12 · 0,25 = 3 N·m.
?so Xe cút kít chở 600 N (kể cả xe), trọng tâm cách trục bánh xe 0,5 m, tay cầm cách trục 1,5 m. Tính lực nâng ở tay cầm. | 200 | N
> 600 · 0,5 : 1,5 = 200 N.
?tl Thanh OA nặng 20 N, dài 1 m, đồng chất, bản lề ở O, nằm ngang nhờ dây buộc ở A hợp với thanh góc 30°. Đầu A treo vật 40 N. Tính lực căng của dây.
> Moment đối với O: T · 1 · sin 30° = 20 · 0,5 + 40 · 1 = 50 ⇒ T = 100 N. ~~ gan(50/sd(30),100)
?tl Thang tựa vào tường trơn, chân thang trên sàn nhám. Kể tên các lực tác dụng lên thang và viết hai điều kiện cân bằng (bằng lời hoặc công thức).
> Trọng lực P; lực đẩy N₁ của sàn hướng lên; lực ma sát nghỉ của sàn hướng về phía tường; lực đẩy N₂ của tường nằm ngang hướng ra.<br>Hợp lực bằng 0: N₁ = P; N₂ = F<sub>msn</sub>. Moment đối với chân thang: P · d<sub>P</sub> = N₂ · h với h là độ cao đầu thang, d<sub>P</sub> là khoảng cách từ chân thang đến giá của P.
# nc | Bài tập vận dụng | Nâng cao | 35
? Thang đồng chất nặng 200 N tựa tường trơn, hợp với sàn góc 60°. Lực ma sát nghỉ ở chân thang là
= 57,7 N ~~ 100/td(60)
- 100 N ;; 173 N ;; 115 N
> N₂ · L sin 60° = P · (L/2) cos 60°.
? Với thang trên, hệ số ma sát nghỉ tối thiểu giữa chân thang và sàn (coi lực ma sát nghỉ cực đại = μN) là
= 0,29 ~~ 1/(2*td(60))
- 0,58 ;; 0,5 ;; 1,73
> 57,7 : 200.
? Cẩu tháp: đối trọng 40 000 N cách trục 6 m. Vật nặng lớn nhất nâng được ở tầm 20 m (bỏ qua các moment khác) là
= 12 000 N ~~ 240000/20
- 133 000 N ;; 40 000 N ;; 8 000 N
> 40 000 · 6 : 20.
? Cẳng tay nằm ngang cầm vật 50 N cách khuỷu 35 cm; cẳng tay nặng 15 N, trọng tâm cách khuỷu 15 cm; bắp tay kéo thẳng đứng cách khuỷu 5 cm. Lực của bắp tay là
= 395 N ~~ (50*.35+15*.15)/.05
- 65 N ;; 350 N ;; 1 300 N
> (17,5 + 2,25) : 0,05.
?ds Thanh đồng chất 3 m nặng 60 N đặt trên hai giá đỡ: A ở đầu trái, B cách đầu trái 2 m.
+ Lực đỡ ở B là 45 N. > 60 · 1,5 : 2. ~~ 60*1.5/2==45
+ Lực đỡ ở A là 15 N. > 60 − 45.
+ Đặt vật ở đầu phải, thanh bắt đầu lật khi vật nặng 30 N. > 60 · 0,5 = P · 1. ~~ 60*.5==30
- Khi sắp lật, lực đỡ ở A lớn nhất. > Lực đỡ ở A bằng 0.
?so Đẩy khối hộp cao 1 m, đáy rộng 0,6 m, nặng 400 N bằng lực ngang ở mép trên. Tính lực nhỏ nhất để hộp bắt đầu lật quanh cạnh đáy (không trượt). | 120 | N
> F · 1 = 400 · 0,3 nên F = 120 N.
?so Thước đồng chất dài 1 m tựa ở vạch 30 cm, cân bằng khi treo vật 1,5 N ở vạch 10 cm. Tính trọng lượng thước. | 1.5 | N
> 1,5 · 0,2 = P · 0,2 nên P = 1,5 N.
?tl Vì sao khi xách một xô nước nặng bằng một tay, người ta nghiêng về phía ngược lại?
> Xô nước ở một bên tạo moment làm người đổ về phía đó. Nghiêng người về phía ngược lại làm trọng tâm của hệ người và xô nằm trên mặt chân đế (giữa hai bàn chân), các moment cân bằng nhau nên không ngã.
?tl Chế tạo cân đòn đơn giản từ thước 30 cm và các đồng xu cùng loại 5 g để cân một cục tẩy. Nêu cách làm, công thức và cách giảm sai số.
> Tựa thước đúng trọng tâm (vạch nơi thước tự cân bằng). Đặt cục tẩy cách điểm tựa d₁, dịch chồng đồng xu (tổng m₂) đến khi thước nằm ngang, đo d₂. m₁ = m₂ · d₂/d₁ (g rút gọn). Giảm sai số: chọn d₁, d₂ lớn, đổi bên tẩy và đồng xu, đo nhiều lần rồi lấy trung bình.
""")
