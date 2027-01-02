# Toan 11 (KNTT, tap 1) - Bai 15. Gioi han cua day so: phieu hoc tap + bai tap
KEY = "toan11-bai15"
S = lambda q, a, e, unit="": dict(q=q, a=a, e=e, **({"unit": unit} if unit else {}))
E = lambda q, e: dict(q=q, e=e)
L = r"\lim\limits_{n\to+\infty}"
def hang(rows): return "".join(f'<div class="cd-row"><span>{t}</span>{{{i}}}</div>' for i, (t, _) in enumerate(rows))
BANG = [("$u_{10}$", "2,1"), ("$|u_{10}-2|$", "0,1"), ("$u_{100}$", "2,01"), ("$|u_{100}-2|$", "0,01"), ("$u_{1000}$", "2,001"), ("$|u_{1000}-2|$", "0,001")]
PHIEU = [
 dict(phan="I. Hình thành kiến thức", id="kn", loai="chon", ten="Hoạt động 1. Dãy số dần tới một số", de=r"Cho dãy số $(u_n)$ với $u_n=\dfrac{2n+1}{n}$. Em tính ra nháp rồi chọn kết quả.",
      html=hang(BANG) + r"<p>Khi $n$ càng lớn thì $|u_n-2|$ càng {6}. Ta dự đoán $\lim u_n=$ {7}</p><p>$|u_n-2|\lt0{,}01$ khi và chỉ khi $n\gt$ {8}, tức là kể từ số hạng thứ {9} trở đi.</p>",
      dap=[d for _, d in BANG] + ["nhỏ (dần về 0)", "2", "100", "101"], ngan=[["2,1", "2,01", "1,2"], ["1", "0,1", "0,01"], ["2,1", "2,01", "2,001"], ["0,1", "0,01", "0,001"], ["2,01", "2,001", "2"], ["0,01", "0,001", "0"], ["lớn", "nhỏ (dần về 0)"], ["0", "2", "3"], ["10", "100", "1000"], ["100", "101", "1001"]]),
 dict(id="gh", loai="chon", ten="Hoạt động 2. Giới hạn của dãy số", de=r"Chọn nội dung thích hợp. Các giới hạn đều xét khi $n\to+\infty$.",
      html=r"<p>a) Dãy số $(u_n)$ có giới hạn 0 nếu $|u_n|$ có thể nhỏ hơn {0}, kể từ {1} trở đi.</p><p>b) $\lim u_n=a$ khi và chỉ khi $\lim(u_n-a)=$ {2}</p><p>c) Với $k$ nguyên dương, $c$ là hằng số: $\lim\dfrac{1}{n^k}=$ {3} ; $\lim c=$ {4} ; $\lim n^k=$ {5}</p>"
           r"<p>d) $\lim q^n=$ {6} nếu $|q|\lt1$; $\lim q^n=$ {7} nếu $q\gt1$.</p><p>e) Cấp số nhân vô hạn có công bội $q$ thỏa mãn {8} gọi là cấp số nhân lùi vô hạn. Tổng của nó là $S=$ {9}</p><p>g) Nếu $\lim u_n=a$ và $\lim v_n=+\infty$ (hoặc $-\infty$) thì $\lim\dfrac{u_n}{v_n}=$ {10}</p>",
      dap=["một số dương bé tùy ý", "một số hạng nào đó", "0", "0", "c", "+∞", "0", "+∞", "|q| < 1", "u₁/(1 − q)", "0"],
      ngan=[["một số dương bé tùy ý", "0", "1"], ["số hạng đầu tiên", "một số hạng nào đó"], ["a", "0", "1"], ["0", "1", "+∞"], ["0", "c", "+∞"], ["0", "k", "+∞"], ["0", "1", "+∞"], ["0", "1", "+∞"], ["|q| > 1", "|q| < 1", "q = 1"], ["u₁/(1 − q)", "u₁(1 − q)", "u₁/(1 + q)"], ["a", "0", "+∞"]]),
 dict(phan="II. Luyện tập", id="b1", loai="viet", ten="Bài 1. Tìm giới hạn", o=True, de=rf"Tìm các giới hạn sau:<br>a) ${L}\dfrac{{3n^2-n+1}}{{2n^2+5}}$;<br>b) ${L}\dfrac{{2\cdot3^n-4^n}}{{4^{{n+1}}+3^n}}$;<br>c) ${L}\left(\sqrt{{n^2+6n}}-n\right)$.",
      mau=rf"a) Chia tử và mẫu cho $n^2$: ${L}\dfrac{{3-\frac1n+\frac1{{n^2}}}}{{2+\frac5{{n^2}}}}=\dfrac32$.<br>b) Chia tử và mẫu cho $4^n$: ${L}\dfrac{{2\left(\frac34\right)^n-1}}{{4+\left(\frac34\right)^n}}=-\dfrac14$.<br>c) Nhân với biểu thức liên hợp: ${L}\dfrac{{6n}}{{\sqrt{{n^2+6n}}+n}}={L}\dfrac{{6}}{{\sqrt{{1+\frac6n}}+1}}=3$."),
 dict(id="b2", loai="viet", ten="Bài 2. Cấp số nhân lùi vô hạn", o=True, de=r"a) Tính tổng $S=2-1+\dfrac12-\dfrac14+\ldots+2\left(-\dfrac12\right)^{n-1}+\ldots$<br>b) Viết các số thập phân vô hạn tuần hoàn sau dưới dạng phân số: $0{,}(27)$; $1{,}1(6)$.",
      mau=r"a) $u_1=2$, $q=-\dfrac12$: $S=\dfrac{2}{1+\frac12}=\dfrac43$.<br>b) $0{,}(27)=\dfrac{0{,}27}{1-0{,}01}=\dfrac{27}{99}=\dfrac3{11}$.<br>$1{,}1(6)=1{,}1+\dfrac{0{,}06}{1-0{,}1}=\dfrac{11}{10}+\dfrac1{15}=\dfrac76$."),
 dict(id="b3", loai="viet", ten="Bài 3. Giới hạn vô cực", o=True, de=rf"Tìm các giới hạn sau:<br>a) ${L}(n^3-2n^2+5)$;<br>b) ${L}\dfrac{{2n^2+1}}{{1-n}}$.",
      mau=rf"a) $n^3\left(1-\dfrac2n+\dfrac5{{n^3}}\right)$: thừa số thứ nhất dần tới $+\infty$, thừa số thứ hai dần tới 1, nên giới hạn bằng $+\infty$.<br>b) $\dfrac{{2n^2+1}}{{1-n}}=n\cdot\dfrac{{2+\frac1{{n^2}}}}{{\frac1n-1}}$: $n\to+\infty$, phân thức dần tới $-2\lt0$, nên giới hạn bằng $-\infty$."),
 dict(phan="III. Vận dụng", id="vd", loai="viet", ten="Bài 4. Quả bóng nảy mãi", o=True,
      de=r"Một quả bóng được thả rơi từ độ cao 9 m xuống mặt sàn. Sau mỗi lần chạm sàn, bóng nảy lên đến độ cao bằng $\dfrac23$ độ cao trước đó. Giả sử bóng luôn chuyển động theo phương thẳng đứng và quá trình này tiếp diễn vô hạn lần. Gọi $h_n$ là độ cao (mét) bóng đạt được sau lần nảy thứ $n$.<br>a) Viết công thức $h_n$ và tính $\lim h_n$.<br>b) Tính tổng quãng đường bóng di chuyển cho đến khi dừng hẳn.<br>c) Kể từ lần nảy thứ mấy thì bóng nảy lên thấp hơn 0,5 m?",
      mau=r"a) $h_n=9\cdot\left(\dfrac23\right)^n$. Vì $0\lt\dfrac23\lt1$ nên $\lim h_n=0$.<br>b) $h_1+h_2+\ldots=\dfrac{6}{1-\frac23}=18$. Mỗi lần nảy, bóng đi lên rồi rơi xuống nên tổng quãng đường là $9+2\cdot18=45$ (m).<br>c) $h_7\approx0{,}527$; $h_8\approx0{,}351$. Vậy kể từ lần nảy thứ 8."),
]
BAI_TAP = [
 dict(id="toan11-bai15-1", subj="toan", title="Bài tập giới hạn của dãy số", level="Vừa", time=60, note="5 trả lời ngắn · 8 tự luận, có lời giải từng câu", mc=[], tf=[], sa=[
  S(rf"Tìm giới hạn ${L}\dfrac{{4n^2-3n+2}}{{2n^2+n}}$.", 2, rf"Chia tử và mẫu cho $n^2$: ${L}\dfrac{{4-\frac3n+\frac2{{n^2}}}}{{2+\frac1n}}=2$."),
  S(rf"Tìm giới hạn ${L}\left(\sqrt{{n^2+4n}}-n\right)$.", 2, rf"${L}\dfrac{{4n}}{{\sqrt{{n^2+4n}}+n}}={L}\dfrac{{4}}{{\sqrt{{1+\frac4n}}+1}}=2$."),
  S(rf"Tìm giới hạn ${L}\left(\sqrt{{4n^2+n+1}}-2n\right)$ (viết dưới dạng số thập phân).", .25, rf"${L}\dfrac{{n+1}}{{\sqrt{{4n^2+n+1}}+2n}}={L}\dfrac{{1+\frac1n}}{{\sqrt{{4+\frac1n+\frac1{{n^2}}}}+2}}=\dfrac14=0{{,}}25$."),
  S(rf"Tìm giới hạn ${L}\dfrac{{\sqrt{{9n^2+2}}}}{{n+1}}$.", 3, rf"Chia tử và mẫu cho $n$: ${L}\dfrac{{\sqrt{{9+\frac2{{n^2}}}}}}{{1+\frac1n}}=3$."),
  S(r"Tính tổng $S=3+1+\dfrac13+\dfrac19+\ldots+3\left(\dfrac13\right)^{n-1}+\ldots$ (viết dưới dạng số thập phân).", 4.5, r"$u_1=3$, $q=\dfrac13$: $S=\dfrac{3}{1-\frac13}=\dfrac92=4{,}5$."),
 ], es=[
  E(rf"Tìm các giới hạn sau:<br>a) ${L}\left(3+\dfrac1n\right)$;<br>b) ${L}\dfrac{{(-1)^n}}{{n+2}}$;<br>c) ${L}\left[\left(-\dfrac23\right)^n+1\right]$.", r"a) $3+0=3$.<br>b) $\left|\dfrac{(-1)^n}{n+2}\right|=\dfrac{1}{n+2}\lt\dfrac1n\to0$ nên giới hạn bằng $0$.<br>c) $\left|-\dfrac23\right|\lt1$ nên giới hạn bằng $0+1=1$."),
  E(rf"Cho dãy số $(u_n)$ với $u_n=\dfrac{{3n-1}}{{n+2}}$. Chứng minh rằng ${L}u_n=3$.", rf"$u_n-3=\dfrac{{3n-1-3(n+2)}}{{n+2}}=\dfrac{{-7}}{{n+2}}$ nên $|u_n-3|=\dfrac{{7}}{{n+2}}\lt\dfrac7n$. Vì ${L}\dfrac7n=0$ nên ${L}(u_n-3)=0$, tức là ${L}u_n=3$."),
  E(rf"Tìm các giới hạn sau:<br>a) ${L}\dfrac{{(n+1)(2n-1)}}{{3n^2+4}}$;<br>b) ${L}\dfrac{{2n+1}}{{n^2+3}}$;<br>c) ${L}\dfrac{{3^n-2\cdot5^n}}{{5^{{n+1}}+2^n}}$;<br>d) ${L}\dfrac{{2^{{n+2}}+3^n}}{{3^{{n+1}}-2^n}}$.",
    rf"a) ${L}\dfrac{{\left(1+\frac1n\right)\left(2-\frac1n\right)}}{{3+\frac4{{n^2}}}}=\dfrac23$.<br>b) ${L}\dfrac{{\frac2n+\frac1{{n^2}}}}{{1+\frac3{{n^2}}}}=0$.<br>c) Chia cho $5^n$: ${L}\dfrac{{\left(\frac35\right)^n-2}}{{5+\left(\frac25\right)^n}}=-\dfrac25$.<br>d) Chia cho $3^n$: ${L}\dfrac{{4\left(\frac23\right)^n+1}}{{3-\left(\frac23\right)^n}}=\dfrac13$."),
  E(r"a) Tính tổng $T=1-\dfrac25+\dfrac4{25}-\ldots+\left(-\dfrac25\right)^{n-1}+\ldots$<br>b) Viết các số thập phân vô hạn tuần hoàn sau dưới dạng phân số tối giản: $0{,}(6)$; $2{,}(15)$; $0{,}2(45)$.",
    r"a) $u_1=1$, $q=-\dfrac25$: $T=\dfrac{1}{1+\frac25}=\dfrac57$.<br>b) $0{,}(6)=\dfrac{0{,}6}{1-0{,}1}=\dfrac23$.<br>$2{,}(15)=2+\dfrac{0{,}15}{1-0{,}01}=2+\dfrac5{33}=\dfrac{71}{33}$.<br>$0{,}2(45)=\dfrac15+\dfrac{0{,}045}{1-0{,}01}=\dfrac15+\dfrac1{22}=\dfrac{27}{110}$."),
  E(r"Cho cấp số nhân lùi vô hạn $(u_n)$.<br>a) Biết $u_1=8$ và tổng của cấp số nhân bằng $12$. Tìm công bội $q$ và số hạng $u_3$.<br>b) Biết tổng của cấp số nhân bằng $3$ và tổng bình phương các số hạng của nó bằng $\dfrac92$. Tìm $u_1$ và $q$.",
    r"a) $\dfrac{8}{1-q}=12\Rightarrow q=\dfrac13$; $u_3=8\cdot\dfrac19=\dfrac89$.<br>b) $u_1=3(1-q)$. Các bình phương lập thành cấp số nhân lùi vô hạn có công bội $q^2$: $\dfrac{u_1^2}{1-q^2}=\dfrac92$. Suy ra $\dfrac{9(1-q)^2}{(1-q)(1+q)}=\dfrac92\iff2(1-q)=1+q\iff q=\dfrac13$, $u_1=2$."),
  E(rf"Tìm các giới hạn sau:<br>a) ${L}(-n^3+2n+1)$;<br>b) ${L}\dfrac{{n^2+1}}{{3n-2}}$;<br>c) ${L}(3^n-5^n)$.",
    r"a) $n^3\left(-1+\dfrac2{n^2}+\dfrac1{n^3}\right)\to-\infty$.<br>b) $n\cdot\dfrac{1+\frac1{n^2}}{3-\frac2n}\to+\infty$.<br>c) $5^n\left[\left(\dfrac35\right)^n-1\right]\to-\infty$."),
  E(r"Một bệnh nhân mỗi ngày uống một viên thuốc chứa 100 mg hoạt chất. Trước mỗi lần uống, lượng hoạt chất còn lại trong cơ thể bằng $30\%$ lượng có ngay sau lần uống trước.<br>a) Tính lượng hoạt chất trong cơ thể ngay sau khi uống viên thuốc của ngày thứ 4.<br>b) Ước tính lượng hoạt chất trong cơ thể ngay sau khi uống thuốc nếu bệnh nhân dùng thuốc trong thời gian rất dài (làm tròn đến hàng phần trăm).",
    r"a) $100\left(1+0{,}3+0{,}3^2+0{,}3^3\right)=141{,}7$ (mg).<br>b) $\dfrac{100}{1-0{,}3}=\dfrac{1000}7\approx142{,}86$ (mg)."),
  E(r"Cho hình vuông $H_1$ có cạnh bằng 4 cm. Nối trung điểm các cạnh của $H_1$ ta được hình vuông $H_2$; nối trung điểm các cạnh của $H_2$ ta được hình vuông $H_3$; cứ tiếp tục như vậy vô hạn lần.<br>a) Tính tổng chu vi của tất cả các hình vuông $H_1,H_2,H_3,\ldots$<br>b) Tính tổng diện tích của tất cả các hình vuông đó.",
    r"Cạnh của hình vuông sau bằng $\dfrac{\sqrt2}2$ cạnh của hình vuông trước.<br>a) Chu vi lập thành cấp số nhân có số hạng đầu 16, công bội $\dfrac{\sqrt2}2$: tổng bằng $\dfrac{16}{1-\frac{\sqrt2}2}=32+16\sqrt2\approx54{,}63$ (cm).<br>b) Diện tích lập thành cấp số nhân có số hạng đầu 16, công bội $\dfrac12$: tổng bằng $\dfrac{16}{1-\frac12}=32$ (cm²)."),
 ]),
]

