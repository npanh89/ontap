# Toan 10 (KNTT, tap 2) - Bai 18. Phuong trinh quy ve phuong trinh bac hai: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai18"
PHIEU = [
 chon("d1", "Hoạt động 1. Dạng √(ax² + bx + c) = √(dx² + ex + f)", r"Giải phương trình $\sqrt{x^2-3x+2}=\sqrt{-x^2-2x+2}$.",
      "<p>Bước 1. Bình phương hai vế: $x^2-3x+2=-x^2-2x+2$.</p><p>Bước 2. Thu gọn được [[2x² − x = 0|2x² − 5x = 0|x² − x = 0]], nên $x=0$ hoặc $x=$ [[1/2|2|5/2]].</p>"
      r"<p>Bước 3. Thử lại: với $x=0$ hai vế đều bằng $\sqrt2$: [[thỏa mãn|không thỏa mãn]]. Với $x=\dfrac12$, biểu thức dưới mỗi dấu căn bằng [[3/4|−3/4|1/4]]: [[thỏa mãn|không thỏa mãn]].</p><p>Kết luận: tập nghiệm là [[{0; 1/2}|{0}|{1/2}]].</p>",
      "Cách giải: bình phương hai vế, giải phương trình nhận được, rồi <b>thay từng giá trị vào phương trình ban đầu</b> để chọn nghiệm.", "I. Hình thành kiến thức"),
 chon("d2", "Hoạt động 2. Dạng √(ax² + bx + c) = dx + e", r"Giải phương trình $\sqrt{2x^2-5x-9}=x-1$.",
      "<p>Bước 1. Bình phương hai vế: $2x^2-5x-9=$ [[x² − 2x + 1|x² − 1|x² + 1]].</p><p>Bước 2. Thu gọn: $x^2-3x-10=0$, nên $x=$ [[−2|2|−5]] hoặc $x=$ [[5|−5|10]].</p>"
      "<p>Bước 3. Thử lại: $x=-2$ thì vế trái bằng 3, vế phải bằng [[−3|3|1]]: [[không thỏa mãn|thỏa mãn]]. $x=5$ thì vế trái bằng [[4|5|16]], vế phải bằng 4: [[thỏa mãn|không thỏa mãn]].</p><p>Kết luận: phương trình có nghiệm [[x = 5|x = −2|x = −2 và x = 5]].</p>",
      "Vì sao phải thử lại? Bình phương hai vế có thể làm xuất hiện nghiệm ngoại lai: $3\\ne-3$ nhưng $3^2=(-3)^2$."),
 chon("sai", "Hoạt động 3. Tìm chỗ sai", r"Bạn Khoa giải: $\sqrt{x+3}=x-3\Rightarrow x+3=x^2-6x+9\Rightarrow x^2-7x+6=0\Rightarrow x=1$ hoặc $x=6$. Khoa kết luận tập nghiệm là $\{1;6\}$.",
      "<p>a) Thử $x=1$: vế trái bằng [[2|−2|4]], vế phải bằng [[−2|2|4]], nên $x=1$ [[không là nghiệm|là nghiệm]].</p><p>b) Thử $x=6$: hai vế đều bằng [[3|9|6]], nên $x=6$ [[là nghiệm|không là nghiệm]].</p><p>c) Khoa đã quên bước [[thử lại|bình phương|thu gọn]].</p>"),
 chon("l1", "Bài 1. Chọn tập nghiệm", "Làm ra nháp rồi chọn.", hang((r"a) $\sqrt{x^2+x-1}=\sqrt{2x+1}$", "[[{2}|{−1; 2}|{−1}]]"), (r"b) $\sqrt{x^2+5}=x+1$", "[[{2}|{−2}|{3}]]"), (r"c) $\sqrt{2x+7}=x+2$", "[[{1}|{−3; 1}|{−3}]]"), (r"d) $\sqrt{x^2-2x+3}=-2$", "[[∅|{1}|{−1; 1}]]")), phan="II. Luyện tập"),
 viet("l2", "Bài 2. Giải phương trình", r"Giải các phương trình:<br>a) $\sqrt{2x^2-6x-8}=\sqrt{x^2-5x-2}$;<br>b) $\sqrt{3x^2-9x+1}=x-2$.",
      r"a) Bình phương: $2x^2-6x-8=x^2-5x-2\Leftrightarrow x^2-x-6=0\Leftrightarrow x=-2$ hoặc $x=3$. Thử lại: $x=-2$: cả hai căn bằng $\sqrt{12}$ (nhận); $x=3$: $18-18-8=-8\lt0$ (loại). Nghiệm $x=-2$.<br>b) Bình phương: $3x^2-9x+1=x^2-4x+4\Leftrightarrow2x^2-5x-3=0\Leftrightarrow x=3$ hoặc $x=-\dfrac12$. Thử lại: $x=3$: $\sqrt1=1$ (nhận); $x=-\dfrac12$: vế phải âm (loại). Nghiệm $x=3$."),
 viet("vd", "Bài 3. Trạm cứu hộ", "Trạm cứu hộ ở $A$ trên bờ biển thẳng, tàu gặp nạn ở $C$ cách bờ 4 km. Gọi $B$ là điểm trên bờ gần $C$ nhất, $AB=13$ km. Đội cứu hộ chạy xe dọc bờ từ $A$ đến $M$ với vận tốc 40 km/h, rồi đi ca nô thẳng từ $M$ đến $C$ với vận tốc 20 km/h. Biết thời gian đi xe bằng thời gian đi ca nô. Hỏi $M$ cách $B$ bao nhiêu kilômét?" + ve((-1, 14), (-1, 5), 24, truc=False, doan=[((0, 0), (13, 0)), ((10, 0), (13, 4))], dut=[((13, 0), (13, 4))], diem=[(0, 0, "A", "b"), (10, 0, "M", "b"), (13, 0, "B", "b"), (13, 4, "C", "t")]),
      r"Đặt $MB=x$ ($0\le x\le13$) thì $AM=13-x$, $MC=\sqrt{x^2+16}$.<br>$\dfrac{13-x}{40}=\dfrac{\sqrt{x^2+16}}{20}\Leftrightarrow2\sqrt{x^2+16}=13-x$.<br>Bình phương: $4x^2+64=169-26x+x^2\Leftrightarrow3x^2+26x-105=0\Leftrightarrow x=3$ hoặc $x=-\dfrac{35}3$ (loại).<br>Thử lại $x=3$: $2\cdot5=10=13-3$. Vậy $M$ cách $B$ 3 km.", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai18-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C(r"Bình phương hai vế của phương trình $\sqrt{x^2+2x}=x-1$, ta được", "$x^2+2x=x^2-2x+1$", "$x^2+2x=x^2-1$", "$x^2+2x=x-1$", "$x^2+2x=x^2+2x+1$", "$(x-1)^2=x^2-2x+1$."),
   C(r"Sau khi bình phương hai vế để giải phương trình chứa căn, bước nào <b>bắt buộc</b> phải làm?", "Thay các giá trị tìm được vào phương trình ban đầu để chọn nghiệm", "Lấy tất cả các giá trị tìm được làm nghiệm", "Chỉ lấy giá trị dương", "Bình phương thêm một lần nữa", "Bình phương hai vế có thể sinh nghiệm ngoại lai nên phải thử lại."),
   C(r"Nghiệm của phương trình $\sqrt{x+5}=3$ là", "$x=4$", "$x=-2$", "$x=14$", "$x=9$", "$x+5=9\\Leftrightarrow x=4$, thử lại đúng."),
   C(r"Số nghiệm của phương trình $\sqrt{x^2+1}=-3$ là", "$0$", "$1$", "$2$", "$3$", "Vế trái không âm, vế phải âm nên phương trình vô nghiệm."),
   C(r"Nghiệm của phương trình $\sqrt{x^2-5}=\sqrt{4x}$ là", "$x=5$", "$x=-1$", "$x=-1$ và $x=5$", "$x=1$", "$x^2-4x-5=0\\Leftrightarrow x=-1$ hoặc $x=5$. $x=-1$ làm $4x\\lt0$ nên loại."),
   C(r"Tập nghiệm của phương trình $\sqrt{2x^2-3}=\sqrt{x^2+1}$ là", "$\\{-2;2\\}$", "$\\{2\\}$", "$\\{-2\\}$", r"$\varnothing$", "$x^2=4\\Leftrightarrow x=\\pm2$. Cả hai đều cho hai vế bằng $\\sqrt5$."),
   C(r"Nghiệm của phương trình $\sqrt{x^2+3}=x+1$ là", "$x=1$", "$x=-1$", "$x=2$", "$x=3$", "$x^2+3=x^2+2x+1\\Leftrightarrow x=1$; thử lại $\\sqrt4=2$ đúng."),
   C(r"Giá trị nào là nghiệm của phương trình $\sqrt{3x+1}=x-1$?", "$x=5$", "$x=0$", "$x=1$", "$x=8$", "$3x+1=x^2-2x+1\\Leftrightarrow x^2-5x=0$: $x=0$ (loại vì vế phải bằng $-1$), $x=5$ (nhận, $4=4$)."),
   C(r"Tập nghiệm của phương trình $\sqrt{x^2-4x+4}=\sqrt{x}$ là", "$\\{1;4\\}$", "$\\{4\\}$", "$\\{1\\}$", "$\\{-1;-4\\}$", "$x^2-5x+4=0\\Leftrightarrow x=1$ hoặc $x=4$; cả hai đều thỏa mãn."),
   C(r"Phương trình $\sqrt{x^2+x+1}=x$ có bao nhiêu nghiệm?", "$0$", "$1$", "$2$", "Vô số", "$x^2+x+1=x^2\\Leftrightarrow x=-1$; thử lại: $1\\ne-1$ nên loại."),
   C(r"Nghiệm của phương trình $\sqrt{2x-3}=\sqrt{x+4}$ là", "$x=7$", "$x=1$", "$x=-7$", r"$x=\dfrac13$", "$2x-3=x+4\\Leftrightarrow x=7$; thử lại $\\sqrt{11}=\\sqrt{11}$."),
   C(r"Nếu $x=a$ thỏa mãn phương trình sau khi bình phương nhưng làm vế phải $dx+e$ của phương trình $\sqrt{ax^2+bx+c}=dx+e$ nhận giá trị âm thì", "$x=a$ không là nghiệm của phương trình ban đầu", "$x=a$ là nghiệm của phương trình ban đầu", "phương trình ban đầu vô nghiệm", "phương trình ban đầu có vô số nghiệm", "Căn bậc hai số học không âm nên không thể bằng một số âm. Phương trình ban đầu vẫn có thể có nghiệm khác."),
   C(r"Tổng các nghiệm của phương trình $\sqrt{x^2+3x}=\sqrt{10}$ là", "$-3$", "$3$", "$2$", "$7$", "$x^2+3x-10=0\\Leftrightarrow x=2$ hoặc $x=-5$; cả hai thỏa mãn. Tổng $-3$."),
   C(r"Nghiệm của phương trình $\sqrt{x^2-9}=4$ là", "$x=\\pm5$", "$x=5$", "$x=\\pm\\sqrt7$", "$x=25$", "$x^2=25\\Leftrightarrow x=\\pm5$; cả hai thỏa mãn."),
  ], tf=[
   D(r"Cho phương trình $\sqrt{2x^2-x-2}=x$.", ("Bình phương hai vế ta được $x^2-x-2=0$.", True, "$2x^2-x-2=x^2\\Leftrightarrow x^2-x-2=0$."), ("Phương trình sau khi bình phương có hai nghiệm $-1$ và $2$.", True, "$(x+1)(x-2)=0$."), ("$x=-1$ là nghiệm của phương trình ban đầu.", False, "Vế trái bằng 1, vế phải bằng $-1$."), ("Phương trình ban đầu có đúng một nghiệm.", True, "Chỉ $x=2$: $\\sqrt{8-2-2}=2$.")),
   D(r"Cho phương trình $\sqrt{x^2-2x-3}=\sqrt{2x-6}$.", ("Bình phương hai vế ta được $x^2-4x+3=0$.", True, "$x^2-2x-3=2x-6\\Leftrightarrow x^2-4x+3=0$."), ("$x=1$ là nghiệm của phương trình ban đầu.", False, "Tại $x=1$: $2x-6=-4\\lt0$, căn không xác định."), ("$x=3$ là nghiệm của phương trình ban đầu.", True, "Hai vế đều bằng 0."), ("Phương trình ban đầu có hai nghiệm.", False, "Chỉ có nghiệm $x=3$.")),
  ], sa=[
   S(r"Tìm nghiệm của phương trình $\sqrt{x^2+7}=x+1$.", 3, "$x^2+7=x^2+2x+1\\Leftrightarrow x=3$; thử lại $4=4$."),
   S(r"Tìm nghiệm của phương trình $\sqrt{x+6}=x$.", 3, "$x^2-x-6=0\\Leftrightarrow x=3$ hoặc $x=-2$ (loại vì vế phải âm)."),
   S(r"Phương trình $\sqrt{x^2-6x+10}=\sqrt{x}$ có tổng các nghiệm bằng bao nhiêu?", 7, "$x^2-7x+10=0\\Leftrightarrow x=2$ hoặc $x=5$, đều thỏa mãn. Tổng bằng 7."),
  ]),
 bo("toan10-bai18-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C(r"Tập nghiệm của phương trình $\sqrt{2x^2+3x-5}=x+1$ là", "$\\{2\\}$", "$\\{-3;2\\}$", "$\\{-3\\}$", "$\\{3\\}$", "$2x^2+3x-5=x^2+2x+1\\Leftrightarrow x^2+x-6=0\\Leftrightarrow x=2$ hoặc $x=-3$. $x=-3$ làm vế phải âm nên loại."),
   C(r"Số nghiệm của phương trình $\sqrt{x^2-3x}=\sqrt{3x-5}$ là", "$1$", "$2$", "$0$", "$3$", "$x^2-6x+5=0\\Leftrightarrow x=1$ hoặc $x=5$. $x=1$: $3-5\\lt0$ (loại). $x=5$: $\\sqrt{10}=\\sqrt{10}$ (nhận)."),
   C(r"Tích các nghiệm của phương trình $\sqrt{2x^2-7x+6}=\sqrt{x^2-2x}$ là", "$6$", "$5$", "$-6$", "$3$", "$x^2-5x+6=0\\Leftrightarrow x=2$ hoặc $x=3$. $x=2$: $0=0$; $x=3$: $\\sqrt3=\\sqrt3$. Tích bằng 6."),
   C(r"Tổng các nghiệm của phương trình $\sqrt{2x^2-4x+9}=x+1$ là", "$6$", "$4$", "$2$", "$-6$", "$2x^2-4x+9=x^2+2x+1\\Leftrightarrow x^2-6x+8=0\\Leftrightarrow x=2$ hoặc $x=4$. Thử lại: $3=3$ và $5=5$. Tổng bằng 6."),
   C(r"Tìm $m$ để $x=2$ là nghiệm của phương trình $\sqrt{x^2+mx+1}=x+1$.", "$m=2$", "$m=-2$", "$m=4$", "$m=1$", "$5+2m=9\\Leftrightarrow m=2$."),
   C(r"Phương trình $\sqrt{x^2+2x+m}=x+1$ vô nghiệm khi", "$m\\ne1$", "$m=1$", "$m\\gt1$", "$m\\lt0$", "Bình phương: $m=1$. Nếu $m\\ne1$ thì không có $x$ nào thỏa mãn."),
   C(r"Tổng bình phương các nghiệm của phương trình $\sqrt{3x^2-2x-4}=\sqrt{x^2+2x+2}$ là", "$10$", "$4$", "$8$", "$9$", r"$2x^2-4x-6=0\Leftrightarrow x=-1$ hoặc $x=3$. $x=-1$: $\sqrt1=\sqrt1$; $x=3$: $\sqrt{17}=\sqrt{17}$. Tổng bình phương $1+9=10$."),
   C("Tam giác vuông có cạnh huyền 13 cm, hai cạnh góc vuông hơn kém nhau 7 cm. Cạnh góc vuông nhỏ là nghiệm của phương trình nào?", r"$\sqrt{x^2+(x+7)^2}=13$", r"$\sqrt{x^2+7x}=13$", r"$\sqrt{2x^2+49}=13$", "$x+(x+7)=13$", "Theo định lí Pythagore: $x^2+(x+7)^2=13^2$. Nghiệm $x=5$."),
   C(r"Điểm $M(x;0)$ cách điểm $A(1;4)$ một khoảng bằng 5. Các giá trị của $x$ là", "$4$ và $-2$", "$4$ và $2$", "$-4$ và $2$", "$6$ và $-4$", r"$\sqrt{(x-1)^2+16}=5\Leftrightarrow(x-1)^2=9\Leftrightarrow x=4$ hoặc $x=-2$."),
   C(r"Tập nghiệm của phương trình $\sqrt{2x^2+x-6}=x+2$ là", "$\\{-2;5\\}$", "$\\{5\\}$", "$\\{-2\\}$", "$\\{-5;2\\}$", r"$2x^2+x-6=x^2+4x+4\Leftrightarrow x^2-3x-10=0\Leftrightarrow x=-2$ hoặc $x=5$. Thử lại: $0=0$ và $7=7$ đều đúng."),
  ], tf=[
   D(r"Cho phương trình $\sqrt{x^2-4x+m}=x-3$ (1).", ("Khi $m=5$, (1) có nghiệm $x=2$.", False, "$x^2-4x+5=x^2-6x+9\\Rightarrow x=2$, khi đó vế phải $=-1\\lt0$ nên loại."), ("Khi $m=1$, (1) có nghiệm $x=4$.", True, "$2x=8\\Rightarrow x=4$; $\\sqrt1=1$."), ("Bình phương hai vế của (1) được $2x=9-m$.", True, "$-4x+m=-6x+9$."), ("(1) có nghiệm khi và chỉ khi $m\\le3$.", True, r"$x=\dfrac{9-m}2\ge3\Leftrightarrow m\le3$.")),
   D("Hai bạn An và Bình cùng rời một ngã tư, An đi về hướng bắc 12 km/h, Bình đi về hướng đông 16 km/h. Gọi $t$ (giờ) là thời gian đi.", ("Sau $t$ giờ, An cách ngã tư $12t$ km.", True, "Quãng đường bằng vận tốc nhân thời gian."), (r"Khoảng cách hai bạn sau $t$ giờ là $\sqrt{(12t)^2+(16t)^2}$ km.", True, "Hai hướng vuông góc nên dùng định lí Pythagore."), ("Khoảng cách hai bạn sau $t$ giờ là $28t$ km.", False, r"$\sqrt{400t^2}=20t$ (km)."), ("Hai bạn cách nhau 30 km sau 1 giờ 30 phút.", True, "$20t=30\\Leftrightarrow t=1{,}5$.")),
  ], sa=[
   S(r"Tìm nghiệm của phương trình $\sqrt{x^2-3x+6}=x-1$.", 5, "$x^2-3x+6=x^2-2x+1\\Leftrightarrow x=5$; $\\sqrt{16}=4$ đúng."),
   S(r"Tính tổng các nghiệm của phương trình $\sqrt{-x^2+4x+5}=\sqrt{x^2-2x-3}$.", 3, "$2x^2-6x-8=0\\Leftrightarrow x=-1$ hoặc $x=4$. $x=-1$: $0=0$; $x=4$: $\\sqrt5=\\sqrt5$. Tổng bằng 3."),
   S(r"Tìm số nguyên $m$ nhỏ nhất để phương trình $\sqrt{x^2+m}=x+2$ có nghiệm.", -4, r"Bình phương: $m=4x+4\Leftrightarrow x=\dfrac{m-4}4$. Cần $x+2\ge0\Leftrightarrow\dfrac{m+4}4\ge0\Leftrightarrow m\ge-4$."),
   S("Một hình chữ nhật có chiều dài hơn chiều rộng 14 cm và đường chéo dài 26 cm. Tính diện tích hình chữ nhật (cm²).", 240, r"$\sqrt{x^2+(x+14)^2}=26\Leftrightarrow2x^2+28x-480=0\Leftrightarrow x=10$ (loại $-24$). Diện tích $10\cdot24=240$.", "cm²"),
  ], es=[
   E(r"Giải các phương trình:<br>a) $\sqrt{3x^2-4x-1}=\sqrt{2x^2-4x+3}$;<br>b) $\sqrt{2x^2+5x+3}=-3-x$.", r"a) $x^2=4\Leftrightarrow x=\pm2$. $x=2$: $\sqrt3=\sqrt3$; $x=-2$: $\sqrt{19}=\sqrt{19}$. Tập nghiệm $\{-2;2\}$.<br>b) $2x^2+5x+3=x^2+6x+9\Leftrightarrow x^2-x-6=0\Leftrightarrow x=3$ hoặc $x=-2$. $x=3$: vế phải $-6\lt0$; $x=-2$: vế phải $-1\lt0$. Phương trình vô nghiệm."),
   E("Cho tam giác $ABC$ vuông tại $A$ có $AB=x$ (cm), $BC=x+2$ (cm) và $AC=8$ cm. Tìm $x$ và tính chu vi tam giác.", r"$\sqrt{x^2+64}=x+2\Leftrightarrow x^2+64=x^2+4x+4\Leftrightarrow x=15$ (thử lại: $17=17$). Chu vi $15+17+8=40$ (cm)."),
  ]),
 bo("toan10-bai18-vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
   C(r"Tìm $m$ để phương trình $\sqrt{2x^2-2x+m}=x-1$ có nghiệm.", "$m\\le0$", "$m\\ge0$", "$m\\lt1$", "$m\\le1$", r"Với $x\ge1$: $2x^2-2x+m=x^2-2x+1\Leftrightarrow x^2=1-m$. Cần $x=\sqrt{1-m}\ge1\Leftrightarrow m\le0$."),
   C(r"Tổng các nghiệm của phương trình $\sqrt{3x^2-4x-1}=\sqrt{x^2+2x+7}$ là", "$3$", "$4$", "$-3$", "$5$", r"$2x^2-6x-8=0\Leftrightarrow x=-1$ hoặc $x=4$. Thử lại: $\sqrt6=\sqrt6$; $\sqrt{31}=\sqrt{31}$. Tổng bằng 3."),
   C("Một sợi dây căng từ đỉnh cột cờ cao 9 m xuống một điểm trên mặt đất. Dây dài hơn khoảng cách từ điểm đó đến chân cột 3 m. Chiều dài của dây là", "15 m", "12 m", "18 m", "13,5 m", r"Gọi khoảng cách đến chân cột là $x$ (m): $\sqrt{x^2+81}=x+3\Leftrightarrow x^2+81=x^2+6x+9\Leftrightarrow x=12$ (thỏa mãn). Dây dài 15 m."),
   C("Phương trình nào nhận $x=-1$ làm nghiệm?", r"$\sqrt{x^2+3}=\sqrt{1-3x}$", r"$\sqrt{x^2+3}=x-1$", r"$\sqrt{x+5}=2x$", r"$\sqrt{x^2-2}=\sqrt x$", r"$x=-1$: $\sqrt4=\sqrt4$ đúng. Phương trình thứ hai và thứ ba có vế phải bằng $-2\lt0$; phương trình $\sqrt{x^2-2}=\sqrt x$ không xác định khi $x=-1$."),
   C(r"Tìm $m$ để phương trình $\sqrt{x^2-2x+m}=\sqrt{x+2}$ có hai nghiệm phân biệt, trong đó có nghiệm $x=0$.", "$m=2$", "$m=-2$", "$m=0$", "$m=4$", "$x=0$: $m=2$. Khi đó $x^2-3x=0\\Leftrightarrow x=0$ hoặc $x=3$, cả hai thỏa mãn."),
   C("Điểm $M$ trên trục hoành cách đều hai điểm $A(1;3)$ và $B(5;1)$. Hoành độ của $M$ là", "$2$", "$3$", "$4$", "$1$", r"$\sqrt{(x-1)^2+9}=\sqrt{(x-5)^2+1}\Leftrightarrow-2x+10=-10x+26\Leftrightarrow x=2$."),
  ], tf=[
   D("Một sợi dây cáp nối từ đỉnh cột điện $A$ cao 8 m xuống điểm $M$ trên mặt đất, rồi nối tiếp lên đỉnh cột $B$ cao 3 m. Hai chân cột $C$, $D$ cách nhau 10 m, $M$ nằm giữa $C$ và $D$, $CM=x$ (m).", (r"$AM=\sqrt{x^2+64}$.", True, "Tam giác $ACM$ vuông tại $C$."), (r"$BM=\sqrt{x^2+9}$.", False, r"$DM=10-x$ nên $BM=\sqrt{(10-x)^2+9}$."), ("Khi $x=6$ thì $AM+BM=15$ m.", True, r"$AM=\sqrt{36+64}=10$, $BM=\sqrt{16+9}=5$."), ("$AM=2BM$ khi $x=6$.", True, "$10=2\\cdot5$.")),
  ], sa=[
   S(r"Tìm nghiệm của phương trình $\sqrt{x^2+7x+3}=2x-3$.", 6, r"$x^2+7x+3=4x^2-12x+9\Leftrightarrow3x^2-19x+6=0\Leftrightarrow x=6$ hoặc $x=\dfrac13$. $x=\dfrac13$ làm vế phải âm nên loại; $x=6$: $9=9$."),
   S("Một người đứng ở $A$ cách đường thẳng $d$ 300 m, muốn đến $B$ trên $d$. Người đó đi thẳng qua bãi cỏ từ $A$ đến $M$ trên $d$, rồi đi dọc $d$ đến $B$. Hình chiếu của $A$ lên $d$ là $H$, $HB=800$ m, $M$ nằm giữa $H$ và $B$. Biết $AM=MB$ thì $HM$ dài bao nhiêu mét? (Làm tròn đến hàng đơn vị.)", 344, r"$\sqrt{x^2+300^2}=800-x\Leftrightarrow90000=640000-1600x\Leftrightarrow x=343{,}75\approx344$.", "m"),
   S(r"Có bao nhiêu số nguyên $m$ thuộc $[-10;10]$ để phương trình $\sqrt{x^2-x+m}=x+1$ có nghiệm?", 13, r"$-x+m=2x+1\Leftrightarrow x=\dfrac{m-1}3\ge-1\Leftrightarrow m\ge-2$. Các số từ $-2$ đến $10$: 13 số."),
   S("Cho điểm $A(1;4)$. Điểm $M$ nằm trên tia $Ox$ sao cho $MA$ dài hơn $MO$ 1 đơn vị. Tìm hoành độ của $M$.", 4, r"$M(x;0)$, $x\ge0$: $\sqrt{(x-1)^2+16}=x+1\Leftrightarrow x^2-2x+17=x^2+2x+1\Leftrightarrow x=4$; thử lại $5=5$."),
  ], es=[
   E(r"Giải các phương trình:<br>a) $\sqrt{4x^2-7x-3}=\sqrt{3x^2-4x+7}$;<br>b) $\sqrt{2x^2-13x+19}=3-x$.", r"a) $x^2-3x-10=0\Leftrightarrow x=-2$ hoặc $x=5$. Thử lại: $\sqrt{27}=\sqrt{27}$; $\sqrt{62}=\sqrt{62}$. Tập nghiệm $\{-2;5\}$.<br>b) $2x^2-13x+19=x^2-6x+9\Leftrightarrow x^2-7x+10=0\Leftrightarrow x=2$ hoặc $x=5$. $x=2$: $1=1$ (nhận); $x=5$: vế phải bằng $-2\lt0$ (loại). Tập nghiệm $\{2\}$."),
   E("Nhà máy ở $C$ trên đảo cách bờ biển thẳng 3 km. Gọi $B$ là điểm trên bờ gần $C$ nhất, trạm điện ở $A$ trên bờ, $AB=10$ km. Dây điện được kéo trên bờ từ $A$ đến $M$ (giá 3 tỉ đồng/km), rồi kéo ngầm dưới biển từ $M$ thẳng đến $C$ (giá 5 tỉ đồng/km). Tổng chi phí là 43 tỉ đồng và $M$ cách $B$ hơn 1 km. Tính $MB$.", r"Đặt $MB=x$ ($0\le x\le10$): $3(10-x)+5\sqrt{x^2+9}=43\Leftrightarrow5\sqrt{x^2+9}=3x+13$.<br>Bình phương: $25x^2+225=9x^2+78x+169\Leftrightarrow8x^2-39x+28=0\Leftrightarrow x=4$ hoặc $x=\dfrac78$.<br>Thử lại: $x=4$: $25=25$ (đúng). Vì $MB\gt1$ nên $MB=4$ km."),
   E(r"Cho phương trình $\sqrt{2x^2-4x+m}=x-1$ ($m$ là tham số).<br>a) Giải phương trình khi $m=1$.<br>b) Tìm $m$ để phương trình có nghiệm $x=3$. Khi đó phương trình còn nghiệm nào khác không?", r"a) $2x^2-4x+1=x^2-2x+1\Leftrightarrow x^2-2x=0\Leftrightarrow x=0$ hoặc $x=2$. $x=0$: vế phải bằng $-1$ (loại); $x=2$: $1=1$ (nhận). Phương trình có nghiệm $x=2$.<br>b) Thay $x=3$: $\sqrt{6+m}=2\Leftrightarrow m=-2$. Với $m=-2$: $2x^2-4x-2=x^2-2x+1\Leftrightarrow x^2-2x-3=0\Leftrightarrow x=3$ hoặc $x=-1$. $x=-1$ làm vế phải âm nên loại. Phương trình không còn nghiệm nào khác."),
  ]),
]
