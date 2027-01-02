# KHTN 8 (KNTT) - Bai 13
from khtn8_lib import *
META, KEY, PHIEU, BAI_TAP = doc(13, r"""
TEN Khối lượng riêng | 🧊
IC 🧊 | Khối lượng riêng | Khối lượng của một đơn vị thể tích
IC 🧮 | Công thức | D = m : V, đơn vị kg/m³, g/cm³
IC 🪵 | Vận dụng | So sánh chất nặng, chất nhẹ
PHAN I. Hình thành kiến thức
@ tn | Hoạt động 1. Tỉ số giữa khối lượng và thể tích
de: Đo khối lượng của ba thỏi sắt có thể tích khác nhau.<div class="tkwrap"><table class="tk"><tr><th></th><th>Thỏi 1</th><th>Thỏi 2</th><th>Thỏi 3</th></tr><tr><th>Thể tích (cm³)</th><td>10</td><td>20</td><td>30</td></tr><tr><th>Khối lượng (g)</th><td>78</td><td>156</td><td>234</td></tr></table></div>
a) Tỉ số m : V của thỏi 1 là [[7,8|78|0,128]] g/cm³.
b) Tỉ số m : V của thỏi 2 là [[7,8|15,6|3,9]] g/cm³, của thỏi 3 là [[7,8|23,4|2,6]] g/cm³.
c) Với cùng một chất, tỉ số m : V [[không đổi|tăng theo thể tích|giảm theo thể tích]].
d) Với nhôm, tỉ số này là 2,7 g/cm³. Vậy các chất khác nhau có tỉ số m : V [[khác nhau|như nhau]].
@ kn | Hoạt động 2. Khối lượng riêng
de: Khối lượng riêng của một chất cho biết khối lượng của một đơn vị thể tích chất đó.
a) Công thức: D = [[m : V|m · V|V : m]].
b) Nếu m tính bằng kg, V tính bằng m³ thì D có đơn vị [[kg/m³|g/cm³|kg·m³]].
c) 1 g/cm³ = [[1 000|100|10]] kg/m³.
d) Khối lượng riêng của nước là 1 000 kg/m³, nghĩa là 1 m³ nước có khối lượng [[1 000|1|100]] kg.
@ dv | Hoạt động 3. Đổi đơn vị
de: Đổi đơn vị khối lượng riêng.
a) Nhôm: 2,7 g/cm³ = [[2 700|270|27]] kg/m³.
b) Thủy ngân: 13 600 kg/m³ = [[13,6|136|1,36]] g/cm³.
c) Xăng: 0,7 g/mL = [[700|70|7]] kg/m³.
d) Gỗ thông: 400 kg/m³ = [[0,4|4|40]] g/cm³.
@ td | Hoạt động 4. Mở rộng: trọng lượng riêng
de: Trọng lượng của một mét khối một chất gọi là trọng lượng riêng d = P : V, đơn vị N/m³. Lấy P = 10 · m.
a) Liên hệ: d = [[10 · D|D : 10|D + 10]].
b) Trọng lượng riêng của nước là [[10 000|1 000|100]] N/m³.
c) Trọng lượng riêng của sắt (D = 7 800 kg/m³) là [[78 000|7 800|780]] N/m³.
PHAN II. Luyện tập
@ b1 | Bài 1. Tính khối lượng, thể tích
de: Dùng D = m : V, m = D · V, V = m : D.
a) Một khối đá 0,5 m³, D = 2 600 kg/m³ có khối lượng [[1 300|5 200|2 600]] kg.
b) 790 g cồn (D = 0,79 g/cm³) có thể tích [[1 000|624|790]] cm³.
c) Vật nặng 540 g, thể tích 200 cm³ có D = [[2,7|0,37|108]] g/cm³, làm bằng [[nhôm|sắt|đồng]].
@ b2 | Bài 2. So sánh
de: Một khối hộp bằng gỗ 20 cm × 10 cm × 5 cm nặng 0,7 kg. Tính khối lượng riêng của gỗ và cho biết thả vào nước thì gỗ nổi hay chìm.
mau: V = 20 · 10 · 5 = 1 000 (cm³) = 0,001 (m³).
mau: D = 0,7 : 0,001 = 700 (kg/m³). Vì 700 nhỏ hơn 1 000 nên gỗ nổi trên nước.
PHAN III. Vận dụng
@ vd | Bài 3. Nói cho đúng
de: Nhiều người nói “sắt nặng hơn bông”. Câu này đã chính xác chưa? Em hãy sửa lại.
mau: Chưa chính xác vì 1 kg sắt và 1 kg bông nặng như nhau, 10 kg bông còn nặng hơn 1 kg sắt.
mau: Cần nói: khối lượng riêng của sắt lớn hơn của bông, hay cùng một thể tích thì sắt nặng hơn bông.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Khối lượng riêng của một chất cho biết
+ khối lượng của một đơn vị thể tích chất đó
- thể tích của một đơn vị khối lượng chất đó
- trọng lượng của toàn bộ vật làm từ chất đó
- lực hút của Trái Đất lên chất đó
> D = m : V.
? Công thức tính khối lượng riêng là
+ D = m : V
- D = m · V
- D = V : m
- D = P : V
> P : V là trọng lượng riêng.
? Đơn vị của khối lượng riêng là
+ kg/m³
- kg
- N/m³
- m³/kg
> Ngoài ra còn dùng g/cm³, g/mL.
? 1 g/cm³ bằng
+ 1 000 kg/m³
- 100 kg/m³
- 10 kg/m³
- 1 kg/m³
> 0,001 kg : 0,000001 m³ = 1 000 kg/m³.
? Khối lượng riêng của nước nguyên chất (ở 4 °C) là
+ 1 000 kg/m³
- 100 kg/m³
- 10 000 kg/m³
- 800 kg/m³
> Tức 1 g/cm³.
? Một vật nặng 178 g, thể tích 20 cm³. Khối lượng riêng là
+ 8,9 g/cm³
- 3 560 g/cm³
- 0,11 g/cm³
- 158 g/cm³
> 178 : 20 = 8,9 (g/cm³), là khối lượng riêng của đồng.
? Khối lượng của 2 m³ cát (D = 1 500 kg/m³) là
+ 3 000 kg
- 750 kg
- 1 500 kg
- 1 502 kg
> m = D · V = 1 500 · 2.
? Thể tích của 27 kg nhôm (D = 2 700 kg/m³) là
+ 0,01 m³
- 0,1 m³
- 100 m³
- 1 m³
> 27 : 2 700 = 0,01 (m³).
? Cắt đôi một thanh sắt đồng chất, khối lượng riêng của mỗi nửa
+ không đổi
- giảm một nửa
- tăng gấp đôi
- bằng 0
> Khối lượng và thể tích cùng giảm một nửa.
? Trọng lượng riêng và khối lượng riêng liên hệ bởi
+ d = 10 · D
- D = 10 · d
- d = D + 10
- d = D : 10
> Vì P = 10 · m.
? Trọng lượng riêng có đơn vị là
+ N/m³
- kg/m³
- N
- N/m²
> d = P : V.
? Chất nào có khối lượng riêng lớn nhất?
+ Vàng (19 300 kg/m³)
- Sắt (7 800 kg/m³)
- Chì (11 300 kg/m³)
- Nhôm (2 700 kg/m³)
> So sánh trực tiếp các giá trị.
? Hai vật cùng thể tích, vật bằng chì nặng hơn vật bằng nhôm vì
+ khối lượng riêng của chì lớn hơn
- chì có màu sẫm hơn
- chì mềm hơn
- thể tích của chì lớn hơn
> m = D · V, cùng V thì D lớn hơn có m lớn hơn.
? Khi đun nóng một khối khí trong bình có pit tông di chuyển được, khối lượng riêng của khí
+ giảm
- tăng
- không đổi
- bằng khối lượng riêng của nước
> Thể tích tăng, khối lượng không đổi.
? Dầu ăn nổi trên nước vì
+ khối lượng riêng của dầu nhỏ hơn của nước
- dầu có màu vàng
- khối lượng dầu luôn nhỏ hơn khối lượng nước
- dầu đặc hơn nước
> Dầu có D khoảng 900 kg/m³.
? Để xác định khối lượng riêng của một vật, cần đo
+ khối lượng và thể tích
- khối lượng và nhiệt độ
- thể tích và nhiệt độ
- chiều dài và lực
> Rồi tính D = m : V.
T Cho bảng khối lượng riêng (kg/m³): gỗ 700; nước 1 000; đồng 8 900; dầu 800.
+ 1 m³ đồng nặng hơn 1 m³ nước. | 8 900 kg so với 1 000 kg.
+ 1 kg gỗ có thể tích lớn hơn 1 kg đồng. | D nhỏ hơn nên V = m : D lớn hơn.
- 1 L dầu nặng 1 kg. | 0,001 · 800 = 0,8 kg.
- Gỗ này chìm trong nước. | 700 nhỏ hơn 1 000 nên nổi.
T Một khối nhôm có thể tích 300 cm³, D = 2,7 g/cm³.
+ Khối lượng là 810 g. | 300 · 2,7 = 810.
+ Trọng lượng là 8,1 N. | 10 · 0,81 = 8,1.
- Nếu cắt bỏ một phần ba thì D còn 1,8 g/cm³. | D không đổi.
- Trọng lượng riêng là 2 700 N/m³. | 10 · 2 700 = 27 000 N/m³.
T Xét ý nghĩa của khối lượng riêng.
+ D của sắt 7 800 kg/m³ nghĩa là 1 m³ sắt nặng 7 800 kg. | Theo định nghĩa.
+ Dựa vào D có thể đoán vật làm bằng chất gì. | Mỗi chất có D xác định ở một nhiệt độ.
- Hai vật có khối lượng bằng nhau thì có D bằng nhau. | Còn phụ thuộc thể tích.
- D của một chất không bao giờ thay đổi, kể cả khi đun nóng. | Khi nóng lên thể tích tăng, D giảm.
E Viết công thức tính khối lượng riêng, giải thích các đại lượng và nêu đơn vị.
> D = m : V, trong đó m là khối lượng (kg), V là thể tích (m³), D là khối lượng riêng (kg/m³).
> Khi m tính bằng g, V bằng cm³ thì D tính bằng g/cm³.
E Một bể nước hình hộp chữ nhật dài 2 m, rộng 1,5 m, cao 1 m chứa đầy nước. Tính khối lượng nước.
> V = 2 · 1,5 · 1 = 3 (m³). m = 1 000 · 3 = 3 000 (kg).
E Một thỏi kim loại nặng 1,56 kg, thể tích 200 cm³. Tính khối lượng riêng theo g/cm³, kg/m³. Thỏi đó có thể là chất gì?
> D = 1 560 : 200 = 7,8 (g/cm³) = 7 800 (kg/m³). Có thể là sắt.
=== vd | Bài tập vận dụng | Nâng cao | 40
? Một tượng đồng nặng 17,8 kg, thể tích bao ngoài 3 dm³ (D đồng 8 900 kg/m³). Thể tích phần rỗng là
+ 1 dm³
- 2 dm³
- 3 dm³
- 0,5 dm³
> Thể tích đồng: 17,8 : 8 900 = 0,002 (m³) = 2 (dm³). Rỗng: 3 − 2 = 1 (dm³).
? Trộn 1 L nước (1 kg) với 0,5 L chất lỏng có D = 800 kg/m³, coi thể tích hỗn hợp là 1,5 L. Khối lượng riêng hỗn hợp khoảng
+ 933 kg/m³
- 900 kg/m³
- 1 800 kg/m³
- 800 kg/m³
> m = 1 + 0,4 = 1,4 (kg); 1,4 : 0,0015 ≈ 933 (kg/m³).
? Không khí trong phòng 5 m × 4 m × 3 m (D = 1,2 kg/m³) có khối lượng
+ 72 kg
- 60 kg
- 50 kg
- 7,2 kg
> V = 60 (m³); m = 72 (kg).
? Một chai đầy nước nặng 1,2 kg, vỏ chai nặng 0,2 kg. Đổ hết nước, rót đầy dầu có D = 800 kg/m³ thì chai dầu nặng
+ 1,0 kg
- 0,8 kg
- 1,2 kg
- 0,96 kg
> Nước 1 kg nên chai có dung tích 1 L. Dầu: 0,8 kg, cả vỏ 1,0 kg.
? Đồ thị khối lượng theo thể tích của hai chất A, B là hai đường thẳng qua gốc tọa độ, đường A dốc hơn. Kết luận đúng là
+ D của A lớn hơn D của B
- D của A nhỏ hơn D của B
- hai chất có D bằng nhau
- không so sánh được
> Cùng thể tích, A có khối lượng lớn hơn.
? Nước đá nổi trên nước vì khi đông đặc
+ thể tích nước tăng nên khối lượng riêng giảm
- khối lượng nước giảm đi
- khối lượng nước tăng lên
- nước đá có nhiệt độ thấp hơn
> Nước đá có D khoảng 917 kg/m³.
? Bơm hết 2 400 cm³ không khí vào một quả bóng có thể tích 1 200 cm³ thì khối lượng riêng không khí trong bóng so với bên ngoài
+ gấp 2 lần
- bằng một nửa
- bằng nhau
- gấp 4 lần
> Cùng khối lượng khí, thể tích giảm một nửa.
? Khối lượng riêng của hợp kim gồm 1 cm³ vàng (19,3 g) và 1 cm³ bạc (10,5 g) là
+ 14,9 g/cm³
- 29,8 g/cm³
- 19,3 g/cm³
- 8,8 g/cm³
> (19,3 + 10,5) : 2 = 14,9 (g/cm³).
? Xe tải chở được 4,5 tấn. Cát có D = 1 500 kg/m³. Mỗi chuyến chở tối đa
+ 3 m³ cát
- 6,75 m³ cát
- 4,5 m³ cát
- 0,3 m³ cát
> 4 500 : 1 500 = 3 (m³).
T Người ta nhờ kiểm tra một vòng nặng 38,6 g, thể tích 2,5 cm³ (vàng 19,3 g/cm³; bạc 10,5 g/cm³).
+ Khối lượng riêng của vòng là 15,44 g/cm³. | 38,6 : 2,5 = 15,44.
- Vòng làm bằng vàng nguyên chất. | 15,44 nhỏ hơn 19,3.
+ Nếu là vàng nguyên chất, thể tích phải là 2 cm³. | 38,6 : 19,3 = 2.
+ Vòng có thể là hợp kim vàng và bạc. | D nằm giữa 10,5 và 19,3.
T Ba chất lỏng không trộn lẫn: dầu (0,8 g/cm³), nước (1 g/cm³), mật ong (1,4 g/cm³) rót vào một cốc.
+ Mật ong nằm dưới cùng. | D lớn nhất.
+ Dầu nằm trên cùng. | D nhỏ nhất.
- Viên bi có D = 1,2 g/cm³ nổi trên mặt dầu. | Bi chìm qua dầu, nước, dừng ở mặt mật ong.
- Miếng xốp có D = 0,05 g/cm³ nằm giữa nước và mật ong. | Xốp nổi trên cùng.
S Một khối bê tông 0,2 m × 0,3 m × 0,5 m có D = 2 400 kg/m³. Khối lượng là bao nhiêu?
= 72 | kg | 0.2*0.3*0.5*2400
> V = 0,2 · 0,3 · 0,5 = 0,03 (m³); m = 72 (kg).
S 5 L xăng có khối lượng 3,5 kg. Khối lượng riêng của xăng là bao nhiêu?
= 700 | kg/m³ | 3.5/0.005
> 5 L = 0,005 m³; 3,5 : 0,005 = 700 (kg/m³).
E Một hợp kim gồm 2 kg đồng (D = 8 900 kg/m³) và 1 kg kẽm (D = 7 100 kg/m³). Tính khối lượng riêng của hợp kim, coi thể tích bằng tổng thể tích.
> V đồng = 2 : 8 900 ≈ 0,0002247 (m³); V kẽm = 1 : 7 100 ≈ 0,0001408 (m³).
> Tổng ≈ 0,0003655 (m³). D ≈ 3 : 0,0003655 ≈ 8 208 (kg/m³).
E Vì sao khí cầu bay lên được khi đốt nóng không khí bên trong? Dùng khái niệm khối lượng riêng để giải thích.
> Khi nóng, không khí nở ra, một phần thoát ra ngoài nên khối lượng khí trong khí cầu giảm, khối lượng riêng nhỏ hơn không khí lạnh bên ngoài.
> Khi khối lượng riêng trung bình của cả khí cầu nhỏ hơn không khí xung quanh, khí cầu bay lên.
E Em có một quả trứng và muốn biết trứng mới hay cũ bằng cốc nước. Giải thích cách làm.
> Thả trứng vào cốc nước. Trứng mới có D lớn hơn nước nên chìm nằm ngang dưới đáy.
> Trứng để lâu mất nước qua vỏ, buồng khí lớn dần, khối lượng giảm mà thể tích không đổi nên D giảm: trứng dựng đứng hoặc nổi lên thì không nên ăn.
""")
