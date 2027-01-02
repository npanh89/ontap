# Toan 12 - Bai 11. Nguyen ham: phieu hoc tap va bo trac nghiem (ghep vao toan12_bai11.py)
from soan12 import *
KEY = "toan12-bai11"
PHIEU = [
 chon("dn", "Hoạt động 1. Nguyên hàm là gì?", r"Hàm số $F(x)$ là một nguyên hàm của $f(x)$ trên khoảng $K$ nếu $F'(x)=f(x)$ với mọi $x\in K$.",
  r"""a) Vì $(x^3)'=3x^2$ nên $x^3$ là một nguyên hàm của [[3x²|x⁴/4|x²]]
b) $x^3+5$ và $x^3-2$ [[cũng là|không là]] nguyên hàm của $3x^2$.
c) Hai nguyên hàm của cùng một hàm số trên $K$ hơn kém nhau một [[hằng số|hàm số bậc nhất|lũy thừa của x]]
d) Họ tất cả các nguyên hàm của $3x^2$ viết là [[x³ + C|x³|6x + C]]""",
  r"Ghi nhớ: $\I f(x)\dx=F(x)+C$. Viết thiếu $C$ là thiếu vô số nguyên hàm khác. Muốn kiểm tra kết quả, em lấy đạo hàm rồi so với $f(x)$.", P1),
 chon("bang", "Hoạt động 2. Bảng nguyên hàm", "Chọn nguyên hàm tương ứng (chưa kể hằng số $C$).",
  r"""a) $\I x^n\dx$ với $n\ne-1$: [[xⁿ⁺¹/(n + 1)|n·xⁿ⁻¹|xⁿ⁺¹]]
b) $\I\dfrac1x\dx$: [[ln|x||−1/x²|1/x²]]
c) $\I\cos x\dx$: [[sin x|−sin x|cos x]]
d) $\I\sin x\dx$: [[−cos x|cos x|sin x]]
e) $\I\dfrac{1}{\cos^2x}\dx$: [[tan x|−cot x|cot x]]
g) $\I\dfrac{1}{\sin^2x}\dx$: [[−cot x|tan x|cot x]]
h) $\I e^x\dx$: [[eˣ|x·eˣ⁻¹|eˣ⁺¹]]
i) $\I a^x\dx$ $(0 < a\ne1)$: [[aˣ/ln a|aˣ·ln a|aˣ⁺¹/(x + 1)]]""".replace("ln|x|", "ln(trị tuyệt đối của x)"),
  r"Mẹo nhớ dấu: nguyên hàm của $\sin x$ có dấu trừ, nguyên hàm của $\cos x$ không có dấu trừ (ngược với đạo hàm)."),
 chon("tc", "Hoạt động 3. Tính chất của nguyên hàm", r"Tìm $\I\left(6x^2-\dfrac4x\right)\dx$ bằng cách tách thành từng nguyên hàm.",
  r"""a) $\I6x^2\dx=6\I x^2\dx=$ [[2x³ + C|6x³ + C|12x + C]]
b) $\I\dfrac4x\dx$ có hệ số đứng trước $\ln|x|$ bằng [[4|1/4|−4]]
c) Khi ghép kết quả, số hằng số $C$ cần viết là [[một|hai|không cần]]""",
  r"Lưu ý: nguyên hàm của một tích <b>không</b> bằng tích hai nguyên hàm. Phải khai triển hoặc biến đổi trước."),
 viet("b1", "Bài 1. Tìm nguyên hàm", r"Tìm:<br>a) $\I(4x^3-6x+5)\dx$; &nbsp; b) $\I(3\cos x-2\sin x)\dx$; &nbsp; c) $\I\dfrac{x^2+3}{x}\dx$; &nbsp; d) $\I(x-1)(x+2)\dx$.",
  r"a) $x^4-3x^2+5x+C$.<br>b) $3\sin x+2\cos x+C$.<br>c) $\I\left(x+\dfrac3x\right)\dx=\dfrac{x^2}{2}+3\ln|x|+C$.<br>d) $\I(x^2+x-2)\dx=\dfrac{x^3}{3}+\dfrac{x^2}{2}-2x+C$.", P2),
 viet("b2", "Bài 2. Tìm nguyên hàm thỏa mãn điều kiện", r"Tìm nguyên hàm $F(x)$ của $f(x)=2x+e^x$ trên $\mathbb{R}$, biết $F(0)=4$.",
  r"$F(x)=x^2+e^x+C$. $F(0)=1+C=4\Rightarrow C=3$. Vậy $F(x)=x^2+e^x+3$."),
 viet("vd", "Bài 3. Cây trong vườn trường", r"Một cây giống cao $20$ cm lúc mới trồng. Sau $t$ tuần, cây tăng chiều cao với tốc độ $h'(t)=6-0{,}3t$ (cm/tuần), $0\le t\le20$.<br>a) Tìm hàm số $h(t)$ biểu thị chiều cao của cây.<br>b) Sau $10$ tuần cây cao bao nhiêu?",
  r"a) $h(t)=\I(6-0{,}3t)\dt=6t-0{,}15t^2+C$. Vì $h(0)=20$ nên $C=20$, $h(t)=20+6t-0{,}15t^2$.<br>b) $h(10)=20+60-15=65$ (cm).", P3),
]
TN = [
 bo("toan12-bai11-tn1", "Trắc nghiệm cơ bản", "Cơ bản", 35,
  mc=[
   C(r"Hàm số $F(x)$ là một nguyên hàm của $f(x)$ trên khoảng $K$ nếu với mọi $x\in K$ ta có", [r"$F'(x)=f(x)$", r"$f'(x)=F(x)$", r"$F'(x)=f'(x)$", r"$F(x)=f(x)+C$"], "Đây là định nghĩa nguyên hàm."),
   C(r"$\I 5x^4\dx$ bằng", ["$x^5+C$", "$20x^3+C$", "$5x^5+C$", r"$\dfrac{x^5}{5}+C$"], r"$5\cdot\dfrac{x^5}{5}+C=x^5+C$.", "x**5"),
   C(r"$\I\cos x\dx$ bằng", [r"$\sin x+C$", r"$-\sin x+C$", r"$\cos x+C$", r"$-\cos x+C$"], r"Vì $(\sin x)'=\cos x$.", "sin(x)"),
   C(r"$\I(2x+\sin x)\dx$ bằng", [r"$x^2-\cos x+C$", r"$x^2+\cos x+C$", r"$2-\cos x+C$", r"$2x^2-\cos x+C$"], r"$\I2x\dx=x^2+C$, $\I\sin x\dx=-\cos x+C$.", "x**2-cos(x)"),
   C(r"$\I e^x\dx$ bằng", ["$e^x+C$", r"$\dfrac{e^{x+1}}{x+1}+C$", "$xe^{x-1}+C$", "$e^{x+1}+C$"], r"Vì $(e^x)'=e^x$.", "exp(x)"),
   C(r"$\I3^x\dx$ bằng", [r"$\dfrac{3^x}{\ln3}+C$", r"$3^x\ln3+C$", r"$\dfrac{3^{x+1}}{x+1}+C$", "$3^x+C$"], r"$\I a^x\dx=\dfrac{a^x}{\ln a}+C$.", "3**x/log(3)"),
   C(r"Trên khoảng $(0;+\infty)$, $\I\dfrac{2}{x}\dx$ bằng", [r"$2\ln x+C$", r"$-\dfrac{2}{x^2}+C$", r"$\ln(2x)+C$", r"$\dfrac{\ln x}{2}+C$"], r"$2\I\dfrac1x\dx=2\ln x+C$ (vì $x > 0$). Lưu ý $(\ln 2x)'=\dfrac1x$.", "2*log(x)"),
   C(r"Hàm số nào sau đây là một nguyên hàm của $f(x)=\dfrac{1}{\cos^2x}$?", [r"$F(x)=\tan x+2$", r"$F(x)=-\cot x$", r"$F(x)=\cot x$", r"$F(x)=-\tan x$"], r"$(\tan x+2)'=\dfrac{1}{\cos^2x}$.", "diff(tan(x)+2,x).equals(1/cos(x)**2)"),
   C(r"Hàm số $F(x)=x^3-2x+1$ là một nguyên hàm của hàm số nào?", ["$f(x)=3x^2-2$", r"$f(x)=\dfrac{x^4}{4}-x^2+x$", "$f(x)=3x^2-2x$", "$f(x)=3x^2+1$"], r"$f(x)=F'(x)=3x^2-2$.", "diff(x**3-2*x+1,x)"),
   C(r"Khẳng định nào sau đây <b>sai</b>? (Các hàm số liên tục trên $K$.)", [r"$\I f(x)g(x)\dx=\I f(x)\dx\cdot\I g(x)\dx$", r"$\I kf(x)\dx=k\I f(x)\dx$ với $k\ne0$", r"$\I[f(x)+g(x)]\dx=\I f(x)\dx+\I g(x)\dx$", r"$\I f'(x)\dx=f(x)+C$"], r"Không có công thức nguyên hàm của tích như vậy. Ví dụ $f(x)=g(x)=x$: $\I x^2\dx=\dfrac{x^3}{3}+C$ khác $\left(\dfrac{x^2}{2}\right)^2$."),
   C(r"Trên khoảng $(0;+\infty)$, $\I\sqrt x\dx$ bằng", [r"$\dfrac23x\sqrt x+C$", r"$\dfrac{1}{2\sqrt x}+C$", r"$\dfrac32x\sqrt x+C$", r"$x\sqrt x+C$"], r"$\I x^{\frac12}\dx=\dfrac{x^{\frac32}}{\frac32}+C=\dfrac23x\sqrt x+C$.", "R(2,3)*x**R(3,2)"),
   C(r"Biết $F(x)$ là một nguyên hàm của $f(x)=2x$ và $F(1)=5$. Khi đó $F(x)$ là", ["$x^2+4$", "$x^2+5$", "$2x^2+3$", "$x^2-4$"], r"$F(x)=x^2+C$, $1+C=5\Rightarrow C=4$.", "x**2+4"),
  ],
  tf=[
   D(r"Cho hàm số $f(x)=3x^2-2x+4$.",
     T(r"$F(x)=x^3-x^2+4x$ là một nguyên hàm của $f(x)$.", True, r"$F'(x)=3x^2-2x+4$.", "diff(x**3-x**2+4*x,x)==3*x**2-2*x+4"),
     T(r"$G(x)=x^3-x^2+4x-100$ không là nguyên hàm của $f(x)$.", False, r"Đạo hàm của hằng số bằng $0$ nên $G'(x)=f(x)$."),
     T(r"$\I f(x)\dx=6x-2+C$.", False, r"$6x-2$ là đạo hàm của $f(x)$."),
     T(r"Nguyên hàm $F(x)$ thỏa mãn $F(1)=6$ có $F(0)=2$.", True, r"$F(x)=x^3-x^2+4x+C$, $F(1)=4+C=6\Rightarrow C=2=F(0)$.", "6-(1-1+4)==2")),
   D(r"Xét các nguyên hàm trên khoảng xác định của mỗi hàm số.",
     T(r"$\I\dfrac{1}{x^2}\dx=-\dfrac1x+C$.", True, r"$\left(-\dfrac1x\right)'=\dfrac{1}{x^2}$.", "diff(-1/x,x)==1/x**2"),
     T(r"$\I\dfrac{1}{\sin^2x}\dx=\cot x+C$.", False, r"$(\cot x)'=-\dfrac{1}{\sin^2x}$ nên kết quả đúng là $-\cot x+C$."),
     T(r"$\I 2^x\dx=\dfrac{2^{x+1}}{x+1}+C$.", False, r"$2^x$ là hàm số mũ, $\I2^x\dx=\dfrac{2^x}{\ln2}+C$."),
     T(r"$\I\left(e^x+\dfrac1x\right)\dx=e^x+\ln|x|+C$.", True, r"Tách thành hai nguyên hàm cơ bản.")),
  ],
  sa=[
   S(r"Cho $F(x)$ là nguyên hàm của $f(x)=6x^2+2$ với $F(0)=1$. Tính $F(2)$.", 21, r"$F(x)=2x^3+2x+1$, $F(2)=16+4+1=21$.", "I_(6*x**2+2,0,2)+1"),
   S(r"Biết $\I(ax+b)\dx=4x^2-3x+C$ với $a$, $b$ là hằng số. Tính $a+b$.", 5, r"$ax+b=(4x^2-3x)'=8x-3$ nên $a=8$, $b=-3$.", "8-3"),
   S(r"Cho $f'(x)=4x^3-1$ và $f(1)=3$. Tính $f(-1)$.", 5, r"$f(x)=x^4-x+C$; $f(1)=C=3$. $f(-1)=1+1+3=5$.", "3-I_(4*x**3-1,-1,1)"),
  ]),
 bo("toan12-bai11-tn2", "Trắc nghiệm vận dụng", "Nâng cao", 40,
  mc=[
   C(r"$\I\dfrac{x^2-4x+1}{x}\dx$ trên $(0;+\infty)$ bằng", [r"$\dfrac{x^2}{2}-4x+\ln x+C$", r"$\dfrac{x^2}{2}-4+\ln x+C$", r"$x^2-4x+\ln x+C$", r"$\dfrac{x^2}{2}-4x-\dfrac{1}{x^2}+C$"], r"Chia từng số hạng: $x-4+\dfrac1x$.", "x**2/2-4*x+log(x)"),
   C(r"$\I(x+2)^2\dx$ bằng", [r"$\dfrac{x^3}{3}+2x^2+4x+C$", r"$2x+4+C$", r"$\dfrac{x^3}{3}+4x+C$", r"$\dfrac{x^3}{3}+4x^2+4x+C$"], r"$(x+2)^2=x^2+4x+4$.", "x**3/3+2*x**2+4*x"),
   C(r"$\I\tan^2x\dx$ bằng", [r"$\tan x-x+C$", r"$\tan x+x+C$", r"$\dfrac{\tan^3x}{3}+C$", r"$\cot x-x+C$"], r"$\tan^2x=\dfrac{1}{\cos^2x}-1$.", "diff(tan(x)-x,x).equals(tan(x)**2)"),
   C(r"$\I2\sin^2\dfrac x2\dx$ bằng", [r"$x-\sin x+C$", r"$x+\sin x+C$", r"$x-\cos x+C$", r"$1-\sin x+C$"], r"$2\sin^2\dfrac x2=1-\cos x$.", "x-sin(x)"),
   C(r"$\I\dfrac{e^{2x}-4}{e^x-2}\dx$ (với $x\ne\ln 2$) bằng", ["$e^x+2x+C$", "$e^x-2x+C$", "$e^x+2+C$", "$e^{2x}+2x+C$"], r"$\dfrac{(e^x-2)(e^x+2)}{e^x-2}=e^x+2$.", "exp(x)+2*x"),
   C(r"Biết $f'(x)=\dfrac{1}{x}$ với mọi $x > 0$ và $f(1)=2$. Giá trị $f(e^2)$ bằng", ["$4$", "$2$", "$e^2+2$", "$3$"], r"$f(x)=\ln x+2$ nên $f(e^2)=4$.", "log(exp(2))+2"),
   C(r"Một vật chuyển động với vận tốc $v(t)=3t^2+2t$ (m/s). Quãng đường vật đi được từ $t=0$ đến $t=4$ giây là", ["$80$ m", "$56$ m", "$64$ m", "$26$ m"], r"$s(t)=t^3+t^2+C$, quãng đường bằng $s(4)-s(0)=64+16=80$ (m).", "I_(3*x**2+2*x,0,4)"),
   C(r"Đồ thị hàm số $y=f(x)$ đi qua điểm $M(0;3)$ và có hệ số góc tiếp tuyến tại điểm có hoành độ $x$ là $2x-4$. Giá trị nhỏ nhất của $f(x)$ bằng", ["$-1$", "$3$", "$2$", "$-4$"], r"$f(x)=x^2-4x+3=(x-2)^2-1$.", "-1"),
  ],
  tf=[
   D(r"Một bể đang chứa $200$ lít nước thì người ta mở vòi xả. Sau $t$ phút, lượng nước trong bể thay đổi với tốc độ $V'(t)=-20+t$ (lít/phút), $0\le t\le20$.",
     T(r"$V(t)=\dfrac{t^2}{2}-20t+C$ với $C$ là hằng số.", True, r"Nguyên hàm của $t-20$."),
     T(r"$C=0$.", False, r"$V(0)=200$ nên $C=200$."),
     T(r"Sau $10$ phút trong bể còn $50$ lít nước.", True, r"$V(10)=50-200+200=50$.", "50-200+200==50"),
     T(r"Sau $20$ phút bể cạn hết nước.", True, r"$V(20)=200-400+200=0$.", "200-400+200==0")),
   D(r"Cho $F(x)$ là một nguyên hàm của $f(x)=\sin x+\cos x$ trên $\mathbb{R}$ và $F(0)=1$.",
     T(r"$F(x)=\sin x-\cos x+C$ với $C$ là hằng số.", True, r"$(\sin x-\cos x)'=\cos x+\sin x$."),
     T(r"$C=1$.", False, r"$F(0)=-1+C=1\Rightarrow C=2$."),
     T(r"$F\left(\dfrac\pi2\right)=3$.", True, r"$1-0+2=3$.", "I_(sin(x)+cos(x),0,pi/2)+1==3"),
     T(r"$F(\pi)=F(0)$.", False, r"$F(\pi)=0+1+2=3\ne1$.", "I_(sin(x)+cos(x),0,pi)==0")),
  ],
  sa=[
   S(r"Một quả bóng được ném thẳng đứng lên từ độ cao $2$ m với vận tốc $v(t)=14-10t$ (m/s). Độ cao lớn nhất của quả bóng so với mặt đất là bao nhiêu mét?", 11.8, r"$h(t)=14t-5t^2+2$. $v(t)=0\Leftrightarrow t=1{,}4$. $h(1{,}4)=19{,}6-9{,}8+2=11{,}8$ (m).", "I_(14-10*x,0,R(7,5))+2", "m"),
   S(r"Doanh thu biên của một cửa hàng khi bán $x$ sản phẩm là $R'(x)=300-4x$ (nghìn đồng/sản phẩm), $R(0)=0$. Tính doanh thu khi bán $50$ sản phẩm (nghìn đồng).", 10000, r"$R(x)=300x-2x^2$, $R(50)=15000-5000=10000$.", "I_(300-4*x,0,50)", "nghìn đồng"),
   S(r"Cho $F(x)=(ax+b)e^x$ là một nguyên hàm của $f(x)=(3x+5)e^x$ trên $\mathbb{R}$. Tính $a\cdot b$.", 6, r"$F'(x)=(ax+a+b)e^x$ nên $a=3$, $a+b=5\Rightarrow b=2$, $ab=6$.", "6 if simplify(diff((3*x+2)*exp(x),x)-(3*x+5)*exp(x))==0 else 0"),
  ]),
]
BAI_TAP = TN
