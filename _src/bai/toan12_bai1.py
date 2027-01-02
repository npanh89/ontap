# Toan 12 (KNTT, tap 1) - Bai 1. Tinh don dieu va cuc tri cua ham so
from soan12 import *
from ve12 import bbt, dothi
KEY = "toan12-bai1"
H1 = dothi([(lambda x: x**3 - 3*x, -2.15, 2.15)], (-2.6, 2.6), (-2.5, 2.7), nhanx=[(-1, "−1"), (1, "1")], nhany=[(2, "2"), (-2, "−2")], dut=[((-1, 0), (-1, 2)), ((-1, 2), (0, 2)), ((1, 0), (1, -2)), ((1, -2), (0, -2))], diem=[(-1, 2), (1, -2)])
B1 = bbt(["−∞", "0", "2", "+∞"], ["+", "0", "−", "0", "+"], ["−∞:b", "5:t", "1:b", "+∞:t"])
B2 = bbt(["−∞", "−1", "0", "1", "+∞"], ["−", "0", "+", "0", "−", "0", "+"], ["+∞:t", "−2:b", "3:t", "−2:b", "+∞:t"])
B3 = bbt(["−∞", "1", "+∞"], ["−", "||", "−"], ["2:t", ("−∞:b", "+∞:t"), "2:b"])
GF = dothi([(lambda x: (x + 1)*(x - 2)**2*.5, -1.5, 3.3)], (-2, 3.6), (-1.4, 3), nhanx=[(-1, "−1"), (2, "2")], chu=[(3, 2.9, "")])
PHIEU = [
 chon("dt", "Hoạt động 1. Đọc tính đơn điệu và cực trị từ đồ thị", r"Cho hàm số $y=f(x)=x^3-3x$ có đồ thị như hình vẽ." + H1,
  r"""a) Trên khoảng $(-\infty;-1)$, đồ thị [[đi lên|đi xuống]] từ trái sang phải nên hàm số [[đồng biến|nghịch biến]].
b) Hàm số nghịch biến trên khoảng [[(−1; 1)|(−2; 2)|(1; +∞)]]
c) Hàm số đạt cực đại tại $x=$ [[−1|2|1]], giá trị cực đại bằng [[2|−1|−2]]
d) Điểm cực tiểu của <b>đồ thị</b> là [[(1; −2)|x = 1|(−1; 2)]]""",
  r"Phân biệt: <b>điểm cực trị của hàm số</b> là $x_0$; <b>giá trị cực trị</b> là $f(x_0)$; <b>điểm cực trị của đồ thị</b> là $(x_0;f(x_0))$.", P1),
 chon("dh", "Hoạt động 2. Dấu của đạo hàm", r"Với $f(x)=x^3-3x$, ta có $f'(x)=3x^2-3$.",
  r"""a) $f'(x)=0$ khi $x=$ [[±1|±3|0]]
b) Trên $(-1;1)$, $f'(x)$ mang dấu [[âm|dương]] nên hàm số [[nghịch biến|đồng biến]].
c) Qua $x=1$, $f'(x)$ đổi dấu từ [[âm sang dương|dương sang âm]] nên $x=1$ là điểm [[cực tiểu|cực đại]].
d) Với $g(x)=x^3$ thì $g'(0)=0$ nhưng $g'(x)$ không đổi dấu qua $0$, vậy $x=0$ [[không là|là]] điểm cực trị.""",
  r"Ghi nhớ: $f'(x) > 0$ trên $K$ thì $f$ đồng biến trên $K$; $f'(x) < 0$ trên $K$ thì $f$ nghịch biến trên $K$. Cực trị chỉ có khi $f'(x)$ <b>đổi dấu</b>."),
 chon("bb", "Hoạt động 3. Lập bảng biến thiên", r"Xét $f(x)=x^3-3x^2+5$." + B1,
  r"""a) $f'(x)=$ [[3x² − 6x|3x² − 3x|x² − 6x]], bằng $0$ khi $x=$ [[0 và 2|0 và 3|1 và 2]]
b) Giá trị cực đại là [[5|0|1]], giá trị cực tiểu là [[1|2|5]]
c) Hàm số đồng biến trên các khoảng [[(−∞; 0) và (2; +∞)|(0; 2)|(−∞; 5) và (1; +∞)]]""",
  r"Các bước: 1) tìm tập xác định; 2) tính $f'(x)$, tìm các điểm $f'(x)=0$ hoặc không tồn tại; 3) lập bảng biến thiên; 4) kết luận. Khoảng đơn điệu đọc ở <b>dòng $x$</b>, không đọc ở dòng $f(x)$."),
 viet("b1", "Bài 1. Xét tính đơn điệu và cực trị", r"Tìm các khoảng đơn điệu và cực trị của hàm số:<br>a) $y=-x^3+12x+1$; &nbsp; b) $y=x^4-2x^2$; &nbsp; c) $y=\dfrac{x+2}{x-1}$.",
  r"a) $y'=-3x^2+12=0\Leftrightarrow x=\pm2$. Đồng biến trên $(-2;2)$, nghịch biến trên $(-\infty;-2)$ và $(2;+\infty)$. Cực đại tại $x=2$, $y=17$; cực tiểu tại $x=-2$, $y=-15$.<br>b) $y'=4x(x^2-1)=0\Leftrightarrow x\in\{-1;0;1\}$. Đồng biến trên $(-1;0)$, $(1;+\infty)$; nghịch biến trên $(-\infty;-1)$, $(0;1)$. Cực đại tại $x=0$, $y=0$; cực tiểu tại $x=\pm1$, $y=-1$.<br>c) $y'=\dfrac{-3}{(x-1)^2} < 0$ với mọi $x\ne1$. Nghịch biến trên $(-\infty;1)$ và $(1;+\infty)$; không có cực trị.", P2),
 viet("b2", "Bài 2. Tìm chỗ sai", r"Bạn Hùng viết: “Hàm số $y=\dfrac{x+2}{x-1}$ nghịch biến trên $(-\infty;1)\cup(1;+\infty)$.” Kết luận này sai ở đâu?",
  r"Hàm số nghịch biến trên <b>từng</b> khoảng $(-\infty;1)$ và $(1;+\infty)$, không được viết dấu hợp. Chẳng hạn $0 < 2$ nhưng $f(0)=-2 < f(2)=4$, trái với định nghĩa nghịch biến trên tập hợp đó."),
 viet("vd", "Bài 3. Lượt khách của quán trà sữa", r"Số khách $N(t)$ có mặt trong quán sau khi mở cửa $t$ giờ $(0\le t\le7)$ được mô hình hóa bởi $N(t)=-t^3+9t^2-15t+20$.<br>a) Trong khoảng thời gian nào số khách tăng?<br>b) Quán đông nhất vào giờ thứ mấy trong khoảng đó và có bao nhiêu khách?",
  r"a) $N'(t)=-3t^2+18t-15=0\Leftrightarrow t=1$ hoặc $t=5$. $N'(t) > 0$ khi $1 < t < 5$: số khách tăng từ giờ thứ $1$ đến giờ thứ $5$.<br>b) $N(5)=-125+225-75+20=45$, lớn hơn $N(0)=20$. Quán đông nhất sau $5$ giờ mở cửa, với $45$ khách.", P3),
]
BAI_TAP = [
 bo("toan12-bai1-cb", "Bài tập cơ bản", "Cơ bản", 45,
  mc=[
   C(r"Cho hàm số $y=f(x)$ có bảng biến thiên như sau." + B1 + "Hàm số nghịch biến trên khoảng nào?", ["$(0;2)$", "$(1;5)$", r"$(-\infty;0)$", r"$(2;+\infty)$"], r"$f'(x) < 0$ trên $(0;2)$. Khoảng $(1;5)$ là giá trị của hàm số, không phải của $x$."),
   C(r"Cho hàm số $y=f(x)$ có bảng biến thiên như sau." + B1 + "Giá trị cực tiểu của hàm số bằng", ["$1$", "$2$", "$0$", "$5$"], r"Tại $x=2$, $f'(x)$ đổi dấu từ âm sang dương, $f(2)=1$."),
   C(r"Cho hàm số $y=f(x)$ có bảng biến thiên như sau." + B2 + "Số điểm cực trị của hàm số là", ["$3$", "$2$", "$1$", "$4$"], r"$f'(x)$ đổi dấu tại $x=-1$, $x=0$, $x=1$."),
   C(r"Cho hàm số $y=f(x)$ có bảng biến thiên như sau." + B3 + "Khẳng định nào đúng?", [r"Hàm số nghịch biến trên $(1;+\infty)$", r"Hàm số nghịch biến trên $\mathbb{R}$", r"Hàm số đạt cực tiểu tại $x=1$", r"Hàm số đồng biến trên $(-\infty;1)$"], r"$f'(x) < 0$ trên từng khoảng $(-\infty;1)$ và $(1;+\infty)$. Hàm số không xác định tại $x=1$."),
   C(r"Hàm số $y=x^3-3x^2-9x+1$ nghịch biến trên khoảng", ["$(-1;3)$", "$(-3;1)$", r"$(-\infty;-1)$", r"$(3;+\infty)$"], r"$y'=3(x+1)(x-3) < 0\Leftrightarrow-1 < x < 3$.", "[r for r,_ in ct(x**3-3*x**2-9*x+1)]==[-1,3]"),
   C(r"Hàm số $y=x^3-3x^2-9x+1$ đạt cực đại tại", ["$x=-1$", "$x=3$", "$x=6$", "$x=1$"], r"$y'$ đổi dấu từ dương sang âm khi qua $x=-1$.", "ct(x**3-3*x**2-9*x+1)[0]==(-1,'CD')"),
   C(r"Hàm số nào sau đây đồng biến trên $\mathbb{R}$?", ["$y=x^3+x-1$", "$y=x^3-3x$", "$y=x^2+1$", r"$y=\dfrac{x-1}{x+1}$"], r"$y'=3x^2+1 > 0$ với mọi $x$."),
   C(r"Hàm số $y=\dfrac{2x-1}{x+3}$", [r"đồng biến trên các khoảng $(-\infty;-3)$ và $(-3;+\infty)$", r"nghịch biến trên các khoảng $(-\infty;-3)$ và $(-3;+\infty)$", r"đồng biến trên $\mathbb{R}$", r"có một điểm cực trị"], r"$y'=\dfrac{7}{(x+3)^2} > 0$.", "simplify(dh((2*x-1)/(x+3))*(x+3)**2)==7"),
   C(r"Cho hàm số $f(x)$ có $f'(x)=x(x-1)^2(x+2)$. Số điểm cực trị của hàm số là", ["$2$", "$3$", "$1$", "$0$"], r"$f'$ đổi dấu qua $x=0$ và $x=-2$, không đổi dấu qua nghiệm kép $x=1$."),
   C(r"Hàm số $y=x^4+2x^2-3$ có bao nhiêu điểm cực trị?", ["$1$", "$3$", "$0$", "$2$"], r"$y'=4x(x^2+1)$ chỉ đổi dấu tại $x=0$.", "len(ct(x**4+2*x**2-3))==1"),
   C(r"Giá trị cực đại của hàm số $y=-x^3+3x+2$ bằng", ["$4$", "$0$", "$1$", "$-1$"], r"$y'=-3x^2+3$, cực đại tại $x=1$, $y(1)=4$.", "gt(-x**3+3*x+2,1)"),
   C(r"Cho đồ thị hàm số $y=f(x)=x^3-3x$." + H1 + "Hàm số đồng biến trên khoảng nào?", [r"$(1;+\infty)$", "$(-1;1)$", "$(-2;2)$", r"$(-1;+\infty)$"], r"Đồ thị đi lên trên $(-\infty;-1)$ và $(1;+\infty)$."),
   C(r"Hàm số $y=x+\dfrac4x$ đạt cực tiểu tại", ["$x=2$", "$x=-2$", "$x=4$", "$x=0$"], r"$y'=1-\dfrac{4}{x^2}=0\Leftrightarrow x=\pm2$; đổi dấu âm sang dương tại $x=2$.", "ct(x+4/x)[1]==(2,'CT')"),
   C(r"Điều kiện nào đủ để kết luận hàm số $f(x)$ đạt cực đại tại $x_0$?", [r"$f'(x)$ đổi dấu từ dương sang âm khi $x$ qua $x_0$", r"$f'(x_0)=0$", r"$f'(x)$ đổi dấu từ âm sang dương khi $x$ qua $x_0$", r"$f(x_0) > 0$"], r"$f'(x_0)=0$ chưa đủ, ví dụ $y=x^3$ tại $x=0$."),
  ],
  tf=[
   D(r"Cho hàm số $y=f(x)=2x^3-3x^2-12x+5$.",
     T(r"$f'(x)=6x^2-6x-12$.", True, "Đạo hàm từng số hạng.", "dh(2*x**3-3*x**2-12*x+5)==6*x**2-6*x-12"),
     T(r"Hàm số đồng biến trên $(-1;2)$.", False, r"$f'(x)=6(x+1)(x-2) < 0$ trên $(-1;2)$."),
     T(r"Hàm số đạt cực tiểu tại $x=2$.", True, r"$f'$ đổi dấu từ âm sang dương.", "ct(2*x**3-3*x**2-12*x+5)[1]==(2,'CT')"),
     T(r"Giá trị cực đại của hàm số bằng $12$.", True, r"$f(-1)=-2-3+12+5=12$.", "gt(2*x**3-3*x**2-12*x+5,-1)==12")),
   D(r"Cho hàm số $y=f(x)$ xác định trên $\mathbb{R}$ có bảng biến thiên như sau." + B2,
     T(r"Hàm số đồng biến trên khoảng $(-1;0)$.", True, r"Trên $(-1;0)$, $f'(x) > 0$."),
     T(r"Giá trị cực đại của hàm số bằng $0$.", False, r"Hàm số đạt cực đại tại $x=0$, giá trị cực đại bằng $3$."),
     T(r"Đồ thị hàm số có hai điểm cực tiểu là $(-1;-2)$ và $(1;-2)$.", True, r"Đọc từ bảng."),
     T(r"$f(2) > f(1)$.", True, r"Hàm số đồng biến trên $(1;+\infty)$ và liên tục tại $1$.")),
  ],
  sa=[
   S(r"Hàm số $y=x^3-6x^2+9x+2$ có giá trị cực đại bằng bao nhiêu?", 6, r"$y'=3(x-1)(x-3)$, cực đại tại $x=1$: $y=6$.", "gt(x**3-6*x**2+9*x+2,ct(x**3-6*x**2+9*x+2)[0][0])"),
   S(r"Hàm số $y=-x^3+6x^2-1$ đồng biến trên khoảng $(a;b)$ (khoảng dài nhất). Tính $b-a$.", 4, r"$y'=-3x(x-4) > 0\Leftrightarrow0 < x < 4$.", "4-0"),
   S(r"Tính khoảng cách giữa hai điểm cực trị của hàm số $y=x^3-12x$ trên trục số (tức là $|x_1-x_2|$).", 4, r"$y'=0\Leftrightarrow x=\pm2$.", "ct(x**3-12*x)[1][0]-ct(x**3-12*x)[0][0]"),
  ],
  es=[
   L(r"Tìm các khoảng đơn điệu và cực trị của hàm số:<br>a) $y=x^3+3x^2-4$; &nbsp; b) $y=\dfrac{x^2-x+1}{x-1}$.", r"a) $y'=3x(x+2)$. Đồng biến trên $(-\infty;-2)$, $(0;+\infty)$; nghịch biến trên $(-2;0)$. Cực đại tại $x=-2$, $y=0$; cực tiểu tại $x=0$, $y=-4$.<br>b) $y'=\dfrac{x^2-2x}{(x-1)^2}$. Đồng biến trên $(-\infty;0)$, $(2;+\infty)$; nghịch biến trên $(0;1)$, $(1;2)$. Cực đại tại $x=0$, $y=-1$; cực tiểu tại $x=2$, $y=3$.", "[ct(x**3+3*x**2-4)==[(-2,'CD'),(0,'CT')], ct((x**2-x+1)/(x-1))==[(0,'CD'),(2,'CT')], gt((x**2-x+1)/(x-1),2)==3]"),
   L(r"Chứng minh hàm số $y=x^3-3x^2+4x-1$ đồng biến trên $\mathbb{R}$ và hàm số không có cực trị.", r"$y'=3x^2-6x+4=3(x-1)^2+1 > 0$ với mọi $x$. Vậy hàm số đồng biến trên $\mathbb{R}$. $y'$ không đổi dấu nên hàm số không có cực trị."),
   L(r"Tìm khoảng đơn điệu của hàm số $y=\sqrt{4x-x^2}$.", r"Tập xác định $[0;4]$. $y'=\dfrac{2-x}{\sqrt{4x-x^2}}$ với $0 < x < 4$; $y'=0\Leftrightarrow x=2$.<br>Hàm số đồng biến trên $(0;2)$, nghịch biến trên $(2;4)$.", "simplify(dh(sqrt(4*x-x**2))-(2-x)/sqrt(4*x-x**2))==0"),
  ]),
 bo("toan12-bai1-lt", "Bài tập luyện thêm", "Vừa", 50,
  mc=[
   C(r"Hàm số $y=x^4-8x^2+3$ đồng biến trên khoảng", ["$(-2;0)$", "$(0;2)$", r"$(-\infty;-2)$", "$(-2;2)$"], r"$y'=4x(x-2)(x+2)$, dương trên $(-2;0)$ và $(2;+\infty)$.", "[r for r,_ in ct(x**4-8*x**2+3)]==[-2,0,2]"),
   C(r"Hàm số $y=xe^{-x}$ đạt cực đại tại", ["$x=1$", "$x=0$", "$x=-1$", "$x=e$"], r"$y'=(1-x)e^{-x}$.", "dh(x*exp(-x)).subs(x,1)==0"),
   C(r"Hàm số $y=x-\ln x$ nghịch biến trên khoảng", ["$(0;1)$", r"$(1;+\infty)$", r"$(-\infty;1)$", "$(0;e)$"], r"Tập xác định $(0;+\infty)$, $y'=\dfrac{x-1}{x}$."),
   C(r"Tất cả giá trị của $m$ để hàm số $y=x^3-3x^2+mx+1$ đồng biến trên $\mathbb{R}$ là", [r"$m\ge3$", r"$m\le3$", "$m > 3$", r"$m\ge0$"], r"$y'=3x^2-6x+m\ge0$ với mọi $x\Leftrightarrow\Delta'=9-3m\le0\Leftrightarrow m\ge3$."),
   C(r"Cho $f'(x)=(x-1)(x-2)^2(x-3)^3$. Hàm số $f(x)$ đạt cực tiểu tại", ["$x=3$", "$x=1$", "$x=2$", "$x=6$"], r"$f'$ đổi dấu từ âm sang dương tại $x=3$; từ dương sang âm tại $x=1$."),
   C(r"Cho đồ thị của <b>đạo hàm</b> $y=f'(x)$ như hình vẽ, cắt trục hoành tại $x=-1$ và tiếp xúc trục hoành tại $x=2$." + GF + "Số điểm cực trị của hàm số $f(x)$ là", ["$1$", "$2$", "$0$", "$3$"], r"$f'(x)$ chỉ đổi dấu khi qua $x=-1$."),
   C(r"Hàm số $y=x^3-3mx^2+3x$ có hai điểm cực trị khi", [r"$m < -1$ hoặc $m > 1$", "$-1 < m < 1$", "$m > 1$", r"$m\ne0$"], r"$y'=3(x^2-2mx+1)$ có hai nghiệm phân biệt $\Leftrightarrow m^2-1 > 0$."),
   C(r"Đồ thị hàm số $y=x^3-3x+1$ có hai điểm cực trị $A$, $B$. Độ dài $AB$ bằng", [r"$2\sqrt5$", "$4$", "$2$", r"$\sqrt{10}$"], r"$A(-1;3)$, $B(1;-1)$, $AB=\sqrt{4+16}$.", "dai((2,gt(x**3-3*x+1,1)-gt(x**3-3*x+1,-1)))"),
   C(r"Hàm số $f(x)$ đồng biến trên $\mathbb{R}$. Khẳng định nào đúng?", ["$f(2) > f(1)$", "$f(-1) > f(0)$", "$f(3) < f(2)$", "$f(0)=f(1)$"], r"Hàm số đồng biến: $x_1 < x_2\Rightarrow f(x_1) < f(x_2)$."),
   C(r"Hàm số $y=\sin x-x$", [r"nghịch biến trên $\mathbb{R}$", r"đồng biến trên $\mathbb{R}$", r"có vô số điểm cực trị", r"đồng biến trên $(0;\pi)$"], r"$y'=\cos x-1\le0$ và chỉ bằng $0$ tại các điểm rời rạc $x=k2\pi$."),
  ],
  tf=[
   D(r"Cho hàm số $f(x)$ có đạo hàm $f'(x)=x^2-4x+3$ trên $\mathbb{R}$.",
     T(r"Hàm số nghịch biến trên khoảng $(1;3)$.", True, r"$f'(x)=(x-1)(x-3) < 0$."),
     T(r"Hàm số đạt cực đại tại $x=3$.", False, r"Tại $x=3$, $f'$ đổi dấu từ âm sang dương: cực tiểu."),
     T(r"$f(0) < f(1)$.", True, r"Hàm số đồng biến trên $(-\infty;1)$."),
     T(r"Hàm số $g(x)=f(x)+5$ có cùng các điểm cực trị với $f(x)$.", True, r"$g'(x)=f'(x)$.")),
   D(r"Cho hàm số $y=\dfrac{x^2+3}{x+1}$.",
     T(r"Tập xác định là $\mathbb{R}\setminus\{-1\}$.", True, r"$x+1\ne0$."),
     T(r"$y'=\dfrac{x^2+2x-3}{(x+1)^2}$.", True, r"$\dfrac{2x(x+1)-(x^2+3)}{(x+1)^2}$.", "simplify(dh((x**2+3)/(x+1))-(x**2+2*x-3)/(x+1)**2)==0"),
     T(r"Hàm số nghịch biến trên khoảng $(-3;1)$.", False, r"Khoảng này chứa $x=-1$ không thuộc tập xác định. Phải viết $(-3;-1)$ và $(-1;1)$."),
     T(r"Giá trị cực đại nhỏ hơn giá trị cực tiểu.", True, r"Cực đại $y(-3)=-6$, cực tiểu $y(1)=2$.", "gt((x**2+3)/(x+1),-3)==-6 and gt((x**2+3)/(x+1),1)==2")),
  ],
  sa=[
   S(r"Tìm $m$ để hàm số $y=x^3-mx^2+3x+1$ đạt cực tiểu tại $x=3$.", 5, r"$y'(3)=27-6m+3=0\Rightarrow m=5$. Khi đó $y'=(3x-1)(x-3)$, đổi dấu âm sang dương tại $3$.", "5 if ct(x**3-5*x**2+3*x+1)[1]==(3,'CT') else 0"),
   S(r"Có bao nhiêu số nguyên $m$ để hàm số $y=\dfrac{x+m^2-9}{x-1}$ đồng biến trên từng khoảng xác định?", 5, r"$y'=\dfrac{-1-(m^2-9)}{(x-1)^2}=\dfrac{8-m^2}{(x-1)^2} > 0\Leftrightarrow m^2 < 8$: $m\in\{-2;-1;0;1;2\}$.", "len([i for i in range(-20,20) if 8-i*i>0])"),
   S(r"Tổng giá trị cực đại và giá trị cực tiểu của hàm số $y=x^3-3x^2+4$ bằng bao nhiêu?", 4, r"$y(0)=4$, $y(2)=0$.", "sum(gt(x**3-3*x**2+4,r) for r,_ in ct(x**3-3*x**2+4))"),
  ],
  es=[
   L(r"Tìm $a$, $b$ để hàm số $y=x^3+ax^2+bx+2$ đạt cực trị tại $x=1$ với giá trị cực trị bằng $-2$. Khi đó $x=1$ là điểm cực đại hay cực tiểu?", r"$y'(1)=3+2a+b=0$ và $y(1)=3+a+b=-2$. Giải được $a=2$, $b=-7$.<br>$y'=3x^2+4x-7=(x-1)(3x+7)$ đổi dấu từ âm sang dương tại $x=1$: điểm cực tiểu.", "ct(x**3+2*x**2-7*x+2)[1]==(1,'CT') and gt(x**3+2*x**2-7*x+2,1)==-2"),
   L(r"Dùng tính đơn điệu, chứng minh $e^x\ge x+1$ với mọi $x\in\mathbb{R}$.", r"Xét $f(x)=e^x-x-1$, $f'(x)=e^x-1$; $f'(x)=0\Leftrightarrow x=0$.<br>$f$ nghịch biến trên $(-\infty;0)$, đồng biến trên $(0;+\infty)$ nên $f(x)\ge f(0)=0$ với mọi $x$. Dấu bằng khi $x=0$."),
  ]),
 bo("toan12-bai1-vd", "Bài tập vận dụng", "Nâng cao", 45,
  mc=[
   C(r"Cho hàm số $y=|x-3|$. Khẳng định nào đúng?", [r"Hàm số đạt cực tiểu tại $x=3$ dù không có đạo hàm tại điểm đó", r"Hàm số không có cực trị vì không có đạo hàm tại $x=3$", r"Hàm số đạt cực đại tại $x=3$", r"Hàm số đồng biến trên $\mathbb{R}$"], r"$y=3-x$ nghịch biến trên $(-\infty;3)$, $y=x-3$ đồng biến trên $(3;+\infty)$ nên hàm số đạt cực tiểu tại $x=3$. Tại đó đồ thị gãy góc nên không có đạo hàm."),
   C(r"Hàm số $f(x)$ có đạo hàm trên $\mathbb{R}$, $f'(x) > 0$ trên $(-\infty;-1)$ và $(3;+\infty)$, $f'(x) < 0$ trên $(-1;3)$. Khẳng định nào đúng?", ["$f(0) > f(2)$", "$f(0) < f(2)$", "$f(4) > f(5)$", "$f(-3) > f(-2)$"], r"$f(x)$ nghịch biến trên $(-1;3)$ mà $0 < 2$ nên $f(0) > f(2)$. Trên $(3;+\infty)$ và $(-\infty;-1)$ hàm số đồng biến nên hai khẳng định còn lại sai."),
   C(r"Số giá trị nguyên của $m$ để hàm số $y=\dfrac13x^3-mx^2+(m+6)x$ đồng biến trên $\mathbb{R}$ là", ["$6$", "$5$", "$4$", "$7$"], r"$y'=x^2-2mx+m+6$, $\Delta'=m^2-m-6\le0\Leftrightarrow-2\le m\le3$.", "len([i for i in range(-50,50) if i*i-i-6<=0])"),
   C(r"Nồng độ thuốc trong máu sau $t$ giờ là $C(t)=\dfrac{5t}{t^2+4}$ (mg/L), $t\ge0$. Nồng độ tăng trong khoảng thời gian", ["từ $0$ đến $2$ giờ", "từ $0$ đến $4$ giờ", "từ $2$ giờ trở đi", "từ $0$ đến $5$ giờ"], r"$C'(t)=\dfrac{5(4-t^2)}{(t^2+4)^2} > 0\Leftrightarrow0\le t < 2$.", "simplify(dh(5*x/(x**2+4))-5*(4-x**2)/(x**2+4)**2)==0"),
  ],
  tf=[
   D(r"Độ cao (mét) của một khinh khí cầu sau $t$ phút bay được mô hình hóa bởi $h(t)=-t^3+12t^2+60$ với $0\le t\le11$.",
     T(r"Lúc bắt đầu theo dõi, khinh khí cầu ở độ cao $60$ m.", True, r"$h(0)=60$."),
     T(r"Khinh khí cầu bay lên trong $8$ phút đầu.", True, r"$h'(t)=-3t(t-8)\ge0$ khi $0\le t\le8$."),
     T(r"Độ cao lớn nhất là $256$ m.", False, r"$h(8)=-512+768+60=316$ (m).", "gt(-x**3+12*x**2+60,8)==256"),
     T(r"Ở phút thứ $10$, khinh khí cầu đang hạ xuống.", True, r"$h'(10)=-60 < 0$.", "dh(-x**3+12*x**2+60).subs(x,10)==-60")),
  ],
  sa=[
   S(r"Một vật chuyển động theo phương trình $s(t)=t^3-9t^2+24t$ (mét, $t$ tính bằng giây, $t\ge0$). Trong khoảng thời gian từ $t=a$ đến $t=b$ vật chuyển động theo chiều âm. Tính $b-a$.", 2, r"$v=3(t-2)(t-4) < 0\Leftrightarrow2 < t < 4$.", "ct(x**3-9*x**2+24*x)[1][0]-ct(x**3-9*x**2+24*x)[0][0]", "giây"),
   S(r"Một vật được phóng thẳng đứng lên trên, độ cao sau $t$ giây là $h(t)=2+24{,}5t-4{,}9t^2$ (mét). Vật đi lên trong bao nhiêu giây đầu tiên?", 2.5, r"$h'(t)=24{,}5-9{,}8t > 0\Leftrightarrow t < 2{,}5$. Vật đi lên trong $2{,}5$ giây đầu.", "solve(R(245,10)-R(98,10)*x,x)[0]", "giây"),
  ],
  es=[
   L(r"Số dân của một thị trấn sau $t$ năm kể từ năm 2020 được ước tính bởi $N(t)=\dfrac{30t+20}{t+2}$ (nghìn người), $t\ge0$.<br>a) Tính số dân năm 2020 và năm 2025 (làm tròn đến hàng phần mười của nghìn người).<br>b) Chứng tỏ số dân luôn tăng nhưng không vượt quá $30$ nghìn người.<br>c) Tính tốc độ tăng dân số vào năm 2023.", r"a) $N(0)=10$ (nghìn người); $N(5)=\dfrac{170}{7}\approx24{,}3$ (nghìn người).<br>b) $N'(t)=\dfrac{30(t+2)-(30t+20)}{(t+2)^2}=\dfrac{40}{(t+2)^2} > 0$ nên số dân luôn tăng. Ta có $N(t)=30-\dfrac{40}{t+2} < 30$ với mọi $t\ge0$.<br>c) Năm 2023 ứng với $t=3$: $N'(3)=\dfrac{40}{25}=1{,}6$ (nghìn người/năm)."),
   L(r"Lợi nhuận (triệu đồng) của một cửa hàng khi chi $x$ triệu đồng quảng cáo mỗi tháng là $P(x)=-x^3+15x^2+72x+100$, $0\le x\le15$.<br>a) Tăng chi quảng cáo đến mức nào thì lợi nhuận còn tăng?<br>b) Lợi nhuận cực đại là bao nhiêu?", r"a) $P'(x)=-3x^2+30x+72=-3(x-12)(x+2)$. $P'(x) > 0$ khi $0\le x < 12$. Lợi nhuận còn tăng khi chi dưới $12$ triệu đồng.<br>b) $P(12)=-1728+2160+864+100=1396$ (triệu đồng).", "gt(-x**3+15*x**2+72*x+100,12)==1396"),
  ]),
]
