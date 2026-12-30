# Toan 8 (KNTT, tap 2) - Bai 22. Tinh chat co ban cua phan thuc dai so: phieu hoc tap + bai tap
KEY = "toan8-bai22"

# ---------- PHIEU HOC TAP ----------
# loai "chon": html co {0},{1}... la o chon; dap = dap an tung o; ngan = list cac list (moi o mot bo lua chon, viet Unicode)
def hang(rows):  # rows: (nhan, dap an) -> moi hang mot o chon
    return "".join(f'<div class="cd-row"><span>{t}</span>{{{i}}}</div>' for i, (t, _) in enumerate(rows))
DIEN = [(r"a) $\dfrac{3}{x+2}=\dfrac{?}{x^2+2x}$", "3x"), (r"b) $\dfrac{x-5}{x+1}=\dfrac{x^2-5x}{?}$", "x² + x"), (r"c) $\dfrac{x^2-4}{x^2+2x}=\dfrac{x-2}{?}$", "x")]
DOI_DAU = [(r"a) $\dfrac{5}{2-x}=\dfrac{?}{x-2}$", "−5"), (r"b) $\dfrac{1-x}{3-y}=\dfrac{?}{y-3}$", "x − 1"), (r"c) $\dfrac{x-4}{4-x}$ bằng", "−1")]
RUT_GON = [(r"a) $\dfrac{8x^2y}{12xy^2}$", "2x/(3y)"), (r"b) $\dfrac{3x+6}{x+2}$", "3"), (r"c) $\dfrac{x^2-9}{x^2+3x}$", "(x − 3)/x"), (r"d) $\dfrac{x^2-2x+1}{1-x}$", "1 − x")]
MTC = [(r"a) $\dfrac{1}{6x^2y}$ và $\dfrac{5}{4xy^3}$", "12x²y³"), (r"b) $\dfrac{2}{x-3}$ và $\dfrac{1}{x+3}$", "(x − 3)(x + 3)"), (r"c) $\dfrac{1}{2x+4}$ và $\dfrac{x}{x^2-4}$", "2(x − 2)(x + 2)"), (r"d) $\dfrac{1}{x-5}$ và $\dfrac{2}{5-x}$", "x − 5")]
PHIEU = [
 dict(phan="I. Hình thành kiến thức", id="tc", loai="chon", ten="Hoạt động 1. Tính chất cơ bản của phân thức", de="Tính chất của phân số vẫn đúng với phân thức. Em kiểm tra qua ví dụ sau.",
      html=r"<p>a) Nhân cả tử và mẫu của $\dfrac{x-1}{x}$ với $x+1$, ta được phân thức có tử là {0} và mẫu là {1}.</p>"
           "<p>b) So sánh hai tích: $(x-1)(x^2+x)$ và $x(x^2-1)$ đều bằng {2}. Vậy phân thức mới {3} phân thức ban đầu.</p>"
           r"<p>c) Chia cả tử và mẫu của $\dfrac{6x^2}{9xy}$ cho nhân tử chung $3x$, ta được phân thức {4}.</p>",
      dap=["x² − 1", "x² + x", "x³ − x", "bằng", "2x/(3y)"],
      ngan=[["x² + 1", "x² − 1", "x² − x"], ["x² + x", "x² + 1", "2x + 1"], ["x³ + x", "x³ − 1", "x³ − x"], ["khác", "bằng"], ["2x/(3y)", "2/(3y)", "3x/(2y)"]],
      ghi=r"Ghi nhớ: $\dfrac{A}{B}=\dfrac{A\cdot M}{B\cdot M}$ ($M$ là đa thức khác đa thức 0) và $\dfrac{A}{B}=\dfrac{A:N}{B:N}$ ($N$ là nhân tử chung của $A$ và $B$)."),
 dict(id="dt", loai="chon", ten="Hoạt động 2. Tìm đa thức còn thiếu", de="Xem tử hoặc mẫu đã được nhân (hoặc chia) với đa thức nào, rồi chọn đa thức thay cho dấu “?”.",
      html=hang(DIEN), dap=[d for _, d in DIEN], ngan=[["3", "3x", "3x + 2"], ["x + 1", "x² + 1", "x² + x"], ["x", "x + 2", "x − 2"]]),
 dict(id="dd", loai="chon", ten="Hoạt động 3. Quy tắc đổi dấu", de=r"Nhân cả tử và mẫu với $-1$, ta có $\dfrac{A}{B}=\dfrac{-A}{-B}$. Chọn biểu thức thích hợp.",
      html=hang(DOI_DAU), dap=[d for _, d in DOI_DAU], ngan=[["5", "−5", "5x"], ["x − 1", "1 − x", "x + 1"], ["1", "0", "−1"]],
      ghi="Lưu ý: $-(2-x)=x-2$. Đổi dấu thì phải đổi cả tử và mẫu, không đổi một mình tử hoặc mẫu."),
 dict(id="rg", loai="chon", ten="Hoạt động 4. Rút gọn phân thức", de=r"Rút gọn phân thức $\dfrac{x^2-2x}{x^2-4}$ theo từng bước.",
      html="<p>Bước 1. Phân tích tử và mẫu thành nhân tử: tử $x^2-2x=$ {0}, mẫu $x^2-4=$ {1}.</p><p>Bước 2. Nhân tử chung của tử và mẫu là {2}.</p><p>Bước 3. Chia cả tử và mẫu cho nhân tử chung, ta được {3}.</p>",
      dap=["x(x − 2)", "(x − 2)(x + 2)", "x − 2", "x/(x + 2)"],
      ngan=[["x(x − 2)", "2(x − 1)", "x(x + 2)"], ["(x − 2)²", "(x − 4)(x + 4)", "(x − 2)(x + 2)"], ["x", "x − 2", "x + 2"], ["2x/4", "x/(x − 2)", "x/(x + 2)"]],
      ghi="Ghi nhớ: chỉ chia được cho <b>nhân tử</b> chung. Không được gạch bỏ các <b>số hạng</b> giống nhau, chẳng hạn $x^2$ ở tử và mẫu của phân thức trên."),
 dict(id="qd", loai="chon", ten="Hoạt động 5. Quy đồng mẫu thức", de=r"Quy đồng mẫu thức hai phân thức $\dfrac{1}{x^2+x}$ và $\dfrac{3}{x^2-1}$.",
      html="<p>Bước 1. Phân tích các mẫu: $x^2+x=$ {0}, $x^2-1=$ {1}. Mẫu thức chung (MTC) là {2}.</p><p>Bước 2. Nhân tử phụ của phân thức thứ nhất là {3}, của phân thức thứ hai là {4}.</p>"
           "<p>Bước 3. Nhân cả tử và mẫu với nhân tử phụ. Tử mới của phân thức thứ nhất là {5}, của phân thức thứ hai là {6}.</p>",
      dap=["x(x + 1)", "(x − 1)(x + 1)", "x(x − 1)(x + 1)", "x − 1", "x", "x − 1", "3x"],
      ngan=[["x(x − 1)", "x(x + 1)", "x²(x + 1)"], ["(x − 1)(x + 1)", "(x − 1)²", "x(x − 1)"], ["x(x + 1)", "(x − 1)(x + 1)", "x(x − 1)(x + 1)"], ["x − 1", "x + 1", "x"], ["x + 1", "x", "x − 1"], ["1", "x + 1", "x − 1"], ["3", "3x", "3x − 3"]],
      ghi="Ghi nhớ: nhân tử phụ bằng MTC chia cho mẫu của phân thức đó. MTC lấy đủ các nhân tử, mỗi nhân tử lấy với số mũ cao nhất."),
 dict(phan="II. Luyện tập", id="b1", loai="chon", ten="Bài 1. Rút gọn phân thức", de="Em làm ra nháp rồi chọn kết quả.",
      html=hang(RUT_GON), dap=[d for _, d in RUT_GON], ngan=[["2x/(3y)", "2/(3xy)", "3x/(2y)"], ["6", "x + 3", "3"], ["−3/x", "(x − 3)/x", "(x + 3)/x"], ["x − 1", "1", "1 − x"]]),
 dict(id="b2", loai="chon", ten="Bài 2. Tìm mẫu thức chung", de="Chọn mẫu thức chung đơn giản nhất của mỗi cặp phân thức.",
      html=hang(MTC), dap=[d for _, d in MTC], ngan=[["24x³y⁴", "12x²y³", "12xy"], ["(x − 3)(x + 3)", "(x − 3)²", "x² + 9"], ["(x − 2)(x + 2)", "2(x + 2)", "2(x − 2)(x + 2)"], ["(x − 5)(x + 5)", "x − 5", "(x − 5)²"]]),
 dict(id="b3", loai="viet", ten="Bài 3. Tìm chỗ sai", o=True,
      de=r"Hai bạn rút gọn phân thức như sau:<br>Nam: $\dfrac{x+6}{x+2}=\dfrac{6}{2}=3$. &nbsp; Hoa: $\dfrac{3x+3}{x^2-1}=\dfrac{3(x+1)}{(x-1)(x+1)}=\dfrac{3}{x-1}$.<br>Bạn nào làm đúng, bạn nào làm sai? Vì sao?",
      mau=r"Hoa làm đúng: bạn phân tích thành nhân tử rồi chia cả tử và mẫu cho nhân tử chung $x+1$.<br>Nam làm sai: $x$ là số hạng, không phải nhân tử của tử và mẫu, nên không gạch được. Thử với $x=2$: $\dfrac{2+6}{2+2}=2$, khác $3$."),
 dict(id="b4", loai="viet", ten="Bài 4. Quy đồng mẫu thức", o=True,
      de=r"Quy đồng mẫu thức hai phân thức $\dfrac{2}{x^2-4x+4}$ và $\dfrac{x}{3x-6}$. Em ghi rõ mẫu thức chung và nhân tử phụ.",
      mau=r"$x^2-4x+4=(x-2)^2$ và $3x-6=3(x-2)$ nên MTC là $3(x-2)^2$.<br>Nhân tử phụ lần lượt là $3$ và $x-2$.<br>$\dfrac{2}{x^2-4x+4}=\dfrac{2\cdot 3}{3(x-2)^2}=\dfrac{6}{3(x-2)^2}$; &nbsp; $\dfrac{x}{3x-6}=\dfrac{x(x-2)}{3(x-2)^2}$."),
 dict(phan="III. Vận dụng", id="vd", loai="viet", ten="Bài 5. Lát gạch sân trường", o=True,
      de="Một sân hình vuông có cạnh $x+4$ (m). Nhà trường lát gạch một phần sân hình chữ nhật có hai kích thước $x$ (m) và $x+4$ (m).<br>a) Viết phân thức biểu thị tỉ số giữa diện tích phần lát gạch và diện tích cả sân, rồi rút gọn.<br>b) Khi $x=12$, phần lát gạch chiếm bao nhiêu phần trăm diện tích sân?",
      mau=r"a) Tỉ số là $\dfrac{x(x+4)}{(x+4)^2}=\dfrac{x}{x+4}$ (với $x\gt 0$).<br>b) Khi $x=12$: $\dfrac{12}{12+4}=\dfrac{3}{4}$, tức là 75% diện tích sân."),
]

