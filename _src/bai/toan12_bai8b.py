# Toan 12 - Bai 8. Bo trac nghiem, Dung/Sai, tra loi ngan (ghep vao toan12_bai8.py)
from soan12 import *
TN = [
 bo("toan12-bai8-tn1", "Trắc nghiệm cơ bản", "Cơ bản", 35,
  mc=[
   C(r"Cho $\vec a=(1;-2;3)$, $\vec b=(2;0;-1)$. Tọa độ của $\vec a+\vec b$ là", ["$(3;-2;2)$", "$(3;-2;4)$", "$(-1;-2;4)$", "$(2;0;-3)$"], "Cộng từng thành phần.", "(3,-2,2)"),
   C(r"Cho $\vec a=(1;-2;3)$, $\vec b=(2;0;-1)$. Tọa độ của $2\vec a-3\vec b$ là", ["$(-4;-4;9)$", "$(8;-4;3)$", "$(-4;-4;3)$", "$(-1;-2;4)$"], r"$(2-6;-4-0;6+3)$.", "(2-6,-4-0,6+3)"),
   C(r"Cho $\vec u=(2;1;-3)$, $\vec v=(4;-2;1)$. Tích $\vec u\cdot\vec v$ bằng", ["$3$", "$9$", "$13$", "$-3$"], r"$8-2-3=3$.", "vh((2,1,-3),(4,-2,1))"),
   C(r"Độ dài của vectơ $\vec a=(2;-3;6)$ bằng", ["$7$", "$5$", "$49$", r"$\sqrt{11}$"], r"$\sqrt{4+9+36}$.", "dai((2,-3,6))"),
   C(r"Khoảng cách giữa hai điểm $A(1;2;3)$ và $B(3;4;4)$ bằng", ["$3$", "$9$", r"$\sqrt5$", "$5$"], r"$\V{AB}=(2;2;1)$.", "dai((2,2,1))"),
   C(r"Trung điểm của đoạn thẳng nối $A(4;-1;2)$ và $B(0;5;-4)$ là", ["$(2;2;-1)$", "$(4;4;-2)$", "$(-2;3;-3)$", "$(2;-3;3)$"], "Trung bình cộng các tọa độ.", "(2,2,-1)"),
   C(r"Trọng tâm tam giác $ABC$ với $A(1;0;3)$, $B(2;3;-4)$, $C(-3;1;2)$ là", [r"$\left(0;\dfrac43;\dfrac13\right)$", r"$(0;4;1)$", r"$\left(0;2;\dfrac12\right)$", r"$\left(\dfrac13;\dfrac43;0\right)$"], "Tổng tọa độ chia $3$.", "(0,R(4,3),R(1,3))"),
   C(r"Hai vectơ nào sau đây vuông góc với nhau?", [r"$(1;2;3)$ và $(3;0;-1)$", r"$(1;1;1)$ và $(1;0;1)$", r"$(2;1;0)$ và $(1;2;5)$", r"$(1;-1;2)$ và $(2;-2;4)$"], r"$3+0-3=0$.", "vh((1,2,3),(3,0,-1))==0"),
   C(r"Hai vectơ nào sau đây cùng phương?", [r"$(1;-2;3)$ và $(-2;4;-6)$", r"$(1;2;3)$ và $(2;4;5)$", r"$(1;0;1)$ và $(0;1;0)$", r"$(3;1;2)$ và $(6;2;-4)$"], r"$(-2;4;-6)=-2(1;-2;3)$.", "ch((1,-2,3),(-2,4,-6))==(0,0,0)"),
   C(r"Côsin góc giữa $\vec u=(1;0;1)$ và $\vec v=(0;1;1)$ bằng", [r"$\dfrac12$", r"$\dfrac{\sqrt2}{2}$", "$0$", "$1$"], r"$\dfrac{1}{\sqrt2\cdot\sqrt2}$.", "cosv((1,0,1),(0,1,1))"),
   C(r"Tìm $m$ để $\vec a=(m;2;-1)$ vuông góc với $\vec b=(3;-1;4)$.", ["$m=2$", "$m=-2$", r"$m=\dfrac23$", "$m=6$"], r"$3m-2-4=0$.", "solve(3*m-6,m)[0]"),
   C(r"Cho $\vec a=(1;2;-2)$. Vectơ đối của $2\vec a$ là", ["$(-2;-4;4)$", "$(2;4;-4)$", "$(-1;-2;2)$", "$(-2;-4;-4)$"], r"$-2\vec a$.", "(-2,-4,4)"),
  ],
  tf=[
   D(r"Trong không gian $Oxyz$, cho $A(1;2;0)$, $B(3;1;2)$, $C(0;4;2)$.",
     T(r"$\V{AB}=(2;-1;2)$ và $AB=3$.", True, r"$\sqrt{4+1+4}=3$.", "dai((2,-1,2))==3"),
     T(r"$\V{AB}\cdot\V{AC}=0$.", True, r"$\V{AC}=(-1;2;2)$: $-2-2+4=0$.", "vh((2,-1,2),(-1,2,2))==0"),
     T(r"Tam giác $ABC$ vuông cân tại $A$.", True, r"$AB=AC=3$ và $AB\perp AC$."),
     T(r"Diện tích tam giác $ABC$ bằng $9$.", False, r"$\dfrac12\cdot3\cdot3=\dfrac92$.")),
   D(r"Cho $\vec a=(1;1;0)$, $\vec b=(1;-1;2)$.",
     T(r"$\vec a\perp\vec b$.", True, r"$1-1+0=0$."),
     T(r"$|\vec a+\vec b|=2\sqrt2$.", True, r"$\vec a+\vec b=(2;0;2)$.", "dai((2,0,2))==2*sqrt(2)"),
     T(r"$|\vec b|=2$.", False, r"$|\vec b|=\sqrt6$."),
     T(r"$|\vec a-\vec b|=|\vec a+\vec b|$.", True, r"$\vec a-\vec b=(0;2;-2)$ cũng có độ dài $2\sqrt2$.", "dai((0,2,-2))==dai((2,0,2))")),
  ],
  sa=[
   S(r"Cho $A(1;1;2)$, $B(2;3;4)$, $C(3;m;6)$ thẳng hàng. Tìm $m$.", 5, r"$\V{AC}=(2;m-1;4)=2\V{AB}$ nên $m-1=4$.", "1+4"),
   S(r"Cho $\vec u=(1;0;-1)$, $\vec v=(1;-1;0)$. Góc giữa hai vectơ bằng bao nhiêu độ?", 60, r"$\cos=\dfrac12$.", "acos(cosv((1,0,-1),(1,-1,0)))*180/pi", "độ"),
  ]),
 bo("toan12-bai8-tn2", "Trắc nghiệm vận dụng", "Nâng cao", 40,
  mc=[
   C(r"Cho $A(2;0;0)$, $B(0;3;1)$, $C(-3;6;4)$. Điểm $M$ thuộc đoạn $BC$ sao cho $MC=2MB$. Độ dài $AM$ bằng", [r"$\sqrt{29}$", r"$3\sqrt3$", r"$\sqrt{30}$", r"$2\sqrt7$"], r"$\V{BM}=\dfrac13\V{BC}=(-1;1;1)$, $M(-1;4;2)$, $\V{AM}=(-3;4;2)$.", "dai((-3,4,2))"),
   C(r"Tam giác $ABC$ có $A(0;0;1)$, $B(1;2;1)$, $C(2;-1;1)$ là tam giác", ["vuông cân tại $A$", "đều", "vuông tại $B$", "cân tại $B$ nhưng không vuông"], r"$\V{AB}=(1;2;0)$, $\V{AC}=(2;-1;0)$: tích bằng $0$, độ dài bằng nhau.", "vh((1,2,0),(2,-1,0))==0 and dai((1,2,0))==dai((2,-1,0))"),
   C(r"Cho $A(1;2;3)$, $B(5;0;1)$. Điểm $M$ thuộc $Ox$ cách đều $A$ và $B$ có hoành độ", [r"$\dfrac32$", "$3$", "$2$", r"$\dfrac52$"], r"$(x-1)^2+13=(x-5)^2+1\Leftrightarrow8x=12$.", "solve((x-1)**2+13-(x-5)**2-1,x)[0]"),
   C(r"Cho $|\vec a|=3$, $\vec b=(1;2;2)$ cùng hướng với $\vec a$. Tọa độ $\vec a$ là", ["$(1;2;2)$", "$(3;6;6)$", "$(-1;-2;-2)$", r"$\left(\dfrac13;\dfrac23;\dfrac23\right)$"], r"$|\vec b|=3$ nên $\vec a=\vec b$.", "(1,2,2)"),
   C(r"Cho $A(1;1;1)$, $B(4;1;-2)$. Điểm $M$ thỏa mãn $\V{MA}+2\V{MB}=\vec0$ có tọa độ là", ["$(3;1;-1)$", "$(2;1;0)$", "$(9;3;-3)$", "$(7;1;-5)$"], r"$\V{OM}=\dfrac13(\V{OA}+2\V{OB})=\dfrac13(9;3;-3)=(3;1;-1)$.", "tuple((R(i)+2*j)/3 for i,j in zip((1,1,1),(4,1,-2)))"),
   C(r"Cho $\vec u=(2;-1;1)$, $\vec v=(m;3;-1)$. Góc giữa hai vectơ là góc tù khi", ["$m < 2$", "$m > 2$", "$m < 4$", r"$m\le2$"], r"$2m-3-1 < 0\Leftrightarrow m < 2$. Hai vectơ không thể ngược hướng vì $\dfrac{3}{-1}\ne\dfrac{-1}{1}$."),
  ],
  tf=[
   D(r"Chọn hệ trục $Oxyz$ có gốc tại trạm quan sát (đơn vị: km). Máy bay thứ nhất ở $A(3;4;1)$, máy bay thứ hai ở $B(-1;1;1)$.",
     T(r"Hai máy bay ở cùng độ cao $1$ km.", True, "Cùng cao độ $1$."),
     T(r"Khoảng cách giữa hai máy bay là $5$ km.", True, r"$\V{AB}=(-4;-3;0)$.", "dai((-4,-3,0))==5"),
     T(r"Máy bay thứ nhất cách trạm quan sát $5$ km.", False, r"$OA=\sqrt{26}\approx5{,}1$ (km)."),
     T(r"Góc $\widehat{AOB}$ là góc nhọn.", True, r"$\V{OA}\cdot\V{OB}=-3+4+1=2 > 0$.", "vh((3,4,1),(-1,1,1))>0")),
  ],
  sa=[
   S(r"Một drone bay thẳng đều từ $A(0;0;10)$ đến $B(60;80;10)$ (đơn vị: mét) hết $20$ giây. Tính tốc độ của drone theo m/s.", 5, r"$AB=100$, tốc độ $\dfrac{100}{20}=5$.", "dai((60,80,0))/20", "m/s"),
   S(r"Lực $\vec F=(3;4;-2)$ (N) làm vật dịch chuyển từ $A(1;0;2)$ đến $B(5;3;1)$ (đơn vị: mét). Tính công sinh ra (J).", 26, r"$\V{AB}=(4;3;-1)$, $\vec F\cdot\V{AB}=12+12+2=26$.", "vh((3,4,-2),(4,3,-1))", "J"),
   S(r"Cho tam giác $ABC$ với $A(0;1;2)$, $B(2;1;0)$, $C(2;3;2)$. Tính số đo góc $\widehat{BAC}$ theo độ.", 60, r"$\V{AB}=(2;0;-2)$, $\V{AC}=(2;2;0)$, $\cos=\dfrac{4}{8}$.", "acos(cosv((2,0,-2),(2,2,0)))*180/pi", "độ"),
  ]),
]
BAI_TAP = TN
PHIEU = []
