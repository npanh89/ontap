from t8 import doc
KEY, PHIEU, BAI_TAP = doc(6, r"""
== I. Hình thành kiến thức
# c hd Hoạt động 1. Hằng đẳng thức là gì?
Nếu hai biểu thức luôn nhận giá trị bằng nhau với mọi giá trị của biến thì đẳng thức giữa chúng gọi là một <b>hằng đẳng thức</b>.
| a) Với $x=1$: $x+2=$ [[3|2|4]] và $4x-1=$ [[3|4|5]]. Với $x=2$: $x+2=4$ còn $4x-1=$ [[7|4|8]].
| b) Vậy $x+2=4x-1$ [[không là hằng đẳng thức|là hằng đẳng thức]].
| c) $a(b+c)=ab+ac$ [[là hằng đẳng thức|không là hằng đẳng thức]], vì đúng với mọi $a$, $b$, $c$.
| d) $(x-1)+(x+1)=2x$ [[là hằng đẳng thức|không là hằng đẳng thức]].
! Muốn chỉ ra một đẳng thức <b>không</b> là hằng đẳng thức, chỉ cần tìm một giá trị của biến làm hai vế khác nhau.
# c hb Hoạt động 2. Hiệu hai bình phương
Thực hiện phép nhân $(A-B)(A+B)$.
| a) $(A-B)(A+B)=A^2+AB-AB-B^2=$ [[A² − B²|A² + B²|A² − 2AB + B²]].
| b) $x^2-9=x^2-3^2=$ [[(x − 3)(x + 3)|(x − 3)²|(x − 9)(x + 9)]].
| c) $(2x+5)(2x-5)=(2x)^2-5^2=$ [[4x² − 25|2x² − 25|4x² + 25]].
! $A^2-B^2=(A-B)(A+B)$.
# c bt Hoạt động 3. Bình phương của một tổng
Hình vuông cạnh $a+b$ được chia thành hai hình vuông và hai hình chữ nhật.@hinh("A 0 0;B 5 0;C 5 5;D 0 5;E 3 0;F 3 5;G 0 3;H 5 3","ABCDA EF GH",ghi="AE:a;EB:b;AG:a;GD:b",an="A B C D E F G H",w=190)@
| a) Hai hình vuông có diện tích $a^2$ và [[b²|ab|2b]]; mỗi hình chữ nhật có diện tích [[ab|2ab|a + b]].
| b) $(a+b)^2=$ [[a² + 2ab + b²|a² + b²|a² + ab + b²]].
| c) $(x+3)^2=$ [[x² + 6x + 9|x² + 9|x² + 3x + 9]].
! $(A+B)^2=A^2+2AB+B^2$. Nhớ hạng tử $2AB$.
# c bh Hoạt động 4. Bình phương của một hiệu
| a) $(A-B)^2=(A-B)(A-B)=A^2-AB-AB+B^2=$ [[A² − 2AB + B²|A² − B²|A² − 2AB − B²]].
| b) $(x-5)^2=$ [[x² − 10x + 25|x² − 25|x² − 10x − 25]].
| c) $(2x-y)^2=$ [[4x² − 4xy + y²|4x² − 2xy + y²|2x² − 4xy + y²]].
! $(A-B)^2=A^2-2AB+B^2$. Hạng tử cuối luôn mang dấu cộng.
== II. Luyện tập
# c b1 Bài 1. Khai triển hoặc viết gọn
Chọn kết quả đúng.
- a) $(x-7)(x+7)$ :: [[x² − 49|x² + 49|x² − 14x + 49]]
- b) $(3x+1)^2$ :: [[9x² + 6x + 1|9x² + 1|3x² + 6x + 1]]
- c) $x^2-8x+16$ :: [[(x − 4)²|(x + 4)²|(x − 8)²]]
- d) $4x^2+12xy+9y^2$ :: [[(2x + 3y)²|(4x + 9y)²|(2x − 3y)²]]
# v b2 Bài 2. Tính nhanh
Tính nhanh bằng hằng đẳng thức: a) $103^2$; &nbsp; b) $99^2$; &nbsp; c) $52*48$.
> a) $103^2=(100+3)^2=10000+600+9=10609$.<br>b) $99^2=(100-1)^2=10000-200+1=9801$.<br>c) $52*48=(50+2)(50-2)=2500-4=2496$.
# v b3 Bài 3. Tìm chỗ sai
Bạn Phúc viết $(x+6)^2=x^2+36$. Hãy thay $x=1$ để kiểm tra và sửa lại.
> Với $x=1$: vế trái $7^2=49$, vế phải $1+36=37$, khác nhau nên Phúc viết sai.<br>Phúc thiếu hạng tử $2*x*6=12x$. Đúng là $(x+6)^2=x^2+12x+36$.
== III. Vận dụng
# v vd Bài 4. Lối đi quanh vườn hoa
Vườn hoa hình vuông cạnh $x$ (m), xung quanh có lối đi rộng đều 2 m.<br>a) Viết biểu thức tính diện tích lối đi.<br>b) Tính diện tích đó khi $x=10$.
> a) Cả vườn và lối đi là hình vuông cạnh $x+4$ (m).<br>Diện tích lối đi: $(x+4)^2-x^2=x^2+8x+16-x^2=8x+16$ (m²).<br>b) $8*10+16=96$ (m²).
""", r"""
== cb 40
? $(x+2)^2$ bằng
> $x^2+4x+4$ | $x^2+4$ | $x^2+2x+4$ | $x^2+4x+2$
= $x^2+2*x*2+2^2=x^2+4x+4$.
? $(x-6)^2$ bằng
> $x^2-12x+36$ | $x^2-36$ | $x^2-6x+36$ | $x^2-12x-36$
= $x^2-2*x*6+6^2=x^2-12x+36$.
? $x^2-16$ bằng
> $(x-4)(x+4)$ | $(x-4)^2$ | $(x-8)(x+8)$ | $(x-16)(x+1)$
= $x^2-4^2=(x-4)(x+4)$.
? $(5-x)(5+x)$ bằng
> $25-x^2$ | $x^2-25$ | $25+x^2$ | $25-10x+x^2$
= $5^2-x^2=25-x^2$.
? $(2x+3)^2$ bằng
> $4x^2+12x+9$ | $4x^2+9$ | $2x^2+12x+9$ | $4x^2+6x+9$
= $(2x)^2+2*2x*3+9=4x^2+12x+9$.
? $x^2+10x+25$ bằng
> $(x+5)^2$ | $(x-5)^2$ | $(x+25)^2$ | $(x+5)(x-5)$
= $x^2+2*x*5+5^2=(x+5)^2$.
? Hằng đẳng thức nào đúng?
> $(a-b)^2=a^2-2ab+b^2$ | $(a-b)^2=a^2-b^2$ | $(a+b)^2=a^2+b^2$ | $a^2-b^2=(a-b)^2$
= Bình phương của một hiệu: $(a-b)^2=a^2-2ab+b^2$.
? Điền vào chỗ trống: $x^2-...+9=(x-3)^2$
> $6x$ | $3x$ | $9x$ | $6$
= $2*x*3=6x$.
? Điền vào chỗ trống: $x^2+14x+...=(x+7)^2$
> 49 | 14 | 7 | 196
= $7^2=49$.
? Giá trị của $x^2-2x+1$ tại $x=101$ là
> 10 000 | 10 201 | 9 999 | 10 100
= $x^2-2x+1=(x-1)^2=100^2=10000$.
? $(x-2y)(x+2y)$ bằng
> $x^2-4y^2$ | $x^2-2y^2$ | $x^2+4y^2$ | $x^2-4xy+4y^2$
= $x^2-(2y)^2=x^2-4y^2$.
? Tính nhanh $201*199$ được
> 39 999 | 40 001 | 40 000 | 39 990
= $(200+1)(200-1)=40000-1=39999$.
? $9x^2-1$ bằng
> $(3x-1)(3x+1)$ | $(9x-1)(9x+1)$ | $(3x-1)^2$ | $(9x-1)(x+1)$
= $(3x)^2-1=(3x-1)(3x+1)$.
? Biểu thức nào là bình phương của một tổng?
> $x^2+4xy+4y^2$ | $x^2+2xy+4y^2$ | $x^2+4y^2$ | $x^2-4xy+4y^2$
= $x^2+4xy+4y^2=(x+2y)^2$.
?? Mỗi đẳng thức sau đúng hay sai với mọi $x$, $y$?
+ $(x-y)^2=(y-x)^2$. :: Bình phương của hai số đối nhau bằng nhau.
- $(x+y)^2=x^2+xy+y^2$. :: Phải là $2xy$.
+ $(x+y)(y-x)=y^2-x^2$. :: $(y+x)(y-x)$.
- $(3x)^2-y^2=(3x-y)^2$. :: Bằng $(3x-y)(3x+y)$.
?? Cho $A=(x+1)^2$ và $B=(x-1)^2$.
+ $A-B=4x$. :: $x^2+2x+1-x^2+2x-1=4x$.
- $A+B=2x^2$. :: $A+B=2x^2+2$.
+ $A*B=(x^2-1)^2$. :: $[(x+1)(x-1)]^2$.
- Tại $x=0$ thì $A>B$. :: $A=B=1$.
?= Tính $35^2-25^2$. :: 600
= $(35-25)(35+25)=10*60=600$.
?= Tính giá trị của $x^2+6x+9$ tại $x=17$. :: 400
= $(x+3)^2=20^2=400$.
?= Tìm số $m$ dương để $x^2+mx+36=(x+6)^2$. :: 12
= $2*6=12$ nên $m=12$.
?= Biết $x-y=4$, $x+y=9$. Tính $x^2-y^2$. :: 36
= $(x-y)(x+y)=4*9=36$.
?! Khai triển:<br>a) $(x+\f{1}{2})^2$; &nbsp; b) $(3x-2y)^2$; &nbsp; c) $(4x-y)(4x+y)$.
= a) $(x+\f{1}{2})^2=x^2+x+\f{1}{4}$.<br>b) $(3x-2y)^2=9x^2-12xy+4y^2$.<br>c) $(4x-y)(4x+y)=16x^2-y^2$.
?! Viết mỗi biểu thức sau dưới dạng bình phương của một tổng hoặc một hiệu:<br>a) $x^2+2x+1$; &nbsp; b) $9x^2-6x+1$; &nbsp; c) $x^2-12xy+36y^2$.
= a) $x^2+2x+1=(x+1)^2$.<br>b) $9x^2-6x+1=(3x-1)^2$.<br>c) $x^2-12xy+36y^2=(x-6y)^2$.
?! Tính nhanh: a) $501^2$; &nbsp; b) $78^2-22^2$; &nbsp; c) $87*93$.
= a) $(500+1)^2=250000+1000+1=251001$.<br>b) $(78-22)(78+22)=56*100=5600$.<br>c) $(90-3)(90+3)=8100-9=8091$.
== lt 45
? Rút gọn $(x+3)^2-(x-3)^2$ được
> $12x$ | $18$ | $6x$ | $2x^2+18$
= $x^2+6x+9-x^2+6x-9=12x$.
? Rút gọn $(x-4)(x+4)-(x-2)^2$ được
> $4x-20$ | $-4x-20$ | $4x-12$ | $-20$
= $x^2-16-x^2+4x-4=4x-20$.
? Giá trị nhỏ nhất của $x^2-4x+7$ là
> 3 | 7 | 2 | $-4$
= $x^2-4x+7=(x-2)^2+3>=3$.
? Biểu thức $25x^2-...+4y^2$ là bình phương của một hiệu khi chỗ trống là
> $20xy$ | $10xy$ | $100xy$ | $20x^2y^2$
= $2*5x*2y=20xy$.
? Biết $x+y=7$, $xy=10$. Giá trị của $x^2+y^2$ là
> 29 | 49 | 39 | 69
= $(x+y)^2-2xy=49-20=29$.
? Tìm $x$ biết $(x+5)^2-x^2=45$
> $x=2$ | $x=4,5$ | $x=-2$ | $x=7$
= $10x+25=45$ nên $x=2$.
? $(x-y)^2+4xy$ bằng
> $(x+y)^2$ | $(x-y)^2$ | $x^2+y^2$ | $(x+2y)^2$
= $x^2-2xy+y^2+4xy=x^2+2xy+y^2=(x+y)^2$.
? $(x^2-3)(x^2+3)$ bằng
> $x^4-9$ | $x^2-9$ | $x^4+9$ | $x^4-6x^2+9$
= $(x^2)^2-3^2=x^4-9$.
? Hình vuông cạnh $a$ tăng mỗi cạnh thêm 3. Diện tích tăng thêm
> $6a+9$ | 9 | $6a$ | $3a+9$
= $(a+3)^2-a^2=6a+9$.
? Với số nguyên $n$, $(2n+1)^2-1$ luôn chia hết cho
> 8 | 16 | 3 | 5
= $(2n+1-1)(2n+1+1)=4n(n+1)$, mà $n(n+1)$ chẵn nên chia hết cho 8.
?? Cho $M=x^2+6x+11$.
+ $M=(x+3)^2+2$. :: $x^2+6x+9+2$.
+ $M>0$ với mọi $x$. :: $M>=2$.
- Giá trị nhỏ nhất của $M$ là 11. :: Là 2, khi $x=-3$.
- $M=2$ khi $x=3$. :: Khi $x=-3$.
?? Cho $a+b=10$, $ab=21$.
+ $a^2+b^2=58$. :: $100-42=58$.
+ $(a-b)^2=16$. :: $(a+b)^2-4ab=100-84=16$.
- $a-b=4$ là giá trị duy nhất. :: $a-b$ có thể bằng 4 hoặc $-4$.
- $a^2-b^2=40$ trong mọi trường hợp. :: Có thể bằng 40 hoặc $-40$.
?= Cho $x-y=3$, $xy=4$. Tính $(x+y)^2$. :: 25
= $(x-y)^2+4xy=9+16=25$.
?= Tính giá trị của $(3x-1)^2-9x(x-1)$ tại $x=5$. :: 16
= $9x^2-6x+1-9x^2+9x=3x+1$; $3*5+1=16$.
?= Tính giá trị của $4x^2-20xy+25y^2$ tại $x=15$, $y=4$. :: 100
= $(2x-5y)^2=(30-20)^2=100$.
?= Giá trị nhỏ nhất của $x^2-10x+30$ là bao nhiêu? :: 5
= $(x-5)^2+5>=5$.
?! Rút gọn:<br>a) $(2x+1)^2+(2x-1)^2$; &nbsp; b) $(x+y)^2-(x-y)(x+y)-2xy$.
= a) $(2x+1)^2+(2x-1)^2=4x^2+4x+1+4x^2-4x+1=8x^2+2$.<br>b) $(x+y)^2-(x-y)(x+y)-2xy=x^2+2xy+y^2-x^2+y^2-2xy=2y^2$.
?! Tìm $x$ biết:<br>a) $(x-3)^2-x(x-2)=1$; &nbsp; b) $(2x+1)^2-4(x-1)(x+1)=13$.
= a) $x^2-6x+9-x^2+2x=1$, hay $-4x+9=1$, suy ra $x=2$.<br>b) $4x^2+4x+1-4x^2+4=13$, hay $4x+5=13$, suy ra $x=2$.
?! Một miếng bìa hình vuông cạnh $a$ (cm), ở giữa khoét một lỗ hình vuông cạnh $b$ (cm).<br>a) Viết diện tích phần còn lại dưới dạng tích.<br>b) Tính nhanh diện tích khi $a=65$, $b=35$.
= a) $a^2-b^2=(a-b)(a+b)$ (cm²).<br>b) $(65-35)(65+35)=30*100=3000$ (cm²).
== nc 50
? Giá trị lớn nhất của $-x^2+8x-10$ là
> 6 | $-10$ | 16 | 8
= $-(x^2-8x+16)+16-10=6-(x-4)^2<=6$.
? Rút gọn $(2+1)(2^2+1)(2^4+1)(2^8+1)$ được
> $2^{16}-1$ | $2^{15}-1$ | $2^{16}+1$ | $2^{32}-1$
= Nhân với $2-1=1$ rồi dùng hiệu hai bình phương liên tiếp: $2^{16}-1$.
? Biết $x+\f{1}{x}=5$. Giá trị của $x^2+\f{1}{x^2}$ là
> 23 | 25 | 27 | 10
= $(x+\f{1}{x})^2-2=25-2=23$.
? Biết $x^2+y^2-2x+4y+5=0$. Khi đó
> $x=1$, $y=-2$ | $x=-1$, $y=2$ | $x=1$, $y=2$ | $x=2$, $y=-4$
= $(x-1)^2+(y+2)^2=0$ nên $x=1$, $y=-2$.
? So sánh $A=2026*2028$ và $B=2027^2$
> $A=B-1$ | $A=B$ | $A=B+1$ | $A=B-2$
= $A=(2027-1)(2027+1)=2027^2-1=B-1$.
? $(a+b+c)^2$ bằng
> $a^2+b^2+c^2+2ab+2bc+2ca$ | $a^2+b^2+c^2$ | $a^2+b^2+c^2+ab+bc+ca$ | $a^2+b^2+c^2+2abc$
= $[(a+b)+c]^2=(a+b)^2+2(a+b)c+c^2=a^2+b^2+c^2+2ab+2bc+2ca$.
? Tổng $100^2-99^2+98^2-97^2+...+2^2-1^2$ bằng
> 5 050 | 5 000 | 10 100 | 4 950
= $(100+99)+(98+97)+...+(2+1)=\f{100*101}{2}=5050$.
? Một số chính phương chia cho 4 có thể có số dư là
> 0 hoặc 1 | 2 hoặc 3 | 1 hoặc 2 | 0 hoặc 3
= $(2k)^2=4k^2$ dư 0; $(2k+1)^2=4k^2+4k+1$ dư 1.
?? Cho $P=x^2-2xy+2y^2-4y+7$.
+ $P=(x-y)^2+(y-2)^2+3$. :: $x^2-2xy+y^2+y^2-4y+4+3$.
+ Giá trị nhỏ nhất của $P$ là 3. :: Khi $x=y=2$.
- $P=3$ khi $x=0$, $y=2$. :: Khi đó $P=4+0+3=7$.
- $P$ có giá trị lớn nhất bằng 7. :: $P$ không có giá trị lớn nhất.
?? Cho $n$ là số nguyên.
+ $(n+3)^2-(n-3)^2$ chia hết cho 12. :: Bằng $12n$.
- $n^2+n+1$ luôn là số chẵn. :: $n(n+1)$ chẵn nên $n^2+n+1$ lẻ.
+ $n^2+2n+2$ luôn dương. :: $(n+1)^2+1>0$.
- $(n+1)^2-n^2$ luôn chia hết cho 2. :: Bằng $2n+1$, là số lẻ.
?= Cho $x^2+y^2=20$, $xy=8$, $x>0$, $y>0$. Tính $x+y$. :: 6
= $(x+y)^2=20+16=36$, $x+y>0$ nên $x+y=6$.
?= Biết $a+b+c=9$, $ab+bc+ca=23$. Tính $a^2+b^2+c^2$. :: 35
= $9^2-2*23=81-46=35$.
?= Hai số chẵn liên tiếp có hiệu bình phương bằng 68. Tìm số lớn. :: 18
= $(n+2)^2-n^2=4n+4=68$, $n=16$; số lớn là $18$.
?! Chứng minh rằng với mọi $x$:<br>a) $x^2+x+1>0$; &nbsp; b) $-x^2+4x-5<0$.
= a) $x^2+x+1=(x+\f{1}{2})^2+\f{3}{4}>0$.<br>b) $-x^2+4x-5=-(x-2)^2-1<0$.
?! Chứng minh: nếu $a^2+b^2+c^2=ab+bc+ca$ thì $a=b=c$.
= Nhân hai vế với 2 rồi chuyển vế: $2a^2+2b^2+2c^2-2ab-2bc-2ca=0$.<br>Viết thành $(a-b)^2+(b-c)^2+(c-a)^2=0$.<br>Tổng ba số không âm bằng 0 nên $a-b=b-c=c-a=0$, suy ra $a=b=c$.
?! Một người có 40 m lưới thép, rào một khu vườn hình chữ nhật. Gọi một cạnh là $x$ (m).<br>a) Viết biểu thức diện tích $S$.<br>b) Viết $S$ dưới dạng $100-(x-10)^2$ và tìm kích thước để diện tích lớn nhất.
= a) Cạnh kia $20-x$ (m), $S=x(20-x)=20x-x^2$ (m²).<br>b) $100-(x-10)^2=100-x^2+20x-100=20x-x^2=S$. Vì $(x-10)^2>=0$ nên $S<=100$, dấu bằng khi $x=10$. Diện tích lớn nhất là 100 m² khi vườn là hình vuông cạnh 10 m.
?! a) Chứng minh $(10a+5)^2=100a(a+1)+25$.<br>b) Dùng kết quả đó để tính nhẩm $35^2$, $85^2$, $105^2$.
= a) $(10a+5)^2=100a^2+100a+25=100a(a+1)+25$.<br>b) $35^2=100*3*4+25=1225$; $85^2=100*8*9+25=7225$; $105^2=100*10*11+25=11025$.
""")
