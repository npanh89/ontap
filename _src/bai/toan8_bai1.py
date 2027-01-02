from t8 import doc
KEY, PHIEU, BAI_TAP = doc(1, r"""
== I. Hình thành kiến thức
# c nb Hoạt động 1. Đơn thức là gì?
Đơn thức là biểu thức chỉ gồm một số, một biến, hoặc một tích giữa các số và các biến. Biểu thức nào sau đây là đơn thức?
- a) $5x^2y$ :: [[Đơn thức|Không phải đơn thức]]
- b) $x+2y$ :: [[Không phải đơn thức|Đơn thức]]
- c) $-7$ :: [[Đơn thức|Không phải đơn thức]]
- d) $\f{3}{x}$ :: [[Không phải đơn thức|Đơn thức]]
- e) $\f{2}{3}xy*(-6)x$ :: [[Đơn thức|Không phải đơn thức]]
! Số 0 cũng là đơn thức, gọi là đơn thức không. Biểu thức có phép cộng, trừ giữa các biến hoặc có biến ở mẫu không phải là đơn thức.
# c tg Hoạt động 2. Thu gọn đơn thức
Thu gọn $A=2x^2y*(-3)xy^3$.
| a) Nhân các số: $2*(-3)=$ [[−6|6|−1]].
| b) Nhân các lũy thừa của $x$: $x^2*x=$ [[x³|x²|2x²]]; của $y$: $y*y^3=$ [[y⁴|y³|2y³]].
| c) Vậy $A=$ [[−6x³y⁴|6x³y⁴|−6x²y³]]. Hệ số là [[−6|6|3]], phần biến là [[x³y⁴|x²y³|−6x³y⁴]].
! Đơn thức thu gọn chỉ gồm một số (hệ số) viết trước và các biến, mỗi biến viết một lần dưới dạng lũy thừa.
# c bac Hoạt động 3. Bậc của đơn thức
Bậc của đơn thức thu gọn (hệ số khác 0) là tổng số mũ của tất cả các biến.
- a) $4x^3y^2$ :: [[Bậc 5|Bậc 6|Bậc 3]]
- b) $-xyz$ :: [[Bậc 3|Bậc 1|Bậc 0]]
- c) $9$ :: [[Bậc 0|Bậc 1|Bậc 9]]
- d) $2^3x^4$ :: [[Bậc 4|Bậc 7|Bậc 12]]
! Số khác 0 là đơn thức bậc 0. Số 0 là đơn thức không có bậc.
# c dd Hoạt động 4. Đơn thức đồng dạng
Hai đơn thức đồng dạng là hai đơn thức có hệ số khác 0 và có cùng phần biến.
| a) $3x^2y$ và $-5x^2y$ [[đồng dạng|không đồng dạng]]; $2xy^2$ và $2x^2y$ [[không đồng dạng|đồng dạng]].
| b) $3x^2y+(-5x^2y)=(3-5)x^2y=$ [[−2x²y|8x²y|−2x⁴y²]].
| c) $7xy^3-2xy^3=$ [[5xy³|9xy³|5]].
! Cộng, trừ các đơn thức đồng dạng: cộng, trừ các hệ số và giữ nguyên phần biến.
== II. Luyện tập
# c b1 Bài 1. Thu gọn và tìm bậc
Chọn kết quả đúng.
- a) Thu gọn $3x*5xy$ :: [[15x²y|15xy|8x²y]]
- b) Thu gọn $\f{1}{2}x^2y*(-4)y^2$ :: [[−2x²y³|−2x²y²|2x²y³]]
- c) Bậc của $3x*5xy$ :: [[3|2|4]]
- d) Giá trị của $2x^2y$ tại $x=-1$, $y=3$ :: [[6|−6|12]]
# v b2 Bài 2. Cộng, trừ đơn thức đồng dạng
Tính tổng $S=4x^2y^3-x^2y^3+\f{1}{2}x^2y^3$ và giá trị của $S$ tại $x=2$, $y=-1$.
> $S=(4-1+\f{1}{2})x^2y^3=\f{7}{2}x^2y^3$.<br>Tại $x=2$, $y=-1$: $S=\f{7}{2}*4*(-1)=-14$.
# v b3 Bài 3. Tìm chỗ sai
Bạn Khoa thu gọn $(-2)x^3y*3x^2y^2=-6x^6y^2$. Khoa sai ở đâu? Sửa lại.
> Khoa nhân các số mũ thay vì cộng. Nhân hai lũy thừa cùng cơ số thì cộng số mũ: $x^3*x^2=x^5$; $y*y^2=y^3$.<br>Kết quả đúng: $-6x^5y^3$.
== III. Vận dụng
# v vd Bài 4. Thể tích thùng hàng
Một thùng hàng hình hộp chữ nhật có chiều rộng $x$ (dm), chiều dài gấp 3 lần chiều rộng, chiều cao $y$ (dm).<br>a) Viết đơn thức thu gọn tính thể tích thùng, nêu hệ số và bậc.<br>b) Tính thể tích khi $x=4$, $y=5$.
> a) $V=x*3x*y=3x^2y$ (dm³). Hệ số 3, bậc 3.<br>b) $V=3*4^2*5=240$ (dm³).
""", r"""
== cb 40
? Biểu thức nào sau đây là đơn thức?
> $-4xy^2$ | $x-y$ | $\f{x}{y}$ | $2x+1$
= $-4xy^2$ là tích của số và các biến nên là đơn thức.
? Biểu thức nào <b>không</b> là đơn thức?
> $3+x^2$ | $3x^2$ | $\f{x^2}{3}$ | $0$
= $3+x^2$ có phép cộng nên không là đơn thức. ($\f{x^2}{3}=\f{1}{3}x^2$ là đơn thức.)
? Hệ số của đơn thức $-5x^3y$ là
> $-5$ | $5$ | $3$ | $x^3y$
= Hệ số là phần số của đơn thức thu gọn: $-5$.
? Phần biến của đơn thức $\f{2}{7}x^2y^5$ là
> $x^2y^5$ | $\f{2}{7}$ | $xy$ | $y^5$
= Phần biến là $x^2y^5$.
? Bậc của đơn thức $8x^2y^4z$ là
> 7 | 6 | 8 | 15
= Tổng số mũ $2+4+1=7$.
? Đơn thức nào là đơn thức thu gọn?
> $-2x^3y^2$ | $2x*3y$ | $x^2yx$ | $5xy*y$
= Trong $-2x^3y^2$, mỗi biến chỉ xuất hiện một lần dưới dạng lũy thừa.
? Thu gọn $4x^2*(-2)x^3$ được
> $-8x^5$ | $-8x^6$ | $8x^5$ | $2x^5$
= $4*(-2)=-8$; $x^2*x^3=x^5$. Kết quả $-8x^5$.
? Đơn thức đồng dạng với $3x^2y$ là
> $-x^2y$ | $3xy^2$ | $3x^2$ | $x^2y^2$
= $-x^2y$ có cùng phần biến $x^2y$.
? Tổng $5xy^2+3xy^2$ bằng
> $8xy^2$ | $8x^2y^4$ | $15xy^2$ | $2xy^2$
= $(5+3)xy^2=8xy^2$.
? Hiệu $2x^3-6x^3$ bằng
> $-4x^3$ | $4x^3$ | $-4$ | $-4x^6$
= $(2-6)x^3=-4x^3$.
? Giá trị của đơn thức $3xy^2$ tại $x=2$, $y=-1$ là
> 6 | $-6$ | 12 | 36
= $3*2*(-1)^2=6$.
? Số 0 là
> đơn thức không có bậc | đơn thức bậc 0 | đơn thức bậc 1 | không phải đơn thức
= Số 0 gọi là đơn thức không và là đơn thức không có bậc.
? Đơn thức $-xy^3$ có hệ số và bậc lần lượt là
> $-1$ và 4 | 0 và 4 | $-1$ và 3 | 1 và 4
= $-xy^3=(-1)xy^3$ nên hệ số là $-1$, bậc $1+3=4$.
? Diện tích hình chữ nhật có hai cạnh $2x$ và $5y$ là
> $10xy$ | $7xy$ | $4x+10y$ | $10x^2y$
= $2x*5y=10xy$.
?? Cho đơn thức $A=3x^2y*(-2)xy^2$.
+ Dạng thu gọn là $-6x^3y^3$. :: $3*(-2)=-6$; $x^2*x=x^3$; $y*y^2=y^3$.
+ Bậc của $A$ là 6. :: $3+3=6$.
- Hệ số của $A$ là 3. :: Hệ số là $-6$.
- Tại $x=1$, $y=-1$ thì $A=-6$. :: $-6*1*(-1)=6$.
?? Mỗi khẳng định sau đúng hay sai?
+ Số 12 là đơn thức bậc 0. :: Mọi số khác 0 là đơn thức bậc 0.
- $2x^2y$ và $2xy^2$ đồng dạng. :: Phần biến khác nhau.
+ $5x^3y$ và $\f{1}{3}x^3y$ đồng dạng. :: Cùng phần biến $x^3y$.
- $x^2+x^2=x^4$. :: $x^2+x^2=2x^2$.
?= Tìm bậc của đơn thức $5x^3y^2*2xy$. :: 7
= $5x^3y^2*2xy=10x^4y^3$, bậc $4+3=7$.
?= Tính giá trị của $-2x^2y$ tại $x=3$, $y=-2$. :: 36
= $-2*9*(-2)=36$.
?= Tìm hệ số của đơn thức $\f{1}{2}x*(-8)y*3x$. :: -12
= $\f{1}{2}*(-8)*3=-12$.
?= Tìm số $a$ để $ax^2y+4x^2y=10x^2y$. :: 6
= $a+4=10$ nên $a=6$.
?! Thu gọn, chỉ ra hệ số, phần biến và bậc của mỗi đơn thức:<br>a) $7x^2y*2xy^3$; &nbsp; b) $-\f{1}{3}x^3*6xy^2$; &nbsp; c) $(-2x^2)^2*y^3$.
= a) $7x^2y*2xy^3=14x^3y^4$: hệ số 14, phần biến $x^3y^4$, bậc 7.<br>b) $-\f{1}{3}x^3*6xy^2=-2x^4y^2$: hệ số $-2$, phần biến $x^4y^2$, bậc 6.<br>c) $(-2x^2)^2*y^3=4x^4y^3$: hệ số 4, phần biến $x^4y^3$, bậc 7.
?! Tính:<br>a) $6xy^2+2xy^2-5xy^2$; &nbsp; b) $\f{1}{2}x^3y-\f{3}{2}x^3y+4x^3y$.
= a) $(6+2-5)xy^2=3xy^2$.<br>b) $(\f{1}{2}-\f{3}{2}+4)x^3y=3x^3y$.
?! Xếp các đơn thức sau thành từng nhóm đồng dạng: $3x^2y$; $-xy$; $\f{1}{2}x^2y$; $5xy$; $xy^2$; $-7x^2y$; $4y^2x$.
= Nhóm $x^2y$: $3x^2y$; $\f{1}{2}x^2y$; $-7x^2y$.<br>Nhóm $xy$: $-xy$; $5xy$.<br>Nhóm $xy^2$: $xy^2$; $4y^2x$.
== lt 45
? Thu gọn $(-3x^2y)^2$ được
> $9x^4y^2$ | $-9x^4y^2$ | $9x^4y$ | $6x^4y^2$
= $(-3)^2*(x^2)^2*y^2=9x^4y^2$.
? Thu gọn $(2xy^2)^3$ được
> $8x^3y^6$ | $6x^3y^6$ | $8x^3y^5$ | $2x^3y^6$
= $2^3*x^3*(y^2)^3=8x^3y^6$.
? Tích $-\f{3}{4}x^2y*\f{8}{9}xy^3$ bằng
> $-\f{2}{3}x^3y^4$ | $\f{2}{3}x^3y^4$ | $-\f{2}{3}x^2y^3$ | $-\f{3}{2}x^3y^4$
= $-\f{3}{4}*\f{8}{9}=-\f{2}{3}$; phần biến $x^3y^4$. Kết quả $-\f{2}{3}x^3y^4$.
? Đơn thức $M$ thỏa mãn $M+3x^2y=-2x^2y$ là
> $-5x^2y$ | $x^2y$ | $5x^2y$ | $-x^2y$
= $M=-2x^2y-3x^2y=-5x^2y$.
? Đơn thức $4x^my^3$ đồng dạng với $-x^2y^n$ khi
> $m=2$, $n=3$ | $m=3$, $n=2$ | $m=2$, $n=2$ | $m=3$, $n=3$
= Số mũ của $x$ và của $y$ phải bằng nhau: $m=2$, $n=3$.
? Bậc của $x^2y^3$ với biến $x$ là
> 2 | 3 | 5 | 6
= Số mũ của $x$ là 2.
? Giá trị của $x^2y-3x^2y+5x^2y$ tại $x=-2$, $y=\f{1}{4}$ là
> 3 | $-3$ | 9 | 1
= Thu gọn: $3x^2y$. Thay số: $3*4*\f{1}{4}=3$.
? Hình lập phương cạnh $2a$ có thể tích là
> $8a^3$ | $2a^3$ | $6a^3$ | $4a^2$
= $(2a)^3=8a^3$.
? Một ô tô đi trong $3t$ giờ với vận tốc $2v$ km/h. Quãng đường đi được là
> $6vt$ km | $5vt$ km | $6v+t$ km | $\f{2v}{3t}$ km
= $2v*3t=6vt$ (km).
? Đơn thức $-2x^3y^2$ nhận giá trị dương khi
> $x<0$ và $y!=0$ | $x>0$ và $y!=0$ | $x!=0$ và $y<0$ | $x!=0$ và $y>0$
= $y^2>0$ khi $y!=0$; $-2x^3>0$ khi $x<0$.
?? Cho $A=2x^2y^3$ và $B=-\f{1}{2}x^3y$.
+ $A*B=-x^5y^4$. :: $2*(-\f{1}{2})=-1$; $x^{2+3}y^{3+1}=x^5y^4$.
+ Bậc của $A*B$ bằng tổng bậc của $A$ và bậc của $B$. :: $9=5+4$.
- $A+B$ là một đơn thức. :: $A$ và $B$ không đồng dạng nên tổng không thu gọn thành đơn thức.
- Tại $x=2$, $y=1$ thì $B=4$. :: $-\f{1}{2}*8*1=-4$.
?? Cho đơn thức $C=(m-1)x^2y^4$, $m$ là số cho trước.
+ Khi $m=3$, hệ số của $C$ là 2. :: $3-1=2$.
- Với mọi $m$, $C$ có bậc 6. :: Khi $m=1$, $C=0$ không có bậc.
+ Khi $m!=1$, $C$ đồng dạng với $5x^2y^4$. :: Cùng phần biến, hệ số khác 0.
- Khi $m=0$, $C$ nhận giá trị dương tại $x=y=1$. :: $C=-1$.
?= Biết $x^2y=4$. Tính giá trị của $(x^2y)^2-3x^2y$. :: 4
= $4^2-3*4=4$.
?= Tìm số tự nhiên $n$ để đơn thức $3x^ny^5$ có bậc 9. :: 4
= $n+5=9$ nên $n=4$.
?= Tích của $\f{2}{5}x^2y$ và $10xy^2$ có giá trị bao nhiêu tại $x=1$, $y=2$? :: 32
= Tích $4x^3y^3$. Thay số: $4*1*8=32$.
?= Tìm $a$ để tổng $ax^3y+5x^3y-2x^3y$ bằng 0 với mọi $x$, $y$. :: -3
= $a+5-2=0$ nên $a=-3$.
?! Cho $A=-\f{2}{3}x^2y*\f{9}{4}xy^2$ và $B=(-x)^3*2y^3$.<br>a) Thu gọn $A$, $B$.<br>b) Tính $A+B$ và $A-B$.
= a) $A=-\f{3}{2}x^3y^3$; $B=-2x^3y^3$.<br>b) $A+B=-\f{7}{2}x^3y^3$; $A-B=\f{1}{2}x^3y^3$.
?! Một mảnh vườn hình chữ nhật dài $5x$ (m), rộng $2y$ (m). Giữa vườn đào một ao hình chữ nhật dài $2x$ (m), rộng $y$ (m).<br>a) Viết đơn thức biểu thị diện tích đất còn lại.<br>b) Tính diện tích đó khi $x=6$, $y=5$.
= a) $5x*2y-2x*y=10xy-2xy=8xy$ (m²).<br>b) $8*6*5=240$ (m²).
?! Tìm đơn thức $M$ biết:<br>a) $M-4xy^3=-7xy^3$; &nbsp; b) $5x^2y^2-M=\f{1}{2}x^2y^2$.
= a) $M=-7xy^3+4xy^3=-3xy^3$.<br>b) $M=5x^2y^2-\f{1}{2}x^2y^2=\f{9}{2}x^2y^2$.
== nc 45
? Cho $a+b=7$. Tổng $ax^2y+bx^2y$ tại $x=2$, $y=3$ bằng
> 84 | 42 | 28 | 19
= $(a+b)x^2y=7*4*3=84$.
? Kết quả thu gọn của $x^ny^2*x^{n+1}y^3$ ($n$ là số tự nhiên) là
> $x^{2n+1}y^5$ | $x^{2n}y^5$ | $x^{2n+1}y^6$ | $x^{n+1}y^5$
= $n+(n+1)=2n+1$; $2+3=5$. Kết quả $x^{2n+1}y^5$.
? Tổng $x^2y+2x^2y+3x^2y+...+10x^2y$ bằng
> $55x^2y$ | $10x^2y$ | $45x^2y$ | $100x^2y$
= $1+2+3+...+10=55$ nên tổng là $55x^2y$.
? Đơn thức $-3x^4y^2$ luôn nhận giá trị
> không dương | không âm | dương | âm
= $x^4>=0$, $y^2>=0$ nên $-3x^4y^2<=0$ với mọi $x$, $y$: giá trị không dương.
? Biết $xy=-2$. Giá trị của $x^3y^3$ là
> $-8$ | 8 | $-6$ | $-2$
= $x^3y^3=(xy)^3=(-2)^3=-8$.
? Viết $16x^4y^2$ thành bình phương của một đơn thức:
> $(4x^2y)^2$ | $(8x^2y)^2$ | $(4x^4y)^2$ | $(2x^2y)^2$
= $(4x^2y)^2=16x^4y^2$.
? Khi tăng $x$ gấp 2 lần và $y$ gấp 3 lần thì giá trị đơn thức $x^2y$ (khác 0) gấp
> 12 lần | 6 lần | 36 lần | 5 lần
= $(2x)^2*(3y)=12x^2y$ nên gấp 12 lần.
? Hai đơn thức $\f{1}{2}x^{a}y^{5}$ và $-3x^{4}y^{b+1}$ đồng dạng thì $a*b$ bằng
> 16 | 20 | 24 | 9
= $a=4$; $b+1=5$ nên $b=4$; $a*b=16$.
?? Cho ba đơn thức $A=-2x^2y$, $B=3xy^3$, $C=x^3$.
+ $A*B*C=-6x^6y^4$. :: $-2*3*1=-6$; $x^{2+1+3}=x^6$; $y^{1+3}=y^4$.
- Khi $x<0$, $y<0$ thì cả ba đơn thức cùng âm. :: Khi đó $B=3xy^3>0$.
+ Nếu $x>0$, $y<0$ thì $A$ dương. :: $-2x^2<0$, $y<0$ nên $A>0$.
+ Tích $A*B*C$ luôn không dương. :: $-6x^6y^4<=0$.
?? Cho $S=x^3+2x^3+3x^3+...+nx^3$, $n$ là số tự nhiên khác 0.
+ Với $n=4$ thì $S=10x^3$. :: $1+2+3+4=10$.
+ $S$ luôn là đơn thức bậc 3. :: Hệ số $1+2+...+n>0$.
- Với $n=5$, $x=-1$ thì $S=15$. :: $15*(-1)=-15$.
- Với $n=6$, $x=2$ thì $S=126$. :: $21*8=168$.
?= Cho $x^2y=3$ và $xy^2=-4$. Tính giá trị của $x^3y^3$. :: -12
= $x^3y^3=x^2y*xy^2=3*(-4)=-12$.
?= Tìm hệ số $a$ để đơn thức $ax^2y^3$ nhận giá trị $-48$ tại $x=2$, $y=-1$. :: 12
= $a*4*(-1)=-48$ nên $a=12$.
?= Cho hai số tự nhiên $x$, $y$ thỏa mãn $2^x=8$, $2^y=16$. Tính $2^{x+y}$. :: 128
= $2^{x+y}=2^x*2^y=8*16=128$.
?! Cho $A=3x^2y^3$, $B=-2x^3y$, $C=5xy^4$.<br>a) Tính $A*C$ và $B^2$.<br>b) Với $x$, $y$ khác 0, hãy so sánh dấu của $A*C$ và $B^2$ khi $y<0$, $x>0$.
= a) $A*C=15x^3y^7$; $B^2=4x^6y^2$.<br>b) Khi $x>0$, $y<0$: $x^3>0$, $y^7<0$ nên $A*C<0$; $B^2>0$. Hai biểu thức trái dấu.
?! Chứng minh rằng ba đơn thức $-2xy^2$, $3x^2y$, $xy^3$ không thể cùng nhận giá trị dương.
= Tích ba đơn thức: $-2xy^2*3x^2y*xy^3=-6x^4y^6$.<br>Vì $x^4>=0$ và $y^6>=0$ nên $-6x^4y^6<=0$ với mọi $x$, $y$.<br>Nếu cả ba đơn thức cùng dương thì tích phải dương, mâu thuẫn. Vậy ba đơn thức không thể cùng nhận giá trị dương.
?! Một khối gỗ hình lập phương cạnh $3a$ (cm) bị khoét một lỗ hình hộp chữ nhật xuyên từ mặt trên xuống mặt dưới, đáy lỗ là hình vuông cạnh $a$ (cm).<br>a) Viết đơn thức tính thể tích phần gỗ còn lại.<br>b) Khi $a=2$, tính thể tích đó.
= a) $(3a)^3-a^2*3a=27a^3-3a^3=24a^3$ (cm³).<br>b) $24*2^3=192$ (cm³).
?! Tìm các số tự nhiên $m$, $n$ biết đơn thức $x^{m}y^{2n}$ có bậc 8 và đồng dạng với $5x^{4}y^{n+2}$.
= Đồng dạng nên $m=4$ và $2n=n+2$, suy ra $n=2$.<br>Kiểm tra bậc: $m+2n=4+4=8$, thỏa mãn. Vậy $m=4$, $n=2$.
""")
