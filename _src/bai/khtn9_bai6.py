from k9 import bai
B = bai(6, "Phản xạ toàn phần", "💎", """
🔦 | Hiện tượng | Toàn bộ ánh sáng phản xạ trở lại
📐 | Góc tới hạn | sin của góc bằng n₂/n₁
✅ | Điều kiện | n₁ lớn hơn n₂ và i lớn hơn hoặc bằng góc tới hạn
🌐 | Trong đời sống | Ảo ảnh trên đường nhựa, cáp quang, kim cương, nội soi
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Tăng dần góc tới
Chiếu tia sáng từ thủy tinh (n = 1,5) ra không khí, tăng dần góc tới i.
% Có cả tia khúc xạ và tia phản xạ | Tia khúc xạ đi sát mặt phân cách | Chỉ có tia phản xạ
* i = 20° :: Có cả tia khúc xạ và tia phản xạ
* i ≈ 41,8° :: Tia khúc xạ đi sát mặt phân cách
* i = 60° :: Chỉ có tia phản xạ
! khi i tăng, r tăng và luôn lớn hơn i; khi r đạt 90° thì góc tới gọi là góc tới hạn.
@ Hoạt động 2. Phản xạ toàn phần
Hình ảnh khi góc tới lớn hơn góc tới hạn.{{khuc_xa(60,None,"Thủy tinh","Không khí",px=True,dam="tren")}}
: a) Trong hình không còn tia [[khúc xạ|phản xạ|tới]], toàn bộ ánh sáng bị [[phản xạ|khúc xạ|hấp thụ]] trở lại thủy tinh.
: b) Góc phản xạ [[bằng|lớn hơn|nhỏ hơn]] góc tới.
: c) Điều kiện thứ nhất: ánh sáng truyền từ môi trường có chiết suất [[lớn hơn sang nhỏ hơn|nhỏ hơn sang lớn hơn]].
: d) Điều kiện thứ hai: góc tới [[lớn hơn hoặc bằng|nhỏ hơn]] góc tới hạn.
@ Hoạt động 3. Tính góc tới hạn
Công thức $\sin i_{th} = \dfrac{n_2}{n_1}$.
: a) Từ thủy tinh (1,5) ra không khí (1): sin = 1 : 1,5 ≈ [[0,667|1,5|0,5]], góc tới hạn ≈ [[41,8°|30°|60°]].
: b) Từ nước (1,33) ra không khí: góc tới hạn ≈ [[48,8°|41,8°|24,4°]].
: c) Từ không khí vào nước: [[không xảy ra phản xạ toàn phần|góc tới hạn 48,8°|góc tới hạn 90°]].
@ Hoạt động 4. Ứng dụng
% Dựa vào phản xạ toàn phần | Không dựa vào phản xạ toàn phần
* Cáp quang truyền Internet :: Dựa vào phản xạ toàn phần
* Kim cương lấp lánh :: Dựa vào phản xạ toàn phần
* Ảo ảnh "vũng nước" trên mặt đường nhựa trưa nắng :: Dựa vào phản xạ toàn phần
* Ống nội soi dạ dày :: Dựa vào phản xạ toàn phần
* Soi gương phẳng tráng bạc :: Không dựa vào phản xạ toàn phần
* Lăng kính trong ống nhòm :: Dựa vào phản xạ toàn phần
@@ II. Luyện tập
@ Bài 1. Có phản xạ toàn phần không?
% Có | Không
* Từ nước ra không khí, i = 55° :: Có
* Từ không khí vào nước, i = 80° :: Không
* Từ thủy tinh ra không khí, i = 30° :: Không
* Từ thủy tinh ra không khí, i = 45° :: Có
@w Bài 2. Tính toán
Tia sáng truyền từ thủy tinh có n = 1,6 ra không khí. Tính góc tới hạn và cho biết hiện tượng khi i = 45°.
> $\sin i_{th} = 1 : 1{,}6 = 0{,}625$, góc tới hạn ≈ 38,7°. Vì 45° > 38,7° và ánh sáng truyền từ môi trường chiết suất lớn sang nhỏ nên xảy ra phản xạ toàn phần.
@@ III. Vận dụng
@w Bài 3. Cáp quang
Giải thích vì sao ánh sáng đi được trong sợi quang bị uốn cong mà không thoát ra ngoài.
> Lõi sợi quang có chiết suất lớn hơn lớp vỏ. Ánh sáng tới mặt phân cách lõi, vỏ với góc tới lớn hơn góc tới hạn nên bị phản xạ toàn phần nhiều lần, đi theo sợi đến đầu kia. Nếu uốn quá gấp, góc tới nhỏ đi, ánh sáng có thể lọt ra ngoài.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Phản xạ toàn phần là hiện tượng
= toàn bộ ánh sáng bị phản xạ tại mặt phân cách hai môi trường trong suốt
- ánh sáng bị hấp thụ hết khi chiếu vào vật màu đen
- ánh sáng bị gãy khúc khi truyền qua mặt phân cách
- ánh sáng phản xạ trên gương phẳng tráng bạc
> Khi đó không còn tia khúc xạ.
? Điều kiện cần để có phản xạ toàn phần là ánh sáng truyền từ môi trường
= chiết suất lớn sang chiết suất nhỏ hơn
- chiết suất nhỏ sang chiết suất lớn hơn
- chân không sang thủy tinh
- bất kì sang môi trường bất kì
> Và góc tới phải lớn hơn hoặc bằng góc tới hạn.
? Góc tới hạn được xác định bằng công thức
= $\sin i_{th} = \dfrac{n_2}{n_1}$ với $n_1 > n_2$
- $\sin i_{th} = \dfrac{n_1}{n_2}$ với $n_1 > n_2$
- $i_{th} = n_1 - n_2$
- $\sin i_{th} = n_1 \cdot n_2$
> Khi i bằng góc tới hạn thì r = 90°.
? Trường hợp nào có thể xảy ra phản xạ toàn phần?
= Từ nước ra không khí
- Từ không khí vào nước
- Từ không khí vào thủy tinh
- Từ nước vào thủy tinh
> Nước có chiết suất lớn hơn không khí.
? Khi i bằng góc tới hạn thì góc khúc xạ bằng
= 90°
- 0°
- 45°
- 180°
> Tia khúc xạ đi sát mặt phân cách.
? Ứng dụng nào của phản xạ toàn phần?
= Cáp quang
- Kính cửa sổ
- Gương trang điểm
- Kính lúp
> Ánh sáng phản xạ toàn phần nhiều lần trong lõi sợi quang.
? Trong phản xạ toàn phần, góc phản xạ
= bằng góc tới
- nhỏ hơn góc tới
- lớn hơn góc tới
- bằng 90°
> Vẫn tuân theo định luật phản xạ.
? Góc tới hạn của thủy tinh (n = 1,5) với không khí khoảng
= 41,8°
- 48,8°
- 30°
- 60°
> sin = 1 : 1,5 = 0,667.
? Góc tới hạn của nước (n = 1,33) với không khí khoảng
= 48,8°
- 41,8°
- 33°
- 62°
> sin = 1 : 1,33 = 0,752.
? Hình sau mô tả phản xạ toàn phần. Tia IR' là{{khuc_xa(60,None,"Nước","Không khí",px=True,dam="tren")}}
= tia phản xạ
- tia khúc xạ
- tia tới
- pháp tuyến
> Không có tia khúc xạ, ánh sáng bị phản xạ hoàn toàn.
? Lõi của sợi quang so với lớp vỏ có chiết suất
= lớn hơn
- nhỏ hơn
- bằng nhau
- bằng 0
> Để xảy ra phản xạ toàn phần ở mặt phân cách.
? Kim cương lấp lánh vì
= có chiết suất lớn, góc tới hạn nhỏ, phản xạ toàn phần nhiều lần
- tự phát ra ánh sáng trong bóng tối
- có bề mặt tráng bạc như gương phẳng
- hấp thụ toàn bộ ánh sáng chiếu tới nó
> Góc tới hạn của kim cương chỉ khoảng 24°.
? Khi i nhỏ hơn góc tới hạn, tại mặt phân cách có
= cả tia phản xạ và tia khúc xạ
- chỉ có tia phản xạ
- chỉ có tia khúc xạ
- không có tia nào
> Một phần ánh sáng phản xạ, một phần khúc xạ.
? So với mặt gương phẳng tráng bạc, phản xạ toàn phần
= phản xạ gần như 100% ánh sáng
- phản xạ ít ánh sáng hơn nhiều
- không tuân theo định luật phản xạ
- chỉ xảy ra với ánh sáng đỏ
> Gương tráng bạc hấp thụ một phần ánh sáng.
? Lăng kính phản xạ toàn phần được dùng trong
= ống nhòm, kính tiềm vọng
- nhiệt kế
- ampe kế
- bóng đèn sợi đốt
> Giúp đổi hướng tia sáng ít hao hụt.
?ds Xét điều kiện xảy ra phản xạ toàn phần.
+ $n_1$ phải lớn hơn $n_2$. > Ánh sáng đi từ môi trường chiết quang hơn.
+ Góc tới phải lớn hơn hoặc bằng góc tới hạn. > Điều kiện thứ hai.
- Chỉ cần góc tới lớn là đủ. > Cần cả hai điều kiện.
- Có thể xảy ra khi ánh sáng đi từ không khí vào nước. > Không thể.
?ds Xét sợi quang.
+ Dùng để truyền tín hiệu Internet, truyền hình. > Dung lượng lớn, ít suy hao.
+ Dùng trong y học để nội soi. > Dẫn ánh sáng và hình ảnh.
- Lớp vỏ có chiết suất lớn hơn lõi. > Nhỏ hơn lõi.
- Tín hiệu trong sợi quang là dòng electron. > Là ánh sáng.
?ds Chiếu tia sáng từ thủy tinh (góc tới hạn 42°) ra không khí.
+ Với i = 30°, có tia khúc xạ. > 30° nhỏ hơn 42°.
- Với i = 50°, góc khúc xạ là 90°. > Không có tia khúc xạ.
+ Với i = 50°, góc phản xạ là 50°. > Định luật phản xạ.
+ Với i = 42°, tia khúc xạ đi sát mặt phân cách. > r = 90°.
?tl Nêu điều kiện để xảy ra phản xạ toàn phần và công thức tính góc tới hạn.
> Ánh sáng truyền từ môi trường có chiết suất $n_1$ sang môi trường có chiết suất $n_2$ với $n_1 > n_2$; góc tới $i \ge i_{th}$.<br>$\sin i_{th} = \dfrac{n_2}{n_1}$.
?tl Nêu ba ứng dụng của phản xạ toàn phần trong đời sống.
> Cáp quang truyền thông tin; ống nội soi trong y học; lăng kính phản xạ toàn phần trong ống nhòm, kính tiềm vọng, máy ảnh; trang trí bằng sợi quang, mài kim cương lấp lánh.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Góc tới hạn của một chất với không khí là 30°. Chiết suất của chất là
= 2
- 1,5
- 0,5
- 1,73
> n = 1 : sin 30° = 2.
? Ánh sáng từ thủy tinh (n = 1,5) sang nước (n = 1,33). Góc tới hạn khoảng
= 62,5°
- 41,8°
- 48,8°
- 30°
> sin = 1,33 : 1,5 = 0,887.
? Kim cương có n = 2,42. Góc tới hạn với không khí khoảng
= 24,4°
- 41,8°
- 48,8°
- 65,6°
> sin = 1 : 2,42 = 0,413.
? Ba chất có chiết suất: nước 1,33; thủy tinh 1,5; kim cương 2,42. Chất nào có góc tới hạn với không khí lớn nhất?
= Nước
- Thủy tinh
- Kim cương
- Cả ba bằng nhau
> Chiết suất nhỏ nhất thì sin góc tới hạn lớn nhất.
? Một lăng kính thủy tinh (n = 1,5) có tiết diện tam giác vuông cân. Tia sáng vào vuông góc với cạnh góc vuông sẽ tới cạnh huyền với góc tới
= 45°, bị phản xạ toàn phần
- 45°, khúc xạ ra ngoài
- 90°, bị phản xạ toàn phần
- 30°, bị phản xạ toàn phần
> 45° lớn hơn 41,8°.
? Chiếu tia sáng từ nước ra không khí với i = 50° thì
= chỉ có tia phản xạ, góc phản xạ 50°
- có tia khúc xạ với r = 50°
- có tia khúc xạ với r nhỏ hơn 50°
- không có tia nào
> Góc tới hạn là 48,8°.
? Đổi lớp vỏ sợi quang bằng chất có chiết suất gần bằng lõi thì góc tới hạn
= tăng lên, ánh sáng dễ thoát ra hơn
- giảm đi, ánh sáng khó thoát ra hơn
- không thay đổi
- bằng 0°
> sin góc tới hạn tiến gần 1.
? Một bọt khí trong nước trông sáng lấp lánh vì
= ánh sáng từ nước tới bọt khí bị phản xạ toàn phần
- bọt khí phát sáng
- bọt khí có chiết suất rất lớn
- bọt khí hấp thụ ánh sáng
> Ánh sáng đi từ nước (n lớn) tới không khí (n nhỏ).
? Đèn đặt ở đáy hồ, người đứng xa bờ không nhìn thấy đèn. Lí do có thể là
= ánh sáng tới mặt nước với góc lớn hơn góc tới hạn nên không ra ngoài
- nước hồ hấp thụ hết ánh sáng ngay cả khi rất trong
- ánh sáng từ nước ra không khí luôn đi vuông góc mặt nước
- mắt người không nhìn được ánh sáng từ nước
> Chỉ vùng trên mặt nước gần đèn có ánh sáng ló ra.
? Trong ống nhòm, người ta dùng lăng kính thay cho gương vì
= phản xạ toàn phần cho ảnh sáng rõ, không bị hỏng lớp bạc
- lăng kính nhẹ hơn mọi loại gương
- lăng kính làm ảnh có nhiều màu
- lăng kính luôn rẻ hơn gương
> Hầu như không hao hụt ánh sáng.
? Từ môi trường (1) sang môi trường (2), góc tới hạn là 45°. Tỉ số $\dfrac{n_1}{n_2}$ là
= 1,41
- 0,71
- 2
- 1
> n₁ : n₂ = 1 : sin 45°.
? Cho i = 35° từ chất lỏng ra không khí thì r = 90°. Chiết suất chất lỏng là
= 1,74
- 0,57
- 1,33
- 1,5
> 1 : sin 35° = 1 : 0,574 = 1,74.
?ds Chiếu tia sáng từ chất A (n = 1,6) tới mặt phân cách với chất B.
+ Nếu B là nước (1,33), góc tới hạn khoảng 56,2°. > sin = 0,831.
+ Nếu B là không khí, góc tới hạn khoảng 38,7°. > sin = 0,625.
- Nếu B có n = 1,8, góc tới hạn khoảng 62,7°. > Không có phản xạ toàn phần vì n₂ lớn hơn n₁.
- Với i = 45° ở cả hai trường hợp B là nước và không khí đều có phản xạ toàn phần. > Với nước thì không, vì 45° nhỏ hơn 56,2°.
?ds Xét ánh sáng đi trong sợi quang có lõi n = 1,5, vỏ n = 1,4.
+ Góc tới hạn ở mặt phân cách lõi, vỏ khoảng 69°. > sin = 1,4 : 1,5 = 0,933.
- Tia tới mặt phân cách với i = 60° bị phản xạ toàn phần. > 60° nhỏ hơn 69°.
+ Tốc độ ánh sáng trong lõi là 200 000 km/s. > 300 000 : 1,5.
+ Ánh sáng đi 1 000 km dọc lõi mất khoảng 0,005 s. > 1 000 : 200 000.
?so Một chất có góc tới hạn với không khí là $i_{th}$, $\sin i_{th} = 0{,}8$. Tính chiết suất. | 1.25 | 
> 1 : 0,8 = 1,25.
?so Từ chất có n = 1,8 sang chất có n = 1,62. Tính $\sin i_{th}$. | 0.9 | 
> 1,62 : 1,8 = 0,9.
?so Tín hiệu đi trong cáp quang (n = 1,5) từ Hà Nội vào TP. Hồ Chí Minh dài 1 800 km. Tính thời gian theo mili giây. | 9 | ms
> v = 200 000 km/s; 1 800 : 200 000 = 0,009 s = 9 ms.
?so Chiếu tia sáng từ thủy tinh tới mặt phân cách, tia tới hợp với mặt phân cách góc 35°, bị phản xạ toàn phần. Tính góc giữa tia tới và tia phản xạ. | 110 | độ
> i = 90 − 35 = 55; góc giữa hai tia là 2 · 55 = 110.
?tl Tia sáng truyền từ chất lỏng ra không khí. Khi i = 30° thì r = 45°. a) Tính chiết suất chất lỏng. b) Tính góc tới hạn. c) Hiện tượng gì xảy ra khi i = 50°?
> a) n = sin 45° : sin 30° ≈ 1,414.<br>b) sin góc tới hạn = 1 : 1,414 = 0,707, góc tới hạn 45°.<br>c) 50° > 45° nên xảy ra phản xạ toàn phần, góc phản xạ 50°.
?tl So sánh phản xạ toàn phần và phản xạ thông thường.
> Giống: tia sáng trở lại môi trường cũ, tuân theo định luật phản xạ.<br>Khác: phản xạ thông thường xảy ra ở mọi góc tới, mọi môi trường, thường kèm khúc xạ hoặc hấp thụ nên tia phản xạ yếu hơn tia tới; phản xạ toàn phần chỉ xảy ra khi $n_1 > n_2$, $i \ge i_{th}$, tia phản xạ mạnh gần bằng tia tới.
# nc | Bài tập vận dụng | Nâng cao | 35
? Trưa nắng, nhìn xa trên đường nhựa khô ta thấy như có "vũng nước". Ảo ảnh này xuất hiện vì
= ánh sáng bị phản xạ toàn phần ở lớp không khí nóng sát mặt đường
- đường nhựa chảy ra thành nước và phản chiếu bầu trời phía trên
- hơi nước bốc lên từ mặt đường tạo thành vũng nước thật
- mắt người bị chói nên nhìn mọi vật thành màu xanh
> Không khí sát mặt đường nóng hơn nên có chiết suất nhỏ hơn lớp không khí phía trên. Ánh sáng từ bầu trời đi xuống với góc tới lớn bị phản xạ toàn phần rồi tới mắt.
? Lăng kính tam giác vuông cân trong nước (n = 1,33), lăng kính có n = 1,5, góc tới ở cạnh huyền là 45° thì
= không phản xạ toàn phần vì góc tới hạn là 62,5°
- vẫn phản xạ toàn phần vì góc tới hạn là 41,8°
- tia sáng đi vuông góc với cạnh huyền ra ngoài
- tia sáng bị lăng kính hấp thụ hoàn toàn
> Góc tới hạn thủy tinh, nước lớn hơn 45°.
? Ảo ảnh trên mặt đường nhựa chỉ thấy được khi nhìn ra xa, lại gần thì biến mất, vì khi lại gần
= góc tới của ánh sáng tới mắt nhỏ hơn góc tới hạn nên không còn phản xạ toàn phần
- vũng nước đã bốc hơi hết trước khi ta đi tới
- lớp không khí sát mặt đường lạnh đi ngay lập tức
- chiết suất của mặt đường tăng lên khi có người đi tới
> Nhìn ở xa, tia sáng gần như là là mặt đường, góc tới rất lớn nên thỏa mãn điều kiện i ≥ góc tới hạn.
? Cảm biến gạt mưa tự động chiếu tia hồng ngoại vào kính xe để phản xạ toàn phần. Khi có giọt nước trên kính
= góc tới hạn tăng, một phần tia lọt ra, cảm biến thu ít ánh sáng hơn
- góc tới hạn giảm, cảm biến thu được nhiều ánh sáng hơn
- tia hồng ngoại bị đổi thành ánh sáng nhìn thấy
- kính xe trở nên không trong suốt với mọi ánh sáng
> Góc tới hạn khi tia sáng đi từ thủy tinh sang nước lớn hơn khi đi từ thủy tinh sang không khí.
?ds Khối thủy tinh bán trụ n = 1,5 đặt trong không khí. Tia sáng vào qua mặt cong hướng tới tâm O của mặt phẳng.
+ Tia không bị lệch khi qua mặt cong. > Đi theo bán kính.
+ Với góc tới ở O là 40°, góc khúc xạ khoảng 74,6°. > sin r = 1,5 · 0,643 = 0,964.
- Với góc tới 42°, vẫn có tia khúc xạ. > 42° lớn hơn 41,8°.
+ Nhỏ giọt nước vào O, tia 42° sẽ khúc xạ ra nước. > Góc tới hạn thủy tinh, nước là 62,5°.
?so Một khối nhựa có n = 1,25 đặt trong không khí. Sin của góc tới hạn là bao nhiêu? | 0.8 | 
> 1 : 1,25 = 0,8.
?tl Vào trưa nắng, người đi xe trên đường nhựa khô thường thấy phía trước như có vũng nước loang loáng. Hãy giải thích hiện tượng dựa vào hai điều kiện xảy ra phản xạ toàn phần.
> Điều kiện 1: mặt đường nóng làm lớp không khí sát đường nóng hơn, chiết suất nhỏ hơn các lớp phía trên, nên ánh sáng từ bầu trời đi xuống là đi từ nơi có chiết suất lớn sang nơi có chiết suất nhỏ hơn.<br>Điều kiện 2: khi nhìn ra xa, góc tới rất lớn, vượt quá góc tới hạn.<br>Ánh sáng bị phản xạ toàn phần rồi truyền tới mắt, ta thấy ảnh của bầu trời trên mặt đường, giống như nhìn vào vũng nước.
?tl Đề xuất một thí nghiệm đơn giản tại nhà cho thấy dòng nước "dẫn" ánh sáng, và giải thích.
> Đục lỗ nhỏ gần đáy chai nhựa trong đựng đầy nước, chiếu đèn laser (loại công suất thấp, không chiếu vào mắt) từ phía đối diện qua lỗ. Mở lỗ cho nước chảy thành vòi cong, đặt tay ở cuối vòi thấy điểm sáng. Ánh sáng đi trong nước, tới mặt phân cách nước, không khí với góc tới lớn hơn góc tới hạn nên phản xạ toàn phần nhiều lần, đi theo dòng nước cong giống sợi quang.
""")
