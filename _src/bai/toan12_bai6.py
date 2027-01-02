# Toan 12 (KNTT, tap 1) - Bai 6. Vecto trong khong gian
from soan12 import *
from hinh import khoi
KEY = "toan12-bai6"
HOP = khoi({"A": (0, 0), "B": (-1.1, -1.1), "C": (1.9, -1.1), "D": (3, 0), "A'": (0, 2), "B'": (-1.1, .9), "C'": (1.9, .9), "D'": (3, 2)},
           "B-C C-D A'-B' B'-C' C'-D' D'-A' B-B' C-C' D-D'", "A-B A-D A-A'", {"A": "tr", "B": "bl", "C": "br", "D": "r", "A'": "t", "B'": "l", "C'": "br", "D'": "r"})
TD = khoi({"A": (1.2, 2.5), "B": (0, 0), "C": (1.3, -1), "D": (3, 0)}, "A-B A-C A-D B-C C-D", "B-D", {"A": "t", "B": "l", "C": "b", "D": "r"})
CHOP = khoi({"A": (0, 0), "B": (-1, -1.1), "C": (1.9, -1.1), "D": (2.9, 0), "S": (.95, 2.4), "O": (.95, -.55)}, "S-B S-C S-D B-C C-D", "S-A A-B A-D A-C B-D S-O", {"A": "tl", "B": "bl", "C": "br", "D": "r", "S": "t", "O": "b"})
PHIEU = [
 chon("kn", "Hoạt động 1. Vectơ trong không gian", r"Cho hình hộp $ABCD.A'B'C'D'$." + HOP,
  r"""a) Vectơ $\V{AB}$ có điểm đầu là [[A|B|D]], điểm cuối là [[B|A|C]]
b) Các vectơ bằng $\V{AA'}$ (khác $\V{AA'}$) có điểm đầu và cuối là đỉnh của hình hộp: có [[3|7|4]] vectơ.
c) Vectơ $\V{C'D'}$ và $\V{AB}$ là hai vectơ [[đối nhau|bằng nhau|vuông góc]]
d) Nếu hình hộp là hình lập phương cạnh $a$ thì $|\V{AC}|=$ [[a√2|a|a√3]]""",
  r"Ghi nhớ: vectơ trong không gian là <b>đoạn thẳng có hướng</b>. Các khái niệm giá, độ dài, cùng phương, cùng hướng, bằng nhau giống như trong mặt phẳng.", P1),
 chon("tong", "Hoạt động 2. Cộng, trừ vectơ và quy tắc hình hộp", r"Vẫn xét hình hộp $ABCD.A'B'C'D'$ ở Hoạt động 1.",
  r"""a) Quy tắc ba điểm: $\V{AB}+\V{BC'}=$ [[vectơ AC′|vectơ BC′|vectơ C′A]]
b) Quy tắc hình bình hành: $\V{AB}+\V{AD}=$ [[vectơ AC|vectơ BD|vectơ DB]]
c) Quy tắc hình hộp: $\V{AB}+\V{AD}+\V{AA'}=$ [[vectơ AC′|vectơ AC|vectơ A′C]]
d) Quy tắc hiệu: $\V{AB}-\V{AD}=$ [[vectơ DB|vectơ BD|vectơ AC]]""",
  r"Ghi nhớ quy tắc hình hộp: tổng ba vectơ cạnh <b>cùng xuất phát từ một đỉnh</b> bằng vectơ đường chéo xuất phát từ đỉnh đó."),
 chon("tich", "Hoạt động 3. Tích với một số và tích vô hướng", r"Cho tứ diện đều $ABCD$ cạnh $a$, $G$ là trọng tâm tam giác $BCD$." + TD,
  r"""a) $\V{AB}+\V{AC}+\V{AD}=$ [[3·vectơ AG|vectơ AG|2·vectơ AG]]
b) $\V{GB}+\V{GC}+\V{GD}=$ [[vectơ 0|vectơ GA|3·vectơ GA]]
c) Góc $(\V{AB},\V{AC})=$ [[60°|90°|120°]] nên $\V{AB}\cdot\V{AC}=$ [[a²/2|a²|0]]
d) Góc $(\V{AB},\V{BC})=$ [[120°|60°|90°]] nên $\V{AB}\cdot\V{BC}=$ [[−a²/2|a²/2|0]]""",
  r"Ghi nhớ: $\vec a\cdot\vec b=|\vec a|\cdot|\vec b|\cdot\cos(\vec a,\vec b)$. Khi xác định góc, hai vectơ phải có <b>chung điểm đầu</b>. Ở câu d cần dời $\V{AB}$ về gốc $B$."),
 viet("b1", "Bài 1. Phân tích vectơ", r"Cho tứ diện $ABCD$, $M$ là trung điểm của $AB$, $N$ là trung điểm của $CD$.<br>a) Chứng minh $\V{AC}+\V{BD}=2\V{MN}$.<br>b) Biểu diễn $\V{MN}$ theo $\V{AB}$, $\V{AC}$, $\V{AD}$.",
  r"a) $\V{AC}=\V{AM}+\V{MN}+\V{NC}$; $\V{BD}=\V{BM}+\V{MN}+\V{ND}$. Cộng lại, do $\V{AM}+\V{BM}=\vec0$ và $\V{NC}+\V{ND}=\vec0$ nên $\V{AC}+\V{BD}=2\V{MN}$.<br>b) $\V{BD}=\V{AD}-\V{AB}$ nên $\V{MN}=\dfrac12(\V{AC}+\V{AD}-\V{AB})$.", P2),
 viet("b2", "Bài 2. Tích vô hướng trong hình lập phương", r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Tính $\V{AB}\cdot\V{A'C'}$ và $\V{AB'}\cdot\V{BC'}$.",
  r"$\V{A'C'}=\V{AC}$, góc $(\V{AB},\V{AC})=45^\circ$: $\V{AB}\cdot\V{A'C'}=a\cdot a\sqrt2\cdot\cos45^\circ=a^2$.<br>$\V{BC'}=\V{AD'}$ và tam giác $AB'D'$ đều cạnh $a\sqrt2$ nên góc $(\V{AB'},\V{AD'})=60^\circ$: $\V{AB'}\cdot\V{BC'}=a\sqrt2\cdot a\sqrt2\cdot\dfrac12=a^2$."),
 viet("vd", "Bài 3. Đèn treo ba dây", r"Một chiếc đèn có trọng lượng $30$ N được treo bằng ba sợi dây cùng xuất phát từ điểm $O$ trên đèn, ba lực căng $\vec{F_1}$, $\vec{F_2}$, $\vec{F_3}$ đôi một vuông góc và có độ lớn bằng nhau. Tính độ lớn mỗi lực căng dây (làm tròn đến hàng phần mười).",
  r"Đèn cân bằng nên $\vec{F_1}+\vec{F_2}+\vec{F_3}=-\vec P$, độ lớn tổng bằng $30$ N.<br>Ba lực đôi một vuông góc, cùng độ lớn $F$: $|\vec{F_1}+\vec{F_2}+\vec{F_3}|=\sqrt{F^2+F^2+F^2}=F\sqrt3$.<br>$F=\dfrac{30}{\sqrt3}=10\sqrt3\approx17{,}3$ (N).", P3),
]
BAI_TAP = [
 bo("toan12-bai6-cb", "Bài tập cơ bản", "Cơ bản", 40,
  mc=[
   C(r"Cho hình hộp $ABCD.A'B'C'D'$." + HOP + r"Vectơ nào bằng $\V{AB}$?", [r"$\V{D'C'}$", r"$\V{C'D'}$", r"$\V{BA}$", r"$\V{AD}$"], r"$ABC'D'$ có $AB$ và $D'C'$ song song, bằng nhau, cùng hướng."),
   C(r"Cho hình hộp $ABCD.A'B'C'D'$. Tổng $\V{AB}+\V{AD}+\V{AA'}$ bằng", [r"$\V{AC'}$", r"$\V{AC}$", r"$\V{A'C}$", r"$\V{C'A}$"], "Quy tắc hình hộp."),
   C(r"Cho hình hộp $ABCD.A'B'C'D'$. Tổng $\V{BA}+\V{BC}+\V{BB'}$ bằng", [r"$\V{BD'}$", r"$\V{BD}$", r"$\V{D'B}$", r"$\V{B'D}$"], "Quy tắc hình hộp xuất phát từ đỉnh $B$."),
   C(r"Cho bốn điểm $A$, $B$, $C$, $D$ bất kì. Tổng $\V{AB}+\V{CD}+\V{BC}$ bằng", [r"$\V{AD}$", r"$\V{DA}$", r"$\V{AC}$", r"$\vec0$"], r"$\V{AB}+\V{BC}+\V{CD}=\V{AD}$."),
   C(r"Cho tứ diện $ABCD$. Hiệu $\V{AC}-\V{AD}$ bằng", [r"$\V{DC}$", r"$\V{CD}$", r"$\V{CB}$", r"$\V{BD}$"], r"Quy tắc hiệu: $\V{AC}-\V{AD}=\V{DC}$."),
   C(r"Cho $G$ là trọng tâm tam giác $BCD$ và $A$ là một điểm bất kì. Khẳng định nào đúng?", [r"$\V{AB}+\V{AC}+\V{AD}=3\V{AG}$", r"$\V{AB}+\V{AC}+\V{AD}=\V{AG}$", r"$\V{GA}+\V{GB}+\V{GC}=\vec0$", r"$\V{AB}+\V{AC}+\V{AD}=4\V{AG}$"], r"Chèn điểm $G$ và dùng $\V{GB}+\V{GC}+\V{GD}=\vec0$."),
   C(r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Góc giữa hai vectơ $\V{AB}$ và $\V{A'C'}$ bằng", [r"$45^\circ$", r"$90^\circ$", r"$60^\circ$", r"$135^\circ$"], r"$\V{A'C'}=\V{AC}$, góc $\widehat{BAC}=45^\circ$.", "goc(cosv((1,0,0),(1,1,0)))==45"),
   C(r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Độ dài của vectơ $\V{AB}+\V{AD}+\V{AA'}$ bằng", [r"$a\sqrt3$", r"$a\sqrt2$", "$3a$", "$a$"], r"Đó là độ dài đường chéo $AC'$.", "dai((1,1,1))*a"),
   C(r"Cho $|\vec a|=4$, $|\vec b|=3$, $(\vec a,\vec b)=60^\circ$. Tích vô hướng $\vec a\cdot\vec b$ bằng", ["$6$", "$12$", r"$6\sqrt3$", "$-6$"], r"$4\cdot3\cdot\cos60^\circ=6$.", "12*cos(pi/3)"),
   C(r"Cho tứ diện đều $ABCD$ cạnh $a$. Tích $\V{AB}\cdot\V{AD}$ bằng", [r"$\dfrac{a^2}{2}$", "$a^2$", r"$-\dfrac{a^2}{2}$", r"$\dfrac{a^2\sqrt3}{2}$"], r"$a\cdot a\cdot\cos60^\circ$.", "a**2*cos(pi/3)"),
   C(r"Cho hai vectơ $\vec a$, $\vec b$ khác $\vec0$. Khẳng định nào đúng?", [r"$\vec a\cdot\vec b=0\Leftrightarrow\vec a\perp\vec b$", r"$\vec a\cdot\vec b=0\Leftrightarrow\vec a,\vec b$ cùng phương", r"$\vec a\cdot\vec b=|\vec a|\cdot|\vec b|$ với mọi $\vec a,\vec b$", r"$\vec a\cdot\vec b$ là một vectơ"], "Tích vô hướng là một số, bằng $0$ khi hai vectơ vuông góc."),
   C(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành tâm $O$." + CHOP + r"Tổng $\V{SA}+\V{SC}$ bằng", [r"$2\V{SO}$", r"$\V{SO}$", r"$\V{AC}$", r"$4\V{SO}$"], r"$O$ là trung điểm của $AC$."),
  ],
  tf=[
   D(r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$." + HOP,
     T(r"$\V{AD}=\V{B'C'}$.", True, r"$AD$ và $B'C'$ song song, cùng hướng, bằng nhau."),
     T(r"$|\V{AB}+\V{AD}|=2a$.", False, r"$|\V{AC}|=a\sqrt2$."),
     T(r"$\V{AB}\cdot\V{CC'}=0$.", True, r"$AB\perp CC'$."),
     T(r"$\V{AC}\cdot\V{AB}=a^2$.", True, r"$a\sqrt2\cdot a\cdot\cos45^\circ=a^2$.", "vh((1,1,0),(1,0,0))==1")),
   D(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành tâm $O$." + CHOP,
     T(r"$\V{SA}+\V{SC}=\V{SB}+\V{SD}$.", True, r"Cả hai vế bằng $2\V{SO}$."),
     T(r"$\V{SA}+\V{SB}+\V{SC}+\V{SD}=4\V{SO}$.", True, "Cộng hai đẳng thức."),
     T(r"$\V{AB}=\V{CD}$.", False, r"$\V{AB}=\V{DC}$; $\V{CD}$ là vectơ đối."),
     T(r"$\V{SB}-\V{SA}=\V{DC}$.", True, r"$\V{SB}-\V{SA}=\V{AB}=\V{DC}$.")),
  ],
  sa=[
   S(r"Cho hình lăng trụ tam giác $ABC.A'B'C'$. Có bao nhiêu vectơ khác $\vec0$, có điểm đầu và điểm cuối là đỉnh của lăng trụ và bằng $\V{AA'}$ (kể cả $\V{AA'}$)?", 3, r"$\V{AA'}$, $\V{BB'}$, $\V{CC'}$.", "3"),
   S(r"Cho $|\vec a|=5$, $|\vec b|=8$, $\vec a\cdot\vec b=20$. Tính góc $(\vec a,\vec b)$ theo đơn vị độ.", 60, r"$\cos(\vec a,\vec b)=\dfrac{20}{40}=\dfrac12$.", "acos(R(20,40))*180/pi", "độ"),
   S(r"Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB=2$, $AD=3$, $AA'=6$. Tính $|\V{AB}+\V{AD}+\V{AA'}|$.", 7, r"$AC'=\sqrt{4+9+36}=7$.", "dai((2,3,6))"),
  ],
  es=[
   L(r"Cho hình hộp $ABCD.A'B'C'D'$. Chứng minh:<br>a) $\V{AB}+\V{B'C'}+\V{DD'}=\V{AC'}$;<br>b) $\V{BD}-\V{D'D}-\V{B'D'}=\V{BB'}$.", r"a) $\V{B'C'}=\V{AD}$, $\V{DD'}=\V{AA'}$ nên vế trái là $\V{AB}+\V{AD}+\V{AA'}=\V{AC'}$.<br>b) $\V{B'D'}=\V{BD}$ nên vế trái bằng $-\V{D'D}=\V{DD'}=\V{BB'}$."),
   L(r"Cho tứ diện $ABCD$ có $G$ là trọng tâm tam giác $ABC$. Biểu diễn $\V{DG}$ theo $\V{DA}$, $\V{DB}$, $\V{DC}$.", r"$\V{DA}+\V{DB}+\V{DC}=3\V{DG}+(\V{GA}+\V{GB}+\V{GC})=3\V{DG}$, suy ra $\V{DG}=\dfrac13(\V{DA}+\V{DB}+\V{DC})$."),
  ]),
 bo("toan12-bai6-lt", "Bài tập luyện thêm", "Vừa", 45,
  mc=[
   C(r"Cho hình hộp $ABCD.A'B'C'D'$ có $\V{AB}=\vec a$, $\V{AD}=\vec b$, $\V{AA'}=\vec c$. Khi đó $\V{B'D}$ bằng", [r"$-\vec a+\vec b-\vec c$", r"$\vec a-\vec b+\vec c$", r"$-\vec a+\vec b+\vec c$", r"$\vec a+\vec b-\vec c$"], r"$\V{B'D}=\V{AD}-\V{AB'}=\vec b-(\vec a+\vec c)$.", "tru((0,1,0),(1,0,1))==(-1,1,-1)"),
   C(r"Cho tứ diện $ABCD$, $M$ là trung điểm của $BC$. Khi đó $\V{DM}$ bằng", [r"$\dfrac12(\V{DB}+\V{DC})$", r"$\V{DB}+\V{DC}$", r"$\dfrac12(\V{DB}-\V{DC})$", r"$\dfrac12(\V{DA}+\V{DB})$"], "Tính chất trung điểm."),
   C(r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Góc giữa hai vectơ $\V{A'B}$ và $\V{AD'}$ bằng", [r"$120^\circ$", r"$60^\circ$", r"$90^\circ$", r"$45^\circ$"], r"$\V{A'B}\cdot\V{AD'}=-a^2$, độ dài đều bằng $a\sqrt2$: $\cos=-\dfrac12$.", "acos(cosv((1,0,-1),(0,1,1)))*180/pi==120"),
   C(r"Cho tứ diện $OABC$ có $OA$, $OB$, $OC$ đôi một vuông góc, $OA=OB=OC=a$. Góc giữa $\V{AB}$ và $\V{AC}$ bằng", [r"$60^\circ$", r"$90^\circ$", r"$120^\circ$", r"$45^\circ$"], r"Tam giác $ABC$ đều cạnh $a\sqrt2$.", "abs(goc(cosv((-1,1,0),(-1,0,1)))-60)<1e-9"),
   C(r"Cho $|\vec a|=2$, $|\vec b|=3$, $(\vec a,\vec b)=120^\circ$. Độ dài $|\vec a+\vec b|$ bằng", [r"$\sqrt7$", r"$\sqrt{19}$", r"$\sqrt{13}$", "$5$"], r"$|\vec a+\vec b|^2=4+9+2\cdot2\cdot3\cdot\left(-\dfrac12\right)=7$.", "sqrt(4+9+12*cos(2*pi/3))"),
   C(r"Cho tứ diện đều $ABCD$ cạnh $a$. Tích $\V{AB}\cdot\V{CD}$ bằng", ["$0$", r"$\dfrac{a^2}{2}$", r"$-\dfrac{a^2}{2}$", "$a^2$"], r"$\V{AB}\cdot\V{CD}=\V{AB}\cdot\V{AD}-\V{AB}\cdot\V{AC}=0$.", "cos(pi/3)-cos(pi/3)"),
   C(r"Cho hình chóp $S.ABC$, $M$ thuộc cạnh $BC$ sao cho $MB=2MC$. Khi đó $\V{SM}$ bằng", [r"$\dfrac13\V{SB}+\dfrac23\V{SC}$", r"$\dfrac23\V{SB}+\dfrac13\V{SC}$", r"$\dfrac12\V{SB}+\dfrac12\V{SC}$", r"$\V{SB}+2\V{SC}$"], r"$\V{MB}=-2\V{MC}\Rightarrow\V{SB}-\V{SM}=-2(\V{SC}-\V{SM})\Rightarrow3\V{SM}=\V{SB}+2\V{SC}$."),
   C(r"Cho hai vectơ $\vec a$, $\vec b$ có $|\vec a|=|\vec b|=1$ và $|\vec a-\vec b|=1$. Góc $(\vec a,\vec b)$ bằng", [r"$60^\circ$", r"$120^\circ$", r"$90^\circ$", r"$30^\circ$"], r"$1=1+1-2\vec a\cdot\vec b\Rightarrow\vec a\cdot\vec b=\dfrac12$.", "acos(R(1,2))*180/pi==60"),
  ],
  tf=[
   D(r"Cho tứ diện $ABCD$ có $M$, $N$ lần lượt là trung điểm của $AB$, $CD$ và $G$ là trung điểm của $MN$." + TD,
     T(r"$\V{GA}+\V{GB}+\V{GC}+\V{GD}=\vec0$.", True, r"$\V{GA}+\V{GB}=2\V{GM}$, $\V{GC}+\V{GD}=2\V{GN}$."),
     T(r"$\V{AC}+\V{BD}=2\V{MN}$.", True, "Chèn trung điểm."),
     T(r"$\V{AD}+\V{BC}=\V{MN}$.", False, r"$\V{AD}+\V{BC}=2\V{MN}$."),
     T(r"Với mọi điểm $I$: $\V{IA}+\V{IB}+\V{IC}+\V{ID}=4\V{IG}$.", True, "Chèn điểm $G$.")),
   D(r"Cho tứ diện đều $ABCD$ cạnh $2$.",
     T(r"$\V{AB}\cdot\V{AC}=2$.", True, r"$2\cdot2\cdot\cos60^\circ=2$."),
     T(r"$|\V{AB}+\V{AC}|=2\sqrt3$.", True, r"Gấp đôi đường cao $\sqrt3$ của tam giác đều $ABC$.", "sqrt(4+4+2*2)==2*sqrt(3)"),
     T(r"$\V{AB}\cdot\V{BC}=2$.", False, r"Góc $(\V{AB},\V{BC})=120^\circ$ nên tích bằng $-2$."),
     T(r"$|\V{AB}+\V{AC}+\V{AD}|=2\sqrt6$.", True, r"Bình phương: $3\cdot4+2\cdot3\cdot2=24$.", "sqrt(24)==2*sqrt(6)")),
  ],
  sa=[
   S(r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $3$. Tính $\V{AC}\cdot\V{AD'}$.", 9, r"Tam giác $ACD'$ đều cạnh $3\sqrt2$: $18\cdot\cos60^\circ=9$.", "vh((3,3,0),(0,3,3))"),
   S(r"Cho tứ diện $ABCD$, $G$ là trọng tâm tam giác $BCD$, $I$ là trung điểm $AG$. Biết $\V{AI}=k(\V{AB}+\V{AC}+\V{AD})$. Tìm $\dfrac1k$.", 6, r"$\V{AI}=\dfrac12\V{AG}=\dfrac16(\V{AB}+\V{AC}+\V{AD})$.", "2*3"),
   S(r"Cho $|\vec a|=3$, $|\vec b|=5$ và $\vec a\cdot\vec b=-6$. Tính $(\vec a+\vec b)\cdot(2\vec a-\vec b)$.", -13, r"$2\cdot9+\vec a\cdot\vec b-25=18-6-25=-13$.", "2*9-6-25"),
  ],
  es=[
   L(r"Cho hình lăng trụ $ABC.A'B'C'$ có $\V{AA'}=\vec a$, $\V{AB}=\vec b$, $\V{AC}=\vec c$; $M$ là trung điểm của $BB'$. Biểu diễn $\V{B'C}$ và $\V{CM}$ theo $\vec a$, $\vec b$, $\vec c$.", r"$\V{B'C}=\V{AC}-\V{AB'}=\vec c-(\vec a+\vec b)=-\vec a-\vec b+\vec c$.<br>$\V{AM}=\vec b+\dfrac12\vec a$ nên $\V{CM}=\V{AM}-\V{AC}=\dfrac12\vec a+\vec b-\vec c$."),
   L(r"Cho hình chóp $S.ABC$ có $SA=SB=SC=a$, $\widehat{ASB}=\widehat{BSC}=\widehat{CSA}=60^\circ$. Dùng tích vô hướng chứng minh $SA\perp BC$.", r"$\V{SA}\cdot\V{BC}=\V{SA}\cdot(\V{SC}-\V{SB})=\V{SA}\cdot\V{SC}-\V{SA}\cdot\V{SB}=\dfrac{a^2}{2}-\dfrac{a^2}{2}=0$ nên $SA\perp BC$."),
  ]),
 bo("toan12-bai6-vd", "Bài tập vận dụng", "Nâng cao", 35,
  mc=[
   C(r"Ba lực $\vec{F_1}$, $\vec{F_2}$, $\vec{F_3}$ cùng tác dụng vào một vật, đôi một vuông góc và có độ lớn $2$ N, $3$ N, $6$ N. Hợp lực có độ lớn", ["$7$ N", "$11$ N", r"$\sqrt{11}$ N", "$49$ N"], r"$\sqrt{4+9+36}=7$.", "sqrt(4+9+36)==7"),
   C(r"Một lực $\vec F$ có độ lớn $50$ N kéo vật di chuyển quãng đường $20$ m trên mặt sàn nằm ngang, lực hợp với hướng chuyển động góc $60^\circ$. Công của lực là", ["$500$ J", "$1000$ J", r"$500\sqrt3$ J", "$250$ J"], r"$A=\vec F\cdot\vec s=50\cdot20\cdot\cos60^\circ=500$.", "50*20*cos(pi/3)==500"),
   C(r"Cho tứ diện $ABCD$ có $AB=CD=4$, $AC=BD=5$, $AD=BC=6$. Tích $\V{AB}\cdot\V{AC}$ bằng", [r"$\dfrac52$", "$10$", "$5$", r"$\dfrac{77}{2}$"], r"$BC^2=AB^2+AC^2-2\V{AB}\cdot\V{AC}\Rightarrow\V{AB}\cdot\V{AC}=\dfrac{16+25-36}{2}=\dfrac52$.", "R(16+25-36,2)"),
  ],
  tf=[
   D(r"Một kiện hàng nặng $600$ N được cần cẩu nâng đều bằng bốn sợi cáp bằng nhau gắn tại móc $S$ và bốn góc $A$, $B$, $C$, $D$ của tấm đế hình chữ nhật tâm $O$; mỗi cáp tạo với phương thẳng đứng góc $30^\circ$. Bỏ qua trọng lượng đế và cáp.",
     T(r"$\V{SA}+\V{SB}+\V{SC}+\V{SD}=4\V{SO}$.", True, r"$O$ là trung điểm của $AC$ và $BD$."),
     T("Hợp lực của bốn lực căng có độ lớn $600$ N.", True, "Cân bằng với trọng lực."),
     T(r"Mỗi lực căng có độ lớn $150$ N.", False, r"$4T\cos30^\circ=600\Rightarrow T=100\sqrt3\approx173{,}2$ (N)."),
     T("Nếu góc giữa cáp và phương thẳng đứng tăng thì lực căng mỗi cáp tăng.", True, r"$T=\dfrac{150}{\cos\alpha}$, $\cos\alpha$ giảm nên $T$ tăng.")),
  ],
  sa=[
   S(r"Cho hình hộp $ABCD.A'B'C'D'$ có các cạnh đều bằng $2$ và $\widehat{BAD}=\widehat{BAA'}=\widehat{DAA'}=60^\circ$. Tính $AC'^2$.", 24, r"$AC'^2=(\V{AB}+\V{AD}+\V{AA'})^2=3\cdot4+2\cdot3\cdot2=24$.", "3*4+2*3*(4*cos(pi/3))"),
   S(r"Cho tứ diện đều $ABCD$ cạnh $a$, $M$ là trung điểm $BC$. Côsin của góc giữa $\V{AB}$ và $\V{DM}$ bằng $\dfrac{\sqrt3}{k}$. Tìm $k$.", 6, r"$\V{AB}\cdot\V{DM}=\dfrac12\V{AB}\cdot(\V{DB}+\V{DC})$. $\V{AB}\cdot\V{DB}=\V{BA}\cdot\V{BD}=\dfrac{a^2}{2}$, $\V{AB}\cdot\V{DC}=0$ nên tích bằng $\dfrac{a^2}{4}$; $DM=\dfrac{a\sqrt3}{2}$; $\cos=\dfrac{1}{2\sqrt3}=\dfrac{\sqrt3}{6}$.", "sqrt(3)/(R(1,4)/(sqrt(3)/2))"),
  ],
  es=[
   L(r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Dùng vectơ chứng minh $AC'\perp BD$ và $AC'\perp A'B$.", r"Đặt $\V{AB}=\vec x$, $\V{AD}=\vec y$, $\V{AA'}=\vec z$, đôi một vuông góc, độ dài $a$. $\V{AC'}=\vec x+\vec y+\vec z$.<br>$\V{BD}=\vec y-\vec x$: $\V{AC'}\cdot\V{BD}=|\vec y|^2-|\vec x|^2=0$.<br>$\V{A'B}=\vec x-\vec z$: $\V{AC'}\cdot\V{A'B}=|\vec x|^2-|\vec z|^2=0$.", "[vh((1,1,1),(-1,1,0))==0, vh((1,1,1),(1,0,-1))==0]"),
  ]),
]
