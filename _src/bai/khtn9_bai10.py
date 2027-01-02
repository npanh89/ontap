from k9 import bai
B = bai(10, "Kính lúp. Bài tập thấu kính", "🔎", """
🔎 | Kính lúp | Thấu kính hội tụ có tiêu cự ngắn
🔢 | Số bội giác | G = 25/f (f tính bằng cm)
🐜 | Cách dùng | Đặt vật trong khoảng tiêu cự
✏️ | Bài tập | Dựng ảnh, tính vị trí và độ cao ảnh
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Cấu tạo kính lúp
: a) Kính lúp là thấu kính [[hội tụ|phân kì]] có tiêu cự [[ngắn|dài]], dùng để quan sát vật [[nhỏ|ở rất xa|rất lớn]].
: b) Trên vành kính ghi 2x, 3x, 5x là [[số bội giác|tiêu cự|đường kính]] G.
: c) Công thức $G = \dfrac{25}{f}$ với f tính bằng [[cm|m|mm]].
@ Hoạt động 2. Tính tiêu cự từ số ghi
% 12,5 cm | 5 cm | 2,5 cm | 10 cm
* Kính lúp 2x :: 12,5 cm
* Kính lúp 5x :: 5 cm
* Kính lúp 10x :: 2,5 cm
* Kính lúp 2,5x :: 10 cm
! số bội giác càng lớn thì tiêu cự càng ngắn và ảnh quan sát được càng lớn.
@ Hoạt động 3. Cách quan sát
{{thau_kinh(80,45,30)}}
: a) Phải đặt vật [[trong khoảng tiêu cự|ngoài khoảng tiêu cự|đúng tại 2f]] của kính lúp.
: b) Khi đó qua kính ta thấy ảnh [[ảo|thật]], [[cùng chiều|ngược chiều]] và [[lớn hơn|nhỏ hơn]] vật.
: c) Để thấy ảnh, mắt đặt ở [[phía bên kia kính so với vật|cùng phía với vật]], dịch kính ra xa vật dần tới khi ảnh rõ nét.
@ Hoạt động 4. Khi nào dùng kính lúp?
% Dùng kính lúp | Không dùng kính lúp
* Thợ sửa đồng hồ xem bánh răng nhỏ :: Dùng kính lúp
* Quan sát vân tay, gân lá :: Dùng kính lúp
* Nhìn ngôi sao trên trời :: Không dùng kính lúp
* Quan sát vi khuẩn :: Không dùng kính lúp
@@ II. Bài tập thấu kính
@ Bài 1. Kính lúp 5x
Vật cao 2 mm đặt cách kính lúp 4 cm, tiêu cự kính 5 cm.
: a) Ảnh là ảnh [[ảo|thật]] vì d [[nhỏ hơn|lớn hơn]] f.
: b) Từ hai cặp tam giác đồng dạng: d' : 4 = (d' + 5) : 5, suy ra d' = [[20 cm|9 cm|2,2 cm]].
: c) Chiều cao ảnh: 2 · 20 : 4 = [[10 mm|5 mm|40 mm]].
@ Bài 2. Chọn thấu kính và ảnh
% Hội tụ, ảnh thật | Hội tụ, ảnh ảo | Phân kì, ảnh ảo
* Ảnh ngược chiều, hứng được trên màn :: Hội tụ, ảnh thật
* Ảnh cùng chiều, lớn hơn vật :: Hội tụ, ảnh ảo
* Ảnh cùng chiều, nhỏ hơn vật :: Phân kì, ảnh ảo
@w Bài 3. Dựng ảnh và tính
Vật AB cao 1 cm đặt cách thấu kính hội tụ f = 12 cm một khoảng 8 cm. Dựng ảnh, tính d' và h'.
> Vật trong khoảng tiêu cự nên ảnh ảo. $\dfrac{d'}{d} = \dfrac{d' + f}{f}$: $\dfrac{d'}{8} = \dfrac{d' + 12}{12}$, d' = 24 cm. h' = 1 · 24 : 8 = 3 cm.
@@ III. Vận dụng
@w Bài 4. An toàn
Vì sao không nên để quên kính lúp, chai nước trong suốt dưới nắng gần rơm rạ, giấy vụn?
> Chúng có tác dụng như thấu kính hội tụ, tập trung ánh sáng Mặt Trời vào một điểm làm nhiệt độ tại đó tăng cao, có thể gây cháy.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Kính lúp là
= thấu kính hội tụ có tiêu cự ngắn
- thấu kính phân kì có tiêu cự ngắn
- thấu kính hội tụ có tiêu cự rất dài
- gương cầu lõm
> Dùng để quan sát các vật nhỏ.
? Công thức tính số bội giác của kính lúp là
= $G = \dfrac{25}{f}$ (f tính bằng cm)
- $G = 25 f$
- $G = \dfrac{f}{25}$
- $G = 25 + f$
> 25 cm là khoảng nhìn rõ ngắn nhất thông thường.
? Kính lúp ghi 5x có tiêu cự
= 5 cm
- 25 cm
- 125 cm
- 0,2 cm
> 25 : 5 = 5.
? Kính lúp có tiêu cự 10 cm có số bội giác
= 2,5x
- 25x
- 10x
- 0,4x
> 25 : 10 = 2,5.
? Khi dùng kính lúp, cần đặt vật
= trong khoảng tiêu cự của kính
- ngoài khoảng tiêu cự của kính
- cách kính đúng 25 cm
- cách kính 2f
> Để thu được ảnh ảo lớn hơn vật.
? Ảnh quan sát qua kính lúp là
= ảnh ảo, cùng chiều, lớn hơn vật
- ảnh thật, ngược chiều, lớn hơn vật
- ảnh ảo, cùng chiều, nhỏ hơn vật
- ảnh thật, cùng chiều, lớn hơn vật
> Vật đặt trong khoảng tiêu cự của thấu kính hội tụ.
? Trong các kính lúp 2x, 3x, 5x, 10x, kính cho ảnh lớn nhất khi quan sát cùng một vật là
= 10x
- 2x
- 3x
- 5x
> Số bội giác lớn nhất.
? Người nào thường dùng kính lúp trong công việc?
= Thợ sửa đồng hồ
- Lái xe
- Thợ xây
- Phi công
> Các chi tiết trong đồng hồ rất nhỏ.
? Không thể dùng kính lúp để quan sát rõ
= virus
- kiến
- hạt muối
- vân tay
> Virus cần kính hiển vi điện tử.
? Kính lúp nào có tiêu cự dài nhất?
= 2x
- 3x
- 5x
- 8x
> f = 25 : G, G nhỏ nhất thì f lớn nhất.
? Muốn nhìn rõ con kiến bằng kính lúp, cách làm đúng là
= đặt kính gần con kiến rồi dịch kính ra xa dần đến khi thấy rõ
- đặt kính xa con kiến 1 m rồi giữ yên
- đặt con kiến giữa mắt và kính
- nhìn qua kính vào ảnh trên màn
> Bắt đầu từ trong khoảng tiêu cự.
? Nhìn qua một thấu kính vào dòng chữ thấy chữ to hơn, cùng chiều. Thấu kính đó là
= thấu kính hội tụ, chữ nằm trong khoảng tiêu cự
- thấu kính phân kì, chữ nằm trong khoảng tiêu cự
- thấu kính hội tụ, chữ nằm ngoài khoảng tiêu cự
- thấu kính phân kì, chữ nằm ngoài khoảng tiêu cự
> Chỉ thấu kính hội tụ cho ảnh ảo lớn hơn vật.
? Trong hình, ảnh A'B' có nét đứt vì{{thau_kinh(80,45,30)}}
= đó là ảnh ảo
- đó là ảnh thật
- đó là vật
- ảnh bị mờ
> Ảnh ảo là giao điểm của các đường kéo dài tia ló.
? Ảnh thật của một vật qua thấu kính hội tụ so với vật luôn
= ngược chiều
- cùng chiều
- lớn hơn
- nhỏ hơn
> Kích thước tùy vị trí vật.
? Kính lúp 8x có tiêu cự
= 3,125 cm
- 200 cm
- 8 cm
- 0,32 cm
> 25 : 8.
?ds Xét kính lúp.
+ Số bội giác càng lớn thì tiêu cự càng ngắn. > G = 25 : f.
- Ảnh tạo bởi kính lúp hứng được trên màn. > Khi dùng làm kính lúp, ảnh là ảo.
+ Kính lúp 3x có tiêu cự khoảng 8,3 cm. > 25 : 3.
- Kính lúp thường có số bội giác 400x. > Thường từ 1,5x đến 40x.
?ds Bạn Hà dùng kính lúp f = 6 cm quan sát vân tay.
+ Nên đặt ngón tay cách kính nhỏ hơn 6 cm. > Trong khoảng tiêu cự.
- Số bội giác của kính là 6x. > 25 : 6 ≈ 4,2x.
+ Bạn thấy ảnh cùng chiều với vân tay. > Ảnh ảo.
+ Nếu đặt ngón tay cách kính 20 cm, ảnh bị đảo ngược. > Ngoài tiêu cự cho ảnh thật.
?ds Xét bài toán thấu kính.
+ Ảnh cùng chiều, nhỏ hơn vật chỉ có ở thấu kính phân kì. > Với vật thật.
- Ảnh ngược chiều có thể là ảnh ảo. > Ảnh ngược chiều là ảnh thật.
+ Ảnh cùng chiều, lớn hơn vật chỉ có ở thấu kính hội tụ. > Vật trong khoảng tiêu cự.
- Thấu kính phân kì có thể cho ảnh lớn hơn vật. > Luôn nhỏ hơn.
?tl Nêu cấu tạo, công dụng và cách sử dụng kính lúp.
> Cấu tạo: thấu kính hội tụ tiêu cự ngắn, có khung, tay cầm. Công dụng: quan sát vật nhỏ. Cách dùng: đặt vật trong khoảng tiêu cự, mắt nhìn qua kính, điều chỉnh khoảng cách giữa kính và vật tới khi thấy ảnh ảo lớn, rõ nét.
?tl Một kính lúp ghi 4x. a) Tính tiêu cự. b) Phải đặt vật trong khoảng nào? c) So với kính 2x, kính nào cho ảnh to hơn?
> a) f = 25 : 4 = 6,25 cm.<br>b) Cách kính nhỏ hơn 6,25 cm.<br>c) Kính 4x cho ảnh to hơn khi quan sát cùng một vật.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Vật đặt cách kính lúp (f = 10 cm) một khoảng 8 cm. Ảnh cách kính
= 40 cm
- 4,4 cm
- 18 cm
- 80 cm
> 8 · 10 : (10 − 8) = 40.
? Vật đặt cách kính lúp (f = 10 cm) 8 cm. Ảnh cao gấp bao nhiêu lần vật?
= 5 lần
- 1,25 lần
- 4 lần
- 8 lần
> d' : d = 40 : 8.
? Ảnh của con tem qua kính lúp cao gấp 4 lần, con tem cách kính 6 cm. Tiêu cự của kính là
= 8 cm
- 6 cm
- 24 cm
- 4,8 cm
> d' = 24; f = 6 · 24 : 18 = 8.
? Kính lúp có f = 5 cm. Để ảnh cách kính 20 cm, vật phải cách kính
= 4 cm
- 5 cm
- 15 cm
- 2,5 cm
> d = d'·f : (d' + f) = 100 : 25.
? Thấu kính hội tụ cho ảnh thật cao bằng 1/2 vật, vật cách thấu kính 30 cm. Ảnh cách thấu kính
= 15 cm
- 60 cm
- 30 cm
- 10 cm
> d' = d/2.
? Thấu kính f = 20 cm, vật đặt cách 25 cm cho ảnh
= thật, cách 100 cm
- ảo, cách 100 cm
- thật, cách 11,1 cm
- ảo, cách 45 cm
> 25 · 20 : 5 = 100.
? Thấu kính phân kì cho ảnh cao bằng 1/4 vật, vật cách thấu kính 60 cm. Tiêu cự là
= 20 cm
- 15 cm
- 12 cm
- 45 cm
> d' = 15; f = 60 · 15 : 45 = 20.
? Máy chiếu phim tạo ảnh lớn trên màn, phim phải đặt cách vật kính (tiêu cự f) một khoảng
= lớn hơn f và nhỏ hơn 2f
- nhỏ hơn f
- lớn hơn 2f
- đúng bằng f
> Ảnh thật, lớn hơn vật.
? Mắt người hoạt động như thấu kính hội tụ tạo ảnh trên màng lưới. Ảnh đó là
= ảnh thật, ngược chiều, nhỏ hơn vật
- ảnh ảo, cùng chiều, nhỏ hơn vật
- ảnh thật, cùng chiều, lớn hơn vật
- ảnh ảo, ngược chiều
> Não xử lí để ta cảm nhận vật đúng chiều.
? Người cận thị đeo kính là thấu kính
= phân kì
- hội tụ
- kính lúp
- lăng kính
> Giúp chùm sáng từ vật ở xa hội tụ đúng trên màng lưới.
? Ông em đọc báo phải đeo kính lão. Đó là thấu kính
= hội tụ
- phân kì
- lăng kính
- tấm kính phẳng
> Giúp nhìn rõ vật ở gần.
? Ảnh của vật di chuyển thế nào khi dịch vật trong khoảng tiêu cự từ sát thấu kính hội tụ ra gần F?
= Ảnh ảo ra xa thấu kính và lớn dần
- Ảnh ảo lại gần thấu kính và nhỏ dần
- Ảnh chuyển thành ảnh thật nhỏ dần
- Ảnh không thay đổi
> d' = d·f : (f − d) tăng.
?ds Vật AB cao 3 cm đặt trước thấu kính hội tụ f = 15 cm.
+ Đặt cách 10 cm, ảnh ảo cao 9 cm. > d' = 150 : 5 = 30; 3 · 30 : 10.
+ Đặt cách 45 cm, ảnh thật cao 1,5 cm. > d' = 675 : 30 = 22,5; 3 · 22,5 : 45.
- Đặt cách 30 cm, ảnh thật cao 6 cm. > d = 2f nên ảnh cao 3 cm.
- Đặt cách 15 cm, ảnh cách 15 cm. > Không thu được ảnh, tia ló song song.
?ds Một kính lúp có G = 2,5x. Vật đặt cách kính 5 cm.
+ Tiêu cự là 10 cm. > 25 : 2,5.
+ Ảnh cách kính 10 cm. > 50 : 5.
+ Ảnh cao gấp đôi vật. > 10 : 5.
- Ảnh ở khác phía với vật. > Ảnh ảo cùng phía.
?so Kính lúp có tiêu cự 6,25 cm. Tính số bội giác. | 4 | x
> 25 : 6,25 = 4.
?so Quan sát con bọ dài 2 mm qua kính lúp thấy ảnh dài 9 mm, con bọ cách kính 4 cm. Ảnh cách kính bao nhiêu cm? | 18 | cm
> d' = d · h' : h = 4 · 4,5 = 18.
?so Vật cao 6 cm cách thấu kính hội tụ 24 cm, ảnh thật cao 3 cm. Tính tiêu cự. | 8 | cm
> d' = 12; f = 24 · 12 : 36 = 8.
?so Vật cách thấu kính phân kì 20 cm, f = 20 cm. Ảnh cách thấu kính bao nhiêu cm? | 10 | cm
> 400 : 40 = 10.
?tl Dùng kính lúp f = 10 cm quan sát vật nhỏ cao 0,5 cm. Muốn ảnh ảo cao 2,5 cm thì phải đặt vật cách kính bao nhiêu? Khi đó ảnh cách kính bao nhiêu?
> $\dfrac{d'}{d} = 5$ nên d' = 5d. $\dfrac{d'}{d} = \dfrac{d' + f}{f}$: 5 = (5d + 10) : 10 nên d = 8 cm, d' = 40 cm.
?tl Vật sáng AB cao 1 cm đặt vuông góc với trục chính, cách thấu kính hội tụ 20 cm thì thu được ảnh rõ nét trên màn cách thấu kính 80 cm. a) Tính chiều cao ảnh. b) Dùng tam giác đồng dạng tính tiêu cự. c) Kính này có dùng làm kính lúp được không? Vì sao?
> a) h' = 1 · 80 : 20 = 4 cm.<br>b) $\dfrac{A'B'}{AB} = \dfrac{d' - f}{f}$: 4 = (80 − f) : f nên f = 16 cm.<br>c) Được, vì là thấu kính hội tụ, nhưng số bội giác chỉ là 25 : 16 ≈ 1,6x nên phóng đại ít.
# nc | Bài tập vận dụng | Nâng cao | 40
? Vật cao 2 cm đặt cách thấu kính hội tụ 7,5 cm, f = 5 cm. Ảnh của vật là ảnh thật, cao
= 4 cm
- 2 cm
- 1 cm
- 6 cm
> d' : 7,5 = (d' − 5) : 5 nên d' = 15 cm; h' = 2 · 15 : 7,5 = 4.
? Dùng kính lúp quan sát vật cao 1 mm thấy ảnh cao 5 mm, vật cách kính 4 cm. Ảnh cách kính
= 20 cm
- 5 cm
- 9 cm
- 0,8 cm
> d' : d = h' : h = 5 nên d' = 20.
? Có hai kính lúp: kính 1 có f = 5 cm, kính 2 có f = 10 cm. Nhận xét đúng là
= số bội giác của kính 1 gấp đôi kính 2
- số bội giác của kính 2 gấp đôi kính 1
- hai kính có số bội giác bằng nhau
- kính 1 có số bội giác gấp 5 lần kính 2
> 25 : 5 = 5x; 25 : 10 = 2,5x.
? Một người nhìn qua cốc nước hình trụ đặt trước mũi tên vẽ trên giấy ở xa cốc, thấy mũi tên đảo chiều vì
= cốc nước đóng vai trò thấu kính hội tụ cho ảnh thật ngược chiều
- cốc nước phản xạ toàn phần như gương phẳng
- nước hấp thụ ánh sáng từ một nửa mũi tên
- mắt người luôn nhìn ngược các vật sau cốc nước
> Mũi tên nằm ngoài tiêu cự của "thấu kính" nước.
?ds Vật AB cao 2 cm đặt vuông góc với trục chính của thấu kính hội tụ có f = 10 cm. Lần 1 vật cách thấu kính 20 cm, lần 2 vật cách thấu kính 5 cm.
+ Lần 1, ảnh cao 2 cm. > d = 2f nên ảnh bằng vật.
+ Lần 2, ảnh là ảnh ảo. > Vật nằm trong khoảng tiêu cự.
- Lần 2, ảnh cách thấu kính 5 cm. > d' : 5 = (d' + 10) : 10 nên d' = 10 cm.
+ Lần 2, ảnh cao 4 cm. > 2 · 10 : 5.
?so Máy ảnh có vật kính f = 5 cm chụp người cao 1,6 m đứng cách 4,05 m. Ảnh trên cảm biến cao bao nhiêu cm? | 2 | cm
> d' = 405 · 5 : 400 = 5,0625; h' = 160 · 5,0625 : 405 = 2.
?tl Một kính thiên văn đơn giản gồm vật kính hội tụ tiêu cự dài và thị kính là kính lúp. Giải thích vai trò của mỗi kính khi quan sát Mặt Trăng.
> Mặt Trăng ở rất xa nên vật kính tạo ảnh thật, ngược chiều tại tiêu điểm của nó. Ảnh này nằm trong (hoặc ngay tại) tiêu điểm của thị kính, thị kính đóng vai trò kính lúp cho ta nhìn ảnh ảo lớn hơn. Ảnh cuối ngược chiều với vật. Tuyệt đối không nhìn Mặt Trời qua kính.
?tl Vật AB cao 2 cm đặt trước thấu kính hội tụ f = 10 cm, cách thấu kính 15 cm. Sau đó thay bằng thấu kính phân kì cùng độ lớn tiêu cự ở đúng vị trí đó. So sánh hai ảnh về tính chất, vị trí, độ cao.
> Hội tụ: d' = 150 : 5 = 30 cm, ảnh thật, ngược chiều, cao 4 cm, khác phía vật.<br>Phân kì: d' = 150 : 25 = 6 cm, ảnh ảo, cùng chiều, cao 2 · 6 : 15 = 0,8 cm, cùng phía vật.
""")
