# Toan 11 (KNTT, tap 2) - Bai 20. Ham so mu va ham so logarit: phieu hoc tap + bai tap
from t11 import *
import math, hinh
KEY = "toan11-bai20"
M1 = hinh.truc([(lambda x: 2**x, -3, 1.9), (lambda x: .5**x, -1.9, 3)], (-3, 3), (-1, 4), nhan=[(1.95, 3, "y = 2ˣ"), (-3, 1.8, "y = (1/2)ˣ")], dac=[(0, 1)])
M2 = hinh.truc([(lambda x: math.log2(x), .13, 5), (lambda x: -math.log2(x), .13, 5)], (-1, 5), (-3, 3), nhan=[(3.2, 2.4, "y = log₂x"), (3, -2.5, "y = log½x")], dac=[(1, 0)])
M3 = hinh.truc([(lambda x: 3**x, -3, 1.2)], (-3, 2), (-1, 4), dac=[(0, 1), (1, 3)])
PHIEU = [
 chon("mu", "Hoạt động 1. Hàm số mũ", r"Hàm số $y=a^x$ ($a>0$, $a\ne1$) gọi là hàm số mũ cơ số $a$. Quan sát đồ thị hai hàm số $y=2^x$ và $y=\left(\dfrac12\right)^x$." + M1, r"""
  a) Tập xác định của hàm số $y=a^x$ là [[ℝ|(0; +∞)|ℝ \ {0}]], tập giá trị là [[(0; +∞)|ℝ|[0; +∞)]].
  b) Hàm số $y=2^x$ [[đồng biến|nghịch biến]] trên $\mathbb R$ vì cơ số $2>1$; hàm số $y=\left(\dfrac12\right)^x$ [[nghịch biến|đồng biến]] trên $\mathbb R$ vì $0<\dfrac12<1$.
  c) Cả hai đồ thị cùng đi qua điểm [[(0; 1)|(1; 0)|(0; 0)]] và luôn nằm [[phía trên trục hoành|phía dưới trục hoành|bên phải trục tung]].
  d) Hàm số nào sau đây là hàm số mũ? [[y = (√3)ˣ|y = x³|y = (−3)ˣ]]""", phan=I),
 chon("log", "Hoạt động 2. Hàm số lôgarit", r"Hàm số $y=\log_ax$ ($a>0$, $a\ne1$) gọi là hàm số lôgarit cơ số $a$. Quan sát đồ thị hai hàm số $y=\log_2x$ và $y=\log_{\frac12}x$." + M2, r"""
  a) Tập xác định của hàm số $y=\log_ax$ là [[(0; +∞)|ℝ|[0; +∞)]], tập giá trị là [[ℝ|(0; +∞)|[0; +∞)]].
  b) Hàm số $y=\log_2x$ [[đồng biến|nghịch biến]] trên $(0;+\infty)$; hàm số $y=\log_{\frac12}x$ [[nghịch biến|đồng biến]] trên $(0;+\infty)$.
  c) Cả hai đồ thị cùng đi qua điểm [[(1; 0)|(0; 1)|(1; 1)]] và luôn nằm [[bên phải trục tung|phía trên trục hoành|bên trái trục tung]]."""),
 chon("txd", "Hoạt động 3. Tìm tập xác định", r"Nhớ: $\log_af(x)$ có nghĩa khi $f(x)>0$.", r"""
  a) $y=\log_3(x-2)$ => [[(2; +∞)|[2; +∞)|(−∞; 2)]]
  b) $y=\ln(5-x)$ => [[(−∞; 5)|(5; +∞)|(−∞; 5]]]
  c) $y=7^{x-1}$ => [[ℝ|(1; +∞)|(0; +∞)]]
  d) $y=\log(x^2-4)$ => [[(−∞; −2) ∪ (2; +∞)|(−2; 2)|(2; +∞)]]"""),
 viet("b1", "Bài 1. So sánh", r"Không dùng máy tính cầm tay, hãy so sánh:<br>a) $1,3^{2,1}$ và $1,3^{2,5}$; &nbsp; b) $\log_{0,4}3$ và $\log_{0,4}5$; &nbsp; c) $\log_37$ và $\log_73$.",
      r"a) Cơ số $1,3>1$, hàm số đồng biến, $2,1<2,5$ nên $1,3^{2,1}<1,3^{2,5}$.<br>b) Cơ số $0<0,4<1$, hàm số nghịch biến, $3<5$ nên $\log_{0,4}3>\log_{0,4}5$.<br>c) $\log_37>\log_33=1$ còn $\log_73<\log_77=1$ nên $\log_37>\log_73$.", phan=II),
 viet("b2", "Bài 2. Vẽ đồ thị", r"Lập bảng giá trị của hàm số $y=3^x$ tại $x=-1$; $0$; $1$ rồi vẽ đồ thị ra giấy. Em ghi lại bảng giá trị và nhận xét về đồ thị.",
      r"Tại $x=-1$; $0$; $1$ hàm số có giá trị lần lượt là $\dfrac13$; $1$; $3$.<br>Đồ thị đi lên từ trái sang phải, đi qua $(0;1)$, $(1;3)$, nằm phía trên trục hoành." + M3),
 viet("vd", "Bài 3. Dân số", r"Giả sử dân số một tỉnh (triệu người) sau $t$ năm kể từ năm 2025 được ước tính bởi $P(t)=2\cdot e^{0,01t}$.<br>a) Dân số năm 2025 là bao nhiêu?<br>b) Ước tính dân số năm 2035 (làm tròn đến hàng phần trăm của triệu người).<br>c) Dân số tăng hay giảm theo thời gian? Vì sao?",
      r"a) $P(0)=2$ (triệu người).<br>b) $P(10)=2e^{0,1}\approx2,21$ (triệu người).<br>c) Dân số tăng, vì $e^{0,01}>1$ nên hàm số $y=(e^{0,01})^t$ đồng biến.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 45, mc=[
  C(r"Hàm số nào sau đây là hàm số mũ?", r"$y=5^x$", [r"$y=x^5$", r"$y=\log_5x$", r"$y=(-5)^x$"], r"Hàm số mũ có dạng $y=a^x$ với $a>0$, $a\ne1$."),
  C(r"Hàm số nào sau đây là hàm số lôgarit?", r"$y=\ln x$", [r"$y=e^x$", r"$y=x\ln2$", r"$y=\log_x3$"], r"$y=\ln x=\log_ex$ có dạng $y=\log_ax$ với $a=e$."),
  C(r"Tập xác định của hàm số $y=4^x$ là", r"$\mathbb R$", [r"$(0;+\infty)$", r"$[0;+\infty)$", r"$\mathbb R\setminus\{0\}$"], r"Hàm số mũ xác định với mọi $x$."),
  C(r"Tập giá trị của hàm số $y=4^x$ là", r"$(0;+\infty)$", [r"$\mathbb R$", r"$[0;+\infty)$", r"$(1;+\infty)$"], r"$4^x>0$ với mọi $x$ và nhận mọi giá trị dương."),
  C(r"Tập xác định của hàm số $y=\log_2x$ là", r"$(0;+\infty)$", [r"$\mathbb R$", r"$[0;+\infty)$", r"$(-\infty;0)$"], r"Lôgarit chỉ có nghĩa với số dương."),
  C(r"Tập xác định của hàm số $y=\log_5(x+3)$ là", r"$(-3;+\infty)$", [r"$(3;+\infty)$", r"$[-3;+\infty)$", r"$(-\infty;-3)$"], r"$x+3>0\iff x>-3$."),
  C(r"Hàm số nào đồng biến trên $\mathbb R$?", r"$y=\left(\dfrac53\right)^x$", [r"$y=\left(\dfrac23\right)^x$", r"$y=0,7^x$", r"$y=\left(\dfrac1e\right)^x$"], r"$\dfrac53>1$, ba cơ số còn lại nhỏ hơn 1."),
  C(r"Hàm số nào nghịch biến trên $(0;+\infty)$?", r"$y=\log_{0,3}x$", [r"$y=\log_3x$", r"$y=\ln x$", r"$y=\log x$"], r"Cơ số $0<0,3<1$ nên hàm số nghịch biến."),
  C(r"Đồ thị hàm số $y=a^x$ ($a>0$, $a\ne1$) luôn đi qua điểm", "$(0;1)$", ["$(1;0)$", "$(0;0)$", "$(1;1)$"], r"$a^0=1$."),
  C(r"Đồ thị hàm số $y=\log_ax$ ($a>0$, $a\ne1$) luôn đi qua điểm", "$(1;0)$", ["$(0;1)$", "$(0;0)$", "$(a;0)$"], r"$\log_a1=0$."),
  C(r"Đường cong trong hình là đồ thị của hàm số nào?" + M3, r"$y=3^x$", [r"$y=\log_3x$", r"$y=\left(\dfrac13\right)^x$", r"$y=2^x$"], r"Đồ thị đi qua $(0;1)$ và $(1;3)$, đi lên từ trái sang phải."),
  C(r"Khẳng định nào sau đây đúng?", r"$0,2^3<0,2^2$", [r"$0,2^3>0,2^2$", r"$2^{-3}>2^{-2}$", r"$1,1^{5}<1,1^{4}$"], r"Cơ số $0,2<1$ nên số mũ lớn hơn cho lũy thừa nhỏ hơn."),
  C(r"Khẳng định nào sau đây đúng?", r"$\log_25<\log_27$", [r"$\log_25>\log_27$", r"$\log_{0,5}5<\log_{0,5}7$", r"$\ln2<\ln1$"], r"Cơ số $2>1$ nên hàm số $y=\log_2x$ đồng biến."),
  C(r"Cho $f(x)=2^x$. Giá trị của $f(3)+f(-1)$ là", r"$\dfrac{17}2$", ["$6$", "$4$", r"$\dfrac{15}2$"], r"$8+\dfrac12=\dfrac{17}2$."),
 ], tf=[
  F(r"Cho hàm số $y=\left(\dfrac14\right)^x$.", (r"Hàm số nghịch biến trên $\mathbb R$.", 1, r"Cơ số nhỏ hơn 1."), (r"Đồ thị hàm số cắt trục tung tại điểm $(0;1)$.", 1, r"$y(0)=1$."), (r"Đồ thị hàm số cắt trục hoành tại một điểm.", 0, r"$\left(\dfrac14\right)^x>0$ với mọi $x$ nên đồ thị không cắt trục hoành."), (r"Khi $x=-2$ thì $y=\dfrac1{16}$.", 0, r"$\left(\dfrac14\right)^{-2}=16$.")),
  F(r"Cho hàm số $y=\log_3x$.", (r"Tập xác định là $\mathbb R$.", 0, r"Tập xác định là $(0;+\infty)$."), (r"Tập giá trị là $\mathbb R$.", 1, r"Hàm số lôgarit có tập giá trị $\mathbb R$."), (r"Đồ thị đi qua điểm $(9;2)$.", 1, r"$\log_39=2$."), (r"Với $0<x<1$ thì $y>0$.", 0, r"Hàm số đồng biến nên $\log_3x<\log_31=0$.")),
 ], sa=[
  S(r"Đồ thị hàm số $y=a^x$ đi qua điểm $(2;49)$. Tìm $a$.", 7, r"$a^2=49$, $a>0$ nên $a=7$."),
  S(r"Đồ thị hàm số $y=\log_ax$ đi qua điểm $(8;3)$. Tìm $a$.", 2, r"$\log_a8=3\iff a^3=8\iff a=2$."),
  S(r"Cho $f(x)=\log_2(x+1)$. Tính $f(15)$.", 4, r"$\log_216=4$."),
  S(r"Tập xác định của hàm số $y=\ln(9-x^2)$ chứa bao nhiêu số nguyên?", 5, r"$9-x^2>0\iff-3<x<3$. Các số nguyên: $-2;-1;0;1;2$."),
 ], es=[
  E(r"Tìm tập xác định của các hàm số:<br>a) $y=\log_2(3x-6)$; &nbsp; b) $y=\log_{0,5}(4-2x)$; &nbsp; c) $y=\ln(x^2-5x+6)$.", r"a) $3x-6>0\iff x>2$: $(2;+\infty)$.<br>b) $4-2x>0\iff x<2$: $(-\infty;2)$.<br>c) $x^2-5x+6>0\iff x<2$ hoặc $x>3$: $(-\infty;2)\cup(3;+\infty)$."),
  E(r"Không dùng máy tính cầm tay, so sánh:<br>a) $0,8^{\sqrt3}$ và $0,8^{2}$; &nbsp; b) $\log_{1,2}5$ và $\log_{1,2}4,9$; &nbsp; c) $\log_{0,2}0,3$ và $0$.", r"a) $\sqrt3<2$, cơ số $0,8<1$ nên $0,8^{\sqrt3}>0,8^2$.<br>b) $5>4,9$, cơ số $1,2>1$ nên $\log_{1,2}5>\log_{1,2}4,9$.<br>c) $0,3<1$, cơ số $0,2<1$ nên $\log_{0,2}0,3>\log_{0,2}1=0$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Tập xác định của hàm số $y=\log_2(x^2-3x)$ là", r"$(-\infty;0)\cup(3;+\infty)$", [r"$(0;3)$", r"$(3;+\infty)$", r"$\mathbb R\setminus\{0;3\}$"], r"$x^2-3x>0\iff x<0$ hoặc $x>3$."),
  C(r"Tập xác định của hàm số $y=\log_3\dfrac{x-1}{4-x}$ là", "$(1;4)$", [r"$(-\infty;1)\cup(4;+\infty)$", "$[1;4)$", r"$(4;+\infty)$"], r"$\dfrac{x-1}{4-x}>0\iff1<x<4$."),
  C(r"Hàm số $y=(a-2)^x$ đồng biến trên $\mathbb R$ khi", "$a>3$", ["$a>2$", "$2<a<3$", "$a>1$"], r"$a-2>1\iff a>3$."),
  C(r"Hàm số $y=\log_{a-1}x$ nghịch biến trên $(0;+\infty)$ khi", "$1<a<2$", ["$0<a<1$", "$a<2$", "$a>2$"], r"$0<a-1<1\iff1<a<2$."),
  C(r"Đồ thị hàm số $y=2^x$ và đồ thị hàm số $y=\left(\dfrac12\right)^x$ đối xứng với nhau qua", "trục tung", ["trục hoành", "đường thẳng $y=x$", "gốc tọa độ"], r"$\left(\dfrac12\right)^x=2^{-x}$: thay $x$ bởi $-x$ nên đối xứng qua trục tung."),
  C(r"Đồ thị hàm số $y=3^x$ và đồ thị hàm số $y=\log_3x$ đối xứng với nhau qua", "đường thẳng $y=x$", ["trục tung", "trục hoành", "đường thẳng $y=-x$"], r"Điểm $(u;v)$ thuộc đồ thị $y=3^x$ khi và chỉ khi $(v;u)$ thuộc đồ thị $y=\log_3x$."),
  C(r"Giá trị lớn nhất của hàm số $y=\left(\dfrac12\right)^x$ trên đoạn $[-2;1]$ là", "$4$", [r"$\dfrac12$", "$2$", r"$\dfrac14$"], r"Hàm số nghịch biến nên lớn nhất tại $x=-2$: $y=4$."),
  C(r"Cho $a=\log_32$, $b=\log_23$, $c=\log_2\dfrac13$. Khẳng định nào đúng?", "$c<a<b$", ["$a<b<c$", "$c<b<a$", "$a<c<b$"], r"$c<0$; $0<a<1$; $b>1$."),
  C(r"Số nào sau đây lớn hơn 1?", r"$0,6^{-2}$", [r"$0,6^{2}$", r"$1,5^{-0,1}$", r"$\left(\dfrac23\right)^{0,5}$"], r"$0,6^{-2}>0,6^0=1$ vì cơ số nhỏ hơn 1 và $-2<0$."),
  C(r"Với $0<x<1$, khẳng định nào đúng?", r"$\log_{0,5}x>0$", [r"$\log_2x>0$", r"$2^x<1$", r"$0,5^x>1$"], r"Cơ số $0,5<1$ và $x<1$ nên $\log_{0,5}x>\log_{0,5}1=0$."),
 ], tf=[
  F(r"Cho hàm số $f(x)=\log_2(x-1)$.", (r"Tập xác định của hàm số là $(1;+\infty)$.", 1, r"$x-1>0$."), (r"Hàm số đồng biến trên tập xác định.", 1, r"Khi $x$ tăng thì $x-1$ tăng và cơ số $2>1$."), (r"$f(x)=0$ khi $x=1$.", 0, r"$f(x)=0\iff x-1=1\iff x=2$."), (r"$f(x)>3$ khi $x>9$.", 1, r"$x-1>8\iff x>9$.")),
  F(r"Cho đồ thị hai hàm số $y=a^x$ và $y=b^x$, trong đó $y=a^x$ đi lên, $y=b^x$ đi xuống từ trái sang phải.", (r"$a>1$.", 1, r"Hàm số $y=a^x$ đồng biến."), (r"$b<0$.", 0, r"$0<b<1$."), (r"Hai đồ thị cắt nhau tại điểm $(0;1)$.", 1, r"$a^0=b^0=1$."), (r"$a^2<b^2$.", 0, r"$a>1>b>0$ nên $a^2>b^2$.")),
 ], sa=[
  S(r"Tìm số nguyên lớn nhất thuộc tập xác định của hàm số $y=\log_{0,5}(7-2x)$.", 3, r"$7-2x>0\iff x<3,5$."),
  S(r"Giá trị nhỏ nhất của hàm số $y=\log_2x$ trên đoạn $\left[\dfrac18;4\right]$ là bao nhiêu?", -3, r"Hàm số đồng biến, nhỏ nhất tại $x=\dfrac18$: $y=-3$."),
  S(r"Tổng giá trị lớn nhất và giá trị nhỏ nhất của hàm số $y=3^x$ trên đoạn $[0;2]$ là bao nhiêu?", 10, r"$3^2+3^0=10$."),
  S(r"Hàm số $y=\log_{2m-5}x$ nghịch biến trên $(0;+\infty)$ khi $m\in(a;b)$. Tính $a+b$.", 5.5, r"$0<2m-5<1\iff\dfrac52<m<3$. Tổng là $5,5$."),
 ], es=[
  E(r"Tìm tập xác định của các hàm số:<br>a) $y=\sqrt{2^x-1}$; &nbsp; b) $y=\log_2(x+2)+\log_2(5-x)$; &nbsp; c) $y=\dfrac1{\ln x-1}$.", r"a) $2^x\ge1=2^0\iff x\ge0$: $[0;+\infty)$.<br>b) $x+2>0$ và $5-x>0$: $(-2;5)$.<br>c) $x>0$ và $\ln x\ne1$: $(0;+\infty)\setminus\{e\}$."),
  E(r"Sắp xếp theo thứ tự tăng dần: $\log_{0,5}3$; $\;2^{0,3}$; $\;0,5^{0,3}$; $\;\log_34$; biết $2^{0,3}<\log_34$.", r"$\log_{0,5}3<0$; $0<0,5^{0,3}<1$; $2^{0,3}>1$ và $\log_34>1$.<br>Vậy $\log_{0,5}3<0,5^{0,3}<2^{0,3}<\log_34$."),
  E(r"Cho hàm số $f(x)=\dfrac{4^x}{4^x+2}$.<br>a) Chứng minh $f(x)+f(1-x)=1$.<br>b) Tính $f\left(\dfrac1{10}\right)+f\left(\dfrac2{10}\right)+\ldots+f\left(\dfrac9{10}\right)$.", r"a) $f(1-x)=\dfrac{4^{1-x}}{4^{1-x}+2}=\dfrac4{4+2\cdot4^x}=\dfrac2{4^x+2}$. Cộng lại được $\dfrac{4^x+2}{4^x+2}=1$.<br>b) Có 4 cặp có tổng bằng 1 và $f\left(\dfrac5{10}\right)=\dfrac2{2+2}=\dfrac12$. Tổng là $4,5$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
  C(r"Một chất phóng xạ có khối lượng sau $t$ năm là $m(t)=100\cdot\left(\dfrac12\right)^{\frac t{30}}$ (gam). Sau 60 năm khối lượng còn lại là", "25 gam", ["50 gam", "12,5 gam", "0 gam"], r"$100\cdot\left(\dfrac12\right)^2=25$."),
  C(r"Áp suất khí quyển ở độ cao $h$ (km) so với mực nước biển là $p(h)=101,3\cdot e^{-0,12h}$ (kPa). Khi độ cao tăng thì áp suất", "giảm", ["tăng", "không đổi", "giảm rồi tăng"], r"$e^{-0,12}<1$ nên hàm số nghịch biến."),
  C(r"Tìm tất cả giá trị của $m$ để hàm số $y=\log(x^2-4x+m)$ có tập xác định là $\mathbb R$.", "$m>4$", [r"$m\ge4$", "$m<4$", "$m>0$"], r"$\Delta'=4-m<0\iff m>4$."),
  C(r"Giá trị lớn nhất của hàm số $y=2^{-x^2+2x+1}$ là", "$4$", ["$2$", "$8$", "$1$"], r"$-x^2+2x+1=2-(x-1)^2\le2$ nên $y\le2^2=4$."),
 ], tf=[
  F(r"Một ly cà phê có nhiệt độ sau $t$ phút là $T(t)=25+60\cdot e^{-0,05t}$ (°C).", (r"Nhiệt độ ban đầu của ly cà phê là 85 °C.", 1, r"$T(0)=25+60=85$."), (r"Nhiệt độ ly cà phê giảm dần theo thời gian.", 1, r"$e^{-0,05t}$ giảm khi $t$ tăng."), (r"Sau 20 phút, nhiệt độ ly cà phê khoảng 47 °C.", 1, r"$25+60e^{-1}\approx47,1$."), (r"Đến một lúc nào đó ly cà phê nguội xuống còn 20 °C.", 0, r"$60e^{-0,05t}>0$ nên $T(t)>25$ với mọi $t$.")),
 ], sa=[
  S(r"Số lượng vi khuẩn sau $t$ giờ là $N(t)=500\cdot3^{\frac t4}$. Sau 8 giờ có bao nhiêu con vi khuẩn?", 4500, r"$500\cdot3^2=4500$.", "con"),
  S(r"Bác An gửi 300 triệu đồng, lãi kép 5,5%/năm, số tiền sau $n$ năm là $300\cdot1,055^n$ (triệu đồng). Sau 4 năm bác An có bao nhiêu triệu đồng (làm tròn đến hàng đơn vị)?", 372, r"$300\cdot1,055^4\approx371,6$, làm tròn được 372.", "triệu đồng"),
  S(r"Tỉ lệ học sinh nhớ bài sau $t$ tháng là $M(t)=80-15\ln(t+1)$ (%). Sau 6 tháng, tỉ lệ này là bao nhiêu phần trăm (làm tròn đến hàng đơn vị)?", 51, r"$80-15\ln7\approx50,8$.", "%"),
  S(r"Một ô tô giá 800 triệu đồng, mỗi năm giảm 15% giá trị so với năm trước. Sau 3 năm xe còn bao nhiêu triệu đồng (làm tròn đến hàng đơn vị)?", 491, r"$800\cdot0,85^3=491,3$.", "triệu đồng"),
  S(r"Áp suất khí quyển ở độ cao $h$ (km) là $p(h)=101,3\cdot e^{-0,12h}$ (kPa). Ở đỉnh núi cao 3 km, áp suất là bao nhiêu kPa (làm tròn đến hàng đơn vị)?", 71, r"$101,3\cdot e^{-0,36}\approx70,7$.", "kPa"),
 ], es=[
  E(r"Cường độ ánh sáng ở độ sâu $x$ (mét) dưới mặt hồ là $I(x)=I_0\cdot0,8^x$, với $I_0$ là cường độ tại mặt nước.<br>a) Ở độ sâu 1 m, cường độ ánh sáng bằng bao nhiêu phần trăm so với mặt nước?<br>b) Ở độ sâu 5 m, cường độ ánh sáng còn bao nhiêu phần trăm (làm tròn đến hàng đơn vị)?<br>c) Giải thích vì sao càng xuống sâu càng tối.", r"a) $0,8^1=80\%$.<br>b) $0,8^5\approx0,328$, tức khoảng $33\%$.<br>c) Hàm số $y=0,8^x$ nghịch biến vì $0<0,8<1$, nên $x$ tăng thì $I(x)$ giảm."),
  E(r"Cho hàm số mũ $y=(m-1)^x$ với $m>1$, $m\ne2$.<br>a) Tìm $m$ để hàm số đồng biến trên $\mathbb R$; nghịch biến trên $\mathbb R$.<br>b) Tìm $m$ để đồ thị hàm số đi qua điểm $(2;9)$. Khi đó hàm số đồng biến hay nghịch biến?", r"a) Đồng biến khi $m-1>1\iff m>2$. Nghịch biến khi $0<m-1<1\iff1<m<2$.<br>b) $(m-1)^2=9$ và $m-1>0$ nên $m-1=3\iff m=4$. Hàm số $y=3^x$ đồng biến."),
  E(r"Cho hàm số $y=\log_2x$. Trên đồ thị lấy hai điểm $A$, $B$ có hoành độ lần lượt là $2$ và $8$.<br>a) Tìm tọa độ $A$, $B$ và trung điểm $I$ của $AB$.<br>b) Điểm $I$ nằm phía trên hay phía dưới đồ thị?", r"a) $A(2;1)$, $B(8;3)$, $I(5;2)$.<br>b) Điểm trên đồ thị có hoành độ 5 có tung độ $\log_25>\log_24=2$. Vậy $I$ nằm phía dưới đồ thị."),
  E(r"Hai ngân hàng nhận tiền gửi theo lãi kép. Ngân hàng A: lãi suất 6%/năm, kì hạn 1 năm. Ngân hàng B: lãi suất 5,9%/năm, kì hạn 1 tháng (mỗi tháng được $\dfrac{5,9\%}{12}$). Gửi 100 triệu đồng trong 1 năm thì gửi ngân hàng nào lợi hơn?", r"Ngân hàng A: $100\cdot1,06=106$ (triệu đồng).<br>Ngân hàng B: $100\left(1+\dfrac{0,059}{12}\right)^{12}\approx106,06$ (triệu đồng).<br>Gửi ngân hàng B lợi hơn khoảng 62 nghìn đồng."),
 ]),
]
