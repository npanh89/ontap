from t8 import doc
KEY, PHIEU, BAI_TAP = doc(3, r"""
== I. Hình thành kiến thức
# c cong Hoạt động 1. Cộng hai đa thức
Cho $A=3x^2y-2xy+1$ và $B=x^2y+5xy-4$. Tính $A+B$.
| a) Nối hai đa thức bằng dấu cộng, bỏ dấu ngoặc: các hạng tử của $B$ [[giữ nguyên dấu|đổi dấu]].
| b) $3x^2y+x^2y=$ [[4x²y|3x²y|4x⁴y²]]; $-2xy+5xy=$ [[3xy|−7xy|7xy]]; $1-4=$ [[−3|3|−5]].
| c) $A+B=$ [[4x²y + 3xy − 3|4x²y − 7xy − 3|4x²y + 3xy + 5]].
! Cộng hai đa thức: viết liền bằng dấu cộng, bỏ dấu ngoặc rồi thu gọn.
# c tru Hoạt động 2. Trừ hai đa thức
Với $A$, $B$ như trên, tính $A-B=(3x^2y-2xy+1)-(x^2y+5xy-4)$.
| a) Bỏ dấu ngoặc có dấu trừ đằng trước: các hạng tử của $B$ [[đổi dấu|giữ nguyên dấu]].
| b) $-(x^2y+5xy-4)=$ [[−x²y − 5xy + 4|−x²y + 5xy − 4|−x²y − 5xy − 4]].
| c) $A-B=$ [[2x²y − 7xy + 5|2x²y + 3xy − 3|2x²y − 7xy − 3]].
! Trừ hai đa thức: đổi dấu <b>tất cả</b> các hạng tử của đa thức trừ.
# c tc Hoạt động 3. Tính chất
Phép cộng đa thức có tính chất giao hoán, kết hợp như phép cộng các số.
- a) $A+B=B+A$ :: [[Đúng|Sai]]
- b) $(A+B)+C=A+(B+C)$ :: [[Đúng|Sai]]
- c) $A-B=B-A$ :: [[Sai|Đúng]]
- d) Nếu $M+A=B$ thì $M=B-A$ :: [[Đúng|Sai]]
== II. Luyện tập
# c b1 Bài 1. Tính nhanh
Chọn kết quả đúng.
- a) $(2x+y)+(x-3y)$ :: [[3x − 2y|3x + 4y|x − 2y]]
- b) $(2x+y)-(x-3y)$ :: [[x + 4y|x − 2y|3x + 4y]]
- c) $(x^2-xy)-(x^2+xy)$ :: [[−2xy|0|2xy]]
- d) $(5ab-1)+(1-5ab)$ :: [[0|10ab|−2]]
# v b2 Bài 2. Tính tổng, hiệu
Cho $P=x^3-2x^2y+y$ và $Q=2x^3+x^2y-3y$. Tính $P+Q$ và $P-Q$.
> $P+Q=3x^3-x^2y-2y$.<br>$P-Q=x^3-2x^2y+y-2x^3-x^2y+3y=-x^3-3x^2y+4y$.
# v b3 Bài 3. Tìm đa thức chưa biết
Tìm đa thức $M$ biết $M+(2x^2-xy)=5x^2+3xy$.
> $M=(5x^2+3xy)-(2x^2-xy)=5x^2+3xy-2x^2+xy=3x^2+4xy$.
== III. Vận dụng
# v vd Bài 4. Chu vi và phần đường còn lại
Ba cạnh của một khu đất hình tam giác dài $2x+y$; $3x-1$; $x+2y$ (m). Người ta đã rào xong một đoạn dài $4x-y$ (m).<br>a) Viết đa thức biểu thị phần hàng rào còn phải làm.<br>b) Tính phần còn lại khi $x=15$, $y=8$.
> a) Chu vi: $(2x+y)+(3x-1)+(x+2y)=6x+3y-1$ (m).<br>Còn phải rào: $(6x+3y-1)-(4x-y)=2x+4y-1$ (m).<br>b) $2*15+4*8-1=61$ (m).
""", r"""
== cb 40
? $(3x+2)+(x-5)$ bằng
> $4x-3$ | $4x+7$ | $2x-3$ | $3x-3$
= $3x+2+x-5=4x-3$.
? $(3x+2)-(x-5)$ bằng
> $2x+7$ | $2x-3$ | $4x+7$ | $2x-7$
= $3x+2-x+5=2x+7$.
? Bỏ dấu ngoặc $-(2a-3b+c)$ được
> $-2a+3b-c$ | $-2a-3b+c$ | $-2a+3b+c$ | $2a+3b-c$
= Đổi dấu tất cả các hạng tử: $-2a+3b-c$.
? $(x^2+xy)+(x^2-xy)$ bằng
> $2x^2$ | $2x^2+2xy$ | $2xy$ | $x^4$
= $xy-xy=0$ nên kết quả là $2x^2$.
? $(x^2+xy)-(x^2-xy)$ bằng
> $2xy$ | $0$ | $2x^2$ | $-2xy$
= $x^2+xy-x^2+xy=2xy$.
? $(5x^2y-3)+(3-2x^2y)$ bằng
> $3x^2y$ | $7x^2y$ | $3x^2y-6$ | $3x^2y+6$
= $5x^2y-2x^2y-3+3=3x^2y$.
? Nếu $M+N=P$ thì $N$ bằng
> $P-M$ | $M-P$ | $P+M$ | $-P-M$
= Chuyển vế: $N=P-M$.
? Đa thức đối của $2x-y+3$ là
> $-2x+y-3$ | $-2x-y+3$ | $2x+y-3$ | $-2x+y+3$
= Đổi dấu mọi hạng tử: $-2x+y-3$.
? $(a+b)-(a-b)$ bằng
> $2b$ | $2a$ | $0$ | $-2b$
= $a+b-a+b=2b$.
? Tổng của $x^2-1$ và $2x+1$ là
> $x^2+2x$ | $x^2+2x+2$ | $3x^2$ | $x^2+2x-2$
= $x^2-1+2x+1=x^2+2x$.
? Hiệu của $4xy$ và $xy-2$ là
> $3xy+2$ | $3xy-2$ | $5xy-2$ | $4+2$
= $4xy-(xy-2)=3xy+2$.
? Tam giác có ba cạnh $x$, $x+2$, $2x-1$. Chu vi là
> $4x+1$ | $4x+3$ | $3x+1$ | $4x-1$
= $x+(x+2)+(2x-1)=4x+1$.
? $(x-y)+(y-z)+(z-x)$ bằng
> $0$ | $2x$ | $2x-2y$ | $x+y+z$
= Các hạng tử đối nhau triệt tiêu, tổng bằng $0$.
? Giá trị của $(2x+y)-(x+y)$ tại $x=5$, $y=100$ là
> 5 | 105 | 205 | 10
= $2x+y-x-y=x$, tại $x=5$ bằng 5.
?? Cho $A=x^2-2xy+y^2$, $B=x^2+2xy+y^2$.
+ $A+B=2x^2+2y^2$. :: $-2xy+2xy=0$.
- $A-B=4xy$. :: $A-B=-4xy$.
+ $B-A=4xy$. :: $2xy+2xy=4xy$.
- $A+B$ có 3 hạng tử sau khi thu gọn. :: Có 2 hạng tử.
?? Mỗi khẳng định sau đúng hay sai?
+ Tổng của hai đa thức là một đa thức. :: Cộng các đơn thức vẫn được đa thức.
- $-(x-y)=-x-y$. :: $-(x-y)=-x+y$.
+ $A-B=A+(-B)$. :: Trừ một đa thức là cộng với đa thức đối.
- Tổng của hai đa thức bậc 2 luôn có bậc 2. :: Ví dụ $x^2+x$ và $-x^2$ có tổng là $x$, bậc 1.
?= Tính giá trị của $(3x+2y)+(x-2y)$ tại $x=6$, $y=7$. :: 24
= $3x+2y+x-2y=4x$; $4*6=24$.
?= $(4x-3)-(x+5)=ax+b$. Tính $b$. :: -8
= $4x-3-x-5=3x-8$ nên $b=-8$.
?= Tính giá trị của $(x^2+y)-(x^2-3y)$ tại $y=2,5$. :: 10
= $x^2+y-x^2+3y=4y$; $4*2,5=10$.
?= Hệ số của $xy$ trong tổng $(2x^2-5xy)+(3xy+y^2)$ là bao nhiêu? :: -2
= $-5+3=-2$.
?! Tính:<br>a) $(2x^2y-3xy)+(x^2y+xy-1)$; &nbsp; b) $(4x-5y+2)-(x-2y-6)$.
= a) $2x^2y-3xy+x^2y+xy-1=3x^2y-2xy-1$.<br>b) $4x-5y+2-x+2y+6=3x-3y+8$.
?! Cho $A=3x^2-xy$, $B=x^2+4xy-2$. Tính $A+B$, $A-B$, $B-A$.
= $A+B=4x^2+3xy-2$.<br>$A-B=3x^2-xy-x^2-4xy+2=2x^2-5xy+2$.<br>$B-A=-2x^2+5xy-2$.
?! Tìm đa thức $M$ biết:<br>a) $M-(x^2-y)=2x^2+y$; &nbsp; b) $(3xy+1)-M=xy-4$.
= a) $M=2x^2+y+x^2-y=3x^2$.<br>b) $M=(3xy+1)-(xy-4)=2xy+5$.
== lt 45
? $(x^2-2y+xy+1)-(x^2+y-x^2y^2-1)$ bằng
> $x^2y^2+xy-3y+2$ | $x^2y^2+xy-y$ | $-x^2y^2+xy-3y+2$ | $2x^2+xy-3y+2$
= $x^2-2y+xy+1-x^2-y+x^2y^2+1=x^2y^2+xy-3y+2$.
? Cho $A=x+y$, $B=x-y$, $C=2x$. Khẳng định nào đúng?
> $A+B-C=0$ | $A-B=C$ | $A+B+C=0$ | $A-B-C=0$
= $A+B=2x=C$ nên $A+B-C=0$.
? Tổng $A+B+C$ với $A=x^2-y$, $B=y-2x^2$, $C=x^2+3$ là
> $3$ | $x^2+3$ | $2y+3$ | $-3$
= $x^2-y+y-2x^2+x^2+3=3$.
? $2(x+3y)-(x-y)$ bằng
> $x+7y$ | $x+5y$ | $3x+5y$ | $x+2y$
= $2x+6y-x+y=x+7y$.
? Đa thức cần cộng vào $x^2+3x-1$ để được $2x^2-x$ là
> $x^2-4x+1$ | $x^2+2x-1$ | $3x^2+2x-1$ | $-x^2+4x-1$
= $2x^2-x-(x^2+3x-1)=x^2-4x+1$.
? Hình chữ nhật có chu vi $6x+4y$, một cạnh là $x+2y$. Cạnh kia là
> $2x$ | $5x+2y$ | $2x+2y$ | $4x$
= Nửa chu vi $3x+2y$; cạnh kia $3x+2y-(x+2y)=2x$.
? Một kho có $5x+20$ bao gạo, xuất lần 1 $2x-5$ bao, lần 2 $x+8$ bao. Trong kho còn
> $2x+17$ bao | $2x+7$ bao | $2x+23$ bao | $8x+23$ bao
= $5x+20-(2x-5)-(x+8)=5x+20-2x+5-x-8=2x+17$.
? Cho $A-B=x^2$ và $B-C=2x-x^2$. Khi đó $A-C$ bằng
> $2x$ | $2x^2-2x$ | $2x^2$ | $-2x$
= $A-C=(A-B)+(B-C)=x^2+2x-x^2=2x$.
? Giá trị của $(x^3y-2)-(x^3y-3x)+2$ tại $x=-4$, $y=\f{5}{7}$ là
> $-12$ | 12 | $-8$ | $-16$
= $x^3y-2-x^3y+3x+2=3x$; $3*(-4)=-12$.
? Bậc của hiệu $(x^3+2x^2y)-(x^3-xy)$ là
> 3 | 2 | 6 | 4
= $2x^2y+xy$ có bậc 3.
?? Cho $A=2x^2y-xy+3$ và $B=-2x^2y+4xy$.
+ $A+B=3xy+3$. :: $2x^2y-2x^2y=0$; $-xy+4xy=3xy$.
- $A+B$ có bậc 3. :: Bậc 2.
+ $A-B=4x^2y-5xy+3$. :: $2x^2y+2x^2y=4x^2y$; $-xy-4xy=-5xy$.
- Nếu $C=A+2B$ thì $C=-2x^2y+3xy+3$. :: $2x^2y-4x^2y=-2x^2y$; $-xy+8xy=7xy$.
?? Ba bạn góp sách: An góp $x+5$ quyển, Bình góp $2x-3$ quyển, Chi góp ít hơn tổng của An và Bình $x$ quyển.
+ An và Bình góp $3x+2$ quyển. :: $x+5+2x-3=3x+2$.
+ Chi góp $2x+2$ quyển. :: $3x+2-x=2x+2$.
- Cả ba góp $6x+4$ quyển. :: $3x+2+2x+2=5x+4$.
- Với $x=10$, Chi góp nhiều hơn An 10 quyển. :: $22-15=7$.
?= Cho $A=x^2+3x$, $B=x^2-2x+1$. Tính giá trị của $A-B$ tại $x=5$. :: 24
= $A-B=5x-1$; $5*5-1=24$.
?= Tìm $a$ để $(ax^2+x)-(3x^2-x)$ không chứa $x^2$. :: 3
= $(a-3)x^2+2x$; $a-3=0$ nên $a=3$.
?= Cho $x+y=4$, $y+z=6$, $x+z=8$. Tính $x+y+z$. :: 9
= Cộng ba đẳng thức: $2(x+y+z)=18$ nên $x+y+z=9$.
?= Tính giá trị của $3(x+2y)-2(x+3y)$ tại $x=-7$, $y=99$. :: -7
= $3x+6y-2x-6y=x$; tại $x=-7$ bằng $-7$.
?! Cho $A=x^2y+2xy^2-3$, $B=2x^2y-xy^2+1$, $C=-x^2y+4$.<br>a) Tính $A+B+C$.<br>b) Tính $A-B-C$.
= a) $A+B+C=2x^2y+xy^2+2$.<br>b) $A-B-C=x^2y+2xy^2-3-2x^2y+xy^2-1+x^2y-4=3xy^2-8$.
?! Hai xe cùng xuất phát từ A, đi về hai phía ngược nhau. Xe thứ nhất đi $50t$ km, xe thứ hai đi $40t-10$ km sau $t$ giờ.<br>a) Viết biểu thức khoảng cách hai xe sau $t$ giờ.<br>b) Nếu hai xe đi cùng chiều thì xe thứ nhất cách xe thứ hai bao nhiêu?<br>c) Tính cả hai kết quả với $t=2$.
= a) $50t+40t-10=90t-10$ (km).<br>b) $50t-(40t-10)=10t+10$ (km).<br>c) $t=2$: $90*2-10=170$ km; $10*2+10=30$ km.
?! Chứng minh giá trị biểu thức sau không phụ thuộc vào $x$, $y$:<br>$(3x-2y+5)-(x+4y-1)-(2x-6y-3)$.
= $3x-2y+5-x-4y+1-2x+6y+3=9$.<br>Kết quả luôn bằng 9 nên không phụ thuộc vào $x$, $y$.
== nc 45
? Cho $A+B=3x^2+y$ và $A-B=x^2-y$. Khi đó $A$ bằng
> $2x^2$ | $4x^2$ | $x^2+y$ | $2x^2+y$
= Cộng hai đẳng thức: $2A=4x^2$ nên $A=2x^2$.
? Với $A$, $B$ bất kì, $(A+B)-(A-B)$ bằng
> $2B$ | $2A$ | 0 | $A-B$
= $A+B-A+B=2B$.
? Cho $a+b+c=0$. Giá trị của $(a+b)+(b+c)+(c+a)$ là
> 0 | 1 | $a$ | 3
= Tổng bằng $2(a+b+c)=0$.
? Tổng của ba số nguyên liên tiếp có số ở giữa là $n$ bằng
> $3n$ | $3n+3$ | $n^3$ | $3n-1$
= $(n-1)+n+(n+1)=3n$.
? Đa thức $A$ thỏa mãn $2A+(x-4y)=5x+2y$ là
> $2x+3y$ | $4x+6y$ | $3x-y$ | $2x-y$
= $2A=5x+2y-x+4y=4x+6y$ nên $A=2x+3y$.
? Hiệu của số có ba chữ số $a$, $b$, $c$ và số viết ngược lại là
> $99a-99c$ | $100a-c$ | $99a+99c$ | $90a-90c$
= $(100a+10b+c)-(100c+10b+a)=99a-99c$.
? Giá trị nhỏ nhất của $(2x^2+y^2+1)-(x^2-4)$ là
> 5 | $-3$ | 1 | 4
= $2x^2+y^2+1-x^2+4=x^2+y^2+5>=5$.
? Cho $A=x-2y$, $B=y-2z$, $C=z-2x$. Tổng $A+B+C$ bằng
> $-x-y-z$ | $x+y+z$ | 0 | $3x+3y+3z$
= $x-2y+y-2z+z-2x=-x-y-z$.
?? Cho $A=x^2+2xy$, $B=y^2-2xy$.
+ $A+B>=0$ với mọi $x$, $y$. :: $A+B=x^2+y^2$.
+ $A$ và $B$ không thể cùng âm. :: Tổng của chúng không âm.
- $A-B=x^2-y^2$. :: $A-B=x^2+4xy-y^2$.
- Tại $x=y=1$ thì $B>A$. :: $A=3$, $B=-1$.
?? Một số tự nhiên có hai chữ số $a$ (hàng chục) và $b$ (hàng đơn vị), $a>b$.
+ Tổng của số đó và số viết ngược lại chia hết cho 11. :: $11a+11b$.
+ Hiệu của số đó và số viết ngược lại chia hết cho 9. :: $9a-9b$.
- Hiệu của số đó và tổng hai chữ số của nó chia hết cho 10. :: $10a+b-a-b=9a$, chia hết cho 9.
- Nếu hiệu của số đó và số viết ngược lại là 27 thì $a-b=9$. :: $9(a-b)=27$ nên $a-b=3$.
?= Cho $A+B=10x+2$, $A-B=4x+6$. Tính giá trị của $B$ tại $x=3$. :: 7
= $2B=(10x+2)-(4x+6)=6x-4$, $B=3x-2$. Tại $x=3$: $B=7$.
?= Cho $x-y=2$, $y-z=5$. Tính $x-z$. :: 7
= $x-z=(x-y)+(y-z)=2+5=7$.
?= Tổng $(x+1)+(x+2)+(x+3)+...+(x+20)$ bằng $20x+b$. Tính $b$. :: 210
= $1+2+...+20=\f{20*21}{2}=210$.
?! Cho $A+B=5x^2-xy$, $B+C=3x^2+2xy$, $A+C=4x^2-3xy$. Tìm $A$, $B$, $C$.
= Cộng ba đẳng thức: $2(A+B+C)=12x^2-2xy$ nên $A+B+C=6x^2-xy$.<br>$A=(6x^2-xy)-(3x^2+2xy)=3x^2-3xy$.<br>$B=(6x^2-xy)-(4x^2-3xy)=2x^2+2xy$.<br>$C=(6x^2-xy)-(5x^2-xy)=x^2$.
?! Chứng minh tổng của 5 số nguyên liên tiếp luôn chia hết cho 5. Tổng của 4 số nguyên liên tiếp có luôn chia hết cho 4 không?
= Gọi số ở giữa là $n$: $(n-2)+(n-1)+n+(n+1)+(n+2)=5n$, chia hết cho 5.<br>Bốn số $n$, $n+1$, $n+2$, $n+3$ có tổng $4n+6$, chia 4 dư 2 nên không chia hết cho 4.
?! Trò chơi đoán số: nghĩ một số, cộng thêm 8, nhân đôi, trừ đi 10, rồi trừ hai lần số đã nghĩ. Chứng minh kết quả luôn như nhau và tìm kết quả đó.
= Gọi số đã nghĩ là $x$: $2(x+8)-10-2x=2x+16-10-2x=6$.<br>Kết quả luôn bằng 6, không phụ thuộc số đã nghĩ.
?! Cho $A=5x^2+6xy-y^2$, $B=-4x^2-6xy+3y^2$. Chứng minh rằng với mọi $x$, $y$ không đồng thời bằng 0, trong hai đa thức $A$, $B$ có ít nhất một đa thức nhận giá trị dương.
= $A+B=x^2+2y^2$.<br>Khi $x$, $y$ không đồng thời bằng 0 thì $x^2+2y^2>0$.<br>Nếu cả $A$ và $B$ đều không dương thì tổng không dương, mâu thuẫn. Vậy có ít nhất một đa thức nhận giá trị dương.
""")
