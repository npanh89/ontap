# Toan 10 (KNTT, tap 1) - Bai 5. Gia tri luong giac cua mot goc tu 0 den 180 do: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
from math import sqrt
KEY = "toan10-bai5"
_r = lambda x: sqrt(max(0, 1 - x * x))
def nua(x, y, ten="M", vt="tl"):
    return ve((-1.3, 1.3), (-.25, 1.25), s=110, vach=False, do=[(_r, -1, 1)], doan=[((0, 0), (x, y))], dut=[((x, 0), (x, y)), ((0, y), (x, y))], diem=[(x, y, ten, vt), (1, 0, "1", "b"), (-1, 0, "−1", "b")], chu=[(x, 0, "x₀", "b"), (0, y, "y₀", "r" if x < 0 else "l")])
H1 = nua(-.6, .8)
PHIEU = [
 chon("dn", "Hoạt động 1. Giá trị lượng giác của một góc", "Trên nửa đường tròn đơn vị, lấy điểm $M(x_0;y_0)$ sao cho $\\widehat{xOM}=\\alpha$ ($0^\\circ\\le\\alpha\\le180^\\circ$)." + H1,
      r"<p>a) Theo định nghĩa, $\sin\alpha=$ [[y₀|x₀|y₀/x₀]], $\cos\alpha=$ [[x₀|y₀|x₀/y₀]], $\tan\alpha=$ [[y₀/x₀|x₀/y₀|x₀y₀]] ($x_0\ne0$), $\cot\alpha=$ [[x₀/y₀|y₀/x₀|x₀y₀]] ($y_0\ne0$).</p><p>b) Trong hình, $M(-0{,}6;0{,}8)$ nên $\sin\alpha=$ [[0,8|−0,6|0,6]], $\cos\alpha=$ [[−0,6|0,8|0,6]], $\tan\alpha=$ [[−4/3|4/3|−3/4]].</p><p>c) Góc $\alpha$ trong hình là góc [[tù|nhọn|vuông]].</p>",
      r"Ghi nhớ: $\sin\alpha\ge0$ với mọi $\alpha$ từ $0^\circ$ đến $180^\circ$. Với góc tù thì $\cos\alpha$, $\tan\alpha$, $\cot\alpha$ đều âm.", "I. Hình thành kiến thức"),
 chon("bu", "Hoạt động 2. Hai góc bù nhau, hai góc phụ nhau", "Lấy $M$ và $M'$ đối xứng nhau qua trục $Oy$ trên nửa đường tròn đơn vị, $\\widehat{xOM}=\\alpha$." + ve((-1.3, 1.3), (-.25, 1.25), s=110, vach=False, do=[(_r, -1, 1)], doan=[((0, 0), (.8, .6)), ((0, 0), (-.8, .6))], dut=[((-.8, .6), (.8, .6))], diem=[(.8, .6, "M", "tr"), (-.8, .6, "M'", "tl"), (1, 0, "1", "b"), (-1, 0, "−1", "b")]),
      r"<p>a) $\widehat{xOM'}=$ [[180° − α|90° − α|180° + α]].</p><p>b) $M$ và $M'$ có tung độ [[bằng nhau|đối nhau]], hoành độ [[đối nhau|bằng nhau]], nên $\sin(180^\circ-\alpha)=$ [[sin α|−sin α|cos α]], $\cos(180^\circ-\alpha)=$ [[−cos α|cos α|sin α]].</p><p>c) Với góc nhọn $\alpha$: $\sin(90^\circ-\alpha)=$ [[cos α|sin α|−cos α]].</p>",
      r"Ghi nhớ: hai góc bù nhau có sin bằng nhau; côsin, tang, côtang đối nhau. $\tan(180^\circ-\alpha)=-\tan\alpha$, $\cot(180^\circ-\alpha)=-\cot\alpha$."),
 chon("bg", "Hoạt động 3. Giá trị lượng giác của các góc đặc biệt", "Dùng tính chất hai góc bù nhau để điền bảng.",
      bang([r"$\alpha$", r"$60^\circ$", r"$120^\circ$", r"$135^\circ$", r"$150^\circ$", r"$180^\circ$"], [r"$\sin\alpha$", r"$\dfrac{\sqrt3}2$", "[[√3/2|1/2|−√3/2]]", "[[√2/2|−√2/2|1]]", "[[1/2|√3/2|−1/2]]", "[[0|1|−1]]"], [r"$\cos\alpha$", r"$\dfrac12$", "[[−1/2|1/2|−√3/2]]", "[[−√2/2|√2/2|0]]", "[[−√3/2|−1/2|√3/2]]", "[[−1|0|1]]"], [r"$\tan\alpha$", r"$\sqrt3$", "[[−√3|√3|−√3/3]]", "[[−1|1|0]]", "[[−√3/3|−√3|√3/3]]", "[[0|1|−1]]"])),
 chon("l1", "Bài 1. Xét dấu và so sánh", "Chọn kết quả đúng.", hang((r"a) $\cos100^\circ$", "[[âm|dương|bằng 0]]"), (r"b) $\sin100^\circ$", "[[dương|âm|bằng 0]]"), (r"c) $\sin140^\circ$ và $\sin40^\circ$", "[[bằng nhau|đối nhau]]"), (r"d) $\tan140^\circ$ và $\tan40^\circ$", "[[đối nhau|bằng nhau]]"), (r"e) $\tan90^\circ$", "[[không xác định|bằng 0|bằng 1]]")), phan="II. Luyện tập"),
 viet("l2", "Bài 2. Tính giá trị biểu thức", r"Tính:<br>a) $A=2\sin150^\circ+\cos120^\circ-\tan135^\circ$;<br>b) $B=\sin^2 40^\circ+\cos^2 140^\circ$.", r"a) $A=2\cdot\dfrac12-\dfrac12-(-1)=\dfrac32$.<br>b) $\cos140^\circ=-\cos40^\circ$ nên $B=\sin^240^\circ+\cos^240^\circ=1$."),
 viet("l3", "Bài 3. Biết một giá trị lượng giác, tính các giá trị còn lại", r"Cho $\sin\alpha=\dfrac5{13}$ và $90^\circ\lt\alpha\lt180^\circ$. Tính $\cos\alpha$, $\tan\alpha$, $\cot\alpha$.", r"$\cos^2\alpha=1-\dfrac{25}{169}=\dfrac{144}{169}$. Vì $\alpha$ tù nên $\cos\alpha=-\dfrac{12}{13}$.<br>$\tan\alpha=\dfrac{\sin\alpha}{\cos\alpha}=-\dfrac5{12}$; $\cot\alpha=-\dfrac{12}5$."),
 viet("vd", "Bài 4. Đu quay", "Một cabin chuyển động trên nửa trên của đường tròn tâm $O$ bán kính 20 m, từ điểm $A$ bên phải sang trái. Trục $Ox$ nằm ngang đi qua $A$. Khi cabin ở vị trí $M$ với $\\widehat{AOM}=120^\\circ$, tính độ cao của cabin so với trục ngang và cho biết nó cách trục thẳng đứng qua $O$ bao nhiêu mét, về phía nào?", r"Tọa độ $M(20\cos120^\circ;20\sin120^\circ)=(-10;10\sqrt3)$. Cabin cao hơn trục ngang $10\sqrt3\approx17{,}3$ m và cách trục thẳng đứng 10 m về bên trái.", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai5-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C(r"Giá trị $\cos120^\circ$ bằng", r"$-\dfrac12$", r"$\dfrac12$", r"$-\dfrac{\sqrt3}2$", r"$\dfrac{\sqrt3}2$", r"$\cos120^\circ=-\cos60^\circ$."),
   C(r"Giá trị $\sin150^\circ$ bằng", r"$\dfrac12$", r"$-\dfrac12$", r"$\dfrac{\sqrt3}2$", r"$-\dfrac{\sqrt3}2$", r"$\sin150^\circ=\sin30^\circ$."),
   C(r"Giá trị $\tan135^\circ$ bằng", "$-1$", "$1$", r"$\sqrt3$", r"$-\sqrt3$", r"$\tan135^\circ=-\tan45^\circ$."),
   C(r"Với $0^\circ\le\alpha\le180^\circ$, khẳng định nào đúng?", r"$\sin(180^\circ-\alpha)=\sin\alpha$", r"$\cos(180^\circ-\alpha)=\cos\alpha$", r"$\sin(180^\circ-\alpha)=-\sin\alpha$", r"$\sin(180^\circ-\alpha)=\cos\alpha$", "Hai góc bù nhau có sin bằng nhau."),
   C(r"Cho $\alpha$ là góc tù. Khẳng định nào đúng?", r"$\cos\alpha\lt0$", r"$\sin\alpha\lt0$", r"$\tan\alpha\gt0$", r"$\cot\alpha\gt0$", "Góc tù: sin dương; côsin, tang, côtang âm."),
   C(r"Điểm $M$ trên nửa đường tròn đơn vị có $\widehat{xOM}=\alpha$ và $M\left(-\dfrac{\sqrt2}2;\dfrac{\sqrt2}2\right)$. Số đo $\alpha$ là", r"$135^\circ$", r"$45^\circ$", r"$120^\circ$", r"$150^\circ$", r"$\cos\alpha=-\dfrac{\sqrt2}2$."),
   C(r"Hệ thức nào đúng với mọi góc $\alpha$?", r"$\sin^2\alpha+\cos^2\alpha=1$", r"$\sin\alpha+\cos\alpha=1$", r"$\sin^2\alpha-\cos^2\alpha=1$", r"$\tan\alpha+\cot\alpha=1$", "$x_0^2+y_0^2=1$ vì $M$ thuộc đường tròn đơn vị."),
   C(r"Giá trị lượng giác nào <b>không xác định</b>?", r"$\tan90^\circ$", r"$\tan0^\circ$", r"$\cot90^\circ$", r"$\sin180^\circ$", r"$\cos90^\circ=0$ nên $\tan90^\circ$ không xác định."),
   C(r"Giá trị $\cos0^\circ+\cos180^\circ$ bằng", "$0$", "$2$", "$1$", "$-2$", "$1+(-1)=0$."),
   C(r"$\cos70^\circ$ bằng", r"$\sin20^\circ$", r"$\cos20^\circ$", r"$\cos110^\circ$", r"$-\sin20^\circ$", r"$70^\circ+20^\circ=90^\circ$: hai góc phụ nhau."),
   C(r"Cho $\cos\alpha=-0{,}6$. Giá trị $\sin\alpha$ với $0^\circ\le\alpha\le180^\circ$ là", "$0{,}8$", "$-0{,}8$", r"$\pm0{,}8$", "$0{,}4$", r"$\sin^2\alpha=0{,}64$ và $\sin\alpha\ge0$."),
   C("Trong hình, giá trị $\\cos\\alpha$ với $\\alpha=\\widehat{xOM}$ và $M(-0{,}6;0{,}8)$ là" + H1, "$-0{,}6$", "$0{,}8$", "$0{,}6$", "$-0{,}8$", "$\\cos\\alpha$ là hoành độ của $M$."),
   C(r"Nếu $\tan\alpha=2$ thì $\cot\alpha$ bằng", r"$\dfrac12$", "$-2$", r"$-\dfrac12$", "$2$", r"$\tan\alpha\cdot\cot\alpha=1$."),
   C(r"Giá trị $\cot150^\circ$ bằng", r"$-\sqrt3$", r"$\sqrt3$", r"$-\dfrac{\sqrt3}3$", r"$\dfrac{\sqrt3}3$", r"$\cot150^\circ=-\cot30^\circ$."),
  ], tf=[
   D(r"Cho $\alpha=110^\circ$.", (r"$\sin\alpha\gt0$.", True, "Sin của góc từ $0^\\circ$ đến $180^\\circ$ không âm."), (r"$\cos\alpha\gt0$.", False, "$110^\\circ$ là góc tù nên côsin âm."), (r"$\sin\alpha=\sin70^\circ$.", True, "Hai góc bù nhau."), (r"$\tan\alpha=-\tan70^\circ$.", True, "Hai góc bù nhau có tang đối nhau.")),
   D(r"Xét các đẳng thức.", (r"$\sin120^\circ+\sin60^\circ=\sqrt3$.", True, r"$\dfrac{\sqrt3}2+\dfrac{\sqrt3}2$."), (r"$\cos135^\circ+\cos45^\circ=\sqrt2$.", False, "Hai giá trị đối nhau, tổng bằng 0."), (r"$\sin90^\circ=1$.", True, "$M(0;1)$."), (r"$\tan60^\circ\cdot\cot60^\circ=1$.", True, "Tích tang và côtang của một góc bằng 1.")),
  ], sa=[
   S(r"Tính $4\sin150^\circ-2\cos120^\circ$.", 3, r"$4\cdot\dfrac12-2\cdot\left(-\dfrac12\right)=3$."),
   S(r"Góc $\alpha$ ($0^\circ\le\alpha\le180^\circ$) có $\cos\alpha=-\dfrac{\sqrt3}2$. Số đo $\alpha$ là bao nhiêu độ?", 150, r"$\cos150^\circ=-\dfrac{\sqrt3}2$.", "độ"),
   S(r"Tính $\sin^2 25^\circ+\cos^2 155^\circ$.", 1, r"$\cos155^\circ=-\cos25^\circ$."),
  ]),
 bo("toan10-bai5-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C(r"Cho $\sin\alpha=\dfrac13$ và $90^\circ\lt\alpha\lt180^\circ$. Giá trị $\cos\alpha$ là", r"$-\dfrac{2\sqrt2}3$", r"$\dfrac{2\sqrt2}3$", r"$-\dfrac23$", r"$\dfrac23$", r"$\cos^2\alpha=\dfrac89$, góc tù nên lấy dấu âm."),
   C(r"Cho $\tan\alpha=-2$ với $0^\circ\lt\alpha\lt180^\circ$. Giá trị $\cos\alpha$ là", r"$-\dfrac{\sqrt5}5$", r"$\dfrac{\sqrt5}5$", r"$-\dfrac{2\sqrt5}5$", r"$-\dfrac15$", r"$1+\tan^2\alpha=\dfrac1{\cos^2\alpha}\Rightarrow\cos^2\alpha=\dfrac15$; $\tan\alpha\lt0$ nên $\alpha$ tù."),
   C(r"Rút gọn $A=\sin(180^\circ-\alpha)\cdot\cos(90^\circ-\alpha)+\cos^2\alpha$ với $\alpha$ nhọn.", "$1$", "$0$", r"$2\cos^2\alpha$", r"$\cos^2\alpha-\sin^2\alpha$", r"$A=\sin\alpha\cdot\sin\alpha+\cos^2\alpha=1$."),
   C(r"Trong tam giác $ABC$, khẳng định nào đúng?", r"$\sin(B+C)=\sin A$", r"$\cos(B+C)=\cos A$", r"$\tan(B+C)=\tan A$", r"$\sin(B+C)=-\sin A$", "$B+C=180^\\circ-A$."),
   C(r"Cho $\tan\alpha=3$. Giá trị $P=\dfrac{\sin\alpha+\cos\alpha}{\sin\alpha-\cos\alpha}$ là", "$2$", r"$\dfrac12$", "$-2$", "$4$", r"Chia tử và mẫu cho $\cos\alpha$: $\dfrac{3+1}{3-1}=2$."),
   C(r"So sánh nào đúng?", r"$\cos100^\circ\gt\cos130^\circ$", r"$\sin100^\circ\lt\sin130^\circ$", r"$\cos30^\circ\lt\cos60^\circ$", r"$\sin20^\circ\gt\sin160^\circ$", r"Khi góc tăng từ $0^\circ$ đến $180^\circ$, côsin giảm."),
   C(r"Giá trị $\cos20^\circ+\cos40^\circ+\cos140^\circ+\cos160^\circ$ là", "$0$", "$1$", "$2$", "$-1$", r"$\cos160^\circ=-\cos20^\circ$, $\cos140^\circ=-\cos40^\circ$."),
   C(r"Giá trị $\tan20^\circ\cdot\tan70^\circ$ là", "$1$", "$-1$", "$0$", r"$\tan90^\circ$", r"$\tan70^\circ=\cot20^\circ$."),
   C(r"Góc $\alpha$ thỏa mãn $\sin\alpha=\dfrac{\sqrt3}2$ với $0^\circ\le\alpha\le180^\circ$ là", r"$60^\circ$ hoặc $120^\circ$", r"$60^\circ$", r"$120^\circ$", r"$30^\circ$ hoặc $150^\circ$", "Hai góc bù nhau có cùng sin."),
   C(r"Cho hình vuông $ABCD$. Góc $\widehat{ACx}$ với $Cx$ là tia đối của tia $CB$ có côsin bằng", r"$-\dfrac{\sqrt2}2$", r"$\dfrac{\sqrt2}2$", r"$-\dfrac12$", "$0$", r"$\widehat{ACB}=45^\circ$, góc cần tìm là $135^\circ$."),
  ], tf=[
   D(r"Cho $\cos\alpha=-\dfrac45$ với $0^\circ\le\alpha\le180^\circ$.", (r"$\alpha$ là góc tù.", True, "Côsin âm."), (r"$\sin\alpha=\dfrac35$.", True, r"$\sin^2\alpha=\dfrac9{25}$, $\sin\alpha\ge0$."), (r"$\tan\alpha=-\dfrac43$.", False, r"$\tan\alpha=\dfrac35:\left(-\dfrac45\right)=-\dfrac34$."), (r"$\cos(180^\circ-\alpha)=\dfrac45$.", True, "Hai góc bù nhau có côsin đối nhau.")),
   D(r"Cho góc $\alpha$ với $0^\circ\lt\alpha\lt180^\circ$, $\alpha\ne90^\circ$.", (r"$1+\tan^2\alpha=\dfrac1{\cos^2\alpha}$.", True, r"$\dfrac{\cos^2\alpha+\sin^2\alpha}{\cos^2\alpha}$."), (r"$\sin\alpha\cdot\tan\alpha\gt0$ khi $\alpha$ tù.", False, r"$\sin\alpha\gt0$, $\tan\alpha\lt0$."), (r"$-1\lt\cos\alpha\lt1$.", True, "Hoành độ của điểm trên nửa đường tròn đơn vị, không kể hai đầu."), (r"$(\sin\alpha+\cos\alpha)^2=1+2\sin\alpha\cos\alpha$.", True, r"Khai triển và dùng $\sin^2\alpha+\cos^2\alpha=1$.")),
  ], sa=[
   S(r"Cho $\tan\alpha=2$. Tính $P=\dfrac{3\sin\alpha+4\cos\alpha}{\sin\alpha-\cos\alpha}$.", 10, r"$\dfrac{3\cdot2+4}{2-1}=10$."),
   S(r"Cho $\sin\alpha+\cos\alpha=\dfrac12$. Tính $8\sin\alpha\cos\alpha$.", -3, r"$\dfrac14=1+2\sin\alpha\cos\alpha\Rightarrow\sin\alpha\cos\alpha=-\dfrac38$."),
   S(r"Tính $\sin^2 10^\circ+\sin^2 80^\circ+\sin^2 30^\circ+\sin^2 120^\circ$.", 2, r"$\sin80^\circ=\cos10^\circ$ nên hai số đầu có tổng 1; $\dfrac14+\dfrac34=1$."),
   S(r"Cho $\cos\alpha=-\dfrac5{13}$ ($0^\circ\le\alpha\le180^\circ$). Tính $5\tan\alpha$.", -12, r"$\sin\alpha=\dfrac{12}{13}$, $\tan\alpha=-\dfrac{12}5$."),
  ], es=[
   E(r"Cho $\tan\alpha=-\dfrac34$ với $0^\circ\lt\alpha\lt180^\circ$. Tính $\sin\alpha$, $\cos\alpha$, $\cot\alpha$.", r"$\tan\alpha\lt0$ nên $\alpha$ tù, $\cos\alpha\lt0$.<br>$\dfrac1{\cos^2\alpha}=1+\dfrac9{16}=\dfrac{25}{16}\Rightarrow\cos\alpha=-\dfrac45$.<br>$\sin\alpha=\tan\alpha\cdot\cos\alpha=\dfrac35$; $\cot\alpha=-\dfrac43$."),
   E(r"Chứng minh: a) $\sin^4\alpha+\cos^4\alpha=1-2\sin^2\alpha\cos^2\alpha$; b) $\dfrac{1-\cos\alpha}{\sin\alpha}=\dfrac{\sin\alpha}{1+\cos\alpha}$ với $0^\circ\lt\alpha\lt180^\circ$.", r"a) $\sin^4\alpha+\cos^4\alpha=(\sin^2\alpha+\cos^2\alpha)^2-2\sin^2\alpha\cos^2\alpha=1-2\sin^2\alpha\cos^2\alpha$.<br>b) $(1-\cos\alpha)(1+\cos\alpha)=1-\cos^2\alpha=\sin^2\alpha$. Chia hai vế cho $\sin\alpha(1+\cos\alpha)\ne0$ được điều phải chứng minh."),
  ]),
 bo("toan10-bai5-vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
   C(r"Cho $\sin\alpha+\cos\alpha=\dfrac15$ với $0^\circ\lt\alpha\lt180^\circ$. Giá trị $\tan\alpha$ là", r"$-\dfrac43$", r"$-\dfrac34$", r"$\dfrac43$", r"$\dfrac34$", r"$\sin\alpha\cos\alpha=-\dfrac{12}{25}$; $\sin\alpha$, $\cos\alpha$ là nghiệm của $t^2-\dfrac15t-\dfrac{12}{25}=0$: $\dfrac45$ và $-\dfrac35$. Vì $\sin\alpha\gt0$: $\sin\alpha=\dfrac45$, $\cos\alpha=-\dfrac35$."),
   C(r"Giá trị lớn nhất của $P=3-2\cos\alpha$ với $0^\circ\le\alpha\le180^\circ$ là", "$5$", "$3$", "$1$", "$4$", r"$\cos\alpha\ge-1$ nên $P\le5$, dấu bằng khi $\alpha=180^\circ$."),
   C(r"Tích $\tan1^\circ\cdot\tan2^\circ\cdots\tan89^\circ$ bằng", "$1$", "$0$", "$89$", "$-1$", r"Ghép $\tan k^\circ\cdot\tan(90^\circ-k^\circ)=1$, còn $\tan45^\circ=1$."),
   C(r"Tổng $\cos0^\circ+\cos10^\circ+\cos20^\circ+\cdots+\cos180^\circ$ bằng", "$0$", "$1$", "$-1$", "$18$", r"Ghép $\cos k^\circ+\cos(180^\circ-k^\circ)=0$, còn $\cos90^\circ=0$."),
   C(r"Cho tam giác $ABC$ có $\cos A\lt0$. Khẳng định nào đúng?", r"$\cos B\gt0$ và $\cos C\gt0$", r"$\cos B\lt0$", r"$\sin A\lt0$", r"$\tan A\gt0$", "$A$ tù thì $B$, $C$ nhọn."),
   C(r"Cho $\tan\alpha+\cot\alpha=3$. Giá trị $\tan^2\alpha+\cot^2\alpha$ là", "$7$", "$9$", "$11$", "$5$", r"$3^2-2\tan\alpha\cot\alpha=7$."),
  ], tf=[
   D(r"Xét $P=\sin^6\alpha+\cos^6\alpha+3\sin^2\alpha\cos^2\alpha$ và $Q=\sin^4\alpha-\cos^4\alpha$.", (r"$P=1$ với mọi $\alpha$.", True, r"$a^3+b^3+3ab=(a+b)^3-3ab(a+b)+3ab=1$ với $a+b=1$."), (r"$Q=\sin^2\alpha-\cos^2\alpha$.", True, r"$(\sin^2\alpha-\cos^2\alpha)(\sin^2\alpha+\cos^2\alpha)$."), (r"$Q=2\sin^2\alpha-1$.", True, r"Thay $\cos^2\alpha=1-\sin^2\alpha$."), (r"$Q=0$ chỉ khi $\alpha=45^\circ$.", False, r"Còn $\alpha=135^\circ$.")),
  ], sa=[
   S(r"Tính $\sin^2 1^\circ+\sin^2 2^\circ+\cdots+\sin^2 90^\circ$.", 45.5, r"Ghép $\sin^2k^\circ+\sin^2(90^\circ-k^\circ)=1$ với $k=1,\ldots,44$: 44; cộng $\sin^245^\circ=0{,}5$ và $\sin^290^\circ=1$."),
   S(r"Cho $\tan\alpha=3$. Tính $P=\dfrac{10}{\sin^2\alpha+\sin\alpha\cos\alpha-2\cos^2\alpha}$.", 10, r"Chia tử và mẫu cho $\cos^2\alpha$: $\dfrac{10(1+9)}{9+3-2}=10$."),
   S(r"Một thang dài 5 m dựa vào tường, chân thang cách tường 3 m. Gọi $\alpha$ là góc tù tạo bởi thang và mặt đất phía ngoài. Tính $10\cos\alpha$.", -6, r"Góc nhọn giữa thang và mặt đất có côsin $\dfrac35$; góc kề bù có côsin $-\dfrac35$."),
   S(r"Có bao nhiêu góc $\alpha$ ($0^\circ\le\alpha\le180^\circ$) thỏa mãn $2\sin^2\alpha-3\sin\alpha+1=0$?", 3, r"$\sin\alpha=1$: $90^\circ$; $\sin\alpha=\dfrac12$: $30^\circ$, $150^\circ$."),
  ], es=[
   E(r"Cho tam giác $ABC$. Chứng minh: a) $\sin\dfrac{A+B}2=\cos\dfrac C2$; b) $\cos(A+B)+\cos C=0$.", r"$A+B=180^\circ-C$.<br>a) $\dfrac{A+B}2=90^\circ-\dfrac C2$ nên $\sin\dfrac{A+B}2=\cos\dfrac C2$.<br>b) $\cos(A+B)=\cos(180^\circ-C)=-\cos C$."),
   E(r"Cho $\sin\alpha-\cos\alpha=\dfrac75$, $0^\circ\lt\alpha\lt180^\circ$. Tính $\sin\alpha$ và $\cos\alpha$.", r"Bình phương: $1-2\sin\alpha\cos\alpha=\dfrac{49}{25}\Rightarrow\sin\alpha\cos\alpha=-\dfrac{12}{25}$.<br>$\sin\alpha=\cos\alpha+\dfrac75$: $\cos^2\alpha+\dfrac75\cos\alpha+\dfrac{12}{25}=0\Rightarrow\cos\alpha=-\dfrac35$ hoặc $-\dfrac45$.<br>Hai đáp số: $\left(\sin\alpha;\cos\alpha\right)=\left(\dfrac45;-\dfrac35\right)$ hoặc $\left(\dfrac35;-\dfrac45\right)$."),
   E(r"Tìm giá trị nhỏ nhất của $P=\sin^2\alpha+2\cos\alpha+1$ với $0^\circ\le\alpha\le180^\circ$.", r"$P=2+2\cos\alpha-\cos^2\alpha=3-(1-\cos\alpha)^2$. Vì $0\le1-\cos\alpha\le2$ nên $P\ge3-4=-1$. Dấu bằng khi $\cos\alpha=-1$, tức $\alpha=180^\circ$. Giá trị nhỏ nhất là $-1$."),
  ]),
]
