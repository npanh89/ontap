# Toan 11 (KNTT, tap 1) - Bai 17. Ham so lien tuc: phieu hoc tap + bai tap
from t11 import *
import hinh
KEY = "toan11-bai17"
H1 = hinh.truc([(lambda x: x + 1, -2, 1), (lambda x: 3 - x, 1, 4)], (-2, 4), (-1, 4), dac=[(1, 1)], rong=[(1, 2)], nhan=[(2.2, 1.9, "y = f(x)")])
H2 = hinh.truc([(lambda x: .5 * x * x - 2, -3, 3)], (-3, 3), (-2, 3), nhan=[(-1.6, 2.5, "y = g(x)")], dac=[(0, -2)])
H3 = hinh.truc([(lambda x: x ** 3 - 3 * x + 1, -2.1, 2.1)], (-3, 3), (-2, 4), dac=[(-1, 3), (1, -1)], nhan=[(.4, 3.2, "y = f(x)")])
PHIEU = [
 chon("dn", "Hoạt động 1. Hàm số liên tục tại một điểm", r"Hàm số $f$ liên tục tại $x_0$ (thuộc tập xác định) nếu $\lim\limits_{x\to x_0}f(x)=f(x_0)$." + H1 + H2, r"""
  a) Với $y=f(x)$: $\lim\limits_{x\to1}f(x)=$ [[2|1|0]], $f(1)=$ [[1|2|0]] nên $f$ [[không liên tục (gián đoạn)|liên tục]] tại $x=1$.
  b) Đồ thị $y=g(x)$ là một đường liền nét nên $g$ [[liên tục|gián đoạn]] tại mọi điểm của khoảng $(-3;3)$.
  c) Muốn xét tính liên tục tại $x_0$, ta so sánh $\lim\limits_{x\to x_0}f(x)$ với [[f(x₀)|x₀|0]].""", phan=I),
 chon("kh", "Hoạt động 2. Hàm số liên tục trên khoảng, trên đoạn", r"Chọn nội dung đúng.", r"""
  Hàm số đa thức => [[liên tục trên ℝ|chỉ liên tục khi x > 0|gián đoạn tại x = 0]]
  Hàm số $y=\sin x$, $y=\cos x$ => [[liên tục trên ℝ|chỉ liên tục trên (0; π)|gián đoạn tại kπ]]
  Hàm số phân thức, $y=\tan x$, $y=\cot x$, $y=\sqrt x$ => [[liên tục trên từng khoảng của tập xác định|liên tục trên ℝ|không liên tục tại điểm nào]]
  a) Hàm số $y=\dfrac{x+1}{x-2}$ liên tục trên [[(−∞; 2) và (2; +∞)|ℝ|(−1; +∞)]].
  b) Tổng, hiệu, tích của hai hàm số liên tục tại $x_0$ là hàm số [[liên tục tại x₀|gián đoạn tại x₀]]. Thương $\dfrac fg$ liên tục tại $x_0$ nếu thêm điều kiện [[g(x₀) ≠ 0|f(x₀) ≠ 0|g(x₀) > 0]]."""),
 chon("no", "Hoạt động 3. Liên tục và sự tồn tại nghiệm", r"Nếu $f$ liên tục trên $[a;b]$ và $f(a)\cdot f(b)<0$ thì phương trình $f(x)=0$ có ít nhất một nghiệm thuộc $(a;b)$.<br>Xét $f(x)=x^3-3x+1$." + H3, r"""
  a) $f(0)=$ [[1|0|−1]], $f(1)=$ [[−1|1|0]] nên phương trình có [[ít nhất một nghiệm|đúng hai nghiệm|không có nghiệm]] thuộc $(0;1)$.
  b) $f(-2)=$ [[−1|1|3]], $f(0)=1$ nên có nghiệm thuộc $(-2;0)$. $f(2)=$ [[3|1|−1]], $f(1)=-1$ nên có nghiệm thuộc $(1;2)$.
  c) Phương trình bậc ba có không quá 3 nghiệm nên phương trình có đúng [[3|2|1]] nghiệm."""),
 viet("b1", "Bài 1. Xét tính liên tục", r"Xét tính liên tục của hàm số tại $x=2$: $f(x)=\dfrac{x^2-4}{x-2}$ khi $x\ne2$ và $f(2)=4$.",
      r"$\lim\limits_{x\to2}f(x)=\lim\limits_{x\to2}(x+2)=4=f(2)$. Vậy hàm số liên tục tại $x=2$.", phan=II),
 viet("b2", "Bài 2. Tìm tham số", r"Tìm $a$ để hàm số $f(x)=\begin{cases}x^2+a&\text{khi }x\ge1\\3x-1&\text{khi }x<1\end{cases}$ liên tục trên $\mathbb R$.",
      r"Trên $(-\infty;1)$ và $(1;+\infty)$ hàm số là đa thức nên liên tục.<br>Tại $x=1$: $\lim\limits_{x\to1^+}f(x)=f(1)=1+a$; $\lim\limits_{x\to1^-}f(x)=2$. Cần $1+a=2\iff a=1$."),
 viet("vd", "Bài 3. Tốc độ trên đường", r"Một người lái xe đi 180 km từ A đến B trong 3 giờ. Lúc xuất phát và lúc dừng lại vận tốc đều bằng 0. Giải thích vì sao có ít nhất một thời điểm xe chạy với vận tốc đúng 60 km/h (coi vận tốc $v(t)$ là hàm số liên tục).",
      r"Vận tốc trung bình là 60 km/h. Nếu lúc nào vận tốc cũng nhỏ hơn 60 km/h thì quãng đường đi được nhỏ hơn 180 km, vô lí. Vậy có thời điểm $t_1$ mà $v(t_1)\ge60$.<br>Nếu $v(t_1)=60$ thì xong. Nếu $v(t_1)>60$ thì vì $v(0)=0<60$ và $v$ liên tục nên có thời điểm thuộc $(0;t_1)$ mà vận tốc bằng 60 km/h.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Hàm số $f$ liên tục tại $x_0$ khi", r"$\lim\limits_{x\to x_0}f(x)=f(x_0)$", [r"$\lim\limits_{x\to x_0}f(x)$ tồn tại", "$f(x_0)$ xác định", r"$\lim\limits_{x\to x_0^+}f(x)=f(x_0)$"], r"Định nghĩa."),
  C(r"Hàm số nào liên tục trên $\mathbb R$?", "$y=x^3-2x+1$", [r"$y=\dfrac1x$", r"$y=\tan x$", r"$y=\sqrt x$"], r"Hàm số đa thức."),
  C(r"Hàm số $y=\dfrac{x+3}{x-1}$ gián đoạn tại", "$x=1$", ["$x=-3$", "$x=0$", "$x=3$"], r"Không xác định tại $x=1$."),
  C(r"Hàm số có đồ thị sau gián đoạn tại điểm nào?" + H1, "$x=1$", ["$x=2$", "$x=0$", "$x=3$"], r"Đồ thị bị đứt tại $x=1$."),
  C(r"Hàm số $y=\dfrac{2x}{x^2-4}$ liên tục trên khoảng nào?", "$(-2;2)$", ["$(0;3)$", "$(-3;0)$", r"$(1;+\infty)$"], r"Khoảng không chứa $\pm2$."),
  C(r"Cho $f(x)=\dfrac{x^2-1}{x-1}$ khi $x\ne1$, $f(1)=m$. Hàm số liên tục tại $x=1$ khi", "$m=2$", ["$m=1$", "$m=0$", "$m=-2$"], r"$\lim\limits_{x\to1}(x+1)=2$."),
  C(r"Hàm số nào liên tục tại $x=0$?", r"$y=\cos x$", [r"$y=\dfrac1x$", r"$y=\cot x$", r"$y=\dfrac{x+1}{x^2}$"], r"$\cos x$ liên tục trên $\mathbb R$."),
  C(r"Cho $f$ liên tục trên $[1;3]$, $f(1)=-2$, $f(3)=5$. Phương trình $f(x)=0$", "có ít nhất một nghiệm thuộc $(1;3)$", ["vô nghiệm trên $(1;3)$", "có đúng hai nghiệm thuộc $(1;3)$", "chỉ có nghiệm $x=2$"], r"$f(1)f(3)<0$."),
  C(r"Phương trình $x^3+x-1=0$ có nghiệm thuộc khoảng", "$(0;1)$", ["$(1;2)$", "$(-1;0)$", "$(2;3)$"], r"$f(0)=-1$, $f(1)=1$."),
  C(r"Nếu $f$, $g$ liên tục tại $x_0$ thì hàm số nào chưa chắc liên tục tại $x_0$?", r"$\dfrac fg$", ["$f+g$", "$f-g$", r"$f\cdot g$"], r"Cần $g(x_0)\ne0$."),
  C(r"Hàm số $y=\sqrt{x-2}$ liên tục trên", r"$[2;+\infty)$", [r"$\mathbb R$", r"$(-\infty;2]$", r"$[0;+\infty)$"], r"Tập xác định."),
 ], tf=[
  F(r"Cho $f(x)=\begin{cases}x+2&\text{khi }x\ge0\\2-x^2&\text{khi }x<0\end{cases}$", (r"$f(0)=2$.", 1, r"$0+2$."), (r"$\lim\limits_{x\to0^-}f(x)=2$.", 1, r"$2-0$."), (r"Hàm số gián đoạn tại $x=0$.", 0, r"Hai giới hạn một bên và $f(0)$ đều bằng 2."), (r"Hàm số liên tục trên $\mathbb R$.", 1, r"Liên tục trên mỗi khoảng và tại 0.")),
  F(r"Xét hàm số $f(x)=x^3-3x+1$." + H3, (r"Hàm số liên tục trên $\mathbb R$.", 1, r"Đa thức."), (r"$f(1)\cdot f(2)<0$.", 1, r"$-1\cdot3$."), (r"Phương trình $f(x)=0$ có đúng 3 nghiệm.", 1, r"Mỗi khoảng $(-2;0)$, $(0;1)$, $(1;2)$ có một nghiệm."), (r"Phương trình $f(x)=0$ có nghiệm lớn hơn 2.", 0, r"Ba nghiệm đều thuộc $(-2;2)$.")),
 ], sa=[
  S(r"Cho $f(x)=\dfrac{x^2+x-6}{x-2}$ khi $x\ne2$, $f(2)=m$. Tìm $m$ để hàm số liên tục tại $x=2$.", 5, r"$\lim\limits_{x\to2}(x+3)$."),
  S(r"Hàm số $y=\dfrac{1}{x^3-4x}$ gián đoạn tại bao nhiêu điểm?", 3, r"$x\in\{-2;0;2\}$."),
  S(r"Tìm $a$ để $f(x)=ax+3$ khi $x\ge2$, $f(x)=x^2+5$ khi $x<2$ liên tục trên $\mathbb R$.", 3, r"$2a+3=9$."),
 ], es=[
  E(r"Xét tính liên tục của $f(x)=\begin{cases}\dfrac{x^2-3x+2}{x-1}&\text{khi }x\ne1\\1&\text{khi }x=1\end{cases}$ tại $x=1$.", r"$\lim\limits_{x\to1}f(x)=\lim\limits_{x\to1}(x-2)=-1\ne f(1)=1$. Hàm số gián đoạn tại $x=1$."),
  E(r"Chứng minh phương trình $x^5-3x-1=0$ có ít nhất một nghiệm thuộc $(1;2)$.", r"$f(x)=x^5-3x-1$ liên tục trên $[1;2]$, $f(1)=-3<0$, $f(2)=25>0$.<br>$f(1)\cdot f(2)<0$ nên phương trình có ít nhất một nghiệm thuộc $(1;2)$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Cho $f(x)=\dfrac{\sqrt{x+1}-1}x$ khi $x\ne0$, $f(0)=m$. Hàm số liên tục tại $x=0$ khi", r"$m=\dfrac12$", ["$m=1$", "$m=0$", "$m=2$"], r"$\dfrac1{\sqrt{x+1}+1}\to\dfrac12$."),
  C(r"Hàm số $y=\dfrac{x-1}{x^2+x+1}$ liên tục trên", r"$\mathbb R$", [r"$\mathbb R\setminus\{1\}$", r"$(1;+\infty)$ nhưng không liên tục trên $\mathbb R$", r"$\mathbb R\setminus\{-1\}$"], r"Mẫu luôn dương."),
  C(r"Hàm số $f(x)=\dfrac{|x|}x$ khi $x\ne0$, $f(0)=1$", "gián đoạn tại $x=0$", [r"liên tục trên $\mathbb R$", "gián đoạn tại $x=1$", "không xác định tại $x=0$"], r"Giới hạn trái $-1$, giới hạn phải $1$."),
  C(r"Phương trình nào chắc chắn có nghiệm trong khoảng $(0;1)$?", "$2x^4+x-1=0$", ["$x^2+1=0$", "$x^3+x+1=0$", "$x^2-5x+6=0$"], r"$f(0)=-1$, $f(1)=2$."),
  C(r"Tìm $m$ để $f(x)=\begin{cases}mx^2&\text{khi }x\le2\\3&\text{khi }x>2\end{cases}$ liên tục trên $\mathbb R$.", r"$m=\dfrac34$", ["$m=3$", r"$m=\dfrac43$", r"$m=\dfrac32$"], r"$4m=3$."),
  C(r"Hàm số $y=\dfrac{\sin x}{\cos x-1}$ gián đoạn tại ($k\in\mathbb Z$)", r"$x=k2\pi$", [r"$x=k\pi$", r"$x=\dfrac\pi2+k\pi$", "$x=1$"], r"$\cos x=1$."),
  C(r"Cho $f$ liên tục trên $[0;4]$ với $f(0)=1$, $f(1)=-2$, $f(3)=4$, $f(4)=-1$. Phương trình $f(x)=0$ có ít nhất bao nhiêu nghiệm trên $(0;4)$?", "$3$", ["$1$", "$2$", "$4$"], r"Đổi dấu 3 lần."),
  C(r"Nếu $f$ liên tục trên $[a;b]$ và $f(a)f(b)>0$ thì phương trình $f(x)=0$ trên $(a;b)$", "có thể có hoặc không có nghiệm", ["chắc chắn vô nghiệm", "chắc chắn có nghiệm", "có đúng một nghiệm"], r"Ví dụ $x^2-1$ trên $[-2;2]$ và $x^2+1$."),
 ], tf=[
  F(r"Cho $f(x)=\begin{cases}\dfrac{x^2-9}{x-3}&\text{khi }x>3\\2x+m&\text{khi }x\le3\end{cases}$", (r"$\lim\limits_{x\to3^+}f(x)=6$.", 1, r"$x+3$."), (r"$f(3)=6+m$.", 1, r"$2\cdot3+m$."), (r"Với $m=0$, hàm số liên tục trên $\mathbb R$.", 1, r"$6+m=6$."), (r"Với $m=1$, hàm số có giới hạn khi $x\to3$.", 0, r"$6\ne7$.")),
  F(r"Cho phương trình $x^4-3x^2+1=0$, $f(x)=x^4-3x^2+1$.", (r"$f(0)=1$ và $f(1)=-1$.", 1, r"Thay số."), (r"Phương trình có nghiệm thuộc $(0;1)$.", 1, r"$f(0)f(1)<0$."), (r"Phương trình có nghiệm thuộc $(1;2)$.", 1, r"$f(2)=5$."), (r"Phương trình có đúng 2 nghiệm.", 0, r"$f$ là hàm số chẵn nên có 4 nghiệm.")),
 ], sa=[
  S(r"Tìm $a+b$ biết $f(x)=\begin{cases}x+a&\text{khi }x<0\\2&\text{khi }x=0\\bx^2+2b+x&\text{khi }x>0\end{cases}$ liên tục tại $x=0$.", 3, r"$a=2$; $2b=2$."),
  S(r"Cho $f(x)=\dfrac{x^3-8}{x-2}$ khi $x\ne2$, $f(2)=3m$. Tìm $m$ để hàm số liên tục tại $x=2$.", 4, r"$x^2+2x+4\to12$."),
  S(r"Phương trình $x^3-6x+2=0$ có bao nhiêu nghiệm thực?", 3, r"$f(-3)=-7$, $f(0)=2$, $f(1)=-3$, $f(3)=11$."),
 ], es=[
  E(r"Tìm $a$, $b$ để $f(x)=\begin{cases}x^2&\text{khi }x\le1\\ax+b&\text{khi }1<x<3\\x+6&\text{khi }x\ge3\end{cases}$ liên tục trên $\mathbb R$.", r"Tại $x=1$: $a+b=1$. Tại $x=3$: $3a+b=9$.<br>Suy ra $a=4$, $b=-3$."),
  E(r"Chứng minh với mọi $m$, phương trình $(m^2+1)x^3-2x-1=0$ luôn có nghiệm thuộc khoảng $(0;2)$.", r"$f(x)=(m^2+1)x^3-2x-1$ liên tục trên $[0;2]$.<br>$f(0)=-1<0$; $f(2)=8(m^2+1)-5=8m^2+3>0$.<br>Vậy phương trình luôn có ít nhất một nghiệm thuộc $(0;2)$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 40, mc=[
  C(r"Giá cước taxi: 10 nghìn đồng cho 1 km đầu (đi không đủ 1 km vẫn tính 10 nghìn đồng), từ km thứ hai trở đi 14 nghìn đồng mỗi km, tính theo quãng đường thực đi. Hàm số giá cước theo quãng đường $x>0$", r"liên tục trên $(0;+\infty)$", ["gián đoạn tại $x=1$", "gián đoạn tại mọi số nguyên dương", "không liên tục tại điểm nào"], r"$T(x)=10$ khi $0<x\le1$, $T(x)=10+14(x-1)$ khi $x>1$; tại $x=1$ hai giá trị bằng nhau."),
  C(r"Phí gửi xe: 5 nghìn đồng cho 2 giờ đầu, sau 2 giờ thì cộng thêm ngay 3 nghìn đồng. Hàm số phí theo thời gian", "gián đoạn tại $t=2$", ["liên tục tại $t=2$", "gián đoạn tại $t=5$", "gián đoạn tại $t=3$"], r"Phí nhảy từ 5 lên 8 nghìn đồng."),
  C(r"Nhiệt độ lúc 6 giờ là 22°C, lúc 13 giờ là 33°C, thay đổi liên tục. Khẳng định nào chắc chắn đúng?", "Có thời điểm nhiệt độ bằng 30°C", ["Nhiệt độ luôn tăng", "Lúc 10 giờ nhiệt độ bằng 30°C", "Nhiệt độ không vượt quá 33°C"], r"Hàm số liên tục nhận mọi giá trị trung gian."),
 ], tf=[
  F(r"Tiền điện theo bậc: $T(x)=2x$ khi $0\le x\le50$; $T(x)=100+2,2(x-50)$ khi $50<x\le100$ ($x$ kWh, $T$ nghìn đồng).", (r"$T(50)=100$.", 1, r"$2\cdot50$."), (r"Hàm số $T$ liên tục tại $x=50$.", 1, r"$\lim\limits_{x\to50^+}T(x)=100$."), (r"Dùng 80 kWh phải trả 166 nghìn đồng.", 1, r"$100+2,2\cdot30$."), (r"Có mức điện năng để số tiền phải trả đúng 220 nghìn đồng.", 0, r"$T(100)=210$ là lớn nhất.")),
 ], sa=[
  S(r"Lực hấp dẫn của Trái Đất lên một vật cách tâm $r$ là $F(r)=\begin{cases}\dfrac{GMr}{R^3}&\text{khi }r<R\\\dfrac{k}{r^2}&\text{khi }r\ge R\end{cases}$. Để hàm số liên tục tại $r=R$ thì $k=c\cdot GM$. Tìm $c$.", 1, r"$\dfrac{GM}{R^2}=\dfrac k{R^2}$."),
  S(r"Một bãi xe thu 8 nghìn đồng cho 1 giờ đầu, sau đó thu theo công thức $a+6(t-1)$ nghìn đồng với $t>1$ giờ. Để hàm số phí liên tục thì $a$ bằng bao nhiêu?", 8, r"$\lim\limits_{t\to1^+}=a=8$."),
 ], es=[
  E(r"Một người leo núi từ 7 giờ sáng thứ Bảy, đến đỉnh lúc 17 giờ. Chủ nhật, người đó xuống núi theo đúng đường cũ từ 7 giờ và về đến chân núi lúc 17 giờ. Chứng minh có một vị trí trên đường mà người đó đi qua vào cùng một giờ trong hai ngày.", r"Gọi $f(t)$, $g(t)$ là khoảng cách theo đường đi tính từ chân núi vào ngày thứ Bảy, Chủ nhật; $L$ là độ dài đường. $h(t)=f(t)-g(t)$ liên tục trên $[7;17]$.<br>$h(7)=0-L<0$, $h(17)=L-0>0$. Vậy tồn tại $t_0\in(7;17)$ mà $h(t_0)=0$, tức là $f(t_0)=g(t_0)$."),
  E(r"Cho $f$ liên tục trên $[0;1]$ và $0\le f(x)\le1$ với mọi $x\in[0;1]$. Chứng minh phương trình $f(x)=x$ có nghiệm thuộc $[0;1]$.", r"$g(x)=f(x)-x$ liên tục trên $[0;1]$, $g(0)=f(0)\ge0$, $g(1)=f(1)-1\le0$.<br>Nếu một trong hai giá trị bằng 0 thì có nghiệm là $0$ hoặc $1$. Nếu không, $g(0)g(1)<0$ nên có nghiệm thuộc $(0;1)$."),
 ]),
]
