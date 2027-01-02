from ly10 import bai
B = bai(13, "Tổng hợp và phân tích lực. Cân bằng lực", "⚖️", """
➕ | Tổng hợp lực | Thay nhiều lực bằng một hợp lực
🔷 | Quy tắc hình bình hành | Hợp lực là đường chéo hình bình hành
⚖️ | Cân bằng lực | Hợp lực bằng 0
✂️ | Phân tích lực | Tách một lực thành hai lực thành phần vuông góc
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Hợp lực của hai lực cùng phương
: a) Tổng hợp lực là thay thế các lực tác dụng đồng thời vào một vật bằng [[một lực có tác dụng giống hệt các lực ấy|hai lực lớn hơn|một lực bất kì]].
: b) Hai lực cùng phương, cùng chiều 300 N và 200 N: hợp lực [[500 N|100 N|250 N]]; cùng phương, ngược chiều: hợp lực [[100 N|500 N|250 N]], hướng theo lực [[300 N|200 N]].
@ Hoạt động 2. Hai lực đồng quy: quy tắc hình bình hành
{{vec("0,90,F₁,d 60,70,F₂,x",hbh=True,x=70,y=150,goc="0,60,α")}}
: a) Vẽ hình bình hành có hai cạnh là hai lực thành phần, hợp lực là [[đường chéo kẻ từ điểm đồng quy|cạnh thứ ba|đường chéo còn lại]].
: b) Độ lớn: $F = \sqrt{F_1^2 + F_2^2 + 2F_1F_2\cos\alpha}$ với α là góc [[giữa hai lực thành phần|giữa hợp lực và F₁]].
: c) Hai lực vuông góc 3 N và 4 N có hợp lực [[5 N|7 N|1 N]]. ~~ hypot(3,4)==5
: d) Hợp lực luôn nằm trong khoảng từ [[hiệu hai độ lớn|0|độ lớn lực nhỏ hơn]] đến [[tổng hai độ lớn|tích hai độ lớn|độ lớn lực lớn hơn]].
@ Hoạt động 3. Các lực cân bằng
: a) Các lực cân bằng khi hợp lực của chúng bằng [[0|trọng lượng của vật]].
: b) Quyển sách nằm yên trên bàn: trọng lực và lực đẩy của bàn lên sách là hai lực [[cân bằng|cùng chiều|không cân bằng]], cùng độ lớn, [[ngược chiều|cùng chiều]].
: c) Khi hợp lực khác 0, vận tốc của vật [[thay đổi|không đổi]].
@ Hoạt động 4. Phân tích lực
! phân tích lực là thay một lực bằng hai lực thành phần có tác dụng giống hệt lực đó, thường chọn hai phương vuông góc.
Vật trọng lượng P nằm trên mặt phẳng nghiêng góc α: {{nghieng(30,"270,66,P,c 330,40,P₁,d 240,58,P₂,x")}}
: a) Thành phần P₁ song song mặt phẳng nghiêng có tác dụng [[kéo vật trượt xuống|ép vật vào mặt phẳng|nâng vật lên]], độ lớn P₁ = [[P·sinα|P·cosα|P·tanα]].
: b) Thành phần P₂ vuông góc mặt phẳng nghiêng có tác dụng [[ép vật vào mặt phẳng nghiêng|kéo vật trượt xuống]], độ lớn P₂ = [[P·cosα|P·sinα|P]].
@@ II. Luyện tập
@ Bài 1. Hai tàu kéo
Hai tàu kéo một tàu chở hàng, mỗi tàu kéo bằng lực 6 000 N, góc giữa hai dây cáp là 60°.
: a) Hợp lực có độ lớn khoảng [[10 392 N|12 000 N|6 000 N]]. ~~ gan(2*6000*cd(30),10392)
: b) Hợp lực hướng theo [[đường phân giác của góc giữa hai dây|phương của dây thứ nhất]].
@w Bài 2. Trình bày lời giải
Một vật nặng 20 N nằm yên trên mặt phẳng nghiêng nhẵn góc 30° nhờ một lò xo song song với mặt phẳng nghiêng giữ lại. Phân tích lực và tính lực kéo của lò xo.
> Các lực: trọng lực P, lực đẩy N của mặt phẳng nghiêng (vuông góc mặt), lực kéo F của lò xo.<br>P₁ = P sin 30° = 10 N; P₂ = P cos 30° ≈ 17,3 N.<br>Cân bằng: F = P₁ = 10 N, N = P₂ ≈ 17,3 N. ~~ gan(20*cd(30),17.32)
@@ III. Vận dụng
@w Bài 3. Phơi quần áo
Vì sao dây phơi dù căng đến mấy, khi treo áo lên vẫn võng xuống một chút?
> Áo cân bằng nên hợp lực của hai lực căng hai bên dây phải thẳng đứng hướng lên, bằng trọng lượng áo. Nếu dây thẳng ngang hoàn toàn thì hai lực căng cùng phương ngang, không có thành phần thẳng đứng nào để cân bằng với trọng lực. Dây phải võng để có thành phần đó; võng càng ít thì lực căng càng lớn, dây dễ đứt.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Tổng hợp lực là
= thay thế các lực tác dụng đồng thời bằng một lực có tác dụng giống hệt các lực ấy
- tách một lực thành nhiều lực ;; cộng độ lớn các lực trong mọi trường hợp ;; tìm lực lớn nhất
> Lực thay thế gọi là hợp lực.
? Hai lực cùng phương, cùng chiều, độ lớn 5 N và 7 N. Hợp lực có độ lớn
= 12 N ~~ 5+7
- 2 N ;; 8,6 N ;; 35 N
> F = F₁ + F₂.
? Hai lực cùng phương, ngược chiều, độ lớn 5 N và 7 N. Hợp lực có độ lớn
= 2 N ~~ 7-5
- 12 N ;; 6 N ;; 8,6 N
> Hướng theo lực 7 N.
? Hợp lực của hai lực đồng quy được xác định theo
= quy tắc hình bình hành
- quy tắc bàn tay trái ;; quy tắc đòn bẩy ;; phép cộng hai độ lớn
> Lực là đại lượng vectơ.
? Hai lực vuông góc 6 N và 8 N có hợp lực
= 10 N ~~ hypot(6,8)
- 14 N ;; 2 N ;; 48 N
> √(36 + 64).
? Hai lực 10 N hợp với nhau góc 120°. Hợp lực có độ lớn
= 10 N ~~ 2*10*cd(60)
- 20 N ;; 17,3 N ;; 0 N
> F = 2 · 10 · cos 60°.
? Hai lực 3 N và 8 N <b>không</b> thể có hợp lực bằng
= 12 N ~~ 12
- 5 N ;; 8 N ;; 11 N
> 5 N ≤ F ≤ 11 N.
? Các lực cân bằng là các lực
= có hợp lực bằng 0
- có độ lớn bằng nhau ;; cùng phương ;; tác dụng lên hai vật khác nhau
> Cùng tác dụng lên một vật.
? Đèn treo đứng yên dưới trần nhà. Hai lực cân bằng là
= trọng lực của đèn và lực kéo của dây lên đèn
- trọng lực của đèn và lực kéo của dây lên trần ;; lực kéo của dây lên đèn và lực của đèn lên dây ;; trọng lực của đèn và trọng lực của dây
> Cùng đặt lên đèn, cùng độ lớn, ngược chiều.
? Phân tích lực là
= thay một lực bằng hai lực thành phần có tác dụng giống hệt lực đó
- thay nhiều lực bằng một lực ;; đo độ lớn của lực ;; so sánh hai lực
> Ngược với tổng hợp lực.
? Lực F = 20 N hợp với phương ngang góc 30°. Thành phần nằm ngang có độ lớn
= 17,3 N ~~ 20*cd(30)
- 10 N ;; 20 N ;; 11,5 N
> F cos 30°.
? Lực F = 20 N hợp với phương ngang góc 30°. Thành phần thẳng đứng có độ lớn
= 10 N ~~ 20*sd(30)
- 17,3 N ;; 20 N ;; 40 N
> F sin 30°.
? Vật trọng lượng P nằm trên mặt phẳng nghiêng góc α. Thành phần của trọng lực kéo vật xuống dốc là
= $P\sin\alpha$
- $P\cos\alpha$ ;; $P\tan\alpha$ ;; $P$
> Song song với mặt phẳng nghiêng.
? Khi góc giữa hai lực (độ lớn không đổi) tăng từ 0° đến 180° thì hợp lực
= giảm dần
- tăng dần ;; không đổi ;; tăng rồi giảm
> cos α giảm dần.
? Hai đội kéo co kéo dây với lực 2 500 N và 2 500 N về hai phía, dây đứng yên. Hợp lực tác dụng lên dây theo phương ngang bằng
= 0 N ~~ 0
- 2 500 N ;; 5 000 N ;; 1 250 N
> Hai lực cân bằng.
?ds Hai lực đồng quy có độ lớn 9 N và 12 N.
+ Hợp lực lớn nhất là 21 N. > Khi cùng chiều.
+ Hợp lực nhỏ nhất là 3 N. > Khi ngược chiều.
+ Khi vuông góc, hợp lực là 15 N. > √(81 + 144). ~~ hypot(9,12)==15
- Hợp lực luôn lớn hơn mỗi lực thành phần. > Có thể nhỏ hơn, ví dụ 3 N.
?ds Vật chịu tác dụng của các lực cân bằng.
+ Hợp lực tác dụng lên vật bằng 0. > Theo định nghĩa.
+ Vật đang đứng yên sẽ tiếp tục đứng yên. > Vận tốc không thay đổi.
- Trên vật chỉ có thể có đúng hai lực. > Có thể có ba lực trở lên.
- Hai lực cân bằng đặt lên hai vật khác nhau. > Cùng đặt lên một vật.
?ds Vật nặng 50 N nằm trên mặt phẳng nghiêng 37° (sin 37° ≈ 0,6; cos 37° ≈ 0,8).
+ Thành phần song song mặt dốc khoảng 30 N. > 50 · 0,6.
+ Thành phần vuông góc mặt dốc khoảng 40 N. > 50 · 0,8.
- Tổng độ lớn hai thành phần bằng 50 N. > 30 + 40 ≠ 50; phải cộng vectơ. ~~ 30+40==50
+ Dốc càng nghiêng thì thành phần kéo vật xuống càng lớn. > sin α tăng.
?so Hai lực vuông góc có độ lớn 15 N và 20 N. Tính hợp lực. | 25 | N
> √(225 + 400) = 25 N.
?so Hai lực cùng phương ngược chiều 400 N và 260 N. Tính độ lớn hợp lực. | 140 | N
> 400 − 260 = 140 N.
?tl Nêu quy tắc hình bình hành và vẽ (mô tả) hợp lực của hai lực 3 N, 4 N vuông góc với tỉ lệ 1 cm ứng với 1 N.
> Từ điểm O vẽ hai vectơ dài 3 cm và 4 cm vuông góc nhau, dựng hình chữ nhật, đường chéo kẻ từ O là hợp lực. Đo được 5 cm, tức 5 N, hợp với lực 4 N góc khoảng 37°. ~~ gan(degrees(atan(3/4)),36.9)
?tl Phân biệt tổng hợp lực và phân tích lực. Khi phân tích lực cần chọn phương thế nào?
> Tổng hợp: thay nhiều lực bằng một lực tương đương. Phân tích: thay một lực bằng các lực thành phần tương đương. Phân tích theo các phương mà lực có tác dụng cụ thể (ví dụ dọc mặt dốc và vuông góc mặt dốc), thường là hai phương vuông góc.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Hai lực có độ lớn 7 N và 24 N, hợp lực 25 N. Góc giữa hai lực là
= 90° ~~ degrees(acos((625-49-576)/(2*7*24)))
- 0° ;; 60° ;; 120°
> 7² + 24² = 25².
? Hai lực cùng độ lớn F₀, hợp lực cũng bằng F₀. Góc giữa chúng là
= 120° ~~ degrees(acos(-.5))
- 60° ;; 90° ;; 45°
> 2F₀ cos(α/2) = F₀.
? Hai lực 10 N và 10 N hợp nhau góc 60°. Hợp lực có độ lớn
= 17,3 N ~~ 20*cd(30)
- 10 N ;; 20 N ;; 14,1 N
> 2 · 10 · cos 30°.
? Ba lực đồng quy 3 N, 4 N và 5 N cân bằng nhau. Nếu bỏ lực 5 N thì hợp lực của hai lực còn lại
= 5 N, ngược chiều với lực đã bỏ
- 7 N, cùng chiều lực đã bỏ ;; 1 N, ngược chiều lực đã bỏ ;; 5 N, cùng chiều lực đã bỏ
> Hợp hai lực phải cân bằng với lực thứ ba.
? Vật nặng 10 N được treo bằng hai dây đối xứng, mỗi dây hợp với phương thẳng đứng góc 60°. Lực kéo của mỗi dây là
= 10 N ~~ 10/(2*cd(60))
- 5 N ;; 20 N ;; 5,8 N
> 2T cos 60° = 10.
? Cũng vật nặng 10 N, nếu mỗi dây hợp với phương thẳng đứng góc 30° thì lực kéo của mỗi dây là
= 5,8 N ~~ 10/(2*cd(30))
- 10 N ;; 5 N ;; 8,7 N
> Hai dây càng gần phương thẳng đứng, lực càng nhỏ.
? Kéo xe bằng lực 200 N, dây kéo hợp với phương ngang góc 45°. Lực có ích để kéo xe đi tới là
= 141 N ~~ 200*cd(45)
- 200 N ;; 100 N ;; 283 N
> Thành phần nằm ngang.
? Vật được giữ yên trên mặt phẳng nghiêng nhẵn góc 30° bằng lực 15 N song song mặt phẳng nghiêng. Trọng lượng vật là
= 30 N ~~ 15/sd(30)
- 15 N ;; 17,3 N ;; 7,5 N
> P sin 30° = 15.
? Cho ba lực cùng độ lớn, cùng nằm trong một mặt phẳng, từng đôi hợp nhau góc 120°. Hợp lực bằng
= 0
- F ;; 2F ;; 3F
> Hai lực bất kì có hợp lực cân bằng với lực thứ ba.
? Trường hợp nào các lực tác dụng lên vật <b>không</b> cân bằng?
= Quả bóng đang rơi nhanh dần
- Quyển sách nằm yên trên bàn ;; Đèn treo đứng yên ;; Xe chạy thẳng đều
> Vận tốc thay đổi nên hợp lực khác 0.
?ds Hai người kéo một chiếc thuyền bằng hai lực F₁ = F₂ = 300 N, góc giữa hai dây 60°.
{{vec("30,80,F₁,d 330,80,F₂,x",hbh=True,x=70,y=100)}}
+ Hợp lực khoảng 520 N. > 600 · cos 30°. ~~ gan(600*cd(30),520)
+ Hợp lực nằm trên đường phân giác của góc giữa hai dây. > Hai lực bằng nhau.
- Nếu giảm góc giữa hai dây thì hợp lực giảm. > Hợp lực tăng.
+ Nếu góc là 120° thì hợp lực là 300 N. > 600 · cos 60°. ~~ gan(600*cd(60),300)
?ds Quả cầu nặng 20 N treo vào dây, được kéo lệch sang bên bởi lực ngang F và đứng yên khi dây hợp với phương thẳng đứng góc 30°.
+ Có ba lực tác dụng lên quả cầu. > Trọng lực, lực kéo của dây, lực F.
+ F khoảng 11,5 N. > 20 · tan 30°. ~~ gan(20*td(30),11.5)
- Lực kéo của dây bằng 20 N. > 20 : cos 30° ≈ 23,1 N. ~~ gan(20/cd(30),20)
+ Hợp lực của trọng lực và F ngược chiều với lực kéo của dây. > Ba lực cân bằng.
?so Hai lực 50 N và 80 N hợp nhau góc 60°. Tính hợp lực, làm tròn đến hàng đơn vị. | round(sqrt(2500+6400+4000)) | N
> √(2 500 + 6 400 + 4 000) ≈ 114 N.
?so Vật nặng 40 N trên mặt phẳng nghiêng 60°. Tính thành phần trọng lực ép vật vào mặt phẳng. | 20 | N
> 40 · cos 60° = 20 N.
?so Hai lực vuông góc, hợp lực 26 N, một lực 10 N. Tính lực còn lại. | 24 | N
> √(676 − 100) = 24 N.
?so Lực kéo 120 N có thành phần nằm ngang 60 N. Tính góc giữa lực kéo và phương ngang (độ). | 60 | °
> cos α = 0,5 nên α = 60°.
?tl Đèn nặng 30 N treo ở điểm O bằng hai dây: dây OA nằm ngang, dây OB hợp với phương thẳng đứng góc 45°. Tính lực kéo của mỗi dây.
> Phương thẳng đứng: T<sub>B</sub> cos 45° = 30 ⇒ T<sub>B</sub> ≈ 42,4 N. Phương ngang: T<sub>A</sub> = T<sub>B</sub> sin 45° = 30 N. ~~ gan(30/cd(45),42.43)
?tl Chiếc thang, cái cầu trượt, con dốc: vì sao dốc càng đứng thì đứng trên đó càng dễ trượt? Dùng phân tích lực để giải thích.
> Phân tích trọng lực: thành phần kéo xuống P sin α tăng khi α tăng, thành phần ép vào mặt dốc P cos α giảm nên mặt dốc giữ vật kém hơn. Vì vậy dốc càng đứng càng dễ trượt.
# nc | Bài tập vận dụng | Nâng cao | 30
? Ba lực đồng quy cùng mặt phẳng: F₁ = 5 N hướng đông, F₂ = 8 N hướng bắc, F₃ = 11 N hướng tây. Hợp lực có độ lớn
= 10 N ~~ hypot(6,8)
- 14 N ;; 24 N ;; 2 N
> Theo đông – tây: 6 N về phía tây; kết hợp 8 N về bắc.
? Dây phơi dài, áo nặng 4 N treo ở giữa, mỗi nửa dây hợp với phương ngang góc 5°. Lực kéo của mỗi nửa dây khoảng
= 22,9 N ~~ 4/(2*sd(5))
- 2 N ;; 4 N ;; 46 N
> 2T sin 5° = 4.
? Hai lực có độ lớn F và 2F, hợp lực vuông góc với lực F. Góc giữa hai lực là
= 120° ~~ degrees(acos(-.5))
- 60° ;; 90° ;; 150°
> Thành phần của lực 2F theo phương F bằng −F.
? Hai lực có độ lớn 6 N và 10 N, hợp lực 14 N. Góc giữa hai lực là
= 60° ~~ degrees(acos((196-36-100)/120))
- 90° ;; 120° ;; 30°
> cos α = (196 − 36 − 100) : 120.
?ds Người ta kéo đều chiếc thuyền vào bờ bằng hai dây, lực kéo 400 N và 300 N vuông góc nhau.
+ Hợp lực của hai lực kéo là 500 N. > Hai lực vuông góc. ~~ hypot(400,300)==500
+ Hợp lực lệch khỏi dây 400 N góc khoảng 37°. > tan = 3/4. ~~ gan(degrees(atan(.75)),36.9)
+ Thuyền chạy thẳng đều nên lực cản của nước là 500 N. > Hợp lực toàn phần bằng 0.
- Nếu chỉ dùng một dây thì phải kéo bằng lực 700 N. > Chỉ cần 500 N theo hướng hợp lực. ~~ hypot(400,300)==700
?so Hợp lực lớn nhất và nhỏ nhất của hai lực là 17 N và 7 N. Tính lực lớn hơn. | 12 | N
> (17 + 7) : 2 = 12 N.
?so Vật nặng 100 N nằm yên trên mặt phẳng nghiêng nhẵn 30° nhờ lực F nằm ngang. Tính F, làm tròn một chữ số thập phân. | round(100*td(30),1) | N
> F cos 30° = P sin 30° nên F = 100 · tan 30° ≈ 57,7 N.
?tl Xe bị sa lầy, tài xế buộc dây cáp căng từ xe tới gốc cây rồi kéo ngang ở giữa dây bằng lực 500 N, dây lệch 6° mỗi bên. Tính lực kéo lên xe và giải thích lợi ích.
> Ở điểm giữa dây: 2T sin 6° = 500 ⇒ T ≈ 2 392 N. Lực kéo lên xe lớn gấp gần 5 lần lực của người. Khi dây lệch nhiều hơn thì lợi về lực giảm nên phải căng lại dây. Chú ý đứng tránh xa dây vì dây có thể đứt bật ra. ~~ gan(500/(2*sd(6)),2392)
?tl Chứng minh: nếu ba lực đồng quy cân bằng thì hợp lực của hai lực bất kì có cùng độ lớn, ngược chiều với lực còn lại. Nêu một cách kiểm tra bằng ba lực kế.
> $\vec F_1 + \vec F_2 + \vec F_3 = \vec 0$ ⇒ $\vec F_1 + \vec F_2 = -\vec F_3$.<br>Móc ba lực kế vào một vòng nhỏ, kéo cho vòng đứng yên trên tờ giấy, vẽ ba vectơ theo tỉ lệ; dựng hình bình hành của hai lực và so sánh đường chéo với lực thứ ba.
""")
