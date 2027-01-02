# Toan 11 (KNTT, tap 1) - Bai 4. Phuong trinh luong giac co ban: phieu hoc tap + bai tap
from t11 import *
from hinh11 import dt_lg, dtlg
import math
KEY = "toan11-bai4"
H = dt_lg([(math.sin, -2, 2), (lambda x: .5, -2, 2)], nhan=[(1.45, .8, "y = ½")])
PHIEU = [
 chon("td", "Hoạt động 1. Phương trình tương đương", r"Hai phương trình tương đương khi chúng có cùng tập nghiệm.", r"""
  a) $2x-4=0$ và $x^2-4=0$ [[không tương đương|tương đương]].
  b) $3\sin x=\dfrac32$ và $\sin x=\dfrac12$ [[tương đương|không tương đương]] vì ta chỉ chia hai vế cho [[3|sin x|2]].""", phan=I),
 chon("sin", "Hoạt động 2. Phương trình sin x = m và cos x = m", r"Quan sát đồ thị hàm số $y=\sin x$ và đường thẳng $y=\dfrac12$." + H, r"""
  a) Nếu $|m|>1$ thì phương trình $\sin x=m$ [[vô nghiệm|có một nghiệm|có vô số nghiệm]].
  b) Trên $[0;2\pi]$, phương trình $\sin x=\dfrac12$ có hai nghiệm là [[π/6 và 5π/6|π/3 và 2π/3|π/6 và 7π/6]].
  c) Tổng quát: $\sin x=\sin\alpha\iff x=\alpha+k2\pi$ hoặc $x=$ [[π − α + k2π|−α + k2π|π + α + k2π]].
  d) $\cos x=\cos\alpha\iff x=\alpha+k2\pi$ hoặc $x=$ [[−α + k2π|π − α + k2π|π + α + k2π]].
  e) Đặc biệt: $\sin x=1$ có nghiệm [[π/2 + k2π|k2π|π/2 + kπ]]; $\cos x=-1$ có nghiệm [[π + k2π|k2π|π/2 + k2π]]; $\cos x=0$ có nghiệm [[π/2 + kπ|kπ|π/2 + k2π]]."""),
 chon("tan", "Hoạt động 3. Phương trình tan x = m và cot x = m", r"Hàm số $y=\tan x$ tuần hoàn với chu kì $\pi$ và nhận mọi giá trị thực.", r"""
  a) Với mọi $m$, phương trình $\tan x=m$ [[luôn có nghiệm|chỉ có nghiệm khi −1 ≤ m ≤ 1|vô nghiệm]].
  b) $\tan x=\tan\alpha\iff x=$ [[α + kπ|α + k2π|±α + k2π]].
  $\tan x=\sqrt3$ => [[x = π/3 + kπ|x = π/6 + kπ|x = π/3 + k2π]]
  $\cot x=1$ => [[x = π/4 + kπ|x = π/4 + k2π|x = kπ]]
  c) Khi dùng máy tính cầm tay giải $\sin x=m$ với kết quả bằng radian, phải đặt máy ở chế độ [[R (radian)|D (độ)]]."""),
 viet("b1", "Bài 1. Giải phương trình", r"Giải các phương trình:<br>a) $\sin x=\dfrac{\sqrt3}2$; &nbsp; b) $2\cos x=-\sqrt2$; &nbsp; c) $\tan\left(x+\dfrac\pi6\right)=1$; &nbsp; d) $\cot2x=0$.",
      r"a) $x=\dfrac\pi3+k2\pi$ hoặc $x=\dfrac{2\pi}3+k2\pi$.<br>b) $\cos x=\cos\dfrac{3\pi}4$: $x=\pm\dfrac{3\pi}4+k2\pi$.<br>c) $x+\dfrac\pi6=\dfrac\pi4+k\pi\iff x=\dfrac\pi{12}+k\pi$.<br>d) $2x=\dfrac\pi2+k\pi\iff x=\dfrac\pi4+k\dfrac\pi2$.<br>($k\in\mathbb Z$.)", phan=II),
 viet("b2", "Bài 2. Đưa về cùng hàm số", r"Giải các phương trình:<br>a) $\sin2x=\sin\left(x+\dfrac\pi3\right)$; &nbsp; b) $\sin x=\cos3x$.",
      r"a) $2x=x+\dfrac\pi3+k2\pi$ hoặc $2x=\pi-x-\dfrac\pi3+k2\pi$.<br>Vậy $x=\dfrac\pi3+k2\pi$ hoặc $x=\dfrac{2\pi}9+k\dfrac{2\pi}3$.<br>b) $\cos3x=\cos\left(\dfrac\pi2-x\right)$: $3x=\dfrac\pi2-x+k2\pi$ hoặc $3x=-\dfrac\pi2+x+k2\pi$.<br>Vậy $x=\dfrac\pi8+k\dfrac\pi2$ hoặc $x=-\dfrac\pi4+k\pi$."),
 viet("vd", "Bài 3. Đu quay", r"Độ cao của một cabin đu quay sau $t$ phút là $h(t)=30-25\cos\left(\dfrac{\pi t}{10}\right)$ (mét), $0\le t\le20$.<br>a) Khi nào cabin ở độ cao 30 m?<br>b) Khi nào cabin ở độ cao 42,5 m?",
      r"a) $\cos\left(\dfrac{\pi t}{10}\right)=0\iff\dfrac{\pi t}{10}=\dfrac\pi2+k\pi\iff t=5+10k$. Trong $[0;20]$: $t=5$; $t=15$ (phút).<br>b) $\cos\left(\dfrac{\pi t}{10}\right)=-\dfrac12\iff\dfrac{\pi t}{10}=\pm\dfrac{2\pi}3+k2\pi$. Trong $[0;20]$: $t=\dfrac{20}3$ và $t=\dfrac{40}3$ (phút).", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Phương trình $\sin x=m$ có nghiệm khi và chỉ khi", r"$-1\le m\le1$", [r"$m\ge-1$", r"$m\le1$", r"$m\in\mathbb R$"], r"Tập giá trị của hàm số sin là $[-1;1]$."),
  C(r"Nghiệm của phương trình $\sin x=1$ là ($k\in\mathbb Z$)", r"$x=\dfrac\pi2+k2\pi$", [r"$x=\dfrac\pi2+k\pi$", r"$x=k2\pi$", r"$x=k\pi$"], r"Trường hợp đặc biệt."),
  C(r"Nghiệm của phương trình $\cos x=0$ là ($k\in\mathbb Z$)", r"$x=\dfrac\pi2+k\pi$", [r"$x=k\pi$", r"$x=\dfrac\pi2+k2\pi$", r"$x=k2\pi$"], r"Trường hợp đặc biệt."),
  C(r"Nghiệm của phương trình $\cos x=\dfrac12$ là ($k\in\mathbb Z$)", r"$x=\pm\dfrac\pi3+k2\pi$", [r"$x=\pm\dfrac\pi6+k2\pi$", r"$x=\pm\dfrac\pi3+k\pi$", r"$x=\dfrac\pi3+k2\pi$ hoặc $x=\dfrac{2\pi}3+k2\pi$"], r"$\cos\dfrac\pi3=\dfrac12$."),
  C(r"Nghiệm của phương trình $\tan x=-1$ là ($k\in\mathbb Z$)", r"$x=-\dfrac\pi4+k\pi$", [r"$x=-\dfrac\pi4+k2\pi$", r"$x=\dfrac\pi4+k\pi$", r"$x=\pm\dfrac\pi4+k\pi$"], r"$\tan\left(-\dfrac\pi4\right)=-1$."),
  C(r"Phương trình nào vô nghiệm?", r"$2\sin x=3$", [r"$3\sin x=2$", r"$\tan x=10$", r"$\cos x=-1$"], r"$\sin x=1,5>1$."),
  C(r"Nghiệm của phương trình $\sin x=-\dfrac{\sqrt2}2$ là ($k\in\mathbb Z$)", r"$x=-\dfrac\pi4+k2\pi$ hoặc $x=\dfrac{5\pi}4+k2\pi$", [r"$x=\pm\dfrac\pi4+k2\pi$", r"$x=-\dfrac\pi4+k\pi$", r"$x=\dfrac\pi4+k2\pi$ hoặc $x=\dfrac{3\pi}4+k2\pi$"], r"$\alpha=-\dfrac\pi4$, $\pi-\alpha=\dfrac{5\pi}4$."),
  C(r"Nghiệm của phương trình $\cot x=\sqrt3$ là ($k\in\mathbb Z$)", r"$x=\dfrac\pi6+k\pi$", [r"$x=\dfrac\pi3+k\pi$", r"$x=\dfrac\pi6+k2\pi$", r"$x=-\dfrac\pi6+k\pi$"], r"$\cot\dfrac\pi6=\sqrt3$."),
  C(r"Nghiệm của phương trình $\sin2x=0$ là ($k\in\mathbb Z$)", r"$x=k\dfrac\pi2$", [r"$x=k\pi$", r"$x=k2\pi$", r"$x=\dfrac\pi2+k\pi$"], r"$2x=k\pi$."),
  C(r"Phương trình $\sin x=\dfrac12$ có bao nhiêu nghiệm trên đoạn $[0;2\pi]$?" + H, "$2$", ["$1$", "$4$", "$0$"], r"$\dfrac\pi6$ và $\dfrac{5\pi}6$."),
  C(r"Phương trình $\cos x=\cos\alpha$ có nghiệm là ($k\in\mathbb Z$)", r"$x=\pm\alpha+k2\pi$", [r"$x=\alpha+k\pi$", r"$x=\alpha+k2\pi$ hoặc $x=\pi-\alpha+k2\pi$", r"$x=\pm\alpha+k\pi$"], r"Công thức nghiệm."),
  C(r"$x=\dfrac\pi3$ là nghiệm của phương trình nào?", r"$2\sin x-\sqrt3=0$", [r"$2\cos x-\sqrt3=0$", r"$\tan x=1$", r"$2\sin x+\sqrt3=0$"], r"$\sin\dfrac\pi3=\dfrac{\sqrt3}2$."),
 ], tf=[
  F(r"Xét phương trình $2\cos x+1=0$.", (r"Phương trình tương đương với $\cos x=-\dfrac12$.", 1, r"Chuyển vế, chia cho 2."), (r"$x=\dfrac{2\pi}3$ là một nghiệm.", 1, r"$\cos\dfrac{2\pi}3=-\dfrac12$."), (r"Nghiệm là $x=\pm\dfrac\pi3+k2\pi$.", 0, r"$x=\pm\dfrac{2\pi}3+k2\pi$."), (r"Phương trình có 2 nghiệm trên $[0;2\pi]$.", 1, r"$\dfrac{2\pi}3$; $\dfrac{4\pi}3$.")),
  F(r"Xét các phương trình lượng giác.", (r"$\tan x=100$ có nghiệm.", 1, r"$\tan x$ nhận mọi giá trị."), (r"$\sin x=\sin\dfrac\pi5$ chỉ có nghiệm $x=\dfrac\pi5+k2\pi$.", 0, r"Còn $x=\dfrac{4\pi}5+k2\pi$."), (r"$\cos x=1$ có nghiệm $x=k2\pi$.", 1, r"Trường hợp đặc biệt."), (r"$\sin x=\dfrac\pi3$ có nghiệm.", 0, r"$\dfrac\pi3\approx1,05>1$.")),
 ], sa=[
  S(r"Phương trình $\sin x=0$ có bao nhiêu nghiệm trên đoạn $[0;3\pi]$?", 4, r"$0;\pi;2\pi;3\pi$."),
  S(r"Nghiệm dương nhỏ nhất của phương trình $\tan x=\dfrac{\sqrt3}3$ bằng bao nhiêu độ?", 30, r"$x=30^\circ+k180^\circ$.", "độ"),
  S(r"Nghiệm dương nhỏ nhất của phương trình $\cos(x-20^\circ)=\dfrac12$ bằng bao nhiêu độ?", 80, r"$x=80^\circ+k360^\circ$ hoặc $x=-40^\circ+k360^\circ$.", "độ"),
 ], es=[
  E(r"Giải các phương trình: a) $\sin\left(x-\dfrac\pi3\right)=\dfrac12$; &nbsp; b) $\cos2x=-\dfrac{\sqrt3}2$; &nbsp; c) $\sqrt3\tan x+1=0$.", r"a) $x=\dfrac\pi2+k2\pi$ hoặc $x=\dfrac{7\pi}6+k2\pi$.<br>b) $2x=\pm\dfrac{5\pi}6+k2\pi\iff x=\pm\dfrac{5\pi}{12}+k\pi$.<br>c) $\tan x=-\dfrac1{\sqrt3}\iff x=-\dfrac\pi6+k\pi$."),
  E(r"Giải phương trình theo đơn vị độ: a) $\sin(x+30^\circ)=\sin70^\circ$; &nbsp; b) $\tan(2x-10^\circ)=\tan50^\circ$.", r"a) $x=40^\circ+k360^\circ$ hoặc $x+30^\circ=110^\circ+k360^\circ\iff x=80^\circ+k360^\circ$.<br>b) $2x=60^\circ+k180^\circ\iff x=30^\circ+k90^\circ$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Số nghiệm của phương trình $\sin2x=\dfrac12$ trên $[0;2\pi]$ là", "$4$", ["$2$", "$8$", "$1$"], r"$2x\in[0;4\pi]$ có 4 nghiệm."),
  C(r"Nghiệm của phương trình $\cos3x=\cos x$ là ($k\in\mathbb Z$)", r"$x=k\dfrac\pi2$", [r"$x=k\pi$", r"$x=k2\pi$", r"$x=\dfrac\pi4+k\dfrac\pi2$"], r"$x=k\pi$ hoặc $x=k\dfrac\pi2$, gộp lại là $k\dfrac\pi2$."),
  C(r"Tổng các nghiệm của phương trình $\sin x=\dfrac13$ trên $(0;\pi)$ là", r"$\pi$", [r"$\dfrac\pi2$", r"$2\pi$", r"$\dfrac\pi3$"], r"Hai nghiệm $\alpha$ và $\pi-\alpha$."),
  C(r"Nghiệm của phương trình $\sin x+\cos x=0$ là ($k\in\mathbb Z$)", r"$x=-\dfrac\pi4+k\pi$", [r"$x=\dfrac\pi4+k\pi$", r"$x=k\pi$", r"$x=-\dfrac\pi4+k2\pi$"], r"$\tan x=-1$."),
  C(r"Nghiệm của phương trình $\cos^2x=\dfrac14$ là ($k\in\mathbb Z$)", r"$x=\pm\dfrac\pi3+k\pi$", [r"$x=\pm\dfrac\pi3+k2\pi$", r"$x=\pm\dfrac\pi6+k\pi$", r"$x=\dfrac\pi3+k\pi$"], r"$\cos2x=-\dfrac12\iff2x=\pm\dfrac{2\pi}3+k2\pi$."),
  C(r"Phương trình $\sin x=m^2-3$ có nghiệm khi", r"$m\in[-2;-\sqrt2]\cup[\sqrt2;2]$", [r"$m\in[-2;2]$", r"$m\in[\sqrt2;2]$", r"$m\in[-\sqrt2;\sqrt2]$"], r"$-1\le m^2-3\le1\iff2\le m^2\le4$."),
  C(r"Nghiệm của phương trình $\sin x\cos x=\dfrac14$ là ($k\in\mathbb Z$)", r"$x=\dfrac\pi{12}+k\pi$ hoặc $x=\dfrac{5\pi}{12}+k\pi$", [r"$x=\dfrac\pi6+k\pi$ hoặc $x=\dfrac{5\pi}6+k\pi$", r"$x=\dfrac\pi{12}+k2\pi$ hoặc $x=\dfrac{5\pi}{12}+k2\pi$", r"$x=\pm\dfrac\pi{12}+k\pi$"], r"$\sin2x=\dfrac12$."),
  C(r"Nghiệm của phương trình $(\sin x-2)(\tan x-1)=0$ là ($k\in\mathbb Z$)", r"$x=\dfrac\pi4+k\pi$", [r"$x=\dfrac\pi4+k2\pi$", r"$x=\dfrac\pi2+k\pi$", "Vô nghiệm"], r"$\sin x=2$ vô nghiệm."),
 ], tf=[
  F(r"Xét phương trình $\sin\left(2x-\dfrac\pi4\right)=\sin\left(x+\dfrac{3\pi}4\right)$.", (r"$x=\pi+k2\pi$ là một họ nghiệm.", 1, r"$2x-\dfrac\pi4=x+\dfrac{3\pi}4+k2\pi$."), (r"Họ nghiệm còn lại là $x=\dfrac\pi6+k\dfrac{2\pi}3$.", 1, r"$2x-\dfrac\pi4=\pi-x-\dfrac{3\pi}4+k2\pi\iff3x=\dfrac\pi2+k2\pi$."), (r"Phương trình có 3 nghiệm trên $(0;\pi)$.", 0, r"$\dfrac\pi6$; $\dfrac{5\pi}6$: 2 nghiệm."), (r"Tổng các nghiệm trên $(0;\pi)$ bằng $\pi$.", 1, r"$\dfrac\pi6+\dfrac{5\pi}6$.")),
  F(r"Xét phương trình $\cos2x=\sin x$.", (r"Phương trình tương đương với $\cos2x=\cos\left(\dfrac\pi2-x\right)$.", 1, r"$\sin x=\cos\left(\dfrac\pi2-x\right)$."), (r"$x=\dfrac\pi6$ là một nghiệm.", 1, r"$\cos\dfrac\pi3=\sin\dfrac\pi6=\dfrac12$."), (r"$x=\dfrac\pi2$ là một nghiệm.", 0, r"$\cos\pi=-1$ còn $\sin\dfrac\pi2=1$."), (r"Trên $[0;2\pi]$ phương trình có 3 nghiệm.", 1, r"$2x=\pm\left(\dfrac\pi2-x\right)+k2\pi$: các nghiệm là $\dfrac\pi6$; $\dfrac{5\pi}6$; $\dfrac{3\pi}2$.")),
 ], sa=[
  S(r"Phương trình $\cos\left(2x+\dfrac\pi3\right)=1$ có bao nhiêu nghiệm trên $[0;4\pi]$?", 4, r"$x=-\dfrac\pi6+k\pi$, $k=1;2;3;4$."),
  S(r"Nghiệm lớn nhất thuộc $(0^\circ;360^\circ)$ của phương trình $\sin x=-\dfrac12$ bằng bao nhiêu độ?", 330, r"$210^\circ$ và $330^\circ$.", "độ"),
  S(r"Có bao nhiêu số nguyên $m$ để phương trình $2\sin x-m+1=0$ có nghiệm?", 5, r"$-1\le\dfrac{m-1}2\le1\iff-1\le m\le3$."),
 ], es=[
  E(r"Giải các phương trình: a) $\cos2x+\cos x=0$; &nbsp; b) $\sin^2x=\cos^2x$; &nbsp; c) $\sin3x-\sin x=0$.", r"a) $\cos2x=\cos(\pi-x)$: $x=\dfrac\pi3+k\dfrac{2\pi}3$ hoặc $x=-\pi+k2\pi$; gộp lại: $x=\dfrac\pi3+k\dfrac{2\pi}3$.<br>b) $\cos2x=0\iff x=\dfrac\pi4+k\dfrac\pi2$.<br>c) $3x=x+k2\pi$ hoặc $3x=\pi-x+k2\pi$: $x=k\pi$ hoặc $x=\dfrac\pi4+k\dfrac\pi2$."),
  E(r"Dùng máy tính cầm tay, giải phương trình $\cos x=-0,4$ (kết quả theo radian, làm tròn đến hàng phần trăm).", r"$x\approx\pm1,98+k2\pi$, $k\in\mathbb Z$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
  C(r"Một quả đạn bắn với vận tốc $v_0=500$ m/s, tầm xa $d=\dfrac{v_0^2\sin2\alpha}{10}$ (m). Để trúng đích cách 12,5 km, góc bắn $\alpha$ là", r"$15^\circ$ hoặc $75^\circ$", [r"$30^\circ$ hoặc $150^\circ$", r"$15^\circ$", r"$45^\circ$"], r"$\sin2\alpha=\dfrac{12500}{25000}=0,5$ nên $2\alpha=30^\circ$ hoặc $150^\circ$."),
  C(r"Số nghiệm của phương trình $\dfrac{\sin2x}{1+\cos x}=0$ trên $[0;2\pi]$ là", "$4$", ["$5$", "$3$", "$2$"], r"$x=k\dfrac\pi2$, loại $x=\pi$ vì mẫu bằng 0: còn $0;\dfrac\pi2;\dfrac{3\pi}2;2\pi$."),
  C(r"Tìm $m$ để phương trình $\sin\left(x-\dfrac\pi6\right)=m-1$ có nghiệm.", r"$0\le m\le2$", [r"$-1\le m\le1$", r"$-2\le m\le0$", r"$m\ge0$"], r"$-1\le m-1\le1$."),
 ], tf=[
  F(r"Mực nước ở một cảng là $h(t)=12+3\cos\left(\dfrac{\pi t}6\right)$ (mét, $t$ giờ, $0\le t\le24$). Tàu chỉ vào cảng được khi nước sâu từ 13,5 m.", (r"$h(t)=13,5$ tương đương $\cos\left(\dfrac{\pi t}6\right)=\dfrac12$.", 1, r"$3\cos\left(\dfrac{\pi t}6\right)=1,5$."), (r"Lúc 2 giờ nước sâu 13,5 m.", 1, r"$\cos\dfrac\pi3=\dfrac12$."), (r"Lúc 6 giờ tàu vào được cảng.", 0, r"$h(6)=9$ m."), (r"Trong một ngày, tổng thời gian tàu có thể vào cảng là 8 giờ.", 1, r"$[0;2]$, $[10;14]$, $[22;24]$: $2+4+2$.")),
 ], sa=[
  S(r"Một vật dao động theo $x=6\cos\left(\pi t-\dfrac\pi2\right)$ (cm, giây). Trong 6 giây đầu ($0\le t\le6$), vật đi qua vị trí $x=3$ bao nhiêu lần?", 6, r"$\sin\pi t=\dfrac12$: mỗi chu kì 2 giây có 2 lần, 3 chu kì có 6 lần.", "lần"),
  S(r"Độ cao của một ghế trên vòng quay sau $t$ phút là $h(t)=15-12\cos\left(\dfrac{\pi t}6\right)$ (mét). Sau bao nhiêu phút kể từ lúc bắt đầu quay thì ghế lần đầu đạt độ cao 21 m?", 4, r"$\cos\left(\dfrac{\pi t}6\right)=-\dfrac12$. Nghiệm dương nhỏ nhất: $\dfrac{\pi t}6=\dfrac{2\pi}3\iff t=4$.", "phút"),
 ], es=[
  E(r"Khi Mặt Trăng quay quanh Trái Đất, tỉ lệ $F$ phần bề mặt được chiếu sáng nhìn từ Trái Đất là $F=\dfrac12(1-\cos\alpha)$, $0^\circ\le\alpha<360^\circ$. Tìm $\alpha$ khi: a) $F=0,5$ (bán nguyệt); b) $F=0,75$; c) $F=1$ (trăng tròn).", r"a) $\cos\alpha=0\iff\alpha=90^\circ$ hoặc $\alpha=270^\circ$.<br>b) $\cos\alpha=-\dfrac12\iff\alpha=120^\circ$ hoặc $\alpha=240^\circ$.<br>c) $\cos\alpha=-1\iff\alpha=180^\circ$."),
  E(r"a) Giải phương trình $\sin3x=\cos\left(x+\dfrac\pi4\right)$.<br>b) Dùng máy tính cầm tay, giải phương trình $\tan x=2,5$ theo đơn vị độ (làm tròn đến độ).", r"a) $\cos\left(x+\dfrac\pi4\right)=\sin\left(\dfrac\pi4-x\right)$ nên $3x=\dfrac\pi4-x+k2\pi$ hoặc $3x=\pi-\dfrac\pi4+x+k2\pi$.<br>Vậy $x=\dfrac\pi{16}+k\dfrac\pi2$ hoặc $x=\dfrac{3\pi}8+k\pi$.<br>b) $x\approx68^\circ+k180^\circ$.<br>($k\in\mathbb Z$.)"),
 ]),
]
