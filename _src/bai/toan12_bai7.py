# Toan 12 (KNTT, tap 1) - Bai 7. He truc toa do trong khong gian
from soan12 import *
from hinh import khoi
KEY = "toan12-bai7"
HOP = khoi({"O": (0, 0), "A": (-1.1, -1.1), "B": (1.9, -1.1), "C": (3, 0), "O'": (0, 2), "A'": (-1.1, .9), "B'": (1.9, .9), "C'": (3, 2), "x": (-1.9, -1.9), "y": (3.9, 0), "z": (0, 2.8)},
           "A-B B-C O'-A' A'-B' B'-C' C'-O' A-A' B-B' C-C' A-x C-y O'-z", "O-A O-C O-O'", {"O": "tr", "A": "l", "B": "br", "C": "b", "O'": "tr", "A'": "l", "B'": "br", "C'": "r", "x": "b", "y": "t", "z": "r"})
PHIEU = [
 chon("he", "Hoạt động 1. Hệ trục tọa độ Oxyz", r"Hệ trục $Oxyz$ gồm ba trục đôi một vuông góc, với ba vectơ đơn vị $\vec i$, $\vec j$, $\vec k$ lần lượt trên $Ox$, $Oy$, $Oz$.",
  r"""a) $|\vec i|=|\vec j|=|\vec k|=$ [[1|0|√3]] và $\vec i\cdot\vec j=$ [[0|1|−1]]
b) Nếu $\V{OM}=x\vec i+y\vec j+z\vec k$ thì điểm $M$ có tọa độ [[(x; y; z)|(z; y; x)|(x + y + z)]]
c) Điểm $M$ với $\V{OM}=3\vec i-2\vec k$ có tọa độ [[(3; 0; −2)|(3; −2; 0)|(0; 3; −2)]]
d) Vectơ $\vec u=-\vec i+4\vec j+\vec k$ có tọa độ [[(−1; 4; 1)|(1; 4; 1)|(−1; 1; 4)]]""",
  r"Ghi nhớ: tọa độ của $M$ cũng là tọa độ của $\V{OM}$. Thiếu vectơ đơn vị nào thì thành phần tương ứng bằng $0$.", P1),
 chon("db", "Hoạt động 2. Điểm trên trục và mặt phẳng tọa độ", r"Cho điểm $M(2;-3;5)$.",
  r"""a) Hình chiếu vuông góc của $M$ trên $(Oxy)$ là [[(2; −3; 0)|(0; 0; 5)|(2; 0; 5)]]
b) Hình chiếu vuông góc của $M$ trên trục $Oz$ là [[(0; 0; 5)|(2; −3; 0)|(0; −3; 0)]]
c) Khoảng cách từ $M$ đến $(Oxy)$ bằng [[5|2|3]]
d) Điểm đối xứng với $M$ qua $(Oxz)$ là [[(2; 3; 5)|(−2; −3; −5)|(2; −3; −5)]]""",
  r"Mẹo: chiếu lên đâu thì <b>giữ</b> thành phần có trong tên đó, các thành phần khác bằng $0$. Đối xứng qua đâu thì giữ thành phần có trong tên, <b>đổi dấu</b> các thành phần còn lại."),
 chon("ab", "Hoạt động 3. Tọa độ của vectơ AB", r"Hình hộp chữ nhật $OABC.O'A'B'C'$ có $OA=2$, $OC=4$, $OO'=3$, đặt trong hệ trục như hình vẽ." + HOP,
  r"""a) Tọa độ điểm $A$ là [[(2; 0; 0)|(0; 2; 0)|(0; 0; 2)]], điểm $C$ là [[(0; 4; 0)|(4; 0; 0)|(0; 0; 4)]]
b) Tọa độ điểm $B'$ là [[(2; 4; 3)|(4; 2; 3)|(2; 4; 0)]]
c) $\V{AC'}$ lấy tọa độ $C'$ trừ tọa độ $A$, bằng [[(−2; 4; 3)|(2; −4; −3)|(2; 4; 3)]]
d) Hai vectơ bằng nhau khi [[ba tọa độ tương ứng bằng nhau|độ dài bằng nhau|có tổng tọa độ bằng nhau]]""",
  r"Ghi nhớ: $\V{AB}=(x_B-x_A;y_B-y_A;z_B-z_A)$, lấy điểm cuối trừ điểm đầu."),
 viet("b1", "Bài 1. Tìm đỉnh hình bình hành", r"Trong không gian $Oxyz$, cho $A(1;-2;3)$, $B(4;0;1)$, $C(2;5;-1)$. Tìm tọa độ điểm $D$ để $ABCD$ là hình bình hành.",
  r"$ABCD$ là hình bình hành khi $\V{AD}=\V{BC}$ (ba điểm $A$, $B$, $C$ không thẳng hàng).<br>$\V{BC}=(-2;5;-2)$, $\V{AD}=(x-1;y+2;z-3)$.<br>$x=-1$, $y=3$, $z=1$. Vậy $D(-1;3;1)$.", P2),
 viet("b2", "Bài 2. Đặt hệ trục cho hình chóp", r"Hình chóp $S.ABCD$ có đáy là hình vuông cạnh $4$, $SA$ vuông góc với đáy và $SA=6$. Chọn hệ trục $Oxyz$ có $O$ trùng $A$, $B$ thuộc tia $Ox$, $D$ thuộc tia $Oy$, $S$ thuộc tia $Oz$. Viết tọa độ các đỉnh và tọa độ vectơ $\V{SC}$.",
  r"$A(0;0;0)$, $B(4;0;0)$, $C(4;4;0)$, $D(0;4;0)$, $S(0;0;6)$.<br>$\V{SC}=(4;4;-6)$."),
 viet("vd", "Bài 3. Vị trí máy bay", r"Chọn hệ trục $Oxyz$ có gốc $O$ tại chân đài kiểm soát không lưu, mặt phẳng $(Oxy)$ là mặt đất, tia $Ox$ hướng đông, tia $Oy$ hướng bắc, tia $Oz$ hướng lên, đơn vị là km. Một máy bay ở độ cao $9$ km, hình chiếu trên mặt đất cách đài $30$ km về phía đông và $40$ km về phía nam.<br>a) Viết tọa độ máy bay.<br>b) Sau $10$ phút, máy bay ở vị trí $(30;80;9)$. Máy bay đã bay theo hướng nào và với vận tốc bao nhiêu km/h (bay thẳng đều)?",
  r"a) $M(30;-40;9)$.<br>b) $\V{MN}=(0;120;0)$: máy bay bay về hướng bắc, $120$ km trong $10$ phút, vận tốc $720$ km/h.", P3),
]
BAI_TAP = [
 bo("toan12-bai7-cb", "Bài tập cơ bản", "Cơ bản", 40,
  mc=[
   C(r"Trong không gian $Oxyz$, cho $\V{OM}=2\vec i-3\vec j+\vec k$. Tọa độ điểm $M$ là", ["$(2;-3;1)$", "$(-3;2;1)$", "$(2;3;1)$", "$(2;-3;0)$"], "Đọc hệ số của ba vectơ đơn vị."),
   C(r"Trong không gian $Oxyz$, vectơ $\vec u=5\vec j-\vec k$ có tọa độ là", ["$(0;5;-1)$", "$(5;0;-1)$", "$(5;-1;0)$", "$(0;5;1)$"], r"Hệ số của $\vec i$ bằng $0$."),
   C(r"Cho $A(1;2;-3)$, $B(4;-1;0)$. Tọa độ của $\V{AB}$ là", ["$(3;-3;3)$", "$(-3;3;-3)$", "$(5;1;-3)$", "$(3;1;3)$"], "Điểm cuối trừ điểm đầu.", "tru((4,-1,0),(1,2,-3))"),
   C(r"Hình chiếu vuông góc của điểm $M(3;-1;4)$ trên mặt phẳng $(Oyz)$ là", ["$(0;-1;4)$", "$(3;0;0)$", "$(3;-1;0)$", "$(0;1;-4)$"], "Giữ tung độ và cao độ, hoành độ bằng $0$."),
   C(r"Hình chiếu vuông góc của điểm $M(3;-1;4)$ trên trục $Oy$ là", ["$(0;-1;0)$", "$(3;0;4)$", "$(0;1;0)$", "$(3;0;0)$"], "Chỉ giữ tung độ."),
   C(r"Điểm nào sau đây thuộc mặt phẳng $(Oxz)$?", ["$(2;0;-5)$", "$(0;3;0)$", "$(2;1;0)$", "$(0;4;-5)$"], r"Mặt phẳng $(Oxz)$ gồm các điểm có tung độ bằng $0$."),
   C(r"Điểm nào sau đây thuộc trục $Oz$?", ["$(0;0;-7)$", "$(1;0;0)$", "$(0;2;0)$", "$(3;-3;0)$"], "Hoành độ và tung độ đều bằng $0$."),
   C(r"Khoảng cách từ điểm $M(-2;6;-3)$ đến mặt phẳng $(Oxz)$ bằng", ["$6$", "$2$", "$3$", "$7$"], "Bằng giá trị tuyệt đối của tung độ."),
   C(r"Điểm đối xứng với $M(1;2;3)$ qua mặt phẳng $(Oxy)$ là", ["$(1;2;-3)$", "$(-1;-2;3)$", "$(1;-2;-3)$", "$(-1;-2;-3)$"], "Giữ hoành độ, tung độ; đổi dấu cao độ."),
   C(r"Cho $\vec a=(m;2;-1)$ và $\vec b=(3;n;-1)$. Biết $\vec a=\vec b$, giá trị $m+n$ bằng", ["$5$", "$1$", "$6$", "$-1$"], "$m=3$, $n=2$.", "3+2"),
   C(r"Cho hình hộp chữ nhật $OABC.O'A'B'C'$ với $OA=2$, $OC=4$, $OO'=3$ trong hệ trục như hình vẽ." + HOP + "Tọa độ điểm $C'$ là", ["$(0;4;3)$", "$(4;0;3)$", "$(2;4;3)$", "$(0;3;4)$"], r"$C'$ thuộc $(Oyz)$: tung độ $4$, cao độ $3$."),
   C(r"Cho $A(2;1;0)$ và $\V{AB}=(1;-3;4)$. Tọa độ điểm $B$ là", ["$(3;-2;4)$", "$(1;4;-4)$", "$(-1;-4;4)$", "$(3;4;4)$"], "Cộng tọa độ điểm $A$ với tọa độ vectơ.", "(2+1,1-3,0+4)"),
  ],
  tf=[
   D(r"Trong không gian $Oxyz$, cho $A(2;0;-1)$, $B(0;3;4)$.",
     T(r"$\V{OA}=2\vec i-\vec k$.", True, "Tung độ bằng $0$."),
     T(r"Điểm $B$ thuộc trục $Oy$.", False, r"$B$ thuộc mặt phẳng $(Oyz)$ vì hoành độ bằng $0$."),
     T(r"$\V{AB}=(-2;3;5)$.", True, r"$B$ trừ $A$.", "tru((0,3,4),(2,0,-1))==(-2,3,5)"),
     T(r"Khoảng cách từ $B$ đến $(Oxy)$ bằng $4$.", True, r"$|z_B|=4$.")),
   D(r"Trong không gian $Oxyz$, cho điểm $M(-1;5;2)$.",
     T(r"Hình chiếu của $M$ trên $Ox$ là $(-1;0;0)$.", True, "Chỉ giữ hoành độ."),
     T(r"Điểm đối xứng với $M$ qua $O$ là $(1;-5;-2)$.", True, "Đổi dấu cả ba tọa độ."),
     T(r"Điểm đối xứng với $M$ qua trục $Oz$ là $(-1;5;-2)$.", False, r"Giữ cao độ: $(1;-5;2)$."),
     T(r"$M$ nằm phía trên mặt phẳng $(Oxy)$.", True, "Cao độ dương.")),
  ],
  sa=[
   S(r"Cho $A(1;-1;2)$, $B(3;2;0)$, $C(0;4;1)$. Gọi $D(a;b;c)$ là điểm để $ABCD$ là hình bình hành. Tính $a+b+c$.", 2, r"$\V{AD}=\V{BC}=(-3;2;1)\Rightarrow D(-2;1;3)$.", "sum((1-3,-1+2,2+1))"),
   S(r"Khoảng cách từ $M(3;-8;4)$ đến mặt phẳng $(Oxz)$ gấp mấy lần khoảng cách từ $M$ đến $(Oxy)$?", 2, r"$\dfrac{8}{4}=2$.", "R(8,4)"),
   S(r"Cho $\V{AB}=(2;m;-3)$ và $\V{CD}=(n-1;4;-3)$. Biết $\V{AB}=\V{CD}$. Tính $m\cdot n$.", 12, "$m=4$, $n=3$.", "4*3"),
  ],
  es=[
   L(r"Cho hình hộp $ABCD.A'B'C'D'$ có $A(0;0;1)$, $B(2;1;0)$, $D(1;3;1)$, $A'(1;1;5)$. Tìm tọa độ các đỉnh $C$ và $C'$.", r"$\V{DC}=\V{AB}=(2;1;-1)\Rightarrow C(3;4;0)$.<br>$\V{CC'}=\V{AA'}=(1;1;4)\Rightarrow C'(4;5;4)$.", "[tru((3,4,0),(1,3,1))==tru((2,1,0),(0,0,1)), tru((4,5,4),(3,4,0))==(1,1,4)]"),
   L(r"Cho điểm $M(4;-2;7)$. Tìm tọa độ hình chiếu vuông góc của $M$ trên ba trục và ba mặt phẳng tọa độ.", r"Trên $Ox$: $(4;0;0)$; $Oy$: $(0;-2;0)$; $Oz$: $(0;0;7)$.<br>Trên $(Oxy)$: $(4;-2;0)$; $(Oyz)$: $(0;-2;7)$; $(Oxz)$: $(4;0;7)$."),
  ]),
 bo("toan12-bai7-lt", "Bài tập luyện thêm", "Vừa", 40,
  mc=[
   C(r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $3$ với $A$ trùng gốc $O$, $B$ thuộc tia $Ox$, $D$ thuộc tia $Oy$, $A'$ thuộc tia $Oz$. Tọa độ của $\V{B'D}$ là", ["$(-3;3;-3)$", "$(3;-3;3)$", "$(-3;3;3)$", "$(3;3;-3)$"], r"$B'(3;0;3)$, $D(0;3;0)$.", "tru((0,3,0),(3,0,3))"),
   C(r"Hình chóp $S.ABCD$ có đáy là hình chữ nhật, $AB=2$, $AD=3$, $SA=5$ vuông góc với đáy. Đặt hệ trục với $O\equiv A$, tia $Ox$ chứa $B$, tia $Oy$ chứa $D$, tia $Oz$ chứa $S$. Tọa độ của $\V{SC}$ là", ["$(2;3;-5)$", "$(-2;-3;5)$", "$(3;2;-5)$", "$(2;3;5)$"], r"$C(2;3;0)$, $S(0;0;5)$.", "tru((2,3,0),(0,0,5))"),
   C(r"Cho $A(1;1;1)$, $B(2;3;4)$. Điểm $M$ thỏa mãn $\V{MA}=\V{AB}$ có tọa độ", ["$(0;-1;-2)$", "$(3;5;7)$", "$(2;3;4)$", "$(1;2;3)$"], r"$\V{MA}=(1-x;1-y;1-z)=(1;2;3)$.", "tru((1,1,1),(1,2,3))"),
   C(r"Gọi $H$ là hình chiếu vuông góc của $M(2;-5;6)$ trên $(Oxz)$. Tọa độ của $\V{MH}$ là", ["$(0;5;0)$", "$(0;-5;0)$", "$(2;0;6)$", "$(-2;0;-6)$"], r"$H(2;0;6)$.", "tru((2,0,6),(2,-5,6))"),
   C(r"Hình lăng trụ đứng $OAB.O'A'B'$ có đáy là tam giác vuông tại $O$, $OA=3$, $OB=4$, $OO'=5$. Với $Ox$, $Oy$, $Oz$ lần lượt chứa $A$, $B$, $O'$, tọa độ của $\V{AB'}$ là", ["$(-3;4;5)$", "$(3;-4;-5)$", "$(3;4;5)$", "$(-3;4;0)$"], r"$A(3;0;0)$, $B'(0;4;5)$.", "tru((0,4,5),(3,0,0))"),
   C(r"Điểm $M(a;b;c)$ có $a > 0$, $b < 0$, $c=0$ nằm trong mặt phẳng tọa độ nào?", ["$(Oxy)$", "$(Oxz)$", "$(Oyz)$", "Không thuộc mặt phẳng tọa độ nào"], "Cao độ bằng $0$."),
   C(r"Cho tam giác đều $OAB$ cạnh $2$ nằm trong $(Oxy)$, $A$ thuộc tia $Ox$ và $B$ có tung độ dương. Tọa độ điểm $B$ là", [r"$(1;\sqrt3;0)$", r"$(\sqrt3;1;0)$", r"$(1;2;0)$", r"$(1;\sqrt3;1)$"], r"$B$ có hoành độ $1$ và cách $Ox$ một đoạn $\sqrt3$.", "(1,2*sin(pi/3),0)"),
  ],
  tf=[
   D(r"Cho hình lập phương $OABC.O'A'B'C'$ cạnh $2$ với $A$, $C$, $O'$ lần lượt thuộc các tia $Ox$, $Oy$, $Oz$.",
     T(r"$B'$ có tọa độ $(2;2;2)$.", True, "Đỉnh đối diện với $O$."),
     T(r"$\V{AC}=(2;-2;0)$.", False, r"$C(0;2;0)$ trừ $A(2;0;0)$ bằng $(-2;2;0)$."),
     T(r"Tâm của hình lập phương là $(1;1;1)$.", True, r"Trung điểm của $OB'$."),
     T(r"$\V{OB}=\V{O'B'}$.", True, r"Cùng bằng $(2;2;0)$.")),
   D(r"Cho $A(1;0;2)$, $B(-1;3;1)$, $C(2;2;2)$.",
     T(r"$\V{AB}=(-2;3;-1)$.", True, "$B$ trừ $A$.", "tru((-1,3,1),(1,0,2))==(-2,3,-1)"),
     T(r"Ba điểm $A$, $B$, $C$ thẳng hàng.", False, r"$\V{AC}=(1;2;0)$ không cùng phương với $\V{AB}$."),
     T(r"Điểm $D(4;-1;3)$ thỏa mãn $ABCD$ là hình bình hành.", True, r"$\V{DC}=(-2;3;-1)=\V{AB}$.", "tru((2,2,2),(4,-1,3))==(-2,3,-1)"),
     T(r"Hình chiếu của $B$ trên $(Oxy)$ là $(-1;3;0)$.", True, "Cho cao độ bằng $0$.")),
  ],
  sa=[
   S(r"Hình chóp tứ giác đều $S.ABCD$ có cạnh đáy $4$ và chiều cao $3$. Đặt hệ trục có gốc tại tâm $I$ của đáy, $S$ thuộc tia $Oz$, $Ox$ song song với $AB$ và cùng hướng $\V{AB}$, $Oy$ cùng hướng $\V{AD}$. Tính tổng các tọa độ của $\V{SC}$.", 1, r"$C(2;2;0)$, $S(0;0;3)$: $\V{SC}=(2;2;-3)$.", "2+2-3"),
   S(r"Cho $A(2;-1;3)$. Gọi $B$ là điểm đối xứng với $A$ qua $(Oyz)$, $C$ đối xứng với $B$ qua $(Oxz)$. Khoảng cách giữa hai điểm $A$ và $C$ trên phương $Ox$ (tức $|x_C-x_A|$) bằng bao nhiêu?", 4, r"$B(-2;-1;3)$, $C(-2;1;3)$: $|-2-2|=4$.", "abs(-2-2)"),
  ],
  es=[
   L(r"Hình chóp $S.ABC$ có đáy $ABC$ vuông tại $A$, $AB=3$, $AC=4$, $SA$ vuông góc với đáy, $SA=5$. Chọn hệ trục thích hợp, viết tọa độ các đỉnh và các vectơ $\V{SB}$, $\V{SC}$, $\V{BC}$.", r"Chọn $O\equiv A$, $B$ thuộc tia $Ox$, $C$ thuộc tia $Oy$, $S$ thuộc tia $Oz$: $A(0;0;0)$, $B(3;0;0)$, $C(0;4;0)$, $S(0;0;5)$.<br>$\V{SB}=(3;0;-5)$, $\V{SC}=(0;4;-5)$, $\V{BC}=(-3;4;0)$."),
  ]),
 bo("toan12-bai7-vd", "Bài tập vận dụng", "Nâng cao", 30,
  mc=[
   C(r"Một căn phòng hình hộp chữ nhật dài $6$ m, rộng $4$ m, cao $3$ m. Đặt gốc $O$ tại một góc sàn, $Ox$ theo chiều dài, $Oy$ theo chiều rộng, $Oz$ hướng lên trần. Bóng đèn treo ở chính giữa trần có tọa độ", ["$(3;2;3)$", "$(6;4;3)$", r"$\left(3;2;\dfrac32\right)$", "$(2;3;3)$"], "Tâm của trần nhà.", "(R(6,2),R(4,2),3)"),
   C(r"Một con kiến bò từ $A(1;2;0)$ theo vectơ $\vec u=(2;-1;0)$ rồi theo $\vec v=(0;3;4)$. Vị trí cuối của kiến là", ["$(3;4;4)$", "$(3;1;0)$", "$(2;2;4)$", "$(1;6;4)$"], "Cộng lần lượt các tọa độ.", "(1+2+0,2-1+3,0+0+4)"),
  ],
  tf=[
   D(r"Hệ trục $Oxyz$ có gốc $O$ tại chân cột ăng-ten trên mặt đất, $Ox$ hướng đông, $Oy$ hướng bắc, $Oz$ hướng lên (đơn vị: mét). Một flycam xuất phát từ $O$, bay lên thẳng đứng $50$ m rồi bay về hướng đông $80$ m, sau đó bay về hướng nam $60$ m, độ cao không đổi.",
     T(r"Vị trí sau khi bay lên là $(0;0;50)$.", True, r"Bay dọc $Oz$."),
     T(r"Vị trí cuối là $(80;60;50)$.", False, r"Hướng nam ngược với $Oy$: $(80;-60;50)$."),
     T(r"Hình chiếu của vị trí cuối trên mặt đất cách $O$ $100$ m.", True, r"$\sqrt{80^2+60^2}=100$.", "sqrt(80**2+60**2)==100"),
     T(r"Để bay thẳng về $O$, flycam bay theo vectơ $(-80;60;-50)$.", True, r"Vectơ đối của $\V{OM}$.")),
  ],
  sa=[
   S(r"Một giàn đèn hình chữ nhật có ba góc $A(2;1;4)$, $B(6;1;4)$, $C(6;4;4)$ (đơn vị: m). Góc còn lại $D(a;b;c)$. Tính $a+b+c$.", 10, r"$\V{AD}=\V{BC}=(0;3;0)\Rightarrow D(2;4;4)$.", "2+4+4"),
  ],
  es=[
   L(r"Một ngôi nhà có phần thân là hình hộp chữ nhật $OABC.O'A'B'C'$ với $OA=8$ m, $OC=6$ m, $OO'=4$ m; mái là hình lăng trụ có đường nóc $PQ$ song song với $O'A'$, dài $8$ m, cách đều hai mép mái $O'A'$, $C'B'$ và cao $6$ m so với mặt đất. Với $A$, $C$, $O'$ thuộc các tia $Ox$, $Oy$, $Oz$, tìm tọa độ các đỉnh của thân nhà và hai điểm $P$, $Q$ ($P$ thuộc mặt phẳng $(Oyz)$).", r"$O(0;0;0)$, $A(8;0;0)$, $B(8;6;0)$, $C(0;6;0)$, $O'(0;0;4)$, $A'(8;0;4)$, $B'(8;6;4)$, $C'(0;6;4)$.<br>Nóc nhà ở giữa theo phương $Oy$ nên tung độ $3$: $P(0;3;6)$, $Q(8;3;6)$."),
  ]),
]
