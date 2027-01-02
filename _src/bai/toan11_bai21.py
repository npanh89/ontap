# Toan 11 (KNTT, tap 2) - Bai 21. Phuong trinh, bat phuong trinh mu va logarit: phieu hoc tap + bai tap
from t11 import *
KEY = "toan11-bai21"
PHIEU = [
 chon("ptm", "Hoạt động 1. Phương trình mũ", r"Phương trình mũ cơ bản có dạng $a^x=b$ ($a>0$, $a\ne1$).", r"""
  a) Nếu $b>0$ thì phương trình $a^x=b$ có nghiệm duy nhất [[x = logₐb|x = log_b a|x = b/a]]. Nếu $b\le0$ thì phương trình [[vô nghiệm|có một nghiệm|có vô số nghiệm]].
  b) Phương trình $3^x=7$ có nghiệm [[x = log₃7|x = log₇3|x = 7/3]].
  c) Để giải $2^{x-1}=8$, ta viết $8=$ [[2³|2⁴|4²]] nên $x-1=$ [[3|4|8]], tức là $x=$ [[4|3|9]].
  d) Tổng quát: $a^{f(x)}=a^{g(x)}\iff$ [[f(x) = g(x)|f(x) > g(x)|f(x) + g(x) = 0]].""", phan=I),
 chon("ptl", "Hoạt động 2. Phương trình lôgarit", r"Phương trình lôgarit cơ bản có dạng $\log_ax=b$ ($a>0$, $a\ne1$).", r"""
  a) Phương trình $\log_ax=b$ luôn có nghiệm duy nhất [[x = aᵇ|x = bᵃ|x = a·b]]. Chẳng hạn $\log_2x=5$ có nghiệm $x=$ [[32|10|25]].
  b) Giải phương trình $\log_2x+\log_2(x-2)=3$. Điều kiện: [[x > 2|x > 0|x < 2]].
  c) Phương trình trở thành $\log_2[x(x-2)]=3$, tức là $x^2-2x=$ [[8|3|6]].
  d) Giải được $x=4$ hoặc $x=-2$. Đối chiếu điều kiện, nghiệm của phương trình là [[x = 4|x = −2|x = 4 và x = −2]].""", ghi="Với phương trình lôgarit, em nhớ viết điều kiện trước và đối chiếu nghiệm ở cuối."),
 chon("bpt", "Hoạt động 3. Bất phương trình mũ và lôgarit", r"Chiều của bất phương trình phụ thuộc vào cơ số.", r"""
  a) Khi $a>1$: $a^u>a^v\iff$ [[u > v|u < v|u = v]]. Khi $0<a<1$: $a^u>a^v\iff$ [[u < v|u > v|u = v]].
  $2^x>16$ => [[x > 4|x < 4|x > 8]]
  $\left(\dfrac13\right)^x\ge9$ => [[x ≤ −2|x ≥ −2|x ≤ 2]]
  $\log_3x<2$ => [[0 < x < 9|x < 9|x > 9]]
  $\log_{\frac12}x>3$ => [[0 < x < 1/8|x > 1/8|x < 1/8]]""", ghi=r"Với bất phương trình lôgarit, luôn phải kèm điều kiện biểu thức trong lôgarit dương."),
 viet("b1", "Bài 1. Giải phương trình", r"Giải các phương trình:<br>a) $5^{2x-1}=125$; &nbsp; b) $4^x=8^{x-1}$; &nbsp; c) $\log_3(2x+1)=2$; &nbsp; d) $\log_5(x+4)=\log_5(2x-1)$.",
      r"a) $2x-1=3\iff x=2$.<br>b) $2^{2x}=2^{3x-3}\iff2x=3x-3\iff x=3$.<br>c) $2x+1=9\iff x=4$.<br>d) Điều kiện $x>\dfrac12$. $x+4=2x-1\iff x=5$ (thỏa mãn).", phan=II),
 viet("b2", "Bài 2. Giải bất phương trình", r"Giải các bất phương trình:<br>a) $0,5^{x+1}>0,25$; &nbsp; b) $3^{x^2}\le3^{2x+3}$; &nbsp; c) $\log_2(x-3)\ge1$; &nbsp; d) $\log_{0,2}(x+1)>\log_{0,2}(5-x)$.",
      r"a) $0,25=0,5^2$, cơ số nhỏ hơn 1 nên $x+1<2\iff x<1$.<br>b) $x^2-2x-3\le0\iff-1\le x\le3$.<br>c) $x-3\ge2\iff x\ge5$.<br>d) Cơ số nhỏ hơn 1: $0<x+1<5-x\iff-1<x<2$."),
 viet("b3", "Bài 3. Tìm chỗ sai", r"Bạn Lan giải: $\log_2x<3\iff x<2^3\iff x<8$. Lời giải này thiếu gì? Em sửa lại.",
      r"Thiếu điều kiện $x>0$. Lời giải đúng: $\log_2x<3\iff0<x<8$."),
 viet("vd", "Bài 4. Gửi tiết kiệm", r"Cô Hoa gửi 100 triệu đồng vào ngân hàng theo thể thức lãi kép, lãi suất 6%/năm, kì hạn 1 năm. Số tiền sau $n$ năm là $A=100\cdot1,06^n$ (triệu đồng).<br>a) Sau ít nhất bao nhiêu năm cô Hoa có hơn 150 triệu đồng?<br>b) Nếu muốn có ít nhất 200 triệu đồng thì phải gửi ít nhất bao nhiêu năm?",
      r"a) $1,06^n>1,5\iff n>\log_{1,06}1,5\approx6,96$. Vậy ít nhất 7 năm.<br>b) $1,06^n\ge2\iff n\ge\log_{1,06}2\approx11,9$. Vậy ít nhất 12 năm.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 45, mc=[
  C(r"Nghiệm của phương trình $2^x=32$ là", "$x=5$", ["$x=16$", "$x=4$", "$x=6$"], r"$32=2^5$."),
  C(r"Nghiệm của phương trình $5^x=3$ là", r"$x=\log_53$", [r"$x=\log_35$", r"$x=\dfrac35$", r"$x=\sqrt[5]3$"], r"$a^x=b\iff x=\log_ab$ với $b>0$."),
  C(r"Phương trình nào sau đây vô nghiệm?", r"$3^x=-1$", [r"$3^x=1$", r"$\log_3x=-1$", r"$3^x=\dfrac13$"], r"$3^x>0$ với mọi $x$ nên $3^x=-1$ vô nghiệm."),
  C(r"Nghiệm của phương trình $\log_4x=2$ là", "$x=16$", ["$x=8$", "$x=2$", r"$x=\dfrac12$"], r"$x=4^2=16$."),
  C(r"Nghiệm của phương trình $3^{x+2}=27$ là", "$x=1$", ["$x=3$", "$x=5$", "$x=7$"], r"$x+2=3\iff x=1$."),
  C(r"Nghiệm của phương trình $\log_2(x-5)=3$ là", "$x=13$", ["$x=11$", "$x=14$", "$x=8$"], r"$x-5=8\iff x=13$."),
  C(r"Điều kiện xác định của phương trình $\log_3(x-1)=\log_3(7-x)$ là", "$1<x<7$", ["$x>1$", "$x<7$", "$x>7$"], r"$x-1>0$ và $7-x>0$."),
  C(r"Tập nghiệm của bất phương trình $2^x>8$ là", r"$(3;+\infty)$", [r"$(-\infty;3)$", r"$[3;+\infty)$", r"$(4;+\infty)$"], r"$2^x>2^3\iff x>3$."),
  C(r"Tập nghiệm của bất phương trình $\left(\dfrac12\right)^x\ge4$ là", r"$(-\infty;-2]$", [r"$[-2;+\infty)$", r"$(-\infty;2]$", r"$[2;+\infty)$"], r"$4=\left(\dfrac12\right)^{-2}$, cơ số nhỏ hơn 1 nên $x\le-2$."),
  C(r"Tập nghiệm của bất phương trình $\log_5x<1$ là", "$(0;5)$", [r"$(-\infty;5)$", r"$(5;+\infty)$", "$(0;1)$"], r"$0<x<5$."),
  C(r"Tập nghiệm của bất phương trình $\log_{0,3}x\le\log_{0,3}2$ là", r"$[2;+\infty)$", ["$(0;2]$", r"$(-\infty;2]$", r"$(2;+\infty)$"], r"Cơ số nhỏ hơn 1 nên $x\ge2$ (khi đó $x>0$ luôn đúng)."),
  C(r"Nghiệm của phương trình $e^{x}=5$ là", r"$x=\ln5$", [r"$x=\log5$", r"$x=5e$", r"$x=\dfrac5e$"], r"$x=\log_e5=\ln5$."),
  C(r"Nghiệm của phương trình $7^{2x}=7^{x+4}$ là", "$x=4$", ["$x=2$", r"$x=\dfrac43$", "$x=-4$"], r"$2x=x+4\iff x=4$."),
  C(r"Tập nghiệm của bất phương trình $3^x>-2$ là", r"$\mathbb R$", [r"$\varnothing$", r"$(0;+\infty)$", r"$(\log_32;+\infty)$"], r"$3^x>0>-2$ với mọi $x$."),
 ], tf=[
  F(r"Xét phương trình $\log_2(x+1)+\log_2(x-1)=3$.", (r"Điều kiện xác định là $x>1$.", 1, r"$x+1>0$ và $x-1>0$."), (r"Phương trình trở thành $x^2-1=8$.", 1, r"$\log_2[(x+1)(x-1)]=3$."), (r"Phương trình có hai nghiệm.", 0, r"$x=\pm3$, loại $x=-3$ vì không thỏa mãn điều kiện."), (r"Nghiệm của phương trình là $x=3$.", 1, r"$x=3>1$.")),
  F(r"Xét các phép biến đổi.", (r"$0,7^x<0,7^3\iff x<3$.", 0, r"Cơ số nhỏ hơn 1: $x>3$."), (r"$5^x\ge1\iff x\ge0$.", 1, r"$1=5^0$."), (r"$\log_3x>2\iff x>9$.", 1, r"$x>3^2$."), (r"$\ln x<0\iff x<1$.", 0, r"Thiếu điều kiện: $0<x<1$.")),
 ], sa=[
  S(r"Tìm nghiệm của phương trình $9^{x}=27$.", 1.5, r"$3^{2x}=3^3\iff x=\dfrac32$."),
  S(r"Tìm nghiệm của phương trình $\log_3(2x-1)=3$.", 14, r"$2x-1=27\iff x=14$."),
  S(r"Bất phương trình $2^{x}<50$ có bao nhiêu nghiệm nguyên dương?", 5, r"$x<\log_250\approx5,64$: $x\in\{1;2;3;4;5\}$."),
  S(r"Bất phương trình $\log_2x\le3$ có bao nhiêu nghiệm nguyên?", 8, r"$0<x\le8$: có 8 số nguyên."),
 ], es=[
  E(r"Giải các phương trình:<br>a) $3^{x-1}=\dfrac19$; &nbsp; b) $2^{x^2-3x}=\dfrac14$; &nbsp; c) $\log(x-3)=1$; &nbsp; d) $\ln x+\ln(x+1)=\ln6$.", r"a) $x-1=-2\iff x=-1$.<br>b) $x^2-3x=-2\iff x=1$ hoặc $x=2$.<br>c) $x-3=10\iff x=13$.<br>d) Điều kiện $x>0$. $x^2+x=6\iff x=2$ hoặc $x=-3$ (loại). Nghiệm $x=2$."),
  E(r"Giải các bất phương trình:<br>a) $4^{x}\ge\dfrac1{16}$; &nbsp; b) $\left(\dfrac25\right)^{x-1}<\left(\dfrac25\right)^{3-x}$; &nbsp; c) $\log_{\frac13}(x-2)\ge-1$.", r"a) $4^x\ge4^{-2}\iff x\ge-2$.<br>b) Cơ số nhỏ hơn 1: $x-1>3-x\iff x>2$.<br>c) $0<x-2\le\left(\dfrac13\right)^{-1}=3\iff2<x\le5$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 50, mc=[
  C(r"Tổng các nghiệm của phương trình $2^{x^2-5x+6}=1$ là", "$5$", ["$6$", "$-5$", "$1$"], r"$x^2-5x+6=0\iff x=2$ hoặc $x=3$. Tổng bằng 5."),
  C(r"Nghiệm của phương trình $\left(\dfrac13\right)^{x-2}=9^{x}$ là", r"$x=\dfrac23$", [r"$x=-2$", r"$x=2$", r"$x=-\dfrac23$"], r"$3^{2-x}=3^{2x}\iff x=\dfrac23$."),
  C(r"Số nghiệm của phương trình $\log_3x+\log_3(x-6)=3$ là", "$1$", ["$2$", "$0$", "$3$"], r"Điều kiện $x>6$. $x^2-6x-27=0\iff x=9$ hoặc $x=-3$ (loại)."),
  C(r"Nghiệm của phương trình $3^x=2^{x+1}$ là", r"$x=\log_{1,5}2$", [r"$x=\log_21,5$", r"$x=\log_32$", "$x=1$"], r"Chia hai vế cho $2^x$: $\left(\dfrac32\right)^x=2$."),
  C(r"Tích các nghiệm của phương trình $\log_3(x^2-6x+14)=2$ là", "$5$", ["$6$", "$9$", "$14$"], r"$x^2-6x+14=9\iff x=1$ hoặc $x=5$."),
  C(r"Tập nghiệm của bất phương trình $3^{x^2-2x}<27$ là", "$(-1;3)$", [r"$(-\infty;-1)\cup(3;+\infty)$", "$(-3;1)$", r"$(-\infty;3)$"], r"$x^2-2x-3<0\iff-1<x<3$."),
  C(r"Tập nghiệm của bất phương trình $\log_{\frac12}(x-1)>-2$ là", "$(1;5)$", [r"$(5;+\infty)$", r"$(-\infty;5)$", r"$(1;+\infty)$"], r"$0<x-1<4\iff1<x<5$."),
  C(r"Tập nghiệm của bất phương trình $\log_2(3x-2)>\log_2(6-5x)$ là", r"$\left(1;\dfrac65\right)$", [r"$(1;+\infty)$", r"$\left(\dfrac23;1\right)$", r"$\left(\dfrac23;\dfrac65\right)$"], r"$3x-2>6-5x>0\iff x>1$ và $x<\dfrac65$."),
  C(r"Phương trình $3^x=m-2$ có nghiệm khi và chỉ khi", "$m>2$", [r"$m\ge2$", "$m>0$", r"$m\ne2$"], r"Cần $m-2>0$."),
  C(r"Nghiệm của phương trình $2^x=3^{x}$ là", "$x=0$", ["$x=1$", "Vô nghiệm", r"$x=\log_23$"], r"$\left(\dfrac23\right)^x=1\iff x=0$."),
 ], tf=[
  F(r"Xét phương trình $4^{x-1}=8^{3-x}$.", (r"Phương trình tương đương với $2^{2x-2}=2^{9-3x}$.", 1, r"$4=2^2$, $8=2^3$."), (r"Phương trình tương đương với $2x-2=9-3x$.", 1, r"Hai lũy thừa cùng cơ số 2 bằng nhau khi số mũ bằng nhau."), (r"Nghiệm của phương trình là $x=2$.", 0, r"$5x=11\iff x=2,2$."), (r"Nghiệm của phương trình thuộc khoảng $(2;3)$.", 1, r"$x=2,2$.")),
  F(r"Xét bất phương trình $\log_{0,5}(x+2)\ge\log_{0,5}(2x-1)$.", (r"Điều kiện là $x>\dfrac12$.", 1, r"$x+2>0$ và $2x-1>0$."), (r"Bất phương trình tương đương với $x+2\ge2x-1$ (kèm điều kiện).", 0, r"Cơ số nhỏ hơn 1 nên đổi chiều: $x+2\le2x-1$."), (r"Tập nghiệm là $[3;+\infty)$.", 1, r"$x+2\le2x-1\iff x\ge3$, thỏa mãn điều kiện."), (r"$x=1$ là một nghiệm.", 0, r"$1<3$ nên không phải nghiệm.")),
 ], sa=[
  S(r"Tìm nghiệm của phương trình $2^{x+1}+2^{x-1}=40$.", 4, r"$2^x\left(2+\dfrac12\right)=40\iff2^x=16\iff x=4$."),
  S(r"Tìm nghiệm của phương trình $\log_2x+\log_4x=6$.", 16, r"$\dfrac32\log_2x=6\iff\log_2x=4\iff x=16$."),
  S(r"Bất phương trình $\left(\dfrac12\right)^{x^2-4x}>\dfrac1{32}$ có bao nhiêu nghiệm nguyên?", 5, r"$x^2-4x<5\iff-1<x<5$: $0;1;2;3;4$ gồm 5 số."),
  S(r"Nghiệm nguyên nhỏ nhất của bất phương trình $\log_3(2x+5)>2$ là bao nhiêu?", 3, r"$2x+5>9\iff x>2$. Số nguyên nhỏ nhất là 3."),
 ], es=[
  E(r"Giải các phương trình:<br>a) $5^{x^2-2x}=125$; &nbsp; b) $\log_2(x^2-3x+4)=\log_2(x+1)$; &nbsp; c) $3^{x}\cdot2^{x+1}=72$.", r"a) $x^2-2x=3\iff x=-1$ hoặc $x=3$.<br>b) $x+1>0$ và $x^2-4x+3=0$: $x=1$ hoặc $x=3$ (đều thỏa mãn).<br>c) $2\cdot6^x=72\iff6^x=36\iff x=2$."),
  E(r"Giải các bất phương trình:<br>a) $9^x\le3^{x+4}$; &nbsp; b) $\log_2(x-1)+\log_2(x+1)<3$.", r"a) $3^{2x}\le3^{x+4}\iff2x\le x+4\iff x\le4$.<br>b) Điều kiện $x>1$. $x^2-1<8\iff-3<x<3$. Kết hợp: $1<x<3$."),
  E(r"Tìm tất cả giá trị của $m$ để phương trình $\log_2(x-1)=\log_2(2x-m)$ có nghiệm.", r"Điều kiện $x>1$. Phương trình cho $x-1=2x-m\iff x=m-1$.<br>Cần $m-1>1\iff m>2$ (khi đó $2x-m=x-1>0$)."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 55, mc=[
  C(r"Số lượng vi khuẩn sau $t$ giờ là $N=1000\cdot2^t$. Thời gian để số vi khuẩn đạt 32000 con là", "5 giờ", ["4 giờ", "32 giờ", "16 giờ"], r"$2^t=32\iff t=5$."),
  C(r"Chất phóng xạ có chu kì bán rã 8 ngày, khối lượng còn lại sau $t$ ngày là $m=m_0\cdot2^{-\frac t8}$. Sau bao nhiêu ngày thì còn lại $\dfrac18$ khối lượng ban đầu?", "24 ngày", ["16 ngày", "64 ngày", "32 ngày"], r"$2^{-\frac t8}=2^{-3}\iff t=24$."),
  C(r"Số nghiệm nguyên của bất phương trình $\log_2(x-1)\le3$ là", "$8$", ["$9$", "$7$", "$10$"], r"$0<x-1\le8\iff1<x\le9$: có 8 số nguyên."),
  C(r"Mức cường độ âm là $L=10\log\dfrac I{I_0}$ (dB), $I_0=10^{-12}$ W/m². Muốn $L\le80$ dB thì cường độ âm $I$ (W/m²) phải thỏa mãn", r"$I\le10^{-4}$", [r"$I\le10^{-8}$", r"$I\le10^{-2}$", r"$I\ge10^{-4}$"], r"$\log\dfrac I{I_0}\le8\iff I\le10^8\cdot10^{-12}=10^{-4}$."),
 ], tf=[
  F(r"Dân số một thành phố sau $t$ năm là $P=5\cdot e^{0,012t}$ (triệu người).", (r"Dân số ban đầu là 5 triệu người.", 1, r"$P(0)=5$."), (r"Để tìm năm dân số đạt 6 triệu, ta giải $e^{0,012t}=1,2$.", 1, r"$5e^{0,012t}=6$."), (r"Nghiệm của phương trình đó là $t=\dfrac{1,2}{0,012}=100$.", 0, r"$t=\dfrac{\ln1,2}{0,012}\approx15,2$."), (r"Sau 16 năm, dân số vượt 6 triệu người.", 1, r"$16>15,2$ và hàm số đồng biến.")),
 ], sa=[
  S(r"Gửi 200 triệu đồng, lãi kép 5%/năm, kì hạn 1 năm. Sau ít nhất bao nhiêu năm thì số tiền (cả vốn lẫn lãi) vượt 260 triệu đồng?", 6, r"$1,05^n>1,3\iff n>\log_{1,05}1,3\approx5,38$. Ít nhất 6 năm.", "năm"),
  S(r"Nồng độ thuốc trong máu sau $t$ giờ là $C=12\cdot0,8^t$ (mg/l). Sau ít nhất bao nhiêu giờ (số nguyên) thì nồng độ dưới 3 mg/l?", 7, r"$0,8^t<0,25\iff t>\log_{0,8}0,25\approx6,2$. Ít nhất 7 giờ.", "giờ"),
  S(r"Dùng máy tính cầm tay, tìm nghiệm của phương trình $3^x=7$ (làm tròn đến hàng phần trăm).", 1.77, r"$x=\log_37\approx1,77$."),
  S(r"Một tách trà nguội theo công thức $T=22+70e^{-0,04t}$ (°C), $t$ tính bằng phút. Sau bao nhiêu phút trà còn 50 °C (làm tròn đến hàng đơn vị)?", 23, r"$e^{-0,04t}=0,4\iff t=-\dfrac{\ln0,4}{0,04}\approx22,9$.", "phút"),
  S(r"Có bao nhiêu số nguyên $x$ thỏa mãn $(3^x-9)(\log_2x-4)<0$?", 13, r"Điều kiện $x>0$. Hai thừa số trái dấu khi $2<x<16$: có 13 số nguyên."),
 ], es=[
  E(r"Một người vay 500 triệu đồng, mỗi năm nợ tăng theo lãi kép 9%. Nếu không trả gì thì sau ít nhất bao nhiêu năm (tròn năm) khoản nợ vượt 1 tỉ đồng?", r"Nợ sau $n$ năm: $500\cdot1,09^n$ (triệu đồng).<br>$500\cdot1,09^n>1000\iff n>\log_{1,09}2\approx8,04$.<br>Vậy sau ít nhất 9 năm."),
  E(r"Một chiếc xe giá 800 triệu đồng, mỗi năm giảm 15% giá trị so với năm trước.<br>a) Viết công thức giá trị xe sau $n$ năm.<br>b) Sau ít nhất bao nhiêu năm (tròn năm) thì giá trị xe dưới 400 triệu đồng?", r"a) $T_n=800\cdot0,85^n$ (triệu đồng).<br>b) $800\cdot0,85^n<400\iff0,85^n<0,5$ $\iff n>\log_{0,85}0,5\approx4,27$ (cơ số nhỏ hơn 1 nên đổi chiều). Vậy sau ít nhất 5 năm."),
  E(r"Độ pH của nước ao nuôi tôm cần nằm trong khoảng từ 7,5 đến 8,5. Biết $\text{pH}=-\log[H^+]$. Hỏi nồng độ $[H^+]$ (mol/lít) phải nằm trong khoảng nào?", r"$7,5\le-\log[H^+]\le8,5\iff-8,5\le\log[H^+]\le-7,5$.<br>Vậy $10^{-8,5}\le[H^+]\le10^{-7,5}$, tức là từ khoảng $3,16\cdot10^{-9}$ đến khoảng $3,16\cdot10^{-8}$ (mol/lít)."),
  E(r"Độ lớn của một trận động đất là $M=\log\dfrac A{A_0}$, với $A$ là biên độ rung chấn tối đa, $A_0$ là biên độ chuẩn.<br>a) Một trận động đất có độ lớn từ 5 đến 6. Tính khoảng giá trị của $A$ theo $A_0$.<br>b) Trận động đất 6,5 độ có biên độ gấp khoảng bao nhiêu lần trận 5 độ (làm tròn đến hàng đơn vị)?", r"a) $5\le\log\dfrac A{A_0}\le6\iff10^5A_0\le A\le10^6A_0$.<br>b) Biên độ lần lượt là $10^{6,5}A_0$ và $10^5A_0$. Tỉ số bằng $10^{1,5}\approx32$ (lần)."),
 ]),
]
