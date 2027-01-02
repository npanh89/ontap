# Toan 11 (KNTT, tap 1) - Bai 7. Cap so nhan: phieu hoc tap + 2 bo bai tap
KEY = "toan11-bai7"
S = lambda q, a, e, unit="": dict(q=q, a=a, e=e, **({"unit": unit} if unit else {}))
E = lambda q, e: dict(q=q, e=e)
def hang(rows): return "".join(f'<div class="cd-row"><span>{t}</span>{{{i}}}</div>' for i, (t, _) in enumerate(rows))
BANG = [(r"a) $u_1=1,\ q=2$: số hạng $u_4$", "8"), (r"b) $u_1=1,\ q=2$: số hạng tổng quát $u_n$", "2ⁿ⁻¹"), (r"c) $u_1=-3,\ q=3$: số hạng $u_4$", "−81"), (r"d) $u_1=-3,\ q=3$: số hạng tổng quát $u_n$", "−3ⁿ"),
        (r"e) $u_1=64,\ q=-\dfrac12$: số hạng $u_2$", "−32"), (r"g) $u_1=64,\ q=-\dfrac12$: số hạng $u_4$", "−8"), (r"h) $u_1=\dfrac13,\ q=-3$: số hạng $u_2$", "−1"), (r"i) $u_1=\dfrac13,\ q=-3$: số hạng $u_4$", "−9")]
