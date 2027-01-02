# Toan 11 (KNTT, tap 2) - Bai 24. Phep chieu vuong goc. Goc giua duong thang va mat phang: phieu hoc tap + bai tap
from t11 import *
from hinh11 import *
KEY = "toan11-bai24"
S1 = chop4(); SD = chop4(False); S3 = chop3(); LP = hop()
PHIEU = [
 chon("pc", "Hoạt động 1. Phép chiếu vuông góc", r"Phép chiếu song song lên mặt phẳng $(P)$ theo phương $\Delta$ vuông góc với $(P)$ gọi là phép chiếu vuông góc lên $(P)$. Cho hình chóp $S.ABCD$ có $SA\perp(ABCD)$, xét phép chiếu vuông góc lên $(ABCD)$." + S1, r"""
  a) Hình chiếu của điểm $S$ là điểm [[A|O|B]]; hình chiếu của điểm $B$ là điểm [[B|A|C]].
  b) Hình chiếu của đường thẳng $SB$ là đường thẳng [[AB|BC|SA]]; hình chiếu của $SC$ là [[AC|BC|CD]]; hình chiếu của $SD$ là [[AD|CD|BD]].
  c) Hình chiếu của tam giác $SBC$ là tam giác [[ABC|ABD|BCD]].""", phan=I),
 chon("bdvg", "Hoạt động 2. Định lí ba đường vuông góc", r"Cho đường thẳng $a$ không vuông góc với $(P)$ và $b\subset(P)$. Gọi $a'$ là hình chiếu vuông góc của $a$ trên $(P)$. Khi đó $b\perp a\iff b\perp a'$. Giả sử đáy $ABCD$ ở Hoạt động 1 là hình vuông.", r"""
  a) Hình chiếu của $SC$ trên đáy là $AC$. Vì $BD\perp AC$ nên [[BD ⊥ SC|BD // SC|BD ⊥ SB]].
  b) Hình chiếu của $SB$ trên đáy là $AB$. Vì $BC\perp AB$ nên [[BC ⊥ SB|BC ⊥ SC|BC ⊥ SD]].
  c) Hình chiếu của $SD$ trên đáy là $AD$. Đường thẳng của đáy vuông góc với $SD$ là [[CD|BD|AC]]."""),
 chon("goc", "Hoạt động 3. Góc giữa đường thẳng và mặt phẳng", r"Nếu $a\perp(P)$ thì góc giữa $a$ và $(P)$ bằng $90^\circ$. Nếu không, góc giữa $a$ và $(P)$ là góc giữa $a$ và hình chiếu $a'$ của nó trên $(P)$. Cho hình chóp ở trên có đáy là hình vuông cạnh $a$, $SA=a$.", r"""
  a) Góc giữa $SB$ và $(ABCD)$ là góc [[SBA|BSA|SBC]], có số đo [[45°|60°|30°]].
  b) Góc giữa $SC$ và $(ABCD)$ là góc [[SCA|ASC|SCB]], có tang bằng [[1/√2|√2|1]].
  c) Vì $BC\perp(SAB)$ nên hình chiếu của $SC$ trên $(SAB)$ là [[SB|SA|AB]], góc giữa $SC$ và $(SAB)$ là góc [[BSC|SCB|ASC]].
  d) Góc giữa đường thẳng và mặt phẳng nhận giá trị từ 0° đến [[90°|180°|60°]].""", ghi="Cách làm: tìm giao điểm của đường thẳng với mặt phẳng, tìm hình chiếu của một điểm khác, rồi tính góc trong tam giác vuông."),
 viet("b1", "Bài 1. Hình chóp có cạnh bên vuông góc với đáy", r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, $SA=a\sqrt3$, tam giác $ABC$ đều cạnh $a$. Tính góc giữa:<br>a) $SB$ và $(ABC)$; &nbsp; b) $SC$ và $(ABC)$." + S3,
      r"a) Hình chiếu của $SB$ trên $(ABC)$ là $AB$. $\tan\widehat{SBA}=\dfrac{SA}{AB}=\sqrt3$ nên góc bằng $60^\circ$.<br>b) Tương tự, $\tan\widehat{SCA}=\sqrt3$ nên góc bằng $60^\circ$.", phan=II),
 viet("b2", "Bài 2. Hình chóp đều", r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$ tâm $O$, $SO\perp(ABCD)$, $SA=a$. Tính góc giữa $SA$ và $(ABCD)$." + SD,
      r"Hình chiếu của $SA$ trên $(ABCD)$ là $OA$. $OA=\dfrac{a\sqrt2}2$, $\cos\widehat{SAO}=\dfrac{OA}{SA}=\dfrac{\sqrt2}2$.<br>Góc bằng $45^\circ$."),
 viet("vd", "Bài 3. Thang dựa tường", r"Một chiếc thang dài 4 m dựa vào bức tường thẳng đứng, chân thang cách tường 1 m trên nền nhà phẳng.<br>a) Hình chiếu vuông góc của thang trên nền nhà là đoạn nào, dài bao nhiêu?<br>b) Tính góc giữa thang và nền nhà (làm tròn đến độ).<br>c) Để an toàn, góc này nên khoảng 75°. Thang đặt như trên có an toàn không?",
      r"a) Là đoạn nối chân thang với chân tường (vuông góc với tường), dài 1 m.<br>b) $\cos\alpha=\dfrac14$ nên $\alpha\approx76^\circ$.<br>c) Góc $76^\circ$ gần với $75^\circ$ nên cách đặt thang này an toàn.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Phép chiếu vuông góc lên mặt phẳng $(P)$ là phép chiếu song song theo phương", "vuông góc với $(P)$", ["song song với $(P)$", "nằm trong $(P)$", r"tạo với $(P)$ góc $45^\circ$"], r"Theo định nghĩa."),
  C(r"Góc giữa đường thẳng $a$ và mặt phẳng $(P)$ (khi $a$ không vuông góc với $(P)$) là góc giữa $a$ và", "hình chiếu vuông góc của $a$ trên $(P)$", ["một đường thẳng bất kì nằm trong $(P)$", "đường thẳng vuông góc với $(P)$", "giao tuyến của $(P)$ với một mặt phẳng chứa $a$"], r"Theo định nghĩa."),
  C(r"Cho hình chóp $S.ABCD$ có $SA\perp(ABCD)$. Góc giữa $SC$ và $(ABCD)$ là" + S1, r"$\widehat{SCA}$", [r"$\widehat{SCB}$", r"$\widehat{ASC}$", r"$\widehat{SAC}$"], r"Hình chiếu của $SC$ trên đáy là $AC$."),
  C(r"Cho hình chóp $S.ABCD$ có $SA\perp(ABCD)$. Hình chiếu vuông góc của $SD$ trên $(ABCD)$ là", "$AD$", ["$CD$", "$BD$", "$SA$"], r"$S$ có hình chiếu là $A$, $D$ thuộc mặt đáy."),
  C(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, $SA=AB=a$. Góc giữa $SB$ và $(ABC)$ bằng" + S3, r"$45^\circ$", [r"$60^\circ$", r"$30^\circ$", r"$90^\circ$"], r"Tam giác $SAB$ vuông cân tại $A$."),
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$. Góc giữa $AB'$ và $(ABCD)$ bằng" + LP, r"$45^\circ$", [r"$90^\circ$", r"$60^\circ$", r"$30^\circ$"], r"Hình chiếu của $AB'$ là $AB$, $\widehat{B'AB}=45^\circ$."),
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$. Góc giữa $CC'$ và $(A'B'C'D')$ bằng", r"$90^\circ$", [r"$0^\circ$", r"$45^\circ$", r"$60^\circ$"], r"$CC'\perp(A'B'C'D')$."),
  C(r"Nếu đường thẳng $a$ song song với mặt phẳng $(P)$ thì góc giữa $a$ và $(P)$ bằng", r"$0^\circ$", [r"$90^\circ$", r"$180^\circ$", r"$45^\circ$"], r"$a$ song song với hình chiếu của nó trên $(P)$."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông, $SA\perp(ABCD)$. Hình chiếu vuông góc của $SC$ trên $(SAD)$ là", "$SD$", ["$SA$", "$AD$", "$SB$"], r"$CD\perp(SAD)$ nên hình chiếu của $C$ là $D$."),
  C(r"Một điểm $S$ có hình chiếu trên $(P)$ là $H$, $A\in(P)$, $SH=3$, $HA=4$. Độ dài $SA$ là", "$5$", ["$7$", r"$\sqrt7$", "$1$"], r"$SA=\sqrt{9+16}=5$."),
  C(r"Theo định lí ba đường vuông góc, nếu $b\subset(P)$ và $b$ vuông góc với hình chiếu $a'$ của $a$ trên $(P)$ thì", r"$b\perp a$", [r"$b\mathrel{/\!/} a$", r"$b\perp(P)$", r"$a\perp(P)$"], r"Nội dung định lí ba đường vuông góc."),
  C(r"Cho hình chóp đều $S.ABCD$ tâm đáy $O$. Góc giữa $SB$ và $(ABCD)$ là" + SD, r"$\widehat{SBO}$", [r"$\widehat{SBA}$", r"$\widehat{SBC}$", r"$\widehat{BSO}$"], r"$SO\perp(ABCD)$ nên hình chiếu của $SB$ là $OB$."),
 ], tf=[
  F(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, $SA=a\sqrt2$." + S1, (r"Góc giữa $SC$ và $(ABCD)$ bằng $45^\circ$.", 1, r"$AC=a\sqrt2=SA$."), (r"Góc giữa $SB$ và $(ABCD)$ bằng $60^\circ$.", 0, r"$\tan\widehat{SBA}=\sqrt2$, không phải $\sqrt3$."), (r"Góc giữa $SB$ và $(SAD)$ là $\widehat{BSA}$.", 1, r"$BA\perp(SAD)$ nên hình chiếu của $SB$ là $SA$."), (r"Góc giữa $SC$ và $(SAB)$ bằng $30^\circ$.", 1, r"$SB=a\sqrt3$, $BC=a$: $\tan\widehat{BSC}=\dfrac1{\sqrt3}$.")),
  F(r"Xét phép chiếu vuông góc lên mặt phẳng $(P)$.", (r"Hình chiếu của một điểm thuộc $(P)$ là chính nó.", 1, r"Đường thẳng qua điểm đó vuông góc với $(P)$ cắt $(P)$ tại chính nó."), (r"Hình chiếu của đường thẳng vuông góc với $(P)$ là một đường thẳng.", 0, r"Hình chiếu là một điểm."), (r"Hình chiếu của đoạn thẳng song song với $(P)$ có độ dài bằng đoạn thẳng đó.", 1, r"Tạo thành hình chữ nhật."), (r"Hình chiếu của một đoạn thẳng có thể dài hơn đoạn thẳng đó.", 0, r"Độ dài hình chiếu bằng độ dài đoạn nhân với côsin của góc, không lớn hơn đoạn ban đầu.")),
 ], sa=[
  S(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, $SA=2\sqrt3$, $AC=2$. Góc giữa $SC$ và $(ABC)$ bằng bao nhiêu độ?", 60, r"$\tan\widehat{SCA}=\sqrt3$.", "độ"),
  S(r"Đoạn thẳng $AB=10$ tạo với $(P)$ góc $60^\circ$. Độ dài hình chiếu vuông góc của $AB$ trên $(P)$ là bao nhiêu?", 5, r"$10\cos60^\circ=5$."),
  S(r"Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB=3$, $AD=4$, $AA'=5$. Góc giữa $AC'$ và $(ABCD)$ bằng bao nhiêu độ?", 45, r"$AC=5=CC'$.", "độ"),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình chữ nhật, $AB=a$, $AD=a\sqrt3$, $SA\perp(ABCD)$, $SA=a$. Tính góc giữa: a) $SB$ và $(ABCD)$; b) $SD$ và $(ABCD)$; c) tang của góc giữa $SC$ và $(ABCD)$.", r"a) $\widehat{SBA}=45^\circ$.<br>b) $\tan\widehat{SDA}=\dfrac1{\sqrt3}$ nên góc bằng $30^\circ$.<br>c) $AC=2a$, $\tan\widehat{SCA}=\dfrac12$."),
  E(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, tam giác $ABC$ vuông tại $B$. Dùng định lí ba đường vuông góc, chứng minh $SB\perp BC$.", r"Hình chiếu của $SB$ trên $(ABC)$ là $AB$. $BC\subset(ABC)$ và $BC\perp AB$ nên theo định lí ba đường vuông góc, $BC\perp SB$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$. Tang của góc giữa $AC'$ và $(ABCD)$ bằng" + hop(dut="A-C' A-C"), r"$\dfrac{\sqrt2}2$", [r"$\sqrt2$", "$1$", r"$\dfrac{\sqrt3}3$"], r"$\tan\widehat{C'AC}=\dfrac a{a\sqrt2}$."),
  C(r"Cho hình chóp đều $S.ABCD$ có tất cả các cạnh bằng $a$. Góc giữa $SB$ và $(ABCD)$ bằng", r"$45^\circ$", [r"$60^\circ$", r"$30^\circ$", r"$90^\circ$"], r"$OB=\dfrac{a\sqrt2}2$, $\cos\widehat{SBO}=\dfrac{\sqrt2}2$."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, góc giữa $SC$ và đáy bằng $60^\circ$. Độ dài $SA$ là", r"$a\sqrt6$", [r"$a\sqrt3$", r"$\dfrac{a\sqrt6}3$", r"$a\sqrt2$"], r"$SA=AC\tan60^\circ=a\sqrt2\cdot\sqrt3$."),
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$. Góc giữa $A'B$ và $(BDD'B')$ bằng", r"$30^\circ$", [r"$45^\circ$", r"$60^\circ$", r"$90^\circ$"], r"Gọi $O'$ là tâm $A'B'C'D'$: $A'O'\perp(BDD'B')$. $\sin\widehat{A'BO'}=\dfrac{A'O'}{A'B}=\dfrac12$."),
  C(r"Cho hình chóp $S.ABC$ có đáy là tam giác đều cạnh $a$, $SA\perp(ABC)$, $SA=\dfrac a2$. Gọi $M$ là trung điểm $BC$. Góc giữa $SM$ và $(ABC)$ bằng" + chop3(them=dict(M=(tg(.5, "B", "C"), "br")), lien="S-M", dut="A-M"), r"$30^\circ$", [r"$45^\circ$", r"$60^\circ$", r"$90^\circ$"], r"$AM=\dfrac{a\sqrt3}2$, $\tan\widehat{SMA}=\dfrac1{\sqrt3}$."),
  C(r"Cho hình lăng trụ $ABC.A'B'C'$ có $AA'\perp(ABC)$, đáy là tam giác đều cạnh $a$, $AA'=a$. Góc giữa $A'B$ và $(ABC)$ bằng", r"$45^\circ$", [r"$60^\circ$", r"$30^\circ$", r"$90^\circ$"], r"Hình chiếu của $A'B$ là $AB$, $AA'=AB$."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, $SA=a$. Góc giữa $SD$ và $(SAB)$ bằng", r"$45^\circ$", [r"$60^\circ$", r"$30^\circ$", r"$90^\circ$"], r"$DA\perp(SAB)$, góc là $\widehat{DSA}=45^\circ$."),
  C(r"Cho tứ diện đều $ABCD$. Côsin của góc giữa $AB$ và $(BCD)$ bằng", r"$\dfrac{\sqrt3}3$", [r"$\dfrac12$", r"$\dfrac{\sqrt2}2$", r"$\dfrac{\sqrt6}3$"], r"$G$ là trọng tâm $BCD$: $BG=\dfrac{a\sqrt3}3$, $\cos\widehat{ABG}=\dfrac{\sqrt3}3$."),
 ], tf=[
  F(r"Cho hình chóp đều $S.ABCD$ có cạnh đáy $2$, chiều cao $SO=\sqrt2$, $M$ là trung điểm $CD$." + chop4(False, dict(M=(tg(.5, "C", "D"), "br")), lien="S-M", dut="O-M"), (r"Hình chiếu của $SC$ trên $(ABCD)$ là $OC$.", 1, r"$SO\perp(ABCD)$."), (r"Góc giữa $SC$ và $(ABCD)$ bằng $45^\circ$.", 1, r"$OC=\sqrt2=SO$."), (r"Góc giữa $SM$ và $(ABCD)$ bằng $45^\circ$.", 0, r"$OM=1$, $\tan\widehat{SMO}=\sqrt2$."), (r"Góc giữa $SC$ và $(SBD)$ bằng $45^\circ$.", 1, r"$CO\perp(SBD)$, góc là $\widehat{CSO}=45^\circ$.")),
  F(r"Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB=AD=a$, $AA'=a\sqrt2$." + LP, (r"Góc giữa $A'C$ và $(ABCD)$ bằng $45^\circ$.", 1, r"$AC=a\sqrt2=AA'$."), (r"Góc giữa $A'C$ và $(ABB'A')$ bằng $30^\circ$.", 1, r"$\sin\widehat{CA'B}=\dfrac{BC}{A'C}=\dfrac a{2a}$."), (r"Góc giữa $BD'$ và $(ABCD)$ lớn hơn góc giữa $A'C$ và $(ABCD)$.", 0, r"Hai góc này bằng nhau do $BD=AC$."), (r"Góc giữa $AC$ và $(BDD'B')$ bằng $90^\circ$.", 1, r"$AC\perp BD$, $AC\perp BB'$.")),
 ], sa=[
  S(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh 2, $SA\perp(ABCD)$ và $SB$ tạo với đáy góc $60^\circ$. Tính $SA^2$.", 12, r"$SA=2\tan60^\circ=2\sqrt3$."),
  S(r"Cho hình chóp $S.ABC$ có $SA=SB=SC=2$, tam giác $ABC$ vuông tại $A$, $BC=2$. Góc giữa $SA$ và $(ABC)$ bằng bao nhiêu độ?", 60, r"$H$ là trung điểm $BC$, $SH\perp(ABC)$, $HA=1$: $\cos\widehat{SAH}=\dfrac12$.", "độ"),
  S(r"Cho hình lăng trụ $ABC.A'B'C'$ có $AA'\perp(ABC)$, $AA'=3$, tam giác $ABC$ vuông tại $A$, $AB=\sqrt3$. Góc giữa $A'B$ và $(ACC'A')$ bằng bao nhiêu độ?", 30, r"$BA\perp(ACC'A')$, góc là $\widehat{BA'A}$, $\tan=\dfrac{\sqrt3}3$.", "độ"),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, $SA=a\sqrt3$. Tính côsin góc giữa: a) $SC$ và $(ABCD)$; b) $SC$ và $(SAB)$; c) $SC$ và $(SAD)$.", r"$SC=\sqrt{3a^2+2a^2}=a\sqrt5$; $SB=SD=2a$.<br>a) $\cos\widehat{SCA}=\dfrac{a\sqrt2}{a\sqrt5}=\dfrac{\sqrt{10}}5$.<br>b) $\cos\widehat{CSB}=\dfrac{2a}{a\sqrt5}=\dfrac{2\sqrt5}5$.<br>c) $\cos\widehat{CSD}=\dfrac{2\sqrt5}5$."),
  E(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, tam giác $ABC$ vuông cân tại $B$, $AC=2a$, $SA=a\sqrt2$.<br>a) Tính góc giữa $SB$ và $(ABC)$.<br>b) Tính góc giữa $AC$ và $(SAB)$.<br>c) Tính sin của góc giữa $AC$ và $(SBC)$.", r"$AB=BC=a\sqrt2$.<br>a) $SA=AB$ nên góc bằng $45^\circ$.<br>b) $CB\perp(SAB)$, góc là $\widehat{CAB}=45^\circ$.<br>c) Kẻ $AH\perp SB$ thì $AH\perp(SBC)$, $AH=a$. Góc là $\widehat{ACH}$, $\sin\widehat{ACH}=\dfrac a{2a}=\dfrac12$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
  C(r"Một cột cao 6 m đứng thẳng trên mặt đất phẳng. Khi tia nắng tạo với mặt đất góc $30^\circ$ thì bóng của cột dài", r"$6\sqrt3$ m", [r"$2\sqrt3$ m", "$12$ m", "$3$ m"], r"Bóng dài $\dfrac6{\tan30^\circ}=6\sqrt3$."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, tam giác $SAB$ đều, hình chiếu của $S$ trên đáy là trung điểm $H$ của $AB$. Góc giữa $SC$ và $(ABCD)$ có tang bằng", r"$\dfrac{\sqrt{15}}5$", [r"$\dfrac{\sqrt{15}}3$", r"$\dfrac{\sqrt3}2$", "$1$"], r"$SH=\dfrac{a\sqrt3}2$, $HC=\dfrac{a\sqrt5}2$, $\tan=\dfrac{\sqrt3}{\sqrt5}$."),
  C(r"Cho hình lăng trụ $ABC.A'B'C'$ có $AA'\perp(ABC)$, đáy là tam giác đều cạnh $a$, $AA'=a\sqrt2$. Góc giữa $A'B$ và $(ACC'A')$ bằng", r"$30^\circ$", [r"$45^\circ$", r"$60^\circ$", r"$90^\circ$"], r"$M$ là trung điểm $AC$: $BM\perp(ACC'A')$. $BM=\dfrac{a\sqrt3}2$, $A'B=a\sqrt3$, $\sin=\dfrac12$."),
 ], tf=[
  F(r"Một con dốc phẳng dài 50 m nghiêng $10^\circ$ so với mặt đất nằm ngang.", (r"Hình chiếu của con dốc trên mặt đất dài khoảng 49,2 m.", 1, r"$50\cos10^\circ\approx49,24$."), (r"Đi hết dốc thì lên cao khoảng 8,7 m.", 1, r"$50\sin10^\circ\approx8,68$."), (r"Nếu độ cao giữ nguyên mà dốc nghiêng $5^\circ$ thì dốc dài khoảng 100 m.", 1, r"$\dfrac{8,68}{\sin5^\circ}\approx99,6$."), (r"Mọi đường đi thẳng trên mặt dốc đều tạo với mặt đất góc $10^\circ$.", 0, r"Chỉ hướng dốc nhất mới tạo góc $10^\circ$, đi chéo thì góc nhỏ hơn.")),
 ], sa=[
  S(r"Một máy bay cất cánh bay thẳng theo góc $15^\circ$ so với mặt đất. Khi bay được 10 km thì máy bay ở độ cao bao nhiêu kilômét (làm tròn đến hàng phần trăm)?", 2.59, r"$10\sin15^\circ\approx2,59$.", "km"),
  S(r"Cho hình chóp đều $S.ABC$ có cạnh đáy 3, cạnh bên 2. Góc giữa cạnh bên và mặt đáy bằng bao nhiêu độ?", 30, r"$OA=\sqrt3$, $\cos=\dfrac{\sqrt3}2$.", "độ"),
  S(r"Cho hình chóp $S.ABCD$ có đáy là hình chữ nhật, $SA\perp(ABCD)$, $AB=3$, $BC=4$, góc giữa $SC$ và đáy bằng $45^\circ$. Tính $SB^2$.", 34, r"$SA=AC=5$, $SB^2=25+9=34$."),
 ], es=[
  E(r"Một đường dây điện căng thẳng từ đỉnh cột $A$ cao 8 m đến đỉnh cột $B$ cao 5 m, hai chân cột cách nhau 40 m trên mặt đất phẳng.<br>a) Tính góc giữa dây điện và mặt đất (làm tròn đến độ).<br>b) Tính độ dài dây (làm tròn đến hàng phần trăm mét).", r"a) $\tan\alpha=\dfrac{8-5}{40}=0,075$ nên $\alpha\approx4^\circ$.<br>b) $\sqrt{40^2+3^2}\approx40,11$ (m)."),
  E(r"Một con diều được thả với dây căng thẳng dài 50 m, dây tạo với mặt đất phẳng góc $40^\circ$. Đầu dây được giữ sát mặt đất.<br>a) Tính độ dài hình chiếu vuông góc của dây diều trên mặt đất (làm tròn đến hàng phần mười).<br>b) Tính độ cao của diều so với mặt đất (làm tròn đến hàng phần mười).", r"a) $50\cos40^\circ\approx38,3$ (m).<br>b) $50\sin40^\circ\approx32,1$ (m)."),
  E(r"Cho hình chóp $S.ABC$ có các cạnh bên cùng tạo với đáy góc $60^\circ$, tam giác $ABC$ có $AB=6$, $BC=8$, $CA=10$. Tính chiều cao của hình chóp.", r"Gọi $H$ là hình chiếu của $S$. Ba góc bằng nhau nên $HA=HB=HC$, $H$ là tâm đường tròn ngoại tiếp.<br>Tam giác $ABC$ vuông tại $B$ nên $H$ là trung điểm $AC$, $HA=5$.<br>$SH=5\tan60^\circ=5\sqrt3$."),
 ]),
]
