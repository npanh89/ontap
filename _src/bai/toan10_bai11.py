# Toan 10 (KNTT, tap 1) - Bai 11. Tich vo huong cua hai vecto: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai11"
v = lambda s: r"\overrightarrow{%s}" % s
H1 = ve((-.5, 4.5), (-.5, 3.2), s=50, truc=False, vec=[((0, 0), (4, 0)), ((0, 0), (1.5, 2.6))], diem=[(0, 0, "O", "l")], chu=[(2.4, 0, "a", "b"), (.75, 1.3, "b", "tl"), (.55, .05, "60°", "tr")])
PHIEU = [
 chon("g", "Hoạt động 1. Góc giữa hai vectơ", "Cho tam giác đều $ABC$.", hang((r"a) $(\overrightarrow{AB},\overrightarrow{AC})$", "[[60°|120°|0°]]"), (r"b) $(\overrightarrow{AB},\overrightarrow{BC})$", "[[120°|60°|180°]]"), (r"c) $(\overrightarrow{AB},\overrightarrow{BA})$", "[[180°|0°|90°]]")),
      r"Ghi nhớ: muốn xác định góc giữa hai vectơ, đưa chúng về chung điểm đầu. Ở câu b, từ $B$ dựng vectơ bằng $\overrightarrow{AB}$. Góc giữa hai vectơ từ $0^\circ$ đến $180^\circ$. Nếu góc bằng $90^\circ$, ta viết $\vec u\perp\vec v$.", "I. Hình thành kiến thức"),
 chon("dn", "Hoạt động 2. Tích vô hướng", r"Cho $|\vec a|=4$, $|\vec b|=3$, $(\vec a,\vec b)=60^\circ$." + H1,
      r"<p>a) Công thức: $\vec a\cdot\vec b=|\vec a|\cdot|\vec b|\cdot$ [[cos(a, b)|sin(a, b)|tan(a, b)]].</p><p>b) $\vec a\cdot\vec b=$ [[6|12|−6]]. &nbsp; c) $\vec a^2=|\vec a|^2=$ [[16|4|8]].</p><p>d) $\vec a\perp\vec b\Leftrightarrow\vec a\cdot\vec b=$ [[0|1|−1]].</p><p>e) Nếu góc giữa hai vectơ là góc tù thì tích vô hướng [[âm|dương|bằng 0]].</p>", r"Lưu ý: tích vô hướng của hai vectơ là một <b>số</b>, không phải là vectơ."),
 chon("td", "Hoạt động 3. Biểu thức tọa độ", r"Cho $\vec u=(3;4)$, $\vec v=(-4;3)$, $\vec w=(1;7)$.", r"<p>a) $\vec u\cdot\vec v=3\cdot(-4)+4\cdot3=$ [[0|24|−24]], nên $\vec u$ và $\vec v$ [[vuông góc|cùng phương|bằng nhau]].</p><p>b) $\vec u\cdot\vec w=$ [[31|25|19]]; $|\vec u|=$ [[5|7|25]]; $|\vec w|=$ [[5√2|8|50]].</p>",
      r"Ghi nhớ: với $\vec u=(x;y)$, $\vec v=(x';y')$: $\vec u\cdot\vec v=xx'+yy'$; $\cos(\vec u,\vec v)=\dfrac{xx'+yy'}{\sqrt{x^2+y^2}\cdot\sqrt{x'^2+y'^2}}$."),
 chon("tc", "Hoạt động 4. Tính chất", "Hoàn thành các hằng đẳng thức.", hang((r"a) $(\vec a+\vec b)^2$", "[[a² + 2ab + b²|a² + b²|a² + ab + b²]]"), (r"b) $(\vec a+\vec b)\cdot(\vec a-\vec b)$", "[[a² − b²|a² + b²|a² − 2ab + b²]]"), (r"c) Nếu $|\vec a|=2$, $|\vec b|=3$, $\vec a\cdot\vec b=-1$ thì $(\vec a+\vec b)^2$", "[[11|13|15]]")), r"Trong ô chọn, a² là $\vec a^2$, ab là $\vec a\cdot\vec b$."),
 viet("l1", "Bài 1. Tính bằng định nghĩa", r"Cho tam giác $ABC$ vuông cân tại $A$, $AB=2$. Tính $\overrightarrow{AB}\cdot\overrightarrow{AC}$, $\overrightarrow{AB}\cdot\overrightarrow{BC}$.", r"$\overrightarrow{AB}\cdot\overrightarrow{AC}=0$.<br>$BC=2\sqrt2$, $(\overrightarrow{AB},\overrightarrow{BC})=180^\circ-45^\circ=135^\circ$ nên $\overrightarrow{AB}\cdot\overrightarrow{BC}=2\cdot2\sqrt2\cdot\left(-\dfrac{\sqrt2}2\right)=-4$.", "II. Luyện tập"),
 viet("l2", "Bài 2. Dùng tọa độ", "Cho $A(1;2)$, $B(4;3)$, $C(0;5)$. Chứng minh tam giác $ABC$ vuông tại $A$ và tính diện tích.", r"$\overrightarrow{AB}=(3;1)$, $\overrightarrow{AC}=(-1;3)$, $\overrightarrow{AB}\cdot\overrightarrow{AC}=-3+3=0$ nên $AB\perp AC$.<br>$AB=AC=\sqrt{10}$, $S=\dfrac12\cdot10=5$."),
 viet("vd", "Bài 3. Công của lực", r"Một người kéo xe trượt trên đường nằm ngang 50 m bằng lực $\vec F$ có độ lớn 100 N, dây kéo tạo với phương ngang góc $60^\circ$. Công sinh bởi lực là $A=\vec F\cdot\vec s$ (đơn vị J). Tính công đó. Nếu dây kéo nằm ngang thì công là bao nhiêu?", r"$A=100\cdot50\cdot\cos60^\circ=2500$ J. Nếu dây nằm ngang: $100\cdot50\cdot\cos0^\circ=5000$ J.", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai11-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C(r"Công thức tích vô hướng của $\vec a$, $\vec b$ khác $\vec0$ là", r"$|\vec a|\cdot|\vec b|\cdot\cos(\vec a,\vec b)$", r"$|\vec a|\cdot|\vec b|\cdot\sin(\vec a,\vec b)$", r"$|\vec a|\cdot|\vec b|$", r"$\vec a\cdot\vec b\cdot\cos(\vec a,\vec b)$", "Theo định nghĩa."),
   C(r"Cho $|\vec a|=5$, $|\vec b|=4$, $(\vec a,\vec b)=60^\circ$. $\vec a\cdot\vec b$ bằng", "$10$", "$20$", r"$10\sqrt3$", "$-10$", r"$5\cdot4\cdot\dfrac12$."),
   C(r"Cho $|\vec a|=2$, $|\vec b|=6$, $(\vec a,\vec b)=120^\circ$. $\vec a\cdot\vec b$ bằng", "$-6$", "$6$", "$12$", r"$-6\sqrt3$", r"$12\cdot\left(-\dfrac12\right)$."),
   C(r"Cho $\vec u=(2;-1)$, $\vec v=(3;4)$. $\vec u\cdot\vec v$ bằng", "$2$", "$10$", "$5$", "$-2$", "$6-4$."),
   C(r"Vectơ nào vuông góc với $\vec u=(2;5)$?", "$(5;-2)$", "$(5;2)$", "$(-2;-5)$", "$(-2;5)$", "$2\\cdot5+5\\cdot(-2)=0$."),
   C(r"Cho tam giác đều $ABC$ cạnh $a$. $\overrightarrow{AB}\cdot\overrightarrow{AC}$ bằng", r"$\dfrac{a^2}2$", r"$-\dfrac{a^2}2$", "$a^2$", r"$\dfrac{a^2\sqrt3}2$", r"$a\cdot a\cdot\cos60^\circ$."),
   C(r"Cho tam giác đều $ABC$. Góc giữa $\overrightarrow{AB}$ và $\overrightarrow{BC}$ là", r"$120^\circ$", r"$60^\circ$", r"$30^\circ$", r"$150^\circ$", r"Bù với góc $B=60^\circ$."),
   C(r"Cho hình vuông $ABCD$ cạnh 3. $\overrightarrow{AB}\cdot\overrightarrow{AD}$ bằng", "$0$", "$9$", "$-9$", r"$9\sqrt2$", "$AB\\perp AD$."),
   C(r"$\vec a^2$ bằng", r"$|\vec a|^2$", r"$|\vec a|$", r"$\vec a$", r"$2|\vec a|$", r"$|\vec a|\cdot|\vec a|\cdot\cos0^\circ$."),
   C(r"Côsin của góc giữa $\vec u=(1;0)$ và $\vec v=(1;1)$ là", r"$\dfrac{\sqrt2}2$", r"$\dfrac12$", "$1$", r"$\sqrt2$", r"$\dfrac1{1\cdot\sqrt2}$."),
   C(r"Tìm $m$ để $\vec u=(m;3)$ vuông góc với $\vec v=(6;-4)$.", "$2$", "$-2$", "$-4{,}5$", "$3$", "$6m-12=0$."),
   C(r"Cho $\vec a$, $\vec b$ ngược hướng, $|\vec a|=3$, $|\vec b|=7$. $\vec a\cdot\vec b$ bằng", "$-21$", "$21$", "$0$", "$-10$", r"$\cos180^\circ=-1$."),
   C(r"Khẳng định nào <b>sai</b>?", r"$\vec a\cdot\vec b$ là một vectơ", r"$\vec a\cdot\vec b=\vec b\cdot\vec a$", r"$\vec a\cdot(\vec b+\vec c)=\vec a\cdot\vec b+\vec a\cdot\vec c$", r"$(k\vec a)\cdot\vec b=k(\vec a\cdot\vec b)$", "Tích vô hướng là một số."),
   C(r"Cho $\vec a\cdot\vec b=-|\vec a|\cdot|\vec b|$ ($\vec a,\vec b\ne\vec0$). Khi đó", "hai vectơ ngược hướng", "hai vectơ cùng hướng", "hai vectơ vuông góc", r"góc giữa hai vectơ bằng $120^\circ$", r"$\cos(\vec a,\vec b)=-1$."),
  ], tf=[
   D(r"Cho $\vec u=(1;2)$, $\vec v=(4;-2)$.", (r"$\vec u\cdot\vec v=0$.", True, "$4-4$."), (r"$|\vec v|=2\sqrt5$.", True, "$\\sqrt{16+4}$."), (r"$\vec u$ và $\vec v$ cùng phương.", False, "Chúng vuông góc và khác $\\vec0$."), (r"$\vec u\cdot(\vec u+\vec v)=5$.", True, r"$\vec u^2+\vec u\cdot\vec v=5$.")),
   D("Cho tam giác $ABC$ vuông tại $A$, $AB=3$, $AC=4$.", (r"$\overrightarrow{AB}\cdot\overrightarrow{AC}=12$.", False, "Bằng 0."), (r"$\overrightarrow{BA}\cdot\overrightarrow{BC}=9$.", True, r"$3\cdot5\cdot\dfrac35$."), (r"$\overrightarrow{CA}\cdot\overrightarrow{CB}=16$.", True, r"$4\cdot5\cdot\dfrac45$."), (r"$\overrightarrow{AB}\cdot\overrightarrow{BC}=-9$.", True, r"Đối của $\overrightarrow{BA}\cdot\overrightarrow{BC}$.")),
  ], sa=[
   S(r"Cho $\vec a=(3;-2)$, $\vec b=(5;1)$. Tính $\vec a\cdot\vec b$.", 13, "$15-2$."),
   S(r"Cho $|\vec a|=6$, $|\vec b|=5$, $\vec a\cdot\vec b=-15$. Tính góc giữa hai vectơ (độ).", 120, r"$\cos=-\dfrac{15}{30}=-\dfrac12$.", "độ"),
   S(r"Lực 200 N kéo vật đi 15 m cùng hướng với lực. Tính công (J).", 3000, "$200\\cdot15$.", "J"),
  ]),
 bo("toan10-bai11-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C(r"Cho $|\vec a|=3$, $|\vec b|=4$, $(\vec a,\vec b)=60^\circ$. $|\vec a+\vec b|$ bằng", r"$\sqrt{37}$", "$7$", "$5$", r"$\sqrt{13}$", "$9+16+2\\cdot6=37$."),
   C(r"Cho $|\vec a|=3$, $|\vec b|=5$, $|\vec a+\vec b|=7$. Góc giữa $\vec a$ và $\vec b$ là", r"$60^\circ$", r"$120^\circ$", r"$30^\circ$", r"$45^\circ$", r"$49=34+2\vec a\cdot\vec b\Rightarrow\vec a\cdot\vec b=\dfrac{15}2$, $\cos=\dfrac12$."),
   C(r"Góc giữa $\vec u=(1;\sqrt3)$ và $\vec v=(-2;0)$ là", r"$120^\circ$", r"$60^\circ$", r"$150^\circ$", r"$30^\circ$", r"$\cos=\dfrac{-2}{2\cdot2}=-\dfrac12$."),
   C("Cho $A(1;1)$, $B(4;2)$, $C(2;4)$. Giá trị $\\overrightarrow{AB}\\cdot\\overrightarrow{AC}$ là", "$6$", "$10$", "$8$", "$-6$", "$(3;1)\\cdot(1;3)=6$."),
   C("Cho $A(-1;0)$, $B(3;2)$. Điểm $M\\in Oy$ để tam giác $MAB$ vuông tại $A$ là", "$(0;-2)$", "$(0;2)$", r"$\left(0;-\dfrac12\right)$", "$(0;1)$", r"$\overrightarrow{AB}=(4;2)$, $\overrightarrow{AM}=(1;y)$: $4+2y=0$."),
   C(r"Cho hình vuông $ABCD$ cạnh $a$. $\overrightarrow{AB}\cdot\overrightarrow{AC}$ bằng", "$a^2$", r"$a^2\sqrt2$", r"$\dfrac{a^2\sqrt2}2$", "$0$", r"$a\cdot a\sqrt2\cdot\cos45^\circ$."),
   C(r"Cho tam giác $ABC$ có $AB=5$, $AC=8$, $BC=7$. $\overrightarrow{AB}\cdot\overrightarrow{AC}$ bằng", "$20$", "$40$", r"$20\sqrt3$", "$-20$", r"$\dfrac{25+64-49}2=20$."),
   C(r"Cho $|\vec a|=2$, $|\vec b|=1$, $\vec a\cdot\vec b=-1$. $(2\vec a-\vec b)\cdot(\vec a+\vec b)$ bằng", "$6$", "$8$", "$7$", "$5$", r"$2\vec a^2+\vec a\cdot\vec b-\vec b^2=8-1-1$."),
   C("Tam giác có ba đỉnh $A(1;2)$, $B(5;4)$, $C(3;-2)$ là tam giác", "vuông cân tại $A$", "đều", "vuông tại $B$", "cân tại $B$", "$\\overrightarrow{AB}=(4;2)$, $\\overrightarrow{AC}=(2;-4)$: tích bằng 0 và độ dài bằng nhau."),
   C(r"Tìm $m$ để góc giữa $\vec u=(m;1)$ và $\vec v=(1;1)$ bằng $45^\circ$.", "$0$", "$1$", "$-1$", "$2$", r"$\dfrac{m+1}{\sqrt2\sqrt{m^2+1}}=\dfrac{\sqrt2}2\Leftrightarrow m+1=\sqrt{m^2+1}\Rightarrow m=0$."),
  ], tf=[
   D("Cho tam giác $ABC$ với $A(1;4)$, $B(-2;1)$, $C(4;1)$.", (r"$\overrightarrow{AB}\cdot\overrightarrow{AC}=0$.", True, "$(-3;-3)\\cdot(3;-3)=-9+9$."), ("Tam giác $ABC$ vuông cân tại $A$.", True, "$AB=AC=3\\sqrt2$."), ("Trực tâm của tam giác là $(1;2)$.", False, "Tam giác vuông tại $A$ nên trực tâm là $A(1;4)$."), ("Tâm đường tròn ngoại tiếp là $(1;1)$.", True, "Trung điểm cạnh huyền $BC$.")),
   D(r"Cho $|\vec a|=|\vec b|=2$ và $(\vec a,\vec b)=120^\circ$.", (r"$\vec a\cdot\vec b=-2$.", True, r"$4\cdot\left(-\dfrac12\right)$."), (r"$|\vec a+\vec b|=2$.", True, "$4+4-4=4$."), (r"$|\vec a-\vec b|=2\sqrt3$.", True, "$4+4+4=12$."), (r"$(\vec a+2\vec b)\perp\vec b$.", False, r"$\vec a\cdot\vec b+2\vec b^2=-2+8=6$.")),
  ], sa=[
   S(r"Cho tam giác $ABC$ có $AB=6$, $AC=9$, $\widehat A=60^\circ$. Tính $\overrightarrow{AB}\cdot\overrightarrow{BC}$.", -9, r"$\overrightarrow{AB}\cdot(\overrightarrow{AC}-\overrightarrow{AB})=27-36$."),
   S(r"Cho $|\vec a|=4$, $|\vec b|=3$, $(\vec a,\vec b)=90^\circ$. Tính $|\vec a+2\vec b|^2$.", 52, "$16+36$."),
   S("Cho $A(2;1)$, $B(5;2)$. Tìm hoành độ điểm $M\\in Ox$ để $MA\\perp AB$ (làm tròn đến hàng phần trăm).", 2.33, r"$\overrightarrow{AM}=(x-2;-1)$, $\overrightarrow{AB}=(3;1)$: $3(x-2)-1=0\Rightarrow x=\dfrac73$."),
   S(r"Cho hình chữ nhật $ABCD$ có $AB=4$, $AD=3$. Tính $\overrightarrow{AC}\cdot\overrightarrow{BD}$.", -7, r"$(\overrightarrow{AB}+\overrightarrow{AD})\cdot(\overrightarrow{AD}-\overrightarrow{AB})=9-16$."),
  ], es=[
   E("Cho tam giác $ABC$ có $A(1;5)$, $B(-1;-1)$, $C(5;1)$. Tìm tọa độ trực tâm $H$.", r"$\overrightarrow{BC}=(6;2)$, $\overrightarrow{AC}=(4;-4)$. Gọi $H(x;y)$.<br>$\overrightarrow{AH}\cdot\overrightarrow{BC}=0$: $6(x-1)+2(y-5)=0\Leftrightarrow3x+y=8$.<br>$\overrightarrow{BH}\cdot\overrightarrow{AC}=0$: $4(x+1)-4(y+1)=0\Leftrightarrow x=y$.<br>Vậy $H(2;2)$."),
   E("Cho tam giác $ABC$ có $M$ là trung điểm $BC$. Chứng minh " + r"$\overrightarrow{AB}\cdot\overrightarrow{AC}=AM^2-\dfrac{BC^2}4$.", r"$\overrightarrow{AB}=\overrightarrow{AM}+\overrightarrow{MB}$, $\overrightarrow{AC}=\overrightarrow{AM}+\overrightarrow{MC}=\overrightarrow{AM}-\overrightarrow{MB}$.<br>$\overrightarrow{AB}\cdot\overrightarrow{AC}=AM^2-MB^2=AM^2-\dfrac{BC^2}4$."),
  ]),
 bo("toan10-bai11-vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
   C("Cho hai điểm $A$, $B$ phân biệt. Tập hợp điểm $M$ thỏa mãn " + r"$\overrightarrow{MA}\cdot\overrightarrow{MB}=0$ là", "đường tròn đường kính $AB$", "đường trung trực của $AB$", "đường thẳng vuông góc với $AB$ tại $A$", "đoạn thẳng $AB$", "$\\widehat{AMB}=90^\\circ$ hoặc $M$ trùng $A$, $B$."),
   C("Cho đoạn $AB=4$. Tập hợp điểm $M$ thỏa mãn " + r"$\overrightarrow{MA}\cdot\overrightarrow{MB}=5$ là đường tròn có bán kính", "$3$", r"$\sqrt5$", "$9$", "$1$", r"$MI^2-\dfrac{AB^2}4=5\Rightarrow MI^2=9$."),
   C("Cho tam giác đều $ABC$ cạnh $a$. " + r"$\overrightarrow{AB}\cdot\overrightarrow{BC}+\overrightarrow{BC}\cdot\overrightarrow{CA}+\overrightarrow{CA}\cdot\overrightarrow{AB}$ bằng", r"$-\dfrac{3a^2}2$", r"$\dfrac{3a^2}2$", "$0$", r"$-\dfrac{a^2}2$", r"Mỗi tích bằng $a^2\cos120^\circ=-\dfrac{a^2}2$."),
   C(r"Cho $|\vec a|=|\vec b|=1$ và $(\vec a+2\vec b)\perp(5\vec a-4\vec b)$. Góc giữa $\vec a$ và $\vec b$ là", r"$60^\circ$", r"$45^\circ$", r"$90^\circ$", r"$120^\circ$", r"$5+6\vec a\cdot\vec b-8=0\Rightarrow\vec a\cdot\vec b=\dfrac12$."),
   C("Cho $A(1;2)$, $B(4;6)$. Diện tích tam giác $OAB$ là", "$1$", "$2$", "$7$", "$\\dfrac12$", r"$S=\dfrac12\sqrt{OA^2\cdot OB^2-(\overrightarrow{OA}\cdot\overrightarrow{OB})^2}=\dfrac12\sqrt{5\cdot52-16^2}=\dfrac12\sqrt4=1$."),
   C("Hai lực cùng tác dụng vào một vật, độ lớn 6 N và 10 N, hợp lực 14 N. Góc giữa hai lực là", r"$60^\circ$", r"$120^\circ$", r"$90^\circ$", r"$45^\circ$", r"$196=36+100+120\cos\alpha\Rightarrow\cos\alpha=\dfrac12$."),
  ], tf=[
   D(r"Một vật nặng trượt từ đỉnh dốc $A$ xuống chân dốc $B$, dốc dài 10 m, nghiêng $30^\circ$ so với phương ngang. Trọng lực $\vec P$ có độ lớn 50 N.", (r"Góc giữa $\vec P$ và $\overrightarrow{AB}$ là $60^\circ$.", True, r"$\vec P$ thẳng đứng hướng xuống, dốc nghiêng $30^\circ$ so với phương ngang."), ("Công của trọng lực là 250 J.", True, r"$50\cdot10\cdot\cos60^\circ$."), ("Chiều cao của dốc là 5 m.", True, r"$10\sin30^\circ$."), ("Phản lực vuông góc với mặt dốc sinh công 500 J.", False, "Lực vuông góc với hướng dịch chuyển sinh công bằng 0.")),
  ], sa=[
   S("Cho tam giác $ABC$ có $AB=2$, $AC=3$, $\\widehat A=60^\\circ$, $M$ là trung điểm của $BC$. Tính $4AM^2$.", 19, r"$4AM^2=(\overrightarrow{AB}+\overrightarrow{AC})^2=4+9+6=19$."),
   S("Cho $A(1;0)$, $B(3;4)$. Điểm $M$ thay đổi trên $Oy$. Tính giá trị nhỏ nhất của " + r"$\overrightarrow{MA}\cdot\overrightarrow{MB}$.", -1, "$M(0;m)$: $3+(-m)(4-m)=m^2-4m+3=(m-2)^2-1$."),
   S(r"Cho hình vuông $ABCD$ cạnh 4, $M$ là trung điểm của $BC$, $N$ thuộc cạnh $CD$ sao cho $AM\perp MN$. Tính độ dài $CN$.", 1, r"Chọn $A(0;0)$, $B(4;0)$, $C(4;4)$, $D(0;4)$: $M(4;2)$, $N(n;4)$. $(4;2)\cdot(n-4;2)=0\Rightarrow n=3$, $CN=1$."),
   S(r"Cho $|\vec a|=3$, $|\vec b|=2$, $(\vec a,\vec b)=60^\circ$. Tìm số $k$ để $(\vec a+k\vec b)\perp\vec a$.", -3, r"$9+3k=0$."),
  ], es=[
   E("Cho tứ giác $ABCD$. Chứng minh " + r"$\overrightarrow{AB}\cdot\overrightarrow{CD}+\overrightarrow{AC}\cdot\overrightarrow{DB}+\overrightarrow{AD}\cdot\overrightarrow{BC}=0$. Từ đó suy ra ba đường cao của một tam giác đồng quy.", r"Đặt $\vec b=\overrightarrow{AB}$, $\vec c=\overrightarrow{AC}$, $\vec d=\overrightarrow{AD}$. Tổng bằng $\vec b\cdot(\vec d-\vec c)+\vec c\cdot(\vec b-\vec d)+\vec d\cdot(\vec c-\vec b)=0$.<br>Gọi $D$ là giao của hai đường cao kẻ từ $B$, $C$ của tam giác $ABC$: $\overrightarrow{AC}\cdot\overrightarrow{DB}=0$, $\overrightarrow{AB}\cdot\overrightarrow{CD}=0$. Suy ra $\overrightarrow{AD}\cdot\overrightarrow{BC}=0$, tức là $D$ cũng thuộc đường cao kẻ từ $A$."),
   E("Cho $A(2;1)$, $B(-1;5)$, $C(6;4)$.<br>a) Tính $\\widehat{BAC}$.<br>b) Tính diện tích tam giác và tọa độ chân đường cao $K$ kẻ từ $A$.", r"a) $\overrightarrow{AB}=(-3;4)$, $\overrightarrow{AC}=(4;3)$, tích bằng 0 nên $\widehat{BAC}=90^\circ$.<br>b) $AB=AC=5$, $S=12{,}5$. Tam giác vuông cân tại $A$ nên $K$ là trung điểm $BC$: $K\left(\dfrac52;\dfrac92\right)$."),
   E("Cho tam giác $ABC$ đều cạnh 6, $M$ trên cạnh $BC$ với $BM=2$, $N$ trên cạnh $AB$ sao cho $CN\\perp AM$. Tính $AN$.", r"Đặt $\overrightarrow{AN}=t\overrightarrow{AB}$. $\overrightarrow{AM}=\dfrac23\overrightarrow{AB}+\dfrac13\overrightarrow{AC}$; $\overrightarrow{CN}=t\overrightarrow{AB}-\overrightarrow{AC}$; $\overrightarrow{AB}\cdot\overrightarrow{AC}=18$.<br>$\overrightarrow{AM}\cdot\overrightarrow{CN}=\dfrac23t\cdot36-\dfrac23\cdot18+\dfrac13t\cdot18-\dfrac13\cdot36=30t-24=0\Rightarrow t=\dfrac45$. Vậy $AN=4{,}8$."),
  ]),
]
