# Toan 10 (KNTT, tap 2) - Bai 21. Duong tron trong mat phang toa do: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai21"
H1 = ve((-2, 6), (-2, 5), tron=[(2, 1, 3)], diem=[(2, 1, "I", "bl"), (4.12, 3.12, "M", "tr")], doan=[((2, 1), (4.12, 3.12), DO)], chu=[(2.9, 2.1, "R", "tl")])
H2 = ve((-2, 7), (-2, 6), 32, tron=[(1, 1, 2.828)], diem=[(1, 1, "I", "bl"), (3, 3, "M", "r")], doan=[((1, 5), (7, -1))], dut=[((1, 1), (3, 3))], chu=[(5.4, .9, "Δ", "tr")])
PHIEU = [
 chon("pt", "Hoạt động 1. Phương trình đường tròn", "Cho đường tròn $(C)$ tâm $I(2;1)$, bán kính $R=3$." + H1,
      "<p>a) Điểm $M(x;y)$ thuộc $(C)$ khi $IM=$ [[3|9|√3]].</p><p>b) Tức là $(x-2)^2+(y-1)^2=$ [[9|3|6]].</p><p>c) Điểm $A(5;1)$ [[thuộc|không thuộc]] $(C)$; điểm $B(0;0)$ nằm [[trong|ngoài]] $(C)$ vì $IB=$ [[√5|5|3]].</p>",
      "Ghi nhớ: đường tròn tâm $I(a;b)$, bán kính $R$ có phương trình $(x-a)^2+(y-b)^2=R^2$.", "I. Hình thành kiến thức"),
 chon("doc", "Hoạt động 2. Đọc tâm và bán kính", "Chọn tâm và bán kính của mỗi đường tròn.",
      hang(("a) $(x-3)^2+(y-4)^2=25$", "[[I(3; 4), R = 5|I(−3; −4), R = 5|I(3; 4), R = 25]]"), ("b) $(x+1)^2+(y-2)^2=7$", "[[I(−1; 2), R = √7|I(1; −2), R = √7|I(−1; 2), R = 7]]"), ("c) $x^2+(y+5)^2=16$", "[[I(0; −5), R = 4|I(0; 5), R = 4|I(−5; 0), R = 16]]")),
      "Lưu ý dấu: $(x+1)^2=(x-(-1))^2$ nên hoành độ tâm là $-1$."),
 chon("kt", "Hoạt động 3. Dạng khai triển", "Xét phương trình $x^2+y^2-4x+6y-3=0$.",
      r"<p>a) So với $x^2+y^2-2ax-2by+c=0$: $a=$ [[2|4|−2]], $b=$ [[−3|3|6]], $c=$ [[−3|3|0]].</p><p>b) $a^2+b^2-c=$ [[16|10|4]] [[> 0|< 0]] nên đây là phương trình đường tròn.</p><p>c) Tâm [[I(2; −3)|I(−2; 3)|I(4; −6)]], bán kính $R=$ [[4|16|√10]].</p>",
      r"Ghi nhớ: $x^2+y^2-2ax-2by+c=0$ là phương trình đường tròn khi và chỉ khi $a^2+b^2-c\gt0$. Khi đó tâm $I(a;b)$, bán kính $R=\sqrt{a^2+b^2-c}$."),
 chon("tt", "Hoạt động 4. Phương trình tiếp tuyến", r"Cho đường tròn $(C)\colon(x-1)^2+(y-1)^2=8$ và điểm $M(3;3)$ thuộc $(C)$. Gọi $\Delta$ là tiếp tuyến của $(C)$ tại $M$." + H2,
      r"<p>a) Tiếp tuyến $\Delta$ [[vuông góc|song song]] với bán kính $IM$.</p><p>b) $\Delta$ đi qua $M$ và có vectơ pháp tuyến $\overrightarrow{IM}=$ [[(2; 2)|(−2; 2)|(4; 4)]].</p><p>c) Phương trình $\Delta$: $2(x-3)+2(y-3)=0$, thu gọn [[x + y − 6 = 0|x − y = 0|x + y + 6 = 0]].</p>",
      "Ghi nhớ: tiếp tuyến của đường tròn tâm $I(a;b)$ tại điểm $M(x_0;y_0)$ thuộc đường tròn có phương trình $(a-x_0)(x-x_0)+(b-y_0)(y-y_0)=0$."),
 chon("l1", "Bài 1. Có phải phương trình đường tròn không?", "Chọn câu trả lời đúng.", hang(("a) $x^2+y^2-2x+4y+1=0$", "[[Phải, R = 2|Phải, R = 4|Không phải]]"), ("b) $x^2+y^2-2x-2y+10=0$", "[[Không phải|Phải, R = 2√2|Phải, R = 10]]"), ("c) $x^2+2y^2-4x-1=0$", "[[Không phải|Phải, R = 5|Phải, R = √5]]"), ("d) $x^2+y^2-9=0$", "[[Phải, R = 3|Phải, R = 9|Không phải]]")), "Phương trình đường tròn có hệ số của $x^2$ và $y^2$ bằng nhau.", "II. Luyện tập"),
 viet("l2", "Bài 2. Viết phương trình đường tròn", r"Viết phương trình đường tròn $(C)$ trong mỗi trường hợp:<br>a) Tâm $I(-2;3)$, bán kính 4.<br>b) Đường kính $AB$ với $A(1;5)$, $B(7;-3)$.<br>c) Tâm $I(1;-2)$ và tiếp xúc với đường thẳng $3x-4y+4=0$.",
      r"a) $(x+2)^2+(y-3)^2=16$.<br>b) Tâm là trung điểm $I(4;1)$, $R=\dfrac{AB}2=\dfrac{\sqrt{36+64}}2=5$: $(x-4)^2+(y-1)^2=25$.<br>c) $R=\dfrac{|3+8+4|}5=3$: $(x-1)^2+(y+2)^2=9$."),
 viet("l3", "Bài 3. Đường tròn đi qua ba điểm", "Viết phương trình đường tròn đi qua ba điểm $A(1;1)$, $B(5;1)$, $C(1;7)$ và viết phương trình tiếp tuyến tại $A$.",
      r"Tam giác $ABC$ vuông tại $A$ ($AB$ song song $Ox$, $AC$ song song $Oy$) nên tâm là trung điểm của $BC$: $I(3;4)$, $R=IA=\sqrt{4+9}=\sqrt{13}$. Phương trình $(x-3)^2+(y-4)^2=13$.<br>Tiếp tuyến tại $A$: $\overrightarrow{AI}(2;3)$, $2(x-1)+3(y-1)=0\Leftrightarrow2x+3y-5=0$."),
 viet("vd", "Bài 4. Vùng phủ sóng", r"Một trạm thu phát sóng điện thoại đặt ở $I(-2;1)$ (đơn vị km), bán kính phủ sóng 3 km.<br>a) Viết phương trình đường tròn mô tả ranh giới vùng phủ sóng.<br>b) Người dùng ở $A(-1;3)$ và ở $B(-3;4)$ có dùng được dịch vụ của trạm không?<br>c) Người ở $B$ phải đi ít nhất bao nhiêu kilômét để vào vùng phủ sóng (làm tròn đến hàng phần mười)?",
      r"a) $(x+2)^2+(y-1)^2=9$.<br>b) $IA=\sqrt{1+4}=\sqrt5\lt3$: dùng được. $IB=\sqrt{1+9}=\sqrt{10}\gt3$: không dùng được.<br>c) $IB-R=\sqrt{10}-3\approx0{,}2$ (km).", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai21-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C("Tâm của đường tròn $(x-2)^2+(y+5)^2=9$ là", "$I(2;-5)$", "$I(-2;5)$", "$I(2;5)$", "$I(-2;-5)$", "$y+5=y-(-5)$ nên tung độ tâm là $-5$."),
   C("Bán kính của đường tròn $(x+1)^2+y^2=12$ là", r"$2\sqrt3$", "$12$", "$6$", "$144$", r"$R=\sqrt{12}=2\sqrt3$."),
   C("Đường tròn tâm $I(3;-1)$, bán kính 2 có phương trình là", "$(x-3)^2+(y+1)^2=4$", "$(x+3)^2+(y-1)^2=4$", "$(x-3)^2+(y+1)^2=2$", "$(x-3)^2+(y-1)^2=4$", "Thay $a=3$, $b=-1$, $R^2=4$."),
   C("Tâm của đường tròn $x^2+y^2-6x+2y-6=0$ là", "$I(3;-1)$", "$I(-3;1)$", "$I(6;-2)$", "$I(3;1)$", "$-2a=-6\\Rightarrow a=3$; $-2b=2\\Rightarrow b=-1$."),
   C("Bán kính của đường tròn $x^2+y^2-6x+2y-6=0$ là", "$4$", "$16$", "$2$", r"$\sqrt6$", r"$\sqrt{9+1+6}=4$."),
   C("Phương trình nào là phương trình đường tròn?", "$x^2+y^2-2x+4y-4=0$", "$x^2+y^2+2x-2y+5=0$", "$x^2-y^2+4x-1=0$", "$2x^2+y^2-4x=0$", "$a=1$, $b=-2$, $c=-4$: $1+4+4=9\\gt0$. Phương trình thứ hai có $1+1-5\\lt0$."),
   C("Đường tròn tâm $O$ đi qua điểm $A(3;4)$ có phương trình là", "$x^2+y^2=25$", "$x^2+y^2=5$", "$x^2+y^2=7$", "$(x-3)^2+(y-4)^2=25$", "$R=OA=5$."),
   C("Điểm nào thuộc đường tròn $(x-1)^2+(y-2)^2=5$?", "$(2;4)$", "$(1;2)$", "$(3;4)$", "$(0;1)$", "$(2-1)^2+(4-2)^2=1+4=5$."),
   C("Tiếp tuyến của đường tròn $x^2+y^2=25$ tại $M(3;4)$ có phương trình là", "$3x+4y-25=0$", "$4x-3y=0$", "$3x+4y+25=0$", "$3x-4y+7=0$", r"$\overrightarrow{OM}(3;4)$: $3(x-3)+4(y-4)=0$."),
   C("Đường tròn đường kính $AB$ với $A(1;2)$, $B(5;2)$ có phương trình là", "$(x-3)^2+(y-2)^2=4$", "$(x-3)^2+(y-2)^2=16$", "$(x-3)^2+(y-2)^2=2$", "$(x+3)^2+(y+2)^2=4$", "Tâm $(3;2)$, $R=2$."),
   C("Đường tròn $x^2+y^2-8y=0$ có", "tâm $(0;4)$, bán kính 4", "tâm $(0;-4)$, bán kính 4", "tâm $(4;0)$, bán kính 4", "tâm $(0;4)$, bán kính 16", "$a=0$, $b=4$, $c=0$: $R=4$."),
   C("Đường tròn tâm $I(2;3)$ tiếp xúc với trục $Ox$ có bán kính bằng", "$3$", "$2$", r"$\sqrt{13}$", "$5$", "Khoảng cách từ $I$ đến $Ox$ bằng $|y_I|=3$."),
   C("Đường tròn trong hình có phương trình là" + H1, "$(x-2)^2+(y-1)^2=9$", "$(x-2)^2+(y-1)^2=3$", "$(x+2)^2+(y+1)^2=9$", "$(x-1)^2+(y-2)^2=9$", "Tâm $(2;1)$, đường tròn đi qua $(5;1)$ nên $R=3$."),
   C("Vectơ nào là vectơ pháp tuyến của tiếp tuyến tại $M(4;0)$ của đường tròn tâm $I(1;-4)$, bán kính 5?", r"$\vec n(3;4)$", r"$\vec n(4;-3)$", r"$\vec n(5;-4)$", r"$\vec n(3;-4)$", r"$\overrightarrow{IM}(4-1;0+4)=(3;4)$."),
  ], tf=[
   D("Cho đường tròn $(C)\\colon x^2+y^2+4x-2y-20=0$.", ("Tâm của $(C)$ là $I(-2;1)$.", True, "$-2a=4$, $-2b=-2$."), (r"Bán kính của $(C)$ là 5.", True, r"$\sqrt{4+1+20}=5$."), ("Điểm $A(1;5)$ thuộc $(C)$.", True, "$1+25+4-10-20=0$."), ("Gốc $O$ nằm ngoài $(C)$.", False, r"$IO=\sqrt5\lt5$.")),
   D("Cho đường tròn $(C)\\colon(x-1)^2+(y+2)^2=10$ và điểm $M(2;1)$.", ("$M$ thuộc $(C)$.", True, "$1+9=10$."), (r"$\overrightarrow{IM}(1;3)$.", True, "$I(1;-2)$."), ("Tiếp tuyến tại $M$ có phương trình $x+3y-5=0$.", True, "$(x-2)+3(y-1)=0$."), ("Tiếp tuyến tại $M$ đi qua gốc $O$.", False, "Thay $(0;0)$: $-5\\ne0$.")),
  ], sa=[
   S("Tính bán kính của đường tròn $x^2+y^2-10x+24=0$.", 1, r"$\sqrt{25-24}=1$."),
   S("Đường tròn tâm $I(1;1)$ tiếp xúc với đường thẳng $3x+4y+13=0$. Tính bán kính.", 4, r"$\dfrac{|3+4+13|}5=4$."),
   S("Tiếp tuyến của đường tròn $(x-2)^2+(y-3)^2=5$ tại $M(3;5)$ có phương trình $x+2y+c=0$. Tìm $c$.", -13, "$3+10+c=0$."),
  ]),
 bo("toan10-bai21-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C("Đường tròn đi qua ba điểm $O(0;0)$, $A(6;0)$, $B(0;8)$ có phương trình là", "$(x-3)^2+(y-4)^2=25$", "$(x-3)^2+(y-4)^2=5$", "$(x+3)^2+(y+4)^2=25$", "$(x-6)^2+(y-8)^2=100$", "Tam giác vuông tại $O$ nên tâm là trung điểm $AB$: $(3;4)$, $R=5$."),
   C("Tìm $m$ để $x^2+y^2-2x+4y+m=0$ là phương trình đường tròn.", "$m\\lt5$", "$m\\gt5$", "$m\\le5$", "$m\\lt-5$", "$1+4-m\\gt0$."),
   C("Tiếp tuyến của đường tròn $x^2+y^2-4x-2y-20=0$ tại điểm $M(5;5)$ có phương trình là", "$3x+4y-35=0$", "$4x-3y-5=0$", "$3x+4y+35=0$", "$3x-4y+5=0$", r"Tâm $I(2;1)$, $\overrightarrow{IM}(3;4)$: $3(x-5)+4(y-5)=0$."),
   C("Đường tròn tâm $I(-1;2)$ và đi qua $M(2;1)$ có phương trình là", "$x^2+y^2+2x-4y-5=0$", "$x^2+y^2-2x+4y-5=0$", "$x^2+y^2+2x-4y+5=0$", "$x^2+y^2+2x-4y-10=0$", "$R^2=9+1=10$: $(x+1)^2+(y-2)^2=10\\Leftrightarrow x^2+y^2+2x-4y-5=0$."),
   C("Vị trí tương đối của đường thẳng $3x-4y+10=0$ và đường tròn $x^2+y^2=4$ là", "tiếp xúc", "cắt nhau tại hai điểm", "không có điểm chung", "đường thẳng đi qua tâm", r"$d(O,\Delta)=\dfrac{10}5=2=R$."),
   C("Đường thẳng $x+y-3=0$ cắt đường tròn $(x-1)^2+(y-2)^2=9$ theo một dây cung dài", "$6$", "$3$", r"$3\sqrt2$", "$9$", "Đường thẳng đi qua tâm $(1;2)$ nên dây cung là đường kính."),
   C("Đường tròn có tâm thuộc trục $Oy$, đi qua $A(3;0)$ và $B(1;4)$ có tâm là", "$(0;1)$", "$(0;-1)$", "$(0;2)$", "$(1;0)$", "$I(0;b)$: $9+b^2=1+(4-b)^2\\Leftrightarrow8b=8\\Leftrightarrow b=1$."),
   C("Tiếp tuyến của đường tròn $(x-1)^2+(y+2)^2=10$ tại điểm $M(4;-1)$ là", "$3x+y-11=0$", "$3x+y+11=0$", "$x-3y-7=0$", "$3x-y-13=0$", r"Tâm $I(1;-2)$, $\overrightarrow{IM}(3;1)$ là vectơ pháp tuyến: $3(x-4)+(y+1)=0\Leftrightarrow3x+y-11=0$."),
   C("Đường tròn tiếp xúc với hai trục tọa độ, có tâm $I(4;4)$ có phương trình là", "$(x-4)^2+(y-4)^2=16$", "$(x-4)^2+(y-4)^2=4$", "$(x-4)^2+(y-4)^2=32$", "$(x+4)^2+(y+4)^2=16$", "$R=4$ là khoảng cách đến mỗi trục."),
   C("Một chất điểm có vị trí $M(2+3\\sin t;-1+3\\cos t)$ tại thời điểm $t$. Quỹ đạo của chất điểm là đường tròn", "tâm $(2;-1)$, bán kính 3", "tâm $(-2;1)$, bán kính 3", "tâm $(2;-1)$, bán kính 9", "tâm $(3;3)$, bán kính 2", r"$(x-2)^2+(y+1)^2=9\sin^2t+9\cos^2t=9$."),
  ], tf=[
   D("Cho đường tròn $(C)\\colon(x-3)^2+(y-1)^2=25$ và đường thẳng $d\\colon4x+3y+m=0$.", (r"Khoảng cách từ tâm đến $d$ là $\dfrac{|m+15|}5$.", True, r"$\dfrac{|12+3+m|}5$."), ("Khi $m=10$, $d$ tiếp xúc với $(C)$.", True, r"$\dfrac{25}5=5=R$."), ("Khi $m=0$, $d$ không cắt $(C)$.", False, "Khoảng cách $3\\lt5$ nên cắt tại hai điểm."), ("Khi $m=0$, $d$ cắt $(C)$ theo dây cung dài 8.", True, r"$2\sqrt{25-9}=8$.")),
   D("Cho ba điểm $A(-1;0)$, $B(3;0)$, $C(1;2)$.", ("Tam giác $ABC$ vuông tại $C$.", True, r"$\overrightarrow{CA}(-2;-2)\cdot\overrightarrow{CB}(2;-2)=0$."), ("Đường tròn ngoại tiếp tam giác có tâm $I(1;0)$.", True, "Trung điểm cạnh huyền $AB$."), ("Đường tròn ngoại tiếp có phương trình $(x-1)^2+y^2=2$.", False, "$R=2$ nên vế phải bằng 4."), ("Tiếp tuyến tại $C$ là đường thẳng $y=2$.", True, r"$\overrightarrow{IC}(0;2)$.")),
  ], sa=[
   S("Đường tròn $x^2+y^2-2x-4y+m=0$ có bán kính bằng 3. Tìm $m$.", -4, "$1+4-m=9\\Leftrightarrow m=-4$."),
   S("Cho đường tròn $(x-1)^2+(y-1)^2=4$ và điểm $A(4;5)$. Tính khoảng cách nhỏ nhất từ $A$ đến một điểm trên đường tròn.", 3, "$IA=5$, khoảng cách nhỏ nhất $5-2=3$."),
   S("Đường thẳng $y=3$ cắt đường tròn $x^2+y^2=25$ theo dây cung có độ dài bằng bao nhiêu?", 8, "$x^2=16\\Leftrightarrow x=\\pm4$."),
   S("Từ $A(7;1)$ kẻ tiếp tuyến $AM$ đến đường tròn $(x-2)^2+(y-1)^2=9$ ($M$ là tiếp điểm). Tính độ dài $AM$.", 4, r"$IA=5$, $AM=\sqrt{25-9}=4$."),
  ], es=[
   E("Viết phương trình đường tròn đi qua ba điểm $A(1;4)$, $B(-7;4)$, $C(2;-5)$.", r"Gọi phương trình $x^2+y^2-2ax-2by+c=0$. Thay tọa độ:<br>$17-2a-8b+c=0$; $65+14a-8b+c=0$; $29-4a+10b+c=0$.<br>Trừ hai phương trình đầu: $48+16a=0\Leftrightarrow a=-3$. Khi đó $c=8b-23$ và $41+10b+8b-23=0\Leftrightarrow b=-1$, $c=-31$.<br>Phương trình: $x^2+y^2+6x+2y-31=0$ (tâm $(-3;-1)$, bán kính $\sqrt{41}$)."),
   E("Cho đường tròn $(C)\\colon(x-2)^2+(y+1)^2=5$.<br>a) Chứng minh $A(4;0)$ thuộc $(C)$ và viết phương trình tiếp tuyến của $(C)$ tại $A$.<br>b) $AB$ là đường kính của $(C)$. Viết phương trình tiếp tuyến tại $B$ và nêu vị trí tương đối của hai tiếp tuyến.", r"a) $(4-2)^2+(0+1)^2=5$ nên $A\in(C)$. Tâm $I(2;-1)$, $\overrightarrow{IA}(2;1)$: $2(x-4)+y=0\Leftrightarrow2x+y-8=0$.<br>b) $I$ là trung điểm $AB$ nên $B(0;-2)$. $\overrightarrow{IB}(-2;-1)$: $-2x-(y+2)=0\Leftrightarrow2x+y+2=0$. Hai tiếp tuyến song song."),
  ]),
 bo("toan10-bai21-vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
   C("Có bao nhiêu đường tròn đi qua $A(2;1)$ và tiếp xúc với cả hai trục tọa độ?", "$2$", "$1$", "$4$", "$0$", "$A$ thuộc góc phần tư thứ nhất nên tâm $(R;R)$: $(2-R)^2+(1-R)^2=R^2\\Leftrightarrow R^2-6R+5=0\\Leftrightarrow R=1$ hoặc $R=5$."),
   C("Tập hợp các điểm $M$ thỏa mãn $MA^2+MB^2=20$ với $A(-1;0)$, $B(1;0)$ là đường tròn có bán kính", "$3$", "$9$", r"$\sqrt{10}$", "$4$", "$(x+1)^2+y^2+(x-1)^2+y^2=20\\Leftrightarrow x^2+y^2=9$."),
   C("Tiếp tuyến của đường tròn $(x-1)^2+(y-1)^2=25$ tại $M(5;4)$ cắt trục $Ox$ tại điểm", "$(8;0)$", "$(-8;0)$", "$(5;0)$", r"$\left(\dfrac{32}3;0\right)$", r"$\overrightarrow{IM}(4;3)$: $4(x-5)+3(y-4)=0\Leftrightarrow4x+3y-32=0$. Cho $y=0$ được $x=8$."),
   C("Dây cung ngắn nhất của đường tròn $(x-1)^2+(y-2)^2=25$ đi qua $A(1;5)$ dài", "$8$", "$6$", "$4$", "$10$", r"$IA=3$; dây vuông góc với $IA$ ngắn nhất: $2\sqrt{25-9}=8$."),
   C("Hai đường tròn $x^2+y^2=9$ và $(x-3)^2+(y-4)^2=4$", "tiếp xúc ngoài", "cắt nhau tại hai điểm", "không có điểm chung", "tiếp xúc trong", "Khoảng cách hai tâm $5=3+2$."),
   C("Đường tròn có tâm thuộc đường thẳng $x-2y+1=0$ và đi qua hai điểm $A(1;0)$, $B(3;4)$ có tâm là", r"$\left(\dfrac52;\dfrac74\right)$", "$(3;2)$", "$(1;1)$", "$(5;3)$", r"Đường trung trực của $AB$: $(x-2)+2(y-2)=0\Leftrightarrow x+2y-6=0$. Giải hệ với $x-2y+1=0$: $x=\dfrac52$, $y=\dfrac74$."),
  ], tf=[
   D("Một vòng quay (đu quay) có tâm ở độ cao 30 m, bán kính 25 m. Chọn gốc $O$ trên mặt đất ngay dưới tâm vòng quay, đơn vị mét.", ("Phương trình đường tròn là $x^2+(y-30)^2=625$.", True, "Tâm $(0;30)$, $R=25$."), ("Điểm cao nhất cách mặt đất 55 m.", True, "$30+25=55$."), ("Khi cabin ở độ cao 45 m, khoảng cách từ cabin đến trục thẳng đứng qua tâm là 15 m.", False, "$x^2=625-225=400\\Rightarrow|x|=20$ m."), ("Cabin có lúc chạm mặt đất.", False, "Điểm thấp nhất cao $30-25=5$ m.")),
  ], sa=[
   S("Một cây cầu có mái vòm là cung tròn, nhịp cầu (dây cung) dài 24 m, độ cao lớn nhất của vòm so với dây cung là 8 m. Tính bán kính đường tròn chứa cung.", 13, r"$R^2=(R-8)^2+12^2\Leftrightarrow16R=208\Leftrightarrow R=13$.", "m"),
   S("Cho đường tròn $(C)\\colon x^2+y^2-2x-8=0$. Tính diện tích tam giác tạo bởi tiếp tuyến tại $M(1;3)$ với hai đường thẳng $x=0$ và $y=x$.", 4.5, "$I(1;0)$, tiếp tuyến tại $M$ là $y=3$. Tam giác có đỉnh $(0;0)$, $(0;3)$, $(3;3)$: $S=4{,}5$."),
   S("Cho điểm $M$ thay đổi trên đường tròn $(x-3)^2+(y-4)^2=4$. Tìm giá trị lớn nhất của $OM$.", 7, "$OI=5$, $OM$ lớn nhất bằng $5+2=7$."),
   S("Có bao nhiêu số nguyên $m$ để đường thẳng $3x+4y+m=0$ cắt đường tròn $x^2+y^2=4$ tại hai điểm phân biệt?", 19, r"$\dfrac{|m|}5\lt2\Leftrightarrow|m|\lt10$: 19 số nguyên."),
  ], es=[
   E("Cho đường tròn $(C)\\colon x^2+y^2-2x+4y-20=0$ và điểm $M(2;1)$.<br>a) Chứng minh $M$ nằm trong $(C)$.<br>b) Viết phương trình đường thẳng qua $M$ cắt $(C)$ tại $A$, $B$ sao cho $M$ là trung điểm của $AB$. Tính độ dài $AB$.", r"a) $I(1;-2)$, $R=5$, $IM=\sqrt{1+9}=\sqrt{10}\lt5$.<br>b) $IM\perp AB$, $\overrightarrow{IM}(1;3)$: $(x-2)+3(y-1)=0\Leftrightarrow x+3y-5=0$. $AB=2\sqrt{25-10}=2\sqrt{15}$."),
   E("Ném đĩa: một vận động viên xoay người, đĩa chuyển động trên đường tròn $(x-1)^2+(y-1)^2=\\dfrac{169}{144}$ (đơn vị mét). Khi đến vị trí $M\\left(\\dfrac{17}{12};2\\right)$ thì đĩa được ném ra và bay theo tiếp tuyến. Viết phương trình tiếp tuyến đó.", r"$\overrightarrow{IM}\left(\dfrac5{12};1\right)$, chọn $\vec n(5;12)$: $5\left(x-\dfrac{17}{12}\right)+12(y-2)=0\Leftrightarrow5x+12y-\dfrac{85}{12}-24=0\Leftrightarrow60x+144y-373=0$."),
   E("Cho đường tròn $(C)\\colon x^2+y^2-4x-16=0$.<br>a) Tìm tâm, bán kính của $(C)$ và chứng minh $A(4;4)$ thuộc $(C)$.<br>b) Tiếp tuyến của $(C)$ tại $A$ cắt $Ox$, $Oy$ tại $P$, $Q$. Tính diện tích tam giác $OPQ$.", r"a) Tâm $I(2;0)$, $R=\sqrt{4+16}=2\sqrt5$. $16+16-16-16=0$ nên $A\in(C)$.<br>b) $\overrightarrow{IA}(2;4)$, chọn $\vec n(1;2)$: $x-4+2(y-4)=0\Leftrightarrow x+2y-12=0$. $P(12;0)$, $Q(0;6)$. $S=\dfrac12\cdot12\cdot6=36$."),
  ]),
]
