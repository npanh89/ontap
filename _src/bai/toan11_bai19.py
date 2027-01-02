# Toan 11 (KNTT, tap 2) - Bai 19. Logarit: phieu hoc tap + bai tap
from t11 import *
KEY = "toan11-bai19"
PHIEU = [
 chon("kn", "Hoạt động 1. Khái niệm lôgarit", r"Chọn kết quả thích hợp cho mỗi chỗ trống.", r"""
  a) Số $x$ thỏa mãn $2^x=8$ là [[3|4|2]]; số $x$ thỏa mãn $2^x=\dfrac14$ là [[−2|2|1/2]].
  b) Với $a>0$, $a\ne1$, $M>0$: số thực $\alpha$ để $a^\alpha=M$ gọi là lôgarit cơ số $a$ của $M$, kí hiệu $\log_aM$. Vậy $\alpha=\log_aM$ khi và chỉ khi [[aᵅ = M|Mᵅ = a|αᵃ = M]].
  c) Áp dụng: $\log_28=$ [[3|4|1/3]] ; $\log_5\dfrac1{25}=$ [[−2|2|−5]] ; $\log_93=$ [[1/2|2|3]].
  d) Biểu thức $\log_2(-4)$ [[không có nghĩa|bằng −2|bằng 2]] vì $2^x$ luôn [[dương|âm|bằng 0]].
  e) Từ định nghĩa: $\log_a1=$ [[0|1|a]] ; $\log_aa=$ [[1|0|a]] ; $a^{\log_aM}=$ [[M|a|log M]] ; $\log_aa^\alpha=$ [[α|a|aᵅ]].""", phan=I),
 chon("tc", "Hoạt động 2. Tính chất của lôgarit", r"Cho $M=2^3$, $N=2^5$. Tính rồi so sánh để tìm ra quy tắc.", r"""
  a) $\log_2(MN)=$ [[8|15|2]] và $\log_2M+\log_2N=$ [[8|15|2]].
  b) $\log_2\dfrac MN=$ [[−2|2|3/5]] và $\log_2M-\log_2N=$ [[−2|2|3/5]].
  c) Tổng quát, với $a>0$, $a\ne1$, $M>0$, $N>0$:
  $\log_a(MN)$ => [[logₐM + logₐN|logₐM · logₐN|logₐ(M + N)]]
  $\log_a\dfrac MN$ => [[logₐM − logₐN|logₐM : logₐN|logₐ(M − N)]]
  $\log_aM^\alpha$ => [[α·logₐM|(logₐM)ᵅ|α + logₐM]]""", ghi=r"Lưu ý: $\log_a(M+N)$ không bằng $\log_aM+\log_aN$."),
 chon("dcs", "Hoạt động 3. Đổi cơ số, lôgarit thập phân, lôgarit tự nhiên", r"Điền để hoàn thành công thức và ví dụ.", r"""
  a) Công thức đổi cơ số: $\log_aM=\dfrac{\log_bM}{\log_ba}$. Vậy $\log_83=$ [[(log₂3)/3|3·log₂3|(log₂3)/8]] vì $\log_28=3$.
  b) Đặc biệt: $\log_ab\cdot\log_ba=$ [[1|0|ab]] ; $\log_{a^\alpha}M=$ [[(1/α)·logₐM|α·logₐM|logₐM − α]] (với $\alpha\ne0$).
  c) Lôgarit thập phân $\log M$ có cơ số [[10|e|2]], lôgarit tự nhiên $\ln M$ có cơ số [[e|10|2]], với $e\approx$ [[2,718|3,142|1,618]].
  d) $\log1000=$ [[3|100|10]] ; $\ln e^5=$ [[5|e|1]] ; $\log0,01=$ [[−2|2|−1]]."""),
 viet("b1", "Bài 1. Tính giá trị", r"Không dùng máy tính cầm tay, hãy tính:<br>a) $A=\log_3\dfrac1{27}+\log_{\frac12}8+\log_{25}5$;<br>b) $B=\log_618+\log_62$;<br>c) $C=2\log_510-\log_54$.",
      r"a) $A=-3+(-3)+\dfrac12=-\dfrac{11}2$.<br>b) $B=\log_6(18\cdot2)=\log_636=2$.<br>c) $C=\log_5\dfrac{10^2}{4}=\log_525=2$.", phan=II),
 viet("b2", "Bài 2. Biểu diễn theo một lôgarit", r"Cho $a=\log_23$, $b=\log_25$. Biểu diễn theo $a$ và $b$:<br>a) $\log_245$; &nbsp; b) $\log_2\dfrac{27}{20}$; &nbsp; c) $\log_615$.",
      r"a) $\log_2(3^2\cdot5)=2a+b$.<br>b) $\log_227-\log_220=3a-(2+b)=3a-b-2$.<br>c) $\dfrac{\log_215}{\log_26}=\dfrac{a+b}{1+a}$."),
 viet("b3", "Bài 3. Tìm chỗ sai", r"Bạn Minh viết: $\log_2(8+8)=\log_28+\log_28=3+3=6$. Em hãy chỉ ra chỗ sai và tính lại cho đúng.",
      r"Minh đã dùng nhầm $\log_a(M+N)=\log_aM+\log_aN$. Quy tắc đúng là $\log_a(MN)=\log_aM+\log_aN$.<br>Tính lại: $\log_2(8+8)=\log_216=4$."),
 viet("vd", "Bài 4. Độ pH của dung dịch", r"Độ pH của một dung dịch được tính theo công thức $\text{pH}=-\log[H^+]$, trong đó $[H^+]$ là nồng độ ion hydrogen (mol/lít).<br>a) Tính độ pH của nước cất có $[H^+]=10^{-7}$.<br>b) Tính độ pH của cốc nước chanh có $[H^+]=0,004$ (làm tròn đến chữ số thập phân thứ nhất).<br>c) Một mẫu nước mưa có pH bằng 5. Nồng độ ion hydrogen của mẫu này gấp bao nhiêu lần nước cất?",
      r"a) $\text{pH}=-\log10^{-7}=7$.<br>b) $\text{pH}=-\log0,004\approx2,4$.<br>c) $[H^+]=10^{-5}$, gấp $\dfrac{10^{-5}}{10^{-7}}=100$ lần nước cất.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 45, mc=[
  C(r"Với $a>0$, $a\ne1$, $M>0$, khẳng định $\alpha=\log_aM$ tương đương với", r"$a^\alpha=M$", [r"$M^\alpha=a$", r"$\alpha^a=M$", r"$a^M=\alpha$"], r"Theo định nghĩa, $\log_aM$ là số $\alpha$ sao cho $a^\alpha=M$."),
  C(r"Giá trị của $\log_264$ là", "$6$", ["$8$", "$32$", "$5$"], r"$2^6=64$ nên $\log_264=6$."),
  C(r"Giá trị của $\log_3\dfrac19$ là", "$-2$", ["$2$", r"$\dfrac13$", "$-3$"], r"$\dfrac19=3^{-2}$ nên $\log_3\dfrac19=-2$."),
  C(r"Biểu thức nào sau đây <b>không</b> có nghĩa?", r"$\log_3(-9)$", [r"$\log_{\frac13}9$", r"$\log_91$", r"$\log_3\dfrac19$"], r"Chỉ có lôgarit của số dương, mà $-9<0$."),
  C(r"Với $a>0$, $a\ne1$, giá trị của $\log_aa^4$ là", "$4$", [r"$\dfrac14$", "$4a$", "$a^4$"], r"$\log_aa^\alpha=\alpha$."),
  C(r"Giá trị của $5^{\log_57}$ là", "$7$", ["$5$", "$35$", r"$\log_57$"], r"$a^{\log_aM}=M$."),
  C(r"Với $x$, $y$ là các số thực dương, khẳng định nào đúng?", r"$\log(xy)=\log x+\log y$", [r"$\log(x+y)=\log x+\log y$", r"$\log(xy)=\log x\cdot\log y$", r"$\log\dfrac xy=\dfrac{\log x}{\log y}$"], r"Lôgarit của một tích bằng tổng các lôgarit."),
  C(r"Giá trị của $\log_420-\log_45$ là", "$1$", ["$4$", "$2$", r"$\log_415$"], r"$\log_4\dfrac{20}5=\log_44=1$."),
  C(r"Với $a>0$, biểu thức $\log_2a^3$ bằng", r"$3\log_2a$", [r"$\dfrac13\log_2a$", r"$(\log_2a)^3$", r"$3+\log_2a$"], r"$\log_aM^\alpha=\alpha\log_aM$."),
  C(r"Với $a>0$, biểu thức $\log_2(8a)$ bằng", r"$3+\log_2a$", [r"$3\log_2a$", r"$8\log_2a$", r"$8+\log_2a$"], r"$\log_2(8a)=\log_28+\log_2a=3+\log_2a$."),
  C(r"Lôgarit tự nhiên của số dương $M$ là lôgarit của $M$ với cơ số", "$e$", ["$10$", "$2$", r"$\pi$"], r"$\ln M=\log_eM$, với $e\approx2,71828$."),
  C(r"Giá trị của $\log100$ là", "$2$", ["$10$", "$1$", "$50$"], r"$\log100=\log10^2=2$."),
  C(r"Với $a$, $b$ dương và khác 1, tích $\log_ab\cdot\log_ba$ bằng", "$1$", ["$0$", "$ab$", r"$\log_a b^2$"], r"$\log_ba=\dfrac1{\log_ab}$."),
  C(r"Theo công thức đổi cơ số, $\log_75$ bằng", r"$\dfrac{\ln5}{\ln7}$", [r"$\dfrac{\ln7}{\ln5}$", r"$\ln\dfrac57$", r"$\ln5-\ln7$"], r"$\log_aM=\dfrac{\log_bM}{\log_ba}$ với $b=e$."),
 ], tf=[
  F(r"Xét các khẳng định về lôgarit.", (r"$\log_71=0$.", 1, r"$7^0=1$."), (r"$\log_{0,5}4=2$.", 0, r"$0,5^{-2}=4$ nên $\log_{0,5}4=-2$."), (r"$\log_2(-8)=-3$.", 0, r"Số âm không có lôgarit."), (r"$\log_{16}4=\dfrac12$.", 1, r"$16^{\frac12}=4$.")),
  F(r"Cho hai số dương $a$, $b$ thỏa mãn $\log_3a=2$, $\log_3b=-1$.", (r"$a=9$.", 1, r"$a=3^2=9$."), (r"$b=-3$.", 0, r"$b=3^{-1}=\dfrac13$."), (r"$\log_3(ab)=1$.", 1, r"$2+(-1)=1$."), (r"$\log_3\dfrac ab=1$.", 0, r"$2-(-1)=3$.")),
 ], sa=[
  S(r"Tính $\log_2\dfrac1{32}$.", -5, r"$\dfrac1{32}=2^{-5}$."),
  S(r"Tính $\log_{27}9$ nhân với 6.", 4, r"$\log_{27}9=\dfrac{\log_39}{\log_327}=\dfrac23$. Nhân 6 được 4."),
  S(r"Tính $\log_{12}6+\log_{12}24$.", 2, r"$\log_{12}(6\cdot24)=\log_{12}144=2$."),
  S(r"Tính $\ln e^3-\log0,1$.", 4, r"$3-(-1)=4$."),
 ], es=[
  E(r"Tính:<br>a) $\log_5125$; &nbsp; b) $\log_{\frac13}81$; &nbsp; c) $\log_2\sqrt[3]4$; &nbsp; d) $9^{\log_35}$.", r"a) $3$.<br>b) $81=\left(\dfrac13\right)^{-4}$ nên kết quả là $-4$.<br>c) $\sqrt[3]4=2^{\frac23}$ nên kết quả là $\dfrac23$.<br>d) $9^{\log_35}=\left(3^{\log_35}\right)^2=25$."),
  E(r"Viết mỗi biểu thức sau thành một lôgarit:<br>a) $\log_53+\log_54-\log_56$; &nbsp; b) $2\log_26-\log_29+1$.", r"a) $\log_5\dfrac{3\cdot4}6=\log_52$.<br>b) $\log_2\dfrac{36}9+\log_22=\log_2(4\cdot2)=\log_28$ (bằng 3)."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Với $a>0$, $a\ne1$, giá trị của $\log_a\left(a^2\sqrt a\right)$ là", r"$\dfrac52$", ["$1$", r"$\dfrac32$", "$3$"], r"$a^2\cdot a^{\frac12}=a^{\frac52}$."),
  C(r"Với $a>0$, $a\ne1$, giá trị của $\log_{a^3}a$ là", r"$\dfrac13$", ["$3$", "$-3$", r"$-\dfrac13$"], r"$\log_{a^3}a=\dfrac13\log_aa=\dfrac13$."),
  C(r"Cho $\log_32=a$. Khi đó $\log_318$ bằng", "$a+2$", ["$2a$", "$a+9$", "$2a+1$"], r"$\log_3(2\cdot3^2)=a+2$."),
  C(r"Cho $\log_25=a$. Khi đó $\log_425$ bằng", "$a$", ["$2a$", "$a^2$", r"$\dfrac a2$"], r"$\log_{2^2}5^2=\dfrac22\log_25=a$."),
  C(r"Cho $\log_23=a$. Khi đó $\log_912$ bằng", r"$\dfrac{a+2}{2a}$", [r"$\dfrac{a+2}{a}$", r"$\dfrac{2a}{a+2}$", r"$\dfrac{2a+1}{2a}$"], r"$\log_912=\dfrac{\log_212}{\log_29}=\dfrac{2+a}{2a}$."),
  C(r"Cho $a$, $b$ dương thỏa mãn $a^2b^3=32$. Giá trị của $2\log_2a+3\log_2b$ là", "$5$", ["$32$", "$4$", "$6$"], r"$2\log_2a+3\log_2b=\log_2(a^2b^3)=\log_232=5$."),
  C(r"Với $a>0$, biểu thức $\ln(7a)-\ln(3a)$ bằng", r"$\ln\dfrac73$", [r"$\ln(4a)$", r"$\dfrac{\ln7}{\ln3}$", r"$\dfrac{\ln(7a)}{\ln(3a)}$"], r"$\ln\dfrac{7a}{3a}=\ln\dfrac73$."),
  C(r"Với $a>0$, $a\ne1$, $\log_ab=3$, giá trị của $\log_{\sqrt a}b^2$ là", "$12$", ["$3$", "$6$", "$18$"], r"$\log_{a^{1/2}}b^2=2\cdot2\log_ab=12$."),
  C(r"Giá trị của $\log_23\cdot\log_34\cdot\log_48$ là", "$3$", ["$2$", "$8$", "$4$"], r"$\log_23\cdot\log_34=\log_24$; $\log_24\cdot\log_48=\log_28=3$."),
  C(r"Nếu $\log_2x=3\log_2a+2\log_2b$ ($a$, $b$, $x$ dương) thì $x$ bằng", "$a^3b^2$", ["$3a+2b$", "$a^3+b^2$", "$6ab$"], r"$3\log_2a+2\log_2b=\log_2(a^3b^2)$."),
 ], tf=[
  F(r"Cho $a=\log_32$, $b=\log_35$.", (r"$\log_310=a+b$.", 1, r"$\log_3(2\cdot5)=a+b$."), (r"$\log_320=a^2+b$.", 0, r"$\log_3(2^2\cdot5)=2a+b$."), (r"$\log_3\dfrac{45}2=2+b-a$.", 1, r"$\log_3(9\cdot5)-\log_32=2+b-a$."), (r"$\log_52=\dfrac ba$.", 0, r"$\log_52=\dfrac{\log_32}{\log_35}=\dfrac ab$.")),
  F(r"Với $x>0$, xét các biến đổi sau.", (r"$\log_2x^2=2\log_2x$.", 1, r"Tính chất lôgarit của lũy thừa, $x>0$."), (r"$\log_4x=2\log_2x$.", 0, r"$\log_4x=\dfrac12\log_2x$."), (r"$\log_{\frac12}x=-\log_2x$.", 1, r"$\log_{2^{-1}}x=-\log_2x$."), (r"$\log_2x+\log_4x=\log_2x^{\frac32}$.", 1, r"$\log_2x+\dfrac12\log_2x=\dfrac32\log_2x$.")),
 ], sa=[
  S(r"Cho $\log_ab=2$ và $\log_ac=5$ ($a>0$, $a\ne1$, $b$, $c$ dương). Tính $\log_a\dfrac{b^3}{c}$.", 1, r"$3\cdot2-5=1$."),
  S(r"Tính $4^{\log_23}+\log_{\sqrt2}8$.", 15, r"$4^{\log_23}=3^2=9$; $\log_{\sqrt2}8=\dfrac3{1/2}=6$. Tổng là 15."),
  S(r"Biết $\log_x16=\dfrac43$ với $x>0$, $x\ne1$. Tìm $x$.", 8, r"$x^{\frac43}=16$ nên $x=16^{\frac34}=8$."),
  S(r"Tính $\log_612$ (dùng máy tính cầm tay, làm tròn đến hàng phần trăm).", 1.39, r"$\log_612=\dfrac{\ln12}{\ln6}\approx1,39$."),
 ], es=[
  E(r"Cho $a=\log2$, $b=\log3$. Biểu diễn theo $a$ và $b$: a) $\log72$; b) $\log5$; c) $\log_{15}8$.", r"a) $\log(2^3\cdot3^2)=3a+2b$.<br>b) $\log\dfrac{10}2=1-a$.<br>c) $\dfrac{\log8}{\log15}=\dfrac{3a}{b+1-a}$."),
  E(r"Rút gọn các biểu thức:<br>a) $A=\log_{\frac14}8\cdot\log_2\sqrt[3]{16}$;<br>b) $B=\log_a\dfrac{a^2\cdot\sqrt[3]{a^2}}{\sqrt{a}}$ với $a>0$, $a\ne1$.", r"a) $\log_{\frac14}8=-\dfrac32$; $\log_2\sqrt[3]{16}=\dfrac43$. Vậy $A=-2$.<br>b) Số mũ của $a$ là $2+\dfrac23-\dfrac12=\dfrac{13}6$. Vậy $B=\dfrac{13}6$."),
  E(r"Chứng minh rằng với $a$, $b$, $c$ dương và khác 1 thì $\log_ab\cdot\log_bc\cdot\log_ca=1$.", r"Đổi về cơ số $e$: $\dfrac{\ln b}{\ln a}\cdot\dfrac{\ln c}{\ln b}\cdot\dfrac{\ln a}{\ln c}=1$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
  C(r"Cho $a$, $b$ dương thỏa mãn $a^2+b^2=7ab$. Khẳng định nào đúng?", r"$2\log\dfrac{a+b}3=\log a+\log b$", [r"$\log\dfrac{a+b}3=\log a+\log b$", r"$2\log(a+b)=\log a+\log b$", r"$\log(a+b)=\dfrac72(\log a+\log b)$"], r"$(a+b)^2=9ab$ nên $\left(\dfrac{a+b}3\right)^2=ab$. Lấy lôgarit hai vế."),
  C(r"Mức cường độ âm tính theo công thức $L=10\log\dfrac I{I_0}$ (dB), với $I_0=10^{-12}$ W/m². Âm thanh có cường độ $I=10^{-5}$ W/m² có mức cường độ là", "70 dB", ["7 dB", "50 dB", "17 dB"], r"$L=10\log10^{7}=70$ (dB)."),
  C(r"Khi cường độ âm tăng gấp 100 lần thì mức cường độ âm $L=10\log\dfrac I{I_0}$ (dB)", "tăng thêm 20 dB", ["tăng gấp 100 lần", "tăng thêm 2 dB", "tăng gấp 20 lần"], r"$10\log\dfrac{100I}{I_0}=10\log100+10\log\dfrac I{I_0}=20+L$."),
  C(r"Số chữ số của $2^{100}$ khi viết trong hệ thập phân là (biết $\log2\approx0,30103$)", "$31$", ["$30$", "$100$", "$32$"], r"$\log2^{100}\approx30,103$ nên $10^{30}<2^{100}<10^{31}$, tức là có 31 chữ số."),
  C(r"Cho $\log_{12}27=a$. Khi đó $\log_616$ bằng", r"$\dfrac{4(3-a)}{3+a}$", [r"$\dfrac{4(3+a)}{3-a}$", r"$\dfrac{2(3-a)}{3+a}$", r"$\dfrac{3-a}{4(3+a)}$"], r"Đặt $t=\log_23$: $a=\dfrac{3t}{2+t}$ nên $t=\dfrac{2a}{3-a}$. $\log_616=\dfrac4{1+t}=\dfrac{4(3-a)}{3+a}$."),
 ], tf=[
  F(r"Độ lớn động đất theo thang Richter là $M=\log\dfrac A{A_0}$, với $A$ là biên độ rung chấn tối đa và $A_0$ là biên độ chuẩn không đổi.", (r"Nếu $A=1000A_0$ thì $M=3$.", 1, r"$\log1000=3$."), (r"Trận động đất 7 độ có biên độ $A=10^7A_0$.", 1, r"$\dfrac A{A_0}=10^M$."), (r"Trận 8 độ có biên độ gấp 2 lần trận 6 độ.", 0, r"Gấp $10^{8-6}=100$ lần."), (r"Biên độ tăng gấp đôi thì độ lớn tăng thêm khoảng 0,3 độ.", 1, r"Tăng thêm $\log2\approx0,301$.")),
 ], sa=[
  S(r"Cốc cà phê có nồng độ ion hydrogen $[H^+]=10^{-5}$ mol/lít. Theo công thức $\text{pH}=-\log[H^+]$, độ pH của cà phê là bao nhiêu?", 5, r"$\text{pH}=-\log10^{-5}=5$."),
  S(r"Gửi ngân hàng với lãi kép 6%/năm, số năm để số tiền gấp đôi là $n=\log_{1,06}2$. Tính $n$ (làm tròn đến hàng phần mười).", 11.9, r"$n=\dfrac{\ln2}{\ln1,06}\approx11,9$ (năm).", "năm"),
  S(r"Cho $x$, $y$ dương thỏa mãn $\log_2x+\log_4y=4$ và $\log_4x+\log_2y=5$. Tính $xy$.", 64, r"Cộng hai đẳng thức: $\dfrac32(\log_2x+\log_2y)=9$ nên $\log_2(xy)=6$, $xy=64$."),
  S(r"Độ cao $h$ (km) và áp suất không khí $p$ (mmHg) liên hệ bởi $h=-19,4\log\dfrac p{760}$. Tại nơi có áp suất 672,7 mmHg, độ cao là bao nhiêu kilômét (làm tròn đến hàng phần trăm)?", 1.03, r"$h=-19,4\cdot\log\dfrac{672,7}{760}\approx1,03$ (km).", "km"),
  S(r"Cho $a>1$, $b>1$ thỏa mãn $\log_ab+\log_ba=\dfrac{10}3$ và $b>a$. Tính $\log_ab$.", 3, r"Đặt $t=\log_ab>1$: $t+\dfrac1t=\dfrac{10}3$ nên $3t^2-10t+3=0$, $t=3$ (loại $t=\dfrac13$)."),
 ], es=[
  E(r"Cho $a$, $b$ dương thỏa mãn $4a^2+9b^2=13ab$. Chứng minh rằng $\log\dfrac{2a+3b}5=\dfrac12(\log a+\log b)$.", r"$(2a+3b)^2=4a^2+9b^2+12ab=25ab$ nên $\left(\dfrac{2a+3b}5\right)^2=ab$.<br>Lấy lôgarit thập phân hai vế: $2\log\dfrac{2a+3b}5=\log a+\log b$, suy ra điều phải chứng minh."),
  E(r"Một người đo mức cường độ âm của một chiếc máy khoan là 100 dB, tính theo $L=10\log\dfrac I{I_0}$.<br>a) Hai máy khoan như nhau cùng chạy thì cường độ âm là $2I$. Tính mức cường độ âm khi đó (làm tròn đến hàng đơn vị).<br>b) Cần bao nhiêu máy khoan như thế cùng chạy để mức cường độ âm là 110 dB?", r"a) $10\log\dfrac{2I}{I_0}=10\log2+100\approx103$ (dB).<br>b) Với $n$ máy: $10\log n+100=110$ nên $\log n=1$, $n=10$ (máy)."),
  E(r"Cho $\log_23=a$, $\log_37=b$. Biểu diễn $\log_{42}147$ theo $a$ và $b$.", r"$\log_27=\log_23\cdot\log_37=ab$.<br>$\log_{42}147=\dfrac{\log_2(3\cdot7^2)}{\log_2(2\cdot3\cdot7)}=\dfrac{a+2ab}{1+a+ab}$."),
  E(r"Cho ba số dương $a$, $b$, $c$ theo thứ tự lập thành cấp số nhân. Chứng minh rằng $\log a$, $\log b$, $\log c$ theo thứ tự lập thành cấp số cộng.", r"Vì $a$, $b$, $c$ lập thành cấp số nhân nên $b^2=ac$. Lấy lôgarit hai vế: $2\log b=\log a+\log c$.<br>Vậy $\log a$, $\log b$, $\log c$ lập thành cấp số cộng."),
 ]),
]
