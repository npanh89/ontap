from li12 import bai
B = bai(11, "Phương trình trạng thái của khí lí tưởng", "🧮", """
🧮 | Phương trình trạng thái | pV/T = hằng số với một lượng khí xác định
⚗️ | Phương trình Clapeyron | pV = nRT
🔒 | Quá trình đẳng tích | p/T = hằng số
🚗 | Vận dụng | Bóng thám không, túi khí, lốp xe
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Lập phương trình trạng thái
{{qua_trinh("pV", [("1", 1, 4), ("1'", 2, 2), ("2", 4, 2)], "V", "p", (0, 5, 1), (0, 5, 1), hyp=(0,), xn={}, yn={})}}
Một khối khí chuyển từ trạng thái 1 (p₁, V₁, T₁) sang 2 (p₂, V₂, T₂) qua trạng thái trung gian 1' (p₂, V', T₁).
: a) Từ 1 đến 1' là quá trình [[đẳng nhiệt|đẳng áp|đẳng tích]]: p₁V₁ = [[p₂V'|p₂V₂|V'/T₁]].
: b) Từ 1' đến 2 là quá trình [[đẳng áp|đẳng nhiệt|đẳng tích]]: V'/T₁ = [[V₂/T₂|V₁/T₁|p₂/T₂]].
: c) Kết hợp lại: p₁V₁/T₁ = [[p₂V₂/T₂|p₂T₂/V₂|V₂T₂/p₂]], tức là pV/T = [[hằng số|0|T]].
: d) Hằng số này phụ thuộc vào [[lượng khí (số mol)|thứ tự các quá trình|hình dạng bình chứa]].
@ Hoạt động 2. Phương trình Clapeyron
: a) Với n mol khí: pV = [[nRT|nR/T|nT/R]], trong đó R ≈ 8,31 [[J/(mol·K)|J/mol|J·K]].
: b) Số mol: n = [[m/M|M/m|mM]], với m là khối lượng khí, M là khối lượng mol.
: c) Khi dùng R = 8,31 J/(mol·K): p tính bằng [[Pa|atm|mmHg]], V tính bằng [[m³|lít|cm³]], T tính bằng [[K|°C]].
: d) Áp suất của 1 mol khí ở 300 K trong bình 24,93 lít là [[10⁵ Pa|10² Pa|2,4·10⁵ Pa]]. ## abs(R*300/.02493-1e5)<1
@ Hoạt động 3. Các trường hợp riêng
% T không đổi | p không đổi | V không đổi
* pV = hằng số (định luật Boyle) :: T không đổi
* V/T = hằng số (định luật Charles) :: p không đổi
* p/T = hằng số (quá trình đẳng tích) :: V không đổi
: Khí trong bình kín ở 300 K có áp suất 2 atm. Đun đến 450 K, áp suất là [[3 atm|1,33 atm|4,5 atm]]. ## 2*450/300==3
@ Hoạt động 4. Đồ thị của quá trình đẳng tích
{{do_thi2([(DO, "V₁", [(0, 0), (500, 5)]), (XA, "V₂", [(0, 0), (500, 2.5)])], "T (K)", "p (atm)", (0, 600, 100), (0, 6, 1))}}
: a) Trong hệ tọa độ p–T, đường đẳng tích là đường thẳng có phần kéo dài qua [[gốc tọa độ|điểm 273 K]].
: b) Hai đường ứng với cùng lượng khí. Ở cùng nhiệt độ, áp suất ở V₁ lớn hơn nên V₁ [[nhỏ hơn|lớn hơn]] V₂.
! phương trình p₁V₁/T₁ = p₂V₂/T₂ chỉ dùng khi lượng khí không đổi. Nếu khí bị rò hoặc được bơm thêm, hãy dùng pV = nRT cho từng trạng thái.
@@ II. Vận dụng
@w Hoạt động 5. Bóng thám không
Một bóng thám không cần có bán kính 10 m khi bay ở tầng khí quyển có áp suất 0,03 atm và nhiệt độ 200 K. Hỏi khi bơm ở mặt đất (1 atm, 300 K) bóng có bán kính bao nhiêu?
> Lượng khí không đổi: p₁V₁/T₁ = p₂V₂/T₂ nên V₁/V₂ = (0,03/1)·(300/200) = 0,045. Vì V tỉ lệ với R³ nên R₁ = 10·∛0,045 ≈ 3,6 m.
@w Hoạt động 6. Túi khí ô tô
Trong túi khí, phản ứng 2NaN₃ → 2Na + 3N₂ sinh ra khí nitrogen. Nếu dùng 100 g NaN₃ (M = 65 g/mol) và túi khí phồng đến thể tích 48 lít ở 30 °C thì áp suất khí trong túi là bao nhiêu?
> n(NaN₃) = 100 : 65 ≈ 1,54 mol, sinh ra n(N₂) = 1,54 · 3/2 ≈ 2,31 mol. p = nRT/V = 2,31 · 8,31 · 303 : 0,048 ≈ 1,21·10⁵ Pa, khoảng 1,2 atm.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Phương trình trạng thái của một lượng khí lí tưởng xác định là
= $\dfrac{pV}{T}$ = hằng số.
- $\dfrac{pT}{V}$ = hằng số.
- $\dfrac{VT}{p}$ = hằng số.
- $pVT$ = hằng số.
> Hay p₁V₁/T₁ = p₂V₂/T₂.
? Phương trình Clapeyron là
= $pV=nRT$.
- $pV=\dfrac{nR}{T}$.
- $pT=nRV$.
- $pV=\dfrac{RT}{n}$.
> R ≈ 8,31 J/(mol·K), n là số mol khí.
? Giá trị của hằng số khí lí tưởng trong hệ SI là
= 8,31 J/(mol·K).
- 8,31 J/(kg·K).
- 1,38·10⁻²³ J/K.
- 6,02·10²³ mol⁻¹.
> 1,38·10⁻²³ J/K là hằng số Boltzmann, 6,02·10²³ mol⁻¹ là số Avogadro.
? Với một lượng khí có thể tích không đổi thì
= áp suất tỉ lệ thuận với nhiệt độ tuyệt đối.
- áp suất tỉ lệ nghịch với nhiệt độ tuyệt đối.
- áp suất không đổi.
- áp suất tỉ lệ thuận với nhiệt độ Celsius.
> Từ pV/T = hằng số suy ra p/T = hằng số.
? Trong hệ tọa độ p–T, đường biểu diễn quá trình đẳng tích là
= đường thẳng có phần kéo dài đi qua gốc tọa độ.
- đường hypebol.
- đường thẳng song song trục T.
- đường thẳng song song trục p.
> p = hằng số · T.
? Một lượng khí có p₁ = 1 atm, V₁ = 12 lít, T₁ = 300 K được nén đến V₂ = 4 lít, nhiệt độ 400 K. Áp suất lúc sau là
= 4 atm. ## 12/300*400/4
- 3 atm.
- 2,25 atm.
- 5 atm.
> p₂ = 1 · 12 · 400 : (300 · 4) = 4 atm.
? Khí trong bình kín ở 27 °C có áp suất 1,5 atm. Khi nhiệt độ là 127 °C, áp suất là
= 2 atm. ## 1.5*400/300
- 7,1 atm.
- 1,125 atm.
- 2,5 atm.
> 1,5 · 400 : 300 = 2 atm.
? Số mol của 8 g khí helium (M = 4 g/mol) là
= 2 mol. ## 8/4
- 0,5 mol.
- 32 mol.
- 4 mol.
> n = m/M = 2 mol.
? Thể tích của 2 mol khí lí tưởng ở 300 K, áp suất 10⁵ Pa gần bằng
= 49,9 lít. ## 2*R*300/1e5*1000
- 24,9 lít.
- 44,8 lít.
- 4,99 lít.
> V = 2 · 8,31 · 300 : 10⁵ = 0,04986 m³.
? Phương trình trạng thái của khí lí tưởng áp dụng gần đúng cho khí thực khi
= áp suất không quá lớn và nhiệt độ không quá thấp.
- áp suất rất lớn.
- nhiệt độ gần nhiệt độ hóa lỏng.
- khí ở thể lỏng.
> Khi đó kích thước phân tử và lực tương tác không đáng kể.
? Đại lượng nào sau đây KHÔNG phải thông số trạng thái của một lượng khí xác định?
= Khối lượng mol.
- Áp suất.
- Thể tích.
- Nhiệt độ tuyệt đối.
> Khối lượng mol đặc trưng cho chất khí.
? Một khối khí có áp suất tăng gấp đôi, thể tích giảm một nửa. Nhiệt độ tuyệt đối của khí
= không đổi.
- tăng gấp đôi.
- giảm một nửa.
- tăng gấp bốn.
> Tích pV không đổi nên T không đổi.
? Khi sử dụng phương trình pV = nRT với R = 8,31 J/(mol·K), thể tích 5 lít phải đổi thành
= 5·10⁻³ m³. ## 5e-3
- 5·10⁻⁶ m³.
- 50 m³.
- 0,5 m³.
> 1 lít = 10⁻³ m³.
? Áp suất khí trong lốp ô tô tăng sau khi chạy đường dài chủ yếu vì
= khí trong lốp nóng lên trong khi thể tích lốp gần như không đổi.
- lượng khí trong lốp tăng.
- thể tích lốp giảm mạnh.
- áp suất khí quyển tăng.
> Ma sát và biến dạng của lốp làm khí nóng lên.
?ds Một lượng khí biến đổi từ trạng thái 1 (2 atm, 6 lít, 300 K) sang trạng thái 2 (3 atm, 8 lít).
+ Ở trạng thái 2, nhiệt độ là 600 K. > 300 · 3 · 8 : (2 · 6) = 600 K. ## 300*24/12==600
- Nhiệt độ lúc sau phụ thuộc cách biến đổi từ 1 sang 2. > Chỉ phụ thuộc trạng thái đầu và cuối.
+ Giá trị pV/T ở hai trạng thái bằng nhau. > Lượng khí không đổi.
- Nếu lượng khí tăng gấp đôi thì pV/T không đổi. > pV/T = nR tăng gấp đôi.
?ds Xét 1 mol khí lí tưởng.
+ Ở 273 K và 1,013·10⁵ Pa, thể tích là 22,4 lít. > 8,31 · 273 : 1,013·10⁵ ≈ 0,0224 m³. ## abs(R*273/1.013e5-.0224)<1e-4
+ Ở 298 K và 10⁵ Pa, thể tích khoảng 24,8 lít. > 8,31 · 298 : 10⁵ ≈ 0,0248 m³. ## abs(R*298/1e5-.0248)<1e-4
- Thể tích 1 mol khí hydrogen nhỏ hơn 1 mol khí oxygen ở cùng nhiệt độ và áp suất. > Bằng nhau, V = RT/p không phụ thuộc loại khí.
- Giá trị pV của 1 mol khí không phụ thuộc nhiệt độ. > pV = RT tăng theo nhiệt độ.
?ds Xét quá trình đẳng tích của một lượng khí.
+ Áp suất tăng khi nhiệt độ tăng. > p tỉ lệ thuận với T.
+ Khí không thực hiện công. > Thể tích không đổi.
- Mật độ phân tử khí giảm khi nhiệt độ tăng. > Số phân tử và thể tích không đổi.
- Khi nhiệt độ tăng từ 50 °C lên 100 °C thì áp suất tăng gấp đôi. > 373 : 323 ≈ 1,15 lần.
?tl Từ định luật Boyle và định luật Charles, hãy lập phương trình trạng thái của một lượng khí lí tưởng xác định.
> Xét khí chuyển từ trạng thái 1 (p₁, V₁, T₁) sang 1' (p₂, V', T₁) bằng quá trình đẳng nhiệt: p₁V₁ = p₂V' nên V' = p₁V₁/p₂. Từ 1' sang 2 (p₂, V₂, T₂) bằng quá trình đẳng áp: V'/T₁ = V₂/T₂. Thay V' vào: p₁V₁/(p₂T₁) = V₂/T₂, suy ra p₁V₁/T₁ = p₂V₂/T₂, tức pV/T = hằng số.
?tl Viết phương trình Clapeyron, giải thích các đại lượng và đơn vị. Suy ra công thức tính khối lượng riêng của khí theo p, T, M.
> pV = nRT, với p (Pa), V (m³), n (mol), R ≈ 8,31 J/(mol·K), T (K). Vì n = m/M nên pV = (m/M)RT, suy ra ρ = m/V = pM/(RT), M tính bằng kg/mol.
# lt | Luyện tập: áp dụng phương trình trạng thái | Trung bình | 45
? Trong xilanh động cơ có 2 dm³ hỗn hợp khí ở 1 atm, 47 °C. Pit-tông nén hỗn hợp còn 0,2 dm³, áp suất 15 atm. Nhiệt độ hỗn hợp khí nén là
= 480 K. ## 320*15*.2/2
- 207 K.
- 70,5 K.
- 320 K.
> 320 · 15 · 0,2 : (1 · 2) = 480 K, tức 207 °C.
? Một bình chứa 2 g khí helium ở 27 °C, thể tích 5 lít. Áp suất khí gần bằng
= 2,49·10⁵ Pa. ## .5*R*300/5e-3
- 2,49·10² Pa.
- 9,97·10⁵ Pa.
- 2,24·10⁴ Pa.
> n = 0,5 mol; p = 0,5 · 8,31 · 300 : 0,005 ≈ 2,49·10⁵ Pa.
? Bình 10 lít chứa khí oxygen (M = 32 g/mol) ở 27 °C, áp suất 2,493·10⁶ Pa. Khối lượng khí là
= 320 g. ## 2.493e6*.01/(R*300)*32
- 32 g.
- 160 g.
- 640 g.
> n = 2,493·10⁶ · 0,01 : (8,31 · 300) = 10 mol nên m = 320 g.
? Khối lượng riêng của không khí (M = 29 g/mol) ở 27 °C, 10⁵ Pa là
= 1,16 kg/m³. ## 1e5*.029/(R*300)
- 1,29 kg/m³.
- 12,9 kg/m³.
- 0,86 kg/m³.
> ρ = pM/(RT) = 10⁵ · 0,029 : (8,31 · 300) ≈ 1,16 kg/m³.
? Lốp ô tô có áp suất 2,4 atm ở 27 °C. Khi chạy, nhiệt độ khí trong lốp là 52 °C, thể tích không đổi. Áp suất khí là
= 2,6 atm. ## 2.4*325/300
- 4,6 atm.
- 2,2 atm.
- 2,9 atm.
> 2,4 · 325 : 300 = 2,6 atm.
? Một bóng đèn sợi đốt chứa khí trơ. Khi sáng nhiệt độ khí là 127 °C và áp suất bằng 1 atm. Khi tắt ở 27 °C, áp suất khí là
= 0,75 atm. ## .75
- 1,33 atm.
- 0,21 atm.
- 1 atm.
> 1 · 300 : 400 = 0,75 atm.
? Một bình khí nén ở 27 °C, áp suất 40 atm. Một nửa khối lượng khí thoát ra và nhiệt độ còn 12 °C. Áp suất khí là
= 19 atm. ## 40*.5*285/300
- 20 atm.
- 38 atm.
- 8,9 atm.
> p = nRT/V: 40 · 0,5 · 285 : 300 = 19 atm.
? Một quả bóng thám không có thể tích 200 m³ ở mặt đất (1 atm, 27 °C). Ở độ cao có áp suất 0,2 atm và nhiệt độ −48 °C, thể tích bóng là
= 750 m³. ## 200/.2*225/300
- 1000 m³.
- 30 m³.
- 1333 m³.
> 200 · (1 : 0,2) · (225 : 300) = 750 m³.
? Khí biến đổi từ 1 đến 2 như đồ thị. Biết T₁ = 300 K, nhiệt độ T₂ là{{qua_trinh("pV", [("1", 2, 1), ("2", 4, 3)], "V (lít)", "p (atm)", (0, 5, 1), (0, 4, 1))}}
= 1800 K. ## 300*6
- 600 K.
- 900 K.
- 450 K.
> T₂ = 300 · (3 · 4) : (1 · 2) = 1800 K.
? Cùng khối lượng, cùng nhiệt độ và cùng thể tích, khí hydrogen (M = 2 g/mol) và oxygen (M = 32 g/mol) có tỉ số áp suất
= 16. ## 16
- 1/16.
- 1.
- 4.
> p tỉ lệ với số mol m/M nên tỉ số là 32 : 2 = 16.
? Phải giảm nhiệt độ của khí trong bình kín đi bao nhiêu để áp suất giảm 20% so với lúc đầu ở 300 K?
= 60 K. ## 300*.2
- 240 K.
- 20 K.
- 30 K.
> T₂ = 0,8 · 300 = 240 K, giảm 60 K.
? Một khối khí thực hiện hai quá trình: đẳng tích từ 300 K, 1 atm đến 2 atm; rồi đẳng áp để thể tích tăng 1,5 lần. Nhiệt độ cuối là
= 900 K. ## 300*2*1.5
- 600 K.
- 450 K.
- 1200 K.
> 300 · 2 = 600 K, sau đó 600 · 1,5 = 900 K.
?ds Chu trình của một lượng khí trong hệ tọa độ p–V, biết T₁ = 300 K.{{qua_trinh("pV", [("1", 2, 2), ("2", 2, 4), ("3", 6, 4), ("4", 6, 2), ("1", 2, 2)], "V (lít)", "p (atm)", (0, 8, 2), (0, 6, 2))}}
+ Quá trình 1 → 2 là đẳng tích. > V = 2 lít không đổi.
+ Nhiệt độ ở trạng thái 3 là 1800 K. > 300 · (4 · 6) : (2 · 2) = 1800 K. ## 300*24/4==1800
- Nhiệt độ ở trạng thái 2 bằng nhiệt độ ở trạng thái 4. > T₂ = 600 K, T₄ = 900 K. ## 300*8/4==300*12/4
- Quá trình 3 → 4 khí nhận công. > Thể tích không đổi nên không có công.
?ds Một bình kín 20 lít chứa 1 mol khí A và 3 mol khí B ở 300 K, không phản ứng hóa học.
+ Tổng số mol khí là 4 mol. > 1 + 3.
+ Áp suất hỗn hợp khoảng 4,99·10⁵ Pa. > 4 · 8,31 · 300 : 0,02 ≈ 4,99·10⁵ Pa. ## abs(4*R*300/.02-4.99e5)<1e3
- Nếu đun đến 600 K thì áp suất tăng gấp 4 lần. > Tăng gấp đôi.
- Nếu rút hết khí A ở cùng nhiệt độ thì áp suất giảm còn 1/4. > Còn 3/4 áp suất ban đầu.
?ds Bảng số liệu của một lượng khí xác định:{{bang("Trạng thái | p (kPa) | V (lít) | T (K);;1 | 100 | 6 | 300;;2 | 150 | 6 | ?;;3 | 150 | ? | 300")}}
+ T₂ = 450 K. > 300 · 150 : 100. ## 300*1.5==450
+ V₃ = 4 lít. > 6 · 100 : 150. ## 6*100/150==4
- Lượng khí là 0,5 mol. > n = 100 000 · 0,006 : (8,31 · 300) ≈ 0,24 mol. ## abs(600/(R*300)-.5)<.01
- Từ trạng thái 2 sang trạng thái 3 là quá trình đẳng nhiệt. > Áp suất 150 kPa không đổi nên là đẳng áp.
?so Khí có p₁ = 1,2 atm, V₁ = 5 lít, t₁ = 27 °C. Nung đến 127 °C và nén còn 4 lít. Áp suất bằng bao nhiêu atm? | 2 | atm
> 1,2 · 5 · 400 : (300 · 4) = 2 atm.
?so Một bình 8,31 lít chứa khí ở 27 °C và 3·10⁵ Pa. Số mol khí trong bình bằng bao nhiêu? | 1 | mol
> n = 3·10⁵ · 8,31·10⁻³ : (8,31 · 300) = 1 mol.
?so Khí trong nồi kín có nhiệt độ 20 °C, áp suất 1 atm. Van xả mở khi áp suất trong nồi là 1,5 atm. Van mở ở nhiệt độ bao nhiêu độ C? Coi lượng khí và thể tích không đổi, bỏ qua hơi nước. | 166.5 | °C
> T = 293 · 1,5 = 439,5 K, tức 166,5 °C.
?so Một quả bóng có thể tích 2 m³ chứa khí helium (M = 4 g/mol) ở 27 °C, 1,2·10⁵ Pa. Khối lượng khí bằng bao nhiêu gam (làm tròn đến hàng đơn vị)? | round(1.2e5*2/(8.31*300)*4) | g
> n = 1,2·10⁵ · 2 : (8,31 · 300) ≈ 96,3 mol; m ≈ 385 g.
# vd | Vận dụng, nâng cao | Nâng cao | 45
? Một bình thủy tinh kín chịu được áp suất tối đa 9·10⁵ Pa, chứa khí ở 27 °C và 3·10⁵ Pa. Có thể nung bình đến nhiệt độ tối đa
= 627 °C. ## 900-273
- 81 °C.
- 900 °C.
- 300 °C.
> T = 300 · 3 = 900 K, tức 627 °C.
? Một máy nén mỗi phút hút 6 m³ không khí ở 1 atm, 17 °C, nén vào bình thể tích 1,5 m³. Sau 5 phút, nhiệt độ khí trong bình là 46 °C. Áp suất trong bình lúc đó (ban đầu chưa có khí) là
= 22 atm. ## 30/1.5*319/290
- 20 atm.
- 4,4 atm.
- 54 atm.
> Hút được 30 m³: p = 30 · 319 : (1,5 · 290) = 22 atm.
? Hai bình cách nhiệt với nhau, nối bằng ống nhỏ, chứa cùng loại khí. Bình A thể tích V ở 300 K, bình B thể tích 2V ở 400 K. Tỉ số số mol khí n_A/n_B khi cân bằng áp suất là
= 2/3.
- 1/2.
- 3/8.
- 3/2.
> n = pV/(RT): (V/300) : (2V/400) = 400 : 600 = 2/3.
? Một bọt khí từ đáy hồ (4 °C, áp suất 3,5 atm) nổi lên mặt nước (27 °C, 1 atm). Thể tích bọt khí tăng khoảng
= 3,8 lần. ## 3.5*300/277
- 3,5 lần.
- 3,2 lần.
- 23,6 lần.
> 3,5 · 300 : 277 ≈ 3,8 lần.
?ds Một phòng thể tích 60 m³, không kín, áp suất 10⁵ Pa. Nhiệt độ tăng từ 17 °C lên 27 °C. M không khí = 29 g/mol.
+ Ban đầu phòng chứa khoảng 72 kg không khí. > 10⁵ · 60 · 0,029 : (8,31 · 290) ≈ 72,2 kg. ## abs(6e6*.029/(R*290)-72.2)<.1
+ Khối lượng không khí thoát ra khoảng 2,4 kg. > 72,2 · 10 : 300 ≈ 2,4 kg. ## abs(72.2*10/300-2.4)<.05
- Áp suất không khí trong phòng tăng. > Phòng không kín nên áp suất bằng áp suất khí quyển.
- Nếu phòng kín thì áp suất tăng khoảng 10%. > Tăng 10 : 290 ≈ 3,4%. ## abs(10/290-.1)<.01
?ds Bình 40 lít chứa 3,96 kg khí oxygen (M = 32 g/mol), chịu được áp suất tối đa 1,2·10⁷ Pa.
+ Số mol khí là 123,75 mol. > 3960 : 32. ## 3960/32==123.75
+ Ở 27 °C, áp suất khoảng 7,7·10⁶ Pa. > 123,75 · 8,31 · 300 : 0,04 ≈ 7,71·10⁶ Pa. ## abs(123.75*R*300/.04-7.71e6)<1e4
- Bình an toàn đến 300 °C. > T tối đa = 1,2·10⁷ · 0,04 : (123,75 · 8,31) ≈ 467 K, tức 194 °C. ## 1.2e7*.04/(123.75*R)>573
- Để an toàn, có thể đặt bình gần bếp lò vì vỏ thép cách nhiệt. > Thép dẫn nhiệt tốt, đặt gần nguồn nhiệt rất nguy hiểm.
?so Một bình chứa khí ở 27 °C, áp suất 3 atm. Sau khi lấy ra 20% khối lượng khí và nung đến 77 °C, áp suất bằng bao nhiêu atm? | 2.8 | atm
> 3 · 0,8 · 350 : 300 = 2,8 atm.
?so Bơm không khí (1 atm, 27 °C) vào lốp xe thể tích 3 lít đã có sẵn không khí ở 1 atm, 27 °C. Mỗi lần bơm 0,2 lít. Cần bơm bao nhiêu lần để áp suất trong lốp là 3,3 atm khi nhiệt độ trong lốp là 57 °C? | 30 | lần
> 3,3 · 3 : 330 = (3 + 0,2N) · 1 : 300 nên 3 + 0,2N = 9 và N = 30.
?so Một khinh khí cầu cần lượng khí helium chiếm 1500 m³ ở 27 °C, 1 atm. Helium được chở trong các bình 50 lít ở 150 atm, 27 °C. Cần ít nhất bao nhiêu bình (coi khí ra hết)? | 200 | bình
> Mỗi bình cho 50 · 150 = 7500 lít = 7,5 m³ ở 1 atm; 1500 : 7,5 = 200 bình.
?tl Một xilanh nằm ngang kín hai đầu, pit-tông mỏng cách nhiệt trượt không ma sát chia xilanh thành hai phần bằng nhau, mỗi phần dài 20 cm, khí ở 27 °C, áp suất 1 atm. Nung phần trái thêm 90 °C, giữ nhiệt độ phần phải không đổi. Tính độ dịch chuyển của pit-tông và áp suất khí khi cân bằng.
> Khi cân bằng áp suất hai bên bằng p. Phần trái: p(20 + x)/390 = 20/300. Phần phải: p(20 − x) = 20. Chia hai vế: (20 + x)/(20 − x) = 1,3 nên x = 6 : 2,3 ≈ 2,6 cm về bên phải. p = 20 : (20 − 2,61) ≈ 1,15 atm.
?tl Vì sao trước khi đi xa vào ngày nắng nóng không nên bơm lốp xe quá căng? Tính minh họa với lốp bơm 2,8 atm ở 25 °C, khi chạy nhiệt độ khí trong lốp 65 °C, giới hạn của lốp 3,1 atm.
> Khi chạy, ma sát và biến dạng làm khí trong lốp nóng lên, thể tích gần như không đổi nên áp suất tăng theo nhiệt độ tuyệt đối: p₂ = 2,8 · 338 : 298 ≈ 3,18 atm, vượt giới hạn 3,1 atm, lốp có thể nổ. Cần bơm đúng áp suất khuyến cáo khi lốp nguội.
""")
