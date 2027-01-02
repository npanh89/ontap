# Toan 10 (KNTT, tap 1) - Bai 2. Tap hop va cac phep toan tren tap hop: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
from hinh import _svg, K
KEY = "toan10-bai2"
def ven(a, b, c, ngoai="", A="A", B="B", to=""):
    t = lambda x, y, s: f'<text x="{x}" y="{y}" text-anchor="middle">{s}</text>'
    f = {"": "", "giao": '<path d="M150 46a60 60 0 0 1 0 88a60 60 0 0 1 0 -88z" fill="#93c5fd"/>'}[to]
    return _svg(300, 180, f'<rect x="4" y="4" width="292" height="172" fill="none" stroke="#111"/>{f}<circle cx="110" cy="90" r="60" fill="none" stroke="{K}" stroke-width="2"/><circle cx="190" cy="90" r="60" fill="none" stroke="#c2410c" stroke-width="2"/>' + t(80, 95, a) + t(150, 95, b) + t(222, 95, c) + t(270, 165, ngoai) + f'<text x="56" y="38" font-style="italic">{A}</text><text x="236" y="38" font-style="italic">{B}</text>')
PHIEU = [
 chon("th", "Hoạt động 1. Cách viết tập hợp, tập con", "Cho $A=\\{x\\in\\mathbb N\\mid x\\lt5\\}$ và $B=\\{1;3\\}$.",
      "<p>a) Liệt kê: $A=$ [[{0; 1; 2; 3; 4}|{1; 2; 3; 4}|{0; 1; 2; 3; 4; 5}]], số phần tử $n(A)=$ [[5|4|6]].</p><p>b) $3$ [[∈|∉|⊂]] $A$; $5$ [[∉|∈|⊂]] $A$; $B$ [[⊂|∈|⊃]] $A$ vì mọi phần tử của $B$ đều thuộc $A$.</p><p>c) Tập hợp $\\{x\\in\\mathbb R\\mid x^2=-1\\}$ là [[∅|{−1}|{1; −1}]].</p>",
      "Ghi nhớ: $T\\subset S$ nếu mọi phần tử của $T$ đều là phần tử của $S$. Tập rỗng là tập con của mọi tập hợp. Hai tập hợp bằng nhau khi $S\\subset T$ và $T\\subset S$.", "I. Hình thành kiến thức"),
 chon("kd", "Hoạt động 2. Khoảng, đoạn, nửa khoảng", "Viết mỗi tập hợp dưới dạng khoảng, đoạn, nửa khoảng.",
      hang((r"a) $\{x\in\mathbb R\mid -2\le x\le3\}$", "[[[−2; 3]|(−2; 3)|(−2; 3]]]"), (r"b) $\{x\in\mathbb R\mid 1\lt x\lt4\}$", "[[(1; 4)|[1; 4]|[1; 4)]]"), (r"c) $\{x\in\mathbb R\mid x\ge5\}$", "[[[5; +∞)|(5; +∞)|(−∞; 5]]]"), (r"d) $\{x\in\mathbb R\mid x\lt0\}$", "[[(−∞; 0)|(−∞; 0]|(0; +∞)]]")),
      r"Các tập số: $\mathbb N\subset\mathbb Z\subset\mathbb Q\subset\mathbb R$. Dấu $\le,\ge$ dùng ngoặc vuông; dấu $\lt,\gt$ và vô cực dùng ngoặc tròn."),
 chon("pt", "Hoạt động 3. Giao, hợp, hiệu", "Lớp 10A có các bạn chơi bóng đá: $A$ = {An; Bình; Châu; Dũng}, chơi cầu lông: $B$ = {Châu; Dũng; Hà}.",
      "<p>a) Các bạn chơi cả hai môn: $A\\cap B=$ [[{Châu; Dũng}|{An; Bình}|{Hà}]].</p><p>b) Các bạn chơi ít nhất một môn: $A\\cup B$ có [[5|7|2]] bạn.</p><p>c) Các bạn chơi bóng đá mà không chơi cầu lông: $A\\setminus B=$ [[{An; Bình}|{Hà}|{Châu; Dũng}]].</p><p>d) $B\\setminus A=$ [[{Hà}|{An; Bình}|∅]].</p>",
      r"Ghi nhớ: $A\cap B$: thuộc cả hai; $A\cup B$: thuộc ít nhất một; $A\setminus B$: thuộc $A$ nhưng không thuộc $B$. Nếu $A\subset E$ thì $C_EA=E\setminus A$ gọi là phần bù của $A$ trong $E$."),
 chon("so", "Hoạt động 4. Phép toán trên các tập số", "Cho $A=(-1;4]$ và $B=[2;6)$. Em vẽ hai trục số vào nháp để quan sát.",
      hang((r"a) $A\cap B$", "[[[2; 4]|(2; 4)|[2; 4)]]"), (r"b) $A\cup B$", "[[(−1; 6)|[−1; 6]|(−1; 6]]]"), (r"c) $A\setminus B$", "[[(−1; 2)|(−1; 2]|[−1; 2)]]"), (r"d) $B\setminus A$", "[[(4; 6)|[4; 6)|(4; 6]]]")), "Chú ý các đầu mút: $2\\in B$ nên $2\\notin A\\setminus B$; $4\\in A$ nên $4\\notin B\\setminus A$."),
 viet("l1", "Bài 1. Liệt kê phần tử", r"Viết các tập hợp sau bằng cách liệt kê phần tử:<br>a) $A=\{x\in\mathbb Z\mid -3\le x\lt2\}$;<br>b) $B=\{x\in\mathbb R\mid x^2-5x+6=0\}$;<br>c) $C=\{n\in\mathbb N\mid n$ là ước của $18\}$.", r"a) $A=\{-3;-2;-1;0;1\}$.<br>b) $B=\{2;3\}$.<br>c) $C=\{1;2;3;6;9;18\}$.", "II. Luyện tập"),
 viet("l2", "Bài 2. Phép toán", r"Cho $A=(-\infty;3)$, $B=[-2;5]$.<br>a) Tìm $A\cap B$, $A\cup B$, $A\setminus B$, $B\setminus A$.<br>b) Tìm phần bù của $A$ trong $\mathbb R$.", r"a) $A\cap B=[-2;3)$; $A\cup B=(-\infty;5]$; $A\setminus B=(-\infty;-2)$; $B\setminus A=[3;5]$.<br>b) $C_{\mathbb R}A=[3;+\infty)$."),
 viet("vd", "Bài 3. Khảo sát câu lạc bộ", "Lớp 10B có 40 học sinh, trong đó 18 bạn tham gia câu lạc bộ Tiếng Anh, 15 bạn tham gia câu lạc bộ Tin học, 6 bạn tham gia cả hai." + ven("?", "6", "?", "?", "Anh", "Tin") + "a) Có bao nhiêu bạn chỉ tham gia câu lạc bộ Tiếng Anh?<br>b) Có bao nhiêu bạn tham gia ít nhất một câu lạc bộ?<br>c) Có bao nhiêu bạn không tham gia câu lạc bộ nào?",
      "a) $18-6=12$ (bạn).<br>b) $18+15-6=27$ (bạn).<br>c) $40-27=13$ (bạn)." + ven("12", "6", "9", "13", "Anh", "Tin"), "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai2-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C("Cho $A=\\{1;2;3;4\\}$. Khẳng định nào đúng?", r"$\{1;2\}\subset A$", r"$\{1\}\in A$", r"$5\in A$", r"$1\subset A$", "Dùng $\\subset$ giữa hai tập hợp, $\\in$ giữa phần tử và tập hợp."),
   C(r"Tập hợp $\{x\in\mathbb N\mid x\le3\}$ viết bằng cách liệt kê là", r"$\{0;1;2;3\}$", r"$\{1;2;3\}$", r"$\{0;1;2\}$", r"$\{1;2\}$", r"$0\in\mathbb N$ và lấy cả 3."),
   C(r"Cho $A=\{1;3;5;7\}$, $B=\{3;4;5\}$. Tập hợp $A\cap B$ là", r"$\{3;5\}$", r"$\{1;3;4;5;7\}$", r"$\{1;7\}$", r"$\{4\}$", "Các phần tử chung."),
   C(r"Cho $A=\{1;3;5;7\}$, $B=\{3;4;5\}$. Tập hợp $A\setminus B$ là", r"$\{1;7\}$", r"$\{4\}$", r"$\{3;5\}$", r"$\{1;4;7\}$", "Thuộc $A$ nhưng không thuộc $B$."),
   C(r"Cho $A=\{1;3;5;7\}$, $B=\{3;4;5\}$. Số phần tử của $A\cup B$ là", "$5$", "$7$", "$4$", "$2$", r"$A\cup B=\{1;3;4;5;7\}$."),
   C(r"Tập hợp $\{x\in\mathbb R\mid -3\lt x\le2\}$ bằng", "$(-3;2]$", "$[-3;2)$", "$(-3;2)$", "$[-3;2]$", "$-3$ không lấy, 2 lấy."),
   C("Kết quả $(1;5)\\cap[3;7]$ là", "$[3;5)$", "$(3;5)$", "$(1;7]$", "$[3;5]$", "Phần chung: $3\\le x\\lt5$."),
   C(r"Kết quả $(-\infty;2]\cup(0;4)$ là", r"$(-\infty;4)$", "$(0;2]$", r"$(-\infty;4]$", r"$(-\infty;0)$", "Lấy tất cả các số thuộc ít nhất một tập."),
   C(r"Kết quả $\mathbb R\setminus(3;+\infty)$ là", r"$(-\infty;3]$", r"$(-\infty;3)$", r"$[3;+\infty)$", r"$\{3\}$", "3 không thuộc $(3;+\\infty)$ nên 3 thuộc kết quả."),
   C("Số tập con của tập hợp $\\{a;b;c\\}$ là", "$8$", "$3$", "$6$", "$7$", "$\\varnothing$; 3 tập một phần tử; 3 tập hai phần tử; 1 tập ba phần tử. Tổng 8."),
   C("Khẳng định nào đúng?", r"$\mathbb Z\subset\mathbb Q$", r"$\mathbb Q\subset\mathbb Z$", r"$\mathbb R\subset\mathbb Q$", r"$\mathbb Z\subset\mathbb N$", r"$\mathbb N\subset\mathbb Z\subset\mathbb Q\subset\mathbb R$."),
   C("Tập hợp nào là tập rỗng?", r"$\{x\in\mathbb N\mid x+3=1\}$", r"$\{0\}$", r"$\{x\in\mathbb R\mid x^2=0\}$", r"$\{x\in\mathbb Z\mid |x|\lt1\}$", "$x=-2$ không là số tự nhiên. $\\{0\\}$ có một phần tử."),
   C("Phần tô màu trong biểu đồ Ven biểu diễn tập hợp nào?" + ven("", "", "", to="giao"), r"$A\cap B$", r"$A\cup B$", r"$A\setminus B$", r"$B\setminus A$", "Phần thuộc cả hai hình tròn."),
   C("Cho $n(A)=12$, $n(B)=9$, $n(A\\cap B)=4$. Số phần tử của $A\\cup B$ là", "$17$", "$21$", "$13$", "$25$", "$n(A\\cup B)=12+9-4=17$."),
  ], tf=[
   D("Cho $A=[-2;3)$, $B=(1;5]$.", ("$A\\cap B=(1;3)$.", True, "$1\\notin B$, $3\\notin A$."), ("$A\\cup B=[-2;5]$.", True, "Hai tập gối lên nhau."), ("$A\\setminus B=[-2;1)$.", False, "$1\\in A$ và $1\\notin B$ nên $A\\setminus B=[-2;1]$."), ("$B\\setminus A=[3;5]$.", True, "$3\\in B$, $3\\notin A$.")),
   D(r"Cho $A=\{x\in\mathbb Z\mid |x|\le2\}$, $B=\{x\in\mathbb R\mid x^2-3x+2=0\}$.", (r"$A=\{-2;-1;0;1;2\}$.", True, "Các số nguyên từ $-2$ đến 2."), (r"$B=\{1;2\}$.", True, "Nghiệm của phương trình."), (r"$B\subset A$.", True, "1 và 2 đều thuộc $A$."), (r"$A\setminus B$ có 2 phần tử.", False, r"$A\setminus B=\{-2;-1;0\}$.")),
  ], sa=[
   S(r"Tập hợp $\{x\in\mathbb Z\mid -4\lt x\le3\}$ có bao nhiêu phần tử?", 7, "$-3,-2,-1,0,1,2,3$."),
   S("Có bao nhiêu số nguyên thuộc $[-1;6)\\cap(2;9]$?", 3, "$(2;6)$ chứa 3, 4, 5."),
   S("Một nhóm có 20 bạn thích Toán, 15 bạn thích Văn, 8 bạn thích cả hai, ai cũng thích ít nhất một môn. Nhóm có bao nhiêu bạn?", 27, "$20+15-8=27$."),
  ]),
 bo("toan10-bai2-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C(r"Cho $A=(-\infty;-1]$, $B=(-3;+\infty)$. Tập hợp $A\cap B$ là", "$(-3;-1]$", "$[-3;-1]$", r"$\mathbb R$", "$(-3;-1)$", "$-3\\lt x\\le-1$."),
   C(r"Phần bù của $[-1;2)$ trong $\mathbb R$ là", r"$(-\infty;-1)\cup[2;+\infty)$", r"$(-\infty;-1]\cup(2;+\infty)$", r"$(-\infty;-1)\cup(2;+\infty)$", r"$[2;+\infty)$", "$-1$ thuộc tập đã cho nên không lấy, 2 không thuộc nên lấy."),
   C("Tìm $m$ để $(1;m]\\cap[5;9]=\\varnothing$ với $m\\gt1$.", "$1\\lt m\\lt5$", "$1\\lt m\\le5$", "$m\\ge5$", "$m\\gt9$", "Nếu $m=5$ thì 5 thuộc giao. Cần $m\\lt5$."),
   C("Cho $A=[m;m+2]$, $B=[0;5]$. Điều kiện để $A\\subset B$ là", "$0\\le m\\le3$", "$0\\lt m\\lt3$", "$m\\le3$", "$0\\le m\\le5$", "$m\\ge0$ và $m+2\\le5$."),
   C(r"Cho $A=\{x\in\mathbb N^*\mid x\lt20,\ x$ chia hết cho $3\}$, $B=\{x\in\mathbb N^*\mid x\lt20,\ x$ chia hết cho $2\}$. Tập hợp $A\cap B$ là", r"$\{6;12;18\}$", r"$\{6;12\}$", r"$\{3;6;9\}$", r"$\{0;6;12;18\}$", "Các số nguyên dương nhỏ hơn 20 chia hết cho 6."),
   C(r"Số tập hợp $X$ thỏa mãn $\{1;2\}\subset X\subset\{1;2;3;4\}$ là", "$4$", "$2$", "$8$", "$16$", r"$\{1;2\}$, $\{1;2;3\}$, $\{1;2;4\}$, $\{1;2;3;4\}$."),
   C("Cho $A\\subset B$. Khẳng định nào <b>sai</b>?", r"$A\cap B=B$", r"$A\cup B=B$", r"$A\setminus B=\varnothing$", r"$A\cap B=A$", r"$A\subset B$ thì $A\cap B=A$."),
   C(r"Kết quả $\big((-2;4)\cup(6;8]\big)\cap[3;7]$ là", r"$[3;4)\cup(6;7]$", "$[3;7]$", r"$(3;4)\cup(6;7)$", r"$[3;4]\cup[6;7]$", "Lấy giao từng phần với $[3;7]$."),
   C("Lớp có 36 học sinh: 20 bạn giỏi Toán, 16 bạn giỏi Lý, 7 bạn không giỏi môn nào trong hai môn. Số bạn giỏi cả hai môn là", "$7$", "$9$", "$5$", "$29$", "Giỏi ít nhất một môn: $36-7=29$. Giỏi cả hai: $20+16-29=7$."),
   C(r"Số phần tử của tập hợp $\{x\in\mathbb Q\mid (x^2-2)(2x-1)(x+3)=0\}$ là", "$2$", "$4$", "$3$", "$1$", r"Nghiệm hữu tỉ: $\dfrac12$ và $-3$; $\pm\sqrt2$ không hữu tỉ."),
  ], tf=[
   D("Trong 100 khách du lịch, 65 người biết tiếng Anh, 40 người biết tiếng Pháp, 20 người biết cả hai thứ tiếng.", ("Có 45 người chỉ biết tiếng Anh.", True, "$65-20=45$."), ("Có 85 người biết ít nhất một thứ tiếng.", True, "$65+40-20=85$."), ("Có 15 người không biết thứ tiếng nào trong hai thứ tiếng.", True, "$100-85=15$."), ("Có 60 người biết đúng một thứ tiếng.", False, "$45+20=65$.")),
   D(r"Cho $A=(-3;2m-1]$, $B=[1;+\infty)$ với $m\gt-1$.", ("Khi $m=2$, $A\\cap B=[1;3]$.", True, "$A=(-3;3]$."), ("Khi $m=0$, $A\\cap B=\\varnothing$.", True, "$A=(-3;-1]$."), (r"$A\cap B\ne\varnothing$ khi $m\ge1$.", True, "$2m-1\\ge1$."), (r"$A\cup B=(-3;+\infty)$ khi và chỉ khi $m=1$.", False, "Chỉ cần $2m-1\\ge1$, tức là $m\\ge1$.")),
  ], sa=[
   S("Tìm số nguyên $m$ lớn nhất để $[m;+\\infty)\\supset[4;7]$.", 4, "Cần $m\\le4$."),
   S("Tập hợp $A$ có 5 phần tử. Có bao nhiêu tập con của $A$ có ít nhất một phần tử?", 31, "$2^5-1=31$."),
   S(r"Cho $A=\{x\in\mathbb Z\mid x^2\lt20\}$. $A$ có bao nhiêu phần tử?", 9, "$-4\\le x\\le4$."),
   S("Có 50 học sinh thi vẽ hoặc hát (có thể cả hai). 32 bạn thi vẽ, 27 bạn thi hát. Có bao nhiêu bạn thi cả hai?", 9, "$32+27-50=9$."),
  ], es=[
   E(r"Cho $A=\{x\in\mathbb R\mid |x-1|\lt3\}$ và $B=\{x\in\mathbb R\mid x\ge0\}$. Viết $A$, $B$ dưới dạng khoảng, nửa khoảng rồi tìm $A\cap B$, $A\cup B$, $A\setminus B$, $C_{\mathbb R}A$.", r"$|x-1|\lt3\Leftrightarrow-2\lt x\lt4$: $A=(-2;4)$, $B=[0;+\infty)$.<br>$A\cap B=[0;4)$; $A\cup B=(-2;+\infty)$; $A\setminus B=(-2;0)$; $C_{\mathbb R}A=(-\infty;-2]\cup[4;+\infty)$."),
   E("Một lớp có 45 học sinh đăng kí ít nhất một trong hai môn bóng chuyền, cầu lông. Số bạn đăng kí bóng chuyền là 30, số bạn chỉ đăng kí cầu lông gấp rưỡi số bạn đăng kí cả hai môn. Tính số bạn đăng kí cả hai môn và số bạn đăng kí cầu lông.", "Số bạn chỉ đăng kí cầu lông: $45-30=15$. Số bạn đăng kí cả hai môn: $15:1{,}5=10$. Số bạn đăng kí cầu lông: $15+10=25$."),
  ]),
 bo("toan10-bai2-vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
   C("Cho $A=(m-1;5)$, $B=(3;+\\infty)$ với $m\\lt6$. Tìm $m$ để $A\\setminus B=\\varnothing$.", "$4\\le m\\lt6$", "$m=4$", "$m\\ge4$", "$4\\lt m\\lt6$", "$A\\setminus B=\\varnothing\\Leftrightarrow A\\subset B\\Leftrightarrow m-1\\ge3$."),
   C(r"Cho $A=(-\infty;m)$, $B=[3m-1;3m+3]$. Tìm $m$ để $B\subset C_{\mathbb R}A$.", r"$m\ge\dfrac12$", r"$m\gt\dfrac12$", r"$m\le\dfrac12$", r"$m\ge-\dfrac32$", r"$C_{\mathbb R}A=[m;+\infty)$. Cần $3m-1\ge m$."),
   C("Trong 120 học sinh có 70 bạn học Anh, 50 bạn học Pháp, 40 bạn học Nhật; 20 bạn học Anh và Pháp, 15 bạn học Anh và Nhật, 10 bạn học Pháp và Nhật, 5 bạn học cả ba. Số bạn không học ngôn ngữ nào là", "$0$", "$5$", "$10$", "$15$", "$70+50+40-20-15-10+5=120$."),
   C(r"Cho $A=\{x\in\mathbb R\mid x^2-4x+m=0\}$. Tìm $m$ để $A$ có đúng hai phần tử.", "$m\\lt4$", "$m\\gt4$", "$m=4$", "$m\\le4$", r"$\Delta'=4-m\gt0$."),
   C("Cho hai tập khác rỗng $A=[a;a+2]$, $B=[b;b+1]$. Điều kiện để $A\\cap B=\\varnothing$ là", "$b\\gt a+2$ hoặc $b\\lt a-1$", "$b\\gt a+2$", "$a-1\\le b\\le a+2$", "$b\\ge a+2$ hoặc $b\\le a-1$", "$B$ nằm hẳn bên phải ($b\\gt a+2$) hoặc hẳn bên trái ($b+1\\lt a$)."),
   C("Cho $A=[0;3]$, $B=(m;m+4)$. Tìm $m$ để $A\\cup B=B$.", "$-1\\lt m\\lt0$", "$-1\\le m\\le0$", "$m\\lt0$", "$m\\gt-1$", "$A\\subset B$: $m\\lt0$ và $m+4\\gt3$."),
  ], tf=[
   D("Một khảo sát 200 người xem phim: 110 người thích phim hành động, 90 người thích phim hài, $x$ người thích cả hai, 30 người không thích cả hai loại.", ("Số người thích ít nhất một loại là 170.", True, "$200-30$."), ("$x=30$.", True, "$110+90-170=30$."), ("Số người chỉ thích phim hài là 60.", True, "$90-30=60$."), ("Số người thích đúng một loại là 150.", False, "$80+60=140$.")),
  ], sa=[
   S("Cho $A=[-3;5]$, $B=(m;+\\infty)$. Có bao nhiêu số nguyên $m$ thuộc $[-10;10]$ để $A\\cap B\\ne\\varnothing$?", 15, "Cần $m\\lt5$: các số từ $-10$ đến 4: 15 số."),
   S("Trong đợt khảo sát 30 học sinh, mỗi bạn biết ít nhất một trong ba môn bơi, chạy, đá cầu. Có 18 bạn biết bơi, 16 bạn biết chạy, 14 bạn biết đá cầu, 5 bạn biết cả ba. Có bao nhiêu bạn biết đúng hai môn?", 8, "Gọi $x$, $y$ là số bạn biết đúng một, đúng hai môn: $x+y+5=30$, $x+2y+15=48$. Trừ được $y=8$."),
   S(r"Cho $A=\{x\in\mathbb Z\mid (x^2-9)(x^2-5x+4)=0\}$ và $B=\{x\in\mathbb N\mid x\lt4\}$. Tính số phần tử của $A\cup B$.", 6, r"$A=\{-3;1;3;4\}$, $B=\{0;1;2;3\}$; $A\cup B=\{-3;0;1;2;3;4\}$."),
   S("Nhiệt độ bảo quản thuốc X là từ 2°C đến 8°C, thuốc Y là từ 5°C đến 15°C. Khoảng nhiệt độ bảo quản được cả hai loại là $[a;b]$. Tính $a+b$.", 13, "$[2;8]\\cap[5;15]=[5;8]$."),
  ], es=[
   E(r"Cho hai tập hợp $A=(m-3;m+1)$ và $B=(-\infty;-1]\cup[2;+\infty)$. Tìm $m$ để:<br>a) $A\cap B=\varnothing$;<br>b) $A\cup B=\mathbb R$.", r"a) $A$ phải nằm trong $(-1;2)$: $m-3\ge-1$ và $m+1\le2$, tức là $m\ge2$ và $m\le1$: không có $m$ (vì $A$ dài 4, lớn hơn 3).<br>b) $A$ phải chứa $(-1;2)$: $m-3\le-1$ và $m+1\ge2$, tức là $1\le m\le2$."),
   E("Trong kì thi, 50 thí sinh làm hai bài Toán A và B. Số bạn làm được bài A là 35, làm được bài B là 28. Hỏi số bạn làm được cả hai bài nhiều nhất và ít nhất là bao nhiêu?", r"Gọi $x$ là số bạn làm được cả hai. Nhiều nhất khi tập bạn làm được B nằm trong tập bạn làm được A: $x\le28$.<br>Số bạn làm được ít nhất một bài $35+28-x\le50\Rightarrow x\ge13$. Vậy nhiều nhất 28, ít nhất 13."),
   E(r"Chứng minh $A\setminus(A\setminus B)=A\cap B$ với mọi tập hợp $A$, $B$.", r"$x\in A\setminus(A\setminus B)$ nghĩa là $x\in A$ và $x\notin A\setminus B$. Vì $x\in A$, điều kiện $x\notin A\setminus B$ tương đương $x\in B$. Vậy $x\in A\setminus(A\setminus B)\Leftrightarrow x\in A$ và $x\in B\Leftrightarrow x\in A\cap B$."),
  ]),
]
