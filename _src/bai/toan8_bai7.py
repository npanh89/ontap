from t8 import doc
KEY, PHIEU, BAI_TAP = doc(7, r"""
== I. Hình thành kiến thức
# c lt Hoạt động 1. Lập phương của một tổng
Tính $(A+B)^3=(A+B)(A+B)^2=(A+B)(A^2+2AB+B^2)$.
| a) $A*(A^2+2AB+B^2)=$ [[A³ + 2A²B + AB²|A³ + A²B + AB²|A³ + 2AB + B²]].
| b) $B*(A^2+2AB+B^2)=$ [[A²B + 2AB² + B³|A²B + AB² + B³|A² + 2AB² + B³]].
| c) Cộng lại: $(A+B)^3=$ [[A³ + 3A²B + 3AB² + B³|A³ + B³|A³ + 2A²B + 2AB² + B³]].
! $(A+B)^3=A^3+3A^2B+3AB^2+B^3$. Các hệ số lần lượt là 1; 3; 3; 1.
# c lh Hoạt động 2. Lập phương của một hiệu
Thay $B$ bởi $-B$ trong công thức trên.
| a) $3A^2*(-B)=$ [[−3A²B|3A²B|3A² − B]]; $3A*(-B)^2=$ [[3AB²|−3AB²|3AB]]; $(-B)^3=$ [[−B³|B³|−3B]].
| b) $(A-B)^3=$ [[A³ − 3A²B + 3AB² − B³|A³ − 3A²B − 3AB² − B³|A³ − B³]].
! $(A-B)^3=A^3-3A^2B+3AB^2-B^3$. Dấu xen kẽ: cộng, trừ, cộng, trừ.
# c ap Hoạt động 3. Áp dụng
Khai triển $(x+2)^3$.
| a) $3*x^2*2=$ [[6x²|3x²|2x²]]; $3*x*2^2=$ [[12x|6x|4x]]; $2^3=$ [[8|6|2]].
| b) $(x+2)^3=$ [[x³ + 6x² + 12x + 8|x³ + 8|x³ + 6x² + 6x + 8]].
| c) Tương tự $(x-2)^3=$ [[x³ − 6x² + 12x − 8|x³ − 8|x³ − 6x² − 12x − 8]].
== II. Luyện tập
# c b1 Bài 1. Khai triển hoặc viết gọn
Chọn kết quả đúng.
- a) $(x+1)^3$ :: [[x³ + 3x² + 3x + 1|x³ + 1|x³ + x² + x + 1]]
- b) $(2x-1)^3$ :: [[8x³ − 12x² + 6x − 1|8x³ − 1|8x³ − 6x² + 6x − 1]]
- c) $x^3+9x^2+27x+27$ :: [[(x + 3)³|(x + 9)³|(x − 3)³]]
- d) $x^3-3x^2y+3xy^2-y^3$ :: [[(x − y)³|(x + y)³|x³ − y³]]
# v b2 Bài 2. Tính giá trị
Tính giá trị của $A=x^3+6x^2+12x+8$ tại $x=98$ và $B=x^3-3x^2+3x-1$ tại $x=11$.
> $A=(x+2)^3$. Tại $x=98$: $A=100^3=1000000$.<br>$B=(x-1)^3$. Tại $x=11$: $B=10^3=1000$.
# v b3 Bài 3. Tìm chỗ sai
Bạn Tú viết $(x-3)^3=x^3-9x^2-27x-27$. Tú sai dấu ở hạng tử nào? Sửa lại.
> Sai dấu ở hạng tử thứ ba: $3*x*(-3)^2=27x$ mang dấu cộng.<br>Đúng là $(x-3)^3=x^3-9x^2+27x-27$.
== III. Vận dụng
# v vd Bài 4. Lớp vỏ hộp gỗ
Một khối gỗ hình lập phương cạnh $x+2$ (cm) được khoét bên trong một khoang rỗng hình lập phương cạnh $x$ (cm).<br>a) Viết đa thức thu gọn tính thể tích phần gỗ còn lại.<br>b) Tính thể tích đó khi $x=10$.
> a) $(x+2)^3-x^3=x^3+6x^2+12x+8-x^3=6x^2+12x+8$ (cm³).<br>b) $6*100+12*10+8=728$ (cm³).
""", r"""
== cb 40
? $(a+b)^3$ bằng
> $a^3+3a^2b+3ab^2+b^3$ | $a^3+b^3$ | $a^3+a^2b+ab^2+b^3$ | $a^3+3ab+b^3$
= Lập phương của một tổng: $a^3+3a^2b+3ab^2+b^3$.
? $(a-b)^3$ bằng
> $a^3-3a^2b+3ab^2-b^3$ | $a^3-b^3$ | $a^3-3a^2b-3ab^2-b^3$ | $a^3+3a^2b-3ab^2-b^3$
= Lập phương của một hiệu: $a^3-3a^2b+3ab^2-b^3$.
? $(x+3)^3$ bằng
> $x^3+9x^2+27x+27$ | $x^3+27$ | $x^3+9x^2+9x+27$ | $x^3+3x^2+9x+27$
= $x^3+3*x^2*3+3*x*9+27=x^3+9x^2+27x+27$.
? $(x-1)^3$ bằng
> $x^3-3x^2+3x-1$ | $x^3-1$ | $x^3-3x^2-3x-1$ | $x^3+3x^2-3x-1$
= $x^3-3x^2*1+3x*1-1=x^3-3x^2+3x-1$.
? $(2x+y)^3$ bằng
> $8x^3+12x^2y+6xy^2+y^3$ | $8x^3+y^3$ | $2x^3+6x^2y+6xy^2+y^3$ | $8x^3+6x^2y+6xy^2+y^3$
= $8x^3+3*4x^2*y+3*2x*y^2+y^3=8x^3+12x^2y+6xy^2+y^3$.
? $x^3-12x^2+48x-64$ bằng
> $(x-4)^3$ | $(x+4)^3$ | $(x-8)^3$ | $(x-12)^3$
= $x^3-3*x^2*4+3*x*16-64=(x-4)^3$.
? $x^3+15x^2+75x+125$ bằng
> $(x+5)^3$ | $(x+25)^3$ | $(x-5)^3$ | $(x+15)^3$
= $x^3+3*x^2*5+3*x*25+125=(x+5)^3$.
? Hạng tử thứ hai khi khai triển $(x+4)^3$ theo lũy thừa giảm của $x$ là
> $12x^2$ | $4x^2$ | $48x$ | $3x^2$
= $3*x^2*4=12x^2$.
? Hệ số của $x$ trong khai triển $(x-2)^3$ là
> 12 | $-12$ | 6 | $-6$
= $3*x*(-2)^2=12x$.
? Giá trị của $x^3+3x^2+3x+1$ tại $x=9$ là
> 1 000 | 729 | 900 | 1 001
= $(x+1)^3=10^3=1000$.
? Điền vào chỗ trống: $x^3-...+27x-27=(x-3)^3$
> $9x^2$ | $3x^2$ | $27x^2$ | $6x^2$
= $3*x^2*3=9x^2$.
? Thể tích hình lập phương cạnh $x+1$ là
> $x^3+3x^2+3x+1$ | $x^3+1$ | $6(x+1)^2$ | $3x+3$
= $(x+1)^3=x^3+3x^2+3x+1$.
? $(1-x)^3$ bằng
> $1-3x+3x^2-x^3$ | $1-x^3$ | $x^3-3x^2+3x-1$ | $1-3x-3x^2-x^3$
= $1-3*1*x+3*1*x^2-x^3=1-3x+3x^2-x^3$.
? Khẳng định nào đúng với mọi $x$, $y$?
> $(x-y)^3=-(y-x)^3$ | $(x-y)^3=(y-x)^3$ | $(x-y)^3=x^3-y^3$ | $(-x)^3=x^3$
= $x-y=-(y-x)$ nên $(x-y)^3=-(y-x)^3$.
?? Cho $A=(x+2)^3$.
+ $A=x^3+6x^2+12x+8$. :: Khai triển lập phương của một tổng.
- Hệ số của $x^2$ trong khai triển là 2. :: Hệ số là 6.
+ Tại $x=-2$ thì $A=0$. :: $0^3=0$.
- $A-8=x^3$. :: $A-8=x^3+6x^2+12x$.
?? Mỗi đẳng thức sau đúng hay sai?
- $(x+y)^3=x^3+y^3$. :: Thiếu $3x^2y+3xy^2$.
+ $(3x)^3=27x^3$. :: $3^3=27$.
+ $(x-y)^3=x^3-3x^2y+3xy^2-y^3$. :: Hằng đẳng thức.
- $(x-5)^3$ có hạng tử tự do là 125. :: Là $-125$.
?= Hệ số của $x^2$ trong khai triển $(x+6)^3$ là bao nhiêu? :: 18
= $3*x^2*6=18x^2$.
?= Tính giá trị của $x^3-6x^2+12x-8$ tại $x=7$. :: 125
= $(x-2)^3=5^3=125$.
?= Tìm $a$ biết $x^3+ax^2+12x+8=(x+2)^3$. :: 6
= $3*2=6$ nên $a=6$.
?= Hạng tử tự do trong khai triển $(2x-3)^3$ là bao nhiêu? :: -27
= $(-3)^3=-27$.
?! Khai triển:<br>a) $(x+4)^3$; &nbsp; b) $(3x-1)^3$; &nbsp; c) $(x-2y)^3$.
= a) $(x+4)^3=x^3+12x^2+48x+64$.<br>b) $(3x-1)^3=27x^3-27x^2+9x-1$.<br>c) $(x-2y)^3=x^3-6x^2y+12xy^2-8y^3$.
?! Viết dưới dạng lập phương của một tổng hoặc một hiệu:<br>a) $x^3+3x^2+3x+1$; &nbsp; b) $8x^3-12x^2y+6xy^2-y^3$; &nbsp; c) $27+27x+9x^2+x^3$.
= a) $x^3+3x^2+3x+1=(x+1)^3$.<br>b) $8x^3-12x^2y+6xy^2-y^3=(2x-y)^3$.<br>c) $27+27x+9x^2+x^3=(3+x)^3$.
?! Tính nhanh giá trị của $C=x^3+9x^2+27x+27$ tại $x=7$ và tại $x=-13$.
= $C=(x+3)^3$.<br>$x=7$: $C=10^3=1000$. $x=-13$: $C=(-10)^3=-1000$.
== lt 45
? Rút gọn $(x+1)^3-(x-1)^3$ được
> $6x^2+2$ | $2x^3+6x$ | $6x^2$ | 2
= $x^3+3x^2+3x+1-x^3+3x^2-3x+1=6x^2+2$.
? Rút gọn $(x+1)^3+(x-1)^3$ được
> $2x^3+6x$ | $2x^3$ | $6x^2+2$ | $2x^3+2$
= $x^3+3x^2+3x+1+x^3-3x^2+3x-1=2x^3+6x$.
? $\f{1}{8}x^3+\f{3}{4}x^2+\f{3}{2}x+1$ bằng
> $(\f{1}{2}x+1)^3$ | $(\f{1}{8}x+1)^3$ | $(\f{1}{2}x-1)^3$ | $(\f{1}{4}x+1)^3$
= $(\f{1}{2}x+1)^3=\f{1}{8}x^3+\f{3}{4}x^2+\f{3}{2}x+1$.
? Biểu thức $(x+2)^3-x^2(x+6)$ bằng
> $12x+8$ | $8$ | $12x$ | $6x^2+12x+8$
= $x^3+6x^2+12x+8-x^3-6x^2=12x+8$.
? Tổng các hệ số trong khai triển $(2x+1)^3$ là
> 27 | 9 | 8 | 1
= Thay $x=1$: $3^3=27$.
? Tìm $x$ biết $x^3-9x^2+27x-27=0$
> $x=3$ | $x=-3$ | $x=9$ | $x=0$
= $(x-3)^3=0$ nên $x=3$.
? Biết $a+b=3$, $ab=2$. Giá trị của $a^3+b^3$ là
> 9 | 27 | 21 | 15
= $(a+b)^3-3ab(a+b)=27-18=9$.
? $(x^2+1)^3$ bằng
> $x^6+3x^4+3x^2+1$ | $x^6+1$ | $x^5+3x^4+3x^2+1$ | $x^6+3x^2+1$
= $(x^2)^3+3(x^2)^2+3x^2+1=x^6+3x^4+3x^2+1$.
? Hình lập phương cạnh $x$ tăng mỗi cạnh thêm 1 thì thể tích tăng thêm
> $3x^2+3x+1$ | 1 | $3x^2+1$ | $x^3+1$
= $(x+1)^3-x^3=3x^2+3x+1$.
? Giá trị của $x^3-3x^2y+3xy^2-y^3$ tại $x=52$, $y=42$ là
> 1 000 | 100 | 30 | 10 000
= $(x-y)^3=10^3=1000$.
?? Cho $P=(x-2)^3-x(x-3)^2$.
+ $(x-2)^3=x^3-6x^2+12x-8$. :: Lập phương của một hiệu.
+ $P=3x-8$. :: $x(x-3)^2=x^3-6x^2+9x$.
- $P$ không phụ thuộc vào $x$. :: $P=3x-8$.
- $P=1$ khi $x=4$. :: $3*4-8=4$.
?? Tiền gửi 100 triệu đồng, lãi suất $r$ mỗi năm (viết dưới dạng số thập phân), lãi nhập vào vốn. Sau 3 năm có $100(1+r)^3$ triệu đồng.
+ Khai triển được $100+300r+300r^2+100r^3$. :: $(1+r)^3=1+3r+3r^2+r^3$.
- Với $r=0,1$, số tiền là 130 triệu đồng. :: $100*1,331=133,1$ triệu đồng.
+ Với $r=0,05$, số tiền là 115,7625 triệu đồng. :: $1,05^3=1,157625$.
- Tiền lãi sau 3 năm đúng bằng $300r$ triệu đồng. :: Còn thêm $300r^2+100r^3$.
?= Cho $a-b=2$, $ab=3$. Tính $a^3-b^3$. :: 26
= $(a-b)^3+3ab(a-b)=8+18=26$.
?= Tính giá trị của $(x+1)^3-x(x^2+3x)$ tại $x=13$. :: 40
= $x^3+3x^2+3x+1-x^3-3x^2=3x+1$; $3*13+1=40$.
?= Tìm $x$ biết $(x+2)^3-x^3-6x^2=56$. :: 4
= $12x+8=56$ nên $x=4$.
?= Hệ số của $x^2y$ trong khai triển $(2x-5y)^3$ là bao nhiêu? :: -60
= $3*(2x)^2*(-5y)=-60x^2y$.
?! Chứng minh giá trị biểu thức không phụ thuộc vào $x$:<br>$A=(x+1)^3-(x-1)^3-6(x+1)(x-1)$.
= $(x+1)^3-(x-1)^3=6x^2+2$; $6(x+1)(x-1)=6x^2-6$.<br>$A=6x^2+2-6x^2+6=8$, không phụ thuộc vào $x$.
?! a) Chứng minh $a^3+b^3=(a+b)^3-3ab(a+b)$.<br>b) Áp dụng tính $a^3+b^3$ khi $a+b=5$, $ab=-6$.
= a) $(a+b)^3-3ab(a+b)=a^3+3a^2b+3ab^2+b^3-3a^2b-3ab^2=a^3+b^3$.<br>b) $5^3-3*(-6)*5=125+90=215$.
?! Một bể nước hình lập phương cạnh $x$ (m). Người ta xây bể mới hình lập phương có cạnh dài hơn 0,5 m.<br>a) Thể tích bể mới hơn bể cũ bao nhiêu (viết theo $x$)?<br>b) Tính với $x=2$.
= a) $(x+0,5)^3-x^3=1,5x^2+0,75x+0,125$ (m³).<br>b) $1,5*4+0,75*2+0,125=7,625$ (m³).
== nc 45
? Cho $x+\f{1}{x}=3$. Giá trị của $x^3+\f{1}{x^3}$ là
> 18 | 27 | 24 | 9
= $(x+\f{1}{x})^3-3(x+\f{1}{x})=27-9=18$.
? Số dư khi chia lập phương của một số nguyên chia 3 dư 1 cho 9 là
> 1 | 3 | 0 | 8
= $(3k+1)^3=27k^3+27k^2+9k+1$, chia 9 dư 1.
? Cho $a+b+c=0$. Khi đó $a^3+b^3+c^3$ bằng
> $3abc$ | 0 | $abc$ | $-3abc$
= $c=-(a+b)$: $a^3+b^3-(a+b)^3=-3ab(a+b)=3abc$.
? Tính $99^3+3*99^2+3*99+1$ được
> 1 000 000 | 999 999 | 970 299 | 1 000 001
= $(99+1)^3=100^3=1000000$.
? Biết $x^3+3x^2+3x=7$. Giá trị của $x$ là
> 1 | 2 | 7 | $-1$
= $(x+1)^3=8$ nên $x+1=2$, $x=1$.
? Với số nguyên $n$, $(n+1)^3-n^3$ luôn là
> số lẻ | số chẵn | số chia hết cho 3 | số chính phương
= $3n^2+3n+1=3n(n+1)+1$, mà $n(n+1)$ chẵn nên kết quả lẻ.
? Giá trị nhỏ nhất của $(x+1)^3-x^3$ là
> $\f{1}{4}$ | 1 | 0 | $\f{3}{4}$
= $3x^2+3x+1=3(x+\f{1}{2})^2+\f{1}{4}>=\f{1}{4}$.
? Cho $x=2y+1$. Giá trị của $x^3-8y^3-6xy$ là
> 1 | 0 | 8 | $-1$
= $x-2y=1$; $(x-2y)^3=x^3-8y^3-6xy(x-2y)=x^3-8y^3-6xy$, bằng 1.
?? Cho $a$, $b$ là hai số thực.
+ $(a+b)^3=a^3+b^3$ khi $a+b=0$. :: Hiệu là $3ab(a+b)=0$.
- $(a+b)^3=a^3+b^3$ chỉ khi $a+b=0$. :: Cũng đúng khi $a=0$ hoặc $b=0$.
+ $(a+b)^3-(a-b)^3=6a^2b+2b^3$. :: Trừ hai khai triển.
- Nếu $a>b$ thì $a^3<b^3$. :: $a>b$ thì $a^3>b^3$.
?? Khối rubik lập phương cạnh $n$ được ghép từ các khối nhỏ cạnh 1, sơn đỏ toàn bộ mặt ngoài ($n>=3$).
+ Có $(n-2)^3$ khối nhỏ không bị sơn. :: Phần bên trong là khối lập phương cạnh $n-2$.
+ Với $n=3$ có 26 khối nhỏ bị sơn. :: $27-1=26$.
- Số khối bị sơn là $n^3-(n-1)^3$. :: Là $n^3-(n-2)^3=6n^2-12n+8$.
- Với $n=5$ có 64 khối không bị sơn. :: $3^3=27$.
?= Tính giá trị của $x^3+y^3+3xy$ khi $x+y=1$. :: 1
= $x^3+y^3+3xy(x+y)=(x+y)^3=1$.
?= Cho $x-y=5$. Tính $x^3-y^3-15xy$. :: 125
= $x^3-y^3-3xy(x-y)=(x-y)^3=5^3=125$.
?= Tìm $x$ biết $(x-1)^3+3(x-1)^2+3(x-1)+1=-64$. :: -4
= $(x-1+1)^3=x^3=-64$ nên $x=-4$.
?! Chứng minh với mọi số nguyên $n$: $(2n+1)^3-(2n-1)^3-2$ chia hết cho 24.
= $(2n+1)^3=8n^3+12n^2+6n+1$; $(2n-1)^3=8n^3-12n^2+6n-1$.<br>Hiệu hai lập phương là $24n^2+2$. Trừ tiếp 2 được $24n^2$, chia hết cho 24.
?! Cho $x+y=a$, $xy=b$. Viết theo $a$, $b$:<br>a) $x^2+y^2$; &nbsp; b) $x^3+y^3$; &nbsp; c) $x^4+y^4$.
= a) $x^2+y^2=a^2-2b$.<br>b) $x^3+y^3=a^3-3ab$.<br>c) $x^4+y^4=(x^2+y^2)^2-2x^2y^2=(a^2-2b)^2-2b^2=a^4-4a^2b+2b^2$.
?! Tìm các số nguyên $x$, $y$ biết $x^3+3x^2+3x+1+(y-2)^2=0$ và $x+y=1$.
= $(x+1)^3+(y-2)^2=0$. Từ $x+y=1$: $y-2=-x-1=-(x+1)$.<br>Thay vào: $(x+1)^3+(x+1)^2=(x+1)^2(x+2)=0$.<br>$x=-1$ thì $y=2$; $x=-2$ thì $y=3$. Thử lại: $(-1)^3+1^2=0$, đúng.
?! Dân số một xã năm nay là $N$ người, mỗi năm tăng $p%$. Sau 3 năm dân số là $N(1+\f{p}{100})^3$.<br>a) Khai triển biểu thức trên.<br>b) Với $N=10000$, $p=1$, tính dân số sau 3 năm (làm tròn đến hàng đơn vị) và so với cách tính nhẩm $N(1+\f{3p}{100})$.
= a) $N(1+\f{3p}{100}+\f{3p^2}{10000}+\f{p^3}{1000000})$.<br>b) $10000*1,01^3=10303,01$, khoảng 10 303 người. Tính nhẩm: $10000*1,03=10300$ người, chỉ lệch khoảng 3 người.
""")
