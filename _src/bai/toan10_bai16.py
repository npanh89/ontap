# Toan 10 (KNTT, tap 2) - Bai 16. Ham so bac hai: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai16"
P1 = ve((-2, 5), (-2, 5), do=[(lambda x: x * x - 4 * x + 3, -.45, 4.45)], diem=[(2, -1, "I", "b")], dut=[((2, -2), (2, 5))])
P2 = ve((-3, 4), (-2, 5), do=[(lambda x: -x * x + 2 * x + 3, -1.4, 3.4)], diem=[(1, 4, "I", "t")], dut=[((1, 0), (1, 4)), ((0, 4), (1, 4))])
PHIEU = [
 chon("kn", "Hoạt động 1. Nhận biết hàm số bậc hai", "Một mảnh vườn hình chữ nhật có một cạnh giáp tường, ba cạnh còn lại dùng hết 40 m lưới rào. Gọi $x$ (m) là độ dài mỗi cạnh vuông góc với tường.",
      "<p>a) Cạnh song song với tường dài [[40 − 2x|40 − x|20 − x]] (m).</p><p>b) Diện tích vườn là $S=x(40-2x)=$ [[−2x² + 40x|2x² + 40x|−x² + 40x]] (m²).</p><p>c) Đây là hàm số bậc hai $y=ax^2+bx+c$ với $a=$ [[−2|2|40]], $b=$ [[40|−2|0]], $c=$ [[0|40|−2]].</p><p>d) Khi $x=10$ thì $S=$ [[200|400|180]] (m²).</p>",
      "Ghi nhớ: hàm số bậc hai là hàm số cho bởi công thức $y=ax^2+bx+c$, trong đó $a,b,c$ là các hằng số và $a\\ne0$. Tập xác định là $\\mathbb R$.", "I. Hình thành kiến thức"),
 chon("dt", "Hoạt động 2. Đồ thị của hàm số bậc hai", "Xét parabol $y=x^2-4x+3$." + P1,
      r"<p>a) Hoành độ đỉnh: $x=-\dfrac{b}{2a}=$ [[2|4|−2]]; tung độ đỉnh: $y=$ [[−1|3|1]].</p><p>b) Trục đối xứng là đường thẳng [[x = 2|y = 2|x = −2]].</p><p>c) Vì $a=1$ [[> 0|< 0]] nên bề lõm quay [[lên trên|xuống dưới]].</p><p>d) Giao với trục tung tại điểm [[(0; 3)|(3; 0)|(0; −1)]], giao với trục hoành tại hai điểm có hoành độ [[1 và 3|−1 và 3|1 và −3]].</p>",
      r"Ghi nhớ: đồ thị $y=ax^2+bx+c$ ($a\ne0$) là parabol có đỉnh $I\left(-\dfrac{b}{2a};-\dfrac{\Delta}{4a}\right)$, trục đối xứng $x=-\dfrac{b}{2a}$; bề lõm quay lên trên nếu $a\gt0$, xuống dưới nếu $a\lt0$."),
 chon("bt", "Hoạt động 3. Sự biến thiên, giá trị lớn nhất, nhỏ nhất", "Xét hàm số $y=-x^2+2x+3$." + P2,
      "<p>a) Đỉnh của parabol là [[(1; 4)|(−1; 0)|(4; 1)]].</p><p>b) Hàm số đồng biến trên khoảng [[(−∞; 1)|(1; +∞)|(−∞; 4)]] và nghịch biến trên khoảng [[(1; +∞)|(−∞; 1)|(4; +∞)]].</p><p>c) Hàm số có giá trị [[lớn nhất|nhỏ nhất]] bằng [[4|1|3]] khi $x=$ [[1|4|3]].</p><p>d) Tập giá trị của hàm số là [[(−∞; 4]|[4; +∞)|ℝ]].</p>",
      r"Ghi nhớ: nếu $a\gt0$, hàm số nghịch biến trên $\left(-\infty;-\dfrac b{2a}\right)$, đồng biến trên $\left(-\dfrac b{2a};+\infty\right)$ và có giá trị nhỏ nhất $-\dfrac\Delta{4a}$. Nếu $a\lt0$ thì ngược lại, hàm số có giá trị lớn nhất $-\dfrac\Delta{4a}$."),
 chon("l1", "Bài 1. Tìm đỉnh của parabol", "Chọn tọa độ đỉnh.", hang(("a) $y=x^2-6x+5$", "[[(3; −4)|(−3; 32)|(6; 5)]]"), ("b) $y=-2x^2+4x$", "[[(1; 2)|(−1; −6)|(2; 0)]]"), ("c) $y=x^2+2$", "[[(0; 2)|(2; 0)|(−1; 3)]]"), ("d) $y=3(x+1)^2-5$", "[[(−1; −5)|(1; −5)|(3; −5)]]")), phan="II. Luyện tập"),
 viet("l2", "Bài 2. Vẽ parabol", "Cho hàm số $y=x^2-2x-3$.<br>a) Tìm đỉnh, trục đối xứng, giao điểm với hai trục tọa độ.<br>b) Vẽ đồ thị vào vở rồi nêu các khoảng đồng biến, nghịch biến.",
      "a) Đỉnh $I(1;-4)$, trục đối xứng $x=1$; cắt $Oy$ tại $(0;-3)$; $x^2-2x-3=0\\Leftrightarrow x=-1$ hoặc $x=3$ nên cắt $Ox$ tại $(-1;0)$ và $(3;0)$.<br>b) Hàm số nghịch biến trên $(-\\infty;1)$, đồng biến trên $(1;+\\infty)$." + ve((-3, 5), (-5, 4), 30, do=[(lambda x: x * x - 2 * x - 3, -1.82, 3.82)], diem=[(1, -4, "I", "b")])),
 viet("l3", "Bài 3. Xác định parabol", "Xác định parabol $y=ax^2+bx+1$, biết parabol đi qua hai điểm $A(1;0)$ và $B(2;3)$.", "Thay tọa độ: $a+b+1=0$ và $4a+2b+1=3$. Từ phương trình đầu $b=-1-a$, thay vào: $4a-2-2a+1=3\\Leftrightarrow a=2$, $b=-3$. Parabol: $y=2x^2-3x+1$."),
 viet("vd", "Bài 4. Rào vườn", "Trở lại mảnh vườn ở Hoạt động 1: $S=-2x^2+40x$ với $0\\lt x\\lt20$.<br>a) Tìm $x$ để diện tích vườn lớn nhất. Diện tích lớn nhất là bao nhiêu?<br>b) Khi đó cạnh song song với tường dài bao nhiêu mét?", r"a) $a=-2\lt0$ nên $S$ lớn nhất tại $x=-\dfrac{40}{2\cdot(-2)}=10$ (thuộc khoảng đang xét). $S_{\max}=-2\cdot100+400=200$ (m²).<br>b) Cạnh song song với tường dài $40-2\cdot10=20$ (m).", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai16-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C("Hàm số nào sau đây là hàm số bậc hai?", "$y=3x-2x^2$", r"$y=\dfrac{1}{x^2}$", "$y=x^3-x^2$", "$y=2x+1$", "$y=-2x^2+3x$ có dạng $ax^2+bx+c$ với $a=-2$, $b=3$, $c=0$."),
   C("Trục đối xứng của parabol $y=2x^2-8x+1$ là đường thẳng", "$x=2$", "$x=-2$", "$x=4$", "$y=2$", r"$x=-\dfrac{b}{2a}=-\dfrac{-8}{4}=2$."),
   C("Đỉnh của parabol $y=x^2-2x+5$ là", "$I(1;4)$", "$I(-1;8)$", "$I(2;5)$", "$I(1;5)$", "$x_I=1$, $y_I=1-2+5=4$."),
   C("Parabol $y=-3x^2+x-7$ có bề lõm", "quay xuống dưới", "quay lên trên", "quay sang trái", "quay sang phải", "Vì $a=-3\\lt0$."),
   C("Parabol $y=x^2-5x+6$ cắt trục tung tại điểm", "$(0;6)$", "$(6;0)$", "$(2;0)$", "$(0;-5)$", "Cho $x=0$ được $y=6$."),
   C("Parabol $y=x^2-5x+6$ cắt trục hoành tại hai điểm có hoành độ là", "$2$ và $3$", "$-2$ và $-3$", "$1$ và $6$", "$-1$ và $6$", "$x^2-5x+6=0\\Leftrightarrow x=2$ hoặc $x=3$."),
   C("Hàm số $y=x^2-4x+1$ đồng biến trên khoảng", r"$(2;+\infty)$", r"$(-\infty;2)$", r"$(-2;+\infty)$", r"$(-\infty;4)$", r"$a=1\gt0$, $-\dfrac{b}{2a}=2$ nên hàm số đồng biến trên $(2;+\infty)$."),
   C("Giá trị lớn nhất của hàm số $y=-x^2+6x-4$ là", "$5$", "$3$", "$-4$", "$9$", "Đỉnh tại $x=3$, $y=-9+18-4=5$."),
   C("Parabol trong hình là đồ thị của hàm số nào?" + P1, "$y=x^2-4x+3$", "$y=-x^2+4x+3$", "$y=x^2+4x+3$", "$y=x^2-2x+3$", "Bề lõm quay lên, đỉnh $(2;-1)$, cắt $Oy$ tại $(0;3)$."),
   C("Cho parabol như hình vẽ. Hàm số nghịch biến trên khoảng" + P2, r"$(1;+\infty)$", r"$(-\infty;1)$", r"$(-1;3)$", r"$(-\infty;4)$", "Bề lõm quay xuống, đỉnh có hoành độ 1 nên đồ thị đi xuống trên $(1;+\\infty)$."),
   C("Điểm nào thuộc parabol $y=2x^2+x-3$?", "$(1;0)$", "$(0;3)$", "$(-1;0)$", "$(2;5)$", "$2+1-3=0$. Tại $x=-1$ thì $y=-2$; tại $x=2$ thì $y=7$."),
   C("Tập giá trị của hàm số $y=x^2+2x+3$ là", r"$[2;+\infty)$", r"$[3;+\infty)$", r"$\mathbb R$", r"$(-\infty;2]$", "Đỉnh $(-1;2)$, $a\\gt0$ nên $y\\ge2$."),
   C("Parabol $y=ax^2+bx+c$ có đỉnh $I(2;-3)$ và $a\\lt0$. Khẳng định nào đúng?", "Hàm số có giá trị lớn nhất bằng $-3$", "Hàm số có giá trị nhỏ nhất bằng $-3$", "Hàm số có giá trị lớn nhất bằng $2$", "Hàm số có giá trị nhỏ nhất bằng $2$", "$a\\lt0$ nên đỉnh là điểm cao nhất, giá trị lớn nhất là tung độ đỉnh."),
   C("Tìm $m$ để hàm số $y=(m-1)x^2+2x$ là hàm số bậc hai.", "$m\\ne1$", "$m\\gt1$", "$m=1$", "$m\\ne0$", "Hệ số của $x^2$ phải khác 0."),
  ], tf=[
   D("Cho hàm số $y=x^2-6x+8$.", ("Đỉnh của parabol là $I(3;-1)$.", True, "$x_I=3$, $y_I=9-18+8=-1$."), ("Hàm số đồng biến trên $(-\\infty;3)$.", False, "$a\\gt0$ nên hàm số nghịch biến trên $(-\\infty;3)$."), ("Parabol cắt trục hoành tại hai điểm phân biệt.", True, "$x^2-6x+8=0\\Leftrightarrow x=2$ hoặc $x=4$."), ("Giá trị nhỏ nhất của hàm số là 3.", False, "Giá trị nhỏ nhất là tung độ đỉnh, bằng $-1$.")),
   D("Parabol $y=ax^2+bx+c$ có đồ thị như hình vẽ." + P2, ("$a\\gt0$.", False, "Bề lõm quay xuống nên $a\\lt0$."), ("$c=3$.", True, "Parabol cắt trục tung tại $(0;3)$."), ("Phương trình $ax^2+bx+c=0$ có hai nghiệm $-1$ và $3$.", True, "Đồ thị cắt trục hoành tại hai điểm này."), ("Với mọi $x$, $ax^2+bx+c\\le4$.", True, "Điểm cao nhất là đỉnh $(1;4)$.")),
  ], sa=[
   S("Tìm giá trị nhỏ nhất của hàm số $y=x^2-10x+30$.", 5, "$y=(x-5)^2+5\\ge5$."),
   S("Parabol $y=x^2+bx+4$ có trục đối xứng $x=3$. Tìm $b$.", -6, r"$-\dfrac b2=3\Leftrightarrow b=-6$."),
   S("Parabol $y=2x^2-3x+c$ đi qua điểm $A(2;7)$. Tìm $c$.", 5, "$8-6+c=7\\Leftrightarrow c=5$."),
  ]),
 bo("toan10-bai16-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C("Parabol có đỉnh $I(1;-2)$ và đi qua điểm $A(0;1)$ có phương trình là", "$y=3x^2-6x+1$", "$y=x^2-2x+1$", "$y=3x^2+6x+1$", "$y=-3x^2+6x+1$", "$y=a(x-1)^2-2$; qua $A$: $a-2=1\\Leftrightarrow a=3$. $y=3(x-1)^2-2=3x^2-6x+1$."),
   C("Giá trị nhỏ nhất của hàm số $y=x^2-4x+5$ trên đoạn $[3;6]$ là", "$2$", "$1$", "$5$", "$17$", "Đỉnh $x=2$ nằm ngoài đoạn; hàm số đồng biến trên $[3;6]$ nên nhỏ nhất là $y(3)=9-12+5=2$."),
   C("Giá trị lớn nhất của hàm số $y=x^2-4x+5$ trên đoạn $[0;3]$ là", "$5$", "$2$", "$1$", "$9$", "$y(0)=5$, $y(3)=2$, $y(2)=1$. Lớn nhất bằng 5."),
   C("Tìm $m$ để hàm số $y=x^2-2mx+1$ đồng biến trên $(3;+\\infty)$.", "$m\\le3$", "$m\\ge3$", "$m\\lt3$", "$m=3$", "Hàm số đồng biến trên $(m;+\\infty)$. Cần $(3;+\\infty)\\subset(m;+\\infty)$, tức là $m\\le3$."),
   C("Parabol $y=ax^2+bx+c$ có bề lõm quay xuống, đỉnh nằm bên phải trục tung và cắt trục tung tại điểm có tung độ dương. Dấu của $a,b,c$ là", "$a\\lt0,\\ b\\gt0,\\ c\\gt0$", "$a\\lt0,\\ b\\lt0,\\ c\\gt0$", "$a\\lt0,\\ b\\gt0,\\ c\\lt0$", "$a\\gt0,\\ b\\lt0,\\ c\\gt0$", r"Bề lõm quay xuống: $a\lt0$. $-\dfrac b{2a}\gt0$ nên $a$, $b$ trái dấu: $b\gt0$. Tung độ giao điểm với $Oy$ là $c\gt0$."),
   C("Số giao điểm của parabol $y=x^2-3x+4$ với trục hoành là", "$0$", "$1$", "$2$", "$3$", r"$\Delta=9-16=-7\lt0$."),
   C("Hoành độ các giao điểm của parabol $y=x^2-2x$ và đường thẳng $y=x+4$ là", "$-1$ và $4$", "$1$ và $-4$", "$0$ và $2$", "$1$ và $4$", "$x^2-2x=x+4\\Leftrightarrow x^2-3x-4=0\\Leftrightarrow x=-1$ hoặc $x=4$."),
   C("Tìm $m$ để parabol $y=x^2-4x+m$ tiếp xúc với trục hoành.", "$m=4$", "$m=-4$", "$m=2$", "$m=16$", r"$\Delta'=4-m=0\Leftrightarrow m=4$."),
   C("Tổng hai số bằng 18. Tích lớn nhất của chúng là", "$81$", "$72$", "$80$", "$324$", "$P=x(18-x)=-x^2+18x$, lớn nhất tại $x=9$, $P=81$."),
   C("Một quả bóng được đá lên theo quỹ đạo parabol $h=-t^2+6t$ ($h$ tính bằng mét, $t$ tính bằng giây). Độ cao lớn nhất của bóng là", "$9$ m", "$3$ m", "$6$ m", "$12$ m", "Đỉnh tại $t=3$, $h=-9+18=9$ (m)."),
  ], tf=[
   D("Cho hàm số $y=-x^2+4x+m$.", ("Trục đối xứng là $x=2$ với mọi $m$.", True, r"$-\dfrac{b}{2a}=2$, không phụ thuộc $m$."), ("Giá trị lớn nhất của hàm số là $m+4$.", True, "Tại $x=2$: $-4+8+m=m+4$."), ("Khi $m=-4$, parabol tiếp xúc với trục hoành.", True, "Giá trị lớn nhất bằng 0 tại $x=2$."), ("Khi $m=1$, hàm số nhận giá trị dương với mọi $x$.", False, "Tại $x=5$: $-25+20+1=-4\\lt0$.")),
   D("Một cửa hàng bán áo: nếu giá $x$ (nghìn đồng/áo) thì bán được $200-x$ áo mỗi tháng ($80\\le x\\le200$). Giá nhập là 80 nghìn đồng/áo.", ("Lợi nhuận mỗi tháng là $L=(x-80)(200-x)$ nghìn đồng.", True, "Mỗi áo lãi $x-80$, bán $200-x$ áo."), ("Khi $x=100$ lợi nhuận là 2 triệu đồng.", True, "$20\\cdot100=2000$ nghìn đồng."), ("Lợi nhuận lớn nhất khi bán giá 200 nghìn đồng.", False, "Khi đó không bán được áo nào, lợi nhuận bằng 0. Lớn nhất tại $x=140$."), ("Lợi nhuận lớn nhất là 3,6 triệu đồng.", True, "$60\\cdot60=3600$ nghìn đồng.")),
  ], sa=[
   S("Parabol $y=ax^2+bx+c$ đi qua ba điểm $A(0;2)$, $B(1;1)$, $C(-1;5)$. Tính $y$ khi $x=4$.", 10, "$c=2$; $a+b=-1$; $a-b=3$ nên $a=1$, $b=-2$. $y(4)=16-8+2=10$."),
   S("Parabol $y=x^2+bx+c$ có đỉnh $I(-2;3)$. Tính $b+c$.", 11, r"$-\dfrac b2=-2\Leftrightarrow b=4$; $y=(x+2)^2+3=x^2+4x+7$ nên $c=7$. $b+c=11$."),
   S("Tính tổng giá trị lớn nhất và giá trị nhỏ nhất của hàm số $y=x^2-2x+3$ trên đoạn $[-1;2]$.", 8, "$y(-1)=6$, $y(1)=2$, $y(2)=3$. Lớn nhất 6, nhỏ nhất 2, tổng 8."),
   S("Một cổng hình parabol có phương trình $y=-\\dfrac14x^2+4$ (đơn vị mét, mặt đất là trục $Ox$). Tính chiều rộng của cổng ở sát mặt đất.", 8, r"$-\dfrac14x^2+4=0\Leftrightarrow x=\pm4$. Chiều rộng 8 m.", "m"),
  ], es=[
   E("Vẽ parabol $y=-x^2+2x+3$ vào vở. Từ đồ thị, tìm các giá trị của $x$ để:<br>a) $y\\gt0$;<br>b) $y\\gt3$.", "Đỉnh $(1;4)$, cắt $Ox$ tại $(-1;0)$, $(3;0)$, cắt $Oy$ tại $(0;3)$, điểm đối xứng $(2;3)$." + P2 + "a) Phần đồ thị nằm trên trục hoành ứng với $-1\\lt x\\lt3$.<br>b) Phần đồ thị nằm trên đường thẳng $y=3$ ứng với $0\\lt x\\lt2$."),
   E("Tìm parabol $y=ax^2+bx+c$ biết parabol cắt trục hoành tại hai điểm có hoành độ $1$ và $5$, và hàm số có giá trị nhỏ nhất bằng $-8$.", "Parabol có dạng $y=a(x-1)(x-5)$, trục đối xứng $x=3$. Tại $x=3$: $a\\cdot2\\cdot(-2)=-4a=-8\\Leftrightarrow a=2$ (thỏa mãn $a\\gt0$).<br>$y=2(x-1)(x-5)=2x^2-12x+10$."),
  ]),
 bo("toan10-bai16-vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
   C("Tìm $m$ để giá trị nhỏ nhất của hàm số $y=x^2-2x+m$ trên $[2;5]$ bằng 7.", "$m=7$", "$m=8$", "$m=-8$", "$m=6$", "Hàm số đồng biến trên $[2;5]$ nên giá trị nhỏ nhất là $y(2)=m$. Vậy $m=7$."),
   C("Đường thẳng $y=m$ cắt parabol $y=x^2-4x+3$ tại hai điểm phân biệt khi", "$m\\gt-1$", "$m\\lt-1$", "$m\\gt3$", "$m\\ge-1$", "Đỉnh $(2;-1)$, bề lõm quay lên nên $y=m$ cắt tại hai điểm khi $m\\gt-1$."),
   C("Parabol $y=x^2+bx+c$ đi qua $A(1;0)$ và có trục đối xứng $x=3$. Khi đó", "$b=-6$, $c=5$", "$b=6$, $c=-7$", "$b=-3$, $c=2$", "$b=-6$, $c=-5$", r"$-\dfrac b2=3\Leftrightarrow b=-6$; $1-6+c=0\Leftrightarrow c=5$."),
   C("Cho hai số $x,y$ thỏa mãn $x+y=4$. Giá trị nhỏ nhất của $x^2+y^2$ là", "$8$", "$16$", "$4$", "$10$", "$x^2+(4-x)^2=2x^2-8x+16$, nhỏ nhất tại $x=2$ bằng 8."),
   C("Cho parabol $(P)\\colon y=x^2-2(m+1)x+m^2$. Khi $m$ thay đổi, đỉnh của $(P)$ luôn thuộc đường thẳng", "$y=-2x+1$", "$y=2x+1$", "$y=-2x-1$", "$y=-x+1$", "$x_I=m+1$; $y_I=m^2-(m+1)^2=-2m-1$. Thay $m=x_I-1$: $y_I=-2x_I+1$."),
   C("Cho hàm số $f(x)=ax^2+bx+c$ thỏa mãn $f(1)=f(7)$, $a\\gt0$. Giá trị nhỏ nhất của hàm số đạt tại", "$x=4$", "$x=3$", "$x=8$", "$x=6$", r"Trục đối xứng đi qua trung điểm của $1$ và $7$: $x=\dfrac{1+7}2=4$."),
  ], tf=[
   D("Cầu thủ ném bóng rổ, quỹ đạo bóng là parabol. Chọn gốc $O$ tại chân cầu thủ trên mặt sân, bóng rời tay ở độ cao 2 m, đạt độ cao lớn nhất 4 m khi cách cầu thủ 4 m theo phương ngang.", ("Parabol có đỉnh $(4;4)$.", True, "Điểm cao nhất của quỹ đạo."), (r"Phương trình quỹ đạo là $y=-\dfrac18(x-4)^2+4$.", True, r"$y=a(x-4)^2+4$ qua $(0;2)$: $16a=-2\Leftrightarrow a=-\dfrac18$."), ("Khi cách cầu thủ 6 m theo phương ngang, bóng ở độ cao 3,5 m.", True, r"$-\dfrac18\cdot4+4=3{,}5$."), ("Nếu không vướng vật gì, bóng chạm đất khi cách cầu thủ đúng 8 m.", False, r"Tại $x=8$: $y=2$ m. Bóng chạm đất khi $(x-4)^2=32$, $x=4+4\sqrt2\approx9{,}66$ m.")),
  ], sa=[
   S("Một khách sạn có 50 phòng. Giá 300 nghìn đồng/phòng/ngày thì kín phòng; cứ tăng thêm 20 nghìn đồng thì có thêm 2 phòng trống. Để doanh thu một ngày lớn nhất, giá mỗi phòng là bao nhiêu nghìn đồng?", 400, "Tăng $x$ lần: doanh thu $(300+20x)(50-2x)=-40x^2+400x+15000$, lớn nhất tại $x=5$. Giá $300+100=400$ nghìn đồng (doanh thu 16 triệu đồng/ngày).", "nghìn đồng"),
   S("Cổng parabol rộng 12 m ở chân và cao 9 m. Một xe tải rộng 4 m (đi chính giữa cổng) có thể cao tối đa bao nhiêu mét để vừa chạm cổng?", 8, r"Gốc tọa độ ở giữa chân cổng: $y=9-\dfrac{x^2}4$ (vì $y(6)=0$). Tại $x=2$: $y=8$.", "m"),
   S("Tìm giá trị nhỏ nhất của biểu thức $A=(x-1)(x-3)(x^2-4x+5)$.", -1, "Đặt $t=x^2-4x=(x-2)^2-4\\ge-4$. $A=(t+3)(t+5)=(t+4)^2-1\\ge-1$, dấu bằng khi $t=-4$, tức là $x=2$."),
   S("Tìm số nguyên $m$ nhỏ nhất để hàm số $y=-x^2+2mx+5$ đồng biến trên khoảng $(-\\infty;4)$.", 4, "Hàm số đồng biến trên $(-\\infty;m)$. Cần $m\\ge4$."),
  ], es=[
   E("Cho parabol $(P)\\colon y=x^2-3x+2$ và đường thẳng $d\\colon y=x+m$.<br>a) Tìm $m$ để $d$ cắt $(P)$ tại hai điểm phân biệt $A$, $B$.<br>b) Tìm $m$ để $AB=4\\sqrt2$.", r"a) $x^2-4x+2-m=0$ có $\Delta'=4-2+m=m+2\gt0\Leftrightarrow m\gt-2$.<br>b) $A(x_1;x_1+m)$, $B(x_2;x_2+m)$ nên $AB=\sqrt2\,|x_1-x_2|=\sqrt2\cdot2\sqrt{m+2}$. $AB=4\sqrt2\Leftrightarrow\sqrt{m+2}=2\Leftrightarrow m=2$ (thỏa mãn)."),
   E("Dây cáp chính giữa hai trụ cầu treo có dạng parabol. Hai trụ cách nhau 100 m, điểm treo trên mỗi trụ cao 30 m so với mặt cầu, điểm thấp nhất của dây cao 5 m so với mặt cầu. Tính độ dài dây treo thẳng đứng nối mặt cầu với dây cáp tại vị trí cách trụ 20 m.", r"Gốc $O$ trên mặt cầu ở chính giữa. $y=ax^2+5$, qua $(50;30)$: $2500a=25\Leftrightarrow a=\dfrac1{100}$.<br>Vị trí cách trụ 20 m có $x=30$: $y=\dfrac{900}{100}+5=14$ (m)."),
   E("Một tiệm bán mỗi chiếc bánh giá 30 nghìn đồng thì mỗi ngày bán được 100 chiếc. Cứ giảm giá 1 nghìn đồng mỗi chiếc thì bán thêm được 10 chiếc. Tiền vốn mỗi chiếc là 16 nghìn đồng.<br>a) Viết hàm số biểu thị lợi nhuận mỗi ngày khi giảm giá $x$ nghìn đồng mỗi chiếc.<br>b) Tiệm nên bán giá nào để lợi nhuận lớn nhất? Lợi nhuận đó là bao nhiêu?", r"a) Mỗi chiếc lãi $30-x-16=14-x$ (nghìn đồng), bán được $100+10x$ chiếc. Lợi nhuận $y=(14-x)(100+10x)=-10x^2+40x+1400$ với $0\le x\le14$.<br>b) $a=-10\lt0$, đỉnh tại $x=-\dfrac{40}{2\cdot(-10)}=2$, $y=-40+80+1400=1440$. Tiệm nên bán giá 28 nghìn đồng, lợi nhuận lớn nhất 1 440 nghìn đồng mỗi ngày."),
  ]),
]
