# Toan 11 (KNTT, tap 1) - Bai 16. Gioi han cua ham so: phieu hoc tap + bai tap
from t11 import *
import hinh
KEY = "toan11-bai16"
H1 = hinh.truc([(lambda x: x + 1, -2, 1), (lambda x: 3 - x, 1, 4)], (-2, 4), (-1, 4), dac=[(1, 1)], rong=[(1, 2)], nhan=[(2.2, 1.9, "y = f(x)")])
H2 = hinh.truc([(lambda x: x, -2, 1), (lambda x: x + 1, 1, 3)], (-2, 3), (-2, 4), dac=[(1, 2)], rong=[(1, 1)], nhan=[(1.9, 2.1, "y = g(x)")])
H3 = hinh.truc([(lambda x: 1 / (x - 1) + 1, 1.34, 5), (lambda x: 1 / (x - 1) + 1, -3, .75)], (-3, 5), (-3, 4), doan=[(1, -3, 1, 4, 1), (-3, 1, 5, 1, 1)], nhan=[(2, 2.7, "y = h(x)")])
PHIEU = [
 chon("dn", "Hoạt động 1. Giới hạn của hàm số tại một điểm", r"Đồ thị hàm số $y=f(x)$ gồm hai phần đường thẳng, $f(1)=1$." + H1, r"""
  a) Khi $x$ dần tới 1 (và khác 1), các giá trị $f(x)$ dần tới [[2|1|0]].
  b) Vậy $\lim\limits_{x\to1}f(x)=$ [[2|1|không tồn tại]], còn $f(1)=$ [[1|2|0]].
  c) Giới hạn của hàm số tại $x_0$ [[không phụ thuộc|phụ thuộc]] vào giá trị của hàm số tại $x_0$.
  d) $\lim\limits_{x\to2}(x^2+3x)=$ [[10|7|12]]; $\lim\limits_{x\to2}\dfrac{x^2-4}{x-2}=\lim\limits_{x\to2}(x+2)=$ [[4|0|2]].""", phan=I),
 chon("mb", "Hoạt động 2. Giới hạn một bên", r"Đồ thị hàm số $y=g(x)$: $g(x)=x$ khi $x<1$; $g(x)=x+1$ khi $x\ge1$." + H2, r"""
  a) $\lim\limits_{x\to1^-}g(x)=$ [[1|2|0]] (cho $x$ dần tới 1 từ bên trái).
  b) $\lim\limits_{x\to1^+}g(x)=$ [[2|1|0]] (cho $x$ dần tới 1 từ bên phải).
  c) Hai giới hạn một bên [[khác nhau|bằng nhau]] nên $\lim\limits_{x\to1}g(x)$ [[không tồn tại|bằng 2|bằng 1]]."""),
 chon("vc", "Hoạt động 3. Giới hạn tại vô cực và giới hạn vô cực", r"Đồ thị hàm số $y=h(x)=\dfrac1{x-1}+1$." + H3, r"""
  a) $\lim\limits_{x\to+\infty}h(x)=$ [[1|0|+∞]]; $\lim\limits_{x\to-\infty}h(x)=$ [[1|−1|−∞]].
  b) $\lim\limits_{x\to1^+}h(x)=$ [[+∞|−∞|1]]; $\lim\limits_{x\to1^-}h(x)=$ [[−∞|+∞|1]].
  c) $\lim\limits_{x\to+\infty}\dfrac1{x^k}=$ [[0|1|+∞]] với mọi $k$ nguyên dương.
  d) $\lim\limits_{x\to-\infty}x^3=$ [[−∞|+∞|0]]; $\lim\limits_{x\to-\infty}x^4=$ [[+∞|−∞|0]]."""),
 viet("b1", "Bài 1. Tính giới hạn tại một điểm", r"Tính:<br>a) $\lim\limits_{x\to3}\dfrac{x^2-9}{x-3}$; &nbsp; b) $\lim\limits_{x\to0}\dfrac{\sqrt{x+4}-2}{x}$; &nbsp; c) $\lim\limits_{x\to2^+}\dfrac{x+1}{x-2}$.",
      r"a) $\lim\limits_{x\to3}(x+3)=6$.<br>b) Nhân lượng liên hợp: $\lim\limits_{x\to0}\dfrac1{\sqrt{x+4}+2}=\dfrac14$.<br>c) Tử dần tới $3>0$, mẫu dần tới 0 và $x-2>0$ nên giới hạn là $+\infty$.", phan=II),
 viet("b2", "Bài 2. Tính giới hạn tại vô cực", r"Tính:<br>a) $\lim\limits_{x\to+\infty}\dfrac{2x^2-x+1}{x^2+3}$; &nbsp; b) $\lim\limits_{x\to-\infty}\dfrac{\sqrt{4x^2+1}}{x}$; &nbsp; c) $\lim\limits_{x\to-\infty}(x^3-2x)$.",
      r"a) Chia cả tử và mẫu cho $x^2$: giới hạn bằng 2.<br>b) Với $x<0$: $\sqrt{4x^2+1}=-x\sqrt{4+\dfrac1{x^2}}$ nên giới hạn bằng $-2$.<br>c) $x^3\left(1-\dfrac2{x^2}\right)\to-\infty$."),
 viet("vd", "Bài 3. Chi phí trung bình", r"Chi phí sản xuất $x$ sản phẩm là $C(x)=50x+2000$ (nghìn đồng).<br>a) Viết chi phí trung bình $\overline C(x)$ cho một sản phẩm.<br>b) Tính $\lim\limits_{x\to+\infty}\overline C(x)$ và nêu ý nghĩa.",
      r"a) $\overline C(x)=\dfrac{50x+2000}x=50+\dfrac{2000}x$.<br>b) Giới hạn bằng 50. Khi sản xuất rất nhiều, chi phí trung bình dần tới 50 nghìn đồng một sản phẩm.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 45, mc=[
  C(r"$\lim\limits_{x\to2}(x^2-3x+5)$ bằng", "$3$", ["$5$", "$15$", "$-1$"], r"$4-6+5$."),
  C(r"$\lim\limits_{x\to1}\dfrac{2x+1}{x+2}$ bằng", "$1$", ["$2$", r"$\dfrac12$", "$3$"], r"$\dfrac33$."),
  C(r"$\lim\limits_{x\to5}\dfrac{x^2-25}{x-5}$ bằng", "$10$", ["$0$", "$5$", r"$+\infty$"], r"$x+5$."),
  C(r"Dựa vào đồ thị, $\lim\limits_{x\to1}f(x)$ bằng" + H1, "$2$", ["$1$", "$0$", "không tồn tại"], r"Hai phía đều dần tới 2."),
  C(r"Dựa vào đồ thị, $\lim\limits_{x\to1^-}g(x)$ bằng" + H2, "$1$", ["$2$", "$0$", "không tồn tại"], r"Nhánh bên trái."),
  C(r"$\lim\limits_{x\to+\infty}\dfrac{3x-1}{x+2}$ bằng", "$3$", [r"$-\dfrac12$", r"$+\infty$", "$0$"], r"Chia cả tử và mẫu cho $x$."),
  C(r"$\lim\limits_{x\to-\infty}\dfrac{5}{x^2+1}$ bằng", "$0$", ["$5$", r"$-\infty$", r"$+\infty$"], r"Mẫu dần tới $+\infty$."),
  C(r"$\lim\limits_{x\to3^+}\dfrac1{x-3}$ bằng", r"$+\infty$", [r"$-\infty$", "$0$", "$1$"], r"$x-3\to0$, $x-3>0$."),
  C(r"$\lim\limits_{x\to3^-}\dfrac{2x}{x-3}$ bằng", r"$-\infty$", [r"$+\infty$", "$6$", "$2$"], r"Tử dần tới 6, mẫu âm dần tới 0."),
  C(r"$\lim\limits_{x\to-\infty}x^3$ bằng", r"$-\infty$", [r"$+\infty$", "$0$", "$-1$"], r"Số mũ lẻ."),
  C(r"Biết $\lim\limits_{x\to2}f(x)=3$, $\lim\limits_{x\to2}g(x)=-1$. Khi đó $\lim\limits_{x\to2}[f(x)-2g(x)]$ bằng", "$5$", ["$1$", "$4$", "$2$"], r"$3+2$."),
  C(r"$\lim\limits_{x\to x_0}f(x)=L$ khi và chỉ khi", r"$\lim\limits_{x\to x_0^-}f(x)=\lim\limits_{x\to x_0^+}f(x)=L$", ["$f(x_0)=L$", r"$\lim\limits_{x\to x_0^-}f(x)=L$", r"$\lim\limits_{x\to x_0^+}f(x)=L$"], r"Liên hệ với giới hạn một bên."),
 ], tf=[
  F(r"Cho hàm số $f(x)=x^2+1$ khi $x\ge2$, $f(x)=3x-2$ khi $x<2$.", (r"$\lim\limits_{x\to2^+}f(x)=5$.", 1, r"$4+1$."), (r"$\lim\limits_{x\to2^-}f(x)=4$.", 1, r"$6-2$."), (r"$\lim\limits_{x\to2}f(x)=5$.", 0, r"Hai giới hạn một bên khác nhau nên không tồn tại."), (r"$\lim\limits_{x\to0}f(x)=-2$.", 1, r"Gần 0 thì $f(x)=3x-2$.")),
  F(r"Cho hàm số $h(x)=\dfrac1{x-1}+1$ có đồ thị như hình." + H3, (r"$\lim\limits_{x\to+\infty}h(x)=1$.", 1, r"$\dfrac1{x-1}\to0$."), (r"$\lim\limits_{x\to1^+}h(x)=+\infty$.", 1, r"Nhánh phải đi lên."), (r"$\lim\limits_{x\to1}h(x)=+\infty$.", 0, r"Giới hạn trái là $-\infty$."), (r"$\lim\limits_{x\to2}h(x)=2$.", 1, r"$1+1$.")),
 ], sa=[
  S(r"Tính $\lim\limits_{x\to4}\dfrac{x^2-16}{x-4}$.", 8, r"$x+4$."),
  S(r"Tính $\lim\limits_{x\to+\infty}\dfrac{6x^2+x}{4x^2-1}$.", 1.5, r"$\dfrac64$."),
  S(r"Tính $\lim\limits_{x\to1}\dfrac{x^2+3x-4}{x-1}$.", 5, r"$\dfrac{(x-1)(x+4)}{x-1}$."),
 ], es=[
  E(r"Tính: a) $\lim\limits_{x\to-2}\dfrac{x^2+5x+6}{x+2}$; &nbsp; b) $\lim\limits_{x\to1}\dfrac{\sqrt{x+3}-2}{x-1}$; &nbsp; c) $\lim\limits_{x\to+\infty}\dfrac{x+2}{x^2+1}$.", r"a) $\lim\limits_{x\to-2}(x+3)=1$.<br>b) $\lim\limits_{x\to1}\dfrac1{\sqrt{x+3}+2}=\dfrac14$.<br>c) $0$."),
  E(r"Tính: a) $\lim\limits_{x\to1^+}\dfrac{x-2}{x-1}$; &nbsp; b) $\lim\limits_{x\to1^-}\dfrac{x-2}{x-1}$; &nbsp; c) $\lim\limits_{x\to-\infty}(-x^4+3x)$.", r"a) Tử dần tới $-1<0$, mẫu dương dần tới 0: $-\infty$.<br>b) Mẫu âm dần tới 0: $+\infty$.<br>c) $x^4\left(-1+\dfrac3{x^3}\right)\to-\infty$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"$\lim\limits_{x\to1}\dfrac{x^3-1}{x^2-1}$ bằng", r"$\dfrac32$", ["$1$", "$3$", r"$\dfrac12$"], r"$\dfrac{x^2+x+1}{x+1}$."),
  C(r"$\lim\limits_{x\to0}\dfrac{\sqrt{1+2x}-1}{x}$ bằng", "$1$", ["$2$", r"$\dfrac12$", "$0$"], r"$\dfrac2{\sqrt{1+2x}+1}$."),
  C(r"$\lim\limits_{x\to-\infty}\dfrac{\sqrt{9x^2+1}}{x+1}$ bằng", "$-3$", ["$3$", "$9$", "$0$"], r"$|x|=-x$."),
  C(r"$\lim\limits_{x\to+\infty}\left(\sqrt{x^2+6x}-x\right)$ bằng", "$3$", ["$6$", "$0$", r"$+\infty$"], r"$\dfrac{6x}{\sqrt{x^2+6x}+x}$."),
  C(r"$\lim\limits_{x\to-\infty}\dfrac{2x^3+1}{x^2-x}$ bằng", r"$-\infty$", [r"$+\infty$", "$2$", "$0$"], r"Bậc tử lớn hơn bậc mẫu 1, $x\to-\infty$."),
  C(r"$\lim\limits_{x\to2}\dfrac{x+1}{(x-2)^2}$ bằng", r"$+\infty$", [r"$-\infty$", "$3$", "không tồn tại"], r"Mẫu dương ở cả hai phía."),
  C(r"Tìm $a$ để hàm số $f(x)=ax+1$ khi $x\ge1$, $f(x)=x^2+3$ khi $x<1$ có giới hạn khi $x\to1$.", "$a=3$", ["$a=4$", "$a=1$", "$a=2$"], r"$a+1=4$."),
  C(r"$\lim\limits_{x\to3^-}\dfrac{|x-3|}{x-3}$ bằng", "$-1$", ["$1$", "$0$", r"$-\infty$"], r"$x<3$ nên $|x-3|=-(x-3)$."),
 ], tf=[
  F(r"Cho $f(x)=\dfrac{x^2-5x+6}{x-2}$.", (r"$f(x)$ không xác định tại $x=2$.", 1, r"Mẫu bằng 0."), (r"$\lim\limits_{x\to2}f(x)=-1$.", 1, r"$x-3$."), (r"$\lim\limits_{x\to+\infty}f(x)=1$.", 0, r"Bằng $+\infty$."), (r"$\lim\limits_{x\to+\infty}\dfrac{f(x)}x=1$.", 1, r"$\dfrac{x-3}x$.")),
  F(r"Cho $f(x)=\dfrac{\sqrt{4x^2+x}}{x-1}$.", (r"$\lim\limits_{x\to+\infty}f(x)=2$.", 1, r"$\sqrt{4x^2+x}=x\sqrt{4+\frac1x}$."), (r"$\lim\limits_{x\to-\infty}f(x)=2$.", 0, r"Bằng $-2$."), (r"$\lim\limits_{x\to1^+}f(x)=+\infty$.", 1, r"Tử dần tới $\sqrt5$, mẫu dương dần tới 0."), (r"$\lim\limits_{x\to1^-}f(x)=-\infty$.", 1, r"Mẫu âm.")),
 ], sa=[
  S(r"Biết $\lim\limits_{x\to2}\dfrac{x^2+ax+b}{x-2}=7$. Tính $a-b$.", 13, r"$x^2+ax+b=(x-2)(x+5)$: $a=3$, $b=-10$."),
  S(r"Tính $\lim\limits_{x\to+\infty}\left(\sqrt{4x^2+5x}-2x\right)$.", 1.25, r"$\dfrac5{2+2}$."),
  S(r"Tính $\lim\limits_{x\to9}\dfrac{x-9}{\sqrt x-3}$.", 6, r"$\sqrt x+3$."),
 ], es=[
  E(r"Tính: a) $\lim\limits_{x\to2}\dfrac{\sqrt{x+2}-2}{x^2-4}$; &nbsp; b) $\lim\limits_{x\to-\infty}\left(\sqrt{x^2+2x}+x\right)$; &nbsp; c) $\lim\limits_{x\to1}\left(\dfrac1{x-1}-\dfrac2{x^2-1}\right)$.", r"a) $\lim\limits_{x\to2}\dfrac1{(x+2)(\sqrt{x+2}+2)}=\dfrac1{16}$.<br>b) $\lim\limits_{x\to-\infty}\dfrac{2x}{\sqrt{x^2+2x}-x}=\dfrac2{-1-1}=-1$.<br>c) $\dfrac{x+1-2}{x^2-1}=\dfrac1{x+1}\to\dfrac12$."),
  E(r"Cho $f(x)=\dfrac{x^2-4}{|x-2|}$. Tính các giới hạn một bên tại $x=2$. Hàm số có giới hạn khi $x\to2$ không?", r"$x\to2^+$: $f(x)=x+2\to4$. $x\to2^-$: $f(x)=-(x+2)\to-4$.<br>Hai giới hạn khác nhau nên hàm số không có giới hạn khi $x\to2$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 40, mc=[
  C(r"Theo thuyết tương đối, khối lượng của vật có khối lượng nghỉ $m_0$ chuyển động với vận tốc $v$ là $m=\dfrac{m_0}{\sqrt{1-\frac{v^2}{c^2}}}$. Khi $v\to c^-$ thì $m$ dần tới", r"$+\infty$", ["$0$", "$m_0$", "$c$"], r"Mẫu dương dần tới 0."),
  C(r"Nồng độ thuốc trong máu sau $t$ giờ là $C(t)=\dfrac{5t}{t^2+1}$ (mg/L). Khi $t\to+\infty$, nồng độ dần tới", "$0$", ["$5$", "$2,5$", r"$+\infty$"], r"Bậc tử nhỏ hơn bậc mẫu."),
  C(r"Biết $\lim\limits_{x\to+\infty}\left(\sqrt{x^2+ax}-x\right)=4$. Giá trị của $a$ là", "$8$", ["$4$", "$2$", "$16$"], r"Giới hạn bằng $\dfrac a2$."),
 ], tf=[
  F(r"Một bể chứa 1000 lít nước tinh khiết. Người ta bơm nước muối nồng độ 30 g/lít vào bể với tốc độ 20 lít/phút.", (r"Sau $t$ phút, lượng muối trong bể là $600t$ gam.", 1, r"$20\cdot30\cdot t$."), (r"Sau $t$ phút, thể tích nước là $1000+20t$ lít.", 1, r"Cộng thêm $20t$."), (r"Nồng độ muối là $C(t)=\dfrac{30t}{50+t}$ (g/lít).", 1, r"$\dfrac{600t}{1000+20t}$."), (r"Khi $t\to+\infty$, nồng độ dần tới 50 g/lít.", 0, r"Dần tới 30 g/lít.")),
 ], sa=[
  S(r"Số lượng cá thể sau $t$ năm của một loài là $N(t)=\dfrac{1200t+300}{2t+3}$. Khi $t\to+\infty$ số cá thể dần tới bao nhiêu?", 600, r"$\dfrac{1200}2$."),
  S(r"Chi phí sản xuất $x$ sản phẩm là $C(x)=2x^2+35x+900$ (nghìn đồng). Tính $\lim\limits_{x\to+\infty}\left(\dfrac{C(x)}x-2x\right)$.", 35, r"$35+\dfrac{900}x\to35$."),
 ], es=[
  E(r"Một thấu kính hội tụ có tiêu cự $f=10$ cm. Vật cách thấu kính $d$ cm thì ảnh cách thấu kính $d'=\dfrac{10d}{d-10}$ (cm).<br>a) Tính $\lim\limits_{d\to10^+}d'$ và $\lim\limits_{d\to+\infty}d'$.<br>b) Nêu ý nghĩa.", r"a) $\lim\limits_{d\to10^+}d'=+\infty$; $\lim\limits_{d\to+\infty}d'=10$.<br>b) Vật tiến sát tiêu điểm thì ảnh ra xa vô cùng; vật ở rất xa thì ảnh ở gần tiêu điểm của thấu kính."),
  E(r"Tìm $a$, $b$ để $\lim\limits_{x\to1}\dfrac{x^2+ax+b}{x^2-1}=2$.", r"Tử phải bằng 0 tại $x=1$: $b=-1-a$. Tử $=(x-1)(x+1+a)$.<br>Giới hạn $=\dfrac{2+a}2=2\iff a=2$, $b=-3$."),
 ]),
]
