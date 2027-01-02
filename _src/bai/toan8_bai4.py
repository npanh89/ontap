from t8 import doc
KEY, PHIEU, BAI_TAP = doc(4, r"""
== I. Hình thành kiến thức
# c dn Hoạt động 1. Nhân hai đơn thức
Muốn nhân hai đơn thức, ta nhân hai hệ số với nhau và nhân hai phần biến với nhau.
- a) $2x*5x^2$ :: [[10x³|7x³|10x²]]
- b) $(-3xy)*4x^2y$ :: [[−12x³y²|12x³y²|−12x²y]]
- c) $\f{1}{2}x^2y^3*6xy$ :: [[3x³y⁴|3x²y³|13/2 x³y⁴]]
# c dd Hoạt động 2. Nhân đơn thức với đa thức
Tính $2x^2y*(3x-5y+1)$.
| a) $2x^2y*3x=$ [[6x³y|5x³y|6x²y]]
| b) $2x^2y*(-5y)=$ [[−10x²y²|10x²y²|−10x²y]]
| c) $2x^2y*1=$ [[2x²y|2xy|1]]
| d) Cộng các tích: $2x^2y*(3x-5y+1)=$ [[6x³y − 10x²y² + 2x²y|6x³y + 10x²y² + 2x²y|6x³y − 10x²y² + 1]].
! Nhân đơn thức với đa thức: nhân đơn thức với <b>từng hạng tử</b> của đa thức rồi cộng các tích với nhau.
# c dt Hoạt động 3. Nhân đa thức với đa thức
Tính $(x+2y)(3x-y)$.
| a) $x*(3x-y)=$ [[3x² − xy|3x² + xy|3x − xy]]
| b) $2y*(3x-y)=$ [[6xy − 2y²|6xy + 2y²|5xy − 2y²]]
| c) Cộng lại và thu gọn: $(x+2y)(3x-y)=$ [[3x² + 5xy − 2y²|3x² + 7xy − 2y²|3x² − 2y²]].
! Nhân hai đa thức: nhân <b>mỗi hạng tử</b> của đa thức này với <b>từng hạng tử</b> của đa thức kia rồi cộng các tích. Sau đó thu gọn.
! Phép nhân đa thức cũng có các tính chất giống phép nhân số: giao hoán $A*B=B*A$; kết hợp $(A*B)*C=A*(B*C)$; phân phối đối với phép cộng $A*(B+C)=A*B+A*C$.
# c hh Hoạt động 4. Minh họa bằng diện tích
Hình chữ nhật có hai cạnh $a+b$ và $c+d$ được chia thành 4 hình chữ nhật nhỏ.@hinh("A 0 0;B 5 0;C 5 3;D 0 3;E 3 0;F 3 3;G 0 2;H 5 2","ABCDA EF GH",ghi="AE:a;EB:b;AG:c;GD:d",an="A B C D E F G H",w=240)@
| a) Diện tích bốn hình nhỏ là $ac$, $bc$, $ad$ và [[bd|ab|cd]].
| b) Diện tích hình lớn: $(a+b)(c+d)=$ [[ac + ad + bc + bd|ac + bd|ab + cd]].
== II. Luyện tập
# c b1 Bài 1. Tính nhanh
Chọn kết quả đúng.
- a) $3x(x-4)$ :: [[3x² − 12x|3x² − 4|3x² + 12x]]
- b) $-xy(2x-y)$ :: [[−2x²y + xy²|−2x²y − xy²|2x²y − xy²]]
- c) $(x+3)(x-2)$ :: [[x² + x − 6|x² − x − 6|x² + 5x − 6]]
- d) $(x-1)(x-5)$ :: [[x² − 6x + 5|x² + 6x + 5|x² − 6x − 5]]
# v b2 Bài 2. Nhân hai đa thức
Tính $(x-2y)(x^2+xy-3)$.
> $x*(x^2+xy-3)=x^3+x^2y-3x$.<br>$-2y*(x^2+xy-3)=-2x^2y-2xy^2+6y$.<br>Cộng lại: $x^3-x^2y-2xy^2-3x+6y$.
# v b3 Bài 3. Tìm chỗ sai
Bạn Long viết $(x+4)(x-3)=x^2-12$. Long sai ở đâu? Sửa lại.
> Long chỉ nhân hạng tử đầu với hạng tử đầu, hạng tử cuối với hạng tử cuối, bỏ sót $x*(-3)$ và $4*x$.<br>$(x+4)(x-3)=x^2-3x+4x-12=x^2+x-12$.
== III. Vận dụng
# v vd Bài 4. Mở rộng sân bóng
Sân bóng hình chữ nhật dài $x$ (m), rộng $y$ (m). Người ta tăng chiều dài thêm 6 m, chiều rộng thêm 4 m.<br>a) Viết đa thức biểu thị diện tích sân mới.<br>b) Diện tích tăng thêm bao nhiêu? Tính khi $x=40$, $y=20$.
> a) $(x+6)(y+4)=xy+4x+6y+24$ (m²).<br>b) Tăng thêm $4x+6y+24$ (m²). Khi $x=40$, $y=20$: $160+120+24=304$ (m²).
""", r"""
== cb 45
? $2x(x+3)$ bằng
> $2x^2+6x$ | $2x^2+3$ | $2x^2+5x$ | $3x+3$
= $2x*x+2x*3=2x^2+6x$.
? $-3x(x-2)$ bằng
> $-3x^2+6x$ | $-3x^2-6x$ | $-3x^2-2$ | $3x^2-6x$
= $-3x*x+(-3x)*(-2)=-3x^2+6x$.
? $xy(x+y)$ bằng
> $x^2y+xy^2$ | $x^2y^2$ | $x^2+y^2$ | $2x^2y$
= $xy*x+xy*y=x^2y+xy^2$.
? $(x+1)(x+2)$ bằng
> $x^2+3x+2$ | $x^2+2$ | $x^2+2x+2$ | $x^2+3x+3$
= $x^2+2x+x+2=x^2+3x+2$.
? $(x-3)(x+4)$ bằng
> $x^2+x-12$ | $x^2-x-12$ | $x^2+7x-12$ | $x^2-12$
= $x^2+4x-3x-12=x^2+x-12$.
? $(2x+1)(x-1)$ bằng
> $2x^2-x-1$ | $2x^2+x-1$ | $2x^2-1$ | $2x^2-3x-1$
= $2x^2-2x+x-1=2x^2-x-1$.
? $(x-y)(2x+y)$ bằng
> $2x^2-xy-y^2$ | $2x^2+xy-y^2$ | $2x^2-y^2$ | $2x^2-3xy-y^2$
= $2x^2+xy-2xy-y^2=2x^2-xy-y^2$.
? $\f{1}{2}x(4x-6)$ bằng
> $2x^2-3x$ | $2x^2-6x$ | $4x^2-3x$ | $2x^2-3$
= $\f{1}{2}x*4x-\f{1}{2}x*6=2x^2-3x$.
? Tích $4x^2*(x-2y+1)$ có bao nhiêu hạng tử?
> 3 | 2 | 1 | 4
= $4x^3-8x^2y+4x^2$ có 3 hạng tử.
? Hệ số của $x$ trong tích $(x-5)(x+2)$ là
> $-3$ | 3 | $-10$ | 7
= $x^2+2x-5x-10=x^2-3x-10$, hệ số của $x$ là $-3$.
? Diện tích hình chữ nhật có hai cạnh $x+5$ và $x$ là
> $x^2+5x$ | $x^2+5$ | $2x+5$ | $4x+10$
= $x(x+5)=x^2+5x$.
? $a(b-c)+ac$ bằng
> $ab$ | $ab-2ac$ | $ab+2ac$ | $ac$
= $ab-ac+ac=ab$.
? Giá trị của $x(x-y)+y(x-y)$ tại $x=3$, $y=1$ là
> 8 | 10 | 4 | 6
= $3*2+1*2=8$.
? Hạng tử tự do của tích $(x-3)(x-7)$ là
> 21 | $-21$ | $-10$ | 10
= $(-3)*(-7)=21$.
?? Cho $A=(x+2)(x-5)$.
+ $A=x^2-3x-10$. :: $x^2-5x+2x-10$.
- Hệ số tự do của $A$ là 10. :: $2*(-5)=-10$.
+ Tại $x=5$ thì $A=0$. :: $5-5=0$.
- $A+3x=x^2+10$. :: $A+3x=x^2-10$.
?? Mỗi khẳng định sau đúng hay sai?
+ $x(y+z)=xy+xz$. :: Tính chất phân phối.
- $(a+b)(c+d)=ac+bd$. :: Thiếu $ad$ và $bc$.
+ $-2(x-3)=-2x+6$. :: $-2*(-3)=6$.
- $x^2(x+1)=x^3+1$. :: $x^2(x+1)=x^3+x^2$.
?= Tính giá trị của $(x+1)(x-2)$ tại $x=6$. :: 28
= $7*4=28$.
?= Hệ số của $x^2$ trong tích $3x(2x^2-5x+1)$ là bao nhiêu? :: -15
= $3x(2x^2-5x+1)=6x^3-15x^2+3x$, hệ số là $-15$.
?= $(x+a)(x+3)=x^2+7x+12$. Tìm $a$. :: 4
= $a+3=7$ nên $a=4$; kiểm tra $4*3=12$.
?= Tính giá trị của $x(y-2)-y(x-2)$ tại $x=3$, $y=10$. :: 14
= $xy-2x-xy+2y=2y-2x$; $20-6=14$.
?! Làm tính nhân:<br>a) $3x^2(2x-5y)$; &nbsp; b) $-2xy(x^2-3xy+4)$; &nbsp; c) $(x-4)(2x+3)$.
= a) $3x^2(2x-5y)=6x^3-15x^2y$.<br>b) $-2xy(x^2-3xy+4)=-2x^3y+6x^2y^2-8xy$.<br>c) $(x-4)(2x+3)=2x^2+3x-8x-12=2x^2-5x-12$.
?! Rút gọn:<br>a) $x(x+3)-3(x-1)$; &nbsp; b) $(x+1)(x+2)-x^2$.
= a) $x(x+3)-3(x-1)=x^2+3x-3x+3=x^2+3$.<br>b) $(x+1)(x+2)-x^2=x^2+3x+2-x^2=3x+2$.
?! Một khung ảnh có phần ảnh kích thước $x$ cm x $(x+5)$ cm, viền rộng đều 2 cm. Viết đa thức biểu thị diện tích cả khung.
= Kích thước khung: $x+4$ và $x+9$ (cm).<br>$(x+4)(x+9)=x^2+13x+36$ (cm²).
== lt 50
? $(x+y)(x^2-xy+y^2)$ bằng
> $x^3+y^3$ | $x^3-y^3$ | $x^3+2x^2y+y^3$ | $x^3+xy+y^3$
= $x^3-x^2y+xy^2+x^2y-xy^2+y^3=x^3+y^3$.
? Rút gọn $2x(x-1)-x(2x+3)$ được
> $-5x$ | $x$ | $-x$ | $4x^2-5x$
= $2x^2-2x-2x^2-3x=-5x$.
? $(x-2)(x^2+2x+4)$ bằng
> $x^3-8$ | $x^3+8$ | $x^3-4x-8$ | $x^3-2x^2-8$
= $x^3+2x^2+4x-2x^2-4x-8=x^3-8$.
? Hệ số của $x^2$ trong tích $(x+3)(x^2-2x+5)$ là
> 1 | 5 | $-2$ | $-6$
= $x*(-2x)+3*x^2=x^2$ nên hệ số là 1.
? Biểu thức $x(x+4)-(x-1)(x+5)$ có giá trị bằng
> 5 | $-5$ | $8x+5$ | $x^2$
= $x^2+4x-(x^2+4x-5)=5$.
? Tam giác có đáy $2x+4$ và chiều cao $x-1$. Diện tích là
> $x^2+x-2$ | $2x^2+2x-4$ | $x^2+3x-2$ | $x^2-2$
= $\f{1}{2}(2x+4)(x-1)=(x+2)(x-1)=x^2+x-2$.
? Giá trị $x$ thỏa mãn $x(x-2)-x^2=10$ là
> $-5$ | 5 | $-10$ | 8
= $x^2-2x-x^2=-2x$; $-2x=10$ nên $x=-5$.
? Tính nhanh $102*98$ bằng cách viết $(100+2)(100-2)$ được
> 9996 | 10004 | 9800 | 9960
= $100*100-200+200-4=9996$.
? Tích $(x^2y-1)(xy+2)$ bằng
> $x^3y^2+2x^2y-xy-2$ | $x^3y^2-2$ | $x^2y^2+2x^2y-xy-2$ | $x^3y^2+2x^2y+xy-2$
= $x^2y*xy+x^2y*2-xy-2=x^3y^2+2x^2y-xy-2$.
? Cho $(x+a)(x+b)=x^2+5x+6$ với $a<b$. Khi đó
> $a=2$, $b=3$ | $a=1$, $b=6$ | $a=1$, $b=5$ | $a=-3$, $b=-2$
= $a+b=5$, $a*b=6$ nên $a=2$, $b=3$.
?? Cho $P=(x-1)(x+3)-x(x-2)$.
+ $P=4x-3$. :: $x^2+2x-3-x^2+2x=4x-3$.
- $P$ là đa thức bậc 2. :: Bậc 1.
+ Tại $x=\f{3}{4}$ thì $P=0$. :: $4*\f{3}{4}-3=0$.
- Tại $x=-1$ thì $P=1$. :: $-4-3=-7$.
?? Hình hộp chữ nhật có ba kích thước $x$, $x+1$, $x+2$ (dm).
+ Thể tích là $x^3+3x^2+2x$ (dm³). :: $x(x^2+3x+2)$.
- Diện tích đáy có hai cạnh $x$, $x+1$ là $x^2+1$. :: $x^2+x$.
+ Với $x=3$, thể tích là 60 dm³. :: $3*4*5=60$.
- Diện tích toàn phần là $3x^2+6x+2$. :: $2[x(x+1)+(x+1)(x+2)+x(x+2)]=6x^2+12x+4$.
?= Tìm $x$ biết $(x+2)(x+3)-x(x+1)=26$. :: 5
= $x^2+5x+6-x^2-x=4x+6$; $4x+6=26$ nên $x=5$.
?= Biết $(x-3)(2x+m)=2x^2+x-21$. Tìm $m$. :: 7
= $(x-3)(2x+m)=2x^2+(m-6)x-3m$; $m-6=1$ nên $m=7$, và $-3*7=-21$.
?= Tính giá trị của $x^2(x+y)-y(x^2-y)$ tại $x=-2$, $y=5$. :: 17
= $x^3+x^2y-x^2y+y^2=x^3+y^2$; $-8+25=17$.
?= Cho $ab=6$, $a+b=5$. Tính $(a+1)(b+1)$. :: 12
= $(a+1)(b+1)=ab+a+b+1=6+5+1=12$.
?! Thực hiện phép tính:<br>a) $(2x-y)(4x^2+2xy+y^2)$; &nbsp; b) $(x+3)(x-1)(x+2)$.
= a) $(2x-y)(4x^2+2xy+y^2)=8x^3+4x^2y+2xy^2-4x^2y-2xy^2-y^3=8x^3-y^3$.<br>b) $(x+3)(x-1)(x+2)=(x^2+2x-3)(x+2)=x^3+4x^2+x-6$.
?! Chứng minh giá trị biểu thức không phụ thuộc vào $x$:<br>$A=(x-5)(2x+3)-2x(x-3)+x+7$.
= $A=2x^2+3x-10x-15-2x^2+6x+x+7$.<br>$A=(2x^2-2x^2)+(3x-10x+6x+x)+(-15+7)=-8$.<br>Giá trị của $A$ luôn bằng $-8$.
?! Một tấm bìa hình chữ nhật dài 30 cm, rộng 20 cm. Cắt ở mỗi góc một hình vuông cạnh $x$ (cm) rồi gấp thành hộp không nắp.<br>a) Viết đa thức thu gọn tính thể tích hộp.<br>b) Tính thể tích khi $x=4$.
= a) $V=x(30-2x)(20-2x)=x(600-100x+4x^2)=4x^3-100x^2+600x$ (cm³).<br>b) $x=4$: $4*22*12=1056$ (cm³).
== nc 55
? Biết $(x^2+ax+1)(x-2)$ không chứa hạng tử $x^2$. Giá trị của $a$ là
> 2 | $-2$ | 1 | 0
= Hệ số của $x^2$: $a-2=0$ nên $a=2$.
? Cho ba số tự nhiên liên tiếp, tích của hai số sau lớn hơn tích của hai số đầu là 50. Số nhỏ nhất là
> 24 | 25 | 26 | 23
= $(n+1)(n+2)-n(n+1)=2(n+1)=50$ nên $n=24$.
? Tổng các hệ số của đa thức $(3x-2)(x^2+4x-1)$ sau khi khai triển là
> 4 | 6 | 2 | 12
= Thay $x=1$: $(3-2)*(1+4-1)=4$.
? Với mọi số nguyên $n$, biểu thức $n(n+5)-(n-3)(n+2)$ luôn chia hết cho
> 6 | 5 | 4 | 12
= $n^2+5n-(n^2-n-6)=6n+6=6(n+1)$, chia hết cho 6.
? Biết $x+y=1$. Giá trị của $x(x+y)+y(x+y)$ là
> 1 | 2 | 0 | $x^2+y^2$
= $(x+y)(x+y)=1*1=1$.
? Số dư khi chia tích của hai số tự nhiên chia 5 dư 2 và dư 4 cho 5 là
> 3 | 1 | 2 | 4
= $(5a+2)(5b+4)=25ab+20a+10b+8$, chia 5 dư 3.
? Rút gọn $(x-1)(x^3+x^2+x+1)$ được
> $x^4-1$ | $x^4+1$ | $x^4-2x+1$ | $x^3-1$
= $x^4+x^3+x^2+x-x^3-x^2-x-1=x^4-1$.
? Cho $a-b=4$, $ab=5$. Giá trị của $(a-1)(b+1)$ là
> 8 | 10 | 0 | 2
= $ab+a-b-1=5+4-1=8$.
?? Cho $A=(x+a)(x+b)$ với $a$, $b$ là số cho trước.
+ $A=x^2+(a+b)x+ab$. :: Khai triển rồi nhóm theo $x$.
+ Nếu $a+b=0$ thì $A$ không chứa hạng tử bậc 1. :: Hệ số của $x$ là $a+b$.
- Nếu $ab=0$ thì $A=x^2$. :: Chỉ cần một trong hai số bằng 0, ví dụ $a=0$, $b=3$: $x^2+3x$.
- $a=2$, $b=-7$ thì $A=x^2+5x-14$. :: $A=x^2-5x-14$.
?? Cho $n$ là số tự nhiên.
+ $(n+1)(n+4)-n(n+2)=3n+4$. :: $n^2+5n+4-n^2-2n$.
+ $n(2n-3)-2n(n+1)$ luôn chia hết cho 5. :: Kết quả là $-5n$.
- $(n-1)(n+1)+1$ luôn là số chẵn. :: Kết quả là $n^2$, lẻ khi $n$ lẻ.
- $n(n+1)$ có thể là số lẻ. :: Tích hai số tự nhiên liên tiếp luôn chẵn.
?= Tính $A=x^3-30x^2-31x+1$ tại $x=31$. :: 1
= $30=x-1$, $31=x$: $x^3-(x-1)x^2-x*x+1=x^3-x^3+x^2-x^2+1=1$.
?= Biết $(x^2-x+1)(x+m)=x^3+1$ với mọi $x$. Tìm $m$. :: 1
= Hạng tử tự do: $m=1$; kiểm tra $(x^2-x+1)(x+1)=x^3+1$.
?= Ba số chẵn liên tiếp có tích hai số sau lớn hơn tích hai số đầu là 192. Tìm số lớn nhất. :: 50
= Gọi số ở giữa là $a$: $a(a+2)-a(a-2)=4a=192$, $a=48$. Số lớn nhất là $50$.
?! Chứng minh với mọi số nguyên $n$: $(2n-1)(n+3)-(n-2)(2n+5)$ là số lẻ.
= $(2n-1)(n+3)=2n^2+5n-3$; $(n-2)(2n+5)=2n^2+n-10$.<br>Hiệu: $2n^2+5n-3-2n^2-n+10=4n+7$.<br>$4n$ là số chẵn, 7 là số lẻ nên $4n+7$ là số lẻ với mọi số nguyên $n$.
?! Tìm $a$, $b$ biết $(x+2)(x^2+ax+b)=x^3+5x^2+8x+4$ với mọi $x$.
= $(x+2)(x^2+ax+b)=x^3+(a+2)x^2+(b+2a)x+2b$.<br>$a+2=5$ nên $a=3$; $2b=4$ nên $b=2$. Kiểm tra: $b+2a=2+6=8$, đúng.
?! Cho hình vuông cạnh $a$. Tăng một cạnh thêm 5 cm, giảm cạnh kia đi 5 cm được hình chữ nhật.<br>a) So sánh diện tích hình chữ nhật với hình vuông.<br>b) Chu vi có thay đổi không? ($a>5$)
= a) $(a+5)(a-5)=a^2-25$, nhỏ hơn diện tích hình vuông 25 cm².<br>b) Chu vi: $2[(a+5)+(a-5)]=4a$, không đổi.
?! Cho $x+y+z=0$. Chứng minh $x(y+z)+y(z+x)+z(x+y)=-(x^2+y^2+z^2)$.
= Vì $x+y+z=0$ nên $y+z=-x$; $z+x=-y$; $x+y=-z$.<br>Vế trái bằng $x*(-x)+y*(-y)+z*(-z)=-(x^2+y^2+z^2)$, bằng vế phải.
""")