PHIEU = [
 dict(phan="I. Hình thành kiến thức", id="kn", loai="chon", ten="Hoạt động 1. Cấp số nhân là gì?", de="Chọn từ hoặc công thức thích hợp cho mỗi chỗ trống.",
      html="<p>a) Cấp số nhân là dãy số mà kể từ số hạng thứ hai, mỗi số hạng đều là {0} của số hạng đứng ngay trước nó với một số không đổi $q$.</p><p>b) Số $q$ gọi là {1} của cấp số nhân.</p>"
           r"<p>c) Hệ thức truy hồi: $u_{n+1}=$ {2}</p><p>d) Để chứng minh dãy số khác 0 là cấp số nhân, ta chứng minh tỉ số $\dfrac{u_{n+1}}{u_n}$ {3}.</p>",
      dap=["tích", "công bội", "uₙ · q", "không phụ thuộc n"], ngan=[["tổng", "tích", "hiệu"], ["công sai", "số hạng đầu", "công bội"], ["uₙ + q", "uₙ · q", "u₁ · qⁿ⁻¹"], ["không phụ thuộc n", "tăng theo n", "bằng u₁"]]),
 dict(id="ct", loai="chon", ten="Hoạt động 2. Số hạng tổng quát và tổng n số hạng đầu", de="Cho cấp số nhân có số hạng đầu $u_1$ và công bội $q$. Chọn công thức đúng.",
      html=r"<p>a) $u_n=$ {0}</p><p>b) Với $q\ne1$: $S_n=u_1+u_2+\ldots+u_n=$ {1}</p><p>c) Với $q=1$: $S_n=$ {2}</p>",
      dap=["u₁ · qⁿ⁻¹", "u₁(1 − qⁿ)/(1 − q)", "n · u₁"], ngan=[["u₁ · qⁿ", "u₁ + (n − 1)q", "u₁ · qⁿ⁻¹"], ["u₁(1 − qⁿ)/(1 − q)", "u₁(1 − qⁿ⁻¹)/(1 − q)", "u₁/(1 − q)"], ["u₁", "n · u₁", "0"]],
      ghi="Ghi nhớ: phải xét riêng trường hợp $q=1$, vì khi đó mẫu số $1-q$ bằng 0."),
 dict(id="bg", loai="chon", ten="Hoạt động 3. Tính các số hạng", de="Em tính ra nháp rồi chọn kết quả.", html=hang(BANG), dap=[d for _, d in BANG],
      ngan=[["6", "8", "16"], ["2ⁿ", "2ⁿ⁻¹", "2n − 1"], ["−27", "81", "−81"], ["−3ⁿ", "(−3)ⁿ", "−3ⁿ⁻¹"], ["32", "−32", "−128"], ["8", "−16", "−8"], ["−1", "1", "−9"], ["9", "−9", "−27"]]),
 dict(phan="II. Luyện tập", id="b1", loai="viet", ten="Bài 1. Chứng minh dãy số là cấp số nhân", o=True, de=r"Cho dãy số $(u_n)$ với $u_n=2\cdot5^n$. Chứng minh $(u_n)$ là cấp số nhân. Xác định số hạng đầu và công bội.",
      mau=r"Với mọi $n\ge1$: $\dfrac{u_{n+1}}{u_n}=\dfrac{2\cdot5^{n+1}}{2\cdot5^n}=5$, không phụ thuộc $n$.<br>Vậy $(u_n)$ là cấp số nhân với $u_1=2\cdot5=10$ và $q=5$."),
 dict(id="b2", loai="viet", ten="Bài 2. Tìm số hạng đầu, công bội và tổng", o=True, de="Cho cấp số nhân $(u_n)$ có $u_3=18$ và $u_6=486$. Tìm $u_1$, $q$ và tổng 10 số hạng đầu $S_{10}$.",
      mau=r"$\dfrac{u_6}{u_3}=q^3=\dfrac{486}{18}=27$ nên $q=3$.<br>$u_1=\dfrac{u_3}{q^2}=\dfrac{18}{9}=2$.<br>$S_{10}=\dfrac{2(1-3^{10})}{1-3}=3^{10}-1=59\,048$."),
 dict(id="b3", loai="viet", ten="Bài 3. Số hạng thứ mấy?", o=True, de=r"Cho cấp số nhân $2;\,6;\,18;\ldots$ Số $4374$ là số hạng thứ mấy?", mau=r"$u_1=2$, $q=3$ nên $u_n=2\cdot3^{n-1}$.<br>$2\cdot3^{n-1}=4374\iff3^{n-1}=2187=3^7\iff n=8$.<br>Vậy $4374$ là số hạng thứ 8."),
 dict(phan="III. Vận dụng", id="vd", loai="viet", ten="Bài 4. Quả bóng nảy", o=True,
      de=r"Một quả bóng được thả từ độ cao 9 m. Mỗi lần chạm đất, bóng nảy lên độ cao bằng $\dfrac23$ độ cao trước đó. Gọi $h_n$ là độ cao bóng đạt được sau lần chạm đất thứ $n$.<br>a) Giải thích vì sao $(h_n)$ là cấp số nhân, tìm $h_1$ và $q$.<br>b) Tính $h_4$ (làm tròn đến hàng phần trăm).<br>c) Tính tổng quãng đường bóng đi được từ lúc thả đến khi chạm đất lần thứ 5 (làm tròn đến hàng phần trăm).",
      mau=r"a) $h_{n+1}=\dfrac23h_n$ nên $(h_n)$ là cấp số nhân với $h_1=9\cdot\dfrac23=6$ (m), $q=\dfrac23$.<br>b) $h_4=6\cdot\left(\dfrac23\right)^3=\dfrac{16}9\approx1{,}78$ (m).<br>c) Từ lần chạm đất thứ nhất đến lần thứ 5, bóng nảy lên rồi rơi xuống 4 lần. Quãng đường là $9+2(h_1+h_2+h_3+h_4)=9+2\cdot\dfrac{6\left(1-\left(\frac23\right)^4\right)}{1-\frac23}=\dfrac{341}9\approx37{,}89$ (m)."),
]
# ---------- BAI TAP ----------
BAI_TAP = [
 dict(id="toan11-bai7-1", subj="toan", title="Bộ 1 · Từ cơ bản đến vận dụng", level="Cơ bản", time=45, note="6 trả lời ngắn · 6 tự luận, có lời giải từng câu", mc=[], tf=[], sa=[
  S("Cho cấp số nhân có $u_2=6$ và $u_5=-48$. Tính $u_8$.", 384, r"$q^3=\dfrac{u_5}{u_2}=-8\Rightarrow q=-2$; $u_1=\dfrac{6}{-2}=-3$; $u_8=u_5\cdot q^3=-48\cdot(-8)=384$."),
  S(r"Cho cấp số nhân $3;\,6;\,12;\ldots$ Số $1536$ là số hạng thứ mấy?", 10, r"$3\cdot2^{n-1}=1536\iff2^{n-1}=512=2^9\iff n=10$."),
  S("Tìm số thực dương $x$ để ba số $x$; $x+2$; $x+6$ theo thứ tự lập thành một cấp số nhân.", 2, r"$(x+2)^2=x(x+6)\iff x^2+4x+4=x^2+6x\iff x=2$. Khi đó ba số là $2;4;8$."),
  S(r"Tính tổng 8 số hạng đầu của cấp số nhân có $u_1=3$, $q=2$.", 765, r"$S_8=\dfrac{3(1-2^8)}{1-2}=3\cdot255=765$."),
  S(r"Tính tổng $S=1+3+9+\ldots+3^9$.", 29524, r"Tổng 10 số hạng đầu của cấp số nhân $u_1=1$, $q=3$: $S=\dfrac{1-3^{10}}{1-3}=\dfrac{59049-1}2=29524$."),
  S(r"Cho cấp số nhân có $u_1=2$, $q=3$. Cần lấy tổng của bao nhiêu số hạng đầu để được kết quả bằng $728$?", 6, r"$S_n=\dfrac{2(1-3^n)}{1-3}=3^n-1=728\iff3^n=729=3^6\iff n=6$."),
 ], es=[
  E(r"Dãy số nào sau đây là cấp số nhân? Nếu là cấp số nhân, hãy chỉ ra công bội.<br>a) $3;\,6;\,12;\,24;\,48$<br>b) $1;\,4;\,9;\,16;\,25$<br>c) $81;\,-27;\,9;\,-3;\,1$<br>d) $5;\,5;\,5;\,5;\,5$", r"a) Là cấp số nhân, $q=2$.<br>b) Không là cấp số nhân vì $\dfrac41\ne\dfrac94$.<br>c) Là cấp số nhân, $q=-\dfrac13$.<br>d) Là cấp số nhân, $q=1$."),
  E("Viết năm số hạng đầu của cấp số nhân có $u_1=-2$, $q=3$.", "$-2;\\,-6;\\,-18;\\,-54;\\,-162$."),
  E(r"Cho dãy số $(u_n)$ với $u_n=(-1)^n\cdot2^{2n+1}$. Chứng minh $(u_n)$ là một cấp số nhân. Xác định số hạng đầu và công bội của nó.", r"Với mọi $n\ge1$: $\dfrac{u_{n+1}}{u_n}=\dfrac{(-1)^{n+1}\cdot2^{2n+3}}{(-1)^n\cdot2^{2n+1}}=-4$, không phụ thuộc $n$.<br>Vậy $(u_n)$ là cấp số nhân với $q=-4$, $u_1=-2^3=-8$."),
  E("Cho cấp số nhân có $u_1=2$, $q=-3$. Viết công thức số hạng tổng quát và tính $u_6$.", r"$u_n=2\cdot(-3)^{n-1}$; $u_6=2\cdot(-3)^5=-486$."),
  E(r"Một loại vi khuẩn cứ sau mỗi 20 phút lại tăng gấp đôi. Ban đầu có 500 con.<br>a) Sau 3 giờ có bao nhiêu con?<br>b) Sau ít nhất bao lâu thì số vi khuẩn vượt quá 1 triệu con (tính theo các lần tăng gấp đôi)?", r"a) 3 giờ có 9 lần tăng gấp đôi: $500\cdot2^9=256\,000$ (con).<br>b) $500\cdot2^k\gt1\,000\,000\iff2^k\gt2000$. Vì $2^{10}=1024$, $2^{11}=2048$ nên $k=11$, tức là sau $11\cdot20=220$ phút, hay 3 giờ 40 phút."),
  E(r"Một kĩ sư được nhận lương năm đầu là 120 triệu đồng; mỗi năm sau, lương tăng $8\%$ so với năm trước.<br>a) Tính lương của kĩ sư đó ở năm thứ 5 (triệu đồng, làm tròn đến hàng phần trăm).<br>b) Tính tổng số tiền lương kĩ sư nhận được sau 5 năm (triệu đồng, làm tròn đến hàng phần trăm).", r"Lương các năm lập thành cấp số nhân $u_1=120$, $q=1{,}08$.<br>a) $u_5=120\cdot1{,}08^4\approx163{,}26$ (triệu đồng).<br>b) $S_5=120\cdot\dfrac{1{,}08^5-1}{0{,}08}\approx703{,}99$ (triệu đồng)."),
 ]),
 dict(id="toan11-bai7-2", subj="toan", title="Bộ 2 · Luyện thêm và bài toán thực tế", level="Vừa", time=45, note="4 trả lời ngắn · 6 tự luận, có lời giải từng câu", mc=[], tf=[], sa=[
  S("Tính tổng 8 số hạng đầu của cấp số nhân có $u_1=2$, $q=3$.", 6560, r"$S_8=\dfrac{2(1-3^8)}{1-3}=3^8-1=6560$."),
  S("Tìm $x$ để ba số $x-1$; $x+2$; $x+8$ theo thứ tự lập thành một cấp số nhân.", 4, r"$(x+2)^2=(x-1)(x+8)\iff x^2+4x+4=x^2+7x-8\iff x=4$. Khi đó ba số là $3;6;12$ với $q=2$."),
  S("Cho cấp số nhân có $u_1+u_3=10$ và $u_4+u_6=80$. Tính tổng 10 số hạng đầu $S_{10}$.", 2046, r"$u_4+u_6=q^3(u_1+u_3)\Rightarrow q^3=8\Rightarrow q=2$. $u_1(1+q^2)=5u_1=10\Rightarrow u_1=2$. $S_{10}=2(2^{10}-1)=2046$."),
  S(r"Một quả bóng được thả từ độ cao 10 m. Mỗi lần chạm đất, bóng nảy lên độ cao bằng $\dfrac34$ độ cao trước đó. Tính tổng quãng đường (mét) bóng đi được từ lúc thả đến khi chạm đất lần thứ 5, làm tròn đến hàng phần trăm.", 51.02, r"Bóng nảy lên rồi rơi xuống 4 lần, các độ cao là cấp số nhân có số hạng đầu $7{,}5$, công bội $\dfrac34$. Quãng đường: $10+2\cdot\dfrac{7{,}5\left(1-0{,}75^4\right)}{1-0{,}75}\approx51{,}02$ (m).", "m"),
 ], es=[
  E(r"Dãy số nào sau đây là cấp số nhân? Tìm công bội nếu có.<br>a) $3;\,-6;\,12;\,-24;\,48$<br>b) $1;\,4;\,9;\,16$<br>c) $5;\,\dfrac52;\,\dfrac54;\,\dfrac58$", r"a) Là cấp số nhân, $q=-2$.<br>b) Không là cấp số nhân vì $\dfrac41\ne\dfrac94$.<br>c) Là cấp số nhân, $q=\dfrac12$."),
  E("Cho cấp số nhân có $u_1=2$, $q=3$. Viết công thức số hạng tổng quát và tính $u_5$.", r"$u_n=2\cdot3^{n-1}$; $u_5=2\cdot3^4=162$."),
  E(r"Cho dãy số $(u_n)$ với $u_n=\dfrac{5}{3^n}$. Chứng minh $(u_n)$ là cấp số nhân, tìm $u_1$ và $q$.", r"$\dfrac{u_{n+1}}{u_n}=\dfrac{5}{3^{n+1}}\cdot\dfrac{3^n}{5}=\dfrac13$ với mọi $n\ge1$. Vậy $(u_n)$ là cấp số nhân với $q=\dfrac13$, $u_1=\dfrac53$."),
  E(r"Tính tổng $S=1+\dfrac12+\dfrac14+\ldots+\dfrac{1}{2^9}$.", r"Tổng có 10 số hạng, $u_1=1$, $q=\dfrac12$: $S=\dfrac{1-\left(\frac12\right)^{10}}{1-\frac12}=2-\dfrac{1}{2^9}=\dfrac{1023}{512}$."),
  E(r"Bác An gửi 100 triệu đồng vào ngân hàng theo hình thức lãi kép, lãi suất $6\%$/năm.<br>a) Sau 5 năm bác có bao nhiêu tiền (triệu đồng, làm tròn đến hàng phần trăm)?<br>b) Sau ít nhất bao nhiêu năm bác có không dưới 150 triệu đồng?", r"Số tiền sau $n$ năm là $T_n=100\cdot1{,}06^n$.<br>a) $T_5\approx133{,}82$ (triệu đồng).<br>b) $T_6\approx141{,}85$; $T_7\approx150{,}36$. Vậy sau ít nhất 7 năm."),
  E(r"Một người được mời làm việc với hai phương án lương:<br>Phương án A: năm đầu 120 triệu đồng, mỗi năm sau tăng thêm 10 triệu đồng.<br>Phương án B: năm đầu 100 triệu đồng, mỗi năm sau tăng $8\%$ so với năm trước.<br>a) Nếu làm 10 năm, phương án nào có tổng lương cao hơn?<br>b) Từ năm thứ mấy thì lương năm của phương án B cao hơn phương án A?", r"a) A là cấp số cộng: $S_{10}=\dfrac{10}2(2\cdot120+9\cdot10)=1650$. B là cấp số nhân: $S_{10}=100\cdot\dfrac{1{,}08^{10}-1}{0{,}08}\approx1448{,}66$. Phương án A cao hơn khoảng $201{,}34$ triệu đồng.<br>b) Năm thứ 11: A $220$, B $\approx215{,}89$. Năm thứ 12: A $230$, B $\approx233{,}16$. Vậy từ năm thứ 12."),
 ]),
]

