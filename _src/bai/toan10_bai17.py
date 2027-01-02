# Toan 10 (KNTT, tap 2) - Bai 17. Dau cua tam thuc bac hai: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai17"
P1 = ve((-2, 5), (-2, 5), do=[(lambda x: x * x - 4 * x + 3, -.45, 4.45)])
P2 = ve((-3, 4), (-2, 5), do=[(lambda x: -x * x + 2 * x + 3, -1.4, 3.4)])
def xd(x1, x2, d, ten="f(x)"):  # bang xet dau 2 nghiem
    return bang(["$x$", r"$-\infty$", "", f"${x1}$", "", f"${x2}$", "", r"$+\infty$"], [f"${ten}$", "", d[0], "0", d[1], "0", d[0], ""])
PHIEU = [
 chon("kn", "Hoạt động 1. Tam thức bậc hai", "Tam thức bậc hai (đối với $x$) là biểu thức có dạng $ax^2+bx+c$, trong đó $a,b,c$ là các số thực cho trước, $a\\ne0$.",
      hang(("a) $f(x)=2x^2-3x+1$", "[[là tam thức bậc hai|không là tam thức bậc hai]]"), ("b) $f(x)=5x-7$", "[[không là tam thức bậc hai|là tam thức bậc hai]]"), ("c) $f(x)=-x^2+4$", "[[là tam thức bậc hai|không là tam thức bậc hai]]"), ("d) $f(x)=x^3-x^2$", "[[không là tam thức bậc hai|là tam thức bậc hai]]")) +
      r"<p>Với $f(x)=2x^2-3x+1$: $\Delta=b^2-4ac=$ [[1|17|−1]], hai nghiệm là [[1 và 1/2|−1 và −1/2|1 và 2]].</p>", phan="I. Hình thành kiến thức"),
 chon("qs", "Hoạt động 2. Quan sát dấu từ đồ thị", "Đồ thị hàm số $f(x)=x^2-4x+3$ ($a=1\\gt0$)." + P1,
      "<p>a) Đồ thị nằm phía trên trục hoành khi [[x < 1 hoặc x > 3|1 < x < 3|x > 3]]; khi đó $f(x)$ [[> 0|< 0]], [[cùng dấu|trái dấu]] với hệ số $a$.</p><p>b) Đồ thị nằm phía dưới trục hoành khi [[1 < x < 3|x < 1 hoặc x > 3|x < 1]]; khi đó $f(x)$ [[< 0|> 0]], [[trái dấu|cùng dấu]] với hệ số $a$.</p>",
      r"Định lí về dấu: cho $f(x)=ax^2+bx+c$ ($a\ne0$).<br>• $\Delta\lt0$: $f(x)$ cùng dấu với $a$ với mọi $x$.<br>• $\Delta=0$: $f(x)$ cùng dấu với $a$ với mọi $x\ne-\dfrac b{2a}$.<br>• $\Delta\gt0$: $f(x)$ cùng dấu với $a$ khi $x$ nằm ngoài khoảng hai nghiệm, trái dấu với $a$ khi $x$ nằm giữa hai nghiệm."),
 chon("xd", "Hoạt động 3. Lập bảng xét dấu", "Xét dấu tam thức $f(x)=-x^2+x+6$.",
      r"<p>a) $a=$ [[−1|1|6]] và $f(x)$ có hai nghiệm là [[−2 và 3|2 và −3|−6 và 1]].</p>" + bang(["$x$", r"$-\infty$", "", "$-2$", "", "$3$", "", r"$+\infty$"], ["$f(x)$", "", "[[−|+]]", "0", "[[+|−]]", "0", "[[−|+]]", ""]) +
      "<p>b) $f(x)\\gt0$ khi [[x ∈ (−2; 3)|x ∈ (−∞; −2) ∪ (3; +∞)|x ∈ [−2; 3]]].</p>", "Câu nhắc: “trong trái, ngoài cùng”: trong khoảng hai nghiệm thì trái dấu $a$, ngoài khoảng hai nghiệm thì cùng dấu $a$."),
 chon("bpt", "Hoạt động 4. Giải bất phương trình bậc hai", "Giải bất phương trình $x^2-5x+4\\le0$.",
      "<p>Bước 1. Tam thức $x^2-5x+4$ có $a=1\\gt0$ và hai nghiệm [[1 và 4|−1 và −4|2 và 3]].</p><p>Bước 2. Ta cần tam thức [[≤ 0|≥ 0]], tức là lấy phần [[trái dấu|cùng dấu]] với $a$ và cả hai nghiệm.</p><p>Bước 3. Tập nghiệm là [[[1; 4]|(1; 4)|(−∞; 1] ∪ [4; +∞)]].</p>",
      "Lưu ý: dấu $\\le$, $\\ge$ thì lấy cả nghiệm (ngoặc vuông); dấu $\\lt$, $\\gt$ thì không lấy nghiệm (ngoặc tròn)."),
 chon("l1", "Bài 1. Chọn tập nghiệm", "Làm ra nháp rồi chọn.", hang((r"a) $x^2-9\gt0$", "[[(−∞; −3) ∪ (3; +∞)|(−3; 3)|(3; +∞)]]"), (r"b) $x^2-4x+4\le0$", "[[{2}|ℝ|∅]]"), (r"c) $x^2+x+1\gt0$", "[[ℝ|∅|(−1; 1)]]"), (r"d) $-2x^2+6x\ge0$", "[[[0; 3]|(−∞; 0] ∪ [3; +∞)|(0; 3)]]")), phan="II. Luyện tập"),
 viet("l2", "Bài 2. Xét dấu tam thức", r"Xét dấu các tam thức:<br>a) $f(x)=3x^2-7x+2$;<br>b) $g(x)=-x^2+6x-9$.",
      r"a) $\Delta=49-24=25$, hai nghiệm $\dfrac13$ và $2$, $a=3\gt0$. $f(x)\gt0$ khi $x\lt\dfrac13$ hoặc $x\gt2$; $f(x)\lt0$ khi $\dfrac13\lt x\lt2$.<br>b) $\Delta'=9-9=0$, nghiệm kép $x=3$, $a=-1\lt0$ nên $g(x)\lt0$ với mọi $x\ne3$; $g(3)=0$."),
 viet("l3", "Bài 3. Tìm tham số", "Tìm $m$ để $x^2+2mx+m+6\\gt0$ với mọi $x\\in\\mathbb R$.", r"Vì $a=1\gt0$ nên điều kiện là $\Delta'=m^2-m-6\lt0$. Tam thức $m^2-m-6$ có hai nghiệm $-2$ và $3$, nên $-2\lt m\lt3$."),
 viet("vd", "Bài 4. Pháo hoa", "Một quả pháo hoa được bắn lên, độ cao sau $t$ giây là $h(t)=-5t^2+40t$ (mét). Trong khoảng thời gian nào quả pháo ở độ cao trên 60 m?", r"$-5t^2+40t\gt60\Leftrightarrow-5t^2+40t-60\gt0\Leftrightarrow t^2-8t+12\lt0\Leftrightarrow2\lt t\lt6$.<br>Quả pháo ở độ cao trên 60 m từ sau giây thứ 2 đến trước giây thứ 6.", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai17-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C("Biểu thức nào sau đây là tam thức bậc hai?", "$f(x)=4-x^2$", "$f(x)=4x-1$", "$f(x)=x^3+x^2$", r"$f(x)=\sqrt{x}+x^2$", "$4-x^2=-x^2+0x+4$ có dạng $ax^2+bx+c$ với $a=-1$."),
   C("Cho tam thức $f(x)=x^2-6x+5$. Khi $x\\in(1;5)$ thì", "$f(x)\\lt0$", "$f(x)\\gt0$", "$f(x)\\ge0$", "$f(x)=0$", "Hai nghiệm là 1 và 5, $a\\gt0$. Giữa hai nghiệm, $f(x)$ trái dấu với $a$."),
   C(r"Tam thức $f(x)=ax^2+bx+c$ luôn cùng dấu với $a$ với mọi $x\in\mathbb R$ khi", r"$\Delta\lt0$", r"$\Delta=0$", r"$\Delta\gt0$", r"$\Delta\ge0$", r"Theo định lí về dấu: $\Delta\lt0$ thì $f(x)$ cùng dấu với $a$ với mọi $x$."),
   C("Tập nghiệm của bất phương trình $x^2-x-6\\lt0$ là", "$(-2;3)$", "$(-3;2)$", r"$(-\infty;-2)\cup(3;+\infty)$", "$[-2;3]$", "Hai nghiệm $-2$ và $3$, $a\\gt0$, cần tam thức âm nên lấy khoảng giữa hai nghiệm."),
   C(r"Tập nghiệm của bất phương trình $x^2-2x-8\ge0$ là", r"$(-\infty;-2]\cup[4;+\infty)$", "$[-2;4]$", r"$(-\infty;-4]\cup[2;+\infty)$", r"$(-\infty;-2)\cup(4;+\infty)$", "Hai nghiệm $-2$ và $4$; lấy phần ngoài khoảng hai nghiệm và cả hai nghiệm."),
   C("Tam thức nào sau đây luôn dương với mọi $x$?", "$x^2-2x+3$", "$x^2-2x+1$", "$x^2-2x-3$", "$-x^2+2x-3$", r"$\Delta'=1-3=-2\lt0$, $a=1\gt0$. Tam thức $x^2-2x+1$ bằng 0 tại $x=1$ nên không thỏa mãn."),
   C("Dựa vào đồ thị hàm số $y=f(x)$, bất phương trình $f(x)\\lt0$ có tập nghiệm là" + P1, "$(1;3)$", r"$(-\infty;1)\cup(3;+\infty)$", "$[1;3]$", r"$(2;+\infty)$", "Phần đồ thị nằm dưới trục hoành ứng với $1\\lt x\\lt3$."),
   C("Dựa vào đồ thị hàm số $y=f(x)$, bất phương trình $f(x)\\ge0$ có tập nghiệm là" + P2, "$[-1;3]$", "$(-1;3)$", r"$(-\infty;-1]\cup[3;+\infty)$", r"$(-\infty;4]$", "Phần đồ thị nằm từ trục hoành trở lên ứng với $-1\\le x\\le3$."),
   C(r"Tập nghiệm của bất phương trình $x^2+4\lt0$ là", r"$\varnothing$", r"$\mathbb R$", "$(-2;2)$", r"$(-\infty;-2)\cup(2;+\infty)$", "$x^2+4\\ge4\\gt0$ với mọi $x$."),
   C(r"Tập nghiệm của bất phương trình $x^2-10x+25\gt0$ là", r"$\mathbb R\setminus\{5\}$", r"$\mathbb R$", r"$\varnothing$", r"$(5;+\infty)$", "$(x-5)^2\\gt0$ khi $x\\ne5$."),
   C("Tam thức $f(x)=-2x^2+5x-3$ nhận giá trị dương khi", r"$1\lt x\lt\dfrac32$", r"$x\lt1$ hoặc $x\gt\dfrac32$", r"$-\dfrac32\lt x\lt-1$", "với mọi $x$", r"Hai nghiệm là $1$ và $\dfrac32$, $a\lt0$ nên $f(x)\gt0$ giữa hai nghiệm."),
   C("Số nghiệm nguyên của bất phương trình $x^2-7x+6\\le0$ là", "$6$", "$5$", "$4$", "$7$", "$1\\le x\\le6$, có 6 số nguyên."),
   C("Giá trị nào là nghiệm của bất phương trình $2x^2-3x-5\\lt0$?", "$x=2$", "$x=3$", "$x=-1$", "$x=-2$", "Thay $x=2$: $8-6-5=-3\\lt0$ (đúng). $x=-1$ cho giá trị 0, không thỏa mãn."),
   C("Bảng xét dấu sau là của tam thức nào?" + xd("-1", "4", ["+", "−"]), "$f(x)=x^2-3x-4$", "$f(x)=-x^2+3x+4$", "$f(x)=x^2+3x-4$", "$f(x)=x^2-5x+4$", "Nghiệm $-1$ và $4$, ngoài khoảng hai nghiệm mang dấu + nên $a\\gt0$: $(x+1)(x-4)=x^2-3x-4$."),
  ], tf=[
   D("Cho tam thức $f(x)=x^2-3x-10$.", (r"$\Delta=49$.", True, "$9+40=49$."), ("Hai nghiệm của $f(x)$ là $2$ và $-5$.", False, "Hai nghiệm là $-2$ và $5$."), ("$f(x)\\lt0$ khi $x\\in(-2;5)$.", True, "Giữa hai nghiệm, $f(x)$ trái dấu với $a=1$."), ("$f(2026)\\lt0$.", False, "$2026\\gt5$ nằm ngoài khoảng hai nghiệm nên $f(2026)\\gt0$.")),
   D("Xét dấu các tam thức sau.", ("$-x^2+2x-5\\lt0$ với mọi $x$.", True, r"$\Delta'=1-5\lt0$, $a\lt0$."), ("$x^2+6x+9\\gt0$ với mọi $x$.", False, "Tại $x=-3$ tam thức bằng 0."), ("$4x^2-1\\gt0$ khi $x\\gt\\dfrac12$.", True, r"Hai nghiệm $\pm\dfrac12$; với $x\gt\dfrac12$ tam thức dương."), ("$x^2-x\\lt0$ khi $0\\lt x\\lt1$.", True, "Hai nghiệm 0 và 1, $a\\gt0$.")),
  ], sa=[
   S("Tìm số nguyên lớn nhất thỏa mãn $x^2-4x-12\\lt0$.", 5, "$-2\\lt x\\lt6$ nên số nguyên lớn nhất là 5."),
   S("Bất phương trình $x^2-5x\\le0$ có bao nhiêu nghiệm nguyên?", 6, "$0\\le x\\le5$: 6 số nguyên."),
   S("Tập nghiệm của bất phương trình $x^2+bx+c\\lt0$ là khoảng $(2;7)$. Tính $c$.", 14, "$2$ và $7$ là hai nghiệm: $x^2+bx+c=(x-2)(x-7)=x^2-9x+14$."),
  ]),
 bo("toan10-bai17-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C(r"Tập xác định của hàm số $y=\sqrt{x^2-5x+6}$ là", r"$(-\infty;2]\cup[3;+\infty)$", "$[2;3]$", r"$(-\infty;2)\cup(3;+\infty)$", r"$[3;+\infty)$", r"$x^2-5x+6\ge0\Leftrightarrow x\le2$ hoặc $x\ge3$."),
   C(r"Tập xác định của hàm số $y=\dfrac{1}{\sqrt{9-x^2}}$ là", "$(-3;3)$", "$[-3;3]$", r"$\mathbb R\setminus\{-3;3\}$", r"$(-\infty;-3)\cup(3;+\infty)$", "$9-x^2\\gt0\\Leftrightarrow-3\\lt x\\lt3$."),
   C("Tìm $m$ để phương trình $x^2-2mx+4=0$ có hai nghiệm phân biệt.", "$m\\lt-2$ hoặc $m\\gt2$", "$-2\\lt m\\lt2$", "$m\\gt2$", "$m\\le-2$ hoặc $m\\ge2$", r"$\Delta'=m^2-4\gt0$."),
   C("Tìm $m$ để phương trình $x^2+mx+9=0$ vô nghiệm.", "$-6\\lt m\\lt6$", "$m\\lt-6$ hoặc $m\\gt6$", "$-6\\le m\\le6$", "$m\\lt6$", r"$\Delta=m^2-36\lt0\Leftrightarrow-6\lt m\lt6$."),
   C("Tìm $m$ để $-x^2+4x+m\\lt0$ với mọi $x$.", "$m\\lt-4$", "$m\\gt-4$", "$m\\lt4$", "$m\\le-4$", r"$a=-1\lt0$ nên cần $\Delta'=4+m\lt0$."),
   C("Tập nghiệm của bất phương trình $x(x-3)\\gt4$ là", r"$(-\infty;-1)\cup(4;+\infty)$", "$(-1;4)$", r"$(4;+\infty)$", r"$(-\infty;-4)\cup(1;+\infty)$", "$x^2-3x-4\\gt0$, hai nghiệm $-1$ và $4$."),
   C("Tập nghiệm của bất phương trình $x^2\\le2x+15$ là", "$[-3;5]$", "$[-5;3]$", r"$(-\infty;-3]\cup[5;+\infty)$", "$(-3;5)$", "$x^2-2x-15\\le0$, hai nghiệm $-3$ và $5$."),
   C("Tổng các nghiệm nguyên của bất phương trình $2x^2-9x+4\\lt0$ là", "$6$", "$10$", "$3$", "$7$", r"$\dfrac12\lt x\lt4$: các số nguyên 1, 2, 3, tổng bằng 6."),
   C("Giá trị $x$ thỏa mãn đồng thời $x^2-4\\gt0$ và $x^2-6x+5\\lt0$ là", "$2\\lt x\\lt5$", "$1\\lt x\\lt5$", "$1\\lt x\\lt2$", "$x\\gt2$", "$x\\lt-2$ hoặc $x\\gt2$; $1\\lt x\\lt5$. Lấy phần chung: $2\\lt x\\lt5$."),
   C("Một vật ném lên có độ cao $h=-5t^2+20t+1$ (m). Khoảng thời gian vật ở độ cao trên 16 m là", "$1\\lt t\\lt3$", "$0\\lt t\\lt3$", "$1\\lt t\\lt4$", "$0\\lt t\\lt4$", "$-5t^2+20t-15\\gt0\\Leftrightarrow t^2-4t+3\\lt0\\Leftrightarrow1\\lt t\\lt3$."),
  ], tf=[
   D("Cho $f(x)=x^2-2(m-1)x+m+5$.", (r"$\Delta'=m^2-3m-4$.", True, "$(m-1)^2-(m+5)=m^2-3m-4$."), ("$f(x)\\gt0$ với mọi $x$ khi $-1\\lt m\\lt4$.", True, r"$\Delta'\lt0$ với hai nghiệm $-1$ và $4$."), ("Khi $m=4$, $f(x)$ có nghiệm kép $x=3$.", True, "$f(x)=x^2-6x+9=(x-3)^2$."), ("Khi $m=0$, phương trình $f(x)=0$ có hai nghiệm phân biệt.", False, r"$\Delta'=-4\lt0$ nên vô nghiệm.")),
   D("Lợi nhuận (triệu đồng) khi bán $x$ sản phẩm là $L(x)=-x^2+50x-400$ ($0\\le x\\le50$).", ("Bán 5 sản phẩm thì lỗ.", True, "$L(5)=-25+250-400=-175\\lt0$."), ("Cửa hàng có lãi khi $10\\lt x\\lt40$.", True, "Hai nghiệm là 10 và 40, $a\\lt0$."), ("Bán càng nhiều thì lãi càng nhiều.", False, "Lãi lớn nhất tại $x=25$, sau đó giảm."), ("Lãi lớn nhất là 225 triệu đồng.", True, "$L(25)=-625+1250-400=225$.")),
  ], sa=[
   S("Có bao nhiêu số nguyên $m$ để phương trình $x^2-mx+m+3=0$ vô nghiệm?", 7, r"$\Delta=m^2-4m-12\lt0\Leftrightarrow-2\lt m\lt6$: các số từ $-1$ đến $5$, có 7 số."),
   S("Tìm số nguyên dương nhỏ nhất $x$ thỏa mãn $x^2-9x-10\\gt0$.", 11, "$x\\lt-1$ hoặc $x\\gt10$. Số nguyên dương nhỏ nhất là 11."),
   S(r"Hàm số $y=\sqrt{-x^2+2x+24}$ có tập xác định là $[a;b]$. Tính $b-a$.", 10, "$-x^2+2x+24\\ge0\\Leftrightarrow-4\\le x\\le6$. $b-a=10$."),
   S("Một mảnh đất hình chữ nhật có chu vi 40 m. Để diện tích không nhỏ hơn 91 m² thì chiều dài tối đa là bao nhiêu mét?", 13, "Gọi một cạnh là $x$: $x(20-x)\\ge91\\Leftrightarrow x^2-20x+91\\le0\\Leftrightarrow7\\le x\\le13$.", "m"),
  ], es=[
   E(r"Giải các bất phương trình:<br>a) $2x^2-5x+2\lt0$;<br>b) $-x^2+8x-16\ge0$;<br>c) $3x^2+x+5\gt0$.", r"a) Hai nghiệm $\dfrac12$ và $2$, $a\gt0$. Tập nghiệm $\left(\dfrac12;2\right)$.<br>b) $-(x-4)^2\ge0\Leftrightarrow x=4$. Tập nghiệm $\{4\}$.<br>c) $\Delta=1-60\lt0$, $a\gt0$. Tập nghiệm $\mathbb R$."),
   E("Tìm $m$ để phương trình $x^2-2(m+1)x+4m+1=0$ có hai nghiệm phân biệt cùng dương.", r"$\Delta'=(m+1)^2-4m-1=m^2-2m\gt0\Leftrightarrow m\lt0$ hoặc $m\gt2$.<br>Tổng $2(m+1)\gt0\Leftrightarrow m\gt-1$; tích $4m+1\gt0\Leftrightarrow m\gt-\dfrac14$.<br>Kết hợp: $-\dfrac14\lt m\lt0$ hoặc $m\gt2$."),
  ]),
 bo("toan10-bai17-vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
   C("Tìm $m$ để $(m-1)x^2+2(m-1)x+3\\gt0$ với mọi $x$.", "$1\\le m\\lt4$", "$1\\lt m\\lt4$", "$m\\gt1$", "$m\\lt4$", r"$m=1$: $3\gt0$ đúng. $m\ne1$: cần $m\gt1$ và $\Delta'=(m-1)(m-4)\lt0$, tức là $1\lt m\lt4$. Gộp lại $1\le m\lt4$."),
   C("Parabol $y=x^2-4x+1$ nằm phía dưới đường thẳng $y=x-3$ khi", "$1\\lt x\\lt4$", "$x\\lt1$ hoặc $x\\gt4$", "$-4\\lt x\\lt-1$", "$x\\gt4$", r"$x^2-4x+1\lt x-3\Leftrightarrow x^2-5x+4\lt0\Leftrightarrow1\lt x\lt4$."),
   C("Nhiệt độ (°C) trong nhà kính sau $t$ giờ kể từ 6 giờ sáng là $T=-0{,}5t^2+6t+10$ ($0\\le t\\le12$). Nhiệt độ không thấp hơn 20 °C trong thời gian bao lâu?", "8 giờ", "10 giờ", "12 giờ", "6 giờ", r"$-0{,}5t^2+6t+10\ge20\Leftrightarrow t^2-12t+20\le0\Leftrightarrow2\le t\le10$, kéo dài 8 giờ."),
   C("Tìm $m$ để bất phương trình $x^2-4x+m\\le0$ có nghiệm.", "$m\\le4$", "$m\\lt4$", "$m\\ge4$", "$m\\gt4$", r"Bất phương trình vô nghiệm khi $x^2-4x+m\gt0$ với mọi $x$, tức là $\Delta'=4-m\lt0\Leftrightarrow m\gt4$. Vậy có nghiệm khi $m\le4$."),
   C("Tìm tất cả $m$ để $x^2-2x-m\\ge0$ với mọi $x\\ge2$.", "$m\\le0$", "$m\\le-1$", "$m\\ge0$", "$m\\lt-1$", "$m\\le x^2-2x$ với mọi $x\\ge2$. Hàm số $x^2-2x$ đồng biến trên $(1;+\\infty)$ nên nhỏ nhất trên $[2;+\\infty)$ bằng $0$."),
   C("Cho $f(x)=ax^2+bx+c$ có $a\\lt0$ và $f(3)\\gt0$. Khẳng định nào đúng?", "Phương trình $f(x)=0$ có hai nghiệm $x_1\\lt3\\lt x_2$", "Phương trình $f(x)=0$ vô nghiệm", "Phương trình $f(x)=0$ có nghiệm kép", "$f(x)\\gt0$ với mọi $x$", "$f(3)$ trái dấu với $a$ nên $f$ phải có hai nghiệm phân biệt và 3 nằm giữa hai nghiệm."),
  ], tf=[
   D("Cho bất phương trình $mx^2-4x+m\\gt0$ (1), $m$ là tham số.", ("Khi $m=0$, tập nghiệm của (1) là $(-\\infty;0)$.", True, "$-4x\\gt0\\Leftrightarrow x\\lt0$."), ("Khi $m=2$, (1) nghiệm đúng với mọi $x$.", False, "$2x^2-4x+2=2(x-1)^2$ bằng 0 tại $x=1$."), ("(1) nghiệm đúng với mọi $x$ khi và chỉ khi $m\\gt2$.", True, r"$m\gt0$ và $\Delta'=4-m^2\lt0$, suy ra $m\gt2$."), ("Khi $m=-3$, (1) có nghiệm.", False, r"$\Delta'=4-9\lt0$, $a\lt0$ nên vế trái luôn âm.")),
  ], sa=[
   S("Có bao nhiêu số nguyên $m$ để hàm số $y=\\sqrt{x^2-2mx+2m+3}$ xác định với mọi $x\\in\\mathbb R$?", 5, r"$\Delta'=m^2-2m-3\le0\Leftrightarrow-1\le m\le3$: 5 số nguyên."),
   S("Một quán bán trà sữa: giá 30 nghìn đồng/ly thì bán được 100 ly/ngày; cứ tăng 1 nghìn đồng thì bán ít đi 2 ly. Giá cao nhất (nghìn đồng) để doanh thu mỗi ngày không dưới 3 200 nghìn đồng là bao nhiêu?", 40, "Tăng $x$ nghìn: $(30+x)(100-2x)\\ge3200\\Leftrightarrow-2x^2+40x-200\\ge0\\Leftrightarrow(x-10)^2\\le0\\Leftrightarrow x=10$. Giá 40 nghìn đồng.", "nghìn đồng"),
   S("Tìm số nguyên $m$ lớn nhất để $x^2+(m-2)x+4\\gt0$ với mọi $x$.", 5, r"$\Delta=(m-2)^2-16\lt0\Leftrightarrow-2\lt m\lt6$. Số nguyên lớn nhất là 5."),
   S("Biết tập nghiệm của $ax^2+bx-12\\ge0$ là $[2;3]$. Tính $a+b$.", 8, r"$a(x-2)(x-3)=ax^2-5ax+6a$, $6a=-12\Leftrightarrow a=-2$, $b=10$. $a+b=8$ (và $a\lt0$ phù hợp)."),
  ], es=[
   E("Một bồn hoa hình chữ nhật kích thước 6 m × 4 m được bao quanh bởi lối đi rộng đều $x$ (m). Diện tích lối đi không vượt quá 24 m². Tìm chiều rộng lớn nhất của lối đi.", r"Diện tích lối đi: $(6+2x)(4+2x)-24=4x^2+20x$. Ta cần $4x^2+20x\le24\Leftrightarrow x^2+5x-6\le0\Leftrightarrow-6\le x\le1$. Vì $x\gt0$ nên $0\lt x\le1$. Lối đi rộng nhất 1 m."),
   E("Tìm $m$ để phương trình $x^2-2mx+m+2=0$ có hai nghiệm phân biệt $x_1,x_2$ thỏa mãn $x_1^2+x_2^2\\gt8$.", r"$\Delta'=m^2-m-2\gt0\Leftrightarrow m\lt-1$ hoặc $m\gt2$.<br>$x_1^2+x_2^2=4m^2-2(m+2)\gt8\Leftrightarrow4m^2-2m-12\gt0\Leftrightarrow2m^2-m-6\gt0\Leftrightarrow m\lt-\dfrac32$ hoặc $m\gt2$.<br>Kết hợp: $m\lt-\dfrac32$ hoặc $m\gt2$."),
   E("Chứng minh với mọi số thực $x,y$: $x^2+5y^2-4xy+2x-6y+3\\gt0$.", r"Xem vế trái là tam thức bậc hai ẩn $x$: $x^2-2(2y-1)x+5y^2-6y+3$, $a=1\gt0$.<br>$\Delta'=(2y-1)^2-(5y^2-6y+3)=-y^2+2y-2=-(y-1)^2-1\lt0$ với mọi $y$.<br>Vậy vế trái luôn dương."),
  ]),
]
