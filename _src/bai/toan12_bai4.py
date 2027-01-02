# Toan 12 (KNTT, tap 1) - Bai 4. Khao sat su bien thien va ve do thi cua ham so
from soan12 import *
from ve12 import bbt, dothi
KEY = "toan12-bai4"
H1 = dothi([(lambda x: x**3 - 3*x**2 + 2, -1.1, 3.15)], (-1.6, 3.6), (-2.5, 3), nhanx=[(2, "2"), (1, "1")], nhany=[(2, "2"), (-2, "−2")], diem=[(0, 2), (1, 0), (2, -2)], dut=[((2, 0), (2, -2)), ((2, -2), (0, -2))])
H2 = dothi([(lambda x: (x + 1)/(x - 1), -3, .97), (lambda x: (x + 1)/(x - 1), 1.03, 4.4)], (-3, 4.4), (-3, 4.4), s=30, nhanx=[(-1, "−1"), (1, "1")], nhany=[(1, "1"), (-1, "−1")], dut=[((1, -3), (1, 4.4)), ((-3, 1), (4.4, 1))])
H3 = dothi([(lambda x: -x**3 + 3*x + 1, -2.05, 2.1)], (-2.6, 2.7), (-1.6, 3.6), nhanx=[(-1, "−1"), (1, "1")], nhany=[(3, "3"), (-1, "−1")], diem=[(-1, -1), (1, 3)], dut=[((1, 0), (1, 3)), ((1, 3), (0, 3)), ((-1, 0), (-1, -1)), ((-1, -1), (0, -1))])
H4 = dothi([(lambda x: x - 1 + 1/(x - 1), -2.4, .97), (lambda x: x - 1 + 1/(x - 1), 1.03, 4.6)], (-2.4, 4.6), (-4, 4.2), s=28, nhanx=[(1, "1"), (2, "2")], nhany=[(2, "2"), (-2, "−2")], dut=[((1, -4), (1, 4.2)), ((-2.4, -3.4), (4.6, 3.6)), ((2, 0), (2, 2)), ((0, 2), (2, 2))], diem=[(2, 2), (0, -2)])
B1 = bbt(["−∞", "0", "2", "+∞"], ["+", "0", "−", "0", "+"], ["−∞:b", "2:t", "−2:b", "+∞:t"])
B4 = bbt(["−∞", "0", "1", "2", "+∞"], ["+", "0", "−", "||", "−", "0", "+"], ["−∞:b", "−2:t", ("−∞:b", "+∞:t"), "2:b", "+∞:t"])
PHIEU = [
 chon("b3", "Hoạt động 1. Hàm số bậc ba", r"Khảo sát hàm số $y=x^3-3x^2+2$." + B1 + H1,
  r"""a) Tập xác định là [[ℝ|ℝ∖{0}|(0; +∞)]]; $y'=3x^2-6x$ có nghiệm [[0 và 2|0 và 3|±1]]
b) Cực đại tại $x=0$, $y=$ [[2|0|−2]]; cực tiểu tại $x=2$, $y=$ [[−2|2|0]]
c) $y''=6x-6=0$ tại $x=1$; tâm đối xứng của đồ thị là [[(1; 0)|(0; 2)|(2; −2)]]
d) Đồ thị cắt trục tung tại điểm [[(0; 2)|(2; 0)|(0; −2)]]""",
  r"Các bước khảo sát: 1) tập xác định; 2) sự biến thiên (giới hạn, tiệm cận, $y'$, bảng biến thiên); 3) vẽ đồ thị: điểm cực trị, giao với hai trục, tâm đối xứng.", P1),
 chon("nn", "Hoạt động 2. Hàm số bậc nhất trên bậc nhất", r"Khảo sát hàm số $y=\dfrac{x+1}{x-1}$." + H2,
  r"""a) $y'=\dfrac{-2}{(x-1)^2}$, [[âm|dương]] với mọi $x\ne1$ nên hàm số [[nghịch biến|đồng biến]] trên từng khoảng xác định.
b) Tiệm cận đứng [[x = 1|x = −1|y = 1]], tiệm cận ngang [[y = 1|y = −1|x = 1]]
c) Tâm đối xứng của đồ thị là giao điểm hai tiệm cận: [[(1; 1)|(−1; 0)|(0; −1)]]
d) Đồ thị cắt trục hoành tại [[(−1; 0)|(1; 0)|(0; −1)]], cắt trục tung tại [[(0; −1)|(0; 1)|(−1; 0)]]""",
  r"Ghi nhớ: $y=\dfrac{ax+b}{cx+d}$ có $y'=\dfrac{ad-bc}{(cx+d)^2}$, không bao giờ có cực trị."),
 chon("hn", "Hoạt động 3. Hàm số bậc hai trên bậc nhất", r"Khảo sát hàm số $y=\dfrac{x^2-2x+2}{x-1}=x-1+\dfrac{1}{x-1}$." + B4 + H4,
  r"""a) $y'=1-\dfrac{1}{(x-1)^2}=0$ khi $x=$ [[0 hoặc 2|±1|1 hoặc 2]]
b) Cực đại: $y(0)=$ [[−2|2|0]]; cực tiểu: $y(2)=$ [[2|−2|1]]
c) Tiệm cận đứng $x=1$, tiệm cận xiên [[y = x − 1|y = x + 1|y = x]]
d) Tâm đối xứng là [[(1; 0)|(1; 1)|(0; −2)]]""",
  r"Lưu ý: ở loại hàm số này giá trị cực đại nhỏ hơn giá trị cực tiểu, không có gì sai."),
 viet("b1", "Bài 1. Khảo sát và vẽ đồ thị", r"Khảo sát sự biến thiên và vẽ đồ thị (vào vở) của hàm số $y=-x^3+3x+1$. Em ghi lại: khoảng đơn điệu, cực trị, tâm đối xứng, giao điểm với trục tung.",
  r"Tập xác định $\mathbb{R}$. $y'=-3x^2+3=0\Leftrightarrow x=\pm1$.<br>Đồng biến trên $(-1;1)$; nghịch biến trên $(-\infty;-1)$, $(1;+\infty)$. Cực đại $(1;3)$, cực tiểu $(-1;-1)$.<br>$y''=-6x=0\Leftrightarrow x=0$: tâm đối xứng $(0;1)$, cũng là giao điểm với trục tung." + H3, P2),
 viet("b2", "Bài 2. Dùng đồ thị biện luận số nghiệm", r"Dựa vào đồ thị hàm số $y=x^3-3x^2+2$ ở Hoạt động 1, tìm $m$ để phương trình $x^3-3x^2+2=m$ có ba nghiệm phân biệt.",
  r"Số nghiệm là số giao điểm của đồ thị với đường thẳng $y=m$ (song song hoặc trùng trục hoành). Đồ thị có giá trị cực đại $2$, giá trị cực tiểu $-2$ nên phương trình có ba nghiệm phân biệt khi $-2 < m < 2$."),
 viet("vd", "Bài 3. Cầu trượt nước", r"Mặt cắt của một cầu trượt nước là phần đồ thị $y=ax^3+bx^2+c$ với $0\le x\le 6$ (đơn vị mét), đỉnh cầu trượt tại $(0;4)$ và chân cầu trượt tại $(6;0)$, ở cả hai đầu tiếp tuyến đều nằm ngang. Tìm $a$, $b$, $c$.",
  r"$y(0)=c=4$. $y'=3ax^2+2bx$, $y'(0)=0$ luôn đúng. $y'(6)=108a+12b=0\Rightarrow b=-9a$.<br>$y(6)=216a+36b+4=216a-324a+4=0\Rightarrow a=\dfrac{1}{27}$, $b=-\dfrac13$.<br>Vậy $y=\dfrac{x^3}{27}-\dfrac{x^2}{3}+4$.", P3),
]
BAI_TAP = [
 bo("toan12-bai4-cb", "Bài tập cơ bản", "Cơ bản", 40,
  mc=[
   C(r"Đường cong trong hình là đồ thị của hàm số nào?" + H1, ["$y=x^3-3x^2+2$", "$y=-x^3+3x^2+2$", "$y=x^3-3x+2$", "$y=x^3+3x^2+2$"], r"Hệ số $a > 0$, cực trị tại $x=0$ và $x=2$, đi qua $(0;2)$.", "ct(x**3-3*x**2+2)==[(0,'CD'),(2,'CT')]"),
   C(r"Đường cong trong hình là đồ thị của hàm số nào?" + H2, [r"$y=\dfrac{x+1}{x-1}$", r"$y=\dfrac{x-1}{x+1}$", r"$y=\dfrac{2x+1}{x-1}$", r"$y=\dfrac{1-x}{x+1}$"], r"Tiệm cận $x=1$, $y=1$, cắt trục hoành tại $x=-1$."),
   C(r"Đường cong trong hình là đồ thị của hàm số nào?" + H3, ["$y=-x^3+3x+1$", "$y=x^3-3x+1$", "$y=-x^3+3x-1$", "$y=-x^3-3x+1$"], r"Nhánh cuối đi xuống nên $a < 0$; đi qua $(0;1)$, $(1;3)$, $(-1;-1)$.", "ct(-x**3+3*x+1)==[(-1,'CT'),(1,'CD')]"),
   C(r"Đường cong trong hình là đồ thị của hàm số nào?" + H4, [r"$y=\dfrac{x^2-2x+2}{x-1}$", r"$y=\dfrac{x^2-x+1}{x-1}$", r"$y=\dfrac{x^2-2x}{x-1}$", r"$y=\dfrac{x^2+2x+2}{x+1}$"], r"Tiệm cận đứng $x=1$, tiệm cận xiên $y=x-1$, cực tiểu $(2;2)$.", "ct((x**2-2*x+2)/(x-1))==[(0,'CD'),(2,'CT')] and gt((x**2-2*x+2)/(x-1),2)==2"),
   C(r"Tâm đối xứng của đồ thị hàm số $y=x^3-6x^2+9x+1$ là", ["$(2;3)$", "$(1;5)$", "$(3;1)$", "$(0;1)$"], r"$y''=6x-12=0\Leftrightarrow x=2$, $y(2)=3$.", "(2,gt(x**3-6*x**2+9*x+1,2))"),
   C(r"Tâm đối xứng của đồ thị hàm số $y=\dfrac{2x-3}{x+4}$ là", ["$(-4;2)$", "$(4;2)$", "$(2;-4)$", r"$\left(-4;-\dfrac34\right)$"], r"Giao điểm hai tiệm cận $x=-4$ và $y=2$.", "(-4,limit((2*x-3)/(x+4),x,oo))"),
   C(r"Đồ thị hàm số $y=x^3-3x+2$ cắt trục hoành tại bao nhiêu điểm?", ["$2$", "$3$", "$1$", "$0$"], r"$x^3-3x+2=(x-1)^2(x+2)$.", "len(solve(x**3-3*x+2,x))"),
   C(r"Đồ thị hàm số $y=\dfrac{x-2}{x+1}$ cắt trục tung tại điểm có tung độ", ["$-2$", "$2$", "$1$", "$-1$"], r"$y(0)=-2$.", "gt((x-2)/(x+1),0)"),
   C(r"Phương trình $f(x)=1$ với $f(x)=x^3-3x^2+2$ có đồ thị như hình vẽ có bao nhiêu nghiệm?" + H1, ["$3$", "$2$", "$1$", "$0$"], r"Đường thẳng $y=1$ nằm giữa giá trị cực tiểu $-2$ và giá trị cực đại $2$.", "len(Poly(x**3-3*x**2+1,x).real_roots())"),
   C(r"Hàm số $y=ax^3+bx^2+cx+d$ có đồ thị đi lên ở cả hai phía ngoài cùng (từ trái sang phải) và có hai điểm cực trị. Khẳng định nào đúng?", [r"$a > 0$ và $b^2-3ac > 0$", r"$a < 0$ và $b^2-3ac > 0$", r"$a > 0$ và $b^2-3ac < 0$", r"$a > 0$ và $b^2-3ac=0$"], r"$y'=3ax^2+2bx+c$ có hai nghiệm phân biệt: $\Delta'=b^2-3ac > 0$."),
   C(r"Hàm số nào có bảng biến thiên như sau?" + B1, ["$y=x^3-3x^2+2$", "$y=x^3-3x+2$", "$y=-x^3+3x^2-2$", "$y=x^4-2x^2+2$"], r"Cực đại $(0;2)$, cực tiểu $(2;-2)$."),
  ],
  tf=[
   D(r"Cho hàm số $y=x^3-3x^2+2$ có đồ thị $(C)$." + H1,
     T(r"$(C)$ nhận điểm $I(1;0)$ làm tâm đối xứng.", True, r"$y''=6x-6=0\Leftrightarrow x=1$, $y(1)=0$."),
     T(r"Đường thẳng qua hai điểm cực trị của $(C)$ có phương trình $y=-2x+2$.", True, r"Qua $(0;2)$ và $(2;-2)$."),
     T(r"Phương trình $x^3-3x^2+2=2$ có ba nghiệm phân biệt.", False, r"$x^2(x-3)=0$ có hai nghiệm phân biệt $0$ và $3$.", "len(solve(x**3-3*x**2,x))==3"),
     T(r"Tiếp tuyến của $(C)$ tại $I$ có hệ số góc $-3$.", True, r"$y'(1)=3-6=-3$.")),
   D(r"Cho hàm số $y=\dfrac{2x+1}{x+1}$ có đồ thị $(C)$.",
     T(r"Hàm số đồng biến trên từng khoảng xác định.", True, r"$y'=\dfrac{1}{(x+1)^2} > 0$."),
     T(r"Tâm đối xứng của $(C)$ là $(-1;2)$.", True, r"Giao hai tiệm cận."),
     T(r"$(C)$ cắt trục hoành tại $(0;1)$.", False, r"$(0;1)$ là giao với trục tung. Giao với trục hoành là $\left(-\dfrac12;0\right)$."),
     T(r"$(C)$ không đi qua điểm nào có cả hai tọa độ nguyên.", False, r"$y=2-\dfrac{1}{x+1}$ nguyên khi $x+1=\pm1$: $(0;1)$ và $(-2;3)$.")),
  ],
  sa=[
   S(r"Đồ thị hàm số $y=x^3+ax^2+b$ có điểm cực tiểu $(2;1)$. Tính $b$.", 5, r"$y'(2)=12+4a=0\Rightarrow a=-3$; $8-12+b=1\Rightarrow b=5$.", "1-8+12"),
   S(r"Có bao nhiêu điểm có tọa độ nguyên trên đồ thị hàm số $y=\dfrac{x+5}{x-1}$?", 8, r"$y=1+\dfrac{6}{x-1}$, $x-1$ là ước của $6$: $\pm1,\pm2,\pm3,\pm6$.", "len([i for i in range(-50,50) if i!=1 and 6%abs(i-1)==0])"),
   S(r"Có bao nhiêu số nguyên $m$ để phương trình $x^3-3x+1=m$ có ba nghiệm phân biệt?", 3, r"Giá trị cực đại $3$, cực tiểu $-1$: $-1 < m < 3$, $m\in\{0;1;2\}$.", "len([i for i in range(-9,9) if -1<i<3])"),
  ],
  es=[
   L(r"Khảo sát sự biến thiên của hàm số $y=x^3+3x^2+3x+2$ và nêu tâm đối xứng của đồ thị.", r"Tập xác định $\mathbb{R}$. $y'=3x^2+6x+3=3(x+1)^2\ge0$, chỉ bằng $0$ tại $x=-1$: hàm số đồng biến trên $\mathbb{R}$, không có cực trị.<br>$y''=6x+6=0\Leftrightarrow x=-1$, $y(-1)=1$. Tâm đối xứng $(-1;1)$. Đồ thị cắt trục tung tại $(0;2)$, cắt trục hoành tại $(-2;0)$.", "[gt(x**3+3*x**2+3*x+2,-1)==1, gt(x**3+3*x**2+3*x+2,-2)==0]"),
   L(r"Khảo sát sự biến thiên của hàm số $y=\dfrac{3-2x}{x-1}$. Nêu các tiệm cận và giao điểm của đồ thị với hai trục.", r"Tập xác định $\mathbb{R}\setminus\{1\}$. $y'=\dfrac{-2(x-1)-(3-2x)}{(x-1)^2}=\dfrac{-1}{(x-1)^2} < 0$: nghịch biến trên $(-\infty;1)$ và $(1;+\infty)$.<br>Tiệm cận đứng $x=1$, tiệm cận ngang $y=-2$. Giao với trục tung $(0;-3)$, với trục hoành $\left(\dfrac32;0\right)$.", "simplify(dh((3-2*x)/(x-1))*(x-1)**2)==-1"),
   L(r"Khảo sát sự biến thiên của hàm số $y=\dfrac{x^2+x-1}{x-1}$.", r"$y=x+2+\dfrac{1}{x-1}$. $y'=1-\dfrac{1}{(x-1)^2}=0\Leftrightarrow x=0$ hoặc $x=2$.<br>Đồng biến trên $(-\infty;0)$, $(2;+\infty)$; nghịch biến trên $(0;1)$, $(1;2)$. Cực đại $(0;1)$, cực tiểu $(2;5)$.<br>Tiệm cận đứng $x=1$, tiệm cận xiên $y=x+2$, tâm đối xứng $(1;3)$.", "[ct((x**2+x-1)/(x-1))==[(0,'CD'),(2,'CT')], gt((x**2+x-1)/(x-1),2)==5, tcx((x**2+x-1)/(x-1))==x+2]"),
  ]),
 bo("toan12-bai4-lt", "Bài tập luyện thêm", "Vừa", 45,
  mc=[
   C(r"Cho hàm số $y=ax^3+bx^2+cx+d$ có đồ thị như hình vẽ." + H3 + "Khẳng định nào đúng?", ["$a < 0$, $d > 0$", "$a > 0$, $d > 0$", "$a < 0$, $d < 0$", "$a > 0$, $d < 0$"], r"Nhánh phải đi xuống: $a < 0$. Giao với trục tung ở trên gốc $O$: $d > 0$."),
   C(r"Cho hàm số $y=\dfrac{ax+b}{x+c}$ có đồ thị như hình vẽ." + H2 + "Giá trị $a+b+c$ bằng", ["$1$", "$3$", "$-1$", "$2$"], r"$a=1$ (tiệm cận ngang), $c=-1$ (tiệm cận đứng), $b=1$ (cắt trục hoành tại $-1$).", "1+1-1"),
   C(r"Đường thẳng $y=x+1$ cắt đồ thị hàm số $y=\dfrac{2x+1}{x-1}$ tại hai điểm. Tổng hoành độ hai điểm đó là", ["$2$", "$-2$", "$1$", "$0$"], r"$(x+1)(x-1)=2x+1\Leftrightarrow x^2-2x-2=0$.", "sum(solve(x**2-2*x-2,x))"),
   C(r"Tìm $m$ để đồ thị hàm số $y=x^3-3x^2+m$ cắt trục hoành tại ba điểm phân biệt.", ["$0 < m < 4$", "$-4 < m < 0$", "$m > 4$", r"$0\le m\le4$"], r"Giá trị cực đại $m$, cực tiểu $m-4$: cần $m-4 < 0 < m$."),
   C(r"Tiếp tuyến của đồ thị $y=x^3-3x^2+2$ tại điểm có hoành độ $x=3$ có phương trình", ["$y=9x-25$", "$y=9x-29$", "$y=9x+2$", "$y=3x-7$"], r"$y(3)=2$, $y'(3)=9$: $y=9(x-3)+2$.", "expand(9*(x-3)+gt(x**3-3*x**2+2,3))==9*x-25"),
   C(r"Hệ số góc nhỏ nhất của tiếp tuyến của đồ thị $y=x^3-6x^2+5x-1$ bằng", ["$-7$", "$5$", "$-1$", "$-12$"], r"$y'=3(x-2)^2-7\ge-7$.", "gt(3*x**2-12*x+5,2)"),
   C(r"Số giao điểm của đồ thị hàm số $y=x^3-3x^2+2$ và đường thẳng $y=-2$ là", ["$2$", "$1$", "$3$", "$0$"], r"$x^3-3x^2+4=0\Leftrightarrow(x+1)(x-2)^2=0\Leftrightarrow x=-1$ hoặc $x=2$. Đường thẳng $y=-2$ đi qua điểm cực tiểu.", "len(solve(x**3-3*x**2+4,x))"),
   C(r"Đường thẳng đi qua hai điểm cực trị của đồ thị hàm số $y=\dfrac{x^2-2x+2}{x-1}$ có phương trình là", ["$y=2x-2$", "$y=x-1$", "$y=2x+2$", "$y=-2x+2$"], r"Hai điểm $(0;-2)$ và $(2;2)$.", "gt((x**2-2*x+2)/(x-1),0)==-2 and gt((x**2-2*x+2)/(x-1),2)==2"),
  ],
  tf=[
   D(r"Cho hàm số $y=f(x)=\dfrac{x^2-2x+2}{x-1}$ có bảng biến thiên như sau." + B4,
     T(r"Phương trình $f(x)=m$ có hai nghiệm phân biệt khi $m > 2$ hoặc $m < -2$.", True, r"Đọc từ bảng biến thiên."),
     T(r"Phương trình $f(x)=0$ có nghiệm.", False, r"$0$ nằm giữa $-2$ và $2$, hàm số không nhận giá trị này."),
     T(r"Hai điểm cực trị của đồ thị đối xứng nhau qua $I(1;0)$.", True, r"Trung điểm của $(0;-2)$ và $(2;2)$ là $(1;0)$."),
     T(r"Khoảng cách giữa hai điểm cực trị bằng $4$.", False, r"$\sqrt{4+16}=2\sqrt5$.")),
   D(r"Cho hàm số $y=x^3-3mx^2+4$ ($m$ là tham số).",
     T(r"Khi $m=0$, hàm số đồng biến trên $\mathbb{R}$.", True, r"$y'=3x^2\ge0$."),
     T(r"Khi $m=1$, đồ thị tiếp xúc với trục hoành.", True, r"$x^3-3x^2+4=(x-2)^2(x+1)$.", "factor(x**3-3*x**2+4)==(x-2)**2*(x+1)"),
     T(r"Hàm số có hai điểm cực trị với mọi $m$.", False, r"Khi $m=0$ không có cực trị."),
     T(r"Mọi đồ thị của họ này đều đi qua điểm $(0;4)$.", True, r"$y(0)=4$ với mọi $m$.")),
  ],
  sa=[
   S(r"Đường thẳng $y=-x+m$ cắt đồ thị $y=\dfrac{x}{x-1}$ tại hai điểm phân biệt khi $m < a$ hoặc $m > b$ (với $a < b$). Tính $a+b$.", 4, r"$-x^2+(m+1)x-m=x\Leftrightarrow x^2-mx+m=0$: $m^2-4m > 0\Leftrightarrow m < 0$ hoặc $m > 4$.", "sum(solve(m**2-4*m,m))"),
   S(r"Tổng các giá trị nguyên của $m$ để phương trình $x^3-6x^2+9x=m$ có ba nghiệm phân biệt bằng bao nhiêu?", 6, r"Cực đại $4$, cực tiểu $0$: $m\in\{1;2;3\}$.", "sum(i for i in range(-9,20) if gt(x**3-6*x**2+9*x,3)<i<gt(x**3-6*x**2+9*x,1))"),
  ],
  es=[
   L(r"Cho hàm số $y=x^3-3x+1$ có đồ thị $(C)$.<br>a) Lập bảng biến thiên.<br>b) Tìm $m$ để phương trình $x^3-3x+1-2m=0$ có đúng hai nghiệm phân biệt.", r"a) $y'=3x^2-3=0\Leftrightarrow x=\pm1$; cực đại $(-1;3)$, cực tiểu $(1;-1)$; đồng biến trên $(-\infty;-1)$, $(1;+\infty)$, nghịch biến trên $(-1;1)$.<br>b) $x^3-3x+1=2m$ có đúng hai nghiệm khi $2m=3$ hoặc $2m=-1$, tức $m=\dfrac32$ hoặc $m=-\dfrac12$."),
   L(r"Tìm hàm số $y=ax^3+bx^2+cx+d$ biết đồ thị có điểm cực đại $(0;3)$ và điểm cực tiểu $(2;-1)$.", r"$y'(0)=c=0$, $y(0)=d=3$. $y'(2)=12a+4b=0$, $y(2)=8a+4b+3=-1$.<br>Từ đó $12a+4b=0$ và $8a+4b=-4$; trừ vế theo vế: $4a=4\Rightarrow a=1$, $b=-3$. Vậy $y=x^3-3x^2+3$.", "ct(x**3-3*x**2+3)==[(0,'CD'),(2,'CT')] and gt(x**3-3*x**2+3,2)==-1"),
  ]),
 bo("toan12-bai4-vd", "Bài tập vận dụng", "Nâng cao", 35,
  mc=[
   C(r"Mắc song song điện trở $10\ \Omega$ với một biến trở có điện trở $x$ $(\Omega)$, $x > 0$. Điện trở tương đương là $R(x)=\dfrac{10x}{x+10}$ $(\Omega)$. Khi $x$ tăng dần thì $R(x)$", [r"tăng dần và luôn nhỏ hơn $10\ \Omega$", r"tăng dần và có lúc vượt quá $10\ \Omega$", r"giảm dần về $0\ \Omega$", r"không thay đổi"], r"$R'(x)=\dfrac{100}{(x+10)^2} > 0$ nên $R(x)$ tăng. Tiệm cận ngang $y=10$ và $R(x)=10-\dfrac{100}{x+10} < 10$."),
   C(r"Một bể chứa $500$ lít nước tinh khiết. Người ta bơm vào bể nước muối có nồng độ $20$ g/lít với tốc độ $10$ lít/phút. Nồng độ muối (g/lít) trong bể sau $t$ phút là", [r"$\dfrac{20t}{t+50}$", r"$\dfrac{20t}{t+500}$", r"$\dfrac{200t}{t+50}$", r"$\dfrac{10t}{t+50}$"], r"Sau $t$ phút, lượng muối là $20\cdot10t=200t$ (g), thể tích nước là $500+10t$ (lít). Nồng độ $\dfrac{200t}{500+10t}=\dfrac{20t}{t+50}$.", "200*t/(500+10*t)"),
   C(r"Chi phí để sản xuất $x$ sản phẩm là $C(x)=x^2+30x+900$ (nghìn đồng). Chi phí trung bình cho mỗi sản phẩm là $\overline C(x)=\dfrac{C(x)}{x}$. Chi phí trung bình nhỏ nhất bằng", ["$90$ nghìn đồng", "$30$ nghìn đồng", "$60$ nghìn đồng", "$120$ nghìn đồng"], r"$\overline C(x)=x+30+\dfrac{900}{x}$, $\overline C'(x)=1-\dfrac{900}{x^2}=0\Leftrightarrow x=30$ (vì $x > 0$). $\overline C(30)=90$.", "gt(x+30+900/x,30)"),
  ],
  tf=[
   D(r"Một đoạn đường đồi được mô phỏng bởi đồ thị $y=-\dfrac{1}{4}x^3+\dfrac34x^2+1$ với $0\le x\le3$ (đơn vị km).",
     T(r"Điểm đầu và điểm cuối của đoạn đường có cùng độ cao.", True, r"$y(0)=1$, $y(3)=-\dfrac{27}{4}+\dfrac{27}{4}+1=1$.", "gt(-x**3/4+3*x**2/4+1,3)==1"),
     T(r"Đỉnh đồi có độ cao $2$ km.", True, r"$y'=0\Leftrightarrow x=2$, $y(2)=-2+3+1=2$.", "gt(-x**3/4+3*x**2/4+1,2)==2"),
     T(r"Chỗ dốc lên nhất tại $x=1$.", True, r"$y'=-\dfrac34x^2+\dfrac32x$ lớn nhất tại $x=1$."),
     T(r"Độ dốc lớn nhất khi đi lên là $\dfrac12$.", False, r"$y'(1)=\dfrac34$.", "dh(-x**3/4+3*x**2/4+1).subs(x,1)==R(1,2)")),
  ],
  sa=[
   S(r"Đồ thị $y=x^3-3x+2$ cắt đường thẳng $y=m(x-1)$ tại ba điểm phân biệt. Có bao nhiêu số nguyên $m$ thuộc $[-5;5]$ thỏa mãn?", 7, r"$(x-1)(x^2+x-2-m)=0$. Cần $9+4m > 0$ và $1+1-2-m\ne0$: $m > -\dfrac94$, $m\ne0$. $m\in\{-2;-1;1;2;3;4;5\}$, có $7$ số.", "len([i for i in range(-5,6) if 9+4*i>0 and i!=0])"),
  ],
  es=[
   L(r"Cho hàm số $y=x^3-3x^2+(2-m)x+m$ có đồ thị $(C_m)$.<br>a) Chứng minh $(C_m)$ luôn đi qua điểm $A(1;0)$ với mọi $m$.<br>b) Tìm $m$ để $(C_m)$ cắt trục hoành tại ba điểm phân biệt.", r"a) $y(1)=1-3+2-m+m=0$ với mọi $m$.<br>b) $y=(x-1)(x^2-2x-m)$. Cần phương trình $x^2-2x-m=0$ có hai nghiệm phân biệt khác $1$: $\Delta'=1+m > 0$ và $1-2-m\ne0$, tức $m > -1$.", "expand((x-1)*(x**2-2*x-m)-(x**3-3*x**2+(2-m)*x+m))==0"),
   L(r"Một bể bơi cho trẻ em có đáy cong, độ sâu tại vị trí cách thành bể $x$ mét là $h(x)=-\dfrac{1}{32}x^3+\dfrac{3}{16}x^2$ (m), $0\le x\le6$.<br>a) Tìm vị trí bể sâu nhất và độ sâu tại đó.<br>b) Tìm vị trí mà đáy bể dốc xuống nhiều nhất.", r"a) $h'(x)=-\dfrac{3}{32}x^2+\dfrac38x=0\Leftrightarrow x=0$ hoặc $x=4$. $h(4)=-2+3=1$: sâu nhất $1$ m tại vị trí cách thành bể $4$ m ($h(0)=h(6)=0$).<br>b) $h''(x)=-\dfrac{3}{16}x+\dfrac38=0\Leftrightarrow x=2$: dốc xuống nhiều nhất tại $x=2$ m, độ dốc $h'(2)=\dfrac38$.", "[gt(-x**3/32+3*x**2/16,4)==1, gt(-x**3/32+3*x**2/16,6)==0, dh(-x**3/32+3*x**2/16).subs(x,2)==R(3,8)]"),
  ]),
]
