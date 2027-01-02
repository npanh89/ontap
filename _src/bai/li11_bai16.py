from ly11 import bai
B = bai(16, "Lực tương tác giữa hai điện tích", "⚡", """
🧲 | Hai loại điện tích | Cùng dấu đẩy nhau, trái dấu hút nhau
📏 | Định luật Coulomb | Tỉ lệ với tích độ lớn, tỉ lệ nghịch với bình phương khoảng cách
💧 | Trong điện môi | Lực giảm đi ε lần
➕ | Tổng hợp lực điện | Cộng vectơ các lực
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Lực hút và lực đẩy giữa các điện tích
{{dtich([(90,60,"+","q₁"),(260,60,"+","q₂")],[(76,60,26,60,"F₂₁"),(274,60,326,60,"F₁₂")])}}
: a) Có [[hai|ba|một|bốn]] loại điện tích: điện tích dương và điện tích âm.
: b) Các điện tích cùng dấu thì [[đẩy nhau|hút nhau|không tương tác]], trái dấu thì [[hút nhau|đẩy nhau|không tương tác]].
: c) Hai lực F₁₂ và F₂₁ có cùng phương là [[đường thẳng nối hai điện tích|đường vuông góc với đoạn nối hai điện tích]], ngược chiều và có độ lớn [[bằng nhau|khác nhau, lực lên điện tích lớn thì lớn hơn]].
: d) Trong hình, hai điện tích đều dương nên lực tương tác là lực [[đẩy|hút]].
! hai lực tương tác đặt lên hai điện tích khác nhau, tuân theo định luật III Newton.
@ Hoạt động 2. Điện tích điểm và cân xoắn Coulomb
: a) Một vật tích điện được coi là điện tích điểm khi kích thước của nó [[rất nhỏ so với khoảng cách tới điểm xét|nhỏ hơn 1 mm|rất lớn so với khoảng cách tới điểm xét]].
: b) Coulomb dùng [[cân xoắn|cân đòn|lực kế lò xo]] để đo lực giữa hai quả cầu nhỏ tích điện.
: c) Khi giữ nguyên điện tích, khoảng cách tăng 2 lần thì lực [[giảm 4 lần|giảm 2 lần|tăng 4 lần]].
: d) Khi giữ nguyên khoảng cách, tăng một điện tích lên 3 lần thì lực [[tăng 3 lần|tăng 9 lần|giảm 3 lần]].
! F tỉ lệ thuận với tích độ lớn hai điện tích, tỉ lệ nghịch với bình phương khoảng cách.
@ Hoạt động 3. Định luật Coulomb
Trong chân không: $F = k\dfrac{|q_1q_2|}{r^2}$ với $k = \dfrac{1}{4\pi\varepsilon_0} = 9\cdot 10^9$ N·m²/C².
: a) Trong công thức, r là [[khoảng cách giữa hai điện tích điểm|bán kính của quả cầu|đường kính của quả cầu]], đơn vị là [[mét|xentimét|milimét]].
: b) Đơn vị của điện tích là [[culông (C)|niutơn (N)|vôn (V)|ampe (A)]].
: c) Hằng số điện ε₀ ≈ [[8,85·10⁻¹² C²/(N·m²)|9·10⁹ C²/(N·m²)|1,6·10⁻¹⁹ C²/(N·m²)]].
: d) 1 μC = [[10⁻⁶ C|10⁻³ C|10⁻⁹ C]], 1 nC = [[10⁻⁹ C|10⁻⁶ C|10⁻¹² C]].
@ Hoạt động 4. Lực điện trong điện môi
Trong điện môi đồng tính có hằng số điện môi ε: $F = k\dfrac{|q_1q_2|}{\varepsilon r^2}$.
: a) Điện môi là môi trường [[cách điện|dẫn điện tốt]].
: b) So với trong chân không, lực tương tác trong điện môi [[giảm ε lần|tăng ε lần|giảm ε² lần|không đổi]].
: c) Với chân không ε = [[1|0|81]]; không khí có ε gần bằng [[1|0|81]].
: d) Nước nguyên chất có ε ≈ 81 nên lực giữa hai điện tích trong nước [[nhỏ hơn nhiều|lớn hơn nhiều]] so với trong không khí.
@@ II. Luyện tập
@ Bài 1. Lực thay đổi thế nào?
Hai điện tích điểm cách nhau r, hút nhau bằng lực F. Chọn lực mới trong mỗi trường hợp.
% F/9 | 4F | 2F | F/2
* Khoảng cách tăng lên 3r :: F/9
* Khoảng cách giảm còn r/2 :: 4F
* Một điện tích tăng gấp đôi, r giữ nguyên :: 2F
* Đặt trong dầu có ε = 2, r giữ nguyên :: F/2
@ Bài 2. Tính lực theo từng bước
q₁ = 2·10⁻⁶ C và q₂ = −3·10⁻⁶ C đặt trong không khí, cách nhau 30 cm.
~ gan(k*2e-6*3e-6/.3**2, .6)
: a) Đổi r = [[0,3 m|3 m|0,03 m]], nên r² = [[0,09 m²|0,9 m²|0,6 m²]].
: b) |q₁q₂| = [[6·10⁻¹² C²|6·10⁻⁶ C²|5·10⁻¹² C²]].
: c) F = [[0,6 N|6 N|0,18 N|0,06 N]] và là lực [[hút|đẩy]].
: d) Nếu đặt trong dầu có ε = 2, lực còn [[0,3 N|1,2 N|0,15 N]].
@ Bài 3. Tổng hợp hai lực cùng phương
Trên một đường thẳng có A (q₁ = 4 μC), C (q₃ = 1 μC), B (q₂ = 1 μC), C nằm giữa A và B, AC = 20 cm, CB = 10 cm.{{dtich([(60,60,"+","A (q₁)"),(220,60,"+","C (q₃)"),(300,60,"+","B (q₂)")],noi=[(60,60,220,60,"20 cm"),(220,60,300,60,"10 cm")])}}
~ gan(k*4e-12/.04, .9) and gan(k*1e-12/.01, .9)
: a) q₁ đẩy q₃ về phía [[B|A]] với lực [[0,9 N|1,8 N|0,45 N]].
: b) q₂ đẩy q₃ về phía [[A|B]] với lực [[0,9 N|0,09 N|1,8 N]].
: c) Hợp lực lên q₃ bằng [[0|1,8 N|0,9 N]], điện tích q₃ [[cân bằng|chuyển động về phía B|chuyển động về phía A]].
@w Bài 4. Trình bày lời giải
Hai điện tích bằng nhau đặt trong không khí, cách nhau 4 cm thì đẩy nhau một lực 10⁻⁵ N. Tính độ lớn mỗi điện tích. Muốn lực đẩy là 2,5·10⁻⁶ N thì khoảng cách là bao nhiêu?
~ gan(sqrt(1e-5*.04**2/k), 1.33e-9)
> $|q| = \sqrt{\dfrac{Fr^2}{k}} = \sqrt{\dfrac{10^{-5}\cdot 0,04^2}{9\cdot 10^9}} \approx 1,33\cdot 10^{-9}$ C.<br>Lực giảm 4 lần nên khoảng cách tăng 2 lần: r' = 8 cm.
@@ III. Vận dụng
@w Bài 5. Sơn tĩnh điện
Trong công nghệ sơn tĩnh điện, bột sơn và vật cần sơn được tích điện trái dấu. Giải thích vì sao lớp sơn bám đều và ít hao bột sơn.
> Các hạt bột sơn nhiễm điện cùng dấu nên đẩy nhau, tơi đều ra, không vón cục. Vật cần sơn tích điện trái dấu nên hút các hạt sơn, kể cả hạt bay lệch hướng cũng bị kéo về. Vì vậy sơn phủ đều và ít rơi ra ngoài.
@w Bài 6. Lực điện và lực hấp dẫn
Trong nguyên tử hydrogen, electron cách proton 5,3·10⁻¹¹ m. Biết e = 1,6·10⁻¹⁹ C, khối lượng electron 9,1·10⁻³¹ kg, proton 1,67·10⁻²⁷ kg, G = 6,67·10⁻¹¹ N·m²/kg². So sánh lực điện và lực hấp dẫn giữa chúng.
~ gan(k*e_**2/5.3e-11**2, 8.2e-8) and gan(6.67e-11*me*1.67e-27/5.3e-11**2, 3.6e-47)
~ gan(k*e_**2/(6.67e-11*me*1.67e-27), 2.3e39, .02)
> Lực điện: $F_đ = \dfrac{9\cdot 10^9\cdot(1,6\cdot 10^{-19})^2}{(5,3\cdot 10^{-11})^2} \approx 8,2\cdot 10^{-8}$ N.<br>Lực hấp dẫn: $F_{hd} = \dfrac{6,67\cdot 10^{-11}\cdot 9,1\cdot 10^{-31}\cdot 1,67\cdot 10^{-27}}{(5,3\cdot 10^{-11})^2} \approx 3,6\cdot 10^{-47}$ N.<br>Lực điện lớn hơn khoảng $2,3\cdot 10^{39}$ lần, nên trong nguyên tử có thể bỏ qua lực hấp dẫn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Hai điện tích điểm q₁ và q₂ đẩy nhau. Kết luận nào đúng?
= q₁ và q₂ cùng dấu
- q₁ và q₂ trái dấu
- q₁ dương, q₂ âm
- q₁ âm, q₂ dương
> Cùng dấu thì đẩy nhau.
? Độ lớn lực tương tác giữa hai điện tích điểm trong chân không là
= $F = k\dfrac{|q_1q_2|}{r^2}$
- $F = k\dfrac{|q_1q_2|}{r}$
- $F = k|q_1q_2|r^2$
- $F = \dfrac{|q_1q_2|}{kr^2}$
> Định luật Coulomb.
? Trong hệ SI, đơn vị của điện tích là
= culông (C)
- vôn (V)
- ampe (A)
- niutơn (N)
> Điện tích đo bằng culông.
? Lực tương tác giữa hai điện tích điểm đứng yên có phương
= trùng với đường thẳng nối hai điện tích
- vuông góc với đường thẳng nối hai điện tích
- luôn nằm ngang
- luôn thẳng đứng
> Theo định luật Coulomb.
? Khi khoảng cách giữa hai điện tích điểm tăng gấp đôi thì lực tương tác
= giảm 4 lần
- tăng 4 lần
- giảm 2 lần
- tăng 2 lần
> F tỉ lệ nghịch với r².
? Khi độ lớn của cả hai điện tích đều tăng gấp đôi, khoảng cách không đổi thì lực tương tác
= tăng 4 lần
- tăng 2 lần
- không đổi
- giảm 4 lần
> F tỉ lệ với tích |q₁q₂|, tích tăng 2·2 = 4 lần.
? Một vật tích điện được xem là điện tích điểm khi
= kích thước của vật rất nhỏ so với khoảng cách tới điểm xét
- vật có khối lượng rất nhỏ
- vật mang điện tích rất nhỏ
- vật là một quả cầu kim loại
> Đây là định nghĩa điện tích điểm.
? Đặt hai điện tích điểm vào điện môi có hằng số điện môi ε, giữ nguyên khoảng cách, thì lực tương tác so với trong chân không
= giảm ε lần
- tăng ε lần
- giảm ε² lần
- không đổi
> $F = \dfrac{k|q_1q_2|}{\varepsilon r^2}$.
? Cách nào sau đây **không** làm thay đổi độ lớn lực tương tác giữa hai điện tích điểm trong không khí?
= Đổi dấu cả hai điện tích
- Tăng khoảng cách giữa chúng
- Nhúng cả hai vào dầu
- Tăng độ lớn một điện tích
> Tích |q₁q₂| không đổi khi chỉ đổi dấu.
? Điện tích của electron có giá trị
= −1,6·10⁻¹⁹ C
- +1,6·10⁻¹⁹ C
- −9,1·10⁻³¹ C
- −1,6·10¹⁹ C
> Electron mang điện tích nguyên tố âm.
? Cọ xát thanh thủy tinh vào lụa, thanh thủy tinh nhiễm điện dương vì
= một số electron đã chuyển từ thủy tinh sang lụa
- một số proton đã chuyển từ lụa sang thủy tinh
- thủy tinh nhận thêm electron từ lụa
- điện tích dương được sinh ra trên thủy tinh
> Khi cọ xát chỉ có electron di chuyển; thủy tinh mất electron nên dương.
? Hai điện tích 1 μC và 4 μC tương tác với nhau. Lực điện tích 1 μC tác dụng lên điện tích 4 μC là F₁, lực ngược lại là F₂. Ta có
= F₁ = F₂
- F₁ = 4F₂
- F₂ = 4F₁
- F₂ = 16F₁
> Hai lực trực đối theo định luật III Newton.
? Hai điện tích điểm 10⁻⁶ C và 10⁻⁶ C cách nhau 1 m trong không khí. Lực tương tác có độ lớn
= 9·10⁻³ N
- 9·10³ N
- 9·10⁻⁶ N
- 9·10⁹ N
~ gan(k*1e-12, 9e-3)
> $F = 9\cdot 10^9\cdot\dfrac{10^{-12}}{1} = 9\cdot 10^{-3}$ N.
? Chất nào sau đây là điện môi?
= Thủy tinh
- Đồng
- Nhôm
- Dung dịch muối ăn
> Thủy tinh cách điện.
? Đồ thị nào mô tả đúng sự phụ thuộc của lực Coulomb F vào khoảng cách r?
= Đường cong giảm dần, khi r tăng thì F tiến về 0
- Đường thẳng đi qua gốc tọa độ
- Đường thẳng song song với trục r
- Đường cong tăng dần theo r
> F tỉ lệ với 1/r².
?ds Hai quả cầu nhỏ A (+2 μC) và B (−2 μC) đặt trong không khí, cách nhau 20 cm.
+ Hai quả cầu hút nhau. > Trái dấu.
+ Lực tương tác có độ lớn 0,9 N. > 9·10⁹·4·10⁻¹² : 0,04 = 0,9 N.
- Lực A tác dụng lên B lớn hơn lực B tác dụng lên A. > Hai lực có độ lớn bằng nhau.
- Đưa B ra xa A 40 cm thì lực còn 0,45 N. > Khoảng cách tăng 2 lần, lực giảm 4 lần, còn 0,225 N.
~ gan(k*4e-12/.04, .9)
?ds Xét định luật Coulomb.
+ Chỉ áp dụng trực tiếp cho các điện tích điểm đứng yên. > Đúng điều kiện áp dụng.
- Lực tương tác tỉ lệ nghịch với khoảng cách. > Tỉ lệ nghịch với bình phương khoảng cách.
+ Trong chân không, lực tương tác là lớn nhất so với trong các điện môi. > Vì ε ≥ 1.
- Hằng số k có giá trị 9·10⁻⁹ N·m²/C². > k = 9·10⁹ N·m²/C².
?ds Về sự nhiễm điện của các vật.
+ Vật thừa electron thì nhiễm điện âm. > Electron mang điện âm.
- Vật nhiễm điện dương do nhận thêm proton. > Do mất bớt electron.
+ Hai vật cọ xát với nhau thì nhiễm điện trái dấu. > Một vật mất, một vật nhận electron.
+ Trong hệ cô lập về điện, tổng đại số điện tích không đổi. > Định luật bảo toàn điện tích.
?so Hai điện tích điểm đẩy nhau bằng lực 0,8 N. Khi khoảng cách tăng gấp đôi, lực đẩy là bao nhiêu? | 0.8/4 | N
> Lực giảm 4 lần: 0,8 : 4 = 0,2 N.
?so Lực tương tác giữa hai điện tích trong không khí là 6 N. Nhúng cả hai vào dầu có ε = 2, giữ nguyên khoảng cách. Lực tương tác là bao nhiêu? | 6/2 | N
> 6 : 2 = 3 N.
?so Hai điện tích 3 μC và 5 μC cách nhau 50 cm trong không khí. Lực tương tác bằng bao nhiêu niutơn? | k*15e-12/.25 | N
> $F = 9\cdot 10^9\cdot\dfrac{15\cdot 10^{-12}}{0,5^2} = 0,54$ N.
# vd | Bài tập vận dụng | Trung bình | 45
? Hai điện tích điểm q₁ = 4 nC và q₂ = −9 nC cách nhau 6 cm trong không khí. Lực tương tác là
= lực hút, 9·10⁻⁵ N
- lực đẩy, 9·10⁻⁵ N
- lực hút, 5,4·10⁻⁶ N
- lực đẩy, 5,4·10⁻⁶ N
~ gan(k*36e-18/.06**2, 9e-5)
> $F = 9\cdot 10^9\cdot\dfrac{36\cdot 10^{-18}}{0,06^2} = 9\cdot 10^{-5}$ N, trái dấu nên hút nhau.
? Hai điện tích điểm cách nhau 2 cm thì đẩy nhau một lực 1,6·10⁻⁴ N. Để lực đẩy là 10⁻⁵ N thì khoảng cách là
= 8 cm
- 4 cm
- 32 cm
- 16 cm
> Lực giảm 16 lần nên khoảng cách tăng 4 lần.
? Hai điện tích đặt trong không khí cách nhau 12 cm thì hút nhau lực F. Đặt trong dầu có ε = 4, để lực vẫn bằng F thì khoảng cách là
= 6 cm
- 3 cm
- 24 cm
- 48 cm
> $\varepsilon r'^2 = r^2$ nên $r' = \dfrac{12}{\sqrt 4} = 6$ cm.
? Hai quả cầu kim loại nhỏ giống nhau mang điện tích 5 μC và −1 μC. Cho chúng tiếp xúc rồi tách ra, mỗi quả cầu mang điện tích
= 2 μC
- 3 μC
- 4 μC
- −2 μC
> Bảo toàn điện tích: (5 − 1) : 2 = 2 μC.
? Một quả cầu mang điện tích −3,2·10⁻⁷ C. So với lúc trung hòa, quả cầu đã
= nhận thêm 2·10¹² electron
- mất đi 2·10¹² electron
- nhận thêm 5·10¹² electron
- mất đi 5·10¹² electron
~ gan(3.2e-7/e_, 2e12)
> n = 3,2·10⁻⁷ : 1,6·10⁻¹⁹ = 2·10¹² electron thừa.
? Ba điện tích điểm đặt trên một đường thẳng như hình. q₃ dương. Hợp lực lên q₃ hướng về{{dtich([(60,60,"+","q₁ = 2 μC"),(200,60,"+","q₃"),(340,60,"+","q₂ = 2 μC")],noi=[(60,60,200,60,"20 cm"),(200,60,340,60,"20 cm")],w=400)}}
= không có hướng nào, hợp lực bằng 0
- phía q₁
- phía q₂
- phương vuông góc với đoạn nối q₁q₂
> Hai lực đẩy bằng nhau và ngược chiều.
? Nếu tăng khoảng cách giữa hai điện tích thêm 50% so với ban đầu thì lực tương tác
= giảm 2,25 lần
- giảm 1,5 lần
- giảm 2 lần
- giảm 4 lần
> r' = 1,5r nên lực giảm 1,5² = 2,25 lần.
? Hai điện tích điểm bằng nhau đặt cách nhau 3 cm trong chân không đẩy nhau một lực 0,4 N. Độ lớn mỗi điện tích là
= 2·10⁻⁷ C
- 4·10⁻⁷ C
- 2·10⁻⁶ C
- 4·10⁻¹⁴ C
~ gan(sqrt(.4*.03**2/k), 2e-7)
> $q^2 = \dfrac{0,4\cdot 0,03^2}{9\cdot 10^9} = 4\cdot 10^{-14}$ nên |q| = 2·10⁻⁷ C.
? Hình sau vẽ lực tương tác giữa hai điện tích. Đó là hai điện tích{{dtich([(90,60,"+","q₁"),(260,60,"-","q₂")],[(104,60,154,60,"F₂₁"),(246,60,196,60,"F₁₂")])}}
= trái dấu, hai lực hướng vào nhau
- cùng dấu, hai lực hướng vào nhau
- cùng dấu, hai lực hướng ra xa nhau
- trái dấu, hai lực hướng ra xa nhau
> Một dương, một âm nên hút nhau.
? Điện tích q chịu hai lực điện vuông góc nhau có độ lớn 3 N và 4 N. Hợp lực có độ lớn
= 5 N
- 7 N
- 1 N
- 3,5 N
> $F = \sqrt{3^2 + 4^2} = 5$ N.
?ds Hai quả cầu kim loại nhỏ giống hệt nhau mang điện tích q₁ = 6 μC, q₂ = −2 μC, cách nhau 30 cm trong không khí.
+ Ban đầu chúng hút nhau. > Trái dấu.
+ Lực tương tác ban đầu là 1,2 N. > 9·10⁹·12·10⁻¹² : 0,09 = 1,2 N.
+ Cho tiếp xúc rồi đưa về vị trí cũ, chúng đẩy nhau. > Mỗi quả mang 2 μC, cùng dấu.
- Lực tương tác lúc sau bằng lúc đầu. > 9·10⁹·4·10⁻¹² : 0,09 = 0,4 N.
~ gan(k*12e-12/.09, 1.2) and gan(k*4e-12/.09, .4)
?ds Cho q₁ = q₂ = 4·10⁻⁸ C đặt tại A và B cách nhau 6 cm trong không khí. M là trung điểm AB.
+ Lực tương tác giữa q₁ và q₂ là 4·10⁻³ N. > 9·10⁹·16·10⁻¹⁶ : 36·10⁻⁴ = 4·10⁻³ N.
+ Điện tích q₃ đặt tại M chịu hợp lực bằng 0. > Hai lực cân bằng nhau.
- Nếu q₃ âm thì hợp lực lên q₃ tại M khác 0. > Hai lực hút bằng nhau, ngược chiều nên vẫn bằng 0.
- Nhúng cả hệ vào dầu (ε = 2) thì lực giữa q₁ và q₂ tăng gấp đôi. > Lực giảm còn một nửa.
~ gan(k*16e-16/36e-4, 4e-3)
?so Hai điện tích bằng nhau cách nhau 10 cm trong không khí đẩy nhau một lực 0,9 N. Độ lớn mỗi điện tích bằng bao nhiêu μC? | sqrt(.9*.01/k)*1e6 | μC
> $|q| = \sqrt{\dfrac{0,9\cdot 0,1^2}{9\cdot 10^9}} = 10^{-6}$ C = 1 μC.
?so Lực tương tác giữa hai điện tích điểm trong không khí là 2 N, trong một điện môi (cùng khoảng cách) là 0,8 N. Tính hằng số điện môi. | 2/.8 |
> ε = 2 : 0,8 = 2,5.
?so Một điện tích chịu hai lực điện 0,6 N và 0,8 N có phương vuông góc. Hợp lực bằng bao nhiêu? | hypot(.6,.8) | N
> $\sqrt{0,6^2 + 0,8^2} = 1$ N.
?tl Hai điện tích q₁ = 8·10⁻⁸ C, q₂ = −8·10⁻⁸ C đặt tại A, B cách nhau 6 cm trong không khí. Tính lực điện tổng hợp tác dụng lên q₃ = 8·10⁻⁸ C đặt tại C biết CA = 4 cm, CB = 2 cm.
~ gan(k*64e-16/16e-4, .036) and gan(k*64e-16/4e-4, .144)
> CA + CB = AB nên C nằm giữa A và B.<br>F₁ = 9·10⁹·64·10⁻¹⁶ : (16·10⁻⁴) = 0,036 N, đẩy q₃ về phía B.<br>F₂ = 9·10⁹·64·10⁻¹⁶ : (4·10⁻⁴) = 0,144 N, hút q₃ về phía B.<br>Hai lực cùng chiều: F = 0,18 N, hướng về phía B.
?tl Hai quả cầu nhỏ tích điện đặt cách nhau r trong không khí thì hút nhau lực F. Phải thay đổi khoảng cách thế nào để lực tương tác tăng gấp 9 lần? Nếu đồng thời nhúng vào dầu có ε = 2,25 thì khoảng cách cần là bao nhiêu?
~ gan(1/sqrt(9*2.25), 2/9)
> Trong không khí: lực tăng 9 lần thì r giảm 3 lần: r₁ = r/3.<br>Trong dầu: $\dfrac{1}{\varepsilon r_2^2} = \dfrac{9}{r^2}$ nên $r_2 = \dfrac{r}{3\sqrt{2,25}} = \dfrac{r}{4,5} \approx 0,22r$.
# nc | Bài tập nâng cao | Nâng cao | 40
? Hai điện tích q₁ = 1 μC tại A và q₂ = 4 μC tại B, AB = 30 cm. Đặt q₃ trên đoạn AB để nó cân bằng thì q₃ cách A
= 10 cm
- 20 cm
- 15 cm
- 6 cm
> $\dfrac{1}{x^2} = \dfrac{4}{(30-x)^2}$ nên 30 − x = 2x, x = 10 cm.
? Ba điện tích bằng nhau q đặt tại ba đỉnh tam giác đều cạnh a. Lực tổng hợp lên mỗi điện tích là
= $\dfrac{\sqrt 3kq^2}{a^2}$
- $\dfrac{2kq^2}{a^2}$
- $\dfrac{kq^2}{a^2}$
- $\dfrac{\sqrt 2kq^2}{a^2}$
> Hai lực bằng nhau hợp góc 60°: F = 2F₁cos30° = √3F₁.
? Tổng điện tích của hai quả cầu nhỏ cùng dấu là 5 μC. Đặt cách nhau 1 m trong không khí chúng đẩy nhau lực 0,054 N. Hai điện tích là
= 2 μC và 3 μC
- 1 μC và 4 μC
- 2,5 μC và 2,5 μC
- 0,5 μC và 4,5 μC
~ gan(k*6e-12, .054)
> Tích q₁q₂ = 0,054 : 9·10⁹ = 6·10⁻¹² C², tổng 5·10⁻⁶ C nên là 2 μC và 3 μC.
? Giữ tổng điện tích của hai quả cầu cùng dấu không đổi và khoảng cách không đổi. Lực đẩy lớn nhất khi
= hai điện tích bằng nhau
- một quả cầu mang toàn bộ điện tích
- điện tích quả này gấp đôi quả kia
- điện tích quả này gấp ba quả kia
> Tích hai số có tổng không đổi lớn nhất khi chúng bằng nhau.
?ds Hai quả cầu nhỏ giống nhau, khối lượng m, tích điện q như nhau, treo tại cùng một điểm bằng hai sợi dây dài bằng nhau. Khi cân bằng mỗi dây lệch góc α so với phương thẳng đứng.
+ Mỗi quả cầu chịu ba lực: trọng lực, lực căng dây, lực điện. > Đúng ba lực này.
+ tanα = F : (mg), với F là lực điện. > Từ điều kiện cân bằng.
- Nếu chỉ tăng khối lượng quả cầu thì góc α tăng. > m tăng thì tanα giảm.
- Nếu một quả cầu mất hết điện tích thì hai dây vẫn lệch góc α. > Lực điện mất đi, hệ không còn cân bằng ở góc α.
?so Tại hai điểm A, B cách nhau 8 cm đặt hai điện tích bằng nhau 2·10⁻⁸ C trong không khí. Điện tích q₃ = 10⁻⁸ C đặt trên trung trực của AB, cách AB 3 cm. Lực tổng hợp lên q₃ bằng bao nhiêu mN? (Làm tròn đến hàng phần trăm.) | 2*k*2e-16/25e-4*.6*1e3 | mN
> Khoảng cách từ q₃ tới A, B: $\sqrt{4^2+3^2} = 5$ cm. F₁ = F₂ = 9·10⁹·2·10⁻¹⁶ : (25·10⁻⁴) = 7,2·10⁻⁴ N.<br>F = 2F₁·(3/5) = 8,64·10⁻⁴ N ≈ 0,86 mN.
?so Hai quả cầu nhỏ cùng khối lượng 1 g, mang điện tích bằng nhau, treo cùng điểm bằng dây dài 50 cm. Khi cân bằng hai quả cách nhau 6 cm. Lấy g = 10 m/s². Lực điện giữa chúng bằng bao nhiêu mN? (Dây dài hơn nhiều so với khoảng cách, lấy tanα ≈ sinα.) | 1e-3*10*.03/.5*1e3 | mN
> sinα = 3 : 50 = 0,06. F = mg·tanα ≈ 10⁻³·10·0,06 = 6·10⁻⁴ N = 0,6 mN.
?tl Hai quả cầu kim loại nhỏ giống nhau, tích điện, đặt cách nhau 20 cm trong không khí thì hút nhau lực 1,2 N. Cho chúng tiếp xúc rồi tách ra khoảng cách cũ thì đẩy nhau lực 0,4 N. Hãy tìm tích và tổng điện tích ban đầu của hai quả cầu (lấy độ lớn).
~ gan(1.2*.04/k, 16/3*1e-12) and gan(2*sqrt(.4*.04/k), 2.67e-6)
> Ban đầu: |q₁q₂| = 1,2·0,2² : (9·10⁹) ≈ 5,33·10⁻¹² C², hai điện tích trái dấu nên q₁q₂ ≈ −5,33·10⁻¹² C².<br>Sau tiếp xúc mỗi quả mang $\dfrac{q_1+q_2}{2}$: $\left(\dfrac{q_1+q_2}{2}\right)^2 = \dfrac{0,4\cdot 0,2^2}{9\cdot 10^9} \approx 1,78\cdot 10^{-12}$ nên |q₁ + q₂| ≈ 2,67·10⁻⁶ C.<br>Giải ra: hai điện tích có độ lớn 4·10⁻⁶ C và 1,33·10⁻⁶ C, trái dấu.
~ gan(4e-6*4/3*1e-6, 16/3*1e-12) and gan(4-4/3, 2.67)
?tl Một hạt bụi khối lượng 10⁻⁸ kg mang điện tích q₁ = 10⁻¹¹ C nằm cân bằng trong không khí phía trên quả cầu nhỏ mang điện tích q₂, cách nhau 3 cm. Lấy g = 10 m/s². Tìm dấu và độ lớn của q₂.
~ gan(1e-7*9e-4/(k*1e-11), 1e-9)
> Lực điện phải hướng lên và cân bằng trọng lực nên hai điện tích đẩy nhau, q₂ > 0.<br>F = mg = 10⁻⁷ N. $q_2 = \dfrac{Fr^2}{kq_1} = \dfrac{10^{-7}\cdot 9\cdot 10^{-4}}{9\cdot 10^9\cdot 10^{-11}} = 10^{-9}$ C.
""")
