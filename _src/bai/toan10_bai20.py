# Toan 10 (KNTT, tap 2) - Bai 20. Vi tri tuong doi giua hai duong thang. Goc va khoang cach: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai20"

PHIEU = [
 chon("vt", "Hoạt động 1. Vị trí tương đối và số nghiệm của hệ", r"Tọa độ giao điểm của hai đường thẳng $\Delta_1\colon a_1x+b_1y+c_1=0$ và $\Delta_2\colon a_2x+b_2y+c_2=0$ là nghiệm của hệ gồm hai phương trình đó.",
      bang(["Hệ phương trình", "Vị trí tương đối"], ["có nghiệm duy nhất", "[[cắt nhau|song song|trùng nhau]]"], ["vô nghiệm", "[[song song|cắt nhau|trùng nhau]]"], ["có vô số nghiệm", "[[trùng nhau|song song|cắt nhau]]"]) +
      r"<p>Hai vectơ pháp tuyến $\vec n_1,\vec n_2$ không cùng phương thì hai đường thẳng [[cắt nhau|song song]]; cùng phương thì hai đường thẳng [[song song hoặc trùng nhau|cắt nhau|vuông góc]].</p>", phan="I. Hình thành kiến thức"),
 chon("xet", "Hoạt động 2. Xét vị trí tương đối", "Cho $d_1\\colon x-2y+3=0$. Xét vị trí của $d_1$ với mỗi đường thẳng sau.",
      hang(("a) $2x-4y-1=0$", "[[song song|trùng nhau|cắt nhau]]"), ("b) $-3x+6y-9=0$", "[[trùng nhau|song song|cắt nhau]]"), ("c) $x+y-3=0$", "[[cắt nhau|song song|trùng nhau]]"), ("d) $2x+y+1=0$", "[[vuông góc|song song|trùng nhau]]")) + "<p>Giao điểm của $d_1$ với đường thẳng ở câu c là [[(1; 2)|(2; 1)|(−1; 1)]].</p>",
      r"Mẹo: khi $a_2,b_2,c_2$ khác 0, so sánh các tỉ số: $\dfrac{a_1}{a_2}\ne\dfrac{b_1}{b_2}$ thì cắt nhau; $\dfrac{a_1}{a_2}=\dfrac{b_1}{b_2}\ne\dfrac{c_1}{c_2}$ thì song song; ba tỉ số bằng nhau thì trùng nhau."),
 chon("goc", "Hoạt động 3. Góc giữa hai đường thẳng", r"Hai đường thẳng cắt nhau tạo thành bốn góc, số đo góc không tù là góc giữa hai đường thẳng. Tính góc $\varphi$ giữa $\Delta_1\colon x+2y-1=0$ và $\Delta_2\colon 3x+y+4=0$.",
      r"<p>a) $\vec n_1=$ [[(1; 2)|(2; −1)|(1; −1)]], $\vec n_2=$ [[(3; 1)|(1; −3)|(3; 4)]].</p><p>b) $\vec n_1\cdot\vec n_2=$ [[5|7|1]]; $|\vec n_1|=$ [[√5|5|√3]], $|\vec n_2|=$ [[√10|10|2]].</p><p>c) $\cos\varphi=$ [[√2/2|1/2|√3/2]] nên $\varphi=$ [[45°|60°|30°]].</p>",
      r"Ghi nhớ: $\cos\varphi=\left|\cos(\vec n_1,\vec n_2)\right|=\dfrac{|a_1a_2+b_1b_2|}{\sqrt{a_1^2+b_1^2}\cdot\sqrt{a_2^2+b_2^2}}$. Hai đường thẳng vuông góc khi $a_1a_2+b_1b_2=0$. Cũng tính được góc qua hai vectơ chỉ phương."),
 chon("kc", "Hoạt động 4. Khoảng cách từ một điểm đến một đường thẳng", r"Tính khoảng cách từ $M(2;-1)$ đến $\Delta\colon3x-4y+5=0$.",
      r"<p>a) Thay tọa độ $M$ vào vế trái: $3\cdot2-4\cdot(-1)+5=$ [[15|7|−3]].</p><p>b) $\sqrt{a^2+b^2}=$ [[5|25|7]].</p><p>c) $d(M,\Delta)=$ [[3|15|5]].</p>",
      r"Ghi nhớ: $d(M,\Delta)=\dfrac{|ax_0+by_0+c|}{\sqrt{a^2+b^2}}$ với $M(x_0;y_0)$, $\Delta\colon ax+by+c=0$."),
 chon("l1", "Bài 1. Tính nhanh", "Làm ra nháp rồi chọn.", hang((r"a) Khoảng cách từ $O$ đến $6x+8y-20=0$", "[[2|20|1]]"), (r"b) Góc giữa $x=3$ và $y=5$", "[[90°|0°|45°]]"), (r"c) Góc giữa $y=x$ và trục $Ox$", "[[45°|60°|90°]]"), (r"d) Khoảng cách giữa $3x+4y=0$ và $3x+4y-10=0$", "[[2|10|5]]")), phan="II. Luyện tập"),
 viet("l2", "Bài 2. Xét vị trí tương đối", r"Xét vị trí tương đối của các cặp đường thẳng, nếu cắt nhau thì tìm giao điểm:<br>a) $d_1\colon 2x-y-3=0$ và $d_2\colon x+y-3=0$;<br>b) $\Delta_1\colon" + PT("1+2t", "2-t") + r"$ và $\Delta_2\colon x+2y-7=0$.", r"a) $\vec n_1(2;-1)$, $\vec n_2(1;1)$ không cùng phương nên cắt nhau. Cộng hai phương trình: $3x=6\Rightarrow x=2$, $y=1$. Giao điểm $(2;1)$.<br>b) $\Delta_1$ có $\vec u(2;-1)$ nên $\vec n(1;2)$, cùng phương với $\vec n_2(1;2)$. Điểm $(1;2)\in\Delta_1$ nhưng $1+4-7\ne0$ nên không thuộc $\Delta_2$. Hai đường thẳng song song."),
 viet("l3", "Bài 3. Tam giác", "Cho tam giác $ABC$ có $A(1;3)$, $B(-2;-1)$, $C(4;1)$.<br>a) Viết phương trình đường thẳng $BC$.<br>b) Tính độ dài đường cao kẻ từ $A$ và diện tích tam giác.", r"a) $\overrightarrow{BC}(6;2)$, $\vec n(1;-3)$: $x+2-3(y+1)=0\Leftrightarrow x-3y-1=0$.<br>b) $h=\dfrac{|1-9-1|}{\sqrt{10}}=\dfrac9{\sqrt{10}}$. $BC=\sqrt{40}=2\sqrt{10}$. $S=\dfrac12\cdot2\sqrt{10}\cdot\dfrac9{\sqrt{10}}=9$."),
 viet("vd", "Bài 4. Con đường và ngôi nhà", r"Trên bản đồ tọa độ (đơn vị 100 m), một con đường thẳng có phương trình $4x-3y+10=0$. Nhà bạn Mai ở $M(3;4)$.<br>a) Nhà Mai cách con đường bao nhiêu mét?<br>b) Tìm vị trí trên con đường gần nhà Mai nhất.", r"a) $d=\dfrac{|12-12+10|}{5}=2$, tức là 200 m.<br>b) Đường thẳng qua $M$ vuông góc với con đường: $3(x-3)+4(y-4)=0\Leftrightarrow3x+4y-25=0$. Giải hệ với $4x-3y=-10$: $x=\dfrac{35}{25}=1{,}4$; $y=5{,}2$. Vị trí cần tìm là $H(1{,}4;5{,}2)$.", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai20-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C("Hai đường thẳng $x-3y+2=0$ và $2x-6y+5=0$", "song song", "trùng nhau", "cắt nhau và không vuông góc", "vuông góc", r"$\dfrac12=\dfrac{-3}{-6}\ne\dfrac25$."),
   C("Hai đường thẳng $2x+y-1=0$ và $x-2y+3=0$", "vuông góc", "song song", "trùng nhau", "cắt nhau và không vuông góc", "$2\\cdot1+1\\cdot(-2)=0$."),
   C("Giao điểm của hai đường thẳng $x+y-5=0$ và $2x-y-1=0$ là", "$(2;3)$", "$(3;2)$", "$(1;4)$", "$(-2;7)$", "Cộng hai phương trình: $3x-6=0\\Leftrightarrow x=2$, $y=3$."),
   C("Khoảng cách từ $M(1;2)$ đến đường thẳng $3x+4y-1=0$ là", "$2$", "$10$", r"$\dfrac{11}5$", "$5$", r"$\dfrac{|3+8-1|}{5}=2$."),
   C("Khoảng cách từ gốc $O$ đến đường thẳng $x-y+2=0$ là", r"$\sqrt2$", "$2$", "$1$", r"$\dfrac{\sqrt2}2$", r"$\dfrac{|2|}{\sqrt2}=\sqrt2$."),
   C(r"Côsin góc giữa hai đường thẳng $x+y=0$ và $x+7y-1=0$ bằng", r"$\dfrac45$", r"$-\dfrac45$", r"$\dfrac35$", r"$\dfrac{\sqrt2}2$", r"$\dfrac{|1+7|}{\sqrt2\cdot\sqrt{50}}=\dfrac8{10}=\dfrac45$."),
   C("Góc giữa hai đường thẳng $x-2y+1=0$ và $3x-y=0$ bằng", r"$45^\circ$", r"$60^\circ$", r"$30^\circ$", r"$135^\circ$", r"$\cos\varphi=\dfrac{|3+2|}{\sqrt5\cdot\sqrt{10}}=\dfrac1{\sqrt2}$."),
   C("Đường thẳng nào song song với $d\\colon4x-y+3=0$?", "$8x-2y+1=0$", "$8x-2y+6=0$", "$x+4y=0$", "$4x+y+3=0$", r"$8x-2y+6=0$ trùng với $d$; $8x-2y+1=0$ có vectơ pháp tuyến cùng phương và hệ số tự do không tỉ lệ nên song song."),
   C("Đường thẳng nào vuông góc với $d\\colon" + PT("1+t", "2-3t") + "$?", "$x-3y+5=0$", "$3x+y-1=0$", "$x+3y+2=0$", "$3x-y=0$", r"$d$ có $\vec u(1;-3)$. Đường thẳng vuông góc với $d$ nhận $\vec u$ làm vectơ pháp tuyến."),
   C("Công thức tính khoảng cách từ $M(x_0;y_0)$ đến $\\Delta\\colon ax+by+c=0$ là", r"$\dfrac{|ax_0+by_0+c|}{\sqrt{a^2+b^2}}$", r"$\dfrac{ax_0+by_0+c}{\sqrt{a^2+b^2}}$", r"$\dfrac{|ax_0+by_0+c|}{a^2+b^2}$", r"$\dfrac{|ax_0+by_0|}{\sqrt{a^2+b^2}}$", "Tử số có dấu giá trị tuyệt đối, mẫu số là độ dài vectơ pháp tuyến."),
   C("Góc giữa hai đường thẳng nhận giá trị trong", r"từ $0^\circ$ đến $90^\circ$", r"từ $0^\circ$ đến $180^\circ$", r"từ $90^\circ$ đến $180^\circ$", r"từ $0^\circ$ đến $360^\circ$", "Góc giữa hai đường thẳng là góc không tù."),
   C(r"Tìm $m$ để hai đường thẳng $mx+2y-1=0$ và $3x-y+4=0$ vuông góc.", r"$m=\dfrac23$", "$m=-6$", r"$m=-\dfrac23$", "$m=6$", r"$3m-2=0\Leftrightarrow m=\dfrac23$."),
   C("Khoảng cách từ $A(3;-4)$ đến trục $Ox$ bằng", "$4$", "$3$", "$5$", "$-4$", "Trục $Ox\\colon y=0$, khoảng cách bằng $|y_A|=4$."),
   C("Số giao điểm của hai đường thẳng $y=2x+1$ và $y=2x-3$ là", "$0$", "$1$", "$2$", "Vô số", "Hệ số góc bằng nhau, tung độ gốc khác nhau nên song song."),
  ], tf=[
   D("Cho $d_1\\colon2x-3y+1=0$ và $d_2\\colon3x+2y-5=0$.", ("$d_1$ và $d_2$ vuông góc với nhau.", True, "$2\\cdot3+(-3)\\cdot2=0$."), ("Giao điểm của $d_1$ và $d_2$ là $(1;1)$.", True, "$2-3+1=0$ và $3+2-5=0$."), (r"Khoảng cách từ $O$ đến $d_2$ lớn hơn 2.", False, r"$\dfrac5{\sqrt{13}}\approx1{,}39$."), ("Đường thẳng $4x-6y+2=0$ song song với $d_1$.", False, "Chia hai vế cho 2 được đúng $d_1$ nên hai đường thẳng trùng nhau.")),
   D("Cho $M(4;3)$ và $\\Delta\\colon x-2y+7=0$.", (r"$d(M,\Delta)=\sqrt5$.", True, r"$\dfrac{|4-6+7|}{\sqrt5}=\dfrac5{\sqrt5}=\sqrt5$."), ("Đường thẳng qua $M$ và vuông góc với $\\Delta$ là $2x+y-11=0$.", True, r"Vectơ pháp tuyến $(2;1)$: $8+3-11=0$."), (r"Hình chiếu của $M$ trên $\Delta$ là $H(3;5)$.", True, "$3-10+7=0$ và $6+5-11=0$."), ("Đường thẳng qua $M$, song song với $\\Delta$ là $x-2y-2=0$.", False, "$4-6+c=0\\Leftrightarrow c=2$: $x-2y+2=0$.")),
  ], sa=[
   S("Tính khoảng cách từ $A(5;1)$ đến đường thẳng $12x-5y+10=0$.", 5, r"$\dfrac{|60-5+10|}{13}=5$."),
   S("Tìm $m$ để hai đường thẳng $x+my-1=0$ và $2x-6y+3=0$ song song.", -3, r"$\dfrac12=\dfrac m{-6}\Leftrightarrow m=-3$; $\dfrac{-1}3\ne\dfrac12$ nên song song."),
   S("Góc giữa hai đường thẳng $\\sqrt3x-y+1=0$ và $y-2=0$ bằng bao nhiêu độ?", 60, r"$\cos\varphi=\dfrac{|-1|}{2\cdot1}=\dfrac12$.", "°"),
  ]),
 bo("toan10-bai20-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C("Khoảng cách giữa hai đường thẳng song song $5x-12y+3=0$ và $5x-12y-23=0$ là", "$2$", "$26$", r"$\dfrac{20}{13}$", "$1$", r"$\dfrac{|3-(-23)|}{13}=2$."),
   C(r"Các đường thẳng song song với $3x-4y+1=0$ và cách nó một khoảng bằng 2 là", "$3x-4y+11=0$ và $3x-4y-9=0$", "$3x-4y+3=0$ và $3x-4y-1=0$", "$3x-4y+11=0$ và $3x-4y-11=0$", "$3x-4y+9=0$ và $3x-4y-9=0$", r"$\dfrac{|c-1|}5=2\Leftrightarrow c=11$ hoặc $c=-9$."),
   C("Đường thẳng đi qua giao điểm của $x-y+1=0$, $x+y-3=0$ và vuông góc với $2x+y=0$ có phương trình là", "$x-2y+3=0$", "$x-2y-3=0$", "$2x+y-4=0$", "$x+2y-5=0$", "Giao điểm $(1;2)$; vectơ pháp tuyến $(1;-2)$: $x-1-2(y-2)=0$."),
   C("Cho $A(1;1)$, $B(4;5)$, $C(0;3)$. Diện tích tam giác $ABC$ là", "$5$", "$10$", r"$\dfrac52$", "$8$", r"$AB=5$, $AB\colon4x-3y-1=0$; $d(C,AB)=\dfrac{|-9-1|}5=2$. $S=5$."),
   C("Điểm thuộc trục $Ox$ và cách đường thẳng $3x+4y-6=0$ một khoảng bằng 3 có hoành độ là", "$7$ hoặc $-3$", "$7$ hoặc $3$", "$-7$ hoặc $3$", "$5$ hoặc $-1$", r"$\dfrac{|3x-6|}5=3\Leftrightarrow3x-6=\pm15\Leftrightarrow x=7$ hoặc $x=-3$."),
   C(r"Tìm $m$ để góc giữa $d_1\colon x+y-1=0$ và $d_2\colon mx+y=0$ bằng $90^\circ$.", "$m=-1$", "$m=1$", "$m=0$", "$m=2$", "$m+1=0$."),
   C("Bán kính đường tròn tâm $I(2;-3)$ tiếp xúc với đường thẳng $4x+3y-9=0$ là", "$2$", "$10$", "$4$", "$1$", r"Bằng khoảng cách từ $I$: $\dfrac{|8-9-9|}5=2$."),
   C("Hai đường thẳng $mx+y-m-1=0$ và $x+my-2=0$ song song khi", "$m=-1$", "$m=1$", "$m=\\pm1$", "$m=0$", "Cần $m^2=1$. $m=1$: $x+y-2=0$ và $x+y-2=0$ trùng nhau (loại). $m=-1$: $-x+y=0$ và $x-y-2=0$ song song."),
   C("Cho hai đường thẳng $d_1\\colon" + PT("1+t", "2t") + "$ và $d_2\\colon" + PT("3-2s", "1+s") + "$. Góc giữa chúng bằng", r"$90^\circ$", r"$45^\circ$", r"$60^\circ$", r"$0^\circ$", r"$\vec u_1(1;2)$, $\vec u_2(-2;1)$ có tích vô hướng bằng 0."),
   C("Có bao nhiêu đường thẳng đi qua $A(2;0)$ và cách đều hai điểm $B(0;3)$, $C(6;5)$?", "$2$", "$1$", "$3$", "Vô số", "Một đường song song với $BC$ và một đường đi qua trung điểm của $BC$. $A$ không thuộc $BC$ nên đó là hai đường khác nhau."),
  ], tf=[
   D("Cho tam giác $ABC$ có $A(2;5)$, $B(-1;1)$, $C(5;-2)$.", ("$AB=5$.", True, r"$\sqrt{9+16}=5$."), ("Phương trình $BC$ là $x+2y-1=0$.", True, r"$\overrightarrow{BC}(6;-3)$, $\vec n(1;2)$: $-1+2-1=0$."), (r"$d(A,BC)=\dfrac{11}5$.", False, r"$\dfrac{|2+10-1|}{\sqrt5}=\dfrac{11}{\sqrt5}$."), ("Diện tích tam giác là 16,5.", True, r"$BC=3\sqrt5$, $S=\dfrac12\cdot3\sqrt5\cdot\dfrac{11}{\sqrt5}=16{,}5$.")),
   D("Hai con tàu chuyển động thẳng đều, sau $t$ giờ tàu $A$ ở $(1+2t;3+t)$, tàu $B$ ở $(7-t;1+2t)$ (đơn vị km).", ("Hai đường đi của hai tàu vuông góc với nhau.", True, r"$(2;1)\cdot(-1;2)=0$."), ("Hai đường đi cắt nhau tại điểm $(5;5)$.", True, "Tàu $A$ tại $t=2$: $(5;5)$; tàu $B$ tại $t=2$: $(5;5)$."), ("Hai tàu gặp nhau (va chạm) nếu không đổi hướng.", True, "Cả hai cùng đến $(5;5)$ lúc $t=2$."), ("Lúc đầu hai tàu cách nhau 8 km.", False, r"$A(1;3)$, $B(7;1)$: khoảng cách $\sqrt{36+4}=2\sqrt{10}\approx6{,}32$ km.")),
  ], sa=[
   S("Đường thẳng $d$ song song với $6x+8y-1=0$ và đi qua $A(2;1)$. Tính khoảng cách từ $O$ đến $d$.", 2, r"$d\colon3x+4y-10=0$, khoảng cách $\dfrac{10}5=2$."),
   S("Cho hình vuông có hai cạnh nằm trên hai đường thẳng $3x-4y+6=0$ và $3x-4y-14=0$. Tính diện tích hình vuông.", 16, r"Cạnh bằng khoảng cách hai đường: $\dfrac{20}5=4$. Diện tích 16."),
   S("Tìm giá trị dương của $m$ để khoảng cách từ $M(1;m)$ đến $4x-3y+2=0$ bằng 3.", 7, r"$|6-3m|=15\Leftrightarrow m=7$ hoặc $m=-3$."),
   S("Ba đường thẳng $x+y-4=0$, $2x-y+1=0$, $mx+y-5=0$ cùng đi qua một điểm. Tìm $m$.", 2, "Giao hai đường đầu: $(1;3)$. $m+3-5=0\\Leftrightarrow m=2$."),
  ], es=[
   E("Cho $d\\colon x+2y-6=0$ và điểm $A(4;6)$.<br>a) Tìm hình chiếu vuông góc $H$ của $A$ trên $d$.<br>b) Tìm điểm $A'$ đối xứng với $A$ qua $d$.", r"a) Đường thẳng qua $A$ vuông góc với $d$: $2x-y-2=0$. Giải hệ: $x=2$, $y=2$. $H(2;2)$.<br>b) $H$ là trung điểm của $AA'$: $A'(0;-2)$."),
   E("Viết phương trình đường thẳng đi qua $M(1;2)$ và cách điểm $N(4;-2)$ một khoảng lớn nhất.", r"$d(N,\Delta)\le NM=5$, dấu bằng khi $\Delta\perp MN$. $\overrightarrow{MN}(3;-4)$: $3(x-1)-4(y-2)=0\Leftrightarrow3x-4y+5=0$."),
  ]),
 bo("toan10-bai20-vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
   C(r"Các đường thẳng đi qua $O$ và tạo với đường thẳng $x-y=0$ góc $45^\circ$ là", "$x=0$ và $y=0$", "$x+y=0$", "$y=2x$ và $x=2y$", "$x=0$ và $x+y=0$", r"$\dfrac{|a-b|}{\sqrt2\sqrt{a^2+b^2}}=\dfrac1{\sqrt2}\Leftrightarrow ab=0$."),
   C("Các đường thẳng qua $A(2;3)$ và cách $O$ một khoảng bằng 2 là", "$x=2$ và $5x-12y+26=0$", "$x=2$ và $y=3$", "$5x-12y+26=0$ và $y=2$", "$x=2$ và $12x-5y-9=0$", r"$a(x-2)+b(y-3)=0$: $|2a+3b|=2\sqrt{a^2+b^2}\Leftrightarrow12ab+5b^2=0\Leftrightarrow b=0$ hoặc $b=-\dfrac{12}5a$."),
   C("Tập hợp các điểm cách đều hai đường thẳng $3x-4y+1=0$ và $4x-3y-6=0$ gồm hai đường thẳng", "$x+y-7=0$ và $7x-7y-5=0$", "$x-y-7=0$ và $7x-7y-5=0$", "$x+y+7=0$ và $x-y=0$", "$x+y-7=0$ và $7x+7y-5=0$", r"$|3x-4y+1|=|4x-3y-6|$: bằng nhau được $x+y-7=0$; đối nhau được $7x-7y-5=0$."),
   C("Cho $A(0;2)$, $B(4;0)$. Điểm $M$ trên đường thẳng $x+2y+6=0$ sao cho tam giác $MAB$ có diện tích", r"$10$ với mọi $M$", "phụ thuộc vào vị trí của $M$", r"$5$ với mọi $M$", r"$20$ với mọi $M$", r"$AB\colon x+2y-4=0$ song song với đường thẳng chứa $M$, khoảng cách $\dfrac{10}{\sqrt5}$, $AB=2\sqrt5$. $S=\dfrac12\cdot2\sqrt5\cdot\dfrac{10}{\sqrt5}=10$."),
   C("Hình chiếu của $A(3;1)$ trên đường thẳng $d\\colon" + PT("-2-2t", "1+2t") + "$ là", r"$\left(\dfrac12;-\dfrac32\right)$", "$(0;-1)$", "$(-2;1)$", r"$\left(-\dfrac12;\dfrac32\right)$", r"$H(-2-2t;1+2t)$, $\overrightarrow{AH}(-5-2t;2t)\perp(-2;2)$: $10+4t+4t=0\Leftrightarrow t=-\dfrac54$. $H\left(\dfrac12;-\dfrac32\right)$."),
   C("Khoảng cách lớn nhất từ $A(3;4)$ đến đường thẳng $mx+y-m=0$ khi $m$ thay đổi là", r"$2\sqrt5$", "$5$", "$4$", r"$\sqrt5$", r"Đường thẳng luôn qua $I(1;0)$. Khoảng cách lớn nhất bằng $IA=\sqrt{4+16}=2\sqrt5$."),
  ], tf=[
   D("Trạm phát sóng đặt tại $T(2;1)$, phủ sóng trong bán kính 5 km. Một đường cao tốc thẳng có phương trình $3x+4y+10=0$ (đơn vị km).", ("Khoảng cách từ trạm đến đường cao tốc là 4 km.", True, r"$\dfrac{|6+4+10|}5=4$."), ("Không có đoạn nào của đường cao tốc được phủ sóng.", False, "$4\\lt5$ nên có một đoạn nằm trong vùng phủ sóng."), ("Đoạn đường cao tốc được phủ sóng dài 6 km.", True, r"$2\sqrt{5^2-4^2}=6$."), ("Điểm trên đường cao tốc gần trạm nhất là $(-0{,}4;-2{,}2)$.", True, r"$T-4\cdot\left(\dfrac35;\dfrac45\right)=(2-2{,}4;1-3{,}2)$.")),
  ], sa=[
   S("Có bao nhiêu điểm $M$ có tọa độ nguyên trên đường thẳng $x-2y=0$ với khoảng cách đến $O$ không quá 10?", 9, r"$M(2b;b)$: $b^2\cdot5\le100\Leftrightarrow|b|\le4{,}47$. $b$ từ $-4$ đến 4: 9 điểm."),
   S("Cho hình chữ nhật có hai cạnh nằm trên $2x-y+5=0$ và $x+2y+7=0$, một đỉnh là $A(1;2)$. Tính diện tích hình chữ nhật.", 12, r"$A$ không thuộc hai đường đã cho; khoảng cách $\dfrac{|2-2+5|}{\sqrt5}=\sqrt5$ và $\dfrac{|1+4+7|}{\sqrt5}=\dfrac{12}{\sqrt5}$. Diện tích 12."),
   S("Tam giác đều $ABC$ có $A(1;2)$, hai đỉnh $B$ và $C$ thuộc đường thẳng $4x-3y+17=0$. Tính bình phương độ dài cạnh của tam giác.", 12, r"Đường cao $h=\dfrac{|4-6+17|}5=3=\dfrac{a\sqrt3}2$ nên $a^2=\dfrac{4\cdot9}3=12$."),
   S("Một sân chơi hình tam giác tạo bởi ba đường thẳng $y=0$, $3x-4y=0$ và $x=8$ (đơn vị mét). Cây cột đèn đặt tại điểm trong sân cách đều ba cạnh. Khoảng cách từ cột đến mỗi cạnh là bao nhiêu mét?", 2, r"Tam giác vuông có hai cạnh góc vuông 8 và 6, cạnh huyền 10. $r=\dfrac{8+6-10}2=2$.", "m"),
  ], es=[
   E("Cho tam giác $ABC$ có $A(1;-2)$, đường cao $CH\\colon x-y+1=0$, đường phân giác trong $BN\\colon2x+y+5=0$.<br>a) Viết phương trình $AB$ và tìm $B$.<br>b) Tìm $A'$ đối xứng với $A$ qua $BN$ và viết phương trình $BC$.", r"a) $AB\perp CH$: $x+y+1=0$. $B$ là giao của $AB$ và $BN$: $B(-4;3)$.<br>b) Đường qua $A$ vuông góc với $BN$: $x-2y-5=0$; giao với $BN$ tại $I(-1;-3)$, suy ra $A'(-3;-4)$. $A'$ thuộc $BC$ (tính chất đường phân giác). $\overrightarrow{BA'}(1;-7)$: $7(x+4)+(y-3)=0\Leftrightarrow7x+y+25=0$."),
   E("Cho $d_1\\colon x-y-2=0$, $d_2\\colon2x+y-7=0$ và điểm $M(1;1)$. Viết phương trình đường thẳng qua $M$ cắt $d_1$, $d_2$ tại $A$, $B$ sao cho $M$ là trung điểm của $AB$.", r"$A(a;a-2)$, $B(b;7-2b)$. $a+b=2$ và $a-2+7-2b=2\Leftrightarrow a-2b=-3$. Giải được $b=\dfrac53$, $a=\dfrac13$. $A\left(\dfrac13;-\dfrac53\right)$, $\overrightarrow{AM}\left(\dfrac23;\dfrac83\right)$, chọn $\vec u(1;4)$: $4x-y-3=0$."),
   E(r"Một máy bay không người lái bay thẳng đều từ $A(-11;-2)$ đến $B(5;10)$ (đơn vị km). Trạm kiểm soát ở $O(0;0)$.<br>a) Tính khoảng cách ngắn nhất từ máy bay đến trạm trong suốt chuyến bay.<br>b) Trạm phát hiện được vật thể trong bán kính 6,25 km. Tính độ dài đoạn đường mà máy bay bị phát hiện.", r"a) $\overrightarrow{AB}(16;12)$, chọn $\vec n(3;-4)$: $AB\colon3x-4y+25=0$. Chân đường vuông góc kẻ từ $O$ là $H(-3;4)$, là trung điểm của đoạn $AB$ nên máy bay có đi qua $H$. Khoảng cách ngắn nhất là $OH=\dfrac{25}5=5$ (km).<br>b) Nửa đoạn đường bị phát hiện dài $\sqrt{6{,}25^2-5^2}=3{,}75$ (km), nhỏ hơn $HA=HB=10$ km. Đoạn đường cần tìm dài 7,5 km."),
  ]),
]
