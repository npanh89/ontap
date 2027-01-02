# Toan 11 (KNTT, tap 2) - Bai 18. Luy thua voi so mu thuc: phieu hoc tap + bai tap
import t11; from t11 import C, F, bo  # cac bo them sau viet bang t11.py
KEY = "toan11-bai18"
S = lambda q, a, e, unit="": dict(q=q, a=a, e=e, **({"unit": unit} if unit else {}))
E = lambda q, e: dict(q=q, e=e)
def hang(rows, k=0): return "".join(f'<div class="cd-row"><span>{t}</span>{{{i + k}}}</div>' for i, (t, _) in enumerate(rows))
VOTI = [("$2^{1{,}7}$", "3,2490"), ("$2^{1{,}73}$", "3,3173"), ("$2^{1{,}732}$", "3,3219"), ("$2^{1{,}7321}$", "3,3221"), (r"$2^{\sqrt3}$", "3,3220")]
CT = [(r"$a^m\cdot a^n$", "aᵐ⁺ⁿ"), (r"$\dfrac{a^m}{a^n}$", "aᵐ⁻ⁿ"), ("$(a^m)^n$", "aᵐⁿ"), ("$(ab)^m$", "aᵐ · bᵐ"), (r"$\left(\dfrac ab\right)^m$", "aᵐ / bᵐ")]
VDU = [(r"$2^{\frac12}\cdot2^{\frac32}$", "4"), (r"$\dfrac{3^{\sqrt5+2}}{3^{\sqrt5}}$", "9"), (r"$\left(5^{\sqrt2}\right)^{\sqrt2}$", "25"), (r"$4^{\frac13}\cdot2^{\frac13}$", "2"), (r"$\dfrac{48^{\frac14}}{3^{\frac14}}$", "2")]
PHIEU = [
 dict(phan="I. Hình thành kiến thức", id="kn", loai="chon", ten="Hoạt động 1. Số mũ nguyên, căn bậc n, số mũ hữu tỉ", de="Chọn kết quả thích hợp cho mỗi chỗ trống.",
      html=r"<p>a) Với $a\ne0$ và $n$ nguyên dương: $a^0=$ {0} ; $a^{-n}=$ {1}. Ví dụ: $2^{-4}=$ {2}</p><p>b) Các số thực $x$ thỏa mãn $x^4=16$ là {3}. Số thực $x$ thỏa mãn $x^3=-27$ là {4}.</p>"
           r"<p>c) Khi $n$ chẵn, mỗi số dương có {5} căn bậc $n$, số âm {6} căn bậc $n$. Khi $n$ lẻ, mỗi số thực có đúng {7} căn bậc $n$.</p><p>d) Với $a\gt0$: $\left(a^{\frac13}\right)^3=$ {8} nên $a^{\frac13}=$ {9}. Tổng quát, $a^{\frac mn}=$ {10} ($m$ nguyên, $n$ nguyên dương).</p>"
           r"<p>e) Nếu $a\gt1$ thì $a^{\alpha}\gt a^{\beta}\iff\alpha$ {11} $\beta$. Nếu $0\lt a\lt1$ thì $a^{\alpha}\gt a^{\beta}\iff\alpha$ {12} $\beta$.</p>",
      dap=["1", "1/aⁿ", "1/16", "2 và −2", "−3", "hai", "không có", "một", "a", "căn bậc ba của a", "căn bậc n của aᵐ", ">", "<"],
      ngan=[["0", "1", "a"], ["−aⁿ", "1/aⁿ", "aⁿ"], ["−16", "1/16", "−8"], ["2", "2 và −2", "4 và −4"], ["3", "−3", "−9"], ["một", "hai"], ["không có", "có một", "có hai"], ["một", "hai"], ["a", "a³", "3a"], ["căn bậc ba của a", "a/3", "a³"], ["căn bậc m của aⁿ", "căn bậc n của aᵐ"], [">", "<"], [">", "<"]]),
 dict(id="vt", loai="chon", ten="Hoạt động 2. Lũy thừa với số mũ vô tỉ", de=r"Biết $\sqrt3=1{,}7320508\ldots$ Dùng máy tính cầm tay, tìm giá trị gần đúng (làm tròn đến 4 chữ số thập phân).", html=hang(VOTI), dap=[d for _, d in VOTI], ngan=["3,2490", "3,3173", "3,3219", "3,3220", "3,3221"],
      ghi=r"Nhận xét: khi $r$ càng gần $\sqrt3$ thì $2^r$ càng gần $2^{\sqrt3}$."),
 dict(id="tc", loai="chon", ten="Hoạt động 3. Tính chất của lũy thừa", de=r"Với $a\gt0$, $b\gt0$ và $m$, $n$ là các số thực, chọn công thức đúng, sau đó áp dụng để tính.", html=hang(CT) + hang(VDU, 5), dap=[d for _, d in CT + VDU],
      ngan=[["aᵐ⁺ⁿ", "aᵐⁿ", "aᵐ⁻ⁿ"]] * 3 + [["aᵐ + bᵐ", "aᵐ · bᵐ"], ["aᵐ / bᵐ", "aᵐ − bᵐ"], ["2", "4", "8"], ["3", "9", "27"], ["5", "10", "25"], ["2", "8", "4"], ["2", "4", "16"]]),
 dict(phan="II. Luyện tập", id="b1", loai="viet", ten="Bài 1. Tính giá trị", o=True, de=r"Không dùng máy tính cầm tay, hãy tính:<br>a) $A=25^{\frac32}-\left(\dfrac18\right)^{-\frac23}+81^{\frac14}$;<br>b) $B=\dfrac{10^{3+\sqrt2}}{2^{2+\sqrt2}\cdot5^{1+\sqrt2}}$.",
      mau=r"a) $25^{\frac32}=5^3=125$; $\left(\dfrac18\right)^{-\frac23}=2^2=4$; $81^{\frac14}=3$. Vậy $A=125-4+3=124$.<br>b) $B=\dfrac{10^3\cdot10^{\sqrt2}}{2^2\cdot5\cdot2^{\sqrt2}\cdot5^{\sqrt2}}=\dfrac{1000\cdot10^{\sqrt2}}{20\cdot10^{\sqrt2}}=50$."),
 dict(id="b2", loai="viet", ten="Bài 2. Rút gọn biểu thức", o=True, de=r"Cho $a$ là số thực dương. Rút gọn:<br>a) $C=\dfrac{a^{\frac54}\cdot\sqrt[4]{a^3}}{\sqrt a}$;<br>b) $D=\left(a^{\sqrt5+2}\right)^{\sqrt5-2}\cdot\dfrac{a^{\sqrt7}}{a^{\sqrt7-2}}$.",
      mau=r"a) $C=a^{\frac54+\frac34-\frac12}=a^{\frac32}$.<br>b) $D=a^{(\sqrt5+2)(\sqrt5-2)}\cdot a^{2}=a\cdot a^2=a^3$."),
 dict(id="b3", loai="viet", ten="Bài 3. So sánh", o=True, de=r"Không dùng máy tính cầm tay, hãy so sánh:<br>a) $2^{3\sqrt3}$ và $2^{2\sqrt7}$;<br>b) $\left(\dfrac13\right)^{\sqrt8}$ và $\left(\dfrac13\right)^{3}$.",
      mau=r"a) $3\sqrt3=\sqrt{27}\lt\sqrt{28}=2\sqrt7$, cơ số $2\gt1$ nên $2^{3\sqrt3}\lt2^{2\sqrt7}$.<br>b) $\sqrt8\lt\sqrt9=3$, cơ số $0\lt\dfrac13\lt1$ nên bất đẳng thức đổi chiều: $\left(\dfrac13\right)^{\sqrt8}\gt\left(\dfrac13\right)^3$."),
 dict(phan="III. Vận dụng", id="vd", loai="viet", ten="Bài 4. Vi khuẩn sinh sôi", o=True, de=r"Trong điều kiện nuôi cấy thuận lợi, số lượng một loại vi khuẩn cứ sau 20 phút lại tăng gấp đôi. Ban đầu có 1000 con, số vi khuẩn sau $t$ phút được ước tính bởi công thức $N(t)=1000\cdot2^{\frac{t}{20}}$.<br>a) Tính số vi khuẩn sau 1 giờ.<br>b) Dùng máy tính cầm tay, tính số vi khuẩn sau 50 phút (làm tròn đến hàng đơn vị).<br>c) Số vi khuẩn sau 3 giờ gấp bao nhiêu lần số vi khuẩn sau 2 giờ?",
      mau=r"a) 1 giờ bằng 60 phút: $N(60)=1000\cdot2^3=8000$ (con).<br>b) $N(50)=1000\cdot2^{\frac52}\approx5657$ (con).<br>c) $\dfrac{N(180)}{N(120)}=\dfrac{2^9}{2^6}=8$ (lần)."),
]
BAI_TAP = [
 dict(id="toan11-bai18-1", subj="toan", title="Bài tập lũy thừa với số mũ thực", level="Vừa", time=60, note="6 trả lời ngắn · 9 tự luận, có lời giải từng câu", mc=[], tf=[], sa=[
  S(r"Không dùng máy tính cầm tay, hãy tính $\sqrt[4]{4}\cdot\sqrt[4]{64}$.", 4, r"$\sqrt[4]{4\cdot64}=\sqrt[4]{256}=\sqrt[4]{4^4}=4$."),
  S(r"Không dùng máy tính cầm tay, hãy tính $\dfrac{\sqrt[3]{-54}}{\sqrt[3]{2}}$.", -3, r"$\sqrt[3]{\dfrac{-54}2}=\sqrt[3]{-27}=-3$."),
  S(r"Không dùng máy tính cầm tay, hãy tính $\sqrt{\sqrt[3]{729}}$.", 3, r"$\sqrt[6]{729}=\sqrt[6]{3^6}=3$."),
  S(r"Không dùng máy tính cầm tay, hãy tính $16^{\frac34}+\left(\dfrac1{27}\right)^{-\frac23}-100^{0{,}5}$.", 7, r"$(2^4)^{\frac34}=8$; $(3^{-3})^{-\frac23}=9$; $\sqrt{100}=10$. Giá trị: $8+9-10=7$."),
  S(r"Không dùng máy tính cầm tay, hãy tính $\left(3^{\sqrt2+1}\right)^{\sqrt2-1}$.", 3, r"$3^{(\sqrt2+1)(\sqrt2-1)}=3^{2-1}=3$."),
  S(r"Không dùng máy tính cầm tay, hãy tính $\dfrac{6^{2+\sqrt5}}{2^{1+\sqrt5}\cdot3^{\sqrt5}}$.", 18, r"$\dfrac{36\cdot6^{\sqrt5}}{2\cdot2^{\sqrt5}\cdot3^{\sqrt5}}=\dfrac{36\cdot6^{\sqrt5}}{2\cdot6^{\sqrt5}}=18$."),
 ], es=[
  E(r"Tính:<br>a) $\left(\dfrac23\right)^{-3}$;<br>b) $(-4)^{-2}$;<br>c) $5^0+2^{-3}$;<br>d) $\sqrt[3]{-125}$;<br>e) $\sqrt[4]{\left(1-\sqrt2\right)^4}$.", r"a) $\left(\dfrac32\right)^3=\dfrac{27}8$.<br>b) $\dfrac{1}{(-4)^2}=\dfrac1{16}$.<br>c) $1+\dfrac18=\dfrac98$.<br>d) $\sqrt[3]{(-5)^3}=-5$.<br>e) $|1-\sqrt2|=\sqrt2-1$ (nhớ dấu giá trị tuyệt đối vì căn bậc chẵn)."),
  E(r"Viết các số liệu sau dưới dạng kí hiệu khoa học $a\cdot10^m$ (với $1\le a\lt10$, $m$ là số nguyên):<br>a) Khoảng cách trung bình từ Trái Đất đến Mặt Trời: khoảng $149\,600\,000$ km.<br>b) Đường kính của một loại virus: khoảng $0{,}000\,000\,12$ m.", r"a) $1{,}496\cdot10^8$ (km).<br>b) $1{,}2\cdot10^{-7}$ (m)."),
  E(r"Rút gọn các biểu thức sau (với $x\ne0$, $y\ne0$), viết kết quả không còn số mũ âm:<br>a) $A=\dfrac{x^4y^{-3}}{x^{-2}y^2}$;<br>b) $B=\left(\dfrac{x^{-2}y^3}{x\,y^{-1}}\right)^{-2}$.", r"a) $A=x^{4+2}y^{-3-2}=\dfrac{x^6}{y^5}$.<br>b) $B=\left(x^{-3}y^4\right)^{-2}=x^6y^{-8}=\dfrac{x^6}{y^8}$."),
  E(r"Cho $a$ là số thực dương.<br>a) Viết dưới dạng lũy thừa với số mũ hữu tỉ: $\sqrt[3]{a^2}$; $\dfrac{1}{\sqrt[5]{a^3}}$.<br>b) Viết dưới dạng căn thức: $7^{\frac25}$; $a^{-\frac34}$.", r"a) $a^{\frac23}$; $a^{-\frac35}$.<br>b) $\sqrt[5]{7^2}=\sqrt[5]{49}$; $\dfrac{1}{\sqrt[4]{a^3}}$."),
  E(r"Cho $a$, $b$, $x$ là các số thực dương.<br>a) Rút gọn $P=a^{\frac13}\cdot\sqrt a\cdot\sqrt[6]{a^7}$.<br>b) Rút gọn $Q=\dfrac{\left(a^{\sqrt3-1}\right)^{\sqrt3+1}}{a^{\sqrt5-3}\cdot a^{4-\sqrt5}}$.<br>c) Viết $M=\sqrt{x\cdot\sqrt[3]{x^2\cdot\sqrt x}}$ dưới dạng lũy thừa của $x$ với số mũ hữu tỉ.<br>d) Rút gọn $N=\dfrac{a^{\frac43}b+ab^{\frac43}}{\sqrt[3]a+\sqrt[3]b}$.",
    r"a) $P=a^{\frac13+\frac12+\frac76}=a^2$.<br>b) $Q=\dfrac{a^{3-1}}{a^{1}}=a$.<br>c) $x^2\sqrt x=x^{\frac52}$; $\sqrt[3]{x^{\frac52}}=x^{\frac56}$; $x\cdot x^{\frac56}=x^{\frac{11}6}$. Vậy $M=x^{\frac{11}{12}}$.<br>d) $N=\dfrac{ab\left(a^{\frac13}+b^{\frac13}\right)}{a^{\frac13}+b^{\frac13}}=ab$."),
  E(r"Không dùng máy tính cầm tay, hãy so sánh:<br>a) $3^{2\sqrt5}$ và $3^{3\sqrt2}$;<br>b) $\left(\sqrt2-1\right)^{\sqrt{10}}$ và $\left(\sqrt2-1\right)^3$;<br>c) $2^{300}$ và $3^{200}$.", r"a) $2\sqrt5=\sqrt{20}\gt\sqrt{18}=3\sqrt2$, cơ số $3\gt1$ nên $3^{2\sqrt5}\gt3^{3\sqrt2}$.<br>b) $\sqrt{10}\gt3$, cơ số $0\lt\sqrt2-1\lt1$ nên $\left(\sqrt2-1\right)^{\sqrt{10}}\lt\left(\sqrt2-1\right)^3$.<br>c) $2^{300}=8^{100}\lt9^{100}=3^{200}$."),
  E(r"Chị Lan gửi tiết kiệm 200 triệu đồng theo thể thức lãi kép, lãi suất không đổi $5\%$ một năm. (Kết quả tính theo triệu đồng, làm tròn đến chữ số thập phân thứ hai.)<br>a) Tính số tiền (cả vốn lẫn lãi) chị Lan thu được sau 3 năm nếu gửi theo kì hạn 3 tháng.<br>b) Nếu gửi theo kì hạn 12 tháng với cùng lãi suất trên thì sau 3 năm chị Lan thu được ít hơn bao nhiêu?", r"a) Lãi suất mỗi kì là $\dfrac{5\%}4=1{,}25\%$, có 12 kì: $200\cdot1{,}0125^{12}\approx232{,}15$ (triệu đồng).<br>b) Kì hạn 12 tháng: $200\cdot1{,}05^3=231{,}525$ (triệu đồng). Thu được ít hơn khoảng $0{,}63$ triệu đồng, tức khoảng 630 nghìn đồng."),
  E(r"Theo định luật III Kepler, chu kì $T$ (năm) của một hành tinh quay quanh Mặt Trời và khoảng cách trung bình $d$ (đơn vị thiên văn, AU) từ hành tinh đó đến Mặt Trời liên hệ bởi công thức $T=d^{\frac32}$. (Dùng máy tính cầm tay, làm tròn đến chữ số thập phân thứ hai.)<br>a) Sao Hỏa cách Mặt Trời trung bình $1{,}524$ AU. Tính chu kì của Sao Hỏa.<br>b) Biểu diễn $d$ theo $T$ dưới dạng lũy thừa. Từ đó tính khoảng cách trung bình từ Sao Mộc đến Mặt Trời, biết chu kì của Sao Mộc là $11{,}86$ năm.", r"a) $T=1{,}524^{\frac32}\approx1{,}88$ (năm).<br>b) $T^{\frac23}=\left(d^{\frac32}\right)^{\frac23}=d$ nên $d=T^{\frac23}$. Với Sao Mộc: $d=11{,}86^{\frac23}\approx5{,}20$ (AU)."),
  E(r"Cho số thực $x$ thỏa mãn $4^x+4^{-x}=14$. Tính giá trị của các biểu thức:<br>a) $E=2^x+2^{-x}$;<br>b) $F=8^x+8^{-x}$.", r"a) $E^2=4^x+2+4^{-x}=16$. Vì $E\gt0$ nên $E=4$.<br>b) $F=E^3-3E=64-12=52$."),
 ]),
]
S, E = t11.S, t11.E
BAI_TAP += [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Giá trị của $3^{-2}$ là", r"$\dfrac19$", ["$-9$", "$-6$", "$9$"], r"$3^{-2}=\dfrac1{3^2}=\dfrac19$."),
  C(r"Giá trị của $\left(\dfrac25\right)^{-1}$ là", r"$\dfrac52$", [r"$-\dfrac25$", r"$\dfrac25$", r"$-\dfrac52$"], r"Nghịch đảo của $\dfrac25$."),
  C(r"Giá trị của $\sqrt[3]{-64}$ là", "$-4$", ["$4$", "Không tồn tại", "$-8$"], r"$(-4)^3=-64$."),
  C(r"Số thực nào sau đây có đúng hai căn bậc 4?", "$81$", ["$-81$", "$0$", "$-16$"], r"Số dương có hai căn bậc chẵn đối nhau: $3$ và $-3$."),
  C(r"Với $a>0$, $\sqrt[5]{a^2}$ bằng", r"$a^{\frac25}$", [r"$a^{\frac52}$", r"$a^{10}$", r"$a^{-3}$"], r"$\sqrt[n]{a^m}=a^{\frac mn}$."),
  C(r"Giá trị của $27^{\frac23}$ là", "$9$", ["$18$", "$3$", "$6$"], r"$(3^3)^{\frac23}=3^2=9$."),
  C(r"Với $a>0$, $a^{\frac13}\cdot a^{\frac16}$ bằng", r"$\sqrt a$", [r"$a^{\frac1{18}}$", r"$a^{\frac29}$", "$a^2$"], r"$a^{\frac13+\frac16}=a^{\frac12}=\sqrt a$."),
  C(r"Với $a>0$, $\left(a^{\sqrt3}\right)^{\sqrt{12}}$ bằng", "$a^6$", [r"$a^{3\sqrt3}$", r"$a^{\sqrt{15}}$", "$a^{36}$"], r"$\sqrt3\cdot\sqrt{12}=\sqrt{36}=6$."),
  C(r"Khẳng định nào sau đây đúng?", r"$2^{\sqrt5}>2^{\sqrt3}$", [r"$2^{\sqrt5}<2^{\sqrt3}$", r"$0,5^{\sqrt5}>0,5^{\sqrt3}$", r"$0,5^{-2}<0,5^{-1}$"], r"Cơ số $2>1$ và $\sqrt5>\sqrt3$."),
  C(r"Với $a$, $b$ dương, khẳng định nào <b>sai</b>?", r"$a^x+b^x=(a+b)^x$", [r"$a^x\cdot b^x=(ab)^x$", r"$\dfrac{a^x}{b^x}=\left(\dfrac ab\right)^x$", r"$a^x\cdot a^y=a^{x+y}$"], r"Thử $x=2$: $a^2+b^2\ne(a+b)^2$."),
  C(r"Với số thực $a$ bất kì, $\sqrt[4]{a^4}$ bằng", "$|a|$", ["$a$", "$-a$", "$a^2$"], r"Căn bậc chẵn: $\sqrt[n]{a^n}=|a|$."),
  C(r"Lũy thừa nào sau đây có nghĩa?", r"$(-2)^{-3}$", [r"$0^{-1}$", r"$(-2)^{\frac12}$", r"$(-3)^{\sqrt2}$"], r"Số mũ nguyên âm cần cơ số khác 0; số mũ không nguyên cần cơ số dương."),
 ], tf=[
  F(r"Cho $a>0$.", (r"$a^{\frac34}=\sqrt[4]{a^3}$.", 1, r"Định nghĩa lũy thừa với số mũ hữu tỉ."), (r"$a^{-\frac12}=-\sqrt a$.", 0, r"$a^{-\frac12}=\dfrac1{\sqrt a}$."), (r"$\sqrt a\cdot\sqrt[3]a=a^{\frac56}$.", 1, r"$\dfrac12+\dfrac13=\dfrac56$."), (r"$\left(a^2\right)^{\frac12}=a^{\frac52}$.", 0, r"$\left(a^2\right)^{\frac12}=a$.")),
  F(r"So sánh các lũy thừa.", (r"$3^{1,5}>3^{1,4}$.", 1, r"Cơ số lớn hơn 1."), (r"$0,9^{5}>0,9^{4}$.", 0, r"Cơ số nhỏ hơn 1."), (r"$\pi^{-2}<1$.", 1, r"$\pi^{-2}=\dfrac1{\pi^2}<1$."), (r"$\left(\dfrac12\right)^{-3}<1$.", 0, r"$\left(\dfrac12\right)^{-3}=8$.")),
 ], sa=[
  S(r"Tính $8^{\frac43}$.", 16, r"$(2^3)^{\frac43}=2^4=16$."),
  S(r"Tính $0,25^{-\frac12}+\sqrt[3]{27}$.", 5, r"$\left(\dfrac14\right)^{-\frac12}=2$; tổng bằng 5."),
  S(r"Tính $\dfrac{5^{3+\sqrt2}}{5^{1+\sqrt2}}$.", 25, r"$5^{3+\sqrt2-1-\sqrt2}=5^2=25$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 40, mc=[
  C(r"Với $x>0$, $\sqrt{x\sqrt x}$ bằng", r"$x^{\frac34}$", [r"$x^{\frac14}$", r"$x^{\frac32}$", "$x$"], r"$\left(x^{\frac32}\right)^{\frac12}=x^{\frac34}$."),
  C(r"Với $a>0$, $\dfrac{a^2\cdot\sqrt[3]a}{\sqrt{a^3}}$ bằng", r"$a^{\frac56}$", [r"$a^{\frac76}$", r"$a^{\frac{23}6}$", r"$a^{\frac49}$"], r"$2+\dfrac13-\dfrac32=\dfrac56$."),
  C(r"Nếu $a^{\frac12}>a^{\frac13}$ ($a>0$) thì", "$a>1$", ["$0<a<1$", "$a=1$", "$a<1$"], r"$\dfrac12>\dfrac13$ và chiều bất đẳng thức giữ nguyên nên $a>1$."),
  C(r"Nếu $(a-1)^{-2}<(a-1)^{-1}$ với $a>1$ thì", "$a>2$", ["$1<a<2$", "$a>1$", "$a=2$"], r"$-2<-1$, chiều giữ nguyên nên $a-1>1$."),
  C(r"Với $a,b>0$, $\left(a^{\frac12}-b^{\frac12}\right)\left(a^{\frac12}+b^{\frac12}\right)$ bằng", "$a-b$", ["$a+b$", r"$\sqrt a-\sqrt b$", "$(a-b)^2$"], r"Hiệu hai bình phương."),
  C(r"Cho $2^x=5$. Giá trị của $8^x$ là", "$125$", ["$15$", "$20$", "$40$"], r"$8^x=(2^x)^3=125$."),
  C(r"Cho $a^{x}=3$ ($a>0$). Giá trị của $a^{2x}+a^{-x}$ là", r"$\dfrac{28}3$", ["$6$", r"$\dfrac{19}3$", "$12$"], r"$9+\dfrac13=\dfrac{28}3$."),
  C(r"Sắp xếp $a=2^{1,2}$, $b=4^{0,5}$, $c=\left(\dfrac12\right)^{-1,5}$ theo thứ tự tăng dần:", "$b<a<c$", ["$a<b<c$", "$c<a<b$", "$b<c<a$"], r"$b=2^1$; $a=2^{1,2}$; $c=2^{1,5}$."),
 ], tf=[
  F(r"Cho biểu thức $P=\left(\sqrt5+2\right)^{x}\cdot\left(\sqrt5-2\right)^{x}$.", (r"$P=1$ với mọi $x$.", 1, r"$(\sqrt5+2)(\sqrt5-2)=1$."), (r"$\sqrt5-2=\left(\sqrt5+2\right)^{-1}$.", 1, r"Tích của chúng bằng 1."), (r"$\left(\sqrt5-2\right)^3>\left(\sqrt5-2\right)^2$.", 0, r"$0<\sqrt5-2<1$."), (r"$\left(\sqrt5+2\right)^{2026}$ $\cdot\left(\sqrt5-2\right)^{2027}$ $=\sqrt5-2$.", 1, r"Tách một thừa số $\sqrt5-2$, phần còn lại bằng 1.")),
  F(r"Gửi 100 triệu đồng, lãi kép 6%/năm.", (r"Kì hạn 1 năm, sau 2 năm được $100\cdot1,06^2$ triệu đồng.", 1, r"Công thức lãi kép."), (r"Kì hạn 1 tháng, lãi suất mỗi kì là 6%.", 0, r"Mỗi kì là $\dfrac{6\%}{12}=0,5\%$."), (r"Kì hạn 6 tháng, sau 2 năm có 4 kì tính lãi.", 1, r"Mỗi năm 2 kì."), (r"Sau 2 năm, kì hạn 6 tháng cho ít tiền hơn kì hạn 1 năm.", 0, r"$1,03^4\approx1,1255>1,06^2=1,1236$.")),
 ], sa=[
  S(r"Với $a>0$, $\sqrt[3]{a^2\sqrt a}=a^{k}$. Tính $6k$.", 5, r"$a^{\frac52\cdot\frac13}=a^{\frac56}$ nên $6k=5$."),
  S(r"Cho $9^x+9^{-x}=23$. Tính $3^x+3^{-x}$.", 5, r"$(3^x+3^{-x})^2=23+2=25$."),
  S(r"Gửi 50 triệu đồng, lãi kép 6%/năm, kì hạn 1 tháng. Sau 2 năm có bao nhiêu triệu đồng (làm tròn đến hàng phần mười)?", 56.4, r"$50\cdot1,005^{24}\approx56,4$.", "triệu đồng"),
 ], es=[
  E(r"Rút gọn $A=\dfrac{a-b}{\sqrt a-\sqrt b}-\dfrac{a\sqrt a-b\sqrt b}{a-b}$ với $a$, $b$ dương, $a\ne b$.", r"Đặt $x=\sqrt a$, $y=\sqrt b$: $A=x+y-\dfrac{x^2+xy+y^2}{x+y}=\dfrac{xy}{x+y}=\dfrac{\sqrt{ab}}{\sqrt a+\sqrt b}$."),
  E(r"Chứng minh rằng $\sqrt{4+2\sqrt3}-\sqrt{4-2\sqrt3}=2$.", r"$4\pm2\sqrt3=(\sqrt3\pm1)^2$ nên vế trái bằng $(\sqrt3+1)-(\sqrt3-1)=2$."),
 ]),
]
