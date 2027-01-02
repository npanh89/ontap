# Toan 11 (KNTT, tap 1) - Bai 3. Ham so luong giac: phieu hoc tap + bai tap
from t11 import *
from hinh11 import dt_lg
import math
KEY = "toan11-bai3"
SIN, COS = dt_lg([(math.sin, -2, 2)]), dt_lg([(math.cos, -2, 2)])
TAN = dt_lg([(math.tan, -.36, .36), (math.tan, .64, 1.36), (math.tan, -1.36, -.64)], -1.5, 1.5, (-2.2, 2.2), tc=(-.5, .5, -1.5, 1.5))
SIN2 = dt_lg([(lambda x: 2 * math.sin(x), -1, 2)], -1, 2, (-2.2, 2.2))
PHIEU = [
 chon("cl", "Hoạt động 1. Hàm số chẵn, lẻ, tuần hoàn", r"Hàm số $f(x)$ có tập xác định $D$ đối xứng (với mọi $x\in D$ thì $-x\in D$). $f$ chẵn nếu $f(-x)=f(x)$, lẻ nếu $f(-x)=-f(x)$.", r"""
  a) $\cos(-x)=\cos x$ nên hàm số $y=\cos x$ là hàm số [[chẵn|lẻ|không chẵn, không lẻ]], đồ thị nhận [[trục tung|gốc tọa độ|trục hoành]] làm trục đối xứng.
  b) $\sin(-x)=-\sin x$ nên hàm số $y=\sin x$ là hàm số [[lẻ|chẵn|không chẵn, không lẻ]], đồ thị nhận [[gốc tọa độ|trục tung|trục hoành]] làm tâm đối xứng.
  c) $\sin(x+2\pi)=\sin x$ nên $y=\sin x$ tuần hoàn với chu kì [[2π|π|π/2]]; $\tan(x+\pi)=\tan x$ nên $y=\tan x$ tuần hoàn với chu kì [[π|2π|π/2]].""", phan=I),
 chon("sin", "Hoạt động 2. Hàm số y = sin x và y = cos x", r"Quan sát đồ thị hàm số $y=\sin x$ rồi đồ thị hàm số $y=\cos x$." + SIN + COS, r"""
  a) Tập xác định của cả hai hàm số là [[ℝ|[−1; 1]|ℝ \ {0}]], tập giá trị là [[[−1; 1]|ℝ|[0; 1]]].
  b) Trên khoảng $\left(-\dfrac\pi2;\dfrac\pi2\right)$, hàm số $y=\sin x$ [[đồng biến|nghịch biến]]. Trên khoảng $(0;\pi)$, hàm số $y=\cos x$ [[nghịch biến|đồng biến]].
  c) $\sin x=0$ khi $x$ bằng [[kπ (k ∈ ℤ)|π/2 + kπ (k ∈ ℤ)|k2π (k ∈ ℤ)]]; $\cos x=1$ khi $x$ bằng [[k2π (k ∈ ℤ)|kπ (k ∈ ℤ)|π + k2π (k ∈ ℤ)]]."""),
 chon("tan", "Hoạt động 3. Hàm số y = tan x và y = cot x", r"Quan sát đồ thị hàm số $y=\tan x$." + TAN, r"""
  a) $y=\tan x$ xác định khi $\cos x\ne0$, tức là $x\ne$ [[π/2 + kπ|kπ|k2π]]. Tập giá trị là [[ℝ|[−1; 1]|(0; +∞)]].
  b) $y=\cot x$ xác định khi $\sin x\ne0$, tức là $x\ne$ [[kπ|π/2 + kπ|k2π]].
  c) Trên mỗi khoảng xác định, $y=\tan x$ [[đồng biến|nghịch biến]], $y=\cot x$ [[nghịch biến|đồng biến]].
  d) Cả hai đều là hàm số [[lẻ|chẵn]], tuần hoàn với chu kì [[π|2π]]."""),
 viet("b1", "Bài 1. Tập xác định và tập giá trị", r"a) Tìm tập xác định của $y=\dfrac1{\cos x}$ và $y=\tan\left(x-\dfrac\pi4\right)$.<br>b) Tìm giá trị lớn nhất, giá trị nhỏ nhất của $y=3\sin x-1$.",
      r"a) $\cos x\ne0$: $D=\mathbb R\setminus\left\{\dfrac\pi2+k\pi\right\}$. $x-\dfrac\pi4\ne\dfrac\pi2+k\pi$: $D=\mathbb R\setminus\left\{\dfrac{3\pi}4+k\pi\right\}$, $k\in\mathbb Z$.<br>b) $-1\le\sin x\le1$ nên $-4\le y\le2$. Giá trị lớn nhất là 2, nhỏ nhất là $-4$.", phan=II),
 viet("b2", "Bài 2. Xét tính chẵn, lẻ", r"Xét tính chẵn, lẻ của các hàm số:<br>a) $y=x\sin x$; &nbsp; b) $y=\sin x+\tan x$; &nbsp; c) $y=\sin x+\cos x$.",
      r"a) $f(-x)=(-x)(-\sin x)=f(x)$: chẵn.<br>b) $f(-x)=-\sin x-\tan x=-f(x)$: lẻ.<br>c) $f\left(-\dfrac\pi4\right)=0$, $f\left(\dfrac\pi4\right)=\sqrt2$ nên không chẵn, không lẻ."),
 viet("vd", "Bài 3. Thủy triều", r"Độ sâu của nước ở một cảng lúc $t$ giờ là $h(t)=10+3\cos\left(\dfrac{\pi t}6\right)$ (mét), $0\le t\le24$.<br>a) Độ sâu lớn nhất, nhỏ nhất là bao nhiêu?<br>b) Nước sâu nhất vào những giờ nào?<br>c) Cứ sau bao nhiêu giờ thì mực nước lặp lại như cũ?",
      r"a) Lớn nhất 13 m, nhỏ nhất 7 m.<br>b) $\cos\left(\dfrac{\pi t}6\right)=1\iff\dfrac{\pi t}6=k2\pi\iff t=12k$: lúc 0 giờ, 12 giờ, 24 giờ.<br>c) Chu kì là 12 giờ.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Tập xác định của hàm số $y=\sin x$ là", r"$\mathbb R$", ["$[-1;1]$", r"$\mathbb R\setminus\{k\pi\}$", r"$(0;+\infty)$"], r"$\sin x$ xác định với mọi $x$."),
  C(r"Tập giá trị của hàm số $y=\cos x$ là", "$[-1;1]$", [r"$\mathbb R$", "$[0;1]$", "$(-1;1)$"], r"$-1\le\cos x\le1$."),
  C(r"Tập xác định của hàm số $y=\tan x$ là ($k\in\mathbb Z$)", r"$\mathbb R\setminus\left\{\dfrac\pi2+k\pi\right\}$", [r"$\mathbb R\setminus\{k\pi\}$", r"$\mathbb R$", r"$\mathbb R\setminus\left\{\dfrac\pi2+k2\pi\right\}$"], r"$\cos x\ne0$."),
  C(r"Hàm số nào sau đây là hàm số chẵn?", r"$y=\cos x$", [r"$y=\sin x$", r"$y=\tan x$", r"$y=\cot x$"], r"$\cos(-x)=\cos x$."),
  C(r"Chu kì của hàm số $y=\sin x$ là", r"$2\pi$", [r"$\pi$", r"$\dfrac\pi2$", r"$4\pi$"], r"$\sin(x+2\pi)=\sin x$."),
  C(r"Chu kì của hàm số $y=\cot x$ là", r"$\pi$", [r"$2\pi$", r"$\dfrac\pi2$", r"$4\pi$"], r"$\cot(x+\pi)=\cot x$."),
  C(r"Hàm số $y=\sin x$ đồng biến trên khoảng nào?" + SIN, r"$\left(-\dfrac\pi2;\dfrac\pi2\right)$", [r"$(0;\pi)$", r"$\left(\dfrac\pi2;\dfrac{3\pi}2\right)$", r"$(\pi;2\pi)$"], r"Đồ thị đi lên trên khoảng đó."),
  C(r"Giá trị lớn nhất của hàm số $y=2\sin x+3$ là", "$5$", ["$3$", "$2$", "$1$"], r"$\sin x\le1$."),
  C(r"Đồ thị trong hình là của hàm số nào?" + COS, r"$y=\cos x$", [r"$y=\sin x$", r"$y=-\cos x$", r"$y=\cos2x$"], r"Đồ thị đi qua $(0;1)$, chu kì $2\pi$."),
  C(r"Đồ thị hàm số $y=\tan x$ nhận điểm nào làm tâm đối xứng?", "$O(0;0)$", [r"$\left(0;1\right)$", r"$\left(\dfrac\pi4;1\right)$", r"$(0;\pi)$"], r"Hàm số lẻ."),
  C(r"Hàm số nào có tập giá trị là $\mathbb R$?", r"$y=\tan x$", [r"$y=\sin x$", r"$y=\cos x$", r"$y=\sin x+\cos x$"], r"$\tan x$ nhận mọi giá trị thực."),
  C(r"Điểm nào thuộc đồ thị hàm số $y=\sin x$?", r"$\left(\dfrac\pi2;1\right)$", [r"$(\pi;1)$", r"$(0;1)$", r"$\left(\dfrac\pi2;0\right)$"], r"$\sin\dfrac\pi2=1$."),
 ], tf=[
  F(r"Cho đồ thị hàm số $y=f(x)=2\sin x$ trên đoạn $[-\pi;2\pi]$." + SIN2, (r"Giá trị lớn nhất của hàm số trên đoạn này là 2.", 1, r"Tại $x=\dfrac\pi2$."), (r"$f(x)>0$ khi $0<x<\pi$.", 1, r"Đồ thị nằm trên trục hoành."), (r"Đồ thị cắt trục hoành tại 3 điểm trên đoạn này.", 0, r"4 điểm: $-\pi;0;\pi;2\pi$."), (r"Hàm số nghịch biến trên $\left(\dfrac\pi2;\dfrac{3\pi}2\right)$.", 1, r"Đồ thị đi xuống từ 2 đến $-2$.")),
  F(r"Xét hàm số $y=\cot x$.", (r"Hàm số xác định khi $x\ne k\pi$, $k\in\mathbb Z$.", 1, r"$\sin x\ne0$."), (r"Hàm số đồng biến trên $(0;\pi)$.", 0, r"Nghịch biến."), (r"Hàm số là hàm số lẻ.", 1, r"$\cot(-x)=-\cot x$."), (r"Đồ thị đi qua điểm $\left(\dfrac\pi2;0\right)$.", 1, r"$\cot\dfrac\pi2=0$.")),
 ], sa=[
  S(r"Tìm giá trị nhỏ nhất của hàm số $y=4\cos x-1$.", -5, r"$4\cdot(-1)-1$."),
  S(r"Đồ thị hàm số $y=\cos x$ cắt trục hoành tại bao nhiêu điểm trên đoạn $[0;2\pi]$?", 2, r"$x=\dfrac\pi2$; $\dfrac{3\pi}2$."),
  S(r"Giá trị lớn nhất của hàm số $y=5-2\cos^2x$ là bao nhiêu?", 5, r"$\cos^2x\ge0$."),
 ], es=[
  E(r"Tìm tập xác định của các hàm số: a) $y=\dfrac{1+\cos x}{\sin x}$; &nbsp; b) $y=\tan2x$; &nbsp; c) $y=\sqrt{1-\sin x}$.", r"a) $x\ne k\pi$.<br>b) $2x\ne\dfrac\pi2+k\pi\iff x\ne\dfrac\pi4+k\dfrac\pi2$.<br>c) $1-\sin x\ge0$ với mọi $x$: $D=\mathbb R$.<br>($k\in\mathbb Z$.)"),
  E(r"Tìm tập giá trị của: a) $y=3\cos\left(x+\dfrac\pi6\right)+1$; &nbsp; b) $y=\sqrt{1+\sin x}+1$.", r"a) $[-2;4]$.<br>b) $0\le1+\sin x\le2$ nên tập giá trị là $[1;1+\sqrt2]$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Hàm số $y=\sin2x$ tuần hoàn với chu kì", r"$\pi$", [r"$2\pi$", r"$4\pi$", r"$\dfrac\pi2$"], r"$\sin2(x+\pi)=\sin(2x+2\pi)$."),
  C(r"Hàm số $y=\cos\dfrac x2$ tuần hoàn với chu kì", r"$4\pi$", [r"$2\pi$", r"$\pi$", r"$\dfrac\pi2$"], r"$T=\dfrac{2\pi}{1/2}$."),
  C(r"Hàm số nào là hàm số lẻ?", r"$y=x\cos x$", [r"$y=x\sin x$", r"$y=\cos x+1$", r"$y=\sin^2x$"], r"$(-x)\cos(-x)=-x\cos x$."),
  C(r"Tập xác định của hàm số $y=\dfrac1{\sin x-1}$ là ($k\in\mathbb Z$)", r"$\mathbb R\setminus\left\{\dfrac\pi2+k2\pi\right\}$", [r"$\mathbb R\setminus\left\{\dfrac\pi2+k\pi\right\}$", r"$\mathbb R\setminus\{k\pi\}$", r"$\mathbb R\setminus\{1\}$"], r"$\sin x\ne1$."),
  C(r"Giá trị lớn nhất của $y=\sin x+\cos x$ là", r"$\sqrt2$", ["$2$", "$1$", r"$\dfrac{\sqrt2}2$"], r"$\sqrt2\sin\left(x+\dfrac\pi4\right)$."),
  C(r"Trên khoảng $\left(0;\dfrac\pi2\right)$, hàm số nào nghịch biến?", r"$y=\cos x$", [r"$y=\sin x$", r"$y=\tan x$", r"$y=-\cot x$"], r"Đồ thị côsin đi xuống trên $(0;\pi)$."),
  C(r"Khẳng định nào đúng?", r"$\sin1<\sin\dfrac\pi2$", [r"$\cos1<\cos2$", r"$\tan1<\tan\dfrac\pi4$", r"$\sin1>1$"], r"Hàm số sin đồng biến trên $\left(0;\dfrac\pi2\right)$, $1<\dfrac\pi2$."),
  C(r"Giá trị nhỏ nhất của $y=\cos2x+4\sin^2x$ là", "$1$", ["$0$", "$-1$", "$3$"], r"$y=1-2\sin^2x+4\sin^2x=1+2\sin^2x\ge1$."),
 ], tf=[
  F(r"Cho hàm số $y=3-2|\sin x|$.", (r"Hàm số là hàm số chẵn.", 1, r"$|\sin(-x)|=|\sin x|$."), (r"Giá trị lớn nhất là 5.", 0, r"$|\sin x|\ge0$ nên lớn nhất là 3."), (r"Giá trị nhỏ nhất là 1.", 1, r"Khi $|\sin x|=1$."), (r"$\pi$ là một chu kì của hàm số.", 1, r"$|\sin(x+\pi)|=|\sin x|$.")),
  F(r"Xét hàm số $y=\tan x$ trên khoảng $\left(-\dfrac\pi2;\dfrac\pi2\right)$." + TAN, (r"Hàm số đồng biến.", 1, r"Đồ thị đi lên."), (r"$\tan x\ge1$ khi $\dfrac\pi4\le x<\dfrac\pi2$.", 1, r"$\tan\dfrac\pi4=1$ và hàm số đồng biến."), (r"Hàm số có giá trị lớn nhất.", 0, r"$\tan x$ lớn tùy ý khi $x$ dần tới $\dfrac\pi2$."), (r"Phương trình $\tan x=5$ có đúng một nghiệm trên khoảng này.", 1, r"Đường thẳng $y=5$ cắt đồ thị tại một điểm.")),
 ], sa=[
  S(r"Giá trị lớn nhất của hàm số $y=6\sin x\cos x+1$ là bao nhiêu?", 4, r"$3\sin2x+1\le4$."),
  S(r"Có bao nhiêu số nguyên $m$ để phương trình $3\cos x=m$ có nghiệm?", 7, r"$-3\le m\le3$."),
  S(r"Giá trị lớn nhất của $y=\sin^2x+4\sin x+1$ là bao nhiêu?", 6, r"$t=\sin x\in[-1;1]$, $y=(t+2)^2-3$ lớn nhất tại $t=1$."),
 ], es=[
  E(r"Dựa vào đồ thị hàm số $y=\sin x$, tìm các giá trị $x\in[-\pi;2\pi]$ để: a) $\sin x=0$; &nbsp; b) $\sin x>0$." + SIN, r"a) $x\in\{-\pi;0;\pi;2\pi\}$.<br>b) $0<x<\pi$."),
  E(r"Tìm giá trị lớn nhất và nhỏ nhất của $y=\cos^2x-2\cos x+3$.", r"$t=\cos x\in[-1;1]$: $y=(t-1)^2+2$.<br>$t=1$: $y=2$ (nhỏ nhất). $t=-1$: $y=6$ (lớn nhất)."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
  C(r"Huyết áp của một người là $p(t)=110+20\sin(150\pi t)$ (mmHg, $t$ tính bằng phút). Số nhịp tim mỗi phút (số chu kì trong 1 phút) là", "$75$", ["$150$", "$20$", "$110$"], r"Chu kì $\dfrac{2\pi}{150\pi}=\dfrac1{75}$ phút."),
  C(r"Huyết áp của một người là $p(t)=110+20\sin(150\pi t)$ (mmHg, $t$ tính bằng phút). Chỉ số huyết áp (tâm thu/tâm trương, tức giá trị lớn nhất/nhỏ nhất) là", "$130/90$", ["$110/20$", "$130/110$", "$110/90$"], r"$110\pm20$."),
  C(r"Hàm số $y=\dfrac1{\cos x+m}$ xác định trên $\mathbb R$ khi", "$m<-1$ hoặc $m>1$", ["$-1<m<1$", r"$m\ne0$", r"$m\ge1$"], r"$\cos x\ne-m$ với mọi $x$."),
 ], tf=[
  F(r"Số giờ có ánh sáng ở một thành phố trong ngày thứ $t$ của năm là $d(t)=2\sin\left[\dfrac\pi{182}(t-80)\right]+12$, $1\le t\le365$.", (r"Ngày có nhiều giờ sáng nhất là 14 giờ.", 1, r"$2+12$."), (r"Ngày thứ 80 có 12 giờ sáng.", 1, r"$\sin0=0$."), (r"Ngày nhiều ánh sáng nhất là ngày thứ 171.", 1, r"$\dfrac\pi{182}(t-80)=\dfrac\pi2\iff t=171$."), (r"Ngày ít ánh sáng nhất có 9 giờ.", 0, r"$12-2=10$ giờ.")),
 ], sa=[
  S(r"Nhiệt độ trong ngày là $T(t)=29+4\sin\left[\dfrac\pi{12}(t-9)\right]$ (°C, $0\le t\le24$). Nhiệt độ cao nhất vào lúc mấy giờ?", 15, r"$\dfrac\pi{12}(t-9)=\dfrac\pi2\iff t=15$.", "giờ"),
  S(r"Mực nước ở một bến cảng lúc $t$ giờ là $h(t)=1,5\sin\left(\dfrac{\pi t}6\right)+4$ (mét). Trong một ngày ($0\le t<24$), mực nước đạt mức cao nhất bao nhiêu lần?", 2, r"Mực nước cao nhất khi $\sin\left(\dfrac{\pi t}6\right)=1$. Hàm số có chu kì 12 giờ, mỗi chu kì đạt một lần: lúc $t=3$ và $t=15$.", "lần"),
 ], es=[
  E(r"Một guồng nước bán kính 3 m, tâm cao hơn mặt nước 2 m. Một gàu có khoảng cách tới mặt nước là $|h|$, với $h=2+3\sin\left[2\pi\left(t-\dfrac14\right)\right]$ ($t$ phút).<br>a) Khi nào gàu ở vị trí cao nhất trong phút đầu tiên?<br>b) Gàu có lúc nào chìm dưới nước không? Độ sâu lớn nhất là bao nhiêu?", r"a) $2\pi\left(t-\dfrac14\right)=\dfrac\pi2\iff t=\dfrac12$ phút, độ cao 5 m.<br>b) Có. $h$ nhỏ nhất bằng $2-3=-1$ nên gàu chìm sâu nhất 1 m."),
  E(r"Tìm $m$ để hàm số $y=\sqrt{m-3\sin x}$ xác định với mọi $x$.", r"Cần $m\ge3\sin x$ với mọi $x$, tức là $m\ge3$."),
 ]),
]
