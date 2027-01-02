from k9 import bai
B = bai(8, "Thấu kính", "🔍", """
🔍 | Hai loại thấu kính | Hội tụ và phân kì
📍 | Các yếu tố | Quang tâm, trục chính, tiêu điểm, tiêu cự
✏️ | Dựng ảnh | Hai tia sáng đặc biệt
🖼️ | Đặc điểm ảnh | Thật hay ảo, lớn hay nhỏ, cùng hay ngược chiều
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Nhận biết thấu kính
Tiết diện của hai thấu kính thủy tinh đặt trong không khí.{{tk_loai("hl")}}
: a) Hình 1 là thấu kính rìa [[mỏng|dày]], gọi là thấu kính [[hội tụ|phân kì]].
: b) Hình 2 là thấu kính rìa [[dày|mỏng]], gọi là thấu kính [[phân kì|hội tụ]].
: c) Chùm sáng song song với trục chính qua thấu kính hội tụ thì [[hội tụ tại một điểm|loe rộng ra|vẫn song song]], qua thấu kính phân kì thì [[loe rộng ra|hội tụ tại một điểm|vẫn song song]].
@ Hoạt động 2. Các yếu tố của thấu kính
% Quang tâm | Trục chính | Tiêu điểm | Tiêu cự
* Điểm O, mọi tia sáng tới đó đều truyền thẳng :: Quang tâm
* Đường thẳng qua O và vuông góc với mặt thấu kính :: Trục chính
* Điểm hội tụ của chùm tia ló khi chùm tia tới song song trục chính :: Tiêu điểm
* Khoảng cách OF = OF' = f :: Tiêu cự
! mỗi thấu kính có hai tiêu điểm F và F' đối xứng nhau qua O.
@ Hoạt động 3. Đường truyền của các tia sáng đặc biệt
% Đi qua tiêu điểm F' | Truyền thẳng | Có đường kéo dài đi qua tiêu điểm
* Qua thấu kính hội tụ, tia tới song song trục chính cho tia ló :: Đi qua tiêu điểm F'
* Tia tới quang tâm của mọi thấu kính cho tia ló :: Truyền thẳng
* Qua thấu kính phân kì, tia tới song song trục chính cho tia ló :: Có đường kéo dài đi qua tiêu điểm
@ Hoạt động 4. Ảnh của vật qua thấu kính hội tụ
Vật AB đặt ngoài khoảng tiêu cự.{{thau_kinh(60,140)}}
: a) A'B' là ảnh [[thật|ảo]], [[ngược chiều|cùng chiều]] với vật. Ảnh [[hứng được|không hứng được]] trên màn.
Khi vật đặt trong khoảng tiêu cự:{{thau_kinh(80,45,30)}}
: b) Ảnh A'B' là ảnh [[ảo|thật]], [[cùng chiều|ngược chiều]] và [[lớn hơn|nhỏ hơn|bằng]] vật.
@ Hoạt động 5. Ảnh của vật qua thấu kính phân kì
{{thau_kinh(70,140,40,"pk")}}
: a) Ảnh A'B' là ảnh [[ảo|thật]], [[cùng chiều|ngược chiều]], [[nhỏ hơn|lớn hơn]] vật.
: b) Ảnh luôn nằm [[trong|ngoài]] khoảng tiêu cự.
@@ II. Luyện tập
@ Bài 1. Đặc điểm của ảnh qua thấu kính hội tụ tiêu cự f
% Thật, ngược chiều, nhỏ hơn vật | Thật, ngược chiều, bằng vật | Thật, ngược chiều, lớn hơn vật | Ảo, cùng chiều, lớn hơn vật
* Vật cách thấu kính d > 2f :: Thật, ngược chiều, nhỏ hơn vật
* d = 2f :: Thật, ngược chiều, bằng vật
* f < d < 2f :: Thật, ngược chiều, lớn hơn vật
* d < f :: Ảo, cùng chiều, lớn hơn vật
@w Bài 2. Tính vị trí ảnh
Vật AB cao 2 cm đặt cách thấu kính hội tụ 30 cm, tiêu cự 10 cm. Dùng tam giác đồng dạng để tính khoảng cách từ ảnh đến thấu kính và chiều cao ảnh.
> Tam giác OAB đồng dạng với OA'B': $\dfrac{A'B'}{AB} = \dfrac{OA'}{OA}$. Tam giác F'OI đồng dạng với F'A'B' (OI = AB): $\dfrac{A'B'}{AB} = \dfrac{OA' - f}{f}$.<br>$\dfrac{d'}{30} = \dfrac{d' - 10}{10}$ nên d' = 15 cm; A'B' = 2 · 15 : 30 = 1 cm.<br>Làm tương tự với chữ, ta rút ra cách tính nhanh để kiểm tra kết quả: ảnh thật d' = d·f : (d − f); ảnh ảo của thấu kính hội tụ d' = d·f : (f − d); thấu kính phân kì d' = d·f : (d + f). Khi viết bài tự luận cần trình bày hai cặp tam giác đồng dạng.
@@ III. Vận dụng
@w Bài 3. Phân biệt thấu kính
Nêu hai cách đơn giản để biết một thấu kính là hội tụ hay phân kì.
> Cách 1: so độ dày rìa và phần giữa: rìa mỏng là hội tụ, rìa dày là phân kì.<br>Cách 2: đặt gần dòng chữ: chữ to hơn là hội tụ, chữ nhỏ hơn là phân kì.<br>Cách 3: hứng ánh sáng Mặt Trời lên giấy: hội tụ cho điểm sáng chói (chú ý tránh cháy), phân kì thì không.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Thấu kính hội tụ bằng thủy tinh (trong không khí) có
= phần rìa mỏng hơn phần giữa
- phần rìa dày hơn phần giữa
- rìa và giữa dày bằng nhau
- hai mặt đều phẳng
> Thấu kính phân kì có rìa dày hơn.
? Chùm tia tới song song với trục chính của thấu kính hội tụ cho chùm tia ló
= hội tụ tại tiêu điểm
- loe rộng ra
- song song với trục chính
- truyền ngược trở lại
> Tiêu điểm F' nằm sau thấu kính.
? Tia sáng đi qua quang tâm của thấu kính
= truyền thẳng
- đi qua tiêu điểm
- song song với trục chính
- bị phản xạ lại
> Đúng với cả hai loại thấu kính.
? Tia tới song song với trục chính của thấu kính hội tụ cho tia ló
= đi qua tiêu điểm
- truyền thẳng
- song song với trục chính
- đi qua quang tâm
> Tiêu điểm F' ở phía sau thấu kính.
? Tia tới đi qua tiêu điểm F của thấu kính hội tụ cho tia ló
= song song với trục chính
- đi qua quang tâm
- đi qua tiêu điểm F'
- truyền thẳng
> Do tính thuận nghịch của đường truyền ánh sáng.
? Tiêu cự của thấu kính là khoảng cách từ
= quang tâm đến tiêu điểm
- vật đến ảnh
- vật đến thấu kính
- hai tiêu điểm với nhau
> f = OF = OF'.
? Ảnh của vật thật qua thấu kính phân kì luôn là ảnh
= ảo, cùng chiều, nhỏ hơn vật
- thật, ngược chiều, nhỏ hơn vật
- ảo, cùng chiều, lớn hơn vật
- thật, cùng chiều, bằng vật
> Ảnh nằm trong khoảng tiêu cự.
? Vật đặt trong khoảng tiêu cự của thấu kính hội tụ cho ảnh
= ảo, cùng chiều, lớn hơn vật
- thật, ngược chiều, lớn hơn vật
- ảo, cùng chiều, nhỏ hơn vật
- thật, cùng chiều, lớn hơn vật
> Đây là cách dùng của kính lúp.
? Ảnh nào hứng được trên màn?
= Ảnh thật
- Ảnh ảo
- Cả ảnh thật và ảnh ảo
- Không có ảnh nào
> Ảnh thật là nơi các tia ló gặp nhau.
? Nhận biết ảnh trong hình sau.{{thau_kinh(60,140)}}
= Ảnh thật, ngược chiều, nhỏ hơn vật
- Ảnh ảo, cùng chiều, lớn hơn vật
- Ảnh thật, cùng chiều, lớn hơn vật
- Ảnh ảo, ngược chiều, nhỏ hơn vật
> Các tia ló cắt nhau phía sau thấu kính; vật ở xa hơn 2f.
? Đặt thấu kính sát trang sách, thấy chữ nhỏ hơn bình thường. Thấu kính đó là
= thấu kính phân kì
- thấu kính hội tụ
- tấm kính phẳng
- gương phẳng
> Ảnh ảo nhỏ hơn vật.
? Trong sơ đồ tạo ảnh, kí hiệu một đoạn thẳng có hai mũi tên ở hai đầu hướng ra ngoài chỉ
= thấu kính hội tụ
- thấu kính phân kì
- gương phẳng
- lăng kính
> Mũi tên hướng vào trong là thấu kính phân kì.
? Để dựng ảnh của điểm B ngoài trục chính, cần vẽ ít nhất
= 2 tia sáng đặc biệt
- 1 tia sáng đặc biệt
- 4 tia sáng đặc biệt
- 6 tia sáng đặc biệt
> Giao điểm của hai tia ló (hoặc đường kéo dài) là B'.
? Vật đặt cách thấu kính hội tụ một khoảng bằng 2f cho ảnh
= thật, ngược chiều, bằng vật
- ảo, cùng chiều, bằng vật
- thật, ngược chiều, lớn gấp đôi
- không có ảnh
> Ảnh cũng cách thấu kính 2f.
? Thấu kính hội tụ có f = 12 cm. Khoảng cách FF' là
= 24 cm
- 12 cm
- 6 cm
- 48 cm
> Hai tiêu điểm đối xứng qua O.
?ds Xét thấu kính hội tụ.
+ Có thể cho ảnh thật hoặc ảnh ảo. > Tùy vị trí vật.
+ Ảnh thật luôn ngược chiều với vật. > Với vật thật.
- Ảnh luôn lớn hơn vật. > Có thể nhỏ hơn hoặc bằng.
- Tiêu điểm là điểm trùng với quang tâm. > Cách quang tâm một khoảng f.
?ds Xét thấu kính phân kì.
+ Chùm tia song song qua thấu kính bị loe rộng. > Đặc điểm của thấu kính phân kì.
- Có thể cho ảnh hứng được trên màn. > Luôn cho ảnh ảo với vật thật.
+ Ảnh gần thấu kính hơn vật. > Nằm trong khoảng tiêu cự, d' nhỏ hơn d.
+ Kính cận là thấu kính phân kì. > Giúp mắt cận nhìn rõ vật ở xa.
?ds Vật đặt trước thấu kính hội tụ f = 20 cm.
+ Đặt vật cách 50 cm thì được ảnh thật nhỏ hơn vật. > 50 lớn hơn 2f = 40.
+ Đặt vật cách 30 cm thì được ảnh thật lớn hơn vật. > Nằm giữa f và 2f.
- Đặt vật cách 10 cm thì được ảnh thật. > Được ảnh ảo.
- Đặt vật cách 20 cm thì ảnh bằng vật. > d = f, ảnh ở rất xa (không thu được ảnh).
?tl Nêu cách dựng ảnh của vật AB vuông góc với trục chính, A nằm trên trục chính, qua thấu kính hội tụ.
> Từ B vẽ tia song song trục chính, tia ló đi qua F'; từ B vẽ tia qua quang tâm O, truyền thẳng. Giao điểm của hai tia ló (hoặc giao điểm của đường kéo dài nếu chúng không cắt nhau) là B'. Hạ B'A' vuông góc với trục chính, được ảnh A'B' (nét liền nếu thật, nét đứt nếu ảo).
?tl So sánh ảnh ảo của vật tạo bởi thấu kính hội tụ và thấu kính phân kì.
> Giống: cùng chiều với vật, không hứng được trên màn, cùng phía với vật.<br>Khác: thấu kính hội tụ cho ảnh ảo lớn hơn vật, xa thấu kính hơn vật; thấu kính phân kì cho ảnh ảo nhỏ hơn vật, gần thấu kính hơn vật, trong khoảng tiêu cự.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Vật cách thấu kính hội tụ 20 cm, f = 10 cm. Ảnh cách thấu kính
= 20 cm
- 10 cm
- 40 cm
- 6,7 cm
> d = 2f nên d' = 2f = 20 cm.
? Vật cách thấu kính hội tụ 15 cm, f = 10 cm. Ảnh thật cách thấu kính
= 30 cm
- 6 cm
- 25 cm
- 5 cm
> d' = d·f : (d − f) = 150 : 5 = 30.
? Vật cao 3 cm cách thấu kính hội tụ 15 cm, ảnh thật cách thấu kính 30 cm. Chiều cao ảnh là
= 6 cm
- 1,5 cm
- 3 cm
- 9 cm
> h' = h · d' : d = 3 · 30 : 15.
? Vật cách thấu kính hội tụ 5 cm, f = 10 cm. Ảnh ảo cách thấu kính
= 10 cm
- 3,3 cm
- 5 cm
- 15 cm
> d' = 5 · 10 : (10 − 5) = 10.
? Vật cách thấu kính phân kì 30 cm, tiêu cự 15 cm. Ảnh ảo cách thấu kính
= 10 cm
- 30 cm
- 15 cm
- 45 cm
> d' = d·f : (d + f) = 450 : 45 = 10.
? Chiếu chùm sáng Mặt Trời song song trục chính qua thấu kính, điểm sáng nhất cách thấu kính 25 cm. Tiêu cự là
= 25 cm
- 12,5 cm
- 50 cm
- không xác định được
> Chùm song song hội tụ tại tiêu điểm.
? Di chuyển vật từ xa lại gần thấu kính hội tụ (vẫn ngoài tiêu cự) thì ảnh thật
= ra xa thấu kính và lớn dần
- lại gần thấu kính và nhỏ dần
- đứng yên
- biến thành ảnh ảo ngay
> Khi d giảm về f, d' tăng rất lớn.
? Ảnh ảo qua thấu kính hội tụ cao gấp 3 lần vật, vật cách thấu kính 8 cm. Ảnh cách thấu kính
= 24 cm
- 2,7 cm
- 11 cm
- 16 cm
> d' = 3d.
? Ảnh ảo qua thấu kính hội tụ cao gấp 3 lần vật, vật cách thấu kính 8 cm. Tiêu cự là
= 12 cm
- 6 cm
- 24 cm
- 8 cm
> d' = 24; f = d·d' : (d' − d) = 192 : 16 = 12.
? Nhận biết loại thấu kính và ảnh trong hình.{{thau_kinh(70,140,40,"pk")}}
= Thấu kính phân kì, ảnh ảo nhỏ hơn vật
- Thấu kính hội tụ, ảnh ảo nhỏ hơn vật
- Thấu kính phân kì, ảnh thật nhỏ hơn vật
- Thấu kính hội tụ, ảnh thật lớn hơn vật
> Ảnh cùng phía với vật, nét đứt.
? Máy ảnh chụp người ở xa. Vật kính máy ảnh là thấu kính hội tụ, ảnh trên cảm biến là
= ảnh thật, ngược chiều, nhỏ hơn vật
- ảnh ảo, cùng chiều, nhỏ hơn vật
- ảnh thật, cùng chiều, lớn hơn vật
- ảnh ảo, ngược chiều, lớn hơn vật
> Vật ở rất xa so với 2f.
? Che một nửa thấu kính hội tụ bằng bìa đen, ảnh thật trên màn
= vẫn đủ hình, nhưng tối hơn
- mất một nửa
- lớn gấp đôi
- biến mất
> Mỗi phần của thấu kính đều cho ảnh đầy đủ, lượng ánh sáng giảm.
?ds Vật AB cao 4 cm đặt vuông góc trục chính, cách thấu kính hội tụ (f = 12 cm) một khoảng 36 cm.
+ Ảnh cách thấu kính 18 cm. > 36 · 12 : 24 = 18.
+ Ảnh cao 2 cm. > 4 · 18 : 36.
- Ảnh cùng chiều với vật. > Ảnh thật, ngược chiều.
+ Khoảng cách từ vật đến ảnh là 54 cm. > 36 + 18.
?ds Dùng kính mắt phân kì f = 50 cm, nhìn vật ở cách kính 200 cm.
+ Ảnh cách kính 40 cm. > 200 · 50 : 250.
- Ảnh là ảnh thật. > Ảnh ảo.
+ Ảnh cao bằng 1/5 vật. > 40 : 200.
+ Nếu vật ra rất xa thì ảnh tiến đến cách kính 50 cm. > Tiến đến tiêu điểm.
?so Vật cách thấu kính hội tụ 60 cm, f = 20 cm. Ảnh cách thấu kính bao nhiêu cm? | 30 | cm
> 60 · 20 : 40 = 30.
?so Vật cao 6 cm, cách thấu kính phân kì 24 cm, f = 12 cm. Ảnh cao bao nhiêu cm? | 2 | cm
> Dùng tam giác đồng dạng được d' = 8 cm; h' = 6 · 8 : 24 = 2.
?so Vật và ảnh thật bằng nhau, cách nhau 80 cm. Tính tiêu cự của thấu kính. | 20 | cm
> d = d' = 2f nên 4f = 80, f = 20.
?so Vật cách thấu kính hội tụ 12 cm cho ảnh thật cao gấp đôi vật. Tính tiêu cự. | 8 | cm
> d' = 24; f = 12 · 24 : 36 = 8.
?tl Vật AB cao 2 cm đặt cách thấu kính hội tụ f = 15 cm một khoảng 10 cm. Dựng ảnh và tính vị trí, chiều cao ảnh.
> Dựng hai tia từ B: tia song song trục chính và tia qua O. Hai tia ló không cắt nhau, kéo dài ngược lại cắt nhau tại B', ảnh ảo.<br>$\dfrac{d'}{d} = \dfrac{d' + f}{f}$ nên $\dfrac{d'}{10} = \dfrac{d' + 15}{15}$, d' = 30 cm; h' = 2 · 30 : 10 = 6 cm.
?tl Vật AB cao 6 cm cách thấu kính phân kì f = 20 cm một khoảng 30 cm. Tính vị trí và chiều cao ảnh bằng tam giác đồng dạng.
> Tam giác OA'B' đồng dạng OAB: $\dfrac{A'B'}{AB} = \dfrac{d'}{30}$. Tam giác FA'B' đồng dạng FOI: $\dfrac{A'B'}{AB} = \dfrac{20 - d'}{20}$.<br>$\dfrac{d'}{30} = \dfrac{20 - d'}{20}$ nên d' = 12 cm; A'B' = 6 · 12 : 30 = 2,4 cm.
# nc | Bài tập vận dụng | Nâng cao | 40
? Một vật đặt cách thấu kính hội tụ (f = 20 cm) 30 cm. Vẽ ảnh theo tỉ lệ 1 ô ứng với 10 cm thì ảnh nằm cách thấu kính
= 6 ô
- 3 ô
- 2 ô
- 12 ô
> d' = 30 · 20 : 10 = 60 cm, ứng với 6 ô.
? Một vật đặt trước thấu kính hội tụ, ảnh hứng được trên màn và cao bằng vật. Khoảng cách từ vật đến màn bằng
= 4f
- 2f
- f
- 3f
> Ảnh thật bằng vật khi d = d' = 2f.
? Ảnh của ngọn nến qua một thấu kính cùng chiều và nhỏ hơn ngọn nến. Khi đưa ngọn nến ra xa thấu kính thì ảnh
= vẫn là ảnh ảo, nhỏ hơn vật
- chuyển thành ảnh thật, hứng được trên màn
- trở thành ảnh ảo lớn hơn vật
- đổi chiều so với vật
> Ảnh cùng chiều, nhỏ hơn vật nên đó là thấu kính phân kì, luôn cho ảnh ảo nhỏ hơn vật.
? Tia sáng nào sau đây vẽ <b>sai</b> khi qua thấu kính hội tụ?
= Tia tới qua quang tâm O cho tia ló đi qua tiêu điểm F'
- Tia tới song song với trục chính cho tia ló đi qua F'
- Tia tới đi qua F cho tia ló song song với trục chính
- Tia tới qua quang tâm O cho tia ló truyền thẳng
> Tia tới quang tâm truyền thẳng, không đổi hướng.
?ds Vật sáng AB và ảnh A'B' của nó qua một thấu kính, ảnh cùng chiều và cao bằng 1/3 vật, cách vật 20 cm.
+ Thấu kính là phân kì. > Ảnh cùng chiều, nhỏ hơn vật.
+ Vật cách thấu kính 30 cm. > d' = d/3, d − d' = 20 nên d = 30.
+ Ảnh cách thấu kính 10 cm. > 30 : 3.
- Tiêu cự là 10 cm. > f = d·d' : (d − d') = 300 : 20 = 15 cm.
?so Vật cao 2 cm đặt cách thấu kính hội tụ (f = 10 cm) 15 cm, vuông góc với trục chính. Ảnh thật cao bao nhiêu cm? | 4 | cm
> d' = 15 · 10 : 5 = 30 cm; h' = 2 · 30 : 15 = 4.
?tl Vật AB cao 1 cm đặt vuông góc với trục chính của thấu kính hội tụ có f = 2 cm. Nêu cách vẽ ảnh theo đúng tỉ lệ trên giấy kẻ ô và cho biết đặc điểm của ảnh khi vật cách thấu kính a) 6 cm; b) 3 cm; c) 1 cm.
> Chọn 1 ô ứng với 1 cm. Vẽ thấu kính, trục chính, F và F' cách O 2 ô. Từ B vẽ tia song song trục chính (tia ló qua F') và tia qua O (truyền thẳng), giao điểm là B'.<br>a) Ảnh thật, ngược chiều, cách thấu kính 3 cm, cao 0,5 cm.<br>b) Ảnh thật, ngược chiều, cách thấu kính 6 cm, cao 2 cm.<br>c) Hai tia ló không cắt nhau, kéo dài ngược lại: ảnh ảo, cùng chiều, cách thấu kính 2 cm, cao 2 cm.
?tl Cho trục chính, vật AB và ảnh A'B' ngược chiều, nhỏ hơn vật. Trình bày cách xác định quang tâm, tiêu điểm của thấu kính bằng phép vẽ.
> Ảnh ngược chiều nên là ảnh thật, thấu kính hội tụ. Nối B với B' cắt trục chính tại O. Qua O dựng thấu kính vuông góc trục chính. Từ B vẽ tia song song trục chính tới thấu kính tại I, nối I với B' cắt trục chính tại F'. Lấy F đối xứng với F' qua O.
""")
