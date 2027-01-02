# Toan 12 (KNTT) - Bai 8. Bieu thuc toa do cua cac phep toan vecto: phieu hoc tap + bai tap
KEY = "toan12-bai8"

# ---------- PHIEU HOC TAP ----------
PHIEU = [
 dict(phan="I. Hình thành kiến thức", id="ct", loai="chon", ten="Hoạt động 1. Các công thức tọa độ",
      de=r"Trong không gian $Oxyz$, cho $\vec a=(x;y;z)$, $\vec b=(x';y';z')$, số thực $k$ và hai điểm $A(x_A;y_A;z_A)$, $B(x_B;y_B;z_B)$. Chọn công thức thích hợp cho mỗi chỗ trống.",
      html=r"<p>a) $\vec a+\vec b=$ {0}</p><p>b) $\vec a-\vec b=$ {1}</p><p>c) $k\vec a=$ {2}</p><p>d) $\vec a\cdot\vec b=$ {3}</p><p>e) $|\vec a|$ bằng căn bậc hai của {4}</p>"
           r"<p>g) $\vec a\perp\vec b$ khi và chỉ khi {5}</p><p>h) $\overrightarrow{AB}$ có hoành độ bằng {6}</p><p>i) Trung điểm $M$ của đoạn $AB$ có hoành độ bằng {7}</p>",
      dap=["(x + x′; y + y′; z + z′)", "(x − x′; y − y′; z − z′)", "(kx; ky; kz)", "xx′ + yy′ + zz′", "x² + y² + z²", "xx′ + yy′ + zz′ = 0", "xB − xA", "(xA + xB)/2"],
      ngan=[["(x − x′; y − y′; z − z′)", "(x + x′; y + y′; z + z′)", "(xx′; yy′; zz′)"], ["(x − x′; y − y′; z − z′)", "(x′ − x; y′ − y; z′ − z)", "(x + x′; y + y′; z + z′)"], ["(kx; y; z)", "(kx; ky; kz)", "(k + x; k + y; k + z)"],
            ["(xx′; yy′; zz′)", "xx′ + yy′ + zz′", "(x + x′)(y + y′)(z + z′)"], ["x + y + z", "x² + y² + z²", "(x + y + z)²"], ["xx′ + yy′ + zz′ = 1", "x = x′, y = y′, z = z′", "xx′ + yy′ + zz′ = 0"], ["xA − xB", "xB − xA", "xA + xB"], ["(xB − xA)/2", "(xA + xB)/2", "xA + xB"]],
      ghi=r"Ghi nhớ: tọa độ của $\overrightarrow{AB}$ là tọa độ điểm cuối trừ tọa độ điểm đầu. Độ dài đoạn thẳng $AB$ là $AB=\sqrt{(x_B-x_A)^2+(y_B-y_A)^2+(z_B-z_A)^2}$."),
 dict(id="bg", loai="chon", ten="Hoạt động 2. Áp dụng công thức", de=r"Cho $\vec a=(2;-1;3)$ và $\vec b=(1;2;-2)$. Em tính ra nháp rồi chọn kết quả.",
      html=r"<p>a) $\vec a+\vec b=$ {0}</p><p>b) $\vec a-\vec b=$ {1}</p><p>c) $3\vec a=$ {2}</p><p>d) $2\vec a-\vec b=$ {3}</p><p>e) $\vec a\cdot\vec b=$ {4}</p><p>g) $|\vec a|=$ {5}</p>",
      dap=["(3; 1; 1)", "(1; −3; 5)", "(6; −3; 9)", "(3; −4; 8)", "−6", "√14"],
      ngan=[["(3; 1; 1)", "(3; −3; 1)", "(3; 1; 5)"], ["(1; 1; 1)", "(1; −3; 1)", "(1; −3; 5)"], ["(6; −1; 3)", "(6; −3; 9)", "(5; 2; 6)"], ["(3; −4; 8)", "(3; 0; 4)", "(5; −4; 8)"], ["6", "10", "−6"], ["14", "√14", "√12"]]),
 dict(phan="II. Luyện tập", id="b1", loai="viet", o=True, ten="Bài 1. Tọa độ điểm và vectơ",
      de=r"Trong không gian $Oxyz$, cho ba điểm $A(1;2;-1)$, $B(3;0;1)$, $C(2;-1;4)$.<br>a) Tìm tọa độ của vectơ $\overrightarrow{AB}$ và tính độ dài đoạn thẳng $AB$.<br>b) Tìm tọa độ trung điểm $M$ của $BC$ và trọng tâm $G$ của tam giác $ABC$.<br>c) Tìm tọa độ điểm $D$ sao cho $ABCD$ là hình bình hành.",
      mau=r"a) $\overrightarrow{AB}=(2;-2;2)$, $AB=\sqrt{2^2+(-2)^2+2^2}=\sqrt{12}=2\sqrt3$.<br>b) $M\left(\dfrac{3+2}{2};\dfrac{0-1}{2};\dfrac{1+4}{2}\right)=\left(\dfrac52;-\dfrac12;\dfrac52\right)$; $G\left(\dfrac{1+3+2}{3};\dfrac{2+0-1}{3};\dfrac{-1+1+4}{3}\right)=\left(2;\dfrac13;\dfrac43\right)$.<br>"
          r"c) $ABCD$ là hình bình hành khi $\overrightarrow{AD}=\overrightarrow{BC}=(-1;-1;3)$, suy ra $D(0;1;2)$. ($\overrightarrow{AB}=(2;-2;2)$ và $\overrightarrow{AC}=(1;-3;5)$ không cùng phương nên $A$, $B$, $C$ không thẳng hàng, thỏa mãn.)"),
 dict(id="b2", loai="viet", o=True, ten="Bài 2. Tích vô hướng và góc",
      de=r"Cho hai vectơ $\vec u=(2;-1;1)$ và $\vec v=(1;1;2)$.<br>a) Tính $\vec u\cdot\vec v$, $\cos(\vec u,\vec v)$ và suy ra góc $(\vec u,\vec v)$.<br>b) Tìm $m$ để vectơ $\vec w=(m;2;m-1)$ vuông góc với vectơ $\vec u$.",
      mau=r"a) $\vec u\cdot\vec v=2\cdot1+(-1)\cdot1+1\cdot2=3$; $|\vec u|=|\vec v|=\sqrt6$; $\cos(\vec u,\vec v)=\dfrac{3}{\sqrt6\cdot\sqrt6}=\dfrac12$ nên $(\vec u,\vec v)=60^\circ$.<br>b) $\vec w\perp\vec u\Leftrightarrow 2m-1\cdot2+1\cdot(m-1)=0\Leftrightarrow3m-3=0\Leftrightarrow m=1$."),
 dict(phan="III. Vận dụng", id="vd", loai="viet", o=True, ten="Bài 3. Đường bay của drone",
      de=r"Chọn hệ trục $Oxyz$ có gốc $O$ đặt tại trạm điều khiển, đơn vị trên mỗi trục là mét. Một drone giao hàng bay thẳng với tốc độ không đổi $7$ m/s từ điểm $A(20;10;30)$ đến điểm $B(80;130;70)$.<br>a) Tính quãng đường $AB$ mà drone đã bay.<br>b) Tính thời gian $t$ (giây) drone bay từ $A$ đến $B$.<br>c) Tìm tọa độ vị trí $P$ của drone sau $5$ giây kể từ khi rời $A$.",
      mau=r"a) $\overrightarrow{AB}=(60;120;40)$, $AB=\sqrt{60^2+120^2+40^2}=\sqrt{19\,600}=140$ (m).<br>b) $t=\dfrac{140}{7}=20$ (giây).<br>c) Sau 5 giây drone đi được $\dfrac5{20}=\dfrac14$ quãng đường nên $\overrightarrow{AP}=\dfrac14\overrightarrow{AB}=(15;30;10)$. Vậy $P(35;40;40)$."),
]