# --- them bo luyen tap (viet bang t11.py) ---
import t11; from t11 import C, F, bo
BAI_TAP += [
 bo(KEY, "lt", "Bộ 3 · Trắc nghiệm luyện thêm", "Vừa", 40, mc=[
  C(r"Dãy số nào không phải là cấp số nhân?", "$2;4;6;8$", ["$1;-2;4;-8$", "$3;3;3;3$", r"$1;\dfrac13;\dfrac19;\dfrac1{27}$"], r"$\dfrac42\ne\dfrac64$."),
  C(r"Cấp số nhân có $u_1=-3$, $q=-2$. Số hạng $u_4$ bằng", "$24$", ["$-24$", "$48$", "$-9$"], r"$-3\cdot(-8)$."),
  C(r"Cấp số nhân có $u_2=10$, $u_3=50$. Số hạng đầu bằng", "$2$", ["$5$", "$-30$", "$1$"], r"$q=5$, $u_1=10:5$."),
  C(r"Dãy số $u_n=3\cdot4^{n-1}$ là cấp số nhân có", "$u_1=3$, $q=4$", ["$u_1=12$, $q=4$", "$u_1=4$, $q=3$", "$u_1=3$, $q=12$"], r"Dạng $u_1q^{n-1}$."),
  C(r"Cấp số nhân có $u_1=1$, $q=-2$. Tổng 6 số hạng đầu bằng", "$-21$", ["$63$", "$21$", "$-63$"], r"$\dfrac{1-64}{3}$."),
  C(r"Cấp số nhân có các số hạng dương, $u_3=4$, $u_5=36$. Công bội bằng", "$3$", ["$9$", r"$\pm3$", "$16$"], r"$q^2=9$, $q>0$."),
  C(r"Ba số 4; $x$; 25 lập thành cấp số nhân khi", r"$x=\pm10$", ["$x=10$", "$x=14,5$", r"$x=\pm100$"], r"$x^2=100$."),
  C(r"Cấp số nhân có $S_n=3^n-1$. Công bội bằng", "$3$", ["$2$", "$6$", r"$\dfrac13$"], r"$u_1=2$, $u_2=8-2=6$."),
  C(r"Cấp số nhân có $u_1=5$, $q=2$. Số 2560 là số hạng thứ mấy?", "$10$", ["$9$", "$11$", "$512$"], r"$2^{n-1}=512=2^9$."),
  C(r"Cấp số nhân có $u_4u_{10}=49$. Giá trị $u_7^2$ bằng", "$49$", ["$7$", "$98$", "$24,5$"], r"$u_4u_{10}=u_1^2q^{12}=u_7^2$."),
 ], tf=[
  F(r"Cho cấp số nhân $(u_n)$ có $u_1=6$, $q=\dfrac12$.", (r"$u_3=\dfrac32$.", 1, r"$6\cdot\dfrac14$."), (r"Dãy số giảm.", 1, r"Số hạng dương, $0<q<1$."), (r"$S_4=12$.", 0, r"$6+3+1,5+0,75=11,25$."), (r"$S_n<12$ với mọi $n$.", 1, r"$S_n=12\left(1-\dfrac1{2^n}\right)$.")),
  F(r"Cho cấp số nhân có $u_1+u_2=8$ và $u_2+u_3=24$.", (r"$q=3$.", 1, r"$q=\dfrac{24}8$."), (r"$u_1=2$.", 1, r"$4u_1=8$."), (r"$u_5=486$.", 0, r"$2\cdot81=162$."), (r"$S_5=242$.", 1, r"$3^5-1$.")),
 ], sa=[
  S(r"Ba số dương lập thành cấp số nhân có tích bằng 216 và tổng bằng 26. Tìm số lớn nhất.", 18, r"Số giữa bằng 6, hai số kia có tổng 20, tích 36: 2 và 18."),
  S(r"Cho cấp số nhân có $u_1=2$, $u_4=54$. Tính $S_6$.", 728, r"$q=3$; $3^6-1$."),
 ]),
 bo(KEY, "vd", "Bộ 4 · Vận dụng", "Nâng cao", 40, mc=[
  C(r"Một tờ giấy dày 0,1 mm được gấp đôi liên tiếp 10 lần. Độ dày sau khi gấp là", "$102,4$ mm", ["$1$ mm", "$51,2$ mm", "$100$ mm"], r"$0,1\cdot2^{10}$."),
  C(r"Chu kì bán rã của một chất là 24 giờ. Từ 20 g, sau 4 ngày còn lại", "$1,25$ g", ["$5$ g", "$2,5$ g", "$0,625$ g"], r"$20\cdot\dfrac1{2^4}$."),
  C(r"Dân số một tỉnh là 1,2 triệu người, mỗi năm tăng 1%. Sau 10 năm dân số khoảng", "$1,33$ triệu người", ["$1,30$ triệu người", "$1,21$ triệu người", "$2,4$ triệu người"], r"$1,2\cdot1,01^{10}\approx1,3255$."),
 ], tf=[
  F(r"Bàn cờ vua có 64 ô. Đặt 1 hạt thóc vào ô thứ nhất, mỗi ô sau đặt gấp đôi ô trước.", (r"Ô thứ 10 có 512 hạt.", 1, r"$2^9$."), (r"10 ô đầu có tất cả 1024 hạt.", 0, r"$2^{10}-1=1023$."), (r"Số hạt ở ô thứ 11 nhiều hơn tổng số hạt ở 10 ô đầu đúng 1 hạt.", 1, r"$2^{10}-(2^{10}-1)=1$."), (r"Tổng số hạt trên bàn cờ là $2^{64}-1$.", 1, r"$S_{64}=\dfrac{1-2^{64}}{1-2}$.")),
 ], sa=[
  S(r"Một tòa tháp có 5 tầng, diện tích mặt sàn mỗi tầng bằng nửa diện tích tầng ngay dưới. Tầng 1 rộng 320 m². Tổng diện tích mặt sàn là bao nhiêu mét vuông?", 620, r"$320+160+80+40+20$.", "m²"),
  S(r"Ba số lập thành cấp số cộng có tổng 15. Nếu cộng lần lượt thêm 1; 1; 4 thì được ba số lập thành cấp số nhân. Biết công sai dương, tìm số lớn nhất trong ba số ban đầu.", 8, r"$5-d;5;5+d$: $(6-d)(9+d)=36\iff d^2+3d-18=0\iff d=3$."),
 ], es=[
  E(r"Giá một ô tô mới là 900 triệu đồng, mỗi năm giảm 15% so với năm trước.<br>a) Viết công thức giá trị xe sau $n$ năm.<br>b) Sau ít nhất bao nhiêu năm thì giá trị xe còn dưới một nửa ban đầu?", r"a) $T_n=900\cdot0,85^n$ (triệu đồng).<br>b) $0,85^4\approx0,522$; $0,85^5\approx0,444<0,5$. Vậy sau ít nhất 5 năm."),
  E(r"Tính tổng $S=9+99+999+\ldots+\underbrace{99\ldots9}_{10\text{ chữ số}}$.", r"$S=(10-1)+(10^2-1)+\ldots+(10^{10}-1)=\dfrac{10(10^{10}-1)}9-10=11111111110-10=11111111100$."),
 ]),
]
