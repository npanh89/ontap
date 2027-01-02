# Toan 10 (KNTT, tap 2) - Bai 25. Nhi thuc Newton (n = 4, 5): phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai25"
PAS = '<div class="tkwrap"><table class="tk">' + "".join(f"<tr><th>{t}</th><td>{d}</td></tr>" for t, d in ((r"$n=0$", "1"), ("$n=1$", "1 &nbsp; 1"), ("$n=2$", "1 &nbsp; 2 &nbsp; 1"), ("$n=3$", "1 &nbsp; 3 &nbsp; 3 &nbsp; 1"), ("$n=4$", "[[1|4|2]] &nbsp; [[4|5|3]] &nbsp; [[6|8|4]] &nbsp; [[4|6|3]] &nbsp; [[1|4|0]]"), ("$n=5$", "1 &nbsp; [[5|4|6]] &nbsp; [[10|8|12]] &nbsp; 10 &nbsp; 5 &nbsp; 1"))) + "</table></div>"
PHIEU = [
 chon("pas", "Hoạt động 1. Tam giác Pascal", "Hệ số trong khai triển $(a+b)^n$ xếp thành các hàng. Mỗi số ở giữa bằng tổng hai số đứng cạnh nhau ở hàng trên. Điền tiếp hàng 4 và hàng 5.", PAS, "Kiểm tra: hàng $n=2$ cho $(a+b)^2=a^2+2ab+b^2$, hàng $n=3$ cho $(a+b)^3=a^3+3a^2b+3ab^2+b^3$.", "I. Hình thành kiến thức"),
 chon("n4", "Hoạt động 2. Khai triển (a + b)⁴", r"Công thức: $(a+b)^4=\mathrm C_4^0a^4+\mathrm C_4^1a^3b+\mathrm C_4^2a^2b^2+\mathrm C_4^3ab^3+\mathrm C_4^4b^4=a^4+4a^3b+6a^2b^2+4ab^3+b^4$.",
      "<p>Khai triển $(x+2)^4$ với $a=x$, $b=2$:</p><p>• Số hạng chứa $x^3$: $4\\cdot x^3\\cdot2=$ [[8x³|4x³|2x³]].</p><p>• Số hạng chứa $x^2$: $6\\cdot x^2\\cdot2^2=$ [[24x²|12x²|6x²]].</p><p>• Số hạng chứa $x$: $4\\cdot x\\cdot2^3=$ [[32x|24x|8x]].</p><p>• Số hạng không chứa $x$: $2^4=$ [[16|8|32]].</p>",
      "Trong mỗi số hạng, tổng số mũ của $a$ và $b$ bằng 4. Số mũ của $a$ giảm dần, của $b$ tăng dần."),
 chon("n5", "Hoạt động 3. Khai triển (a + b)⁵", r"Công thức: $(a+b)^5=a^5+5a^4b+10a^3b^2+10a^2b^3+5ab^4+b^5$.",
      "<p>Khai triển $(x-1)^5$ với $a=x$, $b=-1$:</p><p>$(x-1)^5=x^5$ [[− 5x⁴|+ 5x⁴|− x⁴]] [[+ 10x³|− 10x³|+ 5x³]] [[− 10x²|+ 10x²|− 5x²]] [[+ 5x|− 5x|+ x]] [[− 1|+ 1|− 5]].</p><p>Khai triển có [[6|5|4]] số hạng.</p>",
      "Với hiệu $(a-b)^n$, thay $b$ bởi $-b$: dấu của các số hạng xen kẽ cộng, trừ."),
 chon("l1", "Bài 1. Tìm hệ số", "Làm ra nháp rồi chọn.", hang(("a) Hệ số của $x^3$ trong $(x+3)^4$", "[[12|3|4]]"), ("b) Hệ số của $x^2$ trong $(x-2)^5$", "[[−80|80|−40]]"), ("c) Hệ số của $x^4$ trong $(2x+1)^4$", "[[16|2|8]]"), ("d) Tổng các hệ số của $(3x-1)^5$ (thay $x=1$)", "[[32|1|243]]")), phan="II. Luyện tập"),
 viet("l2", "Bài 2. Khai triển", "Khai triển các biểu thức:<br>a) $(2x+1)^4$;<br>b) $(x-3y)^4$;<br>c) $(x+2)^5$.", "a) $16x^4+32x^3+24x^2+8x+1$.<br>b) $x^4-12x^3y+54x^2y^2-108xy^3+81y^4$.<br>c) $x^5+10x^4+40x^3+80x^2+80x+32$."),
 viet("l3", "Bài 3. Rút gọn", r"Khai triển và rút gọn $(1+\sqrt2)^4+(1-\sqrt2)^4$.", r"Khi cộng, các số hạng chứa lũy thừa lẻ của $\sqrt2$ triệt tiêu: $2\left(1+6\cdot2+4\right)=34$."),
 viet("vd", "Bài 4. Tính gần đúng", "a) Dùng hai số hạng đầu trong khai triển $(1+0{,}02)^5$ để tính gần đúng $1{,}02^5$.<br>b) Dùng máy tính để tính $1{,}02^5$ rồi tìm sai số tuyệt đối (làm tròn đến hàng phần nghìn).<br>c) Áp dụng: gửi 100 triệu đồng, lãi suất 2%/kì, lãi nhập vốn. Sau 5 kì có khoảng bao nhiêu tiền?",
      r"a) $1{,}02^5\approx1+5\cdot0{,}02=1{,}1$.<br>b) $1{,}02^5\approx1{,}10408$; sai số khoảng $0{,}004$.<br>c) $100\cdot1{,}02^5\approx110{,}4$ triệu đồng (ước lượng nhanh theo câu a là 110 triệu đồng).", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai25-cb", "Bài tập cơ bản", "Cơ bản", 35, mc=[
   C("Số các số hạng trong khai triển $(a+b)^4$ là", "$5$", "$4$", "$6$", "$3$", "Khai triển $(a+b)^n$ có $n+1$ số hạng."),
   C("Khai triển $(a+b)^5$ có các hệ số lần lượt là", "$1;5;10;10;5;1$", "$1;5;5;5;5;1$", "$1;4;6;4;1$", "$1;5;8;8;5;1$", "Hàng thứ 5 của tam giác Pascal."),
   C("Khai triển $(x+1)^4$ là", "$x^4+4x^3+6x^2+4x+1$", "$x^4+1$", "$x^4+4x^3+4x^2+4x+1$", "$x^4+6x^3+4x^2+6x+1$", "Thay $a=x$, $b=1$."),
   C("Khai triển $(x-1)^4$ là", "$x^4-4x^3+6x^2-4x+1$", "$x^4-4x^3-6x^2-4x-1$", "$x^4-4x^3+6x^2-4x-1$", "$x^4-1$", "Dấu xen kẽ, số hạng cuối $(-1)^4=1$."),
   C("Hệ số của $x^2$ trong khai triển $(x+3)^4$ là", "$54$", "$6$", "$9$", "$108$", "$6\\cdot3^2=54$."),
   C("Hệ số của $a^3b^2$ trong khai triển $(a+b)^5$ là", "$10$", "$5$", "$20$", "$6$", r"$\mathrm C_5^2=10$."),
   C("Số hạng không chứa $x$ trong khai triển $(x-2)^5$ là", "$-32$", "$32$", "$-10$", "$-2$", "$(-2)^5=-32$."),
   C("Số hạng chứa $x^4$ trong khai triển $(2x+1)^5$ là", "$80x^4$", "$5x^4$", "$10x^4$", "$16x^4$", "$5\\cdot(2x)^4\\cdot1=80x^4$."),
   C("Số hạng thứ ba (theo lũy thừa giảm dần của $a$) trong khai triển $(a+b)^4$ là", "$6a^2b^2$", "$4a^3b$", "$4ab^3$", "$10a^3b^2$", "Các số hạng: $a^4$, $4a^3b$, $6a^2b^2$, $\\ldots$"),
   C("Trong khai triển $(a+b)^5$, mỗi số hạng có tổng số mũ của $a$ và $b$ bằng", "$5$", "$4$", "$6$", "$10$", "Tính chất của nhị thức Newton."),
   C("Tổng các hệ số trong khai triển $(a+b)^4$ là", "$16$", "$8$", "$15$", "$32$", "$1+4+6+4+1=16=2^4$."),
   C("Biểu thức $x^5-5x^4+10x^3-10x^2+5x-1$ bằng", "$(x-1)^5$", "$(x+1)^5$", "$(1-x)^5$", "$x^5-1$", "Dấu xen kẽ bắt đầu từ $+x^5$."),
  ], tf=[
   D("Xét khai triển $(x+2)^5$.", ("Có 6 số hạng.", True, "$5+1=6$."), ("Hệ số của $x^4$ là 10.", True, "$5\\cdot2=10$."), ("Số hạng chứa $x^3$ là $40x^3$.", True, "$10\\cdot x^3\\cdot4$."), ("Số hạng tự do là 10.", False, "$2^5=32$.")),
   D("Xét khai triển $(3x-1)^4$.", ("Hệ số của $x^4$ là 3.", False, "$3^4=81$."), ("Hệ số của $x$ là $-12$.", True, "$4\\cdot3\\cdot(-1)^3=-12$."), ("Số hạng tự do là 1.", True, "$(-1)^4=1$."), ("Tổng các hệ số là 16.", True, "Thay $x=1$: $2^4=16$.")),
  ], sa=[
   S("Tìm hệ số của $x^3$ trong khai triển $(x+5)^4$.", 20, "$4\\cdot5=20$."),
   S("Tìm hệ số của $x^2$ trong khai triển $(1+x)^5$.", 10, r"$\mathrm C_5^2=10$."),
   S("Tìm hệ số của $x^3$ trong khai triển $(2x-1)^5$.", 80, "$10\\cdot(2x)^3\\cdot(-1)^2=80x^3$."),
  ]),
 bo("toan10-bai25-lt", "Bài tập luyện thêm", "Vừa", 40, mc=[
   C("Khai triển $(2x-3)^4$ có hệ số của $x^2$ là", "$216$", "$-216$", "$54$", "$36$", "$6\\cdot4\\cdot9=216$."),
   C("Khai triển $(x+2y)^4$ có số hạng chứa $xy^3$ là", "$32xy^3$", "$8xy^3$", "$4xy^3$", "$24xy^3$", "$4\\cdot x\\cdot(2y)^3=32xy^3$."),
   C(r"Số hạng không chứa $x$ trong khai triển $\left(x+\dfrac1x\right)^4$ là", "$6$", "$4$", "$1$", "$12$", r"$6\cdot x^2\cdot\dfrac1{x^2}=6$."),
   C("Biết hệ số của $x^3$ trong khai triển $(x+a)^4$ bằng 12. Giá trị $a$ là", "$3$", "$4$", "$12$", "$2$", "$4a=12$."),
   C(r"Giá trị của $(1+\sqrt3)^4$ là", r"$28+16\sqrt3$", r"$10+4\sqrt3$", r"$28+4\sqrt3$", "$10$", r"$1+4\sqrt3+18+12\sqrt3+9=28+16\sqrt3$."),
   C(r"Tổng $\mathrm C_5^0+\mathrm C_5^1+\mathrm C_5^2+\mathrm C_5^3+\mathrm C_5^4+\mathrm C_5^5$ bằng", "$32$", "$31$", "$25$", "$10$", "Thay $a=b=1$ vào $(a+b)^5$: $2^5=32$."),
   C("Tổng các hệ số trong khai triển $(2x-3)^5$ bằng", "$-1$", "$1$", "$32$", "$-243$", "Thay $x=1$: $(-1)^5=-1$."),
   C("Dùng hai số hạng đầu của khai triển, giá trị gần đúng của $1{,}01^4$ là", "$1{,}04$", "$1{,}4$", "$1{,}01$", "$1{,}004$", "$1+4\\cdot0{,}01=1{,}04$."),
   C("Hệ số của $x^5$ trong khai triển $x(x+2)^5$ là", "$10$", "$1$", "$5$", "$40$", "Bằng hệ số của $x^4$ trong $(x+2)^5$: $5\\cdot2=10$."),
   C("Dùng hai số hạng đầu của khai triển $(1-0{,}01)^5$, giá trị gần đúng của $0{,}99^5$ là", "$0{,}95$", "$0{,}99$", "$0{,}5$", "$1{,}05$", "$1-5\\cdot0{,}01=0{,}95$."),
  ], tf=[
   D(r"Cho $P=(x+1)^5+(x-1)^5$.", ("$P=2x^5+20x^3+10x$.", True, "Các số hạng bậc chẵn triệt tiêu: $2(x^5+10x^3+5x)$."), ("$P$ là đa thức bậc 5.", True, "Hệ số của $x^5$ là 2."), ("Khi $x=1$ thì $P=32$.", True, "$2^5+0=32$."), ("Hệ số của $x^2$ trong $P$ là 20.", False, "$10-10=0$.")),
   D("Dân số một phường là 20 nghìn người, tăng đều 1% mỗi năm.", ("Sau 1 năm, dân số là $20(1+0{,}01)$ nghìn người.", True, "Tăng thêm 1% của 20 nghìn."), ("Sau 5 năm, dân số là $20(1+0{,}01)^5$ nghìn người.", True, "Mỗi năm nhân với $1{,}01$."), ("Ước lượng bằng hai số hạng đầu, sau 5 năm dân số khoảng 21 nghìn người.", True, "$20(1+0{,}05)=21$."), ("Giá trị đúng nhỏ hơn giá trị ước lượng đó.", False, "Các số hạng bị bỏ đều dương nên giá trị đúng lớn hơn.")),
  ], sa=[
   S("Tìm số hạng không chứa $x$ trong khai triển $(x-3)^4$.", 81, "$(-3)^4=81$."),
   S(r"Viết $(2+\sqrt2)^4=a+b\sqrt2$ với $a,b$ nguyên. Tính $a+b$.", 116, r"$16+4\cdot8\sqrt2+6\cdot4\cdot2+4\cdot2\cdot2\sqrt2+4=68+48\sqrt2$. $a+b=116$."),
   S("Tìm số dương $a$ biết hệ số của $x^2$ trong khai triển $(x+a)^4$ bằng 24.", 2, "$6a^2=24\\Leftrightarrow a=2$."),
   S("Tập hợp có 5 phần tử có bao nhiêu tập con?", 32, r"$\mathrm C_5^0+\mathrm C_5^1+\cdots+\mathrm C_5^5=2^5=32$."),
  ], es=[
   E(r"Khai triển:<br>a) $(3x+2)^4$;<br>b) $(x-2y)^5$.", "a) $81x^4+216x^3+216x^2+96x+16$.<br>b) $x^5-10x^4y+40x^3y^2-80x^2y^3+80xy^4-32y^5$."),
   E("Tìm hệ số của $x^3$ trong khai triển và thu gọn biểu thức $(x+1)^4+(2x-1)^5$.", "Trong $(x+1)^4$: 4. Trong $(2x-1)^5$: $10\\cdot8\\cdot1=80$. Hệ số cần tìm là 84."),
  ]),
 bo("toan10-bai25-vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
   C("Hệ số của $x^3$ trong khai triển $(1+x)(x+2)^4$ là", "$32$", "$8$", "$24$", "$40$", "Từ $(x+2)^4$: hệ số của $x^3$ là 8, của $x^2$ là 24. Tổng $8+24=32$."),
   C(r"Số hạng chứa $x$ trong khai triển $\left(x+\dfrac2x\right)^5$ là", "$40x$", "$10x$", "$80x$", "$20x$", r"$10\cdot x^3\cdot\dfrac4{x^2}=40x$."),
   C(r"Tổng $\mathrm C_4^0-2\mathrm C_4^1+4\mathrm C_4^2-8\mathrm C_4^3+16\mathrm C_4^4$ bằng", "$1$", "$81$", "$-1$", "$16$", "Là khai triển $(1-2)^4=1$."),
   C("Biết $(1+ax)^5$ có hệ số của $x^2$ bằng 90 và $a\\gt0$. Hệ số của $x$ là", "$15$", "$5$", "$30$", "$45$", "$10a^2=90\\Rightarrow a=3$; hệ số của $x$ là $5a=15$."),
   C("Dùng khai triển $(10+1)^5$, hai chữ số tận cùng của $11^5$ là", "$51$", "$11$", "$01$", "$55$", "Các số hạng đầu đều chia hết cho 100, hai số hạng cuối là $5\\cdot10+1=51$. ($11^5=161\\,051$.)"),
   C(r"Cho $n$ nguyên dương thỏa mãn $\mathrm C_n^1+\mathrm C_n^2=15$. Hệ số của $x^3$ trong khai triển $(x+2)^n$ là", "$40$", "$80$", "$8$", "$10$", r"$n+\dfrac{n(n-1)}2=15\Leftrightarrow n^2+n-30=0\Leftrightarrow n=5$. Hệ số: $10\cdot4=40$."),
  ], tf=[
   D(r"Cho khai triển $\left(2x-1\right)^4=a_4x^4+a_3x^3+a_2x^2+a_1x+a_0$.", ("$a_4=16$.", True, "$2^4$."), ("$a_4+a_3+a_2+a_1+a_0=1$.", True, "Thay $x=1$."), ("$a_4-a_3+a_2-a_1+a_0=81$.", True, "Thay $x=-1$: $(-3)^4=81$."), ("$a_3+a_1=40$.", False, r"$a_3+a_1=\dfrac{1-81}2=-40$.")),
  ], sa=[
   S("Khai triển $(1+2x)^5=a_0+a_1x+\\cdots+a_5x^5$. Tính $a_1+a_2+a_3+a_4+a_5$.", 242, "Thay $x=1$: $3^5=243$; $a_0=1$. Kết quả 242."),
   S("Khai triển $(1+2x)^5$ có hệ số lớn nhất bằng bao nhiêu?", 80, "Các hệ số: 1; 10; 40; 80; 80; 32."),
   S("Tìm hệ số của $x^2$ trong khai triển của $(1+x+x^2)^2+(x+1)^5$.", 13, "$(1+x+x^2)^2=1+2x+3x^2+2x^3+x^4$ có hệ số của $x^2$ là 3; $(x+1)^5$ có hệ số 10. Tổng 13."),
   S("Một đồng xu được tung 5 lần. Có bao nhiêu dãy kết quả có số lần sấp là số lẻ?", 16, r"$\mathrm C_5^1+\mathrm C_5^3+\mathrm C_5^5=5+10+1=16$."),
  ], es=[
   E(r"Chứng minh với mọi số tự nhiên $n$, số $(n+1)^5-n^5-1$ chia hết cho 5.", "$(n+1)^5=n^5+5n^4+10n^3+10n^2+5n+1$, nên $(n+1)^5-n^5-1=5n^4+10n^3+10n^2+5n=5(n^4+2n^3+2n^2+n)$, chia hết cho 5."),
   E(r"a) Khai triển $(1+x)^5$ và $(1-x)^5$.<br>b) Tính tổng $S=\mathrm C_5^0+4\mathrm C_5^1+16\mathrm C_5^2+64\mathrm C_5^3+256\mathrm C_5^4+1024\mathrm C_5^5$.", r"a) $(1+x)^5=1+5x+10x^2+10x^3+5x^4+x^5$; $(1-x)^5=1-5x+10x^2-10x^3+5x^4-x^5$.<br>b) Thay $x=4$ vào $(1+x)^5$: $S=5^5=3125$."),
   E("Một người gửi tiết kiệm 200 triệu đồng với lãi suất $r$ mỗi năm, lãi nhập vốn. Dùng ba số hạng đầu của khai triển $(1+r)^4$ để ước lượng số tiền sau 4 năm khi $r=0{,}05$, rồi so với giá trị tính bằng máy.", r"$(1+r)^4\approx1+4r+6r^2=1+0{,}2+0{,}015=1{,}215$. Số tiền khoảng $200\cdot1{,}215=243$ triệu đồng.<br>Giá trị tính bằng máy: $200\cdot1{,}05^4\approx243{,}1$ triệu đồng. Sai khác khoảng 0,1 triệu đồng."),
  ]),
]
