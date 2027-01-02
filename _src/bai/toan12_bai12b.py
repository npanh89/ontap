# Toan 12 - Bai 12. Tich phan: bo trac nghiem (ghep vao toan12_bai12.py)
from soan12 import *
from ve12 import dothi
PHIEU = []
H = dothi([(lambda x: x + 1, -1.5, 2), (lambda x: 3, 2, 4), (lambda x: 3 - 3*(x - 4)/2, 4, 6.3)], (-1.8, 6.6), (-1, 3.6), nhanx=[(-1, "−1"), (2, "2"), (4, "4"), (6, "6")], nhany=[(1, "1"), (3, "3")], dut=[((2, 0), (2, 3)), ((0, 3), (2, 3)), ((4, 0), (4, 3))])
TN = [
 bo("toan12-bai12-tn1", "Trắc nghiệm cơ bản", "Cơ bản", 35,
  mc=[
   C(r"Cho $F(x)$ là một nguyên hàm của $f(x)$ trên đoạn $[a;b]$. Khẳng định nào đúng?", [r"$\I_a^bf(x)\dx=F(b)-F(a)$", r"$\I_a^bf(x)\dx=F(a)-F(b)$", r"$\I_a^bf(x)\dx=F(a)+F(b)$", r"$\I_a^bf(x)\dx=f(b)-f(a)$"], "Định nghĩa tích phân: lấy giá trị ở cận trên trừ giá trị ở cận dưới."),
   C(r"$\I_0^2(2x+1)\dx$ bằng", ["$6$", "$5$", "$4$", "$2$"], r"$(x^2+x)\Big|_0^2=6$.", "I_(2*x+1,0,2)"),
   C(r"$\I_1^3\dfrac1x\dx$ bằng", [r"$\ln3$", r"$\ln2$", r"$\dfrac23$", r"$-\dfrac89$"], r"$\ln|x|\,\Big|_1^3=\ln3$.", "I_(1/x,1,3)"),
   C(r"$\I_0^{\frac\pi2}\sin x\dx$ bằng", ["$1$", "$-1$", "$0$", r"$\dfrac\pi2$"], r"$-\cos x\Big|_0^{\frac\pi2}=0+1=1$.", "I_(sin(x),0,pi/2)"),
   C(r"Cho $\I_1^5f(x)\dx=8$. Giá trị $\I_5^1f(x)\dx$ bằng", ["$-8$", "$8$", "$0$", r"$\dfrac18$"], "Đổi cận thì đổi dấu.", "-8"),
   C(r"Cho $\I_0^3f(x)\dx=4$ và $\I_0^3g(x)\dx=-1$. Giá trị $\I_0^3[f(x)-2g(x)]\dx$ bằng", ["$6$", "$2$", "$5$", "$3$"], r"$4-2\cdot(-1)=6$.", "4+2"),
   C(r"Cho $\I_0^2f(x)\dx=3$ và $\I_2^6f(x)\dx=-7$. Giá trị $\I_0^6f(x)\dx$ bằng", ["$-4$", "$10$", "$-10$", "$4$"], r"$3+(-7)=-4$.", "3-7"),
   C(r"Cho $f(x)$ có đạo hàm liên tục trên $[1;4]$, $f(1)=2$, $f(4)=9$. Giá trị $\I_1^4f'(x)\dx$ bằng", ["$7$", "$11$", "$-7$", "$18$"], r"$f(4)-f(1)=7$.", "9-2"),
   C(r"$\I_0^{\ln2}e^x\dx$ bằng", ["$1$", "$2$", r"$\ln2$", "$3$"], r"$e^{\ln2}-e^0=2-1=1$.", "I_(exp(x),0,log(2))"),
   C(r"Cho $\I_0^2f(x)\dx=5$. Giá trị $\I_0^2[f(x)+3]\dx$ bằng", ["$11$", "$8$", "$5$", "$13$"], r"$5+3x\Big|_0^2=5+6=11$. Lỗi hay gặp là cộng luôn $3$.", "5+I_(3+0*x,0,2)"),
   C(r"Tích phân $\I_{-2}^2\sqrt{4-x^2}\dx$ có giá trị bằng", [r"$2\pi$", r"$4\pi$", r"$\pi$", "$8$"], r"Là diện tích nửa hình tròn bán kính $2$: $\dfrac12\pi\cdot4=2\pi$.", "I_(sqrt(4-x**2),-2,2)"),
   C(r"$\I_0^1(3x^2-e^x)\dx$ bằng", ["$2-e$", "$e-2$", "$1-e$", "$-e$"], r"$(x^3-e^x)\Big|_0^1=(1-e)-(0-1)=2-e$.", "I_(3*x**2-exp(x),0,1)"),
  ],
  tf=[
   D(r"Cho $\I_0^4f(x)\dx=10$ và $\I_0^1f(x)\dx=3$.",
     T(r"$\I_1^4f(x)\dx=7$.", True, r"$10-3=7$.", "10-3==7"),
     T(r"$\I_4^0f(x)\dx=10$.", False, r"Đổi cận phải đổi dấu: $-10$."),
     T(r"$\I_0^42f(x)\dx=20$.", True, r"Đưa hằng số $2$ ra ngoài."),
     T(r"$\I_0^4[f(x)-x]\dx=2$.", True, r"$10-\dfrac{x^2}{2}\Big|_0^4=10-8=2$.", "10-I_(x,0,4)==2")),
   D(r"Cho hàm số $f(x)=|x-1|$.",
     T(r"Trên $[0;1]$, $f(x)=1-x$.", True, r"Khi $x\le1$ thì $x-1\le0$."),
     T(r"$\I_0^3f(x)\dx=\I_0^3(x-1)\dx$.", False, r"Hàm $x-1$ âm trên $[0;1)$ nên phải tách cận tại $x=1$."),
     T(r"$\I_0^1f(x)\dx=\dfrac12$.", True, r"Diện tích tam giác vuông cân cạnh $1$.", "I_(1-x,0,1)==R(1,2)"),
     T(r"$\I_0^3f(x)\dx=\dfrac52$.", True, r"$\dfrac12+\I_1^3(x-1)\dx=\dfrac12+2=\dfrac52$.", "I_(Abs(x-1),0,3)==R(5,2)")),
  ],
  sa=[
   S(r"Tính $\I_1^2(4x^3+1)\dx$.", 16, r"$(x^4+x)\Big|_1^2=18-2=16$.", "I_(4*x**3+1,1,2)"),
   S(r"Biết $\I_1^m 2x\dx=24$ với $m > 1$. Tìm $m$.", 5, r"$m^2-1=24\Leftrightarrow m=5$ (vì $m > 1$).", "5 if I_(2*x,1,5)==24 else 0"),
   S(r"Một xe máy đang chạy $12$ m/s thì phanh, vận tốc sau $t$ giây là $v(t)=12-4t$ (m/s). Từ lúc phanh đến khi dừng hẳn, xe đi được bao nhiêu mét?", 18, r"Xe dừng khi $t=3$. $s=\I_0^3(12-4t)\dt=36-18=18$ (m).", "I_(12-4*x,0,3)", "m"),
  ]),
 bo("toan12-bai12-tn2", "Trắc nghiệm vận dụng", "Nâng cao", 40,
  mc=[
   C(r"$\I_1^4\dfrac{x+2}{\sqrt x}\dx$ bằng", [r"$\dfrac{26}{3}$", r"$\dfrac{14}{3}$", "$8$", r"$\dfrac{32}{3}$"], r"$\I_1^4\left(x^{\frac12}+2x^{-\frac12}\right)\dx=\left(\dfrac23x\sqrt x+4\sqrt x\right)\Big|_1^4=\dfrac{14}{3}+4=\dfrac{26}{3}$.", "I_((x+2)/sqrt(x),1,4)"),
   C(r"Biết $\I_1^2\dfrac{x^2+3}{x}\dx=a+b\ln2$ với $a$, $b$ là số hữu tỉ. Giá trị $a\cdot b$ bằng", [r"$\dfrac92$", "$3$", r"$\dfrac32$", "$6$"], r"$\left(\dfrac{x^2}{2}+3\ln x\right)\Big|_1^2=\dfrac32+3\ln2$ nên $ab=\dfrac92$.", "R(9,2) if I_((x**2+3)/x,1,2).equals(R(3,2)+3*log(2)) else 0"),
   C(r"Cho hàm số $y=f(x)$ có đồ thị trên đoạn $[0;6]$ gồm ba đoạn thẳng như hình vẽ." + H + r"Giá trị $\I_0^6f(x)\dx$ bằng", ["$13$", "$12$", "$15$", "$10$"], r"Trên $[0;2]$ là hình thang vuông (đáy $1$ và $3$, cao $2$): $4$. Trên $[2;4]$ là hình chữ nhật: $6$. Trên $[4;6]$ là tam giác: $\dfrac12\cdot2\cdot3=3$. Tổng $13$.", "4+6+3"),
   C(r"$\I_0^{\frac\pi4}\tan^2x\dx$ bằng", [r"$1-\dfrac\pi4$", r"$1+\dfrac\pi4$", r"$\dfrac13$", r"$\dfrac\pi4-1$"], r"$(\tan x-x)\Big|_0^{\frac\pi4}=1-\dfrac\pi4$.", "1-pi/4"),
   C(r"Cho $\I_0^2[3f(x)-2g(x)]\dx=4$ và $\I_0^2[f(x)+g(x)]\dx=3$. Giá trị $\I_0^2f(x)\dx$ bằng", ["$2$", "$1$", "$3$", "$5$"], r"Đặt hai tích phân là $u$, $v$: $3u-2v=4$, $u+v=3\Rightarrow u=2$, $v=1$.", "solve([3*x-2*y-4,x+y-3],[x,y])[x]"),
   C(r"Giá trị trung bình của hàm số $f(x)=3x^2$ trên đoạn $[1;3]$ bằng", ["$13$", "$26$", "$15$", "$12$"], r"$\dfrac{1}{3-1}\I_1^33x^2\dx=\dfrac{27-1}{2}=13$.", "I_(3*x**2,1,3)/2"),
   C(r"Cho hàm số chẵn $f(x)$ liên tục trên $\mathbb{R}$ có $\I_0^3f(x)\dx=5$. Giá trị $\I_{-3}^3f(x)\dx$ bằng", ["$10$", "$0$", "$5$", "$-5$"], r"Đồ thị hàm số chẵn đối xứng qua trục tung nên hai nửa tích phân bằng nhau: $2\cdot5=10$.", "10"),
   C(r"$\I_0^1\dfrac{4^x-1}{2^x+1}\dx$ bằng", [r"$\dfrac{1}{\ln2}-1$", r"$\dfrac{1}{\ln2}+1$", r"$\ln2-1$", r"$\dfrac{2}{\ln2}-1$"], r"$\dfrac{(2^x-1)(2^x+1)}{2^x+1}=2^x-1$. Tích phân bằng $\left(\dfrac{2^x}{\ln2}-x\right)\Big|_0^1=\dfrac{1}{\ln2}-1$.", "I_(2**x-1,0,1)"),
  ],
  tf=[
   D(r"Một chất điểm chuyển động thẳng với vận tốc $v(t)=3t^2-12t+9$ (m/s), $0\le t\le4$ ($t$ tính bằng giây).",
     T(r"Chất điểm đổi chiều chuyển động tại $t=1$ và $t=3$.", True, r"$v(t)=3(t-1)(t-3)$ đổi dấu tại hai thời điểm này."),
     T(r"Độ dịch chuyển trong $4$ giây là $4$ m.", True, r"$\I_0^4v(t)\dt=64-96+36=4$.", "I_(3*x**2-12*x+9,0,4)==4"),
     T(r"Quãng đường đi được trong $4$ giây cũng là $4$ m.", False, r"Quãng đường là $\I_0^4|v(t)|\dt=4+4+4=12$ (m).", "I_(Abs(3*x**2-12*x+9),0,4)==4"),
     T(r"Từ $t=1$ đến $t=3$ chất điểm đi được $4$ m.", True, r"$-\I_1^3v(t)\dt=4$.", "-I_(3*x**2-12*x+9,1,3)==4")),
   D(r"Cho hàm số $f(x)=\begin{cases}3x^2&\text{khi }x\le1\\4-x&\text{khi }x > 1.\end{cases}$",
     T(r"$f(x)$ liên tục tại $x=1$.", True, r"Hai giới hạn một bên và $f(1)$ đều bằng $3$."),
     T(r"$\I_0^1f(x)\dx=1$.", True, r"$x^3\Big|_0^1=1$.", "I_(3*x**2,0,1)==1"),
     T(r"$\I_0^2f(x)\dx=8$.", False, r"Không dùng công thức $3x^2$ cho cả đoạn. $1+\I_1^2(4-x)\dx=1+\dfrac52=\dfrac72$.", "1+I_(4-x,1,2)==8"),
     T(r"$\I_0^4f(x)\dx=\dfrac{11}{2}$.", True, r"$1+\I_1^4(4-x)\dx=1+\dfrac92=\dfrac{11}{2}$.", "1+I_(4-x,1,4)==R(11,2)")),
  ],
  sa=[
   S(r"Nhiệt độ trong nhà kính lúc $t$ giờ $(0\le t\le12)$ là $T(t)=20+4t-\dfrac{t^2}{4}$ (°C). Tính nhiệt độ trung bình trong $12$ giờ đó.", 32, r"$\dfrac{1}{12}\I_0^{12}\left(20+4t-\dfrac{t^2}{4}\right)\dt=\dfrac{240+288-144}{12}=32$ (°C).", "I_(20+4*x-x**2/4,0,12)/12", "°C"),
   S(r"Lợi nhuận biên của một sản phẩm khi bán được $x$ sản phẩm là $P'(x)=30-0{,}02x$ (nghìn đồng/sản phẩm). Lợi nhuận thay đổi bao nhiêu nghìn đồng khi số sản phẩm bán được tăng từ $100$ lên $200$?", 2700, r"$P(200)-P(100)=\I_{100}^{200}(30-0{,}02x)\dx=(30x-0{,}01x^2)\Big|_{100}^{200}=5600-2900=2700$ (nghìn đồng).", "I_(30-x/50,100,200)", "nghìn đồng"),
   S(r"Lưu lượng nước chảy vào hồ là $r(t)=60+6t$ (m³/giờ), nước chảy ra đều $50$ m³/giờ. Ban đầu hồ có $500$ m³ nước. Sau $10$ giờ hồ có bao nhiêu mét khối nước?", 900, r"$500+\I_0^{10}(60+6t-50)\dt=500+100+300=900$.", "500+I_(10+6*x,0,10)", "m³"),
  ]),
]
BAI_TAP = TN
