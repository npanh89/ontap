from ly11 import bai
B = bai(13, "Sóng dừng", "🎸", """
🎸 | Sóng dừng | Nút và bụng đứng yên trong không gian
↩️ | Nguyên nhân | Sóng tới gặp sóng phản xạ
📐 | Điều kiện | l = nλ/2 với hai đầu cố định
🎺 | Nhạc cụ | Đàn dây, sáo, kèn
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Thí nghiệm tạo sóng dừng
Dây đàn hồi có một đầu gắn vào bộ rung, đầu kia cố định. Thay đổi tần số rung đến khi dây có hình dạng ổn định.
{{day(3)}}
: a) Các điểm luôn đứng yên gọi là [[nút sóng|bụng sóng]]; các điểm dao động với biên độ cực đại gọi là [[bụng sóng|nút sóng]].
: b) Trên hình có [[4|3|5]] nút (kể cả hai đầu) và [[3|4|2]] bụng.
@ Hoạt động 2. Giải thích sự tạo thành sóng dừng
: a) Sóng dừng là kết quả [[giao thoa|phản xạ|cộng hưởng nhiệt]] của sóng tới và sóng [[phản xạ|khúc xạ|dọc]] truyền ngược chiều trên dây.
: b) Tại nút, hai sóng luôn [[ngược pha|cùng pha]]; tại bụng, hai sóng luôn [[cùng pha|ngược pha]].
: c) Hai nút liên tiếp cách nhau [[λ/2|λ|λ/4]]; nút và bụng liền kề cách nhau [[λ/4|λ/2|λ]].
@ Hoạt động 3. Điều kiện có sóng dừng trên dây hai đầu cố định
: a) Chiều dài dây bằng số nguyên lần [[nửa bước sóng|bước sóng|một phần tư bước sóng]]: $L = n\dfrac{\lambda}{2}$, n = 1, 2, 3…
: b) n bằng số [[bụng|nút]] sóng trên dây; số nút bằng [[n + 1|n|n − 1]].
@ Hoạt động 4. Một đầu cố định, một đầu tự do
{{day(3,"1")}}
: a) Đầu cố định là [[nút|bụng]], đầu tự do là [[bụng|nút]].
: b) Điều kiện: $L = (2n+1)\dfrac{\lambda}{4}$ với n = 0, 1, 2… Trên hình L = [[5λ/4|3λ/4|3λ/2]].
@ Hoạt động 5. Sóng dừng trong nhạc cụ
: a) Dây đàn dài L khi phát âm trầm nhất có một bụng, λ = [[2L|L|L/2]] nên f = [[v/(2L)|v/L|2v/L]].
: b) Bấm phím làm phần dây dao động ngắn lại nên âm [[cao|trầm]] hơn.
: c) Với sáo, kèn, sóng dừng xuất hiện trong [[cột không khí|thành ống|tay người thổi]]; mở hoặc bịt lỗ làm thay đổi [[chiều dài cột khí|khối lượng ống]] nên đổi nốt.
: d) Thùng đàn ghi ta đóng vai trò [[hộp cộng hưởng|nguồn điện|vật cản]].
@@ II. Luyện tập
@ Bài 1. Dây hai đầu cố định dài 0,9 m
: a) Dây có 1 bụng: λ = [[1,8 m|0,9 m|0,45 m]].
: b) Dây có 3 bụng: λ = [[0,6 m|0,3 m|0,9 m]].
: c) Nếu dây có 3 bụng và f = 20 Hz thì v = [[12 m/s|18 m/s|33 m/s]].
@w Bài 2. Trình bày lời giải
Sợi dây hai đầu cố định dài 1,2 m, tốc độ truyền sóng 24 m/s. Khi tần số là 40 Hz dây có sóng dừng. Tính số bụng, số nút.
> λ = v/f = 24 : 40 = 0,6 m. n = L : (λ/2) = 1,2 : 0,3 = 4: có 4 bụng và 5 nút (kể cả hai đầu).
@@ III. Vận dụng
@w Bài 3. Lên dây đàn
Khi vặn chốt làm dây đàn căng hơn, âm phát ra cao hơn. Giải thích, biết dây càng căng thì tốc độ truyền sóng trên dây càng lớn.
> Chiều dài dây không đổi nên bước sóng của âm trầm nhất vẫn là 2L. Dây căng hơn thì v lớn hơn, f = v/(2L) tăng nên âm cao hơn.
@w Bài 4. Các ống nứa dài ngắn khác nhau
Vỗ tay trước miệng những ống nứa dài ngắn khác nhau (đàn klông pút) thì nghe các âm khác nhau. Vì sao? Ống nào cho âm trầm nhất?
> Trong mỗi ống có sóng dừng của cột không khí. Bước sóng tỉ lệ với chiều dài ống nên mỗi ống cho một tần số riêng. Ống dài nhất có bước sóng lớn nhất, tần số nhỏ nhất nên âm trầm nhất.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Sóng dừng là kết quả giao thoa của
= sóng tới và sóng phản xạ truyền ngược chiều
- hai sóng truyền cùng chiều khác tần số
- sóng âm và sóng ánh sáng
- hai sóng có phương dao động vuông góc nhau
> Hai sóng cùng tần số, cùng phương, ngược chiều.
? Nút sóng là điểm
= luôn đứng yên
- dao động với biên độ cực đại
- có vận tốc truyền sóng lớn nhất
- dao động với biên độ bằng biên độ của nguồn
> Hai sóng gặp nhau ngược pha.
? Khoảng cách giữa hai nút liên tiếp là
= λ/2
- λ
- λ/4
- 2λ
> Cũng bằng khoảng cách hai bụng liên tiếp.
? Khoảng cách giữa một nút và bụng liền kề là
= λ/4
- λ/2
- λ
- λ/8
> Bụng nằm chính giữa hai nút.
? Điều kiện có sóng dừng trên dây hai đầu cố định là
= $L = n\dfrac{\lambda}{2}$
- $L = n\lambda$
- $L = (2n+1)\dfrac{\lambda}{4}$
- $L = (2n+1)\dfrac{\lambda}{2}$
> n = 1, 2, 3…
? Trên dây hai đầu cố định có 5 bụng sóng thì số nút kể cả hai đầu là
= 6
- 5
- 4
- 10
> Số nút bằng số bụng cộng 1.
? Trong hình, chiều dài dây bằng{{day(4)}}
= 2λ
- 4λ
- λ
- 1,5λ
> 4 bó sóng, mỗi bó λ/2.
? Dây hai đầu cố định dài 1 m có sóng dừng với 2 bụng. Bước sóng là
= 1 m
- 2 m
- 0,5 m
- 0,25 m
> L = 2·λ/2.
? Dây một đầu cố định, một đầu tự do thì đầu tự do là
= bụng sóng
- nút sóng
- điểm đứng yên
- điểm dao động với nửa biên độ bụng
> Đầu tự do dao động mạnh nhất.
? Hai nút liên tiếp cách nhau 15 cm, tần số 50 Hz. Tốc độ truyền sóng là
= 15 m/s
- 7,5 m/s
- 30 m/s
- 3,75 m/s
> λ = 30 cm.
? Nhạc cụ nào phát âm nhờ sóng dừng của cột không khí?
= Sáo
- Đàn ghi ta
- Đàn bầu
- Trống
> Ghi ta, đàn bầu dùng dây.
? Khi bấm phím để rút ngắn phần dây đàn dao động thì âm phát ra
= cao hơn
- trầm hơn
- không đổi độ cao
- có tốc độ truyền trong không khí lớn hơn
> f = v/(2L) tăng.
? Dây đàn dài 0,6 m phát âm trầm nhất có bước sóng trên dây là
= 1,2 m
- 0,6 m
- 0,3 m
- 2,4 m
> λ = 2L.
? Các điểm trên cùng một bó sóng (giữa hai nút liên tiếp) dao động
= cùng pha
- ngược pha
- lệch pha π/2
- lệch pha bất kì
> Hai bó liền kề thì ngược pha.
? Khi có sóng dừng trên dây, hai đầu cố định là
= hai nút sóng
- hai bụng sóng
- một nút, một bụng
- hai điểm dao động mạnh nhất
> Đầu cố định không dao động.
?ds Sóng dừng trên dây hai đầu cố định như hình, dây dài 1,2 m.{{day(3)}}
+ Trên dây có 3 bụng. > Đếm trên hình.
+ Bước sóng là 0,8 m. > 1,2 : 1,5.
- Hai bụng liên tiếp cách nhau 0,8 m. > 0,4 m.
+ Nếu f = 10 Hz thì v = 8 m/s. > 0,8·10.
?ds Về sóng dừng.
+ Vị trí các nút không thay đổi theo thời gian. > Đặc điểm sóng dừng.
- Sóng dừng chỉ xảy ra trên dây. > Cả trong cột khí, trên lò xo.
+ Hai sóng tạo thành sóng dừng có cùng tần số. > Sóng phản xạ cùng tần số với sóng tới.
- Dây dài bao nhiêu cũng có sóng dừng với mọi tần số. > Phải thỏa điều kiện chiều dài.
?ds Dây đàn dài 65 cm, hai đầu cố định, âm trầm nhất có tần số 110 Hz.
+ Bước sóng trên dây là 1,3 m. > 2L.
+ Tốc độ truyền sóng trên dây là 143 m/s. > 1,3·110.
- Khi dây có 2 bụng, tần số là 55 Hz. > 220 Hz.
+ Khi bấm phím còn 32,5 cm dây dao động thì tần số trầm nhất là 220 Hz. > Chiều dài giảm một nửa.
?so Dây hai đầu cố định có 4 bụng, λ = 30 cm. Chiều dài dây là bao nhiêu? | 60 | cm
> L = 4·15 = 60 cm.
?so Dây dài 1,5 m có 5 bụng, hai đầu cố định, f = 30 Hz. Tốc độ truyền sóng là bao nhiêu? | 18 | m/s
> λ = 2·1,5 : 5 = 0,6 m; v = 0,6·30 = 18 m/s.
?so Dây một đầu cố định, một đầu tự do dài 21 cm, trên dây có 1 bó sóng nguyên và một nửa bó (L = 3λ/4). Bước sóng là bao nhiêu? | 28 | cm
> λ = 4·21 : 3 = 28 cm.
# vd | Bài tập vận dụng | Trung bình | 45
? Dây hai đầu cố định dài 80 cm, v = 16 m/s. Tần số nhỏ nhất để có sóng dừng là
= 10 Hz
- 20 Hz
- 5 Hz
- 40 Hz
> f = v/(2L).
? Dây hai đầu cố định có sóng dừng với 3 bụng ở 60 Hz. Để có 5 bụng, tần số là
= 100 Hz
- 36 Hz
- 80 Hz
- 120 Hz
> f tỉ lệ với n.
? Lò xo dài 1,2 m, hai đầu coi là cố định, có sóng dừng với 1 bụng ở f = 50 Hz. Tốc độ truyền sóng là
= 120 m/s
- 60 m/s
- 240 m/s
- 42 m/s
> λ = 2,4 m.
? Ống khí một đầu kín, một đầu hở dài 17 cm, v = 340 m/s. Tần số âm trầm nhất là
= 500 Hz
- 1000 Hz
- 2000 Hz
- 250 Hz
> λ = 4L = 68 cm.
? Khoảng cách từ nút thứ nhất đến nút thứ 6 là 1 m. Bước sóng là
= 40 cm
- 20 cm
- 33 cm
- 16,7 cm
> 5·λ/2 = 1 m.
? Hình dưới mô tả sóng dừng của cột khí trong ống một đầu kín, một đầu hở. Chiều dài L của ống bằng{{ong(2)}}
= 3λ/4
- λ/4
- 5λ/4
- λ
> Từ miệng ống (bụng) đến đáy (nút) gồm một bó nguyên và nửa bó.
? Dây một đầu cố định, một đầu tự do, tần số nhỏ nhất có sóng dừng là 8 Hz. Tần số tiếp theo có sóng dừng là
= 24 Hz
- 16 Hz
- 12 Hz
- 32 Hz
> Tần số tỉ lệ 1 : 3 : 5…
? Khoảng thời gian giữa hai lần liên tiếp dây duỗi thẳng là 0,02 s. Tần số sóng là
= 25 Hz
- 50 Hz
- 100 Hz
- 12,5 Hz
> T/2 = 0,02 s.
? Trên dây có sóng dừng, biên độ của bụng là 4 cm thì biên độ sóng tới là
= 2 cm
- 4 cm
- 8 cm
- 1 cm
> Tại bụng hai sóng tăng cường nhau.
? Dây dài 1,8 m hai đầu cố định, f = 100 Hz, v = 60 m/s. Số bụng sóng là
= 6
- 3
- 7
- 5
> λ = 0,6 m; 1,8 : 0,3.
?ds Dây AB dài 0,8 m, hai đầu cố định, rung ở 50 Hz có 4 bụng.
+ Bước sóng là 0,4 m. > 0,8 : 2.
+ Tốc độ truyền sóng là 20 m/s. > 0,4·50.
- Nếu tần số 30 Hz thì trên dây vẫn có sóng dừng. > λ = 2/3 m, 0,8 : (1/3) = 2,4 không nguyên.
+ Nếu tần số 75 Hz thì có 6 bụng. > n tỉ lệ với f.
?ds Ống sáo coi như ống hở hai đầu (hai đầu là hai bụng), dài 34 cm, tốc độ âm 340 m/s.
+ Âm trầm nhất có bước sóng 68 cm. > L = λ/2.
+ Tần số âm trầm nhất là 500 Hz. > 340 : 0,68.
- Mở lỗ giữa ống làm cột khí ngắn lại thì âm trầm hơn. > Âm cao hơn.
+ Trong ống, không khí ở chính giữa là nút khi phát âm trầm nhất. > Giữa hai bụng là nút.
?so Dây hai đầu cố định dài 1,2 m, f = 15 Hz, có 3 bụng. Tốc độ truyền sóng là bao nhiêu? | 12 | m/s
> λ = 2·1,2 : 3 = 0,8 m; v = 0,8·15 = 12 m/s.
?so Dây đàn dài 64 cm có âm trầm nhất 330 Hz. Để dây phát âm 440 Hz cần bấm cho phần dây dao động dài bao nhiêu? | 48 | cm
> L tỉ lệ nghịch với f: 64·330 : 440 = 48 cm.
?so Ống một đầu kín, một đầu hở dài 25 cm, tốc độ âm 340 m/s. Tần số âm trầm nhất là bao nhiêu? | 340 | Hz
> λ = 4·0,25 = 1 m; f = 340 : 1 = 340 Hz.
?tl Dây AB dài 1,5 m, B cố định, A gắn vào bộ rung (coi là nút), f = 40 Hz, trên dây có 5 bó sóng. a) Tính bước sóng và tốc độ truyền sóng. b) Giữ v không đổi, muốn có 3 bó sóng thì tần số bằng bao nhiêu?
> a) λ = 2·1,5 : 5 = 0,6 m; v = 0,6·40 = 24 m/s.<br>b) λ' = 2·1,5 : 3 = 1 m; f' = 24 Hz.
?tl So sánh sóng dừng và sóng chạy về: các điểm đứng yên, biên độ của các điểm, sự truyền năng lượng.
> Sóng chạy: mọi điểm lần lượt dao động với cùng biên độ (bỏ qua hao phí), không có điểm luôn đứng yên, năng lượng truyền theo chiều truyền sóng.<br>Sóng dừng: có các nút luôn đứng yên và các bụng dao động mạnh nhất ở vị trí cố định, biên độ các điểm khác nhau; năng lượng không truyền đi theo một chiều vì hai sóng ngược chiều mang năng lượng như nhau.
# nc | Bài tập nâng cao | Nâng cao | 40
? Dây hai đầu cố định có sóng dừng ở hai tần số liên tiếp là 60 Hz và 75 Hz. Tần số nhỏ nhất có sóng dừng là
= 15 Hz
- 30 Hz
- 5 Hz
- 135 Hz
> fₙ₊₁ − fₙ = f₁.
? Dây một đầu cố định, một đầu tự do có sóng dừng ở hai tần số liên tiếp 30 Hz và 50 Hz. Tần số nhỏ nhất là
= 10 Hz
- 20 Hz
- 5 Hz
- 40 Hz
> Hiệu hai tần số liên tiếp bằng 2f₁.
? Dây dài 2 m, hai đầu cố định, v = 20 m/s. Tần số thay đổi từ 11 Hz đến 19 Hz thì có sóng dừng ở
= 1 giá trị tần số
- 2 giá trị tần số
- 3 giá trị tần số
- 4 giá trị tần số
> f = 5n: chỉ có 15 Hz.
? Ống hình trụ hở một đầu, khi dài 20 cm phát âm trầm nhất f. Cắt ngắn ống còn 15 cm (vẫn kín một đầu) thì tần số trầm nhất
= tăng 4/3 lần
- giảm 4/3 lần
- tăng 2 lần
- không đổi
> f = v/(4L).
?ds Dây hai đầu cố định dài 1,2 m. Khi f₁ = 24 Hz có n bụng, tăng tần số dần đến f₂ = 30 Hz thì có n + 1 bụng.
+ n = 4. > 24/n = 30/(n + 1).
+ Tần số nhỏ nhất có sóng dừng là 6 Hz. > 30 − 24.
+ Tốc độ truyền sóng là 14,4 m/s. > v = 2L·f₁ = 2,4·6.
- Khi f = 45 Hz dây có sóng dừng. > 45 không chia hết cho 6.
?so Dây đàn có tốc độ truyền sóng 260 m/s, dài 65 cm. Tần số khi dây có 3 bụng là bao nhiêu? | 600 | Hz
> f₁ = 260 : 1,3 = 200 Hz; f₃ = 600 Hz.
?so Cột khí kín một đầu có hai tần số cộng hưởng liên tiếp là 425 Hz và 595 Hz, v = 340 m/s. Cột khí dài bao nhiêu mét? | 1 | m
> Hiệu = v/(2L) = 170 nên L = 340 : 340 = 1 m.
?tl Sợi dây AB treo thẳng đứng, đầu A gắn bộ rung (coi là nút), B tự do, dài 25 cm, v = 4 m/s. a) Tìm công thức các tần số có sóng dừng. b) Với f từ 30 Hz đến 50 Hz, những tần số nào cho sóng dừng?
> a) L = (2n + 1)λ/4 nên f = (2n + 1)v/(4L) = 4(2n + 1) Hz.<br>b) 30 ≤ 4(2n + 1) ≤ 50 nên 7,5 ≤ 2n + 1 ≤ 12,5: 2n + 1 = 9 hoặc 11. f = 36 Hz và 44 Hz.
?tl Hãy giải thích vì sao khi rót nước vào bình cao thành hẹp, tiếng nước càng lúc càng cao. Ước tính tần số âm trầm nhất khi cột khí còn 17 cm (v = 340 m/s).
> Cột khí phía trên mặt nước là ống kín một đầu (mặt nước), hở một đầu. Nước dâng làm cột khí ngắn dần, bước sóng của sóng dừng λ = 4L giảm, tần số tăng nên âm cao dần.<br>f = 340 : (4·0,17) = 500 Hz.
""")
