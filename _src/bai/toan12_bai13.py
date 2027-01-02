# Toan 12 (KNTT, tap 2) - Bai 13. Ung dung hinh hoc cua tich phan
from soan12 import *
from ve12 import dothi
import math
KEY = "toan12-bai13"
H1 = dothi([(lambda x: x*x - 2*x, -.6, 3.2)], (-1, 3.4), (-1.4, 3.3), nhanx=[(2, "2"), (3, "3")], nhany=[(3, "3")], to=(lambda x: x*x - 2*x, lambda x: 0, 0, 3), dut=[((3, 0), (3, 3)), ((0, 3), (3, 3))])
H2 = dothi([(lambda x: 4 - x*x, -2.3, 2.3), (lambda x: x + 2, -2.6, 1.9)], (-2.8, 2.8), (-1.2, 4.3), nhanx=[(-2, "−2"), (1, "1"), (2, "2")], nhany=[(3, "3"), (4, "4")], to=(lambda x: 4 - x*x, lambda x: x + 2, -2, 1), dut=[((1, 0), (1, 3)), ((0, 3), (1, 3))])
H3 = dothi([(lambda x: x**3 - 3*x*x + 2*x, -.35, 2.5)], (-.8, 2.8), (-1, 1.9), s=52, nhanx=[(1, "1"), (2, "2")], to=(lambda x: x**3 - 3*x*x + 2*x, lambda x: 0, 0, 2), chu=[(.75, .62, "S₁"), (1.55, -.62, "S₂")])
H4 = dothi([(lambda x: math.sqrt(max(x, 0)), 0, 4.4)], (-.6, 4.8), (-.6, 2.6), s=42, nhanx=[(4, "4")], nhany=[(2, "2")], to=(lambda x: math.sqrt(max(x, 0)), lambda x: 0, 0, 4), dut=[((4, 0), (4, 2)), ((0, 2), (4, 2))], chu=[(3, .7, "y = √x")])
H5 = dothi([(lambda x: 4 - x*x/4, -4, 4)], (-4.6, 4.6), (-.4, 4.4), s=32, nhanx=[(-4, "−4"), (4, "4")], nhany=[(4, "4")], to=(lambda x: 4 - x*x/4, lambda x: 0, -4, 4))

