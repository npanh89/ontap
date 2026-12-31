# Toan 11 - Cuoi HK1: De 5-10 (de on so 1-6 soan 26/11 - 20/12/2026), De 11 (de kiem tra soan 06/12/2026, dang sau 20 ngay) va De co ban (13/12/2026)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hinh import khoi, tr, do_thi, lang_tru, hop
def bang(dau, nhom, hang, ts):
    g = lambda t, c: f"<{c}>{t}</{c}>"
    return f'<div class="tkwrap"><table class="tk"><tr>{g(dau, "th")}{"".join(g(x, "td") for x in nhom.split())}</tr><tr>{g(hang, "th")}{"".join(g(x, "td") for x in ts.split())}</tr></table></div>'
C = lambda q, o, a, e: dict(q=q, o=o, a="ABCD".index(a), e=e)
T = lambda t, a, e: dict(t=t, a=a, e=e)
S = lambda q, a, e, unit="": dict(q=q, a=a, e=e, **({"unit": unit} if unit else {}))
CSN = "Trong các dãy số sau, dãy số nào là một cấp số nhân?"
SAI, DUNG = "Trong các khẳng định dưới đây, khẳng định nào <b>sai</b>?", "Khẳng định nào sau đây đúng?"
LN, LX = r"\lim\limits_{n\to+\infty}", lambda a: r"\lim\limits_{x\to" + a + "}"
HBH = "Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành tâm $O$."
C1, C2 = "<b>Câu 1 (1,0 điểm).</b> ", "<b>Câu 2 (2,0 điểm).</b> "
def de(so, muc, mc, tf, sa, es):
    return dict(id=f"toan11-de{so}-ck1", subj="toan", title=f"Đề {so}", level=muc, time=60, w=dict(mc=.25, tf=1, sa=.5, es=3),
                note="12 trắc nghiệm · 2 Đúng/Sai · 4 trả lời ngắn · 2 câu tự luận — có lời giải từng câu", mc=mc, tf=tf, sa=sa, es=es)
def ham(tu, mau, tai, gt, mien):
    return rf"Cho hàm số $f(x)=\begin{{cases}}\dfrac{{{tu}}}{{{mau}}} & \text{{khi }} x\ne{tai}\\ {gt} & \text{{khi }} x={tai}\end{{cases}}$ (xác định trên ${mien}$)."
# ---- hinh ----
P = lang_tru(); P.update(M=tr(P["A"], P["B"]), N=tr(P["A"], P["C"]), P=tr(P["A"], P["A'"]))
LT = "A-B B-C C-C' C'-A' A'-A B-B' A'-B' B'-C'"; NLT = {"A": "l", "B": "b", "C": "r", "A'": "l", "B'": "br", "C'": "r"}
H5 = khoi(P, LT + " P-M", "A-C M-N N-P", dict(NLT, M="bl", N="tr", P="l"))
Q = lang_tru(); Q.update(M=tr(Q["A"], Q["B"]), N=tr(Q["A"], Q["C"]))
Q["G"] = tuple(sum(Q[k][i] for k in "ABC") / 3 for i in (0, 1)); Q["K"] = (Q["G"][0], Q["G"][1] + 2.8)
H9 = khoi(Q, LT, "A-C M-N G-K", dict(NLT, **{"B'": "bl"}, M="bl", N="tr", G="br", K="tr"))
R = dict(S=(1.6, 3.2), A=(0, 0), B=(1, -1.3), C=(4, -1.3), D=(3, 0)); R.update(M=tr(R["S"], R["A"]), N=tr(R["S"], R["B"]), P=tr(R["S"], R["C"]))
H6 = khoi(R, "S-A A-B B-C C-S S-B M-N N-P", "A-D D-C S-D M-P", dict(S="t", A="l", B="b", C="r", D="bl", M="l", N="bl", P="r"))
X = hop(); X.update(M=tr(X["A"], X["B"]), N=tr(X["A"], X["D"]))
H7 = khoi(X, "A-B B-C C-C' C'-D' D'-A' A'-A B-B' A'-B' B'-C'", "A-D D-C D-D' M-N", {"A": "l", "B": "b", "C": "r", "D": "tr", "A'": "l", "B'": "br", "C'": "r", "D'": "t", "M": "bl", "N": "t"})
Y = dict(A=(1.6, 3), B=(0, 0), C=(1.8, -1.1), D=(3.8, 0)); Y.update(M=tr(Y["A"], Y["B"]), N=tr(Y["A"], Y["C"]), P=tr(Y["A"], Y["D"]))
H8 = khoi(Y, "A-B A-C A-D B-C C-D M-N N-P", "B-D M-P", dict(A="t", B="l", C="b", D="r", M="l", N="br", P="r"))
G9 = do_thi([dict(duong=[(lambda x: .4 + .35 * x, -.4, 2), (lambda x: 2 + .35 * (x - 2), 2, 3.8)], dac=[(2, 1.1)], rong=[(2, 2)], dong=1.1),
             dict(duong=[(lambda x: .8 + .25 * (x - 2) ** 2, -.4, 3.8)], rong=[(2, .8)], dac=[(2, 2.1)], dong=2.1),
             dict(duong=[(lambda x: 1.9 - .27 * (x - 2) ** 2, -.4, 3.8)], dong=1.9),
             dict(duong=[(lambda x: .1 + .45 / (2 - x), -.4, 1.8), (lambda x: 2.3 - .4 / (x - 2), 2.2, 3.8)], tc=1)], 2)
G10 = do_thi([dict(duong=[(lambda x: .5 + .6 * x, -.4, 3.6)], rong=[(1, 1.1)], dac=[(1, .5)], dong=1.1),
              dict(duong=[(lambda x: .2 + .4 / (1 - x), -.4, .83), (lambda x: .2 + .4 / (x - 1), 1.15, 3.8)], tc=1),
              dict(duong=[(lambda x: 1.7 - .45 * (x - 1), -.4, 1), (lambda x: .6 + .4 * (x - 1), 1, 3.8)], dac=[(1, 1.7)], rong=[(1, .6)], dong=1.7),
              dict(duong=[(lambda x: .6 - .6 * (x - 1), -.4, 1), (lambda x: .6 + .65 * (x - 1), 1, 3.8)], dong=.6)], 1)
Z = dict(S=(1.6, 3.2), A=(0, 0), B=(1.2, -1), C=(4.2, -1), D=(3, 0)); Z.update(M=tr(Z["S"], Z["A"]), N=tr(Z["S"], Z["D"]), O=tr(Z["A"], Z["C"]))
H11 = khoi(Z, "S-A A-B B-C C-S S-B", "A-D D-C S-D A-C B-D M-N O-M O-N", dict(S="t", A="l", B="b", C="r", D="tr", M="l", N="tr", O="b"))
G11 = do_thi([dict(duong=[(lambda x: .7 + .7 * (x - 1) ** 2, -.4, 2.8)], dong=.7), dict(duong=[(lambda x: 1.4 - .7 * (x - 1), -.4, 1), (lambda x: 1.4 + .7 * (x - 1), 1, 3.2)], dong=1.4),
              dict(duong=[(lambda x: 1 + .35 * (x - 1), -.4, 1), (lambda x: 2 + .6 * (x - 1), 1, 2.7)], dac=[(1, 1)], rong=[(1, 2)], dong=2), dict(duong=[(lambda x: 2.1 - .7 * x, -.4, 3.4)], dong=1.4)], 1)
HINH4 = ["Hình A", "Hình B", "Hình C", "Hình D"]
MOT_DT = "Hai mặt phẳng phân biệt cùng song song với một đường thẳng thì song song với nhau."

