# Toan 11 (KNTT, tap 1) - Bai 5. Day so: phieu hoc tap + bai tap
from t11 import *
KEY = "toan11-bai5"
PHIEU = [
 chon("dn", "Hoạt động 1. Dãy số là gì?", r"Viết các số chính phương theo thứ tự tăng dần: $0;1;4;9;16;\ldots$ Kí hiệu $u_1=0$, $u_2=1$, $u_3=4$…", r"""
  a) Số hạng thứ năm của dãy là [[16|25|9]]. Số hạng tổng quát là $u_n=$ [[(n − 1)²|n²|(n + 1)²]].
  b) Dãy số vô hạn là hàm số xác định trên tập [[số nguyên dương ℕ*|số thực ℝ|số nguyên ℤ]].
  c) Dãy số $2;4;6;8;10$ là dãy số [[hữu hạn|vô hạn]], có số hạng đầu là 2 và số hạng cuối là [[10|5|8]].""", phan=I),
 chon("cach", "Hoạt động 2. Các cách cho một dãy số", r"Một dãy số có thể cho bằng cách liệt kê, bằng công thức số hạng tổng quát, bằng hệ thức truy hồi hoặc bằng cách mô tả.", r"""
  a) $u_n=3n-1$: đây là cách cho bằng [[công thức số hạng tổng quát|hệ thức truy hồi|cách liệt kê]]; $u_4=$ [[11|12|8]].
  b) $u_1=2$, $u_n=2u_{n-1}+1$ với $n\ge2$: đây là cách cho bằng [[hệ thức truy hồi|công thức số hạng tổng quát|cách liệt kê]]; $u_2=$ [[5|4|3]], $u_3=$ [[11|9|10]].
  c) Dãy các số nguyên tố theo thứ tự tăng dần: $u_5=$ [[11|9|7]]. Đây là cách cho bằng [[mô tả|hệ thức truy hồi]]."""),
 chon("don", "Hoạt động 3. Dãy số tăng, giảm, bị chặn", r"Xét dấu của hiệu $u_{n+1}-u_n$ để biết dãy tăng hay giảm.", r"""
  a) $u_n=2n+3$: $u_{n+1}-u_n=2$ nên dãy số [[tăng|giảm|không tăng, không giảm]].
  b) $v_n=\dfrac1n$: $v_{n+1}-v_n=-\dfrac1{n(n+1)}$ nên dãy số [[giảm|tăng|không tăng, không giảm]].
  c) $w_n=(-1)^n$: $-1;1;-1;1;\ldots$ nên dãy số [[không tăng, không giảm|tăng|giảm]].
  d) Vì $0\lt\dfrac1n\le1$ với mọi $n\ge1$ nên dãy $(v_n)$ [[bị chặn|chỉ bị chặn trên|không bị chặn]].
  e) Dãy $u_n=2n+3$ [[chỉ bị chặn dưới|bị chặn|chỉ bị chặn trên]]."""),
 viet("b1", "Bài 1. Tìm số hạng của dãy số", r"Viết năm số hạng đầu của các dãy số:<br>a) $u_n=\dfrac{n}{n+1}$; &nbsp; b) $u_1=1$, $u_n=u_{n-1}+2n-1$ với $n\ge2$. Dự đoán công thức số hạng tổng quát của dãy ở câu b.",
      r"a) $\dfrac12;\dfrac23;\dfrac34;\dfrac45;\dfrac56$.<br>b) $1;4;9;16;25$. Dự đoán $u_n=n^2$.", phan=II),
 viet("b2", "Bài 2. Xét tính tăng, giảm và bị chặn", r"Cho dãy số $(u_n)$ với $u_n=\dfrac{2n+1}{n+1}$.<br>a) Xét tính tăng, giảm của dãy số.<br>b) Chứng minh dãy số bị chặn.",
      r"a) $u_n=2-\dfrac1{n+1}$ nên $u_{n+1}-u_n=\dfrac1{n+1}-\dfrac1{n+2}=\dfrac1{(n+1)(n+2)}>0$: dãy tăng.<br>b) Vì $0<\dfrac1{n+1}\le\dfrac12$ nên $\dfrac32\le u_n<2$ với mọi $n$: dãy bị chặn."),
 viet("vd", "Bài 3. Tiền gửi ngân hàng", r"Gửi 50 triệu đồng, lãi suất 7%/năm theo hình thức lãi kép. Gọi $A_n$ là số tiền (triệu đồng) có được sau $n$ năm.<br>a) Viết hệ thức truy hồi của $(A_n)$.<br>b) Tính $A_1$, $A_2$, $A_3$ và viết công thức của $A_n$.",
      r"a) $A_1=53,5$, $A_{n}=1,07A_{n-1}$ với $n\ge2$.<br>b) $A_1=53,5$; $A_2=57,245$; $A_3=61,25215$.<br>$A_n=50\cdot1,07^n$.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Cho dãy số $u_n=n^2-1$. Số hạng $u_5$ bằng", "$24$", ["$25$", "$9$", "$26$"], r"$25-1$."),
  C(r"Cho dãy số $u_n=\dfrac{n+1}{2n-1}$. Số hạng đầu của dãy là", "$2$", ["$1$", r"$\dfrac12$", "$-1$"], r"$u_1=\dfrac21$."),
  C(r"Cho dãy số $u_1=3$, $u_{n+1}=u_n+4$. Số hạng $u_3$ bằng", "$11$", ["$7$", "$12$", "$15$"], r"$3;7;11$."),
  C(r"Số hạng tổng quát của dãy số $3;6;9;12;\ldots$ có thể là", "$u_n=3n$", ["$u_n=n+3$", "$u_n=3^n$", "$u_n=3n+3$"], r"$u_1=3$, $u_2=6$…"),
  C(r"Số hạng tổng quát của dãy số $\dfrac12;\dfrac14;\dfrac18;\dfrac1{16};\ldots$ có thể là", r"$u_n=\dfrac1{2^n}$", [r"$u_n=\dfrac1{2n}$", r"$u_n=\dfrac1{n+1}$", r"$u_n=\dfrac1{2^{n-1}}$"], r"Mẫu là lũy thừa của 2."),
  C(r"Dãy số nào là dãy số tăng?", "$u_n=2n-5$", [r"$u_n=\dfrac1n$", "$u_n=-n$", "$u_n=(-1)^n$"], r"$u_{n+1}-u_n=2>0$."),
  C(r"Dãy số nào là dãy số giảm?", r"$u_n=\dfrac1{2^n}$", ["$u_n=n^2$", "$u_n=(-2)^n$", r"$u_n=3-\dfrac1n$"], r"Mỗi số hạng bằng nửa số hạng trước."),
  C(r"Dãy số nào bị chặn?", r"$u_n=\sin n$", ["$u_n=n$", "$u_n=-2n+1$", "$u_n=2^n$"], r"$-1\le\sin n\le1$."),
  C(r"Dãy số $(u_n)$ là dãy số tăng nếu với mọi $n\in\mathbb N^*$ ta có", "$u_{n+1}>u_n$", ["$u_{n+1}<u_n$", "$u_{n+1}=u_n$", "$u_n>0$"], r"Định nghĩa."),
  C(r"Cho dãy số $u_n=(-1)^n\cdot n$. Khẳng định nào đúng?", "$u_3=-3$", ["$u_2=-2$", "$u_4=-4$", "Dãy số tăng"], r"$(-1)^3\cdot3=-3$."),
  C(r"Cho dãy số $u_n=5n-2$. Số 48 là số hạng thứ mấy?", "$10$", ["$9$", "$11$", "$48$"], r"$5n-2=48\iff n=10$."),
  C(r"Dãy số $u_n=4-3n$ có $u_{n+1}-u_n$ bằng", "$-3$", ["$3$", "$1$", "$4$"], r"$4-3(n+1)-(4-3n)$."),
 ], tf=[
  F(r"Cho dãy số $(u_n)$ với $u_n=\dfrac{3n-1}{n+1}$.", (r"$u_1=1$.", 1, r"$\dfrac22$."), (r"$u_n=3-\dfrac4{n+1}$.", 1, r"$3(n+1)-4=3n-1$."), (r"Dãy số giảm.", 0, r"$\dfrac4{n+1}$ giảm nên $u_n$ tăng."), (r"$u_n<3$ với mọi $n$.", 1, r"$\dfrac4{n+1}>0$.")),
  F(r"Dãy Fibonacci: $F_1=1$, $F_2=1$, $F_n=F_{n-1}+F_{n-2}$ với $n\ge3$.", (r"$F_3=2$.", 1, r"$1+1$."), (r"$F_6=8$.", 1, r"$1;1;2;3;5;8$."), (r"$F_7=12$.", 0, r"$8+5=13$."), (r"Dãy số được cho bằng hệ thức truy hồi.", 1, r"Tính qua các số hạng đứng trước.")),
 ], sa=[
  S(r"Cho dãy số $u_1=1$, $u_{n+1}=2u_n+3$. Tính $u_4$.", 29, r"$1;5;13;29$."),
  S(r"Cho dãy số $u_n=n^2-4n$. Số 45 là số hạng thứ mấy của dãy?", 9, r"$n^2-4n-45=0\iff n=9$ (loại $n=-5$)."),
  S(r"Cho dãy số $u_n=\dfrac{2n+3}n$. Có bao nhiêu số hạng của dãy là số nguyên?", 2, r"$2+\dfrac3n$ nguyên khi $n\in\{1;3\}$."),
 ], es=[
  E(r"Viết bốn số hạng đầu của mỗi dãy số: a) $u_n=2^n-n$; &nbsp; b) $u_1=2$, $u_{n+1}=\dfrac{u_n}{u_n+1}$.", r"a) $1;2;5;12$.<br>b) $2;\dfrac23;\dfrac25;\dfrac27$."),
  E(r"Xét tính tăng, giảm của các dãy số: a) $u_n=n^2+n$; &nbsp; b) $u_n=\dfrac{n+2}n$.", r"a) $u_{n+1}-u_n=2n+2>0$: tăng.<br>b) $u_n=1+\dfrac2n$, $u_{n+1}-u_n=\dfrac2{n+1}-\dfrac2n<0$: giảm."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Cho dãy số $u_n=3\cdot2^n$. Số hạng $u_{n+1}$ bằng", r"$6\cdot2^n$", [r"$3\cdot2^n+1$", r"$3\cdot2^n+3$", r"$6^{n}$"], r"$3\cdot2^{n+1}=6\cdot2^n$."),
  C(r"Dãy số $u_1=5$, $u_{n+1}=u_n+n$ có $u_4$ bằng", "$11$", ["$8$", "$9$", "$15$"], r"$5+1+2+3$."),
  C(r"Dãy số $u_1=1$, $u_{n+1}=\dfrac{u_n}{1+u_n}$ có số hạng tổng quát là", r"$u_n=\dfrac1n$", [r"$u_n=\dfrac1{2^{n-1}}$", r"$u_n=\dfrac1{n+1}$", "$u_n=n$"], r"$1;\dfrac12;\dfrac13;\ldots$"),
  C(r"Dãy số $u_n=\sqrt{n+1}-\sqrt n$ là dãy số", "giảm và bị chặn", ["tăng và bị chặn", "giảm và không bị chặn dưới", "không tăng, không giảm"], r"$u_n=\dfrac1{\sqrt{n+1}+\sqrt n}$ giảm, $0<u_n\le\sqrt2-1$."),
  C(r"Số hạng lớn nhất của dãy số $u_n=-n^2+8n-3$ là", "$13$", ["$-3$", "$16$", "$4$"], r"$u_n=13-(n-4)^2\le13$, bằng khi $n=4$."),
  C(r"Cho dãy số có tổng $n$ số hạng đầu là $S_n=n^2+2n$. Số hạng $u_5$ bằng", "$11$", ["$35$", "$24$", "$10$"], r"$S_5-S_4=35-24$."),
  C(r"Dãy số $u_n=\dfrac{an+2}{n+1}$ tăng khi", "$a>2$", ["$a<2$", "$a>0$", "$a=2$"], r"$u_n=a+\dfrac{2-a}{n+1}$ tăng khi $2-a<0$."),
  C(r"Dãy số $u_n=\dfrac{(-1)^n}{n}$ là dãy số", "bị chặn, không tăng, không giảm", ["tăng và bị chặn", "giảm và bị chặn", "không bị chặn"], r"$|u_n|\le1$, dấu đổi liên tiếp."),
 ], tf=[
  F(r"Cho dãy số $u_1=1$, $u_{n+1}=u_n+2n+1$.", (r"$u_2=4$.", 1, r"$1+2+1$."), (r"$u_4=16$.", 1, r"$1;4;9;16$."), (r"$u_n=n^2$ với mọi $n$.", 1, r"$n^2+2n+1=(n+1)^2$."), (r"Dãy số bị chặn trên.", 0, r"$n^2$ lớn tùy ý.")),
  F(r"Cho dãy số $u_n=\dfrac{n}{2^n}$.", (r"$u_1=u_2$.", 1, r"$\dfrac12=\dfrac24$."), (r"$u_3=\dfrac38$.", 1, r"$2^3=8$."), (r"Dãy số tăng.", 0, r"$u_3<u_2$."), (r"$0<u_n\le\dfrac12$ với mọi $n$.", 1, r"$\dfrac{u_{n+1}}{u_n}=\dfrac{n+1}{2n}\le1$.")),
 ], sa=[
  S(r"Dãy số $u_n=n^2-9n+20$ có bao nhiêu số hạng bằng 0?", 2, r"$n=4$ và $n=5$."),
  S(r"Cho dãy số $u_n=\dfrac1{n(n+1)}$. Tổng 99 số hạng đầu là bao nhiêu?", 0.99, r"$1-\dfrac1{100}$."),
  S(r"Cho dãy số $u_1=2$, $u_{n+1}=\dfrac1{1-u_n}$. Tính $u_{2026}$.", 2, r"$2;-1;\dfrac12;2;\ldots$ tuần hoàn chu kì 3, $2026=3\cdot675+1$."),
 ], es=[
  E(r"Xét tính tăng, giảm và bị chặn của dãy số $u_n=\dfrac{n^2+1}{2n^2+1}$.", r"$u_n=\dfrac12+\dfrac1{2(2n^2+1)}$ giảm theo $n$.<br>$\dfrac12<u_n\le u_1=\dfrac23$ nên dãy bị chặn."),
  E(r"Cho dãy số $u_1=3$, $u_{n+1}=2u_n-1$. Tính năm số hạng đầu và dự đoán $u_n$.", r"$3;5;9;17;33$. Dự đoán $u_n=2^n+1$.<br>Kiểm tra: $2(2^n+1)-1=2^{n+1}+1$, đúng với hệ thức truy hồi."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
  C(r"Một bạn xếp que diêm thành dãy $n$ hình vuông liền nhau (hai hình kề nhau chung một cạnh). Số que diêm cần dùng là", "$3n+1$", ["$4n$", "$4n-1$", "$3n$"], r"Hình đầu 4 que, mỗi hình sau thêm 3 que."),
  C(r"Dân số một thành phố năm 2025 là 2 triệu người, mỗi năm tăng 30 nghìn người. Dân số sau $n$ năm (triệu người) là", "$2+0,03n$", ["$2+0,3n$", r"$2\cdot1,03^n$", "$2+30n$"], r"30 nghìn người bằng 0,03 triệu người."),
  C(r"Số đường chéo của đa giác lồi $n+3$ cạnh là $u_n$ ($n\ge1$). Số hạng $u_3$ bằng", "$9$", ["$5$", "$6$", "$14$"], r"Lục giác: $\dfrac{6\cdot3}2=9$."),
 ], tf=[
  F(r"Chị Hương vay 200 triệu đồng, lãi 0,7%/tháng, mỗi tháng trả 5 triệu đồng. $A_n$ là số tiền còn nợ sau $n$ tháng (triệu đồng), $A_0=200$.", (r"$A_{n+1}=1,007A_n-5$.", 1, r"Cộng lãi rồi trừ tiền trả."), (r"$A_1=196,4$.", 1, r"$201,4-5$."), (r"$A_2=191,4$.", 0, r"$196,4\cdot1,007-5=192,7748$."), (r"Trong các tháng đầu, dãy $(A_n)$ giảm.", 1, r"Tiền lãi 1,4 triệu ít hơn tiền trả 5 triệu.")),
 ], sa=[
  S(r"Người ta xếp các quả bóng thành hình tam giác: hàng 1 có 1 quả, hàng 2 có 2 quả, …, hàng $n$ có $n$ quả. Có 120 quả thì xếp được đúng bao nhiêu hàng?", 15, r"$\dfrac{n(n+1)}2=120\iff n=15$.", "hàng"),
  S(r"Một ô tô mới giá 800 triệu đồng, mỗi năm giá trị giảm 10% so với năm trước. Sau 3 năm xe còn giá bao nhiêu triệu đồng?", 583.2, r"$800\cdot0,9^3$.", "triệu đồng"),
 ], es=[
  E(r"Ông An gửi 200 triệu đồng kì hạn 1 tháng, lãi suất 6%/năm theo hình thức lãi kép.<br>a) Viết công thức số tiền $A_n$ (triệu đồng) sau $n$ tháng.<br>b) Sau 1 năm ông An có bao nhiêu tiền (làm tròn đến hàng phần trăm)?", r"a) Lãi mỗi tháng $\dfrac{6\%}{12}=0,5\%$: $A_n=200\cdot1,005^n$.<br>b) $A_{12}=200\cdot1,005^{12}\approx212,34$ (triệu đồng)."),
  E(r"Cho dãy số $u_n=\dfrac1{n+1}+\dfrac1{n+2}+\ldots+\dfrac1{2n}$. Chứng minh dãy số tăng.", r"$u_{n+1}-u_n=\dfrac1{2n+1}+\dfrac1{2n+2}-\dfrac1{n+1}=\dfrac1{2n+1}-\dfrac1{2n+2}>0$. Vậy dãy số tăng."),
 ]),
]