PHIEU = [
 chon("dt", "Hoạt động 1. Diện tích hình giới hạn bởi đồ thị và trục hoành", r"Cho hình phẳng giới hạn bởi đồ thị $y=x^2-2x$, trục hoành và hai đường thẳng $x=0$, $x=3$ (phần tô màu)." + H1,
  r"""a) Trên đoạn $[0;2]$, đồ thị nằm [[phía dưới|phía trên]] trục hoành nên $|x^2-2x|=$ [[2x − x²|x² − 2x]]
b) Trên đoạn $[2;3]$, $|x^2-2x|=$ [[x² − 2x|2x − x²]]
c) Diện tích phần ứng với đoạn $[0;2]$ bằng [[4/3|−4/3|2/3]], phần ứng với đoạn $[2;3]$ bằng [[4/3|2/3|8/3]]
d) Diện tích cả hình phẳng bằng [[8/3|0|4/3]]""",
  r"Ghi nhớ: diện tích hình phẳng giới hạn bởi đồ thị $y=f(x)$, trục hoành và hai đường thẳng $x=a$, $x=b$ là $S=\I_a^b|f(x)|\dx$. Nếu quên dấu giá trị tuyệt đối, ở ví dụ này em sẽ ra $0$.", P1),
 chon("hai", "Hoạt động 2. Diện tích hình giới hạn bởi hai đồ thị", r"Cho hình phẳng giới hạn bởi parabol $y=4-x^2$ và đường thẳng $y=x+2$ (phần tô màu)." + H2,
  r"""a) Phương trình hoành độ giao điểm: $4-x^2=x+2$, có hai nghiệm là [[−2 và 1|−1 và 2|−2 và 2]]
b) Trên đoạn giữa hai nghiệm, đồ thị nằm phía trên là [[parabol|đường thẳng]]
c) Hàm số dưới dấu tích phân (trên trừ dưới) là [[2 − x − x²|x² + x − 2|6 + x − x²]]
d) Diện tích hình phẳng bằng [[9/2|7/2|5/2]]""",
  r"Ghi nhớ: diện tích hình phẳng giới hạn bởi hai đồ thị $y=f(x)$, $y=g(x)$ và hai đường thẳng $x=a$, $x=b$ là $S=\I_a^b|f(x)-g(x)|\dx$."),
 chon("tt", "Hoạt động 3. Thể tích vật thể", r"Cắt một vật thể bởi mặt phẳng vuông góc với trục $Ox$ tại điểm có hoành độ $x$ $(a\le x\le b)$, được mặt cắt có diện tích $S(x)$.",
  r"""a) Thể tích vật thể là $V=$ tích phân từ $a$ đến $b$ của [[S(x)|π·S(x)|S²(x)]]
b) Quay hình phẳng giới hạn bởi đồ thị $y=f(x)$, trục hoành, $x=a$, $x=b$ quanh trục $Ox$. Mặt cắt là hình tròn có bán kính [[f(x) (lấy giá trị tuyệt đối)|x|2f(x)]]
c) Vì vậy $S(x)=$ [[π·f²(x)|2π·f(x)|f²(x)]]
d) Thể tích khối tròn xoay là [[π nhân tích phân của f²(x)|tích phân của f²(x)|π nhân tích phân của f(x)]]""",
  r"Ghi nhớ: $V=\I_a^b S(x)\dx$ và với khối tròn xoay $V=\pi\I_a^b f^2(x)\dx$. Hai lỗi hay gặp: quên $\pi$ và quên bình phương."),
 chon("tx", "Hoạt động 4. Tính thể tích khối tròn xoay", r"Quay hình phẳng giới hạn bởi đồ thị $y=\sqrt x$, trục hoành và đường thẳng $x=4$ quanh trục $Ox$." + H4,
  r"""a) Hai cận tích phân là [[0 và 4|0 và 2|1 và 4]]
b) $f^2(x)=$ [[x|√x|x²]]
c) $V=\pi\I_0^4 f^2(x)\dx=$ [[8π|16π|16π/3]]"""),
 viet("b1", "Bài 1. Tính diện tích hình phẳng", r"Tính diện tích hình phẳng giới hạn bởi:<br>a) đồ thị $y=3x^2+1$, trục hoành, $x=0$, $x=2$;<br>b) đồ thị $y=e^x$, trục hoành, trục tung và $x=\ln 5$;<br>c) hai đồ thị $y=x^2$ và $y=2x$.",
  r"a) $S=\I_0^2(3x^2+1)\dx=(x^3+x)\Big|_0^2=10$.<br>b) $S=\I_0^{\ln5}e^x\dx=e^x\Big|_0^{\ln 5}=5-1=4$.<br>c) $x^2=2x\Leftrightarrow x=0$ hoặc $x=2$. Trên $[0;2]$, $2x\ge x^2$ nên $S=\I_0^2(2x-x^2)\dx=\left(x^2-\dfrac{x^3}{3}\right)\Big|_0^2=\dfrac43$.", P2),
 viet("b2", "Bài 2. Tính thể tích", r"a) Một vật thể nằm giữa hai mặt phẳng $x=0$ và $x=3$. Mặt phẳng vuông góc với $Ox$ tại điểm có hoành độ $x$ cắt vật thể theo một hình vuông cạnh $x+1$. Tính thể tích vật thể.<br>b) Tính thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi đồ thị $y=x^2$, trục hoành, $x=0$, $x=2$ quanh trục $Ox$.",
  r"a) $S(x)=(x+1)^2$ nên $V=\I_0^3(x+1)^2\dx=\left(\dfrac{x^3}{3}+x^2+x\right)\Big|_0^3=9+9+3=21$.<br>b) $V=\pi\I_0^2 x^4\dx=\pi\cdot\dfrac{x^5}{5}\Big|_0^2=\dfrac{32\pi}{5}$."),
 viet("vd", "Bài 3. Cổng trường hình parabol", r"Một cổng chào có dạng parabol, rộng $8$ m ở chân cổng và cao $4$ m. Chọn hệ trục như hình vẽ thì parabol có phương trình $y=4-\dfrac{x^2}{4}$." + H5 + r"a) Tính diện tích phần mặt phẳng phía trong cổng.<br>b) Nhà trường căng bạt che kín cổng, giá $60\,000$ đồng mỗi mét vuông. Tính tiền mua bạt (làm tròn đến nghìn đồng).",
  r"a) $S=\I_{-4}^4\left(4-\dfrac{x^2}{4}\right)\dx=\left(4x-\dfrac{x^3}{12}\right)\Big|_{-4}^4=\dfrac{64}{3}\approx21{,}33$ (m²).<br>b) Số tiền là $\dfrac{64}{3}\cdot60\,000=1\,280\,000$ (đồng).", P3),
   viet("td", "Bài 4. Thặng dư tiêu dùng, thặng dư sản xuất", r"Một mặt hàng có hàm cầu $p=80-0{,}5x$ và hàm cung $p=20+0{,}25x$ ($p$ là giá, nghìn đồng; $x$ là số sản phẩm). Thị trường cân bằng tại giao điểm $(x_0;p_0)$ của hai đồ thị. Thặng dư tiêu dùng là diện tích hình phẳng giữa đồ thị hàm cầu và đường thẳng $p=p_0$; thặng dư sản xuất là diện tích hình phẳng giữa đường thẳng $p=p_0$ và đồ thị hàm cung, đều xét trên đoạn $[0;x_0]$.<br>a) Tìm $x_0$, $p_0$.<br>b) Tính hai loại thặng dư đó.",
  r"a) $80-0{,}5x=20+0{,}25x\Leftrightarrow x=80$. Vậy $x_0=80$, $p_0=40$.<br>b) Thặng dư tiêu dùng: $\I_0^{80}(80-0{,}5x-40)\dx=(40x-0{,}25x^2)\Big|_0^{80}=1600$ (nghìn đồng).<br>Thặng dư sản xuất: $\I_0^{80}(40-20-0{,}25x)\dx=(20x-0{,}125x^2)\Big|_0^{80}=800$ (nghìn đồng)."),
]

