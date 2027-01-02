# Toan 11 (KNTT, tap 2) - Bai 32. Cac quy tac tinh dao ham: phieu hoc tap + bai tap
from t11 import *
KEY = "toan11-bai32"
PHIEU = [
 chon("cb", "Hoạt động 1. Đạo hàm của hàm số thường gặp", r"Chọn công thức đúng.", r"""
  $(x^n)'$ => [[n·xⁿ⁻¹|xⁿ⁻¹|n·xⁿ]]
  $(\sqrt x)'$ => [[1/(2√x)|1/√x|2√x]]
  $\left(\dfrac1x\right)'$ => [[−1/x²|1/x²|−1/x]]
  $(\sin x)'$ => [[cos x|−cos x|sin x]]
  $(\cos x)'$ => [[−sin x|sin x|−cos x]]
  $(\tan x)'$ => [[1/cos²x|−1/sin²x|1/sin²x]]
  $(\cot x)'$ => [[−1/sin²x|1/sin²x|−1/cos²x]]
  $(e^x)'$ => [[eˣ|x·eˣ⁻¹|eˣ·ln x]]
  $(a^x)'$ => [[aˣ·ln a|aˣ|x·aˣ⁻¹]]
  $(\ln x)'$ => [[1/x|eˣ|−1/x²]]
  $(\log_ax)'$ => [[1/(x·ln a)|1/x|ln a / x]]""", phan=I),
 chon("qt", "Hoạt động 2. Quy tắc tính", r"Cho $u=u(x)$, $v=v(x)$ có đạo hàm.", r"""
  $(u+v)'$ => [[u' + v'|u'·v'|u' − v']]
  $(uv)'$ => [[u'v + uv'|u'v'|u'v − uv']]
  $\left(\dfrac uv\right)'$ => [[(u'v − uv')/v²|u'/v'|(u'v + uv')/v²]]
  $(ku)'$, $k$ là hằng số => [[k·u'|k'·u|0]]
  a) Áp dụng: $(3x^2+5x)'=$ [[6x + 5|3x + 5|6x]] ; $(x\sin x)'=$ [[sin x + x·cos x|cos x|sin x − x·cos x]].
  b) $\left(\dfrac x{x+1}\right)'=\dfrac{1\cdot(x+1)-x\cdot1}{(x+1)^2}=$ [[1/(x + 1)²|−1/(x + 1)²|1]]."""),
 chon("hop", "Hoạt động 3. Đạo hàm của hàm số hợp", r"Nếu $y=f(u)$ với $u=g(x)$ thì $y'_x=y'_u\cdot u'_x$.", r"""
  a) $y=(2x+1)^5$: đặt $u=$ [[2x + 1|(2x + 1)⁵|x]], $u'=$ [[2|1|5]], nên $y'=5u^4\cdot u'=$ [[10(2x + 1)⁴|5(2x + 1)⁴|2(2x + 1)⁴]].
  b) $y=\sin3x$ có $y'=$ [[3cos 3x|cos 3x|−3cos 3x]].
  c) $y=e^{x^2}$ có $y'=$ [[2x·e^(x²)|e^(x²)|x²·e^(x²)]].
  d) $y=\ln(x^2+1)$ có $y'=$ [[2x/(x² + 1)|1/(x² + 1)|2x(x² + 1)]].""", ghi=r"Lỗi hay gặp: quên nhân với $u'$."),
 viet("b1", "Bài 1. Tính đạo hàm", r"Tính đạo hàm của các hàm số:<br>a) $y=x^4-3x^2+\dfrac2x$; &nbsp; b) $y=(x^2+1)(3x-2)$; &nbsp; c) $y=\dfrac{2x-1}{x+3}$; &nbsp; d) $y=\sqrt{x^2+4}$; &nbsp; e) $y=x\ln x$.",
      r"a) $y'=4x^3-6x-\dfrac2{x^2}$.<br>b) $y'=2x(3x-2)+3(x^2+1)=9x^2-4x+3$.<br>c) $y'=\dfrac{2(x+3)-(2x-1)}{(x+3)^2}=\dfrac7{(x+3)^2}$.<br>d) $y'=\dfrac{2x}{2\sqrt{x^2+4}}=\dfrac x{\sqrt{x^2+4}}$.<br>e) $y'=\ln x+1$.", phan=II),
 viet("b2", "Bài 2. Tiếp tuyến", r"Viết phương trình tiếp tuyến của đồ thị hàm số $y=x^3-3x+1$ tại điểm có hoành độ bằng 2.",
      r"$y(2)=3$, $y'=3x^2-3$, $y'(2)=9$. Tiếp tuyến: $y=9(x-2)+3=9x-15$."),
 viet("b3", "Bài 3. Tìm chỗ sai", r"Bạn Huy tính: $\left[(x^2+1)^3\right]'=3(x^2+1)^2$ và $(x^2\cdot\cos x)'=2x\cdot(-\sin x)$. Em chỉ ra chỗ sai và sửa lại.",
      r"Ý đầu quên nhân với đạo hàm của $x^2+1$: kết quả đúng là $3(x^2+1)^2\cdot2x=6x(x^2+1)^2$.<br>Ý sau dùng sai quy tắc đạo hàm của tích: kết quả đúng là $2x\cos x-x^2\sin x$."),
 viet("vd", "Bài 4. Con lắc lò xo", r"Một vật dao động theo phương trình $x(t)=4\cos\left(2\pi t+\dfrac\pi3\right)$ (cm, giây).<br>a) Tìm vận tốc $v(t)=x'(t)$.<br>b) Tính vận tốc tại $t=0$ (làm tròn đến hàng phần mười).<br>c) Tốc độ lớn nhất của vật là bao nhiêu?",
      r"a) $v(t)=-8\pi\sin\left(2\pi t+\dfrac\pi3\right)$ (cm/s).<br>b) $v(0)=-8\pi\cdot\dfrac{\sqrt3}2\approx-21,8$ (cm/s).<br>c) $8\pi\approx25,1$ (cm/s).", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 45, mc=[
  C(r"Đạo hàm của hàm số $y=x^5$ là", "$5x^4$", ["$x^4$", "$5x^5$", "$4x^5$"], r"$(x^n)'=nx^{n-1}$."),
  C(r"Đạo hàm của hàm số $y=2x^3-4x+7$ là", "$6x^2-4$", ["$6x^2-4x$", "$6x^2+7$", "$2x^2-4$"], r"Tính từng số hạng."),
  C(r"Đạo hàm của hàm số $y=\sin x$ là", r"$\cos x$", [r"$-\cos x$", r"$-\sin x$", r"$\dfrac1{\cos^2x}$"], r"Công thức cơ bản."),
  C(r"Đạo hàm của hàm số $y=\cos x$ là", r"$-\sin x$", [r"$\sin x$", r"$-\cos x$", r"$\cos x$"], r"Công thức cơ bản."),
  C(r"Đạo hàm của hàm số $y=3^x$ là", r"$3^x\ln3$", ["$3^x$", r"$x\cdot3^{x-1}$", r"$\dfrac{3^x}{\ln3}$"], r"$(a^x)'=a^x\ln a$."),
  C(r"Đạo hàm của hàm số $y=\ln x$ (với $x>0$) là", r"$\dfrac1x$", ["$e^x$", r"$-\dfrac1{x^2}$", r"$\ln x$"], r"Công thức cơ bản."),
  C(r"Đạo hàm của hàm số $y=\log_2x$ (với $x>0$) là", r"$\dfrac1{x\ln2}$", [r"$\dfrac1x$", r"$\dfrac{\ln2}x$", r"$\dfrac1{2x}$"], r"$(\log_ax)'=\dfrac1{x\ln a}$."),
  C(r"Đạo hàm của hàm số $y=\sqrt x$ (với $x>0$) là", r"$\dfrac1{2\sqrt x}$", [r"$\dfrac1{\sqrt x}$", r"$2\sqrt x$", r"$-\dfrac1{2\sqrt x}$"], r"Công thức cơ bản."),
  C(r"Với $u$, $v$ có đạo hàm, $(uv)'$ bằng", "$u'v+uv'$", ["$u'v'$", "$u'v-uv'$", "$u'+v'$"], r"Quy tắc đạo hàm của tích."),
  C(r"Đạo hàm của hàm số $y=(3x+2)^4$ là", "$12(3x+2)^3$", ["$4(3x+2)^3$", "$3(3x+2)^3$", "$12(3x+2)^4$"], r"$4(3x+2)^3\cdot3$."),
  C(r"Đạo hàm của hàm số $y=e^{2x}$ là", "$2e^{2x}$", ["$e^{2x}$", "$2xe^{2x-1}$", r"$\dfrac12e^{2x}$"], r"$e^u\cdot u'$."),
  C(r"Đạo hàm của hàm số $y=\cos2x$ là", r"$-2\sin2x$", [r"$2\sin2x$", r"$-\sin2x$", r"$-2\cos2x$"], r"$-\sin u\cdot u'$."),
  C(r"Đạo hàm của hàm số $y=\dfrac1{x+1}$ là", r"$-\dfrac1{(x+1)^2}$", [r"$\dfrac1{(x+1)^2}$", "$1$", r"$-\dfrac1{x+1}$"], r"$\left(\dfrac1u\right)'=-\dfrac{u'}{u^2}$."),
  C(r"Cho $f(x)=x^3-2x$. Giá trị $f'(1)$ là", "$1$", ["$-1$", "$3$", "$5$"], r"$f'(x)=3x^2-2$."),
 ], tf=[
  F(r"Cho hàm số $y=x^2e^x$.", (r"$y'=2xe^x$.", 0, r"Phải dùng quy tắc tích: $2xe^x+x^2e^x$."), (r"$y'=xe^x(x+2)$.", 1, r"Đặt nhân tử chung."), (r"$y'(0)=0$.", 1, r"Thay $x=0$."), (r"Phương trình $y'=0$ có một nghiệm.", 0, r"Hai nghiệm $x=0$ và $x=-2$.")),
  F(r"Xét các đạo hàm sau.", (r"$(\tan x)'=\dfrac1{\cos^2x}$.", 1, r"Công thức cơ bản."), (r"$(\cot x)'=\dfrac1{\sin^2x}$.", 0, r"$(\cot x)'=-\dfrac1{\sin^2x}$."), (r"$(\ln3x)'=\dfrac1x$ với $x>0$.", 1, r"$\dfrac3{3x}$."), (r"$(5^{2x})'=2\cdot5^{2x}\ln5$.", 1, r"$a^u\ln a\cdot u'$.")),
 ], sa=[
  S(r"Cho $f(x)=x^4-2x^2+3$. Tính $f'(2)$.", 24, r"$4\cdot8-4\cdot2=24$."),
  S(r"Cho $f(x)=\dfrac{x+1}{x-1}$. Tính $f'(2)$.", -2, r"$f'(x)=\dfrac{-2}{(x-1)^2}$."),
  S(r"Cho $f(x)=\sqrt{2x+1}$. Tính $f'(0)$.", 1, r"$f'(x)=\dfrac1{\sqrt{2x+1}}$."),
  S(r"Cho $f(x)=3\sin x+4x$. Tính $f'(0)$.", 7, r"$3\cos0+4$."),
 ], es=[
  E(r"Tính đạo hàm:<br>a) $y=x^3-\dfrac{x^2}2+4\sqrt x$; &nbsp; b) $y=(2x-3)(x^2+5)$; &nbsp; c) $y=\dfrac{3x+1}{x-2}$; &nbsp; d) $y=2\sin x-5\cos x$.", r"a) $y'=3x^2-x+\dfrac2{\sqrt x}$.<br>b) $y'=2(x^2+5)+2x(2x-3)=6x^2-6x+10$.<br>c) $y'=\dfrac{3(x-2)-(3x+1)}{(x-2)^2}=-\dfrac7{(x-2)^2}$.<br>d) $y'=2\cos x+5\sin x$."),
  E(r"Tính đạo hàm:<br>a) $y=(x^2-1)^3$; &nbsp; b) $y=\sin(3x+1)$; &nbsp; c) $y=e^{1-2x}$; &nbsp; d) $y=\ln(4x+3)$.", r"a) $y'=6x(x^2-1)^2$.<br>b) $y'=3\cos(3x+1)$.<br>c) $y'=-2e^{1-2x}$.<br>d) $y'=\dfrac4{4x+3}$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 50, mc=[
  C(r"Đạo hàm của hàm số $y=\sqrt{x^2-2x}$ là", r"$\dfrac{x-1}{\sqrt{x^2-2x}}$", [r"$\dfrac{2x-2}{\sqrt{x^2-2x}}$", r"$\dfrac1{2\sqrt{x^2-2x}}$", r"$\dfrac{x-1}{2\sqrt{x^2-2x}}$"], r"$\dfrac{2x-2}{2\sqrt{x^2-2x}}$."),
  C(r"Đạo hàm của hàm số $y=\sin^2x$ là", r"$\sin2x$", [r"$2\sin x$", r"$\cos^2x$", r"$-\sin2x$"], r"$2\sin x\cos x$."),
  C(r"Đạo hàm của hàm số $y=\dfrac{\ln x}x$ là", r"$\dfrac{1-\ln x}{x^2}$", [r"$\dfrac{1+\ln x}{x^2}$", r"$\dfrac1{x^2}$", r"$\dfrac{\ln x-1}{x^2}$"], r"$\dfrac{\frac1x\cdot x-\ln x}{x^2}$."),
  C(r"Đạo hàm của hàm số $y=2^{x^2}$ là", r"$2x\cdot2^{x^2}\ln2$", [r"$2^{x^2}\ln2$", r"$x^2\cdot2^{x^2-1}$", r"$2x\cdot2^{x^2}$"], r"$a^u\ln a\cdot u'$."),
  C(r"Đạo hàm của hàm số $y=\log_3(x^2+1)$ là", r"$\dfrac{2x}{(x^2+1)\ln3}$", [r"$\dfrac{2x}{x^2+1}$", r"$\dfrac1{(x^2+1)\ln3}$", r"$\dfrac{2x\ln3}{x^2+1}$"], r"$\dfrac{u'}{u\ln a}$."),
  C(r"Hệ số góc của tiếp tuyến với đồ thị $y=x^3-3x^2$ tại điểm có hoành độ 1 là", "$-3$", ["$3$", "$-2$", "$0$"], r"$y'=3x^2-6x$."),
  C(r"Cho $f(x)=x^3-3x^2-9x$. Tập nghiệm của bất phương trình $f'(x)<0$ là", "$(-1;3)$", ["$(-3;1)$", r"$(-\infty;-1)\cup(3;+\infty)$", "$[-1;3]$"], r"$3(x^2-2x-3)<0$."),
  C(r"Đạo hàm của hàm số $y=\tan3x$ là", r"$\dfrac3{\cos^23x}$", [r"$\dfrac1{\cos^23x}$", r"$-\dfrac3{\sin^23x}$", r"$\dfrac3{\cos^2x}$"], r"$\dfrac{u'}{\cos^2u}$."),
  C(r"Cho $y=\dfrac{x^2+1}x$. $y'$ bằng", r"$1-\dfrac1{x^2}$", [r"$1+\dfrac1{x^2}$", "$2x$", r"$x-\dfrac1{x^2}$"], r"$y=x+\dfrac1x$."),
  C(r"Tiếp tuyến của đồ thị $y=\ln x$ tại điểm có hoành độ $e$ là", r"$y=\dfrac xe$", [r"$y=\dfrac xe+1$", "$y=x-e$", "$y=ex$"], r"$y'(e)=\dfrac1e$, $y=\dfrac1e(x-e)+1$."),
 ], tf=[
  F(r"Cho hàm số $y=\dfrac{2x+1}{x-1}$ có đồ thị $(C)$.", (r"$y'=\dfrac{-3}{(x-1)^2}$ với $x\ne1$.", 1, r"$2(x-1)-(2x+1)=-3$."), (r"Tiếp tuyến tại điểm có hoành độ 2 có hệ số góc $-3$.", 1, r"$y'(2)=-3$."), (r"Có tiếp tuyến của $(C)$ có hệ số góc dương.", 0, r"$y'<0$ với mọi $x\ne1$."), (r"Có hai tiếp tuyến của $(C)$ song song với đường thẳng $y=-3x$.", 1, r"$(x-1)^2=1\iff x=0$ hoặc $x=2$; hai tiếp tuyến $y=-3x-1$ và $y=-3x+11$.")),
  F(r"Cho hàm số $f(x)=\sin x+\cos x$.", (r"$f'(x)=\cos x-\sin x$.", 1, r"Tính từng số hạng."), (r"$f'(0)=1$.", 1, r"$1-0$."), (r"$f'\left(\dfrac\pi4\right)=\sqrt2$.", 0, r"$\dfrac{\sqrt2}2-\dfrac{\sqrt2}2=0$."), (r"$[f(x)]^2+[f'(x)]^2=2$ với mọi $x$.", 1, r"$(1+\sin2x)+(1-\sin2x)=2$.")),
 ], sa=[
  S(r"Cho $f(x)=(x-1)(x-2)(x-3)$. Tính $f'(1)$.", 2, r"$f'(1)=(1-2)(1-3)=2$."),
  S(r"Cho $f(x)=\ln(x^2-3x+4)$. Tính $f'(2)$.", 0.5, r"$\dfrac{2x-3}{x^2-3x+4}$ tại 2: $\dfrac12$."),
  S(r"Biết $f(x)=ax^2+bx$ có $f'(1)=7$, $f'(2)=11$. Tính $a+b$.", 5, r"$2a+b=7$, $4a+b=11$: $a=2$, $b=3$."),
  S(r"Cho $f(x)=\sqrt{x^2+5}$. Tính $3f'(2)$.", 2, r"$f'(x)=\dfrac x{\sqrt{x^2+5}}$, $f'(2)=\dfrac23$."),
 ], es=[
  E(r"Tính đạo hàm:<br>a) $y=x\sqrt{x^2+1}$; &nbsp; b) $y=\dfrac{\sin x}{1+\cos x}$; &nbsp; c) $y=e^{-x}(x^2-2)$; &nbsp; d) $y=\cos^3x$.", r"a) $\sqrt{x^2+1}+\dfrac{x^2}{\sqrt{x^2+1}}=\dfrac{2x^2+1}{\sqrt{x^2+1}}$.<br>b) $\dfrac{\cos x(1+\cos x)+\sin^2x}{(1+\cos x)^2}=\dfrac1{1+\cos x}$.<br>c) $e^{-x}(-x^2+2x+2)$.<br>d) $-3\cos^2x\sin x$."),
  E(r"Cho hàm số $y=x^3-3x^2+2$. Viết phương trình tiếp tuyến của đồ thị biết tiếp tuyến: a) có hệ số góc bằng 9; b) song song với trục hoành.", r"$y'=3x^2-6x$.<br>a) $3x^2-6x=9\iff x=-1$ hoặc $x=3$. $y(-1)=-2$, $y(3)=2$. Hai tiếp tuyến: $y=9x+7$ và $y=9x-25$.<br>b) $y'=0\iff x=0$ hoặc $x=2$: $y=2$ và $y=-2$."),
  E(r"Cho hàm số $f(x)=xe^{-x}$.<br>a) Tính $f'(x)$ và giải phương trình $f'(x)=0$.<br>b) Viết phương trình tiếp tuyến của đồ thị tại gốc tọa độ.", r"a) $f'(x)=e^{-x}-xe^{-x}=(1-x)e^{-x}$. $f'(x)=0\iff x=1$.<br>b) $f(0)=0$, $f'(0)=1$. Tiếp tuyến: $y=x$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
  C(r"Nhiệt độ cơ thể một người bệnh sau $t$ giờ là $T(t)=-0,1t^2+1,2t+37$ (°C). Tốc độ thay đổi nhiệt độ tại $t=2$ là", "$0,8$ °C/giờ", ["$39$ °C/giờ", "$1,2$ °C/giờ", "$-0,4$ °C/giờ"], r"$T'(t)=-0,2t+1,2$."),
  C(r"Khối lượng chất phóng xạ còn lại là $m(t)=100e^{-0,02t}$ (gam, năm). Tốc độ phân rã tại $t=0$ (giá trị $m'(0)$) là", "$-2$ gam/năm", ["$100$ gam/năm", "$-0,02$ gam/năm", "$2$ gam/năm"], r"$m'(t)=-2e^{-0,02t}$."),
  C(r"Cho hàm số $f(x)$ có $f(2)=3$, $f'(2)=-1$ và $g(x)=x\cdot f(x)$. Giá trị $g'(2)$ bằng", "$1$", ["$-1$", "$5$", "$-2$"], r"$g'(x)=f(x)+xf'(x)$ nên $g'(2)=3+2\cdot(-1)=1$."),
  C(r"Tiếp tuyến của đồ thị hàm số $y=\sqrt x$ tại điểm có hoành độ 4 là", r"$y=\dfrac14x+1$", [r"$y=\dfrac14x+2$", r"$y=\dfrac12x$", r"$y=\dfrac14x-1$"], r"$y'(4)=\dfrac1{2\sqrt4}=\dfrac14$, $y=\dfrac14(x-4)+2$."),
 ], tf=[
  F(r"Một quần thể vi khuẩn có số lượng $N(t)=\dfrac{1000}{1+9e^{-t}}$ (con, $t$ tính bằng giờ).", (r"Ban đầu có 100 con.", 1, r"$\dfrac{1000}{10}$."), (r"$N'(t)=\dfrac{9000e^{-t}}{(1+9e^{-t})^2}$.", 1, r"$-\dfrac{1000\cdot(-9e^{-t})}{(1+9e^{-t})^2}$."), (r"Tốc độ tăng ban đầu là 90 con/giờ.", 1, r"$N'(0)=\dfrac{9000}{100}$."), (r"Số lượng có lúc giảm.", 0, r"$N'(t)>0$ với mọi $t$.")),
 ], sa=[
  S(r"Vật chuyển động theo $s(t)=t^3-6t^2+9t$ (mét, giây). Vật đổi chiều lần đầu tại thời điểm $t$ bằng bao nhiêu giây?", 1, r"$v=3t^2-12t+9=0\iff t=1$ hoặc $t=3$.", "giây"),
  S(r"Lợi nhuận khi bán $x$ sản phẩm là $L(x)=-0,5x^2+60x-400$ (nghìn đồng). Tìm $x$ để $L'(x)=0$.", 60, r"$L'(x)=-x+60$."),
  S(r"Bán kính quả bóng đang bơm là $r(t)=2t$ (cm, giây). Thể tích $V=\dfrac43\pi r^3$. Tốc độ tăng thể tích tại $t=1$ là $k\pi$ (cm³/giây). Tìm $k$.", 32, r"$V=\dfrac{32}3\pi t^3$, $V'(1)=32\pi$."),
  S(r"Nhiệt độ của một cốc cà phê sau $t$ phút là $T(t)=25+60e^{-0,05t}$ (°C). Tại thời điểm $t=0$, nhiệt độ giảm với tốc độ bao nhiêu °C/phút?", 3, r"$T'(t)=-3e^{-0,05t}$, $T'(0)=-3$: nhiệt độ giảm 3 °C mỗi phút.", "°C/phút"),
 ], es=[
  E(r"Mực nước ở một cảng trong ngày là $h(t)=3+1,5\sin\left(\dfrac{\pi t}6\right)$ (mét, $t$ tính bằng giờ, $0\le t\le24$).<br>a) Tính $h'(t)$.<br>b) Lúc 2 giờ nước đang lên hay đang xuống, với tốc độ bao nhiêu (làm tròn đến hàng phần trăm)?", r"a) $h'(t)=1,5\cdot\dfrac\pi6\cos\left(\dfrac{\pi t}6\right)=\dfrac\pi4\cos\left(\dfrac{\pi t}6\right)$.<br>b) $h'(2)=\dfrac\pi4\cos\dfrac\pi3=\dfrac\pi8\approx0,39$ (m/giờ). Nước đang lên."),
  E(r"Cho hàm số $y=\dfrac x{x+1}$. Viết phương trình tiếp tuyến của đồ thị tại hai điểm có hệ số góc bằng 1, rồi tính khoảng cách giữa hai tiếp tuyến đó.", r"$y'=\dfrac1{(x+1)^2}=1\iff x=0$ hoặc $x=-2$. Hai điểm $(0;0)$, $(-2;2)$.<br>Tiếp tuyến: $y=x$ và $y=x+4$. Khoảng cách: $\dfrac4{\sqrt2}=2\sqrt2$."),
  E(r"Chứng minh hàm số $y=e^{2x}\sin x$ thỏa mãn $y'-2y=e^{2x}\cos x$.", r"$y'=2e^{2x}\sin x+e^{2x}\cos x=2y+e^{2x}\cos x$. Suy ra điều phải chứng minh."),
 ]),
]
