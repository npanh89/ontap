from ly10 import bai
B = bai(22, "Thực hành: Tổng hợp lực", "🔬", """
🔬 | Tổng hợp hai lực đồng quy | Hai lực kế kéo dây cao su, thay bằng một lực kế
📏 | Dựng hình bình hành | So sánh đường chéo với hợp lực đo được
⚖️ | Tổng hợp hai lực song song | F = F₁ + F₂; F₁/F₂ = d₂/d₁
✍️ | Xử lí kết quả | So sánh lí thuyết và thí nghiệm, sai số
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Tổng hợp hai lực đồng quy: dụng cụ
% Gắn các dụng cụ | Đo lực | Đo góc | Điểm đặt chung của lực
* Bảng thép và các đế nam châm :: Gắn các dụng cụ
* Hai lực kế :: Đo lực
* Thước đo góc :: Đo góc
* Nút buộc giữa dây cao su và hai dây chỉ :: Điểm đặt chung của lực
@ Hoạt động 2. Các bước thí nghiệm với hai lực đồng quy
% Bước 1 | Bước 2 | Bước 3 | Bước 4
* Kéo dây cao su bằng hai lực kế theo hai phương, đánh dấu vị trí A của nút buộc :: Bước 1
* Ghi số chỉ F₁, F₂ và phương của hai lực (góc α) :: Bước 2
* Chỉ dùng một lực kế kéo nút buộc về đúng vị trí A, ghi số chỉ F và phương của lực :: Bước 3
* Vẽ hình bình hành từ F₁, F₂ theo tỉ lệ, so sánh đường chéo với F :: Bước 4
: Phải kéo nút buộc về đúng vị trí A để lực của một lực kế có [[tác dụng giống hệt|độ lớn gấp đôi|hướng ngược lại]] so với hai lực ban đầu, nghĩa là nó chính là [[hợp lực|phản lực|trọng lực]].
@ Hoạt động 3. Xử lí một lần đo (minh họa)
{{bang("F₁ (N)|F₂ (N)|Góc α|F đo được (N);;3,0|4,0|90°|4,9")}}
: a) Theo quy tắc hình bình hành: F = [[5,0 N|7,0 N|1,0 N]]. ~~ hypot(3,4)==5
: b) Kết quả đo lệch so với tính toán khoảng [[2%|20%|0,2%]]. ~~ gan(.1/5,.02)
: c) Trong phạm vi sai số, quy tắc hình bình hành [[được nghiệm đúng|không đúng]].
@ Hoạt động 4. Tổng hợp hai lực song song cùng chiều
Thanh nhẹ nằm ngang treo bằng hai lò xo, hai nhóm quả nặng treo tại A và B.{{don(10,"2,-,46,F₁,d 8,-,30,F₂,x 4.4,-,76,F,t",4.4)}}
: a) Đánh dấu vị trí thanh, sau đó treo tất cả quả nặng vào một điểm O sao cho thanh [[trở về đúng vị trí đã đánh dấu|nghiêng hẳn sang một bên]].
: b) Kết quả: hợp lực song song, cùng chiều với hai lực, độ lớn F = [[F₁ + F₂|F₁ − F₂|F₁·F₂]].
: c) Giá của hợp lực chia khoảng cách giữa hai giá theo tỉ lệ $\dfrac{F_1}{F_2} =$ [[d₂/d₁|d₁/d₂|d₁·d₂]] (chia trong), điểm O gần với lực [[lớn hơn|nhỏ hơn]].
@@ II. Luyện tập
@ Bài 1. Tính vị trí hợp lực
Treo 6 quả nặng tại A và 4 quả nặng tại B, mỗi quả nặng 0,5 N, AB = 30 cm.
: a) F₁ = [[3 N|6 N|2 N]], F₂ = [[2 N|4 N|3 N]], F = [[5 N|10 N|1 N]]. ~~ 6*.5==3 and 4*.5==2
: b) Hợp lực đặt cách A [[12 cm|18 cm|15 cm]]. ~~ 30*4/10==12
@w Bài 2. Nhận xét kết quả
Ba lần đo với hai lực song song (F₁ = 2 N, F₂ = 3 N, AB = 25 cm) được khoảng cách từ A đến hợp lực là 14,8 cm; 15,1 cm; 15,4 cm. Tính giá trị trung bình, sai số trung bình và so với lí thuyết.
> Trung bình: 15,1 cm; các độ lệch 0,3; 0; 0,3, trung bình 0,2 cm. Kết quả OA = 15,1 ± 0,2 cm.<br>Lí thuyết: d₁ = 25 · 3 : 5 = 15 cm, nằm trong khoảng sai số nên quy tắc được nghiệm đúng. ~~ gan((14.8+15.1+15.4)/3,15.1,1e-6) and 25*3/5==15
@@ III. Vận dụng
@w Bài 3. Phương án khác
Đề xuất một phương án kiểm tra quy tắc hình bình hành dùng ròng rọc, dây chỉ và các quả cân.
> Buộc ba sợi dây vào một vòng nhỏ. Hai dây vắt qua hai ròng rọc gắn trên bảng, đầu treo các quả cân P₁, P₂; dây thứ ba treo thẳng đứng quả cân P₃. Khi vòng đứng yên, đánh dấu phương ba dây lên giấy. Vẽ P₁, P₂ theo tỉ lệ, dựng hình bình hành; đường chéo phải thẳng đứng hướng lên và có độ lớn bằng P₃.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Trong thí nghiệm tổng hợp hai lực đồng quy, lực thay thế hai lực F₁, F₂ được xác định bằng cách
= dùng một lực kế kéo nút buộc về đúng vị trí ban đầu
- cộng số chỉ hai lực kế ;; lấy số chỉ lực kế lớn hơn ;; tháo cả hai lực kế
> Tác dụng phải giống hệt hai lực ban đầu.
? Dụng cụ nào <b>không</b> cần trong thí nghiệm tổng hợp hai lực đồng quy?
= Đồng hồ bấm giây
- Lực kế ;; Thước đo góc ;; Dây cao su
> Không đo thời gian.
? Hai lực song song cùng chiều F₁, F₂ có hợp lực với độ lớn
= F₁ + F₂
- F₁ − F₂ ;; F₁ · F₂ ;; √(F₁² + F₂²)
> Song song, cùng chiều với hai lực.
? Giá của hợp lực hai lực song song cùng chiều
= nằm giữa hai lực, gần lực lớn hơn
- nằm giữa hai lực, gần lực nhỏ hơn ;; nằm ngoài hai lực ;; trùng với giá của lực lớn hơn
> F₁/F₂ = d₂/d₁.
? Trước khi đo cần
= kiểm tra và chỉnh kim lực kế về vạch 0
- kéo lực kế quá giới hạn đo ;; bôi dầu vào lực kế ;; tháo lò xo của lực kế
> Tránh sai số hệ thống.
? Khi kéo hai lực kế, các dây và lực kế cần
= nằm trong mặt phẳng song song với bảng
- vuông góc với bảng ;; chùng xuống ;; quấn vào nhau
> Để hai lực đồng quy, đồng phẳng.
? Hai lực kế chỉ 2,0 N và 1,5 N, hai dây vuông góc nhau. Hợp lực theo lí thuyết là
= 2,5 N ~~ hypot(2,1.5)
- 3,5 N ;; 0,5 N ;; 1,75 N
> √(4 + 2,25).
? Treo 3 N tại A và 1 N tại B trên thanh nhẹ, AB = 40 cm. Hợp lực cách A
= 10 cm ~~ 40/4
- 30 cm ;; 20 cm ;; 13,3 cm
> d₁ = 40 · 1 : 4.
? Lực kế có độ chia nhỏ nhất 0,1 N. Sai số dụng cụ thường lấy là
= 0,05 N ~~ .05
- 0,5 N ;; 1 N ;; 0,005 N
> Nửa độ chia nhỏ nhất.
? Đo hợp lực ba lần được 3,4 N; 3,5 N; 3,6 N. Giá trị trung bình là
= 3,5 N ~~ 10.5/3
- 3,4 N ;; 3,6 N ;; 10,5 N
> Tổng 10,5 : 3.
? Mục đích đánh dấu vị trí A của nút buộc là
= bảo đảm lực thay thế gây tác dụng giống hệt hai lực thành phần
- đo chiều dài dây cao su ;; xác định trọng tâm bảng ;; tính khối lượng dây
> Dây cao su dãn cùng độ dài, cùng phương.
? Khi vẽ hình bình hành với tỉ lệ 1 cm ứng với 0,5 N, lực 3 N được vẽ dài
= 6 cm ~~ 3/.5
- 1,5 cm ;; 3 cm ;; 3,5 cm
> 3 : 0,5.
? Đường chéo đo được 7,2 cm với tỉ lệ 1 cm ứng với 0,5 N. Hợp lực là
= 3,6 N ~~ 7.2*.5
- 14,4 N ;; 7,2 N ;; 3,1 N
> 7,2 · 0,5.
? Trong thí nghiệm hai lực song song, thanh kim loại được treo bằng hai lò xo để
= nhận biết thanh trở về đúng vị trí cũ khi thay hai lực bằng một lực
- đo thời gian dao động ;; tăng trọng lượng của thanh ;; giữ thanh quay tròn
> Độ dãn hai lò xo như cũ chứng tỏ tác dụng giống hệt.
? Nguyên nhân gây sai số trong thí nghiệm là
= ma sát ở lực kế, đọc số chỉ không vuông góc, đánh dấu phương lực chưa chuẩn
- màu của bảng thép ;; khối lượng riêng của dây chỉ ;; nhiệt độ phòng thay đổi 1 °C
> Các nguyên nhân còn lại không đáng kể.
?ds Xét thí nghiệm tổng hợp hai lực đồng quy.
+ Phương của hai lực là phương của hai dây kéo. > Đánh dấu lên giấy theo dây.
- Khi thay bằng một lực kế, chỉ cần nút buộc ở cách điểm cố định cùng khoảng cách, không cần đúng vị trí A. > Phải đúng cả phương và độ dãn.
+ Nên lặp lại với nhiều cặp lực và góc khác nhau. > Kết luận đáng tin hơn.
- Hợp lực đo được luôn bằng tổng số chỉ hai lực kế. > Chỉ đúng khi hai lực cùng chiều.
?ds Treo hai vật 4 N tại A và 2 N tại B, AB = 36 cm, thanh nhẹ.
+ Hợp lực là 6 N. > 4 + 2.
+ Hợp lực cách A 12 cm. > 36 · 2 : 6. ~~ 36*2/6==12
- Hợp lực cách B 12 cm. > Cách B 24 cm. ~~ 36*4/6==12
+ Có thể thay hai vật bằng một vật 6 N treo tại điểm đó. > Tác dụng giống hệt.
?ds Một nhóm đo F₁ = 2,0 N, F₂ = 2,0 N, góc 60°, hợp lực đo được 3,4 N.
+ Hợp lực theo lí thuyết khoảng 3,46 N. > 4 · cos 30°. ~~ gan(4*cd(30),3.46)
+ Độ lệch tỉ đối khoảng 2%. > 0,06 : 3,46. ~~ gan((3.464-3.4)/3.464,.0185)
- Vì hai giá trị khác nhau nên quy tắc hình bình hành sai. > Chênh lệch nằm trong phạm vi sai số.
- Hợp lực nằm trùng phương của F₁. > Nằm trên đường phân giác.
?so Treo 5 quả nặng tại A và 3 quả nặng tại B, mỗi quả 0,5 N. Tính hợp lực. | 4 | N
> 8 · 0,5 = 4 N.
?so Với câu trên, AB = 32 cm. Hợp lực đặt cách A bao nhiêu cm? | 12 | cm
> 32 · 3 : 8 = 12 cm.
?tl Nêu các bước tiến hành thí nghiệm tổng hợp hai lực đồng quy.
> Gắn bảng, treo dây cao su. Dùng hai lực kế kéo dây, đánh dấu vị trí A của nút, phương hai dây, đọc F₁, F₂. Thay bằng một lực kế kéo nút về đúng A, đánh dấu phương, đọc F. Vẽ hình bình hành theo tỉ lệ, so sánh độ lớn và phương đường chéo với F. Lặp lại với các cặp lực khác.
?tl Nêu quy tắc hợp hai lực song song cùng chiều.
> Hợp lực song song, cùng chiều với hai lực, độ lớn F = F₁ + F₂. Giá của hợp lực nằm trong mặt phẳng chứa hai lực, chia trong khoảng cách giữa hai giá theo tỉ lệ nghịch: F₁/F₂ = d₂/d₁.
# lt | Luyện tập tổng hợp | Trung bình | 35
? Hai lực kế chỉ 3,0 N và 5,0 N, góc giữa hai dây 60°. Hợp lực theo lí thuyết là
= 7,0 N ~~ sqrt(9+25+15)
- 8,0 N ;; 5,8 N ;; 4,0 N
> √(9 + 25 + 15).
? Nếu một lực kế kéo lệch khỏi mặt phẳng của bảng thì kết quả
= sai vì hai lực không còn nằm trong mặt phẳng đang khảo sát
- không bị ảnh hưởng ;; luôn đúng hơn ;; hợp lực bằng 0
> Số chỉ lực kế gồm cả thành phần vuông góc với bảng.
? Hai người khiêng thùng hàng 800 N bằng đòn dài 1,6 m, thùng cách người A 0,6 m. Người A chịu lực
= 500 N ~~ 800*1/1.6
- 300 N ;; 400 N ;; 600 N
> F<sub>A</sub> · 0,6 = F<sub>B</sub> · 1,0.
? Thanh AB dài 60 cm, hợp lực của hai lực song song cùng chiều tại A và B đặt cách A 20 cm, độ lớn 9 N. Lực tại A là
= 6 N ~~ 9*40/60
- 3 N ;; 4,5 N ;; 9 N
> F₁/F₂ = 40/20 = 2.
? Kết quả các lần đo hợp lực: 4,9 N; 5,1 N; 5,0 N; 5,0 N. Sai số tuyệt đối trung bình là
= 0,05 N ~~ .2/4
- 0,1 N ;; 0,2 N ;; 0 N
> (0,1 + 0,1 + 0 + 0) : 4.
? Kết quả đo F = 5,0 N, sai số trung bình 0,05 N, sai số dụng cụ 0,05 N. Cách viết đúng là
= F = 5,0 ± 0,1 (N)
- F = 5,0 ± 0,05 (N) ;; F = 5 ± 1 (N) ;; F = 5,00 (N)
> ΔF = 0,05 + 0,05.
? Nếu thanh trong thí nghiệm hai lực song song có trọng lượng đáng kể thì
= không ảnh hưởng vì thanh vẫn nằm đó trong cả hai lần treo
- kết quả sai hoàn toàn ;; phải cộng thêm trọng lượng thanh vào hợp lực ;; thanh không thể cân bằng
> Chỉ so sánh tác dụng của các quả nặng ở cùng vị trí thanh.
? Góc giữa hai dây tăng dần, giữ hai số chỉ lực kế không đổi thì hợp lực
= giảm
- tăng ;; không đổi ;; bằng tổng hai lực
> Theo quy tắc hình bình hành.
? Hai lực đồng quy F₁ = F₂ = 4 N, hợp lực đo được 4 N. Góc giữa hai dây khoảng
= 120° ~~ 120
- 60° ;; 90° ;; 30°
> 8 cos(α/2) = 4.
? Treo vật 6 N tại điểm C trên thanh nhẹ AB dài 50 cm, CA = 20 cm. Hai lò xo ở A, B chịu lực lần lượt là
= 3,6 N và 2,4 N ~~ 6*30/50
- 2,4 N và 3,6 N ;; 3 N và 3 N ;; 4 N và 2 N
> Điểm treo gần A hơn nên lò xo ở A chịu lực lớn hơn. ~~ 6*20/50==2.4
?ds Số liệu bốn lần đo: {{bang("Lần|F₁ (N)|F₂ (N)|α|F đo (N);;1|2,0|2,0|90°|2,8;;2|3,0|2,0|0°|5,0;;3|3,0|4,0|90°|5,1;;4|3,0|3,0|120°|3,6")}}
+ Lần 1 phù hợp với lí thuyết. > 2,83 N. ~~ gan(hypot(2,2),2.83)
+ Lần 2 hai lực cùng chiều. > 3 + 2 = 5.
+ Lần 3 lệch khoảng 2%. > 0,1 : 5. ~~ .1/5==.02
- Lần 4 phù hợp tốt với lí thuyết. > Lí thuyết 3,0 N, lệch 20%, cần đo lại. ~~ gan(3.6,3,.05)
?ds Gánh hàng bằng đòn dài 1,2 m, hai thúng nặng 250 N và 150 N, bỏ qua trọng lượng đòn.
+ Vai chịu lực 400 N. > 250 + 150.
+ Vai đặt cách thúng 250 N một đoạn 0,45 m. > 1,2 · 150 : 400. ~~ gan(1.2*150/400,.45)
- Vai đặt ở chính giữa thì đòn cân bằng. > Chỉ khi hai thúng nặng như nhau.
+ Nếu chuyển 50 N từ thúng nặng sang thúng nhẹ thì vai đặt ở giữa. > Mỗi bên 200 N.
?so Hai lực vuông góc 1,2 N và 1,6 N. Tính hợp lực theo lí thuyết. | 2 | N
> √(1,44 + 2,56) = 2 N.
?so Hợp lực của hai lực song song cùng chiều là 12 N, một lực 5 N. Tính lực kia. | 7 | N
> 12 − 5 = 7 N.
?so Hai lực song song cùng chiều 2 N và 6 N cách nhau 24 cm. Hợp lực cách lực 6 N bao nhiêu cm? | 6 | cm
> 24 · 2 : 8 = 6 cm.
?so Hợp lực lí thuyết 4,0 N, đo được 3,9 N. Tính độ lệch tỉ đối theo %. | 2.5 | %
> 0,1 : 4,0 = 2,5%.
?tl Một nhóm đo được: F₁ = 2,5 N; F₂ = 3,5 N; α = 60°; F đo 5,1 N; 5,3 N; 5,2 N. Xử lí số liệu và kết luận.
> Trung bình F = 5,2 N, sai số trung bình 0,07 N. Lí thuyết: √(6,25 + 12,25 + 8,75) ≈ 5,22 N. Hai giá trị khác nhau 0,02 N, nhỏ hơn sai số: quy tắc hình bình hành được nghiệm đúng. ~~ gan(sqrt(6.25+12.25+8.75),5.22)
?tl Trong thí nghiệm hai lực song song, nêu cách xác định điểm đặt của lực thay thế và cách kiểm tra lại bằng tính toán.
> Gom tất cả quả nặng vào một móc, trượt móc dọc thanh đến khi thanh về đúng vị trí đã đánh dấu; điểm đó là O. Đo OA, OB. Kiểm tra F₁ · OA ≈ F₂ · OB.
# nc | Bài tập vận dụng | Nâng cao | 30
? Tấm ván 240 N bắc qua mương, trọng tâm cách điểm tựa A 2,4 m, cách điểm tựa B 1,2 m. Lực ván ép lên bờ A là
= 80 N ~~ 240*1.2/3.6
- 160 N ;; 120 N ;; 240 N
> 240 · 1,2 : 3,6.
? Ba lực song song cùng chiều 1 N, 2 N, 3 N đặt tại các vạch 0, 10 cm, 20 cm của thanh nhẹ. Hợp lực đặt tại vạch
= 13,3 cm ~~ (20+60)/6
- 10 cm ;; 15 cm ;; 20 cm
> (1 · 0 + 2 · 10 + 3 · 20) : 6.
? Ba dây buộc vào một vòng, treo P₁ = 3 N, P₂ = 4 N qua ròng rọc, dây thứ ba treo P₃ = 5 N, vòng đứng yên. Góc giữa hai dây P₁ và P₂ là
= 90° ~~ 90
- 60° ;; 120° ;; 180°
> 3² + 4² = 5².
? Nếu hai lực kế đều bị lệch số 0 thêm 0,2 N (chỉ dư), F₁ và F₂ vuông góc, số chỉ 3,2 N và 4,2 N thì hợp lực thật là
= 5,0 N ~~ hypot(3,4)
- 5,3 N ;; 5,2 N ;; 7,4 N
> Trừ 0,2 N ở mỗi số chỉ.
?ds Dùng ba lực kế kéo một vòng nhỏ đứng yên, số chỉ 2 N, 2 N và F₃.
+ Nếu ba dây tạo với nhau các góc 120° thì F₃ = 2 N. > Ba lực cân bằng.
+ Nếu hai dây 2 N vuông góc thì F₃ khoảng 2,83 N. > 2√2. ~~ gan(2*sqrt(2),2.83)
- F₃ có thể bằng 5 N. > Tối đa 4 N.
+ F₃ luôn ngược hướng với hợp lực của hai lực kia. > Điều kiện cân bằng.
?so Thanh nhẹ AB = 50 cm treo bằng hai lò xo giống nhau tại A và B. Treo vật ở O sao cho lực ở A gấp 4 lần lực ở B. Tính OA (cm). | 10 | cm
> OA = 50 · 1 : 5 = 10 cm.
?so Đòn bẩy có hai lực song song cùng chiều 30 N và 20 N, hợp lực cách lực 30 N là 16 cm. Tính khoảng cách hai lực (cm). | 40 | cm
> d₂ = 30 · 16 : 20 = 24 cm; tổng 40 cm.
?tl Dùng cách hợp hai lực song song để giải thích cách tìm trọng tâm của hệ gồm hai vật nặng khác nhau gắn ở hai đầu một thanh nhẹ.
> Trọng lực của hai vật là hai lực song song cùng chiều; hợp lực của chúng là trọng lực của hệ, điểm đặt là trọng tâm G của hệ. G nằm trên thanh, chia thanh theo m₁ · d₁ = m₂ · d₂, gần vật nặng hơn. Đặt ngón tay ngay dưới G thì hệ nằm cân bằng.
?tl Lập báo cáo ngắn (mục đích, dụng cụ, bảng số liệu, kết luận) cho thí nghiệm kiểm tra quy tắc hợp hai lực song song cùng chiều.
> Mục đích: kiểm tra F = F₁ + F₂ và F₁ · d₁ = F₂ · d₂. Dụng cụ: thanh treo bằng hai lò xo, quả nặng 0,5 N, móc trượt, thước. Bảng gồm các cột: F₁, F₂, AB, d₁ đo (ít nhất 3 lần), d₁ trung bình, sai số, d₁ lí thuyết = AB · F₂/(F₁ + F₂). Kết luận: so sánh d₁ đo và d₁ lí thuyết trong phạm vi sai số, nêu nguyên nhân sai lệch.
""")