# ---------- BAI TAP ----------
BAI_TAP = [
 dict(id="toan12-bai8-bt", subj="toan", title="Bài tập tự luận", level="Vừa", time=60, note="10 câu tự luận — có lời giải từng câu", mc=[], tf=[], es=[
   dict(q=r"Trong không gian $Oxyz$, cho $\vec a=(3;-1;2)$ và $\vec b=(-1;4;0)$. Tìm tọa độ của các vectơ $\vec a+\vec b$, $\vec a-\vec b$, $-2\vec a$ và $3\vec a+2\vec b$.",
        e=r"$\vec a+\vec b=(2;3;2)$; $\vec a-\vec b=(4;-5;2)$; $-2\vec a=(-6;2;-4)$;<br>$3\vec a+2\vec b=(9;-3;6)+(-2;8;0)=(7;5;6)$."),
   dict(q=r"Trong không gian $Oxyz$, cho hai điểm $A(2;-3;1)$ và $B(4;1;-5)$. Tìm tọa độ vectơ $\overrightarrow{AB}$, tọa độ trung điểm $I$ của đoạn thẳng $AB$ và tính độ dài đoạn thẳng $AB$ (làm tròn đến hàng phần trăm).",
        e=r"$\overrightarrow{AB}=(4-2;1+3;-5-1)=(2;4;-6)$; $I\left(\dfrac{2+4}{2};\dfrac{-3+1}{2};\dfrac{1-5}{2}\right)=(3;-1;-2)$;<br>$AB=\sqrt{2^2+4^2+(-6)^2}=\sqrt{56}=2\sqrt{14}\approx7{,}48$."),
   dict(q=r"Trong không gian $Oxyz$, cho ba điểm $A(1;2;3)$, $B(3;0;-1)$ và $C(x;y;-5)$. Tìm $x$, $y$ để ba điểm $A$, $B$, $C$ thẳng hàng.",
        e=r"$\overrightarrow{AB}=(2;-2;-4)$, $\overrightarrow{AC}=(x-1;y-2;-8)$. $A$, $B$, $C$ thẳng hàng $\Leftrightarrow\overrightarrow{AC}=k\overrightarrow{AB}$.<br>Từ thành phần thứ ba: $-8=-4k\Rightarrow k=2$. Suy ra $x-1=4\Rightarrow x=5$; $y-2=-4\Rightarrow y=-2$.<br><b>Đáp số:</b> $x=5$, $y=-2$."),
   dict(q=r"Trong không gian $Oxyz$, cho hình hộp $ABCD.A'B'C'D'$ có $A(1;0;1)$, $B(2;1;2)$, $D(1;-1;1)$ và $C'(4;5;-5)$. Tìm tọa độ các đỉnh $C$ và $A'$ của hình hộp.",
        e=r"$ABCD$ là hình bình hành nên $\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{AD}=(1;1;1)+(0;-1;0)=(1;0;1)\Rightarrow C(2;0;2)$.<br>$ACC'A'$ là hình bình hành nên $\overrightarrow{AA'}=\overrightarrow{CC'}=(2;5;-7)\Rightarrow A'(3;5;-6)$."),
   dict(q=r"Trong không gian $Oxyz$, cho $\vec u=(1;-2;2)$ và $\vec v=(3;0;-4)$. Tính $\vec u\cdot\vec v$, $|\vec u|$, $|\vec v|$ và $\cos(\vec u,\vec v)$. Góc giữa hai vectơ $\vec u$, $\vec v$ là góc nhọn hay góc tù?",
        e=r"$\vec u\cdot\vec v=1\cdot3+(-2)\cdot0+2\cdot(-4)=-5$; $|\vec u|=\sqrt{1+4+4}=3$; $|\vec v|=\sqrt{9+0+16}=5$.<br>$\cos(\vec u,\vec v)=\dfrac{-5}{3\cdot5}=-\dfrac13\lt0$ nên góc giữa $\vec u$ và $\vec v$ là <b>góc tù</b> ($\approx109^\circ$)."),
   dict(q=r"Trong không gian $Oxyz$, tìm các giá trị của tham số $m$ để:<br>a) hai vectơ $\vec a=(m;1;-2)$ và $\vec b=(2;m+3;1)$ vuông góc với nhau;<br>b) vectơ $\vec c=(m;-2;m+1)$ có độ dài bằng $3$.",
        e=r"a) $\vec a\perp\vec b\Leftrightarrow2m+(m+3)-2=0\Leftrightarrow3m+1=0\Leftrightarrow m=-\dfrac13$.<br>b) $|\vec c|=3\Leftrightarrow m^2+4+(m+1)^2=9\Leftrightarrow2m^2+2m-4=0\Leftrightarrow m^2+m-2=0\Leftrightarrow m=1$ hoặc $m=-2$."),
   dict(q=r"Trong không gian $Oxyz$, cho tam giác $ABC$ có $A(1;0;1)$, $B(2;1;3)$, $C(0;2;2)$.<br>a) Tính độ dài các cạnh $AB$, $AC$, $BC$. Tam giác $ABC$ là tam giác gì?<br>b) Tính $\overrightarrow{AB}\cdot\overrightarrow{AC}$ và số đo góc $\widehat{BAC}$.<br>c) Tính diện tích tam giác $ABC$.",
        e=r"$\overrightarrow{AB}=(1;1;2)$, $\overrightarrow{AC}=(-1;2;1)$, $\overrightarrow{BC}=(-2;1;-1)$.<br>a) $AB=AC=BC=\sqrt6$ nên tam giác $ABC$ <b>đều</b>.<br>b) $\overrightarrow{AB}\cdot\overrightarrow{AC}=-1+2+2=3$; $\cos\widehat{BAC}=\dfrac{3}{\sqrt6\cdot\sqrt6}=\dfrac12\Rightarrow\widehat{BAC}=60^\circ$.<br>c) $S=\dfrac12AB\cdot AC\cdot\sin60^\circ=\dfrac12\cdot6\cdot\dfrac{\sqrt3}{2}=\dfrac{3\sqrt3}{2}\approx2{,}60$ (đvdt)."),
   dict(q=r"Trong không gian $Oxyz$, cho hai điểm $A(1;2;-1)$ và $B(3;-2;3)$.<br>a) Tìm tọa độ điểm $M$ thuộc trục $Oz$ sao cho $MA=MB$.<br>b) Tìm tọa độ điểm $N$ thuộc trục $Ox$ sao cho tam giác $NAB$ vuông tại $N$.",
        e=r"a) $M(0;0;z)$. $MA^2=MB^2\Leftrightarrow1+4+(z+1)^2=9+4+(z-3)^2\Leftrightarrow2z+6=-6z+22\Leftrightarrow z=2$. Vậy $M(0;0;2)$.<br>b) $N(x;0;0)$, $\overrightarrow{NA}=(1-x;2;-1)$, $\overrightarrow{NB}=(3-x;-2;3)$. Tam giác vuông tại $N\Leftrightarrow\overrightarrow{NA}\cdot\overrightarrow{NB}=0$<br>$\Leftrightarrow(1-x)(3-x)-4-3=0\Leftrightarrow x^2-4x-4=0\Leftrightarrow x=2\pm2\sqrt2$.<br>Vậy $N(2+2\sqrt2;0;0)$ hoặc $N(2-2\sqrt2;0;0)$."),
   dict(q=r"Trong không gian $Oxyz$, ba lực $\vec{F_1}=(2;-1;3)$, $\vec{F_2}=(3;2;-4)$, $\vec{F_3}=(1;2;3)$ (đơn vị: N) cùng tác dụng vào một vật.<br>a) Tìm tọa độ hợp lực $\vec F=\vec{F_1}+\vec{F_2}+\vec{F_3}$ và tính độ lớn của $\vec F$.<br>b) Cần tác dụng thêm lực $\vec{F_4}$ như thế nào để vật ở trạng thái cân bằng (tổng các lực bằng $\vec0$)?<br>c) Dưới tác dụng của hợp lực $\vec F$, vật dịch chuyển theo vectơ $\vec d=(4;0;3)$ (đơn vị: m). Tính công $A=\vec F\cdot\vec d$ (đơn vị: J) của hợp lực.",
        e=r"a) $\vec F=(2+3+1;-1+2+2;3-4+3)=(6;3;2)$; $|\vec F|=\sqrt{36+9+4}=7$ (N).<br>b) Vật cân bằng $\Leftrightarrow\vec F+\vec{F_4}=\vec0\Leftrightarrow\vec{F_4}=-\vec F=(-6;-3;-2)$ (độ lớn 7 N, ngược hướng $\vec F$).<br>c) $A=\vec F\cdot\vec d=6\cdot4+3\cdot0+2\cdot3=30$ (J)."),
   dict(q=r"Chọn hệ trục $Oxyz$ có gốc $O$ tại một góc sân, mặt sân nằm trong mặt phẳng $(Oxy)$, đơn vị trên mỗi trục là mét. Một camera an ninh đặt tại điểm $C(0;0;6)$ cần theo dõi hai điểm $M(4;0;0)$ và $N(0;3;0)$ trên mặt sân.<br>a) Tính khoảng cách từ camera đến $M$ và đến $N$ (làm tròn đến hàng phần trăm).<br>b) Tính góc $\widehat{MCN}$ (làm tròn đến độ).<br>c) Camera có góc nhìn tối đa $45^\circ$. Camera có thể bao quát được cả hai điểm $M$, $N$ cùng lúc (khi góc $\widehat{MCN}$ không vượt quá góc nhìn) hay không? Vì sao?",
        e=r"$\overrightarrow{CM}=(4;0;-6)$, $\overrightarrow{CN}=(0;3;-6)$.<br>a) $CM=\sqrt{16+36}=\sqrt{52}=2\sqrt{13}\approx7{,}21$ (m); $CN=\sqrt{9+36}=\sqrt{45}=3\sqrt5\approx6{,}71$ (m).<br>b) $\overrightarrow{CM}\cdot\overrightarrow{CN}=0+0+36=36$; $\cos\widehat{MCN}=\dfrac{36}{\sqrt{52}\cdot\sqrt{45}}=\dfrac{6}{\sqrt{65}}\approx0{,}744\Rightarrow\widehat{MCN}\approx42^\circ$.<br>c) Vì $\widehat{MCN}\approx42^\circ\lt45^\circ$ nên camera (khi được chỉnh hướng phù hợp) có thể bao quát cả $M$ và $N$ cùng lúc.")]),
]

from toan12_bai8b import TN
BAI_TAP = TN + BAI_TAP
