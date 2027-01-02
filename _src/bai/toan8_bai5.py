from t8 import doc
KEY, PHIEU, BAI_TAP = doc(5, r"""
== I. Hình thành kiến thức
# c dd Hoạt động 1. Chia đơn thức cho đơn thức
Tính $12x^5y^3:4x^2y$.
| a) Chia hệ số: $12:4=$ [[3|8|48]].
| b) Chia lũy thừa của $x$: $x^5:x^2=$ [[x³|x⁷|x²]]; của $y$: $y^3:y=$ [[y²|y³|y⁴]].
| c) Kết quả: [[3x³y²|3x³y³|8x³y²]].
! Đơn thức $A$ chia hết cho đơn thức $B$ khi mỗi biến của $B$ đều là biến của $A$ với số mũ không lớn hơn số mũ của nó trong $A$.
# c ch Hoạt động 2. Khi nào chia hết?
$A$ có chia hết cho $B$ không?
- a) $A=6x^3y^2$, $B=2xy$ :: [[Chia hết|Không chia hết]]
- b) $A=6x^3y^2$, $B=3x^4$ :: [[Không chia hết|Chia hết]]
- c) $A=5x^2y$, $B=4x^2y$ :: [[Chia hết|Không chia hết]]
- d) $A=x^3y$, $B=xz$ :: [[Không chia hết|Chia hết]]
! Chỉ xét các biến, không xét hệ số: câu c vẫn chia hết, thương là $\f{5}{4}$.
# c dt Hoạt động 3. Chia đa thức cho đơn thức
Tính $(6x^3y-9x^2y^2+3xy):3xy$.
| a) $6x^3y:3xy=$ [[2x²|2x³|3x²]]
| b) $-9x^2y^2:3xy=$ [[−3xy|3xy|−3x²y]]
| c) $3xy:3xy=$ [[1|0|xy]]
| d) Thương là [[2x² − 3xy + 1|2x² − 3xy|2x² + 3xy + 1]].
! Chia đa thức cho đơn thức: chia <b>từng hạng tử</b> của đa thức cho đơn thức rồi cộng các thương. Đừng quên thương 1 khi hạng tử bằng đúng đơn thức chia.
== II. Luyện tập
# c b1 Bài 1. Tính nhanh
Chọn kết quả đúng.
- a) $-15x^4y^2:5x^3y$ :: [[−3xy|3xy|−3x]]
- b) $8x^3:(-2x^3)$ :: [[−4|−4x|4]]
- c) $(4x^2-6x):2x$ :: [[2x − 3|2x − 6|2x − 3x]]
- d) $(x^2y+xy^2):xy$ :: [[x + y|xy|1]]
# v b2 Bài 2. Chia rồi tính giá trị
Cho $A=(10x^3y^2-5x^2y^3):5x^2y^2$. Rút gọn $A$ rồi tính giá trị tại $x=4$, $y=-3$.
> $A=10x^3y^2:5x^2y^2-5x^2y^3:5x^2y^2=2x-y$.<br>Tại $x=4$, $y=-3$: $A=8+3=11$.
# v b3 Bài 3. Tìm chỗ sai
Bạn Mai tính $(8x^2y-4xy):4xy=2x$. Mai sai ở đâu?
> Mai quên thương của hạng tử thứ hai: $-4xy:4xy=-1$.<br>Kết quả đúng: $2x-1$.
== III. Vận dụng
# v vd Bài 4. Tìm chiều rộng
Một mảnh đất hình chữ nhật có diện tích $6x^2y+4xy$ (m²), chiều dài $2xy$ (m).<br>a) Tìm chiều rộng theo $x$.<br>b) Với $x=5$, $y=3$, tính hai kích thước và kiểm tra lại diện tích.
> a) $(6x^2y+4xy):2xy=3x+2$ (m).<br>b) Chiều dài $2*5*3=30$ (m), chiều rộng $3*5+2=17$ (m). Diện tích $30*17=510$ (m²); theo công thức: $6*25*3+4*5*3=450+60=510$, đúng.
""", r"""
== cb 40
? $x^7:x^3$ bằng
> $x^4$ | $x^{10}$ | $x^3$ | $x^{21}$
= $x^{7-3}=x^4$.
? $10x^3y:5xy$ bằng
> $2x^2$ | $2x^2y$ | $5x^2$ | $2x^3$
= $10:5=2$; $x^3:x=x^2$; $y:y=1$. Kết quả $2x^2$.
? $-12x^4y^3:3x^2y^2$ bằng
> $-4x^2y$ | $4x^2y$ | $-4x^6y^5$ | $-9x^2y$
= $-12:3=-4$; $x^2$; $y$. Kết quả $-4x^2y$.
? Đơn thức $9x^3y^2$ <b>không</b> chia hết cho
> $x^2y^3$ | $3xy$ | $x^3y^2$ | $-2x^2$
= Số mũ của $y$ trong $x^2y^3$ là 3, lớn hơn 2.
? $(6x^2+9x):3x$ bằng
> $2x+3$ | $2x+9$ | $2x+3x$ | $5x$
= $6x^2:3x+9x:3x=2x+3$.
? $(x^3-x^2):x^2$ bằng
> $x-1$ | $x$ | $x^2-1$ | $x-x^2$
= $x^3:x^2-x^2:x^2=x-1$.
? $(4a^2b-8ab^2):4ab$ bằng
> $a-2b$ | $a+2b$ | $a-8b$ | $ab-2$
= $4a^2b:4ab-8ab^2:4ab=a-2b$.
? $(-x)^5:x^3$ bằng
> $-x^2$ | $x^2$ | $-x^8$ | $x^8$
= $(-x)^5=-x^5$ nên $(-x)^5:x^3=-x^2$.
? Thương của phép chia $7x^2y^3:7x^2y^3$ là
> 1 | 0 | $x$ | 7
= Số khác 0 chia cho chính nó bằng 1.
? $20x^2y^5:(-4y^2)$ bằng
> $-5x^2y^3$ | $-5y^3$ | $5x^2y^3$ | $-5x^2y^7$
= $20:(-4)=-5$; $y^5:y^2=y^3$. Kết quả $-5x^2y^3$.
? Giá trị của $(x^2y-xy):xy$ tại $x=8$, $y=3$ là
> 7 | 8 | 21 | 24
= Rút gọn được $x-1$; $8-1=7$.
? Hình chữ nhật có diện tích $12x^2y$, chiều rộng $3x$. Chiều dài là
> $4xy$ | $4x$ | $9xy$ | $36x^3y$
= $12x^2y:3x=4xy$.
? Để $5x^ny^3$ chia hết cho $2x^4y$ thì số tự nhiên $n$ nhỏ nhất là
> 4 | 3 | 1 | 5
= Cần $n>=4$, nhỏ nhất là 4.
? Nếu $M:2x=3x^2y$ thì $M$ bằng
> $6x^3y$ | $6x^2y$ | $\f{3}{2}xy$ | $5x^3y$
= $M=3x^2y*2x=6x^3y$.
?? Cho $A=8x^3y^2-4x^2y^2+2xy$.
+ $A$ chia hết cho $2xy$. :: Mỗi hạng tử đều chia hết cho $2xy$.
+ $A:2xy=4x^2y-2xy+1$. :: $8x^3y^2:2xy=4x^2y$; $-4x^2y^2:2xy=-2xy$; $2xy:2xy=1$.
- $A$ chia hết cho $x^2y$. :: Hạng tử $2xy$ không chia hết cho $x^2y$.
- $A:xy=8x^2y-4xy$. :: Thiếu thương $+2$.
?? Mỗi khẳng định sau đúng hay sai?
+ $x^6:x^2=x^4$. :: Trừ số mũ.
- $5x^3$ không chia hết cho $7x$ vì 5 không chia hết cho 7. :: Chỉ xét biến; thương là $\f{5}{7}x^2$.
+ $(A+B):C=A:C+B:C$ khi $A$, $B$ chia hết cho $C$. :: Chia từng hạng tử.
- $x^2y:xy^2=\f{x}{y}$ nên $x^2y$ chia hết cho $xy^2$. :: Số mũ của $y$ trong $xy^2$ lớn hơn nên không chia hết.
?= Tính giá trị của $18x^3y^2:6xy^2$ tại $x=-2$, $y=5$. :: 12
= $3x^2$; $3*4=12$.
?= Hệ số của thương $-21x^5y:(-3x^2y)$ là bao nhiêu? :: 7
= $-21:(-3)=7$.
?= Tính giá trị của $(6x^2y-3xy):3xy$ tại $x=4$, $y=9$. :: 7
= $2x-1$; $2*4-1=7$.
?= Tìm số tự nhiên $n$ để $x^{n}y^4:x^2y=x^5y^3$. :: 7
= $n-2=5$ nên $n=7$.
?! Thực hiện phép chia:<br>a) $15x^4y^3:5x^2y^3$; &nbsp; b) $(9x^3-6x^2+3x):3x$; &nbsp; c) $(5x^2y^3+10x^3y^2):(-5x^2y^2)$.
= a) $15x^4y^3:(5x^2y^3)=3x^2$.<br>b) $3x^2-2x+1$.<br>c) $-y-2x$.
?! Rút gọn rồi tính giá trị $B=(12x^2y^2-8xy^2):4xy^2$ tại $x=-1$, $y=2027$.
= $B=3x-2$. Tại $x=-1$: $B=-3-2=-5$.
?! Tìm đa thức $M$ biết $M*2x^2=6x^4-4x^3+2x^2$.
= $M=(6x^4-4x^3+2x^2):(2x^2)=3x^2-2x+1$.
== lt 45
? $(3x^2y)^2:9x^3y$ bằng
> $xy$ | $x$ | $x^2y$ | $\f{1}{3}xy$
= $9x^4y^2:9x^3y=xy$.
? $(\f{1}{2}x^3y^2-x^2y^3):\f{1}{2}x^2y^2$ bằng
> $x-2y$ | $x-\f{1}{2}y$ | $\f{1}{4}x-2y$ | $2x-2y$
= $\f{1}{2}x^3y^2:\f{1}{2}x^2y^2=x$; $x^2y^3:\f{1}{2}x^2y^2=2y$. Kết quả $x-2y$.
? Số tự nhiên $n$ để $x^4y^3$ chia hết cho $x^ny^{n}$ có bao nhiêu giá trị?
> 4 | 3 | 5 | 2
= $n<=4$ và $n<=3$ nên $n$ là 0; 1; 2; 3, có 4 giá trị.
? Đa thức $5x^3y-2x^2y^2+x^ny$ chia hết cho $x^2y$ khi
> $n>=2$ | $n>=1$ | $n=0$ | $n<=2$
= Hạng tử $x^ny$ chia hết cho $x^2y$ khi $n>=2$.
? Rút gọn $(6x^3-4x^2):2x^2-3x$ được
> $-2$ | $2$ | $6x-2$ | $3x-2$
= $3x-2-3x=-2$.
? Một hộp có thể tích $8x^3-4x^2$, diện tích đáy $4x^2$. Chiều cao hộp là
> $2x-1$ | $2x$ | $2x-4$ | $4x-1$
= $(8x^3-4x^2):(4x^2)=2x-1$.
? $[2(x-y)^3+(x-y)^2]:(x-y)^2$ (với $x!=y$) bằng
> $2x-2y+1$ | $2x-2y$ | $2(x-y)^2+1$ | $x-y+1$
= Chia từng hạng tử cho $(x-y)^2$: $2(x-y)+1=2x-2y+1$.
? Biết $(8x^2y-M):2xy=4x-y$. Đa thức $M$ là
> $2xy^2$ | $2xy$ | $-2xy^2$ | $y$
= $M:2xy=y$ nên $M=2xy^2$.
? $(x^2y^3-2x^3y^2):x^2y^2+(6x^2-3x):3x$ bằng
> $y-1$ | $y+1$ | $4x+y-1$ | $y-4x-1$
= $y-2x+2x-1=y-1$.
? Ô tô đi $4xy+6x$ km trong $2x$ giờ. Vận tốc trung bình là
> $2y+3$ km/h | $2y+6$ km/h | $2xy+3$ km/h | $2y+3x$ km/h
= $(4xy+6x):2x=2y+3$ (km/h).
?? Cho $P=(4x^3-6x^2):2x^2+(3x-9x^2):3x$.
+ $P=-x-2$. :: $2x-3+1-3x=-x-2$.
- $P$ là đa thức bậc 2. :: Bậc 1.
+ $P=0$ khi $x=-2$. :: $2-2=0$.
- $P$ xác định tại $x=0$. :: Phép chia cho $2x^2$ và $3x$ cần $x!=0$.
?? Cho $A=x^ny^3$ và $B=3x^3y^{m}$ ($m$, $n$ là số tự nhiên).
+ Với $n=5$, $m=2$ thì $A$ chia hết cho $B$. :: $5>=3$; $3>=2$.
- Với $n=2$, $m=1$ thì $A$ chia hết cho $B$. :: $2<3$.
+ $A$ chia hết cho $B$ khi $n>=3$ và $m<=3$. :: Điều kiện số mũ.
- Với $n=4$, $m=3$ thì $A:B=3x$. :: $A:B=\f{1}{3}x$.
?= Biết $(ax^3-6x^2):3x^2=4x-2$. Tìm $a$. :: 12
= $ax^3:3x^2=\f{a}{3}x$; $\f{a}{3}=4$ nên $a=12$.
?= Tính giá trị của $(x^3y^2-x^2y^3):x^2y^2$ tại $x=15$, $y=-5$. :: 20
= $x-y=15+5=20$.
?= Tìm $x$ biết $(6x^2-9x):3x=7$ ($x!=0$). :: 5
= $2x-3=7$ nên $x=5$.
?= Có bao nhiêu số tự nhiên $n$ để cả $x^5$ và $x^8$ chia hết cho $x^n$, còn $x^2$ không chia hết cho $x^n$? :: 3
= $n<=5$ và $n>2$ nên $n$ là 3; 4; 5: có 3 giá trị.
?! Thực hiện phép tính:<br>a) $(18x^4y^3-12x^3y^4):6x^3y^3+(x+2y)$;<br>b) $(x+1)(x-2)-(x^3-3x^2):x$.
= a) $3x-2y+x+2y=4x$.<br>b) $x^2-x-2-(x^2-3x)=2x-2$.
?! Chứng minh giá trị biểu thức không phụ thuộc vào $x$, $y$ (với $x$, $y$ khác 0):<br>$C=(6x^2y-3xy^2):3xy-(4x^2-2xy):2x$.
= $(6x^2y-3xy^2):(3xy)=2x-y$; $(4x^2-2xy):(2x)=2x-y$.<br>$C=(2x-y)-(2x-y)=0$, không phụ thuộc vào $x$, $y$.
?! Một bể cá hình hộp chữ nhật có đáy $2x$ (dm) và $3y$ (dm), chứa lượng nước có thể tích $12x^2y+6xy$ (dm³).<br>a) Tính chiều cao mực nước theo $x$.<br>b) Với $x=1,5$, $y=2$, tính chiều cao mực nước và thể tích nước.
= a) Diện tích đáy $2x*3y=6xy$ (dm²). Chiều cao: $(12x^2y+6xy):(6xy)=2x+1$ (dm).<br>b) Chiều cao $2*1,5+1=4$ (dm); thể tích $6*1,5*2*4=72$ (dm³).
== nc 45
? Cho $x:y=3$. Giá trị của $(x^2y-2xy^2):xy^2$ là
> 1 | 3 | 5 | $-1$
= $\f{x}{y}-2=3-2=1$.
? Tìm số tự nhiên $n$ biết $2^{n}:4=32$
> 7 | 5 | 8 | 3
= $2^{n-2}=2^5$ nên $n=7$.
? Với số nguyên $n$ khác 0, biểu thức $(6n^2+9n):3n$ luôn là
> số lẻ | số chẵn | số chia hết cho 3 | số nguyên tố
= $2n+3$ là số lẻ.
? Đa thức $4x^ny^2-3x^5y^{n}$ chia hết cho $x^3y^2$ khi số tự nhiên $n$ thỏa mãn
> $n>=3$ | $n>=2$ | $n=2$ | $n<=3$
= $n>=3$ (từ hạng tử đầu) và $n>=2$ (từ hạng tử sau) nên $n>=3$.
? $(x^{n+2}+x^{n+1}):x^n$ bằng
> $x^2+x$ | $x^2+1$ | $x^3$ | $2x$
= $x^{n+2-n}+x^{n+1-n}=x^2+x$.
? Số nguyên $x$ khác 0 để $(5x+10):x$ là số nguyên có bao nhiêu giá trị?
> 8 | 4 | 6 | 10
= $5+\f{10}{x}$ nguyên khi $x$ là ước của 10: 1; 2; 5; 10 và các số đối, có 8 giá trị.
? Giá trị nhỏ nhất của $(x^4+4x^2):x^2$ với $x!=0$ nguyên là
> 5 | 4 | 8 | 1
= Rút gọn được $x^2+4$. Với $x$ nguyên khác 0, nhỏ nhất khi $x^2=1$: $1+4=5$.
? Biết $A:3x^2=2x-1$ và $B:x^2=x+2$. Khi đó $A-B$ bằng
> $5x^3-5x^2$ | $5x^3+x^2$ | $6x^3-3x^2$ | $5x^3-x^2$
= $A=6x^3-3x^2$; $B=x^3+2x^2$; $A-B=5x^3-5x^2$.
?? Cho $Q=(x^4y^2-3x^3y^2+x^2y^2):x^2y^2$, với $x$, $y$ khác 0.
+ $Q=x^2-3x+1$. :: Chia từng hạng tử.
+ Giá trị của $Q$ không phụ thuộc vào $y$. :: Kết quả không chứa $y$.
- Tại $x=-1$ thì $Q=-1$. :: $1+3+1=5$.
+ Với $x$ nguyên, $Q$ luôn là số lẻ. :: $x^2-3x=x(x-3)$ luôn chẵn nên $Q$ lẻ.
?? Cho $n$ là số tự nhiên.
+ $x^{12}$ chia hết cho $x^{2n}$ khi $n<=6$. :: $2n<=12$.
- $9^{n+1}:3^{n}=3^n$. :: $3^{2n+2-n}=3^{n+2}$.
+ $(2^{n+3}-2^{n}):2^n=7$. :: $8-1=7$.
- $x^ny^n:xy=(xy)^n$ với $n>=1$. :: Kết quả là $(xy)^{n-1}$.
?= Cho $a=2b$ ($b!=0$). Tính $(a^3-a^2b):a^2b$. :: 1
= $\f{a}{b}-1=2-1=1$.
?= Tìm số tự nhiên $n$ biết $(3^{n+2}-3^{n}):8=81$. :: 4
= $3^n(9-1):8=3^n$; $3^n=81=3^4$ nên $n=4$.
?= Thương của $ax^3+bx^2$ chia cho $2x^2$ có giá trị 7 tại $x=1$ và 10 tại $x=2$. Tính $a$. :: 6
= Thương $\f{a}{2}x+\f{b}{2}$. Hiệu hai giá trị: $\f{a}{2}=3$ nên $a=6$.
?! Tìm các số tự nhiên $n$ để $A=5x^{n}y^3-7x^4y^{n+1}$ chia hết cho $B=3x^2y^{n}$.
= Hạng tử $5x^ny^3$ chia hết cho $3x^2y^n$ khi $n>=2$ và $n<=3$.<br>Hạng tử $7x^4y^{n+1}$ chia hết cho $3x^2y^n$ với mọi $n$.<br>Vậy $n=2$ hoặc $n=3$.
?! Cho $M=(2x^3-8x^2+10x):2x$ với $x!=0$.<br>a) Rút gọn $M$.<br>b) Chứng minh $M>0$ với mọi $x$ khác 0. (Gợi ý: viết $M=(x-2)(x-2)+1$.)
= a) $M=x^2-4x+5$.<br>b) $(x-2)(x-2)+1=x^2-4x+4+1=x^2-4x+5=M$.<br>Tích $(x-2)(x-2)$ là bình phương của một số nên không âm, do đó $M>=1>0$.
?! Một đội công nhân trong $x$ ngày làm được $3x^2+5x$ (m) đường, đội kia trong $y$ ngày làm được $2xy+4y$ (m).<br>a) Mỗi ngày trung bình mỗi đội làm được bao nhiêu mét?<br>b) Với $x=6$, đội nào làm nhanh hơn? Hơn bao nhiêu mét mỗi ngày?
= a) Đội một: $(3x^2+5x):x=3x+5$ (m). Đội hai: $(2xy+4y):y=2x+4$ (m).<br>b) $x=6$: đội một $23$ m, đội hai $16$ m. Đội một nhanh hơn $7$ m mỗi ngày.
?! Chứng minh với mọi số nguyên $n$ khác 0, $T=(n^3+3n^2+2n):n$ là tích của hai số nguyên liên tiếp và luôn là số chẵn.
= $T=n^2+3n+2=(n+1)(n+2)$.<br>$n+1$ và $n+2$ là hai số nguyên liên tiếp nên trong đó có một số chẵn. Vậy $T$ là số chẵn.
""")
