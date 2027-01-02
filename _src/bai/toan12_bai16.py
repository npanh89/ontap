# Toan 12 (KNTT, tap 2) - Bai 16. Cong thuc tinh goc trong khong gian
from soan12 import *
from hinh import khoi
KEY = "toan12-bai16"
CHOP = khoi({"A": (0, 0), "B": (-1, -1.1), "C": (1.9, -1.1), "D": (2.9, 0), "S": (0, 2.4)}, "S-B S-C S-D B-C C-D", "S-A A-B A-D A-C", {"A": "tr", "B": "bl", "C": "br", "D": "r", "S": "t"})
PHIEU = [
 chon("dd", "Hoạt động 1. Góc giữa hai đường thẳng", r"Cho $\Delta_1$ có vectơ chỉ phương $\vec u=(1;1;0)$ và $\Delta_2$ có vectơ chỉ phương $\vec v=(-1;0;1)$.",
  r"""a) $\vec u\cdot\vec v=$ [[−1|0|1]], $|\vec u|=|\vec v|=$ [[√2|2|1]]
b) $\cos(\vec u,\vec v)=$ [[−1/2|1/2|−1]] nên góc giữa hai <b>vectơ</b> là [[120°|60°|150°]]
c) Góc giữa hai <b>đường thẳng</b> không vượt quá [[90°|180°|60°]], vậy $(\Delta_1,\Delta_2)=$ [[60°|120°|30°]]""",
  r"Ghi nhớ: $\cos(\Delta_1,\Delta_2)=|\cos(\vec u,\vec v)|=\dfrac{|\vec u\cdot\vec v|}{|\vec u|\cdot|\vec v|}$. Dấu giá trị tuyệt đối giúp ta luôn được góc từ $0^\circ$ đến $90^\circ$.", P1),
 chon("dm", "Hoạt động 2. Góc giữa đường thẳng và mặt phẳng", r"Cho $\Delta$ có vectơ chỉ phương $\vec u=(1;0;1)$ và $(P)$: $x-y+2=0$ có vectơ pháp tuyến $\vec n=(1;-1;0)$.",
  r"""a) Góc giữa $\Delta$ và $(P)$ và góc giữa $\Delta$ với pháp tuyến của $(P)$ là hai góc [[phụ nhau|bù nhau|bằng nhau]], vì vậy công thức dùng hàm [[sin|cos|tan]].
b) $|\vec u\cdot\vec n|=$ [[1|0|2]], $|\vec u|\cdot|\vec n|=$ [[2|√2|4]]
c) $\sin(\Delta,(P))=$ [[1/2|√2/2|√3/2]] nên $(\Delta,(P))=$ [[30°|60°|45°]]""",
  r"Ghi nhớ: $\sin(\Delta,(P))=\dfrac{|\vec u\cdot\vec n|}{|\vec u|\cdot|\vec n|}$. Đây là công thức duy nhất trong bài dùng $\sin$."),
 chon("mm", "Hoạt động 3. Góc giữa hai mặt phẳng", r"Cho $(P)$: $x+2y+2z-1=0$ và $(Q)$: $x+y=0$.",
  r"""a) $\vec n_P=$ [[(1; 2; 2)|(1; 2; −1)|(2; 2; 1)]], $\vec n_Q=$ [[(1; 1; 0)|(1; 1; 1)|(0; 1; 1)]]
b) $\cos((P),(Q))=\dfrac{|1+2+0|}{3\cdot\sqrt2}=$ [[√2/2|1/2|√3/2]]
c) Góc giữa $(P)$ và $(Q)$ bằng [[45°|60°|30°]]""",
  r"Ghi nhớ: $\cos((P),(Q))=\dfrac{|\vec n_P\cdot\vec n_Q|}{|\vec n_P|\cdot|\vec n_Q|}$."),
 chon("hc", "Hoạt động 4. Gắn hệ tọa độ vào hình chóp", r"Hình chóp $S.ABCD$ có đáy là hình vuông cạnh $1$, $SA\perp(ABCD)$, $SA=\sqrt2$. Chọn gốc $A$, các tia $Ox$, $Oy$, $Oz$ lần lượt chứa $B$, $D$, $S$." + CHOP,
  r"""a) $C$ có tọa độ [[(1; 1; 0)|(1; 0; 1)|(0; 1; 1)]], $S$ có tọa độ [[(0; 0; √2)|(√2; 0; 0)|(0; √2; 0)]]
b) $\V{SC}=$ [[(1; 1; −√2)|(1; 1; √2)|(−1; 1; √2)]], độ dài bằng [[2|√2|4]]
c) $(ABCD)$ trùng với $(Oxy)$ nên có vectơ pháp tuyến [[(0; 0; 1)|(1; 0; 0)|(1; 1; 0)]]
d) $\sin(SC,(ABCD))=$ [[√2/2|1/2|√3/2]] nên góc giữa $SC$ và đáy bằng [[45°|30°|60°]]"""),
 viet("b1", "Bài 1. Tính góc", r"Tính góc (làm tròn đến độ nếu cần):<br>a) giữa $\Delta_1$: $\CT{x}{2}{y-1}{1}{z}{-2}$ và $\Delta_2$: $\TS{1+t}{t}{3}$;<br>b) giữa $\Delta_1$ và mặt phẳng $(Oxy)$;<br>c) giữa $(P)$: $2x-y+2z=0$ và $(Oyz)$.",
  r"a) $\cos=\dfrac{|2+1+0|}{3\sqrt2}=\dfrac{\sqrt2}{2}$, góc bằng $45^\circ$.<br>b) $\sin=\dfrac{|-2|}{3\cdot1}=\dfrac23$, góc $\approx42^\circ$.<br>c) $\cos=\dfrac{|2|}{3\cdot1}=\dfrac23$, góc $\approx48^\circ$.", P2),
 viet("b2", "Bài 2. Góc trong hình lập phương", r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $1$. Chọn hệ trục thích hợp, tính:<br>a) góc giữa hai đường thẳng $AC$ và $BC'$;<br>b) góc giữa $AC'$ và mặt phẳng $(ABCD)$ (làm tròn đến độ).",
  r"Chọn $A(0;0;0)$, $B(1;0;0)$, $D(0;1;0)$, $A'(0;0;1)$; $C(1;1;0)$, $C'(1;1;1)$.<br>a) $\V{AC}=(1;1;0)$, $\V{BC'}=(0;1;1)$: $\cos=\dfrac{1}{\sqrt2\cdot\sqrt2}=\dfrac12$, góc bằng $60^\circ$.<br>b) $\V{AC'}=(1;1;1)$, $\vec n=(0;0;1)$: $\sin=\dfrac{1}{\sqrt3}$, góc $\approx35^\circ$."),
 viet("vd", "Bài 3. Dốc cho xe lăn", r"Một đường dốc cho xe lăn là mặt phẳng đi qua $A(0;0;0)$, $B(0;2;0)$, $C(6;0;0{,}5)$ (đơn vị mét, mặt đất là $(Oxy)$). Theo quy định của trường, độ nghiêng của dốc so với mặt đất không quá $5^\circ$. Đường dốc này có đạt yêu cầu không?",
  r"$\V{AB}=(0;2;0)$, $\V{AC}=(6;0;0{,}5)$, $[\V{AB},\V{AC}]=(1;0;-12)$.<br>$\cos\alpha=\dfrac{|-12|}{\sqrt{1+144}}=\dfrac{12}{\sqrt{145}}\approx0{,}9965\Rightarrow\alpha\approx4{,}8^\circ$.<br>Vì $4{,}8^\circ < 5^\circ$ nên đường dốc đạt yêu cầu.", P3),
]
BAI_TAP = [
 bo("toan12-bai16-cb", "Bài tập cơ bản", "Cơ bản", 40,
  mc=[
   C(r"Hai đường thẳng có vectơ chỉ phương $\vec u$, $\vec v$. Côsin góc giữa hai đường thẳng bằng", [r"$\dfrac{|\vec u\cdot\vec v|}{|\vec u|\cdot|\vec v|}$", r"$\dfrac{\vec u\cdot\vec v}{|\vec u|\cdot|\vec v|}$", r"$\dfrac{|\vec u\cdot\vec v|}{|\vec u|+|\vec v|}$", r"$|\vec u\cdot\vec v|$"], r"Góc giữa hai đường thẳng từ $0^\circ$ đến $90^\circ$ nên côsin không âm."),
   C(r"Đường thẳng $\Delta$ có vectơ chỉ phương $\vec u$, mặt phẳng $(P)$ có vectơ pháp tuyến $\vec n$. Biểu thức $\dfrac{|\vec u\cdot\vec n|}{|\vec u|\cdot|\vec n|}$ bằng", [r"$\sin(\Delta,(P))$", r"$\cos(\Delta,(P))$", r"$\tan(\Delta,(P))$", r"$\cos(\vec u,\vec n)$"], r"Góc giữa $\Delta$ và $(P)$ phụ với góc giữa $\Delta$ và pháp tuyến."),
   C(r"Góc giữa hai đường thẳng có vectơ chỉ phương $(1;0;1)$ và $(0;1;1)$ bằng", [r"$60^\circ$", r"$30^\circ$", r"$45^\circ$", r"$120^\circ$"], r"$\cos=\dfrac{1}{\sqrt2\cdot\sqrt2}=\dfrac12$.", "cosv((1,0,1),(0,1,1))==R(1,2)"),
   C(r"Góc giữa hai đường thẳng có vectơ chỉ phương $(1;-2;2)$ và $(2;2;1)$ bằng", [r"$90^\circ$", r"$0^\circ$", r"$60^\circ$", r"$45^\circ$"], r"$2-4+2=0$.", "vh((1,-2,2),(2,2,1))==0"),
   C(r"Góc giữa đường thẳng $\TS{t}{1}{2+t}$ và mặt phẳng $(Oxy)$ bằng", [r"$45^\circ$", r"$30^\circ$", r"$60^\circ$", r"$90^\circ$"], r"$\vec u=(1;0;1)$, $\vec k=(0;0;1)$: $\sin=\dfrac{1}{\sqrt2}$.", "cosv((1,0,1),(0,0,1))==sqrt(2)/2"),
   C(r"Góc giữa hai mặt phẳng $x+y=0$ và $y+z-1=0$ bằng", [r"$60^\circ$", r"$45^\circ$", r"$30^\circ$", r"$90^\circ$"], r"$\cos=\dfrac{1}{\sqrt2\cdot\sqrt2}=\dfrac12$.", "cosv((1,1,0),(0,1,1))==R(1,2)"),
   C(r"Góc giữa trục $Ox$ và mặt phẳng $(Oyz)$ bằng", [r"$90^\circ$", r"$0^\circ$", r"$45^\circ$", r"$60^\circ$"], r"Trục $Ox$ vuông góc với mặt phẳng $(Oyz)$."),
   C(r"Côsin góc giữa hai mặt phẳng $(P)$: $2x-y+2z+1=0$ và $(Q)$: $x+2y-2z=0$ bằng", [r"$\dfrac49$", r"$-\dfrac49$", r"$\dfrac89$", r"$\dfrac23$"], r"$\dfrac{|2-2-4|}{3\cdot3}=\dfrac49$.", "Abs(cosv((2,-1,2),(1,2,-2)))"),
   C(r"Sin góc giữa đường thẳng có vectơ chỉ phương $(2;1;2)$ và mặt phẳng $x+2y-2z+3=0$ bằng", ["$0$", r"$\dfrac89$", r"$\dfrac49$", "$1$"], r"$2+2-4=0$ nên đường thẳng song song hoặc nằm trong mặt phẳng.", "Abs(cosv((2,1,2),(1,2,-2)))"),
   C(r"Cho $(P)$: $x+y+z=0$. Mặt phẳng nào tạo với $(P)$ một góc $90^\circ$?", ["$x+y-2z+1=0$", "$x+y+z-1=0$", "$x-y+z=0$", "$2x+y=0$"], r"$1+1-2=0$.", "vh((1,1,1),(1,1,-2))==0"),
   C(r"Hình lập phương $ABCD.A'B'C'D'$. Góc giữa $AB'$ và $BC'$ bằng", [r"$60^\circ$", r"$90^\circ$", r"$45^\circ$", r"$30^\circ$"], r"Cạnh $1$, gốc $A$: $\V{AB'}=(1;0;1)$, $\V{BC'}=(0;1;1)$, $\cos=\dfrac12$.", "cosv((1,0,1),(0,1,1))==R(1,2)"),
   C(r"Hai mặt phẳng song song có góc bằng", [r"$0^\circ$", r"$90^\circ$", r"$180^\circ$", "không xác định"], r"Hai vectơ pháp tuyến cùng phương, $\cos=1$."),
  ],
  tf=[
   D(r"Cho $\Delta_1$ có vectơ chỉ phương $\vec u=(1;2;2)$, $\Delta_2$ có vectơ chỉ phương $\vec v=(-2;1;2)$.",
     T(r"$|\vec u|=|\vec v|=3$.", True, r"$1+4+4=4+1+4=9$."),
     T(r"$\vec u\cdot\vec v=4$.", True, r"$-2+2+4=4$.", "vh((1,2,2),(-2,1,2))==4"),
     T(r"$\cos(\Delta_1,\Delta_2)=\dfrac49$.", True, r"$\dfrac{4}{3\cdot3}$."),
     T(r"Góc giữa hai đường thẳng nhỏ hơn $60^\circ$.", False, r"$\dfrac49 < \dfrac12$ nên góc lớn hơn $60^\circ$ (khoảng $63{,}6^\circ$).", "goc(R(4,9))<60")),
   D(r"Cho $d$: $\TS{1+t}{2-t}{2t}$ và $(P)$: $x+y+2z-1=0$.",
     T(r"$\vec u=(1;-1;2)$ là một vectơ chỉ phương của $d$.", True, r"Đọc từ hệ số của $t$."),
     T(r"$\cos(d,(P))=\dfrac23$.", False, r"$\dfrac{|1-1+4|}{\sqrt6\cdot\sqrt6}=\dfrac23$ là $\sin$ của góc, không phải $\cos$."),
     T(r"Góc giữa $d$ và $(P)$ xấp xỉ $42^\circ$.", True, r"$\sin\alpha=\dfrac23\Rightarrow\alpha\approx41{,}8^\circ$.", "gan(90-goc(R(2,3)),42)"),
     T(r"Góc giữa $d$ và pháp tuyến của $(P)$ xấp xỉ $48^\circ$.", True, r"Phụ với góc trên.", "gan(goc(R(2,3)),48)")),
   D(r"Cho hai mặt phẳng $(P)$: $x-z+3=0$ và $(Q)$: $y-z=0$.",
     T(r"$(P)$ có vectơ pháp tuyến $(1;0;-1)$.", True, r"Hệ số của $y$ bằng $0$."),
     T(r"Góc giữa $(P)$ và $(Q)$ bằng $60^\circ$.", True, r"$\cos=\dfrac{1}{\sqrt2\cdot\sqrt2}=\dfrac12$.", "cosv((1,0,-1),(0,1,-1))==R(1,2)"),
     T(r"Góc giữa $(P)$ và $(Oxy)$ bằng $30^\circ$.", False, r"$\cos=\dfrac{1}{\sqrt2}$ nên góc bằng $45^\circ$."),
     T(r"$(P)$ vuông góc với $(Oxz)$.", True, r"$(1;0;-1)\cdot(0;1;0)=0$.")),
  ],
  sa=[
   S(r"Tính góc (độ) giữa hai đường thẳng có vectơ chỉ phương $(1;1;0)$ và $(1;0;0)$.", 45, r"$\cos=\dfrac{1}{\sqrt2}$.", "round(goc(cosv((1,1,0),(1,0,0))),6)", "độ"),
   S(r"Tính góc (độ) giữa đường thẳng có vectơ chỉ phương $(1;1;\sqrt2)$ và mặt phẳng $(Oxz)$.", 30, r"$\sin=\dfrac{1}{2}$.", "round(90-goc(cosv((1,1,sqrt(2)),(0,1,0))),6)", "độ"),
   S(r"Góc giữa hai mặt phẳng $x+2y-2z=0$ và $2x+y+2z-5=0$ bằng bao nhiêu độ?", 90, r"$2+2-4=0$.", "round(goc(cosv((1,2,-2),(2,1,2))),6)", "độ"),
   S(r"Tính góc giữa đường thẳng $AB$ và mặt phẳng $(Oxy)$, biết $A(0;0;0)$, $B(3;4;5)$ (độ).", 45, r"$\sin=\dfrac{5}{\sqrt{50}}=\dfrac{\sqrt2}{2}$.", "round(90-goc(cosv((3,4,5),(0,0,1))),6)", "độ"),
  ],
  es=[
   L(r"Tính góc giữa hai đường thẳng $d_1$: $\CT{x-1}{1}{y}{-1}{z+2}{1}$ và $d_2$: $\TS{2+t}{t}{1+t}$ (làm tròn đến độ).", r"$\vec u_1=(1;-1;1)$, $\vec u_2=(1;1;1)$. $\cos=\dfrac{|1-1+1|}{\sqrt3\cdot\sqrt3}=\dfrac13$, góc $\approx71^\circ$.", "gan(goc(cosv((1,-1,1),(1,1,1))),71)"),
   L(r"Cho tam giác $ABC$ với $A(1;0;0)$, $B(0;1;0)$, $C(0;0;1)$. Tính góc giữa mặt phẳng $(ABC)$ và mặt phẳng $(Oxy)$ (làm tròn đến độ).", r"$(ABC)$: $x+y+z-1=0$. $\cos=\dfrac{1}{\sqrt3}$, góc $\approx55^\circ$.", "gan(goc(1/sqrt(3)),55)"),
   L(r"Tìm $m$ để góc giữa hai mặt phẳng $(P)$: $x+my+1=0$ và $(Q)$: $x-2=0$ bằng $60^\circ$.", r"$\dfrac{1}{\sqrt{1+m^2}}=\dfrac12\Leftrightarrow m^2=3\Leftrightarrow m=\pm\sqrt3$.", "1/sqrt(1+3)==R(1,2)"),
  ]),
 bo("toan12-bai16-lt", "Bài tập luyện thêm", "Vừa", 45,
  mc=[
   C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, $SA=a$. Góc giữa $SB$ và $CD$ bằng" + CHOP, [r"$45^\circ$", r"$60^\circ$", r"$30^\circ$", r"$90^\circ$"], r"$CD\parallel AB$ nên góc cần tìm là $(SB,AB)=45^\circ$. Kiểm tra bằng tọa độ: $(1;0;-1)$ và $(1;0;0)$.", "cosv((1,0,-1),(1,0,0))==sqrt(2)/2"),
   C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $1$, $SA\perp(ABCD)$, $SA=1$. Góc giữa hai mặt phẳng $(SBC)$ và $(SCD)$ bằng", [r"$60^\circ$", r"$90^\circ$", r"$45^\circ$", r"$120^\circ$"], r"$B(1;0;0)$, $C(1;1;0)$, $D(0;1;0)$, $S(0;0;1)$: $\vec n_1=(1;0;1)$, $\vec n_2=(0;1;1)$, $\cos=\dfrac12$.", "cosv(ch((1,0,-1),(0,1,0)),ch((0,1,-1),(1,0,0)))**2==R(1,4)"),
   C(r"Hình lập phương $ABCD.A'B'C'D'$. Côsin góc giữa hai mặt phẳng $(A'BD)$ và $(ABCD)$ bằng", [r"$\dfrac{\sqrt3}{3}$", r"$\dfrac{\sqrt2}{2}$", r"$\dfrac12$", r"$\dfrac{\sqrt6}{3}$"], r"$\vec n_1=(1;1;1)$, $\vec n_2=(0;0;1)$.", "cosv((1,1,1),(0,0,1))"),
   C(r"Góc giữa $d$: $\TS{t}{mt}{1}$ và trục $Ox$ bằng $45^\circ$ khi", [r"$m=\pm1$", r"$m=\pm\sqrt3$", "$m=0$", "$m=2$"], r"$\dfrac{1}{\sqrt{1+m^2}}=\dfrac{\sqrt2}{2}\Leftrightarrow m^2=1$.", "set(solve(2-1-m**2,m))=={1,-1}"),
   C(r"Cho $A(1;1;1)$, $B(2;3;3)$, $C(3;-1;2)$. Góc giữa hai đường thẳng $AB$ và $AC$ là", [r"$90^\circ$", r"$60^\circ$", r"$45^\circ$", r"$30^\circ$"], r"$\V{AB}=(1;2;2)$, $\V{AC}=(2;-2;1)$, tích vô hướng $2-4+2=0$.", "vh((1,2,2),(2,-2,1))==0"),
   C(r"Mặt phẳng $(P)$ chứa trục $Oz$ và tạo với mặt phẳng $(Oxz)$ góc $30^\circ$. Một phương trình của $(P)$ là", [r"$x-\sqrt3y=0$", r"$\sqrt3x-y=0$", "$x-y=0$", r"$x-2y=0$"], r"$\vec n=(1;-\sqrt3;0)$, $\vec j=(0;1;0)$: $\cos=\dfrac{\sqrt3}{2}$.", "Abs(cosv((1,-sqrt(3),0),(0,1,0)))==sqrt(3)/2"),
   C(r"Sin góc giữa đường chéo $AC'$ của hình lập phương và mặt phẳng $(A'B'CD)$ bằng", [r"$\dfrac{\sqrt6}{3}$", r"$\dfrac{\sqrt3}{3}$", r"$\dfrac{\sqrt2}{2}$", "$1$"], r"$D(0;1;0)$, $A'(0;0;1)$, $\V{DC}=(1;0;0)$, $\V{DA'}=(0;-1;1)$, $\vec n=(0;1;1)$ (sai khác dấu). $\V{AC'}=(1;1;1)$: $\sin=\dfrac{2}{\sqrt3\cdot\sqrt2}=\dfrac{\sqrt6}{3}$.", "Abs(cosv((1,1,1),ch((1,0,0),(0,-1,1))))"),
   C(r"Hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB=3$, $AD=4$, $AA'=5$. Góc giữa $AC'$ và đáy $(ABCD)$ bằng", [r"$45^\circ$", r"$30^\circ$", r"$60^\circ$", r"$53^\circ$"], r"$\V{AC'}=(3;4;5)$: $\sin=\dfrac{5}{5\sqrt2}=\dfrac{\sqrt2}{2}$.", "cosv((3,4,5),(0,0,1))==sqrt(2)/2"),
  ],
  tf=[
   D(r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật, $AB=2$, $AD=1$, $SA\perp(ABCD)$, $SA=2$. Chọn gốc $A$, tia $Ox$ chứa $B$, tia $Oy$ chứa $D$, tia $Oz$ chứa $S$." + CHOP,
     T(r"$C(2;1;0)$ và $S(0;0;2)$.", True, r"$AB=2$, $AD=1$, $SA=2$."),
     T(r"$SC=3$.", True, r"$\V{SC}=(2;1;-2)$.", "dai((2,1,-2))==3"),
     T(r"$\cos(SC,BD)=\dfrac{\sqrt5}{5}$.", True, r"$\V{BD}=(-2;1;0)$: $\dfrac{|-4+1|}{3\sqrt5}=\dfrac{\sqrt5}{5}$.", "simplify(Abs(cosv((2,1,-2),(-2,1,0)))-sqrt(5)/5)==0"),
     T(r"$\sin(SC,(SAB))=\dfrac23$.", False, r"$(SAB)$ có vectơ pháp tuyến $(0;1;0)$: $\sin=\dfrac13$.", "Abs(cosv((2,1,-2),(0,1,0)))==R(2,3)")),
   D(r"Cho $d$: $\TS{1+2t}{-t}{2+2t}$ và $(P)$: $2x-y+2z+6=0$.",
     T(r"$d$ vuông góc với $(P)$.", True, r"$\vec u=\vec n=(2;-1;2)$."),
     T(r"Góc giữa $d$ và $(P)$ bằng $0^\circ$.", False, r"Đường thẳng vuông góc với mặt phẳng thì góc bằng $90^\circ$."),
     T(r"Góc giữa $d$ và $(Oxz)$ lớn hơn $15^\circ$.", True, r"$\sin=\dfrac13$, góc $\approx19{,}5^\circ$.", "90-goc(R(1,3))>15"),
     T(r"Góc giữa $(P)$ và $(Oxz)$ xấp xỉ $71^\circ$.", True, r"$\cos=\dfrac13$.", "gan(goc(R(1,3)),71)")),
  ],
  sa=[
   S(r"Hình chóp tứ giác đều $S.ABCD$ có cạnh đáy $2$, chiều cao $1$. Góc giữa mặt bên $(SAB)$ và mặt đáy bằng bao nhiêu độ?", 45, r"Gốc tại tâm đáy, $A(1;-1;0)$, $B(1;1;0)$, $S(0;0;1)$: $\vec n=(1;0;1)$, $\cos=\dfrac{1}{\sqrt2}$.", "round(goc(cosv(ch((0,2,0),(-1,1,1)),(0,0,1))),6)", "độ"),
   S(r"Lăng trụ đứng $ABC.A'B'C'$ có đáy là tam giác vuông cân tại $A$, $AB=AC=1$, $AA'=\sqrt2$. Góc giữa $BC'$ và mặt phẳng $(ABC)$ bằng bao nhiêu độ?", 45, r"$B(1;0;0)$, $C'(0;1;\sqrt2)$, $\V{BC'}=(-1;1;\sqrt2)$: $\sin=\dfrac{\sqrt2}{2}$.", "round(90-goc(cosv((-1,1,sqrt(2)),(0,0,1))),6)", "độ"),
   S(r"Tứ diện $OABC$ có $OA=OB=OC=1$, đôi một vuông góc. Gọi $M$ là trung điểm $BC$. Góc giữa $AB$ và $OM$ bằng bao nhiêu độ?", 60, r"$\V{AB}=(-1;1;0)$, $\V{OM}=\left(0;\dfrac12;\dfrac12\right)$: $\cos=\dfrac12$.", "round(goc(cosv((-1,1,0),(0,1,1))),6)", "độ"),
  ],
  es=[
   L(r"Cho hình chóp $S.ABC$ có đáy là tam giác vuông tại $B$, $AB=1$, $BC=\sqrt3$, $SA\perp(ABC)$, $SA=1$. Tính góc giữa:<br>a) $SC$ và $AB$ (làm tròn đến độ);<br>b) hai mặt phẳng $(SBC)$ và $(ABC)$.", r"Chọn gốc $B$, $A(1;0;0)$, $C(0;\sqrt3;0)$, $S(1;0;1)$.<br>a) $\V{SC}=(-1;\sqrt3;-1)$, $\V{AB}=(-1;0;0)$: $\cos=\dfrac{1}{\sqrt5}$, góc $\approx63^\circ$.<br>b) $\V{BS}=(1;0;1)$, $\V{BC}=(0;\sqrt3;0)$, $\vec n=(-\sqrt3;0;\sqrt3)$, chọn $(-1;0;1)$: $\cos=\dfrac{1}{\sqrt2}$, góc bằng $45^\circ$.", "[gan(goc(1/sqrt(5)),63), cosv((-1,0,1),(0,0,1))==sqrt(2)/2]"),
   L(r"Một mái che phẳng đặt trên đầu ba cột thẳng đứng. Chân ba cột là $O(0;0;0)$, $A(6;0;0)$, $B(0;8;0)$ (đơn vị mét, mặt đất là $(Oxy)$), chiều cao ba cột lần lượt là $8$ m, $6$ m, $4$ m. Tính góc giữa mái che và mặt đất (làm tròn đến độ).", r"Ba đầu cột: $O'(0;0;8)$, $A'(6;0;6)$, $B'(0;8;4)$. $\V{O'A'}=(6;0;-2)$, $\V{O'B'}=(0;8;-4)$.<br>$[\V{O'A'},\V{O'B'}]=(16;24;48)$, chọn $\vec n=(2;3;6)$. Mặt đất có vectơ pháp tuyến $\vec k=(0;0;1)$.<br>$\cos\alpha=\dfrac{6}{\sqrt{4+9+36}}=\dfrac67$, suy ra $\alpha\approx31^\circ$."),
  ]),
 bo("toan12-bai16-vd", "Bài tập vận dụng", "Nâng cao", 40,
  mc=[
   C(r"Một ống thông gió thẳng đi từ điểm $A(1;2;0)$ trên sàn đến điểm $B(3;4;1)$ (đơn vị mét, sàn là $(Oxy)$). Góc giữa ống và sàn xấp xỉ", [r"$19^\circ$", r"$71^\circ$", r"$27^\circ$", r"$45^\circ$"], r"$\V{AB}=(2;2;1)$: $\sin=\dfrac13$, góc xấp xỉ $19{,}47^\circ\approx19^\circ$.", "gan(90-goc(R(1,3)),19.4,0.1)"),
   C(r"Hai vách nhà có phương trình $3x+4y-12=0$ và $x=0$ (sàn là $(Oxy)$). Góc giữa hai vách xấp xỉ", [r"$53^\circ$", r"$37^\circ$", r"$45^\circ$", r"$60^\circ$"], r"$\cos=\dfrac35$.", "gan(goc(R(3,5)),53)"),
   C(r"Đường thẳng $d$ đi qua $A(0;0;1)$, nằm trong mặt phẳng $(Oxz)$ và tạo với mặt phẳng $(Oxy)$ góc $60^\circ$. Một vectơ chỉ phương của $d$ là", [r"$(1;0;\sqrt3)$", r"$(\sqrt3;0;1)$", "$(1;0;1)$", r"$(0;1;\sqrt3)$"], r"$\sin=\dfrac{\sqrt3}{2}$ và $\vec u$ có tung độ $0$.", "cosv((1,0,sqrt(3)),(0,0,1))==sqrt(3)/2"),
   C(r"Hình lập phương $ABCD.A'B'C'D'$, $M$ là trung điểm của $CC'$. Côsin góc giữa $AM$ và $BD'$ bằng", [r"$\dfrac{\sqrt3}{9}$", r"$\dfrac{\sqrt3}{3}$", r"$\dfrac19$", r"$\dfrac{5\sqrt3}{9}$"], r"Cạnh $2$: $\V{AM}=(2;2;1)$, $\V{BD'}=(-2;2;2)$: $\cos=\dfrac{2}{3\cdot2\sqrt3}=\dfrac{\sqrt3}{9}$.", "cosv((2,2,1),(-2,2,2))"),
  ],
  tf=[
   D(r"Một mái nhà gồm hai mặt phẳng $(P)$: $3y+4z-24=0$ và $(Q)$: $3y-4z+24=0$ (đơn vị mét, mặt đất là $(Oxy)$).",
     T(r"Góc giữa $(P)$ và mặt đất xấp xỉ $37^\circ$.", True, r"$\cos=\dfrac45$.", "gan(goc(R(4,5)),37)"),
     T(r"Hai mái nghiêng như nhau so với mặt đất.", True, r"Cả hai đều có $\cos=\dfrac45$."),
     T(r"Hai mái gặp nhau ở nóc nhà cao $6$ m.", True, r"$y=0$, $z=6$ thỏa mãn cả hai phương trình."),
     T(r"Hai mặt phẳng mái vuông góc với nhau.", False, r"$9-16=-7\ne0$.", "vh((0,3,4),(0,3,-4))==0")),
   D(r"Một khẩu súng nước đặt tại $O$ bắn tia nước thẳng ban đầu theo hướng $\vec u=(3;4;5)$, mặt đất là $(Oxy)$.",
     T(r"Góc giữa tia nước và mặt đất bằng $45^\circ$.", True, r"$\sin=\dfrac{5}{5\sqrt2}$.", "cosv((3,4,5),(0,0,1))==sqrt(2)/2"),
     T(r"Hình chiếu của tia nước trên mặt đất có hướng $(3;4;0)$.", True, r"Cho cao độ bằng $0$."),
     T(r"Góc giữa hình chiếu đó và trục $Ox$ xấp xỉ $53^\circ$.", True, r"$\cos=\dfrac35$.", "gan(goc(R(3,5)),53)"),
     T(r"Nếu đổi hướng thành $(3;4;10)$ thì góc với mặt đất tăng gấp đôi, thành $90^\circ$.", False, r"$\sin=\dfrac{10}{\sqrt{125}}\approx0{,}894$, góc $\approx63^\circ$.", "gan(90-goc(cosv((3,4,10),(0,0,1))),90)")),
  ],
  sa=[
   S(r"Một tấm pin mặt trời hình chữ nhật có ba đỉnh $A(0;0;1)$, $B(4;0;1)$, $C(0;3;2)$ (đơn vị mét, mặt đất là $(Oxy)$). Góc giữa tấm pin và mặt đất bằng bao nhiêu độ (làm tròn đến độ)?", 18, r"$\V{AB}=(4;0;0)$, $\V{AC}=(0;3;1)$, $\vec n=(0;-4;12)$, chọn $(0;-1;3)$. $\cos=\dfrac{3}{\sqrt{10}}$, góc $\approx18^\circ$.", "tron(goc(cosv(ch((4,0,0),(0,3,1)),(0,0,1))))", "độ"),
   S(r"Kim tự tháp có dạng hình chóp tứ giác đều, cạnh đáy $230$ m, chiều cao $147$ m. Góc giữa mặt bên và mặt đáy bằng bao nhiêu độ (làm tròn đến độ)?", 52, r"Gốc tại tâm đáy, mặt bên qua $(115;\pm115;0)$ và $(0;0;147)$: $\vec n=(147;0;115)$. $\cos=\dfrac{115}{\sqrt{147^2+115^2}}\approx0{,}616$, góc $\approx52^\circ$.", "tron(goc(cosv((147,0,115),(0,0,1))))", "độ"),
  ],
  es=[
   L(r"Một cánh cửa hầm là hình vuông $ABCD$ cạnh $1$ m, ban đầu nằm trên mặt đất $(Oxy)$ với $A(0;0;0)$, $B(1;0;0)$, $D(0;1;0)$. Cửa quay quanh cạnh $AB$ đến khi $D$ ở vị trí $D'(0;0{,}8;0{,}6)$.<br>a) Tính góc mở của cửa so với mặt đất (làm tròn đến độ).<br>b) Tính góc giữa đường chéo $AC'$ của cửa lúc này và mặt đất (làm tròn đến độ).", r"a) $[\V{AB},\V{AD'}]=(0;-0{,}6;0{,}8)$. $\cos=\dfrac{0{,}8}{1}$, góc $\approx37^\circ$.<br>b) $C'(1;0{,}8;0{,}6)$: $\sin=\dfrac{0{,}6}{\sqrt{1+0{,}64+0{,}36}}=\dfrac{0{,}6}{\sqrt2}\approx0{,}424$, góc $\approx25^\circ$.", "[gan(goc(0.8),37), gan(90-goc(0.6/sqrt(2)),25)]"),
   L(r"Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB=AD=a$, $AA'=x$. Tìm $x$ theo $a$ để hai mặt phẳng $(A'BD)$ và $(C'BD)$ vuông góc với nhau.", r"$A(0;0;0)$, $B(a;0;0)$, $D(0;a;0)$, $A'(0;0;x)$, $C'(a;a;x)$.<br>$\V{BD}=(-a;a;0)$. $\V{BA'}=(-a;0;x)$: $\vec n_1=(ax;ax;a^2)$, chọn $(x;x;a)$.<br>$\V{BC'}=(0;a;x)$: $\vec n_2=(ax;ax;-a^2)$, chọn $(x;x;-a)$.<br>$\vec n_1\cdot\vec n_2=2x^2-a^2=0\Leftrightarrow x=\dfrac{a\sqrt2}{2}$.", "[tl(ch((-1,1,0),(-1,0,x)),(x,x,1)), tl(ch((-1,1,0),(0,1,x)),(x,x,-1))]"),
  ]),
]
