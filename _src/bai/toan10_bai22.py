# Toan 10 (KNTT, tap 2) - Bai 22. Ba duong conic: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
import math
KEY = "toan10-bai22"
EL = ve((-6, 6), (-4, 4), 26, vach=False, elip=[(0, 0, 5, 3)], diem=[(-4, 0, "F₁", "b"), (4, 0, "F₂", "b"), (3, 2.4, "M", "tr")], doan=[((-4, 0), (3, 2.4), DO), ((4, 0), (3, 2.4), DO)], chu=[(5, 0, "a", "tr"), (0, 3, "b", "tr")])
HY = ve((-5, 5), (-3.5, 3.5), 28, vach=False, do=[], diem=[(-3.3, 0, "F₁", "b"), (3.3, 0, "F₂", "b")], chu=[(2, 0, "a", "tl"), (-2, 0, "−a", "tr")],
        doan=[((s * 2 * math.cosh(t / 10), 1.6 * 1.64 * math.sinh(t / 10)), (s * 2 * math.cosh((t + 1) / 10), 1.6 * 1.64 * math.sinh((t + 1) / 10))) for s in (1, -1) for t in range(-10, 10)])
PA = ve((-2, 5), (-4, 4), 28, vach=False, doan=[(((t / 5) ** 2 / 4, t / 5), (((t + 1) / 5) ** 2 / 4, (t + 1) / 5)) for t in range(-19, 19)], dut=[((-1, -4), (-1, 4)), ((-1, 3), (2.25, 3))], diem=[(1, 0, "F", "b"), (2.25, 3, "M", "br"), (-1, 3, "H", "l")], chu=[(-1, -3.6, "Δ", "l")])
PHIEU = [
 chon("el", "Hoạt động 1. Elip", "Elip là tập hợp các điểm $M$ có tổng khoảng cách đến hai điểm cố định $F_1$, $F_2$ không đổi: $MF_1+MF_2=2a$ ($a\\gt c\\gt0$, $F_1F_2=2c$). $F_1,F_2$ là hai tiêu điểm, $2c$ là tiêu cự." + EL,
      r"<p>Xét elip $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$.</p><p>a) $a=$ [[5|25|3]], $b=$ [[3|9|5]], $c=\sqrt{a^2-b^2}=$ [[4|16|√34]].</p><p>b) Hai tiêu điểm là [[(−4; 0) và (4; 0)|(−5; 0) và (5; 0)|(0; −4) và (0; 4)]], tiêu cự bằng [[8|4|10]].</p><p>c) Với mọi điểm $M$ thuộc elip, $MF_1+MF_2=$ [[10|5|8]].</p>",
      r"Ghi nhớ: phương trình chính tắc của elip là $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$ với $a\gt b\gt0$; tiêu điểm $F_1(-c;0)$, $F_2(c;0)$, $c=\sqrt{a^2-b^2}$.", "I. Hình thành kiến thức"),
 chon("hy", "Hoạt động 2. Hypebol", "Hypebol là tập hợp các điểm $M$ thỏa mãn $|MF_1-MF_2|=2a$ ($0\\lt a\\lt c$, $F_1F_2=2c$)." + HY,
      r"<p>Xét hypebol $\dfrac{x^2}{16}-\dfrac{y^2}{9}=1$.</p><p>a) $a=$ [[4|16|3]], $b=$ [[3|9|4]], $c=\sqrt{a^2+b^2}=$ [[5|√7|25]].</p><p>b) Hai tiêu điểm là [[(−5; 0) và (5; 0)|(−4; 0) và (4; 0)|(−√7; 0) và (√7; 0)]], tiêu cự bằng [[10|5|8]].</p><p>c) Với mọi $M$ thuộc hypebol, $|MF_1-MF_2|=$ [[8|4|10]].</p>",
      r"Ghi nhớ: phương trình chính tắc của hypebol là $\dfrac{x^2}{a^2}-\dfrac{y^2}{b^2}=1$ với $a,b\gt0$; $c=\sqrt{a^2+b^2}$. Elip: $c^2=a^2-b^2$; hypebol: $c^2=a^2+b^2$. Đừng nhầm dấu."),
 chon("pa", "Hoạt động 3. Parabol", r"Parabol là tập hợp các điểm $M$ cách đều một điểm $F$ (tiêu điểm) và một đường thẳng $\Delta$ (đường chuẩn) không đi qua $F$." + PA,
      r"<p>Xét parabol $y^2=4x$.</p><p>a) So với $y^2=2px$: $p=$ [[2|4|1]].</p><p>b) Tiêu điểm $F$ [[(1; 0)|(2; 0)|(0; 1)]], đường chuẩn $\Delta$: [[x = −1|x = 1|y = −1]].</p><p>c) Điểm $M(4;4)$ thuộc parabol; $MF=$ [[5|4|3]] và khoảng cách từ $M$ đến $\Delta$ bằng [[5|4|3]].</p>",
      r"Ghi nhớ: phương trình chính tắc của parabol là $y^2=2px$ ($p\gt0$); tiêu điểm $F\left(\dfrac p2;0\right)$, đường chuẩn $x=-\dfrac p2$; $p$ là tham số tiêu."),
 chon("l1", "Bài 1. Nhận dạng conic", "Mỗi phương trình sau là phương trình chính tắc của đường nào?", hang((r"a) $\dfrac{x^2}{36}+\dfrac{y^2}{20}=1$", "[[Elip|Hypebol|Parabol|Không phải conic dạng chính tắc]]"), ("b) $y^2=10x$", "[[Parabol|Elip|Hypebol|Không phải conic dạng chính tắc]]"), (r"c) $\dfrac{x^2}{9}-\dfrac{y^2}{25}=1$", "[[Hypebol|Elip|Parabol|Không phải conic dạng chính tắc]]"), (r"d) $\dfrac{x^2}{4}+\dfrac{y^2}{9}=1$", "[[Không phải conic dạng chính tắc|Elip|Hypebol|Parabol]]")), r"Câu d: mẫu của $x^2$ nhỏ hơn mẫu của $y^2$, trái với điều kiện $a\gt b$.", "II. Luyện tập"),
 viet("l2", "Bài 2. Viết phương trình chính tắc", r"Viết phương trình chính tắc của:<br>a) elip đi qua $A(6;0)$ và có tiêu cự 8;<br>b) hypebol có một tiêu điểm $(13;0)$ và đi qua $(5;0)$;<br>c) parabol đi qua $M(2;4)$.",
      r"a) $a=6$, $c=4$, $b^2=36-16=20$: $\dfrac{x^2}{36}+\dfrac{y^2}{20}=1$.<br>b) $a=5$, $c=13$, $b^2=169-25=144$: $\dfrac{x^2}{25}-\dfrac{y^2}{144}=1$.<br>c) $16=2p\cdot2\Rightarrow p=4$: $y^2=8x$."),
 viet("l3", "Bài 3. Điểm trên elip", r"Cho elip $(E)\colon\dfrac{x^2}{100}+\dfrac{y^2}{36}=1$.<br>a) Tìm tiêu điểm, tiêu cự.<br>b) Tìm các điểm $M$ thuộc $(E)$ có hoành độ 8. Tính $MF_1$, $MF_2$.",
      r"a) $c=\sqrt{100-36}=8$: $F_1(-8;0)$, $F_2(8;0)$, tiêu cự 16.<br>b) $\dfrac{y^2}{36}=1-\dfrac{64}{100}=\dfrac{36}{100}\Rightarrow y=\pm3{,}6$. $M(8;\pm3{,}6)$. $MF_2=3{,}6$; $MF_1=20-3{,}6=16{,}4$."),
 viet("vd", "Bài 4. Đèn pha và cổng vòm", "a) Mặt cắt qua trục của một đèn pha là parabol, đường kính miệng đèn 20 cm, chiều sâu 5 cm. Bóng đèn đặt tại tiêu điểm. Tính khoảng cách từ bóng đèn đến đỉnh đèn.<br>b) Một đường hầm có mặt cắt là nửa elip, rộng 20 m, cao 6 m. Tính chiều cao của hầm tại điểm cách tâm 6 m (theo phương ngang).",
      r"a) $y^2=2px$ đi qua $(5;10)$: $100=10p\Rightarrow p=10$. Tiêu điểm cách đỉnh $\dfrac p2=5$ cm.<br>b) $\dfrac{x^2}{100}+\dfrac{y^2}{36}=1$. Với $x=6$: $y=6\sqrt{1-0{,}36}=4{,}8$ (m).", "III. Vận dụng"),
]
X = lambda a, b, d="+": r"$\dfrac{x^2}{%s}%s\dfrac{y^2}{%s}=1$" % (a, d, b)
BAI_TAP = [
 bo("toan10-bai22-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C("Phương trình nào là phương trình chính tắc của elip?", X(25, 16), X(25, 16, "-"), X(16, 25), "$y^2=16x$", "Elip: dấu cộng, $a^2\\gt b^2\\gt0$."),
   C("Phương trình nào là phương trình chính tắc của hypebol?", X(9, 16, "-"), X(16, 9), r"$\dfrac{x^2}9-\dfrac{y^2}{16}=-1$", "$x^2=9y$", "Hypebol: dấu trừ, vế phải bằng 1."),
   C("Phương trình nào là phương trình chính tắc của parabol?", "$y^2=6x$", "$y=6x^2$", "$y^2=-6x$", "$x^2=6y$", "$y^2=2px$ với $p\\gt0$; ở đây $p=3$."),
   C("Elip " + X(25, 16) + " có tiêu điểm là", "$F_1(-3;0),\\ F_2(3;0)$", "$F_1(-5;0),\\ F_2(5;0)$", "$F_1(0;-3),\\ F_2(0;3)$", r"$F_1(-\sqrt{41};0),\ F_2(\sqrt{41};0)$", "$c=\\sqrt{25-16}=3$."),
   C("Tiêu cự của elip " + X(169, 25) + " là", "$24$", "$12$", "$26$", "$10$", "$c=\\sqrt{169-25}=12$, tiêu cự $2c=24$."),
   C("Tiêu cự của hypebol " + X(36, 64, "-") + " là", "$20$", "$10$", r"$4\sqrt7$", "$12$", "$c=\\sqrt{36+64}=10$, tiêu cự $2c=20$."),
   C("Parabol $y^2=12x$ có tiêu điểm là", "$F(3;0)$", "$F(6;0)$", "$F(0;3)$", "$F(-3;0)$", r"$2p=12\Rightarrow p=6$, $F\left(\dfrac p2;0\right)=(3;0)$."),
   C("Đường chuẩn của parabol $y^2=8x$ là", "$x=-2$", "$x=2$", "$x=-4$", "$y=-2$", r"$p=4$, đường chuẩn $x=-\dfrac p2=-2$."),
   C("Điểm $M$ thuộc elip " + X(49, 9) + ". Tổng khoảng cách từ $M$ đến hai tiêu điểm là", "$14$", "$7$", "$49$", "$6$", "$MF_1+MF_2=2a=14$."),
   C("Điểm $M$ thuộc hypebol " + X(9, 7, "-") + ". Giá trị $|MF_1-MF_2|$ là", "$6$", "$3$", "$8$", "$9$", "$|MF_1-MF_2|=2a=6$."),
   C("Điểm nào thuộc parabol $y^2=4x$?", "$(4;-4)$", "$(1;4)$", "$(4;2)$", "$(2;4)$", "$(-4)^2=16=4\\cdot4$."),
   C("Elip " + X(16, 4) + " cắt trục tung tại các điểm", "$(0;-2)$ và $(0;2)$", "$(0;-4)$ và $(0;4)$", "$(-2;0)$ và $(2;0)$", "$(0;-1)$ và $(0;1)$", "$x=0\\Rightarrow y^2=4$."),
   C("Elip có $a=5$, $c=4$ có phương trình chính tắc là", X(25, 9), X(25, 16), X(25, 41), X(16, 9), "$b^2=a^2-c^2=25-16=9$."),
   C("Hypebol có $a=2$, $c=3$ có phương trình chính tắc là", X(4, 5, "-"), X(4, 9, "-"), X(4, 13, "-"), X(9, 4, "-"), "$b^2=c^2-a^2=9-4=5$."),
  ], tf=[
   D("Cho elip $(E)$: " + X(100, 64) + ".", ("$a=10$, $b=8$.", True, "$a^2=100$, $b^2=64$."), ("Tiêu cự của $(E)$ là 6.", False, "$c=6$ nên tiêu cự $2c=12$."), ("Điểm $A(-10;0)$ thuộc $(E)$.", True, r"$\dfrac{100}{100}+0=1$."), ("Nếu $M\\in(E)$ và $MF_1=7$ thì $MF_2=13$.", True, "$MF_1+MF_2=20$.")),
   D("Cho parabol $(P)\\colon y^2=16x$.", ("Tham số tiêu $p=8$.", True, "$2p=16$."), ("Tiêu điểm là $F(4;0)$.", True, "$\\dfrac p2=4$."), ("Đường chuẩn là $x=4$.", False, "Đường chuẩn $x=-4$."), ("Điểm $M(1;4)$ thuộc $(P)$ và $MF=5$.", True, r"$16=16\cdot1$; $MF=x_M+\dfrac p2=5$.")),
  ], sa=[
   S("Tính tiêu cự của elip " + X(289, 64) + ".", 30, "$c=\\sqrt{289-64}=15$, $2c=30$."),
   S("Parabol $y^2=2px$ đi qua điểm $A(3;6)$. Tìm $p$.", 6, "$36=6p\\Leftrightarrow p=6$."),
   S("Hypebol " + X(144, 25, "-") + " có tiêu điểm $F_2(c;0)$ với $c$ bằng bao nhiêu?", 13, "$c=\\sqrt{144+25}=13$."),
  ]),
 bo("toan10-bai22-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C("Elip có một tiêu điểm $F_2(3;0)$ và đi qua $B(0;4)$ có phương trình chính tắc là", X(25, 16), X(16, 9), X(25, 9), X(16, 7), "$c=3$, $b=4$, $a^2=16+9=25$."),
   C("Elip có tiêu cự 10 và $MF_1+MF_2=26$ với mọi $M$ thuộc elip có phương trình chính tắc là", X(169, 144), X(169, 25), X(676, 576), X(144, 25), "$a=13$, $c=5$, $b^2=144$."),
   C("Hypebol có tiêu cự $2\\sqrt{13}$ và đi qua $A(3;0)$ có phương trình chính tắc là", X(9, 4, "-"), X(4, 9, "-"), X(9, 13, "-"), X(9, 22, "-"), "$a=3$, $c^2=13$, $b^2=4$."),
   C("Parabol có đường chuẩn $x=-5$ có phương trình chính tắc là", "$y^2=20x$", "$y^2=10x$", "$y^2=5x$", "$y^2=-20x$", r"$\dfrac p2=5\Rightarrow p=10$, $y^2=20x$."),
   C("Khoảng cách từ tiêu điểm đến đường chuẩn của parabol $y^2=14x$ là", "$7$", "$14$", "$3{,}5$", "$28$", "Khoảng cách này bằng tham số tiêu $p=7$."),
   C("Điểm $M$ thuộc parabol $y^2=8x$ và $MF=6$. Hoành độ của $M$ là", "$4$", "$6$", "$8$", "$2$", "$MF=x_M+2=6$."),
   C("Elip " + X(25, 9) + " và đường thẳng $x=4$ cắt nhau tại hai điểm, khoảng cách giữa hai điểm đó là", r"$\dfrac{18}5$", r"$\dfrac95$", "$6$", r"$\dfrac{36}5$", r"$y^2=9\left(1-\dfrac{16}{25}\right)=\dfrac{81}{25}$, $y=\pm\dfrac95$."),
   C("Cho elip có phương trình $x^2+4y^2=16$. Tiêu cự của elip là", r"$4\sqrt3$", r"$2\sqrt3$", "$8$", r"$4\sqrt5$", r"$\dfrac{x^2}{16}+\dfrac{y^2}4=1$: $c=\sqrt{12}=2\sqrt3$, tiêu cự $4\sqrt3$."),
   C("Hypebol $(H)\\colon4x^2-9y^2=36$ có tiêu điểm là", r"$(\pm\sqrt{13};0)$", r"$(\pm\sqrt5;0)$", "$(\\pm3;0)$", r"$(\pm13;0)$", r"$\dfrac{x^2}9-\dfrac{y^2}4=1$: $c=\sqrt{13}$."),
   C("Trong vật lí, chùm tia sáng đi từ tiêu điểm của gương parabol sau khi phản xạ sẽ", "song song với trục của parabol", "hội tụ tại tiêu điểm", "hội tụ tại đỉnh", "vuông góc với trục của parabol", "Tính chất quang học của parabol, được dùng làm đèn pha, chảo thu sóng."),
  ], tf=[
   D("Cho hypebol $(H)$: " + X(64, 36, "-") + ".", ("Hai tiêu điểm là $(-10;0)$ và $(10;0)$.", True, "$c=\\sqrt{64+36}=10$."), ("$(H)$ cắt trục tung tại hai điểm.", False, r"$x=0$: $-\dfrac{y^2}{36}=1$ vô nghiệm."), ("Nếu $M\\in(H)$, $MF_1=20$ thì $MF_2$ bằng 4 hoặc 36.", True, "$|MF_1-MF_2|=16$."), ("Điểm $(10;4{,}5)$ thuộc $(H)$.", True, r"$\dfrac{100}{64}-\dfrac{20{,}25}{36}=1{,}5625-0{,}5625=1$.")),
   D("Quỹ đạo của Trái Đất quanh Mặt Trời là elip, Mặt Trời là một tiêu điểm. Khoảng cách gần nhất khoảng 147 triệu km, xa nhất khoảng 152 triệu km.", ("$a-c=147$ và $a+c=152$ (triệu km).", True, "Điểm gần nhất, xa nhất là hai đầu trục lớn."), ("$a=149{,}5$ (triệu km).", True, "$(147+152):2$."), ("$c=5$ (triệu km).", False, "$c=(152-147):2=2{,}5$."), ("$b$ nhỏ hơn $a$ rất ít.", True, r"$b=\sqrt{149{,}5^2-2{,}5^2}\approx149{,}48$.")),
  ], sa=[
   S("Elip $\\dfrac{x^2}{a^2}+\\dfrac{y^2}{b^2}=1$ có $F_1F_2=6$ và đi qua $A(5;0)$. Tính $b$.", 4, "$a=5$, $c=3$, $b=4$."),
   S("Cho elip " + X(25, 9) + ". Điểm $M$ thuộc elip có $MF_1=4MF_2$. Tính $MF_2$.", 2, "$MF_1+MF_2=10\\Rightarrow5MF_2=10$."),
   S("Tìm hoành độ dương của điểm $M$ thuộc hypebol " + X(4, 12, "-") + " có tung độ 6.", 4, r"$\dfrac{x^2}4=1+3=4\Rightarrow x^2=16$."),
   S("Một chảo thu sóng có mặt cắt parabol, đường kính miệng 120 cm, sâu 30 cm. Bộ thu đặt tại tiêu điểm cách đỉnh bao nhiêu xăngtimét?", 30, r"$60^2=2p\cdot30\Rightarrow p=60$, khoảng cách $\dfrac p2=30$.", "cm"),
  ], es=[
   E(r"Viết phương trình chính tắc của elip đi qua hai điểm $M(4;\sqrt3)$ và $N(2\sqrt2;-3)$.", r"Đặt $u=\dfrac1{a^2}$, $v=\dfrac1{b^2}$: $16u+3v=1$, $8u+9v=1$. Nhân phương trình đầu với 3 rồi trừ: $40u=2\Rightarrow u=\dfrac1{20}$, $v=\dfrac1{15}$. Elip $\dfrac{x^2}{20}+\dfrac{y^2}{15}=1$ (thỏa mãn $a\gt b$)."),
   E("Cho parabol $(P)\\colon y^2=4x$ và đường thẳng $d\\colon y=x-1$.<br>a) Chứng minh $d$ đi qua tiêu điểm của $(P)$.<br>b) $d$ cắt $(P)$ tại $A$, $B$. Tính $AB$.", r"a) $F(1;0)$: $0=1-1$ đúng.<br>b) $(x-1)^2=4x\Leftrightarrow x^2-6x+1=0$, $x_A+x_B=6$. $AB=AF+BF=(x_A+1)+(x_B+1)=8$."),
  ]),
 bo("toan10-bai22-vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
   C("Hai trạm vô tuyến $A$, $B$ cách nhau 300 km cùng phát tín hiệu. Tàu thu tín hiệu từ $A$ sớm hơn từ $B$ một khoảng thời gian không đổi khi di chuyển. Tàu chạy trên một nhánh của", "hypebol", "elip", "parabol", "đường tròn", "Hiệu khoảng cách $MB-MA$ không đổi nên $M$ thuộc một nhánh hypebol có tiêu điểm $A$, $B$."),
   C("Cho elip " + X(25, 9) + " có $M$ thuộc elip và $MF_1\\perp MF_2$. Diện tích tam giác $MF_1F_2$ là", "$9$", "$18$", "$12$", "$16$", "$MF_1+MF_2=10$, $MF_1^2+MF_2^2=64$ nên $2MF_1\\cdot MF_2=36$. $S=\\dfrac12MF_1\\cdot MF_2=9$."),
   C("Một phòng có vòm trần hình nửa elip, hai người đứng tại hai tiêu điểm nghe rõ tiếng thì thầm của nhau. Phòng dài 30 m (theo trục lớn), cao 9 m. Hai người cách nhau", "$24$ m", "$12$ m", "$18$ m", "$30$ m", "$a=15$, $b=9$, $c=12$, $2c=24$."),
   C("Điểm $M$ thuộc parabol $y^2=4x$ có khoảng cách đến $A(3;0)$ nhỏ nhất. Khoảng cách đó là", r"$2\sqrt2$", "$3$", "$2$", r"$\sqrt5$", "$MA^2=(x-3)^2+4x=x^2-2x+9=(x-1)^2+8\\ge8$."),
   C("Nếu hypebol $\\dfrac{x^2}{a^2}-\\dfrac{y^2}{b^2}=1$ có $a=b$ và tiêu cự 8 thì $a$ bằng", r"$2\sqrt2$", "$4$", r"$4\sqrt2$", "$2$", "$c=4$, $c^2=2a^2=16\\Rightarrow a=2\\sqrt2$."),
   C("Tam giác $ABC$ có $B(-3;0)$, $C(3;0)$ và chu vi 16. Đỉnh $A$ thuộc elip", X(25, 16), X(64, 55), X(25, 9), X(16, 7), "$AB+AC=10=2a$, $c=3$, $b^2=16$."),
  ], tf=[
   D("Một cầu treo có dây cáp chính dạng parabol; hai trụ cách nhau 200 m, dây treo ở độ cao 52 m trên mỗi trụ, điểm thấp nhất của dây cao 2 m so với mặt cầu. Chọn gốc tọa độ tại điểm thấp nhất của dây, trục $Ox$ hướng thẳng đứng lên trên, phương trình dây $y^2=2px$ (mét).", ("Dây đi qua điểm $(50;100)$.", True, "Cao hơn đỉnh $52-2=50$ m, cách trục đối xứng 100 m."), ("$p=100$.", True, "$100^2=2p\\cdot50\\Rightarrow p=100$."), ("Tại vị trí cách trụ 40 m, dây cao 18 m so với mặt cầu.", False, r"$y=60$: $x=\dfrac{3600}{200}=18$, cộng 2 m được 20 m."), ("Tiêu điểm cách đỉnh 50 m.", True, r"$\dfrac p2=50$.")),
  ], sa=[
   S("Hầm có mặt cắt nửa elip rộng 16 m, cao 5 m. Xe tải rộng 6 m, chở hàng cao $h$ (m), đi vào chính giữa hầm. Tính $h$ lớn nhất, làm tròn xuống đến hàng phần mười.", 4.6, r"$\dfrac{x^2}{64}+\dfrac{y^2}{25}=1$, $x=3$: $y=5\sqrt{1-\dfrac9{64}}\approx4{,}635$. Làm tròn xuống 4,6.", "m"),
   S("Một vệ tinh bay quanh Trái Đất theo quỹ đạo elip, tâm Trái Đất là một tiêu điểm. Khoảng cách từ vệ tinh đến tâm Trái Đất nhỏ nhất là 7 nghìn km, lớn nhất là 13 nghìn km. Tính tiêu cự của quỹ đạo (nghìn km).", 6, "$a-c=7$, $a+c=13$ nên $2c=6$.", "nghìn km"),
   S("Parabol $y^2=2px$ có dây cung qua tiêu điểm và vuông góc với $Ox$ dài 12. Tìm $p$.", 6, r"Tại $x=\dfrac p2$: $y=\pm p$, dây dài $2p=12$."),
   S("Cho elip " + X(100, 36) + ". Hình chữ nhật có bốn đỉnh thuộc elip, các cạnh song song với hai trục, một đỉnh có hoành độ 6. Tính diện tích hình chữ nhật.", 115.2, r"$y=6\sqrt{1-0{,}36}=4{,}8$. Diện tích $12\cdot9{,}6=115{,}2$."),
  ], es=[
   E("Hai trạm ra-đa $A$, $B$ nằm trên bờ biển thẳng, cách nhau 200 km. Hai trạm cùng phát tín hiệu với tốc độ 292 000 km/s. Một tàu thủy nhận tín hiệu từ $B$ sớm hơn từ $A$ 0,0005 giây và đang ở trên đường vuông góc với bờ tại $B$. Tính khoảng cách từ tàu đến bờ (làm tròn đến hàng đơn vị).", r"$MA-MB=292000\cdot0{,}0005=146$ (km) $=2a$ nên $a=73$; $c=100$, $b^2=100^2-73^2=4671$. Tàu thuộc hypebol $\dfrac{x^2}{5329}-\dfrac{y^2}{4671}=1$ với $x=100$:<br>$y^2=4671\left(\dfrac{10000}{5329}-1\right)=\dfrac{4671^2}{5329}$, $y=\dfrac{4671}{73}\approx64$ (km)."),
   E("Cho elip $(E)\\colon\\dfrac{x^2}{16}+\\dfrac{y^2}{7}=1$.<br>a) Tìm tiêu điểm của $(E)$.<br>b) Với $M(x_0;y_0)$ thuộc $(E)$, chứng minh $MF_2=4-\\dfrac34x_0$.", r"a) $c=\sqrt{16-7}=3$: $F_1(-3;0)$, $F_2(3;0)$.<br>b) $MF_1^2-MF_2^2=(x_0+3)^2-(x_0-3)^2=12x_0$. Mà $MF_1+MF_2=8$ nên $MF_1-MF_2=\dfrac{12x_0}8=\dfrac32x_0$. Suy ra $MF_2=\dfrac12\left(8-\dfrac32x_0\right)=4-\dfrac34x_0$."),
   E("Bác Nam muốn làm một bồn hoa hình elip trên mảnh đất hình chữ nhật 10 m × 8 m (elip tiếp xúc bốn cạnh). Bác đóng hai cọc tại hai tiêu điểm và dùng một vòng dây kín quàng qua hai cọc để vẽ. Hai cọc cách nhau bao nhiêu và vòng dây dài bao nhiêu?", r"$a=5$, $b=4$, $c=3$. Hai cọc cách nhau $2c=6$ m.<br>Vòng dây kín tạo tam giác $MF_1F_2$ nên dài $2a+2c=10+6=16$ (m)."),
  ]),
]
