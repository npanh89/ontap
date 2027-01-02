# Toan 12 (KNTT, tap 2) - Bai 15. Phuong trinh duong thang trong khong gian
from soan12 import *
KEY = "toan12-bai15"
PHIEU = [
 chon("ts", "Hoạt động 1. Vectơ chỉ phương và phương trình tham số", r"Đường thẳng $d$ đi qua $M(1;-2;3)$ và có vectơ chỉ phương $\vec u=(2;1;-1)$.",
  r"""a) Điểm $N(x;y;z)$ thuộc $d$ khi $\V{MN}$ [[cùng phương|vuông góc]] với $\vec u$, tức là $\V{MN}=t\vec u$.
b) Phương trình tham số: $x=$ [[1 + 2t|2 + t|1 − 2t]], $y=$ [[−2 + t|1 − 2t|−2 − t]], $z=$ [[3 − t|3 + t|−1 + 3t]]
c) Ứng với $t=2$ ta được điểm [[(5; 0; 1)|(5; −4; 1)|(3; −1; 2)]] thuộc $d$.
d) Vectơ $(-4;-2;2)$ [[cũng là|không là]] vectơ chỉ phương của $d$.""",
  r"Ghi nhớ: đường thẳng qua $M(x_0;y_0;z_0)$, vectơ chỉ phương $\vec u=(a;b;c)$ có phương trình tham số $\TS{x_0+at}{y_0+bt}{z_0+ct}$ $(t\in\mathbb{R})$.", P1),
 chon("ct", "Hoạt động 2. Phương trình chính tắc", r"Viết phương trình chính tắc của đường thẳng đi qua $A(2;0;-1)$ và $B(5;4;1)$.",
  r"""a) Vectơ chỉ phương $\V{AB}=$ [[(3; 4; 2)|(7; 4; 0)|(−3; −4; 2)]]
b) Dùng điểm $A$, tử số của ba phân số lần lượt là [[x − 2; y; z + 1|x + 2; y; z − 1|x − 3; y − 4; z − 2]]
c) Mẫu số của ba phân số lần lượt là [[3; 4; 2|2; 0; −1|5; 4; 1]]
d) Chỉ viết được dạng chính tắc khi ba tọa độ của vectơ chỉ phương đều [[khác 0|dương|bằng nhau]]""",
  r"Ghi nhớ: $\dfrac{x-x_0}{a}=\dfrac{y-y_0}{b}=\dfrac{z-z_0}{c}$. Cẩn thận dấu: $z+1$ tức là $z_0=-1$."),
 chon("vt", "Hoạt động 3. Vị trí tương đối của hai đường thẳng", r"$d_1$ đi qua $A$, vectơ chỉ phương $\vec u_1$; $d_2$ đi qua $B$, vectơ chỉ phương $\vec u_2$.",
  r"""a) $\vec u_1$, $\vec u_2$ cùng phương và $A\notin d_2$: hai đường thẳng [[song song|trùng nhau|chéo nhau]]
b) $\vec u_1$, $\vec u_2$ cùng phương và $A\in d_2$: hai đường thẳng [[trùng nhau|song song|cắt nhau]]
c) $[\vec u_1,\vec u_2]\ne\vec0$ và $\V{AB}\cdot[\vec u_1,\vec u_2]=0$: hai đường thẳng [[cắt nhau|chéo nhau|song song]]
d) $\V{AB}\cdot[\vec u_1,\vec u_2]\ne0$: hai đường thẳng [[chéo nhau|cắt nhau|vuông góc]]
e) $\vec u_1\cdot\vec u_2=0$: hai đường thẳng [[vuông góc|song song|trùng nhau]]""",
  r"Lưu ý: hai đường thẳng vuông góc có thể cắt nhau hoặc chéo nhau."),
 chon("ap", "Hoạt động 4. Xét vị trí tương đối", r"Cho $d_1$: $\TS{1+t}{2-t}{3t}$ và $d_2$: $\TS{2+2s}{1+s}{3-s}$.",
  r"""a) $\vec u_1=$ [[(1; −1; 3)|(1; 2; 3)|(1; 2; 0)]], $\vec u_2=$ [[(2; 1; −1)|(2; 1; 3)|(2; 1; 1)]]
b) Hai vectơ này [[không cùng phương|cùng phương]].
c) Giải hệ từ $x$ và $y$: $1+t=2+2s$, $2-t=1+s$ được $t=$ [[1|0|2]], $s=$ [[0|1|−1]]
d) Thử vào $z$: hai vế [[bằng nhau|khác nhau]], vậy hai đường thẳng [[cắt nhau|chéo nhau]] tại điểm [[(2; 1; 3)|(1; 2; 0)|(2; 1; 0)]]""",
  r"Lưu ý: hai đường thẳng dùng hai tham số khác nhau. Dùng chung một chữ $t$ là lỗi hay gặp nhất."),
 viet("b1", "Bài 1. Viết phương trình đường thẳng", r"Viết phương trình tham số và phương trình chính tắc (nếu có) của đường thẳng $d$:<br>a) đi qua $A(1;2;-1)$ và $B(3;-1;4)$;<br>b) đi qua $M(2;0;-3)$ và vuông góc với $(P)$: $2x-3y+z-1=0$;<br>c) đi qua $N(0;1;4)$ và song song với trục $Oy$.",
  r"a) $\V{AB}=(2;-3;5)$: $\TS{1+2t}{2-3t}{-1+5t}$; chính tắc $\CT{x-1}{2}{y-2}{-3}{z+1}{5}$.<br>b) $\vec u=\vec n_P=(2;-3;1)$: $\TS{2+2t}{-3t}{-3+t}$; chính tắc $\CT{x-2}{2}{y}{-3}{z+3}{1}$.<br>c) $\vec u=(0;1;0)$: $\TS{0}{1+t}{4}$; không có phương trình chính tắc.", P2),
 viet("b2", "Bài 2. Hình chiếu của một điểm", r"Cho $(P)$: $x+y-2z+3=0$ và $A(2;3;-1)$.<br>a) Viết phương trình đường thẳng $d$ đi qua $A$ và vuông góc với $(P)$.<br>b) Tìm hình chiếu vuông góc $H$ của $A$ trên $(P)$.",
  r"a) $d$: $\TS{2+t}{3+t}{-1-2t}$.<br>b) $H\in d$ và $H\in(P)$: $(2+t)+(3+t)-2(-1-2t)+3=0\Leftrightarrow6t+10=0\Leftrightarrow t=-\dfrac53$.<br>$H\left(\dfrac13;\dfrac43;\dfrac73\right)$."),
 viet("vd", "Bài 3. Hai máy bay trên màn hình ra đa", r"Trên màn hình ra đa (đơn vị km, thời gian $t$ tính bằng phút), máy bay $A$ ở vị trí $(10+12t;\,5+5t;\,9)$, máy bay $B$ ở vị trí $(70-3t;\,10+4t;\,9)$.<br>a) Đường bay của hai máy bay có cắt nhau không? Tại điểm nào?<br>b) Hai máy bay có cùng lúc ở điểm đó không?",
  r"a) Giải $10+12t=70-3s$ và $5+5t=10+4s$: $4t+s=20$, $5t-4s=5\Rightarrow t=\dfrac{85}{21}\approx4{,}05$; $s=\dfrac{80}{21}\approx3{,}81$. Cao độ đều bằng $9$ nên hai đường bay cắt nhau, tại điểm gần đúng $(58{,}6;\,25{,}2;\,9)$.<br>b) $t\ne s$ nên hai máy bay không đến điểm đó cùng lúc. Máy bay $B$ đến trước khoảng $0{,}24$ phút (khoảng $14$ giây), đây là khoảng cách thời gian rất nguy hiểm trong thực tế.", P3),
]
BAI_TAP = [
 bo("toan12-bai15-cb", "Bài tập cơ bản", "Cơ bản", 45,
  mc=[
   C(r"Đường thẳng $d$: $\CT{x-1}{2}{y+3}{-1}{z}{4}$ có một vectơ chỉ phương là", [r"$\vec u=(2;-1;4)$", r"$\vec u=(1;-3;0)$", r"$\vec u=(2;1;4)$", r"$\vec u=(-1;3;0)$"], "Ba mẫu số lập thành một vectơ chỉ phương.", "(2,-1,4)"),
   C(r"Đường thẳng $d$: $\TS{2-t}{3}{1+5t}$ có một vectơ chỉ phương là", [r"$\vec u=(-1;0;5)$", r"$\vec u=(2;3;1)$", r"$\vec u=(-1;3;5)$", r"$\vec u=(1;0;5)$"], r"Hệ số của $t$ trong $y$ bằng $0$.", "(-1,0,5)"),
   C(r"Đường thẳng đi qua $M(1;0;-2)$, có vectơ chỉ phương $\vec u=(3;-1;2)$ có phương trình tham số là", [r"$\TS{1+3t}{-t}{-2+2t}$", r"$\TS{3+t}{-1}{2-2t}$", r"$\TS{1+3t}{t}{-2+2t}$", r"$\TS{1+3t}{-t}{2+2t}$"], "Điểm cho hằng số, vectơ cho hệ số của $t$.", "dg((1,0,-2),(3,-1,2))"),
   C(r"Đường thẳng đi qua $A(1;2;3)$ và $B(2;4;6)$ có phương trình chính tắc là", [r"$\CT{x-1}{1}{y-2}{2}{z-3}{3}$", r"$\CT{x-1}{2}{y-2}{4}{z-3}{5}$", r"$\CT{x+1}{1}{y+2}{2}{z-3}{3}$", r"$\CT{x-1}{3}{y-2}{2}{z-3}{1}$"], r"$\V{AB}=(1;2;3)$.", "dg((1,2,3),(1,2,3))"),
   C(r"Điểm nào thuộc đường thẳng $d$: $\TS{1+t}{2-2t}{3+t}$?", ["$(2;0;4)$", "$(1;-2;1)$", "$(2;4;4)$", "$(0;4;4)$"], r"Với $t=1$ được $(2;0;4)$.", "(2,0,4)"),
   C(r"Đường thẳng đi qua $M(2;-1;1)$ và vuông góc với $(P)$: $x+3y-2z+5=0$ có phương trình là", [r"$\CT{x-2}{1}{y+1}{3}{z-1}{-2}$", r"$\CT{x-2}{1}{y+1}{3}{z-1}{2}$", r"$\CT{x+2}{1}{y-1}{3}{z+1}{-2}$", r"$\CT{x-1}{2}{y-3}{-1}{z+2}{1}$"], r"$\vec u=\vec n_P=(1;3;-2)$.", "dg((2,-1,1),(1,3,-2))"),
   C(r"Đường thẳng đi qua $N(0;2;-1)$ và song song với $d$: $\CT{x-3}{2}{y}{1}{z+4}{-5}$ có phương trình là", [r"$\TS{2t}{2+t}{-1-5t}$", r"$\TS{3}{2t}{-4-t}$", r"$\TS{2}{1+2t}{-5-t}$", r"$\TS{2t}{2-t}{-1-5t}$"], r"Lấy $\vec u=(2;1;-5)$.", "dg((0,2,-1),(2,1,-5))"),
   C(r"Trục $Oz$ có phương trình tham số là", [r"$\TS{0}{0}{t}$", r"$\TS{t}{0}{0}$", r"$\TS{t}{t}{0}$", r"$\TS{0}{t}{0}$"], r"Đi qua $O$, vectơ chỉ phương $\vec k=(0;0;1)$.", "dg((0,0,0),(0,0,1))"),
   C(r"Hai đường thẳng $d_1$: $\CT{x}{1}{y-1}{2}{z}{-1}$ và $d_2$: $\CT{x-1}{2}{y}{4}{z-1}{-2}$", ["song song", "trùng nhau", "cắt nhau", "chéo nhau"], r"$\vec u_2=2\vec u_1$. Điểm $(0;1;0)\in d_1$ không thuộc $d_2$ vì $\dfrac{-1}{2}\ne\dfrac14$.", "dg((0,1,0),(1,2,-1))!=dg((1,0,1),(2,4,-2)) and tl((1,2,-1),(2,4,-2))"),
   C(r"Hai đường thẳng có vectơ chỉ phương $\vec u_1=(1;2;-1)$ và $\vec u_2=(3;m;1)$ vuông góc với nhau khi", ["$m=-1$", "$m=1$", "$m=-2$", "$m=2$"], r"$3+2m-1=0\Leftrightarrow m=-1$.", "solve(vh((1,2,-1),(3,m,1)),m)[0]"),
   C(r"Giao điểm của đường thẳng $d$: $\TS{1+t}{-t}{2+2t}$ với mặt phẳng $(Oxy)$ là", ["$(0;1;0)$", "$(1;0;2)$", "$(2;-1;0)$", "$(0;-1;0)$"], r"$z=0\Leftrightarrow t=-1$, được $(0;1;0)$.", "(0,1,0)"),
   C(r"Giao điểm của $d$: $\TS{t}{1+t}{2-t}$ và $(P)$: $x+2y+z-6=0$ là", ["$(1;2;1)$", "$(0;1;2)$", "$(2;3;0)$", "$(1;1;3)$"], r"$t+2+2t+2-t-6=0\Leftrightarrow2t=2\Leftrightarrow t=1$.", "(lambda s:(s,1+s,2-s))(solve(t+2*(1+t)+2-t-6,t)[0])"),
   C(r"Cho $d$: $\CT{x-1}{2}{y}{1}{z+1}{1}$ và $(P)$: $x-y-z+3=0$. Khẳng định nào đúng?", [r"$d$ song song với $(P)$", r"$d$ nằm trong $(P)$", r"$d$ vuông góc với $(P)$", r"$d$ cắt $(P)$ nhưng không vuông góc"], r"$\vec u\cdot\vec n=2-1-1=0$; điểm $(1;0;-1)$ cho $1+1+3=5\ne0$ nên $d\parallel(P)$.", "vh((2,1,1),(1,-1,-1))==0 and the(x-y-z+3,(1,0,-1))!=0"),
   C(r"Vectơ nào sau đây là vectơ chỉ phương của đường thẳng vuông góc với cả hai đường thẳng có vectơ chỉ phương $\vec u_1=(1;0;1)$ và $\vec u_2=(0;1;1)$?", ["$(1;1;-1)$", "$(1;1;1)$", "$(1;-1;1)$", "$(-1;1;1)$"], r"$[\vec u_1,\vec u_2]=(-1;-1;1)$, cùng phương với $(1;1;-1)$.", "tuple(-i for i in ch((1,0,1),(0,1,1)))"),
  ],
  tf=[
   D(r"Cho đường thẳng $d$: $\CT{x+1}{3}{y-2}{-2}{z}{1}$.",
     T(r"$d$ đi qua điểm $A(-1;2;0)$.", True, r"Ba phân số đều bằng $0$."),
     T(r"$\vec u=(6;-4;2)$ là một vectơ chỉ phương của $d$.", True, r"$\vec u=2(3;-2;1)$."),
     T(r"Điểm $B(2;0;-1)$ thuộc $d$.", False, r"$\dfrac33=1$, $\dfrac{-2}{-2}=1$ nhưng $\dfrac{-1}{1}=-1$."),
     T(r"$d$ vuông góc với mặt phẳng $3x-2y+z=0$.", True, r"$\vec u$ cùng phương với $\vec n=(3;-2;1)$.")),
   D(r"Cho $d_1$: $\TS{1+2t}{t}{3-t}$ và $d_2$: $\TS{1-s}{2s}{3}$.",
     T(r"Hai đường thẳng cùng đi qua điểm $(1;0;3)$.", True, r"Ứng với $t=0$ và $s=0$."),
     T(r"Hai đường thẳng vuông góc với nhau.", True, r"$(2;1;-1)\cdot(-1;2;0)=0$.", "vh((2,1,-1),(-1,2,0))==0"),
     T(r"Hai đường thẳng chéo nhau.", False, r"Chúng có điểm chung và không cùng phương nên cắt nhau."),
     T(r"Mặt phẳng chứa $d_1$ và $d_2$ có một vectơ pháp tuyến là $(2;1;5)$.", True, r"$[\vec u_1,\vec u_2]=(0+2;\,1-0;\,4+1)=(2;1;5)$.", "ch((2,1,-1),(-1,2,0))==(2,1,5)")),
   D(r"Cho hai điểm $A(1;1;2)$, $B(3;-1;0)$.",
     T(r"Đường thẳng $AB$ có vectơ chỉ phương $(1;-1;-1)$.", True, r"$\V{AB}=(2;-2;-2)$."),
     T(r"$\TS{3+t}{-1-t}{-t}$ là một phương trình tham số của $AB$.", True, r"Đi qua $B$, vectơ chỉ phương $(1;-1;-1)$.", "dg((3,-1,0),(1,-1,-1))==dg((1,1,2),(2,-2,-2))"),
     T(r"Đường thẳng $AB$ cắt mặt phẳng $(Oyz)$ tại $(0;2;3)$.", True, r"$x=1+t=0\Leftrightarrow t=-1$: $y=1+1=2$, $z=2+1=3$."),
     T(r"Đường thẳng $AB$ đi qua gốc tọa độ.", False, r"$x=0$ khi $t=-1$ nhưng khi đó $y=2\ne0$.")),
  ],
  sa=[
   S(r"Đường thẳng $d$: $\TS{1+2t}{3-t}{t}$ cắt mặt phẳng $(P)$: $x+y+z-10=0$ tại điểm $M(a;b;c)$. Tính $a+b+c$.", 10, r"$M\in(P)$ nên $a+b+c=10$ ($t=3$, $M(7;0;3)$).", "10"),
   S(r"Tìm $m$ để điểm $A(m;1;5)$ thuộc đường thẳng $d$: $\CT{x-1}{2}{y+1}{1}{z-3}{1}$.", 5, r"$\dfrac{1+1}{1}=2$, $\dfrac{5-3}{1}=2$ nên $\dfrac{m-1}{2}=2\Leftrightarrow m=5$.", "1+2*2"),
   S(r"Tìm $m$ để đường thẳng $d$: $\TS{1+mt}{2+t}{-3t}$ song song với mặt phẳng $(P)$: $x+y+z+1=0$.", 2, r"$m+1-3=0\Leftrightarrow m=2$. Khi đó $(1;2;0)\notin(P)$.", "solve(vh((m,1,-3),(1,1,1)),m)[0]"),
   S(r"Hai đường thẳng $\TS{t}{1+t}{2}$ và $\TS{2s}{3-s}{2}$ cắt nhau tại điểm có tung độ bằng bao nhiêu? (Làm tròn đến hàng phần mười.)", 2.3, r"$t=2s$, $1+2s=3-s\Rightarrow s=\dfrac23$. Tung độ $3-\dfrac23=\dfrac73\approx2{,}3$.", "tron(3-R(2,3),1)"),
  ],
  es=[
   L(r"Viết phương trình tham số của đường thẳng $d$ đi qua $M(1;2;-1)$ và vuông góc với mặt phẳng $(ABC)$, biết $A(1;0;0)$, $B(0;2;0)$, $C(0;0;3)$.", r"$(ABC)$: $\dfrac x1+\dfrac y2+\dfrac z3=1\Leftrightarrow6x+3y+2z-6=0$, $\vec u=(6;3;2)$.<br>$d$: $\TS{1+6t}{2+3t}{-1+2t}$.", "mp3((1,0,0),(0,2,0),(0,0,3))==pt(6*x+3*y+2*z-6)"),
   L(r"Xét vị trí tương đối của $d_1$: $\TS{1+t}{2+t}{3-t}$ và $d_2$: $\CT{x}{2}{y-1}{1}{z+1}{1}$.", r"$\vec u_1=(1;1;-1)$, $\vec u_2=(2;1;1)$ không cùng phương. $A(1;2;3)\in d_1$, $B(0;1;-1)\in d_2$, $\V{AB}=(-1;-1;-4)$.<br>$[\vec u_1,\vec u_2]=(2;-3;-1)$; $\V{AB}\cdot[\vec u_1,\vec u_2]=-2+3+4=5\ne0$.<br>Vậy $d_1$ và $d_2$ chéo nhau.", "[ch((1,1,-1),(2,1,1))==(2,-3,-1), vh((-1,-1,-4),(2,-3,-1))==5]"),
   L(r"Tìm hình chiếu vuông góc $H$ của $A(3;1;4)$ trên đường thẳng $d$: $\TS{1+t}{t}{2-t}$.", r"$H(1+t;t;2-t)$, $\V{AH}=(t-2;t-1;-2-t)$. $\V{AH}\cdot\vec u=0$: $(t-2)+(t-1)+(2+t)=0\Leftrightarrow t=\dfrac13$.<br>$H\left(\dfrac43;\dfrac13;\dfrac53\right)$.", "vh(tru((R(4,3),R(1,3),R(5,3)),(3,1,4)),(1,1,-1))==0"),
   L(r"Viết phương trình mặt phẳng chứa đường thẳng $d$: $\CT{x-1}{1}{y}{2}{z+1}{-1}$ và đi qua điểm $A(2;1;1)$.", r"$M(1;0;-1)\in d$, $\vec u=(1;2;-1)$, $\V{MA}=(1;1;2)$.<br>$\vec n=[\vec u,\V{MA}]=(5;-3;-1)$.<br>$5(x-2)-3(y-1)-(z-1)=0\Leftrightarrow5x-3y-z-6=0$.", "mpn(ch((1,2,-1),(1,1,2)),(2,1,1))==pt(5*x-3*y-z-6)"),
  ]),
 bo("toan12-bai15-lt", "Bài tập luyện thêm", "Vừa", 50,
  mc=[
   C(r"Hình chiếu vuông góc của $A(1;2;5)$ trên trục $Oy$ là", ["$(0;2;0)$", "$(1;0;5)$", "$(0;2;5)$", "$(1;2;0)$"], "Giữ tung độ, cho hoành độ và cao độ bằng $0$.", "(0,2,0)"),
   C(r"Hình chiếu vuông góc của $A(2;-1;3)$ trên $(P)$: $x-y+z=0$ là", ["$(0;1;1)$", "$(1;0;2)$", "$(0;1;-1)$", "$(4;-3;5)$"], r"$H(2+t;-1-t;3+t)$: $6+3t=0\Leftrightarrow t=-2$.", "(lambda s:(2+s,-1-s,3+s))(solve(2+t+1+t+3+t,t)[0])"),
   C(r"Điểm đối xứng với $A(1;0;0)$ qua mặt phẳng $(P)$: $x+y+z-4=0$ là", ["$(3;2;2)$", "$(2;1;1)$", "$(3;0;0)$", "$(-1;2;2)$"], r"$H(1+t;t;t)$: $1+3t-4=0\Rightarrow t=1$, $H(2;1;1)$, $A'=2H-A=(3;2;2)$.", "(3,2,2)"),
   C(r"Giao tuyến của hai mặt phẳng $x+y-z=0$ và $x-y+2z-2=0$ có một vectơ chỉ phương là", ["$(1;-3;-2)$", "$(1;3;-2)$", "$(1;-3;2)$", "$(1;1;-1)$"], r"$[(1;1;-1),(1;-1;2)]=(1;-3;-2)$.", "ch((1,1,-1),(1,-1,2))"),
   C(r"Cho $d_1$: $\TS{1+t}{2t}{3}$ và $d_2$: $\TS{s}{1}{2+s}$. Hai đường thẳng này", ["chéo nhau", "cắt nhau", "song song", "trùng nhau"], r"$z$: $3=2+s\Rightarrow s=1$; $y$: $t=\dfrac12$; $x$: $\dfrac32\ne1$. Không có điểm chung và không cùng phương.", "vh((-1,1,-1),ch((1,2,0),(1,0,1)))!=0"),
   C(r"Đường thẳng đi qua $A(1;1;1)$, vuông góc và cắt trục $Oz$ có phương trình là", [r"$\TS{1+t}{1+t}{1}$", r"$\TS{1}{1}{1+t}$", r"$\TS{1+t}{1-t}{1}$", r"$\TS{1+t}{1+t}{1+t}$"], r"Giao điểm là hình chiếu $H(0;0;1)$ của $A$ trên $Oz$, $\V{HA}=(1;1;0)$.", "dg((1,1,1),(1,1,0))"),
   C(r"Đường thẳng đi qua $M(0;1;2)$, song song với cả hai mặt phẳng $(P)$: $x+y+z=0$ và $(Oxy)$ có phương trình là", [r"$\TS{t}{1-t}{2}$", r"$\TS{t}{1+t}{2}$", r"$\TS{t}{1}{2-t}$", r"$\TS{0}{1+t}{2-t}$"], r"$\vec u=[(1;1;1),(0;0;1)]=(1;-1;0)$.", "dg((0,1,2),ch((1,1,1),(0,0,1)))"),
   C(r"Giá trị của $m$ để hai đường thẳng $\TS{1+t}{mt}{-1+2t}$ và $\TS{1-s}{8+s}{3-s}$ cắt nhau là", ["$m=1$", "$m=0$", "$m=2$", "$m=-1$"], r"Từ $x$: $t=-s$. Từ $z$: $-1+2t=3+t\Rightarrow t=4$, $s=-4$. Từ $y$: $4m=8-4\Rightarrow m=1$.", "solve([t+a,-1+2*t-3+a,m*t-8-a],[t,a,m],dict=True)[0][m]"),
   C(r"Khoảng cách từ $A(0;0;0)$ đến đường thẳng $d$: $\TS{1+t}{2-t}{t}$ bằng độ dài $AH$ với $H$ là hình chiếu của $A$ trên $d$. Khoảng cách đó bằng", [r"$\dfrac{\sqrt{42}}{3}$", r"$\sqrt5$", r"$\dfrac{\sqrt{14}}{3}$", r"$\dfrac{14}{3}$"], r"$\V{AH}\cdot\vec u=0$: $(1+t)-(2-t)+t=0\Rightarrow t=\dfrac13$, $H\left(\dfrac43;\dfrac53;\dfrac13\right)$, $AH=\sqrt{\dfrac{42}{9}}$.", "dai((R(4,3),R(5,3),R(1,3)))"),
   C(r"Cho tam giác $ABC$ có $A(1;2;3)$, $B(3;0;1)$, $C(1;4;-1)$. Đường trung tuyến kẻ từ $A$ có một vectơ chỉ phương là", ["$(1;0;-3)$", "$(2;2;0)$", "$(1;2;-3)$", "$(3;4;3)$"], r"Trung điểm $BC$ là $M(2;2;0)$, $\V{AM}=(1;0;-3)$.", "tru((2,2,0),(1,2,3))"),
  ],
  tf=[
   D(r"Cho $d$: $\CT{x-2}{1}{y+1}{1}{z-1}{2}$ và $(P)$: $x+y-z+2=0$.",
     T(r"$d$ song song với $(P)$.", True, r"$\vec u\cdot\vec n=1+1-2=0$ và $(2;-1;1)$ cho $2-1-1+2=2\ne0$.", "vh((1,1,2),(1,1,-1))==0 and the(x+y-z+2,(2,-1,1))!=0"),
     T(r"Khoảng cách giữa $d$ và $(P)$ bằng $2$.", False, r"Bằng khoảng cách từ $(2;-1;1)$: $\dfrac{2}{\sqrt3}=\dfrac{2\sqrt3}{3}$.", "kc((2,-1,1),(1,1,-1,2))==2"),
     T(r"Mặt phẳng chứa $d$ và vuông góc với $(P)$ có vectơ pháp tuyến $(1;-1;0)$.", True, r"$[\vec u,\vec n]=(-3;3;0)$.", "tl(ch((1,1,2),(1,1,-1)),(1,-1,0))"),
     T(r"Hình chiếu vuông góc của $d$ trên $(P)$ là một đường thẳng song song với $d$.", True, r"Vì $d\parallel(P)$.")),
   D(r"Cho $A(1;2;3)$, $d_1$: $\TS{1+t}{t}{2}$ và $d_2$: $\TS{s}{1-s}{s}$.",
     T(r"Mặt phẳng qua $A$ và vuông góc với $d_1$ là $x+y-3=0$.", True, r"$(x-1)+(y-2)=0$.", "mpn((1,1,0),(1,2,3))==pt(x+y-3)"),
     T(r"$d_1$ và $d_2$ vuông góc với nhau.", True, r"$1\cdot1+1\cdot(-1)+0=0$."),
     T(r"$d_1$ và $d_2$ cắt nhau.", False, r"$z$: $s=2$ suy ra điểm $(2;-1;2)$ của $d_2$; $d_1$ tại $x=2$ có $y=1$. Hai đường thẳng chéo nhau.", "vh((-1,1,-2),ch((1,1,0),(1,-1,1)))==0"),
     T(r"Đường thẳng qua $A$ và vuông góc với cả $d_1$, $d_2$ có vectơ chỉ phương $(1;-1;-2)$.", True, r"$[(1;1;0),(1;-1;1)]=(1;-1;-2)$.", "ch((1,1,0),(1,-1,1))==(1,-1,-2)")),
   D(r"Một con kiến bò thẳng đều trong căn phòng. Chọn hệ trục $Oxyz$ (đơn vị dm), sau $t$ giây kiến ở vị trí $M(2+t;\,1+2t;\,2t)$.",
     T(r"Lúc $t=0$ kiến ở vị trí $(2;1;0)$.", True, r"Thay $t=0$."),
     T(r"Tốc độ của kiến là $5$ dm/s.", False, r"$|\vec v|=\sqrt{1+4+4}=3$ (dm/s).", "dai((1,2,2))==5"),
     T(r"Sau $5$ giây kiến ở độ cao $10$ dm so với sàn $(Oxy)$.", True, r"$z=10$."),
     T(r"Kiến chạm bức tường có phương trình $y=17$ sau $8$ giây.", True, r"$1+2t=17\Leftrightarrow t=8$.")),
  ],
  sa=[
   S(r"Gọi $H(a;b;c)$ là hình chiếu vuông góc của $A(4;0;1)$ trên đường thẳng $d$: $\CT{x-1}{1}{y}{1}{z-1}{1}$. Tính $a+b+c$.", 5, r"$H(1+t;t;1+t)$: $(t-3)+t+t=0\Rightarrow t=1$, $H(2;1;2)$.", "(lambda s:2+3*s)(solve(t-3+t+t,t)[0])"),
   S(r"Khoảng cách từ $M(1;2;3)$ đến trục $Ox$ bằng $\sqrt a$. Tìm $a$.", 13, r"Hình chiếu $(1;0;0)$, khoảng cách $\sqrt{4+9}=\sqrt{13}$.", "4+9"),
   S(r"Đường thẳng đi qua $A(1;2;3)$, $B(2;4;1)$ cắt mặt phẳng $(Oxy)$ tại $M$. Tính hoành độ của $M$.", 2.5, r"$\TS{1+t}{2+2t}{3-2t}$, $z=0\Rightarrow t=\dfrac32$, $x=\dfrac52$.", "1+R(3,2)"),
   S(r"Cho $A(1;0;1)$, $B(4;-1;1)$ và đường thẳng $d$: $\TS{t}{1}{1}$. Có hai điểm $M\in d$ để tam giác $MAB$ vuông tại $M$. Tính tổng hai hoành độ của chúng.", 5, r"$M(t;1;1)$, $\V{MA}=(1-t;-1;0)$, $\V{MB}=(4-t;-2;0)$. $\V{MA}\cdot\V{MB}=t^2-5t+6=0\Leftrightarrow t=2$ hoặc $t=3$. Tổng bằng $5$.", "sum(solve((1-t)*(4-t)+2,t))"),
  ],
  es=[
   L(r"Viết phương trình đường thẳng $\Delta$ đi qua $A(1;0;2)$, vuông góc và cắt $d$: $\CT{x-1}{1}{y}{1}{z+1}{2}$.", r"Gọi $H(1+t;t;-1+2t)=\Delta\cap d$. $\V{AH}=(t;t;2t-3)$, $\V{AH}\cdot\vec u=t+t+4t-6=0\Rightarrow t=1$.<br>$\V{AH}=(1;1;-1)$. Vậy $\Delta$: $\TS{1+s}{s}{2-s}$.", "vh((1,1,-1),(1,1,2))==0"),
   L(r"Cho hai đường thẳng $d_1$: $\TS{1+t}{t}{2-t}$ và $d_2$: $\TS{4-2s}{s}{s}$.<br>a) Chứng minh $d_1$ và $d_2$ cắt nhau, tìm giao điểm.<br>b) Viết phương trình mặt phẳng chứa $d_1$ và $d_2$.", r"a) $1+t=4-2s$, $t=s$ cho $t=s=1$; thay vào phương trình còn lại: $2-1=1$ (đúng). $\vec u_1=(1;1;-1)$, $\vec u_2=(-2;1;1)$ không cùng phương nên hai đường thẳng cắt nhau tại $M(2;1;1)$.<br>b) $\vec n=[\vec u_1,\vec u_2]=(2;1;3)$. Mặt phẳng: $2(x-2)+(y-1)+3(z-1)=0\Leftrightarrow2x+y+3z-8=0$."),
   L(r"Cho $(P)$: $2x+y-z-3=0$ và $(Q)$: $x-y+z=0$. Viết phương trình tham số giao tuyến $d$ của $(P)$ và $(Q)$.", r"$\vec u=[\vec n_P,\vec n_Q]=(0;-3;-3)$, chọn $(0;1;1)$.<br>Cho $z=0$: $2x+y=3$, $x-y=0\Rightarrow x=y=1$. $M(1;1;0)\in d$.<br>$d$: $\TS{1}{1+t}{t}$.", "[ch((2,1,-1),(1,-1,1))==(0,-3,-3), the(2*x+y-z-3,(1,1,0))==0, the(x-y+z,(1,1,0))==0]"),
  ]),
 bo("toan12-bai15-vd", "Bài tập vận dụng", "Nâng cao", 50,
  mc=[
   C(r"Cho $A(1;2;0)$, $B(3;0;4)$ và đường thẳng $d$: $\TS{t}{t}{1}$. Điểm $M\in d$ thỏa mãn $MA=MB$ là điểm nào?", [r"Không tồn tại", "$(1;1;1)$", "$(2;2;1)$", "$(0;0;1)$"], r"$MA^2=(t-1)^2+(t-2)^2+1=2t^2-6t+6$; $MB^2=(t-3)^2+t^2+9=2t^2-6t+18$. Hai biểu thức không bao giờ bằng nhau.", "simplify((t-1)**2+(t-2)**2+1-(t-3)**2-t**2-9)==-12"),
   C(r"Đường thẳng $\Delta$ nằm trong $(P)$: $x+y+z-3=0$, cắt và vuông góc với $d$: $\CT{x-1}{2}{y-1}{1}{z-1}{1}$ có một vectơ chỉ phương là", ["$(0;1;-1)$", "$(1;-1;0)$", "$(1;0;-1)$", "$(0;1;1)$"], r"$\vec u=[\vec n_P,\vec u_d]=(0;1;-1)$.", "ch((1,1,1),(2,1,1))"),
   C(r"Một cột đèn thẳng đứng có chân là $O$, đỉnh là $A(0;0;6)$ (đơn vị mét), mặt đất là $(Oxy)$. Tia nắng có hướng $\vec u=(1;2;-2)$. Bóng của cột đèn trên mặt đất dài", [r"$3\sqrt5$ m", "$6$ m", "$9$ m", r"$\sqrt5$ m"], r"Tia nắng qua $A$: $\TS{t}{2t}{6-2t}$, chạm đất khi $t=3$ tại $B(3;6;0)$. Bóng là đoạn $OB=\sqrt{9+36}=3\sqrt5$ (m).", "dai((3,6,0))"),
   C(r"Tia sáng đi từ $A(2;1;3)$ tới gương phẳng $(Oxy)$ rồi phản xạ qua $B(4;5;1)$. Điểm tới trên gương là", ["$(3{,}5;4;0)$", "$(3;3;0)$", "$(2{,}5;2;0)$", "$(3;3;2)$"], r"$A'(2;1;-3)$ đối xứng với $A$ qua gương. $A'B$: $(2+2t;1+4t;-3+4t)$, $z=0\Rightarrow t=\dfrac34$, được $(3{,}5;4;0)$.", "(2+2*R(3,4),1+4*R(3,4),0)"),
   C(r"Một máy bay hạ cánh theo đường thẳng từ $A(0;0;6)$ tới điểm chạm đất $B(48;14;0)$ (đơn vị km). Khi máy bay ở độ cao $1{,}5$ km, hoành độ của nó là", ["$36$", "$12$", "$24$", "$40$"], r"$\V{AB}=(48;14;-6)$, $6-6t=1{,}5\Rightarrow t=0{,}75$, $x=36$.", "48*R(3,4)"),
   C(r"Cho hai đường thẳng $d_1$: $\TS{1+t}{t}{2}$, $d_2$: $\TS{1}{s}{-s}$. Đường thẳng qua gốc $O$ cắt cả $d_1$ và $d_2$ có một vectơ chỉ phương là", ["$(1;2;-2)$", "$(1;-2;2)$", "$(1;2;2)$", "$(2;1;2)$"], r"$M(1+t;t;2)$, $N(1;s;-s)$, $\V{OM}=k\V{ON}$: $1+t=k$, $t=ks$, $2=-ks$. Suy ra $t=-2$, $k=-1$, $s=2$, $N(1;2;-2)$.", "(1,2,-2)"),
  ],
  tf=[
   D(r"Hai tàu ngầm chuyển động thẳng đều (đơn vị trăm mét, $t$ tính bằng phút): tàu $A$ ở $(t;\,2t;\,-1)$, tàu $B$ ở $(6-t;\,t+3;\,-1)$.",
     T(r"Lúc $t=0$, hai tàu cách nhau $3\sqrt5$ (trăm mét).", True, r"$A(0;0;-1)$, $B(6;3;-1)$: $\sqrt{36+9}=3\sqrt5$.", "dai((6,3,0))==3*sqrt(5)"),
     T(r"Hai tàu chuyển động cùng độ sâu.", True, r"Cao độ đều bằng $-1$."),
     T(r"Tại $t=3$ hai tàu ở cùng một vị trí.", True, r"$A(3;6;-1)$, $B(3;6;-1)$: hai tàu sẽ va chạm nếu không đổi hướng."),
     T(r"Tốc độ của hai tàu bằng nhau.", False, r"$|\vec v_A|=\sqrt5$, $|\vec v_B|=\sqrt2$.")),
   D(r"Cho tứ diện $ABCD$ với $A(0;0;0)$, $B(2;0;0)$, $C(0;2;0)$, $D(0;0;2)$.",
     T(r"Đường thẳng $BC$ có phương trình $\TS{2-t}{t}{0}$.", True, r"$\V{BC}=(-2;2;0)$."),
     T(r"$AD$ vuông góc với $BC$.", True, r"$(0;0;2)\cdot(-2;2;0)=0$."),
     T(r"Đường cao kẻ từ $A$ của tứ diện có vectơ chỉ phương $(1;1;1)$.", True, r"$(BCD)$: $x+y+z-2=0$.", "mp3((2,0,0),(0,2,0),(0,0,2))==pt(x+y+z-2)"),
     T(r"Chân đường cao kẻ từ $A$ là $(1;1;1)$.", False, r"$3t=2\Rightarrow H\left(\dfrac23;\dfrac23;\dfrac23\right)$.")),
  ],
  sa=[
   S(r"Một drone xuất phát từ $A(0;0;2)$ bay thẳng theo hướng $\vec u=(2;1;2)$ với tốc độ $6$ m/s (đơn vị trên trục là mét). Sau bao nhiêu giây drone đạt độ cao $50$ m?", 12, r"$|\vec u|=3$ nên vận tốc là $2\vec u=(4;2;4)$ (m/s). $2+4t=50\Rightarrow t=12$.", "(50-2)/(6*R(2,3))", "giây"),
   S(r"Một trạm phát sóng đặt trên đồi tại $T(7;1;2)$. Một xe chạy trên con đường thẳng $\TS{2t}{t}{0}$ (đơn vị km). Khoảng cách ngắn nhất từ xe đến trạm bằng bao nhiêu km?", 3, r"$M(2t;t;0)$, $\V{TM}=(2t-7;t-1;-2)$. $\V{TM}\cdot\vec u=2(2t-7)+(t-1)=0\Rightarrow t=3$, $M(6;3;0)$, $TM=\sqrt{1+4+4}=3$.", "dai((6-7,3-1,-2)) if vh((6-7,3-1,-2),(2,1,0))==0 else 0", "km"),
   S(r"Cho $d_1$: $\TS{1+t}{2-t}{t}$ và $d_2$: $\TS{2s}{1}{1+s}$. Mặt phẳng chứa $d_1$ và song song với $d_2$ có phương trình $x-y+cz+d=0$. Tính $c+d$.", -1, r"$\vec n=[\vec u_1,\vec u_2]=(-1;1;2)$, chọn $(1;-1;-2)$. Đi qua $(1;2;0)$: $(x-1)-(y-2)-2z=0\Leftrightarrow x-y-2z+1=0$. $c+d=-2+1=-1$.", "-1 if mpn(ch((1,-1,1),(2,0,1)),(1,2,0))==pt(x-y-2*z+1) else 0"),
  ],
  es=[
   L(r"Tại một nút giao thông (đơn vị mét, mặt đất là $(Oxy)$), tim cầu vượt là đường thẳng đi qua $A(0;0;6)$ có vectơ chỉ phương $\vec u_1=(1;1;0)$; tim đường bên dưới đi qua $B(10;0;0)$ có vectơ chỉ phương $\vec u_2=(1;-1;0)$.<br>a) Xét vị trí tương đối của hai đường thẳng đó.<br>b) Tìm điểm trên tim đường bên dưới nằm ngay phía dưới tim cầu vượt. Cầu vượt cao hơn mặt đường bao nhiêu mét?", r"a) $[\vec u_1,\vec u_2]=(0;0;-2)$, $\V{AB}=(10;0;-6)$, $\V{AB}\cdot[\vec u_1,\vec u_2]=12\ne0$ nên hai đường thẳng chéo nhau.<br>b) Cầu vượt: $(t;t;6)$; đường dưới: $(10+s;-s;0)$. Cùng hoành độ và tung độ khi $t=10+s$, $t=-s$, suy ra $s=-5$, $t=5$. Điểm cần tìm là $(5;5;0)$, cầu vượt cao hơn mặt đường $6$ m."),
   L(r"Một dây cáp nối đỉnh cột $A(0;0;10)$ với điểm neo $B(6;8;0)$ trên mặt đất (đơn vị mét).<br>a) Viết phương trình đường thẳng chứa dây cáp.<br>b) Một biển báo phản quang gắn trên dây ở độ cao $4$ m. Tìm vị trí của biển báo và khoảng cách từ biển báo đến điểm neo $B$ (làm tròn đến hàng phần mười).", r"a) $\V{AB}=(6;8;-10)$, chọn $\vec u=(3;4;-5)$: $\TS{3t}{4t}{10-5t}$.<br>b) $10-5t=4\Rightarrow t=1{,}2$: $C(3{,}6;4{,}8;4)$. $CB=\sqrt{2{,}4^2+3{,}2^2+4^2}=\sqrt{32}\approx5{,}7$ (m).", "gan(sqrt(2.4**2+3.2**2+16),5.7,0.05)"),
  ]),
]
