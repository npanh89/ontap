# Toan 12 (KNTT, tap 2) - Bai 17. Phuong trinh mat cau
from soan12 import *
KEY = "toan12-bai17"
PHIEU = [
 chon("ct", "Hoạt động 1. Phương trình mặt cầu", r"Mặt cầu $(S)$ tâm $I(1;-2;3)$, bán kính $R=4$ gồm các điểm $M(x;y;z)$ thỏa mãn $IM=4$.",
  r"""a) $IM^2=(x-1)^2+$ [[(y + 2)²|(y − 2)²]] $+$ [[(z − 3)²|(z + 3)²]]
b) Vế phải của phương trình mặt cầu là [[16|4|8]]
c) Điểm $A(1;2;3)$ có $IA=$ [[4|16|0]] nên $A$ nằm [[trên mặt cầu|trong mặt cầu|ngoài mặt cầu]]
d) Gốc $O$ có $IO^2=14$, nhỏ hơn $16$, nên $O$ nằm [[trong mặt cầu|ngoài mặt cầu|trên mặt cầu]]""",
  r"Ghi nhớ: mặt cầu tâm $I(a;b;c)$, bán kính $R$ có phương trình $(x-a)^2+(y-b)^2+(z-c)^2=R^2$.", P1),
 chon("kt", "Hoạt động 2. Dạng khai triển", r"Tìm tâm và bán kính của mặt cầu $x^2+y^2+z^2-2x+4y-6z-2=0$.",
  r"""a) Viết dưới dạng $x^2+y^2+z^2-2ax-2by-2cz+d=0$ thì $a=$ [[1|−1|2]], $b=$ [[−2|2|4]], $c=$ [[3|−3|6]], $d=$ [[−2|2|0]]
b) Tâm $I$ là [[(1; −2; 3)|(−1; 2; −3)|(2; −4; 6)]]
c) $R^2=a^2+b^2+c^2-d=$ [[16|12|14]] nên $R=$ [[4|16|√12]]""",
  r"Ghi nhớ: $x^2+y^2+z^2-2ax-2by-2cz+d=0$ là phương trình mặt cầu khi và chỉ khi $a^2+b^2+c^2-d > 0$. Khi đó tâm $I(a;b;c)$, $R=\sqrt{a^2+b^2+c^2-d}$."),
 chon("nb", "Hoạt động 3. Phương trình nào là phương trình mặt cầu?", "Chọn câu trả lời đúng cho mỗi phương trình.",
  r"""a) $x^2+y^2+z^2+2x-4z+1=0$: [[là phương trình mặt cầu|không phải phương trình mặt cầu]]
b) $x^2+y^2+z^2-2x+2y+5=0$: [[không phải phương trình mặt cầu|là phương trình mặt cầu]]
c) $x^2+y^2+2z^2-4x=0$: [[không phải phương trình mặt cầu|là phương trình mặt cầu]]
d) $2x^2+2y^2+2z^2-8x=0$: [[là phương trình mặt cầu|không phải phương trình mặt cầu]]""",
  r"Lưu ý: hệ số của $x^2$, $y^2$, $z^2$ phải bằng nhau. Câu d) chia hai vế cho $2$ rồi mới đọc tâm."),
   chon("vk", "Hoạt động 4. Vĩ độ, kinh độ và tọa độ", r"Coi bề mặt Trái Đất là mặt cầu tâm $O$, bán kính $R$. Chọn hệ trục $Oxyz$: tia $Oz$ đi qua cực Bắc, tia $Ox$ đi qua giao điểm của xích đạo và kinh tuyến gốc, tia $Oy$ đi qua điểm thuộc xích đạo có kinh độ $90^\circ$E. Điểm $P$ có vĩ độ $\alpha^\circ$N, kinh độ $\beta^\circ$E có tọa độ $P(R\cos\alpha^\circ\cos\beta^\circ;\,R\cos\alpha^\circ\sin\beta^\circ;\,R\sin\alpha^\circ)$.",
  r"""a) Giao điểm của xích đạo và kinh tuyến gốc ($0^\circ$N, $0^\circ$E) là [[(R; 0; 0)|(0; R; 0)|(0; 0; R)]]
b) Cực Bắc có vĩ độ $90^\circ$N nên có tọa độ [[(0; 0; R)|(R; 0; 0)|(0; 0; −R)]]
c) Lấy $R=1$. Điểm $B$ ở $30^\circ$N, $60^\circ$E có cao độ bằng [[1/2|√3/2|1]], hoành độ bằng [[√3/4|3/4|1/4]]
d) Với $A(1;0;0)$ và điểm $B$ ở câu c), $\cos\widehat{AOB}=\overrightarrow{OA}\cdot\overrightarrow{OB}=$ [[√3/4|3/4|1/2]]""",
  r"Ghi nhớ: đường đi ngắn nhất trên mặt đất từ $A$ đến $B$ là cung tròn tâm $O$, dài $\dfrac{n}{180}\pi R$ với $n^\circ=\widehat{AOB}$ và $\cos\widehat{AOB}=\dfrac{\V{OA}\cdot\V{OB}}{R^2}$. Vĩ độ Nam thì lấy $\alpha$ âm, kinh độ Tây thì lấy $\beta$ âm."),
 viet("b1", "Bài 1. Viết phương trình mặt cầu", r"Viết phương trình mặt cầu $(S)$ trong mỗi trường hợp:<br>a) tâm $I(2;0;-1)$, bán kính $3$;<br>b) tâm $I(1;1;2)$ và đi qua $A(3;2;0)$;<br>c) đường kính $AB$ với $A(1;2;3)$, $B(3;4;-1)$;<br>d) tâm $I(1;2;-1)$ và tiếp xúc với $(P)$: $2x-y+2z-7=0$.",
  r"a) $(x-2)^2+y^2+(z+1)^2=9$.<br>b) $R^2=IA^2=4+1+4=9$: $(x-1)^2+(y-1)^2+(z-2)^2=9$.<br>c) Tâm $I(2;3;1)$, $R^2=IA^2=1+1+4=6$: $(x-2)^2+(y-3)^2+(z-1)^2=6$.<br>d) $R=d(I,(P))=\dfrac{|2-2-2-7|}{3}=3$: $(x-1)^2+(y-2)^2+(z+1)^2=9$.", P2),
 viet("b2", "Bài 2. Khoảng cách trên mặt đất", r"Coi Trái Đất là khối cầu bán kính $6371$ km. Dùng hệ trục ở Hoạt động 4, tính khoảng cách trên mặt đất giữa $A$ ($30^\circ$N, $0^\circ$E) và $B$ ($30^\circ$N, $90^\circ$E), làm tròn đến hàng chục kilômét.",
  r"Lấy bán kính Trái Đất làm đơn vị: $A\left(\dfrac{\sqrt3}{2};0;\dfrac12\right)$, $B\left(0;\dfrac{\sqrt3}{2};\dfrac12\right)$.<br>$\cos\widehat{AOB}=\V{OA}\cdot\V{OB}=\dfrac14$ nên $\widehat{AOB}\approx75{,}52^\circ$.<br>Khoảng cách: $\dfrac{75{,}52}{180}\pi\cdot6371\approx8400$ (km)."),
 viet("vd", "Bài 3. Vùng phủ sóng", r"Một trạm phát sóng đặt ở đỉnh cột tại $I(2;1;0{,}05)$ (đơn vị km), phủ sóng trong bán kính $3$ km.<br>a) Viết phương trình mặt cầu mô tả ranh giới vùng phủ sóng.<br>b) Nhà bạn Lan ở vị trí $L(4;3;0)$, nhà bạn Minh ở vị trí $M(4;4;0{,}05)$. Nhà bạn nào bắt được sóng?",
  r"a) $(x-2)^2+(y-1)^2+(z-0{,}05)^2=9$.<br>b) $IL=\sqrt{4+4+0{,}0025}\approx2{,}83 < 3$: nhà Lan bắt được sóng.<br>$IM=\sqrt{4+9}\approx3{,}61 > 3$: nhà Minh không bắt được sóng của trạm này.", P3),
]
BAI_TAP = [
 bo("toan12-bai17-cb", "Bài tập cơ bản", "Cơ bản", 40,
  mc=[
   C(r"Mặt cầu $(S)$: $(x-2)^2+(y+1)^2+z^2=25$ có tâm và bán kính là", ["$I(2;-1;0)$, $R=5$", "$I(-2;1;0)$, $R=5$", "$I(2;-1;0)$, $R=25$", "$I(2;1;0)$, $R=5$"], r"$y+1=y-(-1)$, $R=\sqrt{25}$."),
   C(r"Mặt cầu tâm $I(1;0;-3)$, bán kính $2$ có phương trình là", ["$(x-1)^2+y^2+(z+3)^2=4$", "$(x-1)^2+y^2+(z+3)^2=2$", "$(x+1)^2+y^2+(z-3)^2=4$", "$(x-1)^2+y^2+(z-3)^2=4$"], r"Chú ý dấu của $z+3$ và $R^2=4$.", "cau((1,0,-3),4)"),
   C(r"Mặt cầu $x^2+y^2+z^2-4x+2y-4=0$ có tâm là", ["$I(2;-1;0)$", "$I(-2;1;0)$", "$I(4;-2;0)$", "$I(2;-1;-2)$"], r"$2a=4$, $2b=-2$, $2c=0$.", "(2,-1,0)"),
   C(r"Mặt cầu $x^2+y^2+z^2-2x-4y+4z=0$ có bán kính bằng", ["$3$", "$9$", r"$\sqrt3$", "$6$"], r"$R^2=1+4+4-0=9$.", "sqrt(1+4+4)"),
   C(r"Mặt cầu tâm $O$ đi qua $A(1;2;2)$ có phương trình là", ["$x^2+y^2+z^2=9$", "$x^2+y^2+z^2=3$", "$(x-1)^2+(y-2)^2+(z-2)^2=9$", "$x^2+y^2+z^2=5$"], r"$R^2=OA^2=9$.", "cau((0,0,0),9)"),
   C(r"Mặt cầu đường kính $AB$ với $A(2;1;0)$, $B(0;3;2)$ có phương trình là", ["$(x-1)^2+(y-2)^2+(z-1)^2=3$", "$(x-1)^2+(y-2)^2+(z-1)^2=12$", r"$(x-1)^2+(y-2)^2+(z-1)^2=\sqrt3$", "$(x-2)^2+(y-4)^2+(z-2)^2=3$"], r"Tâm $I(1;2;1)$, $R^2=IA^2=1+1+1=3$.", "cau((1,2,1),3)"),
   C(r"Mặt cầu tâm $I(1;2;3)$ tiếp xúc với mặt phẳng $(Oxy)$ có bán kính bằng", ["$3$", "$1$", "$2$", r"$\sqrt{14}$"], r"$d(I,(Oxy))=|z_I|=3$.", "3"),
   C(r"Mặt cầu tâm $I(0;1;-1)$ tiếp xúc với $(P)$: $x+2y-2z+5=0$ có phương trình là", ["$x^2+(y-1)^2+(z+1)^2=9$", "$x^2+(y-1)^2+(z+1)^2=3$", "$x^2+(y+1)^2+(z-1)^2=9$", "$x^2+(y-1)^2+(z+1)^2=81$"], r"$R=\dfrac{|2+2+5|}{3}=3$.", "cau((0,1,-1),kc((0,1,-1),(1,2,-2,5))**2)"),
   C(r"Phương trình nào sau đây là phương trình mặt cầu?", ["$x^2+y^2+z^2-2x+4z-3=0$", "$x^2+y^2+z^2+2x+2=0$", "$x^2+y^2-z^2-2x=0$", "$x^2+y^2+z^2-2xy-1=0$"], r"$1+0+4+3=8 > 0$. Phương trình $x^2+y^2+z^2+2x+2=0$ có $1-2 < 0$; hai phương trình còn lại sai dạng."),
   C(r"Cho $(S)$: $x^2+y^2+z^2=16$. Điểm nào nằm ngoài mặt cầu?", ["$M(3;2;2)$", "$N(0;0;4)$", "$P(1;2;3)$", "$Q(-2;2;2)$"], r"$9+4+4=17 > 16$.", "17>16 and 14<16 and 12<16"),
   C(r"Mặt cầu $(x-1)^2+(y-1)^2+(z-1)^2=3$ đi qua điểm nào?", ["$O(0;0;0)$", "$A(1;1;1)$", "$B(3;1;1)$", "$D(1;0;0)$"], r"$1+1+1=3$.", "(0,0,0)"),
   C(r"Diện tích mặt cầu $(x+2)^2+y^2+(z-5)^2=9$ bằng", [r"$36\pi$", r"$9\pi$", r"$12\pi$", r"$324\pi$"], r"$R=3$, $S=4\pi R^2=36\pi$.", "4*pi*9"),
  ],
  tf=[
   D(r"Cho mặt cầu $(S)$: $x^2+y^2+z^2+2x-6y+1=0$.",
     T(r"Tâm của $(S)$ là $I(-1;3;0)$.", True, r"$2a=-2$, $2b=6$, $c=0$."),
     T(r"Bán kính của $(S)$ bằng $3$.", True, r"$R^2=1+9-1=9$.", "1+9-1==9"),
     T(r"Gốc tọa độ nằm trong mặt cầu.", False, r"$IO=\sqrt{10} > 3$.", "sqrt(10)<3"),
     T(r"$(S)$ tiếp xúc với mặt phẳng $(Oxz)$.", True, r"$d(I,(Oxz))=|3|=3=R$.")),
   D(r"Cho $A(0;0;2)$, $B(4;0;0)$ và mặt cầu $(S)$ đường kính $AB$.",
     T(r"Tâm $I(2;0;1)$.", True, r"Trung điểm của $AB$."),
     T(r"Bán kính bằng $2\sqrt5$.", False, r"$AB=2\sqrt5$ là đường kính, $R=\sqrt5$.", "dai((4,0,-2))/2==2*sqrt(5)"),
     T(r"$(S)$ đi qua gốc tọa độ.", True, r"$OI=\sqrt5=R$.", "dai((2,0,1))==sqrt(5)"),
     T(r"Với mọi điểm $M$ thuộc $(S)$, $M$ khác $A$ và $B$, ta có $\V{MA}\cdot\V{MB}=0$.", True, r"Góc $\widehat{AMB}$ chắn đường kính nên là góc vuông.")),
  ],
  sa=[
   S(r"Tính bán kính mặt cầu $x^2+y^2+z^2-8x+2y-2z-7=0$.", 5, r"$R^2=16+1+1+7=25$.", "sqrt(16+1+1+7)"),
   S(r"Mặt cầu tâm $I(2;-1;4)$ đi qua $A(2;2;0)$ có bán kính bằng bao nhiêu?", 5, r"$\sqrt{0+9+16}=5$.", "dai((0,3,-4))"),
   S(r"Mặt cầu $(x-a)^2+(y-b)^2+(z-c)^2=R^2$ có đường kính $AB$ với $A(1;5;-2)$, $B(3;-1;4)$. Tính $a+b+c+R^2$.", 24, r"$I(2;2;1)$, $R^2=1+9+9=19$. Tổng $5+19=24$.", "2+2+1+1+9+9"),
   S(r"Cho $(S)$: $x^2+y^2+z^2-2x+my-4=0$. Biết tâm của $(S)$ có tung độ bằng $3$. Tìm $m$.", -6, r"$-\dfrac m2=3\Leftrightarrow m=-6$.", "-6"),
  ],
  es=[
   L(r"Tìm tâm và bán kính của mỗi mặt cầu:<br>a) $(x+3)^2+(y-4)^2+(z-1)^2=49$;<br>b) $x^2+y^2+z^2-6x+4y-2z+5=0$;<br>c) $2x^2+2y^2+2z^2-4x+8z-6=0$.", r"a) $I(-3;4;1)$, $R=7$.<br>b) $I(3;-2;1)$, $R=\sqrt{9+4+1-5}=3$.<br>c) Chia hai vế cho $2$: $x^2+y^2+z^2-2x+4z-3=0$; $I(1;0;-2)$, $R=\sqrt{1+4+3}=2\sqrt2$.", "[9+4+1-5==9, 1+4+3==8]"),
   L(r"Viết phương trình mặt cầu có tâm $I$ thuộc trục $Oz$ và đi qua hai điểm $A(1;2;0)$, $B(2;0;3)$.", r"$I(0;0;c)$: $IA^2=5+c^2$, $IB^2=4+(c-3)^2$. $5+c^2=13-6c+c^2\Rightarrow c=\dfrac43$.<br>$R^2=5+\dfrac{16}{9}=\dfrac{61}{9}$. Phương trình: $x^2+y^2+\left(z-\dfrac43\right)^2=\dfrac{61}{9}$.", "5+R(16,9)==4+(R(4,3)-3)**2"),
   L(r"Tìm $m$ để $x^2+y^2+z^2-2mx+4y+2z+6=0$ là phương trình mặt cầu.", r"$a=m$, $b=-2$, $c=-1$, $d=6$: $m^2+4+1-6 > 0\Leftrightarrow m^2 > 1\Leftrightarrow m < -1$ hoặc $m > 1$."),
  ]),
 bo("toan12-bai17-lt", "Bài tập luyện thêm", "Vừa", 45,
  mc=[
   C(r"Mặt cầu đi qua bốn điểm $O(0;0;0)$, $A(2;0;0)$, $B(0;4;0)$, $C(0;0;6)$ có tâm là", ["$(1;2;3)$", "$(2;4;6)$", r"$\left(\dfrac23;\dfrac43;2\right)$", "$(1;2;0)$"], r"Tâm cách đều $O$ và $A$ nên $x=1$; tương tự $y=2$, $z=3$.", "(1,2,3)"),
   C(r"Mặt cầu $(S)$: $(x-1)^2+(y-2)^2+(z-2)^2=9$ và mặt phẳng $(P)$: $2x-y-2z+1=0$. Khoảng cách từ tâm của $(S)$ đến $(P)$ bằng", ["$1$", "$3$", r"$\dfrac13$", "$2$"], r"$\dfrac{|2-2-4+1|}{3}=1$.", "kc((1,2,2),(2,-1,-2,1))"),
   C(r"Mặt phẳng cách tâm mặt cầu bán kính $5$ một khoảng bằng $3$ thì cắt mặt cầu theo đường tròn có bán kính", ["$4$", "$2$", "$8$", r"$\sqrt{34}$"], r"$r=\sqrt{R^2-d^2}=\sqrt{25-9}=4$.", "sqrt(25-9)"),
   C(r"Lấy bán kính Trái Đất làm đơn vị, tia $Oz$ đi qua cực Bắc, tia $Ox$ đi qua giao điểm của xích đạo và kinh tuyến gốc. Điểm ở vĩ độ $30^\circ$S trên kinh tuyến gốc có tọa độ là", [r"$\left(\dfrac{\sqrt3}{2};0;-\dfrac12\right)$", r"$\left(\dfrac{\sqrt3}{2};0;\dfrac12\right)$", r"$\left(\dfrac12;0;-\dfrac{\sqrt3}{2}\right)$", r"$\left(0;\dfrac{\sqrt3}{2};-\dfrac12\right)$"], r"Vĩ độ Nam nên $\alpha=-30$, kinh độ $\beta=0$: $(\cos(-30^\circ);0;\sin(-30^\circ))$.", "(cos(-pi/6),0,sin(-pi/6))"),
   C(r"Có bao nhiêu số nguyên $m$ để $x^2+y^2+z^2+2x-2y+m=0$ là phương trình mặt cầu có bán kính lớn hơn $1$ và $m\ge-3$?", ["$4$", "$5$", "$3$", "$6$"], r"$R^2=2-m > 1\Leftrightarrow m < 1$. Kết hợp $m\ge-3$: $m\in\{-3;-2;-1;0\}$.", "len([i for i in range(-3,50) if 2-i>1])"),
   C(r"Mặt cầu tâm $I(3;4;5)$ tiếp xúc với trục $Oz$ có bán kính bằng", ["$5$", "$3$", "$4$", r"$5\sqrt2$"], r"Hình chiếu của $I$ trên $Oz$ là $(0;0;5)$, khoảng cách $\sqrt{9+16}=5$.", "dai((3,4,0))"),
   C(r"Coi Trái Đất là khối cầu tâm $O$, bán kính $6371$ km. Hai địa điểm $A$, $B$ có $\widehat{AOB}=45^\circ$. Khoảng cách trên mặt đất giữa $A$ và $B$ xấp xỉ", [r"$5004$ km", r"$6371$ km", r"$2502$ km", r"$10008$ km"], r"Độ dài cung: $\dfrac{45}{180}\pi\cdot6371\approx5004$ (km).", "round(float(pi*6371/4))"),
   C(r"Mặt cầu có tâm thuộc trục $Ox$ và đi qua hai điểm $A(1;2;0)$, $B(3;0;0)$ có tâm là", ["$(1;0;0)$", "$(2;0;0)$", "$(3;0;0)$", "$(-1;0;0)$"], r"$I(a;0;0)$: $(a-1)^2+4=(a-3)^2\Leftrightarrow4a=4\Leftrightarrow a=1$.", "(solve((a-1)**2+4-(a-3)**2,a)[0],0,0)"),
  ],
  tf=[
   D(r"Coi Trái Đất là khối cầu tâm $O$, bán kính $R=6371$ km; tia $Ox$ đi qua điểm $A$ ($0^\circ$N, $0^\circ$E), tia $Oy$ đi qua điểm $B$ ($0^\circ$N, $90^\circ$E), tia $Oz$ đi qua cực Bắc $C$.",
     T(r"Bề mặt Trái Đất có phương trình $x^2+y^2+z^2=6371^2$.", True, r"Tâm là gốc tọa độ, bán kính $6371$."),
     T(r"Điểm $B$ có tọa độ $(0;6371;0)$.", True, r"$B$ thuộc tia $Oy$ và $OB=R$."),
     T(r"Góc $\widehat{AOC}$ bằng $60^\circ$.", False, r"$\V{OA}\cdot\V{OC}=0$ nên góc bằng $90^\circ$."),
     T(r"Khoảng cách trên mặt đất từ $A$ đến $B$ xấp xỉ $10\,008$ km.", True, r"Một phần tư đường tròn lớn: $\dfrac{90}{180}\pi\cdot6371\approx10\,008$ (km).", "round(float(pi*6371/2))==10008")),
   D(r"Cho $d$: $\TS{t}{0}{1}$ và mặt cầu $(S)$: $(x-2)^2+y^2+(z-1)^2=9$.",
     T(r"$d$ đi qua tâm của $(S)$.", True, r"Với $t=2$ được $(2;0;1)$."),
     T(r"$d$ cắt $(S)$ tại hai điểm.", True, r"$(t-2)^2=9\Leftrightarrow t=5$ hoặc $t=-1$."),
     T(r"Khoảng cách giữa hai giao điểm bằng $3$.", False, r"Bằng đường kính, tức là $6$."),
     T(r"Một trong hai giao điểm là $(-1;0;1)$.", True, r"Ứng với $t=-1$.")),
  ],
  sa=[
   S(r"Hai địa điểm cùng nằm trên kinh tuyến $105^\circ$E, có vĩ độ $10^\circ$N và $21^\circ$N. Coi Trái Đất là khối cầu bán kính $6371$ km. Khoảng cách trên mặt đất giữa hai địa điểm đó là bao nhiêu kilômét (làm tròn đến hàng đơn vị)?", 1223, r"Cùng kinh tuyến nên góc ở tâm là $21^\circ-10^\circ=11^\circ$. Khoảng cách $\dfrac{11}{180}\pi\cdot6371\approx1223$ (km).", "round(float(pi*6371*11/180))", "km"),
   S(r"Cho $(S)$: $x^2+y^2+z^2=4$ và $A(3;4;12)$. Khoảng cách ngắn nhất từ $A$ đến một điểm của $(S)$ bằng bao nhiêu?", 11, r"$OA=13$, khoảng cách ngắn nhất $13-2=11$.", "dai((3,4,12))-2"),
   S(r"Tìm số dương $m$ để $(P)$: $x+2y+2z+m=0$ tiếp xúc với $(S)$: $(x-1)^2+(y-1)^2+(z-1)^2=16$.", 7, r"$\dfrac{|5+m|}{3}=4\Leftrightarrow m=7$ hoặc $m=-17$. Chọn $m=7$.", "[i for i in range(1,50) if kc((1,1,1),(1,2,2,i))==4][0]"),
  ],
  es=[
   L(r"Cho mặt cầu $(S)$: $x^2+y^2+z^2-2x+6y-4z-11=0$.<br>a) Tìm tâm $I$ và bán kính của $(S)$.<br>b) Điểm $M(1;3;2)$ nằm trong, nằm trên hay nằm ngoài $(S)$?<br>c) Viết phương trình mặt cầu có cùng tâm với $(S)$ và đi qua $B(3;-2;4)$.", r"a) $I(1;-3;2)$, $R=\sqrt{1+9+4+11}=5$.<br>b) $IM=6 > 5$ nên $M$ nằm ngoài $(S)$.<br>c) $IB=\sqrt{4+1+4}=3$. Phương trình: $(x-1)^2+(y+3)^2+(z-2)^2=9$."),
   L(r"Coi Trái Đất là khối cầu tâm $O$, bán kính $6371$ km. Thành phố $A$ ở vị trí $21^\circ$N, $106^\circ$E; thành phố $B$ ở vị trí $36^\circ$N, $140^\circ$E. Tính khoảng cách trên mặt đất giữa hai thành phố (làm tròn đến hàng chục kilômét).", r"Lấy bán kính Trái Đất làm đơn vị, tọa độ $(\cos\alpha\cos\beta;\cos\alpha\sin\beta;\sin\alpha)$:<br>$A(-0{,}2573;0{,}8974;0{,}3584)$, $B(-0{,}6197;0{,}5200;0{,}5878)$.<br>$\cos\widehat{AOB}=\V{OA}\cdot\V{OB}\approx0{,}8368$ nên $\widehat{AOB}\approx33{,}2^\circ$.<br>Khoảng cách: $\dfrac{33{,}2}{180}\pi\cdot6371\approx3690$ (km)."),
  ]),
 bo("toan12-bai17-vd", "Bài tập vận dụng", "Nâng cao", 45,
  mc=[
   C(r"Lấy bán kính Trái Đất làm đơn vị, tia $Oz$ đi qua cực Bắc, tia $Ox$ đi qua điểm ($0^\circ$N, $0^\circ$E), tia $Oy$ đi qua điểm ($0^\circ$N, $90^\circ$E). Điểm $P\left(\dfrac12;\dfrac{\sqrt3}{2};0\right)$ ở vị trí nào?", [r"$0^\circ$N, $60^\circ$E", r"$0^\circ$N, $30^\circ$E", r"$60^\circ$N, $0^\circ$E", r"$30^\circ$N, $90^\circ$E"], r"Cao độ bằng $0$ nên $P$ thuộc xích đạo. $\cos\beta^\circ=\dfrac12$, $\sin\beta^\circ=\dfrac{\sqrt3}{2}$ nên $\beta=60$."),
   C(r"Trái Đất được coi là khối cầu bán kính $6400$ km, tâm là gốc tọa độ. Một vệ tinh ở vị trí cách tâm $26\,600$ km. Khoảng cách ngắn nhất từ vệ tinh đến mặt đất là", [r"$20\,200$ km", r"$26\,600$ km", r"$33\,000$ km", r"$19\,800$ km"], r"$26\,600-6400=20\,200$ (km).", "26600-6400==20200"),
   C(r"Một bồn chứa hình cầu đặt trên giá đỡ có phương trình $(x-2)^2+(y-2)^2+(z-5)^2=9$ (đơn vị mét, mặt đất là $(Oxy)$). Điểm thấp nhất của bồn cách mặt đất", ["$2$ m", "$5$ m", "$3$ m", "$8$ m"], r"Tâm ở độ cao $5$ m, bán kính $3$ m nên điểm thấp nhất ở độ cao $5-3=2$ (m).", "5-sqrt(9)"),
   C(r"Cho $(S)$: $x^2+y^2+z^2=1$ và $(P)$: $x+2y+2z-9=0$. Khoảng cách ngắn nhất giữa điểm $M\in(S)$ và điểm $N\in(P)$ bằng", ["$2$", "$3$", "$1$", "$4$"], r"$d(O,(P))=3$, $3-1=2$.", "kc((0,0,0),(1,2,2,-9))-1"),
  ],
  tf=[
   D(r"Một quả bóng hình cầu bán kính $1$ dm nằm trong góc phòng, tiếp xúc với sàn $(Oxy)$ và hai bức tường $(Oxz)$, $(Oyz)$ (đơn vị dm, quả bóng ở góc có ba tọa độ dương).",
     T(r"Tâm quả bóng là $I(1;1;1)$.", True, r"Khoảng cách từ tâm đến ba mặt phẳng tọa độ đều bằng $1$."),
     T(r"Phương trình mặt cầu là $x^2+y^2+z^2-2x-2y-2z+2=0$.", True, r"$(x-1)^2+(y-1)^2+(z-1)^2=1$ khai triển ra.", "pt(x**2+y**2+z**2-2*x-2*y-2*z+2)==cau((1,1,1),1)"),
     T(r"Khoảng cách từ góc phòng $O$ đến điểm gần nhất của quả bóng là $\sqrt3$ dm.", False, r"Là $OI-R=\sqrt3-1$ (dm)."),
     T(r"Một quả bóng khác bán kính $2$ dm cũng đặt tiếp xúc với sàn và hai tường như vậy thì có tâm $(2;2;2)$.", True, r"Tương tự.")),
   D(r"Một flycam có điều khiển đặt tại $I(0;0;1)$ (đơn vị trăm mét), tầm điều khiển tối đa $R=5$. Flycam bay thẳng theo đường $d$: $\TS{3}{t}{1}$.",
     T(r"Vùng điều khiển được giới hạn bởi mặt cầu $x^2+y^2+(z-1)^2=25$.", True, r"Tâm $I$, bán kính $5$."),
     T(r"Khoảng cách từ $I$ đến $d$ bằng $3$.", True, r"Hình chiếu của $I$ trên $d$ là $(3;0;1)$."),
     T(r"Flycam mất kết nối khi $|t| > 4$.", True, r"$9+t^2 > 25\Leftrightarrow|t| > 4$."),
     T(r"Đoạn đường bay trong vùng điều khiển dài $400$ m.", False, r"Từ $t=-4$ đến $t=4$ dài $8$ đơn vị, tức là $800$ m.")),
  ],
  sa=[
   S(r"Trên mặt phẳng nằm ngang $(Oxy)$ có hai quả cầu tiếp xúc với mặt phẳng và tiếp xúc ngoài với nhau, bán kính $4$ cm và $9$ cm. Khoảng cách giữa hai điểm tiếp xúc với mặt phẳng bằng bao nhiêu cm?", 12, r"Hai tâm $(0;0;4)$ và $(a;0;9)$: $a^2+25=13^2\Rightarrow a=12$.", "sqrt(13**2-5**2)", "cm"),
   S(r"Một bồn chứa hình cầu có phương trình $(x-3)^2+(y-3)^2+(z-3)^2=9$ (đơn vị mét). Mặt nước là mặt phẳng $z=4$. Diện tích mặt nước bằng $a\pi$ (m²). Tìm $a$.", 8, r"$d=1$, $r^2=9-1=8$, diện tích $8\pi$.", "9-1"),
   S(r"Coi Trái Đất là khối cầu bán kính $6371$ km. Tính khoảng cách trên mặt đất giữa $A$ ($45^\circ$N, $0^\circ$E) và $B$ ($45^\circ$N, $90^\circ$E), làm tròn đến kilômét.", 6672, r"Lấy bán kính làm đơn vị: $A\left(\dfrac{\sqrt2}{2};0;\dfrac{\sqrt2}{2}\right)$, $B\left(0;\dfrac{\sqrt2}{2};\dfrac{\sqrt2}{2}\right)$. $\cos\widehat{AOB}=\dfrac12$ nên $\widehat{AOB}=60^\circ$. Khoảng cách $\dfrac{60}{180}\pi\cdot6371\approx6672$ (km).", "round(float(acos(vh((sqrt(2)/2,0,sqrt(2)/2),(0,sqrt(2)/2,sqrt(2)/2)))*6371))", "km"),
  ],
  es=[
   L(r"Trong hệ thống định vị, khoảng cách từ một thiết bị $M$ đến bốn vệ tinh giúp xác định vị trí của $M$. Với mô hình đơn giản: $A(0;0;0)$, $B(4;0;0)$, $C(0;4;0)$, $D(0;0;4)$, biết $MA=3$, $MB=3$, $MC=\sqrt{17}$, $MD=3$. Tìm tọa độ của $M$.", r"$MA^2=x^2+y^2+z^2=9$; $MB^2=MA^2-8x+16=9\Rightarrow x=2$.<br>$MC^2=9-8y+16=17\Rightarrow y=1$; $MD^2=9-8z+16=9\Rightarrow z=2$.<br>Thử lại: $4+1+4=9$ (đúng). Vậy $M(2;1;2)$.", "[dai((2,1,2))==3, dai((-2,1,2))==3, dai((2,-3,2))==sqrt(17), dai((2,1,-2))==3]"),
   L(r"Cho $(S)$: $(x-1)^2+(y-1)^2+(z-1)^2=12$ và $(P)$: $x+y+z-9=0$.<br>a) Chứng minh $(P)$ tiếp xúc với $(S)$ và tìm hình chiếu $H$ của tâm $I$ trên $(P)$.<br>b) Tìm điểm $M\in(S)$ có khoảng cách đến $(P)$ lớn nhất.", r"a) $d(I,(P))=\dfrac{6}{\sqrt3}=2\sqrt3=R$ nên $(P)$ tiếp xúc với $(S)$. $H(1+t;1+t;1+t)$: $3+3t=9\Rightarrow t=2$, $H(3;3;3)$.<br>b) $M$ đối xứng với $H$ qua $I$: $M(-1;-1;-1)$, khoảng cách lớn nhất bằng $2R=4\sqrt3$.", "[kc((1,1,1),(1,1,1,-9))==2*sqrt(3), kc((-1,-1,-1),(1,1,1,-9))==4*sqrt(3)]"),
  ]),
]
