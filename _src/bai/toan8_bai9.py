from t8 import doc
KEY, PHIEU, BAI_TAP = doc(9, r"""
== I. Hình thành kiến thức
# c ntc Hoạt động 1. Đặt nhân tử chung
Phân tích đa thức thành nhân tử là viết đa thức đó thành một tích của những đa thức. Phân tích $6x^2y-9xy^2$.
| a) Nhân tử chung của hai hạng tử là [[3xy|3x²y²|xy²]].
| b) $6x^2y=3xy*$ [[2x|2xy|3x]]; $9xy^2=3xy*$ [[3y|3xy|6y]].
| c) $6x^2y-9xy^2=$ [[3xy(2x − 3y)|3xy(2x + 3y)|3x(2xy − 3y)]].
! Hệ số chung lấy ước chung lớn nhất; biến chung lấy với số mũ nhỏ nhất.
# c hdt Hoạt động 2. Dùng hằng đẳng thức
Chọn dạng tích đúng.
- a) $x^2-10x+25$ :: [[(x − 5)²|(x + 5)²|(x − 5)(x + 5)]]
- b) $9x^2-4$ :: [[(3x − 2)(3x + 2)|(3x − 2)²|(9x − 4)(x + 1)]]
- c) $x^3+27$ :: [[(x + 3)(x² − 3x + 9)|(x + 3)³|(x + 3)(x² + 3x + 9)]]
- d) $x^3-3x^2+3x-1$ :: [[(x − 1)³|x³ − 1|(x − 1)(x² + x + 1)]]
# c nhom Hoạt động 3. Nhóm hạng tử
Phân tích $x^2-xy+4x-4y$.
| a) Nhóm: $(x^2-xy)+(4x-4y)=$ [[x(x − y) + 4(x − y)|x(x − y) − 4(x − y)|x(x + y) + 4(x − y)]].
| b) Nhân tử chung mới là [[x − y|x + 4|4x]].
| c) Kết quả: [[(x − y)(x + 4)|(x − y)(x − 4)|(x + y)(x + 4)]].
! Nên thử lần lượt: đặt nhân tử chung, dùng hằng đẳng thức, nhóm hạng tử. Phân tích đến khi không phân tích được nữa.
== II. Luyện tập
# c b1 Bài 1. Phân tích thành nhân tử
Chọn kết quả đúng và đầy đủ nhất.
- a) $5x-5y$ :: [[5(x − y)|5x(1 − y)|5(x + y)]]
- b) $x^3-4x$ :: [[x(x − 2)(x + 2)|x(x² − 4)|x(x − 4)(x + 4)]]
- c) $2x^2+4x+2$ :: [[2(x + 1)²|2(x² + 2x + 1)|(2x + 1)²]]
- d) $x(y-1)+3(y-1)$ :: [[(y − 1)(x + 3)|3x(y − 1)|(y − 1)(x − 3)]]
# v b2 Bài 2. Tìm $x$
Tìm $x$ biết: a) $x^2-7x=0$; &nbsp; b) $x^2-16+2(x-4)=0$.
> a) $x(x-7)=0$ nên $x=0$ hoặc $x=7$.<br>b) $(x-4)(x+4)+2(x-4)=0$, tức là $(x-4)(x+6)=0$. Vậy $x=4$ hoặc $x=-6$.
# v b3 Bài 3. Tìm chỗ sai
Bạn Quân phân tích $x^2(x-1)-9(x-1)=(x-1)(x^2-9)$ rồi dừng lại. Quân đã làm xong chưa?
> Chưa. $x^2-9$ vẫn phân tích được bằng hiệu hai bình phương.<br>Kết quả đầy đủ: $(x-1)(x-3)(x+3)$.
== III. Vận dụng
# v vd Bài 4. Diện tích phần còn lại
Từ tấm tôn hình vuông cạnh $x$ (cm), người ta cắt bỏ 4 hình vuông nhỏ cạnh $y$ (cm) ở bốn góc.<br>a) Viết diện tích phần còn lại dưới dạng tích.<br>b) Tính nhanh khi $x=102$, $y=1$.
> a) $x^2-4y^2=(x-2y)(x+2y)$ (cm²).<br>b) $(102-2)(102+2)=100*104=10400$ (cm²).
""", r"""
== cb 40
? Phân tích $4x+8$ thành nhân tử được
> $4(x+2)$ | $4(x+8)$ | $4x(1+2)$ | $2(2x+8)$
= $4x+4*2=4(x+2)$.
? Phân tích $x^2-5x$ thành nhân tử được
> $x(x-5)$ | $x(x+5)$ | $5x(x-1)$ | $x^2(1-5x)$
= $x*x-5*x=x(x-5)$.
? Nhân tử chung của $12x^2y$ và $18xy^3$ (lấy lớn nhất) là
> $6xy$ | $6x^2y^3$ | $2xy$ | $36xy$
= Ước chung lớn nhất của 12 và 18 là 6; $x$ và $y$ lấy số mũ nhỏ nhất: $6xy$.
? Phân tích $x^2-36$ thành nhân tử được
> $(x-6)(x+6)$ | $(x-6)^2$ | $(x-18)(x+18)$ | $(x-36)(x+1)$
= $x^2-6^2=(x-6)(x+6)$.
? Phân tích $x^2+8x+16$ thành nhân tử được
> $(x+4)^2$ | $(x+8)^2$ | $(x-4)^2$ | $(x+4)(x-4)$
= $x^2+2*x*4+4^2=(x+4)^2$.
? Phân tích $x^3-8$ thành nhân tử được
> $(x-2)(x^2+2x+4)$ | $(x-2)^3$ | $(x-2)(x^2-2x+4)$ | $(x-2)(x^2+4x+4)$
= Hiệu hai lập phương: $(x-2)(x^2+2x+4)$.
? Phân tích $a(x+y)-b(x+y)$ thành nhân tử được
> $(x+y)(a-b)$ | $(x+y)(a+b)$ | $ab(x+y)$ | $(x-y)(a-b)$
= Nhân tử chung là $x+y$: $(x+y)(a-b)$.
? Phân tích $3x(x-2)+5(2-x)$ thành nhân tử được
> $(x-2)(3x-5)$ | $(x-2)(3x+5)$ | $(2-x)(3x+5)$ | $15x(x-2)$
= $5(2-x)=-5(x-2)$ nên kết quả là $(x-2)(3x-5)$.
? Cách viết nào là phân tích đa thức thành nhân tử?
> $x^2-1=(x-1)(x+1)$ | $x^2-1=x*x-1$ | $x^2+2x+1=x(x+2)+1$ | $(x+1)^2=x^2+2x+1$
= Chỉ $x^2-1=(x-1)(x+1)$ có vế phải là một tích.
? Phân tích $2x^2-18$ thành nhân tử được
> $2(x-3)(x+3)$ | $2(x-9)(x+9)$ | $(2x-3)(x+6)$ | $2(x-3)^2$
= $2(x^2-9)=2(x-3)(x+3)$.
? Phân tích $xy+x+y+1$ thành nhân tử được
> $(x+1)(y+1)$ | $(x+y)(x+1)$ | $(x+1)(y-1)$ | $xy(x+y)$
= $x(y+1)+(y+1)=(x+1)(y+1)$.
? Các giá trị của $x$ thỏa mãn $x^2-3x=0$ là
> 0 và 3 | 3 | 0 | $-3$ và 0
= $x(x-3)=0$ nên $x=0$ hoặc $x=3$.
? Tính nhanh $37*12+37*88$ được
> 3 700 | 3 600 | 4 070 | 3 256
= $37*(12+88)=37*100=3700$.
? Phân tích $1-4x+4x^2$ thành nhân tử được
> $(1-2x)^2$ | $(1+2x)^2$ | $(1-4x)^2$ | $(1-2x)(1+2x)$
= $1-2*1*2x+(2x)^2=(1-2x)^2$.
?? Mỗi kết quả phân tích sau đúng hay sai?
+ $7x^2-14x=7x(x-2)$. :: $7x*x-7x*2$.
- $x^2+9=(x+3)^2$. :: $(x+3)^2=x^2+6x+9$.
+ $25-y^2=(5-y)(5+y)$. :: Hiệu hai bình phương.
- $x^2-x=x(x-0)$. :: $x^2-x=x(x-1)$.
?? Cho $A=x^3-9x$.
+ $A=x(x-3)(x+3)$. :: $x(x^2-9)$.
- $A=0$ chỉ khi $x=0$. :: Còn $x=3$, $x=-3$.
+ Tại $x=10$ thì $A=910$. :: $10*7*13=910$.
- $A$ có nhân tử $x-9$. :: $x^2-9=(x-3)(x+3)$.
?= Tính nhanh $65^2-35^2$. :: 3000
= $(65-35)(65+35)=30*100=3000$.
?= Tính giá trị của $x^2+2x+1$ tại $x=49$ bằng cách phân tích thành nhân tử. :: 2500
= $(x+1)^2=50^2=2500$.
?= Tìm số dương $x$ biết $x^2-49=0$. :: 7
= $(x-7)(x+7)=0$, $x>0$ nên $x=7$.
?= Tính giá trị của $x(y-4)-3(y-4)$ tại $x=23$, $y=9$. :: 100
= $(y-4)(x-3)=5*20=100$.
?! Phân tích thành nhân tử:<br>a) $10x^2y-15xy$; &nbsp; b) $16x^2-9y^2$; &nbsp; c) $x^2-14x+49$.
= a) $10x^2y-15xy=5xy(2x-3)$.<br>b) $16x^2-9y^2=(4x-3y)(4x+3y)$.<br>c) $x^2-14x+49=(x-7)^2$.
?! Phân tích thành nhân tử:<br>a) $5x^2-20$; &nbsp; b) $x^3+2x^2+x$; &nbsp; c) $ax-ay+2x-2y$.
= a) $5x^2-20=5(x-2)(x+2)$.<br>b) $x^3+2x^2+x=x(x+1)^2$.<br>c) $ax-ay+2x-2y=(x-y)(a+2)$.
?! Tìm $x$ biết: a) $4x^2-12x=0$; &nbsp; b) $x^2-10x+25=0$.
= a) $4x(x-3)=0$ nên $x=0$ hoặc $x=3$.<br>b) $(x-5)^2=0$ nên $x=5$.
== lt 45
? Phân tích $x^2+2x+1-y^2$ thành nhân tử được
> $(x+1-y)(x+1+y)$ | $(x-y)(x+y+1)$ | $(x+1-y)^2$ | $(x+y)(x-y+2)$
= $(x+1)^2-y^2=(x+1-y)(x+1+y)$.
? Phân tích $x^2+5x+6$ thành nhân tử được
> $(x+2)(x+3)$ | $(x+1)(x+6)$ | $(x-2)(x-3)$ | $(x+1)(x+5)$
= $x^2+2x+3x+6=x(x+2)+3(x+2)=(x+2)(x+3)$.
? Phân tích $x^2-4x-5$ thành nhân tử được
> $(x-5)(x+1)$ | $(x+5)(x-1)$ | $(x-4)(x-1)$ | $(x-5)(x-1)$
= $x^2+x-5x-5=x(x+1)-5(x+1)=(x-5)(x+1)$.
? Phân tích $x^3-x^2-4x+4$ thành nhân tử được
> $(x-1)(x-2)(x+2)$ | $(x-1)(x^2+4)$ | $(x+1)(x-2)(x+2)$ | $(x-1)(x-2)^2$
= $x^2(x-1)-4(x-1)=(x-1)(x^2-4)=(x-1)(x-2)(x+2)$.
? Phân tích $3x^2-6xy+3y^2$ thành nhân tử được
> $3(x-y)^2$ | $3(x+y)^2$ | $(3x-y)^2$ | $3(x-y)(x+y)$
= $3(x^2-2xy+y^2)=3(x-y)^2$.
? Phân tích $x^4-16$ thành nhân tử được
> $(x-2)(x+2)(x^2+4)$ | $(x^2-4)^2$ | $(x-2)^2(x+2)^2$ | $(x-4)(x+4)(x^2+1)$
= $(x^2-4)(x^2+4)=(x-2)(x+2)(x^2+4)$.
? Tổng các giá trị của $x$ thỏa mãn $x(x-4)=2(x-4)$ là
> 6 | 4 | 2 | 8
= $(x-4)(x-2)=0$ nên $x=4$ hoặc $x=2$, tổng là 6.
? Giá trị của $x^2-y^2-2y-1$ tại $x=93$, $y=6$ là
> 8 600 | 8 649 | 8 500 | 8 613
= $x^2-(y+1)^2=(x-y-1)(x+y+1)=86*100=8600$.
? Với số nguyên $n$, $n^3-n$ phân tích thành
> $(n-1)n(n+1)$ | $n(n-1)^2$ | $n^2(n-1)$ | $(n-1)(n+1)$
= $n(n^2-1)=(n-1)n(n+1)$.
? Hình chữ nhật có diện tích $x^2+7x+10$, một cạnh là $x+2$. Cạnh kia là
> $x+5$ | $x+8$ | $x+10$ | $x-5$
= $x^2+7x+10=(x+2)(x+5)$ nên cạnh kia là $x+5$.
?? Cho $B=x^2-6x+9-y^2$.
+ $B=(x-3-y)(x-3+y)$. :: $(x-3)^2-y^2$.
- $B=0$ chỉ khi $x=3$ và $y=0$. :: Còn nhiều trường hợp khác, ví dụ $x=5$, $y=2$.
+ Tại $x=103$, $y=0$ thì $B=10000$. :: $100^2$.
- Nhóm $(x^2-6x)+(9-y^2)$ cũng cho ngay nhân tử chung. :: $x(x-6)+(3-y)(3+y)$ không có nhân tử chung.
?? Xét bài toán: tìm $x$, biết $x^3-25x=0$.
+ Vế trái bằng $x(x-5)(x+5)$. :: $x(x^2-25)$.
+ Có ba giá trị của $x$ thỏa mãn. :: $0$; $5$; $-5$.
- Chia hai vế cho $x$ ta vẫn tìm đủ các giá trị của $x$. :: Mất giá trị $x=0$.
- Tổng các giá trị $x$ tìm được bằng 25. :: $0+5-5=0$.
?= Tính giá trị của $x^2-xy-5x+5y$ tại $x=55$, $y=35$. :: 1000
= $x(x-y)-5(x-y)=(x-y)(x-5)=20*50=1000$.
?= Tìm số dương $x$ biết $x^2+3x-18=0$. :: 3
= $(x-3)(x+6)=0$, $x>0$ nên $x=3$.
?= Tính nhanh $75^2+2*75*25+25^2$. :: 10000
= $(75+25)^2=100^2=10000$.
?= Cho $x-y=8$. Tính $x^2-2xy+y^2+3x-3y$. :: 88
= $(x-y)^2+3(x-y)=64+24=88$.
?! Phân tích thành nhân tử:<br>a) $x^2-y^2+4x+4$; &nbsp; b) $x^3+3x^2-9x-27$; &nbsp; c) $2x^3+16$.
= a) $x^2-y^2+4x+4=(x+2)^2-y^2=(x+2-y)(x+2+y)$.<br>b) $x^3+3x^2-9x-27=x^2(x+3)-9(x+3)=(x+3)^2(x-3)$.<br>c) $2x^3+16=2(x^3+8)=2(x+2)(x^2-2x+4)$.
?! Tìm $x$ biết:<br>a) $x^2(x-2)-9(x-2)=0$; &nbsp; b) $(2x-1)^2-(x+3)^2=0$.
= a) $(x-2)(x-3)(x+3)=0$ nên $x$ bằng 2; 3 hoặc $-3$.<br>b) $(2x-1-x-3)(2x-1+x+3)=(x-4)(3x+2)=0$. Vậy $x=4$ hoặc $x=-\f{2}{3}$.
?! Chứng minh với mọi số nguyên $n$: a) $n^2(n+1)+2n(n+1)$ chia hết cho 6; &nbsp; b) $(2n+3)^2-9$ chia hết cho 4.
= a) $n^2(n+1)+2n(n+1)=n(n+1)(n+2)$, là tích ba số nguyên liên tiếp nên chia hết cho 6.<br>b) $(2n+3)^2-9=(2n+3-3)(2n+3+3)=2n(2n+6)=4n(n+3)$, chia hết cho 4.
== nc 45
? Phân tích $x^4+4$ thành nhân tử được
> $(x^2+2x+2)(x^2-2x+2)$ | $(x^2+2)^2$ | $(x^2-2)(x^2+2)$ | $(x^2+4)(x^2+1)$
= $x^4+4x^2+4-4x^2=(x^2+2)^2-(2x)^2=(x^2+2x+2)(x^2-2x+2)$.
? Phân tích $2x^2-5x+3$ thành nhân tử được
> $(x-1)(2x-3)$ | $(x+1)(2x+3)$ | $(x-3)(2x-1)$ | $(2x-1)(x+3)$
= $2x^2-2x-3x+3=2x(x-1)-3(x-1)=(x-1)(2x-3)$.
? Biết $x^2+y^2=2x+4y-5$. Giá trị của $x+y$ là
> 3 | 5 | 1 | $-3$
= $(x-1)^2+(y-2)^2=0$ nên $x=1$, $y=2$, $x+y=3$.
? Phân tích $(x^2+x)^2-14(x^2+x)+24$ thành nhân tử được
> $(x-1)(x+2)(x-3)(x+4)$ | $(x+1)(x-2)(x+3)(x-4)$ | $(x^2+x-2)(x^2+x+12)$ | $(x-1)(x-2)(x-3)(x-4)$
= Đặt $t=x^2+x$: $t^2-14t+24=(t-2)(t-12)$. $x^2+x-2=(x-1)(x+2)$; $x^2+x-12=(x-3)(x+4)$.
? Số cặp số nguyên $x$, $y$ thỏa mãn $xy+x+y=4$ là
> 4 | 2 | 3 | 6
= $(x+1)(y+1)=5$; 5 có 4 cách viết thành tích hai số nguyên có thứ tự: $1*5$; $5*1$ và hai cách với số âm.
? Tam giác có ba cạnh $a$, $b$, $c$ thỏa mãn $a^2-b^2+ac-bc=0$ là tam giác
> cân | vuông | đều | tù
= $(a-b)(a+b)+c(a-b)=(a-b)(a+b+c)=0$ nên $a=b$, tam giác cân.
? Với $n$ nguyên, $n^4-n^2$ luôn chia hết cho
> 12 | 24 | 8 | 5
= $n^2(n-1)(n+1)$: chia hết cho 3 và cho 4 nên chia hết cho 12 (với $n=2$ giá trị là 12).
? Phân tích $x^5+x+1$ thành nhân tử, một nhân tử là
> $x^2+x+1$ | $x^2-x+1$ | $x+1$ | $x^2+1$
= $x^5-x^2+x^2+x+1=x^2(x-1)(x^2+x+1)+(x^2+x+1)$ nên có nhân tử $x^2+x+1$.
?? Cho $C=(x+1)(x+2)(x+3)(x+4)+1$.
+ $(x+1)(x+4)=x^2+5x+4$. :: Khai triển.
+ $C=(x^2+5x+5)^2$. :: Đặt $t=x^2+5x+5$: $(t-1)(t+1)+1=t^2$.
- $C$ có thể nhận giá trị âm. :: $C$ là một bình phương.
- Tại $x=0$ thì $C=24$. :: $24+1=25$.
?? Cho $a$, $b$, $c$ là ba cạnh của một tam giác.
+ $a^2-(b-c)^2>0$. :: $(a-b+c)(a+b-c)$ là tích hai số dương.
+ $(a+b)^2-c^2>0$. :: $(a+b-c)(a+b+c)>0$.
- Nếu $a^2+bc=b^2+ac$ thì tam giác đều. :: $(a-b)(a+b-c)=0$ nên $a=b$: tam giác cân.
- $a^2-b^2-c^2-2bc>0$. :: Bằng $a^2-(b+c)^2<0$.
?= Cho $x+y=5$, $xy=3$. Tính $x^3y+2x^2y^2+xy^3$. :: 75
= $xy(x^2+2xy+y^2)=xy(x+y)^2=3*25=75$.
?= Tìm số tự nhiên $n$ để $n^2+4n-5$ là số nguyên tố. :: 2
= $(n-1)(n+5)$ là số nguyên tố khi $n-1=1$, $n=2$; giá trị là $7$.
?= Tính $\f{2027^3-2027}{2026*2028}$. :: 2027
= $2027^3-2027=2027*(2027-1)(2027+1)=2027*2026*2028$, chia cho $2026*2028$ được $2027$.
?! Phân tích thành nhân tử:<br>a) $x^2-7x+12$; &nbsp; b) $3x^2+5x-2$; &nbsp; c) $x^4+x^2+1$.
= a) $x^2-7x+12=x^2-3x-4x+12=(x-3)(x-4)$.<br>b) $3x^2+5x-2=3x^2+6x-x-2=(x+2)(3x-1)$.<br>c) $x^4+x^2+1=(x^2+1)^2-x^2=(x^2-x+1)(x^2+x+1)$.
?! Tìm các số nguyên $x$, $y$ biết $xy-2x+3y=11$.
= $x(y-2)+3(y-2)=11-6$, tức là $(x+3)(y-2)=5$.<br>Các trường hợp: $x+3=1$, $y-2=5$: $x=-2$, $y=7$; $x+3=5$, $y-2=1$: $x=2$, $y=3$;<br>$x+3=-1$, $y-2=-5$: $x=-4$, $y=-3$; $x+3=-5$, $y-2=-1$: $x=-8$, $y=1$.
?! Chứng minh rằng với mọi số nguyên $n$ lẻ, $n^3+3n^2-n-3$ chia hết cho 48.
= $n^3+3n^2-n-3=n^2(n+3)-(n+3)=(n+3)(n-1)(n+1)$.<br>Đặt $n=2k+1$: $(2k+4)*2k*(2k+2)=8k(k+1)(k+2)$.<br>$k(k+1)(k+2)$ chia hết cho 6 nên biểu thức chia hết cho $8*6=48$.
?! Cho $a+b+c=0$. Chứng minh $a^3+a^2c-abc+b^2c+b^3=0$.
= $a^3+b^3+c(a^2-ab+b^2)=(a+b)(a^2-ab+b^2)+c(a^2-ab+b^2)=(a+b+c)(a^2-ab+b^2)$.<br>Vì $a+b+c=0$ nên biểu thức bằng 0.
""")
