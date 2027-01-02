# Toan 12 (KNTT, tap 1) - Bai 2. Gia tri lon nhat va gia tri nho nhat cua ham so
from soan12 import *
from ve12 import bbt, dothi
KEY = "toan12-bai2"
H1 = dothi([(lambda x: x**3/2 - 1.5*x + 1, -2, 2.3)], (-2.6, 2.9), (-.8, 4), nhanx=[(-2, "−2"), (-1, "−1"), (1, "1")], nhany=[(2, "2")], diem=[(-2, 0), (-1, 2), (1, 0), (2.3, 3.6335)], dut=[((-1, 0), (-1, 2)), ((-1, 2), (0, 2))])
B1 = bbt(["0", "2", "+∞"], ["−", "0", "+"], ["+∞:t", "4:b", "+∞:t"])
B2 = bbt(["−2", "0", "3", "5"], ["+", "0", "−", "0", "+"], ["1:b", "6:t", "−3:b", "4:t"])
PHIEU = [
 chon("dn", "Hoạt động 1. Khái niệm", r"Cho hàm số $y=f(x)$ trên đoạn $[-2;5]$ có bảng biến thiên như sau." + B2,
  r"""a) Giá trị lớn nhất (GTLN) của hàm số trên $[-2;5]$ là [[6|4|5]], đạt tại $x=$ [[0|5|3]]
b) Giá trị nhỏ nhất (GTNN) là [[−3|1|−2]], đạt tại $x=$ [[3|−2|0]]
c) GTLN trên đoạn $[3;5]$ là [[4|6|−3]]""",
  r"Ghi nhớ: $M=\max\limits_{D}f(x)$ nếu $f(x)\le M$ với mọi $x\in D$ <b>và</b> có $x_0\in D$ để $f(x_0)=M$. Thiếu vế sau thì $M$ chưa chắc là GTLN.", P1),
 chon("qt", "Hoạt động 2. Quy tắc 3 bước trên một đoạn", r"Tìm GTLN, GTNN của $f(x)=x^3-3x^2-9x+2$ trên đoạn $[-2;2]$.",
  r"""a) $f'(x)=0$ có nghiệm $x=-1$ và $x=3$. Nghiệm thuộc khoảng $(-2;2)$ là [[−1|3|cả hai]]
b) $f(-2)=$ [[0|−4|4]], $f(-1)=$ [[7|13|−3]], $f(2)=$ [[−20|−16|20]]
c) GTLN bằng [[7|0|13]], GTNN bằng [[−20|0|−25]]""",
  r"Các bước: 1) tìm các điểm $x_i\in(a;b)$ mà $f'(x_i)=0$ hoặc không tồn tại; 2) tính $f(a)$, $f(x_i)$, $f(b)$; 3) so sánh. Nhớ <b>loại nghiệm ngoài đoạn</b>."),
 chon("kh", "Hoạt động 3. Trên một khoảng thì lập bảng biến thiên", r"Xét $f(x)=x+\dfrac4x$ trên khoảng $(0;+\infty)$." + B1,
  r"""a) $f'(x)=1-\dfrac{4}{x^2}$, bằng $0$ tại $x=$ [[2|4|1]] (trên khoảng đang xét)
b) GTNN của hàm số là [[4|2|0]]
c) Hàm số [[không có|có]] GTLN trên $(0;+\infty)$ vì $f(x)$ tiến tới [[+∞|0|4]] khi $x\to0^+$.""",
  r"Lưu ý: trên khoảng, hàm số có thể không có GTLN hoặc GTNN. Không dùng quy tắc so sánh hai đầu mút."),
 viet("b1", "Bài 1. Tìm GTLN, GTNN", r"Tìm GTLN và GTNN của hàm số:<br>a) $y=x^4-2x^2+3$ trên $[0;2]$; &nbsp; b) $y=\dfrac{2x+1}{x-1}$ trên $[2;4]$; &nbsp; c) $y=\sqrt{9-x^2}$.",
  r"a) $y'=4x^3-4x$, nghiệm trong $(0;2)$ là $x=1$. $y(0)=3$, $y(1)=2$, $y(2)=11$. GTLN $11$, GTNN $2$.<br>b) $y'=\dfrac{-3}{(x-1)^2} < 0$ nên GTLN $y(2)=5$, GTNN $y(4)=3$.<br>c) Tập xác định $[-3;3]$. $y(\pm3)=0$, $y(0)=3$. GTLN $3$, GTNN $0$.", P2),
 viet("b2", "Bài 2. Tìm chỗ sai", r"Bạn Mai giải: “Hàm số $y=x^3-3x$ có giá trị cực đại bằng $2$ nên GTLN trên đoạn $[0;3]$ bằng $2$.” Em sửa lại giúp bạn.",
  r"Cực đại chỉ là lớn nhất ở gần điểm đó. Trên $[0;3]$: nghiệm của $y'=0$ trong $(0;3)$ là $x=1$; $y(0)=0$, $y(1)=-2$, $y(3)=18$. GTLN bằng $18$, GTNN bằng $-2$. (Điểm cực đại $x=-1$ còn không thuộc đoạn $[0;3]$.)"),
 viet("vd", "Bài 3. Gấp hộp không nắp", r"Từ tấm bìa hình vuông cạnh $30$ cm, cắt ở bốn góc bốn hình vuông bằng nhau cạnh $x$ (cm) rồi gấp lên thành hộp không nắp. Tìm $x$ để thể tích hộp lớn nhất và tính thể tích đó.",
  r"$V(x)=x(30-2x)^2$, $0 < x < 15$.<br>$V'(x)=(30-2x)^2-4x(30-2x)=(30-2x)(30-6x)=0\Leftrightarrow x=5$ (loại $x=15$).<br>$V$ tăng trên $(0;5)$, giảm trên $(5;15)$ nên $V$ lớn nhất khi $x=5$ cm, $V=5\cdot20^2=2000$ (cm³).", P3),
]
BAI_TAP = [
 bo("toan12-bai2-cb", "Bài tập cơ bản", "Cơ bản", 40,
  mc=[
   C(r"Giá trị lớn nhất của hàm số $y=x^3-3x+1$ trên đoạn $[0;2]$ bằng", ["$3$", "$1$", "$-1$", "$2$"], r"$y(0)=1$, $y(1)=-1$, $y(2)=3$.", "mx(x**3-3*x+1,0,2)"),
   C(r"Giá trị nhỏ nhất của hàm số $y=x^3-3x+1$ trên đoạn $[0;2]$ bằng", ["$-1$", "$1$", "$3$", "$0$"], r"$y(1)=-1$.", "mn(x**3-3*x+1,0,2)"),
   C(r"Giá trị lớn nhất của hàm số $y=-x^2+4x+5$ trên $\mathbb{R}$ bằng", ["$9$", "$5$", "$2$", "$13$"], r"$y=9-(x-2)^2\le9$.", "gt(-x**2+4*x+5,2)"),
   C(r"Giá trị nhỏ nhất của hàm số $y=\dfrac{x-1}{x+1}$ trên đoạn $[0;3]$ bằng", ["$-1$", r"$\dfrac12$", "$0$", "$1$"], r"Hàm số đồng biến, GTNN là $y(0)=-1$.", "mn((x-1)/(x+1),0,3)"),
   C(r"Cho hàm số $f(x)$ trên $[-2;5]$ có bảng biến thiên như sau." + B2 + r"$\max\limits_{[-2;5]}f(x)$ bằng", ["$6$", "$4$", "$5$", "$0$"], r"Giá trị lớn nhất ở dòng $f(x)$ là $6$."),
   C(r"Giá trị nhỏ nhất của hàm số $y=x^4-8x^2+1$ trên đoạn $[-1;3]$ bằng", ["$-15$", "$1$", "$-6$", "$10$"], r"$y(-1)=-6$, $y(0)=1$, $y(2)=-15$, $y(3)=10$.", "mn(x**4-8*x**2+1,-1,3)"),
   C(r"Giá trị lớn nhất của hàm số $y=\sqrt{16-x^2}$ bằng", ["$4$", "$16$", "$0$", "$8$"], r"$16-x^2\le16$, dấu bằng khi $x=0$.", "4"),
   C(r"Trên khoảng $(0;+\infty)$, hàm số $y=x+\dfrac9x$ có giá trị nhỏ nhất bằng", ["$6$", "$3$", "$9$", "$10$"], r"$y'=1-\dfrac{9}{x^2}=0\Leftrightarrow x=3$, $y(3)=6$.", "gt(x+9/x,3)"),
   C(r"Giá trị lớn nhất của hàm số $y=2\sin x+1$ trên $\mathbb{R}$ bằng", ["$3$", "$2$", "$1$", "$-1$"], r"$\sin x\le1$.", "3"),
   C(r"Cho đồ thị hàm số $y=f(x)$ trên đoạn $[-2;1]$ là một phần của đồ thị trong hình." + H1 + r"GTLN của hàm số trên $[-2;1]$ là", ["$2$", "$0$", "$1$", "$-1$"], r"Điểm cao nhất trên đoạn này là $(-1;2)$.", "mx(x**3/2-R(3,2)*x+1,-2,1)"),
   C(r"Giá trị lớn nhất của hàm số $y=e^x(x-2)$ trên đoạn $[0;2]$ bằng", ["$0$", "$-2$", "$-e$", "$e^2$"], r"$y'=e^x(x-1)$; $y(0)=-2$, $y(1)=-e$, $y(2)=0$.", "0"),
   C(r"Hàm số nào sau đây <b>không</b> có giá trị lớn nhất trên $\mathbb{R}$?", ["$y=x^3+1$", "$y=-x^2$", r"$y=\cos x$", r"$y=\dfrac{1}{x^2+1}$"], r"$x^3+1\to+\infty$ khi $x\to+\infty$."),
  ],
  tf=[
   D(r"Cho hàm số $f(x)=x^3-6x^2+9x+1$ trên đoạn $[0;5]$.",
     T(r"$f'(x)=0$ có hai nghiệm thuộc khoảng $(0;5)$.", True, r"$3(x-1)(x-3)=0$."),
     T(r"$\min\limits_{[0;5]}f(x)=1$.", True, r"$f(0)=f(3)=1$.", "mn(x**3-6*x**2+9*x+1,0,5)==1"),
     T(r"$\max\limits_{[0;5]}f(x)=5$.", False, r"$f(1)=5$ nhưng $f(5)=21$.", "mx(x**3-6*x**2+9*x+1,0,5)==5"),
     T(r"GTNN đạt được tại hai điểm.", True, r"Tại $x=0$ và $x=3$.")),
   D(r"Cho hàm số $f(x)=x+\dfrac{1}{x-1}$ trên khoảng $(1;+\infty)$.",
     T(r"$f'(x)=1-\dfrac{1}{(x-1)^2}$.", True, "Quy tắc đạo hàm của phân thức."),
     T(r"$f'(x)=0$ tại $x=0$ và $x=2$ nên trên khoảng đang xét hàm số có hai điểm cực trị.", False, r"$x=0$ không thuộc $(1;+\infty)$."),
     T(r"GTNN của hàm số trên $(1;+\infty)$ bằng $3$.", True, r"$f(2)=3$.", "gt(x+1/(x-1),2)==3"),
     T(r"Hàm số có GTLN trên $(1;+\infty)$.", False, r"$f(x)\to+\infty$ khi $x\to+\infty$.")),
  ],
  sa=[
   S(r"Tìm giá trị lớn nhất của hàm số $y=-x^3+3x^2+9x$ trên đoạn $[-2;4]$.", 27, r"$y(-2)=2$, $y(-1)=-5$, $y(3)=27$, $y(4)=20$.", "mx(-x**3+3*x**2+9*x,-2,4)"),
   S(r"Gọi $M$, $m$ là GTLN, GTNN của $y=\dfrac{3x-1}{x+1}$ trên $[0;3]$. Tính $M-m$.", 3, r"Hàm số đồng biến: $M=y(3)=2$, $m=y(0)=-1$.", "mx((3*x-1)/(x+1),0,3)-mn((3*x-1)/(x+1),0,3)"),
   S(r"Tính tích của GTLN và GTNN của hàm số $y=x^2-2x+3$ trên $[0;3]$.", 12, r"$y(0)=3$, $y(1)=2$, $y(3)=6$.", "mx(x**2-2*x+3,0,3)*mn(x**2-2*x+3,0,3)"),
  ],
  es=[
   L(r"Tìm GTLN, GTNN của hàm số:<br>a) $y=2x^3+3x^2-12x+1$ trên $[-1;3]$;<br>b) $y=x\sqrt{8-x^2}$.", r"a) $y'=6(x+2)(x-1)$, lấy $x=1$. $y(-1)=14$, $y(1)=-6$, $y(3)=46$. GTLN $46$, GTNN $-6$.<br>b) Tập xác định $[-2\sqrt2;2\sqrt2]$. $y'=\dfrac{8-2x^2}{\sqrt{8-x^2}}=0\Leftrightarrow x=\pm2$. $y(2)=4$, $y(-2)=-4$, $y(\pm2\sqrt2)=0$. GTLN $4$, GTNN $-4$.", "[mx(2*x**3+3*x**2-12*x+1,-1,3)==46, mn(2*x**3+3*x**2-12*x+1,-1,3)==-6, gt(x*sqrt(8-x**2),2)==4]"),
   L(r"Tìm GTNN của hàm số $y=x^2+\dfrac{16}{x}$ trên khoảng $(0;+\infty)$.", r"$y'=2x-\dfrac{16}{x^2}=\dfrac{2(x^3-8)}{x^2}=0\Leftrightarrow x=2$. $y'$ đổi dấu từ âm sang dương tại $x=2$.<br>GTNN là $y(2)=12$; không có GTLN.", "gt(x**2+16/x,2)==12"),
   L(r"Tìm GTLN, GTNN của $y=\sin^2x-2\sin x+5$.", r"Đặt $t=\sin x\in[-1;1]$: $g(t)=t^2-2t+5$, $g'(t)=2t-2\le0$ trên $[-1;1]$.<br>GTLN $g(-1)=8$, GTNN $g(1)=4$.", "mx(x**2-2*x+5,-1,1)==8 and mn(x**2-2*x+5,-1,1)==4"),
  ]),
 bo("toan12-bai2-lt", "Bài tập luyện thêm", "Vừa", 45,
  mc=[
   C(r"Giá trị lớn nhất của hàm số $y=x+\sqrt{4-x^2}$ bằng", [r"$2\sqrt2$", "$2$", "$4$", r"$\sqrt2$"], r"$y'=1-\dfrac{x}{\sqrt{4-x^2}}=0\Leftrightarrow x=\sqrt2$; $y(\sqrt2)=2\sqrt2$, $y(-2)=-2$, $y(2)=2$.", "gt(x+sqrt(4-x**2),sqrt(2))"),
   C(r"Giá trị nhỏ nhất của hàm số $y=x\ln x$ trên $(0;+\infty)$ bằng", [r"$-\dfrac1e$", "$0$", r"$\dfrac1e$", "$-e$"], r"$y'=\ln x+1=0\Leftrightarrow x=\dfrac1e$, $y=-\dfrac1e$.", "gt(x*log(x),1/E)"),
   C(r"Giá trị lớn nhất của hàm số $y=xe^{-x}$ trên đoạn $[0;2]$ bằng", [r"$\dfrac1e$", "$0$", r"$\dfrac{2}{e^2}$", "$e$"], r"$y'=(1-x)e^{-x}=0\Leftrightarrow x=1$. $y(0)=0$, $y(1)=\dfrac1e\approx0{,}37$, $y(2)=\dfrac{2}{e^2}\approx0{,}27$.", "mx(x*exp(-x),0,2)"),
   C(r"Giá trị nhỏ nhất của hàm số $y=\dfrac{x^2+3}{x-1}$ trên đoạn $[2;4]$ bằng", ["$6$", "$7$", r"$\dfrac{19}{3}$", "$3$"], r"$y'=\dfrac{x^2-2x-3}{(x-1)^2}$, nghiệm $x=3$; $y(2)=7$, $y(3)=6$, $y(4)=\dfrac{19}{3}$.", "mn((x**2+3)/(x-1),2,4)"),
   C(r"GTLN của hàm số $y=\cos2x+4\cos x$ bằng", ["$5$", "$3$", "$4$", "$-3$"], r"$t=\cos x\in[-1;1]$: $2t^2+4t-1$ đồng biến trên $[-1;1]$, GTLN $5$.", "mx(2*x**2+4*x-1,-1,1)"),
   C(r"Hai số không âm $x$, $y$ có tổng bằng $6$. Giá trị lớn nhất của $x^2y$ bằng", ["$32$", "$27$", "$36$", "$16$"], r"$f(x)=x^2(6-x)$, $f'(x)=3x(4-x)$, $f(4)=32$.", "mx(x**2*(6-x),0,6)"),
   C(r"Giá trị lớn nhất của hàm số $y=x^4-3x^2+2$ trên đoạn $[0;3]$ bằng", ["$56$", "$2$", r"$-\dfrac14$", "$110$"], r"$y'=4x^3-6x=0$ có nghiệm trong $(0;3)$ là $x=\sqrt{\dfrac32}$. $y(0)=2$, $y\left(\sqrt{\dfrac32}\right)=-\dfrac14$, $y(3)=81-27+2=56$.", "mx(x**4-3*x**2+2,0,3)"),
   C(r"Trên đoạn $[1;e]$, hàm số $y=\dfrac{\ln x}{x}$ có giá trị lớn nhất bằng", [r"$\dfrac1e$", "$0$", "$1$", "$e$"], r"$y'=\dfrac{1-\ln x}{x^2}\ge0$ trên $[1;e]$, GTLN $y(e)=\dfrac1e$.", "1/E"),
  ],
  tf=[
   D(r"Cho hàm số $f(x)=x^4-2x^2+m$ trên đoạn $[0;2]$.",
     T(r"$f'(x)=0$ có đúng một nghiệm thuộc khoảng $(0;2)$.", True, r"$x=1$."),
     T(r"$\min\limits_{[0;2]}f(x)=m-1$.", True, r"$f(1)=m-1$.", "mn(x**4-2*x**2,0,2)==-1"),
     T(r"$\max\limits_{[0;2]}f(x)=m$.", False, r"$f(2)=m+8$.", "mx(x**4-2*x**2,0,2)==0"),
     T(r"Hiệu giữa GTLN và GTNN bằng $9$, không phụ thuộc $m$.", True, r"$(m+8)-(m-1)=9$.")),
   D(r"Một mảnh vườn hình chữ nhật có một cạnh là bờ tường, ba cạnh còn lại rào bằng $40$ m lưới. Gọi $x$ (m) là độ dài cạnh vuông góc với tường.",
     T(r"Cạnh song song với tường dài $40-2x$ (m).", True, r"Tổng ba cạnh là $40$ m."),
     T(r"Điều kiện của $x$ là $0 < x < 40$.", False, r"$40-2x > 0\Rightarrow0 < x < 20$."),
     T(r"Diện tích vườn lớn nhất khi $x=10$.", True, r"$S=40x-2x^2$, $S'=40-4x$."),
     T(r"Diện tích lớn nhất là $200$ m².", True, r"$10\cdot20=200$.", "gt(x*(40-2*x),10)==200")),
  ],
  sa=[
   S(r"Một người muốn làm bể cá hình hộp chữ nhật không nắp, đáy hình vuông, thể tích $32$ dm³. Diện tích kính ít nhất cần dùng là bao nhiêu dm²?", 48, r"Cạnh đáy $x$, cao $\dfrac{32}{x^2}$: $S=x^2+\dfrac{128}{x}$, $S'=0\Leftrightarrow x=4$, $S=48$.", "gt(x**2+128/x,4)", "dm²"),
   S(r"Tìm số nguyên $m$ nhỏ nhất để $x^3-3x\le m$ với mọi $x\in[-1;3]$.", 18, r"$\max\limits_{[-1;3]}(x^3-3x)=18$.", "mx(x**3-3*x,-1,3)"),
   S(r"GTLN của hàm số $y=\dfrac{4x}{x^2+1}$ trên $\mathbb{R}$ bằng bao nhiêu?", 2, r"$y'=\dfrac{4(1-x^2)}{(x^2+1)^2}$, $y(1)=2$.", "gt(4*x/(x**2+1),1)"),
  ],
  es=[
   L(r"Tìm GTLN, GTNN của $y=\dfrac{x+1}{\sqrt{x^2+1}}$ trên đoạn $[-1;2]$.", r"$y'=\dfrac{1-x}{(x^2+1)\sqrt{x^2+1}}=0\Leftrightarrow x=1$. $y(-1)=0$, $y(1)=\sqrt2$, $y(2)=\dfrac{3}{\sqrt5}\approx1{,}34$.<br>GTLN $\sqrt2$, GTNN $0$.", "simplify(dh((x+1)/sqrt(x**2+1))-(1-x)/sqrt(x**2+1)**3)==0"),
   L(r"Trong các hình chữ nhật nội tiếp nửa đường tròn bán kính $10$ cm (một cạnh nằm trên đường kính), tìm diện tích lớn nhất.", r"Gọi $x$ là nửa cạnh nằm trên đường kính: $S=2x\sqrt{100-x^2}$, $0 < x < 10$.<br>$S'=\dfrac{200-4x^2}{\sqrt{100-x^2}}=0\Leftrightarrow x=5\sqrt2$. $S_{\max}=2\cdot5\sqrt2\cdot5\sqrt2=100$ (cm²).", "gt(2*x*sqrt(100-x**2),5*sqrt(2))==100"),
  ]),
 bo("toan12-bai2-vd", "Bài tập vận dụng", "Nâng cao", 45,
  mc=[
   C(r"Một cửa hàng bán $x$ sản phẩm với lợi nhuận $L(x)=-0{,}1x^2+40x-1500$ (nghìn đồng), $0\le x\le250$. Lợi nhuận lớn nhất là", ["$2500$ nghìn đồng", "$2250$ nghìn đồng", "$4000$ nghìn đồng", "$1500$ nghìn đồng"], r"$L'(x)=0\Leftrightarrow x=200$, $L(200)=-4000+8000-1500=2500$.", "gt(-x**2/10+40*x-1500,200)"),
   C(r"Một lon nước hình trụ có thể tích $V$ cố định. Để tốn ít vật liệu nhất (diện tích toàn phần nhỏ nhất), chiều cao $h$ và bán kính đáy $r$ thỏa mãn", ["$h=2r$", "$h=r$", "$h=3r$", r"$h=\sqrt2r$"], r"$S=2\pi r^2+\dfrac{2V}{r}$, $S'=0\Leftrightarrow4\pi r^3=2V=2\pi r^2h\Leftrightarrow h=2r$."),
   C(r"Cho $x$, $y$ là các số thực dương thỏa mãn $x+y=4$. Giá trị nhỏ nhất của $\dfrac1x+\dfrac4y$ bằng", [r"$\dfrac94$", "$2$", r"$\dfrac52$", "$1$"], r"$f(x)=\dfrac1x+\dfrac{4}{4-x}$, $f'(x)=0\Leftrightarrow4-x=2x\Leftrightarrow x=\dfrac43$, $f=\dfrac34+\dfrac32=\dfrac94$.", "gt(1/x+4/(4-x),R(4,3))"),
   C(r"Số người nhiễm một loại cúm ở một địa phương sau $t$ ngày là $N(t)=30t^2-t^3$, $0\le t\le20$. Coi $N'(t)$ (người/ngày) là tốc độ lây lan. Tốc độ lây lan lớn nhất vào ngày thứ", ["$10$", "$20$", "$15$", "$5$"], r"$N'(t)=60t-3t^2$, $N''(t)=60-6t=0\Leftrightarrow t=10$. So sánh $N'(0)=0$, $N'(10)=300$, $N'(20)=0$: lớn nhất khi $t=10$.", "solve(diff(30*x**2-x**3,x,2),x)[0]"),
  ],
  tf=[
   D(r"Một người ở vị trí $A$ trên bờ biển, cần đến đảo $C$. Khoảng cách từ đảo đến điểm $B$ gần nhất trên bờ là $3$ km, $AB=10$ km. Người đó chạy bộ dọc bờ đến điểm $D$ (cách $B$ một khoảng $x$ km) với vận tốc $10$ km/h rồi chèo thuyền thẳng đến $C$ với vận tốc $6$ km/h.",
     T(r"$DC=\sqrt{x^2+9}$ (km).", True, r"Định lí Pythagore trong tam giác vuông $BDC$."),
     T(r"Tổng thời gian là $T(x)=\dfrac{10-x}{10}+\dfrac{\sqrt{x^2+9}}{6}$ (giờ).", True, r"Chạy $10-x$ km, chèo $\sqrt{x^2+9}$ km."),
     T(r"Thời gian ngắn nhất khi $x=3$.", False, r"$T'=0\Leftrightarrow10x=6\sqrt{x^2+9}\Leftrightarrow x=2{,}25$.", "simplify(dh((10-x)/10+sqrt(x**2+9)/6).subs(x,3))==0"),
     T(r"Thời gian ngắn nhất là $1{,}4$ giờ.", True, r"$T(2{,}25)=0{,}775+\dfrac{3{,}75}{6}=0{,}775+0{,}625=1{,}4$.", "gt((10-x)/10+sqrt(x**2+9)/6,R(9,4))==R(14,10)")),
  ],
  sa=[
   S(r"Một khách sạn có $50$ phòng. Nếu cho thuê giá $400$ nghìn đồng/ngày thì kín phòng; cứ tăng giá thêm $20$ nghìn đồng thì có thêm $2$ phòng trống. Giá thuê bao nhiêu nghìn đồng để doanh thu một ngày lớn nhất?", 450, r"Tăng $20x$: $D=(400+20x)(50-2x)$, $D'=1000-800-80x=0\Leftrightarrow x=2{,}5$. Giá $450$ nghìn đồng (trống $5$ phòng), doanh thu $20\,250$ nghìn đồng.", "400+20*solve(diff((400+20*x)*(50-2*x),x),x)[0]", "nghìn đồng"),
   S(r"Một tấm bìa hình chữ nhật $16$ cm × $10$ cm được cắt ở bốn góc bốn hình vuông cạnh $x$ cm rồi gấp thành hộp không nắp. Thể tích lớn nhất của hộp là bao nhiêu cm³?", 144, r"$V=x(16-2x)(10-2x)$, $0 < x < 5$; $V'=4(3x-20)(x-2)=0\Rightarrow x=2$, $V=144$.", "mx(x*(16-2*x)*(10-2*x),0,5)", "cm³"),
  ],
  es=[
   L(r"Người ta xây một bể nước hình hộp chữ nhật không nắp, đáy có chiều dài gấp đôi chiều rộng, thể tích $36$ m³. Tìm kích thước của bể để tổng diện tích đáy và bốn mặt bên nhỏ nhất.", r"Gọi chiều rộng đáy là $x$ (m), $x > 0$. Chiều dài $2x$, chiều cao $\dfrac{36}{2x^2}=\dfrac{18}{x^2}$.<br>$S(x)=2x^2+2(x+2x)\cdot\dfrac{18}{x^2}=2x^2+\dfrac{108}{x}$; $S'(x)=4x-\dfrac{108}{x^2}=0\Leftrightarrow x=3$.<br>$S'$ đổi dấu từ âm sang dương qua $x=3$ nên $S$ nhỏ nhất bằng $54$ m² khi bể rộng $3$ m, dài $6$ m, cao $2$ m."),
   L(r"Một sợi dây dài $20$ cm được cắt thành hai đoạn, một đoạn uốn thành hình vuông, đoạn kia uốn thành hình tròn. Đoạn uốn hình vuông dài bao nhiêu để tổng diện tích hai hình nhỏ nhất (làm tròn đến hàng phần mười)?", r"Gọi $x$ là độ dài đoạn uốn hình vuông: $S=\dfrac{x^2}{16}+\dfrac{(20-x)^2}{4\pi}$.<br>$S'=\dfrac x8-\dfrac{20-x}{2\pi}=0\Leftrightarrow x=\dfrac{80}{\pi+4}\approx11{,}2$ (cm). $S'$ đổi dấu từ âm sang dương nên đây là GTNN.", "gan(80/(pi+4),11.2,0.05)"),
  ]),
]
