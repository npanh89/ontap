# Toan 11 (KNTT, tap 1) - Bai 6. Cap so cong: phieu hoc tap + bai tap
from t11 import *
KEY = "toan11-bai6"
PHIEU = [
 chon("dn", "Hoạt động 1. Cấp số cộng là gì?", r"Cấp số cộng là dãy số trong đó, kể từ số hạng thứ hai, mỗi số hạng bằng số hạng đứng ngay trước nó cộng với một số không đổi $d$: $u_n=u_{n-1}+d$.", r"""
  a) Số $d$ gọi là [[công sai|công bội|số hạng đầu]] của cấp số cộng.
  b) Dãy $3;7;11;15;\ldots$ là cấp số cộng với $u_1=$ [[3|4|7]] và $d=$ [[4|3|−4]].
  $10;7;4;1;\ldots$ => [[là cấp số cộng, d = −3|là cấp số cộng, d = 3|không là cấp số cộng]]
  $1;2;4;8;\ldots$ => [[không là cấp số cộng|là cấp số cộng, d = 1|là cấp số cộng, d = 2]]
  $5;5;5;5;\ldots$ => [[là cấp số cộng, d = 0|không là cấp số cộng|là cấp số cộng, d = 5]]""", phan=I),
 chon("tq", "Hoạt động 2. Số hạng tổng quát", r"Cho cấp số cộng có số hạng đầu $u_1$ và công sai $d$.", r"""
  a) $u_2=u_1+d$; $u_3=u_1+$ [[2d|3d|d]]; $u_4=u_1+$ [[3d|4d|2d]].
  b) Tổng quát: $u_n=$ [[u₁ + (n − 1)d|u₁ + nd|u₁ + (n + 1)d]].
  c) Với $u_1=2$, $d=5$: $u_{10}=$ [[47|52|45]]."""),
 chon("tong", "Hoạt động 3. Tổng n số hạng đầu", r"Viết $S_n=u_1+u_2+\ldots+u_n$ rồi viết ngược lại và cộng theo từng cặp. Ví dụ với $1+2+\ldots+100$.", r"""
  a) Mỗi cặp $1+100$, $2+99$, $3+98$… đều có tổng bằng [[101|100|50]].
  b) Có tất cả [[50|100|51]] cặp nên tổng bằng [[5050|10100|5000]].
  c) Tổng quát: $S_n=\dfrac{n(u_1+u_n)}2=$ [[n/2 · [2u₁ + (n − 1)d]|n/2 · [u₁ + (n − 1)d]|n · [2u₁ + (n − 1)d]]]."""),
 viet("b1", "Bài 1. Chứng minh dãy số là cấp số cộng", r"Cho dãy số $(u_n)$ với $u_n=4n-3$. Chứng minh $(u_n)$ là cấp số cộng. Tìm $u_1$, $d$ và $S_{20}$.",
      r"$u_n-u_{n-1}=(4n-3)-[4(n-1)-3]=4$ không đổi nên $(u_n)$ là cấp số cộng với $u_1=1$, $d=4$.<br>$S_{20}=\dfrac{20}2(2\cdot1+19\cdot4)=780$.", phan=II),
 viet("b2", "Bài 2. Tìm số hạng đầu và công sai", r"Cho cấp số cộng có $u_5=18$ và $S_5=50$.<br>a) Tìm $u_1$ và $d$.<br>b) Số 78 là số hạng thứ mấy?",
      r"a) $S_5=\dfrac{5(u_1+18)}2=50\iff u_1=2$. $u_5=2+4d=18\iff d=4$.<br>b) $2+4(n-1)=78\iff n=20$: số hạng thứ 20."),
 viet("vd", "Bài 3. Chọn phương án lương", r"Một công ty trả lương tháng đầu 9 triệu đồng, mỗi tháng sau tăng thêm 0,2 triệu đồng.<br>a) Lương tháng thứ 12 là bao nhiêu?<br>b) Tổng lương nhận được sau 2 năm là bao nhiêu?",
      r"Lương các tháng lập thành cấp số cộng $u_1=9$, $d=0,2$.<br>a) $u_{12}=9+11\cdot0,2=11,2$ (triệu đồng).<br>b) $S_{24}=\dfrac{24}2(18+23\cdot0,2)=271,2$ (triệu đồng).", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Dãy số nào là cấp số cộng?", "$2;5;8;11$", ["$1;2;4;8$", "$1;4;9;16$", "$1;-1;1;-1$"], r"Mỗi số hạng hơn số hạng trước 3."),
  C(r"Cấp số cộng $8;5;2;-1;\ldots$ có công sai là", "$-3$", ["$3$", "$5$", "$8$"], r"$5-8$."),
  C(r"Cấp số cộng có $u_1=3$, $d=2$. Số hạng $u_6$ bằng", "$13$", ["$15$", "$11$", "$12$"], r"$3+5\cdot2$."),
  C(r"Số hạng tổng quát của cấp số cộng có $u_1=5$, $d=-2$ là", "$u_n=7-2n$", ["$u_n=5-2n$", "$u_n=3-2n$", "$u_n=-2n+9$"], r"$5-2(n-1)$."),
  C(r"Cấp số cộng có $u_1=1$, $u_2=4$. Số hạng $u_{10}$ bằng", "$28$", ["$31$", "$30$", "$27$"], r"$1+9\cdot3$."),
  C(r"Tổng 10 số hạng đầu của cấp số cộng có $u_1=2$, $d=3$ là", "$155$", ["$310$", "$170$", "$145$"], r"$5(4+27)$."),
  C(r"Cho cấp số cộng có $u_1=4$, $u_{15}=46$. Tổng $S_{15}$ bằng", "$375$", ["$750$", "$350$", "$690$"], r"$\dfrac{15\cdot50}2$."),
  C(r"Ba số $x$; 7; 11 theo thứ tự lập thành cấp số cộng. Giá trị của $x$ là", "$3$", ["$4$", "$9$", "$-3$"], r"$x+11=14$."),
  C(r"Dãy số $u_n=3n+2$ là cấp số cộng có", "$u_1=5$, $d=3$", ["$u_1=2$, $d=3$", "$u_1=3$, $d=2$", "$u_1=5$, $d=2$"], r"$u_1=5$, hệ số của $n$ là 3."),
  C(r"Cấp số cộng có $u_3=7$, $u_7=19$. Công sai bằng", "$3$", ["$4$", "$12$", "$2$"], r"$4d=12$."),
  C(r"Cấp số cộng $2;6;10;\ldots$ Số 102 là số hạng thứ mấy?", "$26$", ["$25$", "$27$", "$51$"], r"$2+4(n-1)=102$."),
  C(r"Cấp số cộng là dãy số tăng khi", "$d>0$", ["$d<0$", "$u_1>0$", "$d=0$"], r"$u_{n+1}-u_n=d$."),
 ], tf=[
  F(r"Cho cấp số cộng $(u_n)$ có $u_1=-5$, $d=3$.", (r"$u_4=4$.", 1, r"$-5+9$."), (r"$u_n=3n-5$.", 0, r"$u_n=3n-8$."), (r"Số 100 là số hạng thứ 36.", 1, r"$3n-8=100\iff n=36$."), (r"$S_{10}=85$.", 1, r"$5(-10+27)=85$.")),
  F(r"Xét các dãy số sau.", (r"$u_n=7-4n$ là cấp số cộng có công sai $-4$.", 1, r"$u_{n+1}-u_n=-4$."), (r"$u_n=n^2$ là cấp số cộng.", 0, r"Hiệu $2n+1$ thay đổi."), (r"Dãy số $u_1=2$, $u_{n+1}=u_n-1$ là cấp số cộng.", 1, r"$d=-1$."), (r"$u_n=2^n$ là cấp số cộng.", 0, r"$2;4;8$: hiệu không bằng nhau.")),
 ], sa=[
  S(r"Cấp số cộng có $u_1=7$, $d=-3$. Tính $u_{12}$.", -26, r"$7-33$."),
  S(r"Tính tổng $1+3+5+\ldots+99$.", 2500, r"50 số hạng: $\dfrac{50\cdot100}2$."),
  S(r"Cấp số cộng có $u_1=3$, $d=4$. Tổng bao nhiêu số hạng đầu bằng 210?", 10, r"$\dfrac n2(6+4n-4)=n(2n+1)=210\iff n=10$."),
 ], es=[
  E(r"Cho cấp số cộng có $u_4=10$ và $u_7=19$. Tìm $u_1$, $d$, $u_{20}$ và $S_{20}$.", r"$3d=9\iff d=3$; $u_1=10-9=1$.<br>$u_{20}=1+57=58$; $S_{20}=\dfrac{20(1+58)}2=590$."),
  E(r"Dãy số nào là cấp số cộng? Tìm $u_1$ và $d$ nếu có: a) $u_n=\dfrac{2n-1}3$; &nbsp; b) $u_n=3-n^2$.", r"a) $u_{n+1}-u_n=\dfrac23$: cấp số cộng, $u_1=\dfrac13$, $d=\dfrac23$.<br>b) $u_1=2$, $u_2=-1$, $u_3=-6$: hiệu $-3$ và $-5$ khác nhau nên không là cấp số cộng."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Cấp số cộng có $u_1+u_5=14$ và $u_3+u_4=17$. Công sai bằng", "$3$", ["$2$", "$1,5$", "$4$"], r"$2u_3=14$ nên $u_3=7$, $u_4=10$."),
  C(r"Tổng $S_n$ của một cấp số cộng là $S_n=n^2+4n$. Số hạng đầu và công sai là", "$u_1=5$, $d=2$", ["$u_1=5$, $d=4$", "$u_1=4$, $d=2$", "$u_1=1$, $d=4$"], r"$S_1=5$; $u_2=S_2-S_1=7$."),
  C(r"Ba số $x-1$; $2x$; $x+7$ theo thứ tự lập thành cấp số cộng khi $x$ bằng", "$3$", ["$2$", "$4$", "$6$"], r"$4x=2x+6$."),
  C(r"Ba góc của một tam giác vuông lập thành cấp số cộng. Góc nhỏ nhất bằng", r"$30^\circ$", [r"$45^\circ$", r"$15^\circ$", r"$60^\circ$"], r"Góc giữa bằng $60^\circ$, góc lớn $90^\circ$."),
  C(r"Cấp số cộng có $u_1=50$, $d=-4$. Số hạng dương cuối cùng là số hạng thứ", "$13$", ["$12$", "$14$", "$15$"], r"$54-4n>0\iff n<13,5$."),
  C(r"Xen giữa 2 và 22 ba số để được cấp số cộng 5 số hạng. Công sai bằng", "$5$", ["$4$", "$6$", r"$\dfrac{20}3$"], r"$2+4d=22$."),
  C(r"Cấp số cộng có $u_{10}=25$. Tổng $S_{19}$ bằng", "$475$", ["$500$", "$250$", "Không đủ dữ kiện"], r"$S_{19}=19u_{10}$."),
  C(r"Tổng các số tự nhiên từ 1 đến 100 chia hết cho 3 là", "$1683$", ["$1650$", "$1700$", "$3366$"], r"33 số: $\dfrac{33(3+99)}2$."),
 ], tf=[
  F(r"Cho cấp số cộng có $u_2=8$ và $S_6=33$.", (r"$u_1+d=8$.", 1, r"Công thức $u_2$."), (r"$2u_1+5d=11$.", 1, r"$S_6=3(2u_1+5d)$."), (r"$d=-\dfrac53$.", 1, r"$16+3d=11$."), (r"$u_1=10$.", 0, r"$8+\dfrac53=\dfrac{29}3$.")),
  F(r"Cho cấp số cộng $u_n=40-3n$.", (r"$u_1=37$.", 1, r"$40-3$."), (r"Dãy số có 14 số hạng dương.", 0, r"$n<13,3$: 13 số hạng."), (r"Tổng $S_n$ lớn nhất khi $n=13$.", 1, r"Cộng hết các số hạng dương."), (r"Giá trị lớn nhất của $S_n$ là 247.", 1, r"$\dfrac{13(37+1)}2=247$.")),
 ], sa=[
  S(r"Cấp số cộng có $u_1=2$, $u_2=5$. Cần ít nhất bao nhiêu số hạng đầu để tổng lớn hơn 200?", 12, r"$\dfrac{n(3n+1)}2$: $n=11$ được 187, $n=12$ được 222."),
  S(r"Bốn số lập thành cấp số cộng có tổng bằng 20, tích số đầu và số cuối bằng 16. Tìm số lớn nhất.", 8, r"Số đầu và số cuối có tổng 10, tích 16: 2 và 8."),
  S(r"Phương trình $1+4+7+\ldots+x=176$ có nghiệm $x$ bằng bao nhiêu?", 31, r"$\dfrac{n(3n-1)}2=176\iff n=11$, $x=3\cdot11-2$."),
 ], es=[
  E(r"Tìm ba số lập thành cấp số cộng, biết tổng bằng 15 và tổng bình phương bằng 93.", r"Gọi ba số $5-d;5;5+d$: $75+2d^2=93\iff d=\pm3$.<br>Ba số là $2;5;8$ hoặc $8;5;2$."),
  E(r"Cho ba số $a^2;b^2;c^2$ (với $a,b,c>0$) lập thành cấp số cộng. Chứng minh $\dfrac1{b+c};\dfrac1{c+a};\dfrac1{a+b}$ cũng lập thành cấp số cộng.", r"Cần chứng minh $\dfrac1{c+a}-\dfrac1{b+c}=\dfrac1{a+b}-\dfrac1{c+a}$.<br>Vế trái $=\dfrac{b-a}{(c+a)(b+c)}$, vế phải $=\dfrac{c-b}{(a+b)(c+a)}$.<br>Hai vế bằng nhau $\iff(b-a)(b+a)=(c-b)(c+b)\iff b^2-a^2=c^2-b^2$, đúng theo giả thiết."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
  C(r"Một hội trường có 20 hàng ghế, hàng đầu có 18 ghế, mỗi hàng sau nhiều hơn hàng trước 2 ghế. Số ghế của hội trường là", "$740$", ["$720$", "$760$", "$560$"], r"$\dfrac{20}2(36+38)$."),
  C(r"Khoan giếng: mét đầu giá 80 nghìn đồng, mỗi mét sau tăng thêm 5 nghìn đồng. Khoan 50 m hết", "$10,125$ triệu đồng", ["$4$ triệu đồng", "$10,25$ triệu đồng", "$8,125$ triệu đồng"], r"$25(160+245)=10125$ nghìn đồng."),
  C(r"Một chồng gỗ hình thang: lớp dưới cùng 20 khúc, mỗi lớp trên ít hơn 1 khúc, lớp trên cùng 8 khúc. Số khúc gỗ là", "$182$", ["$168$", "$196$", "$208$"], r"13 lớp: $\dfrac{13\cdot28}2$."),
 ], tf=[
  F(r"Bạn Lan để dành tiền: ngày đầu 5 nghìn đồng, mỗi ngày sau nhiều hơn ngày trước 1 nghìn đồng.", (r"Ngày thứ 10 Lan để dành 14 nghìn đồng.", 1, r"$5+9$."), (r"Sau 10 ngày Lan có 95 nghìn đồng.", 1, r"$5(10+9)$."), (r"Sau 20 ngày Lan có gấp đôi số tiền sau 10 ngày.", 0, r"$10(10+19)=290$ nghìn đồng."), (r"Cần ít nhất 41 ngày để có 1 triệu đồng.", 1, r"$\dfrac{n(n+9)}2$: $n=40$ được 980, $n=41$ được 1025 nghìn đồng.")),
 ], sa=[
  S(r"Giá một chiếc máy là 720 triệu đồng, mỗi năm giảm đều 60 triệu đồng. Sau 4 năm máy còn giá bao nhiêu triệu đồng?", 480, r"$720-4\cdot60$.", "triệu đồng"),
  S(r"Đồng hồ đánh chuông đúng số giờ vào mỗi giờ (từ 1 đến 12 tiếng, hai lượt một ngày). Một ngày đồng hồ đánh bao nhiêu tiếng chuông?", 156, r"$2\cdot\dfrac{12\cdot13}2$.", "tiếng"),
 ], es=[
  E(r"Một kiến trúc sư thiết kế hội trường với 12 ghế ở hàng đầu, mỗi hàng sau nhiều hơn hàng trước 2 ghế. Cần ít nhất bao nhiêu hàng để có ít nhất 400 ghế?", r"$S_n=\dfrac n2[24+2(n-1)]=n(n+11)\ge400$.<br>Với $n=15$: $15\cdot26=390<400$. Với $n=16$: $16\cdot27=432\ge400$. $S_n$ tăng theo $n$ nên cần ít nhất 16 hàng ghế."),
  E(r"Một người thợ nhận hai phương án lương trong 3 năm: (A) 36 triệu đồng quý đầu, mỗi quý sau tăng 1,5 triệu đồng; (B) 145 triệu đồng năm đầu, mỗi năm sau tăng 20 triệu đồng. Phương án nào có tổng lương cao hơn?", r"(A) 12 quý: $6(72+11\cdot1,5)=531$ (triệu đồng).<br>(B) 3 năm: $145+165+185=495$ (triệu đồng).<br>Phương án A có tổng lương cao hơn."),
 ]),
]
