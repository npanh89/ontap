# Toan 10 (KNTT, tap 1) - Bai 10. Vecto trong mat phang toa do: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai10"
v = lambda s: r"\overrightarrow{%s}" % s
H1 = ve((-3, 5), (-2, 4), s=40, luoi=True, vec=[((0, 0), (1, 0), DO), ((0, 0), (0, 1), DO), ((0, 0), (4, 3)), ((-2, 3), (1, 1))], diem=[(4, 3, "M", "t"), (-2, 3, "A", "t"), (1, 1, "B", "r")], chu=[(.5, 0, "i", "t"), (0, .6, "j", "l")])
PHIEU = [
 chon("td", "Hoạt động 1. Tọa độ của vectơ", r"Trong mặt phẳng $Oxy$, $\vec i$, $\vec j$ là hai vectơ đơn vị trên $Ox$, $Oy$." + H1,
      r"<p>a) $\overrightarrow{OM}=$ [[4i + 3j|3i + 4j|4i − 3j]], ta viết $\overrightarrow{OM}=(4;3)$ và $M$ có tọa độ [[(4; 3)|(3; 4)|(4; −3)]].</p><p>b) Từ $A(-2;3)$ đến $B(1;1)$: sang phải 3, xuống 2 nên $\overrightarrow{AB}=$ [[(3; −2)|(−3; 2)|(−1; 4)]].</p><p>c) $\vec u=-2\vec i+5\vec j$ có tọa độ [[(−2; 5)|(5; −2)|(2; 5)]].</p>",
      r"Ghi nhớ: $\vec u=(x;y)\Leftrightarrow\vec u=x\vec i+y\vec j$. Với $A(x_A;y_A)$, $B(x_B;y_B)$: $\overrightarrow{AB}=(x_B-x_A;y_B-y_A)$. Trong ô chọn, i và j là viết tắt của $\vec i$, $\vec j$.", "I. Hình thành kiến thức"),
 chon("pt", "Hoạt động 2. Biểu thức tọa độ của các phép toán", r"Cho $\vec u=(2;-3)$ và $\vec v=(-1;4)$.",
      hang((r"a) $\vec u+\vec v$", "[[(1; 1)|(3; −7)|(1; −7)]]"), (r"b) $\vec u-\vec v$", "[[(3; −7)|(1; 1)|(−3; 7)]]"), (r"c) $2\vec u$", "[[(4; −6)|(4; −3)|(2; −6)]]"), (r"d) $|\vec v|$", "[[√17|17|√15]]")), r"Ghi nhớ: $\vec u=(x;y)$ cùng phương với $\vec v=(x';y')\ne\vec0$ khi và chỉ khi có số $k$ để $x=kx'$, $y=ky'$. Độ dài $|\vec u|=\sqrt{x^2+y^2}$; $AB=\sqrt{(x_B-x_A)^2+(y_B-y_A)^2}$."),
 chon("tg", "Hoạt động 3. Trung điểm và trọng tâm", "Cho $A(1;5)$, $B(3;-1)$, $C(5;2)$.", hang(("a) Trung điểm của $AB$", "[[(2; 2)|(4; 4)|(1; −3)]]"), ("b) Trọng tâm tam giác $ABC$", "[[(3; 2)|(9; 6)|(4,5; 3)]]")), "Trung điểm: trung bình cộng tọa độ hai đầu mút. Trọng tâm: trung bình cộng tọa độ ba đỉnh."),
 viet("l1", "Bài 1. Ba điểm thẳng hàng, hình bình hành", "Cho $A(1;2)$, $B(3;5)$, $C(7;3)$.<br>a) Chứng minh $A$, $B$, $C$ là ba đỉnh của một tam giác.<br>b) Tìm $D$ để $ABCD$ là hình bình hành.<br>c) Tính chu vi tam giác $ABC$.", r"a) $\overrightarrow{AB}=(2;3)$, $\overrightarrow{AC}=(6;1)$: $\dfrac62\ne\dfrac13$ nên không cùng phương.<br>b) $\overrightarrow{DC}=\overrightarrow{AB}$: $7-x=2$, $3-y=3$, được $D(5;0)$.<br>c) $AB=\sqrt{13}$, $BC=\sqrt{16+4}=2\sqrt5$, $AC=\sqrt{37}$. Chu vi $\sqrt{13}+2\sqrt5+\sqrt{37}$.", "II. Luyện tập"),
 viet("l2", "Bài 2. Biểu diễn vectơ", r"Cho $\vec a=(1;2)$, $\vec b=(3;-1)$, $\vec c=(9;4)$. Tìm $x$, $y$ để $\vec c=x\vec a+y\vec b$.", r"$\begin{cases}x+3y=9\\2x-y=4\end{cases}\Leftrightarrow\begin{cases}x=3\\y=2\end{cases}$. Vậy $\vec c=3\vec a+2\vec b$."),
 viet("vd", "Bài 3. Theo dõi cơn bão", "Trên bản đồ với đơn vị trục là 100 km, tâm bão lúc 6 giờ ở $A(10;4)$, lúc 12 giờ ở $B(8;5)$. Giả sử bão di chuyển thẳng đều.<br>a) Tìm vị trí tâm bão lúc 15 giờ.<br>b) Tính vận tốc di chuyển của bão (km/h).", r"a) 6 giờ bão đi $\overrightarrow{AB}=(-2;1)$; từ 6 giờ đến 15 giờ (9 giờ) đi $\dfrac96\overrightarrow{AB}=(-3;1{,}5)$. Vị trí: $(7;5{,}5)$.<br>b) $AB=\sqrt5$ đơn vị, tức $100\sqrt5\approx223{,}6$ km trong 6 giờ. Vận tốc $\approx37{,}3$ km/h.", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai10-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C(r"Vectơ $\vec u=3\vec i-4\vec j$ có tọa độ", "$(3;-4)$", "$(-4;3)$", "$(3;4)$", "$(-3;4)$", "Hệ số của $\\vec i$ là hoành độ, của $\\vec j$ là tung độ."),
   C("Cho $A(1;3)$, $B(4;-1)$. Tọa độ của $\\overrightarrow{AB}$ là", "$(3;-4)$", "$(-3;4)$", "$(5;2)$", "$(3;4)$", "$(4-1;-1-3)$."),
   C(r"Cho $\vec a=(2;1)$, $\vec b=(-3;5)$. Tọa độ $\vec a+\vec b$ là", "$(-1;6)$", "$(5;-4)$", "$(-6;5)$", "$(1;6)$", "Cộng từng tọa độ."),
   C(r"Cho $\vec a=(4;-2)$. Tọa độ của $-\dfrac12\vec a$ là", "$(-2;1)$", "$(2;-1)$", "$(-2;-1)$", "$(-8;4)$", "Nhân từng tọa độ với $-\\dfrac12$."),
   C(r"Độ dài của $\vec u=(5;-12)$ là", "$13$", "$-7$", "$17$", "$169$", "$\\sqrt{25+144}$."),
   C("Khoảng cách giữa $A(2;1)$ và $B(5;5)$ là", "$5$", "$7$", "$25$", "$\\sqrt7$", "$\\sqrt{9+16}$."),
   C("Trung điểm của đoạn nối $A(-2;4)$ và $B(6;2)$ là", "$(2;3)$", "$(4;6)$", "$(4;-1)$", "$(-4;1)$", "Trung bình cộng."),
   C("Trọng tâm tam giác có ba đỉnh $(1;1)$, $(4;2)$, $(4;6)$ là", "$(3;3)$", "$(9;9)$", "$(4{,}5;4{,}5)$", "$(3;4)$", "$\\left(\\dfrac93;\\dfrac93\\right)$."),
   C(r"Vectơ nào cùng phương với $\vec u=(2;-3)$?", "$(-4;6)$", "$(3;-2)$", "$(4;6)$", "$(2;3)$", "$(-4;6)=-2(2;-3)$."),
   C("Trong hình, tọa độ của $\\overrightarrow{AB}$ là" + H1, "$(3;-2)$", "$(-3;2)$", "$(-2;3)$", "$(3;2)$", "$A(-2;3)$, $B(1;1)$."),
   C(r"Cho $\vec u=(m;2)$, $\vec v=(-3;n)$. $\vec u=\vec v$ khi", "$m=-3$, $n=2$", "$m=2$, $n=-3$", "$m=3$, $n=-2$", "$m=-3$, $n=-2$", "Hai vectơ bằng nhau khi tọa độ tương ứng bằng nhau."),
   C("Điểm đối xứng với $M(3;-2)$ qua trục $Ox$ là", "$(3;2)$", "$(-3;-2)$", "$(-3;2)$", "$(-2;3)$", "Giữ hoành độ, đổi dấu tung độ."),
   C(r"Cho $\vec a=(1;-2)$, $\vec b=(3;0)$. Tọa độ $2\vec a-\vec b$ là", "$(-1;-4)$", "$(5;-4)$", "$(-1;4)$", "$(-2;-2)$", "$(2-3;-4-0)$."),
   C("Cho $A(2;-1)$ và $\\overrightarrow{AB}=(3;4)$. Tọa độ $B$ là", "$(5;3)$", "$(1;5)$", "$(-1;-5)$", "$(5;5)$", "$(2+3;-1+4)$."),
  ], tf=[
   D("Cho $A(1;1)$, $B(4;5)$, $C(7;9)$.", ("$\\overrightarrow{AB}=(3;4)$.", True, "$(4-1;5-1)$."), ("$AB=5$.", True, "$\\sqrt{9+16}$."), ("$A$, $B$, $C$ không thẳng hàng.", False, "$\\overrightarrow{AC}=(6;8)=2\\overrightarrow{AB}$."), ("$B$ là trung điểm của $AC$.", True, "$\\left(\\dfrac{1+7}2;\\dfrac{1+9}2\\right)=(4;5)$.")),
   D(r"Cho $\vec a=(2;-1)$, $\vec b=(1;3)$.", (r"$\vec a-\vec b=(1;-4)$.", True, "$(2-1;-1-3)$."), (r"$|\vec a+\vec b|=\sqrt{13}$.", True, "$(3;2)$."), (r"$\vec a$ và $\vec b$ cùng phương.", False, r"$\dfrac21\ne\dfrac{-1}3$."), (r"$3\vec a+\vec b=(7;0)$.", True, "$(6+1;-3+3)$.")),
  ], sa=[
   S("Cho $A(-1;2)$, $B(5;10)$. Tính $AB$.", 10, "$\\sqrt{36+64}$."),
   S(r"Tìm $m$ để $\vec u=(m;6)$ cùng phương với $\vec v=(2;-3)$.", -4, r"$\vec u=-2\vec v$."),
   S("Tam giác $ABC$ có $A(2;0)$, $B(1;5)$ và trọng tâm $G(3;3)$. Tính hoành độ của $C$.", 6, "$x_C=9-2-1$."),
  ]),
 bo("toan10-bai10-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C("Cho $A(1;2)$, $B(-2;3)$, $C(4;-1)$. Tọa độ $D$ để $ABCD$ là hình bình hành là", "$(7;-2)$", "$(1;0)$", "$(-5;6)$", "$(-1;4)$", "$D=A+C-B=(1+4+2;2-1-3)$."),
   C("Cho $A(1;1)$, $B(3;2)$, $C(m;4)$ thẳng hàng. Giá trị $m$ là", "$7$", "$5$", "$4$", "$6$", r"$\overrightarrow{AB}=(2;1)$, $\overrightarrow{AC}=(m-1;3)$: $m-1=6$."),
   C("Điểm $M$ trên trục $Ox$ cách đều $A(1;3)$ và $B(5;1)$ có hoành độ", "$2$", "$3$", "$4$", "$1$", "$(x-1)^2+9=(x-5)^2+1\\Leftrightarrow8x=16$."),
   C("Tam giác có đỉnh $A(1;1)$, $B(5;1)$, $C(1;4)$ là", "tam giác vuông tại $A$", "tam giác cân tại $A$", "tam giác đều", "tam giác vuông tại $B$", "$AB=4$, $AC=3$, $BC=5$."),
   C(r"Cho $\vec a=(1;1)$, $\vec b=(1;-1)$, $\vec c=(5;1)$. Khẳng định nào đúng?", r"$\vec c=3\vec a+2\vec b$", r"$\vec c=2\vec a+3\vec b$", r"$\vec c=3\vec a-2\vec b$", r"$\vec c=5\vec a+\vec b$", "$x+y=5$, $x-y=1$."),
   C("Điểm $B$ đối xứng với $A(2;-3)$ qua $I(4;1)$ là", "$(6;5)$", "$(3;-1)$", "$(0;-7)$", "$(6;-1)$", "$(2\\cdot4-2;2\\cdot1+3)$."),
   C("Cho $A(0;4)$, $B(3;0)$. Điểm $M$ thỏa mãn $\\overrightarrow{AM}=3\\overrightarrow{AB}$ có tọa độ", "$(9;-8)$", "$(9;-12)$", "$(6;-4)$", "$(-9;16)$", "$(0+9;4-12)$."),
   C("Các điểm $M(2;3)$, $N(0;-4)$, $P(-1;6)$ là trung điểm của $BC$, $CA$, $AB$. Tọa độ $A$ là", "$(-3;-1)$", "$(1;5)$", "$(-3;1)$", "$(3;13)$", "$ANMP$ là hình bình hành nên $A=N+P-M=(0-1-2;-4+6-3)$."),
   C(r"Cho $\vec u=(m;m+1)$ có độ dài bằng 5. Các giá trị $m$ là", "$3$ và $-4$", "$-3$ và $4$", "$3$", "$4$", "$2m^2+2m+1=25\\Leftrightarrow m^2+m-12=0$."),
   C("Cho $A(2;1)$, $B(8;4)$. Điểm $M$ thuộc đoạn $AB$ với $AM=2MB$ là", "$(6;3)$", "$(4;2)$", "$(5;2{,}5)$", "$(14;7)$", r"$\overrightarrow{AM}=\dfrac23(6;3)=(4;2)$."),
  ], tf=[
   D("Cho tam giác $ABC$ có $A(-1;1)$, $B(1;3)$, $C(2;0)$.", ("$AB=2\\sqrt2$.", True, "$\\sqrt{4+4}$."), ("Tam giác $ABC$ cân tại $C$.", True, "$CA=\\sqrt{9+1}=\\sqrt{10}$, $CB=\\sqrt{1+9}=\\sqrt{10}$."), ("Trung điểm của $AB$ là $(0;2)$.", True, "Trung bình cộng."), ("Diện tích tam giác $ABC$ là 8.", False, "Đường cao $CI=\\sqrt{4+4}=2\\sqrt2$; diện tích $\\dfrac12\\cdot2\\sqrt2\\cdot2\\sqrt2=4$.")),
   D("Một tàu xuất phát từ $A(1;2)$, chuyển động thẳng đều với vận tốc biểu thị bởi $\\vec v=(3;4)$ (đơn vị km, giờ).", ("Sau 1 giờ, tàu ở $(4;6)$.", True, "$(1+3;2+4)$."), ("Tốc độ của tàu là 7 km/h.", False, "$|\\vec v|=5$."), ("Sau 2,5 giờ, tàu ở $(8{,}5;12)$.", True, "$(1+7{,}5;2+10)$."), ("Tàu đi qua điểm $(10;14)$.", True, "$t=3$: $(10;14)$.")),
  ], sa=[
   S("Cho $A(1;-2)$, $B(3;4)$. Tìm tung độ của điểm $M$ trên trục $Oy$ cách đều $A$ và $B$ (làm tròn đến hàng phần mười).", 1.7, "$1+(y+2)^2=9+(y-4)^2\\Leftrightarrow12y=20\\Leftrightarrow y=\\dfrac53\\approx1{,}7$."),
   S("Cho $A(2;3)$, $B(-1;4)$, $C(1;1)$. Điểm $D(x;y)$ để $ABCD$ là hình bình hành. Tính $x+y$.", 4, "$D=A+C-B=(4;0)$."),
   S("Tam giác có ba đỉnh $(0;0)$, $(6;0)$, $(2;5)$ có diện tích bao nhiêu?", 15, "Đáy 6, chiều cao 5."),
   S(r"Cho $\vec a=(3;-2)$, $\vec b=(-1;4)$, $\vec c=(7;2)$ và $\vec c=x\vec a+y\vec b$. Tính $x+y$.", 5, r"$3x-y=7$, $-2x+4y=2$: $x=3$, $y=2$."),
  ], es=[
   E("Cho $A(-4;1)$, $B(2;4)$, $C(2;-2)$.<br>a) Chứng minh tam giác $ABC$ cân tại $A$ và tính chu vi, diện tích.<br>b) Tìm tọa độ trực tâm $H$.", "a) $AB=\\sqrt{36+9}=3\\sqrt5$, $AC=\\sqrt{36+9}=3\\sqrt5$, $BC=6$. Chu vi $6+6\\sqrt5$. Trung điểm $BC$: $(2;1)$, $AI=6$, diện tích $\\dfrac12\\cdot6\\cdot6=18$.<br>b) $BC$ thẳng đứng nên $H$ thuộc đường $y=1$: $H(x;1)$. $BH\\perp AC$: tam giác tạo bởi $B$, $H$ và $K=H+\\overrightarrow{AC}$ vuông tại $H$, tức là $BK^2=BH^2+AC^2$.<br>$K(x+6;-2)$: $(x+4)^2+36=(x-2)^2+9+45\\Leftrightarrow12x=6\\Leftrightarrow x=\\dfrac12$. Vậy $H\\left(\\dfrac12;1\\right)$."),
   E("Cho $A(1;3)$, $B(4;0)$. Tìm điểm $M$ sao cho $3\\overrightarrow{AM}+\\overrightarrow{AB}=\\vec0$ và tính $AM$.", r"$\overrightarrow{AM}=-\dfrac13(3;-3)=(-1;1)$ nên $M(0;4)$, $AM=\sqrt2$."),
  ]),
 bo("toan10-bai10-vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
   C("Cho $A(1;1)$, $B(4;3)$. Điểm $M$ trên trục $Ox$ để $MA+MB$ nhỏ nhất có hoành độ", r"$\dfrac74$", "$2$", r"$\dfrac52$", r"$\dfrac32$", r"$A'(1;-1)$ đối xứng $A$ qua $Ox$. $M$, $A'$, $B$ thẳng hàng: $\dfrac{x-1}1=\dfrac34$."),
   C("Cho $A(-1;2)$, $B(3;4)$. Điểm $M$ trên $Ox$ để $|\\overrightarrow{MA}+\\overrightarrow{MB}|$ nhỏ nhất là", "$(1;0)$", "$(2;0)$", "$(0;0)$", "$(-1;0)$", "$2MI$ với $I(1;3)$, nhỏ nhất khi $M$ là hình chiếu của $I$."),
   C("Cho $A(1;2)$, $B(5;2)$. Số điểm $C$ trên trục $Oy$ để tam giác $ABC$ cân tại $A$ là", "$2$", "$1$", "$0$", "$3$", "$AC=4$: $1+(y-2)^2=16$, được hai giá trị $y$."),
   C("Cho hình vuông $ABCD$ có $A(1;1)$, $C(5;3)$. Độ dài cạnh hình vuông là", r"$\sqrt{10}$", r"$2\sqrt5$", "$5$", r"$\sqrt5$", r"$AC=\sqrt{20}$, cạnh $\dfrac{\sqrt{20}}{\sqrt2}$."),
   C("Cho $M(x;y)$ thỏa mãn $MA=MB$ với $A(0;2)$, $B(4;0)$. Hệ thức đúng là", "$2x-y-3=0$", "$2x+y-3=0$", "$x-2y-3=0$", "$2x-y+3=0$", "$x^2+(y-2)^2=(x-4)^2+y^2\\Leftrightarrow8x-4y-12=0$."),
   C("Cho tam giác $ABC$ với $A(2;6)$, $B(-3;-4)$, $C(5;0)$. Chân $D$ của đường phân giác trong góc $A$ có tọa độ", r"$\left(2;-\dfrac32\right)$", "$(1;-2)$", r"$\left(\dfrac73;-\dfrac43\right)$", r"$(0;-2)$", r"$AB=5\sqrt5$, $AC=3\sqrt5$: $\overrightarrow{BD}=\dfrac58\overrightarrow{BC}=\dfrac58(8;4)=\left(5;\dfrac52\right)$."),
  ], tf=[
   D("Một ra-đa đặt ở $O(0;0)$ (đơn vị km) phát hiện máy bay bay thẳng đều, lúc 8 giờ ở $A(300;400)$, lúc 8 giờ 30 phút ở $B(300;100)$.", ("Lúc 8 giờ, máy bay cách ra-đa 500 km.", True, "$\\sqrt{300^2+400^2}$."), ("Tốc độ của máy bay là 600 km/h.", True, "300 km trong nửa giờ."), ("Lúc 8 giờ 40 phút, máy bay cách ra-đa 300 km.", True, "Đi thêm 100 km: $(300;0)$."), ("Trong nửa giờ đầu, máy bay đi xa dần ra-đa.", False, "Từ $A$ đến $B$ khoảng cách giảm từ 500 km xuống $100\\sqrt{10}\\approx316$ km.")),
  ], sa=[
   S("Cho $A(0;1)$, $B(4;3)$. Tìm hoành độ điểm $M\\in Ox$ để $MA^2+MB^2$ nhỏ nhất.", 2, "$x^2+1+(x-4)^2+9=2x^2-8x+26$, nhỏ nhất tại $x=2$."),
   S("Cho $A(1;0)$, $B(0;5)$, $C(-3;-5)$ và $M$ thỏa mãn $2\\overrightarrow{MA}-3\\overrightarrow{MB}+2\\overrightarrow{MC}=\\vec0$. Tính tổng hoành độ và tung độ của $M$.", -29, "$M=2A-3B+2C=(2-0-6;0-15-10)=(-4;-25)$."),
   S("Hai tàu xuất phát cùng lúc (đơn vị km, giờ): tàu I ở $(0;0)$ với $\\vec{v_1}=(4;3)$, tàu II ở $(10;0)$ với $\\vec{v_2}=(-1;3)$. Sau bao nhiêu giờ hai tàu gặp nhau?", 2, "$4t=10-t$ và $3t=3t$: $t=2$.", "giờ"),
   S("Cho $A(-2;1)$, $B(4;5)$. Có bao nhiêu điểm $M$ có tọa độ nguyên trên đoạn $AB$ (kể cả $A$, $B$)?", 3, r"$\overrightarrow{AB}=(6;4)=2(3;2)$: các điểm $(-2;1)$, $(1;3)$, $(4;5)$."),
  ], es=[
   E("Cho tam giác $ABC$ với $A(-1;3)$, $B(3;1)$, $C(1;-3)$.<br>a) Chứng minh tam giác vuông cân.<br>b) Tìm tâm và bán kính đường tròn ngoại tiếp.<br>c) Tìm $D$ để $ABCD$ là hình vuông.", "a) $AB^2=16+4=20$, $BC^2=4+16=20$, $AC^2=4+36=40=AB^2+BC^2$: vuông cân tại $B$.<br>b) Tâm là trung điểm của $AC$: $(0;0)$; bán kính $\\dfrac{\\sqrt{40}}2=\\sqrt{10}$.<br>c) $D=A+C-B=(-3;-1)$."),
   E("Cho $A(1;4)$, $B(-2;-2)$, $C(4;2)$. Tìm điểm $M$ để $MA^2+2MB^2+3MC^2$ nhỏ nhất.", "Gọi $M(x;y)$. Biểu thức bằng $6x^2-2(1-4+12)x+6y^2-2(4-4+6)y+\\ldots=6x^2-18x+6y^2-12y+c$ ($c$ là hằng số) $=6\\left(x-\\dfrac32\\right)^2+6(y-1)^2+c'$.<br>Nhỏ nhất khi $M\\left(\\dfrac32;1\\right)$."),
   E("Một robot trên sàn nhà (đơn vị mét) xuất phát từ $P(1;2)$, lần lượt dịch chuyển theo các vectơ $(3;1)$, $(-1;4)$, $(2;-3)$. Tìm vị trí cuối và độ dài quãng đường ngắn nhất để quay về $P$.", "Tổng độ dịch chuyển: $(4;2)$. Vị trí cuối: $(5;4)$. Quãng đường ngắn nhất để về $P$: $\\sqrt{16+4}=2\\sqrt5\\approx4{,}47$ m."),
  ]),
]
