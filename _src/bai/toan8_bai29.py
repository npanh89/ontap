from t8 import doc
KEY, PHIEU, BAI_TAP = doc(29, r"""
== I. Hình thành kiến thức
# c hs Hoạt động 1. Hệ số góc của đường thẳng
Trong đường thẳng $y=ax+b$ ($a!=0$), số $a$ gọi là hệ số góc của đường thẳng.
- a) $y=3x-5$ có hệ số góc :: [[3|−5|5]]
- b) $y=-x+2$ có hệ số góc :: [[−1|1|2]]
- c) $y=4-\f{1}{2}x$ có hệ số góc :: [[−1/2|4|1/2]]
- d) $y=\f{3x}{4}$ có hệ số góc :: [[3/4|3|4/3]]
# c go Hoạt động 2. Hệ số góc và góc tạo với trục $Ox$
Quan sát hai đường thẳng $y=x+1$ và $y=-x+3$.@oxy(-3,4,-2,4,[(1,1,"y = x + 1"),(-1,3,"y = −x + 3")],(),28)@
| a) Đường thẳng $y=x+1$ có hệ số góc [[dương|âm]], đi [[lên|xuống]] từ trái sang phải, góc tạo với trục $Ox$ là góc [[nhọn|tù|vuông]].
| b) Đường thẳng $y=-x+3$ có hệ số góc [[âm|dương]], đi [[xuống|lên]] từ trái sang phải, góc tạo với trục $Ox$ là góc [[tù|nhọn|vuông]].
! Gọi $A$ là giao điểm của đường thẳng $y=ax+b$ với trục $Ox$, $T$ là một điểm thuộc đường thẳng và có tung độ dương. Góc $xAT$ gọi là góc tạo bởi đường thẳng và trục $Ox$.
! Ghi nhớ: $a>0$ thì góc tạo bởi đường thẳng $y=ax+b$ và trục $Ox$ là góc nhọn; $a<0$ thì góc đó là góc tù. Khi $a>0$, $a$ càng lớn thì góc càng lớn.
# c ss Hoạt động 3. Đường thẳng song song, trùng nhau, cắt nhau
Cho hai đường thẳng $y=ax+b$ và $y=a'x+b'$ (với $a$, $a'$ khác 0).@oxy(-3,4,-3,4,[(2,1,"y = 2x + 1"),(2,-2,"y = 2x − 2"),(-1,2,"y = −x + 2")],(),28)@
| a) $y=2x+1$ và $y=2x-2$ có cùng hệ số góc, khác hệ số tự do nên [[song song|cắt nhau|trùng nhau]].
| b) $y=2x+1$ và $y=-x+2$ có hệ số góc khác nhau nên [[cắt nhau|song song|trùng nhau]].
| c) $y=2x+1$ và $y=1+2x$ [[trùng nhau|song song|cắt nhau]].
! Ghi nhớ: song song khi $a=a'$ và $b!=b'$; trùng nhau khi $a=a'$ và $b=b'$; cắt nhau khi $a!=a'$.
# c vt Hoạt động 4. Viết phương trình đường thẳng khi biết hệ số góc
Đường thẳng $d$ có hệ số góc $2$ và đi qua $A(1;5)$.
| a) $d$ có dạng $y=$ [[2x + b|5x + b|x + 2]].
| b) Thay tọa độ $A$: $5=2*1+b$, suy ra $b=$ [[3|7|−3]].
| c) Vậy $d$: $y=$ [[2x + 3|2x + 7|3x + 2]].
== II. Luyện tập
# c b1 Bài 1. Vị trí của hai đường thẳng
Không vẽ hình, hãy cho biết vị trí của từng cặp đường thẳng.
- a) $y=5x+2$ và $y=5x-7$ :: [[Song song|Cắt nhau|Trùng nhau]]
- b) $y=-x+4$ và $y=x+4$ :: [[Cắt nhau|Song song|Trùng nhau]]
- c) $y=3(x-1)$ và $y=3x-3$ :: [[Trùng nhau|Song song|Cắt nhau]]
- d) $y=\f{1}{2}x$ và $y=0,5x+1$ :: [[Song song|Trùng nhau|Cắt nhau]]
# c b2 Bài 2. Tìm giá trị của $m$
Chọn giá trị đúng.
- a) $y=mx+1$ song song với $y=-4x$ :: [[m = −4|m = 4|m ≠ −4]]
- b) $y=(m-1)x+2$ song song với $y=3x-1$ :: [[m = 4|m = 3|m = 2]]
- c) $y=mx+1$ ($m$ khác 0) cắt $y=2x+1$ :: [[m ≠ 2|m = 2|m = 1]]
# v b3 Bài 3. Viết phương trình đường thẳng
Viết phương trình đường thẳng song song với đường thẳng $y=-3x+1$ và đi qua điểm $M(2;-1)$.
> Đường thẳng cần tìm có hệ số góc $-3$ nên có dạng $y=-3x+b$ ($b!=1$).<br>Đi qua $M(2;-1)$: $-1=-3*2+b$, $b=5$ (khác 1, thỏa mãn).<br>Vậy đường thẳng cần tìm là $y=-3x+5$.
== III. Vận dụng
# v vd Bài 4. Dốc nào thoai thoải hơn?
Hai con dốc được mô tả bởi hai đường thẳng $y=0,08x$ và $y=0,12x$ ($x$ là khoảng cách theo phương ngang, $y$ là độ cao, đơn vị mét).<br>a) Đi 50 m theo phương ngang thì mỗi con dốc lên cao bao nhiêu mét?<br>b) Con dốc nào dốc hơn? Hệ số góc cho em biết điều gì?<br>c) Lối đi cho xe lăn cần độ dốc không quá $\f{1}{12}$. Con dốc nào đạt yêu cầu?
> a) $0,08*50=4$ (m) và $0,12*50=6$ (m).<br>b) Con dốc $y=0,12x$ dốc hơn. Hệ số góc dương càng lớn thì đường càng dốc.<br>c) $\f{1}{12}≈0,083$. Chỉ con dốc $y=0,08x$ đạt yêu cầu.
""", r"""
== cb 45
? Hệ số góc của đường thẳng $y=-7x+3$ là
> $-7$ | $3$ | $7$ | $-3$
= Trong $y=ax+b$, hệ số góc là $a$. Ở đây $a=-7$.
? Hệ số góc của đường thẳng $y=5-2x$ là
> $-2$ | $5$ | $2$ | $-5$
= Viết lại $y=-2x+5$, hệ số góc là $-2$.
? Đường thẳng nào sau đây song song với đường thẳng $y=4x-1$?
> $y=4x+3$ | $y=-4x-1$ | $y=x-1$ | $y=4x-1$
= Cùng hệ số góc 4 và khác hệ số tự do: $y=4x+3$.
? Đường thẳng nào tạo với trục $Ox$ một góc nhọn?
> $y=2x-5$ | $y=-2x+5$ | $y=-x$ | $y=1-3x$
= Hệ số góc dương thì góc tạo với $Ox$ là góc nhọn: $y=2x-5$ có $a=2>0$.
? Hai đường thẳng $y=ax+b$ và $y=a'x+b'$ (với $a$, $a'$ khác 0) cắt nhau khi
> $a!=a'$ | $a=a'$ | $b!=b'$ | $b=b'$
= Hai đường thẳng cắt nhau khi hệ số góc khác nhau: $a!=a'$.
? Hai đường thẳng $y=3x+2$ và $y=3x-2$
> song song | cắt nhau | trùng nhau | cùng đi qua gốc tọa độ
= Cùng hệ số góc 3, khác hệ số tự do nên song song.
? Đường thẳng có hệ số góc $6$ và đi qua gốc tọa độ là
> $y=6x$ | $y=x+6$ | $y=6$ | $y=\f{x}{6}$
= Đi qua $O$ nên $b=0$, phương trình là $y=6x$.
? Đường thẳng có hệ số góc $-1$ và cắt trục $Oy$ tại điểm có tung độ $5$ là
> $y=-x+5$ | $y=5x-1$ | $y=x+5$ | $y=-x-5$
= $a=-1$, $b=5$ nên $y=-x+5$.
? Đường thẳng $y=ax+2$ song song với đường thẳng $y=-5x$ khi
> $a=-5$ | $a=5$ | $a!=-5$ | $a=2$
= Hai đường thẳng đã khác hệ số tự do nên chỉ cần $a=-5$.
? Trong các đường thẳng sau, đường nào dốc nhất (tạo với trục $Ox$ góc nhọn lớn nhất)?
> $y=3x$ | $y=x$ | $y=\f{1}{2}x$ | $y=2x+10$
= Hệ số góc dương càng lớn thì góc càng lớn. Lớn nhất là $3$, ứng với $y=3x$.
? Đường thẳng $y=mx+1$ có hệ số góc bằng hệ số góc của đường thẳng $y=\f{2x-1}{3}$ khi
> $m=\f{2}{3}$ | $m=2$ | $m=-\f{1}{3}$ | $m=\f{3}{2}$
= $y=\f{2x-1}{3}=\f{2}{3}x-\f{1}{3}$ nên $m=\f{2}{3}$.
? Hình vẽ là đồ thị của hàm số $y=ax+b$. Khẳng định nào đúng?@oxy(-2,4,-2,4,[(-1,2,"")],(),26)@
> $a<0$ và $b>0$ | $a>0$ và $b>0$ | $a<0$ và $b<0$ | $a>0$ và $b<0$
= Đường thẳng đi xuống từ trái sang phải nên $a<0$; cắt $Oy$ ở phía trên gốc tọa độ nên $b>0$. Vậy $a<0$ và $b>0$.
? Cặp đường thẳng nào sau đây cắt nhau?
> $y=x$ và $y=-x$ | $y=2x$ và $y=2x+1$ | $y=-x+3$ và $y=3-x$ | $y=5x+1$ và $y=5x-1$
= $y=x$ và $y=-x$ có hệ số góc $1$ và $-1$ khác nhau nên cắt nhau.
? Đường thẳng $y=ax$ đi qua điểm $(2;8)$. Hệ số góc là
> $4$ | $\f{1}{4}$ | $16$ | $6$
= $2a=8$ nên $a=4$.
?? Cho đường thẳng $d$: $y=-2x+6$.
+ Hệ số góc của $d$ là $-2$. :: Hệ số của $x$ là $-2$.
- Góc tạo bởi $d$ và trục $Ox$ là góc nhọn. :: $a=-2<0$ nên góc là góc tù.
+ $d$ song song với đường thẳng $y=-2x$. :: Cùng hệ số góc, khác hệ số tự do.
- $d$ song song với đường thẳng $y=6-2x$. :: Đó chính là $d$, hai đường thẳng trùng nhau.
?? Cho ba đường thẳng $d_1$: $y=x+1$; $d_2$: $y=x-4$; $d_3$: $y=3x+1$.
+ $d_1$ và $d_2$ song song. :: Cùng hệ số góc 1, khác hệ số tự do.
+ $d_1$ và $d_3$ cắt nhau tại điểm $(0;1)$. :: Hệ số góc khác nhau và cùng $b=1$.
- $d_2$ và $d_3$ song song. :: Hệ số góc $1$ và $3$ khác nhau nên cắt nhau.
- $d_1$ dốc hơn $d_3$. :: $3>1$ nên $d_3$ dốc hơn.
?= Tìm $m$ để đường thẳng $y=(m+2)x-1$ có hệ số góc bằng 9. :: 7
= $m+2=9$, $m=7$.
?= Tìm $m$ để đường thẳng $y=(3m-1)x+2$ song song với đường thẳng $y=5x$. :: 2
= $3m-1=5$, $m=2$.
?= Đường thẳng $y=ax-3$ đi qua điểm $(4;5)$. Tính hệ số góc $a$. :: 2
= $4a-3=5$, $4a=8$, $a=2$.
?= Đường thẳng song song với $y=4x$ và đi qua $(1;-2)$ có dạng $y=4x+b$. Tìm $b$. :: −6
= $-2=4*1+b$, $b=-6$.
?! Chỉ ra các cặp đường thẳng song song và các cặp đường thẳng cắt nhau trong các đường thẳng:<br>$d_1$: $y=2x-3$; $d_2$: $y=-x+1$; $d_3$: $y=2x+5$; $d_4$: $y=-x$.
= Hệ số góc lần lượt là $2$; $-1$; $2$; $-1$.<br>Song song: $d_1$ và $d_3$; $d_2$ và $d_4$.<br>Cắt nhau: $d_1$ và $d_2$; $d_1$ và $d_4$; $d_3$ và $d_2$; $d_3$ và $d_4$.
?! Viết phương trình đường thẳng:<br>a) có hệ số góc $3$ và cắt trục $Oy$ tại điểm có tung độ $-4$;<br>b) có hệ số góc $-2$ và đi qua điểm $A(1;3)$.
= a) $y=3x-4$.<br>b) $y=-2x+b$, $3=-2+b$, $b=5$. Vậy $y=-2x+5$.
?! Cho đường thẳng $d$: $y=(m-4)x+2$ với $m!=4$.<br>a) Tìm $m$ để góc tạo bởi $d$ và trục $Ox$ là góc nhọn.<br>b) Tìm $m$ để $d$ song song với đường thẳng $y=-x+5$.
= a) Hệ số góc dương: $m-4>0$, tức là $m>4$.<br>b) $m-4=-1$, $m=3$ (hệ số tự do $2!=5$, thỏa mãn).
== lt 50
? Đường thẳng đi qua hai điểm $A(1;2)$ và $B(3;8)$ có hệ số góc là
> $3$ | $2$ | $\f{1}{3}$ | $4$
= Gọi $y=ax+b$: $a+b=2$ và $3a+b=8$, trừ hai vế được $2a=6$, $a=3$.
? Đường thẳng song song với $y=\f{1}{2}x+7$ và đi qua điểm $(4;0)$ là
> $y=\f{1}{2}x-2$ | $y=\f{1}{2}x+2$ | $y=-2x+8$ | $y=\f{1}{2}x-4$
= $y=\f{1}{2}x+b$; $0=2+b$ nên $b=-2$. Vậy $y=\f{1}{2}x-2$.
? Hai đường thẳng $y=(m-1)x+m$ và $y=3x+4$ ($m!=1$) trùng nhau khi
> $m=4$ | $m=3$ | $m=-4$ | không có giá trị nào của $m$
= Cần $m-1=3$ và $m=4$. Cả hai đều cho $m=4$.
? Hai đường thẳng $y=mx+2$ và $y=(2m-3)x-1$ song song khi
> $m=3$ | $m=1$ | $m=-3$ | $m=0$
= $m=2m-3$, $m=3$. Khi đó hai đường thẳng là $y=3x+2$ và $y=3x-1$, song song.
? Hai đường thẳng $y=2x+m$ và $y=-x+5$ cắt nhau tại một điểm trên trục $Oy$ khi
> $m=5$ | $m=-5$ | $m=2$ | $m=0$
= Cùng cắt $Oy$ tại một điểm nên hệ số tự do bằng nhau: $m=5$.
? Đường thẳng $y=ax+b$ có $a>0$, $b<0$ <b>không</b> đi qua điểm nào sau đây?
> $(-1;3)$ | $(5;1)$ | $(0;-2)$ | $(-1;-3)$
= Khi $x=-1$ thì $y=-a+b<0$, nên tung độ không thể là 3. Đường thẳng không đi qua $(-1;3)$.
? Ba điểm $A(1;1)$, $B(2;4)$ và $C(4;c)$ thẳng hàng. Giá trị của $c$ là
> $10$ | $8$ | $7$ | $12$
= Đường thẳng $AB$ có $a+b=1$, $2a+b=4$ nên $a=3$, $b=-2$. $c=3*4-2=10$.
? Đường đi của hai tàu hỏa được biểu diễn bởi $s=45t+10$ và $s=45t+30$ ($t$ tính bằng giờ, $s$ tính bằng km). Khẳng định nào đúng?
> Hai tàu luôn cách nhau 20 km | Hai tàu gặp nhau sau 2 giờ | Tàu thứ hai chạy nhanh hơn | Hai tàu xuất phát cùng một chỗ
= Hai đường thẳng có cùng hệ số góc (cùng tốc độ) nên song song, khoảng cách giữa hai tàu luôn là $30-10=20$ km.
? Giao điểm của $y=3x-2$ với đường thẳng đi qua $O$ và song song với $y=x+9$ là
> $(1;1)$ | $(2;4)$ | $(-1;-5)$ | $(0;0)$
= Đường thẳng qua $O$ song song với $y=x+9$ là $y=x$. $3x-2=x$, $x=1$, $y=1$. Giao điểm là $(1;1)$.
? Đường thẳng trong hình có hệ số góc là@oxy(-2,4,-2,5,[(-2,4,"")],[(0,4,""),(2,0,"")],26,True,False)@
> $-2$ | $2$ | $-\f{1}{2}$ | $4$
= Đường thẳng đi qua $(0;4)$ và $(2;0)$: $b=4$, $2a+4=0$, $a=-2$.
?? Cho hai đường thẳng $d$: $y=(m+1)x+3$ và $d'$: $y=(5-m)x-1$, với $m!=-1$ và $m!=5$.
+ $d$ song song với $d'$ khi $m=2$. :: $m+1=5-m$, $m=2$, hệ số tự do khác nhau.
- $d$ và $d'$ trùng nhau khi $m=2$. :: $3!=-1$ nên không thể trùng nhau.
+ Khi $m=0$, $d$ và $d'$ cắt nhau tại điểm có hoành độ bằng 1. :: $x+3=5x-1$, $x=1$.
- Khi $m=0$, góc tạo bởi $d$ và trục $Ox$ là góc tù. :: $m=0$: $y=x+3$ có $a=1>0$, góc nhọn.
?? Cho đường thẳng $d$ đi qua $A(0;-1)$ và $B(2;3)$.
+ Hệ số tự do $b$ bằng $-1$. :: $A$ nằm trên $Oy$ nên $b=-1$.
+ Hệ số góc của $d$ bằng 2. :: $2a-1=3$, $a=2$.
- $d$ song song với đường thẳng $y=2x-1$. :: $d$ chính là $y=2x-1$, trùng nhau.
- $d$ đi qua điểm $(-1;3)$. :: Với $x=-1$: $y=-2-1=-3$.
?= Đường thẳng đi qua $A(-1;4)$ và $B(2;-5)$ có hệ số góc bằng bao nhiêu? :: −3
= $-a+b=4$ và $2a+b=-5$. Trừ hai vế: $3a=-9$, $a=-3$.
?= Đường thẳng song song với $y=-x+1$ và đi qua $(5;2)$ cắt trục $Ox$ tại điểm có hoành độ bằng bao nhiêu? :: 7
= $y=-x+b$; $2=-5+b$, $b=7$. $-x+7=0$ cho $x=7$.
?= Tìm $m$ để đường thẳng $y=(m-3)x+m+2$ song song với đường thẳng $y=2x+1$. :: 5
= $m-3=2$, $m=5$. Khi đó hệ số tự do là $7!=1$, thỏa mãn.
?= Cho $y=ax+b$ song song với $y=3x-1$ và đi qua giao điểm của $y=x+2$ với trục $Oy$. Tính $a*b$. :: 6
= $a=3$; đi qua $(0;2)$ nên $b=2$. Tích $a*b=3*2=6$.
?! Viết phương trình đường thẳng $d$:<br>a) đi qua $A(2;1)$ và $B(4;7)$;<br>b) song song với đường thẳng $y=-\f{1}{3}x$ và đi qua điểm $C(3;4)$.
= a) $2a+b=1$; $4a+b=7$. Trừ hai vế: $2a=6$, $a=3$, $b=1-6=-5$. Vậy $y=3x-5$.<br>b) $y=-\f{1}{3}x+b$; $4=-1+b$, $b=5$. Vậy $y=-\f{1}{3}x+5$.
?! Cho hai đường thẳng $y=(2m-1)x+3$ và $y=(m+2)x+n$ (các hệ số của $x$ khác 0). Tìm điều kiện của $m$, $n$ để hai đường thẳng:<br>a) song song; &nbsp; b) trùng nhau; &nbsp; c) cắt nhau.
= $2m-1=m+2$ khi $m=3$. Hệ số của $x$ khác 0 khi $m!=\f{1}{2}$ và $m!=-2$.<br>a) Song song: $m=3$ và $n!=3$.<br>b) Trùng nhau: $m=3$ và $n=3$.<br>c) Cắt nhau: $m!=3$, $m!=\f{1}{2}$, $m!=-2$.
?! Cho hình bình hành $ABCD$ có $A(0;1)$, $B(4;3)$. Đường thẳng $CD$ đi qua điểm $E(0;-3)$.<br>a) Viết phương trình đường thẳng $AB$.<br>b) Viết phương trình đường thẳng $CD$.
= a) $y=ax+b$: $b=1$, $4a+1=3$, $a=\f{1}{2}$. Đường thẳng $AB$: $y=\f{1}{2}x+1$.<br>b) $CD$ song song với $AB$ nên có hệ số góc $\f{1}{2}$, đi qua $E(0;-3)$ nên $y=\f{1}{2}x-3$.
== nc 55
? Đường thẳng $y=(m-1)x+2m$ ($m!=1$) luôn đi qua một điểm cố định với mọi $m$. Điểm đó là
> $(-2;2)$ | $(2;-2)$ | $(-2;-2)$ | $(1;2)$
= $y=m(x+2)-x$. Khi $x=-2$ thì $y=2$ với mọi $m$. Điểm cố định là $(-2;2)$.
? Cho $A(0;2)$, $B(3;0)$. Đường thẳng đi qua gốc tọa độ và song song với $AB$ là
> $y=-\f{2}{3}x$ | $y=\f{2}{3}x$ | $y=-\f{3}{2}x$ | $y=-\f{2}{3}x+2$
= $AB$: $b=2$, $3a+2=0$, $a=-\f{2}{3}$. Đường thẳng cần tìm là $y=-\f{2}{3}x$.
? Cho ba đường thẳng $y=x$, $y=3x$, $y=mx+2$. Chúng <b>không</b> tạo thành tam giác khi
> $m=1$ hoặc $m=3$ | $m=0$ | $m=2$ | $m=1$ hoặc $m=2$
= Hai đường đầu cắt nhau tại $O$, đường thứ ba không đi qua $O$. Không tạo thành tam giác khi đường thứ ba song song với một trong hai đường kia: $m=1$ hoặc $m=3$.
? Hàm số bậc nhất $y=f(x)$ có đồ thị song song với $y=4x+1$ và $f(2)=5$. Giá trị $f(-1)$ là
> $-7$ | $-3$ | $-5$ | $1$
= $y=4x+b$, $8+b=5$, $b=-3$. $f(-1)=-4-3=-7$.
? Hai kế hoạch tiết kiệm được mô tả bởi $y=50x+200$ và $y=80x+50$ ($x$ là số tháng, $y$ nghìn đồng). Kế hoạch thứ hai có nhiều tiền hơn kể từ tháng thứ
> $6$ | $5$ | $4$ | $10$
= Bằng nhau khi $50x+200=80x+50$, $x=5$. Hệ số góc 80 lớn hơn 50 nên từ tháng thứ $6$ kế hoạch thứ hai nhiều tiền hơn.
? Có bao nhiêu giá trị nguyên của $m$ để đường thẳng $y=(5-2m)x+1$ có hệ số góc dương và nhỏ hơn 8?
> $4$ | $3$ | $5$ | $2$
= $5-2m$ là số lẻ, nằm giữa 0 và 8: $1;3;5;7$, ứng với $m=2;1;0;-1$. Có $4$ giá trị.
? Đường thẳng $d$ đi qua $M(1;3)$, cắt tia $Ox$ tại $A$ và tia $Oy$ tại $B$ sao cho $M$ là trung điểm của $AB$. Hệ số góc của $d$ là
> $-3$ | $3$ | $-\f{1}{3}$ | $-6$
= $A(2;0)$ và $B(0;6)$. $b=6$, $2a+6=0$, $a=-3$.
? Đường thẳng $y=ax+b$ song song với $y=-2x$ và cùng hai trục tạo thành tam giác có diện tích bằng 9, với $b>0$. Giá trị của $b$ là
> $6$ | $3$ | $9$ | $4,5$
= $y=-2x+b$ cắt hai trục tại $(\f{b}{2};0)$ và $(0;b)$. Diện tích $\f{1}{2}*\f{b}{2}*b=\f{b^2}{4}=9$, $b^2=36$, $b=6$.
?? Cho tam giác $ABC$ có $A(0;4)$, $B(-2;0)$, $C(4;0)$.
+ Đường thẳng $AB$ là $y=2x+4$. :: $b=4$ và $-2a+4=0$ nên $a=2$.
- Đường thẳng $AC$ có hệ số góc bằng 1. :: $4a+4=0$, $a=-1$.
+ Đường thẳng qua $C$ song song với $AB$ là $y=2x-8$. :: $2*4+b=0$, $b=-8$.
- Diện tích tam giác $ABC$ bằng 24. :: $\f{1}{2}*6*4=12$.
?? Cho đường thẳng $d_m$: $y=(m^2+1)x-m$.
+ Với mọi $m$, $d_m$ là đồ thị của một hàm số bậc nhất. :: $m^2+1>0$ nên khác 0 với mọi $m$.
+ Góc tạo bởi $d_m$ và trục $Ox$ luôn là góc nhọn. :: Hệ số góc $m^2+1$ luôn dương.
- $d_1$ và $d_2$ song song. :: Hệ số góc là 2 và 5, khác nhau.
- Chỉ có một giá trị của $m$ để $d_m$ song song với $y=5x$. :: $m^2+1=5$, $m=2$ hoặc $m=-2$ (hệ số tự do đều khác 0), có hai giá trị.
?= Cho $A(1;3)$, $B(5;11)$. Đường thẳng $AB$ cắt trục $Oy$ tại điểm có tung độ bằng bao nhiêu? :: 1
= $a+b=3$, $5a+b=11$, $4a=8$, $a=2$, $b=1$.
?= Tìm $m$ để ba đường thẳng $y=2x-1$, $y=-x+5$, $y=(m+1)x-3$ đồng quy. :: 2
= $2x-1=-x+5$, $x=2$, $y=3$. Thay vào: $2(m+1)-3=3$, $m+1=3$, $m=2$.
?= Đường thẳng đi qua $(2;3)$ và song song với $y=-3x$ cùng hai trục tọa độ tạo thành tam giác có diện tích bằng bao nhiêu? :: 13,5
= $y=-3x+b$, $3=-6+b$, $b=9$. Cắt $Ox$ tại $(3;0)$, $Oy$ tại $(0;9)$. Diện tích $\f{1}{2}*3*9=13,5$.
?! Cho đường thẳng $d$: $y=(m-2)x+m+3$ ($m!=2$).<br>a) Tìm $m$ để $d$ song song với đường thẳng $y=3x-3$.<br>b) Tìm $m$ để $d$ cắt trục $Ox$ tại điểm có hoành độ bằng 3.<br>c) Tìm $m$ để $d$, $y=-x+2$ và $y=2x-1$ cùng đi qua một điểm.
= a) $m-2=3$, $m=5$; hệ số tự do $m+3=8!=-3$, thỏa mãn.<br>b) $3(m-2)+m+3=0$, $4m-3=0$, $m=\f{3}{4}$.<br>c) $-x+2=2x-1$, $x=1$, $y=1$. Thay vào $d$: $m-2+m+3=1$, $2m=0$, $m=0$.
?! Chứng minh bốn điểm $A(-1;0)$, $B(1;4)$, $C(4;4)$, $D(2;0)$ là bốn đỉnh của một hình bình hành.
= $AD$ nằm trên trục $Ox$ (tung độ bằng 0), $BC$ gồm các điểm có tung độ bằng 4, nên $AD$ song song với $BC$. Hơn nữa $AD=2-(-1)=3$ và $BC=4-1=3$.<br>Tứ giác $ABCD$ có hai cạnh đối $AD$, $BC$ song song và bằng nhau nên là hình bình hành.<br>Có thể kiểm tra thêm: $AB$ và $DC$ cùng có hệ số góc bằng 2.@oxy(-2,5,-1,5,[(2,2,""),(2,-4,"")],[(-1,0,"A"),(1,4,"B"),(4,4,"C"),(2,0,"D")],26,True,False)@
?! Hai xe khởi hành cùng lúc. Khoảng cách đến Hà Nội (km) của xe I là $y=240-60x$, của xe II là $y=40x+40$ ($x$ tính bằng giờ).<br>a) Mỗi hệ số góc cho biết điều gì về chuyển động của xe?<br>b) Sau bao lâu hai xe cách Hà Nội một khoảng bằng nhau? Khi đó cách bao nhiêu kilômét?
= a) Hệ số góc $-60$: xe I chạy 60 km/h về phía Hà Nội (khoảng cách giảm dần). Hệ số góc $40$: xe II chạy 40 km/h ra xa Hà Nội (khoảng cách tăng dần).<br>b) $240-60x=40x+40$, $100x=200$, $x=2$ (giờ). Khi đó hai xe cách Hà Nội $240-120=120$ (km).
?! Cho $A(2;5)$ và đường thẳng $d$: $y=2x-1$.<br>a) Điểm $A$ có thuộc $d$ không?<br>b) Viết phương trình đường thẳng $d'$ qua $A$ song song với $d$.<br>c) $d'$ cắt trục $Oy$ tại $B$, $d$ cắt trục $Oy$ tại $C$. Tính diện tích tam giác $ABC$.
= a) Với $x=2$: $y=3!=5$ nên $A$ không thuộc $d$.<br>b) $y=2x+b$, $5=4+b$, $b=1$. Vậy $d'$: $y=2x+1$.<br>c) $B(0;1)$, $C(0;-1)$ nên $BC=2$. Chiều cao hạ từ $A$ xuống $Oy$ bằng 2 (hoành độ của $A$). Diện tích $\f{1}{2}*2*2=2$.
""")
