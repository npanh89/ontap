# Toan 10 (KNTT, tap 1) - Bai 6. He thuc luong trong tam giac: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai6"
def tg(A, B, C, c="", a="", b="", ten="ABC", them=(), s=42, dut=(), chu=()):
    xs = [p[0] for p in (A, B, C)]; ys = [p[1] for p in (A, B, C)]
    m = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    return ve((min(xs) - .6, max(xs) + .6), (min(ys) - .6, max(ys) + .6), s=s, truc=False, doan=[(A, B), (B, C), (C, A)], dut=list(dut), diem=[(*A, ten[0], "t"), (*B, ten[1], "bl"), (*C, ten[2], "br")] + list(them), chu=[(*m(A, B), c, "tl"), (*m(B, C), a, "b"), (*m(C, A), b, "tr")] + list(chu))
H1 = tg((1.6, 3), (0, 0), (5, 0), "c", "a", "b")
H2 = tg((1.25, 2.165), (0, 0), (4, 0), "5", "?", "8", s=52)
PHIEU = [
 chon("cos", "Hoạt động 1. Định lí côsin", "Cho tam giác $ABC$ với $BC=a$, $CA=b$, $AB=c$." + H1,
      r"<p>a) $a^2=b^2+c^2-$ [[2bc·cos A|2bc·sin A|bc·cos A]]; $b^2=c^2+a^2-$ [[2ca·cos B|2ca·cos A|2ab·cos B]].</p><p>b) Khi $A=90^\circ$ thì $\cos A=$ [[0|1|−1]], định lí côsin trở thành định lí [[Pythagore|Thalès|sin]].</p><p>c) Suy ra $\cos A=\dfrac{b^2+c^2-a^2}{2bc}$. Với $a=7$, $b=5$, $c=8$: $\cos A=$ [[1/2|−1/2|2/5]], $A=$ [[60°|120°|45°]].</p>", phan="I. Hình thành kiến thức"),
 chon("sin", "Hoạt động 2. Định lí sin", "Gọi $R$ là bán kính đường tròn ngoại tiếp tam giác $ABC$.",
      r"<p>$\dfrac a{\sin A}=\dfrac b{\sin B}=\dfrac c{\sin C}=$ [[2R|R|4R]].</p><p>Áp dụng: $a=10$, $A=30^\circ$ thì $R=$ [[10|20|5]]. Nếu thêm $B=45^\circ$ thì $b=2R\sin B=$ [[10√2|20√2|5√2]].</p>"),
 chon("s", "Hoạt động 3. Diện tích tam giác", r"Gọi $r$ là bán kính đường tròn nội tiếp, $p=\dfrac{a+b+c}2$ là nửa chu vi.",
      r"<p>$S=\dfrac12ab\,\cdot$ [[sin C|cos C|sin A]] $=\dfrac{abc}{4R}=$ [[pr|2pr|pR]] $=\sqrt{p(p-a)(p-b)(p-c)}$ (công thức Heron).</p><p>Áp dụng với $a=13$, $b=14$, $c=15$: $p=$ [[21|42|20]], $S=$ [[84|168|42]], $r=$ [[4|2|8]], $R=$ [[8,125|16,25|4]].</p>"),
 chon("gt", "Hoạt động 4. Giải tam giác", "Chọn định lí nên dùng đầu tiên khi biết các yếu tố sau.", hang(("a) Hai cạnh và góc xen giữa", "[[Định lí côsin|Định lí sin]]"), ("b) Một cạnh và hai góc", "[[Định lí sin|Định lí côsin]]"), ("c) Ba cạnh", "[[Định lí côsin|Định lí sin]]")), "Giải tam giác là tìm số đo các cạnh và các góc còn lại khi biết đủ yếu tố xác định tam giác."),
 viet("l1", "Bài 1. Biết hai cạnh và góc xen giữa", r"Cho tam giác $ABC$ có $AB=5$, $AC=8$, $A=60^\circ$." + H2 + "Tính $BC$, diện tích $S$, bán kính $R$ và đường cao $h_a$ kẻ từ $A$.", r"$BC^2=25+64-2\cdot5\cdot8\cdot\dfrac12=49\Rightarrow BC=7$.<br>$S=\dfrac12\cdot5\cdot8\cdot\sin60^\circ=10\sqrt3$.<br>$R=\dfrac{BC}{2\sin A}=\dfrac7{\sqrt3}=\dfrac{7\sqrt3}3$.<br>$h_a=\dfrac{2S}{BC}=\dfrac{20\sqrt3}7$.", "II. Luyện tập"),
 viet("l2", "Bài 2. Biết một cạnh và hai góc", r"Cho tam giác $ABC$ có $A=75^\circ$, $B=45^\circ$, $AB=6$. Tính $C$, $AC$ và $R$.", r"$C=180^\circ-75^\circ-45^\circ=60^\circ$.<br>$\dfrac{AC}{\sin45^\circ}=\dfrac6{\sin60^\circ}\Rightarrow AC=\dfrac{6\cdot\frac{\sqrt2}2}{\frac{\sqrt3}2}=2\sqrt6$.<br>$R=\dfrac6{2\sin60^\circ}=2\sqrt3$."),
 viet("vd", "Bài 3. Đo khoảng cách qua hồ", "Để đo khoảng cách giữa hai điểm $A$, $B$ ở hai bên hồ, người ta chọn điểm $C$ sao cho $CA=60$ m, $CB=100$ m và $\\widehat{ACB}=120^\\circ$. Tính $AB$.", r"$AB^2=60^2+100^2-2\cdot60\cdot100\cdot\cos120^\circ=3600+10000+6000=19600\Rightarrow AB=140$ m.", "III. Vận dụng"),
]
T = "Cho tam giác $ABC$ với $BC=a$, $CA=b$, $AB=c$. "
BAI_TAP = [
 bo("toan10-bai6-cb", "Bài tập cơ bản", "Cơ bản", 45, mc=[
   C(T + "Công thức nào đúng?", r"$a^2=b^2+c^2-2bc\cos A$", r"$a^2=b^2+c^2+2bc\cos A$", r"$a^2=b^2+c^2-2bc\sin A$", r"$a^2=b^2+c^2-bc\cos A$", "Định lí côsin."),
   C(T + "Công thức tính $\\cos B$ là", r"$\dfrac{a^2+c^2-b^2}{2ac}$", r"$\dfrac{a^2+b^2-c^2}{2ab}$", r"$\dfrac{b^2+c^2-a^2}{2bc}$", r"$\dfrac{a^2+c^2+b^2}{2ac}$", "Suy ra từ $b^2=a^2+c^2-2ac\\cos B$."),
   C("Khẳng định nào đúng với $R$ là bán kính đường tròn ngoại tiếp tam giác $ABC$?", r"$\dfrac a{\sin A}=2R$", r"$\dfrac a{\sin A}=R$", r"$a=R\sin A$", r"$\dfrac{\sin A}a=2R$", "Định lí sin."),
   C("Công thức diện tích tam giác nào đúng?", r"$S=\dfrac12bc\sin A$", r"$S=bc\sin A$", r"$S=\dfrac12bc\cos A$", r"$S=\dfrac12ab\sin A$", "Nửa tích hai cạnh với sin góc xen giữa."),
   C(r"Tam giác $ABC$ có $AB=3$, $AC=4$, $A=60^\circ$. Độ dài $BC$ là", r"$\sqrt{13}$", r"$\sqrt{37}$", "$5$", "$13$", r"$9+16-2\cdot3\cdot4\cdot\dfrac12=13$."),
   C(r"Tam giác $ABC$ có $BC=6$, $A=30^\circ$. Bán kính $R$ bằng", "$6$", "$3$", "$12$", r"$6\sqrt3$", r"$R=\dfrac6{2\sin30^\circ}=6$."),
   C(r"Tam giác $ABC$ có $AB=6$, $AC=10$, $A=150^\circ$. Diện tích là", "$15$", "$30$", r"$15\sqrt3$", "$60$", r"$\dfrac12\cdot6\cdot10\cdot\dfrac12=15$."),
   C("Tam giác có ba cạnh 3, 4, 6. Góc lớn nhất là góc", "tù", "nhọn", "vuông", "không xác định được", "$3^2+4^2-6^2=-11\\lt0$ nên góc đối diện cạnh 6 là góc tù."),
   C("Tam giác có ba cạnh 5, 6, 7. Diện tích bằng", r"$6\sqrt6$", r"$6\sqrt3$", "$15$", r"$9\sqrt6$", r"$p=9$; $S=\sqrt{9\cdot4\cdot3\cdot2}=\sqrt{216}=6\sqrt6$."),
   C("Tam giác có diện tích 24, chu vi 24. Bán kính đường tròn nội tiếp là", "$2$", "$1$", "$4$", "$0{,}5$", r"$p=12$; $r=\dfrac Sp=2$."),
   C(r"Tam giác $ABC$ có $B=60^\circ$, $C=45^\circ$, $AB=4$. Độ dài $AC$ là", r"$2\sqrt6$", r"$\dfrac{4\sqrt6}3$", r"$4\sqrt2$", r"$2\sqrt3$", r"$AC=\dfrac{AB\sin B}{\sin C}=\dfrac{4\cdot\frac{\sqrt3}2}{\frac{\sqrt2}2}=2\sqrt6$."),
   C("Khi biết độ dài ba cạnh, để tính một góc ta dùng", "định lí côsin", "định lí sin", "định lí Thalès", "công thức $S=pr$", r"$\cos A=\dfrac{b^2+c^2-a^2}{2bc}$."),
   C(r"Tam giác $ABC$ có $a=\sqrt3$, $b=1$, $c=1$. Góc $A$ bằng", r"$120^\circ$", r"$60^\circ$", r"$90^\circ$", r"$150^\circ$", r"$\cos A=\dfrac{1+1-3}2=-\dfrac12$."),
   C("Tam giác đều cạnh $6$ có bán kính đường tròn ngoại tiếp là", r"$2\sqrt3$", r"$\sqrt3$", r"$3\sqrt3$", "$6$", r"$R=\dfrac6{2\sin60^\circ}=\dfrac6{\sqrt3}=2\sqrt3$."),
  ], tf=[
   D(r"Cho tam giác $ABC$ có $AB=5$, $AC=8$, $A=60^\circ$." + H2, ("$BC=7$.", True, "$25+64-40=49$."), (r"Diện tích bằng $10\sqrt3$.", True, r"$\dfrac12\cdot5\cdot8\cdot\dfrac{\sqrt3}2$."), ("Góc $B$ là góc tù.", False, r"$\cos B=\dfrac{25+49-64}{70}=\dfrac17\gt0$."), (r"$R=\dfrac{7\sqrt3}3$.", True, r"$\dfrac7{2\sin60^\circ}$.")),
   D("Cho tam giác có ba cạnh 13, 14, 15.", ("Nửa chu vi là 21.", True, "$42:2$."), ("Diện tích là 84.", True, r"$\sqrt{21\cdot8\cdot7\cdot6}=84$."), ("Bán kính đường tròn nội tiếp là 8.", False, "$84:21=4$."), ("Đường cao ứng với cạnh 14 dài 12.", True, "$2\\cdot84:14=12$.")),
  ], sa=[
   S(r"Tam giác $ABC$ có $AB=7$, $AC=15$, $A=120^\circ$. Tính $BC^2$.", 379, r"$49+225+105=379$."),
   S("Tam giác có ba cạnh 7, 8, 9 có diện tích $k\\sqrt5$. Tìm $k$.", 12, r"$p=12$; $S=\sqrt{12\cdot5\cdot4\cdot3}=\sqrt{720}=12\sqrt5$."),
   S(r"Tam giác có $a=8$, $b=5$, $c=7$. Tính số đo góc $C$ (độ).", 60, r"$\cos C=\dfrac{64+25-49}{80}=\dfrac12$.", "độ"),
  ]),
 bo("toan10-bai6-lt", "Bài tập luyện thêm", "Vừa", 50, mc=[
   C("Tam giác $ABC$ thỏa mãn $a^2=b^2+c^2+bc$. Góc $A$ bằng", r"$120^\circ$", r"$60^\circ$", r"$150^\circ$", r"$30^\circ$", r"$-2bc\cos A=bc\Rightarrow\cos A=-\dfrac12$."),
   C("Tam giác có ba cạnh 6, 8, 10 có $R$ và $r$ lần lượt là", "$5$ và $2$", "$10$ và $2$", "$5$ và $4$", "$2$ và $5$", "Tam giác vuông: $R=5$; $S=24$, $p=12$, $r=2$."),
   C(r"Tam giác $ABC$ có $\sin A:\sin B:\sin C=3:5:7$. Góc lớn nhất bằng", r"$120^\circ$", r"$150^\circ$", r"$90^\circ$", r"$135^\circ$", r"$a:b:c=3:5:7$; $\cos C=\dfrac{9+25-49}{30}=-\dfrac12$."),
   C(r"Tam giác $ABC$ có $S=10$, $b=5$, $c=8$, góc $A$ tù. Góc $A$ bằng", r"$150^\circ$", r"$30^\circ$", r"$120^\circ$", r"$135^\circ$", r"$\sin A=\dfrac{2S}{bc}=\dfrac12$, $A$ tù."),
   C(r"Hình bình hành có hai cạnh 4 và 6, góc nhọn $60^\circ$. Diện tích là", r"$12\sqrt3$", r"$6\sqrt3$", "$24$", "$12$", r"$4\cdot6\cdot\sin60^\circ$."),
   C(r"Hình bình hành có hai cạnh 3 và 5, góc nhọn $60^\circ$. Đường chéo dài bằng", "$7$", r"$\sqrt{19}$", "$8$", r"$\sqrt{34}$", r"Đối diện góc $120^\circ$: $9+25+15=49$."),
   C("Tam giác $ABC$ có $AB=4$, $BC=6$, $CA=5$. Gọi $M$ là trung điểm của $BC$. Giá trị $AM^2$ là", r"$\dfrac{23}2$", r"$\dfrac{41}2$", r"$\dfrac{59}2$", "$16$", r"$\cos B=\dfrac{16+36-25}{48}=\dfrac9{16}$; $AM^2=16+9-2\cdot4\cdot3\cdot\dfrac9{16}=\dfrac{23}2$."),
   C("Nếu tăng cạnh $b$ gấp 2, cạnh $c$ gấp 3, giữ nguyên góc $A$ thì diện tích tam giác tăng", "6 lần", "5 lần", "2 lần", "36 lần", r"$S=\dfrac12bc\sin A$."),
   C(r"Tam giác $ABC$ có $a=2R\sin B$. Tam giác đó là", "tam giác cân tại $C$", "tam giác cân tại $A$", "tam giác vuông tại $A$", "tam giác đều", r"$b=2R\sin B$ nên $a=b$."),
   C("Tam giác có ba cạnh $5$, $12$, $x$ ($x$ nguyên) có góc đối diện cạnh $x$ tù. Giá trị nhỏ nhất của $x$ là", "$14$", "$13$", "$16$", "$15$", "$x^2\\gt169$ và $x\\lt17$: nhỏ nhất là 14."),
  ], tf=[
   D(r"Hai tàu rời cảng $O$ cùng lúc, đi theo hai hướng tạo với nhau góc $60^\circ$. Tàu I chạy 30 km/h, tàu II chạy 40 km/h.", ("Sau 2 giờ, tàu I cách cảng 60 km.", True, "$30\\cdot2$."), (r"Sau 2 giờ, khoảng cách hai tàu là $20\sqrt{13}$ km.", True, r"$60^2+80^2-60\cdot80=5200$; $\sqrt{5200}=20\sqrt{13}$."), ("Khoảng cách đó lớn hơn 75 km.", False, r"$20\sqrt{13}\approx72{,}1$."), (r"Nếu hai hướng vuông góc thì khoảng cách sau 2 giờ là 100 km.", True, r"$\sqrt{60^2+80^2}$.")),
   D("Cho tam giác $ABC$ có $a=7$, $b=8$, $c=5$.", (r"$A=60^\circ$.", True, r"$\cos A=\dfrac{64+25-49}{80}=\dfrac12$."), (r"$S=10\sqrt3$.", True, r"$\dfrac12\cdot8\cdot5\cdot\dfrac{\sqrt3}2$."), (r"$r=\sqrt3$.", True, r"$p=10$."), (r"$R=\dfrac{14\sqrt3}3$.", False, r"$R=\dfrac7{2\sin60^\circ}=\dfrac{7\sqrt3}3$.")),
  ], sa=[
   S(r"Từ hai vị trí $A$, $B$ cách nhau 100 m trên bờ sông, người ta ngắm điểm $C$ bên kia sông: $\widehat{CAB}=75^\circ$, $\widehat{CBA}=60^\circ$. Tính $AC$ (làm tròn đến hàng đơn vị của mét).", 122, r"$C=45^\circ$; $AC=\dfrac{100\sin60^\circ}{\sin45^\circ}=50\sqrt6\approx122{,}47$.", "m"),
   S("Tam giác có ba cạnh 9, 10, 17. Tính độ dài đường cao ngắn nhất nhân với 17.", 72, r"$p=18$; $S=\sqrt{18\cdot9\cdot8\cdot1}=36$; đường cao ứng với cạnh 17: $h\cdot17=2S=72$."),
   S(r"Tam giác $ABC$ có $AB=8$, $B=60^\circ$, $BC=5$. Tính chu vi tam giác.", 20, r"$AC^2=64+25-40=49$; chu vi $8+5+7=20$."),
   S(r"Một tam giác có $R=10$, $A=30^\circ$, $B=90^\circ$. Tính $a+b$.", 30, r"$a=20\sin30^\circ=10$; $b=20\sin90^\circ=20$."),
  ], es=[
   E(r"Giải tam giác $ABC$ biết $b=\sqrt2$, $c=1+\sqrt3$, $A=45^\circ$.", r"$a^2=2+(1+\sqrt3)^2-2\sqrt2(1+\sqrt3)\cdot\dfrac{\sqrt2}2=2+4+2\sqrt3-2-2\sqrt3=4\Rightarrow a=2$.<br>$\sin B=\dfrac{b\sin A}a=\dfrac{\sqrt2\cdot\frac{\sqrt2}2}2=\dfrac12$. Vì $b\lt a$ nên $B\lt A$, $B=30^\circ$.<br>$C=180^\circ-45^\circ-30^\circ=105^\circ$."),
   E(r"Từ đỉnh $A$ của tòa nhà cao $30$ m, người ta nhìn thấy đỉnh $C$ của một tháp với góc nâng $30^\circ$ và chân $D$ của tháp với góc hạ $45^\circ$. Tòa nhà và tháp cùng nằm trên mặt đất bằng phẳng. Tính chiều cao của tháp.", r"Khoảng cách từ tòa nhà đến tháp: $d=\dfrac{30}{\tan45^\circ}=30$ m. Phần tháp cao hơn $A$: $30\tan30^\circ=10\sqrt3$. Tháp cao $30+10\sqrt3\approx47{,}3$ m."),
  ]),
 bo("toan10-bai6-vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
   C(r"Tam giác $ABC$ thỏa mãn $b\cos B=c\cos C$. Tam giác đó", "cân hoặc vuông tại $A$", "chỉ có thể cân tại $A$", "chỉ có thể vuông tại $A$", "đều", r"$b^2(a^2+c^2-b^2)=c^2(a^2+b^2-c^2)\Leftrightarrow(b^2-c^2)(a^2-b^2-c^2)=0$."),
   C("Tam giác $ABC$ có $AB=6$, $AC=8$, diện tích lớn nhất có thể của nó là", "$24$", "$48$", r"$12\sqrt3$", "$20$", r"$S=24\sin A\le24$, dấu bằng khi $A=90^\circ$."),
   C(r"Tam giác $ABC$ có $AB=3$, $AC=6$, $A=60^\circ$. Độ dài đường phân giác trong $AD$ là", r"$2\sqrt3$", r"$3\sqrt3$", r"$\sqrt3$", "$4$", r"$S_{ABC}=S_{ABD}+S_{ACD}$: $\dfrac12\cdot18\sin60^\circ=\dfrac12AD(3+6)\sin30^\circ\Rightarrow AD=2\sqrt3$."),
   C(r"Ba đường tròn có bán kính 1, 2, 3 đôi một tiếp xúc ngoài. Diện tích tam giác nối ba tâm là", "$6$", r"$3\sqrt2$", "$12$", r"$6\sqrt2$", "Ba cạnh 3, 4, 5: tam giác vuông."),
   C(r"Tam giác $ABC$ có $a=2b\cos C$. Khẳng định nào đúng?", "$b=c$", "$a=b$", "$a=c$", r"$A=90^\circ$", r"$a=2b\cdot\dfrac{a^2+b^2-c^2}{2ab}\Rightarrow a^2=a^2+b^2-c^2\Rightarrow b=c$."),
   C(r"Hai người ở $A$, $B$ cách nhau 300 m trên cùng đường thẳng với chân tháp, cùng phía, nhìn đỉnh tháp dưới góc $30^\circ$ và $60^\circ$. Chiều cao tháp là", r"$150\sqrt3$ m", r"$300\sqrt3$ m", r"$100\sqrt3$ m", "$150$ m", r"Gọi đỉnh tháp là $C$: $\widehat{ACB}=30^\circ$ nên $BC=AB=300$; chiều cao $300\sin60^\circ$."),
  ], tf=[
   D(r"Một mảnh đất hình tứ giác $ABCD$ có $AB=30$ m, $AD=50$ m, $A=120^\circ$; $BC=70$ m, $CD=70$ m.", ("$BD=70$ m.", True, "$900+2500+1500=4900$."), ("Tam giác $BCD$ đều.", True, "Ba cạnh đều bằng 70 m."), (r"Diện tích tam giác $ABD$ là $375\sqrt3$ m².", True, r"$\dfrac12\cdot30\cdot50\cdot\dfrac{\sqrt3}2$."), (r"Diện tích mảnh đất là $1500\sqrt3$ m².", False, r"$375\sqrt3+1225\sqrt3=1600\sqrt3$ m².")),
  ], sa=[
   S("Tam giác $ABC$ có $AB=5$, $BC=7$, $CA=8$. Trên cạnh $AC$ lấy $D$ với $AD=3$. Tính $BD^2$.", 19, r"$A=60^\circ$; $BD^2=25+9-15=19$."),
   S("Một chiếc đồng hồ có kim giờ dài 3 cm, kim phút dài 5 cm. Lúc 4 giờ đúng, khoảng cách giữa hai đầu kim là bao nhiêu xăng-ti-mét?", 7, r"Góc $120^\circ$: $9+25+15=49$.", "cm"),
   S("Tam giác có độ dài ba cạnh là ba số tự nhiên liên tiếp và có góc lớn nhất là góc tù. Tính chu vi tam giác.", 9, "$n-1,n,n+1$: $(n-1)^2+n^2\\lt(n+1)^2\\Leftrightarrow n^2-4n\\lt0\\Leftrightarrow n\\lt4$; điều kiện tam giác $n\\gt2$. Vậy $n=3$: 2, 3, 4."),
   S(r"Một tàu đi từ $A$ theo hướng N$70^\circ$E với vận tốc 40 km/h. Sau 1 giờ tàu đổi hướng thành hướng N$10^\circ$E và đi thêm 1 giờ với vận tốc đó. Khoảng cách từ tàu đến $A$ lúc này là $k\sqrt3$ km. Tìm $k$.", 40, r"Hướng đổi $60^\circ$ nên góc trong tam giác là $120^\circ$; khoảng cách $\sqrt{40^2+40^2+40^2}=40\sqrt3$."),
  ], es=[
   E(r"Chứng minh công thức độ dài đường trung tuyến: $m_a^2=\dfrac{b^2+c^2}2-\dfrac{a^2}4$.", r"Gọi $M$ là trung điểm $BC$. Trong tam giác $ABM$ và $ACM$ có $\cos\widehat{AMB}=-\cos\widehat{AMC}$.<br>$c^2=m_a^2+\dfrac{a^2}4-a\,m_a\cos\widehat{AMB}$; $b^2=m_a^2+\dfrac{a^2}4-a\,m_a\cos\widehat{AMC}$.<br>Cộng lại: $b^2+c^2=2m_a^2+\dfrac{a^2}2$, suy ra điều phải chứng minh."),
   E(r"Chứng minh trong mọi tam giác $ABC$: $a=b\cos C+c\cos B$.", r"$b\cos C+c\cos B=\dfrac{a^2+b^2-c^2}{2a}+\dfrac{a^2+c^2-b^2}{2a}=\dfrac{2a^2}{2a}=a$."),
   E(r"Chân $B$ của một cột cờ đặt trên đỉnh đồi dốc $15^\circ$ so với phương ngang. Từ điểm $A$ trên sườn đồi cách chân cột 20 m, người ta nhìn thấy đỉnh cột $C$ với góc $45^\circ$ so với phương ngang. Tính chiều cao cột cờ (làm tròn đến hàng phần mười).", r"$\widehat{CAB}=45^\circ-15^\circ=30^\circ$. Cột thẳng đứng nên $\widehat{ACB}=90^\circ-45^\circ=45^\circ$.<br>Định lí sin: $BC=\dfrac{20\sin30^\circ}{\sin45^\circ}=10\sqrt2\approx14{,}1$ m."),
  ]),
]
