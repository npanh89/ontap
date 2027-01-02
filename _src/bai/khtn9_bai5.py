from k9 import bai
B = bai(5, "Khúc xạ ánh sáng", "🥢", """
💧 | Hiện tượng | Ánh sáng gãy khúc ở mặt phân cách
📐 | Định luật | sin i / sin r không đổi
🔢 | Chiết suất | So sánh tốc độ ánh sáng trong các môi trường
🐟 | Vận dụng | Nhìn đáy bể, cá dưới nước
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Các khái niệm
Tia sáng truyền từ không khí vào nước.{{khuc_xa(50,35,px=True)}}
% Tia tới | Tia khúc xạ | Góc tới | Góc khúc xạ | Pháp tuyến
* SI :: Tia tới
* IR :: Tia khúc xạ
* Góc i giữa SI và IN :: Góc tới
* Góc r giữa IR và IN' :: Góc khúc xạ
* NN' :: Pháp tuyến
! khúc xạ ánh sáng là hiện tượng tia sáng bị gãy khúc (lệch khỏi phương truyền) tại mặt phân cách khi truyền từ môi trường này sang môi trường khác.
@ Hoạt động 2. Định luật khúc xạ ánh sáng
: a) Tia khúc xạ nằm trong [[mặt phẳng tới|mặt phân cách|mặt phẳng vuông góc mặt phẳng tới]] và ở [[bên kia|cùng bên]] pháp tuyến so với tia tới.
: b) Với hai môi trường trong suốt nhất định, tỉ số giữa [[sin góc tới và sin góc khúc xạ|góc tới và góc khúc xạ|cos góc tới và cos góc khúc xạ]] là một hằng số.
: c) Góc tới tăng thì góc khúc xạ [[tăng|giảm|không đổi]]. Góc tới bằng 0° thì tia sáng [[truyền thẳng|gãy khúc|phản xạ toàn bộ]].
@ Hoạt động 3. Chiết suất
: a) Chiết suất của môi trường: $n = \dfrac{c}{v}$, c là tốc độ ánh sáng trong [[chân không|nước|thủy tinh]], v là tốc độ ánh sáng trong [[môi trường đó|không khí|chân không]].
: b) Chiết suất tỉ đối của môi trường 2 đối với môi trường 1: $n_{21} = \dfrac{n_2}{n_1} = \dfrac{\sin i}{\sin r}$. Nếu $n_2 > n_1$ thì góc r [[nhỏ hơn|lớn hơn|bằng]] góc i.
: c) Chiết suất của không khí gần bằng [[1|1,33|1,5]].
! nước n ≈ 1,33; thủy tinh n ≈ 1,5; kim cương n ≈ 2,42. Chiết suất càng lớn, ánh sáng truyền càng chậm.
@ Hoạt động 4. So sánh góc i và góc r
% r < i | r > i | r = i = 0°
* Không khí vào nước, i = 40° :: r < i
* Nước ra không khí, i = 30° :: r > i
* Không khí vào thủy tinh, i = 60° :: r < i
* Tia tới vuông góc với mặt nước :: r = i = 0°
@@ II. Luyện tập
@ Bài 1. Tính toán
: a) Ánh sáng từ không khí vào thủy tinh (n = 1,5) với i = 30°: sin r = sin 30° : 1,5 ≈ [[0,333|0,75|0,5]], r ≈ [[19,5°|48,6°|30°]].
: b) Tốc độ ánh sáng trong thủy tinh đó là [[2·10⁸ m/s|3·10⁸ m/s|4,5·10⁸ m/s]].
@ Bài 2. Giải thích hiện tượng
: a) Cắm đũa nghiêng vào cốc nước, đũa trông như [[bị gãy ở mặt nước|bị dài ra vô hạn|biến mất]] vì ánh sáng từ phần đũa dưới nước bị [[khúc xạ|phản xạ|hấp thụ]] khi ra không khí.
: b) Nhìn xuống bể, ta thấy đáy bể [[nông hơn|sâu hơn|đúng như]] thực tế.
@w Bài 3. Vẽ và mô tả
Mô tả đường truyền của tia sáng đi từ nước ra không khí với góc tới 30° (n = 1,33), tính góc khúc xạ.
> Tại mặt nước tia sáng gãy khúc, lệch ra xa pháp tuyến. $\sin r = 1{,}33 \cdot \sin 30° = 0{,}665$, r ≈ 41,7°.
@@ III. Vận dụng
@w Bài 4. Người bắt cá
Vì sao người dùng xiên bắt cá phải nhắm thấp hơn vị trí nhìn thấy con cá?
> Ánh sáng từ cá truyền từ nước ra không khí bị khúc xạ lệch xa pháp tuyến. Mắt nhìn theo đường kéo dài của tia khúc xạ nên thấy ảnh của cá ở nông hơn vị trí thật. Vì vậy phải nhắm thấp hơn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Hiện tượng khúc xạ ánh sáng là hiện tượng tia sáng
= bị lệch phương tại mặt phân cách khi truyền giữa hai môi trường
- bị hắt trở lại môi trường cũ
- truyền thẳng qua mọi môi trường
- bị môi trường hấp thụ hoàn toàn
> Khi góc tới khác 0°, tia sáng gãy khúc tại mặt phân cách.
? Góc khúc xạ là góc hợp bởi
= tia khúc xạ và pháp tuyến tại điểm tới
- tia khúc xạ và mặt phân cách
- tia tới và tia khúc xạ
- tia khúc xạ và tia phản xạ
> Mọi góc đều đo so với pháp tuyến.
? Tia sáng truyền từ không khí vào nước thì
= góc khúc xạ nhỏ hơn góc tới
- góc khúc xạ lớn hơn góc tới
- góc khúc xạ bằng góc tới
- góc khúc xạ luôn bằng 0°
> Nước có chiết suất lớn hơn không khí.
? Tia sáng truyền từ nước ra không khí (có tia khúc xạ) thì
= góc khúc xạ lớn hơn góc tới
- góc khúc xạ nhỏ hơn góc tới
- tia sáng luôn truyền thẳng
- góc khúc xạ bằng góc tới
> Không khí có chiết suất nhỏ hơn.
? Theo định luật khúc xạ, đại lượng nào không đổi khi góc tới thay đổi?
= $\dfrac{\sin i}{\sin r}$
- $\dfrac{i}{r}$
- $i - r$
- $\sin i \cdot \sin r$
> Với hai môi trường trong suốt nhất định.
? Chiết suất của môi trường được tính bằng
= $n = \dfrac{c}{v}$
- $n = \dfrac{v}{c}$
- $n = c \cdot v$
- $n = c - v$
> c ≈ 3·10⁸ m/s là tốc độ ánh sáng trong chân không.
? Chiết suất của mọi môi trường trong suốt thông thường
= lớn hơn hoặc bằng 1
- nhỏ hơn 1
- bằng 0
- là số âm
> Vì v không lớn hơn c.
? Trong hình, góc khúc xạ là góc{{khuc_xa(35,49,"Nước","Không khí",dam="tren")}}
= r
- i
- SIR
- góc giữa IR và mặt nước
> Góc giữa tia khúc xạ IR và pháp tuyến IN'.
? Tia tới vuông góc với mặt phân cách thì tia sáng
= truyền thẳng
- bị gãy khúc mạnh nhất
- phản xạ toàn phần
- đi dọc mặt phân cách
> i = 0° nên r = 0°.
? Tia khúc xạ nằm trong mặt phẳng chứa
= tia tới và pháp tuyến
- mặt phân cách
- tia tới và mặt phân cách
- hai tia bất kì
> Đó là mặt phẳng tới.
? Môi trường nào ánh sáng truyền chậm nhất?
= Kim cương (n = 2,42)
- Thủy tinh (n = 1,5)
- Nước (n = 1,33)
- Không khí (n ≈ 1)
> v = c : n, n lớn nhất thì v nhỏ nhất.
? Khi nhìn thấy viên sỏi dưới đáy bể nước, ta nhìn thấy
= ảnh của viên sỏi, ở vị trí nông hơn
- chính viên sỏi ở đúng vị trí
- ảnh của viên sỏi, ở vị trí sâu hơn
- ảnh của viên sỏi trên mặt nước do phản xạ
> Do khúc xạ ở mặt nước.
? Hiện tượng nào liên quan đến khúc xạ ánh sáng?
= Chiếc thìa trong cốc nước trông như bị gãy
- Nhìn thấy mình trong gương phẳng
- Bóng cây trên mặt đất
- Nhật thực
> Các hiện tượng còn lại do phản xạ hoặc truyền thẳng.
? Khi góc tới tăng dần thì góc khúc xạ
= tăng dần
- giảm dần
- không đổi
- tăng rồi giảm
> sin r tỉ lệ thuận với sin i.
? Chiết suất tỉ đối của nước đối với không khí khoảng 1,33. Điều này nghĩa là ánh sáng trong nước truyền
= chậm hơn trong không khí 1,33 lần
- nhanh hơn trong không khí 1,33 lần
- bằng trong không khí
- chậm hơn 133 lần
> n = v₁ : v₂.
?ds Xét tia sáng từ không khí đến mặt nước với góc tới 45°.
+ Một phần ánh sáng bị phản xạ, một phần khúc xạ. > Cả hai hiện tượng xảy ra đồng thời.
+ Góc phản xạ bằng 45°. > Định luật phản xạ.
- Góc khúc xạ bằng 45°. > Nhỏ hơn 45°.
- Tia khúc xạ nằm cùng bên pháp tuyến với tia tới. > Nằm ở bên kia pháp tuyến.
?ds Xét chiết suất.
+ Chiết suất cho biết ánh sáng truyền trong môi trường chậm hơn trong chân không bao nhiêu lần. > n = c : v.
- Chiết suất có đơn vị m/s. > Không có đơn vị.
+ Môi trường có chiết suất lớn hơn được gọi là chiết quang hơn. > So sánh giữa hai môi trường.
- Chiết suất của chân không bằng 0. > Bằng 1.
?ds Bạn An đo góc khi chiếu tia sáng từ không khí vào thủy tinh.{{bang("i | 0° | 20° | 40° | 60°;;r | 0° | 13° | 25° | 35°")}}
+ Góc khúc xạ tăng khi góc tới tăng. > Theo bảng.
- Tỉ số i : r luôn bằng nhau. > 20/13 ≈ 1,54; 60/35 ≈ 1,71.
+ Tỉ số sin i : sin r gần như không đổi, khoảng 1,5. > sin 40° : sin 25° ≈ 1,52; sin 60° : sin 35° ≈ 1,51.
+ Thủy tinh có chiết suất khoảng 1,5. > Bằng tỉ số trên.
?tl Phát biểu định luật khúc xạ ánh sáng và viết biểu thức.
> Tia khúc xạ nằm trong mặt phẳng tới và ở phía bên kia pháp tuyến so với tia tới. Với hai môi trường trong suốt nhất định, tỉ số giữa sin góc tới và sin góc khúc xạ là hằng số: $\dfrac{\sin i}{\sin r} = n_{21} = \dfrac{n_2}{n_1}$.
?tl So sánh hiện tượng phản xạ và khúc xạ ánh sáng.
> Giống: xảy ra tại mặt phân cách, tia sáng đổi hướng (khi i khác 0°), các tia nằm trong mặt phẳng tới.<br>Khác: phản xạ: tia sáng trở lại môi trường cũ, góc phản xạ bằng góc tới. Khúc xạ: tia sáng sang môi trường thứ hai, góc khúc xạ nói chung khác góc tới.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Ánh sáng từ không khí vào nước (n = 1,33) với i = 60°. Góc khúc xạ khoảng
= 40,6°
- 45°
- 60°
- 80°
> sin r = 0,866 : 1,33 = 0,651.
? Ánh sáng từ không khí vào một chất với i = 45°, r = 30°. Chiết suất của chất là
= 1,41
- 1,5
- 0,71
- 1,33
> sin 45° : sin 30° = 0,707 : 0,5 = 1,41.
? Tốc độ ánh sáng trong nước (n = 1,33) khoảng
= 2,26·10⁸ m/s
- 3,99·10⁸ m/s
- 3·10⁸ m/s
- 1,33·10⁸ m/s
> 3·10⁸ : 1,33.
? Tốc độ ánh sáng trong một chất lỏng là 2·10⁸ m/s. Chiết suất của chất lỏng là
= 1,5
- 0,67
- 2
- 6
> 3 : 2 = 1,5.
? Ánh sáng từ nước (n = 1,33) vào thủy tinh (n = 1,5) với góc tới khác 0°. Tia khúc xạ
= lệch lại gần pháp tuyến hơn
- lệch ra xa pháp tuyến hơn
- truyền thẳng không lệch
- không xuất hiện
> n₂ lớn hơn n₁ nên r nhỏ hơn i.
? Chiếu tia sáng từ thủy tinh (n = 1,5) ra không khí với i = 30°. Góc khúc xạ khoảng
= 48,6°
- 19,5°
- 30°
- 60°
> sin r = 1,5 · 0,5 = 0,75.
? Góc giữa tia tới và mặt nước là 30°. Góc tới bằng
= 60°
- 30°
- 90°
- 120°
> Góc tới tính với pháp tuyến: 90° − 30°.
? Chiết suất tỉ đối của thủy tinh (1,5) đối với nước (1,33) là
= 1,13
- 0,89
- 2,0
- 2,83
> 1,5 : 1,33 = 1,13.
? Tia sáng đi qua tấm kính hai mặt song song đặt trong không khí thì tia ló
= song song với tia tới
- vuông góc với tia tới
- trùng với pháp tuyến
- không ra khỏi tấm kính
> Hai lần khúc xạ bù nhau, tia bị dịch ngang một đoạn.
? Khi đo góc khúc xạ bằng bản bán trụ, người ta cho tia sáng tới đúng tâm của mặt phẳng để
= tia sáng ra khỏi mặt cong theo phương bán kính nên không bị lệch thêm
- tia sáng bị hấp thụ hết trong thủy tinh nên dễ quan sát
- góc khúc xạ luôn bằng góc tới dù thay đổi góc tới
- tia sáng bị tán sắc thành nhiều màu khác nhau
> Tia theo bán kính vuông góc với mặt cong.
? Vì sao ban đêm các ngôi sao nhìn lấp lánh?
= Ánh sáng khúc xạ qua các lớp không khí luôn thay đổi
- Ngôi sao thật sự tắt và sáng liên tục
- Do ánh trăng phản xạ lên các ngôi sao
- Mắt người nhấp nháy liên tục
> Chiết suất của không khí thay đổi theo nhiệt độ, mật độ.
? Chiết suất của nước là 1,33, của thủy tinh là 1,5. Chiết suất tỉ đối của thủy tinh đối với nước là
= 1,13
- 0,89
- 2,00
- 0,17
> Lấy chiết suất của môi trường chứa tia khúc xạ chia cho chiết suất của môi trường chứa tia tới: 1,5 : 1,33 ≈ 1,13.
?ds Chiếu tia sáng từ không khí vào khối nhựa trong suốt: i = 50°, r = 30°.
+ Chiết suất của nhựa khoảng 1,53. > 0,766 : 0,5.
+ Góc lệch giữa tia khúc xạ và phương tia tới là 20°. > 50° − 30°.
- Nếu i = 25° thì r = 15°. > sin r = 0,4226 : 1,532 = 0,276, r ≈ 16°.
- Tốc độ ánh sáng trong nhựa lớn hơn trong không khí. > Nhỏ hơn 1,53 lần.
?ds Một đồng xu nằm ở đáy bát, mắt đặt vừa khuất không thấy đồng xu. Đổ nước từ từ vào bát thì thấy đồng xu.
+ Ánh sáng từ đồng xu bị khúc xạ khi ra khỏi nước. > Lệch xa pháp tuyến, đi tới mắt.
- Đồng xu đã nổi lên. > Ta thấy ảnh của đồng xu.
+ Ảnh của đồng xu ở cao hơn đồng xu. > Nên không bị thành bát che.
- Thay nước bằng không khí cũng thấy đồng xu. > Khi chưa đổ nước, bát chứa không khí và không thấy.
?so Ánh sáng từ không khí vào chất lỏng có i = 30°, sin r = 0,4. Tính chiết suất của chất lỏng. | 1.25 | 
> 0,5 : 0,4 = 1,25.
?so Kim cương có chiết suất 2,4. Tốc độ ánh sáng trong kim cương bằng bao nhiêu nghìn km/s? (c = 300 nghìn km/s) | 125 | nghìn km/s
> 300 : 2,4 = 125.
?so Tia tới hợp với mặt nước góc 50°. Góc tới là bao nhiêu độ? | 40 | độ
> 90 − 50 = 40.
?so Ánh sáng truyền 9 m trong một chất có n = 1,5. Cùng thời gian đó ánh sáng đi được bao nhiêu mét trong chân không? | 13.5 | m
> 9 · 1,5 = 13,5.
?tl Chiếu tia sáng từ không khí vào thủy tinh có n = 1,6 với góc tới 53° (sin 53° ≈ 0,8). a) Tính góc khúc xạ. b) Tính góc hợp bởi tia phản xạ và tia khúc xạ.
> a) sin r = 0,8 : 1,6 = 0,5, r = 30°.<br>b) Góc phản xạ 53°. Góc giữa hai tia: 180° − 53° − 30° = 97°.
?tl Nêu các bước làm thí nghiệm xác định chiết suất của một khối nhựa bán trụ.
> Đặt bản bán trụ lên bảng chia độ sao cho tâm trùng tâm bảng. Chiếu tia sáng hẹp tới tâm mặt phẳng với i = 20°, 30°, 40°, 50°, đọc góc r tương ứng. Lập bảng, tính sin i, sin r, tỉ số. Chiết suất là giá trị trung bình của các tỉ số.
# nc | Bài tập vận dụng | Nâng cao | 35
? Chiếu tia sáng từ không khí vào chất có n = √3 với góc tới 60°. Góc khúc xạ là
= 30°
- 60°
- 45°
- 90°
> sin r = sin 60° : √3 = 0,5 nên r = 30°.
? Ánh sáng truyền từ môi trường 1 sang 2 với i = 60°, r = 45°; từ 2 sang 3 với góc tới 45°, góc khúc xạ 30° (các mặt song song). Sắp xếp chiết suất
= n₁ < n₂ < n₃
- n₁ > n₂ > n₃
- n₂ < n₁ < n₃
- n₁ < n₃ < n₂
> Góc càng nhỏ dần thì chiết suất càng lớn: n·sin không đổi.
? Chiếu tia sáng từ không khí vào thủy tinh và ghi bốn lần đo.{{bang("Lần | 1 | 2 | 3 | 4;;i | 20° | 40° | 60° | 80°;;r | 13° | 25° | 35° | 50°")}} Lần đo nào có khả năng đọc sai góc khúc xạ?
= Lần 4
- Lần 1
- Lần 2
- Lần 3
> sin i : sin r ở ba lần đầu đều khoảng 1,5; lần 4 chỉ được 0,985 : 0,766 ≈ 1,29. Giá trị đúng của r khoảng 41°.
? Chiếu tia sáng từ không khí với cùng góc tới 45° lần lượt vào nước (n = 1,33), thủy tinh (n = 1,5), kim cương (n = 2,42). Góc khúc xạ nhỏ nhất khi tia sáng đi vào
= kim cương
- thủy tinh
- nước
- cả ba chất, vì góc tới như nhau
> sin r = sin i : n, chiết suất càng lớn thì góc khúc xạ càng nhỏ.
?ds Tia sáng đi từ không khí qua tấm kính dày 6 cm (n = 1,5) với i = 60°.
+ Góc khúc xạ trong kính khoảng 35,3°. > sin r = 0,866 : 1,5 = 0,577.
+ Góc ló ra khỏi kính là 60°. > Hai mặt song song.
- Tia ló trùng với đường kéo dài của tia tới. > Song song nhưng bị dịch ngang.
+ Kính càng dày, độ dịch ngang càng lớn. > Độ dịch tỉ lệ với bề dày.
?so Người thợ lặn ở dưới nước nhìn Mặt Trời thấy tia sáng hợp với phương thẳng đứng góc 30°. Cho n = 4/3. Tính sin của góc mà tia Mặt Trời hợp với phương thẳng đứng trong không khí. (làm tròn 2 chữ số thập phân) | 0.67 | 
> sin i = 4/3 · sin 30° = 0,67.
?tl Một bể nước sâu 1,2 m. Tia sáng chiếu tới mặt nước với góc tới 53° (sin 53° ≈ 0,8), n = 4/3. Tính khoảng cách từ điểm sáng trên đáy bể đến chân đường vuông góc hạ từ điểm tới.
> sin r = 0,8 : (4/3) = 0,6, r ≈ 37°, tan r = 0,75.<br>Khoảng cách: 1,2 · 0,75 = 0,9 m.
?tl Trẻ em thường bị đuối nước do tưởng hồ nông. Hãy giải thích bằng khúc xạ ánh sáng và viết một câu cảnh báo cho biển báo ở bờ hồ.
> Ánh sáng từ đáy hồ khúc xạ khi ra không khí làm ta thấy đáy hồ được nâng lên, hồ trông nông hơn thực tế (chỉ còn khoảng 3/4 độ sâu). Ví dụ cảnh báo: "Nước sâu hơn mắt nhìn! Không tắm khi không có người lớn đi cùng."
""")
