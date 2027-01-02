# Toan 10 (KNTT, tap 2) - Bai 15. Ham so: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai15"
GAP = ve((-3, 4), (-2, 4), doan=[((-3, -1), (-1, 3)), ((-1, 3), (2, -1)), ((2, -1), (4, 1))], diem=[(-1, 3, "", "t"), (2, -1, "", "b"), (-3, -1, "", "b"), (4, 1, "", "t")], dut=[((-1, 0), (-1, 3)), ((0, 3), (-1, 3)), ((2, 0), (2, -1)), ((0, -1), (2, -1))])
PARA = ve((-3, 3), (-1, 5), do=[(lambda x: x * x / 2, -3, 3)], diem=[(2, 2, "A", "br"), (-2, 2, "B", "bl")])
PHIEU = [
 chon("kn", "Hoạt động 1. Khái niệm hàm số", "Nhiệt độ ở một trạm đo tại TP. Hồ Chí Minh trong một buổi sáng được ghi lại như sau.",
      bang(["Thời điểm $t$ (giờ)", "6", "7", "8", "9", "10"], ["Nhiệt độ $T$ (°C)", "25", "26", "28", "30", "31"]) +
      "<p>a) Mỗi giá trị của $t$ trong bảng cho [[đúng một|hai|nhiều]] giá trị của $T$. Ta nói $T$ là [[hàm số|biến số|hằng số]] của $t$; $t$ gọi là [[biến số|hàm số|tập giá trị]].</p>"
      "<p>b) Tập xác định là [[{6; 7; 8; 9; 10}|{25; 26; 28; 30; 31}|ℝ]], tập giá trị là [[{25; 26; 28; 30; 31}|{6; 7; 8; 9; 10}|ℝ]].</p><p>c) $T(8)=$ [[28|26|30]] và $T(t)=31$ khi $t=$ [[10|9|31]].</p>",
      "Ghi nhớ: nếu với <b>mỗi</b> giá trị của $x$ thuộc tập $D$ có <b>một và chỉ một</b> giá trị tương ứng của $y$ thuộc tập số thực $\\mathbb R$ thì ta có một hàm số. $D$ là tập xác định; tập các giá trị $y$ nhận được là tập giá trị.", "I. Hình thành kiến thức"),
 chon("txd", "Hoạt động 2. Tìm tập xác định", "Tập xác định của hàm số cho bằng công thức $y=f(x)$ là tập tất cả các số thực $x$ để biểu thức $f(x)$ có nghĩa.",
      r"<p>a) $y=\dfrac{2}{x-3}$ có nghĩa khi [[x − 3 ≠ 0|x − 3 > 0|x − 3 ≥ 0]], nên tập xác định là [[ℝ \ {3}|(3; +∞)|ℝ]].</p>"
      r"<p>b) $y=\sqrt{2x-4}$ có nghĩa khi [[2x − 4 ≥ 0|2x − 4 > 0|2x − 4 ≠ 0]], nên tập xác định là [[[2; +∞)|(2; +∞)|ℝ \ {2}]].</p>"
      r"<p>c) $y=\dfrac{1}{\sqrt{x+1}}$ có nghĩa khi [[x + 1 > 0|x + 1 ≥ 0|x + 1 ≠ 0]], nên tập xác định là [[(−1; +∞)|[−1; +∞)|ℝ \ {−1}]].</p><p>d) $y=x^2-5x$ có tập xác định là [[ℝ|[0; +∞)|ℝ \ {0; 5}]].</p>",
      "Ghi nhớ: mẫu thức khác 0; biểu thức dưới dấu căn bậc hai không âm; căn nằm dưới mẫu thì biểu thức trong căn phải dương."),
 chon("dt", "Hoạt động 3. Đồ thị của hàm số", r"Hình bên là đồ thị hàm số $y=\dfrac12x^2$." + PARA,
      "<p>a) Điểm $A$ có hoành độ 2 nên tung độ là [[2|4|1]].</p><p>b) Hai điểm trên đồ thị có tung độ 2 có hoành độ là [[2 và −2|4 và −4|1 và −1]].</p>"
      r"<p>c) Điểm $M(4;8)$ [[thuộc|không thuộc]] đồ thị, vì $\dfrac12\cdot4^2=$ [[8|16|4]].</p><p>d) Tập giá trị của hàm số là [[[0; +∞)|ℝ|(0; +∞)]].</p>",
      "Ghi nhớ: điểm $M(x_0;y_0)$ thuộc đồ thị hàm số $y=f(x)$ khi $x_0\\in D$ và $y_0=f(x_0)$."),
 chon("bt", "Hoạt động 4. Đồng biến, nghịch biến", "Quan sát đồ thị hàm số $y=f(x)$ xác định trên đoạn $[-3;4]$." + GAP,
      "<p>a) Trên khoảng $(-3;-1)$ đồ thị [[đi lên|đi xuống|nằm ngang]] từ trái sang phải nên hàm số [[đồng biến|nghịch biến]].</p><p>b) Trên khoảng $(-1;2)$ đồ thị [[đi xuống|đi lên|nằm ngang]] nên hàm số [[nghịch biến|đồng biến]].</p>"
      "<p>c) Trên khoảng $(2;4)$ hàm số [[đồng biến|nghịch biến]].</p><p>d) Giá trị lớn nhất của hàm số là [[3|4|−1]], đạt tại $x=$ [[−1|3|2]].</p>",
      "Ghi nhớ: hàm số đồng biến trên $(a;b)$ nếu với mọi $x_1,x_2\\in(a;b)$, $x_1\\lt x_2$ thì $f(x_1)\\lt f(x_2)$; nghịch biến nếu $x_1\\lt x_2$ thì $f(x_1)\\gt f(x_2)$."),
 chon("l1", "Bài 1. Chọn tập xác định", "Làm ra nháp rồi chọn.", hang((r"a) $y=\dfrac{x+1}{x^2-4}$", "[[ℝ \\ {−2; 2}|ℝ \\ {2}|ℝ \\ {−1}]]"), (r"b) $y=\sqrt{6-3x}$", "[[(−∞; 2]|[2; +∞)|(−∞; 2)]]"), (r"c) $y=\sqrt{x}+\sqrt{5-x}$", "[[[0; 5]|(0; 5)|[5; +∞)]]"), (r"d) $y=\dfrac{1}{x^2+1}$", "[[ℝ|ℝ \\ {−1}|ℝ \\ {−1; 1}]]")), phan="II. Luyện tập"),
 viet("l2", "Bài 2. Tính giá trị hàm số", r"Cho hàm số $f(x)=\begin{cases}2x+1&\text{nếu }x\le 1\\x^2-3&\text{nếu }x\gt 1\end{cases}$.<br>a) Tính $f(-2)$, $f(1)$, $f(3)$.<br>b) Tìm $x$ để $f(x)=6$.",
      r"a) $f(-2)=2\cdot(-2)+1=-3$; $f(1)=2\cdot1+1=3$; $f(3)=3^2-3=6$.<br>b) Với $x\le1$: $2x+1=6\Leftrightarrow x=2{,}5$ (loại). Với $x\gt1$: $x^2-3=6\Leftrightarrow x^2=9\Leftrightarrow x=3$ (nhận) hoặc $x=-3$ (loại). Vậy $x=3$."),
 viet("l3", "Bài 3. Xét tính đồng biến, nghịch biến", r"Chứng minh hàm số $f(x)=-3x+5$ nghịch biến trên $\mathbb R$.",
      r"Lấy hai số tùy ý $x_1\lt x_2$. Khi đó $-3x_1\gt-3x_2$, suy ra $-3x_1+5\gt-3x_2+5$, tức là $f(x_1)\gt f(x_2)$. Vậy hàm số nghịch biến trên $\mathbb R$."),
 viet("vd", "Bài 4. Cước taxi", "Một hãng taxi tính cước: 12 000 đồng cho kilômét đầu tiên trở xuống; từ kilômét thứ hai, mỗi kilômét thêm 15 000 đồng (quãng đường lẻ tính theo tỉ lệ).<br>a) Viết công thức tính số tiền $T(x)$ (nghìn đồng) theo quãng đường $x$ (km), $x\\gt0$.<br>b) Đi 7 km phải trả bao nhiêu tiền?<br>c) Trả 87 nghìn đồng thì đã đi bao nhiêu kilômét?",
      r"a) $T(x)=\begin{cases}12&\text{nếu }0\lt x\le1\\12+15(x-1)&\text{nếu }x\gt1\end{cases}$, hay $T(x)=15x-3$ khi $x\gt1$.<br>b) $T(7)=15\cdot7-3=102$ (nghìn đồng).<br>c) $15x-3=87\Leftrightarrow x=6$ (km).", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai15-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C("Bảng nào sau đây <b>không</b> cho ta $y$ là hàm số của $x$? (Mỗi bảng ghi các cặp $(x;y)$.)", "$(1;2),\\ (1;3),\\ (2;4)$", "$(1;2),\\ (2;2),\\ (3;2)$", "$(0;0),\\ (1;1),\\ (2;4)$", "$(-1;1),\\ (0;0),\\ (1;1)$", "Giá trị $x=1$ ứng với hai giá trị $y=2$ và $y=3$ nên không phải hàm số. Nhiều giá trị $x$ có cùng một giá trị $y$ thì vẫn là hàm số."),
   C("Cho hàm số $f(x)=x^2-3x+1$. Giá trị $f(-2)$ bằng", "$11$", "$-1$", "$3$", "$-9$", "$f(-2)=(-2)^2-3\\cdot(-2)+1=4+6+1=11$."),
   C(r"Tập xác định của hàm số $y=\dfrac{x+2}{x-5}$ là", r"$\mathbb R\setminus\{5\}$", r"$\mathbb R\setminus\{-2\}$", r"$(5;+\infty)$", r"$\mathbb R\setminus\{-2;5\}$", r"Mẫu thức phải khác 0: $x-5\ne0\Leftrightarrow x\ne5$."),
   C(r"Tập xác định của hàm số $y=\sqrt{x-7}$ là", r"$[7;+\infty)$", r"$(7;+\infty)$", r"$(-\infty;7]$", r"$\mathbb R\setminus\{7\}$", r"$x-7\ge0\Leftrightarrow x\ge7$."),
   C("Điểm nào sau đây thuộc đồ thị hàm số $y=2x^2-1$?", "$(-1;1)$", "$(1;3)$", "$(0;1)$", "$(2;15)$", "Thay $x=-1$: $2\\cdot(-1)^2-1=1$ đúng bằng tung độ. Các điểm còn lại không thỏa mãn: tại $x=1,0,2$ hàm số nhận giá trị $1,-1,7$."),
   C("Hàm số nào sau đây đồng biến trên $\\mathbb R$?", "$y=3x-2$", "$y=-x+4$", "$y=5$", "$y=x^2$", "Hàm số bậc nhất $y=ax+b$ đồng biến trên $\\mathbb R$ khi $a\\gt0$. Hàm số $y=x^2$ chỉ đồng biến trên $(0;+\\infty)$."),
   C("Hàm số $y=f(x)$ có đồ thị như hình vẽ." + GAP + "Hàm số nghịch biến trên khoảng nào?", "$(-1;2)$", "$(-3;-1)$", "$(2;4)$", "$(-1;4)$", "Trên khoảng $(-1;2)$ đồ thị đi xuống từ trái sang phải."),
   C("Với đồ thị sau, giá trị $f(2)$ bằng" + GAP, "$-1$", "$3$", "$2$", "$1$", "Điểm trên đồ thị có hoành độ 2 có tung độ $-1$."),
   C("Tập xác định của hàm số $y=x^3-2x+5$ là", r"$\mathbb R$", r"$(0;+\infty)$", r"$\mathbb R\setminus\{0\}$", r"$[5;+\infty)$", "Đa thức luôn có nghĩa với mọi số thực $x$."),
   C("Cho hàm số $f(x)=\\begin{cases}x+4&\\text{nếu }x\\lt0\\\\2x&\\text{nếu }x\\ge0\\end{cases}$. Giá trị $f(0)$ bằng", "$0$", "$4$", "$2$", "$-4$", "Vì $0\\ge0$ nên dùng công thức $2x$: $f(0)=0$."),
   C("Một vòi nước chảy vào bể đang có sẵn 50 lít, mỗi phút chảy thêm 8 lít. Thể tích nước $V$ (lít) trong bể sau $t$ phút ($t\\ge0$, bể chưa đầy) là", "$V=50+8t$", "$V=8+50t$", "$V=58t$", "$V=50-8t$", "Sau $t$ phút có thêm $8t$ lít, cộng 50 lít sẵn có."),
   C("Tập giá trị của hàm số $y=x^2+3$ là", r"$[3;+\infty)$", r"$\mathbb R$", r"$(3;+\infty)$", r"$[0;+\infty)$", "$x^2\\ge0$ nên $y\\ge3$; $y=3$ khi $x=0$."),
   C(r"Tập xác định của hàm số $y=\dfrac{3}{\sqrt{4-x}}$ là", r"$(-\infty;4)$", r"$(-\infty;4]$", r"$(4;+\infty)$", r"$\mathbb R\setminus\{4\}$", r"Căn nằm dưới mẫu nên $4-x\gt0\Leftrightarrow x\lt4$."),
   C("Hàm số $f(x)$ nghịch biến trên khoảng $(1;5)$. Khẳng định nào đúng?", "$f(2)\\gt f(4)$", "$f(2)\\lt f(4)$", "$f(2)=f(4)$", "$f(3)\\lt f(4)$", "Hàm số nghịch biến: $x$ tăng thì $f(x)$ giảm. Vì $2\\lt4$ nên $f(2)\\gt f(4)$."),
  ], tf=[
   D(r"Cho hàm số $f(x)=\dfrac{2x-1}{x+3}$.", (r"Tập xác định là $\mathbb R\setminus\{-3\}$.", True, "$x+3\\ne0\\Leftrightarrow x\\ne-3$."), ("$f(0)=\\dfrac13$.", False, "$f(0)=\\dfrac{-1}{3}=-\\dfrac13$."), ("Điểm $M(4;1)$ thuộc đồ thị hàm số.", True, "$f(4)=\\dfrac{8-1}{7}=1$."), ("Có giá trị $x$ để $f(x)=2$.", False, "$\\dfrac{2x-1}{x+3}=2\\Rightarrow2x-1=2x+6$, vô lí.")),
   D("Cho hàm số $y=f(x)$ xác định trên đoạn $[-3;4]$ có đồ thị như hình vẽ." + GAP, ("Hàm số đồng biến trên khoảng $(-3;-1)$.", True, "Đồ thị đi lên trên khoảng này."), ("Hàm số đồng biến trên khoảng $(-1;2)$.", False, "Đồ thị đi xuống nên hàm số nghịch biến."), ("Giá trị lớn nhất của hàm số trên đoạn $[-3;4]$ là 3.", True, "Điểm cao nhất của đồ thị là $(-1;3)$."), ("$f(3)\\gt f(4)$.", False, "Hàm số đồng biến trên $(2;4)$ nên $f(3)\\lt f(4)=1$; cụ thể $f(3)=0$.")),
  ], sa=[
   S("Cho hàm số $f(x)=3x^2-4x+2$. Tính $f(3)$.", 17, "$f(3)=27-12+2=17$."),
   S("Tìm số nguyên nhỏ nhất thuộc tập xác định của hàm số $y=\\sqrt{2x-9}$.", 5, "$2x-9\\ge0\\Leftrightarrow x\\ge4{,}5$. Số nguyên nhỏ nhất là 5."),
   S("Biết điểm $A(2;m)$ thuộc đồ thị hàm số $y=x^3-5$. Tìm $m$.", 3, "$m=2^3-5=3$."),
  ]),
 bo("toan10-bai15-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C(r"Tập xác định của hàm số $y=\dfrac{x-1}{x^2-3x+2}$ là", r"$\mathbb R\setminus\{1;2\}$", r"$\mathbb R\setminus\{2\}$", r"$\mathbb R\setminus\{1\}$", r"$\mathbb R$", r"$x^2-3x+2=(x-1)(x-2)\ne0\Leftrightarrow x\ne1,\ x\ne2$. Phải xét mẫu thức trước khi rút gọn."),
   C(r"Tập xác định của hàm số $y=\sqrt{x+2}+\sqrt{3-x}$ là", "$[-2;3]$", "$(-2;3)$", "$[3;+\\infty)$", "$[-3;2]$", r"$x+2\ge0$ và $3-x\ge0$, tức là $-2\le x\le3$."),
   C(r"Tập xác định của hàm số $y=\dfrac{\sqrt{x}}{x-4}$ là", r"$[0;+\infty)\setminus\{4\}$", r"$(0;+\infty)\setminus\{4\}$", r"$\mathbb R\setminus\{4\}$", r"$(4;+\infty)$", r"Cần $x\ge0$ và $x\ne4$."),
   C("Cho $f(x)=\\begin{cases}x^2+1&\\text{nếu }x\\le2\\\\3x-4&\\text{nếu }x\\gt2\\end{cases}$. Giá trị $f(2)+f(3)$ bằng", "$10$", "$7$", "$15$", "$12$", "$f(2)=2^2+1=5$, $f(3)=3\\cdot3-4=5$. Tổng bằng 10."),
   C("Hàm số $y=(m-2)x+5$ đồng biến trên $\\mathbb R$ khi", "$m\\gt2$", "$m\\lt2$", "$m\\ge2$", "$m\\ne2$", "Hàm số $y=ax+b$ đồng biến khi $a\\gt0$, tức là $m-2\\gt0$."),
   C("Cho hàm số $f(x)=x^2$. Với $x_1\\lt x_2\\lt0$, khẳng định nào đúng?", "$f(x_1)\\gt f(x_2)$", "$f(x_1)\\lt f(x_2)$", "$f(x_1)=f(x_2)$", "$f(x_1)+f(x_2)=0$", "Trên $(-\\infty;0)$ hàm số $y=x^2$ nghịch biến. Ví dụ $f(-3)=9\\gt f(-1)=1$."),
   C("Đồ thị hàm số $y=x^2-4x+m$ đi qua điểm $A(1;5)$. Giá trị của $m$ là", "$8$", "$2$", "$5$", "$-8$", "$1-4+m=5\\Leftrightarrow m=8$."),
   C("Một cửa hàng in ảnh tính 5 000 đồng/ảnh cho 20 ảnh đầu, từ ảnh thứ 21 tính 4 000 đồng/ảnh. Số tiền in $x$ ảnh ($x\\gt20$), tính theo nghìn đồng, là", "$4x+20$", "$4x$", "$4x+100$", "$5x-20$", "$5\\cdot20+4(x-20)=4x+20$."),
   C("Tập giá trị của hàm số $y=\\sqrt{x-1}+2$ là", "$[2;+\\infty)$", "$[1;+\\infty)$", "$(2;+\\infty)$", "$[0;+\\infty)$", "$\\sqrt{x-1}\\ge0$ nên $y\\ge2$, dấu bằng khi $x=1$."),
   C(r"Hàm số $y=\dfrac{1}{x}$", "nghịch biến trên mỗi khoảng $(-\\infty;0)$ và $(0;+\\infty)$", "đồng biến trên mỗi khoảng $(-\\infty;0)$ và $(0;+\\infty)$", "nghịch biến trên $\\mathbb R$", "có tập xác định là $\\mathbb R$", "Trên từng khoảng, $x$ tăng thì $\\dfrac1x$ giảm. Không nói nghịch biến trên $\\mathbb R$ vì hàm số không xác định tại 0 và $f(-1)=-1\\lt f(1)=1$."),
  ], tf=[
   D("Cho hàm số $f(x)=\\begin{cases}-x+2&\\text{nếu }x\\lt1\\\\2x-1&\\text{nếu }x\\ge1\\end{cases}$.", ("$f(-3)=5$.", True, "$-3\\lt1$ nên $f(-3)=3+2=5$."), ("$f(1)=1$.", True, "$1\\ge1$ nên $f(1)=2-1=1$."), ("Hàm số đồng biến trên $\\mathbb R$.", False, "Trên $(-\\infty;1)$ hàm số là $-x+2$, nghịch biến."), ("Phương trình $f(x)=3$ có đúng một nghiệm.", False, "$-x+2=3\\Leftrightarrow x=-1$ (nhận); $2x-1=3\\Leftrightarrow x=2$ (nhận). Có hai nghiệm.")),
   D(r"Cho hàm số $g(x)=\sqrt{9-3x}$.", (r"Tập xác định là $(-\infty;3]$.", True, "$9-3x\\ge0\\Leftrightarrow x\\le3$."), ("$g(0)=3$.", True, "$g(0)=\\sqrt9=3$."), ("Hàm số đồng biến trên $(-\\infty;3)$.", False, "$x$ tăng thì $9-3x$ giảm nên $g(x)$ giảm."), ("$g(x)=6$ khi $x=-9$.", True, "$9-3x=36\\Leftrightarrow x=-9$.")),
  ], sa=[
   S("Có bao nhiêu số nguyên thuộc tập xác định của hàm số $y=\\sqrt{x+4}+\\sqrt{5-x}$?", 10, "$-4\\le x\\le5$, có $5-(-4)+1=10$ số nguyên."),
   S("Cho $f(x)=ax+b$ thỏa mãn $f(1)=5$, $f(3)=11$. Tính $f(10)$.", 32, "$a+b=5$, $3a+b=11$ nên $a=3$, $b=2$. $f(10)=32$."),
   S("Tìm $m$ để hàm số $y=\\dfrac{x}{2x-m}$ có tập xác định là $\\mathbb R\\setminus\\{3\\}$.", 6, "$2x-m=0\\Leftrightarrow x=\\dfrac m2=3$ nên $m=6$."),
   S("Một người đi xe máy với vận tốc không đổi 40 km/h từ A, lúc 7 giờ đã cách A 10 km và đang đi xa A. Hỏi lúc 9 giờ 30 phút người đó cách A bao nhiêu kilômét?", 110, "Sau 7 giờ $t$ giờ, khoảng cách là $s(t)=10+40t$. Với $t=2{,}5$: $s=110$.", "km"),
  ], es=[
   E(r"Tìm tập xác định của các hàm số:<br>a) $y=\dfrac{2x+1}{x^2-9}$;<br>b) $y=\sqrt{3x-12}$;<br>c) $y=\dfrac{\sqrt{x+1}}{x-2}$.", r"a) $x^2-9\ne0\Leftrightarrow x\ne\pm3$. $D=\mathbb R\setminus\{-3;3\}$.<br>b) $3x-12\ge0\Leftrightarrow x\ge4$. $D=[4;+\infty)$.<br>c) $x\ge-1$ và $x\ne2$. $D=[-1;+\infty)\setminus\{2\}$."),
   E("Xét tính đồng biến, nghịch biến của hàm số $y=x^2$ trên khoảng $(0;+\\infty)$ bằng định nghĩa.", "Lấy $x_1,x_2$ tùy ý thuộc $(0;+\\infty)$ với $x_1\\lt x_2$. Ta có $x_2^2-x_1^2=(x_2-x_1)(x_2+x_1)\\gt0$ vì $x_2-x_1\\gt0$ và $x_2+x_1\\gt0$. Suy ra $x_1^2\\lt x_2^2$. Vậy hàm số đồng biến trên $(0;+\\infty)$."),
  ]),
 bo("toan10-bai15-vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
   C(r"Tập xác định của hàm số $y=\dfrac{\sqrt{x+3}}{|x|-2}$ là", r"$[-3;+\infty)\setminus\{-2;2\}$", r"$[-3;+\infty)\setminus\{2\}$", r"$(-3;+\infty)\setminus\{-2;2\}$", r"$\mathbb R\setminus\{-2;2\}$", r"$x\ge-3$ và $|x|\ne2\Leftrightarrow x\ne\pm2$. Cả $-2$ và $2$ đều lớn hơn $-3$ nên đều phải loại."),
   C("Tìm $m$ để hàm số $y=\\sqrt{x-m}$ xác định với mọi $x\\in[2;5]$.", "$m\\le2$", "$m\\ge2$", "$m\\le5$", "$m\\lt2$", "Tập xác định là $[m;+\\infty)$. Cần $[2;5]\\subset[m;+\\infty)$, tức là $m\\le2$."),
   C("Cho hàm số $f$ thỏa mãn $f(2x-1)=4x+3$ với mọi $x$. Khi đó $f(x)$ bằng", "$2x+5$", "$2x+1$", "$4x+5$", "$2x+3$", "Đặt $t=2x-1$ thì $4x=2t+2$, nên $f(t)=2t+5$."),
   C("Cho hàm số $f(x)$ đồng biến trên $\\mathbb R$. Bất đẳng thức $f(2m)\\gt f(m+3)$ xảy ra khi", "$m\\gt3$", "$m\\lt3$", "$m\\gt1$", "$m\\gt-3$", "Hàm số đồng biến nên $f(2m)\\gt f(m+3)\\Leftrightarrow2m\\gt m+3\\Leftrightarrow m\\gt3$."),
   C("Một tấm tôn rộng 30 cm được gập hai bên lên vuông góc, mỗi bên $x$ cm, để làm máng nước có mặt cắt hình chữ nhật. Diện tích mặt cắt là hàm số", "$S=x(30-2x),\\ 0\\lt x\\lt15$", "$S=x(30-x),\\ 0\\lt x\\lt30$", "$S=2x(30-x),\\ 0\\lt x\\lt15$", "$S=x(15-x),\\ 0\\lt x\\lt15$", "Đáy còn lại $30-2x$ (cm), chiều cao $x$ (cm). Điều kiện $30-2x\\gt0$ nên $0\\lt x\\lt15$."),
   C("Giá trị lớn nhất của hàm số $f(x)=-2x+7$ trên đoạn $[1;4]$ là", "$5$", "$-1$", "$7$", "$4$", "Hàm số nghịch biến nên lớn nhất tại đầu mút trái: $f(1)=5$."),
  ], tf=[
   D("Giá điện sinh hoạt (giả định) có 3 bậc: 50 kWh đầu giá 2 nghìn đồng/kWh; từ kWh 51 đến 100 giá 2,2 nghìn đồng/kWh; từ kWh 101 trở đi giá 2,5 nghìn đồng/kWh. Gọi $T(x)$ (nghìn đồng) là tiền điện khi dùng $x$ kWh.", ("Với $0\\le x\\le50$ thì $T(x)=2x$.", True, "Toàn bộ số điện tính theo bậc 1."), ("$T(80)=176$.", False, "$T(80)=50\\cdot2+30\\cdot2{,}2=166$ (nghìn đồng), không tính 2,2 nghìn cho cả 80 kWh."), ("Với $x\\gt100$ thì $T(x)=2{,}5x-40$.", True, "$100+110+2{,}5(x-100)=2{,}5x-40$."), ("Nhà trả 335 nghìn đồng đã dùng 150 kWh.", True, "$2{,}5x-40=335\\Leftrightarrow x=150$.")),
  ], sa=[
   S("Cho hàm số $f(x)=x^2+bx+c$ thỏa mãn $f(0)=3$ và $f(2)=-1$. Tính $f(5)$.", 8, "$c=3$; $4+2b+3=-1\\Leftrightarrow b=-4$. $f(5)=25-20+3=8$."),
   S("Có bao nhiêu số nguyên $m$ thuộc đoạn $[-5;5]$ để hàm số $y=\\dfrac{1}{\\sqrt{x-m+2}}$ xác định với mọi $x\\in(0;+\\infty)$?", 8, "Cần $x\\gt m-2$ với mọi $x\\gt0$, tức là $m-2\\le0\\Leftrightarrow m\\le2$. Các số nguyên từ $-5$ đến $2$: 8 số."),
   S("Một bãi xe thu 20 nghìn đồng cho 2 giờ đầu, sau đó mỗi giờ thêm 8 nghìn đồng (tính theo giờ tròn). Xe gửi bao nhiêu giờ thì phải trả 68 nghìn đồng?", 8, "$20+8(x-2)=68\\Leftrightarrow x=8$.", "giờ"),
   S("Cho $f(x)=\\begin{cases}2x+a&\\text{nếu }x\\lt1\\\\x^2+3&\\text{nếu }x\\ge1\\end{cases}$. Tìm $a$ biết $f(-1)+f(2)=10$.", 5, "$f(-1)=a-2$, $f(2)=7$. $a+5=10\\Leftrightarrow a=5$."),
  ], es=[
   E("Một công ty cho thuê xe tính giá: dưới hoặc bằng 100 km trả trọn gói 800 nghìn đồng; từ kilômét thứ 101 tính thêm 6 nghìn đồng/km.<br>a) Viết hàm số $y$ (nghìn đồng) theo quãng đường $x$ (km), $x\\gt0$.<br>b) Bạn An trả 1 250 nghìn đồng. Hỏi An đã đi bao nhiêu kilômét?<br>c) Công ty khác tính 7,5 nghìn đồng/km cho mọi quãng đường. Đi 150 km thì thuê công ty nào rẻ hơn?", "a) $y=800$ nếu $0\\lt x\\le100$; $y=800+6(x-100)=6x+200$ nếu $x\\gt100$.<br>b) $6x+200=1250\\Leftrightarrow x=175$ (km).<br>c) Công ty thứ nhất: $6\\cdot150+200=1100$ (nghìn đồng). Công ty thứ hai: $7{,}5\\cdot150=1125$ (nghìn đồng). Thuê công ty thứ nhất rẻ hơn 25 nghìn đồng."),
   E(r"Tìm tất cả các giá trị của $m$ để hàm số $y=\sqrt{x-m+1}+\dfrac{2x}{\sqrt{-x+2m}}$ xác định trên khoảng $(0;1)$.", r"Điều kiện: $x\ge m-1$ và $x\lt2m$. Với mọi $x\in(0;1)$ phải có $m-1\le x$ và $x\lt2m$, nên $m-1\le0$ và $2m\ge1$.<br>Vậy $\dfrac12\le m\le1$."),
   E(r"Chứng minh hàm số $f(x)=\dfrac{x+1}{x-2}$ nghịch biến trên khoảng $(2;+\infty)$.", r"Ta có $f(x)=1+\dfrac{3}{x-2}$. Lấy $x_1,x_2\in(2;+\infty)$, $x_1\lt x_2$. Khi đó $0\lt x_1-2\lt x_2-2$ nên $\dfrac{3}{x_1-2}\gt\dfrac{3}{x_2-2}$, suy ra $f(x_1)\gt f(x_2)$. Vậy hàm số nghịch biến trên $(2;+\infty)$."),
  ]),
]
