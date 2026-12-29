# Toan 8 (KNTT, tap 2) - Bai 21. Phan thuc dai so: phieu hoc tap + bai tap
KEY = "toan8-bai21"

# ---------- PHIEU HOC TAP ----------
# loai "chon": html co {0},{1}... la o chon; dap = dap an tung o; ngan = lua chon chung, hoac list cac list (moi o mot bo lua chon)
def hang(rows):  # rows: (nhan, dap an) -> moi hang mot o chon
    return "".join(f'<div class="cd-row"><span>{t}</span>{{{i}}}</div>' for i, (t, _) in enumerate(rows))
LA, KO = "Là phân thức", "Không là phân thức"
NHAN_BIET = [(r"a) $\dfrac{3x+1}{x-2}$", LA), (r"b) $\dfrac{\sqrt{x}}{x+1}$", KO), (r"c) $x^2+5x$", LA), (r"d) $\dfrac{x+1}{0}$", KO), (r"e) $-7$", LA)]
DKXD = [(r"a) $\dfrac{x-1}{x+5}$", "x ≠ −5"), (r"b) $\dfrac{5}{2x-6}$", "x ≠ 3"), (r"c) $\dfrac{x+2}{x^2+1}$", "Mọi giá trị của x"), (r"d) $\dfrac{x+y}{x-y}$", "x ≠ y")]
GIA_TRI = [("ĐKXĐ của $Q$", "x ≠ −2"), ("$Q$ tại $x=0$", "−1/2"), ("$Q$ tại $x=1$", "0"), ("$Q$ tại $x=3$", "8/5"), ("$Q$ tại $x=-3$", "−8")]
PHIEU = [
 dict(phan="I. Hình thành kiến thức", id="kn", loai="chon", ten="Hoạt động 1. Phân thức đại số là gì?", de="Chọn biểu thức hoặc từ thích hợp cho mỗi chỗ trống.",
      html="<p>a) An đạp xe quãng đường 12 km với vận tốc $x$ km/h. Thời gian An đi là {0} giờ.</p>"
           "<p>b) Mua $x$ quyển vở cùng loại hết 60 nghìn đồng. Giá mỗi quyển là {1} nghìn đồng.</p>"
           "<p>c) Hình chữ nhật có diện tích $2x+10$ (m²), chiều rộng $x$ (m). Chiều dài là {2} m.</p>"
           r"<p>d) Các biểu thức trên đều có dạng $\dfrac{A}{B}$, trong đó $A$, $B$ là hai {3} và $B$ khác đa thức 0. Biểu thức như vậy gọi là phân thức đại số, $A$ là {4}, $B$ là {5}.</p>",
      dap=["12/x", "60/x", "(2x + 10)/x", "đa thức", "tử thức", "mẫu thức"],
      ngan=[["12x", "x/12", "12/x"], ["60/x", "60x", "x/60"], ["x/(2x + 10)", "(2x + 10)/x", "x(2x + 10)"]] + [["mẫu thức", "đa thức", "tử thức"]] * 3,
      ghi="Ghi nhớ: mỗi đa thức cũng là một phân thức với mẫu thức bằng 1. Số 0 và số 1 cũng là những phân thức."),
 dict(id="nb", loai="chon", ten="Hoạt động 2. Nhận biết phân thức", de="Mỗi biểu thức sau có là phân thức không?",
      html=hang(NHAN_BIET), dap=[d for _, d in NHAN_BIET], ngan=[LA, KO],
      ghi=r"Lưu ý: $\sqrt{x}$ không phải là đa thức, còn mẫu thức thì phải khác đa thức 0."),
 dict(id="bn", loai="chon", ten="Hoạt động 3. Hai phân thức bằng nhau",
      de=r"Hai phân thức $\dfrac{A}{B}$ và $\dfrac{C}{D}$ bằng nhau nếu $A\cdot D=B\cdot C$. Dùng định nghĩa này để xét hai phân thức $\dfrac{x}{x+2}$ và $\dfrac{x^2-2x}{x^2-4}$.",
      html="<p>a) $A\\cdot D=x(x^2-4)=$ {0}</p><p>b) $B\\cdot C=(x+2)(x^2-2x)=$ {1}</p><p>c) Hai tích này {2} nên hai phân thức đã cho {3}.</p>",
      dap=["x³ − 4x", "x³ − 4x", "bằng nhau", "bằng nhau"],
      ngan=[["x³ − 4", "x³ − 4x", "x² − 4x"], ["x³ − 4x", "x³ + 4x", "x³ − 4x² − 4x"], ["khác nhau", "bằng nhau"], ["bằng nhau", "không bằng nhau"]]),
 dict(id="dk", loai="chon", ten="Hoạt động 4. Điều kiện xác định và giá trị của phân thức", de=r"Xét phân thức $P=\dfrac{x+4}{x-3}$.",
      html="<p>a) Mẫu thức $x-3$ bằng 0 khi $x=$ {0}. Vậy điều kiện xác định của $P$ là {1}.</p><p>b) Tại $x=4$, giá trị của $P$ là {2}.</p>"
           "<p>c) Tại $x=-4$, giá trị của $P$ là {3}.</p><p>d) Tại $x=3$, giá trị của $P$ {4}.</p>",
      dap=["3", "x ≠ 3", "8", "0", "không xác định"],
      ngan=[["−4", "0", "3"], ["x ≠ 3", "x ≠ −4", "x ≠ 0"], ["−8", "1", "8"], ["0", "−1", "không xác định"], ["bằng 0", "bằng 7", "không xác định"]],
      ghi="Ghi nhớ: điều kiện xác định (ĐKXĐ) của phân thức là điều kiện của biến để mẫu thức khác 0. Chỉ tính giá trị của phân thức tại các giá trị của biến thỏa mãn ĐKXĐ."),
 dict(phan="II. Luyện tập", id="b1", loai="chon", ten="Bài 1. Tìm điều kiện xác định", de="Chọn điều kiện xác định của mỗi phân thức.",
      html=hang(DKXD), dap=[d for _, d in DKXD], ngan=[["x ≠ 1", "x ≠ −5", "x ≠ 5"], ["x ≠ 3", "x ≠ −3", "x ≠ 6"], ["x ≠ −1", "x ≠ −2", "Mọi giá trị của x"], ["x ≠ 0", "x ≠ y", "x ≠ −y"]]),
 dict(id="b2", loai="chon", ten="Bài 2. Tính giá trị của phân thức", de=r"Cho phân thức $Q=\dfrac{x^2-1}{x+2}$. Em tính ra nháp rồi chọn kết quả.",
      html=hang(GIA_TRI), dap=[d for _, d in GIA_TRI], ngan=[["x ≠ 1", "x ≠ 2", "x ≠ −2"], ["1/2", "−1/2", "0"], ["0", "1/3", "2/3"], ["9/5", "2", "8/5"], ["−8", "8", "10"]]),
 dict(id="b3", loai="viet", ten="Bài 3. Hai phân thức có bằng nhau không?", o=True,
      de=r"Dùng định nghĩa để giải thích:<br>a) $\dfrac{x-3}{x^2-9}$ và $\dfrac{1}{x+3}$ có bằng nhau không?<br>b) $\dfrac{x+1}{x+2}$ và $\dfrac{1}{2}$ có bằng nhau không?",
      mau=r"a) $(x-3)(x+3)=x^2-9$ và $(x^2-9)\cdot 1=x^2-9$. Hai tích bằng nhau nên hai phân thức bằng nhau.<br>b) $(x+1)\cdot 2=2x+2$ còn $(x+2)\cdot 1=x+2$. Hai đa thức này khác nhau nên hai phân thức không bằng nhau. Em không được “gạch” $x$ ở tử và mẫu khi $x$ chỉ là một số hạng."),
 dict(phan="III. Vận dụng", id="vd", loai="viet", ten="Bài 4. Tính thời gian đi đường", o=True,
      de="Bác Tư đi xe máy trên quãng đường 30 km. Trong 10 km đầu, đường đông nên bác đi với vận tốc $x$ km/h. Trong 20 km sau, bác đi với vận tốc $x+10$ km/h.<br>a) Viết phân thức biểu thị thời gian (giờ) bác đi mỗi đoạn đường.<br>b) Tính tổng thời gian đi khi $x=30$.",
      mau=r"a) Thời gian đi 10 km đầu là $\dfrac{10}{x}$ giờ, thời gian đi 20 km sau là $\dfrac{20}{x+10}$ giờ (với $x\gt 0$).<br>b) Khi $x=30$: $\dfrac{10}{30}+\dfrac{20}{40}=\dfrac{1}{3}+\dfrac{1}{2}=\dfrac{5}{6}$ (giờ), tức là 50 phút."),
]