BAI_TAP = [
 bo("toan12-bai13-cb", "Bài tập cơ bản", "Cơ bản", 45,
  mc=[
   C(r"Diện tích $S$ của hình phẳng giới hạn bởi đồ thị hàm số $y=f(x)$ liên tục trên $[a;b]$, trục hoành và hai đường thẳng $x=a$, $x=b$ được tính theo công thức", [r"$S=\I_a^b|f(x)|\dx$", r"$S=\I_a^b f(x)\dx$", r"$S=\pi\I_a^b f^2(x)\dx$", r"$S=\left|\I_a^b f(x)\dx\right|$"], r"Phải lấy giá trị tuyệt đối của $f(x)$ <b>bên trong</b> dấu tích phân, vì $f(x)$ có thể đổi dấu trên $[a;b]$."),
   C(r"Diện tích hình phẳng giới hạn bởi hai đồ thị $y=f(x)$, $y=g(x)$ liên tục trên $[a;b]$ và hai đường thẳng $x=a$, $x=b$ là", [r"$\I_a^b|f(x)-g(x)|\dx$", r"$\I_a^b|f(x)+g(x)|\dx$", r"$\I_a^b[f(x)-g(x)]\dx$", r"$\pi\I_a^b[f(x)-g(x)]^2\dx$"], r"Công thức: $S=\I_a^b|f(x)-g(x)|\dx$."),
   C(r"Thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi đồ thị $y=f(x)$, trục $Ox$, $x=a$, $x=b$ $(a < b)$ quanh trục $Ox$ là", [r"$V=\pi\I_a^b f^2(x)\dx$", r"$V=\I_a^b f^2(x)\dx$", r"$V=\pi\I_a^b f(x)\dx$", r"$V=\pi^2\I_a^b f^2(x)\dx$"], r"Mặt cắt là hình tròn bán kính $|f(x)|$, diện tích $\pi f^2(x)$."),
   C(r"Diện tích hình phẳng giới hạn bởi đồ thị $y=x^2$, trục hoành và hai đường thẳng $x=0$, $x=3$ bằng", ["$9$", "$27$", "$3$", "$18$"], r"$S=\I_0^3x^2\dx=\dfrac{x^3}{3}\Big|_0^3=9$.", "I_(x**2,0,3)"),
   C(r"Diện tích hình phẳng giới hạn bởi đồ thị $y=e^x$, trục hoành và hai đường thẳng $x=0$, $x=1$ bằng", ["$e-1$", "$e$", "$e+1$", "$1$"], r"$S=\I_0^1e^x\dx=e^x\Big|_0^1=e-1$.", "I_(exp(x),0,1)"),
   C(r"Diện tích hình phẳng giới hạn bởi đồ thị $y=\dfrac1x$, trục hoành và hai đường thẳng $x=1$, $x=e^3$ bằng", ["$3$", "$e^3$", "$e^3-1$", r"$\dfrac13$"], r"$S=\I_1^{e^3}\dfrac1x\dx=\ln x\Big|_1^{e^3}=3$.", "I_(1/x,1,exp(3))"),
   C(r"Diện tích hình phẳng giới hạn bởi đồ thị $y=\cos x$, trục hoành và hai đường thẳng $x=0$, $x=\dfrac\pi2$ bằng", ["$1$", "$0$", r"$\dfrac\pi2$", "$2$"], r"$S=\I_0^{\frac\pi2}\cos x\dx=\sin x\Big|_0^{\frac\pi2}=1$.", "I_(cos(x),0,pi/2)"),
   C(r"Diện tích hình phẳng giới hạn bởi đồ thị $y=-x^2-1$, trục hoành và hai đường thẳng $x=0$, $x=3$ bằng", ["$12$", "$-12$", "$9$", "$6$"], r"Trên $[0;3]$, $-x^2-1 < 0$ nên $S=\I_0^3(x^2+1)\dx=\left(\dfrac{x^3}{3}+x\right)\Big|_0^3=12$. Diện tích không thể âm.", "I_(x**2+1,0,3)"),
   C(r"Hình phẳng giới hạn bởi hai đồ thị $y=x^2$ và $y=x$ có diện tích bằng", [r"$\dfrac16$", r"$\dfrac13$", r"$\dfrac12$", r"$\dfrac56$"], r"$x^2=x\Leftrightarrow x=0$ hoặc $x=1$. $S=\I_0^1(x-x^2)\dx=\dfrac12-\dfrac13=\dfrac16$.", "I_(x-x**2,0,1)"),
   C(r"Diện tích phần tô màu trong hình bên được tính bởi biểu thức nào?" + H3, [r"$\I_0^1f(x)\dx-\I_1^2f(x)\dx$", r"$\I_0^2f(x)\dx$", r"$\I_1^2f(x)\dx-\I_0^1f(x)\dx$", r"$\left|\I_0^2f(x)\dx\right|$"], r"Trên $[0;1]$ đồ thị nằm trên trục hoành, trên $[1;2]$ nằm dưới trục hoành nên $S=\I_0^1f(x)\dx+\I_1^2[-f(x)]\dx$."),
   C(r"Quay hình phẳng giới hạn bởi đồ thị $y=x$, trục hoành, $x=0$, $x=3$ quanh trục $Ox$ được khối tròn xoay có thể tích", [r"$9\pi$", "$9$", r"$\dfrac{9\pi}{2}$", r"$27\pi$"], r"$V=\pi\I_0^3x^2\dx=9\pi$. Kiểm tra: đây là khối nón có bán kính đáy 3, chiều cao 3, thể tích $\dfrac13\pi\cdot9\cdot3=9\pi$.", "pi*I_(x**2,0,3)"),
   C(r"Quay hình phẳng giới hạn bởi đồ thị $y=\sqrt{x+1}$, trục hoành, $x=0$, $x=2$ quanh trục $Ox$ được khối tròn xoay có thể tích", [r"$4\pi$", "$4$", r"$2\pi$", r"$8\pi$"], r"$V=\pi\I_0^2(x+1)\dx=\pi\left(\dfrac{x^2}{2}+x\right)\Big|_0^2=4\pi$.", "pi*I_(x+1,0,2)"),
   C(r"Một vật thể nằm giữa hai mặt phẳng $x=1$ và $x=2$, mặt cắt vuông góc với $Ox$ tại điểm có hoành độ $x$ có diện tích $S(x)=6x^2$. Thể tích vật thể bằng", ["$14$", r"$14\pi$", "$18$", "$16$"], r"$V=\I_1^2 6x^2\dx=2x^3\Big|_1^2=16-2=14$. Mặt cắt đã cho sẵn diện tích nên không nhân thêm $\pi$.", "I_(6*x**2,1,2)"),
   C(r"Hoành độ giao điểm của hai đồ thị $y=x^2-3x$ và $y=x-3$ là các cận tích phân khi tính diện tích hình phẳng giới hạn bởi chúng. Hai cận đó là", ["$1$ và $3$", "$0$ và $3$", "$-1$ và $3$", "$-3$ và $1$"], r"$x^2-3x=x-3\Leftrightarrow x^2-4x+3=0\Leftrightarrow x=1$ hoặc $x=3$.", "set(solve(x**2-3*x-x+3,x))=={1,3}"),
  ],
  tf=[
   D(r"Cho hình phẳng $(H)$ giới hạn bởi đồ thị $y=x^2-4$, trục hoành và hai đường thẳng $x=0$, $x=3$.",
     T(r"Đồ thị cắt trục hoành tại hai điểm có hoành độ $-2$ và $2$.", True, r"$x^2-4=0\Leftrightarrow x=\pm2$."),
     T(r"Trên đoạn $[0;2]$, $|x^2-4|=x^2-4$.", False, r"Trên $[0;2]$, $x^2-4\le0$ nên $|x^2-4|=4-x^2$."),
     T(r"Diện tích của $(H)$ bằng $\left|\I_0^3(x^2-4)\dx\right|$.", False, r"Hàm số đổi dấu tại $x=2$ nên phải tách thành hai tích phân. Biểu thức đã cho bằng $3$.", "I_(Abs(x**2-4),0,3)==Abs(I_(x**2-4,0,3))"),
     T(r"Diện tích của $(H)$ bằng $\dfrac{23}{3}$.", True, r"$S=\I_0^2(4-x^2)\dx+\I_2^3(x^2-4)\dx=\dfrac{16}{3}+\dfrac73=\dfrac{23}{3}$.", "I_(Abs(x**2-4),0,3)==R(23,3)")),
   D(r"Cho hình phẳng $(D)$ giới hạn bởi đồ thị $y=2x$, trục hoành và hai đường thẳng $x=0$, $x=2$.",
     T(r"$(D)$ là một tam giác vuông.", True, r"Ba đỉnh là $O$, $(2;0)$, $(2;4)$; góc vuông tại $(2;0)$."),
     T(r"Diện tích của $(D)$ bằng $4$.", True, r"$S=\I_0^22x\dx=x^2\Big|_0^2=4$.", "I_(2*x,0,2)==4"),
     T(r"Quay $(D)$ quanh trục $Ox$ được một khối trụ.", False, r"Quay tam giác vuông quanh cạnh góc vuông được khối nón."),
     T(r"Thể tích khối tròn xoay khi quay $(D)$ quanh trục $Ox$ bằng $\dfrac{32\pi}{3}$.", True, r"$V=\pi\I_0^24x^2\dx=\dfrac{32\pi}{3}$.", "pi*I_(4*x**2,0,2)==32*pi/3")),
   D(r"Xét hai đồ thị $y=x^2$ và $y=3x$.",
     T(r"Hai đồ thị cắt nhau tại hai điểm có hoành độ $0$ và $3$.", True, r"$x^2=3x\Leftrightarrow x=0$ hoặc $x=3$."),
     T(r"Trên khoảng $(0;3)$, đồ thị $y=x^2$ nằm phía trên đồ thị $y=3x$.", False, r"Thử $x=1$: $x^2=1 < 3=3x$ nên parabol nằm phía dưới."),
     T(r"Diện tích hình phẳng giới hạn bởi hai đồ thị là $\I_0^3(3x-x^2)\dx$.", True, r"Lấy hàm số phía trên trừ hàm số phía dưới."),
     T(r"Diện tích đó bằng $\dfrac{27}{2}$.", False, r"$\left(\dfrac{3x^2}{2}-\dfrac{x^3}{3}\right)\Big|_0^3=\dfrac{27}{2}-9=\dfrac92$.", "I_(3*x-x**2,0,3)==R(27,2)")),
  ],
  sa=[
   S(r"Tính diện tích hình phẳng giới hạn bởi đồ thị $y=4x^3$, trục hoành và hai đường thẳng $x=1$, $x=2$.", 15, r"$S=\I_1^24x^3\dx=x^4\Big|_1^2=15$.", "I_(4*x**3,1,2)"),
   S(r"Tính diện tích hình phẳng giới hạn bởi đồ thị $y=6x-3x^2$ và trục hoành.", 4, r"$6x-3x^2=0\Leftrightarrow x=0$ hoặc $x=2$. $S=\I_0^2(6x-3x^2)\dx=(3x^2-x^3)\Big|_0^2=4$.", "I_(6*x-3*x**2,0,2)"),
   S(r"Thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi đồ thị $y=3\sqrt x$, trục hoành, $x=0$, $x=2$ quanh trục $Ox$ bằng $a\pi$. Tìm $a$.", 18, r"$V=\pi\I_0^29x\dx=\pi\cdot\dfrac{9x^2}{2}\Big|_0^2=18\pi$.", "I_(9*x,0,2)"),
   S(r"Một vật thể có mặt cắt vuông góc với trục $Ox$ tại điểm có hoành độ $x$ $(0\le x\le2)$ là hình chữ nhật có hai cạnh $3x$ và $2x$. Tính thể tích vật thể.", 16, r"$S(x)=6x^2$, $V=\I_0^26x^2\dx=2x^3\Big|_0^2=16$.", "I_(6*x**2,0,2)"),
  ],
  es=[
   L(r"Tính diện tích hình phẳng giới hạn bởi đồ thị $y=x^3$, trục hoành và hai đường thẳng $x=-1$, $x=2$.", r"$x^3\le0$ trên $[-1;0]$ và $x^3\ge0$ trên $[0;2]$.<br>$S=\I_{-1}^0(-x^3)\dx+\I_0^2x^3\dx=\dfrac14+4=\dfrac{17}{4}$.", "I_(Abs(x**3),-1,2)==R(17,4)"),
   L(r"Tính diện tích hình phẳng giới hạn bởi hai đồ thị $y=x^2-2x+1$ và $y=x+1$.", r"$x^2-2x+1=x+1\Leftrightarrow x^2-3x=0\Leftrightarrow x=0$ hoặc $x=3$.<br>Trên $[0;3]$, $x+1\ge x^2-2x+1$ nên $S=\I_0^3(3x-x^2)\dx=\dfrac{27}{2}-9=\dfrac92$.", "I_(3*x-x**2,0,3)==R(9,2)"),
   L(r"Tính thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi đồ thị $y=x^2+1$, trục hoành, $x=0$, $x=1$ quanh trục $Ox$.", r"$V=\pi\I_0^1(x^2+1)^2\dx=\pi\I_0^1(x^4+2x^2+1)\dx=\pi\left(\dfrac15+\dfrac23+1\right)=\dfrac{28\pi}{15}$.", "pi*I_((x**2+1)**2,0,1)==28*pi/15"),
   L(r"Một cái nêm có mặt cắt vuông góc với trục $Ox$ tại điểm có hoành độ $x$ $(0\le x\le 6)$ là tam giác vuông cân có cạnh góc vuông bằng $x$ (cm). Tính thể tích cái nêm.", r"$S(x)=\dfrac{x^2}{2}$ nên $V=\I_0^6\dfrac{x^2}{2}\dx=\dfrac{x^3}{6}\Big|_0^6=36$ (cm³).", "I_(x**2/2,0,6)==36"),
  ]),
 bo("toan12-bai13-lt", "Bài tập luyện thêm", "Vừa", 50,
  mc=[
   C(r"Diện tích hình phẳng giới hạn bởi đồ thị $y=x^2-4x+3$ và trục hoành bằng", [r"$\dfrac43$", r"$-\dfrac43$", r"$\dfrac83$", "$4$"], r"Nghiệm $x=1$, $x=3$; trên $[1;3]$ hàm số không dương. $S=\I_1^3(-x^2+4x-3)\dx=\dfrac43$.", "I_(-x**2+4*x-3,1,3)"),
   C(r"Diện tích hình phẳng giới hạn bởi đồ thị $y=x^3-x$ và trục hoành bằng", [r"$\dfrac12$", "$0$", r"$\dfrac14$", "$1$"], r"Nghiệm $-1$; $0$; $1$. $S=\I_{-1}^0(x^3-x)\dx+\I_0^1(x-x^3)\dx=\dfrac14+\dfrac14=\dfrac12$.", "I_(Abs(x**3-x),-1,1)"),
   C(r"Diện tích hình phẳng giới hạn bởi hai đồ thị $y=x^2-1$ và $y=1-x^2$ bằng", [r"$\dfrac83$", r"$\dfrac43$", r"$\dfrac23$", "$2$"], r"Giao điểm $x=\pm1$. $S=\I_{-1}^1(2-2x^2)\dx=4-\dfrac43=\dfrac83$.", "I_(2-2*x**2,-1,1)"),
   C(r"Diện tích hình phẳng giới hạn bởi đồ thị $y=\sin x$, trục hoành và hai đường thẳng $x=0$, $x=2\pi$ bằng", ["$4$", "$0$", "$2$", r"$2\pi$"], r"$S=\I_0^\pi\sin x\dx-\I_\pi^{2\pi}\sin x\dx=2+2=4$.", "I_(sin(x),0,pi)-I_(sin(x),pi,2*pi)"),
   C(r"Thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi đồ thị $y=2x-x^2$ và trục hoành quanh trục $Ox$ bằng", [r"$\dfrac{16\pi}{15}$", r"$\dfrac{16}{15}$", r"$\dfrac{4\pi}{3}$", r"$\dfrac{8\pi}{15}$"], r"$V=\pi\I_0^2(4x^2-4x^3+x^4)\dx=\pi\left(\dfrac{32}{3}-16+\dfrac{32}{5}\right)=\dfrac{16\pi}{15}$.", "pi*I_((2*x-x**2)**2,0,2)"),
   C(r"Cho hàm số $f(x)$ liên tục trên $[-1;4]$, đồ thị cắt trục hoành tại điểm có hoành độ $2$ trong khoảng đó, $f(x)\le0$ trên $[-1;2]$ và $f(x)\ge0$ trên $[2;4]$. Biết $\I_{-1}^2f(x)\dx=-5$, $\I_2^4f(x)\dx=3$. Diện tích hình phẳng giới hạn bởi đồ thị, trục hoành, $x=-1$, $x=4$ bằng", ["$8$", "$-2$", "$2$", "$15$"], r"$S=-(-5)+3=8$.", "5+3"),
   C(r"Quay hình phẳng giới hạn bởi đồ thị $y=\dfrac2x$, trục hoành, $x=1$, $x=4$ quanh trục $Ox$ được khối tròn xoay có thể tích", [r"$3\pi$", "$3$", r"$4\pi\ln4$", r"$\dfrac{3\pi}{4}$"], r"$V=\pi\I_1^4\dfrac{4}{x^2}\dx=\pi\left(-\dfrac4x\right)\Big|_1^4=\pi(-1+4)=3\pi$.", "pi*I_(4/x**2,1,4)"),
   C(r"Diện tích hình phẳng giới hạn bởi đồ thị $y=e^x$, đường thẳng $y=1$ và đường thẳng $x=1$ bằng", ["$e-2$", "$e-1$", "$e$", "$2-e$"], r"$e^x=1\Leftrightarrow x=0$. $S=\I_0^1(e^x-1)\dx=(e^x-x)\Big|_0^1=e-2$.", "I_(exp(x)-1,0,1)"),
   C(r"Với $m > 0$, diện tích hình phẳng giới hạn bởi đồ thị $y=3x^2$, trục hoành, $x=0$, $x=m$ bằng $27$. Giá trị của $m$ là", ["$3$", "$9$", "$27$", r"$\sqrt3$"], r"$\I_0^m3x^2\dx=m^3=27\Leftrightarrow m=3$.", "[i for i in solve(m**3-27,m)][0]"),
   C(r"Thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi đồ thị $y=e^{\frac x2}$, trục hoành, $x=0$, $x=\ln 4$ quanh trục $Ox$ bằng", [r"$3\pi$", r"$4\pi$", "$3$", r"$\pi\ln4$"], r"$\left(e^{\frac x2}\right)^2=e^x$ nên $V=\pi\I_0^{\ln4}e^x\dx=\pi(4-1)=3\pi$.", "pi*I_(exp(x),0,log(4))"),
  ],
  tf=[
   D(r"Cho hình phẳng giới hạn bởi đồ thị $y=f(x)=x^3-3x^2+2x$ và trục hoành như hình vẽ." + H3,
     T(r"Đồ thị cắt trục hoành tại ba điểm có hoành độ $0$; $1$; $2$.", True, r"$x^3-3x^2+2x=x(x-1)(x-2)$."),
     T(r"$\I_0^2f(x)\dx=\dfrac12$.", False, r"$\left(\dfrac{x^4}{4}-x^3+x^2\right)\Big|_0^2=4-8+4=0$.", "I_(x**3-3*x**2+2*x,0,2)==R(1,2)"),
     T(r"$S_1=\dfrac14$.", True, r"$S_1=\I_0^1f(x)\dx=\dfrac14-1+1=\dfrac14$.", "I_(x**3-3*x**2+2*x,0,1)==R(1,4)"),
     T(r"$S_1=S_2$.", True, r"$S_2=-\I_1^2f(x)\dx=\dfrac14$.", "-I_(x**3-3*x**2+2*x,1,2)==R(1,4)")),
   D(r"Cho hình phẳng $(D)$ giới hạn bởi hai đồ thị $y=\sqrt x$ và $y=x$.",
     T(r"Hai đồ thị cắt nhau tại $x=0$ và $x=1$.", True, r"$\sqrt x=x\Leftrightarrow x=0$ hoặc $x=1$."),
     T(r"Diện tích của $(D)$ bằng $\dfrac16$.", True, r"$\I_0^1(\sqrt x-x)\dx=\dfrac23-\dfrac12=\dfrac16$.", "I_(sqrt(x)-x,0,1)==R(1,6)"),
     T(r"Thể tích khối tròn xoay khi quay $(D)$ quanh $Ox$ là $\pi\I_0^1(\sqrt x-x)^2\dx$.", False, r"Mặt cắt là hình vành khăn, diện tích $\pi\left[(\sqrt x)^2-x^2\right]$, không phải $\pi(\sqrt x-x)^2$."),
     T(r"Thể tích đó bằng $\dfrac\pi6$.", True, r"$V=\pi\I_0^1(x-x^2)\dx=\dfrac\pi6$.", "pi*I_(x-x**2,0,1)==pi/6")),
   D(r"Một thùng rượu nằm ngang có dạng khối tròn xoay, sinh ra khi quay hình phẳng giới hạn bởi parabol $y=4-\dfrac{x^2}{9}$, trục hoành, $x=-3$, $x=3$ quanh trục $Ox$ (đơn vị trên mỗi trục là dm).",
     T(r"Bán kính lớn nhất của thùng là $4$ dm.", True, r"Tại $x=0$, $y=4$."),
     T(r"Hai đáy thùng có bán kính $3$ dm.", True, r"Tại $x=\pm3$, $y=4-1=3$."),
     T(r"Thể tích thùng là $\I_{-3}^3\left(4-\dfrac{x^2}{9}\right)^2\dx$.", False, r"Công thức thiếu số $\pi$."),
     T(r"Thùng chứa được nhiều hơn $250$ lít.", True, r"$V=\pi\I_{-3}^3\left(16-\dfrac{8x^2}{9}+\dfrac{x^4}{81}\right)\dx=\pi\left(96-16+\dfrac65\right)=\dfrac{406\pi}{5}\approx255$ dm³, tức là khoảng $255$ lít.", "N(pi*I_((4-x**2/9)**2,-3,3))>250")),
  ],
  sa=[
   S(r"Tính diện tích hình phẳng giới hạn bởi hai đồ thị $y=x^2-5$ và $y=4x$.", 36, r"$x^2-4x-5=0\Leftrightarrow x=-1$ hoặc $x=5$. $S=\I_{-1}^5(4x+5-x^2)\dx=36$.", "I_(4*x+5-x**2,-1,5)"),
   S(r"Diện tích hình phẳng giới hạn bởi đồ thị $y=3x^2-6x$, trục hoành, $x=0$, $x=3$ bằng bao nhiêu?", 8, r"$S=\I_0^2(6x-3x^2)\dx+\I_2^3(3x^2-6x)\dx=4+4=8$.", "I_(Abs(3*x**2-6*x),0,3)"),
   S(r"Một chiếc lều có chiều cao $3$ m. Mặt phẳng song song với mặt đất, cách đỉnh lều $x$ (m), $0\le x\le3$, cắt lều theo một hình vuông có cạnh $2\sqrt x$ (m). Tính thể tích bên trong lều (đơn vị m³).", 18, r"$S(x)=(2\sqrt x)^2=4x$. $V=\I_0^34x\dx=2x^2\Big|_0^3=18$ (m³).", "I_(4*x,0,3)", "m³"),
   S(r"Một khối chóp cụt đều có hai đáy là hình vuông cạnh $2$ dm và $4$ dm, chiều cao $6$ dm. Mặt phẳng song song với đáy, cách đáy nhỏ $x$ (dm), cắt khối đó theo hình vuông cạnh $2+\dfrac x3$ (dm). Tính thể tích khối chóp cụt (dm³).", 56, r"$V=\I_0^6\left(2+\dfrac x3\right)^2\dx=\I_0^6\left(4+\dfrac{4x}{3}+\dfrac{x^2}{9}\right)\dx=24+24+8=56$ (dm³).", "I_((2+x/3)**2,0,6)", "dm³"),
  ],
  es=[
   L(r"Tính diện tích hình phẳng giới hạn bởi đồ thị $y=x^3-3x$ và đường thẳng $y=x$.", r"$x^3-3x=x\Leftrightarrow x(x^2-4)=0\Leftrightarrow x\in\{-2;0;2\}$.<br>$S=\I_{-2}^0(x^3-4x)\dx+\I_0^2(4x-x^3)\dx=4+4=8$.", "I_(Abs(x**3-4*x),-2,2)==8"),
   L(r"Cho hình phẳng giới hạn bởi đồ thị $y=\cos x$, trục hoành, $x=0$, $x=\dfrac\pi2$. Tính thể tích khối tròn xoay khi quay hình này quanh trục $Ox$.", r"$V=\pi\I_0^{\frac\pi2}\cos^2x\dx=\pi\I_0^{\frac\pi2}\dfrac{1+\cos2x}{2}\dx$. Một nguyên hàm của $\cos2x$ là $\dfrac{\sin2x}{2}$ nên<br>$V=\pi\left(\dfrac x2+\dfrac{\sin2x}{4}\right)\Big|_0^{\frac\pi2}=\dfrac{\pi^2}{4}$.", "simplify(pi*I_(cos(x)**2,0,pi/2)-pi**2/4)==0"),
   L(r"Dùng tích phân chứng minh thể tích khối cầu bán kính $R$ bằng $\dfrac43\pi R^3$.", r"Khối cầu sinh ra khi quay nửa hình tròn giới hạn bởi $y=\sqrt{R^2-x^2}$ và trục hoành quanh $Ox$.<br>$V=\pi\I_{-R}^R(R^2-x^2)\dx=\pi\left(R^2x-\dfrac{x^3}{3}\right)\Big|_{-R}^R=\pi\left(2R^3-\dfrac{2R^3}{3}\right)=\dfrac43\pi R^3$."),
  ]),
 bo("toan12-bai13-vd", "Bài tập vận dụng", "Nâng cao", 50,
  mc=[
   C(r"Diện tích hình phẳng giới hạn bởi ba đường $y=\sqrt x$, $y=6-x$ và trục hoành bằng", [r"$\dfrac{22}{3}$", r"$\dfrac{16}{3}$", "$2$", r"$\dfrac{38}{3}$"], r"$\sqrt x=6-x\Leftrightarrow x=4$. $S=\I_0^4\sqrt x\dx+\I_4^6(6-x)\dx=\dfrac{16}{3}+2=\dfrac{22}{3}$.", "I_(sqrt(x),0,4)+I_(6-x,4,6)"),
   C(r"Cho hai ô tô xuất phát cùng lúc, cùng chỗ, cùng hướng với vận tốc $v_1(t)=6t$ và $v_2(t)=t^2$ (m/s). Trong thời gian từ $t=0$ đến $t=6$, diện tích hình phẳng giới hạn bởi hai đồ thị vận tốc cho biết", ["khoảng cách giữa hai xe lúc $t=6$ là $36$ m", "khoảng cách giữa hai xe lúc $t=6$ là $72$ m", "hai xe gặp nhau lúc $t=6$", "quãng đường xe thứ nhất đi được"], r"$\I_0^6(6t-t^2)\dt=108-72=36$. Đây là hiệu quãng đường của hai xe.", "I_(6*x-x**2,0,6)==36"),
   C(r"Hàm cầu của một mặt hàng là $p=50-0{,}02x^2$ (nghìn đồng). Khi bán $30$ sản phẩm với giá $p_0=32$ nghìn đồng, thặng dư tiêu dùng là diện tích hình phẳng giới hạn bởi đồ thị hàm cầu, đường thẳng $p=32$ và hai đường thẳng $x=0$, $x=30$. Giá trị đó bằng", ["$360$ nghìn đồng", "$540$ nghìn đồng", "$960$ nghìn đồng", "$1320$ nghìn đồng"], r"$\I_0^{30}(50-0{,}02x^2-32)\dx=\left(18x-\dfrac{0{,}02x^3}{3}\right)\Big|_0^{30}=540-180=360$.", "I_(18-x**2/50,0,30)"),
   C(r"Để đo mức độ chênh lệch thu nhập, người ta dùng đường cong Lorenz $y=f(x)$, $0\le x\le1$ và hệ số Gini $G=2\I_0^1[x-f(x)]\dx$. Một quốc gia có $f(x)=0{,}6x^2+0{,}4x$. Hệ số Gini của quốc gia đó bằng", ["$0{,}2$", "$0{,}1$", "$0{,}6$", "$0{,}4$"], r"$G=2\I_0^1(0{,}6x-0{,}6x^2)\dx=2\left(0{,}3x^2-0{,}2x^3\right)\Big|_0^1=0{,}2$. $G$ càng gần $0$ thì thu nhập càng đồng đều.", "2*I_(R(6,10)*(x-x**2),0,1)"),
   C(r"Một bồn nước hình chỏm cầu có chiều cao $h=2$ dm, cắt từ khối cầu bán kính $R=5$ dm. Thể tích của bồn là", [r"$\dfrac{52\pi}{3}$ dm³", r"$\dfrac{28\pi}{3}$ dm³", r"$20\pi$ dm³", r"$\dfrac{44\pi}{3}$ dm³"], r"Quay phần đường tròn $y^2=25-x^2$ với $3\le x\le5$: $V=\pi\I_3^5(25-x^2)\dx=\pi\left(50-\dfrac{98}{3}\right)=\dfrac{52\pi}{3}$.", "pi*I_(25-x**2,3,5)"),
   C(r"Đồ thị $y=f'(x)$ cắt trục hoành tại $x=0$ và $x=3$, $f'(x) > 0$ trên $(0;3)$. Diện tích hình phẳng giới hạn bởi đồ thị $y=f'(x)$ và trục hoành trên $[0;3]$ bằng $7$. Biết $f(0)=-2$. Giá trị $f(3)$ bằng", ["$5$", "$9$", "$-9$", "$7$"], r"$7=\I_0^3f'(x)\dx=f(3)-f(0)$ nên $f(3)=7-2=5$.", "7-2"),
  ],
  tf=[
   D(r"Mảnh vườn hình elip có độ dài trục lớn $10$ m, trục bé $6$ m. Chọn hệ trục có gốc tại tâm elip, trục $Ox$ chứa trục lớn.",
     T(r"Elip có phương trình $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$.", True, r"Nửa trục lớn $5$, nửa trục bé $3$."),
     T(r"Nửa trên của elip là đồ thị hàm số $y=\dfrac35\sqrt{25-x^2}$.", True, r"Rút $y\ge0$ từ phương trình elip."),
     T(r"Diện tích mảnh vườn là $\dfrac35\I_{-5}^5\sqrt{25-x^2}\dx$.", False, r"Biểu thức này chỉ là nửa diện tích, phải nhân $2$."),
     T(r"Diện tích mảnh vườn bằng $15\pi$ m².", True, r"$\I_{-5}^5\sqrt{25-x^2}\dx$ là nửa diện tích hình tròn bán kính $5$, bằng $\dfrac{25\pi}{2}$. $S=2\cdot\dfrac35\cdot\dfrac{25\pi}{2}=15\pi$.", "True")),
   D(r"Một bình hoa dạng khối tròn xoay có thân bình sinh ra khi quay đường cong $y=\sqrt{x+4}$ với $0\le x\le 12$ quanh trục $Ox$ (đơn vị cm, bỏ qua độ dày thành bình).",
     T(r"Miệng bình (ứng với $x=12$) có bán kính $4$ cm.", True, r"$y=\sqrt{16}=4$."),
     T(r"Đáy bình có đường kính $2$ cm.", False, r"Tại $x=0$, bán kính là $2$ cm nên đường kính là $4$ cm."),
     T(r"Thể tích bình bằng $120\pi$ cm³.", True, r"$V=\pi\I_0^{12}(x+4)\dx=\pi(72+48)=120\pi$.", "I_(x+4,0,12)==120"),
     T(r"Khi mực nước trong bình cao $6$ cm thì lượng nước bằng một nửa thể tích bình.", False, r"$\pi\I_0^6(x+4)\dx=\pi(18+24)=42\pi$, nhỏ hơn $60\pi$.", "I_(x+4,0,6)==60")),
  ],
  sa=[
   S(r"Một khuôn viên hình chữ nhật kích thước $6$ m × $4$ m. Người ta trồng hoa trong phần giới hạn bởi một cạnh dài $6$ m và parabol có đỉnh ở trung điểm cạnh dài đối diện, đi qua hai đầu mút của cạnh đó. Chi phí trồng hoa là $150$ nghìn đồng/m², phần còn lại trồng cỏ chi phí $50$ nghìn đồng/m². Tính tổng chi phí (nghìn đồng).", 2800, r"Parabol $y=4-\dfrac49x^2$, $-3\le x\le3$. Diện tích trồng hoa: $\I_{-3}^3\left(4-\dfrac49x^2\right)\dx=24-8=16$ (m²). Trồng cỏ: $24-16=8$ (m²). Chi phí: $16\cdot150+8\cdot50=2800$ (nghìn đồng).", "I_(4-R(4,9)*x**2,-3,3)*150+(24-I_(4-R(4,9)*x**2,-3,3))*50", "nghìn đồng"),
   S(r"Một vật trang trí có đáy là hình phẳng giới hạn bởi parabol $y=4-x^2$ và trục hoành (đơn vị dm). Mọi mặt cắt vuông góc với trục $Ox$ đều là hình vuông có một cạnh nằm trên đáy. Tính thể tích vật trang trí, làm tròn đến hàng phần mười (đơn vị dm³).", 34.1, r"Cạnh hình vuông là $4-x^2$. $V=\I_{-2}^2(4-x^2)^2\dx=\I_{-2}^2(16-8x^2+x^4)\dx=\dfrac{512}{15}\approx34{,}1$.", "tron(I_((4-x**2)**2,-2,2),1)", "dm³"),
   S(r"Một chiếc xô có lòng trong là khối nón cụt, sinh ra khi quay hình thang vuông giới hạn bởi đường thẳng $y=1+\dfrac x3$, trục hoành, $x=0$, $x=3$ quanh trục $Ox$ (đơn vị dm). Xô chứa được tối đa $a\pi$ dm³ nước. Tìm $a$.", 7, r"$V=\pi\I_0^3\left(1+\dfrac x3\right)^2\dx=\pi\left(x+\dfrac{x^2}{3}+\dfrac{x^3}{27}\right)\Big|_0^3=\pi(3+3+1)=7\pi$.", "I_((1+x/3)**2,0,3)"),
  ],
  es=[
   L(r"Cho parabol $(P)$: $y=x^2+1$ và tiếp tuyến $d$ của $(P)$ tại điểm có hoành độ bằng $2$.<br>a) Viết phương trình của $d$.<br>b) Tính diện tích hình phẳng giới hạn bởi $(P)$, $d$ và trục tung.", r"a) $y'=2x$, $y'(2)=4$, $y(2)=5$ nên $d$: $y=4(x-2)+5=4x-3$.<br>b) $S=\I_0^2\left[x^2+1-(4x-3)\right]\dx=\I_0^2(x-2)^2\dx=\left(\dfrac{x^3}{3}-2x^2+4x\right)\Big|_0^2=\dfrac83$.", "I_((x-2)**2,0,2)==R(8,3)"),
   L(r"Một chi tiết máy là khối trụ bán kính đáy $3$ cm, chiều cao $9$ cm, bị khoét đi một phần có dạng khối tròn xoay sinh ra khi quay hình phẳng giới hạn bởi đồ thị $y=\sqrt x$, trục hoành, $x=0$ và $x=9$ quanh trục $Ox$ (trục $Ox$ trùng với trục của khối trụ). Tính thể tích phần còn lại.", r"Khối trụ: $V_1=\pi\cdot3^2\cdot9=81\pi$.<br>Phần bị khoét: $V_2=\pi\I_0^9x\dx=\dfrac{81\pi}{2}$.<br>Phần còn lại: $81\pi-\dfrac{81\pi}{2}=\dfrac{81\pi}{2}\approx127{,}2$ (cm³).", "81-I_(x,0,9)==R(81,2)"),
   L(r"Một cửa sổ có phần dưới là hình chữ nhật rộng $2$ m, cao $1{,}5$ m; phần trên là một cung parabol có chân ở hai góc trên của hình chữ nhật, đỉnh cao hơn cạnh trên hình chữ nhật $0{,}5$ m. Kính giá $700\,000$ đồng/m². Tính tiền kính (làm tròn đến nghìn đồng).", r"Đặt gốc tọa độ tại trung điểm cạnh trên hình chữ nhật, parabol có phương trình $y=0{,}5-0{,}5x^2$ với $-1\le x\le1$.<br>Diện tích phần trên: $\I_{-1}^1(0{,}5-0{,}5x^2)\dx=1-\dfrac13=\dfrac23$ (m²).<br>Tổng diện tích: $3+\dfrac23=\dfrac{11}{3}$ (m²). Tiền kính: $\dfrac{11}{3}\cdot700\,000\approx2\,567\,000$ (đồng).", "gan((3+I_(R(1,2)-x**2/2,-1,1))*700000,2567000,500)"),
  ]),
]
