from t8 import doc
KEY, PHIEU, BAI_TAP = doc(28, r"""
== I. Hình thành kiến thức
# c kn Hoạt động 1. Hàm số bậc nhất
Một ô tô cách trung tâm thành phố 5 km, chạy ra xa trung tâm với tốc độ 60 km/h.
| a) Sau $t$ giờ, ô tô cách trung tâm $d=$ [[60t + 5|5t + 60|65t]] (km).
| b) $d$ là hàm số của $t$, có dạng $y=ax+b$ với $a=$ [[60|5|65]] và $b=$ [[5|60|0]].
! Ghi nhớ: hàm số bậc nhất là hàm số cho bởi công thức $y=ax+b$, trong đó $a$, $b$ là các số cho trước và $a!=0$.
# c nb Hoạt động 2. Nhận biết hàm số bậc nhất
Chọn hệ số $a$, $b$ hoặc cho biết không phải hàm số bậc nhất.
- a) $y=-3x+2$ :: [[a = −3, b = 2|a = 2, b = −3|Không phải bậc nhất]]
- b) $y=\f{x}{2}$ :: [[a = 1/2, b = 0|a = 2, b = 0|Không phải bậc nhất]]
- c) $y=x^2+1$ :: [[Không phải bậc nhất|a = 1, b = 1]]
- d) $y=7-x$ :: [[a = −1, b = 7|a = 7, b = −1|a = 1, b = 7]]
- e) $y=0x+4$ :: [[Không phải bậc nhất|a = 0, b = 4]]
# c dt Hoạt động 3. Đồ thị của hàm số bậc nhất
Xét hàm số $y=2x-1$.
| a) Lập bảng: khi $x=-1$ thì $y=$ [[−3|1|−1]]; khi $x=0$ thì $y=$ [[−1|1|2]]; khi $x=1$ thì $y=$ [[1|3|−1]]; khi $x=2$ thì $y=$ [[3|4|5]].
| b) Biểu diễn bốn điểm trên mặt phẳng tọa độ, ta thấy chúng cùng nằm trên một [[đường thẳng|đường cong|đường tròn]].@oxy(-3,4,-4,4,[(2,-1,"y = 2x − 1")],[(-1,-3,""),(0,-1,""),(1,1,""),(2,3,"")],28,True,False)@
! Ghi nhớ: đồ thị của hàm số $y=ax+b$ ($a!=0$) là một đường thẳng. Khi $b=0$, đường thẳng $y=ax$ đi qua gốc tọa độ $O$.
# c ve Hoạt động 4. Cách vẽ đồ thị
Vẽ đồ thị của hàm số $y=-2x+4$.
| Bước 1. Cho $x=0$ thì $y=$ [[4|−2|2]], được điểm $P$ trên trục [[Oy|Ox]].
| Bước 2. Cho $y=0$ thì $x=$ [[2|−2|4]], được điểm $Q$ trên trục [[Ox|Oy]].
| Bước 3. Vẽ đường thẳng đi qua $P(0;4)$ và $Q(2;0)$.@oxy(-2,4,-2,5,[(-2,4,"")],[(0,4,"P"),(2,0,"Q")],28)@
! Với hàm số $y=ax$, em lấy điểm $O(0;0)$ và điểm $A(1;a)$.
== II. Luyện tập
# c b1 Bài 1. Giao điểm với hai trục
Tìm giao điểm của mỗi đồ thị với trục tọa độ.
- a) $y=x+3$ cắt trục $Oy$ tại :: [[(0; 3)|(3; 0)|(0; −3)]]
- b) $y=x+3$ cắt trục $Ox$ tại :: [[(−3; 0)|(3; 0)|(0; 3)]]
- c) $y=-4x+8$ cắt trục $Ox$ tại :: [[(2; 0)|(8; 0)|(−2; 0)]]
- d) $y=-4x+8$ cắt trục $Oy$ tại :: [[(0; 8)|(0; 2)|(8; 0)]]
# v b2 Bài 2. Vẽ đồ thị
Vẽ ra giấy đồ thị của hai hàm số $y=3x$ và $y=-x+4$ trên cùng một mặt phẳng tọa độ. Em ghi các điểm đã dùng và đọc tọa độ giao điểm của hai đồ thị.
> Đồ thị $y=3x$ đi qua $O(0;0)$ và $A(1;3)$. Đồ thị $y=-x+4$ đi qua $(0;4)$ và $(4;0)$.@oxy(-2,5,-2,5,[(3,0,"y = 3x"),(-1,4,"y = −x + 4")],[(1,3,"A")],28)@Hai đồ thị cắt nhau tại $A(1;3)$.
# v b3 Bài 3. Tìm hàm số
Tìm hàm số bậc nhất $y=ax+2$, biết đồ thị của nó đi qua điểm $M(3;-4)$.
> Thay $x=3$, $y=-4$: $3a+2=-4$, $3a=-6$, $a=-2$.<br>Hàm số cần tìm là $y=-2x+2$.
== III. Vận dụng
# v vd Bài 4. Tiền nước uống của lớp
Lớp 8A có quỹ 900 nghìn đồng, mỗi tuần mua nước uống hết 50 nghìn đồng. Gọi $y$ (nghìn đồng) là số tiền còn lại sau $x$ tuần.<br>a) Viết công thức tính $y$ theo $x$. Đây có phải là hàm số bậc nhất không?<br>b) Sau 12 tuần quỹ còn bao nhiêu?<br>c) Sau bao nhiêu tuần thì quỹ còn 100 nghìn đồng?
> a) $y=900-50x$, là hàm số bậc nhất với $a=-50$, $b=900$.<br>b) Với $x=12$: $y=900-600=300$ (nghìn đồng).<br>c) $900-50x=100$, $50x=800$, $x=16$ (tuần).
""", r"""
== cb 45
? Hàm số nào sau đây là hàm số bậc nhất?
> $y=4x-1$ | $y=x^2$ | $y=\f{3}{x}$ | $y=5$
= $y=4x-1$ có dạng $y=ax+b$ với $a=4!=0$.
? Hệ số $a$, $b$ của hàm số bậc nhất $y=5-3x$ là
> $a=-3$; $b=5$ | $a=5$; $b=-3$ | $a=3$; $b=5$ | $a=-3$; $b=-5$
= Viết lại $y=-3x+5$, ta có $a=-3$; $b=5$.
? Đồ thị của hàm số $y=ax+b$ ($a!=0$) là
> một đường thẳng | một điểm | một đường tròn | một đoạn thẳng
= Đồ thị của hàm số bậc nhất là một đường thẳng.
? Đồ thị của hàm số $y=-5x$ đi qua điểm
> $O(0;0)$ | $(0;-5)$ | $(-5;0)$ | $(1;5)$
= Đồ thị của hàm số $y=ax$ luôn đi qua gốc tọa độ $O(0;0)$.
? Đồ thị của hàm số $y=2x+6$ cắt trục $Oy$ tại điểm
> $(0;6)$ | $(6;0)$ | $(-3;0)$ | $(0;2)$
= Cho $x=0$ được $y=6$, giao điểm là $(0;6)$.
? Đồ thị của hàm số $y=2x+6$ cắt trục $Ox$ tại điểm
> $(-3;0)$ | $(3;0)$ | $(0;6)$ | $(0;-3)$
= Cho $y=0$: $2x+6=0$, $x=-3$. Giao điểm là $(-3;0)$.
? Điểm nào thuộc đồ thị của hàm số $y=3x-4$?
> $(2;2)$ | $(2;-2)$ | $(1;1)$ | $(0;4)$
= Với $x=2$: $y=6-4=2$ nên $(2;2)$ thuộc đồ thị.
? Giá trị của hàm số $y=-x+9$ tại $x=-1$ là
> $10$ | $8$ | $-10$ | $9$
= $y=-(-1)+9=10$.
? Hàm số $y=(m-3)x+1$ là hàm số bậc nhất khi
> $m!=3$ | $m!=0$ | $m=3$ | $m!=-3$
= Hệ số của $x$ phải khác 0: $m-3!=0$, tức là $m!=3$.
? Đường thẳng trong hình là đồ thị của hàm số nào?@oxy(-3,3,-2,4,[(1,2,"")],[(-2,0,""),(0,2,"")],28)@
> $y=x+2$ | $y=x-2$ | $y=-x+2$ | $y=2x$
= Đường thẳng đi qua $(-2;0)$ và $(0;2)$. Cả hai điểm đều thỏa mãn $y=x+2$.
? Để vẽ đồ thị của hàm số $y=4x$, ngoài gốc $O$ ta có thể lấy thêm điểm
> $(1;4)$ | $(4;1)$ | $(0;4)$ | $(4;0)$
= Cho $x=1$ được $y=4$, điểm $(1;4)$ thuộc đồ thị.
? Tiền điện thoại mỗi tháng gồm 30 nghìn đồng thuê bao và 0,8 nghìn đồng cho mỗi phút gọi. Tiền trả $y$ (nghìn đồng) khi gọi $x$ phút là
> $y=0,8x+30$ | $y=30x+0,8$ | $y=30,8x$ | $y=0,8x-30$
= Tiền gọi $0,8x$ cộng với thuê bao 30: $y=0,8x+30$.
? Hàm số bậc nhất $y=ax+1$ có giá trị bằng 7 khi $x=2$. Hệ số $a$ bằng
> $3$ | $4$ | $6$ | $2$
= $2a+1=7$, $a=3$.
? Hàm số $y=2(x-1)+3$ viết dưới dạng $y=ax+b$ là
> $y=2x+1$ | $y=2x+2$ | $y=2x+5$ | $y=2x-1$
= $2(x-1)+3=2x-2+3=2x+1$.
?? Cho hàm số $y=-x+4$.
+ Đây là hàm số bậc nhất có $a=-1$, $b=4$. :: So với dạng $y=ax+b$.
- Đồ thị cắt trục $Ox$ tại $(-4;0)$. :: $-x+4=0$ khi $x=4$, giao điểm là $(4;0)$.
+ Điểm $(1;3)$ thuộc đồ thị. :: Với $x=1$: $y=-1+4=3$.
- Đồ thị đi qua gốc tọa độ. :: Với $x=0$ thì $y=4$, khác 0.
?? Mỗi khẳng định sau đúng hay sai?
+ Hàm số $y=\f{2}{3}x$ là hàm số bậc nhất. :: $a=\f{2}{3}$, $b=0$.
- Hàm số $y=\f{2}{3x}$ là hàm số bậc nhất. :: Biến $x$ ở mẫu nên không có dạng $y=ax+b$.
- Đồ thị của hàm số $y=3x+2$ đi qua gốc tọa độ. :: $b=2!=0$ nên đồ thị cắt $Oy$ tại $(0;2)$.
+ Muốn vẽ đồ thị của hàm số bậc nhất chỉ cần xác định hai điểm phân biệt thuộc đồ thị. :: Qua hai điểm phân biệt có một và chỉ một đường thẳng.
?= Cho hàm số $y=7x-15$. Tính giá trị của $y$ khi $x=4$. :: 13
= $y=7*4-15=13$.
?= Đồ thị của hàm số $y=5x-20$ cắt trục $Ox$ tại điểm có hoành độ bằng bao nhiêu? :: 4
= $5x-20=0$, $x=4$.
?= Tìm $b$ để đồ thị của hàm số $y=2x+b$ đi qua điểm $A(3;1)$. :: −5
= $1=2*3+b$, suy ra $b=-5$.
?= Cho hàm số $y=-2x+11$. Tìm $x$ để $y=3$. :: 4
= $-2x+11=3$, $-2x=-8$, $x=4$.
?! Cho hàm số $y=2x-4$.<br>a) Xác định hệ số $a$, $b$.<br>b) Tìm giao điểm của đồ thị với hai trục tọa độ.<br>c) Vẽ đồ thị của hàm số.
= a) $a=2$, $b=-4$.<br>b) Cho $x=0$ thì $y=-4$, giao với $Oy$ là $(0;-4)$. Cho $y=0$ thì $x=2$, giao với $Ox$ là $(2;0)$.<br>c) @oxy(-2,5,-5,4,[(2,-4,"y = 2x − 4")],[(0,-4,""),(2,0,"")],26)@
?! Vẽ đồ thị của hàm số $y=-\f{1}{2}x$. Các điểm $A(4;-2)$, $B(-2;-1)$ có thuộc đồ thị không?
= Đồ thị đi qua $O(0;0)$ và $(2;-1)$.@oxy(-4,5,-3,3,[(-0.5,0,"")],[(2,-1,""),(4,-2,"A")],26)@Với $x=4$: $y=-2$ nên $A$ thuộc đồ thị. Với $x=-2$: $y=1!=-1$ nên $B$ không thuộc đồ thị.
?! Một cây tre non cao 1,5 m, mỗi ngày cao thêm 0,4 m.<br>a) Viết công thức tính chiều cao $h$ (m) của cây sau $x$ ngày.<br>b) Sau 10 ngày cây cao bao nhiêu? Sau bao nhiêu ngày cây cao 7,5 m?
= a) $h=0,4x+1,5$.<br>b) $x=10$: $h=4+1,5=5,5$ (m). $0,4x+1,5=7,5$, $0,4x=6$, $x=15$ (ngày).
== lt 50
? Hàm số $y=(2m-4)x+m$ có đồ thị đi qua gốc tọa độ khi
> $m=0$ | $m=2$ | $m=-2$ | $m=4$
= Thay $x=0$, $y=0$ được $m=0$. Khi đó hàm số là $y=-4x$.
? Đồ thị của hàm số $y=ax+5$ cắt trục $Ox$ tại điểm có hoành độ bằng 2. Hệ số $a$ bằng
> $-2,5$ | $2,5$ | $-5$ | $10$
= $2a+5=0$, $a=-2,5$.
? Giao điểm của hai đường thẳng $y=x+1$ và $y=3x-5$ là
> $(3;4)$ | $(4;3)$ | $(2;3)$ | $(3;2)$
= $x+1=3x-5$, $x=3$, khi đó $y=4$. Giao điểm là $(3;4)$.
? Đường thẳng $y=-3x+6$ cùng hai trục tọa độ tạo thành tam giác có diện tích
> $6$ | $12$ | $18$ | $3$
= Giao điểm với hai trục là $(2;0)$ và $(0;6)$. Diện tích $\f{1}{2}*2*6=6$.
? Hàm số bậc nhất có đồ thị đi qua $(0;-3)$ và $(1;2)$ là
> $y=5x-3$ | $y=-x-3$ | $y=-3x+5$ | $y=5x+3$
= Đi qua $(0;-3)$ nên $b=-3$. Thay $(1;2)$: $a-3=2$, $a=5$. Hàm số $y=5x-3$.
? Ba điểm $A(0;1)$, $B(1;3)$, $C(2;m)$ thẳng hàng khi
> $m=5$ | $m=4$ | $m=6$ | $m=3$
= Đường thẳng qua $A$, $B$ là $y=2x+1$. Thay $x=2$ được $m=5$.
? Nhiệt độ ở mặt đất là 28 °C, cứ lên cao 1 km thì giảm 6 °C. Nhiệt độ $T$ (°C) ở độ cao $h$ (km) là
> $T=28-6h$ | $T=28+6h$ | $T=6h-28$ | $T=22h$
= Lên cao $h$ km giảm $6h$ °C: $T=28-6h$.
? Đường thẳng đi qua $A(0;2)$ và song song với trục $Ox$ gồm các điểm có
> tung độ bằng 2 | hoành độ bằng 2 | tổng hai tọa độ bằng 2 | tung độ bằng hoành độ
= Mọi điểm trên đường thẳng đó đều có tung độ bằng 2. Đây là đồ thị của $y=2$, không phải hàm số bậc nhất.
? Đồ thị hàm số $y=2x+b$ cắt đường thẳng $y=-x+4$ tại điểm có hoành độ bằng 1. Giá trị của $b$ là
> $1$ | $3$ | $2$ | $-1$
= Giao điểm có $x=1$, $y=-1+4=3$. Thay vào: $2+b=3$, $b=1$.
? Hình nào là đồ thị của hàm số $y=-x+1$?
> @oxy(-2,3,-2,3,[(-1,1,"")],(),20)@ | @oxy(-2,3,-2,3,[(1,1,"")],(),20)@ | @oxy(-2,3,-2,3,[(-1,-1,"")],(),20)@ | @oxy(-2,3,-2,3,[(1,-1,"")],(),20)@
= Đồ thị $y=-x+1$ đi qua $(0;1)$ và $(1;0)$.
?? Cho hàm số $y=(m+1)x-4$ với $m$ là số đã cho.
+ Hàm số là hàm số bậc nhất khi $m!=-1$. :: $m+1!=0$ khi $m!=-1$.
- Khi $m=1$, đồ thị đi qua $(3;-2)$. :: $m=1$: $y=2x-4$, với $x=3$ thì $y=2$.
+ Đồ thị luôn đi qua điểm $(0;-4)$. :: Với $x=0$ thì $y=-4$ với mọi $m$.
- Đồ thị đi qua $(2;0)$ khi $m=3$. :: $2(m+1)-4=0$, $m=1$.
?? Hai bể nước. Bể A có 100 lít, mỗi phút chảy thêm 5 lít. Bể B có 220 lít, mỗi phút chảy ra 3 lít. Gọi $x$ là số phút.
+ Lượng nước bể A là $y=5x+100$. :: Mỗi phút thêm 5 lít.
- Lượng nước bể B là $y=3x+220$. :: Nước chảy ra nên $y=-3x+220$.
+ Sau 15 phút hai bể có lượng nước bằng nhau. :: $5x+100=-3x+220$, $8x=120$, $x=15$.
- Khi bằng nhau, mỗi bể có 165 lít. :: $5*15+100=175$ lít.
?= Hàm số bậc nhất $y=ax+b$ có đồ thị đi qua $(0;7)$ và $(3;1)$. Tính $a+b$. :: 5
= $b=7$; $3a+7=1$, $a=-2$. Vậy $a+b=5$.
?= Đường thẳng $y=2x+8$ cắt hai trục tại $A$ và $B$. Tính diện tích tam giác $OAB$. :: 16
= Giao với $Ox$ là $(-4;0)$, với $Oy$ là $(0;8)$. Diện tích $\f{1}{2}*4*8=16$.
?= Hai đường thẳng $y=x+2$ và $y=-2x+8$ cắt nhau tại điểm có tung độ bằng bao nhiêu? :: 4
= $x+2=-2x+8$, $3x=6$, $x=2$. Tung độ là $2+2=4$.
?= Lò xo dài 12 cm khi chưa treo vật, treo thêm mỗi 1 kg thì dài thêm 1,5 cm. Lò xo dài 18 cm khi treo vật nặng bao nhiêu kilôgam? :: 4 :: kg
= $12+1,5x=18$, $1,5x=6$, $x=4$.
?! Cho hai hàm số $y=x-1$ và $y=-2x+5$.<br>a) Vẽ hai đồ thị trên cùng một mặt phẳng tọa độ.<br>b) Tìm tọa độ giao điểm bằng phép tính và so với hình vẽ.
= a) $y=x-1$ đi qua $(0;-1)$ và $(1;0)$; $y=-2x+5$ đi qua $(0;5)$ và $(2,5;0)$.@oxy(-2,5,-3,6,[(1,-1,"y = x − 1"),(-2,5,"y = −2x + 5")],[(2,1,"M")],26)@b) $x-1=-2x+5$, $3x=6$, $x=2$, $y=1$. Giao điểm là $M(2;1)$, đúng như hình vẽ.
?! Tìm hàm số bậc nhất $y=ax+b$ biết đồ thị:<br>a) đi qua gốc tọa độ và điểm $(2;-6)$;<br>b) cắt trục $Oy$ tại điểm có tung độ $-3$ và đi qua điểm $(2;5)$.
= a) $b=0$, $2a=-6$, $a=-3$. Hàm số $y=-3x$.<br>b) $b=-3$, $2a-3=5$, $a=4$. Hàm số $y=4x-3$.
?! Hai cửa hàng cho thuê truyện. Cửa hàng A: làm thẻ 20 nghìn đồng, mỗi quyển 2 nghìn đồng. Cửa hàng B: không cần thẻ, mỗi quyển 4 nghìn đồng.<br>a) Viết hàm số biểu thị số tiền thuê $x$ quyển ở mỗi cửa hàng.<br>b) Thuê bao nhiêu quyển thì số tiền ở hai cửa hàng bằng nhau?<br>c) Minh định thuê 15 quyển thì nên chọn cửa hàng nào?
= a) Cửa hàng A: $y=2x+20$. Cửa hàng B: $y=4x$ (nghìn đồng).<br>b) $2x+20=4x$, $x=10$ (quyển).<br>c) Với $x=15$: A hết $2*15+20=50$, B hết $4*15=60$ (nghìn đồng). Minh nên chọn cửa hàng A.
== nc 55
? Ba đường thẳng $y=x+2$, $y=2x+1$ và $y=mx-3$ cùng đi qua một điểm khi
> $m=6$ | $m=4$ | $m=3$ | $m=0$
= $x+2=2x+1$ cho $x=1$, $y=3$. Thay vào $y=mx-3$: $m-3=3$, $m=6$.
? Với mọi giá trị của $m$, đồ thị của hàm số $y=mx-2m+3$ luôn đi qua điểm
> $(2;3)$ | $(-2;3)$ | $(3;2)$ | $(2;-3)$
= $y=m(x-2)+3$. Khi $x=2$ thì $y=3$ với mọi $m$, nên đồ thị luôn đi qua $(2;3)$.
? Đường thẳng $y=x+b$ ($b>0$) cùng hai trục tạo thành tam giác có diện tích bằng 8. Giá trị của $b$ là
> $4$ | $8$ | $16$ | $2$
= Hai giao điểm là $(-b;0)$ và $(0;b)$. Diện tích $\f{b*b}{2}=8$, $b^2=16$, $b=4$ (vì $b>0$).
? Tam giác tạo bởi ba đường thẳng $y=x$, $y=-x$ và $y=4$ có diện tích
> $16$ | $8$ | $32$ | $4$
= Ba đỉnh là $O$, $(4;4)$, $(-4;4)$. Đáy dài 8, chiều cao 4, diện tích $\f{1}{2}*8*4=16$.
? Hàm số bậc nhất $f(x)$ có $f(1)=5$ và $f(3)=11$. Giá trị $f(10)$ bằng
> $32$ | $30$ | $35$ | $29$
= $f(x)=ax+b$: từ $x=1$ đến $x=3$ hàm số tăng 6 nên $2a=6$, $a=3$, $b=2$. $f(10)=30+2=32$.
? Để nấu cơm cho $x$ người, bếp ăn cần $0,15x+1$ (kg gạo). Nếu thêm 20 người thì cần thêm số kilôgam gạo là
> $3$ | $4$ | $20$ | $1,5$
= $0,15(x+20)+1-(0,15x+1)=0,15*20=3$.
? Điểm $M$ nằm trên đường thẳng $y=3x-1$ và có tung độ gấp đôi hoành độ. Tọa độ $M$ là
> $(1;2)$ | $(2;4)$ | $(2;5)$ | $(1;3)$
= $3x-1=2x$, $x=1$, $y=2$. Vậy $M(1;2)$.
? Một cửa hàng bán áo: nếu giá 200 nghìn đồng thì bán được 100 áo/tháng, mỗi lần tăng giá 10 nghìn đồng thì bán ít đi 5 áo. Gọi $x$ (nghìn đồng) là giá bán, số áo bán được $y$ là
> $y=200-0,5x$ | $y=100-0,5x$ | $y=200-5x$ | $y=100-5x$
= Tăng $x-200$ nghìn đồng thì bán ít đi $\f{x-200}{10}*5=0,5(x-200)$ áo. $y=100-0,5(x-200)=200-0,5x$.
?? Cho đường thẳng $d$: $y=-\f{4}{3}x+4$, cắt $Ox$ tại $A$, cắt $Oy$ tại $B$.
+ $A(3;0)$ và $B(0;4)$. :: $-\f{4}{3}x+4=0$ khi $x=3$; với $x=0$ thì $y=4$.
- Diện tích tam giác $OAB$ bằng 12. :: $\f{1}{2}*3*4=6$.
+ Điểm $(6;-4)$ thuộc $d$. :: $-\f{4}{3}*6+4=-8+4=-4$.
- Điểm có tung độ bằng 8 trên $d$ có hoành độ bằng 3. :: $-\f{4}{3}x+4=8$, $x=-3$.
?? Một bình chứa nước bị rò. Lượng nước còn lại (lít) là hàm số bậc nhất của thời gian $x$ (giờ). Sau 2 giờ còn 34 lít, sau 5 giờ còn 25 lít.
+ Mỗi giờ bình mất 3 lít nước. :: $(34-25):(5-2)=3$.
- Lúc đầu bình có 34 lít. :: Lúc đầu có $34+2*3=40$ lít.
+ Hàm số là $y=40-3x$. :: Ban đầu 40 lít, mỗi giờ mất 3 lít.
- Bình cạn sau 12 giờ. :: $40-3x=0$, $x=\f{40}{3}$, hơn 13 giờ.
?= Tìm $m$ để hai đường thẳng $y=2x+3$ và $y=5x+m$ cắt nhau tại một điểm trên trục $Ox$. :: 7,5
= $2x+3=0$ cho $x=-1,5$. Thay vào: $5*(-1,5)+m=0$, $m=7,5$.
?= Đường thẳng $y=(m-1)x+6$ ($m>1$) cùng hai trục tạo thành tam giác có diện tích bằng 9. Tìm $m$. :: 3
= Giao điểm với $Ox$ có khoảng cách đến $O$ là $\f{6}{m-1}$. Diện tích $\f{1}{2}*6*\f{6}{m-1}=9$, $m-1=2$, $m=3$.
?= Độ F là hàm số bậc nhất của độ C: 0 °C ứng với 32 °F, 100 °C ứng với 212 °F. Nhiệt độ 77 °F ứng với bao nhiêu độ C? :: 25 :: °C
= $F=1,8C+32$. $1,8C+32=77$, $1,8C=45$, $C=25$.
?! Cho hàm số $y=(m-2)x+m+1$.<br>a) Tìm $m$ để hàm số là hàm số bậc nhất.<br>b) Tìm $m$ để đồ thị cắt trục $Oy$ tại điểm có tung độ bằng 4. Vẽ đồ thị với $m$ tìm được.<br>c) Tìm điểm mà đồ thị luôn đi qua với mọi $m$.
= a) $m!=2$.<br>b) $m+1=4$, $m=3$, hàm số $y=x+4$, đi qua $(0;4)$ và $(-4;0)$.@oxy(-5,2,-1,6,[(1,4,"")],[(0,4,""),(-4,0,"")],26)@c) $y=m(x+1)-2x+1$. Với $x=-1$ thì $y=3$ với mọi $m$. Điểm cố định là $(-1;3)$.
?! Cho ba đường thẳng $y=x+3$; $y=-x+3$; $y=-1$.<br>a) Tìm tọa độ các giao điểm của từng cặp đường thẳng.<br>b) Tính diện tích tam giác tạo bởi ba đường thẳng đó.
= a) $x+3=-x+3$ cho $x=0$, $y=3$: $A(0;3)$.<br>$x+3=-1$ cho $x=-4$: $B(-4;-1)$. &nbsp; $-x+3=-1$ cho $x=4$: $C(4;-1)$.<br>b) Đáy $BC=8$, chiều cao hạ từ $A$ là $3-(-1)=4$. Diện tích $\f{1}{2}*8*4=16$.@oxy(-5,5,-2,4,[(1,3,""),(-1,3,""),(0,-1,"")],[(0,3,"A"),(-4,-1,"B"),(4,-1,"C")],24,True,False)@
?! Bảng cho biết nhu cầu nước uống (lít) của một người theo số giờ tập thể thao:@bang("Số giờ x|0|1|2|3","Lượng nước y (lít)|2|2,6|3,2|3,8")@a) Chứng tỏ các số liệu phù hợp với một hàm số bậc nhất và viết công thức.<br>b) Nếu tập 1 giờ 30 phút thì cần uống bao nhiêu lít nước?
= a) Mỗi giờ tăng đều 0,6 lít, lúc đầu là 2 lít nên $y=0,6x+2$. Thử lại: $x=3$ được $y=3,8$, đúng.<br>b) $x=1,5$: $y=0,6*1,5+2=2,9$ (lít).
?! Một người đi bộ từ nhà đến trạm xe buýt cách nhà 2 km với tốc độ 4 km/h, sau đó lên xe buýt ngay, xe chạy 30 km/h.<br>a) Viết công thức tính khoảng cách $y$ (km) từ người đó đến nhà sau khi lên xe $x$ giờ (xe chạy thẳng ra xa nhà).<br>b) Người đó cách nhà 14 km sau bao nhiêu phút kể từ khi rời nhà?
= a) $y=30x+2$.<br>b) $30x+2=14$, $x=0,4$ giờ, tức là 24 phút đi xe. Thời gian đi bộ: $2:4=0,5$ giờ, tức là 30 phút. Tổng cộng $30+24=54$ phút.
""")
