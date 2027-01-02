# Toan 12 (KNTT, tap 2) - Bai 14. Phuong trinh mat phang
from soan12 import *
from hinh import khoi
KEY = "toan12-bai14"
HOP = khoi({"A": (0, 0), "B": (-1.1, -1.1), "C": (1.9, -1.1), "D": (3, 0), "A'": (0, 2), "B'": (-1.1, .9), "C'": (1.9, .9), "D'": (3, 2)},
           "B-C C-D A'-B' B'-C' C'-D' D'-A' B-B' C-C' D-D'", "A-B A-D A-A'", {"A": "tl", "B": "bl", "C": "b", "D": "r", "A'": "t", "B'": "l", "C'": "br", "D'": "tr"})
PHIEU = [
 chon("pt", "Hoạt động 1. Vectơ pháp tuyến và cặp vectơ chỉ phương", r"Cho hình lập phương $ABCD.A'B'C'D'$." + HOP,
  r"""a) Vectơ $\V{AA'}$ có giá [[vuông góc với|song song với|nằm trong]] mặt phẳng $(ABCD)$ nên là một [[vectơ pháp tuyến|vectơ chỉ phương]] của mặt phẳng này.
b) Hai vectơ $\V{AB}$, $\V{AD}$ không cùng phương, có giá nằm trong $(ABCD)$ nên là một [[cặp vectơ chỉ phương|cặp vectơ pháp tuyến]] của $(ABCD)$.
c) Vectơ $\V{C'C}$ [[cũng là|không là]] vectơ pháp tuyến của $(ABCD)$.
d) Một vectơ pháp tuyến của $(ABB'A')$ là [[vectơ AD|vectơ AB|vectơ AB′]]""",
  r"Ghi nhớ: nếu $\vec n$ là vectơ pháp tuyến của $(P)$ thì $k\vec n$ $(k\ne0)$ cũng là vectơ pháp tuyến của $(P)$.", P1),
 chon("tch", "Hoạt động 2. Tích có hướng", r"Với $\vec a=(a_1;a_2;a_3)$, $\vec b=(b_1;b_2;b_3)$: $[\vec a,\vec b]=(a_2b_3-a_3b_2;\,a_3b_1-a_1b_3;\,a_1b_2-a_2b_1)$. Tính $[\vec a,\vec b]$ với $\vec a=(1;2;0)$, $\vec b=(3;1;-1)$.",
  r"""a) Hoành độ: $2\cdot(-1)-0\cdot1=$ [[−2|2|−1]]
b) Tung độ: $0\cdot3-1\cdot(-1)=$ [[1|−1|3]]
c) Cao độ: $1\cdot1-2\cdot3=$ [[−5|5|7]]
d) Tích vô hướng của kết quả với $\vec a$ bằng [[0|5|−5]], chứng tỏ tích có hướng [[vuông góc|cùng phương]] với $\vec a$.""",
  r"Ghi nhớ: nếu $\vec u$, $\vec v$ là cặp vectơ chỉ phương của $(P)$ thì $\vec n=[\vec u,\vec v]$ là một vectơ pháp tuyến của $(P)$. Tính xong em thử lại bằng tích vô hướng."),
 chon("vt", "Hoạt động 3. Lập phương trình mặt phẳng", r"Viết phương trình mặt phẳng $(P)$ đi qua ba điểm $A(1;0;0)$, $B(0;2;0)$, $C(1;1;1)$.",
  r"""a) $\V{AB}=$ [[(−1; 2; 0)|(1; −2; 0)|(1; 2; 0)]], $\V{AC}=$ [[(0; 1; 1)|(2; 1; 1)|(0; −1; −1)]]
b) $\vec n=[\V{AB},\V{AC}]=$ [[(2; 1; −1)|(2; −1; −1)|(−2; 1; 1)]]
c) Phương trình $(P)$: $2(x-1)+1(y-0)-1(z-0)=0$, rút gọn được [[2x + y − z − 2 = 0|2x + y − z + 2 = 0|2x + y − z − 1 = 0]]
d) Thay tọa độ $B$ vào vế trái được [[0|2|−2]], vậy $B$ thuộc $(P)$.""",
  r"Ghi nhớ: mặt phẳng qua $M(x_0;y_0;z_0)$, có vectơ pháp tuyến $\vec n=(A;B;C)$ có phương trình $A(x-x_0)+B(y-y_0)+C(z-z_0)=0$."),
 chon("sv", "Hoạt động 4. Hai mặt phẳng song song, vuông góc; khoảng cách", r"Cho $(P)$: $x-2y+2z-3=0$, $(Q)$: $2x-4y+4z+5=0$, $(R)$: $2x+y-7=0$.",
  r"""a) $\vec n_Q=2\vec n_P$ nhưng $5\ne2\cdot(-3)$ nên $(P)$ và $(Q)$ [[song song|trùng nhau|vuông góc]]
b) $\vec n_P\cdot\vec n_R=$ [[0|2|4]] nên $(P)$ và $(R)$ [[vuông góc|song song]]
c) Khoảng cách từ $M(1;-1;4)$ đến $(P)$: tử số là $|1+2+8-3|=$ [[8|14|6]], mẫu số là [[3|9|5]], kết quả là [[8/3|8/9|2]]""",
  r"Ghi nhớ: $d(M,(P))=\dfrac{|Ax_0+By_0+Cz_0+D|}{\sqrt{A^2+B^2+C^2}}$."),
 viet("b1", "Bài 1. Viết phương trình mặt phẳng", r"Viết phương trình mặt phẳng $(P)$ trong mỗi trường hợp:<br>a) $(P)$ đi qua $M(2;-1;3)$ và có vectơ pháp tuyến $\vec n=(1;4;-2)$;<br>b) $(P)$ đi qua $A(1;2;-1)$ và song song với $(Q)$: $3x-y+2z+4=0$;<br>c) $(P)$ là mặt phẳng trung trực của đoạn $AB$ với $A(1;0;2)$, $B(3;4;0)$.",
  r"a) $(x-2)+4(y+1)-2(z-3)=0\Leftrightarrow x+4y-2z+8=0$.<br>b) $\vec n=(3;-1;2)$: $3(x-1)-(y-2)+2(z+1)=0\Leftrightarrow3x-y+2z+1=0$.<br>c) Trung điểm $I(2;2;1)$, $\V{AB}=(2;4;-2)$, chọn $\vec n=(1;2;-1)$: $(x-2)+2(y-2)-(z-1)=0\Leftrightarrow x+2y-z-5=0$.", P2),
 viet("b2", "Bài 2. Mặt phẳng theo đoạn chắn", r"Cho $A(3;0;0)$, $B(0;-2;0)$, $C(0;0;6)$.<br>a) Viết phương trình mặt phẳng $(ABC)$.<br>b) Tính khoảng cách từ gốc $O$ đến $(ABC)$.",
  r"a) $\dfrac x3+\dfrac{y}{-2}+\dfrac z6=1\Leftrightarrow2x-3y+z-6=0$.<br>b) $d(O,(ABC))=\dfrac{|-6|}{\sqrt{4+9+1}}=\dfrac{6}{\sqrt{14}}=\dfrac{3\sqrt{14}}{7}$."),
 viet("vd", "Bài 3. Mái nhà để xe", r"Chọn hệ trục $Oxyz$ có mặt phẳng $(Oxy)$ trùng với mặt sân, đơn vị mét. Mái che nhà để xe là một phần mặt phẳng đi qua ba đầu cột $A(0;0;3)$, $B(6;0;3)$, $C(0;4;2)$.<br>a) Viết phương trình mặt phẳng mái che.<br>b) Cột thứ tư dựng tại điểm $(6;4;0)$ trên sân. Cột này phải cao bao nhiêu để đầu cột chạm đúng mái?",
  r"a) $\V{AB}=(6;0;0)$, $\V{AC}=(0;4;-1)$, $[\V{AB},\V{AC}]=(0;6;24)$, chọn $\vec n=(0;1;4)$. Phương trình: $y+4(z-3)=0\Leftrightarrow y+4z-12=0$.<br>b) Đầu cột $D(6;4;h)$ thuộc mái: $4+4h-12=0\Leftrightarrow h=2$. Cột cao $2$ m.", P3),
   viet("mo", "Bài 4. Mômen lực", r"Khi lực $\vec F$ tác dụng tại điểm $P$ lên một vật có thể quay quanh $O$, mômen của lực đối với $O$ là vectơ $\vec M=[\V{OP},\vec F]$. Một cờ lê có $O$ ở tâm đai ốc, tay cầm tại $P(0{,}2;0{,}1;0)$ (đơn vị mét), lực tác dụng $\vec F=(0;0;-60)$ (N).<br>a) Tìm tọa độ của $\vec M$.<br>b) Tính độ lớn của mômen lực (làm tròn đến hàng phần mười, đơn vị N·m).",
  r"a) $\vec M=\big(0{,}1\cdot(-60)-0\cdot0;\ 0\cdot0-0{,}2\cdot(-60);\ 0{,}2\cdot0-0{,}1\cdot0\big)=(-6;12;0)$.<br>b) $|\vec M|=\sqrt{36+144}=6\sqrt5\approx13{,}4$ (N·m)."),
]
BAI_TAP = [
 bo("toan12-bai14-cb", "Bài tập cơ bản", "Cơ bản", 45,
  mc=[
   C(r"Trong không gian $Oxyz$, mặt phẳng $(P)$: $2x-3y+z-5=0$ có một vectơ pháp tuyến là", [r"$\vec n=(2;-3;1)$", r"$\vec n=(2;3;1)$", r"$\vec n=(-3;1;-5)$", r"$\vec n=(2;-3;-5)$"], r"Các hệ số của $x$, $y$, $z$ lập thành một vectơ pháp tuyến.", "(2,-3,1)"),
   C(r"Trong không gian $Oxyz$, mặt phẳng $(P)$: $x-4z+7=0$ có một vectơ pháp tuyến là", [r"$\vec n=(1;0;-4)$", r"$\vec n=(1;-4;7)$", r"$\vec n=(1;-4;0)$", r"$\vec n=(0;1;-4)$"], r"Phương trình thiếu $y$ nên hệ số của $y$ bằng $0$.", "(1,0,-4)"),
   C(r"Mặt phẳng đi qua $M(1;2;3)$ và có vectơ pháp tuyến $\vec n=(1;-1;2)$ có phương trình là", ["$x-y+2z-5=0$", "$x-y+2z+5=0$", "$x+2y+3z-5=0$", "$x-y+2z-9=0$"], r"$(x-1)-(y-2)+2(z-3)=0\Leftrightarrow x-y+2z-5=0$.", "mpn((1,-1,2),(1,2,3))"),
   C(r"Điểm nào sau đây thuộc mặt phẳng $(P)$: $x+2y-z+1=0$?", ["$M(1;0;2)$", "$N(0;1;1)$", "$P(1;1;1)$", "$Q(2;-1;0)$"], r"$1+0-2+1=0$. Các điểm còn lại cho kết quả khác $0$.", "the(x+2*y-z+1,(1,0,2))==0 and all(the(x+2*y-z+1,p)!=0 for p in [(0,1,1),(1,1,1),(2,-1,0)])"),
   C(r"Cho $\vec a=(1;0;2)$, $\vec b=(0;1;3)$. Tọa độ của $[\vec a,\vec b]$ là", ["$(-2;-3;1)$", "$(2;3;1)$", "$(-2;3;1)$", "$(0;0;6)$"], r"$(0\cdot3-2\cdot1;\,2\cdot0-1\cdot3;\,1\cdot1-0\cdot0)=(-2;-3;1)$.", "ch((1,0,2),(0,1,3))"),
   C(r"Phương trình mặt phẳng $(Oxy)$ là", ["$z=0$", "$x=0$", "$y=0$", "$x+y=0$"], r"Mọi điểm thuộc $(Oxy)$ có cao độ bằng $0$."),
   C(r"Mặt phẳng đi qua ba điểm $A(2;0;0)$, $B(0;3;0)$, $C(0;0;-4)$ có phương trình là", [r"$\dfrac x2+\dfrac y3-\dfrac z4=1$", r"$\dfrac x2+\dfrac y3+\dfrac z4=1$", r"$\dfrac x2+\dfrac y3-\dfrac z4=0$", r"$2x+3y-4z=1$"], r"Phương trình mặt phẳng theo đoạn chắn.", "mp3((2,0,0),(0,3,0),(0,0,-4))"),
   C(r"Khoảng cách từ $M(1;-2;3)$ đến mặt phẳng $(P)$: $2x-y+2z-1=0$ bằng", ["$3$", "$9$", "$1$", r"$\dfrac{11}{3}$"], r"$\dfrac{|2+2+6-1|}{\sqrt{4+1+4}}=\dfrac93=3$.", "kc((1,-2,3),(2,-1,2,-1))"),
   C(r"Mặt phẳng nào sau đây song song với $(P)$: $x-2y+3z-1=0$?", ["$2x-4y+6z+3=0$", "$2x-4y+6z-2=0$", "$x+2y+3z-1=0$", "$3x-2y+z+1=0$"], r"$(2;-4;6)=2(1;-2;3)$ và $3\ne2\cdot(-1)$. Mặt phẳng $2x-4y+6z-2=0$ trùng với $(P)$."),
   C(r"Mặt phẳng nào sau đây vuông góc với $(P)$: $x+y-z+2=0$?", ["$2x-y+z=0$", "$x+y+z-1=0$", "$x-y+z+2=0$", "$x+y-z-3=0$"], r"$(1;1;-1)\cdot(2;-1;1)=2-1-1=0$.", "vh((1,1,-1),(2,-1,1))==0 and all(vh((1,1,-1),p)!=0 for p in [(1,1,1),(1,-1,1),(1,1,-1)])"),
   C(r"Mặt phẳng đi qua $A(1;1;0)$ và vuông góc với đoạn thẳng $AB$, với $B(2;3;-1)$, có phương trình là", ["$x+2y-z-3=0$", "$x+2y-z+3=0$", "$2x+3y-z-5=0$", "$x+2y-z-9=0$"], r"$\vec n=\V{AB}=(1;2;-1)$: $(x-1)+2(y-1)-z=0$.", "mpn((1,2,-1),(1,1,0))"),
   C(r"Mặt phẳng đi qua $M(0;0;5)$ và song song với mặt phẳng $(Oxy)$ có phương trình là", ["$z-5=0$", "$z+5=0$", "$x+y-5=0$", "$5z=0$"], r"$\vec n=\vec k=(0;0;1)$: $z-5=0$.", "mpn((0,0,1),(0,0,5))"),
   C(r"Cặp vectơ nào sau đây là cặp vectơ chỉ phương của mặt phẳng $(P)$: $x+y+z-3=0$?", [r"$(1;-1;0)$ và $(0;1;-1)$", r"$(1;1;1)$ và $(1;-1;0)$", r"$(1;-1;0)$ và $(-2;2;0)$", r"$(1;0;0)$ và $(0;1;0)$"], r"Cả hai vectơ đều vuông góc với $\vec n=(1;1;1)$ và không cùng phương với nhau."),
   C(r"Khoảng cách giữa hai mặt phẳng song song $(P)$: $x+2y-2z+1=0$ và $(Q)$: $x+2y-2z-8=0$ bằng", ["$3$", "$9$", r"$\dfrac73$", "$1$"], r"Lấy $M(-1;0;0)\in(P)$: $d=\dfrac{|-1-8|}{3}=3$.", "kc((-1,0,0),(1,2,-2,-8))"),
  ],
  tf=[
   D(r"Trong không gian $Oxyz$, cho mặt phẳng $(P)$: $2x+y-2z+6=0$.",
     T(r"$\vec n=(-2;-1;2)$ là một vectơ pháp tuyến của $(P)$.", True, r"$\vec n=-(2;1;-2)$."),
     T(r"Điểm $A(0;0;3)$ thuộc $(P)$.", True, r"$-6+6=0$.", "the(2*x+y-2*z+6,(0,0,3))==0"),
     T(r"$(P)$ đi qua gốc tọa độ.", False, r"Thay $O(0;0;0)$ được $6\ne0$."),
     T(r"Khoảng cách từ $O$ đến $(P)$ bằng $2$.", True, r"$\dfrac{6}{\sqrt{4+1+4}}=2$.", "kc((0,0,0),(2,1,-2,6))==2")),
   D(r"Trong không gian $Oxyz$, cho ba điểm $A(1;0;1)$, $B(2;1;0)$, $C(0;2;1)$.",
     T(r"$\V{AB}=(1;1;-1)$.", True, r"Lấy tọa độ $B$ trừ tọa độ $A$.", "tru((2,1,0),(1,0,1))==(1,1,-1)"),
     T(r"$[\V{AB},\V{AC}]=(2;1;3)$.", True, r"$\V{AC}=(-1;2;0)$; $(1\cdot0+1\cdot2;\,1-0;\,2+1)=(2;1;3)$.", "ch((1,1,-1),(-1,2,0))==(2,1,3)"),
     T(r"Ba điểm $A$, $B$, $C$ thẳng hàng.", False, r"Tích có hướng khác $\vec0$ nên $\V{AB}$, $\V{AC}$ không cùng phương."),
     T(r"Mặt phẳng $(ABC)$ có phương trình $2x+y+3z-5=0$.", True, r"$2(x-1)+y+3(z-1)=0$.", "mp3((1,0,1),(2,1,0),(0,2,1))==pt(2*x+y+3*z-5)")),
   D(r"Cho $(P)$: $x-y+z+1=0$ và $(Q)$: $2x-2y+2z+m=0$.",
     T(r"Hai mặt phẳng có vectơ pháp tuyến cùng phương.", True, r"$(2;-2;2)=2(1;-1;1)$."),
     T(r"Khi $m=2$ thì $(P)$ trùng $(Q)$.", True, r"$2=2\cdot1$."),
     T(r"Khi $m=1$ thì $(P)$ cắt $(Q)$.", False, r"Khi $m\ne2$ thì $(P)\parallel(Q)$."),
     T(r"$(P)$ vuông góc với mặt phẳng $x+y=0$.", True, r"$1\cdot1+(-1)\cdot1+1\cdot0=0$.", "vh((1,-1,1),(1,1,0))==0")),
  ],
  sa=[
   S(r"Khoảng cách từ $A(3;1;-2)$ đến mặt phẳng $(P)$: $3x-4z+3=0$ bằng bao nhiêu?", 4, r"$\dfrac{|9+8+3|}{\sqrt{9+16}}=4$.", "kc((3,1,-2),(3,0,-4,3))"),
   S(r"Tìm $m$ để hai mặt phẳng $(P)$: $2x-y+mz+1=0$ và $(Q)$: $x+4y+z-3=0$ vuông góc với nhau.", 2, r"$2-4+m=0\Leftrightarrow m=2$.", "solve(vh((2,-1,m),(1,4,1)),m)[0]"),
   S(r"Mặt phẳng $(P)$ đi qua $A(1;2;3)$ và song song với $(Q)$: $2x-y+3z+5=0$ có phương trình $2x-y+3z+d=0$. Tìm $d$.", -9, r"$2-2+9+d=0\Leftrightarrow d=-9$.", "-(2-2+9)"),
   S(r"Mặt phẳng $(P)$: $3x+2y+z-6=0$ cắt trục $Oz$ tại điểm có cao độ bằng bao nhiêu?", 6, r"Cho $x=y=0$ được $z=6$.", "solve(3*0+2*0+z-6,z)[0]"),
  ],
  es=[
   L(r"Viết phương trình mặt phẳng đi qua ba điểm $A(1;1;1)$, $B(2;-1;0)$, $C(0;1;3)$.", r"$\V{AB}=(1;-2;-1)$, $\V{AC}=(-1;0;2)$.<br>$\vec n=[\V{AB},\V{AC}]=(-4;-1;-2)$, chọn $(4;1;2)$.<br>Phương trình: $4(x-1)+(y-1)+2(z-1)=0\Leftrightarrow4x+y+2z-7=0$.", "mp3((1,1,1),(2,-1,0),(0,1,3))==pt(4*x+y+2*z-7)"),
   L(r"Viết phương trình mặt phẳng $(P)$ đi qua $M(1;-2;4)$ và có cặp vectơ chỉ phương $\vec u=(2;1;0)$, $\vec v=(1;1;-1)$.", r"$\vec n=[\vec u,\vec v]=(-1;2;1)$.<br>$-(x-1)+2(y+2)+(z-4)=0\Leftrightarrow-x+2y+z+1=0\Leftrightarrow x-2y-z-1=0$.", "mpn(ch((2,1,0),(1,1,-1)),(1,-2,4))==pt(x-2*y-z-1)"),
   L(r"Cho $(P)$: $x+2y+2z-4=0$. Viết phương trình mặt phẳng $(Q)$ song song với $(P)$ và cách $(P)$ một khoảng bằng $3$.", r"$(Q)$: $x+2y+2z+d=0$, $d\ne-4$. Lấy $M(4;0;0)\in(P)$: $\dfrac{|4+d|}{3}=3\Leftrightarrow d=5$ hoặc $d=-13$.<br>Vậy $(Q)$: $x+2y+2z+5=0$ hoặc $x+2y+2z-13=0$.", "[kc((4,0,0),(1,2,2,5))==3, kc((4,0,0),(1,2,2,-13))==3]"),
   L(r"Viết phương trình mặt phẳng $(P)$ đi qua hai điểm $A(1;0;1)$, $B(2;1;3)$ và vuông góc với mặt phẳng $(Q)$: $x-y+z=0$.", r"$(P)$ có cặp vectơ chỉ phương $\V{AB}=(1;1;2)$ và $\vec n_Q=(1;-1;1)$.<br>$\vec n=[\V{AB},\vec n_Q]=(3;1;-2)$.<br>$3(x-1)+y-2(z-1)=0\Leftrightarrow3x+y-2z-1=0$.", "mpn(ch((1,1,2),(1,-1,1)),(1,0,1))==pt(3*x+y-2*z-1)"),
  ]),
 bo("toan12-bai14-lt", "Bài tập luyện thêm", "Vừa", 50,
  mc=[
   C(r"Mặt phẳng trung trực của đoạn $AB$ với $A(1;2;-3)$, $B(3;0;1)$ có phương trình là", ["$x-y+2z+1=0$", "$x-y+2z-1=0$", "$2x-2y+4z-1=0$", "$x+y-2z+1=0$"], r"Trung điểm $I(2;1;-1)$, $\vec n=(1;-1;2)$: $(x-2)-(y-1)+2(z+1)=0$.", "mpn((2,-2,4),(2,1,-1))"),
   C(r"Mặt phẳng chứa trục $Oz$ và đi qua $M(1;2;5)$ có phương trình là", ["$2x-y=0$", "$x+2y=0$", "$x-2y=0$", "$5x-z=0$"], r"$\vec n=[\vec k,\V{OM}]=(-2;1;0)$: $-2x+y=0$.", "mpn(ch((0,0,1),(1,2,5)),(0,0,0))"),
   C(r"Hình chiếu của $M(2;3;4)$ trên ba trục tọa độ là $A$, $B$, $C$. Phương trình mặt phẳng $(ABC)$ là", ["$6x+4y+3z-12=0$", "$2x+3y+4z-1=0$", "$6x+4y+3z+12=0$", "$2x+3y+4z-29=0$"], r"$\dfrac x2+\dfrac y3+\dfrac z4=1$, nhân hai vế với $12$.", "mp3((2,0,0),(0,3,0),(0,0,4))"),
   C(r"Mặt phẳng đi qua $A(0;1;2)$ và vuông góc với cả hai mặt phẳng $x+y-z=0$, $2x-y+1=0$ có phương trình là", ["$x+2y+3z-8=0$", "$x+2y+3z+8=0$", "$x-2y+3z-4=0$", "$x+2y-3z+4=0$"], r"$\vec n=[(1;1;-1),(2;-1;0)]=(-1;-2;-3)$.", "mpn(ch((1,1,-1),(2,-1,0)),(0,1,2))"),
   C(r"Diện tích tam giác $ABC$ với $A(1;0;0)$, $B(0;1;0)$, $C(0;0;1)$ là nửa độ dài của $[\V{AB},\V{AC}]$. Diện tích đó bằng", [r"$\dfrac{\sqrt3}{2}$", r"$\sqrt3$", r"$\dfrac12$", r"$\dfrac{\sqrt2}{2}$"], r"$[\V{AB},\V{AC}]=(1;1;1)$, độ dài $\sqrt3$.", "dai(ch((-1,1,0),(-1,0,1)))/2"),
   C(r"Điểm $M$ thuộc trục $Oy$ và cách đều hai mặt phẳng $x+y-z+1=0$, $x-y+z-5=0$ là", ["$M(0;-3;0)$", "$M(0;3;0)$", "$M(0;2;0)$", "$M(0;-2;0)$"], r"$M(0;m;0)$: $\dfrac{|m+1|}{\sqrt3}=\dfrac{|-m-5|}{\sqrt3}\Leftrightarrow m+1=-(m+5)\Leftrightarrow m=-3$ (trường hợp $m+1=m+5$ vô nghiệm).", "(0,solve(x+1+x+5,x)[0],0)"),
   C(r"Tìm $m$ để điểm $A(m;1;2)$ thuộc mặt phẳng $(P)$: $2x-3y+z+5=0$.", ["$m=-2$", "$m=2$", "$m=-4$", "$m=5$"], r"$2m-3+2+5=0\Leftrightarrow m=-2$.", "-2"),
   C(r"Cho hai mặt phẳng $(P)$: $x+my+2z-1=0$ và $(Q)$: $2x-6y+nz+3=0$ song song với nhau. Giá trị $m+n$ bằng", ["$1$", "$7$", "$-7$", "$-1$"], r"$\dfrac12=\dfrac{m}{-6}=\dfrac2n\Rightarrow m=-3$, $n=4$.", "-3+4"),
   C(r"Khoảng cách từ $D(1;1;1)$ đến mặt phẳng đi qua $A(3;0;0)$, $B(0;3;0)$, $C(0;0;3)$ bằng", ["$0$", r"$\sqrt3$", r"$\dfrac{\sqrt3}{3}$", "$1$"], r"$(ABC)$: $x+y+z-3=0$ và $1+1+1-3=0$ nên $D\in(ABC)$.", "kc((1,1,1),(1,1,1,-3))"),
   C(r"Có bao nhiêu mặt phẳng song song với $(P)$: $2x-2y+z=0$ và cách gốc tọa độ một khoảng bằng $2$?", ["$2$", "$1$", "$0$", "Vô số"], r"$\dfrac{|d|}{3}=2\Leftrightarrow d=\pm6$, hai mặt phẳng đều song song với $(P)$."),
  ],
  tf=[
   D(r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $2$. Chọn hệ trục có gốc $A$, các điểm $B$, $D$, $A'$ lần lượt thuộc tia $Ox$, $Oy$, $Oz$." + HOP,
     T(r"$C'(2;2;2)$.", True, r"$\V{AC'}=\V{AB}+\V{AD}+\V{AA'}$."),
     T(r"Mặt phẳng $(A'BD)$ có phương trình $x+y+z-2=0$.", True, r"$\dfrac x2+\dfrac y2+\dfrac z2=1$.", "mp3((0,0,2),(2,0,0),(0,2,0))==pt(x+y+z-2)"),
     T(r"$AC'$ vuông góc với mặt phẳng $(A'BD)$.", True, r"$\V{AC'}=(2;2;2)$ cùng phương với $\vec n=(1;1;1)$."),
     T(r"Khoảng cách từ $C'$ đến $(A'BD)$ bằng $\dfrac{2\sqrt3}{3}$.", False, r"$\dfrac{|2+2+2-2|}{\sqrt3}=\dfrac{4\sqrt3}{3}$. Giá trị $\dfrac{2\sqrt3}{3}$ là khoảng cách từ $A$.", "kc((2,2,2),(1,1,1,-2))==2*sqrt(3)/3")),
   D(r"Cho bốn điểm $A(1;0;0)$, $B(0;1;0)$, $C(0;0;1)$, $D(-2;1;-1)$.",
     T(r"$(ABC)$: $x+y+z-1=0$.", True, r"Phương trình theo đoạn chắn.", "mp3((1,0,0),(0,1,0),(0,0,1))==pt(x+y+z-1)"),
     T(r"$D$ thuộc mặt phẳng $(ABC)$.", False, r"$-2+1-1-1=-3\ne0$."),
     T(r"$d(D,(ABC))=\sqrt3$.", True, r"$\dfrac{|-3|}{\sqrt3}=\sqrt3$.", "kc((-2,1,-1),(1,1,1,-1))==sqrt(3)"),
     T(r"Thể tích tứ diện $ABCD$ bằng $1$.", False, r"$S_{ABC}=\dfrac{\sqrt3}{2}$ nên $V=\dfrac13\cdot\dfrac{\sqrt3}{2}\cdot\sqrt3=\dfrac12$.", "Abs(vh(ch((-1,1,0),(-1,0,1)),(-3,1,-1)))/6==1")),
   D(r"Cho $(P)$: $x+2y-z-1=0$ và điểm $A(2;1;-3)$. Gọi $H$ là hình chiếu vuông góc của $A$ trên $(P)$.",
     T(r"$d(A,(P))=\sqrt6$.", True, r"$\dfrac{|2+2+3-1|}{\sqrt6}=\sqrt6$.", "kc((2,1,-3),(1,2,-1,-1))==sqrt(6)"),
     T(r"$\V{AH}$ cùng phương với $(1;2;-1)$.", True, r"$AH\perp(P)$."),
     T(r"$H(3;3;-4)$.", False, r"$H(2+t;1+2t;-3-t)$; $(2+t)+2(1+2t)+(3+t)-1=0\Leftrightarrow t=-1$, $H(1;-1;-2)$.", "the(x+2*y-z-1,(3,3,-4))==0"),
     T(r"$OH=\sqrt6$.", True, r"$\sqrt{1+1+4}=\sqrt6$.", "the(x+2*y-z-1,(1,-1,-2))==0 and dai((1,-1,-2))==sqrt(6)")),
  ],
  sa=[
   S(r"Mặt phẳng $(P)$ đi qua $A(2;0;0)$, $B(0;4;0)$, $C(0;0;c)$ với $c > 0$ và $d(O,(P))=\dfrac43$. Tìm $c$.", 2, r"$(P)$: $\dfrac x2+\dfrac y4+\dfrac zc=1$ nên $\dfrac{1}{d^2}=\dfrac14+\dfrac1{16}+\dfrac1{c^2}=\dfrac9{16}$. Suy ra $\dfrac{1}{c^2}=\dfrac14$, $c=2$.", "2 if kc((0,0,0),(2,1,2,-4))==R(4,3) else 0"),
   S(r"Tính thể tích tứ diện $OABC$, biết $A$, $B$, $C$ là giao điểm của mặt phẳng $3x+2y+4z-12=0$ với ba trục tọa độ.", 12, r"$A(4;0;0)$, $B(0;6;0)$, $C(0;0;3)$. $V=\dfrac16\cdot4\cdot6\cdot3=12$.", "R(4*6*3,6)"),
   S(r"Cho $A(1;2;0)$, $B(3;0;2)$. Mặt phẳng trung trực của $AB$ cắt trục $Ox$ tại điểm có hoành độ bằng bao nhiêu?", 2, r"Trung điểm $I(2;1;1)$, $\vec n=(1;-1;1)$: $x-y+z-2=0$. Cho $y=z=0$ được $x=2$.", "solve(mpn((2,-2,2),(2,1,1)).subs({y:0,z:0}),x)[0]"),
   S(r"Có bao nhiêu số nguyên $m$ để khoảng cách từ $M(1;0;2)$ đến $(P)$: $2x+y-2z+m=0$ nhỏ hơn $2$?", 11, r"$\dfrac{|2-4+m|}{3} < 2\Leftrightarrow|m-2| < 6\Leftrightarrow-4 < m < 8$, có $11$ số nguyên.", "len([i for i in range(-50,50) if kc((1,0,2),(2,1,-2,i))<2])"),
  ],
  es=[
   L(r"Cho hai mặt phẳng $(P)$: $x-2y+2z-3=0$ và $(Q)$: $2x+y-2z+1=0$. Tìm điểm $M$ thuộc trục $Oz$ cách đều $(P)$ và $(Q)$.", r"$M(0;0;c)$: $\dfrac{|2c-3|}{3}=\dfrac{|-2c+1|}{3}$.<br>$2c-3=-2c+1\Leftrightarrow c=1$; $2c-3=2c-1$ vô nghiệm. Vậy $M(0;0;1)$.", "kc((0,0,1),(1,-2,2,-3))==kc((0,0,1),(2,1,-2,1))"),
   L(r"Viết phương trình mặt phẳng $(P)$ đi qua $M(1;2;3)$ và cắt các tia $Ox$, $Oy$, $Oz$ lần lượt tại $A$, $B$, $C$ sao cho $M$ là trọng tâm của tam giác $ABC$.", r"$A(a;0;0)$, $B(0;b;0)$, $C(0;0;c)$. Trọng tâm $\left(\dfrac a3;\dfrac b3;\dfrac c3\right)=(1;2;3)$ nên $a=3$, $b=6$, $c=9$.<br>$(P)$: $\dfrac x3+\dfrac y6+\dfrac z9=1\Leftrightarrow6x+3y+2z-18=0$.", "mp3((3,0,0),(0,6,0),(0,0,9))==pt(6*x+3*y+2*z-18)"),
   L(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $2$, $SA\perp(ABCD)$, $SA=4$. Bằng phương pháp tọa độ, tính khoảng cách từ $A$ đến mặt phẳng $(SBD)$.", r"Chọn $A(0;0;0)$, $B(2;0;0)$, $D(0;2;0)$, $S(0;0;4)$.<br>$(SBD)$: $\dfrac x2+\dfrac y2+\dfrac z4=1\Leftrightarrow2x+2y+z-4=0$.<br>$d(A,(SBD))=\dfrac{4}{\sqrt{4+4+1}}=\dfrac43$.", "kc((0,0,0),(2,2,1,-4))==R(4,3)"),
  ]),
 bo("toan12-bai14-vd", "Bài tập vận dụng", "Nâng cao", 50,
  mc=[
   C(r"Mômen của lực $\vec F$ đặt tại $P$ đối với điểm $O$ là $\vec M=[\V{OP},\vec F]$. Cho $P(0{,}3;0{,}4;0)$ (đơn vị mét), $\vec F=(0;0;-50)$ (N). Độ lớn của mômen lực bằng", ["$25$ N·m", "$15$ N·m", "$35$ N·m", "$20$ N·m"], r"$\vec M=(-20;15;0)$, $|\vec M|=\sqrt{400+225}=25$ (N·m).", "dai(ch((R(3,10),R(4,10),0),(0,0,-50)))"),
   C(r"Trong một bản thiết kế (đơn vị mét), mặt sàn là mặt phẳng $(P)$: $x+2y-2z+3=0$, trần nhà song song với sàn và đi qua điểm $A(1;1;-3)$. Khoảng cách từ sàn đến trần bằng", ["$4$ m", "$12$ m", "$3$ m", "$2$ m"], r"Khoảng cách giữa hai mặt phẳng song song bằng $d(A,(P))=\dfrac{|1+2+6+3|}{3}=4$ (m).", "kc((1,1,-3),(1,2,-2,3))"),
   C(r"Cho $A(1;0;0)$, $B(0;2;0)$, $C(0;0;3)$ và $D(1;2;m)$. Bốn điểm $A$, $B$, $C$, $D$ cùng thuộc một mặt phẳng khi $m$ bằng", ["$-3$", "$3$", "$0$", "$-6$"], r"$(ABC)$: $\dfrac x1+\dfrac y2+\dfrac z3=1$. Thay tọa độ $D$: $1+1+\dfrac m3=1\Leftrightarrow m=-3$.", "solve(1+1+m/3-1,m)[0]"),
   C(r"Cho hai điểm $A(1;0;2)$, $B(3;2;6)$ và mặt phẳng $(P)$: $x+y+z-20=0$. Nhận xét nào đúng?", ["$A$ và $B$ nằm cùng phía đối với $(P)$", "$A$ và $B$ nằm khác phía đối với $(P)$", "$A$ thuộc $(P)$", "$AB$ song song với $(P)$"], r"Thay vào vế trái: $A$ cho $-17$, $B$ cho $-9$, cùng dấu nên cùng phía. $\V{AB}\cdot\vec n=8\ne0$ nên $AB$ không song song với $(P)$.", "the(x+y+z-20,(1,0,2))*the(x+y+z-20,(3,2,6))>0"),
   C(r"Một tấm pin mặt trời phẳng có vectơ pháp tuyến $\vec n=(0;-3;4)$, mặt đất là mặt phẳng $(Oxy)$. Mép dưới tấm pin nằm ngay phía trên trục $Ox$, song song với $Ox$ và cách mặt đất $1$ m. Phương trình mặt phẳng chứa tấm pin là", ["$3y-4z+4=0$", "$3y-4z-4=0$", "$3y-4z=0$", "$4y-3z+3=0$"], r"Tấm pin đi qua $(0;0;1)$: $-3y+4(z-1)=0\Leftrightarrow3y-4z+4=0$.", "mpn((0,-3,4),(0,0,1))"),
   C(r"Cho tứ diện $OABC$ có $OA$, $OB$, $OC$ đôi một vuông góc, $OA=1$, $OB=2$, $OC=2$. Khoảng cách từ $O$ đến $(ABC)$ bằng", [r"$\dfrac{\sqrt6}{3}$", r"$\dfrac{2}{3}$", r"$\dfrac{\sqrt6}{2}$", r"$\sqrt6$"], r"$(ABC)$: $x+\dfrac y2+\dfrac z2=1\Leftrightarrow2x+y+z-2=0$, $d=\dfrac{2}{\sqrt6}=\dfrac{\sqrt6}{3}$.", "kc((0,0,0),(2,1,1,-2))"),
  ],
  tf=[
   D(r"Trong một bản vẽ 3D (đơn vị mét, mặt đất là $(Oxy)$), ngôi nhà có một mặt mái chứa ba điểm $A(0;0;5)$, $B(8;0;5)$, $C(0;-4;3)$.",
     T(r"Mặt phẳng mái có phương trình $y-2z+10=0$.", True, r"$[\V{AB},\V{AC}]=(0;16;-32)$, chọn $(0;1;-2)$: $y-2(z-5)=0$.", "mp3((0,0,5),(8,0,5),(0,-4,3))==pt(y-2*z+10)"),
     T(r"Điểm $D(8;-4;3)$ thuộc mặt phẳng mái.", True, r"$-4-6+10=0$.", "the(y-2*z+10,(8,-4,3))==0"),
     T(r"Mặt phẳng mái vuông góc với mặt đất.", False, r"$(0;1;-2)\cdot(0;0;1)=-2\ne0$."),
     T(r"Phần mái hình chữ nhật $ABDC$ có diện tích $16\sqrt5$ m².", True, r"$AB=8$, $AC=\sqrt{16+4}=2\sqrt5$, $S=16\sqrt5$.", "8*dai((0,-4,-2))==16*sqrt(5)")),
   D(r"Cho $A(1;-1;2)$, $B(3;1;0)$ và mặt phẳng $(P)$: $x+y+z-8=0$.",
     T(r"$A$ và $B$ cùng phía đối với $(P)$.", True, r"Hai giá trị là $-6$ và $-4$, cùng dấu."),
     T(r"$AB$ song song với $(P)$.", False, r"$\V{AB}\cdot\vec n=2+2-2=2\ne0$.", "vh((2,2,-2),(1,1,1))==0"),
     T(r"Điểm đối xứng với $A$ qua $(P)$ là $A'(5;3;6)$.", True, r"Hình chiếu $H=A+2(1;1;1)=(3;1;4)\in(P)$, $A'=2H-A=(5;3;6)$.", "the(x+y+z-8,(3,1,4))==0 and tuple(2*i-j for i,j in zip((3,1,4),(1,-1,2)))==(5,3,6)"),
     T(r"Trung điểm của đoạn $AB$ thuộc $(P)$.", False, r"Trung điểm là $(2;0;1)$, thay vào vế trái được $2+0+1-8=-5\ne0$.", "the(x+y+z-8,(2,0,1))==0")),
  ],
  sa=[
   S(r"Một camera đặt tại $C(2;1;6)$ trong nhà xưởng (đơn vị mét). Băng chuyền nằm trên mặt phẳng nghiêng $2x+2y-z+12=0$. Tính khoảng cách từ camera đến mặt phẳng băng chuyền (mét).", 4, r"$\dfrac{|4+2-6+12|}{3}=4$.", "kc((2,1,6),(2,2,-1,12))", "m"),
   S(r"Một khối đá hình tứ diện có các đỉnh $A(0;0;0)$, $B(4;0;0)$, $C(1;3;0)$, $D(1;1;5)$ (đơn vị dm). Tính thể tích khối đá (dm³).", 10, r"$S_{ABC}=\dfrac12\cdot4\cdot3=6$, chiều cao $5$. $V=\dfrac13\cdot6\cdot5=10$.", "Abs(vh(ch((4,0,0),(1,3,0)),(1,1,5)))/6", "dm³"),
   S(r"Một người vặn đai ốc tại $O$ bằng cờ lê, đặt lực $\vec F=(0;0;-80)$ (N) tại điểm $P(0;0{,}25;0)$ (đơn vị mét). Tính độ lớn của mômen lực $\vec M=[\V{OP},\vec F]$ (N·m).", 20, r"$\vec M=\big(0{,}25\cdot(-80);0;0\big)=(-20;0;0)$ nên $|\vec M|=20$ (N·m).", "dai(ch((0,R(1,4),0),(0,0,-80)))", "N·m"),
  ],
  es=[
   L(r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Gọi $M$, $N$ lần lượt là trung điểm của $BB'$, $CD$. Bằng phương pháp tọa độ, tính khoảng cách từ $A$ đến mặt phẳng $(A'MN)$.", r"Chọn gốc $A$, $B(a;0;0)$, $D(0;a;0)$, $A'(0;0;a)$; $M\left(a;0;\dfrac a2\right)$, $N\left(\dfrac a2;a;0\right)$. Cho $a=2$ để tính: $A'(0;0;2)$, $M(2;0;1)$, $N(1;2;0)$.<br>$\V{A'M}=(2;0;-1)$, $\V{A'N}=(1;2;-2)$, $\vec n=(2;3;4)$.<br>$(A'MN)$: $2x+3y+4z-8=0$, $d(A)=\dfrac{8}{\sqrt{29}}$ khi $a=2$.<br>Vậy với cạnh $a$: $d=\dfrac{4a}{\sqrt{29}}=\dfrac{4a\sqrt{29}}{29}$.", "[ch((2,0,-1),(1,2,-2))==(2,3,4), kc((0,0,0),(2,3,4,-8))==8/sqrt(29)]"),
   L(r"Một sân khấu có mặt sàn là $(Oxy)$, đơn vị mét. Một tấm phông phẳng căng qua ba điểm $A(0;6;0)$, $B(8;6;0)$, $C(0;8;4)$.<br>a) Viết phương trình mặt phẳng chứa tấm phông.<br>b) Đèn chiếu đặt tại $D(4;0;3)$. Tính khoảng cách từ đèn đến tấm phông (làm tròn đến hàng phần mười).", r"a) $\V{AB}=(8;0;0)$, $\V{AC}=(0;2;4)$, $[\V{AB},\V{AC}]=(0;-32;16)$, chọn $\vec n=(0;2;-1)$. Phương trình $2(y-6)-z=0\Leftrightarrow2y-z-12=0$.<br>b) $d=\dfrac{|0-3-12|}{\sqrt5}=3\sqrt5\approx6{,}7$ (m).", "[mp3((0,6,0),(8,6,0),(0,8,4))==pt(2*y-z-12), kc((4,0,3),(0,2,-1,-12))==3*sqrt(5)]"),
  ]),
]
