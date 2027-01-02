from t8 import doc
KEY, PHIEU, BAI_TAP = doc(27, r"""
== I. Hình thành kiến thức
# c kn Hoạt động 1. Khái niệm hàm số
Nhiệt độ $T$ (°C) tại một trạm đo theo giờ $t$ trong một buổi sáng:@bang("t (giờ)|6|7|8|9|10","T (°C)|24|25|27|29|29")@
| a) Lúc 8 giờ nhiệt độ là [[27|25|29]] °C. Mỗi giá trị của $t$ cho [[đúng một|hai|không có]] giá trị của $T$.
| b) Ta nói $T$ là [[hàm số|biến số]] của $t$, còn $t$ gọi là [[biến số|hàm số]].
| c) Ngược lại, với $T=29$ có [[hai|một|ba]] giá trị của $t$ tương ứng, nên $t$ [[không phải|cũng là]] hàm số của $T$.
! Ghi nhớ: đại lượng $y$ phụ thuộc đại lượng $x$ sao cho với mỗi giá trị của $x$ ta luôn xác định được <b>chỉ một</b> giá trị tương ứng của $y$ thì $y$ gọi là hàm số của $x$, $x$ gọi là biến số.
# c gt Hoạt động 2. Giá trị của hàm số
Cho hàm số $y=f(x)=2x-3$.
- a) $f(0)$ :: [[−3|3|−1]]
- b) $f(4)$ :: [[5|8|11]]
- c) $f(-1)$ :: [[−5|−1|5]]
- d) Giá trị của $x$ để $f(x)=7$ :: [[5|2|11]]
# c td Hoạt động 3. Mặt phẳng tọa độ
Đọc tọa độ các điểm trong hình.@oxy(-4,4,-3,4,(),[(2,3,"A"),(-3,1,"B"),(-2,-2,"C"),(3,0,"D"),(0,-1,"E")])@
- Điểm $A$ :: [[(2; 3)|(3; 2)|(−2; 3)]]
- Điểm $B$ :: [[(−3; 1)|(1; −3)|(3; 1)]]
- Điểm $C$ :: [[(−2; −2)|(2; 2)|(−2; 2)]]
- Điểm $D$ :: [[(3; 0)|(0; 3)|(3; 3)]]
- Điểm $E$ :: [[(0; −1)|(−1; 0)|(0; 1)]]
- Giao điểm $O$ của hai trục (gốc tọa độ) :: [[(0; 0)|(1; 1)|(0; 1)]]
- Điểm $B$ thuộc góc phần tư :: [[thứ II|thứ I|thứ IV]]
- Điểm $C$ thuộc góc phần tư :: [[thứ III|thứ II|thứ IV]]
! Ghi nhớ: viết hoành độ trước, tung độ sau. Điểm trên trục $Ox$ có tung độ bằng 0, điểm trên trục $Oy$ có hoành độ bằng 0. Hai trục chia mặt phẳng thành bốn góc phần tư I, II, III, IV, tính từ góc phía trên bên phải, ngược chiều kim đồng hồ.
# c dt Hoạt động 4. Đồ thị của hàm số
Hàm số $y=f(x)$ cho bởi bảng:@bang("x|−2|−1|0|1|2","y|3|1|0|−1|2")@
| a) Đồ thị của hàm số này gồm [[5|2|10]] điểm.
| b) Điểm có hoành độ $-1$ trên đồ thị là [[(−1; 1)|(1; −1)|(−1; 3)]].
| c) Điểm $(2;2)$ [[thuộc|không thuộc]] đồ thị, điểm $(3;2)$ [[không thuộc|thuộc]] đồ thị.
! Ghi nhớ: đồ thị của hàm số $y=f(x)$ là tập hợp tất cả các điểm $M(x;f(x))$ trên mặt phẳng tọa độ.
== II. Luyện tập
# c b1 Bài 1. Có phải là hàm số không?
$y$ có phải là hàm số của $x$ không?
- a) $y=5x$ :: [[Là hàm số|Không là hàm số]]
- b) $x=1;2;3$ lần lượt ứng với $y=4;4;4$ :: [[Là hàm số|Không là hàm số]]
- c) $x=1$ ứng với cả $y=2$ và $y=-2$ :: [[Không là hàm số|Là hàm số]]
- d) $x$ là số học sinh, $y$ là tiền vé, mỗi vé 20 nghìn đồng :: [[Là hàm số|Không là hàm số]]
# c b2 Bài 2. Điểm nào thuộc đồ thị?
Cho hàm số $y=-3x+1$. Thay hoành độ vào công thức rồi so sánh với tung độ.
- a) $(0;1)$ :: [[Thuộc đồ thị|Không thuộc đồ thị]]
- b) $(1;2)$ :: [[Không thuộc đồ thị|Thuộc đồ thị]]
- c) $(2;-5)$ :: [[Thuộc đồ thị|Không thuộc đồ thị]]
- d) $(-1;4)$ :: [[Thuộc đồ thị|Không thuộc đồ thị]]
# v b3 Bài 3. Vẽ hình trên mặt phẳng tọa độ
Vẽ ra giấy các điểm $A(1;1)$, $B(4;1)$, $C(4;3)$, $D(1;3)$. Tứ giác $ABCD$ là hình gì? Tính chu vi và diện tích của nó (mỗi đơn vị trên trục dài 1 cm).
> @oxy(-1,5,-1,4,(),[(1,1,"A"),(4,1,"B"),(4,3,"C"),(1,3,"D")],30,True,False)@$ABCD$ là hình chữ nhật có $AB=3$ cm, $BC=2$ cm.<br>Chu vi: $2(3+2)=10$ (cm). Diện tích: $3*2=6$ (cm²).
== III. Vận dụng
# v vd Bài 4. Tiền gửi xe
Một bãi xe tính tiền: 2 giờ đầu 5 nghìn đồng, sau đó mỗi giờ thêm 3 nghìn đồng. Gọi $y$ (nghìn đồng) là số tiền phải trả khi gửi $x$ giờ, $x$ là số tự nhiên và $x>=2$.<br>a) Viết công thức tính $y$ theo $x$. Giải thích vì sao $y$ là hàm số của $x$.<br>b) Gửi 6 giờ phải trả bao nhiêu? Trả 26 nghìn đồng thì đã gửi mấy giờ?
> a) $y=5+3(x-2)=3x-1$. Với mỗi giá trị của $x$ ta tính được đúng một giá trị của $y$, nên $y$ là hàm số của $x$.<br>b) Với $x=6$: $y=3*6-1=17$ (nghìn đồng). Với $y=26$: $3x-1=26$, $x=9$ (giờ).
""", r"""
== cb 45
? Đại lượng $y$ là hàm số của đại lượng $x$ nếu với mỗi giá trị của $x$ ta xác định được
> chỉ một giá trị của $y$ | ít nhất hai giá trị của $y$ | vô số giá trị của $y$ | nhiều nhất hai giá trị của $y$
= Theo định nghĩa, mỗi giá trị của $x$ ứng với chỉ một giá trị của $y$.
? Cho hàm số $f(x)=3x+1$. Giá trị $f(2)$ bằng
> $7$ | $6$ | $5$ | $9$
= $f(2)=3*2+1=7$.
? Cho hàm số $f(x)=x^2-4$. Giá trị $f(-3)$ bằng
> $5$ | $-13$ | $-10$ | $13$
= $f(-3)=(-3)^2-4=9-4=5$.
? Điểm $M(-2;5)$ có hoành độ là
> $-2$ | $5$ | $2$ | $-5$
= Hoành độ viết trước, nên hoành độ của $M$ là $-2$.
? Điểm nào sau đây nằm trên trục $Oy$?
> $(0;4)$ | $(4;0)$ | $(4;4)$ | $(-4;0)$
= Điểm trên trục $Oy$ có hoành độ bằng 0: $(0;4)$.
? Gốc tọa độ $O$ có tọa độ là
> $(0;0)$ | $(1;1)$ | $(0;1)$ | $(1;0)$
= Gốc tọa độ là giao của hai trục, có tọa độ $(0;0)$.
? Điểm $A$ trong hình có tọa độ là@oxy(-4,3,-3,3,(),[(-3,2,"A")])@
> $(-3;2)$ | $(2;-3)$ | $(3;2)$ | $(-3;-2)$
= Chiếu lên trục $Ox$ được $-3$, chiếu lên trục $Oy$ được $2$. Vậy $A(-3;2)$.
? Điểm nào thuộc đồ thị của hàm số $y=2x$?
> $(3;6)$ | $(6;3)$ | $(1;3)$ | $(-1;2)$
= Với $x=3$ thì $y=2*3=6$ nên điểm $(3;6)$ thuộc đồ thị.
? Công thức nào cho $y$ là hàm số của $x$, biểu thị chu vi $y$ của hình vuông cạnh $x$?
> $y=4x$ | $y=x^2$ | $y=x+4$ | $y=2x$
= Chu vi hình vuông bằng 4 lần cạnh: $y=4x$.
? Bảng giá trị nào sau đây cho $y$ <b>không</b> phải là hàm số của $x$?
> @bang("x|1|1|2","y|3|4|5")@ | @bang("x|1|2|3","y|3|4|5")@ | @bang("x|1|2|3","y|5|5|5")@ | @bang("x|1|2|3","y|3|0|3")@
= Ở bảng có $x=1$ ứng với hai giá trị $y=3$ và $y=4$ nên $y$ không phải là hàm số của $x$.
? Cho hàm số $y=-x+5$. Khi $y=2$ thì $x$ bằng
> $3$ | $-3$ | $7$ | $-7$
= $-x+5=2$, suy ra $x=3$.
? Hai điểm $P(2;1)$ và $Q(2;-3)$ cùng nằm trên một đường thẳng
> song song với trục $Oy$ | song song với trục $Ox$ | đi qua gốc tọa độ | trùng với trục $Oy$
= Hai điểm có cùng hoành độ bằng 2 (khác 0) nên đường thẳng $PQ$ song song với trục $Oy$.
? Bể đang có 50 lít nước, mỗi phút chảy thêm 8 lít. Lượng nước $y$ (lít) sau $x$ phút là
> $y=8x+50$ | $y=50x+8$ | $y=58x$ | $y=50-8x$
= Sau $x$ phút chảy thêm $8x$ lít, nên $y=8x+50$.
? Điểm đối xứng với $A(3;-2)$ qua gốc tọa độ là
> $(-3;2)$ | $(3;2)$ | $(-3;-2)$ | $(-2;3)$
= Đối xứng qua gốc $O$ thì cả hai tọa độ đổi dấu: $(-3;2)$.
?? Cho hàm số $f(x)=5-2x$.
+ $f(0)=5$. :: $5-2*0=5$.
- $f(3)=1$. :: $f(3)=5-6=-1$.
+ $f(x)=0$ khi $x=2,5$. :: $5-2x=0$, $x=2,5$.
- Điểm $(1;-3)$ thuộc đồ thị của hàm số. :: $f(1)=3$ nên điểm thuộc đồ thị là $(1;3)$.
?? Cho các điểm $A(2;0)$, $B(0;-3)$, $C(-1;4)$.
+ Điểm $A$ nằm trên trục $Ox$. :: Tung độ của $A$ bằng 0.
- Điểm $B$ nằm trên trục $Ox$. :: $B$ có hoành độ bằng 0 nên nằm trên trục $Oy$.
- Điểm $C$ có tung độ là $-1$. :: Hoành độ là $-1$, tung độ là $4$.
+ Điểm $C$ nằm bên trái trục $Oy$. :: Hoành độ của $C$ âm.
?= Cho hàm số $f(x)=4x-9$. Tính $f(5)$. :: 11
= $f(5)=4*5-9=11$.
?= Cho hàm số $f(x)=\f{12}{x}$. Tính $f(-8)$. :: −1,5
= $f(-8)=\f{12}{-8}=-1,5$.
?= Tìm $m$ để điểm $A(4;m)$ thuộc đồ thị của hàm số $y=3x-5$. :: 7
= $m=3*4-5=7$.
?= Cho $A(1;2)$, $B(6;2)$. Đoạn thẳng $AB$ dài bao nhiêu đơn vị? :: 5
= Hai điểm có cùng tung độ nên $AB=6-1=5$.
?! Cho hàm số $y=f(x)=-2x+6$.<br>a) Tính $f(-1)$; $f(0)$; $f(2)$; $f(3)$.<br>b) Viết tọa độ bốn điểm tương ứng thuộc đồ thị của hàm số.
= a) $f(-1)=2+6=8$; $f(0)=6$; $f(2)=-4+6=2$; $f(3)=-6+6=0$.<br>b) Bốn điểm là $(-1;8)$, $(0;6)$, $(2;2)$, $(3;0)$.
?! Vẽ mặt phẳng tọa độ $Oxy$ và biểu diễn các điểm $A(2;1)$, $B(-3;2)$, $C(0;-2)$, $D(-1;-3)$, $E(3;0)$.
= Hình vẽ đúng như sau:@oxy(-4,4,-4,3,(),[(2,1,"A"),(-3,2,"B"),(0,-2,"C"),(-1,-3,"D"),(3,0,"E")])@
?! Giá một chai nước là 7 nghìn đồng. Gọi $y$ (nghìn đồng) là số tiền mua $x$ chai.<br>a) $y$ có phải là hàm số của $x$ không? Viết công thức.<br>b) Lập bảng giá trị với $x=1;2;3;4$.
= a) Mỗi giá trị của $x$ cho đúng một giá trị của $y$, nên $y$ là hàm số của $x$: $y=7x$.<br>b) @bang("x|1|2|3|4","y|7|14|21|28")@
== lt 50
? Cho hàm số $f(x)=2x^2-x$. Giá trị $f(-2)$ bằng
> $10$ | $6$ | $-6$ | $-10$
= $f(-2)=2*4-(-2)=8+2=10$.
? Cho hàm số $f(x)=ax+3$ có $f(2)=11$. Hệ số $a$ bằng
> $4$ | $7$ | $5,5$ | $-4$
= $2a+3=11$, $2a=8$, $a=4$.
? Đồ thị của hàm số $y=\f{6}{x}$ đi qua điểm nào?
> $(-2;-3)$ | $(2;-3)$ | $(0;6)$ | $(3;3)$
= Với $x=-2$ thì $y=\f{6}{-2}=-3$, nên đồ thị đi qua $(-2;-3)$.
? Tam giác $OAB$ có $A(4;0)$, $B(0;6)$. Diện tích tam giác (đơn vị diện tích) là
> $12$ | $24$ | $10$ | $6$
= Tam giác vuông tại $O$ có $OA=4$, $OB=6$. Diện tích $\f{1}{2}*4*6=12$.
? Ba đỉnh của hình chữ nhật $ABCD$ là $A(-1;2)$, $B(3;2)$, $C(3;-1)$. Tọa độ đỉnh $D$ là
> $(-1;-1)$ | $(1;-1)$ | $(-1;1)$ | $(3;3)$
= $D$ có cùng hoành độ với $A$ và cùng tung độ với $C$: $(-1;-1)$.
? Hàm số $f(x)=x^2+1$. Khẳng định nào đúng?
> $f(-3)=f(3)$ | $f(0)=0$ | $f(-1)=0$ | $f(2)=4$
= $f(-3)=9+1=10$ và $f(3)=9+1=10$ nên $f(-3)=f(3)$.
? Một người đi xe máy, quãng đường còn lại $y$ (km) sau $x$ giờ là $y=120-40x$. Sau bao nhiêu giờ thì đến nơi?
> $3$ | $2$ | $4$ | $2,5$
= Đến nơi khi $y=0$: $120-40x=0$, $x=3$.
? Hình vẽ cho đồ thị quãng đường $s$ (km, trục đứng) theo thời gian $t$ (giờ, trục ngang). Trong khoảng nào người đó nghỉ?@doan(["0","1","2","3","4"],[0,10,10,25,30],30,5,"s (km)")@
> Từ giờ thứ 1 đến giờ thứ 2 | Từ giờ thứ 0 đến giờ thứ 1 | Từ giờ thứ 2 đến giờ thứ 3 | Từ giờ thứ 3 đến giờ thứ 4
= Từ giờ thứ 1 đến giờ thứ 2, quãng đường không đổi (10 km) nên người đó nghỉ.
? Điểm $M(a;a+2)$ nằm trên trục $Ox$ khi
> $a=-2$ | $a=2$ | $a=0$ | $a=-1$
= Tung độ bằng 0: $a+2=0$, $a=-2$.
? Cho hàm số $y=f(x)$ với $f(x)=x$ nếu $x>=0$ và $f(x)=-x$ nếu $x<0$. Giá trị $f(-7)+f(2)$ bằng
> $9$ | $-5$ | $-9$ | $5$
= $f(-7)=7$ (vì $-7<0$), $f(2)=2$. Tổng bằng $9$.
?? Một quả bóng được thả từ trên cao, độ cao $h$ (m) sau $t$ giây là $h=45-5t^2$.
+ $h$ là hàm số của $t$. :: Mỗi giá trị của $t$ cho đúng một giá trị của $h$.
+ Lúc đầu bóng ở độ cao 45 m. :: Với $t=0$, $h=45$.
- Sau 2 giây bóng ở độ cao 35 m. :: $h=45-5*4=25$ (m).
+ Bóng chạm đất sau 3 giây. :: $45-5*9=0$.
?? Cho bốn điểm $A(-2;1)$, $B(2;1)$, $C(2;-3)$, $D(-2;-3)$.
+ $AB$ song song với trục $Ox$. :: $A$, $B$ có cùng tung độ bằng 1.
+ $ABCD$ là hình vuông. :: $AB=BC=4$ và các cạnh song song với hai trục.
- Diện tích của $ABCD$ bằng 12. :: Diện tích bằng $4*4=16$.
- Gốc tọa độ nằm ngoài hình $ABCD$. :: $O(0;0)$ có hoành độ giữa $-2$ và $2$, tung độ giữa $-3$ và $1$ nên nằm trong hình.
?= Cho hàm số $f(x)=mx-4$ có $f(3)=f(1)+10$. Tìm $m$. :: 5
= $3m-4=m-4+10$, $2m=10$, $m=5$.
?= Cho $A(-3;0)$, $B(5;0)$, $C(1;6)$. Tính diện tích tam giác $ABC$ (đơn vị diện tích). :: 24
= $AB=5+3=8$, chiều cao hạ từ $C$ bằng 6. Diện tích $\f{1}{2}*8*6=24$.
?= Cước gọi quốc tế: phút đầu 9 nghìn đồng, mỗi phút sau 6 nghìn đồng. Trả 45 nghìn đồng thì đã gọi bao nhiêu phút? :: 7 :: phút
= $9+6(x-1)=45$, $6(x-1)=36$, $x=7$.
?= Có bao nhiêu điểm có tọa độ nguyên thuộc đồ thị của hàm số $y=\f{4}{x}$? :: 6
= $x$ phải là ước của 4: $±1$; $±2$; $±4$. Mỗi giá trị cho một điểm, có 6 điểm.
?! Một bể có 600 lít nước, mỗi phút tháo ra 25 lít.<br>a) Viết công thức tính lượng nước còn lại $y$ (lít) sau $x$ phút.<br>b) Tính lượng nước còn lại sau 10 phút.<br>c) Sau bao lâu thì bể cạn? Từ đó cho biết $x$ nhận giá trị trong khoảng nào.
= a) $y=600-25x$.<br>b) $x=10$: $y=600-250=350$ (lít).<br>c) $600-25x=0$, $x=24$. Bể cạn sau 24 phút, nên $0<=x<=24$.
?! Hàm số $y=f(x)$ cho bởi bảng@bang("x|−3|−1|0|2|3","y|2|0|−1|1|3")@a) Viết tập hợp các điểm của đồ thị.<br>b) Vẽ đồ thị của hàm số.
= a) Đồ thị gồm 5 điểm $(-3;2)$, $(-1;0)$, $(0;-1)$, $(2;1)$, $(3;3)$.<br>b) Đồ thị chỉ gồm 5 điểm riêng lẻ, không nối lại:@oxy(-4,4,-2,4,(),[(-3,2,""),(-1,0,""),(0,-1,""),(2,1,""),(3,3,"")])@
?! Cho hàm số $f(x)=3x-2$.<br>a) Chứng tỏ $f(a+1)-f(a)=3$ với mọi số $a$.<br>b) Dùng kết quả trên để tính $f(21)$, biết $f(20)=58$.
= a) $f(a+1)=3(a+1)-2=3a+1$; $f(a)=3a-2$. Hiệu bằng $3a+1-(3a-2)=3$.<br>b) $f(21)=f(20)+3=61$.
== nc 55
? Cho hàm số $f(x)=ax^3+bx+1$ có $f(2)=9$. Giá trị $f(-2)$ bằng
> $-7$ | $-9$ | $9$ | $7$
= $f(2)=8a+2b+1=9$ nên $8a+2b=8$. $f(-2)=-(8a+2b)+1=-8+1=-7$.
? Bảng giá cho thuê xe đạp: 1 giờ đầu 20 nghìn đồng, mỗi giờ tiếp theo 12 nghìn đồng, tối đa 80 nghìn đồng một ngày. Thuê 7 giờ phải trả (nghìn đồng)
> $80$ | $92$ | $104$ | $84$
= Tính theo giờ: $20+6*12=92$, vượt mức tối đa nên chỉ trả $80$.
? Hình chữ nhật có chu vi 20 cm, một cạnh $x$ (cm). Diện tích $y$ (cm²) là hàm số
> $y=10x-x^2$ | $y=20x-x^2$ | $y=x^2+10x$ | $y=10-x$
= Cạnh kia là $10-x$ nên $y=x(10-x)=10x-x^2$.
? Cho $A(1;1)$, $B(5;1)$. Điểm $C$ có tung độ dương và hoành độ bằng 3, diện tích tam giác $ABC$ bằng 8. Tọa độ $C$ là
> $(3;5)$ | $(3;4)$ | $(3;8)$ | $(3;3)$
= $AB=4$ nên chiều cao là $8*2:4=4$. Tung độ của $C$ là $1+4=5$ (tung độ $1-4=-3$ bị loại). Vậy $C(3;5)$.
? Cho hàm số $f(x)=\f{1}{x(x+1)}$. Tổng $f(1)+f(2)+...+f(9)$ bằng
> $\f{9}{10}$ | $\f{1}{90}$ | $1$ | $\f{10}{11}$
= $f(x)=\f{1}{x}-\f{1}{x+1}$ nên tổng bằng $1-\f{1}{10}=\f{9}{10}$.
? Giá cước taxi $y$ (nghìn đồng) khi đi $x$ km: $y=12x$ nếu $x<=10$; $y=120+10(x-10)$ nếu $x>10$. Đi hết 200 nghìn đồng thì $x$ bằng
> $18$ | $20$ | $16,7$ | $28$
= Vì $200>120$ nên $x>10$: $120+10(x-10)=200$, $x-10=8$, $x=18$.
? Trong mặt phẳng tọa độ, có bao nhiêu điểm $M(x;y)$ với $x$, $y$ là số tự nhiên thuộc đồ thị của hàm số $y=7-2x$?
> $4$ | $3$ | $7$ | $8$
= $x=0;1;2;3$ cho $y=7;5;3;1$; với $x>=4$ thì $y<0$. Có $4$ điểm.
? Cho $f(x)=2x+a$ và $g(x)=ax+2$. Biết $f(3)=g(3)$. Giá trị của $a$ là
> $2$ | $-2$ | $3$ | $1$
= $6+a=3a+2$, $2a=4$, $a=2$.
?? Hai người đi cùng đường. Quãng đường (km) sau $t$ giờ của người I là $s=12t$, của người II là $s=4t+16$.
- Lúc đầu hai người ở cùng một vị trí. :: Với $t=0$: người I ở 0 km, người II ở 16 km.
+ Mỗi giờ người I đi nhanh hơn người II 8 km. :: Tốc độ 12 km/h và 4 km/h.
+ Người I đuổi kịp người II sau 2 giờ. :: $12t=4t+16$, $t=2$.
- Sau 3 giờ người II vẫn đi trước người I. :: Người I: 36 km, người II: 28 km.
?? Cho hàm số $y=f(x)=(m-1)x+2$ với $m$ là số đã cho.
+ Đồ thị của hàm số luôn đi qua điểm $(0;2)$. :: $f(0)=2$ với mọi $m$.
+ Nếu đồ thị đi qua $(1;5)$ thì $m=4$. :: $m-1+2=5$, $m=4$.
- Khi $m=1$ thì $f(x)=0$ với mọi $x$. :: Khi $m=1$ thì $f(x)=2$ với mọi $x$.
- Khi $m=3$ thì $f(-1)=4$. :: $f(-1)=2*(-1)+2=0$.
?= Cho hàm số $f(x)$ thỏa mãn $f(x+1)=f(x)+4$ với mọi $x$ và $f(1)=3$. Tính $f(50)$. :: 199
= $f(50)=f(1)+49*4=3+196=199$.
?= Cho bốn điểm $A(0;2)$, $B(6;2)$, $C(4;5)$, $D(1;5)$. Tính diện tích hình thang $ABCD$ (đơn vị diện tích). :: 13,5
= Hai đáy $AB=6$, $DC=3$, chiều cao $5-2=3$. Diện tích $\f{(6+3)*3}{2}=13,5$.
?= Hàm số $f(x)=ax^2+1$ có $f(2)=13$. Tính $f(-3)$. :: 28
= $4a+1=13$, $a=3$. $f(-3)=3*9+1=28$.
?! Một cửa hàng in áo đồng phục tính: dưới 30 áo giá 120 nghìn đồng/áo; từ 30 áo trở lên giá 100 nghìn đồng/áo. Gọi $y$ (nghìn đồng) là tiền in $x$ áo.<br>a) Viết công thức tính $y$ theo $x$ trong mỗi trường hợp.<br>b) Lớp 8C cần 27 áo. Nên đặt 27 áo hay 30 áo thì trả ít tiền hơn?
= a) $y=120x$ nếu $x<30$; $y=100x$ nếu $x>=30$.<br>b) Đặt 27 áo: $120*27=3240$ (nghìn đồng). Đặt 30 áo: $100*30=3000$ (nghìn đồng). Đặt 30 áo trả ít hơn 240 nghìn đồng, lại dư 3 áo.
?! Trong mặt phẳng tọa độ cho $A(-2;-1)$, $B(4;-1)$, $C(4;3)$.<br>a) Tam giác $ABC$ là tam giác gì? Tính diện tích.<br>b) Tìm điểm $D$ để $ABCD$ là hình chữ nhật.<br>c) Tìm tọa độ giao điểm hai đường chéo của hình chữ nhật đó.
= a) $AB$ song song với $Ox$, $BC$ song song với $Oy$ nên tam giác vuông tại $B$. $AB=6$, $BC=4$, diện tích $\f{1}{2}*6*4=12$.<br>b) $D(-2;3)$.<br>c) Giao điểm là trung điểm của $AC$, nằm chính giữa: hoành độ $\f{-2+4}{2}=1$, tung độ $\f{-1+3}{2}=1$. Giao điểm là $(1;1)$.
?! Cho hàm số $f(x)=\f{2x}{x^2+1}$.<br>a) Tính $f(1)$, $f(-1)$, $f(2)$, $f(\f{1}{2})$.<br>b) Chứng tỏ $f(-x)=-f(x)$ với mọi $x$.<br>c) Chứng tỏ $f(x)<=1$ với mọi $x$.
= a) $f(1)=1$; $f(-1)=-1$; $f(2)=\f{4}{5}$; $f(\f{1}{2})=1:\f{5}{4}=\f{4}{5}$.<br>b) $f(-x)=\f{-2x}{(-x)^2+1}=-\f{2x}{x^2+1}=-f(x)$.<br>c) $1-f(x)=\f{x^2+1-2x}{x^2+1}=\f{(x-1)^2}{x^2+1}>=0$ nên $f(x)<=1$.
?! Một tấm bìa hình vuông cạnh 12 cm. Cắt ở mỗi góc một hình vuông cạnh $x$ (cm) rồi gập thành hộp không nắp.<br>a) Viết công thức tính thể tích $V$ (cm³) của hộp theo $x$, cho biết $x$ nhận giá trị trong khoảng nào.<br>b) Lập bảng giá trị của $V$ với $x=1;2;3;4$. Trong các giá trị này, $x$ bằng bao nhiêu thì hộp lớn nhất?
= a) Đáy hộp là hình vuông cạnh $12-2x$, chiều cao $x$: $V=x(12-2x)^2$, với $0<x<6$.<br>b) $V(1)=100$; $V(2)=2*64=128$; $V(3)=3*36=108$; $V(4)=4*16=64$. Hộp lớn nhất khi $x=2$.
""")
