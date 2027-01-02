# Toan 12 (KNTT, tap 1) - Bai 5. Ung dung dao ham de giai quyet mot so van de lien quan den thuc tien
from soan12 import *
from hinh import _svg, _ln
KEY = "toan12-bai5"


def _h(w, h, *ln, chu=()):
    s = "".join(_ln(a[:2], a[2:4], len(a) > 4) for a in ln)
    s += "".join('<text x="%s" y="%s" font-size="15" text-anchor="middle" fill="#111">%s</text>' % c for c in chu)
    return _svg(w, h, s)


PHIEU = [
 chon("td", "Hoạt động 1. Tốc độ thay đổi của một đại lượng", r"Một vật chuyển động thẳng với $s(t)=t^3-6t^2+9t$ ($s$ tính bằng mét, $t$ tính bằng giây, $t\ge0$).",
  r"""a) Vận tốc $v(t)=s'(t)=$ [[3t² − 12t + 9|3t² − 6t + 9|t² − 12t + 9]]
b) Vật đứng yên khi $t=$ [[1 và 3|2|0 và 3]]
c) Gia tốc $a(t)=v'(t)=$ [[6t − 12|6t − 6|3t − 12]]; vận tốc nhỏ nhất khi $t=$ [[2|1|3]]
d) Trong khoảng $1\lt t\lt3$, vận tốc [[âm|dương]], vật chuyển động [[ngược chiều dương|theo chiều dương]]""",
  r"Ghi nhớ: $f'(a)$ là <b>tốc độ thay đổi tức thời</b> của đại lượng $y=f(x)$ tại $x=a$. Với kinh tế, $C'(x)$ là chi phí biên, $R'(x)$ là doanh thu biên, $P'(x)$ là lợi nhuận biên.", P1),
 chon("tu", "Hoạt động 2. Các bước giải bài toán tối ưu", r"Người ta rào một mảnh vườn hình chữ nhật sát bờ sông (cạnh giáp sông không cần rào) bằng $100$ m lưới. Gọi $x$ (m) là độ dài cạnh vuông góc với bờ sông.",
  r"""a) Cạnh song song với bờ sông dài [[100 − 2x|100 − x|50 − x]] (m), điều kiện [[0 < x < 50|0 < x < 100|x > 50]]
b) Diện tích $S(x)=$ [[100x − 2x²|100x − x²|50x − x²]] (m²)
c) $S'(x)=0$ khi $x=$ [[25|50|20]]
d) Diện tích lớn nhất là [[1250|2500|625]] m²""",
  r"Các bước: 1) chọn ẩn $x$ và điều kiện; 2) viết đại lượng cần tối ưu theo $x$; 3) tìm giá trị lớn nhất hoặc nhỏ nhất trên tập điều kiện; 4) trả lời, kèm đơn vị."),
 chon("kt", "Hoạt động 3. Bài toán kinh tế", r"Một xưởng bán mỗi chiếc bàn giá $p=80-x$ (nghìn đồng) khi sản xuất $x$ chiếc mỗi ngày, $0\lt x\lt80$. Chi phí mỗi ngày là $C(x)=20x+300$ (nghìn đồng).",
  r"""a) Doanh thu $R(x)=$ [[80x − x²|80 − x²|80x]]
b) Lợi nhuận $P(x)=R(x)-C(x)=$ [[−x² + 60x − 300|−x² + 100x − 300|−x² + 60x + 300]]
c) Lợi nhuận lớn nhất khi $x=$ [[30|40|60]], bằng [[600|900|300]] nghìn đồng
d) Tại đó, doanh thu biên [[bằng|lớn hơn|nhỏ hơn]] chi phí biên.""",
  r"Nhận xét: khi lợi nhuận đạt cực đại thì $P'(x)=0$, tức $R'(x)=C'(x)$."),
 viet("b1", "Bài 1. Hộp không nắp", r"Từ tấm bìa hình vuông cạnh $24$ cm, người ta cắt ở bốn góc bốn hình vuông bằng nhau cạnh $x$ cm rồi gập lại thành hộp không nắp." + _h(220, 210, (20, 20, 200, 20), (200, 20, 200, 200), (200, 200, 20, 200), (20, 200, 20, 20), (55, 20, 55, 200, 1), (165, 20, 165, 200, 1), (20, 55, 200, 55, 1), (20, 165, 200, 165, 1), chu=[(37, 15, "x"), (110, 15, "24 − 2x")]) + "Tìm $x$ để thể tích hộp lớn nhất.",
  r"$V(x)=x(24-2x)^2$, $0 < x < 12$.<br>$V'(x)=(24-2x)(24-6x)=0\Leftrightarrow x=4$ (loại $x=12$).<br>$V'$ đổi dấu từ dương sang âm qua $x=4$ nên thể tích lớn nhất là $V(4)=4\cdot16^2=1024$ (cm³) khi $x=4$ cm.", P2),
 viet("b2", "Bài 2. Lon nước hình trụ", r"Một lon hình trụ có thể tích $V=54\pi$ cm³. Tìm bán kính đáy $r$ và chiều cao $h$ để diện tích toàn phần (lượng vật liệu) nhỏ nhất.",
  r"$\pi r^2h=54\pi\Rightarrow h=\dfrac{54}{r^2}$. $S(r)=2\pi r^2+2\pi rh=2\pi r^2+\dfrac{108\pi}{r}$, $r > 0$.<br>$S'(r)=4\pi r-\dfrac{108\pi}{r^2}=0\Leftrightarrow r^3=27\Leftrightarrow r=3$. Khi đó $h=6$ và $S$ nhỏ nhất bằng $54\pi$ cm²."),
 viet("vd", "Bài 3. Đi bộ và chèo thuyền", r"Bạn Nam ở trên thuyền tại điểm $A$ cách điểm gần nhất $B$ trên bờ thẳng $3$ km. Nam muốn đến điểm $C$ trên bờ, cách $B$ là $6$ km. Nam chèo thuyền với tốc độ $4$ km/h và đi bộ dọc bờ với tốc độ $5$ km/h. Nam nên cập bờ tại điểm $D$ cách $B$ bao nhiêu km để đến $C$ sớm nhất?",
  r"Đặt $BD=x$ $(0\le x\le6)$. Thời gian $T(x)=\dfrac{\sqrt{x^2+9}}{4}+\dfrac{6-x}{5}$.<br>$T'(x)=\dfrac{x}{4\sqrt{x^2+9}}-\dfrac15=0\Leftrightarrow5x=4\sqrt{x^2+9}\Leftrightarrow x=4$.<br>$T(0)=1{,}95$; $T(4)=1{,}65$; $T(6)=\dfrac{3\sqrt5}{4}\approx1{,}68$. Nam nên cập bờ tại điểm cách $B$ $4$ km.", P3),
]
BAI_TAP = [
 bo("toan12-bai5-cb", "Bài tập cơ bản", "Cơ bản", 40,
  mc=[
   C(r"Một vật chuyển động theo $s(t)=2t^3-3t$ (m), $t$ tính bằng giây. Vận tốc lúc $t=2$ là", ["$21$ m/s", "$10$ m/s", "$24$ m/s", "$13$ m/s"], r"$v(t)=6t^2-3$, $v(2)=21$.", "dh(2*x**3-3*x).subs(x,2)==21"),
   C(r"Một vật chuyển động theo $s(t)=t^3-4t^2$ (m). Gia tốc lúc $t=3$ giây là", ["$10$ m/s²", "$3$ m/s²", "$18$ m/s²", "$-9$ m/s²"], r"$a(t)=6t-8$, $a(3)=10$.", "dh(dh(x**3-4*x**2)).subs(x,3)==10"),
   C(r"Chi phí sản xuất $x$ sản phẩm là $C(x)=0{,}01x^2+5x+200$ (nghìn đồng). Chi phí biên tại $x=100$ là", ["$7$ nghìn đồng/sản phẩm", "$800$ nghìn đồng/sản phẩm", "$8$ nghìn đồng/sản phẩm", "$5$ nghìn đồng/sản phẩm"], r"$C'(x)=0{,}02x+5$, $C'(100)=7$.", "dh(x**2/100+5*x+200).subs(x,100)==7"),
   C(r"Hai số dương có tổng bằng $18$. Tích lớn nhất của hai số đó là", ["$81$", "$72$", "$162$", "$36$"], r"$P(x)=x(18-x)$ lớn nhất khi $x=9$.", "mx(x*(18-x),0,18)"),
   C(r"Trong các hình chữ nhật có diện tích $36$ cm², hình có chu vi nhỏ nhất có chu vi bằng", ["$24$ cm", "$26$ cm", "$30$ cm", "$12$ cm"], r"$P=2\left(x+\dfrac{36}{x}\right)$ nhỏ nhất khi $x=6$.", "gt(2*(x+36/x),6)==24 and dh(2*(x+36/x)).subs(x,6)==0"),
   C(r"Thể tích nước trong bể sau $t$ phút là $V(t)=300t-t^3$ (lít), $0\le t\le10$. Tốc độ nước chảy vào bể lúc $t=5$ là", ["$225$ lít/phút", "$1375$ lít/phút", "$275$ lít/phút", "$300$ lít/phút"], r"$V'(t)=300-3t^2$, $V'(5)=225$.", "dh(300*x-x**3).subs(x,5)==225"),
   C(r"Lợi nhuận khi bán $x$ sản phẩm là $P(x)=-x^2+80x-700$ (nghìn đồng). Lợi nhuận lớn nhất khi bán", ["$40$ sản phẩm", "$80$ sản phẩm", "$70$ sản phẩm", "$20$ sản phẩm"], r"$P'(x)=-2x+80=0\Leftrightarrow x=40$.", "dh(-x**2+80*x-700).subs(x,40)==0"),
   C(r"Độ cao của một quả bóng ném lên là $h(t)=2+20t-5t^2$ (m). Bóng đạt độ cao lớn nhất bằng", ["$22$ m", "$20$ m", "$32$ m", "$12$ m"], r"$h'(t)=20-10t=0\Leftrightarrow t=2$, $h(2)=22$.", "mx(2+20*x-5*x**2,0,4)==22"),
   C(r"Nhiệt độ cơ thể một bệnh nhân là $T(t)=37+0{,}6t-0{,}1t^2$ (°C), $t$ tính bằng giờ, $0\le t\le6$. Nhiệt độ cao nhất là", ["$37{,}9$ °C", "$38{,}5$ °C", "$37{,}6$ °C", "$38{,}1$ °C"], r"$T'(t)=0\Leftrightarrow t=3$, $T(3)=37{,}9$.", "gt(37+R(6,10)*x-x**2/10,3)==R(379,10)"),
   C(r"Quả cầu có bán kính $r$ thay đổi, thể tích $V=\dfrac43\pi r^3$. Tốc độ thay đổi của $V$ theo $r$ khi $r=2$ cm là", [r"$16\pi$ cm³/cm", r"$\dfrac{32\pi}{3}$ cm³/cm", r"$8\pi$ cm³/cm", r"$4\pi$ cm³/cm"], r"$V'(r)=4\pi r^2$, $V'(2)=16\pi$.", "dh(4*pi*x**3/3).subs(x,2)==16*pi"),
  ],
  tf=[
   D(r"Một chất điểm chuyển động thẳng với $s(t)=\dfrac13t^3-4t^2+12t$ (m), $0\le t\le8$ (giây).",
     T(r"Vận tốc ban đầu là $12$ m/s.", True, r"$v(t)=t^2-8t+12$, $v(0)=12$."),
     T(r"Chất điểm đứng yên tại $t=2$ và $t=6$.", True, r"$v(t)=(t-2)(t-6)$."),
     T(r"Gia tốc bằng $0$ khi $t=3$.", False, r"$a(t)=2t-8=0\Leftrightarrow t=4$."),
     T(r"Vận tốc nhỏ nhất bằng $-4$ m/s.", True, r"$v(4)=16-32+12=-4$.", "mn(x**2-8*x+12,0,8)==-4")),
   D(r"Một cửa hàng bán $x$ chiếc áo mỗi tuần ($0\lt x\lt120$) với giá $p=240-2x$ (nghìn đồng/chiếc); chi phí là $C(x)=40x+1000$ (nghìn đồng).",
     T(r"Doanh thu là $R(x)=240x-2x^2$ (nghìn đồng).", True, r"$R=px$."),
     T(r"Lợi nhuận là $P(x)=-2x^2+280x-1000$.", False, r"$P(x)=240x-2x^2-40x-1000=-2x^2+200x-1000$."),
     T(r"Lợi nhuận lớn nhất khi bán $50$ chiếc mỗi tuần.", True, r"$P'(x)=-4x+200=0\Leftrightarrow x=50$."),
     T(r"Lợi nhuận lớn nhất là $4$ triệu đồng mỗi tuần.", True, r"$P(50)=-5000+10000-1000=4000$ (nghìn đồng).", "mx(-2*x**2+200*x-1000,0,120)==4000")),
  ],
  sa=[
   S(r"Rào một khu đất hình chữ nhật bằng $80$ m lưới (rào cả bốn cạnh). Diện tích lớn nhất rào được là bao nhiêu mét vuông?", 400, r"$S=x(40-x)$ lớn nhất khi $x=20$.", "mx(x*(40-x),0,40)", "m²"),
   S(r"Một vật chuyển động theo $s(t)=-t^3+9t^2$ (m), $t$ tính bằng giây. Vận tốc lớn nhất của vật là bao nhiêu m/s?", 27, r"$v(t)=-3t^2+18t$ lớn nhất khi $t=3$, $v(3)=27$.", "gt(-3*x**2+18*x,3)", "m/s"),
   S(r"Số vi khuẩn sau $t$ giờ là $N(t)=1000+60t^2-t^3$, $0\le t\le40$. Sau bao nhiêu giờ số vi khuẩn tăng nhanh nhất?", 20, r"$N'(t)=120t-3t^2$ lớn nhất khi $120-6t=0\Leftrightarrow t=20$.", "solve(dh(dh(1000+60*x**2-x**3)),x)[0]", "giờ"),
  ],
  es=[
   L(r"Một trang sách hình chữ nhật có diện tích $600$ cm². Lề trên và dưới mỗi lề $3$ cm, lề trái và phải mỗi lề $2$ cm. Tìm kích thước trang để phần in chữ có diện tích lớn nhất.", r"Chiều rộng $x$, chiều cao $\dfrac{600}{x}$, $4 < x < 100$. Phần in: $S=(x-4)\left(\dfrac{600}{x}-6\right)=624-6x-\dfrac{2400}{x}$.<br>$S'=-6+\dfrac{2400}{x^2}=0\Leftrightarrow x=20$. Vậy trang rộng $20$ cm, cao $30$ cm; phần in lớn nhất là $384$ cm².", "[expand((x-4)*(600/x-6))==624-6*x-2400/x, gt(624-6*x-2400/x,20)==384]"),
   L(r"Một bể chứa hình hộp chữ nhật không nắp có đáy là hình vuông, thể tích $32$ m³. Tìm kích thước bể để diện tích vật liệu (đáy và bốn mặt bên) nhỏ nhất.", r"Cạnh đáy $x$, chiều cao $\dfrac{32}{x^2}$. $S(x)=x^2+\dfrac{128}{x}$, $x > 0$.<br>$S'(x)=2x-\dfrac{128}{x^2}=0\Leftrightarrow x=4$. Cạnh đáy $4$ m, chiều cao $2$ m, diện tích nhỏ nhất $48$ m².", "[dh(x**2+128/x).subs(x,4)==0, gt(x**2+128/x,4)==48]"),
  ]),
 bo("toan12-bai5-lt", "Bài tập luyện thêm", "Vừa", 45,
  mc=[
   C(r"Cắt bốn góc của tấm tôn hình vuông cạnh $18$ cm bốn hình vuông cạnh $x$ cm rồi gập thành hộp không nắp. Thể tích lớn nhất của hộp là", ["$432$ cm³", "$400$ cm³", "$486$ cm³", "$324$ cm³"], r"$V=x(18-2x)^2$, $V'=(18-2x)(18-6x)=0\Leftrightarrow x=3$, $V(3)=432$.", "mx(x*(18-2*x)**2,0,9)==432"),
   C(r"Hình trụ có thể tích $16\pi$ cm³, diện tích toàn phần nhỏ nhất khi bán kính đáy bằng", ["$2$ cm", "$4$ cm", r"$\sqrt[3]{16}$ cm", "$1$ cm"], r"$S=2\pi r^2+\dfrac{32\pi}{r}$, $S'=0\Leftrightarrow r^3=8$.", "dh(2*pi*x**2+32*pi/x).subs(x,2)==0"),
   C(r"Một khu nhà trọ có $50$ phòng. Giá thuê $2$ triệu đồng/tháng thì kín phòng; cứ tăng thêm $0{,}1$ triệu đồng thì trống thêm $2$ phòng. Để thu nhập lớn nhất, giá thuê mỗi phòng là", ["$2{,}25$ triệu đồng", "$2{,}5$ triệu đồng", "$2{,}1$ triệu đồng", "$3$ triệu đồng"], r"Giá $2+0{,}1x$: $f(x)=(2+0{,}1x)(50-2x)=-0{,}2x^2+x+100$, lớn nhất khi $x=2{,}5$.", "dh((2+x/10)*(50-2*x)).subs(x,R(5,2))==0"),
   C(r"Chi phí trung bình để sản xuất $x$ sản phẩm là $\overline C(x)=\dfrac{x^2+10x+400}{x}$ (nghìn đồng). Chi phí trung bình nhỏ nhất bằng", ["$50$ nghìn đồng", "$40$ nghìn đồng", "$20$ nghìn đồng", "$60$ nghìn đồng"], r"$\overline C(x)=x+10+\dfrac{400}{x}$ nhỏ nhất khi $x=20$, bằng $50$.", "gt(x+10+400/x,20)==50 and dh(x+10+400/x).subs(x,20)==0"),
   C(r"Nồng độ thuốc trong máu sau $t$ giờ tiêm là $C(t)=\dfrac{0{,}2t}{t^2+4}$ (mg/cm³). Nồng độ cao nhất khi", ["$t=2$ giờ", "$t=4$ giờ", "$t=1$ giờ", "$t=3$ giờ"], r"$C'(t)=\dfrac{0{,}2(4-t^2)}{(t^2+4)^2}=0\Leftrightarrow t=2$.", "ct(x/(x**2+4))==[(-2,'CT'),(2,'CD')]"),
   C(r"Hình chữ nhật nội tiếp nửa đường tròn bán kính $5$ cm, một cạnh nằm trên đường kính. Diện tích lớn nhất của hình chữ nhật là", ["$25$ cm²", r"$\dfrac{25}{2}$ cm²", "$50$ cm²", r"$25\sqrt2$ cm²"], r"$S=2x\sqrt{25-x^2}\le x^2+25-x^2=25$, dấu bằng khi $x=\dfrac{5}{\sqrt2}$.", "simplify(gt(2*x*sqrt(25-x**2),5/sqrt(2)))==25"),
   C(r"Trong một mạch máu hình trụ, vận tốc máu tại điểm cách trục của mạch $r$ (cm) là $v(r)=500(0{,}04-r^2)$ (cm/s), $0\le r\le0{,}2$. Tốc độ thay đổi của vận tốc theo $r$ khi $r=0{,}1$ là", ["$-100$ (cm/s)/cm", "$100$ (cm/s)/cm", "$15$ (cm/s)/cm", "$-50$ (cm/s)/cm"], r"$v'(r)=-1000r$ nên $v'(0{,}1)=-100$. Dấu âm cho biết càng xa trục, máu chảy càng chậm.", "gt(dh(500*(R(4,100)-x**2)),R(1,10))"),
  ],
  tf=[
   D(r"Từ một sợi dây dài $60$ cm, người ta cắt thành hai đoạn: đoạn dài $x$ cm uốn thành hình vuông, đoạn còn lại uốn thành hình chữ nhật có chiều dài gấp đôi chiều rộng ($0\lt x\lt60$).",
     T(r"Cạnh hình vuông là $\dfrac x4$ (cm).", True, r"Chu vi hình vuông là $x$."),
     T(r"Chiều rộng hình chữ nhật là $\dfrac{60-x}{6}$ (cm).", True, r"Chu vi $2(a+2a)=6a=60-x$."),
     T(r"Tổng diện tích là $S(x)=\dfrac{x^2}{16}+\dfrac{(60-x)^2}{36}$.", False, r"Diện tích hình chữ nhật là $2a^2=\dfrac{(60-x)^2}{18}$."),
     T(r"Tổng diện tích nhỏ nhất khi $x=\dfrac{480}{17}$.", True, r"$S'=\dfrac x8-\dfrac{60-x}{9}=0\Leftrightarrow9x=480-8x\Leftrightarrow x=\dfrac{480}{17}$.", "solve(dh(x**2/16+(60-x)**2/18),x)==[R(480,17)]")),
   D(r"Số lượng cá trong hồ sau $t$ tháng là $N(t)=\dfrac{2000t+500}{t+5}$ (con), $t\ge0$.",
     T(r"Lúc đầu hồ có $100$ con cá.", True, r"$N(0)=\dfrac{500}{5}=100$."),
     T(r"Số cá luôn tăng theo thời gian.", True, r"$N'(t)=\dfrac{9500}{(t+5)^2} > 0$.", "simplify(dh((2000*x+500)/(x+5))*(x+5)**2)==9500"),
     T(r"Tốc độ tăng lúc $t=5$ là $95$ con/tháng.", True, r"$N'(5)=\dfrac{9500}{100}=95$."),
     T(r"Tốc độ tăng của đàn cá ngày càng lớn.", False, r"$N'(t)$ giảm dần khi $t$ tăng.")),
  ],
  sa=[
   S(r"Một công ty bán $x$ tấn sản phẩm mỗi tháng, thu được $R(x)=60x-x^2$ (triệu đồng), chi phí $C(x)=12x+100$ (triệu đồng). Lợi nhuận lớn nhất mỗi tháng là bao nhiêu triệu đồng?", 476, r"$P(x)=-x^2+48x-100$ lớn nhất khi $x=24$: $P(24)=476$.", "mx(-x**2+48*x-100,0,60)", "triệu đồng"),
   S(r"Một tàu chạy $200$ km với tốc độ $v$ km/h, mỗi giờ tốn chi phí $0{,}01v^2+25$ (trăm nghìn đồng). Tàu nên chạy với tốc độ bao nhiêu km/h để tổng chi phí nhỏ nhất?", 50, r"$C(v)=\dfrac{200}{v}(0{,}01v^2+25)=2v+\dfrac{5000}{v}$, $C'=0\Leftrightarrow v=50$.", "max(solve(dh(2*x+5000/x),x))", "km/h"),
   S(r"Hai vị trí $A$, $B$ cùng phía bờ sông thẳng, cách bờ lần lượt $3$ km và $5$ km; hai chân đường vuông góc cách nhau $6$ km. Đặt trạm bơm $M$ trên bờ sao cho $MA+MB$ nhỏ nhất. Giá trị nhỏ nhất đó bằng bao nhiêu km?", 10, r"Lấy $A'$ đối xứng với $A$ qua bờ: $MA+MB=MA'+MB\ge A'B=\sqrt{6^2+8^2}=10$.", "sqrt(36+64)", "km"),
  ],
  es=[
   L(r"Một người nông dân rào khu đất hình chữ nhật diện tích $600$ m² và ngăn đôi bằng một hàng rào song song với một cạnh. Tìm kích thước khu đất để tổng chiều dài hàng rào nhỏ nhất.", r"Cạnh song song với hàng rào ngăn là $x$ (m), cạnh kia là $\dfrac{600}{x}$. Tổng chiều dài $L(x)=3x+\dfrac{1200}{x}$, $x > 0$.<br>$L'(x)=3-\dfrac{1200}{x^2}=0\Leftrightarrow x=20$. Khu đất $20$ m × $30$ m, $L$ nhỏ nhất bằng $120$ m.", "[dh(3*x+1200/x).subs(x,20)==0, gt(3*x+1200/x,20)==120]"),
   L(r"Một cửa hàng bán được $60$ chiếc quạt mỗi tuần với giá $500$ nghìn đồng/chiếc. Cứ giảm giá $10$ nghìn đồng mỗi chiếc thì số quạt bán được tăng thêm $4$ chiếc mỗi tuần.<br>a) Tìm hàm cầu $p(x)$ (giá mỗi chiếc khi bán được $x$ chiếc mỗi tuần), biết $p(x)$ là hàm số bậc nhất.<br>b) Bán với giá bao nhiêu thì doanh thu lớn nhất?<br>c) Nếu giá vốn là $300$ nghìn đồng/chiếc thì bán với giá bao nhiêu để lợi nhuận lớn nhất?", r"a) Bán thêm $x-60$ chiếc ứng với giảm $\dfrac{10}{4}(x-60)$ nghìn đồng: $p(x)=500-2{,}5(x-60)=650-2{,}5x$.<br>b) $R(x)=650x-2{,}5x^2$, $R'(x)=650-5x=0\Leftrightarrow x=130$. Giá $p(130)=325$ nghìn đồng.<br>c) $P(x)=R(x)-300x=350x-2{,}5x^2$, $P'(x)=350-5x=0\Leftrightarrow x=70$. Giá $p(70)=475$ nghìn đồng, lợi nhuận $12\,250$ nghìn đồng mỗi tuần."),
  ]),
 bo("toan12-bai5-vd", "Bài tập vận dụng", "Nâng cao", 35,
  mc=[
   C(r"Hình nón có đường sinh $6$ cm. Thể tích lớn nhất của khối nón khi chiều cao bằng", [r"$2\sqrt3$ cm", r"$3\sqrt2$ cm", "$3$ cm", r"$2\sqrt6$ cm"], r"$V=\dfrac{\pi}{3}(36-h^2)h$, $V'=\dfrac\pi3(36-3h^2)=0\Leftrightarrow h=2\sqrt3$.", "simplify(dh((36-x**2)*x).subs(x,2*sqrt(3)))==0"),
   C(r"Dựng khối trụ nội tiếp mặt cầu bán kính $3$. Thể tích lớn nhất của khối trụ là", [r"$12\sqrt3\,\pi$", r"$36\pi$", r"$18\pi$", r"$6\sqrt3\,\pi$"], r"Chiều cao $h$, $r^2=9-\dfrac{h^2}{4}$: $V=\pi\left(9h-\dfrac{h^3}{4}\right)$, $V'=0\Leftrightarrow h=2\sqrt3$, $V=\pi(18\sqrt3-6\sqrt3)=12\sqrt3\,\pi$.", "simplify(gt(9*x-x**3/4,2*sqrt(3)))==12*sqrt(3)"),
   C(r"Hàm cầu của một sản phẩm là $p(x)=240-3x$ (nghìn đồng), trong đó $x$ là số sản phẩm bán được; hàm chi phí là $C(x)=x^2+40x+500$ (nghìn đồng). Lợi nhuận lớn nhất khi bán được", ["$25$ sản phẩm", "$40$ sản phẩm", "$50$ sản phẩm", "$20$ sản phẩm"], r"$P(x)=x(240-3x)-(x^2+40x+500)=-4x^2+200x-500$, $P'(x)=-8x+200=0\Leftrightarrow x=25$.", "solve(dh(x*(240-3*x)-(x**2+40*x+500)),x)[0]"),
  ],
  tf=[
   D(r"Người ta đặt ống dẫn nước từ trạm $A$ trên đảo, cách điểm gần nhất $B$ trên bờ thẳng $4$ km, tới nhà máy $C$ trên bờ với $BC=10$ km. Ống đặt dưới nước tốn $5$ tỉ đồng/km, trên bờ $3$ tỉ đồng/km. Ống chạy thẳng từ $A$ đến $D$ trên đoạn $BC$ rồi dọc bờ đến $C$, $BD=x$ (km).",
     T(r"Chi phí là $f(x)=5\sqrt{x^2+16}+3(10-x)$ (tỉ đồng).", True, r"$AD=\sqrt{x^2+16}$, $DC=10-x$."),
     T(r"Nếu $x=0$, chi phí là $50$ tỉ đồng.", True, r"$5\cdot4+3\cdot10=50$."),
     T(r"Chi phí nhỏ nhất khi $x=4$.", False, r"$f'(x)=\dfrac{5x}{\sqrt{x^2+16}}-3=0\Leftrightarrow25x^2=9x^2+144\Leftrightarrow x=3$.", "dh(5*sqrt(x**2+16)+3*(10-x)).subs(x,4)==0"),
     T(r"Chi phí nhỏ nhất là $46$ tỉ đồng.", True, r"$f(3)=25+21=46$.", "gt(5*sqrt(x**2+16)+3*(10-x),3)==46")),
  ],
  sa=[
   S(r"Một cửa sổ gồm hình chữ nhật phía dưới và nửa hình tròn phía trên (đường kính là cạnh hình chữ nhật), chu vi cửa sổ bằng $8$ m. Để diện tích lớn nhất, bán kính nửa hình tròn là bao nhiêu mét (làm tròn đến hàng phần trăm)?", 1.12, r"Chiều cao hình chữ nhật $h=\dfrac{8-2r-\pi r}{2}$. $S=2rh+\dfrac{\pi r^2}{2}=8r-2r^2-\dfrac{\pi r^2}{2}$, $S'=8-4r-\pi r=0\Leftrightarrow r=\dfrac{8}{4+\pi}\approx1{,}12$.", "tron(8/(4+pi),2)", "m"),
  ],
  es=[
   L(r"Một công ty du lịch tổ chức tour: nếu đoàn có $40$ người thì giá $2$ triệu đồng/người; cứ thêm $1$ người (so với $40$) thì giá mỗi người giảm $20$ nghìn đồng. Đoàn có bao nhiêu người thì công ty thu được nhiều tiền nhất, và thu được bao nhiêu?", r"Thêm $x$ người, $0\le x\le100$: $T(x)=(40+x)(2000-20x)=-20x^2+1200x+80\,000$ (nghìn đồng).<br>$T'(x)=-40x+1200=0\Leftrightarrow x=30$. Đoàn $70$ người, thu $T(30)=98\,000$ nghìn đồng $=98$ triệu đồng.", "mx((40+x)*(2000-20*x),0,100)==98000"),
  ]),
]
