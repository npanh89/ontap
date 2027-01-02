# Toan 11 (KNTT, tap 1) - Bai 2. Cong thuc luong giac: phieu hoc tap + bai tap
from t11 import *
KEY = "toan11-bai2"
PHIEU = [
 chon("cong", "Hoạt động 1. Công thức cộng", r"Chọn vế phải đúng, sau đó áp dụng.", r"""
  $\cos(a-b)$ => [[cos a·cos b + sin a·sin b|cos a·cos b − sin a·sin b|cos a − cos b]]
  $\cos(a+b)$ => [[cos a·cos b − sin a·sin b|cos a·cos b + sin a·sin b|cos a + cos b]]
  $\sin(a+b)$ => [[sin a·cos b + cos a·sin b|sin a·cos b − cos a·sin b|sin a + sin b]]
  $\sin(a-b)$ => [[sin a·cos b − cos a·sin b|sin a·cos b + cos a·sin b|cos a·cos b − sin a·sin b]]
  $\tan(a+b)$ => [[(tan a + tan b)/(1 − tan a·tan b)|(tan a + tan b)/(1 + tan a·tan b)|tan a + tan b]]
  Áp dụng: $\cos75^\circ=\cos(45^\circ+30^\circ)=$ [[(√6 − √2)/4|(√6 + √2)/4|(√3 − 1)/2]].""", phan=I),
 chon("nhandoi", "Hoạt động 2. Công thức nhân đôi, hạ bậc", r"Thay $b=a$ trong công thức cộng.", r"""
  a) $\sin2a=\sin(a+a)=$ [[2sin a·cos a|2sin a|sin²a]].
  b) $\cos2a=$ [[cos²a − sin²a|cos²a + sin²a|2cos a]] $=2\cos^2a-1=$ [[1 − 2sin²a|2sin²a − 1|1 + 2sin²a]].
  c) Suy ra $\cos^2a=$ [[(1 + cos 2a)/2|(1 − cos 2a)/2|(1 + sin 2a)/2]], $\sin^2a=$ [[(1 − cos 2a)/2|(1 + cos 2a)/2|(1 − sin 2a)/2]].
  d) Áp dụng: $\cos a=\dfrac13$ thì $\cos2a=$ [[−7/9|7/9|2/3]]."""),
 chon("td", "Hoạt động 3. Biến đổi tích thành tổng, tổng thành tích", r"Cộng hai công thức $\cos(a-b)$ và $\cos(a+b)$ theo vế.", r"""
  a) $\cos(a-b)+\cos(a+b)=$ [[2cos a·cos b|2sin a·sin b|2cos a]] nên $\cos a\cos b=\dfrac12[\cos(a-b)+\cos(a+b)]$.
  b) Đặt $u=a-b$, $v=a+b$ thì $a=\dfrac{u+v}2$. Vậy $\cos u+\cos v=$ [[2cos((u+v)/2)·cos((u−v)/2)|−2sin((u+v)/2)·sin((u−v)/2)|2sin((u+v)/2)·cos((u−v)/2)]].
  c) $\sin u+\sin v=$ [[2sin((u+v)/2)·cos((u−v)/2)|2cos((u+v)/2)·sin((u−v)/2)|2cos((u+v)/2)·cos((u−v)/2)]].
  d) Áp dụng: $\sin3x+\sin x=$ [[2sin 2x·cos x|2cos 2x·sin x|sin 4x]] ; $\cos5x-\cos3x=$ [[−2sin 4x·sin x|2cos 4x·cos x|2sin 4x·sin x]]."""),
 viet("b1", "Bài 1. Tính giá trị", r"Cho $\sin a=\dfrac45$ với $\dfrac\pi2<a<\pi$. Tính:<br>a) $\sin2a$, $\cos2a$; &nbsp; b) $\sin\left(a+\dfrac\pi3\right)$.",
      r"$\cos a=-\dfrac35$.<br>a) $\sin2a=2\cdot\dfrac45\cdot\left(-\dfrac35\right)=-\dfrac{24}{25}$; $\cos2a=1-2\cdot\dfrac{16}{25}=-\dfrac7{25}$.<br>b) $\dfrac45\cdot\dfrac12-\dfrac35\cdot\dfrac{\sqrt3}2=\dfrac{4-3\sqrt3}{10}$.", phan=II),
 viet("b2", "Bài 2. Rút gọn", r"Rút gọn $A=\dfrac{\sin x+\sin2x+\sin3x}{\cos x+\cos2x+\cos3x}$.",
      r"Tử: $(\sin3x+\sin x)+\sin2x=2\sin2x\cos x+\sin2x=\sin2x(2\cos x+1)$.<br>Mẫu: $2\cos2x\cos x+\cos2x=\cos2x(2\cos x+1)$.<br>$A=\tan2x$."),
 viet("vd", "Bài 3. Âm thanh khi bấm phím điện thoại", r"Khi bấm một phím, điện thoại phát ra âm thanh là tổng của hai âm $y=\sin(2\pi\cdot697t)+\sin(2\pi\cdot1209t)$.<br>Viết tổng đó dưới dạng tích của một sin và một côsin.",
      r"$\dfrac{697+1209}2=953$; $\dfrac{1209-697}2=256$.<br>$y=2\sin(2\pi\cdot953t)\cos(2\pi\cdot256t)=2\sin(1906\pi t)\cos(512\pi t)$.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"$\sin(a+b)$ bằng", r"$\sin a\cos b+\cos a\sin b$", [r"$\sin a\cos b-\cos a\sin b$", r"$\cos a\cos b-\sin a\sin b$", r"$\sin a+\sin b$"], r"Công thức cộng."),
  C(r"$\cos(a+b)$ bằng", r"$\cos a\cos b-\sin a\sin b$", [r"$\cos a\cos b+\sin a\sin b$", r"$\sin a\cos b+\cos a\sin b$", r"$\cos a+\cos b$"], r"Công thức cộng."),
  C(r"$\sin2a$ bằng", r"$2\sin a\cos a$", [r"$2\sin a$", r"$\sin^2a-\cos^2a$", r"$\sin a\cos a$"], r"Công thức nhân đôi."),
  C(r"Công thức nào <b>sai</b>?", r"$\cos2a=\sin^2a-\cos^2a$", [r"$\cos2a=\cos^2a-\sin^2a$", r"$\cos2a=2\cos^2a-1$", r"$\cos2a=1-2\sin^2a$"], r"Sai dấu."),
  C(r"Giá trị của $\cos15^\circ$ là", r"$\dfrac{\sqrt6+\sqrt2}4$", [r"$\dfrac{\sqrt6-\sqrt2}4$", r"$\dfrac{\sqrt3}4$", r"$\dfrac{\sqrt2-\sqrt6}4$"], r"$\cos(45^\circ-30^\circ)$."),
  C(r"Giá trị của $\sin20^\circ\cos10^\circ+\cos20^\circ\sin10^\circ$ là", r"$\dfrac12$", [r"$\dfrac{\sqrt3}2$", r"$\sin10^\circ$", "$1$"], r"$\sin30^\circ$."),
  C(r"Cho $\cos a=\dfrac14$. $\cos2a$ bằng", r"$-\dfrac78$", [r"$\dfrac78$", r"$\dfrac12$", r"$-\dfrac{15}{16}$"], r"$2\cdot\dfrac1{16}-1$."),
  C(r"$\cos^2x$ bằng", r"$\dfrac{1+\cos2x}2$", [r"$\dfrac{1-\cos2x}2$", r"$\dfrac{1+\sin2x}2$", r"$1+\cos2x$"], r"Công thức hạ bậc."),
  C(r"$\cos u+\cos v$ bằng", r"$2\cos\dfrac{u+v}2\cos\dfrac{u-v}2$", [r"$-2\sin\dfrac{u+v}2\sin\dfrac{u-v}2$", r"$2\sin\dfrac{u+v}2\cos\dfrac{u-v}2$", r"$2\cos\dfrac{u+v}2\sin\dfrac{u-v}2$"], r"Biến đổi tổng thành tích."),
  C(r"$\sin4x\cos2x$ bằng", r"$\dfrac12(\sin6x+\sin2x)$", [r"$\dfrac12(\cos6x+\cos2x)$", r"$\sin6x+\sin2x$", r"$\dfrac12(\sin6x-\sin2x)$"], r"$\sin a\cos b=\dfrac12[\sin(a+b)+\sin(a-b)]$."),
  C(r"Cho $\tan a=1$, $\tan b=\dfrac12$. $\tan(a+b)$ bằng", "$3$", [r"$\dfrac32$", r"$\dfrac13$", "$1$"], r"$\dfrac{\frac32}{1-\frac12}$."),
  C(r"Giá trị của $\cos^215^\circ-\sin^215^\circ$ là", r"$\dfrac{\sqrt3}2$", [r"$\dfrac12$", "$1$", r"$\dfrac{\sqrt2}2$"], r"$\cos30^\circ$."),
 ], tf=[
  F(r"Cho $\sin a=\dfrac35$, $0<a<\dfrac\pi2$.", (r"$\cos a=\dfrac45$.", 1, r"$\cos a>0$."), (r"$\sin2a=\dfrac{24}{25}$.", 1, r"$2\cdot\dfrac35\cdot\dfrac45$."), (r"$\cos2a=\dfrac7{25}$.", 1, r"$\dfrac{16-9}{25}$."), (r"$\tan2a=\dfrac7{24}$.", 0, r"$\tan2a=\dfrac{24}7$.")),
  F(r"Xét các đẳng thức đúng với mọi $x$.", (r"$\sin x\cos x=\dfrac12\sin2x$.", 1, r"Công thức nhân đôi."), (r"$\sin^2x=\dfrac{1+\cos2x}2$.", 0, r"$\sin^2x=\dfrac{1-\cos2x}2$."), (r"$\sin5x+\sin x=2\sin3x\cos2x$.", 1, r"Tổng thành tích."), (r"$\cos\left(x+\dfrac\pi2\right)=\sin x$.", 0, r"$=-\sin x$.")),
 ], sa=[
  S(r"Tính $4\cos\dfrac\pi{12}\cdot\sin\dfrac\pi{12}$.", 1, r"$2\sin\dfrac\pi6$."),
  S(r"Cho $\cos2x=0,28$ và $0<x<\dfrac\pi2$. Tính $\cos x$.", 0.8, r"$\cos^2x=\dfrac{1,28}2=0,64$."),
  S(r"Cho $\tan a=\dfrac13$. Tính $\tan2a$.", 0.75, r"$\dfrac{2/3}{1-1/9}=\dfrac34$."),
 ], es=[
  E(r"Cho $\cos a=\dfrac5{13}$, $\dfrac{3\pi}2<a<2\pi$. Tính $\sin\left(a-\dfrac\pi4\right)$ và $\cos2a$.", r"$\sin a=-\dfrac{12}{13}$.<br>$\sin\left(a-\dfrac\pi4\right)=\dfrac{\sqrt2}2\left(-\dfrac{12}{13}-\dfrac5{13}\right)=-\dfrac{17\sqrt2}{26}$.<br>$\cos2a=\dfrac{25-144}{169}=-\dfrac{119}{169}$."),
  E(r"Biến đổi thành tích: a) $\cos4x+\cos2x$; &nbsp; b) $\sin7x-\sin3x$.", r"a) $2\cos3x\cos x$.<br>b) $2\cos5x\sin2x$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Rút gọn $\cos\left(x+\dfrac\pi3\right)+\cos\left(x-\dfrac\pi3\right)$ được", r"$\cos x$", [r"$2\cos x$", r"$\sqrt3\cos x$", r"$\sin x$"], r"$2\cos x\cos\dfrac\pi3$."),
  C(r"$\sin x+\cos x$ bằng", r"$\sqrt2\sin\left(x+\dfrac\pi4\right)$", [r"$\sin\left(x+\dfrac\pi4\right)$", r"$\sqrt2\sin\left(x-\dfrac\pi4\right)$", r"$2\sin\left(x+\dfrac\pi4\right)$"], r"Khai triển bằng công thức cộng."),
  C(r"Cho $\sin a-\cos a=\dfrac12$. $\sin2a$ bằng", r"$\dfrac34$", [r"$-\dfrac34$", r"$\dfrac14$", r"$\dfrac38$"], r"$1-\sin2a=\dfrac14$."),
  C(r"Rút gọn $\dfrac{\sin2x}{1+\cos2x}$ được", r"$\tan x$", [r"$\cot x$", r"$\sin x$", r"$2\tan x$"], r"$\dfrac{2\sin x\cos x}{2\cos^2x}$."),
  C(r"Giá trị của $\cos\dfrac\pi9+\cos\dfrac{5\pi}9+\cos\dfrac{7\pi}9$ là", "$0$", ["$1$", r"$\dfrac12$", r"$-\dfrac12$"], r"$\cos\dfrac{5\pi}9+\cos\dfrac{7\pi}9=2\cos\dfrac{2\pi}3\cos\dfrac\pi9=-\cos\dfrac\pi9$."),
  C(r"$\cos^4x-\sin^4x$ bằng", r"$\cos2x$", [r"$\sin2x$", "$1$", r"$\cos4x$"], r"$(\cos^2x-\sin^2x)(\cos^2x+\sin^2x)$."),
  C(r"Cho $\tan a=2$, $\tan b=3$ với $a$, $b$ là góc nhọn. $a+b$ bằng", r"$\dfrac{3\pi}4$", [r"$\dfrac\pi4$", r"$\dfrac{2\pi}3$", r"$\dfrac{5\pi}4$"], r"$\tan(a+b)=\dfrac5{1-6}=-1$, $0<a+b<\pi$."),
  C(r"Giá trị của $\sin75^\circ\cdot\cos15^\circ$ là", r"$\dfrac{2+\sqrt3}4$", [r"$\dfrac{2-\sqrt3}4$", r"$\dfrac14$", r"$\dfrac{\sqrt3}4$"], r"$\dfrac12(\sin90^\circ+\sin60^\circ)$."),
 ], tf=[
  F(r"Cho biểu thức $P=\sin^4x+\cos^4x$.", (r"$P=1-\dfrac12\sin^22x$.", 1, r"$1-2\sin^2x\cos^2x$."), (r"$P=\dfrac34+\dfrac14\cos4x$.", 1, r"$\sin^22x=\dfrac{1-\cos4x}2$."), (r"Giá trị lớn nhất của $P$ là 1.", 1, r"Khi $\sin2x=0$."), (r"Giá trị nhỏ nhất của $P$ là 0.", 0, r"Là $\dfrac12$, khi $\sin^22x=1$.")),
  F(r"Cho $a$, $b$ nhọn, $\sin a=\dfrac45$, $\cos b=\dfrac{12}{13}$.", (r"$\cos a=\dfrac35$, $\sin b=\dfrac5{13}$.", 1, r"Góc nhọn nên các giá trị đều dương."), (r"$\sin(a+b)=\dfrac{63}{65}$.", 1, r"$\dfrac{48+15}{65}$."), (r"$\cos(a+b)=\dfrac{56}{65}$.", 0, r"$\dfrac{36-20}{65}=\dfrac{16}{65}$."), (r"$\cos(a-b)=\dfrac{56}{65}$.", 1, r"$\dfrac{36+20}{65}$.")),
 ], sa=[
  S(r"Tính $8\cos20^\circ\cos40^\circ\cos80^\circ$.", 1, r"Nhân và chia cho $\sin20^\circ$: $\dfrac{\sin160^\circ}{\sin20^\circ}=1$."),
  S(r"Cho $\sin x+\cos x=1,2$. Tính $\sin2x$.", 0.44, r"$1,44-1$."),
  S(r"Cho $\cos a=\dfrac34$. Tính $16\cos2a$.", 2, r"$\cos2a=2\cdot\dfrac9{16}-1=\dfrac18$."),
 ], es=[
  E(r"Chứng minh: a) $\sin3x=3\sin x-4\sin^3x$; &nbsp; b) $\dfrac{1-\cos2x+\sin2x}{1+\cos2x+\sin2x}=\tan x$.", r"a) $\sin3x=\sin2x\cos x+\cos2x\sin x=2\sin x(1-\sin^2x)+(1-2\sin^2x)\sin x=3\sin x-4\sin^3x$.<br>b) $\dfrac{2\sin^2x+2\sin x\cos x}{2\cos^2x+2\sin x\cos x}=\dfrac{2\sin x(\sin x+\cos x)}{2\cos x(\cos x+\sin x)}=\tan x$."),
  E(r"Chứng minh trong tam giác $ABC$: $\sin A+\sin B+\sin C=4\cos\dfrac A2\cos\dfrac B2\cos\dfrac C2$.", r"$\sin A+\sin B=2\sin\dfrac{A+B}2\cos\dfrac{A-B}2=2\cos\dfrac C2\cos\dfrac{A-B}2$; $\sin C=2\sin\dfrac C2\cos\dfrac C2=2\cos\dfrac C2\cos\dfrac{A+B}2$.<br>Tổng: $2\cos\dfrac C2\left(\cos\dfrac{A-B}2+\cos\dfrac{A+B}2\right)=4\cos\dfrac A2\cos\dfrac B2\cos\dfrac C2$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
  C(r"Một quả bóng đá với vận tốc $v_0$, góc $\alpha$, tầm xa $d=\dfrac{v_0^2\sin2\alpha}g$. Tầm xa lớn nhất khi $\alpha$ bằng", r"$45^\circ$", [r"$90^\circ$", r"$30^\circ$", r"$60^\circ$"], r"$\sin2\alpha=1$."),
  C(r"Giá trị lớn nhất của $3\sin x+4\cos x$ là", "$5$", ["$7$", "$4$", "$1$"], r"$=5\sin(x+\varphi)$ với $\cos\varphi=\dfrac35$, $\sin\varphi=\dfrac45$."),
  C(r"Tam giác $ABC$ thỏa mãn $\sin A=2\sin B\cos C$ thì tam giác đó", "cân tại $A$", ["vuông tại $A$", "cân tại $B$", "đều"], r"$\sin(B+C)=2\sin B\cos C\Rightarrow\sin(B-C)=0$ nên $B=C$."),
 ], tf=[
  F(r"Hai dao động $x_1=3\cos\left(4t+\dfrac\pi6\right)$, $x_2=3\cos\left(4t-\dfrac\pi6\right)$ (cm).", (r"$x_1+x_2=6\cos4t\cos\dfrac\pi6$.", 1, r"Tổng thành tích."), (r"Biên độ của dao động tổng hợp là 6 cm.", 0, r"$6\cdot\dfrac{\sqrt3}2=3\sqrt3$ cm."), (r"$x_1-x_2=-3\sin4t$.", 1, r"$-2\cdot3\sin4t\sin\dfrac\pi6$."), (r"Tại $t=0$, $x_1=x_2$.", 1, r"$\cos\dfrac\pi6=\cos\left(-\dfrac\pi6\right)$.")),
 ], sa=[
  S(r"Hai dây cáp neo cùng một cột tại độ cao 12 m và 6 m xuống cùng một điểm cách chân cột 8 m. Gọi $\varphi$ là góc giữa hai dây. Tính $\tan\varphi$ (làm tròn đến hàng phần trăm).", 0.35, r"$\tan a=\dfrac{12}8=1,5$; $\tan b=0,75$; $\tan(a-b)=\dfrac{0,75}{1+1,125}\approx0,35$."),
  S(r"Giá trị nhỏ nhất của $\sin x\cos x+2$ là bao nhiêu?", 1.5, r"$\dfrac12\sin2x+2\ge1,5$."),
 ], es=[
  E(r"Một bức tranh cao 2 m treo trên tường, mép dưới cao hơn tầm mắt người xem 1 m. Người xem đứng cách tường $x$ (m). Gọi $\varphi$ là góc nhìn bức tranh.<br>a) Chứng minh $\tan\varphi=\dfrac{2x}{x^2+3}$.<br>b) So sánh góc nhìn khi $x=1$; $x=\sqrt3$; $x=3$.", r"a) Góc nâng tới mép trên có tang $\dfrac3x$, tới mép dưới có tang $\dfrac1x$. $\tan\varphi=\dfrac{\frac3x-\frac1x}{1+\frac3{x^2}}=\dfrac{2x}{x^2+3}$.<br>b) $x=1$: $\dfrac12$; $x=\sqrt3$: $\dfrac{2\sqrt3}6\approx0,577$; $x=3$: $\dfrac12$. Góc nhìn lớn nhất trong ba vị trí là tại $x=\sqrt3$, khi đó $\varphi=30^\circ$."),
  E(r"Tính $T=\sin^2x+\sin^2\left(x+\dfrac{2\pi}3\right)+\sin^2\left(x-\dfrac{2\pi}3\right)$.", r"$T=\dfrac32-\dfrac12\left[\cos2x+\cos\left(2x+\dfrac{4\pi}3\right)+\cos\left(2x-\dfrac{4\pi}3\right)\right]$.<br>Hai số hạng sau có tổng $2\cos2x\cos\dfrac{4\pi}3=-\cos2x$. Vậy $T=\dfrac32$."),
 ]),
]
