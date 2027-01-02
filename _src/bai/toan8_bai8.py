from t8 import doc
KEY, PHIEU, BAI_TAP = doc(8, r"""
== I. Hình thành kiến thức
# c tong Hoạt động 1. Tổng hai lập phương
Thực hiện phép nhân $(A+B)(A^2-AB+B^2)$.
| a) $A*(A^2-AB+B^2)=$ [[A³ − A²B + AB²|A³ + A²B + AB²|A³ − AB + B²]].
| b) $B*(A^2-AB+B^2)=$ [[A²B − AB² + B³|A²B + AB² + B³|A² − AB² + B³]].
| c) Cộng lại: $(A+B)(A^2-AB+B^2)=$ [[A³ + B³|(A + B)³|A³ − B³]].
! $A^3+B^3=(A+B)(A^2-AB+B^2)$. Trong nhân tử thứ hai, hạng tử ở giữa là $-AB$, không phải $-2AB$.
# c hieu Hoạt động 2. Hiệu hai lập phương
Tương tự, $(A-B)(A^2+AB+B^2)=A^3-B^3$.
| a) $x^3-8=x^3-2^3=(x-2)($ [[x² + 2x + 4|x² − 2x + 4|x² + 4x + 4]] $)$.
| b) $x^3+27=(x+3)($ [[x² − 3x + 9|x² + 3x + 9|x² − 6x + 9]] $)$.
| c) $(2x-1)(4x^2+2x+1)=$ [[8x³ − 1|8x³ + 1|(2x − 1)³]].
! $A^3-B^3=(A-B)(A^2+AB+B^2)$. Dấu trong nhân tử thứ nhất giống dấu ở vế trái, dấu của $AB$ thì ngược lại; không có số 2 ở $AB$.
# c pb Hoạt động 3. Phân biệt hai hằng đẳng thức
- a) $(x-y)^3$ :: [[Lập phương của một hiệu|Hiệu hai lập phương]]
- b) $x^3-y^3$ :: [[Hiệu hai lập phương|Lập phương của một hiệu]]
- c) $x^3+125$ :: [[Tổng hai lập phương|Lập phương của một tổng]]
- d) $(x+5)^3$ :: [[Lập phương của một tổng|Tổng hai lập phương]]
# c bay Hoạt động 4. Bảy hằng đẳng thức đáng nhớ
Em nhớ lại các hằng đẳng thức đã học ở Bài 6, 7, 8 và hoàn thành bảng tổng kết.
- 1) $A^2-B^2$ :: [[(A − B)(A + B)|(A − B)²]]
- 2) $(A+B)^2$ :: [[A² + 2AB + B²|A² + AB + B²]]
- 3) $(A-B)^2$ :: [[A² − 2AB + B²|A² − 2AB − B²]]
- 4) $(A+B)^3$ :: [[A³ + 3A²B + 3AB² + B³|A³ + A²B + AB² + B³]]
- 5) $(A-B)^3$ :: [[A³ − 3A²B + 3AB² − B³|A³ − 3A²B − 3AB² − B³]]
- 6) $A^3+B^3$ :: [[(A + B)(A² − AB + B²)|(A + B)(A² + AB + B²)]]
- 7) $A^3-B^3$ :: [[(A − B)(A² + AB + B²)|(A − B)(A² − AB + B²)]]
== II. Luyện tập
# c b1 Bài 1. Viết thành tích hoặc thành tổng
Chọn kết quả đúng.
- a) $x^3+1$ :: [[(x + 1)(x² − x + 1)|(x + 1)(x² + x + 1)|(x + 1)³]]
- b) $x^3-64$ :: [[(x − 4)(x² + 4x + 16)|(x − 4)(x² + 8x + 16)|(x − 4)³]]
- c) $(x+y)(x^2-xy+y^2)$ :: [[x³ + y³|x³ − y³|(x + y)³]]
- d) $(3-x)(9+3x+x^2)$ :: [[27 − x³|27 + x³|9 − x³]]
# v b2 Bài 2. Rút gọn rồi tính giá trị
Cho $A=(x+2)(x^2-2x+4)-x(x^2-3)$. Rút gọn $A$ rồi tính giá trị tại $x=-4$.
> $A=x^3+8-x^3+3x=3x+8$.<br>Tại $x=-4$: $A=-12+8=-4$.
# v b3 Bài 3. Tìm chỗ sai
Bạn Hân viết $8x^3+y^3=(8x+y)(64x^2-8xy+y^2)$. Hân sai ở đâu? Sửa lại.
> $8x^3=(2x)^3$ chứ không phải $(8x)^3$.<br>Đúng là $8x^3+y^3=(2x+y)(4x^2-2xy+y^2)$.
== III. Vận dụng
# v vd Bài 4. Hai bể hình lập phương
Hai bể nước hình lập phương có cạnh $a$ và $b$ (m), biết $a+b=5$ và $ab=6$.<br>a) Viết tổng thể tích hai bể dưới dạng tích.<br>b) Tính tổng thể tích mà không cần tìm $a$, $b$.
> a) $a^3+b^3=(a+b)(a^2-ab+b^2)$ (m³).<br>b) $a^2+b^2=(a+b)^2-2ab=25-12=13$. Do đó $a^3+b^3=5*(13-6)=35$ (m³).
""", r"""
== cb 40
? $a^3+b^3$ bằng
> $(a+b)(a^2-ab+b^2)$ | $(a+b)(a^2+ab+b^2)$ | $(a+b)^3$ | $(a-b)(a^2+ab+b^2)$
= Tổng hai lập phương: $(a+b)(a^2-ab+b^2)$.
? $a^3-b^3$ bằng
> $(a-b)(a^2+ab+b^2)$ | $(a-b)(a^2-ab+b^2)$ | $(a-b)^3$ | $(a-b)(a^2+2ab+b^2)$
= Hiệu hai lập phương: $(a-b)(a^2+ab+b^2)$.
? $x^3+8$ bằng
> $(x+2)(x^2-2x+4)$ | $(x+2)(x^2+2x+4)$ | $(x+2)(x^2-4x+4)$ | $(x+8)(x^2-8x+64)$
= $x^3+2^3=(x+2)(x^2-2x+4)$.
? $x^3-27$ bằng
> $(x-3)(x^2+3x+9)$ | $(x-3)(x^2-3x+9)$ | $(x-3)(x^2+6x+9)$ | $(x-3)^3$
= $x^3-3^3=(x-3)(x^2+3x+9)$.
? $(x-1)(x^2+x+1)$ bằng
> $x^3-1$ | $x^3+1$ | $(x-1)^3$ | $x^3-3x^2+1$
= Hiệu hai lập phương: $x^3-1$.
? $(x+5)(x^2-5x+25)$ bằng
> $x^3+125$ | $x^3-125$ | $x^3+25$ | $(x+5)^3$
= $x^3+5^3=x^3+125$.
? Biết $x^3-125=(x-5)*M$. Đa thức $M$ là
> $x^2+5x+25$ | $x^2+10x+25$ | $x^2-5x+25$ | $x^2+25$
= $x^3-5^3=(x-5)(x^2+x*5+5^2)$ nên $M=x^2+5x+25$.
? $8x^3-1$ bằng
> $(2x-1)(4x^2+2x+1)$ | $(2x-1)(4x^2-2x+1)$ | $(8x-1)(64x^2+8x+1)$ | $(2x-1)(4x^2+4x+1)$
= $(2x)^3-1=(2x-1)(4x^2+2x+1)$.
? Điền vào chỗ trống: $(x+4)(x^2-...+16)=x^3+64$
> $4x$ | $8x$ | $16x$ | $2x$
= Hạng tử giữa là $x*4=4x$.
? Điền vào chỗ trống: $x^3-y^3=(x-y)(x^2+...+y^2)$
> $xy$ | $2xy$ | $-xy$ | $-2xy$
= Hạng tử giữa là $xy$.
? $64+y^3$ bằng
> $(4+y)(16-4y+y^2)$ | $(4+y)(16+4y+y^2)$ | $(8+y)(64-8y+y^2)$ | $(4+y)(16-8y+y^2)$
= $4^3+y^3=(4+y)(16-4y+y^2)$.
? Giá trị của $(x-2)(x^2+2x+4)$ tại $x=3$ là
> 19 | 1 | 35 | 27
= $x^3-8=27-8=19$.
? Khẳng định nào đúng?
> $x^3-y^3!=(x-y)^3$ với $x=2$, $y=1$ | $x^3+y^3=(x+y)^3$ với mọi $x$, $y$ | $x^3-y^3=(x-y)^3$ với mọi $x$, $y$ | $x^3+1=(x+1)^3$ với mọi $x$
= Với $x=2$, $y=1$: $x^3-y^3=7$ còn $(x-y)^3=1$.
? $27x^3+8y^3$ bằng
> $(3x+2y)(9x^2-6xy+4y^2)$ | $(3x+2y)(9x^2+6xy+4y^2)$ | $(3x+2y)(9x^2-12xy+4y^2)$ | $(27x+8y)(x^2-xy+y^2)$
= $(3x)^3+(2y)^3=(3x+2y)(9x^2-6xy+4y^2)$.
?? Mỗi đẳng thức sau đúng hay sai?
+ $x^3+y^3=(x+y)(x^2-xy+y^2)$. :: Tổng hai lập phương.
- $x^3-1=(x-1)(x^2-x+1)$. :: Phải là $(x-1)(x^2+x+1)$.
+ $(x+2)(x^2-2x+4)-8=x^3$. :: $x^3+8-8$.
- $(x-3)(x^2+6x+9)=x^3-27$. :: Phải là $(x-3)(x^2+3x+9)=x^3-27$.
?? Cho $A=(x-3)(x^2+3x+9)$.
+ $A=x^3-27$. :: Hiệu hai lập phương.
+ Tại $x=0$ thì $A=-27$. :: $0-27$.
- $A=0$ khi $x=9$. :: Khi $x=3$.
- $A+27=x^2$. :: Bằng $x^3$.
?= Tính giá trị của $(x+1)(x^2-x+1)$ tại $x=5$. :: 126
= $x^3+1=125+1=126$.
?= Tìm $m$ biết $(x-5)(x^2+mx+25)=x^3-125$. :: 5
= Hạng tử giữa là $5x$ nên $m=5$.
?= Tính giá trị của $(2x-3)(4x^2+6x+9)$ tại $x=2$. :: 37
= $8x^3-27=64-27=37$.
?= Cho $a+b=4$ và $a^2-ab+b^2=7$. Tính $a^3+b^3$. :: 28
= $(a+b)(a^2-ab+b^2)=4*7=28$.
?! Viết dưới dạng tích:<br>a) $x^3+216$; &nbsp; b) $125-y^3$; &nbsp; c) $8x^3+27y^3$.
= a) $x^3+216=(x+6)(x^2-6x+36)$.<br>b) $125-y^3=(5-y)(25+5y+y^2)$.<br>c) $8x^3+27y^3=(2x+3y)(4x^2-6xy+9y^2)$.
?! Viết dưới dạng tổng hoặc hiệu hai lập phương:<br>a) $(x+10)(x^2-10x+100)$; &nbsp; b) $(3x-y)(9x^2+3xy+y^2)$.
= a) $(x+10)(x^2-10x+100)=x^3+1000$.<br>b) $(3x-y)(9x^2+3xy+y^2)=27x^3-y^3$.
?! Rút gọn $B=(x-2)(x^2+2x+4)-x^3+5x$ rồi tính giá trị tại $x=2$.
= $B=x^3-8-x^3+5x=5x-8$. Tại $x=2$: $B=10-8=2$.
== lt 45
? Rút gọn $(x+1)(x^2-x+1)-(x-1)(x^2+x+1)$ được
> 2 | 0 | $2x^3$ | $-2$
= $x^3+1-(x^3-1)=2$.
? $x^6-y^3$ bằng
> $(x^2-y)(x^4+x^2y+y^2)$ | $(x^2-y)(x^4-x^2y+y^2)$ | $(x^3-y)(x^3+y)$ | $(x^2-y)^3$
= $(x^2)^3-y^3=(x^2-y)(x^4+x^2y+y^2)$.
? Cho $x+y=6$, $xy=8$. Giá trị của $x^3+y^3$ là
> 72 | 216 | 168 | 120
= $x^2-xy+y^2=36-24=12$; $6*12=72$.
? Cho $x-y=3$, $xy=10$. Giá trị của $x^3-y^3$ là
> 117 | 27 | 57 | 90
= $x^2+xy+y^2=9+30=39$; $3*39=117$.
? Tìm $x$ biết $(x+2)(x^2-2x+4)-x(x^2-4)=20$
> $x=3$ | $x=7$ | $x=-3$ | $x=2$
= $x^3+8-x^3+4x=4x+8$; $4x+8=20$ nên $x=3$.
? $(x+3)^3-27$ bằng
> $x(x^2+9x+27)$ | $x(x^2+27)$ | $x(x^2-9x+27)$ | $x^3$
= $(x+3-3)[(x+3)^2+3(x+3)+9]=x(x^2+9x+27)$.
? $\f{1}{8}x^3+y^3$ bằng
> $(\f{1}{2}x+y)(\f{1}{4}x^2-\f{1}{2}xy+y^2)$ | $(\f{1}{8}x+y)(\f{1}{64}x^2-\f{1}{8}xy+y^2)$ | $(\f{1}{2}x+y)(\f{1}{4}x^2+\f{1}{2}xy+y^2)$ | $(\f{1}{2}x+y)^3$
= $(\f{1}{2}x)^3+y^3=(\f{1}{2}x+y)(\f{1}{4}x^2-\f{1}{2}xy+y^2)$.
? Số $11^3+9^3$ chia hết cho
> 20 | 19 | 21 | 23
= $11^3+9^3=(11+9)*(121-99+81)=20*103$, chia hết cho 20.
? Rút gọn $(x-y)(x^2+xy+y^2)+2y^3$ được
> $x^3+y^3$ | $x^3-y^3$ | $x^3+3y^3$ | $(x+y)^3$
= $x^3-y^3+2y^3=x^3+y^3$.
? Biểu thức $(x+y)^3-(x^3+y^3)$ bằng
> $3xy(x+y)$ | 0 | $xy(x+y)$ | $3x^2y^2$
= $3x^2y+3xy^2=3xy(x+y)$.
?? Cho $a+b=5$, $ab=4$.
+ $a^2-ab+b^2=13$. :: $25-3*4=13$.
+ $a^3+b^3=65$. :: $5*13=65$.
- $a^2+b^2=21$. :: $25-8=17$.
- $a^3+b^3=(a+b)^3$. :: $125!=65$.
?? Cho $Q=(2x+1)(4x^2-2x+1)-8(x^3-2)$.
+ $(2x+1)(4x^2-2x+1)=8x^3+1$. :: Tổng hai lập phương.
+ $Q$ không phụ thuộc vào $x$. :: $Q=17$.
- $Q=-15$. :: $8x^3+1-8x^3+16=17$.
- Tại $x=1$, $Q$ lớn hơn giá trị của $Q$ tại $x=0$. :: Luôn bằng 17.
?= Cho $x-y=2$, $x^2+y^2=20$. Tính $x^3-y^3$. :: 56
= $2xy=20-4=16$, $xy=8$; $x^3-y^3=2*(20+8)=56$.
?= Tìm $x$ biết $(x-1)(x^2+x+1)-x(x-2)(x+2)=11$. :: 3
= $x^3-1-x^3+4x=4x-1$; $4x-1=11$ nên $x=3$.
?= Tính giá trị của $(x+4)(x^2-4x+16)-(50+x^3)$. :: 14
= $x^3+64-50-x^3=14$.
?= Cho $a^3+b^3=35$, $a+b=5$. Tính $ab$. :: 6
= $125-3*5*ab=35$ nên $15ab=90$, $ab=6$.
?! Rút gọn:<br>a) $(x+y)(x^2-xy+y^2)+(x-y)(x^2+xy+y^2)$;<br>b) $(3x+1)(9x^2-3x+1)-27(x^3-1)$.
= a) $(x^3+y^3)+(x^3-y^3)=2x^3$.<br>b) $27x^3+1-27x^3+27=28$.
?! Chứng minh: a) $a^3+b^3=(a+b)^3-3ab(a+b)$; &nbsp; b) $a^3-b^3=(a-b)^3+3ab(a-b)$.
= a) $(a+b)^3-3ab(a+b)=(a+b)[(a+b)^2-3ab]=(a+b)(a^2-ab+b^2)=a^3+b^3$.<br>b) $(a-b)^3+3ab(a-b)=(a-b)[(a-b)^2+3ab]=(a-b)(a^2+ab+b^2)=a^3-b^3$.
?! Từ khối gỗ lập phương cạnh $x$ (cm), người ta cắt bỏ một khối lập phương nhỏ cạnh 4 cm ở một góc ($x>4$).<br>a) Viết thể tích phần còn lại dưới dạng tích.<br>b) Tính thể tích đó khi $x=10$ bằng hai cách.
= a) $x^3-64=(x-4)(x^2+4x+16)$ (cm³).<br>b) Cách 1: $1000-64=936$. Cách 2: $6*(100+40+16)=6*156=936$ (cm³).
== nc 45
? $x^6-1$ viết thành tích của bốn nhân tử là
> $(x-1)(x+1)(x^2+x+1)(x^2-x+1)$ | $(x-1)^2(x+1)^2(x^2+1)$ | $(x-1)(x+1)(x^2+1)(x^2-1)$ | $(x-1)(x+1)(x^2+x+1)^2$
= $(x^3-1)(x^3+1)=(x-1)(x^2+x+1)(x+1)(x^2-x+1)$.
? Cho $x+y=1$. Giá trị của $x^3+y^3+3xy$ là
> 1 | 0 | 3 | 2
= $x^3+y^3=1-3xy$ nên tổng bằng 1.
? Cho $x+y=2$. Giá trị nhỏ nhất của $x^3+y^3$ là
> 2 | 8 | 0 | 1
= $x^3+y^3=8-6xy$, mà $xy<=1$ vì $(x+y)^2>=4xy$; nên $x^3+y^3>=2$.
? Với số tự nhiên $n$ lẻ bất kì, $5^n+2^n$ luôn chia hết cho 7. Với $n=3$ thì thương là
> 19 | 7 | 39 | 29
= $5^3+2^3=(5+2)*(25-10+4)=7*19$.
? Biết $a^3-b^3=26$ và $a-b=2$. Giá trị của $ab$ là
> 3 | 4 | 6 | 13
= $8+3ab*2=26$ nên $ab=3$.
? Với mọi $x$ ta có $x^2-x+1>0$. Các giá trị của $x$ thỏa mãn $x^3+1=0$ là
> chỉ $x=-1$ | chỉ $x=1$ | $x=1$ và $x=-1$ | không có giá trị nào
= $(x+1)(x^2-x+1)=0$ mà $x^2-x+1$ khác 0 nên $x+1=0$, $x=-1$.
? Cho $a+b+c=0$ và $abc=5$. Giá trị của $a^3+b^3+c^3$ là
> 15 | 5 | 125 | 0
= $a^3+b^3+c^3=3abc=15$.
? Rút gọn $\f{(x^3+y^3)}{(x+y)}-(x-y)^2$ với $x+y!=0$ được
> $xy$ | $-xy$ | $3xy$ | 0
= $x^2-xy+y^2-x^2+2xy-y^2=xy$.
?? Cho $x+y=3$ và $x^2+y^2=5$.
+ $xy=2$. :: $(9-5):2=2$.
+ $x^3+y^3=9$. :: $3*(5-2)=9$.
- $x^4+y^4=25$. :: $25-2*4=17$.
- $x^6+y^6=81$. :: $9^2-2*8=65$.
?? Cho $n$ là số nguyên.
+ $(n+1)^3+(n-1)^3$ luôn chia hết cho $2n$ khi $n!=0$. :: Bằng $2n(n^2+3)$.
+ $(n+2)^3-n^3$ luôn là số chẵn. :: Bằng $2(3n^2+6n+4)$.
- $n^3-n$ chỉ chia hết cho 6 khi $n$ chẵn. :: $(n-1)n(n+1)$ luôn chia hết cho 6.
- $n^3+1$ là số nguyên tố với mọi $n>1$. :: $(n+1)(n^2-n+1)$ là tích hai số lớn hơn 1.
?= Cho $x+\f{1}{x}=4$. Tính $x^3+\f{1}{x^3}$. :: 52
= $4*(x^2-1+\f{1}{x^2})=4*(14-1)=52$.
?= Cho $a-b=1$. Tính $a^3-b^3-3ab$. :: 1
= $a^3-b^3=(a-b)^3+3ab(a-b)=1+3ab$ nên kết quả là $1$.
?= Tìm số tự nhiên $n$ để $n^3-8$ là số nguyên tố. :: 3
= $(n-2)(n^2+2n+4)$ là số nguyên tố khi $n-2=1$, $n=3$: $27-8=19$ là số nguyên tố.
?! Chứng minh: a) $35^3+13^3$ chia hết cho 48; &nbsp; b) $n^3+11n$ chia hết cho 6 với mọi số nguyên $n$.
= a) $35^3+13^3=(35+13)(35^2-35*13+13^2)=48*(35^2-35*13+13^2)$, chia hết cho 48.<br>b) $n^3+11n=n^3-n+12n=(n-1)n(n+1)+12n$. Tích ba số nguyên liên tiếp chia hết cho 6, $12n$ chia hết cho 6 nên tổng chia hết cho 6.
?! Cho $a+b=1$. Tính giá trị của $M=2(a^3+b^3)-3(a^2+b^2)$.
= $a^3+b^3=1-3ab$; $a^2+b^2=1-2ab$.<br>$M=2(1-3ab)-3(1-2ab)=2-6ab-3+6ab=-1$.
?! Chứng minh: nếu $a+b+c=0$ thì $a^3+b^3+c^3=3abc$. Áp dụng viết $(x-y)^3+(y-z)^3+(z-x)^3$ thành tích.
= Từ $a+b+c=0$ có $c=-(a+b)$.<br>$a^3+b^3+c^3=a^3+b^3-(a+b)^3=-3ab(a+b)=3abc$.<br>Vì $(x-y)+(y-z)+(z-x)=0$ nên $(x-y)^3+(y-z)^3+(z-x)^3=3(x-y)(y-z)(z-x)$.
?! Tìm các cặp số nguyên dương $x$, $y$ biết $x^3-y^3=19$.
= $(x-y)(x^2+xy+y^2)=19$. Vì $x>y>0$ và 19 là số nguyên tố, $x^2+xy+y^2>x-y$ nên $x-y=1$, $x^2+xy+y^2=19$.<br>Thay $x=y+1$: $3y^2+3y+1=19$, $y^2+y-6=0$, $(y-2)(y+3)=0$. Lấy $y=2$, $x=3$. Kiểm tra: $27-8=19$.
""")
