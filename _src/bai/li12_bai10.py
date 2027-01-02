from li12 import bai
B = bai(10, "Định luật Charles", "🎐", """
🎚️ | Quá trình đẳng áp | Áp suất được giữ không đổi
🎐 | Định luật Charles | V/T = hằng số
❄️ | Độ không tuyệt đối | Ý nghĩa từ đồ thị V theo nhiệt độ
📈 | Đường đẳng áp | Đường thẳng có phần kéo dài qua gốc tọa độ V–T
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Sự nở của khí khi áp suất không đổi
{{do_thi2([(DO, "", [(0, 273), (200, 473)]), (XAM, "", [(-273, 0), (0, 273)], "4 4")], "t (°C)", "V (cm³)", (-300, 200, 100), (0, 500, 100))}}
: a) Quá trình đẳng áp là quá trình biến đổi trạng thái của một khối khí xác định khi [[áp suất|nhiệt độ|thể tích]] được giữ không đổi.
: b) Khi áp suất không đổi, thể tích khí [[tăng đều theo nhiệt độ|giảm theo nhiệt độ|không phụ thuộc nhiệt độ]]: V = V₀(1 + αt), với α = [[1/273|273|1/100]] (1/độ) cho mọi chất khí.
: c) Kéo dài đồ thị, đường thẳng cắt trục nhiệt độ tại khoảng [[−273 °C|0 °C|−100 °C]]. Đó là [[độ không tuyệt đối|nhiệt độ đông đặc của khí|nhiệt độ phòng]].
@ Hoạt động 2. Định luật Charles
: a) Thay t = T − 273 vào V = V₀(1 + t/273), ta được V = [[V₀T/273|V₀ + T|273V₀/T]].
: b) Khi áp suất của một khối khí xác định không đổi thì thể tích của khí [[tỉ lệ thuận|tỉ lệ nghịch]] với [[nhiệt độ tuyệt đối|nhiệt độ Celsius]] của nó.
: c) Biểu thức: V/T = hằng số, hay V₁/T₁ = [[V₂/T₂|T₂/V₂|V₂T₂]].
: d) Khí ở 27 °C có thể tích 3 lít. Nung đẳng áp đến 127 °C thì thể tích là [[4 lít|14,1 lít|2,25 lít]]. ## 3*400/300==4
@ Hoạt động 3. Đường đẳng áp
{{do_thi2([(DO, "p₁", [(0, 0), (500, 5)]), (XA, "p₂", [(0, 0), (500, 2.5)])], "T (K)", "V (lít)", (0, 600, 100), (0, 6, 1))}}
: a) Trong hệ tọa độ V–T, đường đẳng áp là đường thẳng có phần kéo dài đi qua [[gốc tọa độ|điểm 273 K]].
: b) Hai đường ứng với cùng một lượng khí. Ở cùng nhiệt độ, thể tích ở p₁ lớn hơn nên p₁ [[nhỏ hơn|lớn hơn|bằng]] p₂.
: c) Ở hình trên, tại cùng nhiệt độ V₁ = 2V₂ nên p₂ = [[2p₁|p₁/2|4p₁]].
@ Hoạt động 4. Thí nghiệm minh họa
{{bang("Cốc nước | t (°C) | V (ml);;Nước đá | 2 | 27,5;;Nước ấm | 40 | 31,3;;Nước nóng | 80 | 35,3")}}
Nhúng xilanh có pit-tông di chuyển tự do vào các cốc nước, chờ ổn định rồi đọc thể tích.
: a) Có thể coi áp suất khí trong xilanh không đổi vì pit-tông [[di chuyển tự do, áp suất khí cân bằng với áp suất khí quyển|được giữ cố định]].
: b) Nhiệt độ tuyệt đối của ba lần đo là 275 K, [[313 K|233 K|340 K]] và 353 K.
: c) Tỉ số V/T của ba lần đo đều xấp xỉ [[0,1 ml/K|1 ml/K|0,01 ml/K]]. ## abs(31.3/313-.1)<.001
: d) Kết quả [[phù hợp|không phù hợp]] với định luật Charles.
! khi dùng định luật Charles phải đổi nhiệt độ sang kenvin. Nhiệt độ tăng từ 20 °C lên 40 °C không làm thể tích tăng gấp đôi.
@@ II. Vận dụng
@w Hoạt động 5. Khinh khí cầu
Giải thích vì sao đốt nóng không khí trong khinh khí cầu (hở phía dưới) thì khí cầu bay lên.
> Khí cầu hở nên áp suất không khí bên trong gần bằng áp suất khí quyển. Khi đốt nóng đẳng áp, không khí dãn nở, một phần thoát ra ngoài, khối lượng riêng của không khí bên trong giảm. Trọng lượng của khí cầu (kể cả không khí nóng bên trong) nhỏ hơn lực đẩy Archimedes của không khí lạnh bên ngoài nên khí cầu bay lên.
@w Hoạt động 6. Tính khối lượng riêng
Một lượng khí khối lượng 12 g chiếm thể tích 4 lít ở 7 °C. Đun nóng đẳng áp đến khi khối lượng riêng của khí là 1,2 g/lít. Tính nhiệt độ của khí lúc đó.
> Thể tích lúc sau: V₂ = 12 : 1,2 = 10 lít. T₁ = 280 K. T₂ = T₁V₂/V₁ = 280 · 10 : 4 = 700 K, tức 427 °C.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Quá trình đẳng áp của một khối khí xác định là quá trình trong đó
= áp suất không đổi.
- thể tích không đổi.
- nhiệt độ không đổi.
- khối lượng riêng không đổi.
> Thể tích và nhiệt độ thay đổi, tỉ số V/T không đổi.
? Biểu thức của định luật Charles là
= $\dfrac{V_1}{T_1}=\dfrac{V_2}{T_2}$.
- $V_1T_1=V_2T_2$.
- $p_1V_1=p_2V_2$.
- $\dfrac{V_1}{t_1}=\dfrac{V_2}{t_2}$ với t tính bằng °C.
> T là nhiệt độ tuyệt đối tính bằng kenvin.
? Trong quá trình đẳng áp, khi nhiệt độ tuyệt đối tăng gấp đôi thì thể tích khí
= tăng gấp đôi. 
- giảm một nửa.
- không đổi.
- tăng gấp bốn.
> V tỉ lệ thuận với T.
? Trong hệ tọa độ V–T, đường đẳng áp là
= đường thẳng có phần kéo dài đi qua gốc tọa độ.
- đường hypebol.
- đường thẳng song song với trục T.
- đường thẳng song song với trục V.
> V = hằng số · T.
? Độ không tuyệt đối có giá trị xấp xỉ
= −273 °C.
- 0 °C.
- −100 °C.
- 273 °C.
> Là nhiệt độ mà đường đẳng áp kéo dài cắt trục nhiệt độ.
? Một khối khí ở 27 °C có thể tích 6 lít. Đun đẳng áp đến 77 °C, thể tích là
= 7 lít. ## 6*350/300
- 17,1 lít.
- 5,1 lít.
- 6,5 lít.
> 6 · 350 : 300 = 7 lít.
? Một khối khí thể tích 10 lít ở 127 °C được làm lạnh đẳng áp đến khi thể tích còn 6 lít. Nhiệt độ lúc đó là
= 240 K. ## 400*.6
- 76 K.
- 666 K.
- 300 K.
> 400 · 6 : 10 = 240 K, tức −33 °C.
? Khi làm nóng đẳng áp một lượng khí, mật độ phân tử khí
= giảm.
- tăng.
- không đổi.
- lúc đầu tăng, sau đó giảm.
> Thể tích tăng trong khi số phân tử không đổi.
? Trong thí nghiệm minh họa định luật Charles, pit-tông của xilanh cần
= dịch chuyển được dễ dàng để áp suất khí luôn bằng áp suất bên ngoài.
- giữ chặt để thể tích không đổi.
- ấn mạnh để áp suất tăng.
- tháo ra để khí thoát.
> Bôi dầu để pit-tông trượt nhẹ.
? Nhiệt độ tuyệt đối T và nhiệt độ Celsius t (làm tròn) liên hệ bởi
= T = t + 273.
- T = t − 273.
- T = 273t.
- T = t/273.
> Phải đổi sang T trước khi áp dụng định luật.
? Công thức V = V₀(1 + αt) cho biết ở áp suất không đổi, khi nhiệt độ tăng 1 °C thì thể tích khí tăng thêm
= 1/273 thể tích ở 0 °C.
- 1/100 thể tích ở 0 °C.
- 273 lần thể tích ở 0 °C.
- 1 cm³.
> α = 1/273 cho mọi chất khí (gần đúng).
? Trường hợp nào gần đúng là quá trình đẳng áp?
= Khí trong xilanh thẳng đứng có pit-tông nặng trượt tự do được đun nóng chậm.
- Khí trong bình thép kín được đun nóng.
- Khí trong xilanh được nén chậm ở nhiệt độ không đổi.
- Khí được bơm thêm vào lốp xe.
> Áp suất khí luôn cân bằng với trọng lượng pit-tông và áp suất khí quyển.
? Đồ thị nào KHÔNG biểu diễn quá trình đẳng áp?
= Đường thẳng có phần kéo dài qua gốc tọa độ trong hệ p–T.
- Đường thẳng có phần kéo dài qua gốc tọa độ trong hệ V–T.
- Đường thẳng song song trục V trong hệ p–V (p trên trục tung).
- Đường thẳng song song trục T trong hệ p–T (p trên trục tung).
> Trong hệ p–T đường đi qua gốc tọa độ có áp suất thay đổi.
? Một khối khí có thể tích 2 lít ở 300 K. Ở cùng áp suất, thể tích 3 lít ứng với nhiệt độ
= 450 K. ## 300*1.5
- 200 K.
- 600 K.
- 400 K.
> 300 · 3 : 2 = 450 K.
?ds Xét quá trình đẳng áp của một lượng khí xác định.
+ Thể tích khí tỉ lệ thuận với nhiệt độ tuyệt đối. > Định luật Charles.
- Khi nhiệt độ tăng từ 100 °C lên 200 °C thì thể tích tăng gấp đôi. > 373 K lên 473 K, chỉ tăng khoảng 1,27 lần.
+ Khối lượng riêng của khí tỉ lệ nghịch với nhiệt độ tuyệt đối. > ρ = m/V, V tỉ lệ thuận với T.
- Khi nhiệt độ tăng, khoảng cách trung bình giữa các phân tử giảm. > Thể tích tăng nên khoảng cách tăng.
?ds Hai đường đẳng áp của cùng một lượng khí.{{do_thi2([(DO, "(1)", [(0, 0), (400, 4)]), (XA, "(2)", [(0, 0), (400, 2)])], "T (K)", "V (lít)", (0, 500, 100), (0, 5, 1))}}
+ Ở 300 K, thể tích trên đường (1) là 3 lít. > Đọc đồ thị.
- Áp suất ứng với đường (1) lớn hơn đường (2). > Cùng nhiệt độ, thể tích lớn hơn thì áp suất nhỏ hơn.
+ Áp suất ứng với đường (2) gấp 2 lần đường (1). > Cùng T, V₁ = 2V₂ nên p₂ = 2p₁.
- Ở gần 0 K khí thực vẫn theo đúng đường thẳng này. > Khí thực đã hóa lỏng, phần sát gốc chỉ là đường kéo dài.
?ds Một lượng khí ở 17 °C có thể tích 5,8 lít được đun đẳng áp.
+ Nhiệt độ tuyệt đối ban đầu là 290 K. > 17 + 273. ## 17+273==290
+ Mỗi khi nhiệt độ tăng 1 K, thể tích tăng 0,02 lít. > 5,8 : 290 = 0,02. ## abs(5.8/290-.02)<1e-9
- Ở 67 °C thể tích là 22,9 lít. > 5,8 · 340 : 290 = 6,8 lít. ## abs(5.8*340/290-22.9)<.1
- Để thể tích là 8 lít, nhiệt độ cần là 400 °C. > 8 : 0,02 = 400 K, tức 127 °C.
?tl Phát biểu định luật Charles, viết biểu thức và vẽ dạng đường đẳng áp trong hệ tọa độ V–T.
> Khi áp suất của một khối khí xác định không đổi thì thể tích của khí tỉ lệ thuận với nhiệt độ tuyệt đối của nó: V/T = hằng số, hay V₁/T₁ = V₂/T₂. Đường đẳng áp trong hệ tọa độ V–T là đường thẳng đi lên, phần kéo dài (nét đứt) đi qua gốc tọa độ.
?tl Nêu ý nghĩa của độ không tuyệt đối suy ra từ đồ thị V theo nhiệt độ Celsius.
> Kéo dài các đường đẳng áp của các khí khác nhau đều cắt trục nhiệt độ ở khoảng −273 °C. Nếu khí tuân theo định luật Charles đến nhiệt độ này thì thể tích bằng 0, điều không thể xảy ra. Đó là giới hạn dưới của nhiệt độ, gọi là độ không tuyệt đối (0 K), không thể đạt tới. Khí thực hóa lỏng trước khi tới nhiệt độ này.
# lt | Luyện tập: bài tập định luật Charles | Trung bình | 40
? Đun nóng đẳng áp một khối khí đến 47 °C thì thể tích tăng thêm 10%. Nhiệt độ ban đầu của khí gần bằng
= 17,9 °C. ## 320/1.1-273
- 42,7 °C.
- 28,8 °C.
- 15,0 °C.
> T₁ = 320 : 1,1 ≈ 290,9 K, tức khoảng 17,9 °C.
? Đun nóng đẳng áp một lượng khí từ 27 °C đến 327 °C, thể tích tăng thêm 4 lít. Thể tích ban đầu là
= 4 lít. ## 4/(600/300-1)
- 8 lít.
- 2 lít.
- 0,36 lít.
> V₂ = 2V₁ nên V₁ = 4 lít.
? Không khí ở 0 °C có khối lượng riêng 1,29 kg/m³. Ở cùng áp suất và nhiệt độ 100 °C, khối lượng riêng là
= 0,94 kg/m³. ## 1.29*273/373
- 1,76 kg/m³.
- 0,65 kg/m³.
- 1,29 kg/m³.
> 1,29 · 273 : 373 ≈ 0,94 kg/m³.
? Một khối khí được đun đẳng áp, nhiệt độ tăng thêm 30 K thì thể tích tăng thêm 10% thể tích ban đầu. Nhiệt độ ban đầu là
= 300 K. ## 30/.1
- 330 K.
- 270 K.
- 303 K.
> ΔV/V₁ = ΔT/T₁ = 0,1 nên T₁ = 300 K.
? Một phòng có thể tích 60 m³, nhiệt độ tăng từ 17 °C lên 27 °C, áp suất bằng áp suất khí quyển không đổi. Thể tích không khí (đo ở 27 °C) thoát ra khỏi phòng là
= 2,07 m³. ## 60*300/290-60
- 35,3 m³.
- 1,00 m³.
- 6,00 m³.
> 60 · 300 : 290 ≈ 62,07 m³, thoát ra 2,07 m³.
? Trong đồ thị, khí biến đổi đẳng áp từ trạng thái A đến trạng thái B. Nhiệt độ ở trạng thái B là{{do_thi2([(XAM, "", [(0, 0), (200, 2)], "4 4"), (DO, "", [(200, 2), (500, 5)])], "T (K)", "V (lít)", (0, 600, 100), (0, 6, 1), diem=[(200, 2, "A"), (500, 5, "B")])}}
= 500 K. ## 200*5/2
- 400 K.
- 227 K.
- 600 K.
> Trên đồ thị T ở B là 500 K, phù hợp với 200 · 5 : 2.
? Ống thủy tinh nằm ngang, kín một đầu, có giọt thủy ngân giam cột không khí dài 30 cm ở 27 °C. Khi nhiệt độ tăng đến 47 °C, giọt thủy ngân dịch chuyển
= 2 cm. ## 30*20/300
- 22 cm.
- 4 cm.
- 1 cm.
> Áp suất không đổi: l₂ = 30 · 320 : 300 = 32 cm.
? Làm lạnh đẳng áp một khối khí từ 127 °C xuống 27 °C thì thể tích
= giảm 25%. ## 25
- giảm 79%.
- giảm 75%.
- giảm 33%.
> V₂/V₁ = 300 : 400 = 0,75.
? Một quả bóng bay được nhúng vào nitơ lỏng thì co lại rất nhỏ, để ra ngoài lại phồng như cũ vì
= thể tích khí giảm khi nhiệt độ giảm và tăng trở lại khi nhiệt độ tăng (áp suất gần như không đổi).
- khí trong bóng thoát ra rồi chui vào lại.
- khối lượng khí giảm rồi tăng.
- vỏ bóng bị nitơ hòa tan.
> Với không khí, một phần còn hóa lỏng nên bóng co rất mạnh.
? Khi nhiệt độ tăng từ 32 °C lên 117 °C ở áp suất không đổi, thể tích khí tăng 1,7 lít. Thể tích trước và sau là
= 6,1 lít và 7,8 lít. ## 1.7*305/85
- 1,7 lít và 3,4 lít.
- 0,64 lít và 2,34 lít.
- 7,8 lít và 9,5 lít.
> V₁ = 1,7 · 305 : 85 = 6,1 lít, V₂ = 7,8 lít.
? Cùng một lượng khí, đường đẳng áp p₁ nằm trên đường đẳng áp p₂ trong hệ tọa độ V–T. So sánh áp suất
= p₁ < p₂.
- p₁ > p₂.
- p₁ = p₂.
- không thể so sánh.
> Ở cùng nhiệt độ, V₁ > V₂ nên theo định luật Boyle p₁ < p₂.
?ds Một học sinh làm thí nghiệm minh họa định luật Charles, kết quả:{{bang("t (°C) | 5 | 35 | 65 | 85;;V (ml) | 41,7 | 46,2 | 50,7 | 53,6")}}
+ Tỉ số V/T trung bình khoảng 0,150 ml/K. > 41,7 : 278; 46,2 : 308; 50,7 : 338; 53,6 : 358 đều gần bằng 0,150. ## abs((41.7/278+46.2/308+50.7/338+53.6/358)/4-.15)<.001
+ Ở 50 °C, thể tích khí khoảng 48,5 ml. > 0,150 · 323 ≈ 48,5. ## abs(.15*323-48.5)<.1
- Tỉ số V/t (t tính bằng °C) cũng không đổi. > 41,7 : 5 = 8,34 còn 53,6 : 85 ≈ 0,63.
- Nếu pit-tông bị kẹt ở một lần đo nóng thì V/T của lần đó lớn hơn các lần khác. > Pit-tông kẹt không dịch ra được nên V nhỏ hơn, V/T nhỏ hơn.
?ds Khí trong xilanh thẳng đứng có pit-tông nhẹ, diện tích 50 cm², cột khí cao 20 cm ở 27 °C, áp suất khí quyển 10⁵ Pa. Đun nóng chậm đến 87 °C.
+ Cột khí dài thêm 4 cm. > 20 · 360 : 300 = 24 cm. ## 20*360/300-20==4
+ Khí thực hiện công 20 J. > 10⁵ · 50·10⁻⁴ · 0,04 = 20 J. ## abs(1e5*50e-4*.04-20)<1e-9
- Nếu khí nhận nhiệt 70 J thì nội năng tăng 90 J. > 70 − 20 = 50 J. ## 70-20==90
- Áp suất khí tăng khi đun. > Pit-tông tự do nên áp suất không đổi.
?ds Trong hệ tọa độ V–t (t tính bằng °C), đường đẳng áp của một lượng khí đi qua điểm (0 °C; 2,73 lít).
+ Kéo dài, đường này cắt trục nhiệt độ tại khoảng −273 °C. > Tại đó V = 0.
+ Mỗi khi tăng 1 °C thể tích tăng 0,01 lít. > 2,73 : 273. ## abs(2.73/273-.01)<1e-9
- Ở 100 °C thể tích là 5,46 lít. > 2,73 + 1,00 = 3,73 lít. ## abs(2.73+1-5.46)<.01
- Đường này đi qua gốc tọa độ V–t. > Ở 0 °C thể tích khác 0.
?so Khí ở −3 °C có thể tích 5,4 lít. Đun nóng đẳng áp đến 97 °C, thể tích bằng bao nhiêu lít? | 7.4 | lít
> 5,4 · 370 : 270 = 7,4 lít.
?so Khí ở 20 °C. Phải đun đẳng áp đến bao nhiêu độ C để thể tích tăng gấp 1,5 lần? | 166.5 | °C
> T₂ = 293 · 1,5 = 439,5 K, tức 166,5 °C.
?so Một khối khí giảm thể tích từ 8 lít xuống 5 lít khi làm lạnh đẳng áp từ 47 °C. Nhiệt độ lúc sau bằng bao nhiêu kenvin? | 200 | K
> 320 · 5 : 8 = 200 K.
?so Khí trong xilanh có thể tích 2,5 lít ở 300 K. Nhiệt độ tăng đẳng áp thêm 60 K. Thể tích tăng thêm bao nhiêu lít? | 0.5 | lít
> ΔV = 2,5 · 60 : 300 = 0,5 lít.
# vd | Vận dụng, nâng cao | Nâng cao | 40
? Một khinh khí cầu có thể tích 1000 m³, hở phía dưới. Nhiệt độ bên ngoài 27 °C, khối lượng riêng không khí 1,2 kg/m³. Khi không khí trong khí cầu được đun đến 87 °C, khối lượng không khí trong khí cầu giảm
= 200 kg. ## 1200*(1-300/360)
- 1000 kg.
- 828 kg.
- 120 kg.
> Khối lượng riêng còn 1,2 · 300 : 360 = 1,0 kg/m³, giảm 0,2 · 1000 = 200 kg.
? Khinh khí cầu thể tích 1000 m³ hở phía dưới, chứa không khí nóng khối lượng riêng 1,0 kg/m³, không khí ngoài 1,2 kg/m³. Khối lượng tối đa của vỏ, giỏ và người để khí cầu lơ lửng là
= 200 kg. ## 200
- 1000 kg.
- 1200 kg.
- 100 kg.
> Lực đẩy Archimedes cân bằng trọng lượng không khí nóng và tải: 1200 − 1000 = 200 kg.
? Chai nhựa rỗng đậy kín để trong tủ lạnh một lúc thì bị móp vì
= nhiệt độ giảm làm áp suất khí trong chai giảm, áp suất bên ngoài ép chai nhỏ lại.
- khí trong chai nở ra.
- khối lượng khí trong chai tăng.
- nhựa tự co lại.
> Chai mềm nên co đến khi áp suất trong và ngoài gần bằng nhau, thể tích khí giảm gần như theo định luật Charles.
? Một quả bóng bay chịu được thể tích tối đa 3,3 lít. Ở 27 °C bóng có thể tích 3,0 lít. Coi áp suất trong bóng không đổi, bóng vỡ khi nhiệt độ vượt quá
= 57 °C. ## 330-273
- 29,7 °C.
- 30 °C.
- 87 °C.
> T = 300 · 1,1 = 330 K.
?ds Một bình cầu thể tích 200 cm³ nối với ống nằm ngang dài, tiết diện 0,2 cm², trong ống có giọt thủy ngân ngăn khí. Ở 20 °C giọt thủy ngân ở sát bình.
+ Ở 21 °C khí dãn thêm khoảng 0,68 cm³. > 200 : 293 ≈ 0,683. ## abs(200/293-.683)<.001
+ Giọt thủy ngân dịch chuyển khoảng 3,4 cm khi nhiệt độ tăng 1 °C. > 0,683 : 0,2. ## abs(200/293/.2-3.41)<.01
+ Có thể dùng dụng cụ này làm nhiệt kế nhạy. > Mỗi độ ứng với vài xentimét.
- Dùng ống có tiết diện lớn hơn thì dụng cụ nhạy hơn. > Tiết diện lớn hơn thì giọt thủy ngân dịch ít hơn.
?ds Khí trong động cơ hơi nước dãn đẳng áp ở 8·10⁵ Pa từ 2 lít đến 5 lít.
+ Nhiệt độ tuyệt đối của khí tăng 2,5 lần. > V tỉ lệ thuận với T. ## 5/2==2.5
+ Khí thực hiện công 2400 J. > 8·10⁵ · 3·10⁻³ = 2400 J. ## abs(8e5*3e-3-2400)<1e-6
- Khí tỏa nhiệt ra ngoài trong quá trình này. > Nội năng tăng và khí thực hiện công nên khí nhận nhiệt.
- Nội năng của khí không đổi. > Nhiệt độ tăng nên nội năng tăng.
?so Một khối khí 20 g có thể tích 8 lít ở 27 °C. Đun đẳng áp đến khi khối lượng riêng là 2 g/lít. Nhiệt độ khi đó bằng bao nhiêu độ C? | 102 | °C
> V₂ = 20 : 2 = 10 lít; T₂ = 300 · 10 : 8 = 375 K, tức 102 °C.
?so Phòng khách có 50 m³ không khí ở 32 °C. Bật máy lạnh, nhiệt độ còn 24 °C, áp suất không đổi, phòng không kín. Khối lượng không khí trong phòng tăng bao nhiêu phần trăm (làm tròn đến hàng phần mười)? | round((305/297-1)*100,1) | %
> Khối lượng riêng tỉ lệ nghịch với T: 305 : 297 ≈ 1,027, tăng khoảng 2,7%.
?so Xilanh thẳng đứng chứa khí, pit-tông trượt tự do. Khi nhiệt độ tăng từ 300 K lên 420 K, pit-tông dịch lên 6 cm. Chiều cao cột khí ban đầu bằng bao nhiêu xentimét? | 15 | cm
> Δh/h = 120 : 300 = 0,4 nên h = 6 : 0,4 = 15 cm.
?tl Một học sinh cho rằng có thể dùng vỏ chai nước khoáng, bóng bay, nước nóng và nước đá để minh họa định luật Charles. Hãy mô tả cách làm và giải thích.
> Chụp miệng bóng bay vào miệng chai rỗng rồi nhúng chai vào nước nóng: không khí trong chai nóng lên, dãn nở ở áp suất gần bằng áp suất khí quyển nên bóng phồng lên. Sau đó nhúng chai vào nước đá: khí lạnh đi, thể tích giảm, bóng xẹp và có thể bị hút vào trong chai. Áp suất gần như không đổi vì vỏ bóng mềm, thể tích khí tăng giảm theo nhiệt độ tuyệt đối.
?tl Một xilanh nằm ngang có pit-tông cách nhiệt trượt tự do chia xilanh thành hai phần, mỗi phần dài 30 cm, chứa cùng lượng khí ở 27 °C. Nung nóng phần bên trái thêm 10 °C, làm lạnh phần bên phải đi 10 °C. Hỏi pit-tông dịch chuyển bao nhiêu?
> Khi cân bằng hai phần có cùng áp suất và cùng lượng khí nên V/T bằng nhau: (30 + x)/310 = (30 − x)/290. Suy ra 290(30 + x) = 310(30 − x), 600x = 600, x = 1 cm về phía phần lạnh (bên phải).
""")
