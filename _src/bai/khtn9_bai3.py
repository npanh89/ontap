from k9 import bai
B = bai(3, "Cơ năng", "🎢", """
⚡ | Cơ năng | Tổng động năng và thế năng
🔄 | Chuyển hóa | Thế năng thành động năng và ngược lại
🎡 | Ví dụ | Con lắc, tàu lượn, vật rơi
🔥 | Thực tế | Ma sát làm cơ năng giảm dần
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm cơ năng
: a) Cơ năng của vật là [[tổng động năng và thế năng|hiệu động năng và thế năng|chỉ thế năng]] của vật.
: b) Công thức: $W = W_đ + W_t = \dfrac{1}{2}mv^2 + P h$. Đơn vị của cơ năng là [[J|W|N]].
: c) Vật 1 kg bay ở độ cao 5 m với tốc độ 4 m/s có Wđ = [[8 J|16 J|4 J]], Wt = [[50 J|5 J|20 J]], W = [[58 J|66 J|42 J]].
@ Hoạt động 2. Con lắc
Kéo con lắc đến A rồi thả nhẹ, con lắc dao động qua O đến B. Bỏ qua ma sát.{{con_lac()}}
: a) Từ A về O: thế năng [[giảm|tăng]], động năng [[tăng|giảm]].
: b) Từ O đến B: thế năng [[tăng|giảm]], động năng [[giảm|tăng]].
: c) Tại O động năng [[lớn nhất|nhỏ nhất]], tại A và B động năng [[bằng 0|lớn nhất]].
: d) Cơ năng của con lắc [[không đổi|tăng dần|giảm dần]].
! động năng và thế năng có thể chuyển hóa qua lại. Khi bỏ qua ma sát và lực cản, cơ năng được bảo toàn.
@ Hoạt động 3. Viên bi trên máng cong nhẵn
Thả viên bi từ A. Bỏ qua ma sát.{{mang_cong()}}
% A | B | C | E
* Động năng bằng 0 lúc mới thả :: A
* Động năng lớn nhất, thế năng bằng 0 :: B
* Có cả động năng và thế năng, ở đỉnh gò giữa :: C
* Ngang độ cao với A, viên bi dừng lại tức thời :: E
! trong thực tế có ma sát, một phần cơ năng chuyển thành nhiệt nên viên bi không lên tới E.
@ Hoạt động 4. Khi có ma sát
: a) Quả bóng rơi xuống đất rồi nảy lên thấp dần vì một phần cơ năng chuyển thành [[nhiệt năng, âm thanh|điện năng|hóa năng]].
: b) Năng lượng toàn phần vẫn [[được bảo toàn|bị mất hẳn|tự tăng lên]].
@@ II. Luyện tập
@ Bài 1. Sự chuyển hóa năng lượng
% Thế năng → động năng | Động năng → thế năng
* Quả táo rơi từ cành cây :: Thế năng → động năng
* Ném bóng lên cao :: Động năng → thế năng
* Nước chảy từ hồ xuống tua bin :: Thế năng → động năng
* Xe đạp thôi đạp, tự lên dốc :: Động năng → thế năng
@ Bài 2. Vật rơi
Vật 2 kg rơi từ độ cao 10 m, bỏ qua lực cản.
: a) Cơ năng của vật là [[200 J|20 J|100 J]].
: b) Khi ở độ cao 4 m: Wt = [[80 J|120 J|40 J]], Wđ = [[120 J|80 J|200 J]].
: c) Ngay trước khi chạm đất, Wđ = [[200 J|0 J|100 J]].
@w Bài 3. Tính tốc độ
Với vật ở Bài 2, tính tốc độ ngay trước khi chạm đất.
> $W_đ = \dfrac{1}{2}mv^2 = 200$ nên $v^2 = \dfrac{2 \cdot 200}{2} = 200$, v ≈ 14,1 m/s.
@@ III. Vận dụng
@w Bài 4. Nhà máy thủy điện
Mô tả sự chuyển hóa năng lượng từ nước trong hồ đến dòng điện.
> Nước trong hồ trên cao có thế năng. Khi chảy xuống theo ống dẫn, thế năng chuyển thành động năng. Dòng nước làm quay tua bin (cơ năng), tua bin làm quay máy phát, cơ năng chuyển thành điện năng. Một phần thành nhiệt do ma sát.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Cơ năng của vật bằng
= tổng động năng và thế năng
- tích động năng và thế năng
- hiệu thế năng và động năng
- động năng lớn nhất trừ thế năng
> W = Wđ + Wt.
? Khi một vật rơi tự do (bỏ qua lực cản)
= thế năng giảm, động năng tăng
- thế năng tăng, động năng giảm
- cả hai đều giảm
- cả hai đều tăng
> Độ cao giảm, tốc độ tăng, cơ năng không đổi.
? Ném một quả bóng thẳng đứng lên cao. Khi bóng đang đi lên
= động năng chuyển thành thế năng
- thế năng chuyển thành động năng
- cơ năng tăng dần
- động năng tăng dần
> Tốc độ giảm, độ cao tăng.
? Ở vị trí cao nhất của quả bóng ném thẳng đứng lên
= động năng bằng 0, thế năng lớn nhất
- động năng lớn nhất, thế năng bằng 0
- cả hai bằng 0
- cả hai lớn nhất
> Bóng dừng tức thời rồi rơi xuống.
? Khi bỏ qua ma sát và lực cản, cơ năng của vật
= không đổi
- tăng dần
- giảm dần
- bằng 0
> Động năng, thế năng chỉ chuyển hóa cho nhau.
? Con lắc dao động tắt dần do
= ma sát và lực cản không khí
- khối lượng con lắc giảm
- thế năng bị mất hẳn
- Trái Đất ngừng hút
> Cơ năng chuyển dần thành nhiệt.
? Vật có động năng 30 J và thế năng 50 J. Cơ năng là
= 80 J
- 20 J
- 1 500 J
- 50 J
> 30 + 50 = 80.
? Con lắc qua vị trí thấp nhất thì
= động năng lớn nhất
- thế năng lớn nhất
- động năng bằng 0
- cơ năng bằng 0
> Thế năng nhỏ nhất nên động năng lớn nhất.
? Trường hợp nào có sự chuyển hóa từ thế năng sang động năng?
= Quả mít rơi từ trên cây
- Xe đạp lên dốc mà không đạp
- Ném đá lên cao
- Xe chạy đều trên đường ngang
> Độ cao giảm, tốc độ tăng.
? Khi tàu lượn đi từ chân dốc lên đỉnh dốc (động cơ tắt)
= tốc độ giảm dần
- tốc độ tăng dần
- thế năng giảm dần
- cơ năng tăng dần
> Động năng chuyển thành thế năng.
? Trong nhà máy thủy điện, điện năng có nguồn gốc ban đầu từ
= thế năng của nước trong hồ
- hóa năng của nước
- nhiệt năng của nước
- năng lượng hạt nhân
> Nước trên cao có thế năng trọng trường.
? Quả bóng cao su nảy lên mỗi lần một thấp hơn vì
= một phần cơ năng biến đổi thành nhiệt năng, âm thanh
- trọng lượng của bóng tăng
- bóng bị mất khối lượng
- Trái Đất hút bóng mạnh hơn
> Do va chạm và lực cản không khí.
? Một vật có cơ năng 100 J, bỏ qua ma sát. Khi thế năng là 35 J thì động năng là
= 65 J
- 135 J
- 35 J
- 100 J
> 100 − 35 = 65.
? Máy bay đang bay ngang trên cao có
= cả động năng và thế năng
- chỉ động năng
- chỉ thế năng
- không có cơ năng
> Có tốc độ và ở độ cao.
? Theo hình, bỏ qua ma sát, tại điểm nào động năng của viên bi lớn nhất khi thả từ A?{{mang_cong()}}
= B và D
- A
- C
- E
> B và D ở mốc thế năng, thế năng bằng 0 nên động năng lớn nhất.
?ds Một vật được thả rơi, bỏ qua lực cản.
+ Cơ năng của vật không đổi trong khi rơi. > Chỉ có trọng lực tác dụng.
+ Khi rơi được nửa độ cao, động năng bằng thế năng. > Thế năng còn một nửa cơ năng.
- Khi sắp chạm đất, cơ năng bằng 0. > Cơ năng bằng động năng lớn nhất.
- Vật nặng hơn rơi xuống có tốc độ lớn hơn. > Khi bỏ qua lực cản, tốc độ không phụ thuộc khối lượng.
?ds Xét con lắc dao động có ma sát nhỏ.
+ Biên độ giảm dần theo thời gian. > Cơ năng giảm dần.
- Năng lượng của con lắc bị mất khỏi vũ trụ. > Chuyển thành nhiệt năng của môi trường và con lắc.
+ Trong mỗi lần dao động vẫn có chuyển hóa động năng, thế năng. > Diễn ra liên tục.
- Con lắc không bao giờ dừng. > Cuối cùng dừng ở vị trí thấp nhất.
?ds Người trượt ván bắt đầu từ đỉnh máng cao 3 m, không đẩy thêm.
+ Xuống đáy máng, tốc độ lớn nhất. > Thế năng nhỏ nhất.
- Có thể lên đến độ cao 5 m ở phía bên kia. > Không vượt quá 3 m vì cơ năng không tăng.
+ Nếu có ma sát, độ cao đạt được nhỏ hơn 3 m. > Một phần cơ năng thành nhiệt.
+ Muốn lên cao hơn, người đó phải dùng cơ bắp đẩy thêm. > Bổ sung năng lượng.
?tl Cơ năng là gì? Nêu một ví dụ về vật có cả động năng và thế năng.
> Cơ năng của một vật là tổng động năng và thế năng của nó: $W = W_đ + W_t$.<br>Ví dụ: chim đang bay, máy bay đang bay, quả bóng đang rơi.
?tl Mô tả sự chuyển hóa năng lượng khi một người chơi xích đu (bỏ qua ma sát).
> Ở vị trí cao nhất: thế năng lớn nhất, động năng bằng 0. Khi đi xuống: thế năng chuyển dần thành động năng. Ở vị trí thấp nhất: động năng lớn nhất. Khi đi lên phía bên kia: động năng chuyển thành thế năng. Quá trình lặp lại, cơ năng không đổi.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Vật 0,5 kg rơi từ độ cao 20 m, bỏ qua lực cản. Động năng khi chạm đất là
= 100 J
- 10 J
- 50 J
- 200 J
> Wt = 5 · 20 = 100 J chuyển hết thành động năng.
? Vật rơi từ độ cao 20 m, bỏ qua lực cản. Tốc độ khi chạm đất (P = 10m) là
= 20 m/s
- 10 m/s
- 40 m/s
- 200 m/s
> 1/2·v² = 10 · 20 nên v² = 400.
? Một quả bóng được ném thẳng đứng lên với tốc độ 10 m/s. Bỏ qua lực cản, độ cao lớn nhất là
= 5 m
- 10 m
- 20 m
- 1 m
> 1/2 · 10² = 10·h nên h = 5.
? Vật 1 kg rơi từ độ cao 8 m. Ở độ cao 3 m, động năng của vật là
= 50 J
- 30 J
- 80 J
- 110 J
> 80 − 30 = 50 J.
? Vật được thả từ độ cao h. Ở độ cao nào động năng gấp 3 lần thế năng?
= h/4
- h/3
- 3h/4
- h/2
> Wđ = 3Wt nên W = 4Wt, Wt = W/4.
? Viên bi 100 g thả từ A cao 0,8 m trên máng nhẵn. Tốc độ tại chân máng là
= 4 m/s
- 8 m/s
- 2 m/s
- 16 m/s
> v² = 2 · 10 · 0,8 = 16.
? Quả bóng 0,4 kg rơi từ 5 m, nảy lên 3 m. Cơ năng đã chuyển thành dạng khác là
= 8 J
- 12 J
- 20 J
- 2 J
> 4 · (5 − 3) = 8 J.
? Vật có cơ năng 60 J rơi xuống, lực cản làm 12 J chuyển thành nhiệt. Động năng khi chạm đất là
= 48 J
- 60 J
- 72 J
- 12 J
> 60 − 12 = 48.
? Xe đạp và người 70 kg đang chạy 6 m/s thì ngừng đạp và lên dốc. Bỏ qua ma sát, xe lên được độ cao
= 1,8 m
- 3,6 m
- 18 m
- 0,6 m
> h = v² : 20 = 36 : 20 = 1,8.
? Trên đồ thị cơ năng, động năng, thế năng theo độ cao khi vật rơi không ma sát, đường nằm ngang biểu diễn
= cơ năng
- động năng
- thế năng
- tốc độ
> Cơ năng không đổi.
? Tại sao đỉnh đầu tiên của tàu lượn luôn cao nhất?
= Vì sau đó tàu không được cấp thêm năng lượng, cơ năng giảm dần do ma sát
- Vì các đỉnh sau phải cao hơn nhưng bị cây cối xung quanh che khuất mất
- Vì ở đỉnh đầu tiên tàu có động năng lớn nhất trong cả hành trình
- Vì tàu càng chạy càng nhẹ đi nên không cần các đỉnh cao ở phía sau
> Các đỉnh sau phải thấp hơn thì tàu mới vượt qua được.
? Bắn cung: khi dây cung bật ra, năng lượng chuyển hóa từ
= thế năng đàn hồi sang động năng
- động năng sang thế năng đàn hồi
- hóa năng sang nhiệt năng
- điện năng sang động năng
> Cánh cung bị biến dạng có thế năng đàn hồi.
?ds Một vật 2 kg được thả từ độ cao 15 m, ngay trước khi chạm đất có tốc độ 16 m/s.
+ Cơ năng ban đầu là 300 J. > 20 · 15.
+ Động năng khi chạm đất là 256 J. > 1/2 · 2 · 256.
- Cơ năng được bảo toàn. > 256 J nhỏ hơn 300 J.
+ Có 44 J chuyển thành nhiệt do lực cản. > 300 − 256.
?ds Viên bi 200 g lăn trên máng từ A (cao 1 m) qua B (cao 0) đến C (cao 0,6 m), không ma sát.
+ Cơ năng của viên bi là 2 J. > 2 · 1.
+ Động năng tại C là 0,8 J. > 2 − 2 · 0,6 = 0,8.
- Tốc độ tại C bằng tốc độ tại B. > Ở C thế năng lớn hơn nên động năng nhỏ hơn.
- Viên bi có thể lên được độ cao 1,2 m. > Không quá 1 m.
?so Vật 3 kg rơi từ độ cao 12 m, bỏ qua lực cản. Tính động năng khi vật ở độ cao 5 m. | 210 | J
> 30 · 12 − 30 · 5 = 210.
?so Ném quả bóng 0,2 kg từ mặt đất lên thẳng với tốc độ 15 m/s. Tính cơ năng (gốc ở mặt đất). | 22.5 | J
> 1/2 · 0,2 · 225 = 22,5.
?so Một quả bóng 0,2 kg được ném thẳng đứng lên từ mặt đất với cơ năng 22,5 J. Bỏ qua lực cản, độ cao cực đại là bao nhiêu mét? | 11.25 | m
> 22,5 : 2 = 11,25.
?so Người trượt tuyết 60 kg trượt từ dốc cao 20 m, tới chân dốc có tốc độ 18 m/s. Tính năng lượng chuyển thành nhiệt do ma sát. | 2280 | J
> 600 · 20 − 1/2 · 60 · 324 = 12 000 − 9 720 = 2280.
?tl Một viên bi 50 g được thả từ độ cao 1,8 m, bỏ qua lực cản. Tính a) cơ năng, b) tốc độ khi chạm đất, c) độ cao tại đó động năng bằng thế năng.
> a) P = 0,5 N; W = 0,5 · 1,8 = 0,9 J.<br>b) $\dfrac{1}{2} \cdot 0{,}05 \cdot v^2 = 0{,}9$ nên $v^2 = 36$, v = 6 m/s.<br>c) $W_đ = W_t$ nên $W_t = 0{,}45$ J, h = 0,45 : 0,5 = 0,9 m.
?tl Một bạn kéo con lắc chạm mũi mình rồi thả nhẹ và đứng yên. Con lắc quay lại có đập vào mũi bạn không? Giải thích.
> Không. Con lắc thả không có tốc độ đầu, cơ năng bằng thế năng ở vị trí thả. Khi quay lại, do có lực cản nên cơ năng giảm đôi chút, con lắc không thể lên cao hơn vị trí ban đầu. Nhưng nếu đẩy con lắc hoặc bạn nghiêng người về trước thì có thể bị đập.
# nc | Bài tập vận dụng | Nâng cao | 35
? Tàu lượn 500 kg thả từ độ cao 30 m, không ma sát. Ở đỉnh thứ hai cao 25 m, tốc độ của tàu là
= 10 m/s
- 5 m/s
- 20 m/s
- 24,5 m/s
> v² = 2 · 10 · (30 − 25) = 100.
? Mỗi lần nảy, bóng giữ lại 80% cơ năng. Thả từ 10 m, sau lần nảy thứ hai bóng lên cao
= 6,4 m
- 8 m
- 6 m
- 1,6 m
> 10 · 0,8 · 0,8 = 6,4.
? Hai vật giống nhau thả từ cùng độ cao, vật 1 rơi thẳng, vật 2 trượt trên mặt phẳng nghiêng nhẵn. Khi tới đất, tốc độ
= hai vật bằng nhau
- vật 1 lớn hơn
- vật 2 lớn hơn
- vật 2 bằng 0
> Cùng độ giảm thế năng, không ma sát.
? Người nhảy bungee ở vị trí thấp nhất, năng lượng chủ yếu ở dạng
= thế năng đàn hồi của dây
- động năng của người
- thế năng trọng trường lớn nhất
- hóa năng của người
> Người dừng tức thời, dây giãn nhiều nhất.
?ds Một vận động viên nhảy sào 65 kg chạy lấy đà đạt 9 m/s, bỏ qua mọi hao phí.
+ Động năng khi chạy khoảng 2 633 J. > 1/2 · 65 · 81 = 2 632,5.
+ Nếu toàn bộ động năng thành thế năng, trọng tâm nâng thêm khoảng 4,05 m. > 81 : 20 = 4,05.
- Vận động viên nặng hơn, cùng tốc độ sẽ lên cao hơn theo tính toán này. > h không phụ thuộc khối lượng.
+ Cây sào tạm thời giữ năng lượng ở dạng thế năng đàn hồi. > Sào bị uốn cong.
?so Búa máy 400 kg rơi từ độ cao 5 m đóng cọc; 70% cơ năng dùng để đóng cọc. Mỗi lần đóng, cọc nhận được bao nhiêu kJ? | 14 | kJ
> 4 000 · 5 = 20 000 J; 70% là 14 000 J = 14 kJ.
?tl Một quả bóng được thả từ 2 m, lần lượt nảy lên 1,5 m; 1,125 m; 0,84 m. a) Tính tỉ số độ cao mỗi lần. b) Dự đoán độ cao lần thứ tư. c) Giải thích vì sao bóng nóng lên một chút.
> a) 1,5 : 2 = 0,75; 1,125 : 1,5 = 0,75; 0,84 : 1,125 ≈ 0,75.<br>b) 0,84 · 0,75 = 0,63 m.<br>c) Mỗi lần va chạm, bóng bị biến dạng, một phần cơ năng (25%) chuyển thành nhiệt năng của bóng, mặt sàn, không khí và âm thanh.
?tl Đề xuất cách dùng điện thoại và thước để kiểm tra xem cơ năng của quả bóng rơi có được bảo toàn không.
> Dựng thước thẳng đứng, thả bóng, quay video chậm (ví dụ 240 hình mỗi giây). Từ các khung hình đọc độ cao và tính tốc độ bằng quãng đường chia thời gian giữa hai khung hình liên tiếp. Tính Wđ, Wt, W ở vài độ cao, lập bảng. Nếu W gần như không đổi thì cơ năng được bảo toàn trong phạm vi sai số; W giảm nhẹ là do lực cản không khí.
""")
