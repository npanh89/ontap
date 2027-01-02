from ly10 import bai
B = bai(8, "Chuyển động biến đổi. Gia tốc", "🏁", """
🏁 | Chuyển động biến đổi | Vận tốc thay đổi theo thời gian
🚀 | Gia tốc | a = Δv/Δt, đơn vị m/s²
↔️ | Dấu của gia tốc | a cùng chiều v: nhanh dần; ngược chiều: chậm dần
🛵 | Vận dụng | Khởi hành, phanh, so sánh các xe
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Chuyển động biến đổi
% Vận tốc không đổi | Vận tốc thay đổi
* Xe đang rời bến :: Vận tốc thay đổi
* Xe đang phanh trước đèn đỏ :: Vận tốc thay đổi
* Xe chạy thẳng, kim tốc kế đứng yên ở 40 km/h :: Vận tốc không đổi
* Quả bóng được ném lên cao :: Vận tốc thay đổi
! chuyển động có vận tốc thay đổi theo thời gian gọi là chuyển động biến đổi.
@ Hoạt động 2. Khái niệm gia tốc
: a) Gia tốc là đại lượng cho biết sự [[thay đổi nhanh hay chậm của vận tốc|nhanh hay chậm của chuyển động|thay đổi của quãng đường]].
: b) $\vec a = \dfrac{\vec v_t - \vec v_0}{\Delta t} =$ [[Δv/Δt|Δd/Δt|Δt/Δv]], là đại lượng [[vectơ|vô hướng]].
: c) Đơn vị của gia tốc là [[m/s²|m/s|m²/s]].
: d) Gia tốc 2 m/s² nghĩa là cứ mỗi giây vận tốc [[thay đổi 2 m/s|bằng 2 m/s|thay đổi 2 m]].
@ Hoạt động 3. Nhanh dần hay chậm dần?
% Nhanh dần | Chậm dần
* v = 5 m/s, a = 2 m/s² :: Nhanh dần
* v = 5 m/s, a = −2 m/s² :: Chậm dần
* v = −5 m/s, a = −2 m/s² :: Nhanh dần
* v = −5 m/s, a = 2 m/s² :: Chậm dần
! gia tốc cùng chiều vận tốc (a·v > 0): nhanh dần; ngược chiều (a·v < 0): chậm dần.
@ Hoạt động 4. Tính gia tốc
Xe máy đang chạy 5 m/s thì tăng tốc, sau 4 s đạt 13 m/s. Sau đó phanh, từ 13 m/s dừng lại trong 5 s. Chọn chiều dương là chiều chuyển động.
: a) Gia tốc khi tăng tốc: [[2 m/s²|3,25 m/s²|8 m/s²]]. ~~ (13-5)/4==2
: b) Gia tốc khi phanh: [[−2,6 m/s²|2,6 m/s²|−13 m/s²]]. ~~ gan(-13/5,-2.6)
@@ II. Luyện tập
@ Bài 1. So sánh khả năng tăng tốc
{{bang("Xe|Từ 0 đến 100 km/h trong;;A|10,0 s;;B|5,0 s;;C|8,0 s")}}
: a) Xe có gia tốc lớn nhất là [[B|A|C]].
: b) Gia tốc trung bình của xe B là [[5,56 m/s²|20 m/s²|2,78 m/s²]]. ~~ gan(100/3.6/5,5.56)
@w Bài 2. Trình bày lời giải
Một vận động viên đua xe đạp giảm tốc độ từ 54 km/h xuống 36 km/h trong 4 s. Tính gia tốc và nêu tính chất chuyển động.
> v₀ = 15 m/s, v = 10 m/s. a = (10 − 15) : 4 = −1,25 m/s². Gia tốc ngược chiều vận tốc nên chuyển động chậm dần. ~~ (10-15)/4==-1.25
@@ III. Vận dụng
@w Bài 3. Đi thang máy
Lúc thang máy bắt đầu đi lên, đang đi đều và sắp dừng lại ở tầng trên, gia tốc của thang có hướng thế nào?
> Chọn chiều dương hướng lên. Bắt đầu đi lên: vận tốc tăng, gia tốc hướng lên. Đi đều: gia tốc bằng 0. Sắp dừng: vận tốc giảm, gia tốc hướng xuống (ngược chiều chuyển động). Vì vậy ta cảm thấy nặng hơn lúc đầu và nhẹ hơn lúc sắp dừng.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Gia tốc là đại lượng đặc trưng cho
= sự thay đổi nhanh hay chậm của vận tốc
- sự nhanh hay chậm của chuyển động ;; quãng đường đi được trong 1 giây ;; hướng chuyển động
> a = Δv/Δt.
? Đơn vị của gia tốc trong hệ SI là
= m/s²
- m/s ;; km/h ;; m·s
> (m/s) chia s.
? Công thức tính gia tốc trung bình là
= $a = \dfrac{v_t - v_0}{\Delta t}$
- $a = \dfrac{s}{\Delta t}$ ;; $a = v\Delta t$ ;; $a = \dfrac{\Delta t}{v_t - v_0}$
> Độ biến thiên vận tốc chia thời gian.
? Vật chuyển động thẳng đều có gia tốc
= bằng 0
- dương ;; âm ;; không xác định
> Vận tốc không đổi.
? Xe tăng tốc từ 2 m/s lên 10 m/s trong 4 s. Gia tốc là
= 2 m/s² ~~ 8/4
- 3 m/s² ;; 2,5 m/s² ;; 32 m/s²
> (10 − 2) : 4.
? Xe đang chạy 12 m/s, phanh và dừng sau 3 s. Gia tốc là
= −4 m/s² ~~ -12/3
- 4 m/s² ;; −36 m/s² ;; 0,25 m/s²
> (0 − 12) : 3.
? Chuyển động chậm dần khi
= gia tốc ngược chiều vận tốc
- gia tốc cùng chiều vận tốc ;; gia tốc bằng 0 ;; gia tốc luôn âm
> Không phải cứ a < 0 là chậm dần.
? Vật có v = −4 m/s và a = −1 m/s² thì
= chuyển động nhanh dần theo chiều âm
- chuyển động chậm dần theo chiều âm ;; đứng yên ;; chuyển động đều
> a và v cùng dấu.
? Gia tốc 3 m/s² cho biết sau mỗi giây
= vận tốc thay đổi 3 m/s
- vật đi được 3 m ;; vận tốc bằng 3 m/s ;; gia tốc tăng 3 m/s²
> Ý nghĩa của gia tốc.
? Chuyển động nào có gia tốc lớn nhất?
= Từ 0 lên 10 m/s trong 1 s
- Từ 0 lên 30 m/s trong 10 s ;; Từ 20 lên 30 m/s trong 5 s ;; Chạy đều 100 m/s
> Lần lượt 10; 3; 2; 0 m/s².
? Câu nào đúng?
= Vật có vận tốc lớn vẫn có thể có gia tốc bằng 0
- Vận tốc lớn thì gia tốc lớn ;; Gia tốc bằng 0 thì vật đứng yên ;; Gia tốc dương thì vật luôn nhanh dần
> Ví dụ máy bay bay thẳng đều.
? Tàu rời ga, sau 1 phút đạt 54 km/h. Gia tốc trung bình là
= 0,25 m/s² ~~ 15/60
- 0,9 m/s² ;; 54 m/s² ;; 15 m/s²
> 15 : 60.
? Vectơ gia tốc có hướng của
= độ biến thiên vận tốc
- vận tốc ban đầu ;; độ dịch chuyển ;; vận tốc lúc sau
> $\vec a = \dfrac{\Delta\vec v}{\Delta t}$.
? Chuyển động có vận tốc thay đổi theo thời gian được gọi là
= chuyển động biến đổi
- chuyển động đều ;; chuyển động tịnh tiến ;; trạng thái cân bằng
> Theo định nghĩa.
? Xe có a = 1,5 m/s², xuất phát từ nghỉ. Sau 6 s vận tốc là
= 9 m/s ~~ 1.5*6
- 4 m/s ;; 7,5 m/s ;; 27 m/s
> Δv = aΔt.
?ds Xét gia tốc.
+ Gia tốc là đại lượng vectơ. > Có hướng của Δv.
- Gia tốc âm thì vật chắc chắn chuyển động chậm dần. > Nếu v cũng âm thì nhanh dần.
+ Khi ném bóng lên, lúc đi lên bóng chuyển động chậm dần. > Gia tốc hướng xuống, ngược chiều vận tốc.
- Ở điểm cao nhất quả bóng có vận tốc bằng 0 nên gia tốc bằng 0. > Gia tốc vẫn là g.
?ds Ô tô đang chạy 20 m/s thì tăng tốc đều, sau 5 s đạt 30 m/s.
+ Độ biến thiên vận tốc là 10 m/s. > 30 − 20.
+ Gia tốc là 2 m/s². > 10 : 5. ~~ 10/5==2
- Sau 3 s đầu tiên vận tốc là 24 m/s. > 20 + 6 = 26 m/s. ~~ 20+2*3==24
+ Gia tốc cùng hướng với vận tốc. > Nhanh dần.
?ds Bảng vận tốc của một xe: {{bang("t (s)|0|1|2|3|4;;v (m/s)|0|3|6|9|9")}}
+ Trong 3 s đầu gia tốc là 3 m/s². > Mỗi giây tăng 3 m/s.
+ Từ giây 3 đến giây 4 gia tốc bằng 0. > Vận tốc không đổi.
- Trong 3 s đầu xe chuyển động thẳng đều. > Vận tốc tăng.
- Gia tốc trung bình trong 4 s là 3 m/s². > 9 : 4 = 2,25 m/s². ~~ 9/4==3
?so Vận tốc tăng từ 6 m/s lên 21 m/s trong 6 s. Tính gia tốc. | 15/6 | m/s²
> 15 : 6 = 2,5 m/s².
?so Xe chạy 18 m/s phanh với gia tốc độ lớn 3 m/s². Sau bao nhiêu giây thì dừng? | 18/3 | s
> 18 : 3 = 6 s.
?tl Nêu định nghĩa, công thức, đơn vị của gia tốc và cách nhận biết chuyển động nhanh dần, chậm dần.
> Gia tốc đặc trưng cho sự thay đổi của vận tốc theo thời gian, $\vec a = \dfrac{\Delta\vec v}{\Delta t}$, đơn vị m/s². Gia tốc cùng chiều vận tốc: nhanh dần; ngược chiều: chậm dần; bằng 0: vận tốc không đổi.
?tl Vì sao dấu của gia tốc phụ thuộc vào việc chọn chiều dương? Cho ví dụ.
> Gia tốc là vectơ, giá trị trên một trục mang dấu dương nếu cùng chiều trục, âm nếu ngược chiều. Ví dụ vật rơi: chọn chiều dương hướng xuống thì a = +g, hướng lên thì a = −g, chuyển động thực không thay đổi.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Quả bóng đập vào tường với vận tốc 10 m/s và bật ngược lại 8 m/s, thời gian chạm 0,05 s. Độ lớn gia tốc trung bình là
= 360 m/s² ~~ 18/.05
- 40 m/s² ;; 200 m/s² ;; 160 m/s²
> Δv = −8 − 10 = −18 m/s.
? Xe A tăng từ 10 lên 15 m/s trong 2 s; xe B tăng từ 20 lên 26 m/s trong 3 s. So sánh gia tốc:
= xe A lớn hơn (2,5 so với 2 m/s²) ~~ 2.5
- xe B lớn hơn vì vận tốc lớn hơn ;; bằng nhau ;; xe B lớn hơn vì Δv lớn hơn
> 5 : 2 và 6 : 3.
? Đồ thị vận tốc – thời gian như hình. Gia tốc của vật trong 4 s đầu là
{{dt([("x","",[(0,4),(4,12),(8,12)])],"t (s)","v (m/s)",(0,8,2),(0,16,4))}}
= 2 m/s² ~~ 8/4
- 3 m/s² ;; 1,5 m/s² ;; 0 m/s²
> (12 − 4) : 4.
? Máy bay hạ cánh với 75 m/s, dừng sau 25 s. Gia tốc trung bình là
= −3 m/s² ~~ -75/25
- 3 m/s² ;; −0,33 m/s² ;; −50 m/s²
> −75 : 25.
? Tốc độ tăng từ 0 đến 108 km/h hết 12 s. Gia tốc trung bình là
= 2,5 m/s² ~~ 30/12
- 9 m/s² ;; 0,4 m/s² ;; 36 m/s²
> 108 km/h = 30 m/s.
? Một vật có vận tốc đổi từ 6 m/s theo chiều dương sang 4 m/s theo chiều âm trong 5 s. Gia tốc trung bình là
= −2 m/s² ~~ (-4-6)/5
- −0,4 m/s² ;; 2 m/s² ;; 0,4 m/s²
> −10 : 5.
? Viên đạn rời nòng súng dài với tốc độ 800 m/s sau 0,002 s. Gia tốc trung bình trong nòng là
= 400 000 m/s² ~~ 800/.002
- 1 600 m/s² ;; 400 m/s² ;; 1,6 m/s²
> 800 : 0,002.
? Xe điện có a = 0,5 m/s², muốn tăng từ 18 km/h lên 54 km/h cần
= 20 s ~~ 10/.5
- 72 s ;; 5 s ;; 36 s
> Δv = 15 − 5 = 10 m/s.
? Xe chạy đều trên đường tròn. Gia tốc của xe
= khác 0 vì hướng vận tốc thay đổi
- bằng 0 vì tốc độ không đổi ;; cùng hướng vận tốc ;; luôn âm
> Vận tốc là vectơ.
? Một xe có a = −2 m/s², v₀ = 10 m/s. Lúc t = 7 s (gia tốc vẫn giữ nguyên), vận tốc là
= −4 m/s ~~ 10-14
- 4 m/s ;; 0 m/s ;; −14 m/s
> Vật dừng ở t = 5 s rồi chuyển động ngược lại.
?ds Hai xe cùng xuất phát từ nghỉ: xe 1 đạt 12 m/s sau 6 s, xe 2 đạt 15 m/s sau 10 s.
+ Gia tốc xe 1 là 2 m/s². > 12 : 6.
+ Gia tốc xe 2 là 1,5 m/s². > 15 : 10.
- Xe 2 tăng tốc mạnh hơn vì đạt vận tốc lớn hơn. > Xe 1 có gia tốc lớn hơn.
+ Sau 4 s, xe 1 nhanh hơn xe 2 là 2 m/s. > 8 − 6. ~~ 2*4-1.5*4==2
?ds Đồ thị v – t của thang máy (chiều dương hướng lên):
{{dt([("x","",[(0,0),(2,3),(8,3),(10,0)])],"t (s)","v (m/s)",(0,10,2),(0,4,1))}}
+ Trong 2 s đầu gia tốc là 1,5 m/s². > 3 : 2. ~~ 3/2==1.5
+ Từ 2 s đến 8 s thang chuyển động đều. > v không đổi.
- Trong 2 s cuối thang đi xuống. > v vẫn dương: thang đi lên chậm dần.
+ Trong 2 s cuối gia tốc là −1,5 m/s². > −3 : 2. ~~ -3/2==-1.5
?so Xe tăng tốc từ 36 km/h lên 90 km/h trong 6 s. Tính gia tốc. | 15/6 | m/s²
> (25 − 10) : 6 = 2,5 m/s².
?so Vật có a = −4 m/s², v₀ = 14 m/s. Tính vận tốc sau 2 s. | 14-8 | m/s
> 14 − 8 = 6 m/s.
?so Con báo tăng từ 0 lên 27 m/s với gia tốc 9 m/s². Mất bao nhiêu giây? | 27/9 | s
> 27 : 9 = 3 s.
?so Bóng rơi chạm đất với 6 m/s, nảy lên 4 m/s, gia tốc trung bình trong lúc chạm đất có độ lớn 500 m/s². Tính thời gian chạm đất theo ms. | 10/500*1000 | ms
> Δv = 10 m/s; t = 10 : 500 = 0,02 s = 20 ms.
?tl Đề xuất cách đo gia tốc trung bình của xe máy khi khởi hành chỉ bằng điện thoại quay mặt đồng hồ tốc độ.
> Quay video mặt tốc kế khi xe bắt đầu chạy trên đường thẳng, an toàn. Chọn hai thời điểm t₁, t₂ trên video, đọc tốc độ v₁, v₂, đổi ra m/s, tính a = (v₂ − v₁)/(t₂ − t₁). Người ngồi sau quay, người lái không dùng điện thoại; lặp lại nhiều lần.
?tl Một xe buýt chạy theo bốn giai đoạn: tăng tốc từ 0 đến 12 m/s trong 8 s; chạy đều 20 s; giảm về 6 m/s trong 3 s; dừng hẳn sau 4 s nữa. Tính gia tốc mỗi giai đoạn.
> 1: 12 : 8 = 1,5 m/s². 2: 0. 3: (6 − 12) : 3 = −2 m/s². 4: −6 : 4 = −1,5 m/s².
# nc | Bài tập vận dụng | Nâng cao | 30
? Xe đang chạy về phía đông 10 m/s, sau 5 s chạy về phía bắc 10 m/s. Độ lớn gia tốc trung bình là
= 2,83 m/s² ~~ 10*sqrt(2)/5
- 0 m/s² ;; 4 m/s² ;; 2 m/s²
> Δv = 10√2 ≈ 14,1 m/s.
? Gia tốc tối đa người ngồi xe chịu được khi có dây an toàn là 300 m/s². Xe đang chạy 54 km/h, thời gian dừng tối thiểu là
= 0,05 s ~~ 15/300
- 0,18 s ;; 5 s ;; 0,5 s
> 15 : 300.
? Vật có v = 2t² (m/s, t tính bằng s). Gia tốc trung bình từ t = 1 s đến t = 2 s là
= 6 m/s² ~~ 8-2
- 4 m/s² ;; 8 m/s² ;; 2 m/s²
> (8 − 2) : 1.
? Xe 1 và xe 2 có đồ thị v – t cắt nhau tại t = 5 s. Tại thời điểm đó hai xe
= có cùng vận tốc
- gặp nhau ;; có cùng gia tốc ;; có cùng độ dịch chuyển
> Khác với đồ thị d – t.
?ds Gia tốc kế điện thoại đặt trong thang máy đi lên ghi: 0–1,5 s: +1,2 m/s²; 1,5–6 s: 0; 6–7,5 s: −1,2 m/s² (chiều dương hướng lên, đã trừ g).
+ Vận tốc khi chạy đều là 1,8 m/s. > 1,2 · 1,5. ~~ gan(1.2*1.5,1.8)
+ Thang dừng lại lúc 7,5 s. > 1,8 − 1,2 · 1,5 = 0. ~~ gan(1.8,1.2*1.5)
- Từ 1,5 s đến 6 s thang đứng yên. > Chuyển động đều 1,8 m/s.
+ Lúc 6,5 s vận tốc là 1,2 m/s. > 1,8 − 1,2 · 0,5. ~~ gan(1.8-.6,1.2)
?so Xe A đang chạy 15 m/s có a = 1 m/s², xe B đang chạy 5 m/s có a = 3 m/s² cùng chiều. Sau bao nhiêu giây hai xe có cùng vận tốc? | 10/2 | s
> 15 + t = 5 + 3t, t = 5 s.
?so Một xe phanh hai đoạn: 3 s đầu a = −2 m/s², sau đó a = −4 m/s² đến khi dừng sau 2 s nữa. Tính vận tốc ban đầu. | 6+8 | m/s
> v₀ = 2 · 3 + 4 · 2 = 14 m/s.
?tl Nhà sản xuất quảng cáo "xe tăng tốc 0–100 km/h trong 3,2 s". Tính gia tốc trung bình và so với g = 9,8 m/s². Người ngồi sẽ cảm thấy gì?
> a = 27,8 : 3,2 ≈ 8,7 m/s² ≈ 0,89g. Người ngồi cảm thấy bị ép mạnh vào lưng ghế: ghế phải đẩy người với lực gần bằng trọng lượng của họ để tăng tốc cùng xe. ~~ gan(100/3.6/3.2,8.68) and gan(8.68/9.8,.886)
?tl "Gia tốc lớn mới nguy hiểm, vận tốc lớn không nguy hiểm." Em hãy bình luận dựa trên ví dụ máy bay và tai nạn xe.
> Ngồi trên máy bay bay đều 900 km/h ta vẫn bình thường vì gia tốc bằng 0. Khi xe va chạm, vận tốc giảm về 0 trong vài phần trăm giây, gia tốc rất lớn, lực tác dụng lên người rất lớn gây chấn thương. Tuy vậy vận tốc lớn làm độ biến thiên vận tốc khi va chạm lớn nên gián tiếp gây gia tốc lớn; vì thế vẫn phải giới hạn tốc độ.
""")
