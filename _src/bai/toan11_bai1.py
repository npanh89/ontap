# Toan 11 (KNTT, tap 1) - Bai 1. Gia tri luong giac cua goc luong giac: phieu hoc tap + bai tap
from t11 import *
from hinh11 import dtlg
KEY = "toan11-bai1"
D1, D2 = dtlg(55), dtlg(150)
PHIEU = [
 chon("goc", "Hoạt động 1. Góc lượng giác, đơn vị radian", r"Góc lượng giác $(Ou,Ov)$ có số đo sai khác nhau một bội nguyên của $360^\circ$ (hay $2\pi$). Quay theo chiều dương là ngược chiều kim đồng hồ.", r"""
  a) $180^\circ=$ [[π rad|2π rad|π/2 rad]] nên $1^\circ=\dfrac\pi{180}$ rad và $1$ rad $=\left(\dfrac{180}\pi\right)^\circ$.
  $60^\circ$ => [[π/3|π/6|2π/3]]
  $135^\circ$ => [[3π/4|5π/4|2π/3]]
  $\dfrac{5\pi}6$ => [[150°|120°|210°]]
  $-\dfrac\pi4$ => [[−45°|45°|−90°]]
  b) Kim phút quay đúng một vòng thì quét được góc lượng giác có số đo [[−360°|360°|−180°]].
  c) Cung có số đo $\alpha$ rad trên đường tròn bán kính $R$ có độ dài [[l = Rα|l = R/α|l = 2πRα]].
  d) Hệ thức Chasles: với ba tia $Ou$, $Ov$, $Ow$ bất kì, sđ$(Ou,Ov)\;+\;$sđ$(Ov,Ow)=$ sđ$(Ou,Ow)+k360^\circ$.
  Nếu sđ$(Ou,Ov)=45^\circ$ và sđ$(Ov,Ow)=-75^\circ$ thì một số đo của góc $(Ou,Ow)$ là [[−30°|120°|30°]].""", phan=I),
 chon("gt", "Hoạt động 2. Giá trị lượng giác", r"Trên đường tròn lượng giác, gọi $M(x;y)$ là điểm biểu diễn góc $\alpha$." + D1, r"""
  a) $\cos\alpha=$ [[x|y|y/x]], $\sin\alpha=$ [[y|x|x/y]], $\tan\alpha=$ [[y/x|x/y|x·y]] (khi $x\ne0$), $\cot\alpha=$ [[x/y|y/x|x·y]] (khi $y\ne0$).
  b) Nếu $M$ ở góc phần tư thứ II thì $\sin\alpha$ [[dương|âm]], $\cos\alpha$ [[âm|dương]], $\tan\alpha$ [[âm|dương]].
  c) Nếu $M$ ở góc phần tư thứ III thì $\sin\alpha$ [[âm|dương]], $\cos\alpha$ [[âm|dương]], $\tan\alpha$ [[dương|âm]].
  d) $\sin\dfrac\pi6=$ [[1/2|√3/2|√2/2]] ; $\cos\dfrac{2\pi}3=$ [[−1/2|1/2|−√3/2]] ; $\tan\dfrac\pi4=$ [[1|√3|0]].""", ghi=r"Với mọi $\alpha$: $-1\le\sin\alpha\le1$, $-1\le\cos\alpha\le1$."),
 chon("hd", "Hoạt động 3. Hệ thức cơ bản và góc liên quan đặc biệt", r"Chọn vế phải đúng.", r"""
  $\sin^2\alpha+\cos^2\alpha$ => [[1|0|2]]
  $1+\tan^2\alpha$ => [[1/cos²α|1/sin²α|cos²α]]
  $\cos(-\alpha)$ => [[cos α|−cos α|sin α]]
  $\sin(-\alpha)$ => [[−sin α|sin α|cos α]]
  $\sin(\pi-\alpha)$ => [[sin α|−sin α|cos α]]
  $\cos(\pi-\alpha)$ => [[−cos α|cos α|sin α]]
  $\sin\left(\dfrac\pi2-\alpha\right)$ => [[cos α|sin α|−cos α]]
  $\tan(\pi+\alpha)$ => [[tan α|−tan α|cot α]]""", ghi="Mẹo nhớ: cos đối, sin bù, phụ chéo, hơn kém π tan và côtang."),
 viet("b1", "Bài 1. Tính các giá trị lượng giác", r"Cho $\sin\alpha=\dfrac35$ và $\dfrac\pi2<\alpha<\pi$. Tính $\cos\alpha$, $\tan\alpha$, $\cot\alpha$." + D2,
      r"$\cos^2\alpha=1-\dfrac9{25}=\dfrac{16}{25}$. Vì $\dfrac\pi2<\alpha<\pi$ nên $\cos\alpha<0$, $\cos\alpha=-\dfrac45$.<br>$\tan\alpha=-\dfrac34$, $\cot\alpha=-\dfrac43$.", phan=II),
 viet("b2", "Bài 2. Rút gọn", r"Rút gọn biểu thức $A=\sin(\pi-x)+\cos\left(\dfrac\pi2-x\right)+\sin(-x)-\sin(\pi+x)$.",
      r"$A=\sin x+\sin x-\sin x+\sin x=2\sin x$."),
 viet("vd", "Bài 3. Bánh xe đạp", r"Một bánh xe đạp có bán kính 30 cm quay được 12 vòng trong 5 giây.<br>a) Tính góc (theo radian) mà bánh xe quay được trong 1 giây.<br>b) Tính quãng đường xe đi được trong 1 phút (làm tròn đến mét).",
      r"a) 5 giây quay $12\cdot2\pi=24\pi$ rad, mỗi giây $\dfrac{24\pi}5$ rad.<br>b) Một phút quay $\dfrac{24\pi}5\cdot60=288\pi$ rad. Quãng đường $l=R\alpha=0,3\cdot288\pi\approx271$ (m).", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Góc $120^\circ$ đổi ra radian là", r"$\dfrac{2\pi}3$", [r"$\dfrac{3\pi}2$", r"$\dfrac{\pi}3$", r"$\dfrac{5\pi}6$"], r"$120\cdot\dfrac\pi{180}$."),
  C(r"Góc $\dfrac{7\pi}6$ đổi ra độ là", r"$210^\circ$", [r"$150^\circ$", r"$240^\circ$", r"$225^\circ$"], r"$\dfrac{7\cdot180}6$."),
  C(r"Góc nào cùng điểm biểu diễn với góc $\dfrac\pi3$ trên đường tròn lượng giác?", r"$\dfrac{7\pi}3$", [r"$\dfrac{4\pi}3$", r"$-\dfrac\pi3$", r"$\dfrac{2\pi}3$"], r"$\dfrac{7\pi}3=\dfrac\pi3+2\pi$."),
  C(r"Với $\dfrac\pi2<\alpha<\pi$, khẳng định nào đúng?", r"$\sin\alpha>0$, $\cos\alpha<0$", [r"$\sin\alpha<0$, $\cos\alpha>0$", r"$\sin\alpha>0$, $\cos\alpha>0$", r"$\sin\alpha<0$, $\cos\alpha<0$"], r"Góc phần tư thứ II."),
  C(r"Giá trị của $\cos\dfrac{3\pi}4$ là", r"$-\dfrac{\sqrt2}2$", [r"$\dfrac{\sqrt2}2$", r"$-\dfrac12$", r"$-\dfrac{\sqrt3}2$"], r"$\cos\left(\pi-\dfrac\pi4\right)=-\cos\dfrac\pi4$."),
  C(r"Khẳng định nào <b>sai</b>?", r"$\cos(-\alpha)=-\cos\alpha$", [r"$\sin(-\alpha)=-\sin\alpha$", r"$\sin(\pi-\alpha)=\sin\alpha$", r"$\tan(\pi+\alpha)=\tan\alpha$"], r"$\cos(-\alpha)=\cos\alpha$."),
  C(r"Giá trị của $\sin^2 20^\circ+\cos^2 20^\circ$ là", "$1$", ["$0$", "$2$", r"$\sin40^\circ$"], r"Hệ thức cơ bản."),
  C(r"Cung có số đo 1,2 rad trên đường tròn bán kính 25 cm có độ dài", "$30$ cm", ["$20,8$ cm", "$60$ cm", "$37,7$ cm"], r"$l=R\alpha=25\cdot1,2$."),
  C(r"Giá trị lượng giác nào <b>không</b> xác định?", r"$\tan\dfrac\pi2$", [r"$\cot\dfrac\pi2$", r"$\tan\pi$", r"$\sin\dfrac{3\pi}2$"], r"$\cos\dfrac\pi2=0$."),
  C(r"Với mọi $\alpha$, khẳng định nào đúng?", r"$-1\le\sin\alpha\le1$", [r"$-1\le\tan\alpha\le1$", r"$0\le\cos\alpha\le1$", r"$\sin\alpha+\cos\alpha=1$"], r"Tung độ của điểm trên đường tròn đơn vị."),
  C(r"$\cos\left(\dfrac\pi2-\alpha\right)$ bằng", r"$\sin\alpha$", [r"$\cos\alpha$", r"$-\sin\alpha$", r"$-\cos\alpha$"], r"Hai góc phụ nhau."),
  C(r"Cho $\tan\alpha=2$. Giá trị $\cot\alpha$ là", r"$\dfrac12$", ["$-2$", r"$-\dfrac12$", "$2$"], r"$\tan\alpha\cdot\cot\alpha=1$."),
 ], tf=[
  F(r"Cho góc $\alpha=-\dfrac{5\pi}6$.", (r"$\alpha=-150^\circ$.", 1, r"$\dfrac{-5\cdot180}6$."), (r"Điểm biểu diễn $\alpha$ nằm ở góc phần tư thứ III.", 1, r"$-150^\circ$ cùng điểm với $210^\circ$."), (r"$\sin\alpha=\dfrac12$.", 0, r"$\sin\alpha=-\dfrac12$."), (r"$\cos\alpha=-\dfrac{\sqrt3}2$.", 1, r"$\cos\dfrac{5\pi}6=-\dfrac{\sqrt3}2$.")),
  F(r"Cho $\cos\alpha=\dfrac5{13}$ và $-\dfrac\pi2<\alpha<0$.", (r"$\sin\alpha<0$.", 1, r"Góc phần tư thứ IV."), (r"$\sin\alpha=\dfrac{12}{13}$.", 0, r"$\sin\alpha=-\dfrac{12}{13}$."), (r"$\tan\alpha=-\dfrac{12}5$.", 1, r"$\dfrac{\sin\alpha}{\cos\alpha}$."), (r"$\cot\alpha=-\dfrac{13}{12}$.", 0, r"$\cot\alpha=-\dfrac5{12}$.")),
 ], sa=[
  S(r"Góc $\dfrac{11\pi}{18}$ bằng bao nhiêu độ?", 110, r"$11\cdot10$.", "độ"),
  S(r"Tính $4\sin\dfrac\pi6-2\cos\pi+\tan\dfrac\pi4$.", 5, r"$2+2+1$."),
  S(r"Cho $\cos\alpha=-0,8$ và $\pi<\alpha<\dfrac{3\pi}2$. Tính $\sin\alpha$.", -0.6, r"$\sin^2\alpha=0,36$ và $\sin\alpha<0$."),
 ], es=[
  E(r"Cho $\tan\alpha=-3$ và $\dfrac{3\pi}2<\alpha<2\pi$. Tính $\cos\alpha$, $\sin\alpha$, $\cot\alpha$.", r"$\dfrac1{\cos^2\alpha}=1+9=10$; $\cos\alpha>0$ nên $\cos\alpha=\dfrac{\sqrt{10}}{10}$.<br>$\sin\alpha=\tan\alpha\cos\alpha=-\dfrac{3\sqrt{10}}{10}$; $\cot\alpha=-\dfrac13$."),
  E(r"Không dùng máy tính cầm tay, tính:<br>a) $\sin\dfrac{5\pi}4$; &nbsp; b) $\cos\left(-\dfrac{7\pi}3\right)$; &nbsp; c) $\tan\dfrac{11\pi}6$.", r"a) $\sin\left(\pi+\dfrac\pi4\right)=-\dfrac{\sqrt2}2$.<br>b) $\cos\dfrac{7\pi}3=\cos\dfrac\pi3=\dfrac12$.<br>c) $\tan\left(2\pi-\dfrac\pi6\right)=-\dfrac{\sqrt3}3$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Cho $\sin\alpha=\dfrac13$. Giá trị của $\cos^2\alpha-\sin^2\alpha$ là", r"$\dfrac79$", [r"$\dfrac89$", r"$-\dfrac79$", r"$\dfrac23$"], r"$1-2\sin^2\alpha$."),
  C(r"Cho $\tan\alpha=2$. Giá trị của $\dfrac{3\sin\alpha-\cos\alpha}{\sin\alpha+\cos\alpha}$ là", r"$\dfrac53$", [r"$\dfrac73$", "$5$", r"$\dfrac35$"], r"Chia cả tử và mẫu cho $\cos\alpha$: $\dfrac{3\cdot2-1}{2+1}$."),
  C(r"Rút gọn $\sin(\pi+x)+\cos\left(\dfrac\pi2-x\right)$ được", "$0$", [r"$2\sin x$", r"$-2\sin x$", r"$\sin x+\cos x$"], r"$-\sin x+\sin x$."),
  C(r"Cho $\sin\alpha+\cos\alpha=\dfrac54$. Giá trị $\sin\alpha\cos\alpha$ là", r"$\dfrac9{32}$", [r"$\dfrac9{16}$", r"$\dfrac{25}{32}$", r"$\dfrac18$"], r"$1+2\sin\alpha\cos\alpha=\dfrac{25}{16}$."),
  C(r"Giá trị của $\sin^210^\circ+\sin^280^\circ$ là", "$1$", [r"$\dfrac12$", "$0$", "$2$"], r"$\sin80^\circ=\cos10^\circ$."),
  C(r"Giá trị của $\tan10^\circ\cdot\tan20^\circ\cdot\tan70^\circ\cdot\tan80^\circ$ là", "$1$", ["$0$", r"$\sqrt3$", "$2$"], r"Ghép các góc phụ nhau: $\tan\alpha\cdot\cot\alpha=1$."),
  C(r"Biểu thức $\dfrac{1-\sin^2x}{\cos x}$ (khi $\cos x\ne0$) bằng", r"$\cos x$", [r"$\sin x$", "$1$", r"$\tan x$"], r"$\dfrac{\cos^2x}{\cos x}$."),
  C(r"Góc lượng giác $\alpha$ thỏa mãn $\alpha=\dfrac\pi4+k\dfrac\pi2$ ($k\in\mathbb Z$) có bao nhiêu điểm biểu diễn trên đường tròn lượng giác?", "$4$", ["$2$", "$8$", "$1$"], r"Mỗi điểm cách nhau $\dfrac\pi2$: $2\pi:\dfrac\pi2=4$."),
 ], tf=[
  F(r"Cho $\sin x+\cos x=\dfrac15$ với $0<x<\pi$.", (r"$\sin x\cos x=-\dfrac{12}{25}$.", 1, r"$\dfrac{\frac1{25}-1}2$."), (r"$\cos x>0$.", 0, r"$\sin x>0$ và tích âm nên $\cos x<0$."), (r"$\sin x-\cos x=\dfrac75$.", 1, r"$(\sin x-\cos x)^2=1+\dfrac{24}{25}=\dfrac{49}{25}$, hiệu dương."), (r"$\tan x=-\dfrac34$.", 0, r"$\sin x=\dfrac45$, $\cos x=-\dfrac35$, $\tan x=-\dfrac43$.")),
  F(r"Cho tam giác $ABC$.", (r"$\sin(A+B)=\sin C$.", 1, r"$A+B=\pi-C$."), (r"$\cos(A+B)=\cos C$.", 0, r"$\cos(\pi-C)=-\cos C$."), (r"$\sin\dfrac{A+B}2=\cos\dfrac C2$.", 1, r"$\dfrac{A+B}2=\dfrac\pi2-\dfrac C2$."), (r"$\tan(A+B)=-\tan C$ (khi xác định).", 1, r"$\tan(\pi-C)=-\tan C$.")),
 ], sa=[
  S(r"Tính $\sin^2\dfrac\pi8+\sin^2\dfrac{3\pi}8+\sin^2\dfrac{5\pi}8+\sin^2\dfrac{7\pi}8$.", 2, r"$\sin\dfrac{3\pi}8=\cos\dfrac\pi8$, tương tự; tổng gồm hai cặp bằng 1."),
  S(r"Cho $\cot\alpha=3$. Tính $\dfrac{\sin\alpha+2\cos\alpha}{2\sin\alpha-\cos\alpha}$.", -7, r"Chia cho $\sin\alpha$: $\dfrac{1+6}{2-3}$."),
  S(r"Cho $\tan\alpha+\cot\alpha=3$. Tính $\tan^2\alpha+\cot^2\alpha$.", 7, r"$9-2$."),
  S(r"Cho ba tia $Ou$, $Ov$, $Ow$ với sđ$(Ou,Ov)=240^\circ$ và sđ$(Ou,Ow)=-30^\circ$. Số đo dương nhỏ nhất của góc lượng giác $(Ov,Ow)$ là bao nhiêu độ?", 90, r"Theo hệ thức Chasles, sđ$(Ov,Ow)=-30^\circ-240^\circ+k360^\circ$ $=-270^\circ+k360^\circ$. Với $k=1$ được $90^\circ$.", "độ"),
 ], es=[
  E(r"Chứng minh các đẳng thức (khi các biểu thức có nghĩa):<br>a) $\sin^4x+\cos^4x=1-2\sin^2x\cos^2x$; &nbsp; b) $\dfrac{1+\cos x}{\sin x}+\dfrac{\sin x}{1+\cos x}=\dfrac2{\sin x}$.", r"a) $(\sin^2x+\cos^2x)^2-2\sin^2x\cos^2x=1-2\sin^2x\cos^2x$.<br>b) Vế trái: $\dfrac{(1+\cos x)^2+\sin^2x}{\sin x(1+\cos x)}=\dfrac{2+2\cos x}{\sin x(1+\cos x)}=\dfrac2{\sin x}$."),
  E(r"Rút gọn $B=\cos\left(\dfrac{3\pi}2-x\right)+\sin(x-\pi)+\tan(\pi-x)\cdot\cot(-x)$.", r"$\cos\left(\dfrac{3\pi}2-x\right)=-\sin x$; $\sin(x-\pi)=-\sin x$; $\tan(\pi-x)\cot(-x)=(-\tan x)(-\cot x)=1$.<br>$B=1-2\sin x$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
  C(r"Trên Trái Đất (bán kính khoảng 6371 km), hai điểm trên xích đạo lệch nhau $1^\circ$ kinh độ cách nhau dọc xích đạo khoảng", "$111$ km", ["$35$ km", "$222$ km", "$63,7$ km"], r"$l=6371\cdot\dfrac\pi{180}\approx111,2$."),
  C(r"Kim giờ dài 6 cm. Trong 3 giờ, đầu kim giờ đi được quãng đường", r"$3\pi$ cm", [r"$6\pi$ cm", r"$12\pi$ cm", r"$\dfrac{3\pi}2$ cm"], r"Góc quét $\dfrac\pi2$: $6\cdot\dfrac\pi2$."),
  C(r"Giá trị lớn nhất của biểu thức $3-2\sin x$ là", "$5$", ["$1$", "$3$", "$2$"], r"$\sin x\ge-1$."),
 ], tf=[
  F(r"Một đu quay bán kính 20 m, tâm cách mặt đất 22 m, quay đều một vòng hết 12 phút. Lúc $t=0$ cabin ở vị trí thấp nhất.", (r"Mỗi phút đu quay quay được góc $\dfrac\pi6$ rad.", 1, r"$2\pi:12$."), (r"Lúc $t=0$ cabin cách mặt đất 2 m.", 1, r"$22-20$."), (r"Độ cao cabin sau $t$ phút là $h=22-20\cos\dfrac{\pi t}6$ (m).", 1, r"Tại $t=0$: 2 m; $t=6$: 42 m."), (r"Sau 4 phút cabin ở độ cao 42 m.", 0, r"$22-20\cos\dfrac{2\pi}3=32$ m.")),
 ], sa=[
  S(r"Một vệ tinh bay quanh Trái Đất theo quỹ đạo tròn bán kính 7000 km, mỗi vòng hết 2 giờ. Quãng đường bay trong 1 giờ là $k\pi$ km. Tìm $k$.", 7000, r"Trong 1 giờ quay góc $\pi$: $l=7000\pi$."),
  S(r"Cho $3\sin^4x+\cos^4x=\dfrac34$. Tính $4\sin^2x$.", 1, r"Đặt $a=\sin^2x$: $3a^2+(1-a)^2=\dfrac34\iff4a^2-2a+\dfrac14=0\iff a=\dfrac14$."),
 ], es=[
  E(r"Một bánh răng có 72 răng. Tính số đo góc (độ và radian) mà bánh răng quay được khi dịch chuyển 10 răng.", r"Mỗi răng ứng với $\dfrac{360^\circ}{72}=5^\circ$. 10 răng: $50^\circ=\dfrac{5\pi}{18}$ rad."),
  E(r"Chứng minh biểu thức $C=2(\sin^6x+\cos^6x)-3(\sin^4x+\cos^4x)$ không phụ thuộc $x$.", r"Đặt $p=\sin^2x\cos^2x$: $\sin^6x+\cos^6x=1-3p$, $\sin^4x+\cos^4x=1-2p$.<br>$C=2-6p-3+6p=-1$."),
 ]),
]
