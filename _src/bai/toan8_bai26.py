from t8 import doc
KEY, PHIEU, BAI_TAP = doc(26, r"""
== I. Hình thành kiến thức
# c bt Hoạt động 1. Biểu diễn đại lượng qua ẩn
Chọn biểu thức thích hợp.
| a) Xe đi với tốc độ $x$ km/h trong 3 giờ thì được quãng đường [[3x|x/3|x + 3]] km.
| b) Xe đi quãng đường $x$ km với tốc độ 40 km/h thì hết [[x/40|40x|40/x]] giờ.
| c) Lớp 8A có 40 học sinh, trong đó $x$ học sinh nữ. Số học sinh nam là [[40 − x|x − 40|40 + x]].
| d) Năm nay con $x$ tuổi, mẹ hơn con 26 tuổi. Sau 5 năm nữa, tuổi mẹ là [[x + 31|x + 26|x + 21]].
| e) Giá một món hàng là $x$ nghìn đồng, giảm 10% thì còn [[0,9x|0,1x|x − 10]] nghìn đồng.
# c bc Hoạt động 2. Các bước giải bài toán bằng cách lập phương trình
Sắp xếp đúng việc cần làm ở mỗi bước.
- Bước 1. Lập phương trình, việc đầu tiên :: [[Chọn ẩn, đặt điều kiện cho ẩn|Giải phương trình|Trả lời]]
- Bước 1, việc thứ hai :: [[Biểu diễn các đại lượng chưa biết qua ẩn|Kiểm tra nghiệm|Trả lời]]
- Bước 1, việc thứ ba :: [[Lập phương trình biểu thị mối quan hệ|Chọn ẩn|Trả lời]]
- Bước 2 :: [[Giải phương trình|Chọn ẩn|Đặt điều kiện cho ẩn]]
- Bước 3 :: [[Đối chiếu điều kiện rồi trả lời|Lập phương trình|Chọn ẩn]]
! Lưu ý: nghiệm của phương trình chưa chắc là đáp số của bài toán, em phải so với điều kiện của ẩn.
# c gc Hoạt động 3. Bài toán gà và chó
“Vừa gà vừa chó, bó lại cho tròn, ba mươi sáu con, một trăm chân chẵn.” Hỏi có bao nhiêu gà, bao nhiêu chó?
| a) Gọi số gà là $x$ (con), $x$ là số nguyên dương nhỏ hơn 36. Số chó là [[36 − x|x − 36|100 − x]].
| b) Số chân gà là [[2x|4x|x + 2]], số chân chó là [[4(36 − x)|2(36 − x)|36 − 4x]].
| c) Phương trình: $2x+4(36-x)=$ [[100|36|136]].
| d) Giải ra $x=$ [[22|14|18]]. Vậy có 22 con gà và [[14|22|36]] con chó.
# c cd Hoạt động 4. Bài toán chuyển động
Một người đi xe đạp từ A đến B với tốc độ 15 km/h, lúc về đi với tốc độ 12 km/h nên thời gian về nhiều hơn thời gian đi 30 phút. Tính quãng đường AB.
| a) Gọi quãng đường AB là $x$ km ($x>0$). Thời gian đi là [[x/15|15x|x/12]] giờ, thời gian về là [[x/12|12x|x/15]] giờ.
| b) 30 phút bằng [[1/2|1/3|30]] giờ. Phương trình là [[x/12 − x/15 = 1/2|x/15 − x/12 = 1/2|x/12 + x/15 = 1/2]].
| c) Nhân hai vế với 60: $5x-4x=30$. Vậy quãng đường AB dài [[30|60|15]] km.
! Nhớ đổi phút ra giờ cho cùng đơn vị với tốc độ km/h.
== II. Luyện tập
# c b1 Bài 1. Chọn phương trình đúng
Gọi ẩn như trong ngoặc rồi chọn phương trình.
- a) Hai số có tổng 60, số lớn gấp 3 số bé ($x$ là số bé) :: [[x + 3x = 60|3x − x = 60|x + 3 = 60]]
- b) Hai số có hiệu 14, tổng 80 ($x$ là số bé) :: [[x + x + 14 = 80|x + 14 = 80|x + x − 14 = 80]]
- c) Mua $x$ vở giá 8 nghìn và 2 bút giá 5 nghìn hết 58 nghìn đồng :: [[8x + 10 = 58|8x + 5 = 58|10x + 5 = 58]]
# v b2 Bài 2. Tuổi mẹ và tuổi con
Năm nay mẹ 38 tuổi, con 11 tuổi. Hỏi sau bao nhiêu năm nữa thì tuổi mẹ gấp đôi tuổi con?
> Gọi số năm là $x$ ($x$ nguyên dương). Khi đó mẹ $38+x$ tuổi, con $11+x$ tuổi.<br>Ta có phương trình $38+x=2(11+x)$, $38+x=22+2x$, $x=16$ (thỏa mãn).<br>Vậy sau 16 năm nữa tuổi mẹ gấp đôi tuổi con. Thử lại: $54=2*27$.
# v b3 Bài 3. Hai xe ngược chiều
Hai xe khởi hành cùng lúc từ hai tỉnh cách nhau 210 km và đi ngược chiều. Xe thứ nhất đi 50 km/h, xe thứ hai đi 55 km/h. Hỏi sau bao lâu hai xe gặp nhau?
> Gọi thời gian đi đến lúc gặp nhau là $x$ giờ ($x>0$).<br>Quãng đường hai xe đi được là $50x$ và $55x$ (km). Ta có $50x+55x=210$, $105x=210$, $x=2$ (thỏa mãn).<br>Hai xe gặp nhau sau 2 giờ.
== III. Vận dụng
# v vd Bài 4. Gửi tiết kiệm
Bác Hòa chia 200 triệu đồng thành hai khoản gửi ở hai ngân hàng, lãi suất lần lượt là 5% và 6% một năm. Sau một năm bác nhận tổng tiền lãi là 11,2 triệu đồng. Hỏi bác gửi mỗi ngân hàng bao nhiêu tiền?
> Gọi số tiền gửi với lãi suất 5% là $x$ (triệu đồng), $0<x<200$. Số tiền gửi với lãi suất 6% là $200-x$.<br>Tiền lãi: $0,05x+0,06(200-x)=11,2$.<br>$0,05x+12-0,06x=11,2$, $-0,01x=-0,8$, $x=80$ (thỏa mãn).<br>Bác gửi 80 triệu đồng với lãi suất 5% và 120 triệu đồng với lãi suất 6%.
""", r"""
== cb 45
? Bạn An có $x$ viên bi, bạn Bình có nhiều hơn An 7 viên. Số bi của Bình là
> $x+7$ | $x-7$ | $7x$ | $7-x$
= Nhiều hơn 7 viên nên số bi của Bình là $x+7$.
? Một ô tô đi với tốc độ 60 km/h trong $x$ giờ. Quãng đường đi được (km) là
> $60x$ | $\f{60}{x}$ | $\f{x}{60}$ | $60+x$
= Quãng đường bằng tốc độ nhân thời gian: $60x$.
? Tổng của hai số là 45, số thứ nhất là $x$. Số thứ hai là
> $45-x$ | $x-45$ | $45x$ | $45+x$
= Số thứ hai bằng tổng trừ số thứ nhất: $45-x$.
? Hình chữ nhật có chiều rộng $x$ (m), chiều dài gấp đôi chiều rộng. Chu vi (m) là
> $6x$ | $3x$ | $2x^2$ | $4x$
= Chiều dài $2x$, chu vi $2(x+2x)=6x$.
? Năm nay ông 70 tuổi, cháu $x$ tuổi. Cách đây 3 năm, tổng số tuổi của hai ông cháu là
> $64+x$ | $67+x$ | $70+x$ | $73+x$
= $70-3+x-3=64+x$.
? Bước đầu tiên khi giải bài toán bằng cách lập phương trình là
> chọn ẩn và đặt điều kiện cho ẩn | giải phương trình | lập phương trình | kiểm tra nghiệm
= Trước hết phải chọn ẩn và đặt điều kiện cho ẩn, sau đó mới biểu diễn các đại lượng khác và lập phương trình.
? Số lớn hơn số bé 12 đơn vị, tổng hai số bằng 50. Gọi số bé là $x$, phương trình đúng là
> $x+(x+12)=50$ | $x+12=50$ | $x+12x=50$ | $x+(x-12)=50$
= Số lớn là $x+12$ nên $x+(x+12)=50$.
? Một số khi cộng với nửa của nó thì được 27. Số đó là
> $18$ | $13,5$ | $9$ | $54$
= $x+\f{x}{2}=27$, $3x=54$, $x=18$.
? Số học sinh của lớp 8A là 42, số nữ bằng $\f{3}{4}$ số nam. Gọi số nam là $x$, phương trình đúng là
> $x+\f{3}{4}x=42$ | $x-\f{3}{4}x=42$ | $\f{3}{4}x=42$ | $x+\f{3}{4}=42$
= Số nữ là $\f{3}{4}x$, tổng số học sinh: $x+\f{3}{4}x=42$.
? Quãng đường AB dài $x$ km. Ô tô đi với tốc độ 50 km/h, xe máy đi với tốc độ 40 km/h. Ô tô đến sớm hơn xe máy 1 giờ khi cùng xuất phát. Phương trình đúng là
> $\f{x}{40}-\f{x}{50}=1$ | $\f{x}{50}-\f{x}{40}=1$ | $50x-40x=1$ | $\f{x}{40}+\f{x}{50}=1$
= Thời gian xe máy đi dài hơn 1 giờ: $\f{x}{40}-\f{x}{50}=1$.
? Một người mua 10 quả vừa cam vừa xoài hết 110 nghìn đồng. Cam 8 nghìn đồng một quả, xoài 15 nghìn đồng một quả. Gọi số cam là $x$, phương trình đúng là
> $8x+15(10-x)=110$ | $15x+8(10-x)=110$ | $8x+15x=110$ | $23(10-x)=110$
= Số xoài là $10-x$. Tổng tiền: $8x+15(10-x)=110$.
? Ẩn $x$ là số học sinh của một lớp. Điều kiện hợp lí của $x$ là
> $x$ là số nguyên dương | $x$ là số bất kì | $x$ là số âm | $x!=0$
= Số học sinh đếm được nên $x$ là số nguyên dương.
? Ba số tự nhiên liên tiếp có tổng bằng 72. Số bé nhất là
> $23$ | $24$ | $22$ | $25$
= Gọi số bé nhất là $x$: $x+x+1+x+2=72$, $3x=69$, $x=23$.
? Giá một quyển sách sau khi tăng 10% là 66 nghìn đồng. Giá ban đầu (nghìn đồng) là
> $60$ | $59,4$ | $56$ | $72,6$
= $1,1x=66$, $x=60$.
?? Một cửa hàng bán 30 vé gồm vé người lớn giá 50 nghìn đồng và vé trẻ em giá 30 nghìn đồng, thu được 1 triệu 260 nghìn đồng. Gọi $x$ là số vé người lớn.
+ Số vé trẻ em là $30-x$. :: Tổng số vé là 30.
- Phương trình là $30x+50(30-x)=1260$. :: Vé người lớn giá 50: $50x+30(30-x)=1260$.
+ Cửa hàng bán được 18 vé người lớn. :: $20x=360$, $x=18$.
- Số vé trẻ em nhiều hơn số vé người lớn. :: Vé trẻ em là $30-18=12$, ít hơn.
?? Lan và Hùng xuất phát cùng lúc từ hai địa điểm cách nhau 9 km, đi bộ ngược chiều để gặp nhau. Lan đi 4 km/h, Hùng đi 5 km/h. Gọi $x$ (giờ) là thời gian đến lúc gặp nhau.
+ Quãng đường Lan đi được là $4x$ km. :: Tốc độ nhân thời gian.
+ Phương trình là $4x+5x=9$. :: Tổng quãng đường hai bạn đi bằng khoảng cách ban đầu.
- Hai bạn gặp nhau sau 9 giờ. :: $9x=9$ nên $x=1$ giờ.
- Khi gặp nhau, Lan đi được nhiều hơn Hùng. :: Lan đi 4 km, Hùng đi 5 km.
?= Hai số có tổng là 96, số này gấp 5 lần số kia. Tìm số bé. :: 16
= Gọi số bé là $x$: $x+5x=96$, $6x=96$, $x=16$.
?= Một hình chữ nhật có chu vi 54 cm, chiều dài hơn chiều rộng 7 cm. Chiều rộng bằng bao nhiêu xentimét? :: 10 :: cm
= Gọi chiều rộng là $x$: $2(x+x+7)=54$, $2x+7=27$, $x=10$.
?= Năm nay cha 40 tuổi, con 10 tuổi. Sau mấy năm nữa tuổi cha gấp 3 lần tuổi con? :: 5 :: năm
= $40+x=3(10+x)$, $40+x=30+3x$, $2x=10$, $x=5$.
?= Một người đi từ A đến B với tốc độ 40 km/h, đến nơi quay về ngay với tốc độ 60 km/h. Tổng thời gian đi và về là 5 giờ. Quãng đường AB dài bao nhiêu kilômét? :: 120 :: km
= $\f{x}{40}+\f{x}{60}=5$. Nhân hai vế với 120: $3x+2x=600$, $x=120$.
?! Lớp 8B có 43 học sinh, số học sinh nam nhiều hơn số học sinh nữ 5 bạn. Tính số học sinh nam, số học sinh nữ.
= Gọi số học sinh nữ là $x$ ($x$ nguyên dương, $x<43$). Số học sinh nam là $x+5$.<br>Ta có $x+x+5=43$, $2x=38$, $x=19$ (thỏa mãn).<br>Lớp có 19 nữ và 24 nam.
?! Mẹ cho Minh 200 nghìn đồng mua đồ dùng học tập. Minh mua 6 quyển vở và 1 hộp bút giá 56 nghìn đồng thì còn lại 72 nghìn đồng. Tính giá mỗi quyển vở.
= Gọi giá mỗi quyển vở là $x$ (nghìn đồng), $x>0$.<br>Ta có $200-6x-56=72$, $144-6x=72$, $6x=72$, $x=12$ (thỏa mãn).<br>Mỗi quyển vở giá 12 nghìn đồng.
?! Một xe máy đi từ A đến B với tốc độ 45 km/h. Cùng lúc đó, một ô tô đi từ B về A với tốc độ 55 km/h. Hai xe gặp nhau sau 1 giờ 30 phút. Tính quãng đường AB.
= Đổi 1 giờ 30 phút thành $1,5$ giờ. Gọi quãng đường AB là $x$ km ($x>0$).<br>Hai xe đi ngược chiều nên $x=45*1,5+55*1,5=67,5+82,5=150$.<br>Quãng đường AB dài 150 km.
== lt 50
? Hai kho có tất cả 150 tấn gạo. Nếu chuyển 15 tấn từ kho I sang kho II thì hai kho có lượng gạo bằng nhau. Lúc đầu kho I có (tấn)
> $90$ | $75$ | $60$ | $105$
= Gọi lượng gạo kho I là $x$: $x-15=150-x+15$, $2x=180$, $x=90$.
? Một ca nô xuôi dòng từ A đến B hết 4 giờ, ngược dòng từ B về A hết 5 giờ. Tốc độ dòng nước là 2 km/h. Tốc độ của ca nô khi nước yên lặng (km/h) là
> $18$ | $20$ | $16$ | $22$
= $4(x+2)=5(x-2)$, $4x+8=5x-10$, $x=18$.
? Một số có hai chữ số, chữ số hàng chục gấp đôi chữ số hàng đơn vị, tổng hai chữ số bằng 9. Số đó là
> $63$ | $36$ | $84$ | $72$
= Gọi chữ số hàng đơn vị là $x$: $2x+x=9$, $x=3$. Số cần tìm là $63$.
? Một đội dự định làm 30 sản phẩm mỗi ngày. Thực tế mỗi ngày làm 36 sản phẩm nên xong sớm 2 ngày. Gọi số sản phẩm là $x$, phương trình đúng là
> $\f{x}{30}-\f{x}{36}=2$ | $\f{x}{36}-\f{x}{30}=2$ | $36x-30x=2$ | $\f{x}{30}+\f{x}{36}=2$
= Thời gian dự định nhiều hơn thực tế 2 ngày: $\f{x}{30}-\f{x}{36}=2$.
? Có 200 g dung dịch muối 10%. Cần pha thêm bao nhiêu gam nước để được dung dịch 8%?
> $50$ | $40$ | $25$ | $100$
= Khối lượng muối là 20 g. $0,08(200+x)=20$, $200+x=250$, $x=50$.
? Một người đi xe đạp với tốc độ 12 km/h. Sau đó 1 giờ, một xe máy đi từ cùng điểm xuất phát, cùng chiều, với tốc độ 36 km/h. Xe máy đuổi kịp xe đạp sau bao lâu kể từ khi xe máy xuất phát?
> 30 phút | 20 phút | 1 giờ | 45 phút
= Gọi thời gian xe máy đi là $x$ giờ: $36x=12(x+1)$, $24x=12$, $x=0,5$ giờ, tức là 30 phút.
? Một mảnh đất hình chữ nhật có chiều dài gấp 3 lần chiều rộng. Nếu tăng chiều rộng thêm 4 m và giảm chiều dài 4 m thì diện tích tăng 48 m². Chiều rộng ban đầu (m) là
> $8$ | $4$ | $6$ | $12$
= $(x+4)(3x-4)=3x^2+48$, $3x^2+8x-16=3x^2+48$, $8x=64$, $x=8$.
? Vòi I chảy một mình đầy bể trong 6 giờ, vòi II trong 12 giờ. Mở cả hai vòi thì sau bao nhiêu giờ đầy bể?
> $4$ | $9$ | $18$ | $3$
= $\f{x}{6}+\f{x}{12}=1$, $2x+x=12$, $x=4$.
? Số học sinh tiên tiến của hai khối 7 và 8 là 270. Biết $\f{3}{4}$ số học sinh tiên tiến khối 7 bằng 60% số học sinh tiên tiến khối 8. Số học sinh tiên tiến khối 7 là
> $120$ | $150$ | $135$ | $110$
= $0,75x=0,6(270-x)$, $0,75x=162-0,6x$, $1,35x=162$, $x=120$.
? Trong một cuộc thi 20 câu, trả lời đúng được 5 điểm, sai hoặc không trả lời bị trừ 2 điểm. Bạn Vy được 72 điểm. Số câu Vy trả lời đúng là
> $16$ | $15$ | $14$ | $17$
= $5x-2(20-x)=72$, $7x=112$, $x=16$.
?? Một ô tô đi từ A đến B với tốc độ 50 km/h rồi nghỉ 30 phút, sau đó về A với tốc độ 60 km/h. Tổng thời gian kể cả nghỉ là 6 giờ. Gọi $x$ (km) là quãng đường AB.
- Thời gian nghỉ là 0,3 giờ. :: 30 phút bằng $0,5$ giờ.
+ Phương trình là $\f{x}{50}+\f{x}{60}+0,5=6$. :: Tổng thời gian đi, về và nghỉ.
+ Quãng đường AB dài 150 km. :: $\f{x}{50}+\f{x}{60}=5,5$, $6x+5x=1650$, $x=150$.
- Thời gian về nhiều hơn thời gian đi. :: Thời gian đi 3 giờ, thời gian về 2,5 giờ.
?? Hai thùng dầu, thùng I có lượng dầu gấp đôi thùng II. Lấy ở thùng I ra 25 lít, đổ thêm vào thùng II 10 lít thì hai thùng bằng nhau. Gọi $x$ (lít) là lượng dầu ban đầu ở thùng II.
+ Ban đầu thùng I có $2x$ lít. :: Gấp đôi thùng II.
- Phương trình là $2x+25=x-10$. :: Thùng I bớt 25, thùng II thêm 10: $2x-25=x+10$.
+ Ban đầu thùng II có 35 lít. :: $2x-x=10+25$, $x=35$.
- Ban đầu hai thùng có tất cả 70 lít. :: $35+70=105$ lít.
?= Một phân số có tử kém mẫu 8 đơn vị. Nếu thêm 2 vào tử và bớt 3 ở mẫu thì được phân số bằng $\f{3}{4}$. Tìm mẫu của phân số ban đầu. :: 15
= Gọi mẫu là $x$: $\f{x-8+2}{x-3}=\f{3}{4}$, $4(x-6)=3(x-3)$, $x=15$. Phân số là $\f{7}{15}$.
?= Một xí nghiệp dự định may 50 áo mỗi ngày. Thực tế mỗi ngày may 60 áo nên không những xong trước 2 ngày mà còn may thêm được 20 áo. Theo kế hoạch phải may bao nhiêu áo? :: 700 :: áo
= Gọi số áo theo kế hoạch là $x$: $\f{x}{50}-\f{x+20}{60}=2$. Nhân hai vế với 300: $6x-5(x+20)=600$, $x=700$.
?= Khu vườn hình chữ nhật có chu vi 82 m, chiều dài hơn chiều rộng 11 m. Diện tích khu vườn bằng bao nhiêu mét vuông? :: 390 :: m²
= $x+x+11=41$, $x=15$. Hai cạnh là 15 m và 26 m, diện tích $15*26=390$ (m²).
?= Một số có hai chữ số, chữ số hàng đơn vị gấp 3 lần chữ số hàng chục. Nếu viết chữ số 2 xen vào giữa thì được số lớn hơn số ban đầu 200 đơn vị. Tìm số ban đầu. :: 26
= Gọi chữ số hàng chục là $x$. Số ban đầu $10x+3x=13x$, số mới $100x+20+3x=103x+20$. Ta có $103x+20-13x=200$, $90x=180$, $x=2$. Số ban đầu là $26$.
?! Một người đi xe máy từ A đến B với tốc độ 30 km/h. Đến B người đó làm việc 1 giờ rồi quay về A với tốc độ 24 km/h. Tổng thời gian hết 5 giờ 30 phút. Tính quãng đường AB.
= Gọi quãng đường AB là $x$ km ($x>0$). Đổi 5 giờ 30 phút thành $5,5$ giờ.<br>$\f{x}{30}+\f{x}{24}+1=5,5$, $\f{x}{30}+\f{x}{24}=4,5$.<br>Nhân hai vế với 120: $4x+5x=540$, $x=60$ (thỏa mãn). Quãng đường AB dài 60 km.
?! Tháng trước hai tổ sản xuất được 800 chi tiết máy. Tháng này tổ I vượt 15%, tổ II vượt 20% so với tháng trước nên cả hai tổ làm được 945 chi tiết. Tính số chi tiết mỗi tổ làm được trong tháng trước.
= Gọi số chi tiết tổ I làm tháng trước là $x$ ($x$ nguyên dương, $x<800$). Tổ II làm $800-x$.<br>Số chi tiết vượt: $0,15x+0,2(800-x)=945-800$, $0,15x+160-0,2x=145$, $-0,05x=-15$, $x=300$ (thỏa mãn).<br>Tháng trước tổ I làm 300 chi tiết, tổ II làm 500 chi tiết.
?! Một miếng hợp kim đồng và thiếc nặng 12 kg, chứa 45% đồng. Phải thêm bao nhiêu kilôgam thiếc nguyên chất để được hợp kim mới chứa 40% đồng?
= Khối lượng đồng: $12*0,45=5,4$ (kg). Gọi khối lượng thiếc thêm vào là $x$ kg ($x>0$).<br>$0,4(12+x)=5,4$, $12+x=13,5$, $x=1,5$ (thỏa mãn). Cần thêm 1,5 kg thiếc.
== nc 55
? Lúc 6 giờ, một xe tải đi từ A với tốc độ 40 km/h. Lúc 7 giờ 30 phút, một xe con đi từ A cùng chiều với tốc độ 60 km/h. Xe con đuổi kịp xe tải lúc
> 10 giờ 30 phút | 9 giờ | 10 giờ | 11 giờ
= Xe tải đi trước 1,5 giờ. Gọi thời gian xe con đi là $x$: $60x=40(x+1,5)$, $20x=60$, $x=3$. Lúc gặp: 7 giờ 30 phút + 3 giờ = 10 giờ 30 phút.
? Số có hai chữ số có tổng các chữ số bằng 11. Nếu đổi chỗ hai chữ số thì được số lớn hơn số ban đầu 27 đơn vị. Số ban đầu là
> $47$ | $74$ | $38$ | $56$
= Gọi chữ số hàng chục là $x$: $10(11-x)+x-(10x+11-x)=27$, $99-18x=27$, $x=4$. Số ban đầu là $47$.
? Hai đội cùng làm xong một con đường trong 12 ngày. Một mình đội I làm xong trong 20 ngày. Một mình đội II làm xong trong số ngày là
> $30$ | $32$ | $8$ | $28$
= Mỗi ngày đội II làm được $\f{1}{12}-\f{1}{20}=\f{1}{30}$ con đường, nên làm một mình hết $30$ ngày.
? Người ta trộn nước ở 90 °C với 3 lít nước ở 20 °C để được nước 50 °C (coi nhiệt lượng hao phí bằng 0). Số lít nước nóng cần dùng là
> $2,25$ | $4$ | $2$ | $3$
= Nhiệt lượng nước nóng tỏa ra bằng nhiệt lượng nước lạnh thu vào: $x(90-50)=3(50-20)$, $40x=90$, $x=2,25$.
? Một người đi nửa quãng đường đầu với tốc độ 30 km/h, nửa sau với tốc độ 50 km/h. Tổng thời gian đi là 4 giờ. Cả quãng đường dài (km)
> $150$ | $160$ | $75$ | $120$
= Gọi nửa quãng đường là $x$: $\f{x}{30}+\f{x}{50}=4$, $5x+3x=600$, $x=75$. Cả quãng đường dài $150$ km.
? Cửa hàng nhập một lô áo, bán với giá cao hơn giá nhập 40%. Cuối mùa giảm 15% giá bán, mỗi áo còn lãi 38 nghìn đồng. Giá nhập mỗi áo (nghìn đồng) là
> $200$ | $152$ | $180$ | $250$
= Giá bán cuối mùa: $1,4x*0,85=1,19x$. Lãi $1,19x-x=0,19x=38$, $x=200$.
? Bà mang trứng đi chợ. Lần đầu bán $\f{1}{2}$ số trứng và 2 quả, lần sau bán $\f{1}{2}$ số còn lại và 2 quả thì còn 8 quả. Số trứng lúc đầu là
> $44$ | $40$ | $36$ | $48$
= Trước lần sau còn $y$ quả: $\f{y}{2}-2=8$, $y=20$. Lúc đầu có $x$ quả: $\f{x}{2}-2=20$, $x=44$.
? Một đoàn tàu chạy qua cột điện trong 10 giây, qua cây cầu dài 200 m trong 30 giây với cùng tốc độ. Chiều dài đoàn tàu (m) là
> $100$ | $200$ | $150$ | $80$
= Gọi chiều dài tàu là $x$: $\f{x}{10}=\f{x+200}{30}$, $3x=x+200$, $x=100$.
?? Ông Ba có 300 triệu đồng, gửi một phần vào ngân hàng lãi suất 6%/năm, phần còn lại cho doanh nghiệp vay lãi suất 9%/năm. Sau một năm ông nhận 21,6 triệu đồng tiền lãi. Gọi $x$ (triệu đồng) là tiền gửi ngân hàng.
+ Tiền lãi từ ngân hàng là $0,06x$ triệu đồng. :: $6%$ của $x$ là $0,06x$.
+ Phương trình là $0,06x+0,09(300-x)=21,6$. :: Tổng tiền lãi hai khoản bằng 21,6.
- Ông gửi ngân hàng 120 triệu đồng. :: $27-0,03x=21,6$, $0,03x=5,4$, $x=180$.
- Nếu gửi hết 300 triệu vào ngân hàng, tiền lãi nhiều hơn 21,6 triệu đồng. :: $0,06*300=18$ triệu đồng, ít hơn.
?? Một ca nô và một bè gỗ cùng xuất phát từ A xuôi theo dòng sông. Ca nô đi 48 km đến B rồi quay lại ngay, gặp bè ở điểm cách A 12 km. Tốc độ dòng nước là 3 km/h, bè trôi theo dòng nước.
+ Từ lúc xuất phát đến lúc gặp nhau là 4 giờ. :: Bè trôi 12 km với tốc độ 3 km/h hết $12:3=4$ giờ.
- Ca nô ngược dòng được 48 km. :: Ca nô chỉ quay lại $48-12=36$ km.
+ Gọi $x$ (km/h) là tốc độ ca nô khi nước lặng thì thời gian xuôi dòng là $\f{48}{x+3}$ giờ. :: Tốc độ xuôi dòng là $x+3$ (km/h).
- Tốc độ ca nô khi nước lặng là 24 km/h. :: Với $x=24$, tổng thời gian $\f{48}{27}+\f{36}{21}$ không bằng 4 giờ. Với $x=21$: $\f{48}{24}+\f{36}{18}=2+2=4$, đúng.
?= Một công việc, người thứ nhất làm một mình xong trong 15 giờ, người thứ hai trong 10 giờ. Người thứ nhất làm một mình 5 giờ rồi người thứ hai vào làm cùng. Hỏi họ làm chung mấy giờ nữa thì xong? :: 4 :: giờ
= $\f{5}{15}+\f{x}{15}+\f{x}{10}=1$. Nhân với 30: $10+2x+3x=30$, $x=4$.
?= Tìm số tự nhiên, biết rằng nếu viết thêm chữ số 5 vào bên phải số đó thì được số mới lớn hơn số ban đầu 1 283 đơn vị. :: 142
= Số mới là $10x+5$. Ta có $10x+5-x=1283$, $9x=1278$, $x=142$.
?= Một ô tô dự định đi từ A đến B với tốc độ 48 km/h. Đi được 1 giờ thì xe bị tàu hỏa chắn 10 phút, nên để đến đúng hẹn xe phải tăng tốc thêm 6 km/h trên đoạn còn lại. Quãng đường AB dài bao nhiêu kilômét? :: 120 :: km
= Gọi AB là $x$ km. Đoạn còn lại dài $x-48$. Ta có $\f{x-48}{48}=\f{1}{6}+\f{x-48}{54}$. Nhân với 432: $9(x-48)=72+8(x-48)$, $x-48=72$, $x=120$.
?! Một trường tổ chức cho 260 học sinh đi tham quan bằng 7 xe gồm loại 45 chỗ và loại 30 chỗ, các xe vừa đủ chỗ trừ một xe 30 chỗ còn trống 10 chỗ. Hỏi có bao nhiêu xe mỗi loại?
= Tổng số chỗ của các xe là $260+10=270$. Gọi số xe 45 chỗ là $x$ ($x$ nguyên dương, $x<7$), số xe 30 chỗ là $7-x$.<br>$45x+30(7-x)=270$, $15x+210=270$, $x=4$ (thỏa mãn).<br>Có 4 xe 45 chỗ và 3 xe 30 chỗ.
?! Giá điện sinh hoạt ở một khu trọ: 50 số đầu giá 2 nghìn đồng/số, từ số thứ 51 đến số 100 giá 2,5 nghìn đồng/số, từ số thứ 101 trở đi giá 3 nghìn đồng/số. Phòng của An trả 285 nghìn đồng. Hỏi phòng An dùng bao nhiêu số điện?
= 100 số đầu hết $50*2+50*2,5=225$ (nghìn đồng), nhỏ hơn 285 nên phòng An dùng quá 100 số.<br>Gọi số điện là $x$ ($x>100$): $225+3(x-100)=285$, $3(x-100)=60$, $x=120$ (thỏa mãn).<br>Phòng An dùng 120 số điện.
?! Hai bến sông A, B cách nhau một khoảng. Một ca nô xuôi dòng từ A đến B hết 2 giờ 24 phút, ngược dòng từ B về A hết 4 giờ. Tốc độ ca nô khi nước yên lặng là 16 km/h. Tính tốc độ dòng nước và khoảng cách AB.
= Đổi 2 giờ 24 phút thành $2,4$ giờ. Gọi tốc độ dòng nước là $x$ km/h ($0<x<16$).<br>$2,4(16+x)=4(16-x)$, $38,4+2,4x=64-4x$, $6,4x=25,6$, $x=4$ (thỏa mãn).<br>Khoảng cách AB là $4*(16-4)=48$ (km).
?! Tương truyền trên bia mộ nhà toán học Diophantus có ghi: ông sống $\f{1}{6}$ cuộc đời là tuổi thơ, $\f{1}{12}$ là tuổi thanh niên, thêm $\f{1}{7}$ cuộc đời nữa thì lập gia đình, 5 năm sau có con trai. Con ông sống bằng nửa đời cha và mất trước cha 4 năm. Hỏi Diophantus thọ bao nhiêu tuổi?
= Gọi tuổi thọ của ông là $x$ ($x$ nguyên dương).<br>$\f{x}{6}+\f{x}{12}+\f{x}{7}+5+\f{x}{2}+4=x$.<br>Nhân hai vế với 84: $14x+7x+12x+420+42x+336=84x$, $75x+756=84x$, $9x=756$, $x=84$.<br>Diophantus thọ 84 tuổi.
""")