# --- them bo luyen tap (viet bang t11.py) ---
import t11
from t11 import bo
_C, _F, _S, _E = t11.C, t11.F, t11.S, t11.E
BAI_TAP += [
 bo(KEY, "cb", "Trắc nghiệm cơ bản", "Cơ bản", 40, mc=[
  _C(r"$\lim\limits_{n\to+\infty}\dfrac1{n^2}$ bằng", "$0$", ["$1$", r"$+\infty$", "$2$"], r"Giới hạn cơ bản."),
  _C(r"Dãy số nào có giới hạn 0?", r"$u_n=\left(\dfrac23\right)^n$", [r"$u_n=\left(\dfrac32\right)^n$", "$u_n=(-1)^n$", "$u_n=n$"], r"$|q|<1$."),
  _C(r"$\lim\limits_{n\to+\infty}\dfrac{5n-2}{2n+3}$ bằng", r"$\dfrac52$", [r"$-\dfrac23$", r"$+\infty$", "$0$"], r"Chia cả tử và mẫu cho $n$."),
  _C(r"$\lim\limits_{n\to+\infty}\dfrac{n+1}{n^2+2}$ bằng", "$0$", ["$1$", r"$\dfrac12$", r"$+\infty$"], r"Bậc tử nhỏ hơn bậc mẫu."),
  _C(r"$\lim\limits_{n\to+\infty}\dfrac{3^n+2^n}{3^n}$ bằng", "$1$", ["$2$", "$0$", r"$+\infty$"], r"$1+\left(\dfrac23\right)^n$."),
  _C(r"Biết $\lim u_n=3$, $\lim v_n=-2$. Khi đó $\lim(2u_n+v_n)$ bằng", "$4$", ["$1$", "$8$", "$6$"], r"$6-2$."),
  _C(r"$\lim\limits_{n\to+\infty}(2n^2-5n)$ bằng", r"$+\infty$", [r"$-\infty$", "$2$", "$0$"], r"$n^2\left(2-\dfrac5n\right)$."),
  _C(r"Tổng $1+\dfrac13+\dfrac19+\ldots$ bằng", r"$\dfrac32$", [r"$\dfrac43$", "$2$", "$3$"], r"$\dfrac1{1-\frac13}$."),
  _C(r"Số $0,(5)$ viết dưới dạng phân số là", r"$\dfrac59$", [r"$\dfrac5{10}$", r"$\dfrac5{99}$", r"$\dfrac{11}{20}$"], r"$\dfrac{0,5}{1-0,1}$."),
  _C(r"Công thức tổng của cấp số nhân lùi vô hạn là", r"$S=\dfrac{u_1}{1-q}$ với $|q|<1$", [r"$S=\dfrac{u_1}{1-q}$ với mọi $q$", r"$S=\dfrac{u_1}{1+q}$ với $|q|<1$", r"$S=\dfrac{1-q}{u_1}$ với $|q|<1$"], r"Công thức."),
 ], tf=[
  _F(r"Cho dãy số $u_n=\dfrac{4n+1}{2n-1}$.", (r"$u_1=5$.", 1, r"$\dfrac51$."), (r"$u_n-2=\dfrac3{2n-1}$.", 1, r"$4n+1-2(2n-1)=3$."), (r"$\lim u_n=4$.", 0, r"Bằng 2."), (r"$\lim(u_n-2)=0$.", 1, r"$\dfrac3{2n-1}\to0$.")),
  _F(r"Cho cấp số nhân lùi vô hạn $6;-3;\dfrac32;\ldots$", (r"Công bội $q=-\dfrac12$.", 1, r"$-3:6$."), (r"$u_4=\dfrac34$.", 0, r"$u_4=-\dfrac34$."), (r"$\lim u_n=0$.", 1, r"$|q|<1$."), (r"Tổng của cấp số nhân là 4.", 1, r"$\dfrac6{1+\frac12}$.")),
 ], sa=[
  _S(r"Tính $\lim\limits_{n\to+\infty}\dfrac{7n^2+n}{2n^2+5}$.", 3.5, r"$\dfrac72$."),
  _S(r"Cho $u_n=\dfrac{an+1}{n+2}$ có giới hạn bằng 6. Tìm $a$.", 6, r"Giới hạn bằng $a$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 40, mc=[
  _C(r"$\lim\limits_{n\to+\infty}\dfrac{2^{n+1}+5^n}{3\cdot5^n-2^n}$ bằng", r"$\dfrac13$", ["$-2$", "$0$", r"$\dfrac53$"], r"Chia cả tử và mẫu cho $5^n$."),
  _C(r"$\lim\limits_{n\to+\infty}\dfrac{\sqrt{4n^2+1}-n}{3n+2}$ bằng", r"$\dfrac13$", [r"$\dfrac23$", "$1$", r"$\dfrac43$"], r"$\dfrac{2-1}3$."),
  _C(r"$\lim\limits_{n\to+\infty}\left(\sqrt{n^2+1}-n\right)$ bằng", "$0$", [r"$\dfrac12$", "$1$", r"$+\infty$"], r"$\dfrac1{\sqrt{n^2+1}+n}\to0$."),
  _C(r"$\lim\limits_{n\to+\infty}\dfrac{\sin n}n$ bằng", "$0$", ["$1$", "không tồn tại", r"$+\infty$"], r"$\left|\dfrac{\sin n}n\right|\le\dfrac1n$."),
  _C(r"Cấp số nhân lùi vô hạn có $u_1=4$ và tổng bằng 6. Công bội là", r"$\dfrac13$", [r"$\dfrac23$", r"$-\dfrac13$", r"$\dfrac12$"], r"$1-q=\dfrac46$."),
  _C(r"$\lim\limits_{n\to+\infty}\dfrac{1+2+\ldots+n}{n^2}$ bằng", r"$\dfrac12$", ["$0$", "$1$", r"$+\infty$"], r"$\dfrac{n(n+1)}{2n^2}$."),
  _C(r"$\lim\limits_{n\to+\infty}\left(\dfrac1{1\cdot2}+\dfrac1{2\cdot3}+\ldots+\dfrac1{n(n+1)}\right)$ bằng", "$1$", ["$0$", "$2$", r"$\dfrac12$"], r"$1-\dfrac1{n+1}$."),
  _C(r"Biết $\lim\left(\sqrt{n^2+an}-n\right)=3$. Giá trị của $a$ là", "$6$", ["$3$", "$9$", r"$\dfrac32$"], r"Giới hạn bằng $\dfrac a2$."),
 ], tf=[
  _F(r"Một tam giác đều cạnh 8 cm. Nối trung điểm các cạnh được tam giác thứ hai, cứ tiếp tục như vậy mãi. Gọi $p_n$ là chu vi, $s_n$ là diện tích tam giác thứ $n$.", (r"$p_1=24$ cm, $p_2=12$ cm.", 1, r"Cạnh giảm một nửa."), (r"$(s_n)$ là cấp số nhân với công bội $\dfrac12$.", 0, r"Công bội $\dfrac14$."), (r"Tổng chu vi tất cả các tam giác là 48 cm.", 1, r"$\dfrac{24}{1-\frac12}$."), (r"Tổng diện tích tất cả các tam giác là $\dfrac{64\sqrt3}3$ cm².", 1, r"$\dfrac{16\sqrt3}{1-\frac14}$.")),
 ], sa=[
  _S(r"Một quả bóng rơi từ độ cao 6 m, mỗi lần nảy lên bằng $\dfrac12$ độ cao trước đó. Tổng quãng đường bóng đi được đến khi dừng hẳn là bao nhiêu mét?", 18, r"$6+2\cdot(3+1,5+\ldots)=6+2\cdot6$.", "m"),
  _S(r"Nồng độ một chất trong hồ sau $n$ ngày là $C_n=\dfrac{8n+5}{4n+20}$ (mg/L). Sau thời gian rất dài, nồng độ dần tới bao nhiêu mg/L?", 2, r"$\dfrac84$.", "mg/L"),
 ], es=[
  _E(r"Một bệnh nhân mỗi ngày uống 150 mg thuốc, sau một ngày cơ thể đào thải 80% lượng thuốc đang có.<br>a) Tính lượng thuốc trong cơ thể ngay sau lần uống thứ 2, thứ 3.<br>b) Ước tính lượng thuốc ngay sau khi uống nếu dùng thuốc trong thời gian dài.", r"a) Còn lại 20% mỗi ngày: $150+150\cdot0,2=180$ (mg); $150+180\cdot0,2=186$ (mg).<br>b) $150(1+0,2+0,2^2+\ldots)=\dfrac{150}{1-0,2}=187,5$ (mg)."),
  _E(r"Cho dãy số $u_1=1$, $u_{n+1}=\dfrac12u_n+3$.<br>a) Chứng minh dãy $v_n=u_n-6$ là cấp số nhân.<br>b) Tính $\lim u_n$.", r"a) $v_{n+1}=\dfrac12u_n+3-6=\dfrac12(u_n-6)=\dfrac12v_n$.<br>b) $v_n=-5\cdot\left(\dfrac12\right)^{n-1}\to0$ nên $\lim u_n=6$."),
 ]),
]
