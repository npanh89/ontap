# Toan 10 (KNTT, tap 2) - Bai 19. Phuong trinh duong thang: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai19"
DT = ve((-2, 5), (-2, 4), doan=[((-2, 10 / 3), (5, -4 / 3))], diem=[(3, 0, "A", "tr"), (0, 2, "B", "tr")])
PHIEU = [
 chon("vt", "Hoạt động 1. Vectơ pháp tuyến, vectơ chỉ phương", r"Vectơ $\vec n\ne\vec0$ gọi là <b>vectơ pháp tuyến</b> của đường thẳng $\Delta$ nếu giá của nó vuông góc với $\Delta$. Vectơ $\vec u\ne\vec0$ gọi là <b>vectơ chỉ phương</b> của $\Delta$ nếu giá của nó song song hoặc trùng với $\Delta$.",
      r"<p>a) Cho $A(1;2)$, $B(3;5)$. Đường thẳng $AB$ có một vectơ chỉ phương là $\overrightarrow{AB}=$ [[(2; 3)|(4; 7)|(−2; 3)]].</p><p>b) Một vectơ pháp tuyến của $AB$ là [[(3; −2)|(2; 3)|(3; 2)]], vì tích vô hướng của nó với $\overrightarrow{AB}$ bằng [[0|1|12]].</p>"
      r"<p>c) Nếu $\vec n(a;b)$ là vectơ pháp tuyến thì $\vec u$ [[(b; −a)|(a; −b)|(a; b)]] là một vectơ chỉ phương.</p>", r"Ghi nhớ: nếu $\vec n$ là vectơ pháp tuyến thì $k\vec n$ ($k\ne0$) cũng là vectơ pháp tuyến của đường thẳng đó. Với vectơ chỉ phương cũng vậy.", "I. Hình thành kiến thức"),
 chon("tq", "Hoạt động 2. Phương trình tổng quát", r"Lập phương trình đường thẳng $\Delta$ đi qua $A(2;1)$ và có vectơ pháp tuyến $\vec n(3;4)$.",
      r"<p>a) Điểm $M(x;y)$ thuộc $\Delta$ khi $\overrightarrow{AM}(x-2;y-1)$ [[vuông góc|cùng phương]] với $\vec n$.</p><p>b) Tức là $3(x-2)+4(y-1)=$ [[0|10|1]].</p><p>c) Thu gọn: [[3x + 4y − 10 = 0|3x + 4y + 10 = 0|4x + 3y − 11 = 0]].</p><p>d) Điểm $B(-2;4)$ [[thuộc|không thuộc]] $\Delta$.</p>",
      r"Ghi nhớ: đường thẳng qua $A(x_0;y_0)$ có vectơ pháp tuyến $\vec n(a;b)$ có phương trình $a(x-x_0)+b(y-y_0)=0$. Mọi đường thẳng đều có phương trình tổng quát dạng $ax+by+c=0$ với $a$, $b$ không đồng thời bằng 0."),
 chon("ts", "Hoạt động 3. Phương trình tham số", r"Đường thẳng $d$ đi qua $A(1;-2)$ và có vectơ chỉ phương $\vec u(3;1)$.",
      "<p>a) Phương trình tham số của $d$: $x=$ [[1 + 3t|3 + t|1 − 3t]], $y=$ [[−2 + t|1 − 2t|2 + t]].</p><p>b) Với $t=2$ ta được điểm [[(7; 0)|(5; −1)|(7; −4)]] thuộc $d$.</p><p>c) Điểm $M(-2;-3)$ ứng với $t=$ [[−1|1|−3]].</p><p>d) Một vectơ pháp tuyến của $d$ là [[(1; −3)|(3; 1)|(1; 3)]].</p>",
      "Ghi nhớ: đường thẳng qua $A(x_0;y_0)$ có vectơ chỉ phương $\\vec u(a;b)$ có phương trình tham số $" + PT("x_0+at", "y_0+bt") + "$ ($t$ là tham số)."),
 chon("dd", "Hoạt động 4. Đường thẳng đi qua hai điểm", "Đường thẳng cắt trục $Ox$ tại $A(3;0)$, cắt trục $Oy$ tại $B(0;2)$." + DT,
      r"<p>a) $\overrightarrow{AB}=$ [[(−3; 2)|(3; 2)|(3; −2)]] là vectơ chỉ phương, nên $\vec n=$ [[(2; 3)|(3; 2)|(2; −3)]] là vectơ pháp tuyến.</p><p>b) Phương trình tổng quát: [[2x + 3y − 6 = 0|3x + 2y − 6 = 0|2x + 3y + 6 = 0]].</p><p>c) Chia hai vế cho 6 được $\dfrac x3+\dfrac y2=$ [[1|0|6]].</p>",
      r"Ghi nhớ: đường thẳng cắt hai trục tại $A(a;0)$, $B(0;b)$ ($ab\ne0$) có phương trình $\dfrac xa+\dfrac yb=1$ (phương trình đoạn chắn)."),
 chon("l1", "Bài 1. Chọn phương trình đúng", "Làm ra nháp rồi chọn.", hang((r"a) Qua $M(1;3)$, vectơ pháp tuyến $\vec n(2;-1)$", "[[2x − y + 1 = 0|2x − y − 1 = 0|x + 2y − 7 = 0]]"), (r"b) Qua $M(4;-1)$, song song với trục $Ox$", "[[y = −1|x = 4|y = 4]]"), (r"c) Qua $O$ và $A(2;5)$", "[[5x − 2y = 0|2x − 5y = 0|5x + 2y = 0]]")), phan="II. Luyện tập"),
 viet("l2", "Bài 2. Tam giác", "Cho tam giác $ABC$ có $A(1;4)$, $B(3;-1)$, $C(6;2)$. Viết phương trình tổng quát của:<br>a) đường thẳng $BC$;<br>b) đường cao kẻ từ $A$;<br>c) đường trung tuyến kẻ từ $A$.",
      r"a) $\overrightarrow{BC}(3;3)$, chọn $\vec n(1;-1)$: $x-3-(y+1)=0\Leftrightarrow x-y-4=0$.<br>b) Đường cao nhận $\overrightarrow{BC}$, chọn $\vec n(1;1)$: $x-1+y-4=0\Leftrightarrow x+y-5=0$.<br>c) Trung điểm $BC$ là $M\left(\dfrac92;\dfrac12\right)$, $\overrightarrow{AM}\left(\dfrac72;-\dfrac72\right)$, chọn $\vec u(1;-1)$, $\vec n(1;1)$: $x+y-5=0$. Đường cao và trung tuyến trùng nhau vì tam giác cân tại $A$ ($AB=AC=\sqrt{29}$)."),
 viet("l3", "Bài 3. Đổi dạng phương trình", "a) Viết phương trình tham số của đường thẳng $2x-y+5=0$.<br>b) Viết phương trình tổng quát của đường thẳng $" + PT("4-t", "1+2t") + "$.", "a) $\\vec n(2;-1)$ nên $\\vec u(1;2)$; đi qua $(0;5)$: $" + PT("t", "5+2t") + "$.<br>b) $\\vec u(-1;2)$ nên $\\vec n(2;1)$, đi qua $(4;1)$: $2(x-4)+(y-1)=0\\Leftrightarrow2x+y-9=0$."),
 viet("vd", "Bài 4. Độ C và độ F", "Nước đóng băng ở 0°C, tức 32°F và sôi ở 100°C, tức 212°F. Trong mặt phẳng $Oxy$, mỗi điểm $(x;y)$ với $x$ là số đo theo độ C, $y$ là số đo theo độ F của cùng một nhiệt độ đều thuộc một đường thẳng.<br>a) Viết phương trình đường thẳng đó.<br>b) 37°C bằng bao nhiêu độ F? 50°F bằng bao nhiêu độ C?",
      r"a) Đường thẳng qua $(0;32)$ và $(100;212)$, vectơ chỉ phương $(100;180)$, chọn $\vec u(5;9)$, $\vec n(9;-5)$: $9x-5(y-32)=0\Leftrightarrow9x-5y+160=0$, hay $y=1{,}8x+32$.<br>b) $x=37$: $y=98{,}6$ (°F). $y=50$: $x=\dfrac{50-32}{1{,}8}=10$ (°C).", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai19-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C("Một vectơ pháp tuyến của đường thẳng $3x-2y+7=0$ là", r"$\vec n(3;-2)$", r"$\vec n(2;3)$", r"$\vec n(3;2)$", r"$\vec n(-2;7)$", "Đường thẳng $ax+by+c=0$ có một vectơ pháp tuyến $\\vec n(a;b)$."),
   C("Một vectơ chỉ phương của đường thẳng $" + PT("2-3t", "5+t") + "$ là", r"$\vec u(-3;1)$", r"$\vec u(2;5)$", r"$\vec u(3;1)$", r"$\vec u(1;-3)$", "Lấy hệ số của $t$: $\\vec u(-3;1)$."),
   C("Một vectơ chỉ phương của đường thẳng $x+4y-1=0$ là", r"$\vec u(4;-1)$", r"$\vec u(1;4)$", r"$\vec u(4;1)$", r"$\vec u(-1;4)$", "$\\vec n(1;4)$ nên $\\vec u(4;-1)$, vì $1\\cdot4+4\\cdot(-1)=0$."),
   C("Điểm nào thuộc đường thẳng $2x-3y+1=0$?", "$(1;1)$", "$(1;-1)$", "$(0;1)$", "$(2;1)$", "$2-3+1=0$."),
   C(r"Đường thẳng đi qua $A(1;-3)$ và có vectơ pháp tuyến $\vec n(2;5)$ có phương trình là", "$2x+5y+13=0$", "$2x+5y-13=0$", "$x-3y+13=0$", "$5x-2y-11=0$", "$2(x-1)+5(y+3)=0\\Leftrightarrow2x+5y+13=0$."),
   C(r"Đường thẳng đi qua $M(-2;4)$ và có vectơ chỉ phương $\vec u(1;3)$ có phương trình tham số là", "$" + PT("-2+t", "4+3t") + "$", "$" + PT("1-2t", "3+4t") + "$", "$" + PT("2+t", "-4+3t") + "$", "$" + PT("-2+3t", "4+t") + "$", "Thay $x_0=-2$, $y_0=4$, $\\vec u(1;3)$ vào công thức."),
   C("Đường thẳng đi qua hai điểm $A(1;2)$ và $B(4;3)$ có một vectơ chỉ phương là", r"$\vec u(3;1)$", r"$\vec u(1;-3)$", r"$\vec u(5;5)$", r"$\vec u(1;3)$", r"$\overrightarrow{AB}(3;1)$."),
   C("Đường thẳng đi qua hai điểm $A(2;0)$ và $B(0;-3)$ có phương trình là", r"$\dfrac x2-\dfrac y3=1$", r"$\dfrac x2+\dfrac y3=1$", r"$\dfrac x3-\dfrac y2=1$", r"$-\dfrac x2+\dfrac y3=1$", r"Phương trình đoạn chắn: $\dfrac x2+\dfrac y{-3}=1$."),
   C("Trục $Oy$ có một vectơ pháp tuyến là", r"$\vec i(1;0)$", r"$\vec j(0;1)$", r"$\vec n(1;1)$", r"$\vec0(0;0)$", "Trục $Oy$ vuông góc với trục $Ox$, mà $\\vec i$ là vectơ đơn vị của $Ox$."),
   C("Đường thẳng đi qua $A(3;-5)$ và vuông góc với trục $Ox$ có phương trình là", "$x=3$", "$y=-5$", "$x=-5$", "$y=3$", "Đường thẳng vuông góc với $Ox$ gồm các điểm có cùng hoành độ 3."),
   C("Đường thẳng đi qua $O$ và song song với đường thẳng $2x-y+3=0$ có phương trình là", "$2x-y=0$", "$x+2y=0$", "$2x+y=0$", "$2x-y-3=0$", "Cùng vectơ pháp tuyến $(2;-1)$ và đi qua $O$ nên $c=0$."),
   C("Đường thẳng đi qua $M(1;1)$ và vuông góc với đường thẳng $3x+4y-5=0$ có phương trình là", "$4x-3y-1=0$", "$3x+4y-7=0$", "$4x+3y-7=0$", "$4x-3y+1=0$", "Vectơ pháp tuyến mới là $(4;-3)$: $4(x-1)-3(y-1)=0\\Leftrightarrow4x-3y-1=0$."),
   C("Đường thẳng $y=2x-5$ có phương trình tổng quát là", "$2x-y-5=0$", "$2x+y-5=0$", "$x-2y-5=0$", "$2x-y+5=0$", "Chuyển vế: $2x-y-5=0$."),
   C("Đường thẳng trong hình có phương trình là" + DT, "$2x+3y-6=0$", "$3x+2y-6=0$", "$2x-3y-6=0$", "$2x+3y+6=0$", r"Cắt hai trục tại $(3;0)$ và $(0;2)$: $\dfrac x3+\dfrac y2=1\Leftrightarrow2x+3y-6=0$."),
  ], tf=[
   D("Cho đường thẳng $d\\colon" + PT("1+2t", "-3+4t") + "$.", ("$d$ đi qua điểm $A(1;-3)$.", True, "Ứng với $t=0$."), (r"$\vec u(1;2)$ là một vectơ chỉ phương của $d$.", True, r"$(2;4)=2(1;2)$."), ("Điểm $B(3;5)$ thuộc $d$.", False, "$x=3$ ứng với $t=1$, khi đó $y=1$."), ("Phương trình tổng quát của $d$ là $2x-y-5=0$.", True, r"$\vec n(2;-1)$: $2(x-1)-(y+3)=0\Leftrightarrow2x-y-5=0$.")),
   D("Cho hai điểm $A(-1;2)$, $B(3;4)$.", (r"$\overrightarrow{AB}(4;2)$.", True, "$(3+1;4-2)$."), ("Đường thẳng $AB$ có phương trình $x-2y+5=0$.", True, "$\\vec n(1;-2)$: $(x+1)-2(y-2)=0\\Leftrightarrow x-2y+5=0$."), ("Đường trung trực của $AB$ đi qua điểm $I(1;3)$.", True, "$I$ là trung điểm của $AB$."), ("Đường trung trực của $AB$ có phương trình $x-2y+5=0$.", False, "Đường trung trực nhận $\\overrightarrow{AB}$ làm vectơ pháp tuyến: $2x+y-5=0$.")),
  ], sa=[
   S("Điểm $M(m;2)$ thuộc đường thẳng $x-3y+1=0$. Tìm $m$.", 5, "$m-6+1=0\\Leftrightarrow m=5$."),
   S("Đường thẳng $4x-3y+24=0$ cắt trục tung tại điểm có tung độ bằng bao nhiêu?", 8, "$x=0$: $-3y+24=0\\Leftrightarrow y=8$."),
   S("Đường thẳng đi qua $A(2;3)$ và có vectơ pháp tuyến $\\vec n(4;-1)$ có phương trình $4x-y+c=0$. Tìm $c$.", -5, "$8-3+c=0\\Leftrightarrow c=-5$."),
  ]),
 bo("toan10-bai19-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C("Cho tam giác $ABC$ có $A(2;-1)$, $B(4;5)$, $C(-3;2)$. Đường cao kẻ từ $A$ có phương trình là", "$7x+3y-11=0$", "$3x-7y-13=0$", "$7x+3y+11=0$", "$3x+7y+1=0$", r"$\overrightarrow{BC}(-7;-3)$, chọn $\vec n(7;3)$: $7(x-2)+3(y+1)=0\Leftrightarrow7x+3y-11=0$."),
   C("Cho $A(1;1)$, $B(5;3)$. Đường trung trực của đoạn $AB$ có phương trình là", "$2x+y-8=0$", "$x-2y+1=0$", "$2x+y+8=0$", "$2x-y-4=0$", r"Trung điểm $(3;2)$, $\vec n(2;1)$: $2(x-3)+(y-2)=0$."),
   C("Đường trung tuyến kẻ từ $C$ của tam giác $ABC$ với $A(1;3)$, $B(3;-1)$, $C(0;-2)$ có phương trình là", "$3x-2y-4=0$", "$2x+3y-7=0$", "$3x+2y+4=0$", "$2x-3y-6=0$", r"Trung điểm $AB$: $M(2;1)$; $\overrightarrow{CM}(2;3)$, $\vec n(3;-2)$: $3x-2(y+2)=0\Leftrightarrow3x-2y-4=0$."),
   C("Đường thẳng đi qua $M(2;3)$ và cắt hai tia $Ox$, $Oy$ tại hai điểm cách đều gốc $O$ (khác $O$) có phương trình là", "$x+y-5=0$", "$x-y+1=0$", "$x+y+5=0$", "$2x+3y-13=0$", r"$\dfrac xa+\dfrac ya=1$ với $a\gt0$: $x+y=a$, qua $M$ nên $a=5$."),
   C("Giao điểm của đường thẳng $" + PT("1+t", "2-t") + "$ với trục hoành là", "$(3;0)$", "$(0;3)$", "$(1;0)$", "$(-1;0)$", "$y=0\\Leftrightarrow t=2$, $x=3$."),
   C("Tìm $m$ để ba điểm $A(1;2)$, $B(3;6)$, $C(m;10)$ thẳng hàng.", "$m=5$", "$m=4$", "$m=6$", "$m=7$", "Đường thẳng $AB$: $2x-y=0$. $2m=10\\Leftrightarrow m=5$."),
   C("Đường thẳng $mx+(m-1)y-3=0$ đi qua điểm $A(1;2)$ khi", r"$m=\dfrac53$", "$m=5$", r"$m=\dfrac13$", "$m=1$", r"$m+2m-2-3=0\Leftrightarrow m=\dfrac53$."),
   C("Diện tích tam giác tạo bởi đường thẳng $3x+4y-12=0$ với hai trục tọa độ bằng", "$6$", "$12$", "$7$", "$5$", r"Cắt trục tại $(4;0)$ và $(0;3)$: $S=\dfrac12\cdot4\cdot3=6$."),
   C("Hệ số góc của đường thẳng $5x-2y+1=0$ là", r"$\dfrac52$", r"$-\dfrac52$", r"$\dfrac25$", "$5$", r"$y=\dfrac52x+\dfrac12$."),
   C("Một chất điểm chuyển động thẳng đều, lúc $t$ giây ở vị trí $M(3-2t;1+t)$. Vectơ vận tốc và vị trí ban đầu là", r"$\vec v(-2;1)$ và $(3;1)$", r"$\vec v(3;1)$ và $(-2;1)$", r"$\vec v(2;1)$ và $(3;1)$", r"$\vec v(1;1)$ và $(3;-2)$", "Hệ số của $t$ cho vectơ vận tốc, $t=0$ cho vị trí ban đầu."),
  ], tf=[
   D("Cho tam giác $ABC$ có $A(0;4)$, $B(-2;0)$, $C(6;0)$.", ("Cạnh $BC$ nằm trên trục hoành.", True, "$B$, $C$ có tung độ 0."), ("Đường cao kẻ từ $A$ có phương trình $x=0$.", True, "Vuông góc với $Ox$ và đi qua $(0;4)$."), ("Đường trung tuyến kẻ từ $A$ có phương trình $2x+y-4=0$.", True, r"Trung điểm $BC$ là $(2;0)$; $\dfrac x2+\dfrac y4=1\Leftrightarrow2x+y-4=0$."), ("Đường thẳng $AB$ có phương trình $2x+y-4=0$.", False, r"$\dfrac x{-2}+\dfrac y4=1\Leftrightarrow2x-y+4=0$.")),
   D("Một bể nước chứa 200 lít, bị rò nên mỗi giờ mất 5 lít. Gọi $y$ (lít) là lượng nước còn lại sau $x$ giờ.", ("$y=200-5x$.", True, "Mỗi giờ mất 5 lít."), ("Các điểm $(x;y)$ thuộc đường thẳng $5x+y-200=0$.", True, "Chuyển vế phương trình trên."), (r"Đường thẳng đó có một vectơ pháp tuyến $\vec n(1;-5)$.", False, r"$\vec n(5;1)$; còn $(1;-5)$ là vectơ chỉ phương."), ("Sau 40 giờ thì bể cạn.", True, "$200-5\\cdot40=0$.")),
  ], sa=[
   S("Đường thẳng qua $A(1;2)$, $B(3;8)$ có phương trình $y=ax+b$. Tính $a+b$.", 2, "$a=\\dfrac{8-2}{3-1}=3$, $b=-1$. Tổng bằng 2."),
   S("Cho $d\\colon" + PT("2+t", "3-2t") + "$. Tìm tung độ của điểm thuộc $d$ có hoành độ 6.", -5, "$2+t=6\\Leftrightarrow t=4$, $y=3-8=-5$."),
   S("Cho $A(2;1)$, $B(-1;5)$. Đường thẳng qua $A$ và vuông góc với $AB$ có phương trình $3x+by+c=0$. Tính $b+c$.", -6, "$\\overrightarrow{AB}(-3;4)$, $\\vec n(3;-4)$: $3(x-2)-4(y-1)=0\\Leftrightarrow3x-4y-2=0$. $b+c=-6$."),
   S("Một hãng điện thoại tính cước theo quan hệ bậc nhất: gọi 100 phút hết 80 nghìn đồng, gọi 200 phút hết 130 nghìn đồng. Gọi 320 phút hết bao nhiêu nghìn đồng?", 190, "Đường thẳng qua $(100;80)$ và $(200;130)$: $y=0{,}5x+30$. $x=320$: $y=190$.", "nghìn đồng"),
  ], es=[
   E("Cho tam giác $ABC$ có $A(1;2)$, $B(3;0)$, $C(-1;-2)$.<br>a) Viết phương trình tổng quát của cạnh $AB$ và $AC$.<br>b) Viết phương trình đường trung bình song song với $BC$.", r"a) $\overrightarrow{AB}(2;-2)$, $\vec n(1;1)$: $x+y-3=0$. $\overrightarrow{AC}(-2;-4)$, $\vec n(2;-1)$: $2(x-1)-(y-2)=0\Leftrightarrow2x-y=0$.<br>b) Trung điểm $AB$: $M(2;1)$; $\overrightarrow{BC}(-4;-2)$, $\vec n(1;-2)$: $(x-2)-2(y-1)=0\Leftrightarrow x-2y=0$."),
   E("Viết phương trình đường thẳng đi qua $M(1;4)$ và cắt hai tia $Ox$, $Oy$ tại $A$, $B$ sao cho $M$ là trung điểm của $AB$.", r"$A(a;0)$, $B(0;b)$. $M$ là trung điểm nên $a=2$, $b=8$. Phương trình $\dfrac x2+\dfrac y8=1\Leftrightarrow4x+y-8=0$."),
  ]),
 bo("toan10-bai19-vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
   C("Cho hình bình hành $ABCD$ có $A(-2;1)$ và $CD\\colon3x-4y-5=0$. Phương trình $AB$ là", "$3x-4y+10=0$", "$3x-4y-10=0$", "$4x+3y+5=0$", "$3x+4y+2=0$", "$AB\\parallel CD$: $3x-4y+c=0$, qua $A$: $-6-4+c=0\\Leftrightarrow c=10$."),
   C("Đường thẳng $(m+1)x+my-2m-1=0$ luôn đi qua điểm cố định nào với mọi $m$?", "$(1;1)$", "$(1;2)$", "$(2;1)$", "$(-1;1)$", "$m(x+y-2)+(x-1)=0$ với mọi $m$ khi $x=1$ và $x+y=2$, tức là $(1;1)$."),
   C("Cho tam giác $ABC$ có $A(4;3)$ và trọng tâm $G(2;1)$. Trung điểm $N$ của $BC$ có tọa độ là", "$(1;0)$", "$(0;-1)$", "$(3;2)$", "$(-1;0)$", r"$\overrightarrow{AN}=\dfrac32\overrightarrow{AG}=\dfrac32(-2;-2)=(-3;-3)$ nên $N(1;0)$."),
   C("Hình chiếu vuông góc của $M(1;5)$ trên đường thẳng $x-2y+4=0$ là", "$(2;3)$", "$(0;2)$", "$(4;4)$", "$(3;1)$", "Đường thẳng qua $M$ vuông góc: $2x+y-7=0$. Giải hệ được $(2;3)$."),
   C("Đường thẳng đi qua $M(2;1)$, cắt hai tia $Ox$, $Oy$ tại $A$, $B$ sao cho diện tích tam giác $OAB$ bằng 4 có phương trình là", "$x+2y-4=0$", "$2x+y-5=0$", "$x+y-3=0$", "$x-2y=0$", r"$\dfrac2a+\dfrac1b=1$ và $ab=8$ ($a,b\gt0$) cho $a=4$, $b=2$: $\dfrac x4+\dfrac y2=1$."),
   C("Điểm $M$ thuộc đường thẳng $x-y+1=0$ và cách đều hai điểm $A(1;0)$, $B(5;2)$. Tọa độ $M$ là", "$(2;3)$", "$(0;1)$", "$(3;4)$", "$(-1;0)$", "Đường trung trực của $AB$: $2x+y-7=0$. Giải hệ với $y=x+1$ được $x=2$, $y=3$."),
  ], tf=[
   D("Trên bản đồ tọa độ (đơn vị km), một tàu cá ở $A(1;2)$ lúc 6 giờ, chuyển động thẳng đều; lúc 8 giờ tàu ở $B(7;10)$.", (r"Mỗi giờ tàu đi được vectơ $\vec v(3;4)$.", True, r"$\dfrac12\overrightarrow{AB}=\dfrac12(6;8)=(3;4)$."), ("Tốc độ của tàu là 7 km/h.", False, r"$|\vec v|=\sqrt{9+16}=5$ (km/h)."), ("Sau $t$ giờ kể từ 6 giờ, tàu ở vị trí $(1+3t;2+4t)$.", True, "Phương trình tham số với vectơ vận tốc $(3;4)$."), ("Tàu đi qua điểm $C(10;14)$ lúc 9 giờ.", True, "$t=3$: $(10;14)$.")),
  ], sa=[
   S("Cho tam giác $ABC$ có $A(1;1)$, đường cao kẻ từ $B$ là $x-2y+3=0$, đường cao kẻ từ $C$ là $x+y-7=0$. Tính tổng hoành độ và tung độ của $B$.", 6, "$AB$ vuông góc với đường cao từ $C$ nên $AB\\colon x-y=0$. Giải hệ $x-y=0$, $x-2y+3=0$ được $B(3;3)$. Tổng bằng 6."),
   S("Đường thẳng $d$ qua $M(4;1)$ cắt hai tia $Ox$, $Oy$ tại $A(a;0)$, $B(0;b)$. Tìm giá trị nhỏ nhất của diện tích tam giác $OAB$.", 8, r"$\dfrac4a+\dfrac1b=1\ge2\sqrt{\dfrac4{ab}}\Rightarrow ab\ge16$. Diện tích nhỏ nhất bằng 8 khi $a=8$, $b=2$."),
   S("Một người đi bộ từ $A(0;0)$ theo hướng vectơ $(4;3)$ với tốc độ 5 km/h. Hỏi sau bao nhiêu giờ người đó đến đường thẳng $x+y=14$? (đơn vị tọa độ: km)", 2, "Vectơ vận tốc $(4;3)$ có độ dài 5, vị trí $(4t;3t)$. $7t=14\\Leftrightarrow t=2$.", "giờ"),
   S("Điểm đối xứng của $M(3;1)$ qua đường thẳng $x+y-2=0$ là $M'(a;b)$. Tính $a^2+b^2$.", 2, "Hình chiếu của $M$: đường vuông góc $x-y-2=0$, giao điểm $H(2;0)$. $M'=(1;-1)$, $a^2+b^2=2$."),
  ], es=[
   E("Cho tam giác $ABC$ có $A(1;3)$, đường cao kẻ từ $B$ là $2x-y-2=0$ và đường trung tuyến kẻ từ $C$ là $x+y-2=0$. Viết phương trình cạnh $AC$ và tìm tọa độ $B$, $C$.", r"$AC$ đi qua $A$ và vuông góc với đường cao từ $B$: $(x-1)+2(y-3)=0\Leftrightarrow x+2y-7=0$.<br>$C$ là giao của $AC$ và trung tuyến: $x+2y=7$, $x+y=2$ nên $C(-3;5)$.<br>Gọi $B(b;2b-2)$. Trung điểm của $AB$ là $\left(\dfrac{b+1}2;\dfrac{2b+1}2\right)$ thuộc $x+y-2=0$: $3b+2=4\Leftrightarrow b=\dfrac23$. Vậy $B\left(\dfrac23;-\dfrac23\right)$."),
   E("Chi phí sản xuất (triệu đồng) của một xưởng phụ thuộc bậc nhất vào số sản phẩm: làm 20 sản phẩm hết 50 triệu đồng, làm 50 sản phẩm hết 95 triệu đồng. Mỗi sản phẩm bán 2 triệu đồng.<br>a) Viết phương trình đường thẳng biểu diễn chi phí $y$ theo số sản phẩm $x$.<br>b) Phải bán bao nhiêu sản phẩm để hòa vốn?", r"a) Đường thẳng qua $(20;50)$, $(50;95)$: $\vec u(30;45)$, $\vec n(3;-2)$: $3(x-20)-2(y-50)=0\Leftrightarrow3x-2y+40=0$, hay $y=1{,}5x+20$.<br>b) Doanh thu $2x$. Hòa vốn khi $2x=1{,}5x+20\Leftrightarrow x=40$ (sản phẩm)."),
   E("Cho $A(1;2)$, $B(5;4)$ nằm cùng phía đối với trục $Ox$. Tìm điểm $M$ trên trục $Ox$ để $MA+MB$ nhỏ nhất.", r"Lấy $A'(1;-2)$ đối xứng với $A$ qua $Ox$. $MA+MB=MA'+MB\ge A'B$, dấu bằng khi $M$ là giao của $A'B$ với $Ox$.<br>$\overrightarrow{A'B}(4;6)$, $\vec n(3;-2)$: $3(x-1)-2(y+2)=0\Leftrightarrow3x-2y-7=0$. Cho $y=0$: $x=\dfrac73$. Vậy $M\left(\dfrac73;0\right)$ và $MA+MB$ nhỏ nhất bằng $A'B=2\sqrt{13}$."),
  ]),
]
