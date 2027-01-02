from li12 import bai
B = bai(9, "Định luật Boyle", "🗜️", """
📊 | Thông số trạng thái | p, V, T của một lượng khí xác định
🌡️ | Quá trình đẳng nhiệt | Nhiệt độ được giữ không đổi
🗜️ | Định luật Boyle | pV = hằng số
📉 | Đường đẳng nhiệt | Một nhánh hypebol trong hệ tọa độ p–V
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Trạng thái và quá trình biến đổi trạng thái
% áp suất p | thể tích V | nhiệt độ T
* Đo bằng áp kế, đơn vị SI là Pa :: áp suất p
* Đọc trên vạch chia của xilanh, đơn vị SI là m³ :: thể tích V
* Đo bằng nhiệt kế, đơn vị SI là K :: nhiệt độ T
: a) Trạng thái của một khối khí xác định được xác định bởi ba thông số [[p, V, T|m, V, T|p, m, T]].
: b) Quá trình đẳng nhiệt là quá trình biến đổi trạng thái của một khối khí xác định trong đó [[nhiệt độ|áp suất|thể tích]] được giữ không đổi.
@ Hoạt động 2. Thí nghiệm khảo sát
{{bang("V (cm³) | 20 | 25 | 30 | 40;;p (10⁵ Pa) | 1,50 | 1,20 | 1,00 | 0,75")}}
: a) Tích pV ở cả bốn lần đo (đơn vị 10⁵ Pa·cm³) bằng [[30|25|40|20]]. ## 1.5*20==25*1.2
: b) Khi thể tích tăng gấp đôi (20 lên 40 cm³), áp suất [[giảm còn một nửa|tăng gấp đôi|không đổi]].
: c) Khi đo phải di chuyển pit-tông [[thật chậm|thật nhanh]] để [[nhiệt độ khí không đổi|áp suất khí không đổi|khối lượng khí tăng]].
@ Hoạt động 3. Định luật Boyle
: a) Khi nhiệt độ của một khối khí xác định không đổi, áp suất gây ra bởi khí [[tỉ lệ nghịch|tỉ lệ thuận]] với thể tích của nó.
: b) Biểu thức: [[pV = hằng số|p/V = hằng số|pT = hằng số]], hay p₁V₁ = [[p₂V₂|p₂/V₂|V₂/p₂]].
: c) Khí ở áp suất 1 atm có thể tích 6 lít. Nén đẳng nhiệt còn 2 lít thì áp suất là [[3 atm|12 atm|0,33 atm]]. ## 1*6/2==3
@ Hoạt động 4. Đường đẳng nhiệt
{{do_thi2([(XA, "", lambda x: 2/max(x, .01)), (DO, "", lambda x: 5/max(x, .01))], "V", "p", (0, 6, 1), (0, 6, 1), diem=[(1, 2, "T₁"), (2, 2.5, "T₂")])}}
: a) Trong hệ tọa độ p–V, đường đẳng nhiệt là [[một nhánh hypebol|đường thẳng qua gốc tọa độ|đường thẳng song song trục V]].
: b) Hai đường trong hình ứng với cùng một lượng khí. Ở cùng thể tích, đường T₂ có áp suất [[lớn hơn|nhỏ hơn]], nên T₂ [[lớn hơn|nhỏ hơn]] T₁.
: c) Nếu vẽ p theo 1/V thì đường đẳng nhiệt là [[đường thẳng có đường kéo dài qua gốc tọa độ|nhánh hypebol|đường tròn]].
! chỉ dùng p₁V₁ = p₂V₂ khi lượng khí không đổi và nhiệt độ không đổi; p và V ở hai vế phải cùng đơn vị.
@@ II. Vận dụng
@w Hoạt động 5. Bọt khí dưới giếng
Một bọt khí nổi từ đáy giếng sâu 6 m lên mặt nước. Khối lượng riêng của nước 1000 kg/m³, g = 9,8 m/s², áp suất khí quyển 1,013·10⁵ Pa. Coi nhiệt độ không đổi. Thể tích bọt khí tăng bao nhiêu lần?
> Áp suất ở đáy giếng: p₁ = 1,013·10⁵ + 1000 · 9,8 · 6 = 1,601·10⁵ Pa. Ở mặt nước p₂ = 1,013·10⁵ Pa. V₂/V₁ = p₁/p₂ ≈ 1,58 lần.
@w Hoạt động 6. Bóp bóng bay
Vì sao khi bóp mạnh một quả bóng bay đã bơm căng cho thể tích nhỏ lại thì bóng dễ nổ?
> Khi bóp, thể tích khí trong bóng giảm trong lúc nhiệt độ gần như không đổi nên áp suất tăng (định luật Boyle). Chênh lệch áp suất trong và ngoài tăng làm vỏ bóng chịu lực căng lớn, vượt quá giới hạn bền thì bóng nổ.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Các thông số xác định trạng thái của một lượng khí xác định là
= áp suất, thể tích, nhiệt độ tuyệt đối.
- áp suất, khối lượng, nhiệt độ.
- thể tích, khối lượng, áp suất.
- khối lượng, nhiệt độ, số mol.
> Với lượng khí xác định, khối lượng không đổi nên không phải thông số biến đổi.
? Quá trình đẳng nhiệt của một khối khí xác định là quá trình trong đó
= nhiệt độ không đổi.
- áp suất không đổi.
- thể tích không đổi.
- khí không trao đổi nhiệt với bên ngoài.
> Trong quá trình đẳng nhiệt, khí vẫn có thể trao đổi nhiệt để giữ nhiệt độ không đổi.
? Biểu thức của định luật Boyle là
= $p_1V_1=p_2V_2$.
- $\dfrac{p_1}{V_1}=\dfrac{p_2}{V_2}$.
- $\dfrac{V_1}{T_1}=\dfrac{V_2}{T_2}$.
- $\dfrac{p_1}{T_1}=\dfrac{p_2}{T_2}$.
> Áp dụng cho lượng khí xác định, nhiệt độ không đổi.
? Trong hệ tọa độ p–V, đường đẳng nhiệt là
= một nhánh của đường hypebol.
- đường thẳng kéo dài đi qua gốc tọa độ.
- đường thẳng song song với trục p.
- đường parabol.
> p = hằng số/V.
? Khi nén đẳng nhiệt một lượng khí để thể tích giảm 3 lần thì áp suất
= tăng 3 lần. ## 3
- giảm 3 lần.
- tăng 9 lần.
- không đổi.
> p tỉ lệ nghịch với V.
? Một lượng khí có thể tích 10 lít ở áp suất 10⁵ Pa. Khi áp suất là 1,25·10⁵ Pa và nhiệt độ không đổi, thể tích là
= 8 lít. ## 10/1.25
- 12,5 lít.
- 10 lít.
- 7,5 lít.
> V₂ = 10⁵ · 10 : (1,25·10⁵) = 8 lít.
? Một khối khí có thể tích 4 lít, áp suất 3 atm. Cho dãn đẳng nhiệt đến 6 lít thì áp suất là
= 2 atm. ## 12/6
- 4,5 atm.
- 1,5 atm.
- 8 atm.
> 3 · 4 : 6 = 2 atm.
? Đơn vị của áp suất trong hệ SI là
= paxcan (Pa).
- atmôtphe (atm).
- milimét thủy ngân (mmHg).
- bar.
> 1 Pa = 1 N/m². Các đơn vị còn lại cũng dùng trong thực tế: 1 atm ≈ 1,013·10⁵ Pa, 1 bar = 10⁵ Pa.
? Trong hệ tọa độ nào đường đẳng nhiệt là đường thẳng có phần kéo dài đi qua gốc tọa độ?
= Trục hoành 1/V, trục tung p.
- Trục hoành V, trục tung p.
- Trục hoành p, trục tung V.
- Trục hoành T, trục tung p.
> p = k · (1/V) là hàm bậc nhất theo 1/V.
? Khi nén đẳng nhiệt, số phân tử khí trong một đơn vị thể tích
= tăng tỉ lệ thuận với áp suất.
- giảm tỉ lệ nghịch với áp suất.
- không đổi.
- tăng theo bình phương áp suất.
> Thể tích giảm bao nhiêu lần thì mật độ phân tử và áp suất tăng bấy nhiêu lần.
? Quá trình nào sau đây gần đúng là đẳng nhiệt?
= Nén chậm khí trong xilanh bằng kim loại đặt trong bể nước lớn.
- Đun nóng khí trong bình kín.
- Nén thật nhanh khí trong bơm.
- Thổi bóng bay rồi phơi nắng.
> Khí có đủ thời gian trao đổi nhiệt với nước nên nhiệt độ hầu như không đổi.
? Với cùng một lượng khí, đường đẳng nhiệt ở nhiệt độ cao hơn trong hệ tọa độ p–V
= nằm phía trên (xa gốc tọa độ hơn) đường ở nhiệt độ thấp hơn.
- nằm phía dưới đường ở nhiệt độ thấp hơn.
- trùng với đường ở nhiệt độ thấp hơn.
- cắt đường ở nhiệt độ thấp hơn.
> Cùng thể tích, nhiệt độ cao hơn thì áp suất lớn hơn.
? Trong thí nghiệm khảo sát định luật Boyle, phải di chuyển pit-tông từ từ để
= nhiệt độ của khí không thay đổi.
- thể tích của khí không thay đổi.
- áp suất của khí không thay đổi.
- khối lượng khí tăng dần.
> Nén nhanh sẽ làm khí nóng lên.
? Thông số nào của một lượng khí xác định KHÔNG đổi trong quá trình đẳng nhiệt?
= Tích của áp suất và thể tích.
- Áp suất.
- Thể tích.
- Khối lượng riêng.
> Khối lượng riêng thay đổi khi thể tích thay đổi.
?ds Một lượng khí được nén đẳng nhiệt từ 9 lít đến 6 lít, áp suất tăng thêm 50 kPa.
+ Áp suất tăng 1,5 lần. > 9 : 6 = 1,5. ## 9/6==1.5
+ Áp suất ban đầu là 100 kPa. > 1,5p = p + 50 nên p = 100 kPa. ## 50/.5==100
- Áp suất lúc sau là 200 kPa. > 150 kPa. ## 100*1.5==200
- Động năng trung bình của phân tử khí tăng. > Nhiệt độ không đổi nên không đổi.
?ds Xét đồ thị hai đường đẳng nhiệt của cùng một lượng khí.{{do_thi2([(XA, "", lambda x: 3/max(x, .01)), (DO, "", lambda x: 6/max(x, .01))], "V (lít)", "p (atm)", (0, 7, 1), (0, 7, 1), diem=[(1, 3, "(1)"), (2, 3, "(2)")])}}
+ Nhiệt độ ứng với đường (2) cao hơn. > Đường (2) xa gốc tọa độ hơn.
+ Ở trạng thái có V = 3 lít trên đường (1), áp suất là 1 atm. > Tích pV của đường (1) là 3. ## 3/3==1
- Tích pV có giá trị như nhau trên hai đường. > Đường (1) là 3, đường (2) là 6 lít·atm.
- Khi đi từ trái sang phải trên đường (1), nhiệt độ khí giảm. > Nhiệt độ không đổi dọc theo đường đẳng nhiệt.
?ds Các nhận định về định luật Boyle.
+ Áp dụng cho một lượng khí xác định. > Khối lượng khí không đổi.
- Áp dụng cho chất lỏng khi nén. > Chỉ cho chất khí.
+ Đúng gần đúng với khí thực ở áp suất không quá lớn. > Khí thực gần với khí lí tưởng.
- Nếu thể tích giảm đi 2 lít thì áp suất luôn tăng thêm 2 atm. > Tỉ lệ nghịch, không phải thay đổi lượng bằng nhau.
?tl Phát biểu định luật Boyle, viết biểu thức và nêu điều kiện áp dụng.
> Khi nhiệt độ của một khối khí xác định không đổi thì áp suất gây ra bởi khí tỉ lệ nghịch với thể tích của nó. Biểu thức pV = hằng số, hay p₁V₁ = p₂V₂. Điều kiện: lượng khí xác định, nhiệt độ không đổi, khí có thể coi là khí lí tưởng.
?tl Trình bày thí nghiệm khảo sát mối liên hệ giữa áp suất và thể tích của một lượng khí ở nhiệt độ không đổi.
> Dụng cụ: xilanh kín có vạch chia, pit-tông, áp kế, nhiệt kế. Lấy một lượng khí vào xilanh, ghi thể tích và áp suất ban đầu. Dịch chuyển pit-tông từ từ đến các vị trí khác nhau, chờ ổn định rồi ghi p và V. Tính tích pV, vẽ đồ thị p theo V (hoặc p theo 1/V). Kết quả: pV gần như không đổi trong phạm vi sai số.
# lt | Luyện tập: bài tập định luật Boyle | Trung bình | 45
? Khí trong xilanh có thể tích 0,1 m³ ở áp suất 48 kPa. Nén đẳng nhiệt đến thể tích 0,025 m³ thì áp suất là
= 192 kPa. ## 48*4
- 12 kPa.
- 96 kPa.
- 144 kPa.
> 48 · 0,1 : 0,025 = 192 kPa.
? Nén đẳng nhiệt một khối khí từ 9 lít xuống 6 lít thì áp suất tăng thêm 0,5 atm. Áp suất ban đầu là
= 1 atm. ## .5/.5
- 1,5 atm.
- 0,5 atm.
- 2 atm.
> 9p = 6(p + 0,5) nên p = 1 atm.
? Một bình chứa 40 lít khí oxygen ở áp suất 150 atm. Ở cùng nhiệt độ, khi áp suất là 1 atm khí này chiếm thể tích
= 6000 lít. ## 40*150
- 600 lít.
- 3,75 lít.
- 190 lít.
> 40 · 150 = 6000 lít.
? Một bọt khí ở độ sâu 20 m nổi lên mặt nước, nhiệt độ không đổi. Áp suất khí quyển bằng áp suất cột nước cao 10 m. Thể tích bọt khí tăng
= 3 lần. ## 30/10
- 2 lần.
- 20 lần.
- 1,5 lần.
> Ở độ sâu 20 m áp suất ứng với 30 m cột nước, ở mặt nước là 10 m.
? Khí ở áp suất 2 atm có khối lượng riêng 2,4 kg/m³. Ở cùng nhiệt độ và áp suất 5 atm, khối lượng riêng là
= 6 kg/m³. ## 2.4*2.5
- 0,96 kg/m³.
- 12 kg/m³.
- 2,4 kg/m³.
> Khối lượng riêng tỉ lệ thuận với áp suất khi nhiệt độ không đổi.
? Một bơm tay mỗi lần bơm đưa 125 cm³ không khí ở áp suất 1 atm vào quả bóng có dung tích không đổi 2,5 lít, lúc đầu bóng không chứa khí. Sau 40 lần bơm, áp suất trong bóng là
= 2 atm. ## 40*.125/2.5
- 1 atm.
- 3 atm.
- 20 atm.
> 40 · 0,125 · 1 = 5 lít·atm; 5 : 2,5 = 2 atm.
? Một quả bóng dung tích 2,5 lít đã chứa sẵn không khí ở 1 atm. Bơm thêm 40 lần, mỗi lần 125 cm³ không khí ở 1 atm, nhiệt độ và dung tích bóng không đổi. Áp suất trong bóng là
= 3 atm. ## 1+5/2.5
- 2 atm.
- 1 atm.
- 5 atm.
> (2,5 + 5) : 2,5 = 3 atm.
? Trạng thái ban đầu của khí: 2 lít, 6 atm. Khí dãn đẳng nhiệt đến áp suất 1,5 atm. Thể tích tăng thêm
= 6 lít. ## 8-2
- 8 lít.
- 4 lít.
- 0,5 lít.
> V₂ = 12 : 1,5 = 8 lít, tăng thêm 6 lít.
? Nếu áp suất của một lượng khí tăng thêm 2·10⁵ Pa thì thể tích giảm 3 lít; tăng thêm 5·10⁵ Pa thì thể tích giảm 5 lít. Nhiệt độ không đổi. Áp suất và thể tích ban đầu là
= 4·10⁵ Pa; 9 lít. ## 4e5
- 2·10⁵ Pa; 9 lít.
- 4·10⁵ Pa; 12 lít.
- 9·10⁵ Pa; 4 lít.
> pV = (p + 2)(V − 3) = (p + 5)(V − 5) (p theo 10⁵ Pa) cho p = 4, V = 9. Kiểm tra: 36 = 6 · 6 = 9 · 4.
? Hai bình thông nhau bằng ống nhỏ có khóa, cùng nhiệt độ. Bình 1: 3 lít, 2 atm; bình 2: 2 lít, chân không. Mở khóa, áp suất khí là
= 1,2 atm. ## 6/5
- 1 atm.
- 3 atm.
- 0,8 atm.
> Thể tích mới 5 lít: 2 · 3 : 5 = 1,2 atm.
? Trong hình vẽ, khí biến đổi từ trạng thái 1 đến trạng thái 2 theo đường đẳng nhiệt. Áp suất ở trạng thái 2 là{{qua_trinh("pV", [("1", 2, 6), ("2", 8, 1.5)], "V (lít)", "p (atm)", (0, 10, 2), (0, 8, 2), hyp=(0,))}}
= 1,5 atm. ## 12/8
- 2 atm.
- 1 atm.
- 3 atm.
> p₂ = 6 · 2 : 8 = 1,5 atm.
? Một ống tiêm kín chứa 20 ml không khí ở 1 atm. Để giữ thể tích 8 ml ở cùng nhiệt độ, áp suất khí trong ống là
= 2,5 atm. ## 20/8
- 0,4 atm.
- 1,6 atm.
- 12 atm.
> 1 · 20 : 8 = 2,5 atm.
?ds Kết quả thí nghiệm khảo sát định luật Boyle:{{bang("Lần đo | 1 | 2 | 3 | 4;;V (cm³) | 50 | 40 | 30 | 25;;p (10⁵ Pa) | 1,00 | 1,24 | 1,68 | 1,99")}}
+ Giá trị trung bình của pV khoảng 50 (10⁵ Pa·cm³). > 50; 49,6; 50,4; 49,75 có trung bình 49,9. ## abs((50+49.6+50.4+49.75)/4-50)<.1
+ Kết quả phù hợp với định luật Boyle trong phạm vi sai số. > Các giá trị lệch nhau dưới 2%.
- Nếu V = 20 cm³ thì áp suất khoảng 4·10⁵ Pa. > Khoảng 50 : 20 = 2,5·10⁵ Pa. ## 50/20==4
- Đồ thị p theo V trong thí nghiệm là đường thẳng. > Là một nhánh hypebol.
?ds Một thợ lặn ở độ sâu 30 m thở ra bọt khí thể tích 2 cm³. Cứ sâu thêm 10 m áp suất tăng 1 atm, áp suất khí quyển 1 atm, nhiệt độ không đổi.
+ Áp suất ở độ sâu 30 m là 4 atm. > 1 + 3. ## 1+3==4
+ Lên tới mặt nước bọt khí có thể tích 8 cm³. > 2 · 4. ## 2*4==8
- Ở độ sâu 10 m thể tích bọt khí là 6 cm³. > 8 : 2 = 4 cm³. ## 8/2==6
- Thợ lặn nên nín thở khi nổi lên nhanh. > Khí trong phổi dãn nở có thể làm tổn thương phổi, phải thở ra đều.
?ds Một xilanh nằm ngang kín hai đầu, pit-tông cách nhiệt mỏng ở chính giữa, mỗi bên có cột khí dài 30 cm ở áp suất 10⁵ Pa. Kéo pit-tông lệch sang phải 10 cm và giữ, nhiệt độ không đổi.
+ Áp suất khí bên trái là 0,75·10⁵ Pa. > 30 : 40 = 0,75. ## 30/40==.75
+ Áp suất khí bên phải là 1,5·10⁵ Pa. > 30 : 20 = 1,5. ## 30/20==1.5
- Khi thả ra, pit-tông đi tiếp sang phải. > Áp suất bên phải lớn hơn nên pit-tông bị đẩy về bên trái.
- Nếu diện tích pit-tông là 20 cm² thì lực cần giữ là 75 N. > (1,5 − 0,75)·10⁵ · 2·10⁻³ = 150 N. ## .75e5*2e-3==75
?so Khí có áp suất 1,2·10⁵ Pa, thể tích 5 lít. Nén đẳng nhiệt còn 2 lít. Áp suất lúc sau bằng x·10⁵ Pa. Tìm x. | 3 |
> 1,2 · 5 : 2 = 3.
?so Bơm không khí ở áp suất 1 atm vào săm xe thể tích 1,6 lít (ban đầu không có khí). Mỗi lần bơm được 80 cm³. Cần bao nhiêu lần bơm để áp suất trong săm đạt 3 atm? Nhiệt độ không đổi. | 60 | lần
> n · 0,08 · 1 = 1,6 · 3 = 4,8 nên n = 60 lần.
?so Một bình khí nén 12 lít ở áp suất 200 atm. Dùng để bơm bóng bay, mỗi quả chứa 4 lít khí ở 1,2 atm, nhiệt độ không đổi. Bơm đến khi áp suất trong bình còn 1,2 atm. Bơm được bao nhiêu quả (lấy phần nguyên)? | 497 | quả
> Khí dùng được: 12 · (200 − 1,2) = 2385,6 lít·atm; mỗi quả cần 4,8 lít·atm; 2385,6 : 4,8 = 497 quả.
?so Nén đẳng nhiệt một lượng khí để áp suất tăng thêm 25%. Thể tích giảm bao nhiêu phần trăm? | 20 | %
> V₂/V₁ = 1 : 1,25 = 0,8 nên thể tích giảm 20%.
# vd | Vận dụng, nâng cao | Nâng cao | 45
? Một ống thủy tinh tiết diện đều, kín một đầu, chứa cột không khí bị giam bởi cột thủy ngân dài 15 cm. Áp suất khí quyển 75 cmHg. Ống thẳng đứng, miệng ở trên, cột khí dài 20 cm. Khi miệng ống ở dưới, cột khí dài
= 30 cm. ## 90*20/60
- 24 cm.
- 20 cm.
- 13,3 cm.
> Miệng trên: p = 90 cmHg; miệng dưới: p = 60 cmHg; 90 · 20 : 60 = 30 cm (ống đủ dài để thủy ngân không chảy ra).
? Một cốc hình trụ cao 20 cm úp ngược, ấn thẳng đứng xuống nước sao cho đáy cốc ngang mặt nước thì nước dâng lên trong cốc rất ít. Nguyên nhân chính là
= áp suất cột nước 20 cm rất nhỏ so với áp suất khí quyển nên thể tích khí giảm không đáng kể.
- khí trong cốc không nén được.
- nước không có áp suất.
- nhiệt độ khí tăng mạnh.
> Áp suất chỉ tăng khoảng 2% nên thể tích khí giảm khoảng 2%.
? Phổi của một người khi hít vào tăng thể tích từ 2,4 lít lên 2,5 lít trong lúc thanh quản đóng kín, nhiệt độ không đổi, áp suất ban đầu 1 atm. Áp suất khí trong phổi
= giảm 4%. ## 4
- tăng 4%.
- giảm 10%.
- không đổi.
> p₂ = 2,4 : 2,5 = 0,96 atm. Nhờ áp suất giảm mà không khí bên ngoài tràn vào khi mở thanh quản.
? Một bơm hút có dung tích xilanh bằng 1/4 dung tích bình cần hút. Mỗi chu kì bơm, khí dãn đẳng nhiệt ra cả bơm rồi phần trong bơm bị đẩy ra ngoài. Sau 2 chu kì áp suất trong bình còn
= 64% áp suất ban đầu. ## 64
- 50% áp suất ban đầu.
- 80% áp suất ban đầu.
- 56% áp suất ban đầu.
> Mỗi chu kì áp suất còn 1 : 1,25 = 0,8 lần; 0,8² = 0,64.
?ds Một xilanh đặt thẳng đứng có pit-tông khối lượng 2 kg, diện tích 20 cm², chứa khí. Áp suất khí quyển 10⁵ Pa, g = 10 m/s². Cột khí cao 24 cm. Nhiệt độ không đổi, bỏ qua ma sát.
+ Áp suất khí trong xilanh là 1,1·10⁵ Pa. > 10⁵ + 20 : 0,002 = 1,1·10⁵ Pa. ## abs(1e5+20/2e-3-1.1e5)<1e-6
+ Đặt thêm quả nặng 2 kg lên pit-tông thì cột khí cao 22 cm. > 1,1 · 24 : 1,2 = 22 cm. ## abs(1.1*24/1.2-22)<1e-9
- Lật ngược xilanh (miệng ở dưới, chỉ có pit-tông) thì cột khí cao 24 cm. > p = 0,9·10⁵ Pa, cột khí cao 1,1 · 24 : 0,9 ≈ 29,3 cm. ## abs(1.1*24/.9-24)<.1
- Áp suất khí luôn bằng áp suất khí quyển. > Phải cộng thêm áp suất do trọng lượng pit-tông.
?ds Một bình oxygen y tế dung tích 10 lít, áp suất 150 atm. Bệnh nhân thở 3 lít/phút (đo ở 1 atm). Nhiệt độ không đổi.
+ Lượng khí trong bình tương đương 1500 lít ở 1 atm. > 10 · 150. ## 10*150==1500
+ Nếu ngừng dùng khi áp suất còn 30 atm thì dùng được 1200 lít (ở 1 atm). > 10 · 120. ## 10*120==1200
- Bình dùng được khoảng 10 giờ. > 1200 : 3 = 400 phút, khoảng 6,7 giờ. ## abs(400/60-10)<.5
- Khi áp suất trong bình giảm một nửa, khối lượng oxygen trong bình không đổi. > Khối lượng cũng giảm một nửa.
?so Một bọt khí có thể tích 1 cm³ ở đáy hồ nước ngọt sâu 15,5 m, nổi lên mặt nước. Áp suất khí quyển 10⁵ Pa, g = 10 m/s², khối lượng riêng nước 1000 kg/m³, nhiệt độ không đổi. Thể tích bọt khí ở mặt nước bằng bao nhiêu cm³? | 2.55 | cm³
> p ở đáy = 10⁵ + 1,55·10⁵ = 2,55·10⁵ Pa nên V = 2,55 cm³.
?so Hai bình có thể tích 2 lít và 3 lít chứa cùng loại khí ở cùng nhiệt độ, áp suất 1,5 atm và 4 atm, nối với nhau bằng ống có khóa. Mở khóa, áp suất chung là bao nhiêu atm? | 3 | atm
> (1,5 · 2 + 4 · 3) : 5 = 15 : 5 = 3 atm.
?so Xilanh kín chứa 60 cm³ không khí ở áp suất 10⁵ Pa, pit-tông tiết diện 3 cm². Cần tác dụng lực đẩy bằng bao nhiêu niutơn để giữ pit-tông khi thể tích khí còn 40 cm³? Bỏ qua ma sát, nhiệt độ không đổi, áp suất khí quyển 10⁵ Pa. | round((1.5e5-1e5)*3e-4,6) | N
> p₂ = 1,5·10⁵ Pa; F = (1,5 − 1)·10⁵ · 3·10⁻⁴ = 15 N.
?tl Một ống thủy tinh dài 60 cm, kín một đầu, hở một đầu, được cắm thẳng đứng, miệng hở xuống dưới vào chậu thủy ngân đến khi đầu kín ngang mặt thủy ngân. Áp suất khí quyển 75 cmHg, nhiệt độ không đổi. Tính chiều cao cột thủy ngân dâng lên trong ống.
> Gọi x là độ dài cột khí còn lại (cm), mực thủy ngân trong ống thấp hơn mặt thoáng x. Áp suất khí p = 75 + x. Định luật Boyle: 75 · 60 = (75 + x)x, tức x² + 75x − 4500 = 0, nghiệm x ≈ 39,4 cm. Cột thủy ngân dâng lên 60 − 39,4 ≈ 20,6 cm.
?tl Một học sinh đo áp suất khí trong xilanh khi nén, thấy tích pV giảm dần từ 30 xuống 28 (10⁵ Pa·cm³) dù nhiệt độ không đổi. Nêu hai nguyên nhân có thể và cách khắc phục.
> (1) Khí bị rò ra ngoài qua khe pit-tông hoặc chỗ nối khi áp suất tăng, làm lượng khí giảm: bôi dầu làm kín, kiểm tra các chỗ nối. (2) Bỏ sót thể tích khí trong ống nối và áp kế: thể tích thật lớn hơn số đọc nên pV tính được nhỏ dần khi V nhỏ; cần cộng thêm thể tích này. Ngoài ra có thể đọc sai vạch, áp kế chưa chỉnh về đúng giá trị ban đầu.
""")
