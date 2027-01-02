# Toan 11 (KNTT, tap 2) - Bai 25. Hai mat phang vuong goc: phieu hoc tap + bai tap
from t11 import *
from hinh11 import *
KEY = "toan11-bai25"
S1 = chop4(); SD = chop4(False); S3 = chop3(); LP = hop()
SM = chop3(them=dict(M=(tg(.5, "B", "C"), "br")), lien="S-M", dut="A-M")
SDM = chop4(False, dict(M=(tg(.5, "C", "D"), "br")), lien="S-M", dut="O-M")
PHIEU = [
 chon("goc", "Hoạt động 1. Góc giữa hai mặt phẳng", r"Cho hai mặt phẳng $(P)$, $(Q)$. Lấy $a\perp(P)$, $b\perp(Q)$. Góc giữa $a$ và $b$ gọi là góc giữa $(P)$ và $(Q)$. Cách tính hay dùng: nếu $(P)$, $(Q)$ cắt nhau theo giao tuyến $\Delta$, lấy $O\in\Delta$, kẻ $m\subset(P)$, $n\subset(Q)$ cùng vuông góc với $\Delta$ tại $O$ thì góc giữa $(P)$ và $(Q)$ bằng góc giữa $m$ và $n$.", r"""
  a) Cho hình chóp $S.ABCD$ có đáy là hình vuông, $SA\perp(ABCD)$. Giao tuyến của $(SBC)$ và $(ABCD)$ là [[BC|SB|AB]].
  b) Trong $(ABCD)$, $AB\perp BC$. Trong $(SBC)$, [[SB ⊥ BC|SC ⊥ BC|SA ⊥ BC]] vì $BC\perp(SAB)$.
  c) Vậy góc giữa $(SBC)$ và $(ABCD)$ là góc [[SBA|SCA|SBC]].
  d) Hai mặt phẳng vuông góc khi góc giữa chúng bằng [[90°|0°|180°]].""", phan=I),
 chon("dk", "Hoạt động 2. Điều kiện và tính chất", r"Chọn cụm từ thích hợp, minh họa bằng hình chóp $S.ABCD$ có đáy là hình vuông, $SA\perp(ABCD)$." + S1, r"""
  a) Hai mặt phẳng vuông góc nếu mặt phẳng này [[chứa một đường thẳng vuông góc với|chứa một đường thẳng song song với|có điểm chung với]] mặt phẳng kia.
  b) $(SAB)\perp(ABCD)$ vì $(SAB)$ chứa [[SA|AB|SB]]. $(SBC)\perp(SAB)$ vì $(SBC)$ chứa [[BC|SB|SC]].
  c) Nếu $(P)\perp(Q)$ thì đường thẳng nằm trong $(P)$ và vuông góc với [[giao tuyến|một đường bất kì của (Q)|(P)]] cũng vuông góc với $(Q)$.
  d) Nếu hai mặt phẳng cắt nhau cùng vuông góc với $(R)$ thì giao tuyến của chúng [[vuông góc với (R)|song song với (R)|nằm trong (R)]]."""),
 chon("nd", "Hoạt động 3. Góc nhị diện", r"Góc nhị diện $[P,d,Q]$ gồm hai nửa mặt phẳng $(P)$, $(Q)$ có chung bờ $d$. Từ $O\in d$ kẻ hai tia $Ox\subset(P)$, $Oy\subset(Q)$ cùng vuông góc với $d$. Góc $\widehat{xOy}$ gọi là góc phẳng nhị diện.", r"""
  a) Số đo của góc nhị diện có thể từ 0° đến [[180°|90°|360°]].
  b) Cánh cửa mở tạo với bức tường một góc nhị diện có cạnh là [[đường bản lề|mép dưới cửa|tay nắm cửa]].
  c) Nếu góc nhị diện $[P,d,Q]$ có số đo 120° thì góc giữa hai mặt phẳng $(P)$, $(Q)$ bằng [[60°|120°|30°]].
  d) Trong hình chóp ở Hoạt động 2, góc phẳng nhị diện $[S,BC,A]$ là góc [[SBA|SCA|SBC]].""", ghi="Góc nhị diện có thể tù, còn góc giữa hai mặt phẳng không vượt quá 90°."),
 chon("hinh", "Hoạt động 4. Một số hình đặc biệt", r"Nối tên hình với mô tả.", r"""
  Lăng trụ có cạnh bên vuông góc với đáy => [[hình lăng trụ đứng|hình lăng trụ đều|hình hộp]]
  Lăng trụ đứng có đáy là đa giác đều => [[hình lăng trụ đều|hình lập phương|hình hộp đứng]]
  Hình hộp đứng có đáy là hình chữ nhật => [[hình hộp chữ nhật|hình lập phương|hình lăng trụ đều]]
  Hình chóp có đáy là đa giác đều, các cạnh bên bằng nhau => [[hình chóp đều|hình chóp cụt đều|hình lăng trụ đều]]"""),
 viet("b1", "Bài 1. Chứng minh hai mặt phẳng vuông góc", r"Cho hình chóp $S.ABCD$ có đáy là hình vuông, $SA\perp(ABCD)$. Chứng minh:<br>a) $(SAC)\perp(SBD)$; &nbsp; b) $(SCD)\perp(SAD)$.",
      r"a) $BD\perp AC$, $BD\perp SA$ nên $BD\perp(SAC)$. $BD\subset(SBD)$ nên $(SBD)\perp(SAC)$.<br>b) $CD\perp AD$, $CD\perp SA$ nên $CD\perp(SAD)$. $CD\subset(SCD)$ nên $(SCD)\perp(SAD)$.", phan=II),
 viet("b2", "Bài 2. Tính góc", r"Cho hình chóp $S.ABC$ có đáy là tam giác đều cạnh $2a$, $SA\perp(ABC)$, $SA=a$. Gọi $M$ là trung điểm $BC$. Tính số đo góc nhị diện $[S,BC,A]$." + SM,
      r"$BC\perp AM$, $BC\perp SA$ nên $BC\perp(SAM)$, suy ra $SM\perp BC$. Góc phẳng nhị diện là $\widehat{SMA}$.<br>$AM=a\sqrt3$, $\tan\widehat{SMA}=\dfrac a{a\sqrt3}=\dfrac1{\sqrt3}$. Số đo bằng $30^\circ$."),
 viet("vd", "Bài 3. Mái nhà", r"Một mái nhà gồm hai mặt phẳng nghiêng gặp nhau ở nóc. Mặt cắt ngang là tam giác cân, đáy rộng 8 m, chiều cao từ đáy đến nóc là 2 m.<br>a) Tính góc giữa mỗi mái và mặt phẳng nằm ngang (làm tròn đến độ).<br>b) Tính số đo góc nhị diện tạo bởi hai mái (làm tròn đến độ).",
      r"a) $\tan\alpha=\dfrac24=0,5$ nên $\alpha\approx27^\circ$.<br>b) Góc ở đỉnh tam giác cân: $180^\circ-2\alpha\approx180^\circ-53,1^\circ\approx127^\circ$.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Hai mặt phẳng vuông góc với nhau nếu", "mặt phẳng này chứa một đường thẳng vuông góc với mặt phẳng kia", ["mỗi đường thẳng của mặt phẳng này vuông góc với mặt phẳng kia", "chúng cắt nhau", "chúng cùng vuông góc với mặt phẳng thứ ba"], r"Điều kiện để hai mặt phẳng vuông góc."),
  C(r"Cho hình chóp $S.ABCD$ có $SA\perp(ABCD)$. Mặt phẳng nào vuông góc với $(ABCD)$?" + S1, "$(SAC)$", ["$(SBC)$", "$(SCD)$", "$(SBD)$"], r"$(SAC)$ chứa $SA$."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông, $SA\perp(ABCD)$. Góc giữa $(SCD)$ và $(ABCD)$ là", r"$\widehat{SDA}$", [r"$\widehat{SCA}$", r"$\widehat{SDC}$", r"$\widehat{SCD}$"], r"Giao tuyến $CD$, $AD\perp CD$, $SD\perp CD$."),
  C(r"Nếu hai mặt phẳng $(P)$, $(Q)$ cắt nhau theo giao tuyến $d$ và cùng vuông góc với $(R)$ thì", r"$d\perp(R)$", [r"$d\mathrel{/\!/}(R)$", r"$d\subset(R)$", r"$(P)\perp(Q)$"], r"Tính chất hai mặt phẳng vuông góc."),
  C(r"Hình hộp chữ nhật có tất cả bao nhiêu mặt là hình chữ nhật?", "$6$", ["$4$", "$2$", "$8$"], r"Cả 6 mặt đều là hình chữ nhật."),
  C(r"Mặt bên của hình lăng trụ đứng là", "hình chữ nhật", ["hình thoi", "hình thang", "tam giác cân"], r"Cạnh bên vuông góc với đáy nên mặt bên là hình chữ nhật."),
  C(r"Mặt bên của hình chóp đều là", "tam giác cân", ["tam giác vuông", "hình chữ nhật", "hình thang cân"], r"Các cạnh bên bằng nhau."),
  C(r"Mặt bên của hình chóp cụt đều là", "hình thang cân", ["hình bình hành", "tam giác cân", "hình chữ nhật"], r"Cắt hình chóp đều bằng mặt phẳng song song với đáy."),
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$. Góc giữa $(ABCD)$ và $(A'BCD')$ bằng" + LP, r"$45^\circ$", [r"$90^\circ$", r"$60^\circ$", r"$30^\circ$"], r"Giao tuyến $BC$; $AB\perp BC$, $A'B\perp BC$, $\widehat{A'BA}=45^\circ$."),
  C(r"Góc nhị diện có số đo lớn nhất là", r"$180^\circ$", [r"$90^\circ$", r"$360^\circ$", r"$120^\circ$"], r"Từ $0^\circ$ đến $180^\circ$."),
  C(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$. Góc phẳng nhị diện $[B,SA,C]$ là" + S3, r"$\widehat{BAC}$", [r"$\widehat{BSC}$", r"$\widehat{SBA}$", r"$\widehat{ABC}$"], r"$AB$, $AC$ cùng vuông góc với $SA$ tại $A$."),
  C(r"Chân đường cao của hình chóp đều là", "tâm của đa giác đáy", ["một đỉnh của đáy", "trung điểm một cạnh đáy", "điểm bất kì của đáy"], r"Các cạnh bên bằng nhau nên chân đường cao cách đều các đỉnh của đáy."),
 ], tf=[
  F(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, $SA=a$." + S1, (r"$(SAB)\perp(SBC)$.", 1, r"$BC\perp(SAB)$."), (r"$(SBC)\perp(SCD)$.", 0, r"Góc giữa hai mặt phẳng này bằng $60^\circ$ khi $SA=a$."), (r"Góc giữa $(SBC)$ và $(ABCD)$ bằng $45^\circ$.", 1, r"$\widehat{SBA}=45^\circ$."), (r"$(SAC)\perp(SBD)$.", 1, r"$BD\perp(SAC)$.")),
  F(r"Xét các khẳng định về hình đặc biệt.", (r"Hình lập phương là hình lăng trụ tứ giác đều.", 1, r"Đáy là hình vuông, cạnh bên vuông góc với đáy."), (r"Hình hộp đứng luôn là hình hộp chữ nhật.", 0, r"Đáy của hình hộp đứng là hình bình hành."), (r"Hình chóp có đáy là đa giác đều thì là hình chóp đều.", 0, r"Cần thêm các cạnh bên bằng nhau."), (r"Trong hình chóp đều, các mặt bên tạo với đáy các góc bằng nhau.", 1, r"Do tính đối xứng quanh trục $SO$.")),
 ], sa=[
  S(r"Cho hình hộp chữ nhật có ba kích thước 1; 2; 2. Tính độ dài đường chéo.", 3, r"$\sqrt{1+4+4}=3$."),
  S(r"Góc nhị diện $[P,d,Q]$ có số đo $135^\circ$. Góc giữa hai mặt phẳng $(P)$ và $(Q)$ bằng bao nhiêu độ?", 45, r"$180^\circ-135^\circ=45^\circ$.", "độ"),
  S(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh 1, $SA\perp(ABCD)$, $SA=\sqrt3$. Số đo góc nhị diện $[S,BC,A]$ bằng bao nhiêu độ?", 60, r"$\tan\widehat{SBA}=\sqrt3$.", "độ"),
 ], es=[
  E(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, tam giác $ABC$ vuông tại $B$. Chứng minh:<br>a) $(SAB)\perp(ABC)$; &nbsp; b) $(SBC)\perp(SAB)$.", r"a) $(SAB)$ chứa $SA\perp(ABC)$.<br>b) $BC\perp AB$, $BC\perp SA$ nên $BC\perp(SAB)$, mà $BC\subset(SBC)$. Vậy $(SBC)\perp(SAB)$."),
  E(r"Cho hình chóp đều $S.ABCD$ có cạnh đáy $2a$, chiều cao $a$. Tính góc giữa mặt bên $(SCD)$ và mặt đáy." + SDM, r"Gọi $M$ là trung điểm $CD$: $OM\perp CD$, $SM\perp CD$. Góc là $\widehat{SMO}$.<br>$OM=a=SO$ nên góc bằng $45^\circ$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Cho hình chóp đều $S.ABCD$ có tất cả các cạnh bằng $a$. Côsin của góc giữa mặt bên và mặt đáy bằng" + SDM, r"$\dfrac{\sqrt3}3$", [r"$\dfrac12$", r"$\dfrac{\sqrt2}2$", r"$\dfrac{\sqrt3}2$"], r"$OM=\dfrac a2$, $SM=\dfrac{a\sqrt3}2$."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$. Góc giữa $(SBD)$ và $(ABCD)$ bằng $60^\circ$ thì $SA$ bằng", r"$\dfrac{a\sqrt6}2$", [r"$a\sqrt3$", r"$\dfrac{a\sqrt6}6$", r"$a\sqrt6$"], r"Góc là $\widehat{SOA}$, $OA=\dfrac{a\sqrt2}2$, $SA=OA\sqrt3$."),
  C(r"Cho tứ diện đều $ABCD$. Côsin của góc giữa hai mặt phẳng $(ABC)$ và $(BCD)$ bằng", r"$\dfrac13$", [r"$\dfrac12$", r"$\dfrac{\sqrt3}3$", r"$\dfrac{\sqrt2}3$"], r"$M$ là trung điểm $BC$, $G$ trọng tâm $BCD$: $\cos\widehat{AMG}=\dfrac{MG}{AM}=\dfrac13$."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông, mặt bên $SAB$ là tam giác đều và nằm trong mặt phẳng vuông góc với đáy. Gọi $H$ là trung điểm $AB$. Khẳng định nào đúng?", r"$SH\perp(ABCD)$", [r"$SA\perp(ABCD)$", r"$SB\perp(ABCD)$", r"$(SCD)\perp(ABCD)$"], r"$SH\perp AB$ là giao tuyến của hai mặt phẳng vuông góc."),
  C(r"Cho hình lăng trụ tam giác đều $ABC.A'B'C'$ có cạnh đáy $a$, $AA'=\dfrac{3a}2$. Góc giữa $(A'BC)$ và $(ABC)$ bằng" + tru3(them=dict(M=(tg(.5, "B", "C"), "br")), lien="A'-B", dut="A'-C A-M A'-M"), r"$60^\circ$", [r"$30^\circ$", r"$45^\circ$", r"$90^\circ$"], r"$AM=\dfrac{a\sqrt3}2$, $\tan\widehat{A'MA}=\sqrt3$."),
  C(r"Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB=a$, $AD=a\sqrt3$. Góc giữa $(ACC'A')$ và $(ABB'A')$ bằng", r"$60^\circ$", [r"$30^\circ$", r"$45^\circ$", r"$90^\circ$"], r"Giao tuyến $AA'$, góc là $\widehat{BAC}$, $\tan=\sqrt3$."),
  C(r"Cho hình chóp $S.ABC$ có hai mặt bên $(SAB)$, $(SAC)$ cùng vuông góc với đáy. Đường cao của hình chóp là", "$SA$", ["$SB$", "$SC$", "đường nối $S$ với trọng tâm $ABC$"], r"Giao tuyến của hai mặt phẳng cùng vuông góc với đáy thì vuông góc với đáy."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình thoi cạnh $a$, $\widehat{ABC}=60^\circ$, $SA\perp(ABCD)$, $SA=\dfrac{a\sqrt3}2$. Góc giữa $(SBC)$ và $(ABCD)$ bằng", r"$45^\circ$", [r"$30^\circ$", r"$60^\circ$", r"$90^\circ$"], r"Tam giác $ABC$ đều, $M$ là trung điểm $BC$, $AM=\dfrac{a\sqrt3}2=SA$."),
 ], tf=[
  F(r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$." + LP, (r"$(ACC'A')\perp(BDD'B')$.", 1, r"$AC\perp BD$, $AC\perp BB'$."), (r"$(AB'D')\perp(A'AC)$.", 1, r"$B'D'\perp(A'AC)$."), (r"Góc giữa $(A'BD)$ và $(ABCD)$ bằng $45^\circ$.", 0, r"$\tan\widehat{A'OA}=\dfrac a{a\sqrt2/2}=\sqrt2$."), (r"Góc nhị diện $[A,BB',D]$ bằng $45^\circ$.", 1, r"Góc phẳng là $\widehat{ABD}=45^\circ$.")),
  F(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $2a$, tam giác $SAB$ cân tại $S$, $(SAB)\perp(ABCD)$, $SA=a\sqrt5$. Gọi $H$ là trung điểm $AB$, $K$ là trung điểm $CD$.", (r"$SH=2a$.", 1, r"$SH=\sqrt{5a^2-a^2}$."), (r"$SH\perp(ABCD)$.", 1, r"$SH\perp AB$, $(SAB)\perp(ABCD)$."), (r"Góc giữa $(SCD)$ và $(ABCD)$ bằng $60^\circ$.", 0, r"$HK=2a=SH$ nên góc $\widehat{SKH}=45^\circ$."), (r"$(SBC)\perp(SAB)$.", 1, r"$BC\perp AB$, $BC\perp SH$.")),
 ], sa=[
  S(r"Cho hình chóp đều $S.ABCD$ có cạnh đáy 2, chiều cao $SO=\sqrt3$. Số đo góc nhị diện $[S,CD,O]$ bằng bao nhiêu độ?", 60, r"$M$ là trung điểm $CD$: $OM\perp CD$, $SM\perp CD$, $\tan\widehat{SMO}=\dfrac{\sqrt3}1$.", "độ"),
  S(r"Cho hình chóp đều $S.ABC$ có cạnh đáy $2\sqrt3$, chiều cao 1. Góc giữa mặt bên và mặt đáy bằng bao nhiêu độ?", 45, r"$OM=\dfrac13\cdot\dfrac{2\sqrt3\cdot\sqrt3}2=1=SO$.", "độ"),
  S(r"Cho hình chóp cụt tứ giác đều có cạnh đáy lớn 8, cạnh đáy nhỏ 2, chiều cao 4. Tính chiều cao của mặt bên (đường cao của hình thang cân).", 5, r"$\sqrt{4^2+(4-1)^2}=5$."),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình chữ nhật, $AB=a$, $AD=a\sqrt3$, $(SAB)$ và $(SAD)$ cùng vuông góc với đáy, $SA=a$.<br>a) Chứng minh $SA\perp(ABCD)$.<br>b) Tính góc giữa $(SCD)$ và $(ABCD)$.<br>c) Tính tang của góc nhị diện $[S,BD,A]$.", r"a) $SA$ là giao tuyến của hai mặt phẳng cùng vuông góc với đáy nên $SA\perp(ABCD)$.<br>b) $CD\perp(SAD)$, góc là $\widehat{SDA}$, $\tan=\dfrac1{\sqrt3}$ nên bằng $30^\circ$.<br>c) Kẻ $AI\perp BD$ thì $SI\perp BD$. $AI=\dfrac{a\cdot a\sqrt3}{2a}=\dfrac{a\sqrt3}2$, $\tan\widehat{SIA}=\dfrac a{a\sqrt3/2}=\dfrac{2\sqrt3}3$."),
  E(r"Cho tam giác $ABC$ vuông tại $A$, $D$ là điểm ngoài $(ABC)$ sao cho $DB\perp(ABC)$. Chứng minh $(DAC)\perp(DAB)$.", r"$DB\perp(ABC)$ nên $DB\perp AC$. $AC\perp AB$. Suy ra $AC\perp(DAB)$, mà $AC\subset(DAC)$ nên $(DAC)\perp(DAB)$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
  C(r"Cho tứ diện $ABCD$ có $ABC$ và $BCD$ là hai tam giác đều cạnh $a$, $AD=\dfrac{a\sqrt6}2$. Góc giữa $(ABC)$ và $(BCD)$ bằng", r"$90^\circ$", [r"$60^\circ$", r"$45^\circ$", r"$30^\circ$"], r"$M$ là trung điểm $BC$: $AM=DM=\dfrac{a\sqrt3}2$, $AM^2+DM^2=\dfrac{3a^2}2=AD^2$."),
  C(r"Một tờ giấy hình vuông $ABCD$ cạnh $a$ gấp theo đường chéo $BD$ sao cho hai nửa vuông góc với nhau. Khoảng cách $AC$ sau khi gấp là", "$a$", [r"$a\sqrt2$", r"$\dfrac{a\sqrt2}2$", r"$a\sqrt3$"], r"$OA=OC=\dfrac{a\sqrt2}2$, $\widehat{AOC}=90^\circ$ nên $AC=a$."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, tam giác $SAB$ đều và nằm trong mặt phẳng vuông góc với đáy. Tang của góc giữa $(SCD)$ và $(ABCD)$ bằng", r"$\dfrac{\sqrt3}2$", [r"$\sqrt3$", r"$\dfrac{2\sqrt3}3$", "$1$"], r"$SH=\dfrac{a\sqrt3}2$, khoảng cách từ $H$ đến $CD$ bằng $a$."),
 ], tf=[
  F(r"Một kim tự tháp dạng chóp tứ giác đều có cạnh đáy 230 m, chiều cao 147 m." + SDM, (r"Khoảng cách từ tâm đáy đến cạnh đáy là 115 m.", 1, r"Nửa cạnh đáy."), (r"Góc giữa mặt bên và mặt đáy khoảng $52^\circ$.", 1, r"$\tan\alpha=\dfrac{147}{115}$, $\alpha\approx52^\circ$."), (r"Góc giữa cạnh bên và mặt đáy bằng góc giữa mặt bên và mặt đáy.", 0, r"Góc giữa cạnh bên và đáy có tang bằng $\dfrac{147}{115\sqrt2}$, khoảng $42^\circ$."), (r"Hai mặt bên đối diện song song với nhau.", 0, r"Chúng có điểm chung là đỉnh $S$.")),
 ], sa=[
  S(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, $AB=3$, $AC=5$, $BC=7$. Số đo góc nhị diện $[B,SA,C]$ bằng bao nhiêu độ?", 120, r"Góc phẳng nhị diện là $\widehat{BAC}$ vì $AB$, $AC$ cùng vuông góc với $SA$. $\cos\widehat{BAC}=\dfrac{9+25-49}{2\cdot3\cdot5}=-\dfrac12$.", "độ"),
  S(r"Laptop mở với góc nhị diện giữa màn hình và bàn phím là $120^\circ$. Màn hình cao 20 cm (tính theo mặt màn hình từ bản lề). Mép trên màn hình cách mặt bàn phím bao nhiêu xentimét (làm tròn đến hàng phần mười)?", 17.3, r"$20\sin60^\circ\approx17,3$.", "cm"),
  S(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, $SA=3$, tam giác $ABC$ có $AB=AC=5$, $BC=8$. Góc giữa $(SBC)$ và $(ABC)$ bằng bao nhiêu độ?", 45, r"$M$ là trung điểm $BC$, $AM=3=SA$.", "độ"),
 ], es=[
  E(r"Mái của một sân khấu là hình chữ nhật $ABCD$ nghiêng so với mặt đất góc $20^\circ$, cạnh $AB=10$ m nằm ngang, cạnh $BC=6$ m theo hướng dốc nhất.<br>a) Tính diện tích phần sân được mái che khi nắng chiếu thẳng đứng (làm tròn đến hàng phần mười).<br>b) So sánh tỉ số diện tích hình chiếu và diện tích mái với $\cos20^\circ$.", r"a) Hình chiếu là hình chữ nhật có hai cạnh 10 m và $6\cos20^\circ$ m. Diện tích $60\cos20^\circ\approx56,4$ (m²).<br>b) Diện tích mái 60 m², tỉ số đúng bằng $\cos20^\circ$."),
  E(r"Cho hình vuông $ABCD$ và tam giác đều $SAB$ cạnh $a$ nằm trong hai mặt phẳng vuông góc. Gọi $I$, $K$ là trung điểm $AB$, $AD$.<br>a) Chứng minh $SI\perp(ABCD)$.<br>b) Chứng minh $CK\perp(SID)$.", r"a) $SI\perp AB$, $(SAB)\perp(ABCD)$ nên $SI\perp(ABCD)$.<br>b) $SI\perp CK$. Hai tam giác vuông $AID$ và $DKC$ bằng nhau nên $\widehat{ADI}=\widehat{DCK}$, suy ra $\widehat{ADI}+\widehat{DKC}=90^\circ$, tức là $ID\perp CK$. Vậy $CK\perp(SID)$."),
  E(r"Độ dốc của một mặt phẳng nghiêng là tang của góc giữa mặt đó và mặt phẳng nằm ngang. Một lối đi cho xe lăn là mặt phẳng nghiêng lên cao 0,3 m, chiều dài tính theo phương ngang là 3,6 m.<br>a) Tính độ dốc (theo phần trăm, làm tròn đến hàng phần mười) và góc nghiêng của lối đi (làm tròn đến độ).<br>b) Nếu muốn độ dốc không quá 6% thì chiều dài theo phương ngang phải ít nhất bao nhiêu mét?", r"a) $\tan\alpha=\dfrac{0,3}{3,6}=\dfrac1{12}\approx8,3\%$, $\alpha\approx5^\circ$.<br>b) Gọi chiều dài theo phương ngang là $x$ (m): $\dfrac{0,3}x\le0,06\iff x\ge5$. Cần ít nhất 5 m."),
 ]),
]