BO = [
 de(5, "Vừa", [
  C(CSN, [r"$3;\,6;\,9;\,12;\ldots$", r"$1;\,3;\,9;\,27;\ldots$", r"$2;\,4;\,8;\,14;\ldots$", r"$5;\,10;\,20;\,30;\ldots$"], "B", "Mỗi số hạng gấp 3 lần số hạng đứng trước nên $q=3$. Các dãy còn lại có tỉ số giữa hai số hạng liên tiếp thay đổi."),
  C("Cho cấp số nhân $(u_n)$ có số hạng đầu $u_1=2$, công bội $q=3$. Giá trị của $u_5$ bằng", ["$54$", "$486$", "$162$", "$18$"], "C", r"$u_5=u_1q^4=2\cdot 3^4=162$."),
  C("Một trạm xe buýt thống kê thời gian chờ xe của các hành khách trong một buổi sáng:" + bang("Thời gian (phút)", "[0;5) [5;10) [10;15) [15;20) [20;25)", "Số hành khách", "8 14 20 9 4") + "Giá trị đại diện của nhóm $[10;15)$ là", ["$12{,}5$", "$10$", "$15$", "$20$"], "A", r"$\dfrac{10+15}{2}=12{,}5$."),
  C("Một nhóm người dân thống kê quãng đường chạy bộ mỗi buổi sáng:" + bang("Quãng đường (km)", "[1;2) [2;3) [3;4) [4;5) [5;6)", "Số người", "12 25 30 18 7") + "Có bao nhiêu người chạy bộ <b>dưới</b> 3 km mỗi buổi sáng?", ["$25$", "$67$", "$30$", "$37$"], "D", "$12+25=37$ người."),
  C("Một khu phố thống kê lượng điện tiêu thụ trong một tháng của các hộ gia đình:" + bang("Điện năng (kWh)", "[100;150) [150;200) [200;250) [250;300) [300;350)", "Số hộ", "6 14 21 11 8") + "Cỡ mẫu của mẫu số liệu trên bằng", ["$50$", "$60$", "$21$", "$5$"], "B", "$6+14+21+11+8=60$."),
  C(SAI, [rf"${LN}\dfrac{{1}}{{n^2}}=0$", rf"${LN}\left(\dfrac23\right)^n=0$", rf"${LN}3^n=0$", rf"${LN}c=c$ ($c$ là hằng số)"], "C", rf"$3\gt1$ nên ${LN}3^n=+\infty$."),
  C(r"Tổng $S=2+1+\dfrac12+\dfrac14+\ldots+\dfrac{1}{2^{n-2}}+\ldots$ bằng", ["$4$", "$2$", r"$\dfrac83$", "$3$"], "A", r"Cấp số nhân lùi vô hạn với $u_1=2$, $q=\dfrac12$: $S=\dfrac{2}{1-\frac12}=4$."),
  C(rf"Cho ${LX('2')}f(x)=3$. Giá trị của ${LX('2')}\left[2f(x)-x^2+1\right]$ bằng", ["$11$", "$1$", "$7$", "$3$"], "D", r"$2\cdot3-2^2+1=3$."),
  C(rf"Nếu ${LX('-1')}\dfrac{{2x^3+x}}{{x-1}}=a$ thì giá trị của $S=2a+1$ bằng", ["$4$", r"$\dfrac52$", "$2$", "$-2$"], "A", r"$a=\dfrac{-2-1}{-1-1}=\dfrac32$ nên $S=2\cdot\dfrac32+1=4$."),
  C(r"Hàm số nào sau đây liên tục trên $\mathbb R$?", [r"$y=\dfrac1x$", r"$y=\tan x$", r"$y=\sqrt x$", "$y=x^3-2x+1$"], "D", r"Hàm đa thức liên tục trên $\mathbb R$. Ba hàm còn lại không xác định trên cả $\mathbb R$."),
  C(DUNG, [MOT_DT, "Nếu hai mặt phẳng song song thì mọi đường thẳng nằm trong mặt phẳng này đều song song với mặt phẳng kia.", r"Nếu hai mặt phẳng $(P)$ và $(Q)$ song song, $a\subset(P)$, $b\subset(Q)$ thì $a\parallel b$.", "Qua một điểm nằm ngoài một mặt phẳng có vô số mặt phẳng song song với mặt phẳng đó."], "B", "Đường thẳng nằm trong mặt phẳng này không có điểm chung với mặt phẳng kia. Các ý khác sai: hai mặt phẳng có thể cắt nhau, $a$ và $b$ có thể chéo nhau, và qua điểm đó chỉ có một mặt phẳng song song."),
  C("Cho hình hộp $ABCD.A'B'C'D'$. Mặt phẳng $(A'BD)$ song song với mặt phẳng nào sau đây?", ["$(AB'C)$", "$(BC'D)$", "$(B'CD')$", "$(ACD')$"], "C", r"$BD\parallel B'D'$ và $A'B\parallel D'C$ (vì $A'BCD'$ là hình bình hành) nên $(A'BD)\parallel(B'CD')$."),
 ], [
  dict(q=ham("x^2-5x+6", r"\sqrt{x+2}-2", 2, "m^2+3m-4", r"[-2;+\infty)"), s=[
   T("Giá trị của hàm số tại $x=2$ là $f(2)=m^2+3m-4$.", True, "Theo định nghĩa hàm số."),
   T(rf"${LX('2')}f(x)=4$.", False, rf"Với $x\ne2$: $f(x)=(x-3)(\sqrt{{x+2}}+2)$ nên ${LX('2')}f(x)=(-1)\cdot4=-4$."),
   T(rf"Hàm số $f(x)$ liên tục tại $x=2$ khi và chỉ khi ${LX('2')}f(x)=f(2)$.", True, "Định nghĩa hàm số liên tục tại một điểm."),
   T("Có hai giá trị nguyên của $m$ để hàm số $f(x)$ liên tục tại $x=2$.", True, r"$m^2+3m-4=-4\iff m=0$ hoặc $m=-3$.")]),
  dict(q="Cho hình lăng trụ tam giác $ABC.A'B'C'$. Gọi $M,N,P$ lần lượt là trung điểm của các cạnh $AB$, $AC$, $AA'$." + H5, s=[
   T(r"$AA'\parallel(MNP)$.", False, "$AA'$ đi qua điểm $P$ thuộc $(MNP)$ nên cắt $(MNP)$ tại $P$."),
   T(r"$(MNP)\parallel(A'BC)$.", True, r"$MN\parallel BC$, $MP\parallel A'B$ (đường trung bình); $MN$, $MP$ cắt nhau và nằm trong $(MNP)$."),
   T("Hình lăng trụ có $5$ mặt và $9$ cạnh.", True, "2 mặt đáy và 3 mặt bên; $3+3+3=9$ cạnh."),
   T(r"$(MNP)\parallel(A'B'C')$.", False, r"Nếu vậy thì $(A'BC)\parallel(A'B'C')$, vô lí vì hai mặt phẳng này có điểm chung $A'$.")]),
 ], [
  S(r"Một xưởng sản xuất có tổng chi phí để sản xuất $x$ sản phẩm là $C(x)=45x+12\,000$ (nghìn đồng). Gọi $\overline{C}(x)=\dfrac{C(x)}{x}$ là chi phí trung bình cho mỗi sản phẩm. Khi $x\to+\infty$, $\overline{C}(x)$ dần đến bao nhiêu nghìn đồng?", 45, r"$\overline{C}(x)=45+\dfrac{12\,000}{x}\to45$.", "nghìn đồng"),
  S(rf"Cho ${LN}\dfrac{{3n^3-2n+7}}{{an^3+n^2}}=\dfrac34$ với $a\in\mathbb R$. Tính $a^2+a$.", 20, r"Chia tử và mẫu cho $n^3$: giới hạn bằng $\dfrac3a=\dfrac34\Rightarrow a=4$; $a^2+a=20$."),
  S("Thời gian sử dụng điện thoại mỗi ngày của học sinh khối 11 một trường:" + bang("Thời gian (giờ)", "[0;1) [1;2) [2;3) [3;4) [4;5)", "Số học sinh", "10 24 38 20 8") + "Tìm trung vị của mẫu số liệu (làm tròn đến hàng phần mười).", 2.4, r"$n=100$, $\dfrac n2=50$; tần số tích lũy $10;34;72$ nên nhóm chứa trung vị là $[2;3)$. $M_e=2+\dfrac{50-34}{38}\approx2{,}42\approx2{,}4$.", "giờ"),
  S(r"Một cửa hàng có doanh thu tháng đầu tiên là 200 triệu đồng. Kể từ tháng thứ hai, doanh thu mỗi tháng tăng $5\%$ so với tháng liền trước. Tính tổng doanh thu trong 12 tháng đầu (triệu đồng, làm tròn đến hàng đơn vị).", 3183, r"Cấp số nhân $u_1=200$, $q=1{,}05$: $S_{12}=200\cdot\dfrac{1{,}05^{12}-1}{0{,}05}\approx3183{,}43\approx3183$.", "triệu đồng"),
 ], [
  dict(q=C1 + rf"Tính giới hạn $L={LX('2')}\dfrac{{2x^2-5x+2}}{{x-2}}$.", e=rf"$L={LX('2')}\dfrac{{(x-2)(2x-1)}}{{x-2}}={LX('2')}(2x-1)=3$."),
  dict(q=C2 + HBH + r" Gọi $M$, $N$ lần lượt là trung điểm của $SA$, $SD$.<br>a) Chứng minh $MN\parallel(SBC)$.<br>b) Chứng minh $(OMN)\parallel(SBC)$.", e=r"a) $MN$ là đường trung bình của tam giác $SAD$ nên $MN\parallel AD\parallel BC$. Mà $BC\subset(SBC)$, $MN\not\subset(SBC)$ nên $MN\parallel(SBC)$.<br>b) $O$, $M$ là trung điểm của $AC$, $SA$ nên $OM\parallel SC$, suy ra $OM\parallel(SBC)$. $OM$ và $MN$ cắt nhau tại $M$, cùng nằm trong $(OMN)$ và cùng song song với $(SBC)$ nên $(OMN)\parallel(SBC)$."),
 ]),
 de(6, "Vừa", [
  C(CSN, [r"$2;\,5;\,8;\,11;\ldots$", r"$1;\,2;\,4;\,7;\ldots$", r"$4;\,8;\,12;\,16;\ldots$", r"$3;\,-6;\,12;\,-24;\ldots$"], "D", "Mỗi số hạng bằng số hạng đứng trước nhân với $-2$, nên $q=-2$."),
  C("Cho cấp số nhân $(u_n)$ có số hạng đầu $u_1=5$, công bội $q=2$. Giá trị của $u_4$ bằng", ["$40$", "$80$", "$20$", "$13$"], "A", r"$u_4=5\cdot2^3=40$."),
  C("Cân nặng của các học sinh lớp 11A:" + bang("Cân nặng (kg)", "[40;45) [45;50) [50;55) [55;60) [60;65)", "Số học sinh", "7 15 22 10 6") + "Nhóm có tần số lớn nhất là", ["$[45;50)$", "$[50;55)$", "$[55;60)$", "$[60;65)$"], "B", "Tần số lớn nhất là 22, ứng với nhóm $[50;55)$."),
  C("Thời gian tự học mỗi tuần của một nhóm học sinh:" + bang("Thời gian (giờ)", "[0;2) [2;4) [4;6) [6;8) [8;10)", "Số học sinh", "5 12 18 11 4") + "Có bao nhiêu học sinh tự học <b>từ</b> 6 giờ trở lên mỗi tuần?", ["$11$", "$33$", "$15$", "$4$"], "C", "$11+4=15$ học sinh."),
  C("Một nhà máy kiểm tra tuổi thọ của một lô bóng đèn:" + bang("Tuổi thọ (giờ)", "[1000;1200) [1200;1400) [1400;1600) [1600;1800)", "Số bóng đèn", "9 16 23 8") + "Độ dài của mỗi nhóm bằng", ["$200$", "$1000$", "$100$", "$4$"], "A", "$1200-1000=200$."),
  C(SAI, [rf"${LN}\dfrac{{1}}{{\sqrt n}}=0$", rf"${LN}\left(-\dfrac12\right)^n=0$", rf"${LN}\dfrac{{1}}{{n^3}}=0$", rf"${LN}\left(\dfrac54\right)^n=0$"], "D", r"$\dfrac54\gt1$ nên giới hạn này bằng $+\infty$."),
  C(r"Tổng $S=3+1+\dfrac13+\dfrac19+\ldots+\dfrac{1}{3^{n-2}}+\ldots$ bằng", ["$4$", r"$\dfrac92$", "$6$", "$3$"], "B", r"$u_1=3$, $q=\dfrac13$: $S=\dfrac{3}{1-\frac13}=\dfrac92$."),
  C(rf"Cho ${LX('1')}f(x)=-2$. Giá trị của ${LX('1')}\left[3f(x)+x^2-4\right]$ bằng", ["$1$", "$-1$", "$-9$", "$-11$"], "C", r"$3\cdot(-2)+1-4=-9$."),
  C(rf"Nếu ${LX('1')}\dfrac{{x^3+3x}}{{x+1}}=a$ thì giá trị của $S=a^2+1$ bằng", ["$3$", "$4$", "$5$", "$2$"], "C", r"$a=\dfrac{1+3}{2}=2$ nên $S=5$."),
  C(r"Hàm số nào sau đây <b>không</b> liên tục trên $\mathbb R$?", [r"$y=\dfrac{x+1}{x-2}$", "$y=x^2-3x$", r"$y=\sin x$", "$y=|x|$"], "A", "Hàm số $y=\\dfrac{x+1}{x-2}$ không xác định tại $x=2$."),
  C(DUNG, ["Nếu đường thẳng $a$ song song với mặt phẳng $(P)$ thì $a$ song song với mọi đường thẳng nằm trong $(P)$.", "Hai đường thẳng phân biệt cùng song song với một mặt phẳng thì song song với nhau.", "Nếu hai mặt phẳng $(P)$ và $(Q)$ song song thì mọi đường thẳng nằm trong $(P)$ đều song song với mọi đường thẳng nằm trong $(Q)$.", r"Nếu mặt phẳng $(P)$ chứa hai đường thẳng cắt nhau và cả hai đường thẳng đó cùng song song với mặt phẳng $(Q)$ thì $(P)\parallel(Q)$."], "D", "Đây là điều kiện để hai mặt phẳng song song. Ở các ý còn lại, hai đường thẳng có thể chéo nhau."),
  C("Cho hình hộp $ABCD.A'B'C'D'$. Mặt phẳng $(BA'C')$ song song với mặt phẳng nào sau đây?", ["$(AB'C)$", "$(ACD')$", "$(A'BD)$", "$(B'CD')$"], "B", r"$A'C'\parallel AC$ và $BA'\parallel CD'$ nên $(BA'C')\parallel(ACD')$."),
 ], [
  dict(q=ham("x^2+x-2", r"\sqrt{x+3}-2", 1, "m^2-m+6", r"[-3;+\infty)"), s=[
   T("Giá trị của hàm số tại $x=1$ là $f(1)=m^2-m+6$.", True, "Theo định nghĩa hàm số."),
   T(rf"${LX('1')}f(x)=12$.", True, rf"Với $x\ne1$: $f(x)=(x+2)(\sqrt{{x+3}}+2)$ nên giới hạn bằng $3\cdot4=12$."),
   T(rf"Hàm số $f(x)$ liên tục tại $x=1$ khi và chỉ khi ${LX('1')}f(x)\ne f(1)$.", False, rf"Phải là ${LX('1')}f(x)=f(1)$."),
   T("Tổng các giá trị của $m$ để hàm số $f(x)$ liên tục tại $x=1$ bằng $1$.", True, r"$m^2-m+6=12\iff m=3$ hoặc $m=-2$; tổng bằng $1$.")]),
  dict(q="Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $M,N,P$ lần lượt là trung điểm của các cạnh $SA$, $SB$, $SC$." + H6, s=[
   T("Hình chóp $S.ABCD$ có $5$ mặt và $8$ cạnh.", True, "1 mặt đáy và 4 mặt bên; 4 cạnh đáy và 4 cạnh bên."),
   T(r"$NP\parallel(SAB)$.", False, "$N$ thuộc $SB$ nằm trong $(SAB)$, còn $P$ không thuộc $(SAB)$, nên $NP$ cắt $(SAB)$ tại $N$."),
   T(r"$(MNP)\parallel(ABCD)$.", True, r"$MN\parallel AB$, $NP\parallel BC$ (đường trung bình); $MN$, $NP$ cắt nhau tại $N$."),
   T(r"$SD\parallel(MNP)$.", False, r"$(MNP)\parallel(ABCD)$ nên $(MNP)$ cắt $SD$ tại trung điểm của $SD$.")]),
 ], [
  S(r"Một phòng thí nghiệm nuôi cấy vi khuẩn. Sau $t$ ngày, số lượng vi khuẩn (nghìn con) được ước tính bởi $N(t)=\dfrac{120t+30}{2t+5}$. Khi $t\to+\infty$, số lượng vi khuẩn dần đến bao nhiêu nghìn con?", 60, r"Chia tử và mẫu cho $t$: giới hạn bằng $\dfrac{120}{2}=60$.", "nghìn con"),
  S(rf"Cho ${LN}\dfrac{{an+5}}{{3n-2}}=2$ với $a\in\mathbb R$. Tính $a^2-2a$.", 24, r"Giới hạn bằng $\dfrac a3=2\Rightarrow a=6$; $a^2-2a=36-12=24$."),
  S("Quãng đường từ nhà đến trường của học sinh lớp 11B:" + bang("Quãng đường (km)", "[0;2) [2;4) [4;6) [6;8) [8;10)", "Số học sinh", "12 20 15 9 4") + "Tìm tứ phân vị thứ nhất $Q_1$ của mẫu số liệu (làm tròn đến hàng phần mười nếu cần).", 2.3, r"$n=60$, $\dfrac n4=15$; tần số tích lũy $12;32$ nên $Q_1$ thuộc $[2;4)$: $Q_1=2+\dfrac{15-12}{20}\cdot2=2{,}3$.", "km"),
  S(r"Bạn An tiết kiệm tiền: tháng đầu tiên bỏ ống 500 nghìn đồng, kể từ tháng thứ hai, số tiền bỏ ống mỗi tháng nhiều hơn tháng liền trước $10\%$. Tính tổng số tiền An tiết kiệm được sau 12 tháng (triệu đồng, làm tròn đến hàng phần mười).", 10.7, r"Cấp số nhân $u_1=0{,}5$, $q=1{,}1$: $S_{12}=0{,}5\cdot\dfrac{1{,}1^{12}-1}{0{,}1}\approx10{,}69\approx10{,}7$.", "triệu đồng"),
 ], [
  dict(q=C1 + rf"Tính giới hạn $L={LX('-1')}\dfrac{{x^2-2x-3}}{{x+1}}$.", e=rf"$L={LX('-1')}\dfrac{{(x+1)(x-3)}}{{x+1}}={LX('-1')}(x-3)=-4$."),
  dict(q=C2 + HBH + r" Gọi $M$, $N$ lần lượt là trung điểm của $SC$, $SD$.<br>a) Chứng minh $MN\parallel(SAB)$.<br>b) Chứng minh $(OMN)\parallel(SAB)$.", e=r"a) $MN$ là đường trung bình của tam giác $SCD$ nên $MN\parallel CD\parallel AB$. Mà $AB\subset(SAB)$, $MN\not\subset(SAB)$ nên $MN\parallel(SAB)$.<br>b) $O$, $M$ là trung điểm của $AC$, $SC$ nên $OM\parallel SA$, suy ra $OM\parallel(SAB)$. $OM$ và $MN$ cắt nhau tại $M$, cùng nằm trong $(OMN)$ và cùng song song với $(SAB)$ nên $(OMN)\parallel(SAB)$."),
 ]),
 de(7, "Vừa", [
  C(CSN, [r"$1;\,4;\,7;\,10;\ldots$", r"$2;\,3;\,5;\,8;\ldots$", r"$16;\,8;\,4;\,2;\ldots$", r"$1;\,4;\,9;\,16;\ldots$"], "C", r"Mỗi số hạng bằng một nửa số hạng đứng trước: $q=\dfrac12$."),
  C("Cho cấp số nhân $(u_n)$ có số hạng đầu $u_1=3$, công bội $q=-2$. Giá trị của $u_4$ bằng", ["$24$", "$-48$", "$48$", "$-24$"], "D", r"$u_4=3\cdot(-2)^3=-24$."),
  C("Thời gian ngủ mỗi đêm của một nhóm học sinh:" + bang("Thời gian (giờ)", "[4;5) [5;6) [6;7) [7;8) [8;9) [9;10)", "Số học sinh", "3 10 18 14 5 2") + "Mẫu số liệu trên có bao nhiêu nhóm?", ["$6$", "$5$", "$52$", "$7$"], "A", "Bảng có 6 nhóm, từ $[4;5)$ đến $[9;10)$."),
  C("Số tiền cước điện thoại trong một tháng của một nhóm người:" + bang("Số tiền (nghìn đồng)", "[50;100) [100;150) [150;200) [200;250) [250;300)", "Số người", "8 20 16 9 5") + "Có bao nhiêu người có số tiền cước <b>từ</b> 150 nghìn đồng trở lên?", ["$16$", "$30$", "$25$", "$14$"], "B", "$16+9+5=30$ người."),
  C("Nhiệt độ cao nhất trong ngày tại một địa phương trong một tháng:" + bang("Nhiệt độ (°C)", "[24;28) [28;32) [32;36) [36;40)", "Số ngày", "4 11 10 5") + "Giá trị đại diện của nhóm $[32;36)$ là", ["$32$", "$36$", "$4$", "$34$"], "D", r"$\dfrac{32+36}{2}=34$."),
  C(SAI, [rf"${LN}\dfrac2n=0$", rf"${LN}\left(\dfrac{{\pi}}{{3}}\right)^n=0$", rf"${LN}(0{{,}}9)^n=0$", rf"${LN}\dfrac{{1}}{{n+1}}=0$"], "B", r"$\dfrac{\pi}{3}\gt1$ nên giới hạn này bằng $+\infty$."),
  C(r"Tổng $S=4+2+1+\dfrac12+\ldots+\dfrac{1}{2^{n-3}}+\ldots$ bằng", ["$6$", "$4$", "$8$", "$16$"], "C", r"$u_1=4$, $q=\dfrac12$: $S=\dfrac{4}{1-\frac12}=8$."),
  C(rf"Cho ${LX('3')}f(x)=1$. Giá trị của ${LX('3')}\left[4f(x)-2x+5\right]$ bằng", ["$3$", "$15$", "$-7$", "$9$"], "A", r"$4\cdot1-2\cdot3+5=3$."),
  C(rf"Nếu ${LX('0')}\dfrac{{x^2-4x+3}}{{x-1}}=a$ thì giá trị của $S=a^2-2a$ bằng", ["$3$", "$15$", "$-3$", "$9$"], "B", r"$a=\dfrac{3}{-1}=-3$ nên $S=9+6=15$."),
  C("Hàm số nào sau đây liên tục tại điểm $x=1$?", [r"$y=\dfrac{1}{x-1}$", r"$y=\dfrac{x+2}{x^2-1}$", r"$y=\sqrt{x+3}$", r"$y=\tan\dfrac{\pi x}{2}$"], "C", r"$\sqrt{x+3}$ xác định trên $[-3;+\infty)$ và liên tục tại $x=1$. Ba hàm còn lại không xác định tại $x=1$."),
  C(DUNG, [r"Nếu đường thẳng $a$ không nằm trong mặt phẳng $(P)$ và $a$ song song với một đường thẳng nằm trong $(P)$ thì $a\parallel(P)$.", "Nếu đường thẳng $a$ song song với mặt phẳng $(P)$ thì trong $(P)$ có duy nhất một đường thẳng song song với $a$.", MOT_DT, "Nếu đường thẳng $a$ song song với hai mặt phẳng cắt nhau thì $a$ cắt giao tuyến của hai mặt phẳng đó."], "A", "Đây là điều kiện để đường thẳng song song với mặt phẳng."),
  C("Cho hình lăng trụ $ABC.A'B'C'$. Gọi $M,N,P$ lần lượt là trung điểm của các cạnh $AA'$, $BB'$, $CC'$. Mặt phẳng $(MNP)$ song song với mặt phẳng nào sau đây?", ["$(A'BC)$", "$(AB'C')$", "$(ABC')$", "$(ABC)$"], "D", r"$ABNM$ và $BCPN$ là các hình bình hành nên $MN\parallel AB$, $NP\parallel BC$. Vậy $(MNP)\parallel(ABC)$."),
 ], [
  dict(q=ham("x^2-3x-4", r"\sqrt{x+5}-3", 4, "m^2-4m+30", r"[-5;+\infty)"), s=[
   T("Giá trị của hàm số tại $x=4$ là $f(4)=m^2-4m+30$.", True, "Theo định nghĩa hàm số."),
   T(rf"${LX('4')}f(x)=6$.", False, r"Với $x\ne4$: $f(x)=(x+1)(\sqrt{x+5}+3)$ nên giới hạn bằng $5\cdot6=30$."),
   T("Khi $m=1$ thì hàm số $f(x)$ liên tục tại $x=4$.", False, r"$f(4)=1-4+30=27\ne30$."),
   T("Có đúng một giá trị nguyên dương của $m$ để hàm số $f(x)$ liên tục tại $x=4$.", True, r"$m^2-4m+30=30\iff m=0$ hoặc $m=4$; chỉ $m=4$ là số nguyên dương.")]),
  dict(q="Cho hình hộp $ABCD.A'B'C'D'$. Gọi $M,N$ lần lượt là trung điểm của các cạnh $AB$, $AD$." + H7, s=[
   T(r"$MN\parallel(CB'D')$.", True, r"$MN\parallel BD\parallel B'D'\subset(CB'D')$ và $MN\not\subset(CB'D')$."),
   T("Hình hộp có $6$ mặt và $8$ cạnh.", False, "Hình hộp có 6 mặt, 12 cạnh và 8 đỉnh."),
   T(r"$(ABB'A')\parallel(DCC'D')$.", True, "Hai mặt đối diện của hình hộp song song với nhau."),
   T(r"$A'C\parallel(ABCD)$.", False, "$C$ thuộc $(ABCD)$, $A'$ không thuộc $(ABCD)$ nên $A'C$ cắt $(ABCD)$ tại $C$.")]),
 ], [
  S(r"Một cốc nước nóng được để nguội trong phòng. Nhiệt độ của nước sau $t$ phút là $T(t)=\dfrac{25t+360}{t+4}$ (°C). Khi $t\to+\infty$, nhiệt độ của nước dần đến bao nhiêu độ C?", 25, r"Chia tử và mẫu cho $t$: giới hạn bằng $25$.", "°C"),
  S(rf"Cho ${LN}\dfrac{{4n^2-n}}{{an^2+3}}=2$ với $a\in\mathbb R$. Tính $a^3+a$.", 10, r"Giới hạn bằng $\dfrac4a=2\Rightarrow a=2$; $a^3+a=10$."),
  S("Thời gian hoàn thành một bài tập của các học sinh lớp 11C:" + bang("Thời gian (phút)", "[10;15) [15;20) [20;25) [25;30) [30;35)", "Số học sinh", "6 14 20 7 3") + "Tìm tứ phân vị thứ ba $Q_3$ của mẫu số liệu (làm tròn đến hàng phần mười).", 24.4, r"$n=50$, $\dfrac{3n}4=37{,}5$; tần số tích lũy $6;20;40$ nên $Q_3$ thuộc $[20;25)$: $Q_3=20+\dfrac{37{,}5-20}{20}\cdot5=24{,}375\approx24{,}4$.", "phút"),
  S(r"Một xưởng sản xuất trong tháng đầu tiên làm được 1500 sản phẩm. Kể từ tháng thứ hai, số sản phẩm mỗi tháng tăng $4\%$ so với tháng liền trước. Tính tổng số sản phẩm trong 12 tháng đầu (nghìn sản phẩm, làm tròn đến hàng phần mười).", 22.5, r"Cấp số nhân $u_1=1{,}5$, $q=1{,}04$: $S_{12}=1{,}5\cdot\dfrac{1{,}04^{12}-1}{0{,}04}\approx22{,}54\approx22{,}5$.", "nghìn sản phẩm"),
 ], [
  dict(q=C1 + rf"Tính giới hạn $L={LX('1')}\dfrac{{3x^2-2x-1}}{{x-1}}$.", e=rf"$L={LX('1')}\dfrac{{(x-1)(3x+1)}}{{x-1}}={LX('1')}(3x+1)=4$."),
  dict(q=C2 + HBH + r" Gọi $M$, $N$ lần lượt là trung điểm của $SA$, $SB$.<br>a) Chứng minh $MN\parallel(SCD)$.<br>b) Chứng minh $(OMN)\parallel(SCD)$.", e=r"a) $MN$ là đường trung bình của tam giác $SAB$ nên $MN\parallel AB\parallel CD$. Mà $CD\subset(SCD)$, $MN\not\subset(SCD)$ nên $MN\parallel(SCD)$.<br>b) $O$, $M$ là trung điểm của $AC$, $SA$ nên $OM\parallel SC$, suy ra $OM\parallel(SCD)$. $OM$ và $MN$ cắt nhau tại $M$, cùng nằm trong $(OMN)$ và cùng song song với $(SCD)$ nên $(OMN)\parallel(SCD)$."),
 ]),
 de(8, "Vừa", [
  C(CSN, [r"$2;\,6;\,10;\,14;\ldots$", r"$5;\,15;\,45;\,135;\ldots$", r"$1;\,\dfrac12;\,\dfrac13;\,\dfrac14;\ldots$", r"$3;\,5;\,9;\,17;\ldots$"], "B", "Mỗi số hạng gấp 3 lần số hạng đứng trước: $q=3$."),
  C("Cho cấp số nhân $(u_n)$ có số hạng đầu $u_1=-2$, công bội $q=3$. Giá trị của $u_4$ bằng", ["$-54$", "$54$", "$-18$", "$-162$"], "A", r"$u_4=-2\cdot3^3=-54$."),
  C("Thời gian đọc sách mỗi tuần của một nhóm học sinh:" + bang("Thời gian (giờ)", "[0;2) [2;4) [4;6) [6;8) [8;10)", "Số học sinh", "6 15 21 12 6") + "Tần số của nhóm $[6;8)$ là", ["$21$", "$6$", "$15$", "$12$"], "D", "Đọc bảng: nhóm $[6;8)$ có 12 học sinh."),
  C("Khối lượng các quả xoài thu hoạch được ở một vườn:" + bang("Khối lượng (g)", "[250;300) [300;350) [350;400) [400;450)", "Số quả", "7 18 24 11") + "Có bao nhiêu quả xoài có khối lượng <b>dưới</b> 350 gam?", ["$18$", "$24$", "$25$", "$49$"], "C", "$7+18=25$ quả."),
  C("Một trại cá đo chiều dài của một số con cá:" + bang("Chiều dài (cm)", "[20;25) [25;30) [30;35) [35;40)", "Số con cá", "5 13 17 9") + "Độ dài của mỗi nhóm bằng", ["$5$", "$20$", "$4$", "$10$"], "A", "$25-20=5$."),
  C(SAI, [rf"${LN}\dfrac{{1}}{{n^4}}=0$", rf"${LN}(-0{{,}}5)^n=0$", rf"${LN}(1{{,}}2)^n=0$", rf"${LN}7=7$"], "C", r"$1{,}2\gt1$ nên giới hạn này bằng $+\infty$."),
  C(r"Tổng $S=6+2+\dfrac23+\ldots+\dfrac{6}{3^{n-1}}+\ldots$ bằng", ["$8$", "$12$", "$6$", "$9$"], "D", r"$u_1=6$, $q=\dfrac13$: $S=\dfrac{6}{1-\frac13}=9$."),
  C(rf"Cho ${LX('-1')}f(x)=4$. Giá trị của ${LX('-1')}\left[f(x)+3x^2-2\right]$ bằng", ["$9$", "$5$", "$-1$", "$1$"], "B", "$4+3-2=5$."),
  C(rf"Nếu ${LX('1')}\dfrac{{x^2+3}}{{x+1}}=a$ thì giá trị của $S=a^3-a$ bằng", ["$2$", "$8$", "$4$", "$6$"], "D", r"$a=\dfrac42=2$ nên $S=8-2=6$."),
  C(r"Hàm số nào sau đây liên tục trên khoảng $(0;+\infty)$?", [r"$y=\dfrac{1}{x-1}$", r"$y=\dfrac{2x+1}{x+3}$", r"$y=\tan x$", r"$y=\dfrac{1}{x^2-4}$"], "B", r"$\dfrac{2x+1}{x+3}$ chỉ không xác định tại $x=-3\notin(0;+\infty)$. Các hàm còn lại không xác định tại $x=1$; $x=\dfrac{\pi}2$; $x=2$."),
  C(DUNG, ["Nếu đường thẳng $a$ song song với mặt phẳng $(P)$ và mặt phẳng $(Q)$ chứa $a$ cắt $(P)$ theo giao tuyến $b$ thì $a$ cắt $b$.", "Nếu hai mặt phẳng $(P)$ và $(Q)$ song song thì mọi đường thẳng nằm trong $(P)$ đều cắt $(Q)$.", "Nếu hai mặt phẳng $(P)$ và $(Q)$ song song thì mọi đường thẳng nằm trong $(P)$ đều song song với $(Q)$.", MOT_DT], "C", r"Đường thẳng nằm trong $(P)$ không có điểm chung với $(Q)$. Ở ý đầu, phải là $a\parallel b$."),
  C(r"Cho hình chóp $S.ABC$. Gọi $M,N,P$ lần lượt là trung điểm của các cạnh $SA$, $SB$, $SC$. Mặt phẳng $(MNP)$ song song với mặt phẳng nào sau đây?", ["$(ABC)$", "$(SAB)$", "$(SBC)$", "$(MBC)$"], "A", r"$MN\parallel AB$, $NP\parallel BC$ (đường trung bình) nên $(MNP)\parallel(ABC)$."),
 ], [
  dict(q=ham("x^2-x-6", r"\sqrt{x+1}-2", 3, "m^2-2m+5", r"[-1;+\infty)"), s=[
   T("Giá trị của hàm số tại $x=3$ là $f(3)=m^2-2m+5$.", True, "Theo định nghĩa hàm số."),
   T(rf"${LX('3')}f(x)=20$.", True, r"Với $x\ne3$: $f(x)=(x+2)(\sqrt{x+1}+2)$ nên giới hạn bằng $5\cdot4=20$."),
   T("Khi $m=-3$ thì hàm số $f(x)$ liên tục tại $x=3$.", True, "$f(3)=9+6+5=20$, bằng giới hạn."),
   T("Có hai giá trị nguyên dương của $m$ để hàm số $f(x)$ liên tục tại $x=3$.", False, r"$m^2-2m-15=0\iff m=5$ hoặc $m=-3$; chỉ $m=5$ là số nguyên dương.")]),
  dict(q="Cho tứ diện $ABCD$. Gọi $M,N,P$ lần lượt là trung điểm của các cạnh $AB$, $AC$, $AD$." + H8, s=[
   T(r"$NP\parallel(BCD)$.", True, r"$NP\parallel CD\subset(BCD)$ và $NP\not\subset(BCD)$."),
   T(r"$MP\parallel(ABC)$.", False, "$M$ thuộc $(ABC)$, $P$ không thuộc $(ABC)$ nên $MP$ cắt $(ABC)$ tại $M$."),
   T(r"$(MNP)\parallel(BCD)$.", True, r"$MN\parallel BC$, $NP\parallel CD$; $MN$, $NP$ cắt nhau tại $N$."),
   T("Tứ diện $ABCD$ có 4 mặt và 4 cạnh.", False, "Tứ diện có 4 mặt, 6 cạnh và 4 đỉnh.")]),
 ], [
  S(r"Một bể chứa 200 lít nước tinh khiết. Người ta bơm vào bể nước muối nồng độ 32 gam/lít với tốc độ 16 lít/phút. Nồng độ muối trong bể sau $t$ phút là $C(t)=\dfrac{512t}{200+16t}$ (gam/lít). Khi $t\to+\infty$, nồng độ muối dần đến bao nhiêu gam/lít?", 32, r"Chia tử và mẫu cho $t$: giới hạn bằng $\dfrac{512}{16}=32$.", "gam/lít"),
  S(rf"Cho ${LN}\dfrac{{6n^2-1}}{{an^2+n}}=3$ với $a\in\mathbb R$. Tính $5a+a^2$.", 14, r"Giới hạn bằng $\dfrac6a=3\Rightarrow a=2$; $5a+a^2=14$."),
  S("Thời gian chờ khám bệnh của các bệnh nhân trong một buổi sáng:" + bang("Thời gian (phút)", "[0;10) [10;20) [20;30) [30;40) [40;50)", "Số bệnh nhân", "5 12 20 9 4") + "Tìm mốt $M_0$ của mẫu số liệu (làm tròn đến hàng phần mười).", 24.2, r"Nhóm chứa mốt là $[20;30)$: $M_0=20+\dfrac{20-12}{(20-12)+(20-9)}\cdot10=20+\dfrac{80}{19}\approx24{,}21\approx24{,}2$.", "phút"),
  S(r"Bạn Bình tập chạy bộ: ngày đầu tiên chạy được 2 km, kể từ ngày thứ hai, quãng đường chạy mỗi ngày dài hơn ngày liền trước $5\%$. Tính tổng quãng đường Bình chạy được trong 10 ngày đầu (km, làm tròn đến hàng phần mười).", 25.2, r"Cấp số nhân $u_1=2$, $q=1{,}05$: $S_{10}=2\cdot\dfrac{1{,}05^{10}-1}{0{,}05}\approx25{,}16\approx25{,}2$.", "km"),
 ], [
  dict(q=C1 + rf"Tính giới hạn $L={LX('3')}\dfrac{{2x^2-7x+3}}{{x-3}}$.", e=rf"$L={LX('3')}\dfrac{{(x-3)(2x-1)}}{{x-3}}={LX('3')}(2x-1)=5$."),
  dict(q=C2 + HBH + r" Gọi $M$, $N$ lần lượt là trung điểm của $SB$, $SC$.<br>a) Chứng minh $MN\parallel(SAD)$.<br>b) Chứng minh $(OMN)\parallel(SAD)$.", e=r"a) $MN$ là đường trung bình của tam giác $SBC$ nên $MN\parallel BC\parallel AD$. Mà $AD\subset(SAD)$, $MN\not\subset(SAD)$ nên $MN\parallel(SAD)$.<br>b) $O$, $N$ là trung điểm của $AC$, $SC$ nên $ON\parallel SA$, suy ra $ON\parallel(SAD)$. $ON$ và $MN$ cắt nhau tại $N$, cùng nằm trong $(OMN)$ và cùng song song với $(SAD)$ nên $(OMN)\parallel(SAD)$."),
 ]),
 de(9, "Nâng cao", [
  C(CSN, [r"$1;\,-2;\,3;\,-4;\ldots$", r"$2;\,4;\,8;\,12;\ldots$", r"$1;\,\dfrac12;\,\dfrac13;\,\dfrac14;\ldots$", r"$4;\,-2;\,1;\,-\dfrac12;\ldots$"], "D", r"Mỗi số hạng bằng số hạng đứng trước nhân với $-\dfrac12$."),
  C("Cho cấp số nhân $(u_n)$ có $u_2=6$ và $u_5=162$. Số hạng đầu $u_1$ bằng", ["$3$", "$2$", "$18$", "$54$"], "B", r"$q^3=\dfrac{u_5}{u_2}=27\Rightarrow q=3$; $u_1=\dfrac{6}{3}=2$."),
  C("Thời gian tập thể dục mỗi ngày của một nhóm người:" + bang("Thời gian (phút)", "[0;20) [20;40) [40;60) [60;80) [80;100)", "Số người", "5 9 12 10 4") + "Nhóm chứa trung vị của mẫu số liệu là", ["$[40;60)$", "$[20;40)$", "$[60;80)$", "$[80;100)$"], "A", r"$n=40$, $\dfrac n2=20$; tần số tích lũy $5;14;26$ nên nhóm chứa trung vị là $[40;60)$."),
  C("Điểm thi đánh giá năng lực (thang điểm 100) của một nhóm học sinh:" + bang("Điểm", "[40;50) [50;60) [60;70) [70;80) [80;90)", "Số học sinh", "6 10 18 11 5") + "Tỉ lệ phần trăm số học sinh đạt <b>từ</b> 70 điểm trở lên là", [r"$16\%$", r"$50\%$", r"$32\%$", r"$68\%$"], "C", r"$\dfrac{11+5}{50}=32\%$."),
  C("Trong một mẫu số liệu ghép nhóm có các nhóm cùng độ dài bằng $6$, nhóm $[a;a+6)$ có giá trị đại diện là $15$. Giá trị của $a$ bằng", ["$15$", "$12$", "$9$", "$18$"], "B", r"$\dfrac{a+(a+6)}{2}=a+3=15\Rightarrow a=12$."),
  C(SAI, [rf"${LN}q^n=0$ với $|q|\gt1$", rf"${LN}\dfrac{{1}}{{n^k}}=0$ ($k$ nguyên dương)", rf"${LN}c=c$ ($c$ là hằng số)", rf"${LN}q^n=0$ với $|q|\lt1$"], "A", r"$\lim q^n=0$ chỉ đúng khi $|q|\lt1$."),
  C(r"Tổng $S=2-1+\dfrac12-\dfrac14+\ldots+(-1)^{n-1}\cdot\dfrac{2}{2^{n-1}}+\ldots$ bằng", ["$2$", "$4$", r"$\dfrac43$", r"$\dfrac23$"], "C", r"$u_1=2$, $q=-\dfrac12$: $S=\dfrac{2}{1+\frac12}=\dfrac43$."),
  C(rf"Cho ${LX('2')}f(x)=3$. Giá trị của ${LX('2')}\dfrac{{2f(x)+x}}{{x^2-1}}$ bằng", [r"$\dfrac53$", "$2$", r"$\dfrac43$", r"$\dfrac83$"], "D", r"$\dfrac{2\cdot3+2}{4-1}=\dfrac83$."),
  C(rf"Nếu ${LX('2')}\dfrac{{x^2-3x+2}}{{x^2-4}}=a$ thì giá trị của $S=8a+1$ bằng", ["$3$", "$2$", "$5$", "$1$"], "A", rf"$a={LX('2')}\dfrac{{(x-1)(x-2)}}{{(x-2)(x+2)}}=\dfrac14$ nên $S=3$."),
  C("Hình nào dưới đây là đồ thị của hàm số liên tục tại $x=2$?" + G9, HINH4, "C", "Ở Hình C, đồ thị là đường liền nét tại $x=2$. Hình A bị nhảy bậc, Hình B có điểm rời, Hình D có tiệm cận đứng $x=2$."),
  C(DUNG, [MOT_DT, r"Nếu mặt phẳng $(P)$ chứa hai đường thẳng cắt nhau và hai đường thẳng đó cùng song song với mặt phẳng $(Q)$ thì $(P)\parallel(Q)$.", "Nếu hai mặt phẳng song song thì mọi đường thẳng nằm trong mặt phẳng này song song với mọi đường thẳng nằm trong mặt phẳng kia.", "Qua một điểm nằm ngoài mặt phẳng $(P)$ có vô số mặt phẳng song song với $(P)$."], "B", "Đây là điều kiện để hai mặt phẳng song song."),
  C("Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $M,N,P$ lần lượt là trung điểm của các cạnh $SA$, $SD$, $AB$. Mặt phẳng $(MNP)$ song song với mặt phẳng nào sau đây?", ["$(SAB)$", "$(SCD)$", "$(ABCD)$", "$(SBC)$"], "D", r"$MN\parallel AD\parallel BC$ và $MP\parallel SB$ nên $(MNP)\parallel(SBC)$."),
 ], [
  dict(q=ham("x^3-1", r"\sqrt{x+3}-2", 1, "m^2+3", r"[-3;+\infty)"), s=[
   T(rf"${LX('1')}f(x)=12$.", True, r"Với $x\ne1$: $f(x)=(x^2+x+1)(\sqrt{x+3}+2)$ nên giới hạn bằng $3\cdot4=12$."),
   T("Hàm số $f(x)$ liên tục tại $x=1$ khi $m=3$.", True, "$f(1)=9+3=12$, bằng giới hạn."),
   T("Có đúng một giá trị của $m$ để hàm số $f(x)$ liên tục tại $x=1$.", False, r"$m^2+3=12\iff m=\pm3$: có hai giá trị."),
   T(r"Khi $m=-3$, hàm số $f(x)$ liên tục trên $[-3;+\infty)$.", True, r"Với $x\ne1$, mẫu $\sqrt{x+3}-2\ne0$ nên $f$ liên tục; khi $m=-3$ thì $f$ liên tục cả tại $x=1$.")]),
  dict(q="Cho hình lăng trụ tam giác $ABC.A'B'C'$. Gọi $M,N$ lần lượt là trung điểm của các cạnh $AB$, $AC$ và $G,K$ lần lượt là trọng tâm của các tam giác $ABC$, $A'B'C'$." + H9, s=[
   T("Hình lăng trụ $ABC.A'B'C'$ có 5 mặt và 6 cạnh.", False, "Lăng trụ tam giác có 5 mặt, 9 cạnh và 6 đỉnh."),
   T(r"$MN\parallel(A'B'C')$.", True, r"$MN\parallel BC\parallel B'C'\subset(A'B'C')$ và $MN\not\subset(A'B'C')$."),
   T(r"$(MNC')\parallel(A'B'C')$.", False, "Hai mặt phẳng có điểm chung $C'$."),
   T(r"$GK\parallel(ABB'A')$.", True, r"Gọi $I$, $I'$ là trung điểm của $BC$, $B'C'$. Tứ giác $AII'A'$ là hình bình hành, $AG=\dfrac23AI$, $A'K=\dfrac23A'I'$ nên $AGKA'$ là hình bình hành, suy ra $GK\parallel AA'\subset(ABB'A')$.")]),
 ], [
  S(r"Một quả bóng được thả rơi từ độ cao 12 m xuống mặt sân. Mỗi lần chạm đất, quả bóng nảy lên một độ cao bằng $\dfrac34$ độ cao của lần rơi ngay trước đó. Giả sử bóng cứ nảy lên và rơi xuống như vậy mãi mãi. Tính tổng quãng đường bóng đã di chuyển (mét).", 84, r"Các độ cao nảy lên $9;\,\dfrac{27}4;\ldots$ có tổng $\dfrac{9}{1-\frac34}=36$. Mỗi lần nảy, bóng đi lên rồi rơi xuống nên tổng quãng đường là $12+2\cdot36=84$.", "m"),
  S(rf"Cho ${LN}\left(\sqrt{{n^2+an+5}}-n\right)=3$ với $a\in\mathbb R$. Tính $a^2-a$.", 30, r"$\sqrt{n^2+an+5}-n=\dfrac{an+5}{\sqrt{n^2+an+5}+n}\to\dfrac a2=3\Rightarrow a=6$; $a^2-a=30$."),
  S("Thời gian chờ thanh toán của các khách hàng tại một siêu thị:" + bang("Thời gian (phút)", "[0;5) [5;10) [10;15) [15;20) [20;25)", "Số khách hàng", "6 14 18 8 4") + "Tính khoảng tứ phân vị $Q_3-Q_1$ của mẫu số liệu (làm tròn đến hàng phần mười).", 7.5, r"$n=50$; tần số tích lũy $6;20;38;46;50$. $Q_1=5+\dfrac{12{,}5-6}{14}\cdot5\approx7{,}32$; $Q_3=10+\dfrac{37{,}5-20}{18}\cdot5\approx14{,}86$. Hiệu $\approx7{,}54\approx7{,}5$.", "phút"),
  S(r"Đầu mỗi tháng, chị Lan gửi vào ngân hàng 2 triệu đồng theo hình thức lãi kép với lãi suất $0{,}5\%$/tháng. Hỏi ngay sau khi kết thúc tháng thứ 24, tổng số tiền chị Lan có trong ngân hàng là bao nhiêu triệu đồng (làm tròn đến hàng phần mười)?", 51.1, r"Các khoản gửi sau 24 tháng lập thành cấp số nhân $u_1=2\cdot1{,}005$, $q=1{,}005$, có 24 số hạng: $S=2\cdot1{,}005\cdot\dfrac{1{,}005^{24}-1}{0{,}005}\approx51{,}12\approx51{,}1$.", "triệu đồng"),
 ], [
  dict(q=C1 + rf"Tính giới hạn $L={LX('2')}\dfrac{{\sqrt{{x+7}}-3}}{{x^2-4}}$.", e=rf"$L={LX('2')}\dfrac{{x-2}}{{(x-2)(x+2)(\sqrt{{x+7}}+3)}}={LX('2')}\dfrac{{1}}{{(x+2)(\sqrt{{x+7}}+3)}}=\dfrac{{1}}{{4\cdot6}}=\dfrac{{1}}{{24}}$."),
  dict(q=C2 + HBH + r" Gọi $M$, $P$ lần lượt là trung điểm của $SA$, $AB$.<br>a) Chứng minh $OM\parallel(SCD)$.<br>b) Chứng minh $(MOP)\parallel(SBC)$.", e=r"a) $OM$ là đường trung bình của tam giác $SAC$ nên $OM\parallel SC$. Mà $SC\subset(SCD)$, $OM\not\subset(SCD)$ nên $OM\parallel(SCD)$.<br>b) $MP$ là đường trung bình của tam giác $SAB$ nên $MP\parallel SB$. $OP$ là đường trung bình của tam giác $ABC$ nên $OP\parallel BC$. $MP$, $OP$ cắt nhau tại $P$ và cùng nằm trong $(MOP)$; $SB$, $BC$ nằm trong $(SBC)$. Vậy $(MOP)\parallel(SBC)$."),
 ]),
 de(10, "Nâng cao", [
  C(CSN, [r"$3;\,6;\,9;\,12;\ldots$", r"$9;\,-3;\,1;\,-\dfrac13;\ldots$", r"$1;\,2;\,4;\,7;\ldots$", r"$1;\,-1;\,1;\,-2;\ldots$"], "B", r"Mỗi số hạng bằng số hạng đứng trước nhân với $-\dfrac13$."),
  C("Cho cấp số nhân $(u_n)$ có $u_3=12$ và $u_6=-96$. Số hạng đầu $u_1$ bằng", ["$-3$", "$6$", "$12$", "$3$"], "D", r"$q^3=\dfrac{-96}{12}=-8\Rightarrow q=-2$; $u_1=\dfrac{12}{4}=3$."),
  C("Chiều cao của một số cây giống trong vườn ươm:" + bang("Chiều cao (cm)", "[10;20) [20;30) [30;40) [40;50) [50;60)", "Số cây", "4 11 15 8 2") + "Nhóm chứa tứ phân vị thứ nhất của mẫu số liệu là", ["$[10;20)$", "$[30;40)$", "$[20;30)$", "$[40;50)$"], "C", r"$n=40$, $\dfrac n4=10$; tần số tích lũy $4;15$ nên $Q_1$ thuộc $[20;30)$."),
  C("Thời gian di chuyển từ nhà đến nơi làm việc của một nhóm người:" + bang("Thời gian (phút)", "[0;15) [15;30) [30;45) [45;60) [60;75)", "Số người", "9 21 12 6 2") + "Tỉ lệ phần trăm số người có thời gian di chuyển <b>dưới</b> 30 phút là", [r"$60\%$", r"$42\%$", r"$30\%$", r"$18\%$"], "A", r"$\dfrac{9+21}{50}=60\%$."),
  C("Trong một mẫu số liệu ghép nhóm có các nhóm cùng độ dài bằng $5$, nhóm $[a;b)$ có giá trị đại diện là $22{,}5$. Giá trị của $b$ bằng", ["$20$", "$22{,}5$", "$27{,}5$", "$25$"], "D", "$b=22{,}5+2{,}5=25$."),
  C(SAI, [rf"${LN}\dfrac{{1}}{{n^k}}=0$ ($k$ nguyên dương)", rf"${LN}q^n=+\infty$ với $|q|\lt1$", rf"${LN}n^k=+\infty$ ($k$ nguyên dương)", rf"${LN}c=c$ ($c$ là hằng số)"], "B", r"Khi $|q|\lt1$ thì $\lim q^n=0$."),
  C(r"Tổng $S=3-1+\dfrac13-\dfrac19+\ldots+(-1)^{n-1}\cdot\dfrac{3}{3^{n-1}}+\ldots$ bằng", [r"$\dfrac94$", r"$\dfrac92$", r"$\dfrac32$", "$2$"], "A", r"$u_1=3$, $q=-\dfrac13$: $S=\dfrac{3}{1+\frac13}=\dfrac94$."),
  C(rf"Cho ${LX('1')}f(x)=-2$. Giá trị của ${LX('1')}\dfrac{{3f(x)-x}}{{x^2+1}}$ bằng", [r"$-\dfrac52$", r"$\dfrac72$", r"$-\dfrac72$", "$-3$"], "C", r"$\dfrac{3\cdot(-2)-1}{1+1}=-\dfrac72$."),
  C(rf"Nếu ${LX('3')}\dfrac{{x^2-2x-3}}{{x^2-9}}=a$ thì giá trị của $S=3a+2$ bằng", ["$3$", "$4$", "$5$", "$2$"], "B", rf"$a={LX('3')}\dfrac{{(x-3)(x+1)}}{{(x-3)(x+3)}}=\dfrac46=\dfrac23$ nên $S=4$."),
  C("Hình nào dưới đây là đồ thị của hàm số liên tục tại $x=1$?" + G10, HINH4, "D", "Ở Hình D, đồ thị bị gãy tại $x=1$ nhưng vẫn là đường liền nét. Hình A có điểm rời, Hình B có tiệm cận đứng $x=1$, Hình C bị nhảy bậc."),
  C(DUNG, ["Nếu hai mặt phẳng $(P)$ và $(Q)$ song song thì mọi mặt phẳng $(R)$ đã cắt $(P)$ đều phải cắt $(Q)$ và hai giao tuyến của chúng song song.", MOT_DT, r"Nếu mặt phẳng $(P)$ chứa hai đường thẳng song song và hai đường thẳng đó cùng song song với mặt phẳng $(Q)$ thì $(P)\parallel(Q)$.", "Nếu hai mặt phẳng song song thì mọi đường thẳng nằm trong mặt phẳng này song song với mọi đường thẳng nằm trong mặt phẳng kia."], "A", "Đây là tính chất của hai mặt phẳng song song. Ở ý thứ ba, hai đường thẳng phải cắt nhau mới kết luận được."),
  C("Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $M,N,P$ lần lượt là trung điểm của các cạnh $SB$, $SC$, $CD$. Mặt phẳng $(MNP)$ song song với mặt phẳng nào sau đây?", ["$(SAB)$", "$(SBC)$", "$(SAD)$", "$(ABCD)$"], "C", r"$MN\parallel BC\parallel AD$ và $NP\parallel SD$ nên $(MNP)\parallel(SAD)$."),
 ], [
  dict(q=ham("x^3-8", r"\sqrt{x+2}-2", 2, "m^2+12", r"[-2;+\infty)"), s=[
   T(rf"${LX('2')}f(x)=48$.", True, r"Với $x\ne2$: $f(x)=(x^2+2x+4)(\sqrt{x+2}+2)$ nên giới hạn bằng $12\cdot4=48$."),
   T("Hàm số $f(x)$ liên tục tại $x=2$ khi $m=4$.", False, r"$f(2)=16+12=28\ne48$."),
   T("Có đúng một giá trị của $m$ để hàm số $f(x)$ liên tục tại $x=2$.", False, r"$m^2+12=48\iff m=\pm6$: có hai giá trị."),
   T(r"Khi $m=6$, hàm số $f(x)$ liên tục trên $[-2;+\infty)$.", True, r"Với $x\ne2$, mẫu $\sqrt{x+2}-2\ne0$ nên $f$ liên tục; khi $m=6$ thì $f(2)=48$ nên $f$ liên tục cả tại $x=2$.")]),
  dict(q="Cho hình hộp $ABCD.A'B'C'D'$. Gọi $M,N$ lần lượt là trung điểm của các cạnh $AB$, $AD$." + H7, s=[
   T("Hình hộp $ABCD.A'B'C'D'$ có 6 mặt và 8 cạnh.", False, "Hình hộp có 6 mặt, 12 cạnh và 8 đỉnh."),
   T(r"$MN\parallel(CB'D')$.", True, r"$MN\parallel BD\parallel B'D'\subset(CB'D')$ và $MN\not\subset(CB'D')$."),
   T(r"$(A'BD)\parallel(CB'D')$.", True, r"$BD\parallel B'D'$, $A'B\parallel D'C$ và $BD$, $A'B$ cắt nhau tại $B$."),
   T(r"$(A'MN)\parallel(CB'D')$.", False, r"Qua $A'$ chỉ có một mặt phẳng song song với $(CB'D')$, đó là $(A'BD)$, khác $(A'MN)$.")]),
 ], [
  S(r"Một quả bóng được thả rơi từ độ cao 15 m xuống mặt sân. Mỗi lần chạm đất, quả bóng nảy lên một độ cao bằng $\dfrac23$ độ cao của lần rơi ngay trước đó. Giả sử bóng cứ nảy lên và rơi xuống như vậy mãi mãi. Tính tổng quãng đường bóng đã di chuyển (mét).", 75, r"Các độ cao nảy lên $10;\,\dfrac{20}3;\ldots$ có tổng $\dfrac{10}{1-\frac23}=30$. Tổng quãng đường là $15+2\cdot30=75$.", "m"),
  S(rf"Cho ${LN}\dfrac{{6n^2-3n+1}}{{an^2+5}}=-2$ với $a\in\mathbb R$. Tính $a^2+2a$.", 3, r"Giới hạn bằng $\dfrac6a=-2\Rightarrow a=-3$; $a^2+2a=9-6=3$."),
  S("Cân nặng của các học sinh lớp 11D:" + bang("Cân nặng (kg)", "[40;45) [45;50) [50;55) [55;60) [60;65)", "Số học sinh", "5 12 16 10 7") + "Tính khoảng tứ phân vị $Q_3-Q_1$ của mẫu số liệu (làm tròn đến hàng phần mười).", 9.1, r"$n=50$; tần số tích lũy $5;17;33;43;50$. $Q_1=45+\dfrac{12{,}5-5}{12}\cdot5=48{,}125$; $Q_3=55+\dfrac{37{,}5-33}{10}\cdot5=57{,}25$. Hiệu $=9{,}125\approx9{,}1$.", "kg"),
  S(r"Một công ty nhận thi công một tòa tháp 20 tầng: chi phí xây tầng thứ nhất là 400 triệu đồng, kể từ tầng thứ hai, chi phí mỗi tầng tăng thêm $5\%$ so với tầng ngay trước đó. Tổng số tiền để xây xong 20 tầng là bao nhiêu tỉ đồng (làm tròn đến hàng phần mười)?", 13.2, r"Cấp số nhân $u_1=400$, $q=1{,}05$: $S_{20}=400\cdot\dfrac{1{,}05^{20}-1}{0{,}05}\approx13\,226{,}4$ (triệu đồng) $\approx13{,}2$ (tỉ đồng).", "tỉ đồng"),
 ], [
  dict(q=C1 + rf"Tính các giới hạn sau:<br>a) $L_1={LX('4')}\dfrac{{-2x^2+9x-4}}{{x-4}}$;<br>b) $L_2={LX('2')}\dfrac{{3x^2-7x+2}}{{x-2}}$.", e=rf"a) $L_1={LX('4')}\dfrac{{-(x-4)(2x-1)}}{{x-4}}={LX('4')}(-2x+1)=-7$.<br>b) $L_2={LX('2')}\dfrac{{(x-2)(3x-1)}}{{x-2}}={LX('2')}(3x-1)=5$."),
  dict(q=C2 + HBH + r" Gọi $N$, $Q$ lần lượt là trung điểm của $SC$, $CD$.<br>a) Chứng minh $ON\parallel(SAB)$.<br>b) Chứng minh $(ONQ)\parallel(SAD)$.", e=r"a) $ON$ là đường trung bình của tam giác $SAC$ nên $ON\parallel SA$. Mà $SA\subset(SAB)$, $ON\not\subset(SAB)$ nên $ON\parallel(SAB)$.<br>b) $ON\parallel SA$, $NQ\parallel SD$ (đường trung bình của tam giác $SCD$). $ON$, $NQ$ cắt nhau tại $N$ và cùng nằm trong $(ONQ)$; $SA$, $SD$ nằm trong $(SAD)$. Vậy $(ONQ)\parallel(SAD)$."),
 ]),
 dict(de(11, "Vừa", [
  C("Trong các dãy số sau, dãy số nào là một cấp số nhân?", [r"$1;\,2;\,4;\,7;\,11$", r"$3;\,-6;\,12;\,-24;\,48$", r"$5;\,10;\,15;\,20;\,25$", r"$1;\,\dfrac12;\,\dfrac14;\,\dfrac16;\,\dfrac18$"], "B", "Mỗi số hạng bằng số hạng đứng trước nhân với $-2$."),
  C(r"Cho cấp số nhân $(u_n)$ có $u_1=2$, $q=-\dfrac32$. Tính $u_4$.", [r"$u_4=-\dfrac{27}4$", r"$u_4=\dfrac{27}4$", r"$u_4=-\dfrac{81}8$", r"$u_4=\dfrac{81}8$"], "A", r"$u_4=u_1q^3=2\cdot\left(-\dfrac{27}8\right)=-\dfrac{27}4$."),
  C("Thời gian (phút) mà 30 học sinh dùng để hoàn thành một bài kiểm tra trực tuyến:" + bang("Nhóm", "[40;50) [50;60) [60;70) [70;80) [80;90) [90;100)", "Tần số", "4 7 10 6 2 1") + "Khoảng biến thiên của mẫu số liệu ghép nhóm đó là", ["$60$", "$50$", "$10$", "$100$"], "A", "$R=100-40=60$."),
  C("Số giờ tự học trong một tuần của 40 học sinh lớp 11B:" + bang("Số giờ", "[5;10) [10;15) [15;20) [20;25) [25;30)", "Số học sinh", "4 9 15 8 4") + "Nhóm chứa tứ phân vị thứ ba của mẫu số liệu là", ["$[10;15)$", "$[15;20)$", "$[20;25)$", "$[25;30)$"], "C", r"$\dfrac{3n}4=30$; tần số tích lũy $4;13;28;36;40$ nên $Q_3$ thuộc nhóm $[20;25)$."),
  C("Chiều cao tăng thêm (mm) trong một năm của 40 cây giống:" + bang("Nhóm", "[40;50) [50;60) [60;70) [70;80) [80;90)", "Tần số", "3 9 15 10 3") + "Giá trị đại diện của nhóm $[60;70)$ là", ["$60$", "$65$", "$70$", "$15$"], "B", r"$\dfrac{60+70}2=65$."),
  C(rf"Trong các khẳng định dưới đây có bao nhiêu khẳng định đúng?<br>(I) ${LN}\dfrac{{1}}{{n^k}}=0$ với $k$ nguyên dương.<br>(II) ${LN}q^n=0$ nếu $|q|\lt1$.<br>(III) Nếu ${LN}u_n=+\infty$ và ${LN}v_n=-\infty$ thì ${LN}(u_n+v_n)=0$.", ["$0$", "$1$", "$2$", "$3$"], "C", r"(I), (II) đúng. (III) sai, ví dụ $u_n=2n$, $v_n=-n$ thì $u_n+v_n=n\to+\infty$."),
  C(r"Tổng $S=3+1+\dfrac13+\dfrac19+\ldots$ bằng", [r"$\dfrac92$", "$4$", "$6$", r"$\dfrac32$"], "A", r"Cấp số nhân lùi vô hạn $u_1=3$, $q=\dfrac13$: $S=\dfrac{3}{1-\frac13}=\dfrac92$."),
  C(rf"Cho ${LX('1')}g(x)=3$. Giá trị của ${LX('1')}\left[3g(x)-2x^2+1\right]$ bằng", ["$8$", "$6$", "$10$", "$7$"], "A", r"$3\cdot3-2+1=8$."),
  C(rf"Nếu ${LX('1')}\dfrac{{x^3-4x+5}}{{x+2}}=a$ thì giá trị của $S=3a-1$ bằng", ["$1$", "$-1$", "$2$", "$3$"], "A", r"$a=\dfrac{1-4+5}3=\dfrac23$ nên $S=3\cdot\dfrac23-1=1$."),
  C("Hình nào dưới đây là đồ thị của hàm số <b>không liên tục</b> tại $x=1$?" + G11, HINH4, "C", "Ở Hình C, đồ thị bị đứt tại $x=1$: giới hạn trái khác giới hạn phải. Ba đồ thị còn lại là đường liền nét."),
  C("Trong không gian, khẳng định nào sau đây đúng?", ["Nếu đường thẳng $a$ song song với mặt phẳng $(P)$ thì $a$ song song với mọi đường thẳng nằm trong $(P)$.", "Nếu đường thẳng $a$ song song với mặt phẳng $(P)$ thì trong $(P)$ có một đường thẳng song song với $a$.", "Hai đường thẳng phân biệt cùng song song với một mặt phẳng thì song song với nhau.", MOT_DT], "B", "Mặt phẳng chứa $a$ và cắt $(P)$ sẽ cắt theo một giao tuyến song song với $a$."),
  C("Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $M,N,P,Q$ lần lượt là trung điểm của $SA$, $SB$, $SC$, $SD$. Đường thẳng nào sau đây <b>không</b> song song với $MN$?", ["$PQ$", "$CD$", "$BC$", "$AB$"], "C", r"$MN\parallel AB\parallel CD\parallel PQ$, còn $BC$ cắt $AB$ nên không song song với $MN$."),
 ], [
  dict(q=ham("x-2", r"\sqrt{x+2}-2", 2, "2m+1", r"[-2;+\infty)"), s=[
   T("Giá trị của hàm số tại $x=2$ là $f(2)=2m+1$.", True, "Theo định nghĩa hàm số."),
   T(rf"${LX('2')}f(x)=2$.", False, r"Với $x\ne2$: $f(x)=\sqrt{x+2}+2$ nên giới hạn bằng $4$."),
   T(rf"Hàm số $f(x)$ liên tục tại $x=2$ khi và chỉ khi ${LX('2')}f(x)=f(2)$.", True, "Định nghĩa hàm số liên tục tại một điểm."),
   T(r"Hàm số $f(x)$ liên tục tại $x=2$ khi $m=\dfrac32$.", True, r"$2m+1=4\iff m=\dfrac32$.")]),
  dict(q=HBH + " Gọi $M$, $N$ lần lượt là trung điểm của $SA$ và $SD$." + H11, s=[
   T(r"$MN\parallel(ABCD)$.", True, r"$MN\parallel AD\subset(ABCD)$ và $MN\not\subset(ABCD)$."),
   T("Đường thẳng $MN$ cắt đường thẳng $BC$.", False, r"$MN\parallel AD\parallel BC$."),
   T(r"$(OMN)\parallel(SBC)$.", True, r"$OM\parallel SC$, $ON\parallel SB$ (đường trung bình); $OM$, $ON$ cắt nhau tại $O$."),
   T("Giao tuyến của hai mặt phẳng $(SAB)$ và $(SCD)$ là đường thẳng đi qua $S$ và song song với $AD$.", False, r"$AB\parallel CD$ nên giao tuyến đi qua $S$ và song song với $AB$.")]),
 ], [
  S(r"Một bệnh nhân uống liều 200 mg thuốc mỗi ngày vào cùng một giờ. Trước lần uống tiếp theo, cơ thể đào thải $80\%$ lượng thuốc, tức chỉ còn lại $20\%$. Tính lượng thuốc (mg) trong cơ thể bệnh nhân ngay sau khi uống liều của ngày thứ 4 (làm tròn đến hàng đơn vị).", 250, r"$S_4=200\left(1+0{,}2+0{,}2^2+0{,}2^3\right)=249{,}6\approx250$.", "mg"),
  S(rf"Cho ${LN}\dfrac{{6n^3-n}}{{an^3+2n^2}}=2$ với $a$ là số thực khác 0. Tính $T=a^2+2a$.", 15, r"Giới hạn bằng $\dfrac6a=2\Rightarrow a=3$; $T=9+6=15$."),
  S("Một cửa hàng khảo sát số tiền mỗi khách hàng chi tiêu trong một lần mua sắm:" + bang("Số tiền (nghìn đồng)", "[10;20) [20;30) [30;40) [40;50) [50;60)", "Số khách hàng", "8 20 35 25 12") + "Tìm tứ phân vị thứ nhất của mẫu số liệu (làm tròn đến hàng phần mười).", 28.5, r"$n=100$, $\dfrac n4=25$ nên $Q_1$ thuộc $[20;30)$: $Q_1=20+\dfrac{25-8}{20}\cdot10=28{,}5$.", "nghìn đồng"),
  S(r"Giả sử một thành phố có dân số năm 2023 khoảng 1,5 triệu người và tốc độ gia tăng dân số trung bình mỗi năm là $1{,}2\%$. Dự đoán dân số (triệu người) của thành phố năm 2027 (làm tròn đến hàng phần trăm).", 1.57, r"$1{,}5\cdot1{,}012^4\approx1{,}5733\approx1{,}57$.", "triệu người"),
 ], [
  dict(q=C1 + rf"Tính giới hạn ${LX('0')}\dfrac{{(x+3)^2-9}}{{x}}$.", e=rf"${LX('0')}\dfrac{{x^2+6x}}{{x}}={LX('0')}(x+6)=6$."),
  dict(q=C2 + r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $M,N,P,K$ lần lượt là trung điểm của các cạnh $CD$, $AD$, $SD$, $SC$.<br>a) Chứng minh $PK\parallel(SAB)$.<br>b) Chứng minh $(MNP)\parallel(SAC)$.", e=r"a) $PK$ là đường trung bình của tam giác $SCD$ nên $PK\parallel CD\parallel AB$. Mà $AB\subset(SAB)$, $PK\not\subset(SAB)$ nên $PK\parallel(SAB)$.<br>b) $PN\parallel SA$ (đường trung bình của tam giác $SAD$), $MN\parallel AC$ (đường trung bình của tam giác $ACD$). $PN$, $MN$ cắt nhau tại $N$ và cùng nằm trong $(MNP)$; $SA$, $AC$ nằm trong $(SAC)$. Vậy $(MNP)\parallel(SAC)$."),
 ]), time=90),
 dict(id="toan11-cb-ck1", subj="toan", title="Đề cơ bản", level="Cơ bản", time=45, note="6 trắc nghiệm · 1 Đúng/Sai · 2 trả lời ngắn · 2 câu tự luận — các dạng cơ bản, có lời giải từng câu", mc=[
  C(CSN, [r"$2;\,5;\,8;\,11;\,14$", r"$1;\,3;\,6;\,10;\,15$", r"$3;\,6;\,12;\,24;\,48$", r"$1;\,8;\,27;\,64;\,125$"], "C", "Mỗi số hạng gấp 2 lần số hạng đứng trước ($q=2$)."),
  C("Cho cấp số nhân $(u_n)$ với $u_1=4$ và công bội $q=3$. Tính $u_2$.", ["$u_2=7$", "$u_2=12$", "$u_2=1$", "$u_2=64$"], "B", r"$u_2=u_1\cdot q=4\cdot3=12$."),
  C("Cho cấp số nhân $(u_n)$ có $u_1=3$ và $u_2=-12$. Công bội $q$ bằng", ["$q=4$", "$q=-4$", "$q=-9$", "$q=-15$"], "B", r"$q=\dfrac{u_2}{u_1}=\dfrac{-12}{3}=-4$."),
  C("Thời gian sử dụng điện thoại để học tập trong một tuần của 40 học sinh lớp 11B:" + bang("Thời gian (giờ)", "[0;2) [2;4) [4;6) [6;8) [8;10)", "Số học sinh", "6 10 12 8 4") + "Thời gian trung bình của các học sinh là", ["4,7 giờ", "5,0 giờ", "4,5 giờ", "4,9 giờ"], "A", r"Giá trị đại diện: $1;3;5;7;9$. $\bar x=\dfrac{1\cdot6+3\cdot10+5\cdot12+7\cdot8+9\cdot4}{40}=\dfrac{188}{40}=4{,}7$ (giờ)."),
  C("Cân nặng của 50 học sinh khối 11:" + bang("Cân nặng (kg)", "[40;45) [45;50) [50;55) [55;60)", "Số học sinh", "10 18 14 8") + "Nhóm chứa mốt của mẫu số liệu là", ["$[40;45)$", "$[45;50)$", "$[50;55)$", "$[55;60)$"], "B", "Nhóm $[45;50)$ có tần số lớn nhất (18)."),
  C(rf"Giá trị của ${LX('3')}(2x+1)$ bằng", ["$6$", "$7$", "$5$", "$3$"], "B", r"$2\cdot3+1=7$."),
 ], tf=[dict(q=r"Cho hàm số $f(x)=\begin{cases}x+3 & \text{khi } x\ne2\\ m & \text{khi } x=2\end{cases}$ ($m$ là tham số).", s=[
   T("Giá trị của hàm số tại $x=0$ là $f(0)=3$.", True, r"Vì $0\ne2$ nên $f(0)=0+3=3$."),
   T(rf"${LX('2')}f(x)=5$.", True, rf"${LX('2')}(x+3)=5$."),
   T("Hàm số $f(x)$ liên tục tại $x=2$ khi và chỉ khi $m=4$.", False, rf"Hàm số liên tục khi ${LX('2')}f(x)=f(2)$, tức là $m=5$."),
   T("Có đúng 1 giá trị của $m$ để hàm số $f(x)$ liên tục tại $x=2$.", True, "Chỉ có $m=5$.")])],
 sa=[
  S("Cho cấp số nhân $(u_n)$ với $u_1=3$ và công bội $q=2$. Tính tổng 5 số hạng đầu tiên $S_5$.", 93, r"$S_5=3\cdot\dfrac{1-2^5}{1-2}=93$. Kiểm tra: $3+6+12+24+48=93$."),
  S("Điểm kiểm tra môn Toán của 20 học sinh:" + bang("Điểm số", "[2;4) [4;6) [6;8) [8;10)", "Số học sinh", "3 5 8 4") + "Tính tứ phân vị thứ nhất $Q_1$ của mẫu số liệu.", 4.8, r"$\dfrac n4=5$; tần số tích lũy $3;8;16;20$ nên $Q_1$ thuộc $[4;6)$: $Q_1=4+\dfrac{5-3}{5}\cdot2=4{,}8$."),
 ], es=[
  dict(q=rf"<b>Câu 1.</b> Tính các giới hạn sau:<br>a) ${LX('2')}\dfrac{{x^2-4}}{{x-2}}$;<br>b) ${LN}\dfrac{{3n-2}}{{n+5}}$.", e=rf"a) ${LX('2')}\dfrac{{(x-2)(x+2)}}{{x-2}}={LX('2')}(x+2)=4$.<br>b) ${LN}\dfrac{{3-\frac2n}}{{1+\frac5n}}=3$."),
  dict(q=r"<b>Câu 2.</b> " + HBH + r" Gọi $P$, $Q$ lần lượt là trung điểm của $SB$ và $SC$.<br>a) Chứng minh $PQ\parallel(ABCD)$.<br>b) Chứng minh $OP\parallel(SAD)$.", e=r"a) $PQ$ là đường trung bình của tam giác $SBC$ nên $PQ\parallel BC$. Mà $BC\subset(ABCD)$, $PQ\not\subset(ABCD)$ nên $PQ\parallel(ABCD)$.<br>b) $O$ là trung điểm của $BD$, $P$ là trung điểm của $SB$ nên $OP$ là đường trung bình của tam giác $SBD$, suy ra $OP\parallel SD$. Mà $SD\subset(SAD)$, $OP\not\subset(SAD)$ nên $OP\parallel(SAD)$."),
 ]),
]
