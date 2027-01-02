# Toan 11 (KNTT, tap 2) - Bai 31. Dinh nghia va y nghia cua dao ham: phieu hoc tap + bai tap
from t11 import *
import hinh
KEY = "toan11-bai31"
TT = hinh.truc([(lambda x: x * x, -2, 2.1), (lambda x: 2 * x - 1, -.5, 2.6)], (-2, 3), (-2, 4), dac=[(1, 1)], nhan=[(1.15, .75, "M"), (2.05, 2.55, "Δ")])
PHIEU = [
 chon("vt", "Hoạt động 1. Vận tốc tức thời", r"Một vật rơi tự do, quãng đường rơi sau $t$ giây là $s(t)=5t^2$ (mét). Ta tìm vận tốc của vật tại thời điểm $t=2$.", r"""
  a) $s(2)=$ [[20|10|40]] m; $s(3)=$ [[45|15|30]] m. Vận tốc trung bình từ $t=2$ đến $t=3$ là [[25|45|22,5]] m/s.
  b) Vận tốc trung bình từ 2 đến $t$ là $\dfrac{5t^2-20}{t-2}=$ [[5(t + 2)|5(t − 2)|5t]] (với $t\ne2$).
  c) Khi $t\to2$, vận tốc trung bình tiến tới [[20|10|25]] m/s. Đó là vận tốc tức thời tại $t=2$.""", phan=I),
 chon("dn", "Hoạt động 2. Định nghĩa đạo hàm", r"Đạo hàm của hàm số $y=f(x)$ tại $x_0$ là giới hạn hữu hạn (nếu có) $f'(x_0)=\lim\limits_{x\to x_0}\dfrac{f(x)-f(x_0)}{x-x_0}$. Tính đạo hàm của $f(x)=x^2+1$ tại $x_0=3$.", r"""
  Bước 1. $f(x)-f(3)=x^2+1-10=$ [[x² − 9|x² + 9|x² − 10]].
  Bước 2. $\dfrac{f(x)-f(3)}{x-3}=\dfrac{(x-3)(x+3)}{x-3}=$ [[x + 3|x − 3|x² + 3]].
  Bước 3. $f'(3)=\lim\limits_{x\to3}(x+3)=$ [[6|3|0]].
  Tương tự với $x_0$ bất kì: $(x^2)'=$ [[2x|x|x²]], $(c)'=$ [[0|1|c]] ($c$ là hằng số), $(x)'=$ [[1|0|x]]."""),
 chon("hh", "Hoạt động 3. Ý nghĩa hình học", r"Đạo hàm $f'(x_0)$ là hệ số góc của tiếp tuyến với đồ thị tại điểm $M(x_0;f(x_0))$. Quan sát parabol $y=x^2$ và tiếp tuyến $\Delta$ tại điểm $M$ có hoành độ 1." + TT, r"""
  a) Tọa độ tiếp điểm là [[M(1; 1)|M(1; 2)|M(2; 1)]]. Hệ số góc của tiếp tuyến là $y'(1)=$ [[2|1|0]].
  b) Phương trình tiếp tuyến: $y-y_0=f'(x_0)(x-x_0)$, tức là [[y = 2x − 1|y = 2x + 1|y = x]].
  c) Tại đỉnh $O$ của parabol, hệ số góc của tiếp tuyến bằng [[0|1|2]], tiếp tuyến là [[trục hoành|trục tung|đường thẳng y = x]]."""),
 viet("b1", "Bài 1. Tính đạo hàm bằng định nghĩa", r"Dùng định nghĩa, tính đạo hàm của:<br>a) $f(x)=2x^2-x$ tại $x_0=1$; &nbsp; b) $g(x)=\dfrac1x$ tại $x_0=2$.",
      r"a) $\dfrac{f(x)-f(1)}{x-1}=\dfrac{2x^2-x-1}{x-1}=2x+1\to3$. Vậy $f'(1)=3$.<br>b) $\dfrac{g(x)-g(2)}{x-2}=\dfrac{\frac1x-\frac12}{x-2}=\dfrac{2-x}{2x(x-2)}=-\dfrac1{2x}\to-\dfrac14$. Vậy $g'(2)=-\dfrac14$.", phan=II),
 viet("b2", "Bài 2. Viết phương trình tiếp tuyến", r"Cho parabol $y=x^2-3x$, biết $y'=2x-3$.<br>a) Viết phương trình tiếp tuyến tại điểm có hoành độ $x_0=1$.<br>b) Tìm điểm trên parabol mà tại đó tiếp tuyến song song với đường thẳng $y=5x+1$.",
      r"a) $y(1)=-2$, $y'(1)=-1$. Tiếp tuyến: $y=-(x-1)-2=-x-1$.<br>b) $2x-3=5\iff x=4$, $y=4$. Điểm $(4;4)$; tiếp tuyến $y=5x-16$ song song với đường thẳng đã cho."),
 viet("vd", "Bài 3. Ô tô tăng tốc", r"Một ô tô chạy thẳng, quãng đường sau $t$ giây là $s(t)=t^2+4t$ (mét).<br>a) Tính vận tốc trung bình trong 5 giây đầu.<br>b) Dùng định nghĩa, tính vận tốc tức thời tại $t=5$, đổi ra km/h.",
      r"a) $\dfrac{s(5)-s(0)}5=\dfrac{45}5=9$ (m/s).<br>b) $\dfrac{t^2+4t-45}{t-5}=t+9\to14$ (m/s), tức là $14\cdot3,6=50,4$ km/h.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Đạo hàm của hàm số $y=f(x)$ tại $x_0$ được định nghĩa là (nếu giới hạn tồn tại hữu hạn)", r"$\lim\limits_{x\to x_0}\dfrac{f(x)-f(x_0)}{x-x_0}$", [r"$\lim\limits_{x\to x_0}\dfrac{f(x)+f(x_0)}{x-x_0}$", r"$\lim\limits_{x\to0}\dfrac{f(x)-f(x_0)}{x-x_0}$", r"$\lim\limits_{x\to x_0}\dfrac{x-x_0}{f(x)-f(x_0)}$"], r"Định nghĩa đạo hàm."),
  C(r"Hệ số góc của tiếp tuyến với đồ thị hàm số $y=f(x)$ tại điểm có hoành độ $x_0$ là", "$f'(x_0)$", ["$f(x_0)$", "$x_0$", "$-f'(x_0)$"], r"Ý nghĩa hình học của đạo hàm."),
  C(r"Một vật chuyển động thẳng có phương trình $s=s(t)$. Vận tốc tức thời tại $t_0$ là", "$s'(t_0)$", ["$s(t_0)$", r"$\dfrac{s(t_0)}{t_0}$", "$t_0$"], r"Ý nghĩa cơ học của đạo hàm."),
  C(r"Đạo hàm của hàm số $y=7$ là", "$0$", ["$7$", "$1$", "$7x$"], r"Đạo hàm của hằng số bằng 0."),
  C(r"Đạo hàm của hàm số $y=x^2$ tại $x=5$ là", "$10$", ["$25$", "$5$", "$2$"], r"$y'=2x$."),
  C(r"Giá trị của $\lim\limits_{x\to2}\dfrac{x^2-4}{x-2}$ chính là đạo hàm của hàm số nào tại $x=2$?", "$y=x^2$", ["$y=x^2-4x$", "$y=x-2$", "$y=2x$"], r"$\dfrac{f(x)-f(2)}{x-2}$ với $f(x)=x^2$."),
  C(r"Biết $f'(1)=3$, $f(1)=2$. Phương trình tiếp tuyến của đồ thị tại điểm có hoành độ 1 là", "$y=3x-1$", ["$y=3x+2$", "$y=2x+1$", "$y=3x-3$"], r"$y=3(x-1)+2$."),
  C(r"Biết $f'(-2)=0$, $f(-2)=5$. Tiếp tuyến tại điểm có hoành độ $-2$ là", "$y=5$", ["$y=0$", "$x=-2$", "$y=5x$"], r"$y=0\cdot(x+2)+5$."),
  C(r"Hệ số góc của tiếp tuyến với parabol $y=x^2$ tại điểm $(-3;9)$ là", "$-6$", ["$9$", "$6$", "$-3$"], r"$2\cdot(-3)=-6$."),
  C(r"Với $f(x)=3x-1$, tỉ số $\dfrac{f(x)-f(2)}{x-2}$ (với $x\ne2$) bằng", "$3$", ["$5$", "$3x$", "$1$"], r"$\dfrac{3x-6}{x-2}=3$."),
  C(r"Vật chuyển động theo $s(t)=t^2$ (mét, giây). Vận tốc trung bình từ $t=1$ đến $t=3$ là", "$4$ m/s", ["$2$ m/s", "$6$ m/s", "$9$ m/s"], r"$\dfrac{9-1}2$."),
  C(r"Nếu $\lim\limits_{x\to4}\dfrac{f(x)-f(4)}{x-4}=7$ thì", "$f'(4)=7$", ["$f(4)=7$", "$f'(7)=4$", "$f(7)=4$"], r"Theo định nghĩa đạo hàm."),
 ], tf=[
  F(r"Cho hàm số $f(x)=x^2+2x$.", (r"$f(1)=3$.", 1, r"$1+2$."), (r"$\dfrac{f(x)-f(1)}{x-1}=x+3$ với $x\ne1$.", 1, r"$\dfrac{x^2+2x-3}{x-1}$."), (r"$f'(1)=3$.", 0, r"$\lim\limits_{x\to1}(x+3)=4$."), (r"Tiếp tuyến tại điểm có hoành độ 1 là $y=4x-1$.", 1, r"$y=4(x-1)+3$.")),
  F(r"Một viên bi lăn trên máng nghiêng, quãng đường $s(t)=2t^2$ (mét, giây).", (r"Sau 3 giây viên bi lăn được 18 m.", 1, r"$2\cdot9$."), (r"Vận tốc trung bình trong 3 giây đầu là 6 m/s.", 1, r"$18:3$."), (r"Vận tốc tức thời tại $t=3$ là 6 m/s.", 0, r"$\lim\limits_{t\to3}\dfrac{2t^2-18}{t-3}=\lim2(t+3)=12$ m/s."), (r"Vận tốc tức thời tăng dần theo thời gian.", 1, r"$v(t)=4t$.")),
 ], sa=[
  S(r"Dùng định nghĩa, tính $f'(2)$ với $f(x)=x^2-x$.", 3, r"$\dfrac{x^2-x-2}{x-2}=x+1\to3$."),
  S(r"Vật chuyển động theo $s(t)=3t^2$ (mét, giây). Tính vận tốc tức thời tại $t=2$ theo m/s.", 12, r"$\dfrac{3t^2-12}{t-2}=3(t+2)\to12$.", "m/s"),
  S(r"Tìm hoành độ của điểm trên parabol $y=x^2$ mà tiếp tuyến tại đó có hệ số góc bằng 7.", 3.5, r"$2x=7$."),
 ], es=[
  E(r"Dùng định nghĩa, tính đạo hàm của các hàm số tại điểm đã cho:<br>a) $y=x^2+3x-1$ tại $x_0=1$; &nbsp; b) $y=\sqrt x$ tại $x_0=4$.", r"a) $\dfrac{x^2+3x-4}{x-1}=x+4\to5$. Vậy $y'(1)=5$.<br>b) $\dfrac{\sqrt x-2}{x-4}=\dfrac1{\sqrt x+2}\to\dfrac14$. Vậy $y'(4)=\dfrac14$."),
  E(r"Viết phương trình tiếp tuyến của parabol $y=x^2$ tại các điểm: a) $(2;4)$; b) có tung độ bằng 1.", r"$y'=2x$.<br>a) $y=4(x-2)+4=4x-4$.<br>b) $x=1$: $y=2x-1$. $x=-1$: $y=-2(x+1)+1=-2x-1$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Đạo hàm của hàm số $y=x^3$ tại $x=1$ tính theo định nghĩa là", "$3$", ["$1$", "$2$", "$6$"], r"$\dfrac{x^3-1}{x-1}=x^2+x+1\to3$."),
  C(r"Đạo hàm của hàm số $y=\dfrac1x$ tại $x=1$ là", "$-1$", ["$1$", "$0$", "$-2$"], r"$\dfrac{\frac1x-1}{x-1}=-\dfrac1x\to-1$."),
  C(r"Đạo hàm của hàm số $y=\sqrt{x+1}$ tại $x=3$ là", r"$\dfrac14$", [r"$\dfrac12$", "$2$", r"$\dfrac1{\sqrt3}$"], r"$\dfrac{\sqrt{x+1}-2}{x-3}=\dfrac1{\sqrt{x+1}+2}\to\dfrac14$."),
  C(r"Cho $f'(a)=m$. Giới hạn $\lim\limits_{h\to0}\dfrac{f(a+h)-f(a)}h$ bằng", "$m$", ["$0$", "$a$", "$m+a$"], r"Đặt $x=a+h$, đó chính là định nghĩa $f'(a)$."),
  C(r"Cho $f'(a)=m$. Giới hạn $\lim\limits_{h\to0}\dfrac{f(a+2h)-f(a)}h$ bằng", "$2m$", ["$m$", r"$\dfrac m2$", "$m+2$"], r"$=2\lim\dfrac{f(a+2h)-f(a)}{2h}=2m$."),
  C(r"Tiếp tuyến của đồ thị $y=\dfrac1x$ tại điểm có hoành độ 1 là", "$y=-x+2$", ["$y=x$", "$y=-x$", "$y=-x+1$"], r"$y'(1)=-1$, $y=-(x-1)+1$."),
  C(r"Hàm số nào sau đây liên tục nhưng không có đạo hàm tại $x=0$?", "$y=|x|$", ["$y=x^2$", r"$y=\dfrac1x$", "$y=x$"], r"$\dfrac{|x|}x$ có giới hạn phải là 1, giới hạn trái là $-1$."),
  C(r"Đường thẳng $y=6x+m$ là tiếp tuyến của parabol $y=x^2$. Giá trị của $m$ là", "$-9$", ["$9$", "$-3$", "$0$"], r"$2x=6\iff x=3$, tiếp điểm $(3;9)$, $m=9-18$."),
 ], tf=[
  F(r"Cho parabol $y=x^2-4x+3$, biết $y'=2x-4$.", (r"Tiếp tuyến tại điểm $(0;3)$ có hệ số góc $-4$.", 1, r"$y'(0)=-4$."), (r"Tiếp tuyến tại đỉnh parabol song song với trục hoành.", 1, r"Tại $x=2$, $y'=0$, tiếp tuyến $y=-1$."), (r"Tại điểm $(3;0)$ tiếp tuyến là $y=2x-3$.", 0, r"$y'(3)=2$, tiếp tuyến $y=2x-6$."), (r"Có đúng một điểm mà tiếp tuyến vuông góc với đường thẳng $y=-\dfrac12x$.", 1, r"Hệ số góc 2: $2x-4=2\iff x=3$.")),
  F(r"Số dân của một thị trấn sau $t$ năm là $P(t)$ (nghìn người), biết $P'(5)=0,8$ và $P(5)=30$.", (r"$P'(5)$ là tốc độ thay đổi dân số tại $t=5$.", 1, r"Ý nghĩa của đạo hàm."), (r"Tại thời điểm $t=5$, dân số đang giảm.", 0, r"$P'(5)>0$ nên dân số đang tăng."), (r"Đơn vị của $P'(t)$ là nghìn người/năm.", 1, r"Đơn vị của $P$ chia cho đơn vị của $t$."), (r"Dân số sau 6 năm vào khoảng 30,8 nghìn người.", 1, r"Ước lượng: $30+0,8\cdot1$.")),
 ], sa=[
  S(r"Cho hàm số $f(x)$ có $f'(2)=5$. Tính $\lim\limits_{x\to2}\dfrac{f(x)-f(2)}{x^2-4}$.", 1.25, r"$=f'(2)\cdot\lim\limits_{x\to2}\dfrac1{x+2}=\dfrac54$."),
  S(r"Tiếp tuyến của parabol $y=x^2$ tại điểm có hoành độ 2 cắt trục tung tại điểm có tung độ bằng bao nhiêu?", -4, r"Tiếp tuyến $y=4x-4$."),
  S(r"Một vật rơi theo $s(t)=4,9t^2$ (mét). Vận tốc tức thời tại thời điểm vật rơi được 44,1 m là bao nhiêu m/s?", 29.4, r"$4,9t^2=44,1\iff t=3$; $v=9,8t=29,4$.", "m/s"),
 ], es=[
  E(r"Dùng định nghĩa, tìm đạo hàm của hàm số $y=x^3$ tại $x_0$ bất kì. Viết phương trình tiếp tuyến của đồ thị tại điểm có hoành độ $-1$.", r"$\dfrac{x^3-x_0^3}{x-x_0}=x^2+xx_0+x_0^2\to3x_0^2$.<br>$y(-1)=-1$, $y'(-1)=3$. Tiếp tuyến: $y=3(x+1)-1=3x+2$."),
  E(r"Cho hàm số $f(x)=x^2-4x+1$.<br>a) Dùng định nghĩa, tính $f'(x_0)$ với $x_0$ bất kì.<br>b) Tìm $x_0$ để $f'(x_0)=2$ và viết phương trình tiếp tuyến của đồ thị tại điểm có hoành độ đó.", r"a) $\dfrac{f(x)-f(x_0)}{x-x_0}=\dfrac{(x-x_0)(x+x_0-4)}{x-x_0}=x+x_0-4\to2x_0-4$. Vậy $f'(x_0)=2x_0-4$.<br>b) $2x_0-4=2\iff x_0=3$, $f(3)=-2$. Tiếp tuyến: $y=2(x-3)-2=2x-8$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
  C(r"Hai tiếp tuyến của parabol $y=x^2$ tại các điểm có hoành độ $-1$ và $1$ cắt nhau tại điểm", "$(0;-1)$", ["$(0;0)$", "$(0;1)$", "$(0;-2)$"], r"Hai tiếp tuyến: $y=-2x-1$ và $y=2x-1$."),
  C(r"Điện lượng truyền trong dây dẫn là $Q(t)=2t^2+t$ (culông, giây). Cường độ dòng điện tức thời tại $t=3$, biết $I(t)=Q'(t)$, là", "$13$ A", ["$21$ A", "$7$ A", "$12$ A"], r"$\dfrac{2t^2+t-21}{t-3}=2t+7\to13$."),
  C(r"Một chiếc cầu trượt có mặt cắt là một phần parabol $y=\dfrac14x^2$. Độ dốc (hệ số góc tiếp tuyến) tại điểm có hoành độ 2 là", "$1$", [r"$\dfrac12$", "$2$", r"$\dfrac14$"], r"$\dfrac{\frac14x^2-1}{x-2}=\dfrac{x+2}4\to1$ khi $x\to2$."),
 ], tf=[
  F(r"Một quả bóng được ném thẳng đứng lên, độ cao sau $t$ giây là $h(t)=20t-5t^2$ (mét).", (r"Vận tốc ban đầu là 20 m/s.", 1, r"$\dfrac{h(t)-h(0)}t=20-5t\to20$."), (r"Vận tốc tại $t=1$ là 10 m/s.", 1, r"$\dfrac{20t-5t^2-15}{t-1}=15-5t\to10$."), (r"Bóng đạt độ cao lớn nhất tại $t=2$, khi đó vận tốc bằng 0.", 1, r"$\dfrac{h(t)-h(2)}{t-2}=-5(t-2)\to0$."), (r"Độ cao lớn nhất là 40 m.", 0, r"$h(2)=40-20=20$ m.")),
 ], sa=[
  S(r"Chi phí sản xuất $x$ sản phẩm là $C(x)=0,01x^2+5x+200$ (nghìn đồng). Tốc độ tăng chi phí tại $x=100$, tức là $C'(100)$, bằng bao nhiêu nghìn đồng/sản phẩm?", 7, r"$\dfrac{C(x)-C(100)}{x-100}=0,01(x+100)+5\to7$ khi $x\to100$.", "nghìn đồng"),
  S(r"Tiếp tuyến của đồ thị $y=\dfrac1x$ tại điểm có hoành độ dương bất kì tạo với hai trục tọa độ một tam giác có diện tích bằng bao nhiêu?", 2, r"Tiếp tuyến tại $a$: cắt hai trục tại $(2a;0)$, $\left(0;\dfrac2a\right)$, diện tích $\dfrac12\cdot2a\cdot\dfrac2a=2$."),
 ], es=[
  E(r"Một người lái xe đạp phanh. Từ lúc phanh, quãng đường đi được là $s(t)=12t-2t^2$ (mét, giây) đến khi dừng.<br>a) Tính vận tốc tại thời điểm $t$.<br>b) Sau bao lâu xe dừng và quãng đường phanh là bao nhiêu?", r"a) $\dfrac{s(t)-s(t_0)}{t-t_0}=12-2(t+t_0)\to12-4t_0$. Vậy $v(t)=12-4t$ (m/s).<br>b) $v=0\iff t=3$ (giây). $s(3)=36-18=18$ (m)."),
  E(r"Cho parabol $y=x^2$ và điểm $M(x_0;x_0^2)$ với $x_0\ne0$. Chứng minh tiếp tuyến tại $M$ cắt trục hoành tại điểm có hoành độ $\dfrac{x_0}2$. Từ đó nêu cách dựng tiếp tuyến bằng thước và compa.", r"Tiếp tuyến: $y=2x_0x-x_0^2$. Cho $y=0$ được $x=\dfrac{x_0}2$.<br>Cách dựng: gọi $H$ là hình chiếu của $M$ trên $Ox$, dựng trung điểm $I$ của $OH$, đường thẳng $MI$ là tiếp tuyến."),
  E(r"Xét hàm số $f(x)=x|x|$. Hàm số có đạo hàm tại $x=0$ không?", r"$\dfrac{f(x)-f(0)}{x-0}=|x|\to0$ khi $x\to0$. Vậy hàm số có đạo hàm tại 0 và $f'(0)=0$."),
 ]),
]
