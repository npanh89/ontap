# Toan 12 (KNTT, tap 1) - Bai 3. Duong tiem can cua do thi ham so
from soan12 import *
from ve12 import bbt, dothi
KEY = "toan12-bai3"
H1 = dothi([(lambda x: (2*x - 1)/(x - 1), -2.6, .97), (lambda x: (2*x - 1)/(x - 1), 1.03, 4.2)], (-2.6, 4.2), (-1.6, 5.2), s=30, nhanx=[(1, "1")], nhany=[(2, "2")], dut=[((1, -1.6), (1, 5.2)), ((-2.6, 2), (4.2, 2))])
H2 = dothi([(lambda x: x + 1/(x - 1), -2.6, .97), (lambda x: x + 1/(x - 1), 1.03, 4.4)], (-2.6, 4.4), (-3.2, 5), s=28, nhanx=[(1, "1")], dut=[((1, -3.2), (1, 5)), ((-2.6, -2.6), (4.4, 4.4))], chu=[(3.9, 3, "y = x")])
B1 = bbt(["−∞", "−1", "2", "+∞"], ["+", "||", "+", "0", "−"], ["3:b", ("+∞:t", "−∞:b"), "4:t", "1:b"])
PHIEU = [
 chon("ng", "Hoạt động 1. Tiệm cận đứng, tiệm cận ngang", r"Quan sát đồ thị hàm số $y=f(x)=\dfrac{2x-1}{x-1}$." + H1,
  r"""a) Khi $x\to+\infty$ và $x\to-\infty$, $f(x)$ dần tới [[2|1|+∞]] nên đồ thị có tiệm cận ngang [[y = 2|x = 2|y = 1]]
b) Khi $x\to1^+$, $f(x)$ dần tới [[+∞|−∞|2]]; khi $x\to1^-$, $f(x)$ dần tới [[−∞|+∞|2]]
c) Vì vậy đồ thị có tiệm cận đứng [[x = 1|y = 1|x = 2]]""",
  r"Ghi nhớ: $\lim\limits_{x\to\pm\infty}f(x)=y_0$ cho tiệm cận <b>ngang</b> $y=y_0$; một giới hạn một bên tại $x_0$ bằng $\pm\infty$ cho tiệm cận <b>đứng</b> $x=x_0$.", P1),
 chon("xi", "Hoạt động 2. Tiệm cận xiên", r"Cho hàm số $y=f(x)=\dfrac{x^2-x+1}{x-1}$." + H2,
  r"""a) Chia tử cho mẫu: $f(x)=x+\dfrac{1}{x-1}$. Khi $x\to\pm\infty$, hiệu $f(x)-x$ dần tới [[0|1|+∞]]
b) Đồ thị có tiệm cận xiên là [[y = x|y = x − 1|y = x + 1]] và tiệm cận đứng là [[x = 1|x = −1|x = 0]]
c) Đồ thị hàm số này [[không có|có]] tiệm cận ngang.""",
  r"Ghi nhớ: $y=ax+b$ $(a\ne0)$ là tiệm cận xiên nếu $\lim\limits_{x\to+\infty}[f(x)-(ax+b)]=0$ hoặc $\lim\limits_{x\to-\infty}[f(x)-(ax+b)]=0$. Cách nhanh với phân thức: chia đa thức, phần thương là tiệm cận xiên."),
 chon("cb", "Hoạt động 3. Cẩn thận với nghiệm của mẫu", r"Cho hàm số $y=\dfrac{x-1}{x^2-1}$.",
  r"""a) Mẫu bằng $0$ tại $x=$ [[±1|1|−1]]
b) Với $x\ne\pm1$, rút gọn được $y=$ [[1/(x + 1)|1/(x − 1)|x + 1]]
c) Khi $x\to1$, $y$ dần tới [[1/2|+∞|0]] nên $x=1$ [[không là|là]] tiệm cận đứng.
d) Khi $x\to-1^+$, $y$ dần tới [[+∞|1/2|0]] nên $x=-1$ [[là|không là]] tiệm cận đứng.""",
  r"Lưu ý: nghiệm của mẫu chưa chắc cho tiệm cận đứng. Hãy rút gọn hoặc tính giới hạn."),
 viet("b1", "Bài 1. Tìm các đường tiệm cận", r"Tìm các đường tiệm cận của đồ thị hàm số:<br>a) $y=\dfrac{3-x}{2x+4}$; &nbsp; b) $y=\dfrac{2x^2+x-1}{x+2}$; &nbsp; c) $y=\dfrac{x}{x^2-4}$.",
  r"a) Tiệm cận đứng $x=-2$; tiệm cận ngang $y=-\dfrac12$.<br>b) $y=2x-3+\dfrac{5}{x+2}$: tiệm cận đứng $x=-2$; tiệm cận xiên $y=2x-3$.<br>c) Tiệm cận đứng $x=2$ và $x=-2$; tiệm cận ngang $y=0$.", P2),
 viet("b2", "Bài 2. Đọc từ bảng biến thiên", r"Cho hàm số $y=f(x)$ có bảng biến thiên như sau." + B1 + "Tìm các đường tiệm cận đứng và ngang của đồ thị hàm số.",
  r"$\lim\limits_{x\to-\infty}f(x)=3$, $\lim\limits_{x\to+\infty}f(x)=1$: hai tiệm cận ngang $y=3$ và $y=1$.<br>$\lim\limits_{x\to-1^-}f(x)=+\infty$: tiệm cận đứng $x=-1$."),
 viet("vd", "Bài 3. Chi phí trung bình", r"Một xưởng may đồng phục có chi phí cố định $12$ triệu đồng, mỗi áo tốn thêm $0{,}08$ triệu đồng.<br>a) Viết hàm số $\overline C(x)$ biểu thị chi phí trung bình cho mỗi áo khi may $x$ áo.<br>b) Tìm tiệm cận ngang của đồ thị hàm số $\overline C(x)$ và nêu ý nghĩa.",
  r"a) $\overline C(x)=\dfrac{12+0{,}08x}{x}=0{,}08+\dfrac{12}{x}$ (triệu đồng), $x > 0$.<br>b) $\lim\limits_{x\to+\infty}\overline C(x)=0{,}08$, tiệm cận ngang $y=0{,}08$. Khi may rất nhiều áo, chi phí trung bình giảm dần về gần $80\,000$ đồng mỗi áo nhưng luôn lớn hơn mức này.", P3),
]
BAI_TAP = [
 bo("toan12-bai3-cb", "Bài tập cơ bản", "Cơ bản", 40,
  mc=[
   C(r"Tiệm cận ngang của đồ thị hàm số $y=\dfrac{3x+1}{x-2}$ là", ["$y=3$", "$x=2$", "$y=2$", r"$y=-\dfrac12$"], r"$\lim\limits_{x\to\pm\infty}y=3$.", "limit((3*x+1)/(x-2),x,oo)"),
   C(r"Tiệm cận đứng của đồ thị hàm số $y=\dfrac{3x+1}{x-2}$ là", ["$x=2$", "$x=-2$", "$y=3$", "$x=3$"], r"$\lim\limits_{x\to2^+}y=+\infty$.", "solve(x-2,x)[0]"),
   C(r"Nếu $\lim\limits_{x\to+\infty}f(x)=-1$ thì đồ thị hàm số $y=f(x)$ có", ["tiệm cận ngang $y=-1$", "tiệm cận đứng $x=-1$", "tiệm cận ngang $x=-1$", "tiệm cận đứng $y=-1$"], "Định nghĩa tiệm cận ngang."),
   C(r"Nếu $\lim\limits_{x\to3^-}f(x)=-\infty$ thì đồ thị hàm số $y=f(x)$ có", ["tiệm cận đứng $x=3$", "tiệm cận ngang $y=3$", "tiệm cận đứng $x=-3$", "không có tiệm cận đứng"], "Chỉ cần một giới hạn một bên bằng vô cực."),
   C(r"Tiệm cận xiên của đồ thị hàm số $y=2x-1+\dfrac{3}{x+4}$ là", ["$y=2x-1$", "$y=2x+3$", "$x=-4$", "$y=x+4$"], r"$y-(2x-1)=\dfrac{3}{x+4}\to0$ khi $x\to\pm\infty$.", "tcx(2*x-1+3/(x+4))==2*x-1"),
   C(r"Tiệm cận xiên của đồ thị hàm số $y=\dfrac{x^2+3x+1}{x+1}$ là", ["$y=x+2$", "$y=x+3$", "$y=x+1$", "$y=x-1$"], r"$y=x+2-\dfrac{1}{x+1}$.", "tcx((x**2+3*x+1)/(x+1))==x+2"),
   C(r"Cho đồ thị hàm số như hình vẽ." + H1 + "Tâm đối xứng (giao điểm hai tiệm cận) là", ["$(1;2)$", "$(2;1)$", "$(1;0)$", "$(0;1)$"], r"Tiệm cận đứng $x=1$, tiệm cận ngang $y=2$.", "(1,2)"),
   C(r"Đồ thị hàm số nào sau đây có tiệm cận ngang $y=0$?", [r"$y=\dfrac{2}{x+1}$", r"$y=\dfrac{x}{x+1}$", r"$y=\dfrac{x^2}{x+1}$", "$y=x^3$"], r"$\lim\limits_{x\to\pm\infty}\dfrac{2}{x+1}=0$."),
   C(r"Số đường tiệm cận đứng của đồ thị hàm số $y=\dfrac{x+2}{x^2-4}$ là", ["$1$", "$2$", "$0$", "$3$"], r"$y=\dfrac{1}{x-2}$ với $x\ne\pm2$, chỉ có $x=2$.", "1"),
   C(r"Cho hàm số có bảng biến thiên như sau." + B1 + "Tổng số tiệm cận đứng và tiệm cận ngang của đồ thị là", ["$3$", "$2$", "$1$", "$4$"], r"Tiệm cận ngang $y=3$, $y=1$; tiệm cận đứng $x=-1$.", "3"),
   C(r"Đồ thị hàm số nào sau đây <b>không</b> có tiệm cận?", ["$y=x^3-3x+1$", r"$y=\dfrac1x$", r"$y=\dfrac{x-1}{x+1}$", "$y=e^x$"], r"Đồ thị hàm đa thức bậc ba không có tiệm cận. Đồ thị $y=e^x$ có tiệm cận ngang $y=0$."),
   C(r"Đồ thị hàm số $y=\dfrac{4-2x}{x+1}$ có hai đường tiệm cận cắt nhau tại", ["$(-1;-2)$", "$(-1;4)$", "$(1;-2)$", "$(-1;2)$"], r"Tiệm cận đứng $x=-1$, tiệm cận ngang $y=-2$.", "(-1,limit((4-2*x)/(x+1),x,oo))"),
  ],
  tf=[
   D(r"Cho hàm số $y=f(x)=\dfrac{2x+5}{x-3}$.",
     T(r"Đồ thị có tiệm cận đứng $x=3$.", True, r"$\lim\limits_{x\to3^+}f(x)=+\infty$."),
     T(r"Đồ thị có tiệm cận ngang $y=-\dfrac53$.", False, r"$-\dfrac53$ là $f(0)$. Tiệm cận ngang là $y=2$."),
     T(r"$\lim\limits_{x\to3^-}f(x)=-\infty$.", True, r"Tử dần tới $11 > 0$, mẫu âm và dần tới $0$.", "limit((2*x+5)/(x-3),x,3,'-')==-oo"),
     T(r"Hai tiệm cận và hai trục tọa độ tạo thành hình chữ nhật có diện tích $6$.", True, r"$3\cdot2=6$.")),
   D(r"Cho hàm số $y=\dfrac{x^2-2x+5}{x-1}$.",
     T(r"Với $x\ne1$, $y=x-1+\dfrac{4}{x-1}$.", True, r"$(x-1)^2+4=x^2-2x+5$.", "simplify((x**2-2*x+5)/(x-1)-(x-1+4/(x-1)))==0"),
     T(r"Tiệm cận xiên là $y=x-1$.", True, r"$\dfrac{4}{x-1}\to0$.", "tcx((x**2-2*x+5)/(x-1))==x-1"),
     T(r"Đồ thị có tiệm cận ngang.", False, r"$\lim\limits_{x\to\pm\infty}y=\pm\infty$."),
     T(r"Giao điểm hai tiệm cận là $(1;0)$.", True, r"$x=1\Rightarrow y=1-1=0$.")),
  ],
  sa=[
   S(r"Đồ thị hàm số $y=\dfrac{ax+1}{x+b}$ có tiệm cận đứng $x=-2$ và tiệm cận ngang $y=3$. Tính $a+b$.", 5, r"$b=2$, $a=3$.", "3+2"),
   S(r"Đồ thị hàm số $y=\dfrac{x-1}{x^2-5x+4}$ có tất cả bao nhiêu đường tiệm cận (đứng và ngang)?", 2, r"$y=\dfrac{1}{x-4}$ với $x\ne1$, $x\ne4$: tiệm cận đứng $x=4$, tiệm cận ngang $y=0$.", "2"),
   S(r"Tiệm cận xiên của đồ thị hàm số $y=\dfrac{3x^2-2x}{x-1}$ cắt trục tung tại điểm có tung độ bằng bao nhiêu?", 1, r"$y=3x+1+\dfrac{1}{x-1}$.", "tcx((3*x**2-2*x)/(x-1)).subs(x,0)"),
  ],
  es=[
   L(r"Tìm các đường tiệm cận của đồ thị hàm số:<br>a) $y=\dfrac{5x-2}{1-x}$; &nbsp; b) $y=\dfrac{x^2-x-3}{x-2}$; &nbsp; c) $y=\dfrac{x^2+1}{x^2-9}$.", r"a) Đứng $x=1$; ngang $y=-5$.<br>b) $y=x+1-\dfrac{1}{x-2}$: đứng $x=2$; xiên $y=x+1$.<br>c) Đứng $x=3$, $x=-3$; ngang $y=1$.", "[tcx((x**2-x-3)/(x-2))==x+1, limit((5*x-2)/(1-x),x,oo)==-5]"),
   L(r"Tìm $m$ để đồ thị hàm số $y=\dfrac{mx-1}{2x+m}$ có tiệm cận đứng đi qua điểm $A(-1;4)$.", r"Tiệm cận đứng $x=-\dfrac m2$ (khi $m\cdot\left(-\dfrac m2\right)-1\ne0$, luôn đúng). $-\dfrac m2=-1\Leftrightarrow m=2$."),
   L(r"Chứng minh tích khoảng cách từ một điểm bất kì trên đồ thị $y=\dfrac{x+1}{x-1}$ đến hai tiệm cận là không đổi.", r"Tiệm cận $x=1$ và $y=1$. Với $M\left(a;\dfrac{a+1}{a-1}\right)$: khoảng cách đến $x=1$ là $|a-1|$, đến $y=1$ là $\left|\dfrac{a+1}{a-1}-1\right|=\dfrac{2}{|a-1|}$. Tích bằng $2$."),
  ]),
 bo("toan12-bai3-lt", "Bài tập luyện thêm", "Vừa", 45,
  mc=[
   C(r"Số đường tiệm cận ngang của đồ thị hàm số $y=\dfrac{x}{\sqrt{x^2+1}}$ là", ["$2$", "$1$", "$0$", "$3$"], r"$\lim\limits_{x\to+\infty}y=1$, $\lim\limits_{x\to-\infty}y=-1$.", "len({limit(x/sqrt(x**2+1),x,oo),limit(x/sqrt(x**2+1),x,-oo)})"),
   C(r"Đồ thị hàm số $y=\dfrac{\sqrt{x-1}}{x-5}$ có tổng số tiệm cận đứng và ngang là", ["$2$", "$1$", "$3$", "$0$"], r"Tập xác định $[1;+\infty)\setminus\{5\}$: đứng $x=5$, ngang $y=0$.", "2"),
   C(r"Khối lượng còn lại của một chất phóng xạ sau $t$ ngày là $m(t)=20e^{-0{,}05t}$ (gam). Tiệm cận ngang $y=0$ của đồ thị hàm số này (khi $t\to+\infty$) cho biết", [r"khối lượng còn lại dần về $0$ khi thời gian đủ lớn", r"sau $20$ ngày chất phóng xạ hết hẳn", r"lúc đầu có $0$ gam chất phóng xạ", r"khối lượng còn lại không thay đổi"], r"$\lim\limits_{t\to+\infty}20e^{-0{,}05t}=0$. Khối lượng giảm dần về $0$ nhưng luôn dương."),
   C(r"Tìm tất cả giá trị của $m$ để đồ thị hàm số $y=\dfrac{x+1}{x^2-2x+m}$ có hai tiệm cận đứng.", [r"$m < 1$ và $m\ne-3$", "$m < 1$", r"$m > 1$", r"$m\ne-3$"], r"$\Delta'=1-m > 0$ và $x=-1$ không là nghiệm của mẫu: $3+m\ne0$."),
   C(r"Khoảng cách từ gốc tọa độ đến tiệm cận xiên của đồ thị hàm số $y=\dfrac{x^2+2x-1}{x-1}$ bằng", [r"$\dfrac{3\sqrt2}{2}$", "$3$", r"$\sqrt2$", r"$\dfrac{\sqrt2}{2}$"], r"$y=x+3+\dfrac{2}{x-1}$; khoảng cách từ $O$ đến $x-y+3=0$ là $\dfrac{3}{\sqrt2}$.", "tcx((x**2+2*x-1)/(x-1)).subs(x,0)/sqrt(2)"),
   C(r"Đồ thị hàm số $y=\dfrac{mx^2+x-1}{x+2}$ có tiệm cận xiên song song với đường thẳng $y=3x$ khi", ["$m=3$", "$m=-3$", "$m=1$", r"$m=\dfrac13$"], r"Hệ số góc của tiệm cận xiên là $\lim\limits_{x\to\pm\infty}\dfrac yx=m$. Khi $m=3$: $y=3x-5$, song song với $y=3x$.", "3"),
   C(r"Cho hàm số $y=\dfrac{ax+b}{cx+d}$ có đồ thị cắt trục hoành tại $x=2$, tiệm cận đứng $x=-1$, tiệm cận ngang $y=1$. Hàm số đó là", [r"$y=\dfrac{x-2}{x+1}$", r"$y=\dfrac{x+2}{x+1}$", r"$y=\dfrac{2-x}{x+1}$", r"$y=\dfrac{x-2}{x-1}$"], r"Kiểm tra lần lượt ba điều kiện."),
   C(r"Đồ thị hàm số $y=\dfrac{1}{e^x-1}$ có bao nhiêu tiệm cận đứng và ngang?", ["$3$", "$2$", "$1$", "$0$"], r"Đứng $x=0$; ngang $y=0$ (khi $x\to+\infty$) và $y=-1$ (khi $x\to-\infty$).", "3 if limit(1/(exp(x)-1),x,-oo)==-1 and limit(1/(exp(x)-1),x,oo)==0 else 0"),
  ],
  tf=[
   D(r"Cho hàm số $y=f(x)=\dfrac{x^2-3x+2}{x^2-1}$.",
     T(r"Tập xác định là $\mathbb{R}\setminus\{-1;1\}$.", True, r"$x^2-1\ne0$."),
     T(r"Đồ thị có hai tiệm cận đứng.", False, r"$f(x)=\dfrac{x-2}{x+1}$ với $x\ne1$; chỉ có $x=-1$."),
     T(r"$\lim\limits_{x\to1}f(x)=-\dfrac12$.", True, r"$\dfrac{1-2}{1+1}$.", "limit((x**2-3*x+2)/(x**2-1),x,1)==-R(1,2)"),
     T(r"Tiệm cận ngang là $y=1$.", True, r"Hệ số cao nhất của tử và mẫu bằng nhau.")),
   D(r"Nồng độ muối trong một bể sau $t$ phút bơm nước muối vào là $C(t)=\dfrac{30t}{200+t}$ (g/L).",
     T(r"Lúc đầu nồng độ muối bằng $0$.", True, r"$C(0)=0$."),
     T(r"Đồ thị hàm số $C(t)$ có tiệm cận ngang $y=30$.", True, r"$\lim\limits_{t\to+\infty}C(t)=30$."),
     T(r"Sau $200$ phút nồng độ là $30$ g/L.", False, r"$C(200)=15$ (g/L)."),
     T(r"Nồng độ muối luôn tăng nhưng không bao giờ đạt $30$ g/L.", True, r"$C'(t)=\dfrac{6000}{(200+t)^2} > 0$ và $\dfrac{30t}{200+t} < 30$.")),
  ],
  sa=[
   S(r"Tiệm cận xiên của đồ thị hàm số $y=\dfrac{2x^2+3x-1}{x-1}$ là đường thẳng $y=ax+b$. Tính $a+b$.", 7, r"Chia đa thức: $y=2x+5+\dfrac{4}{x-1}$ nên tiệm cận xiên là $y=2x+5$, $a+b=7$.", "tcx((2*x**2+3*x-1)/(x-1)).subs(x,1)"),
   S(r"Tiệm cận xiên của đồ thị $y=\dfrac{x^2-4x+5}{x-2}$ cùng hai trục tọa độ tạo thành tam giác có diện tích bằng bao nhiêu?", 2, r"$y=x-2+\dfrac{1}{x-2}$; cắt trục tại $(2;0)$, $(0;-2)$, diện tích $2$.", "tcx((x**2-4*x+5)/(x-2)).subs(x,0)**2/2"),
  ],
  es=[
   L(r"Tìm các đường tiệm cận của đồ thị hàm số $y=\dfrac{2x+1}{\sqrt{x^2-4}}$.", r"Tập xác định $(-\infty;-2)\cup(2;+\infty)$.<br>$\lim\limits_{x\to2^+}y=+\infty$, $\lim\limits_{x\to-2^-}y=-\infty$: tiệm cận đứng $x=2$, $x=-2$.<br>$\lim\limits_{x\to+\infty}y=2$, $\lim\limits_{x\to-\infty}y=-2$: tiệm cận ngang $y=2$, $y=-2$.", "[limit((2*x+1)/sqrt(x**2-4),x,oo)==2, limit((2*x+1)/sqrt(x**2-4),x,-oo)==-2]"),
   L(r"Tìm điểm $M$ có hoành độ dương thuộc đồ thị $(C)$: $y=\dfrac{x+2}{x-2}$ sao cho tổng khoảng cách từ $M$ đến hai tiệm cận nhỏ nhất.", r"Tiệm cận $x=2$, $y=1$. $M\left(a;\dfrac{a+2}{a-2}\right)$: tổng $|a-2|+\dfrac{4}{|a-2|}\ge4$, dấu bằng khi $|a-2|=2\Leftrightarrow a=4$ hoặc $a=0$.<br>Vì $a > 0$ nên $M(4;3)$.", "gt((x+2)/(x-2),4)==3"),
  ]),
 bo("toan12-bai3-vd", "Bài tập vận dụng", "Nâng cao", 35,
  mc=[
   C(r"Số dân của một thị trấn sau $t$ năm kể từ 2020 được ước tính bởi $N(t)=\dfrac{26t+10}{t+5}$ (nghìn người). Về lâu dài số dân tiến gần đến", [r"$26$ nghìn người", r"$10$ nghìn người", r"$2$ nghìn người", r"$5$ nghìn người"], r"$\lim\limits_{t\to+\infty}N(t)=26$.", "limit((26*x+10)/(x+5),x,oo)==26"),
   C(r"Một mảnh vườn hình chữ nhật có diện tích $100$ m², một cạnh dài $x$ (m). Chu vi mảnh vườn là $P(x)=2x+\dfrac{200}{x}$ (m), $x > 0$. Tiệm cận xiên của đồ thị hàm số $P(x)$ là", ["$y=2x$", "$y=2x+200$", "$y=200x$", "$y=x$"], r"$\lim\limits_{x\to+\infty}[P(x)-2x]=\lim\limits_{x\to+\infty}\dfrac{200}{x}=0$. Khi $x$ rất lớn, chu vi gần bằng hai lần cạnh đó."),
   C(r"Để loại bỏ $p\%$ chất thải trong nước, một nhà máy tốn $C(p)=\dfrac{45p}{100-p}$ (triệu đồng), $0\le p < 100$. Tiệm cận đứng $p=100$ cho biết", [r"chi phí tăng không giới hạn khi muốn loại bỏ gần hết chất thải", r"chi phí tối đa là $100$ triệu đồng", r"loại bỏ $100\%$ chất thải tốn $45$ triệu đồng", r"chi phí giảm dần khi $p$ tăng"], r"$\lim\limits_{p\to100^-}C(p)=+\infty$."),
  ],
  tf=[
   D(r"Một thấu kính hội tụ có tiêu cự $20$ cm. Vật cách thấu kính $d$ (cm), ảnh cách thấu kính $d'$ (cm) với $\dfrac1d+\dfrac{1}{d'}=\dfrac{1}{20}$, $d > 20$.",
     T(r"$d'=\dfrac{20d}{d-20}$.", True, r"Rút $d'$ từ công thức."),
     T(r"Khi $d\to20^+$, ảnh tiến ra rất xa thấu kính.", True, r"$\lim\limits_{d\to20^+}d'=+\infty$."),
     T(r"Khi vật ở rất xa, ảnh ở gần vị trí cách thấu kính $20$ cm.", True, r"$\lim\limits_{d\to+\infty}d'=20$."),
     T(r"Khi vật ra xa dần thì ảnh cũng ra xa dần thấu kính.", False, r"$d'$ là hàm số nghịch biến theo $d$ trên $(20;+\infty)$.")),
  ],
  sa=[
   S(r"Một công ty sản xuất $x$ sản phẩm với tổng chi phí $C(x)=2x+500$ (nghìn đồng). Chi phí trung bình mỗi sản phẩm tiến gần đến mức bao nhiêu nghìn đồng khi sản xuất rất nhiều?", 2, r"$\lim\limits_{x\to+\infty}\dfrac{2x+500}{x}=2$.", "limit((2*x+500)/x,x,oo)", "nghìn đồng"),
  ],
  es=[
   L(r"Cho hàm số $y=\dfrac{x^2+mx-1}{x-1}$. Tìm $m$ để tiệm cận xiên của đồ thị tạo với hai trục tọa độ một tam giác có diện tích bằng $8$.", r"$y=x+m+1+\dfrac{m}{x-1}$. Khi $m\ne0$, tiệm cận xiên $y=x+m+1$ cắt hai trục tại $(-(m+1);0)$ và $(0;m+1)$.<br>$\dfrac{(m+1)^2}{2}=8\Leftrightarrow m=3$ hoặc $m=-5$ (thỏa mãn $m\ne0$).", "[tcx((x**2+3*x-1)/(x-1))==x+4, tcx((x**2-5*x-1)/(x-1))==x-4]"),
  ]),
]