# ---------- BAI TAP ----------
C, T = lambda q, o, a, e: dict(q=q, o=o, a=a, e=e), lambda t, a, e: dict(t=t, a=a, e=("Đúng. " if a else "Sai. ") + e)
BAI_TAP = [
 dict(id="toan8-bai21-cb", subj="toan", title="Bài tập cơ bản", level="Cơ bản", time=30, note="12 trắc nghiệm · 2 Đúng/Sai · 3 tự luận, có lời giải từng câu",
  mc=[
   C("Biểu thức nào sau đây <b>không</b> phải là phân thức?", [r"$\dfrac{x+1}{x-2}$", r"$\dfrac{\sqrt{x}}{x+3}$", r"$x^2-4$", r"$\dfrac{5}{3y}$"], 1, r"$\sqrt{x}$ không phải là đa thức nên $\dfrac{\sqrt{x}}{x+3}$ không là phân thức. Đa thức $x^2-4$ là phân thức có mẫu thức bằng 1."),
   C(r"Tử thức của phân thức $\dfrac{5x-2}{3x+1}$ là", ["$5x-2$", "$3x+1$", "$5x$", "$3x$"], 0, "Tử thức là đa thức nằm trên dấu gạch: $5x-2$. Mẫu thức là $3x+1$."),
   C(r"Giá trị của phân thức $\dfrac{2x+1}{x-1}$ tại $x=2$ là", ["$3$", "$-5$", "$5$", "$1$"], 2, r"$x=2$ thỏa mãn ĐKXĐ $x\ne 1$. Giá trị là $\dfrac{2\cdot 2+1}{2-1}=5$."),
   C(r"Điều kiện xác định của phân thức $\dfrac{3x}{x-7}$ là", [r"$x\ne 0$", r"$x\ne -7$", r"$x\ne 3$", r"$x\ne 7$"], 3, r"Mẫu thức khác 0: $x-7\ne 0$, tức là $x\ne 7$."),
   C(r"Điều kiện xác định của phân thức $\dfrac{x+3}{2x+8}$ là", [r"$x\ne -4$", r"$x\ne 4$", r"$x\ne -3$", r"$x\ne -8$"], 0, r"$2x+8\ne 0$ khi $2x\ne -8$, tức là $x\ne -4$."),
   C(r"Hai phân thức $\dfrac{A}{B}$ và $\dfrac{C}{D}$ bằng nhau nếu", [r"$A\cdot B=C\cdot D$", r"$A\cdot D=B\cdot C$", r"$A\cdot C=B\cdot D$", "$A+D=B+C$"], 1, r"Theo định nghĩa: $\dfrac{A}{B}=\dfrac{C}{D}$ nếu $A\cdot D=B\cdot C$."),
   C(r"Phân thức $\dfrac{x-5}{x+2}$ có giá trị bằng 0 khi", ["$x=-2$", "$x=0$", "$x=5$", "$x=-5$"], 2, r"Tử thức bằng 0 khi $x=5$. Khi đó mẫu thức bằng $7\ne 0$ nên phân thức có giá trị bằng 0."),
   C("Cặp phân thức nào sau đây có mẫu thức giống nhau?", [r"$\dfrac{x+1}{x-2}$ và $\dfrac{x-2}{x+1}$", r"$\dfrac{3}{x+4}$ và $\dfrac{5x}{x+4}$", r"$\dfrac{x}{x+1}$ và $\dfrac{x}{x-1}$", r"$\dfrac{2}{x}$ và $\dfrac{2}{x^2}$"], 1, "Hai phân thức ở phương án B cùng có mẫu thức là $x+4$."),
   C("Phân thức nào sau đây xác định với mọi giá trị của $x$?", [r"$\dfrac{1}{x}$", r"$\dfrac{x}{x+1}$", r"$\dfrac{x+3}{x-2}$", r"$\dfrac{x-1}{x^2+4}$"], 3, r"$x^2\ge 0$ nên $x^2+4\ge 4$, mẫu thức luôn khác 0. Ba phân thức còn lại lần lượt không xác định tại $x=0$; $x=-1$; $x=2$."),
   C("Xe khách đi quãng đường 90 km với vận tốc $x$ km/h. Thời gian đi (giờ) là", ["$90x$", r"$\dfrac{x}{90}$", r"$\dfrac{90}{x}$", "$90-x$"], 2, "Thời gian bằng quãng đường chia cho vận tốc."),
   C(r"Phân thức nào sau đây bằng phân thức $\dfrac{x}{3}$?", [r"$\dfrac{2x}{6}$", r"$\dfrac{x^2}{3}$", r"$\dfrac{x+1}{4}$", r"$\dfrac{3}{x}$"], 0, r"$x\cdot 6=6x$ và $3\cdot 2x=6x$ nên $\dfrac{x}{3}=\dfrac{2x}{6}$."),
   C(r"Giá trị của phân thức $\dfrac{x+y}{x-y}$ tại $x=3$, $y=1$ là", ["$4$", r"$\dfrac{1}{2}$", "$-2$", "$2$"], 3, r"$\dfrac{3+1}{3-1}=\dfrac{4}{2}=2$."),
  ],
  tf=[
   dict(q=r"Cho phân thức $P=\dfrac{x+6}{x-2}$.", s=[
     T(r"Điều kiện xác định của $P$ là $x\ne 2$.", True, r"$x-2\ne 0$ khi $x\ne 2$."), T("Tại $x=0$, giá trị của $P$ là $3$.", False, r"$P=\dfrac{6}{-2}=-3$."),
     T("Tại $x=-6$, giá trị của $P$ bằng $0$.", True, r"$P=\dfrac{0}{-8}=0$."), T("Tại $x=2$, giá trị của $P$ bằng $8$.", False, "Tại $x=2$ mẫu thức bằng 0 nên giá trị của $P$ không xác định.")]),
   dict(q="Xét khái niệm phân thức đại số.", s=[
     T("Mỗi đa thức cũng là một phân thức.", True, "Đa thức được coi là phân thức có mẫu thức bằng 1."), T("Số 0 không phải là phân thức.", False, "Số 0 là một đa thức nên cũng là phân thức."),
     T(r"Mẫu thức của $\dfrac{3}{x+1}$ là $3$.", False, "Mẫu thức là $x+1$, còn $3$ là tử thức."), T(r"$\dfrac{x^2+1}{y-4}$ là phân thức.", True, "Tử và mẫu đều là đa thức, mẫu khác đa thức 0.")])],
  es=[
   dict(q=r"Viết điều kiện xác định của mỗi phân thức:<br>a) $\dfrac{4x}{x-9}$; &nbsp; b) $\dfrac{x+1}{5x+10}$; &nbsp; c) $\dfrac{2x-3}{x^2+7}$.", e=r"a) $x-9\ne 0$, tức là $x\ne 9$.<br>b) $5x+10\ne 0$, tức là $x\ne -2$.<br>c) $x^2+7\ge 7$ nên mẫu thức luôn khác 0. Phân thức xác định với mọi giá trị của $x$."),
   dict(q=r"Cho phân thức $A=\dfrac{x^2+2x-3}{x+3}$. Viết điều kiện xác định rồi tính giá trị của $A$ tại $x=0$; $x=1$; $x=2$.", e=r"ĐKXĐ: $x\ne -3$. Cả ba giá trị đã cho đều thỏa mãn.<br>Tại $x=0$: $A=\dfrac{-3}{3}=-1$.<br>Tại $x=1$: $A=\dfrac{1+2-3}{4}=0$.<br>Tại $x=2$: $A=\dfrac{4+4-3}{5}=1$."),
   dict(q=r"Dùng định nghĩa, chứng minh $\dfrac{2x}{x-1}=\dfrac{2x^2+2x}{x^2-1}$.", e=r"$2x(x^2-1)=2x^3-2x$.<br>$(x-1)(2x^2+2x)=2x^3+2x^2-2x^2-2x=2x^3-2x$.<br>Hai tích bằng nhau nên hai phân thức bằng nhau.")]),
 dict(id="toan8-bai21-lt", subj="toan", title="Bài tập luyện thêm", level="Vừa", time=35, note="10 trắc nghiệm · 3 Đúng/Sai · 4 tự luận, có lời giải từng câu",
  mc=[
   C("Phân thức có tử thức là $x+2$ và mẫu thức là $3x-1$ là", [r"$\dfrac{3x-1}{x+2}$", r"$\dfrac{x+2}{3x+1}$", r"$\dfrac{x+2}{3x-1}$", r"$\dfrac{x-2}{3x-1}$"], 2, "Tử thức viết trên dấu gạch, mẫu thức viết dưới dấu gạch."),
   C(r"Điều kiện xác định của phân thức $\dfrac{x+5}{3x-12}$ là", [r"$x\ne -4$", r"$x\ne 4$", r"$x\ne 12$", r"$x\ne -5$"], 1, r"$3x-12\ne 0$ khi $3x\ne 12$, tức là $x\ne 4$."),
   C(r"Giá trị của phân thức $\dfrac{x^2+1}{2x-1}$ tại $x=-1$ là", [r"$-\dfrac{2}{3}$", r"$\dfrac{2}{3}$", "$0$", "$-2$"], 0, r"$\dfrac{(-1)^2+1}{2\cdot(-1)-1}=\dfrac{2}{-3}=-\dfrac{2}{3}$."),
   C(r"Phân thức $\dfrac{x+3}{x^2-1}$ <b>không</b> xác định tại giá trị nào sau đây?", ["$x=0$", "$x=-3$", "$x=3$", "$x=-1$"], 3, "Tại $x=-1$, mẫu thức bằng $(-1)^2-1=0$. Tại ba giá trị còn lại, mẫu thức đều khác 0."),
   C(r"Điều kiện xác định của phân thức $\dfrac{7}{x(x-5)}$ là", [r"$x\ne 0$", r"$x\ne 5$", r"$x\ne 0$ và $x\ne 5$", r"$x\ne 7$"], 2, r"Tích $x(x-5)$ khác 0 khi cả hai thừa số đều khác 0: $x\ne 0$ và $x\ne 5$."),
   C(r"Phân thức nào sau đây bằng phân thức $\dfrac{x}{x+1}$?", [r"$\dfrac{2x}{2x+2}$", r"$\dfrac{x+1}{x+2}$", r"$\dfrac{x^2}{x^2+1}$", r"$\dfrac{2x}{x+2}$"], 0, r"$x(2x+2)=2x^2+2x$ và $(x+1)\cdot 2x=2x^2+2x$ nên hai phân thức bằng nhau."),
   C(r"Phân thức $\dfrac{x^2-3x}{x^2-9}$ có giá trị bằng 0 khi", ["$x=3$", "$x=0$", "$x=0$ hoặc $x=3$", "$x=-3$"], 1, r"$x^2-3x=x(x-3)=0$ khi $x=0$ hoặc $x=3$. ĐKXĐ là $x\ne 3$ và $x\ne -3$ nên chỉ nhận $x=0$."),
   C(r"Giá trị của phân thức $\dfrac{2x-y}{x+y}$ tại $x=2$, $y=-1$ là", ["$3$", "$-5$", "$1$", "$5$"], 3, r"$\dfrac{2\cdot 2-(-1)}{2+(-1)}=\dfrac{5}{1}=5$."),
   C("Tam giác có diện tích 24 cm², một cạnh đáy dài $x$ cm. Chiều cao ứng với cạnh đáy đó (cm) là", [r"$\dfrac{24}{x}$", r"$\dfrac{12}{x}$", r"$\dfrac{48}{x}$", r"$\dfrac{x}{48}$"], 2, r"Diện tích bằng nửa tích của đáy và chiều cao, nên chiều cao là $\dfrac{2\cdot 24}{x}=\dfrac{48}{x}$ (cm)."),
   C("Một nhóm có $x$ bạn cần gấp 120 ngôi sao giấy và chia đều công việc. Nếu có thêm 2 bạn tham gia thì số ngôi sao mỗi bạn phải gấp là", [r"$\dfrac{120}{x}$", r"$\dfrac{120}{x+2}$", r"$\dfrac{122}{x}$", r"$\dfrac{x+2}{120}$"], 1, r"Nhóm có $x+2$ bạn nên mỗi bạn gấp $\dfrac{120}{x+2}$ ngôi sao."),
  ],
  tf=[
   dict(q=r"Cho phân thức $A=\dfrac{x^2-4x+4}{x-2}$.", s=[
     T(r"Điều kiện xác định của $A$ là $x\ne 2$.", True, r"$x-2\ne 0$ khi $x\ne 2$."), T("Tại $x=0$, giá trị của $A$ là $-2$.", True, r"$A=\dfrac{4}{-2}=-2$."),
     T("$A$ có giá trị bằng 0 tại $x=2$.", False, "$x=2$ không thỏa mãn ĐKXĐ nên giá trị của $A$ không xác định."), T("Tại $x=5$, giá trị của $A$ là $3$.", True, r"$A=\dfrac{25-20+4}{3}=\dfrac{9}{3}=3$.")]),
   dict(q=r"Cho phân thức $Q=\dfrac{x-y}{x+y}$.", s=[
     T(r"Điều kiện xác định của $Q$ là $x+y\ne 0$.", True, "Mẫu thức phải khác 0."), T("Tại $x=3$, $y=2$, giá trị của $Q$ là $5$.", False, r"$Q=\dfrac{3-2}{3+2}=\dfrac{1}{5}$."),
     T("Tại $x=1$, $y=-1$, giá trị của $Q$ là $0$.", False, "Khi đó $x+y=0$ nên giá trị của $Q$ không xác định."), T("Tại $x=y=1$, giá trị của $Q$ là $0$.", True, r"$Q=\dfrac{0}{2}=0$.")]),
   dict(q="Một cửa hàng cho thuê xe đạp thu 20 nghìn đồng tiền phí ban đầu và 15 nghìn đồng cho mỗi giờ thuê. Bạn Hà thuê xe $x$ giờ ($x$ là số nguyên dương).", s=[
     T("Tổng số tiền Hà trả là $15x+20$ (nghìn đồng).", True, "Tiền thuê $x$ giờ là $15x$, cộng thêm phí ban đầu 20."), T(r"Số tiền trung bình cho mỗi giờ thuê là $\dfrac{15x+20}{x}$ (nghìn đồng).", True, "Lấy tổng số tiền chia cho số giờ."),
     T("Thuê 4 giờ thì trung bình mỗi giờ hết 20 nghìn đồng.", True, r"$\dfrac{15\cdot 4+20}{4}=\dfrac{80}{4}=20$."), T("Thuê càng lâu thì số tiền trung bình mỗi giờ càng tăng.", False, "Số tiền này giảm, vì phí ban đầu được chia cho nhiều giờ hơn. Ví dụ thuê 1 giờ hết 35 nghìn đồng, thuê 4 giờ thì trung bình 20 nghìn đồng một giờ.")])],
  es=[
   dict(q=r"Viết điều kiện xác định của mỗi phân thức:<br>a) $\dfrac{x+2}{4x-10}$; &nbsp; b) $\dfrac{3}{x^2+6x+9}$; &nbsp; c) $\dfrac{x-1}{x^2-x}$.", e=r"a) $4x-10\ne 0$, tức là $x\ne \dfrac{5}{2}$.<br>b) $x^2+6x+9=(x+3)^2\ne 0$, tức là $x\ne -3$.<br>c) $x^2-x=x(x-1)\ne 0$, tức là $x\ne 0$ và $x\ne 1$."),
   dict(q=r"Cho phân thức $C=\dfrac{2x-6}{x+1}$.<br>a) Viết điều kiện xác định và tính giá trị của $C$ tại $x=1$; $x=-3$.<br>b) Tìm $x$ để $C$ có giá trị bằng 0.<br>c) Tìm $x$ để $C$ có giá trị bằng 1.", e=r"a) ĐKXĐ: $x\ne -1$. Tại $x=1$: $C=\dfrac{-4}{2}=-2$. Tại $x=-3$: $C=\dfrac{-12}{-2}=6$.<br>b) $2x-6=0$ khi $x=3$ (thỏa mãn ĐKXĐ).<br>c) $C=1$ khi $2x-6=x+1$, suy ra $x=7$ (thỏa mãn ĐKXĐ)."),
   dict(q=r"Tìm đa thức $P$ biết $\dfrac{x+1}{x-3}=\dfrac{P}{x^2-3x}$.", e=r"Theo định nghĩa: $P\cdot(x-3)=(x+1)(x^2-3x)=(x+1)\cdot x\cdot(x-3)$.<br>Vậy $P=x(x+1)=x^2+x$."),
   dict(q="Một mảnh vườn hình chữ nhật có diện tích 200 m², chiều rộng $x$ m.<br>a) Viết phân thức biểu thị chiều dài mảnh vườn.<br>b) Khi $x=10$, tính tiền làm hàng rào quanh vườn, biết mỗi mét hàng rào hết 50 nghìn đồng.", e=r"a) Chiều dài là $\dfrac{200}{x}$ (m).<br>b) Khi $x=10$, chiều dài là $\dfrac{200}{10}=20$ (m). Chu vi là $2(10+20)=60$ (m). Số tiền là $60\cdot 50=3000$ (nghìn đồng), tức là 3 triệu đồng.")]),
 dict(id="toan8-bai21-nc", subj="toan", title="Bài tập vận dụng", level="Nâng cao", time=40, note="8 trắc nghiệm · 3 Đúng/Sai · 4 tự luận, có lời giải từng câu",
  mc=[
   C(r"Điều kiện xác định của phân thức $\dfrac{x+1}{x^2-9}$ là", [r"$x\ne 9$", r"$x\ne 3$ và $x\ne -3$", r"$x\ne 3$", r"$x\ne -1$"], 1, r"$x^2-9=(x-3)(x+3)\ne 0$ khi $x\ne 3$ và $x\ne -3$."),
   C(r"Điều kiện xác định của phân thức $\dfrac{5}{x^2-4x}$ là", [r"$x\ne 4$", r"$x\ne 0$", r"$x\ne 2$ và $x\ne -2$", r"$x\ne 0$ và $x\ne 4$"], 3, r"$x^2-4x=x(x-4)\ne 0$ khi $x\ne 0$ và $x\ne 4$."),
   C(r"Phân thức $\dfrac{x^2-4}{x-2}$ có giá trị bằng 0 khi", ["$x=-2$", "$x=2$", "$x=2$ hoặc $x=-2$", "$x=4$"], 0, r"Tử thức $(x-2)(x+2)$ bằng 0 khi $x=2$ hoặc $x=-2$. ĐKXĐ là $x\ne 2$ nên chỉ nhận $x=-2$."),
   C(r"Đa thức $M$ thỏa mãn $\dfrac{M}{x+3}=\dfrac{x^2-3x}{x^2-9}$ là", ["$x-3$", "$x^2$", "$x$", "$x+3$"], 2, r"Ta có $M(x^2-9)=(x+3)(x^2-3x)=x(x+3)(x-3)=x(x^2-9)$. Vậy $M=x$."),
   C(r"Biết phân thức $\dfrac{x+a}{x-1}$ có giá trị bằng 4 tại $x=3$. Số $a$ bằng", ["$3$", "$5$", "$8$", "$1$"], 1, r"$\dfrac{3+a}{2}=4$ nên $3+a=8$, suy ra $a=5$."),
   C("Phân thức nào sau đây có giá trị dương với mọi giá trị của $x$?", [r"$\dfrac{x}{x^2+1}$", r"$\dfrac{x-1}{2}$", r"$\dfrac{-3}{x^2+2}$", r"$\dfrac{5}{x^2+1}$"], 3, r"$x^2+1\gt 0$ với mọi $x$ và $5\gt 0$ nên $\dfrac{5}{x^2+1}\gt 0$. Tại $x=0$, ba phân thức còn lại có giá trị lần lượt là $0$; $-\dfrac{1}{2}$; $-\dfrac{3}{2}$."),
   C("Phân thức nào sau đây bằng $3$?", [r"$\dfrac{3x+1}{x+1}$", r"$\dfrac{x+3}{x}$", r"$\dfrac{3x+3}{x+1}$", r"$\dfrac{3x}{x+3}$"], 2, r"$(3x+3)\cdot 1=3(x+1)$ nên $\dfrac{3x+3}{x+1}=\dfrac{3}{1}=3$."),
   C("Bể chứa được 600 lít, trong bể đã có sẵn 120 lít nước. Vòi chảy mỗi phút $x$ lít. Thời gian (phút) để vòi chảy đầy bể là", [r"$\dfrac{480}{x}$", r"$\dfrac{600}{x}$", r"$\dfrac{720}{x}$", r"$\dfrac{x}{480}$"], 0, r"Lượng nước cần thêm là $600-120=480$ (lít), nên thời gian là $\dfrac{480}{x}$ phút."),
  ],
  tf=[
   dict(q=r"Cho phân thức $P=\dfrac{x^2-1}{x^2+2x}$.", s=[
     T(r"Điều kiện xác định của $P$ là $x\ne 0$ và $x\ne -2$.", True, r"$x^2+2x=x(x+2)\ne 0$ khi $x\ne 0$ và $x\ne -2$."), T(r"Tại $x=2$, giá trị của $P$ là $\dfrac{3}{8}$.", True, r"$P=\dfrac{4-1}{4+4}=\dfrac{3}{8}$."),
     T("Giá trị của $P$ xác định tại $x=-2$.", False, "Tại $x=-2$, mẫu thức bằng $4-4=0$."), T("$P$ chỉ có giá trị bằng 0 khi $x=1$.", False, "Tử thức bằng 0 khi $x=1$ hoặc $x=-1$, cả hai đều thỏa mãn ĐKXĐ.")]),
   dict(q="Dùng định nghĩa hai phân thức bằng nhau để xét các khẳng định sau.", s=[
     T(r"$\dfrac{x+2}{x^2-4}=\dfrac{1}{x-2}$.", True, r"$(x+2)(x-2)=x^2-4=(x^2-4)\cdot 1$."), T(r"$\dfrac{x+1}{x+3}=\dfrac{1}{3}$.", False, r"$3(x+1)=3x+3$, khác $x+3$."),
     T(r"$\dfrac{-x}{y}=\dfrac{x}{-y}$.", True, r"$(-x)\cdot(-y)=xy$ và $y\cdot x=xy$."), T(r"$\dfrac{x^2}{xy}=\dfrac{x}{y}$.", True, r"$x^2\cdot y=x^2y$ và $xy\cdot x=x^2y$.")]),
   dict(q=r"Một ca nô có vận tốc riêng $x$ km/h, đi trên khúc sông dài 36 km. Vận tốc dòng nước là 3 km/h ($x\gt 3$).", s=[
     T("Vận tốc ca nô khi xuôi dòng là $x+3$ (km/h).", True, "Xuôi dòng thì cộng thêm vận tốc dòng nước."), T(r"Thời gian ca nô xuôi dòng là $\dfrac{36}{x+3}$ giờ.", True, "Thời gian bằng quãng đường chia cho vận tốc."),
     T(r"Thời gian ca nô ngược dòng là $\dfrac{36}{3-x}$ giờ.", False, r"Vận tốc ngược dòng là $x-3$ nên thời gian là $\dfrac{36}{x-3}$ giờ."),
     T("Với $x=15$, thời gian ngược dòng nhiều hơn thời gian xuôi dòng 1 giờ.", True, r"Xuôi dòng: $\dfrac{36}{18}=2$ (giờ). Ngược dòng: $\dfrac{36}{12}=3$ (giờ).")])],
  es=[
   dict(q=r"Cho phân thức $B=\dfrac{x^2-5x+6}{x-2}$.<br>a) Viết điều kiện xác định của $B$.<br>b) Tính giá trị của $B$ tại $x=0$ và $x=5$.<br>c) Tìm $x$ để $B$ có giá trị bằng 0.", e=r"a) $x\ne 2$.<br>b) Tại $x=0$: $B=\dfrac{6}{-2}=-3$. Tại $x=5$: $B=\dfrac{25-25+6}{3}=2$.<br>c) $x^2-5x+6=x^2-2x-3x+6=x(x-2)-3(x-2)=(x-2)(x-3)$. Tử thức bằng 0 khi $x=2$ hoặc $x=3$. Vì $x\ne 2$ nên $x=3$."),
   dict(q=r"Tìm các số nguyên $x$ để phân thức $\dfrac{6}{x+1}$ có giá trị là số nguyên.", e=r"ĐKXĐ: $x\ne -1$. Giá trị là số nguyên khi $x+1$ là ước của 6: $x+1\in\{1;-1;2;-2;3;-3;6;-6\}$.<br>Vậy $x\in\{0;-2;1;-3;2;-4;5;-7\}$."),
   dict(q=r"a) Giải thích vì sao phân thức $\dfrac{8}{x^2-2x+5}$ xác định với mọi giá trị của $x$.<br>b) Tìm giá trị lớn nhất của phân thức đó.", e=r"a) $x^2-2x+5=(x^2-2x+1)+4=(x-1)^2+4\ge 4$ nên mẫu thức luôn khác 0.<br>b) Tử thức là số dương không đổi, nên phân thức lớn nhất khi mẫu thức nhỏ nhất. Mẫu thức nhỏ nhất bằng 4 khi $x=1$. Vậy giá trị lớn nhất là $\dfrac{8}{4}=2$, đạt được khi $x=1$."),
   dict(q="Lớp 8A đặt in áo lớp. Xưởng thu 300 nghìn đồng tiền thiết kế cho cả đơn hàng và 80 nghìn đồng cho mỗi áo. Lớp đặt $x$ áo.<br>a) Viết phân thức biểu thị số tiền trung bình (nghìn đồng) phải trả cho mỗi áo.<br>b) Tính số tiền trung bình đó khi $x=30$ và $x=50$. Em có nhận xét gì?", e=r"a) Tổng số tiền là $80x+300$ (nghìn đồng), nên trung bình mỗi áo là $\dfrac{80x+300}{x}$ (nghìn đồng), với $x$ là số nguyên dương.<br>b) Với $x=30$: $\dfrac{2700}{30}=90$ (nghìn đồng). Với $x=50$: $\dfrac{4300}{50}=86$ (nghìn đồng). Đặt càng nhiều áo thì tiền trung bình mỗi áo càng giảm, vì tiền thiết kế được chia cho nhiều áo hơn.")]),
]