# ---------- BAI TAP ----------
C, T = lambda q, o, a, e: dict(q=q, o=o, a=a, e=e), lambda t, a, e: dict(t=t, a=a, e=("Đúng. " if a else "Sai. ") + e)
BAI_TAP = [
 dict(id="toan8-bai22-cb", subj="toan", title="Bài tập cơ bản", level="Cơ bản", time=40, note="16 trắc nghiệm · 3 Đúng/Sai · 4 tự luận, có lời giải từng câu",
  mc=[
   C(r"Với $M$ là đa thức khác đa thức 0, phân thức $\dfrac{A}{B}$ bằng phân thức nào sau đây?", [r"$\dfrac{A+M}{B+M}$", r"$\dfrac{A-M}{B-M}$", r"$\dfrac{A\cdot M}{B\cdot M}$", r"$\dfrac{A\cdot M}{B}$"], 2, "Tính chất cơ bản: nhân cả tử và mẫu với cùng một đa thức khác đa thức 0 thì được phân thức bằng phân thức đã cho."),
   C(r"Nhân cả tử và mẫu của phân thức $\dfrac{x}{x+1}$ với $3$, ta được", [r"$\dfrac{3x}{3x+3}$", r"$\dfrac{3x}{3x+1}$", r"$\dfrac{3x}{x+3}$", r"$\dfrac{x+3}{x+4}$"], 0, r"$\dfrac{x}{x+1}=\dfrac{3x}{3(x+1)}=\dfrac{3x}{3x+3}$. Phải nhân 3 với cả mẫu, không chỉ với $x$."),
   C(r"Phân thức $\dfrac{3}{1-x}$ bằng phân thức nào sau đây?", [r"$\dfrac{3}{x-1}$", r"$\dfrac{-3}{x-1}$", r"$\dfrac{-3}{1-x}$", r"$\dfrac{3}{x+1}$"], 1, r"Đổi dấu cả tử và mẫu: $\dfrac{3}{1-x}=\dfrac{-3}{-(1-x)}=\dfrac{-3}{x-1}$."),
   C(r"Rút gọn phân thức $\dfrac{6x}{9x^2}$, ta được", [r"$\dfrac{2x}{3}$", r"$\dfrac{3}{2x}$", r"$\dfrac{2}{3}$", r"$\dfrac{2}{3x}$"], 3, r"Chia cả tử và mẫu cho nhân tử chung $3x$: $\dfrac{6x}{9x^2}=\dfrac{2}{3x}$."),
   C(r"Nhân tử chung của tử và mẫu trong phân thức $\dfrac{x(x-4)}{5(x-4)}$ là", ["$x$", "$5$", "$x-4$", "$5x$"], 2, r"Tử và mẫu cùng chứa nhân tử $x-4$, nên $\dfrac{x(x-4)}{5(x-4)}=\dfrac{x}{5}$."),
   C(r"Rút gọn phân thức $\dfrac{2x+6}{x+3}$, ta được", ["$2$", "$3$", "$4$", "$x+3$"], 0, r"$\dfrac{2x+6}{x+3}=\dfrac{2(x+3)}{x+3}=2$."),
   C(r"Rút gọn phân thức $\dfrac{x^2-25}{x+5}$, ta được", ["$x+5$", "$x-5$", "$x-20$", "$x^2-5$"], 1, r"$\dfrac{x^2-25}{x+5}=\dfrac{(x-5)(x+5)}{x+5}=x-5$."),
   C(r"Đa thức thích hợp thay cho dấu “?” trong $\dfrac{2}{x}=\dfrac{?}{x^2-x}$ là", ["$2$", "$2x$", "$2x-1$", "$2x-2$"], 3, r"$x^2-x=x(x-1)$, mẫu đã được nhân với $x-1$ nên tử là $2(x-1)=2x-2$."),
   C(r"Mẫu thức chung đơn giản nhất của $\dfrac{1}{3x}$ và $\dfrac{2}{5x}$ là", ["$15x$", "$8x$", "$15x^2$", "$x$"], 0, "BCNN của 3 và 5 là 15, nhân tử $x$ có số mũ cao nhất là 1. MTC là $15x$."),
   C(r"Mẫu thức chung đơn giản nhất của $\dfrac{1}{x-1}$ và $\dfrac{3}{x+1}$ là", ["$2x$", "$x-1$", "$(x-1)(x+1)$", "$(x-1)^2$"], 2, "Hai mẫu $x-1$ và $x+1$ không có nhân tử chung nên MTC là tích của chúng."),
   C(r"Mẫu thức chung đơn giản nhất của $\dfrac{1}{2x^2}$ và $\dfrac{5}{6x}$ là", ["$6x$", "$6x^2$", "$12x^3$", "$8x^2$"], 1, "BCNN của 2 và 6 là 6, số mũ cao nhất của $x$ là 2. MTC là $6x^2$."),
   C(r"Khi quy đồng với mẫu thức chung $x(x+7)$, nhân tử phụ của phân thức $\dfrac{4}{x}$ là", ["$x$", "$4$", "$7$", "$x+7$"], 3, "Nhân tử phụ bằng MTC chia cho mẫu: $x(x+7):x=x+7$."),
   C(r"Rút gọn phân thức $\dfrac{x-3}{3-x}$, ta được", ["$1$", "$-1$", "$0$", "$x$"], 1, r"$\dfrac{x-3}{3-x}=\dfrac{x-3}{-(x-3)}=-1$."),
   C(r"Rút gọn phân thức $\dfrac{10x^3y^2}{15xy^4}$, ta được", [r"$\dfrac{2x^2}{3y^2}$", r"$\dfrac{2x^2y^2}{3}$", r"$\dfrac{2x^3}{3y^4}$", r"$\dfrac{5x^2}{y^2}$"], 0, r"Nhân tử chung là $5xy^2$: $\dfrac{10x^3y^2}{15xy^4}=\dfrac{5xy^2\cdot 2x^2}{5xy^2\cdot 3y^2}=\dfrac{2x^2}{3y^2}$."),
   C("Muốn rút gọn một phân thức, bước đầu tiên thường là", ["gạch bỏ các số hạng giống nhau ở tử và mẫu", "cộng tử với mẫu", "nhân tử với mẫu", "phân tích tử và mẫu thành nhân tử (nếu cần)"], 3, "Phân tích thành nhân tử để tìm nhân tử chung, sau đó chia cả tử và mẫu cho nhân tử chung đó."),
   C(r"Viết phân thức $\dfrac{5}{x+2}$ thành phân thức có mẫu $3(x+2)$, ta được", [r"$\dfrac{5}{3(x+2)}$", r"$\dfrac{8}{3(x+2)}$", r"$\dfrac{15}{3(x+2)}$", r"$\dfrac{15x}{3(x+2)}$"], 2, r"Nhân cả tử và mẫu với 3: $\dfrac{5}{x+2}=\dfrac{5\cdot 3}{3(x+2)}=\dfrac{15}{3(x+2)}$."),
  ],
  tf=[
   dict(q=r"Cho phân thức $P=\dfrac{x^2+2x}{x^2-4}$.", s=[
     T("Mẫu thức của $P$ phân tích được thành $(x-2)(x+2)$.", True, "Hiệu hai bình phương: $x^2-4=(x-2)(x+2)$."), T("Nhân tử chung của tử và mẫu là $x+2$.", True, "$x^2+2x=x(x+2)$, mẫu cũng có nhân tử $x+2$."),
     T(r"Rút gọn $P$ ta được $\dfrac{x}{x+2}$.", False, r"$P=\dfrac{x(x+2)}{(x-2)(x+2)}=\dfrac{x}{x-2}$."), T("Tại $x=4$, giá trị của $P$ là $2$.", True, r"$P=\dfrac{4}{4-2}=2$.")]),
   dict(q="Xét tính chất cơ bản của phân thức (các mẫu thức đều khác đa thức 0).", s=[
     T("Cộng cả tử và mẫu với cùng một đa thức thì luôn được phân thức bằng phân thức đã cho.", False, r"Tính chất chỉ đúng với phép nhân và phép chia. Ví dụ $\dfrac{1}{2}$ khác $\dfrac{1+1}{2+1}$."), T("Đổi dấu cả tử và mẫu thì được phân thức bằng phân thức đã cho.", True, r"Đó là nhân cả tử và mẫu với $-1$: $\dfrac{A}{B}=\dfrac{-A}{-B}$."),
     T(r"$\dfrac{x+1}{y+1}=\dfrac{x}{y}$.", False, r"Số 1 là số hạng, không phải nhân tử chung. Thử $x=1$, $y=2$: $\dfrac{2}{3}$ khác $\dfrac{1}{2}$."), T(r"$\dfrac{xz}{yz}=\dfrac{x}{y}$.", True, "Chia cả tử và mẫu cho nhân tử chung $z$.")]),
   dict(q=r"Quy đồng mẫu thức hai phân thức $\dfrac{1}{x^2-3x}$ và $\dfrac{2}{x-3}$.", s=[
     T("$x^2-3x=x(x-3)$.", True, "Đặt nhân tử chung $x$."), T("Mẫu thức chung đơn giản nhất là $x(x-3)$.", True, "$x(x-3)$ chia hết cho cả hai mẫu."),
     T("Nhân tử phụ của phân thức thứ hai là $x-3$.", False, "$x(x-3):(x-3)=x$ nên nhân tử phụ là $x$."), T(r"Sau khi quy đồng, phân thức thứ hai là $\dfrac{2}{x(x-3)}$.", False, r"Phải nhân cả tử với $x$: $\dfrac{2}{x-3}=\dfrac{2x}{x(x-3)}$.")])],
  es=[
   dict(q=r"Rút gọn các phân thức:<br>a) $\dfrac{14x^2y}{21xy^3}$; &nbsp; b) $\dfrac{5x-10}{x^2-2x}$; &nbsp; c) $\dfrac{x^2-16}{x^2+4x}$.", e=r"a) $\dfrac{14x^2y}{21xy^3}=\dfrac{7xy\cdot 2x}{7xy\cdot 3y^2}=\dfrac{2x}{3y^2}$.<br>b) $\dfrac{5x-10}{x^2-2x}=\dfrac{5(x-2)}{x(x-2)}=\dfrac{5}{x}$.<br>c) $\dfrac{x^2-16}{x^2+4x}=\dfrac{(x-4)(x+4)}{x(x+4)}=\dfrac{x-4}{x}$."),
   dict(q=r"Tìm đa thức thích hợp thay cho dấu “?”:<br>a) $\dfrac{4}{x-3}=\dfrac{?}{x^2-9}$; &nbsp; b) $\dfrac{x^2+x}{x^2-1}=\dfrac{x}{?}$; &nbsp; c) $\dfrac{x-7}{2-x}=\dfrac{?}{x-2}$.", e=r"a) $x^2-9=(x-3)(x+3)$ nên tử là $4(x+3)=4x+12$.<br>b) $\dfrac{x^2+x}{x^2-1}=\dfrac{x(x+1)}{(x-1)(x+1)}=\dfrac{x}{x-1}$, đa thức cần tìm là $x-1$.<br>c) Đổi dấu cả tử và mẫu, tử là $-(x-7)=7-x$."),
   dict(q=r"Quy đồng mẫu thức các phân thức:<br>a) $\dfrac{2}{3x}$ và $\dfrac{5}{4x^2}$; &nbsp; b) $\dfrac{1}{x}$ và $\dfrac{3}{x+5}$.", e=r"a) MTC là $12x^2$. $\dfrac{2}{3x}=\dfrac{2\cdot 4x}{12x^2}=\dfrac{8x}{12x^2}$; $\dfrac{5}{4x^2}=\dfrac{5\cdot 3}{12x^2}=\dfrac{15}{12x^2}$.<br>b) MTC là $x(x+5)$. $\dfrac{1}{x}=\dfrac{x+5}{x(x+5)}$; $\dfrac{3}{x+5}=\dfrac{3x}{x(x+5)}$."),
   dict(q=r"Cho phân thức $P=\dfrac{x^2+x}{x^2-1}$.<br>a) Rút gọn $P$.<br>b) Tính giá trị của $P$ tại $x=11$ bằng hai cách: thay vào phân thức ban đầu và thay vào phân thức đã rút gọn. So sánh hai kết quả.", e=r"a) $P=\dfrac{x(x+1)}{(x-1)(x+1)}=\dfrac{x}{x-1}$.<br>b) $x=11$ thỏa mãn ĐKXĐ $x\ne 1$, $x\ne -1$.<br>Cách 1: $\dfrac{11^2+11}{11^2-1}=\dfrac{132}{120}=\dfrac{11}{10}$. Cách 2: $\dfrac{11}{11-1}=\dfrac{11}{10}$.<br>Hai kết quả bằng nhau, tính theo phân thức đã rút gọn nhanh hơn.")]),
 dict(id="toan8-bai22-lt", subj="toan", title="Bài tập luyện thêm", level="Vừa", time=45, note="14 trắc nghiệm · 3 Đúng/Sai · 5 tự luận, có lời giải từng câu",
  mc=[
   C(r"Rút gọn phân thức $\dfrac{x^2+6x+9}{x^2-9}$, ta được", [r"$\dfrac{x-3}{x+3}$", r"$\dfrac{x+3}{x-3}$", "$-6x-1$", r"$\dfrac{1}{x-3}$"], 1, r"$\dfrac{(x+3)^2}{(x-3)(x+3)}=\dfrac{x+3}{x-3}$."),
   C(r"Rút gọn phân thức $\dfrac{x^2-4x}{4-x}$, ta được", ["$x$", "$x-4$", "$-1$", "$-x$"], 3, r"$\dfrac{x(x-4)}{-(x-4)}=-x$."),
   C(r"Mẫu thức chung đơn giản nhất của $\dfrac{3}{x^2-49}$ và $\dfrac{1}{3x+21}$ là", ["$3(x-7)(x+7)$", "$(x-7)(x+7)$", "$3(x+7)$", "$3(x-7)(x+7)^2$"], 0, "$x^2-49=(x-7)(x+7)$ và $3x+21=3(x+7)$. MTC là $3(x-7)(x+7)$."),
   C(r"Rút gọn phân thức $\dfrac{x^2-xy}{x^2-y^2}$, ta được", [r"$\dfrac{x}{x-y}$", r"$\dfrac{x}{y}$", r"$\dfrac{x}{x+y}$", r"$\dfrac{1}{x+y}$"], 2, r"$\dfrac{x(x-y)}{(x-y)(x+y)}=\dfrac{x}{x+y}$."),
   C(r"Đa thức thay cho dấu “?” trong $\dfrac{x-2}{x+3}=\dfrac{?}{x^2+5x+6}$ là", ["$x+2$", "$x^2-4$", "$x^2+4$", "$x^2-4x+4$"], 1, "$x^2+5x+6=(x+3)(x+2)$, mẫu đã được nhân với $x+2$ nên tử là $(x-2)(x+2)=x^2-4$."),
   C(r"Mẫu thức chung đơn giản nhất của $\dfrac{4}{x^2-2x+1}$ và $\dfrac{x}{x-1}$ là", ["$x-1$", "$(x-1)^3$", "$(x-1)(x+1)$", "$(x-1)^2$"], 3, "$x^2-2x+1=(x-1)^2$. Nhân tử $x-1$ lấy số mũ cao nhất là 2."),
   C(r"Khi quy đồng với mẫu thức chung $x(x-2)(x+2)$, nhân tử phụ của phân thức $\dfrac{5}{x^2+2x}$ là", ["$x-2$", "$x+2$", "$x$", "$x(x-2)$"], 0, "$x^2+2x=x(x+2)$, lấy MTC chia cho mẫu này được $x-2$."),
   C("Phân thức nào sau đây <b>không</b> rút gọn được nữa?", [r"$\dfrac{x+1}{x^2-1}$", r"$\dfrac{2x}{4x^2}$", r"$\dfrac{x+1}{x^2+1}$", r"$\dfrac{x-2}{2-x}$"], 2, r"$x+1$ và $x^2+1$ không có nhân tử chung. Ba phân thức còn lại lần lượt rút gọn được thành $\dfrac{1}{x-1}$; $\dfrac{1}{2x}$; $-1$."),
   C("Phép biến đổi nào sau đây đúng?", [r"$\dfrac{x+3}{x+5}=\dfrac{3}{5}$", r"$\dfrac{2x+y}{2x}=y$", r"$\dfrac{x^2+1}{x+1}=x$", r"$\dfrac{3x+3y}{3z}=\dfrac{x+y}{z}$"], 3, r"$\dfrac{3x+3y}{3z}=\dfrac{3(x+y)}{3z}=\dfrac{x+y}{z}$. Ba phương án còn lại đều gạch bỏ số hạng nên sai."),
   C(r"Mẫu thức chung đơn giản nhất của $\dfrac{1}{x-y}$; $\dfrac{2}{y-x}$; $\dfrac{1}{3x}$ là", ["$3x(x-y)(x+y)$", "$3x(x-y)$", "$3x(x-y)^2$", "$x-y$"], 1, r"Đổi dấu $\dfrac{2}{y-x}=\dfrac{-2}{x-y}$ nên chỉ cần các nhân tử $3x$ và $x-y$."),
   C(r"Rút gọn phân thức $\dfrac{x^3+8}{x^2-2x+4}$, ta được", ["$x-2$", "$x+4$", "$x+2$", r"$\dfrac{1}{x+2}$"], 2, r"$x^3+8=(x+2)(x^2-2x+4)$ nên kết quả là $x+2$."),
   C(r"Giá trị của phân thức $\dfrac{x^2-9}{x-3}$ tại $x=97$ là", ["$100$", "$94$", "$97$", "$103$"], 0, r"$\dfrac{(x-3)(x+3)}{x-3}=x+3$. Tại $x=97$, giá trị là $97+3=100$."),
   C(r"Viết phân thức $\dfrac{x}{x-2}$ thành phân thức có mẫu $x^2-4$, ta được", [r"$\dfrac{x+2}{x^2-4}$", r"$\dfrac{x^2+2x}{x^2-4}$", r"$\dfrac{x^2-2x}{x^2-4}$", r"$\dfrac{2x}{x^2-4}$"], 1, r"Nhân cả tử và mẫu với $x+2$: $\dfrac{x(x+2)}{(x-2)(x+2)}=\dfrac{x^2+2x}{x^2-4}$."),
   C("Hình chữ nhật có diện tích $x^2+8x$ (cm²) và chiều rộng $x$ (cm). Chiều dài (cm) là", ["$8x$", "$x^2+8$", "$8$", "$x+8$"], 3, r"$\dfrac{x^2+8x}{x}=\dfrac{x(x+8)}{x}=x+8$."),
  ],
  tf=[
   dict(q=r"Cho phân thức $A=\dfrac{x^2-10x+25}{x^2-5x}$.", s=[
     T(r"Điều kiện xác định của $A$ là $x\ne 0$ và $x\ne 5$.", True, r"Mẫu thức $x^2-5x=x(x-5)$ khác 0 khi $x\ne 0$ và $x\ne 5$."), T("Tử thức của $A$ bằng $(x-5)(x+5)$.", False, "$x^2-10x+25=(x-5)^2$."),
     T(r"Rút gọn $A$ ta được $\dfrac{x-5}{x}$.", True, r"$A=\dfrac{(x-5)^2}{x(x-5)}=\dfrac{x-5}{x}$."), T("Tại $x=10$, giá trị của $A$ là $2$.", False, r"$A=\dfrac{10-5}{10}=\dfrac{1}{2}$.")]),
   dict(q=r"Quy đồng mẫu thức hai phân thức $\dfrac{1}{x^2+2x}$ và $\dfrac{x}{x^2-4}$.", s=[
     T("Mẫu thức chung đơn giản nhất là $x(x-2)(x+2)$.", True, "$x^2+2x=x(x+2)$ và $x^2-4=(x-2)(x+2)$."), T("Nhân tử phụ của phân thức thứ nhất là $x-2$.", True, "MTC chia cho $x(x+2)$ được $x-2$."),
     T("Nhân tử phụ của phân thức thứ hai là $x+2$.", False, "MTC chia cho $(x-2)(x+2)$ được $x$."), T(r"Sau khi quy đồng, phân thức thứ hai là $\dfrac{x^2}{x(x-2)(x+2)}$.", True, r"$\dfrac{x}{x^2-4}=\dfrac{x\cdot x}{x(x-2)(x+2)}$.")]),
   dict(q="Bạn An rút gọn bốn phân thức như sau. Mỗi kết quả đúng hay sai?", s=[
     T(r"$\dfrac{x^2+3}{x+3}=x$.", False, r"Số 3 là số hạng, không gạch được. Thử $x=1$: $\dfrac{4}{4}=1$ thì đúng, nhưng $x=2$: $\dfrac{7}{5}$ khác $2$."), T(r"$\dfrac{2x-2}{4x-4}=\dfrac{1}{2}$.", True, r"$\dfrac{2(x-1)}{4(x-1)}=\dfrac{1}{2}$."),
     T(r"$\dfrac{y-x}{x^2-xy}=\dfrac{1}{x}$.", False, r"$\dfrac{y-x}{x^2-xy}=\dfrac{-(x-y)}{x(x-y)}=\dfrac{-1}{x}$. An quên đổi dấu."), T(r"$\dfrac{(x+y)^2}{x^2+xy}=\dfrac{x+y}{x}$.", True, r"$\dfrac{(x+y)^2}{x(x+y)}=\dfrac{x+y}{x}$.")])],
  es=[
   dict(q=r"Rút gọn các phân thức:<br>a) $\dfrac{3x^2-12}{x^2+4x+4}$; &nbsp; b) $\dfrac{x^2-6x+9}{9-x^2}$; &nbsp; c) $\dfrac{x^3-x}{x^2+x}$.", e=r"a) $\dfrac{3x^2-12}{x^2+4x+4}=\dfrac{3(x-2)(x+2)}{(x+2)^2}=\dfrac{3(x-2)}{x+2}$.<br>b) $\dfrac{x^2-6x+9}{9-x^2}=\dfrac{(3-x)^2}{(3-x)(3+x)}=\dfrac{3-x}{3+x}$.<br>c) $\dfrac{x^3-x}{x^2+x}=\dfrac{x(x-1)(x+1)}{x(x+1)}=x-1$."),
   dict(q=r"Quy đồng mẫu thức các phân thức:<br>a) $\dfrac{3}{2x+6}$ và $\dfrac{x}{x^2-9}$; &nbsp; b) $\dfrac{1}{x^2-x}$ và $\dfrac{2}{x^2-2x+1}$.", e=r"a) $2x+6=2(x+3)$, $x^2-9=(x-3)(x+3)$. MTC là $2(x-3)(x+3)$.<br>$\dfrac{3}{2x+6}=\dfrac{3(x-3)}{2(x-3)(x+3)}$; $\dfrac{x}{x^2-9}=\dfrac{2x}{2(x-3)(x+3)}$.<br>b) $x^2-x=x(x-1)$, $x^2-2x+1=(x-1)^2$. MTC là $x(x-1)^2$.<br>$\dfrac{1}{x^2-x}=\dfrac{x-1}{x(x-1)^2}$; $\dfrac{2}{x^2-2x+1}=\dfrac{2x}{x(x-1)^2}$."),
   dict(q=r"Quy đồng mẫu thức ba phân thức $\dfrac{1}{x+1}$; $\dfrac{2}{1-x}$; $\dfrac{x}{x^2-1}$.", e=r"Đổi dấu: $\dfrac{2}{1-x}=\dfrac{-2}{x-1}$. Mẫu $x^2-1=(x-1)(x+1)$ nên MTC là $(x-1)(x+1)$.<br>$\dfrac{1}{x+1}=\dfrac{x-1}{(x-1)(x+1)}$; $\dfrac{2}{1-x}=\dfrac{-2(x+1)}{(x-1)(x+1)}$; $\dfrac{x}{x^2-1}=\dfrac{x}{(x-1)(x+1)}$."),
   dict(q=r"Tìm số $a$ để hai phân thức $\dfrac{3x}{x-4}$ và $\dfrac{ax(x+1)}{(4-x)(x+1)}$ bằng nhau.", e=r"Rút gọn phân thức thứ hai: $\dfrac{ax(x+1)}{(4-x)(x+1)}=\dfrac{ax}{4-x}=\dfrac{-ax}{x-4}$.<br>Hai phân thức bằng nhau khi $-a=3$, tức là $a=-3$."),
   dict(q=r"Chứng minh giá trị của mỗi phân thức sau không phụ thuộc vào biến (với các giá trị của $x$ thỏa mãn ĐKXĐ):<br>a) $\dfrac{5x^2+15}{x^2+3}$; &nbsp; b) $\dfrac{x^2-(x-2)^2}{x-1}$.", e=r"a) $\dfrac{5x^2+15}{x^2+3}=\dfrac{5(x^2+3)}{x^2+3}=5$.<br>b) $x^2-(x-2)^2=x^2-(x^2-4x+4)=4x-4$, nên $\dfrac{x^2-(x-2)^2}{x-1}=\dfrac{4(x-1)}{x-1}=4$ (với $x\ne 1$).<br>Hai kết quả không chứa $x$ nên giá trị không phụ thuộc vào biến.")]),
 dict(id="toan8-bai22-nc", subj="toan", title="Bài tập vận dụng", level="Nâng cao", time=50, note="12 trắc nghiệm · 3 Đúng/Sai · 6 tự luận, có lời giải từng câu",
  mc=[
   C(r"Rút gọn phân thức $\dfrac{x^2+3x+2}{x^2-1}$, ta được", ["$3x-2$", r"$\dfrac{x+2}{x+1}$", r"$\dfrac{x+2}{x-1}$", r"$\dfrac{x-2}{x-1}$"], 2, r"$x^2+3x+2=x^2+x+2x+2=(x+1)(x+2)$ nên $\dfrac{(x+1)(x+2)}{(x-1)(x+1)}=\dfrac{x+2}{x-1}$."),
   C(r"Rút gọn phân thức $\dfrac{x^3-8}{x^2-2x}$, ta được", [r"$\dfrac{x^2+2x+4}{x}$", r"$\dfrac{x^2-2x+4}{x}$", r"$\dfrac{x^2+4x+4}{x}$", "$x+4$"], 0, r"$\dfrac{(x-2)(x^2+2x+4)}{x(x-2)}=\dfrac{x^2+2x+4}{x}$."),
   C(r"Mẫu thức chung đơn giản nhất của $\dfrac{1}{x^3-1}$ và $\dfrac{x}{x^2-1}$ là", ["$(x-1)(x+1)$", "$(x-1)(x^2+x+1)$", "$(x^3-1)(x^2-1)$", "$(x-1)(x+1)(x^2+x+1)$"], 3, "$x^3-1=(x-1)(x^2+x+1)$ và $x^2-1=(x-1)(x+1)$. Nhân tử chung $x-1$ chỉ lấy một lần."),
   C(r"Biết $\dfrac{x^2+ax}{x^2+5x}=\dfrac{x+2}{x+5}$. Số $a$ bằng", ["$5$", "$2$", "$-2$", "$7$"], 1, r"$\dfrac{x(x+a)}{x(x+5)}=\dfrac{x+a}{x+5}$ nên $a=2$."),
   C(r"Có bao nhiêu số nguyên $x$ để phân thức $\dfrac{3x+6}{x^2+2x}$ có giá trị là số nguyên?", ["$2$", "$3$", "$4$", "$5$"], 2, r"ĐKXĐ: $x\ne 0$, $x\ne -2$. Rút gọn được $\dfrac{3(x+2)}{x(x+2)}=\dfrac{3}{x}$. Giá trị nguyên khi $x\in\{1;-1;3;-3\}$, cả bốn số đều thỏa mãn ĐKXĐ."),
   C(r"Giá trị của phân thức $\dfrac{x^2-2x+1}{x^2-x}$ tại $x=101$ là", [r"$\dfrac{101}{100}$", r"$\dfrac{100}{101}$", "$100$", r"$\dfrac{1}{101}$"], 1, r"$\dfrac{(x-1)^2}{x(x-1)}=\dfrac{x-1}{x}$. Tại $x=101$, giá trị là $\dfrac{100}{101}$."),
   C(r"Biết $x=2y$ và $y\ne 0$. Giá trị của phân thức $\dfrac{x^2-y^2}{x^2+xy}$ là", [r"$\dfrac{1}{2}$", "$2$", r"$\dfrac{3}{2}$", "$1$"], 0, r"$\dfrac{(x-y)(x+y)}{x(x+y)}=\dfrac{x-y}{x}$. Thay $x=2y$ được $\dfrac{2y-y}{2y}=\dfrac{1}{2}$."),
   C(r"Đa thức $P$ thỏa mãn $\dfrac{P}{x^2-x-6}=\dfrac{x+1}{x-3}$ là", ["$x+2$", "$x^2-x-2$", "$x^2+2$", "$x^2+3x+2$"], 3, "$x^2-x-6=(x-3)(x+2)$ nên $P=(x+1)(x+2)=x^2+3x+2$."),
   C(r"Rút gọn phân thức $\dfrac{xy-x+y-1}{y^2-1}$, ta được", [r"$\dfrac{x-1}{y+1}$", r"$\dfrac{x+1}{y-1}$", r"$\dfrac{x+1}{y+1}$", r"$\dfrac{x}{y}$"], 2, r"$xy-x+y-1=x(y-1)+(y-1)=(y-1)(x+1)$ nên $\dfrac{(y-1)(x+1)}{(y-1)(y+1)}=\dfrac{x+1}{y+1}$."),
   C(r"Hình hộp chữ nhật có thể tích $x^3-x$ (cm³) và diện tích đáy $x^2+x$ (cm²), với $x\gt 1$. Chiều cao (cm) là", ["$x-1$", "$x+1$", "$x$", "$x^2-1$"], 0, r"$\dfrac{x^3-x}{x^2+x}=\dfrac{x(x-1)(x+1)}{x(x+1)}=x-1$."),
   C(r"Ô tô đi 60 km đầu với vận tốc $x$ km/h và 60 km sau với vận tốc $x+10$ km/h, nên thời gian đi hai đoạn là $\dfrac{60}{x}$ giờ và $\dfrac{60}{x+10}$ giờ. Quy đồng với mẫu thức chung $x(x+10)$, thời gian đi đoạn sau được viết là", [r"$\dfrac{60}{x(x+10)}$", r"$\dfrac{60x}{x(x+10)}$", r"$\dfrac{60(x+10)}{x(x+10)}$", r"$\dfrac{70}{x(x+10)}$"], 1, r"Nhân tử phụ là $x$: $\dfrac{60}{x+10}=\dfrac{60x}{x(x+10)}$."),
   C(r"Rút gọn phân thức $\dfrac{x^2+4}{x^4-16}$, ta được", [r"$\dfrac{1}{x^2+4}$", r"$\dfrac{1}{x^2-2}$", r"$\dfrac{-1}{4x^2}$", r"$\dfrac{1}{x^2-4}$"], 3, r"$x^4-16=(x^2-4)(x^2+4)$ nên $\dfrac{x^2+4}{(x^2-4)(x^2+4)}=\dfrac{1}{x^2-4}$."),
  ],
  tf=[
   dict(q=r"Cho phân thức $B=\dfrac{x^3-4x}{x^2-2x}$.", s=[
     T(r"Điều kiện xác định của $B$ là $x\ne 0$ và $x\ne 2$.", True, r"$x^2-2x=x(x-2)\ne 0$ khi $x\ne 0$ và $x\ne 2$."), T("Rút gọn $B$ ta được $x-2$.", False, r"$B=\dfrac{x(x-2)(x+2)}{x(x-2)}=x+2$."),
     T("$B$ có giá trị bằng 0 khi $x=-2$.", True, "$x+2=0$ khi $x=-2$, giá trị này thỏa mãn ĐKXĐ."), T("$B$ có giá trị bằng 4 khi $x=2$.", False, "$x=2$ không thỏa mãn ĐKXĐ. Dù đã rút gọn, vẫn phải xét ĐKXĐ của phân thức ban đầu.")]),
   dict(q=r"Vòi A chảy một mình đầy bể trong $x$ giờ, vòi B chảy một mình đầy bể trong $x+2$ giờ ($x\gt 0$).", s=[
     T(r"Mỗi giờ vòi A chảy được $\dfrac{1}{x}$ bể.", True, r"Cả bể mất $x$ giờ nên mỗi giờ được $\dfrac{1}{x}$ bể."), T("Mỗi giờ vòi B chảy được $x+2$ bể.", False, r"Mỗi giờ vòi B chảy được $\dfrac{1}{x+2}$ bể."),
     T(r"Quy đồng với mẫu thức chung $x(x+2)$, lượng nước vòi A chảy trong một giờ là $\dfrac{x+2}{x(x+2)}$ bể.", True, r"Nhân tử phụ là $x+2$: $\dfrac{1}{x}=\dfrac{x+2}{x(x+2)}$."), T("Mỗi giờ vòi B chảy được nhiều nước hơn vòi A.", False, r"Sau khi quy đồng, hai phân thức có cùng mẫu dương $x(x+2)$, tử lần lượt là $x+2$ (vòi A) và $x$ (vòi B). Vì $x+2\gt x$ nên vòi A chảy nhiều hơn.")]),
   dict(q="Dùng quy tắc đổi dấu để xét các đẳng thức sau.", s=[
     T(r"$\dfrac{(x-y)^2}{y-x}=y-x$.", True, r"$(x-y)^2=(y-x)^2$ nên $\dfrac{(y-x)^2}{y-x}=y-x$."), T(r"$\dfrac{x-y}{(y-x)^2}=\dfrac{1}{x-y}$.", True, r"$(y-x)^2=(x-y)^2$ nên $\dfrac{x-y}{(x-y)^2}=\dfrac{1}{x-y}$."),
     T(r"$\dfrac{(x-y)^3}{(y-x)^3}=1$.", False, r"$(y-x)^3=-(x-y)^3$ nên kết quả là $-1$."), T(r"$\dfrac{1-x}{x^2-1}=\dfrac{-1}{x+1}$.", True, r"$\dfrac{-(x-1)}{(x-1)(x+1)}=\dfrac{-1}{x+1}$.")])],
  es=[
   dict(q=r"Rút gọn các phân thức:<br>a) $\dfrac{x^2-5x+6}{x^2-4}$; &nbsp; b) $\dfrac{x^2+xy+2x+2y}{x^2-y^2}$; &nbsp; c) $\dfrac{x^3+1}{x^2+2x+1}$.", e=r"a) $\dfrac{x^2-5x+6}{x^2-4}=\dfrac{(x-2)(x-3)}{(x-2)(x+2)}=\dfrac{x-3}{x+2}$.<br>b) $x^2+xy+2x+2y=x(x+y)+2(x+y)=(x+y)(x+2)$, nên phân thức bằng $\dfrac{(x+y)(x+2)}{(x-y)(x+y)}=\dfrac{x+2}{x-y}$.<br>c) $\dfrac{x^3+1}{x^2+2x+1}=\dfrac{(x+1)(x^2-x+1)}{(x+1)^2}=\dfrac{x^2-x+1}{x+1}$."),
   dict(q=r"Quy đồng mẫu thức các phân thức:<br>a) $\dfrac{1}{x^3-27}$ và $\dfrac{2}{6-2x}$;<br>b) $\dfrac{x}{x^2+2xy+y^2}$; $\dfrac{y}{x^2-y^2}$ và $\dfrac{1}{2x-2y}$.", e=r"a) Rút gọn và đổi dấu: $\dfrac{2}{6-2x}=\dfrac{1}{3-x}=\dfrac{-1}{x-3}$. Vì $x^3-27=(x-3)(x^2+3x+9)$ nên MTC là $x^3-27$.<br>Phân thức thứ nhất giữ nguyên; $\dfrac{2}{6-2x}=\dfrac{-(x^2+3x+9)}{x^3-27}$.<br>b) Các mẫu là $(x+y)^2$; $(x-y)(x+y)$; $2(x-y)$. MTC là $2(x-y)(x+y)^2$.<br>$\dfrac{x}{x^2+2xy+y^2}=\dfrac{2x(x-y)}{2(x-y)(x+y)^2}$; $\dfrac{y}{x^2-y^2}=\dfrac{2y(x+y)}{2(x-y)(x+y)^2}$; $\dfrac{1}{2x-2y}=\dfrac{(x+y)^2}{2(x-y)(x+y)^2}$."),
   dict(q=r"Cho phân thức $P=\dfrac{x^2-9}{x^2-6x+9}$.<br>a) Viết điều kiện xác định và rút gọn $P$.<br>b) Tìm các số nguyên $x$ để $P$ có giá trị là số nguyên.", e=r"a) $x^2-6x+9=(x-3)^2\ne 0$ khi $x\ne 3$. $P=\dfrac{(x-3)(x+3)}{(x-3)^2}=\dfrac{x+3}{x-3}$.<br>b) $x+3=(x-3)+6$, mà $x-3$ chia hết cho $x-3$, nên $P$ nguyên khi $6$ chia hết cho $x-3$.<br>$x-3\in\{1;-1;2;-2;3;-3;6;-6\}$, suy ra $x\in\{4;2;5;1;6;0;9;-3\}$. Các giá trị này đều thỏa mãn ĐKXĐ."),
   dict(q=r"Cho $\dfrac{x}{2}=\dfrac{y}{5}$ với $x$, $y$ khác 0. Tính giá trị của phân thức $\dfrac{x^2+xy}{y^2-xy}$.", e=r"Đặt $\dfrac{x}{2}=\dfrac{y}{5}=k$ ($k\ne 0$), khi đó $x=2k$, $y=5k$.<br>Phân thức bằng $\dfrac{4k^2+10k^2}{25k^2-10k^2}=\dfrac{14k^2}{15k^2}=\dfrac{14}{15}$."),
   dict(q="Từ một tấm bìa hình vuông cạnh $x$ cm ($x\\gt 5$), bạn Mai cắt bỏ một hình vuông cạnh 5 cm ở góc.<br>a) Viết biểu thức tính diện tích phần bìa còn lại.<br>b) Mai cắt phần còn lại rồi ghép vừa khít thành một hình chữ nhật có một cạnh dài $x+5$ (cm). Tính cạnh kia.<br>c) Viết và rút gọn tỉ số giữa diện tích phần còn lại và diện tích hình chữ nhật có hai kích thước $x$ (cm), $x+5$ (cm). Tính tỉ số đó khi $x=20$.", e=r"a) Diện tích còn lại là $x^2-25$ (cm²).<br>b) Cạnh kia là $\dfrac{x^2-25}{x+5}=\dfrac{(x-5)(x+5)}{x+5}=x-5$ (cm).<br>c) Tỉ số là $\dfrac{x^2-25}{x(x+5)}=\dfrac{(x-5)(x+5)}{x(x+5)}=\dfrac{x-5}{x}$. Khi $x=20$, tỉ số là $\dfrac{15}{20}=\dfrac{3}{4}$."),
   dict(q=r"Chứng minh rằng với mọi số tự nhiên $n$, phân số $\dfrac{n+1}{2n+3}$ là phân số tối giản.", e=r"Gọi $d$ là ước chung lớn nhất của $n+1$ và $2n+3$.<br>Khi đó $d$ là ước của $2(n+1)=2n+2$, và $d$ cũng là ước của $2n+3$.<br>Suy ra $d$ là ước của $(2n+3)-(2n+2)=1$, nên $d=1$. Vậy phân số đã cho tối giản.")]),
]
