from t8 import doc
KEY, PHIEU, BAI_TAP = doc(2, r"""
== I. Hình thành kiến thức
# c nb Hoạt động 1. Đa thức và hạng tử
Đa thức là tổng của những đơn thức; mỗi đơn thức trong tổng gọi là một hạng tử.
| a) Đa thức $x^2y-3xy+5$ có [[3|2|4]] hạng tử.
| b) Viết $x^2y-3xy+5=x^2y+(-3xy)+5$ nên hạng tử thứ hai là [[−3xy|3xy|xy]].
| c) Đơn thức $7x^2$ [[cũng là một đa thức|không là đa thức]].
| d) $\f{1}{x}+2y$ [[không là đa thức|là đa thức]] vì có biến ở mẫu.
! Mỗi đơn thức cũng được coi là một đa thức (chỉ có một hạng tử). Dấu đứng trước thuộc về hạng tử đó.
# c tg Hoạt động 2. Thu gọn đa thức
Thu gọn $A=3x^2y-xy+2x^2y+4xy-1$.
| a) Các hạng tử đồng dạng với $3x^2y$ là [[2x²y|4xy|−xy]]; với $-xy$ là [[4xy|2x²y|−1]].
| b) $3x^2y+2x^2y=$ [[5x²y|6x²y|5x⁴y²]]; $-xy+4xy=$ [[3xy|−3xy|5xy]].
| c) Vậy $A=$ [[5x²y + 3xy − 1|5x²y − 3xy − 1|8x²y − 1]].
! Đa thức thu gọn là đa thức không có hai hạng tử nào đồng dạng.
# c bac Hoạt động 3. Bậc của đa thức
Bậc của đa thức (đã thu gọn, khác 0) là bậc của hạng tử có bậc cao nhất.
- a) $x^3y+2xy-5$ :: [[Bậc 4|Bậc 3|Bậc 6]]
- b) $2x-7y+1$ :: [[Bậc 1|Bậc 2|Bậc 0]]
- c) $x^2y^3-x^4+y$ :: [[Bậc 5|Bậc 4|Bậc 10]]
- d) $x^5+xy-x^5$ :: [[Bậc 2|Bậc 5|Bậc 7]]
- e) $x^2y+xy^2-3$ :: [[Bậc 3|Bậc 6|Bậc 2]]
- g) Số $7$ :: [[Bậc 0|Bậc 1|Không có bậc]]
! Phải thu gọn trước khi tìm bậc. Ở câu d, sau khi thu gọn chỉ còn $xy$. Ở câu e, đa thức có hai hạng tử cùng có bậc cao nhất là 3.
! Một số khác 0 là đa thức bậc 0. Số 0 cũng là một đa thức, gọi là <b>đa thức không</b>; đa thức này không có bậc xác định.
== II. Luyện tập
# c b1 Bài 1. Thu gọn đa thức
Chọn kết quả đúng.
- a) $5x-2y+3x+2y$ :: [[8x|8x − 4y|8x + 4y]]
- b) $x^2y+xy^2-3x^2y$ :: [[−2x²y + xy²|−x²y|−2x²y − xy²]]
- c) $4xy-(-xy)+1$ :: [[5xy + 1|3xy + 1|4xy + 1]]
# v b2 Bài 2. Thu gọn rồi tính giá trị
Cho $B=2x^2y-5xy^2+x^2y+3xy^2-4$. Thu gọn $B$, tìm bậc và tính giá trị của $B$ tại $x=1$, $y=-2$.
> $B=(2x^2y+x^2y)+(-5xy^2+3xy^2)-4=3x^2y-2xy^2-4$.<br>Bậc của $B$ là 3.<br>Tại $x=1$, $y=-2$: $B=3*1*(-2)-2*1*4-4=-6-8-4=-18$.
# v b3 Bài 3. Tìm chỗ sai
Bạn Vy nói đa thức $4x^3+xy-4x^3+y$ có bậc 3. Vy nói đúng không? Vì sao?
> Không đúng. Vy chưa thu gọn đa thức.<br>$4x^3+xy-4x^3+y=xy+y$, bậc của đa thức là 2.
== III. Vận dụng
# v vd Bài 4. Tiền mua đồ dùng
Một quyển vở giá $x$ nghìn đồng, một cây bút giá $y$ nghìn đồng. Bạn Nam mua 5 quyển vở và 3 cây bút, bạn Hoa mua 4 quyển vở và 2 cây bút.<br>a) Viết đa thức thu gọn biểu thị tổng số tiền của hai bạn.<br>b) Tính tổng đó khi $x=12$, $y=5$.
> a) $5x+3y+4x+2y=9x+5y$ (nghìn đồng).<br>b) $9*12+5*5=108+25=133$ (nghìn đồng).
""", r"""
== cb 40
? Biểu thức nào sau đây là đa thức?
> $x^2-2xy+3$ | $\f{x+1}{y}$ | $x+\f{1}{x}$ | $\f{2}{x^2}$
= $x^2-2xy+3$ là tổng của các đơn thức nên là đa thức.
? Đa thức $2x^3-xy+4y-1$ có bao nhiêu hạng tử?
> 4 | 3 | 2 | 5
= Các hạng tử là $2x^3$; $-xy$; $4y$; $-1$, tất cả 4 hạng tử.
? Các hạng tử của đa thức $x^2-5xy+2$ là
> $x^2$; $-5xy$; $2$ | $x^2$; $5xy$; $2$ | $x$; $xy$; $2$ | $x^2$; $-5$; $2$
= Dấu trừ thuộc về hạng tử đứng sau nó: $x^2$; $-5xy$; $2$.
? Bậc của đa thức $3x^2y-7xy+y^2$ là
> 3 | 2 | 7 | 5
= Hạng tử $3x^2y$ có bậc cao nhất là 3.
? Thu gọn $4x+3y-x+2y$ được
> $3x+5y$ | $5x+5y$ | $3x+y$ | $8xy$
= $(4x-x)+(3y+2y)=3x+5y$.
? Thu gọn $x^2+2x-3x^2+x$ được
> $-2x^2+3x$ | $4x^2+3x$ | $-2x^2+x$ | $2x^2+3x$
= $(x^2-3x^2)+(2x+x)=-2x^2+3x$.
? Đa thức nào đã thu gọn?
> $x^2y-xy+1$ | $2x+y-x$ | $xy+3-xy$ | $x^2+5+x^2$
= Trong $x^2y-xy+1$ không có hai hạng tử đồng dạng.
? Giá trị của $x^2-xy+1$ tại $x=3$, $y=2$ là
> 4 | 10 | 16 | 2
= $9-6+1=4$.
? Hệ số của hạng tử $xy^2$ trong đa thức $5x^2y-xy^2+3$ là
> $-1$ | 1 | 5 | 0
= Hạng tử là $-xy^2$ nên hệ số là $-1$.
? Hạng tử tự do (không chứa biến) của đa thức $2x^2-3y+8$ là
> 8 | 2 | $-3$ | 0
= Hạng tử không chứa biến là 8.
? Bậc của đa thức $x^4-2x^2y^3+y^4$ là
> 5 | 4 | 6 | 13
= $-2x^2y^3$ có bậc $2+3=5$, cao nhất.
? Chu vi hình chữ nhật có hai cạnh $x$ và $3y$ là
> $2x+6y$ | $x+3y$ | $3xy$ | $2x+3y$
= $2(x+3y)=2x+6y$.
? Đa thức $x^2y-x^2y+3x$ sau khi thu gọn có bậc
> 1 | 3 | 2 | 0
= Thu gọn được $3x$, bậc 1.
? Số học sinh của trường có $a$ lớp, mỗi lớp 40 em, thêm $b$ em mới chuyển đến là
> $40a+b$ | $40ab$ | $40(a+b)$ | $a+40b$
= $a$ lớp có $40a$ em, thêm $b$ em: $40a+b$.
?? Cho đa thức $P=2x^2y-3xy^2+x^2y+5$.
+ $P$ thu gọn thành $3x^2y-3xy^2+5$. :: $2x^2y+x^2y=3x^2y$.
+ Bậc của $P$ là 3. :: Hai hạng tử đầu có bậc 3.
- Dạng thu gọn của $P$ có 4 hạng tử. :: Có 3 hạng tử.
- Tại $x=1$, $y=1$ thì $P=11$. :: $3-3+5=5$.
?? Mỗi khẳng định sau đúng hay sai?
+ Mỗi đơn thức cũng là một đa thức. :: Coi là đa thức có một hạng tử.
- $x+\f{2}{y}$ là đa thức. :: Có biến ở mẫu.
+ Đa thức $7$ có bậc 0. :: Số khác 0 có bậc 0.
- Bậc của đa thức luôn bằng bậc của hạng tử đứng đầu. :: Bằng bậc của hạng tử có bậc cao nhất.
?= Tìm bậc của đa thức $3x^4y-2x^2y^2+y^3$. :: 5
= Hạng tử $3x^4y$ có bậc $4+1=5$.
?= Tính giá trị của $2x^2+xy-y$ tại $x=-2$, $y=3$. :: -1
= $2*4+(-2)*3-3=8-6-3=-1$.
?= Đa thức $5x^2y-2xy+x^2y+2xy-3$ sau khi thu gọn có mấy hạng tử? :: 2
= $6x^2y-3$, có 2 hạng tử.
?= Thu gọn $7x-4+2x+9$ được $ax+b$. Tính $a+b$. :: 14
= $7x-4+2x+9=9x+5$; $9+5=14$.
?! Thu gọn và tìm bậc của mỗi đa thức:<br>a) $5x^2y-3xy+2x^2y+xy$; &nbsp; b) $x^3-2x^2y+3x^3+2x^2y-y$.
= a) $5x^2y-3xy+2x^2y+xy=7x^2y-2xy$, bậc 3.<br>b) $x^3-2x^2y+3x^3+2x^2y-y=4x^3-y$, bậc 3.
?! Cho $Q=4xy-x^2+3xy+2x^2-6$.<br>a) Thu gọn $Q$.<br>b) Tính giá trị của $Q$ tại $x=2$, $y=-1$.
= a) $Q=x^2+7xy-6$.<br>b) $Q=4+7*2*(-1)-6=4-14-6=-16$.
?! Viết đa thức biểu thị:<br>a) tổng diện tích của hình vuông cạnh $x$ và hình chữ nhật có hai cạnh $x$, $2y$;<br>b) số tiền còn lại khi có 200 nghìn đồng và mua $a$ kg cam giá 30 nghìn đồng, $b$ kg táo giá 45 nghìn đồng.
= a) $x^2+2xy$.<br>b) $200-30a-45b$ (nghìn đồng).
== lt 45
? Thu gọn $\f{1}{2}x^2y+\f{1}{3}xy-\f{3}{2}x^2y+\f{2}{3}xy$ được
> $-x^2y+xy$ | $x^2y+xy$ | $-x^2y-xy$ | $2x^2y+xy$
= $(\f{1}{2}-\f{3}{2})x^2y+(\f{1}{3}+\f{2}{3})xy=-x^2y+xy$.
? Bậc của đa thức $x^6-x^2y^5+x^3+x^2y^5$ là
> 6 | 7 | 3 | 5
= Thu gọn còn $x^6+x^3$, bậc 6.
? Giá trị của $x^2y-2xy^2+3x^2y+2xy^2$ tại $x=\f{1}{2}$, $y=8$ là
> 8 | 16 | 32 | 4
= Thu gọn được $4x^2y$. Thay số: $4*\f{1}{4}*8=8$.
? Đa thức $3x*xy-2x^2y+y$ thu gọn thành
> $x^2y+y$ | $5x^2y+y$ | $x^2y^2+y$ | $2x^2y$
= $3x*xy=3x^2y$; $3x^2y-2x^2y+y=x^2y+y$.
? Để đa thức $(a-2)x^3+x^2y-1$ không chứa hạng tử $x^3$ thì
> $a=2$ | $a=-2$ | $a=0$ | $a=3$
= $a-2=0$ nên $a=2$.
? Một số có ba chữ số $a$, $b$, $c$ viết dưới dạng đa thức là
> $100a+10b+c$ | $a+b+c$ | $abc$ | $100a+10b+10c$
= Hàng trăm là $a$, hàng chục là $b$, hàng đơn vị là $c$: $100a+10b+c$.
? Diện tích hình thang có hai đáy $x$, $y$ và chiều cao 6 là
> $3x+3y$ | $6x+6y$ | $3xy$ | $x+y+6$
= $\f{(x+y)*6}{2}=3x+3y$.
? Đa thức bậc 2 trong các đa thức sau là
> $xy+x-1$ | $x^2y+1$ | $x+y-3$ | $x^3-x^2$
= $xy$ có bậc 2, các hạng tử khác có bậc nhỏ hơn.
? Bể có $a$ lít nước, vòi chảy vào 20 lít mỗi phút, vòi tháo ra 8 lít mỗi phút. Sau $t$ phút trong bể có
> $a+12t$ lít | $a+28t$ lít | $a-12t$ lít | $12at$ lít
= $a+20t-8t=a+12t$ (lít).
? Tại $x=-1$, $y=1$, đa thức nào có giá trị bằng 0?
> $x^2+xy$ | $x^2-xy$ | $x-y$ | $x^2y+1$
= $x^2+xy=1+(-1)=0$.
?? Cho đa thức $M=x^2y-4x^2y+2xy-5xy+x-3$.
+ $M=-3x^2y-3xy+x-3$. :: $1-4=-3$; $2-5=-3$.
+ $M$ có bậc 3. :: Hạng tử $-3x^2y$ bậc 3.
- Tại $x=0$ thì giá trị của $M$ phụ thuộc $y$. :: Tại $x=0$, $M=-3$ với mọi $y$.
+ Tại $x=-1$, $y=2$ thì $M=-4$. :: $-3*1*2-3*(-1)*2-1-3=-6+6-4=-4$.
?? Một cửa hàng bán $x$ áo giá 150 nghìn đồng và $y$ quần giá 220 nghìn đồng mỗi ngày.
+ Doanh thu một ngày là $150x+220y$ nghìn đồng. :: Cộng tiền bán áo và quần.
- Đó là đa thức bậc 2. :: Bậc 1.
+ Với $x=10$, $y=5$ thì doanh thu là 2 600 nghìn đồng. :: $1500+1100=2600$.
- Nếu giảm giá mỗi áo 20 nghìn đồng thì doanh thu là $130x+200y$. :: Chỉ giảm giá áo: $130x+220y$.
?= Tìm $a$ để đa thức $ax^2y+3x^2y-xy$ có hệ số của $x^2y$ bằng 10. :: 7
= $a+3=10$ nên $a=7$.
?= Biết $x+y=5$. Tính giá trị của $3x+3y-7$. :: 8
= $3(x+y)-7=3*5-7=8$.
?= Tính giá trị của $x^3-2x^2y+x^3+2x^2y$ tại $x=3$, $y=2027$. :: 54
= Thu gọn được $2x^3$; $2*27=54$.
?= Tìm $m$ để giá trị của đa thức $x^2+mxy-4$ tại $x=2$, $y=1$ bằng 10. :: 5
= $4+2m-4=2m$; $2m=10$ nên $m=5$.
?! Cho đa thức $A=3x^2y-2xy^2+mx^2y-4xy^2+5$.<br>a) Thu gọn $A$.<br>b) Tìm $m$ để $A$ không chứa hạng tử $x^2y$. Khi đó tính giá trị của $A$ tại $x=-2$, $y=1$.
= a) $A=(3+m)x^2y-6xy^2+5$.<br>b) $3+m=0$ nên $m=-3$. Khi đó $A=-6xy^2+5$. Tại $x=-2$, $y=1$: $A=-6*(-2)*1+5=17$.
?! Một tấm tôn hình vuông cạnh $x$ (dm), người ta cắt ở mỗi góc một hình vuông cạnh $y$ (dm).<br>a) Viết đa thức biểu thị diện tích phần tôn còn lại, nêu bậc.<br>b) Tính diện tích khi $x=10$, $y=1,5$.
= a) $x^2-4y^2$ (dm²), bậc 2.<br>b) $10^2-4*1,5^2=100-9=91$ (dm²).
?! Thu gọn rồi tính giá trị:<br>a) $2x*3xy-4x^2y+y^2$ tại $x=-1$, $y=4$;<br>b) $0,5xy^2-xy+1,5xy^2+2xy$ tại $x=3$, $y=-1$.
= a) $2x*3xy-4x^2y+y^2=2x^2y+y^2$. Thay số: $2*1*4+16=24$.<br>b) $0,5xy^2-xy+1,5xy^2+2xy=2xy^2+xy$. Thay số: $2*3*1+3*(-1)=3$.
== nc 45
? Cho $x-y=3$. Giá trị của $5x-5y+x^2y-x^2y-1$ là
> 14 | 15 | 2 | 16
= $5(x-y)-1=5*3-1=14$.
? Tổng các hệ số của đa thức $3x^2y-5xy+4y-1$ bằng giá trị của đa thức tại
> $x=1$, $y=1$ | $x=0$, $y=0$ | $x=1$, $y=0$ | $x=-1$, $y=-1$
= Thay $x=1$, $y=1$ thì mỗi hạng tử bằng hệ số của nó.
? Đa thức $x^2+y^2+1$ có giá trị
> luôn dương | luôn bằng 1 | có thể bằng 0 | có thể âm
= $x^2>=0$, $y^2>=0$ nên $x^2+y^2+1>=1>0$: luôn dương.
? Cho đa thức $(m-1)x^3y+(m+1)x^2y$. Với $m=1$, bậc của đa thức là
> 3 | 4 | 2 | 1
= Khi $m=1$ đa thức là $2x^2y$, bậc 3.
? Giá trị nhỏ nhất của $x^2+3$ là
> 3 | 0 | 4 | 9
= $x^2>=0$ nên $x^2+3>=3$, dấu bằng khi $x=0$.
? Biết $xy=2$, $x+y=5$. Giá trị của $x^2y+xy^2$ là
> 10 | 7 | 20 | 14
= $x^2y+xy^2=xy(x+y)=2*5=10$.
? Số tự nhiên có hai chữ số $a$, $b$ cộng với số viết theo thứ tự ngược lại bằng
> $11a+11b$ | $10a+10b$ | $2a+2b$ | $11ab$
= $(10a+b)+(10b+a)=11a+11b$.
? Đa thức $ax^2+bx+c$ có giá trị bằng 0 tại $x=1$ khi
> $a+b+c=0$ | $a-b+c=0$ | $c=0$ | $a=b=c$
= Thay $x=1$: $a+b+c=0$.
?? Cho đa thức $P=x^2+4y^2$.
+ $P>=0$ với mọi $x$, $y$. :: Tổng hai số không âm.
+ $P=0$ chỉ khi $x=0$ và $y=0$. :: Tổng hai số không âm bằng 0 khi cả hai bằng 0.
- Tại $x=-3$, $y=-1$ thì $P=5$. :: $9+4=13$.
- Khi $x$ và $y$ cùng gấp đôi thì $P$ gấp đôi. :: $4x^2+16y^2=4P$, gấp 4 lần.
?? Xếp que diêm thành dãy $n$ hình vuông liền nhau (hai hình cạnh nhau chung một que).
+ Với $n=1$ cần 4 que. :: Một hình vuông có 4 cạnh.
+ Cần $3n+1$ que. :: Mỗi hình thêm vào cần 3 que.
- Với $n=10$ cần 40 que. :: $3*10+1=31$.
- Có 50 que thì xếp được tối đa 17 hình vuông. :: $3n+1<=50$ nên $n<=16$.
?= Cho $x^2+y=6$. Tính giá trị của $2x^2+2y+(x^2+y)^2$. :: 48
= $2*6+6^2=48$.
?= Đa thức $ax^2+3x-2$ có giá trị bằng 20 tại $x=2$. Tính $a$. :: 4
= $4a+6-2=20$, $4a=16$, $a=4$.
?= Tính giá trị của $x^5-10x^4+10x^3-10x^2+10x-1$ tại $x=9$. :: 8
= Thay $10=x+1$: $x^5-(x+1)x^4+(x+1)x^3-(x+1)x^2+(x+1)x-1=x-1$. Tại $x=9$: $9-1=8$.
?! Cho đa thức $f(x)=ax+b$ có $f(1)=5$ và $f(3)=11$. Tìm $a$, $b$ và tính $f(10)$.
= $a+b=5$; $3a+b=11$. Trừ hai đẳng thức: $2a=6$, $a=3$, $b=2$.<br>$f(10)=3*10+2=32$.
?! Chứng minh rằng với mọi số nguyên $n$, giá trị của đa thức $3n^2+5n-n^2+n$ là số chẵn.
= $3n^2+5n-n^2+n=2n^2+6n=2(n^2+3n)$.<br>Vì $n$ nguyên nên $n^2+3n$ nguyên, do đó $2(n^2+3n)$ là số chẵn.
?! Giá cước tắc xi: 1 km đầu 14 nghìn đồng, từ km thứ hai trở đi 11 nghìn đồng mỗi km; thời gian chờ 1 nghìn đồng mỗi phút.<br>a) Viết đa thức biểu thị tiền đi $x$ km ($x>1$) và chờ $y$ phút.<br>b) Tính tiền khi đi 9 km, chờ 6 phút.
= a) $14+11(x-1)+y=11x+y+3$ (nghìn đồng).<br>b) $11*9+6+3=108$ (nghìn đồng).
?! Cho $A=x^2y^2+2x^2+y^2+3$.<br>a) Chứng minh $A>0$ với mọi $x$, $y$.<br>b) Tìm giá trị nhỏ nhất của $A$.
= a) $x^2y^2>=0$; $2x^2>=0$; $y^2>=0$ nên $A>=3>0$.<br>b) $A>=3$, dấu bằng xảy ra khi $x=0$ và $y=0$. Giá trị nhỏ nhất của $A$ là 3.
""")
