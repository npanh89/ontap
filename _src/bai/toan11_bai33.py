# Toan 11 (KNTT, tap 2) - Bai 33. Dao ham cap hai: phieu hoc tap + bai tap
from t11 import *
KEY = "toan11-bai33"
PHIEU = [
 chon("dn", "Hoạt động 1. Khái niệm đạo hàm cấp hai", r"Nếu hàm số $y'$ lại có đạo hàm thì đạo hàm của $y'$ gọi là đạo hàm cấp hai của $y$, kí hiệu $y''$ hoặc $f''(x)$. Xét $y=x^4-2x^3+x$.", r"""
  a) $y'=$ [[4x³ − 6x² + 1|4x³ − 6x²|x³ − 2x² + 1]].
  b) $y''=(y')'=$ [[12x² − 12x|12x² − 12x + 1|12x² − 6x]].
  c) $y''(1)=$ [[0|12|1]] ; $y''(-1)=$ [[24|0|−24]].""", phan=I),
 chon("tinh", "Hoạt động 2. Đạo hàm cấp hai của một số hàm số", r"Tính rồi chọn kết quả.", r"""
  $y=\sin x$ => [[y'' = −sin x|y'' = sin x|y'' = −cos x]]
  $y=e^{3x}$ => [[y'' = 9e³ˣ|y'' = 3e³ˣ|y'' = e³ˣ]]
  $y=\ln x$ => [[y'' = −1/x²|y'' = 1/x²|y'' = 1/x]]
  $y=5x-2$ => [[y'' = 0|y'' = 5|y'' = −2]]
  $y=\cos2x$ => [[y'' = −4cos 2x|y'' = 4cos 2x|y'' = −2sin 2x]]"""),
 chon("yn", "Hoạt động 3. Ý nghĩa cơ học", r"Vật chuyển động thẳng theo phương trình $s=s(t)$. Gia tốc tức thời tại thời điểm $t$ là $a(t)=s''(t)$. Cho $s(t)=t^3-3t^2+5t$ (mét, giây).", r"""
  a) Vận tốc $v(t)=s'(t)=$ [[3t² − 6t + 5|3t² − 6t|t² − 3t + 5]].
  b) Gia tốc $a(t)=v'(t)=$ [[6t − 6|6t|3t − 6]].
  c) Gia tốc tại $t=3$ là [[12 m/s²|14 m/s²|18 m/s²]].
  d) Gia tốc bằng 0 tại $t=$ [[1|2|0]] giây, khi đó vận tốc là [[2 m/s|5 m/s|0 m/s]]."""),
 viet("b1", "Bài 1. Tính đạo hàm cấp hai", r"Tính đạo hàm cấp hai của:<br>a) $y=x^5-4x^2+3$; &nbsp; b) $y=\dfrac1{x+2}$; &nbsp; c) $y=xe^x$; &nbsp; d) $y=\sin3x$.",
      r"a) $y'=5x^4-8x$, $y''=20x^3-8$.<br>b) $y'=-\dfrac1{(x+2)^2}$, $y''=\dfrac2{(x+2)^3}$.<br>c) $y'=(x+1)e^x$, $y''=(x+2)e^x$.<br>d) $y'=3\cos3x$, $y''=-9\sin3x$.", phan=II),
 viet("b2", "Bài 2. Chứng minh đẳng thức", r"Cho hàm số $y=2\sin x+3\cos x$. Chứng minh $y''+y=0$.",
      r"$y'=2\cos x-3\sin x$; $y''=-2\sin x-3\cos x=-y$. Vậy $y''+y=0$."),
 viet("vd", "Bài 3. Thang máy", r"Một thang máy đi lên, độ cao sau $t$ giây ($0\le t\le4$) là $h(t)=-\dfrac{t^3}4+\dfrac{3t^2}2$ (mét).<br>a) Tính vận tốc và gia tốc của thang máy tại thời điểm $t$.<br>b) Khi nào vận tốc lớn nhất? Vận tốc đó là bao nhiêu?<br>c) Tại $t=4$ thang máy đã dừng chưa, đang ở độ cao nào?",
      r"a) $v(t)=-\dfrac{3t^2}4+3t$ (m/s); $a(t)=-\dfrac{3t}2+3$ (m/s²).<br>b) $v(t)=-\dfrac34(t-2)^2+3$, lớn nhất tại $t=2$ (khi $a=0$), bằng 3 m/s.<br>c) $v(4)=-12+12=0$ nên đã dừng. $h(4)=-16+24=8$ (m).", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Đạo hàm cấp hai của hàm số $y=f(x)$ là", "đạo hàm của $f'(x)$", ["bình phương của $f'(x)$", "$2f'(x)$", "đạo hàm của $[f(x)]^2$"], r"$f''(x)=[f'(x)]'$."),
  C(r"Đạo hàm cấp hai của $y=x^3$ là", "$6x$", ["$3x^2$", "$6$", "$6x^2$"], r"$y'=3x^2$, $y''=6x$."),
  C(r"Đạo hàm cấp hai của $y=x^2-7x+1$ là", "$2$", ["$2x-7$", "$2x$", "$0$"], r"$y'=2x-7$."),
  C(r"Đạo hàm cấp hai của $y=\cos x$ là", r"$-\cos x$", [r"$\cos x$", r"$-\sin x$", r"$\sin x$"], r"$y'=-\sin x$."),
  C(r"Đạo hàm cấp hai của $y=e^x$ là", "$e^x$", ["$2e^x$", "$e^{2x}$", "$xe^x$"], r"$e^x$ không đổi khi lấy đạo hàm."),
  C(r"Đạo hàm cấp hai của $y=\dfrac1x$ là", r"$\dfrac2{x^3}$", [r"$-\dfrac2{x^3}$", r"$\dfrac1{x^3}$", r"$-\dfrac1{x^2}$"], r"$y'=-x^{-2}$, $y''=2x^{-3}$."),
  C(r"Đạo hàm cấp hai của $y=\sin2x$ là", r"$-4\sin2x$", [r"$4\sin2x$", r"$-2\sin2x$", r"$2\cos2x$"], r"$y'=2\cos2x$."),
  C(r"Vật chuyển động theo $s=s(t)$. Gia tốc tại thời điểm $t$ là", "$s''(t)$", ["$s'(t)$", "$s(t)$", r"$\dfrac{s(t)}{t^2}$"], r"Ý nghĩa cơ học của đạo hàm cấp hai."),
  C(r"Vật chuyển động theo $s(t)=2t^2+3t$ (mét, giây). Gia tốc của vật là", "$4$ m/s²", ["$2$ m/s²", "$3$ m/s²", "$7$ m/s²"], r"$s''=4$."),
  C(r"Cho $f(x)=x^4$. $f''(1)$ bằng", "$12$", ["$4$", "$24$", "$1$"], r"$f''(x)=12x^2$."),
  C(r"Cho $f(x)=e^{2x}$. $f''(0)$ bằng", "$4$", ["$2$", "$1$", "$0$"], r"$f''(x)=4e^{2x}$."),
  C(r"Nếu $f(x)=ax+b$ thì $f''(x)$ bằng", "$0$", ["$a$", "$b$", "$1$"], r"$f'(x)=a$ là hằng số."),
 ], tf=[
  F(r"Cho hàm số $f(x)=x^3-6x^2+9x$.", (r"$f'(x)=3x^2-12x+9$.", 1, r"Tính từng số hạng."), (r"$f''(x)=6x-12$.", 1, r"Đạo hàm của $f'(x)$."), (r"$f''(x)=0$ khi $x=-2$.", 0, r"Khi $x=2$."), (r"$f''(0)=-12$.", 1, r"Thay $x=0$.")),
  F(r"Một vật có vận tốc $v(t)=t^2-4t+10$ (m/s).", (r"Gia tốc $a(t)=2t-4$.", 1, r"$a=v'$."), (r"Tại $t=0$ gia tốc bằng 10 m/s².", 0, r"$a(0)=-4$."), (r"Gia tốc bằng 0 tại $t=2$.", 1, r"$2t-4=0$."), (r"Vận tốc nhỏ nhất của vật là 6 m/s.", 1, r"$(t-2)^2+6$.")),
 ], sa=[
  S(r"Cho $f(x)=2x^3-x$. Tính $f''(3)$.", 36, r"$f''=12x$."),
  S(r"Cho $f(x)=\sqrt x$. Tính $32f''(4)$.", -1, r"$f''(x)=-\dfrac1{4x\sqrt x}$, $f''(4)=-\dfrac1{32}$."),
  S(r"Vật chuyển động theo $s(t)=t^3+2t$ (mét, giây). Gia tốc tại $t=2$ là bao nhiêu m/s²?", 12, r"$s''=6t$.", "m/s²"),
 ], es=[
  E(r"Tính đạo hàm cấp hai:<br>a) $y=3x^4-5x^2+x$; &nbsp; b) $y=\ln(x+1)$; &nbsp; c) $y=x\cos x$.", r"a) $36x^2-10$.<br>b) $-\dfrac1{(x+1)^2}$.<br>c) $y'=\cos x-x\sin x$, $y''=-2\sin x-x\cos x$."),
  E(r"Vật chuyển động theo $s(t)=-t^3+9t^2+5$ (mét, giây, $0\le t\le6$). Tìm vận tốc tại thời điểm gia tốc bằng 0.", r"$v=-3t^2+18t$, $a=-6t+18=0\iff t=3$.<br>$v(3)=-27+54=27$ (m/s)."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Đạo hàm cấp hai của $y=(2x+1)^5$ là", "$80(2x+1)^3$", ["$20(2x+1)^3$", "$40(2x+1)^3$", "$10(2x+1)^4$"], r"$y'=10(2x+1)^4$, $y''=80(2x+1)^3$."),
  C(r"Đạo hàm cấp hai của $y=x\ln x$ là", r"$\dfrac1x$", [r"$\ln x+1$", r"$-\dfrac1{x^2}$", r"$1+\dfrac1x$"], r"$y'=\ln x+1$."),
  C(r"Đạo hàm cấp hai của $y=\cos^2x$ là", r"$-2\cos2x$", [r"$2\cos2x$", r"$-\sin2x$", r"$-4\cos2x$"], r"$y'=-\sin2x$."),
  C(r"Đạo hàm cấp hai của $y=e^{x^2}$ là", "$(4x^2+2)e^{x^2}$", ["$4x^2e^{x^2}$", "$2e^{x^2}$", "$(2x+2)e^{x^2}$"], r"$y'=2xe^{x^2}$, $y''=2e^{x^2}+4x^2e^{x^2}$."),
  C(r"Hàm số nào thỏa mãn $y''=-9y$?", r"$y=\sin3x$", [r"$y=\sin9x$", "$y=e^{3x}$", "$y=x^3$"], r"$(\sin3x)''=-9\sin3x$."),
  C(r"Cho $f(x)=x^3-3x^2+1$. Tiếp tuyến tại điểm có hoành độ là nghiệm của $f''(x)=0$ là", "$y=-3x+2$", ["$y=-3x-1$", "$y=3x-4$", "$y=-3x$"], r"$f''=6x-6=0\iff x=1$; $f(1)=-1$, $f'(1)=-3$."),
  C(r"Cho $f(x)=\dfrac x{x-1}$. $f''(2)$ bằng", "$2$", ["$-1$", "$-2$", "$1$"], r"$f'=-\dfrac1{(x-1)^2}$, $f''=\dfrac2{(x-1)^3}$."),
  C(r"Cho $f(x)=ax^3+bx^2$ có $f''(0)=4$, $f''(1)=10$. Khi đó $a+b$ bằng", "$3$", ["$2$", "$5$", "$6$"], r"$f''=6ax+2b$: $b=2$, $a=1$."),
 ], tf=[
  F(r"Cho $y=e^{-x}\sin x$.", (r"$y'=e^{-x}(\cos x-\sin x)$.", 1, r"Quy tắc tích."), (r"$y''=-2e^{-x}\cos x$.", 1, r"$-e^{-x}(\cos x-\sin x)+e^{-x}(-\sin x-\cos x)$."), (r"$y''+2y'+2y=0$.", 1, r"$-2\cos x+2\cos x-2\sin x+2\sin x=0$ (nhân với $e^{-x}$)."), (r"$y''(0)=2$.", 0, r"$y''(0)=-2$.")),
  F(r"Con lắc dao động theo $x(t)=5\cos2t$ (cm, giây).", (r"Vận tốc $v(t)=-10\sin2t$.", 1, r"$x'(t)$."), (r"Gia tốc $a(t)=-20\cos2t$.", 1, r"$v'(t)$."), (r"$a(t)=-4x(t)$.", 1, r"$-20\cos2t=-4\cdot5\cos2t$."), (r"Gia tốc có độ lớn cực đại là 10 cm/s².", 0, r"Là 20 cm/s².")),
 ], sa=[
  S(r"Cho $f(x)=\ln(2x+1)$. Tính $f''(0)$.", -4, r"$f''=-\dfrac4{(2x+1)^2}$."),
  S(r"Cho $f(x)=(x-1)^4$. Có bao nhiêu số nguyên $x$ thỏa mãn $f''(x)\le48$?", 5, r"$12(x-1)^2\le48\iff-1\le x\le3$."),
  S(r"Vật chuyển động theo $s(t)=\dfrac{t^4}{12}-t^3+4t^2$ (mét, giây). Gia tốc nhỏ nhất của vật là bao nhiêu m/s²?", -1, r"$a=t^2-6t+8=(t-3)^2-1$.", "m/s²"),
 ], es=[
  E(r"Cho $y=\sqrt{2x-x^2}$ với $0<x<2$. Chứng minh $y^3\cdot y''+1=0$.", r"$y'=\dfrac{1-x}y$. $y''=\dfrac{-y-(1-x)y'}{y^2}=\dfrac{-y^2-(1-x)^2}{y^3}=\dfrac{-(2x-x^2)-(1-2x+x^2)}{y^3}=-\dfrac1{y^3}$.<br>Vậy $y^3y''+1=0$."),
  E(r"Tìm các số $a$, $b$ để hàm số $y=a\sin x+b\cos x$ thỏa mãn $y(0)=2$ và $y''\left(\dfrac\pi2\right)=3$.", r"$y(0)=b=2$. $y''=-a\sin x-b\cos x$, $y''\left(\dfrac\pi2\right)=-a=3$ nên $a=-3$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
  C(r"Một chất điểm chuyển động theo $s(t)=-\dfrac13t^3+4t^2$ (mét, giây). Vận tốc lớn nhất của chất điểm là", "$16$ m/s", ["$8$ m/s", "$4$ m/s", r"$\dfrac{128}3$ m/s"], r"$v=-t^2+8t=-(t-4)^2+16$."),
  C(r"Một vật nặng rơi theo $s(t)=\dfrac12gt^2$ với $g=9,8$ m/s². Gia tốc của vật", "luôn bằng 9,8 m/s²", ["tăng dần theo thời gian", "bằng 4,9 m/s²", "giảm dần theo thời gian"], r"$s''=g$."),
  C(r"Cho $y=\sin x$. Đạo hàm cấp hai của $y'$ bằng", r"$-\cos x$", [r"$\cos x$", r"$\sin x$", r"$-\sin x$"], r"$y'=\cos x$, $(\cos x)''=-\cos x$."),
 ], tf=[
  F(r"Một xe chạy thử có quãng đường $s(t)=2t^3-15t^2+48t$ (mét, giây, $0\le t\le5$).", (r"Vận tốc ban đầu là 48 m/s.", 1, r"$v=6t^2-30t+48$."), (r"Gia tốc tại $t=1$ là $-18$ m/s².", 1, r"$a=12t-30$."), (r"Trong 2 giây đầu xe giảm tốc.", 1, r"$a<0$ khi $t<2,5$, mà $v>0$."), (r"Vận tốc nhỏ nhất là 12 m/s.", 0, r"$v(2,5)=37,5-75+48=10,5$ m/s.")),
 ], sa=[
  S(r"Doanh số của một cửa hàng sau $t$ tuần quảng cáo là $S(t)=-t^3+12t^2+20$ (triệu đồng). Tốc độ tăng doanh số lớn nhất tại tuần thứ mấy?", 4, r"$S'=-3t^2+24t$ lớn nhất khi $S''=-6t+24=0$."),
  S(r"Một vật dao động theo $x(t)=3\sin(4t)$ (cm, giây). Độ lớn cực đại của gia tốc là bao nhiêu cm/s²?", 48, r"$x''=-48\sin4t$.", "cm/s²"),
 ], es=[
  E(r"Một tàu lượn chạy trên đoạn ray thẳng, $s(t)=t^3-9t^2+24t$ (mét, giây, $0\le t\le5$).<br>a) Khi nào vận tốc bằng 0?<br>b) Khi nào gia tốc bằng 0?<br>c) Trong khoảng thời gian nào tàu chạy lùi?", r"$v=3t^2-18t+24=3(t-2)(t-4)$; $a=6t-18$.<br>a) $t=2$ và $t=4$.<br>b) $t=3$.<br>c) $v<0$ khi $2<t<4$ nên tàu chạy lùi trong khoảng từ giây thứ 2 đến giây thứ 4."),
  E(r"Cho $f(x)=\cos2x$. Tính $f''(x)$, rồi tính đạo hàm của $f''(x)$ hai lần nữa. Em có nhận xét gì về đạo hàm sau mỗi hai lần lấy?", r"$f''(x)=-4\cos2x$. Lấy đạo hàm hai lần nữa: $16\cos2x$.<br>Cứ sau hai lần lấy đạo hàm, hàm số được nhân với $-4$."),
 ]),
]
