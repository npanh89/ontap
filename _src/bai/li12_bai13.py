from li12 import bai
B = bai(13, "Bài tập về khí lí tưởng", "📝", """
🗺️ | Hệ thống công thức | Boyle, Charles, phương trình trạng thái, Clapeyron
🧭 | Cách giải | Xác định trạng thái, quá trình, lượng khí
📈 | Đồ thị | Chuyển đổi giữa các hệ tọa độ p–V, V–T, p–T
⚡ | Động năng phân tử | Liên hệ với p và T
""", r"""
@@ I. Hệ thống kiến thức
@ Hoạt động 1. Chọn công thức
% pV = hằng số | V/T = hằng số | p/T = hằng số | pV/T = hằng số | pV = nRT
* Nén chậm khí trong xilanh, nhiệt độ không đổi :: pV = hằng số
* Đun khí trong xilanh có pit-tông trượt tự do :: V/T = hằng số
* Đun khí trong bình thép kín :: p/T = hằng số
* Khí vừa bị nén vừa nóng lên, lượng khí không đổi :: pV/T = hằng số
* Tính khối lượng khí trong bình :: pV = nRT
@ Hoạt động 2. Nhận dạng đồ thị
{{qua_trinh("pT", [("1", 200, 2), ("2", 400, 4), ("3", 400, 2), ("1", 200, 2)], "T (K)", "p (atm)", (0, 500, 100), (0, 5, 1))}}
: a) Đoạn 1 → 2 kéo dài qua gốc tọa độ nên là quá trình [[đẳng tích|đẳng áp|đẳng nhiệt]].
: b) Đoạn 2 → 3 có nhiệt độ không đổi nên là quá trình [[đẳng nhiệt|đẳng tích|đẳng áp]], áp suất [[giảm|tăng]] nên thể tích [[tăng|giảm]].
: c) Đoạn 3 → 1 là quá trình [[đẳng áp|đẳng tích|đẳng nhiệt]], nhiệt độ giảm nên thể tích [[giảm|tăng]].
: d) Nếu V₁ = 3 lít thì V₃ = [[6 lít|3 lít|1,5 lít]]. ## 3*400/200==6
@ Hoạt động 3. Ví dụ: nén hỗn hợp khí
Trong xilanh động cơ, hỗn hợp khí có thể tích 2,5 lít, áp suất 1 atm, nhiệt độ 57 °C. Pit-tông nén còn 0,25 lít và áp suất 18 atm.
: a) T₁ = [[330 K|57 K|300 K]]. Lượng khí không đổi nên dùng [[p₁V₁/T₁ = p₂V₂/T₂|p₁V₁ = p₂V₂|V₁/T₁ = V₂/T₂]].
: b) T₂ = T₁p₂V₂/(p₁V₁) = [[594 K|321 K|5940 K]]. ## 330*18*.25/2.5==594
: c) Nhiệt độ theo thang Celsius là [[321 °C|594 °C|867 °C]]. ## 594-273==321
@ Hoạt động 4. Khi lượng khí thay đổi
Bình chứa khí ở 27 °C, 50 atm. Người ta dùng một phần khí, sau đó áp suất còn 20 atm ở 17 °C. 
: a) Thể tích bình không đổi, từ pV = nRT suy ra n tỉ lệ với [[p/T|pT|T/p]].
: b) Tỉ số n₂/n₁ = (20/290) : (50/300) ≈ [[0,41|0,40|0,39]]. ## abs(20/290/(50/300)-.414)<.001
: c) Lượng khí đã dùng chiếm khoảng [[59%|41%|60%]] lượng khí ban đầu.
! các bước giải: (1) ghi p, V, T từng trạng thái, đổi T sang K; (2) lượng khí có đổi không; (3) đại lượng nào không đổi để chọn công thức; (4) tính và kiểm tra.
@@ II. Vận dụng
@w Hoạt động 5. Bóng thám không
a) Vì sao vỏ bóng thám không làm bằng chất có thể dãn rộng? b) Vì sao bơm khí helium hoặc hydrogen? c) Vì sao bóng bị vỡ ở độ cao 30 đến 40 km?
> a) Càng lên cao áp suất khí quyển càng giảm, khí trong bóng dãn nở nên vỏ phải dãn theo. b) Các khí này có khối lượng riêng nhỏ hơn không khí nên lực đẩy Archimedes lớn hơn trọng lượng bóng và thiết bị. c) Ở độ cao đó áp suất rất nhỏ, thể tích bóng tăng rất nhiều lần, vỏ bóng căng quá giới hạn bền nên vỡ.
@w Hoạt động 6. Tự giải
Một bình 40 lít chứa 3,96 kg khí oxygen. Thành bình chịu được áp suất tối đa 60 atm. Khối lượng riêng của oxygen ở điều kiện tiêu chuẩn (0 °C, 1 atm) là 1,43 kg/m³. Ở nhiệt độ nào bình có nguy cơ nổ?
> Ở điều kiện tiêu chuẩn, lượng khí này chiếm V₀ = 3,96 : 1,43 ≈ 2,77 m³. Từ p₀V₀/T₀ = pV/T: T = 273 · 60 · 0,04 : (1 · 2,77) ≈ 237 K, tức khoảng −36 °C. Vậy ở nhiệt độ cao hơn −36 °C bình có nguy cơ nổ: bình này không được nạp nhiều khí như vậy ở điều kiện thường.
""", r"""
# cb | Ôn tập kiến thức | Cơ bản | 25
? Khí ở điều kiện tiêu chuẩn (áp suất 10⁵ Pa) có thể tích 2 m³. Nén đẳng nhiệt đến áp suất 5·10⁵ Pa, thể tích khí là
= 0,4 m³. ## 2/5
- 10 m³.
- 1 m³.
- 4 m³.
> V₂ = 10⁵ · 2 : (5·10⁵) = 0,4 m³.
? Hệ thức nào đúng cho một lượng khí lí tưởng xác định?
= $\dfrac{p_1V_1}{T_1}=\dfrac{p_2V_2}{T_2}$.
- $\dfrac{p_1T_1}{V_1}=\dfrac{p_2T_2}{V_2}$.
- $\dfrac{p_1V_1}{T_2}=\dfrac{p_2V_2}{T_1}$.
- $p_1V_1T_1=p_2V_2T_2$.
> Phương trình trạng thái của khí lí tưởng.
? Đường đẳng tích trong hệ tọa độ p–V (p trên trục tung) là
= đường thẳng song song với trục p.
- đường thẳng song song với trục V.
- đường hypebol.
- đường thẳng qua gốc tọa độ.
> V không đổi khi p thay đổi.
? Đường đẳng nhiệt trong hệ tọa độ p–T (p trên trục tung) là
= đường thẳng song song với trục p.
- đường thẳng song song với trục T.
- đường hypebol.
- đường thẳng qua gốc tọa độ.
> T không đổi. Chỉ trong hệ p–V nó mới là hypebol.
? Một lượng khí có thể tích giảm 2 lần, nhiệt độ tuyệt đối tăng 1,5 lần thì áp suất
= tăng 3 lần. ## 3
- tăng 2 lần.
- giảm 3 lần.
- tăng 1,33 lần.
> p tỉ lệ với T/V: 1,5 · 2 = 3.
? Ở cùng nhiệt độ và áp suất, 1 mol khí oxygen và 1 mol khí hydrogen có cùng
= thể tích và số phân tử.
- khối lượng.
- khối lượng riêng.
- tốc độ trung bình của phân tử.
> V = nRT/p và N = nN_A.
? Khối khí ở 7 °C, áp suất 1 atm trong bình kín. Đun đến 147 °C thì áp suất là
= 1,5 atm. ## 420/280
- 21 atm.
- 0,67 atm.
- 2,0 atm.
> 420 : 280 = 1,5.
? Hằng số k trong công thức Eđ = (3/2)kT liên hệ với R và N_A theo
= k = R/N_A.
- k = RN_A.
- k = N_A/R.
- k = R + N_A.
> k ≈ 1,38·10⁻²³ J/K.
? Một lượng khí giãn nở đẳng áp, động năng trung bình của các phân tử
= tăng vì nhiệt độ tăng.
- giảm vì mật độ giảm.
- không đổi vì áp suất không đổi.
- giảm vì khí thực hiện công.
> V tăng, p không đổi thì T tăng theo định luật Charles.
?ds Cho các quá trình của một lượng khí xác định.
+ Trong quá trình đẳng nhiệt, áp suất tỉ lệ thuận với mật độ phân tử. > p = μkT.
+ Trong quá trình đẳng tích, khối lượng riêng của khí không đổi. > m và V không đổi.
- Trong quá trình đẳng áp, thể tích tỉ lệ thuận với nhiệt độ Celsius. > Với nhiệt độ tuyệt đối.
- Với mọi quá trình, tích pV không đổi. > Chỉ đúng cho quá trình đẳng nhiệt.
?ds Một bình kín chứa n mol khí lí tưởng ở nhiệt độ T.
+ Số phân tử khí là nN_A. > Định nghĩa mol.
+ Áp suất p = nRT/V. > Phương trình Clapeyron.
- Khi thay bằng khí khác có cùng số mol, áp suất thay đổi. > Áp suất không phụ thuộc loại khí.
- Khi mở nắp bình một lúc rồi đậy lại ở cùng nhiệt độ, số mol khí chắc chắn không đổi. > Khí trao đổi với bên ngoài đến khi áp suất bằng áp suất khí quyển.
?tl Nêu các bước giải bài toán về quá trình biến đổi trạng thái của khí lí tưởng.
> (1) Xác định lượng khí đang xét và kiểm tra lượng khí có thay đổi không. (2) Lập bảng p, V, T của từng trạng thái, đổi nhiệt độ sang kenvin, thống nhất đơn vị. (3) Tìm đại lượng không đổi để chọn định luật: T (Boyle), p (Charles), V (p/T), hoặc dùng pV/T; nếu lượng khí thay đổi thì dùng pV = nRT. (4) Lập phương trình, tính và kiểm tra kết quả.
# lt | Luyện tập: bài tập tổng hợp | Trung bình | 50
? Khí trong xilanh: 1 atm, 1,2 lít, 27 °C. Sau khi nén: 0,2 lít, 177 °C. Áp suất khí sau khi nén là
= 9 atm. ## 1.2*450/(300*.2)
- 6 atm.
- 39 atm.
- 4 atm.
> 1 · 1,2 · 450 : (300 · 0,2) = 9 atm.
? Một chu trình trong hệ tọa độ p–T như hình. Hai trạng thái có cùng thể tích là{{qua_trinh("pT", [("1", 150, 1), ("2", 450, 3), ("3", 450, 1), ("1", 150, 1)], "T (K)", "p (atm)", (0, 600, 150), (0, 4, 1))}}
= 1 và 2.
- 2 và 3.
- 1 và 3.
- không có hai trạng thái nào.
> Đường 1–2 kéo dài qua gốc tọa độ: p/T = 1/150 = 3/450.
? Một khối khí trong hệ tọa độ V–T đi từ trạng thái A (200 K; 2 lít) đến B (600 K; 3 lít). So với ở A, áp suất ở B
= gấp 2 lần. ## 3*2/3
- gấp 4,5 lần.
- bằng nhau.
- bằng một nửa.
> p tỉ lệ với T/V: (600/3) : (200/2) = 2.
? Khối lượng khí carbon dioxide (M = 44 g/mol) trong bình 5 lít ở 27 °C, 2·10⁵ Pa gần bằng
= 17,6 g. ## 2e5*5e-3/(R*300)*44
- 8,8 g.
- 196 g.
- 1,76 g.
> n = 1000 : 2493 ≈ 0,401 mol; m ≈ 17,6 g.
? Trong phòng 27 °C có một bình hở miệng. Phải đun bình đến nhiệt độ nào để một nửa lượng khí thoát ra?
= 327 °C. ## 600-273
- 54 °C.
- 600 °C.
- 127 °C.
> p, V không đổi nên nT không đổi: n giảm một nửa thì T tăng gấp đôi, 600 K.
? Một bóng đèn có thể tích 0,1 lít chứa khí ở 27 °C, áp suất 0,8·10⁵ Pa. Số phân tử khí trong bóng khoảng
= 1,93·10²¹. ## .8e5*1e-4/(k*300)
- 1,93·10²⁴.
- 3,2·10⁻³.
- 2,15·10²².
> N = pV/(kT) = 8 : (4,14·10⁻²¹) ≈ 1,93·10²¹.
? Khí dãn đẳng nhiệt từ thể tích 4 lít, áp suất giảm từ 3 atm đến 1,2 atm, rồi được nung đẳng áp để thể tích tăng thêm 5 lít. Nhiệt độ ban đầu 300 K. Nhiệt độ cuối là
= 450 K. ## 300*15/10
- 375 K.
- 600 K.
- 150 K.
> Sau đẳng nhiệt V = 10 lít; đẳng áp đến 15 lít: 300 · 15 : 10 = 450 K.
? Hai bình giống nhau nối bằng ống nhỏ có thể tích không đáng kể chứa khí ở 300 K, 1 atm. Giữ một bình ở 300 K, nung bình kia đến 600 K. Áp suất chung là
= 1,33 atm. ## 2/300/(1/300+1/600)
- 1,5 atm.
- 2 atm.
- 1,25 atm.
> 2 · 1/300 = p(1/300 + 1/600) nên p = 4/3 atm.
? Một ca nô cứu hộ mang phao hơi 300 lít. Phao được bơm đến 1,2 atm ở 27 °C từ bình CO₂ nén. Số mol khí cần dùng là bao nhiêu? Lấy 1 atm = 1,013·10⁵ Pa.
= 14,6 mol. ## 1.2*1.013e5*.3/(R*300)
- 12,2 mol.
- 162 mol.
- 1,46 mol.
> n = 1,2 · 1,013·10⁵ · 0,3 : (8,31 · 300) ≈ 14,6 mol.
?ds Chu trình của 1 mol khí lí tưởng trong hệ tọa độ p–V.{{qua_trinh("pV", [("A", 10, 1), ("B", 10, 3), ("C", 30, 1), ("A", 10, 1)], "V (lít)", "p (10⁵ Pa)", (0, 40, 10), (0, 4, 1), hyp=(1,))}}
+ Quá trình B → C là đẳng nhiệt. > pV tại B và C đều bằng 30. ## 10*3==30*1
+ Nhiệt độ ở B khoảng 361 K. > 3·10⁵ · 0,01 : 8,31 ≈ 361 K. ## abs(3e5*.01/R-361)<.1
- Nhiệt độ ở A bằng nửa nhiệt độ ở B. > Bằng một phần ba.
- Trong quá trình C → A, khí dãn nở. > Khí bị nén đẳng áp và lạnh đi.
?ds Lốp xe máy thể tích 4 lít chứa khí ở 27 °C, áp suất 2,5·10⁵ Pa.
+ Số mol khí khoảng 0,40 mol. > 2,5·10⁵ · 0,004 : (8,31 · 300) ≈ 0,40. ## abs(1000/(R*300)-.4)<.005
+ Đi dưới nắng khí nóng đến 57 °C, áp suất là 2,75·10⁵ Pa. > 2,5 · 330 : 300. ## abs(2.5*1.1-2.75)<1e-9
- Muốn áp suất trở lại 2,5·10⁵ Pa ở 57 °C phải xả ra 20% lượng khí. > n₂/n₁ = 300 : 330 ≈ 0,91, xả khoảng 9%. ## abs(1-300/330-.2)<.01
- Sau khi xả và lốp nguội lại 27 °C, áp suất vẫn là 2,5·10⁵ Pa. > Còn 2,5 · 300 : 330 ≈ 2,27·10⁵ Pa, lốp non hơi.
?ds Một khối khí lí tưởng trong hệ tọa độ V–T: 1 (300 K; 3 lít) → 2 (600 K; 6 lít) → 3 (600 K; 3 lít) → 1. Áp suất ở trạng thái 1 là 1 atm.
+ Quá trình 1 → 2 là đẳng áp. > V/T = 1/100 ở cả hai trạng thái. ## 3/300==6/600
+ Áp suất ở trạng thái 3 là 2 atm. > Cùng V với trạng thái 1, T gấp đôi. ## 600/300==2
- Quá trình 2 → 3 là đẳng tích. > Đẳng nhiệt ở 600 K.
- Quá trình 3 → 1 là đẳng áp. > Thể tích 3 lít không đổi nên là đẳng tích.
?so Khí có thể tích 3 lít ở 2 atm, 300 K. Khi thể tích là 4 lít, nhiệt độ 400 K, áp suất bằng bao nhiêu atm? | 2 | atm
> 2 · 3 · 400 : (300 · 4) = 2 atm.
?so Một bình 24,93 lít chứa khí oxygen (M = 32 g/mol) ở 27 °C, 2·10⁵ Pa. Khối lượng khí bằng bao nhiêu gam? | round(2e5*.02493/(8.31*300)*32,6) | g
> n = 2·10⁵ · 0,02493 : (8,31 · 300) = 2 mol nên m = 64 g.
?so Khí trong bình kín có nhiệt độ tăng thêm 15 K thì áp suất tăng thêm 5%. Nhiệt độ ban đầu bằng bao nhiêu kenvin? | 300 | K
> Δp/p = ΔT/T nên T = 15 : 0,05 = 300 K.
?so Bình chứa 0,8 kg khí ở 27 °C, 8 atm. Lấy bớt khí ra đến khi áp suất còn 3 atm, nhiệt độ 27 °C. Khối lượng khí đã lấy ra bằng bao nhiêu kilôgam? | 0.5 | kg
> Còn lại 0,8 · 3 : 8 = 0,3 kg, lấy ra 0,5 kg.
# vd | Vận dụng, nâng cao | Nâng cao | 45
? Một bình chứa khí có van an toàn tiết diện 2 cm², giữ bởi lò xo ép với lực 40 N. Ở 27 °C áp suất trong bình 2·10⁵ Pa. Áp suất khí quyển 10⁵ Pa. Van mở ở nhiệt độ
= 177 °C. ## 300*3/2-273
- 27 °C.
- 327 °C.
- 450 °C.
> Van mở khi p = 10⁵ + 40 : (2·10⁻⁴) = 3·10⁵ Pa; T = 300 · 1,5 = 450 K = 177 °C.
? Một khinh khí cầu hở phía dưới thể tích 2000 m³, tổng khối lượng vỏ, giỏ và người là 400 kg. Không khí ngoài 27 °C, khối lượng riêng 1,2 kg/m³. Không khí trong khí cầu phải nóng ít nhất
= 87 °C. ## 300*1.2-273
- 60 °C.
- 360 °C.
- 127 °C.
> Khối lượng riêng bên trong phải bằng 1,2 − 400 : 2000 = 1,0 kg/m³; T = 300 · 1,2 = 360 K = 87 °C.
? Một chiếc lọ đậy nút ở 27 °C, áp suất trong và ngoài đều 10⁵ Pa. Nút có tiết diện 2 cm² và bật ra khi lực đẩy của khí thắng áp lực khí quyển cộng lực ma sát 4 N. Nhiệt độ khí trong lọ khi nút bật là
= 87 °C. ## 300*1.2-273
- 32,4 °C.
- 60 °C.
- 127 °C.
> p = 10⁵ + 4 : (2·10⁻⁴) = 1,2·10⁵ Pa; T = 360 K = 87 °C.
? Nhiệt độ của một khối khí tăng từ 27 °C đến 177 °C, đồng thời thể tích tăng gấp đôi. Mật độ phân tử và động năng trung bình phân tử lần lượt
= giảm 2 lần; tăng 1,5 lần.
- giảm 2 lần; tăng 6,6 lần.
- không đổi; tăng 1,5 lần.
- tăng 2 lần; giảm 1,5 lần.
> μ = N/V; Eđ tỉ lệ với T: 450 : 300 = 1,5.
?ds Một bình thép 50 lít chứa khí nén ở 200 atm, 27 °C dùng để nạp các bình nhỏ 5 lít (ban đầu rỗng) đến áp suất 10 atm ở cùng nhiệt độ.
+ Lượng khí trong bình lớn tương đương 10 000 lít ở 1 atm. > 50 · 200. ## 50*200==10000
+ Mỗi bình nhỏ nhận lượng khí tương đương 50 lít ở 1 atm. > 5 · 10. ## 5*10==50
- Nạp được 200 bình nhỏ. > Khi bình lớn còn 10 atm thì không nạp tiếp được: 50 · 190 : 50 = 190 bình. ## 50*190/50==200
- Nếu để bình ngoài nắng ở 57 °C, áp suất trong bình lớn là 422 atm. > 200 · 330 : 300 = 220 atm. ## 200*330/300==422
?ds Một xilanh cách nhiệt chứa 0,5 mol khí đơn nguyên tử lí tưởng ở 300 K (nội năng U = (3/2)nRT). Khí nhận công 400 J khi bị nén nhanh.
+ Nội năng của khí tăng 400 J. > Q = 0 nên ΔU = A.
+ Nhiệt độ khí tăng khoảng 64 K. > 400 : (1,5 · 0,5 · 8,31) ≈ 64 K. ## abs(400/(.75*R)-64.2)<.1
- Áp suất khí tăng đúng tỉ lệ nghịch với thể tích. > Nhiệt độ tăng nên áp suất tăng nhiều hơn so với nén đẳng nhiệt.
- Động năng trung bình của nguyên tử khí không đổi. > Tăng vì nhiệt độ tăng.
?so Một xilanh thẳng đứng, pit-tông khối lượng 5 kg, tiết diện 50 cm², khí bên dưới ở 27 °C cao 30 cm. Đặt thêm vật 5 kg lên pit-tông và nung khí để pit-tông trở về vị trí cũ. Nhiệt độ khí lúc đó bằng bao nhiêu kenvin (làm tròn đến hàng đơn vị)? Áp suất khí quyển 10⁵ Pa, g = 10 m/s². | round(300*1.2/1.1) | K
> p₁ = 10⁵ + 50 : 0,005 = 1,1·10⁵ Pa; p₂ = 1,2·10⁵ Pa; V không đổi: T = 300 · 1,2 : 1,1 ≈ 327 K.
?so Bóng bay cao su chứa 0,1 mol khí helium ở 27 °C, áp suất trong bóng 1,1·10⁵ Pa. Thể tích bóng bằng bao nhiêu lít (làm tròn đến hàng phần trăm)? R = 8,31 J/(mol·K). | round(.1*8.31*300/1.1e5*1000,2) | lít
> V = 0,1 · 8,31 · 300 : (1,1·10⁵) ≈ 2,27·10⁻³ m³ = 2,27 lít.
?so Một bình kín dung tích 20 lít chứa không khí ở 27 °C, 1 atm. Cho vào bình 9 g nước rồi đun đến 127 °C, nước hóa hơi hết. Áp suất trong bình bằng bao nhiêu atm (làm tròn đến hàng phần mười)? M nước 18 g/mol, R = 8,31 J/(mol·K), 1 atm = 1,013·10⁵ Pa. | round(400/300+.5*8.31*400/.02/1.013e5,1) | atm
> Không khí: 1 · 400 : 300 = 1,33 atm. Hơi nước: 0,5 · 8,31 · 400 : 0,02 = 83 100 Pa ≈ 0,82 atm. Tổng khoảng 2,2 atm (2,15 làm tròn đến hàng phần mười).
?tl Một mol khí lí tưởng thực hiện chu trình 1 → 2 → 3 → 1: 1 → 2 đẳng tích, áp suất tăng gấp 3; 2 → 3 đẳng nhiệt về áp suất ban đầu; 3 → 1 đẳng áp. Biết T₁ = 300 K, p₁ = 10⁵ Pa. Tính các thông số của ba trạng thái và công khí nhận trong quá trình 3 → 1.
> V₁ = RT₁/p₁ = 8,31 · 300 : 10⁵ = 0,02493 m³. Trạng thái 2: V₂ = V₁, p₂ = 3·10⁵ Pa, T₂ = 900 K. Trạng thái 3: p₃ = 10⁵ Pa, T₃ = 900 K, V₃ = 3V₁ = 0,07479 m³. Trong quá trình 3 → 1 khí bị nén đẳng áp, nhận công A = p₁(V₃ − V₁) = 10⁵ · 0,04986 ≈ 4986 J.
?tl Một ống thủy tinh thẳng đứng, kín đầu dưới, chứa cột không khí cao 40 cm ở 27 °C, ngăn bởi cột thủy ngân cao 10 cm phía trên. Áp suất khí quyển 75 cmHg. a) Tính áp suất khí. b) Đun đến 87 °C thì cột khí cao bao nhiêu (thủy ngân chưa trào)? c) Cần rót thêm bao nhiêu xentimét thủy ngân để ở 87 °C cột khí trở lại 40 cm?
> a) p₁ = 75 + 10 = 85 cmHg. b) Áp suất không đổi: l₂ = 40 · 360 : 300 = 48 cm. c) Thể tích không đổi so với ban đầu: p₂ = 85 · 360 : 300 = 102 cmHg, cần cột thủy ngân 102 − 75 = 27 cm, tức rót thêm 17 cm.
""")
