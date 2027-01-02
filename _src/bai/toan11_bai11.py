# Toan 11 (KNTT, tap 1) - Bai 11. Hai duong thang song song: phieu hoc tap + bai tap
from t11 import *
from hinh11 import *
KEY = "toan11-bai11"
BH, HT = chopt(), chopt(day="ht")
LP = hop()
TB = chopt(them=dict(M=(tg(.5, "S", "A"), "r"), N=(tg(.5, "S", "B"), "l")), dut="M-N")
PHIEU = [
 chon("vt", "Hoạt động 1. Vị trí tương đối của hai đường thẳng", r"Quan sát hình hộp chữ nhật $ABCD.A'B'C'D'$." + LP, r"""
  $AB$ và $BC$ => [[cắt nhau|song song|chéo nhau]]
  $AB$ và $C'D'$ => [[song song|cắt nhau|chéo nhau]]
  $AB$ và $CC'$ => [[chéo nhau|song song|cắt nhau]]
  a) Hai đường thẳng song song là hai đường thẳng [[đồng phẳng và không có điểm chung|không có điểm chung|không đồng phẳng]].
  b) Hai đường thẳng chéo nhau là hai đường thẳng [[không đồng phẳng|đồng phẳng và không có điểm chung|có một điểm chung]].""", phan=I),
 chon("tc", "Hoạt động 2. Tính chất của hai đường thẳng song song", r"Chọn nội dung đúng.", r"""
  a) Qua một điểm không thuộc đường thẳng $d$ có [[đúng một|vô số|hai]] đường thẳng song song với $d$.
  b) Hai đường thẳng phân biệt cùng song song với đường thẳng thứ ba thì [[song song với nhau|cắt nhau|chéo nhau]].
  c) Ba mặt phẳng đôi một cắt nhau theo ba giao tuyến phân biệt thì ba giao tuyến đó [[đồng quy hoặc đôi một song song|luôn song song|luôn đồng quy]]."""),
 chon("gt", "Hoạt động 3. Giao tuyến chứa hai đường thẳng song song", r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành." + BH, r"""
  a) $(SAB)$ chứa $AB$, $(SCD)$ chứa $CD$ và $AB$ [[song song với|cắt|chéo với]] $CD$.
  b) Hai mặt phẳng $(SAB)$, $(SCD)$ có điểm chung là [[S|A|O]].
  c) Vậy giao tuyến của chúng là đường thẳng qua $S$ và song song với [[AB và CD|AD và BC|AC]].
  d) Tương tự, giao tuyến của $(SAD)$ và $(SBC)$ là đường thẳng qua $S$ và song song với [[AD và BC|AB và CD|BD]]."""),
 viet("b1", "Bài 1. Chứng minh song song", r"Cho tứ diện $ABCD$; $M$, $N$, $P$, $Q$ là trung điểm của $AB$, $BC$, $CD$, $DA$. Chứng minh $MNPQ$ là hình bình hành.",
      r"$MN$ là đường trung bình của tam giác $ABC$: $MN$ // $AC$, $MN=\dfrac12AC$.<br>$PQ$ là đường trung bình của tam giác $ACD$: $PQ$ // $AC$, $PQ=\dfrac12AC$.<br>Vậy $MN$ // $PQ$, $MN=PQ$ nên $MNPQ$ là hình bình hành.", phan=II),
 viet("b2", "Bài 2. Tìm giao tuyến", r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành; $M$, $N$ là trung điểm của $SA$, $SB$." + TB + r"a) Chứng minh $MN$ // $CD$.<br>b) Tìm giao tuyến của $(MCD)$ và $(SAB)$.",
      r"a) $MN$ // $AB$ (đường trung bình) và $AB$ // $CD$ nên $MN$ // $CD$.<br>b) $M$ là điểm chung; $(MCD)\supset CD$, $(SAB)\supset AB$, $AB$ // $CD$ nên giao tuyến đi qua $M$ và song song với $AB$: chính là $MN$."),
 viet("vd", "Bài 3. Trong phòng học", r"Hãy chỉ ra trong phòng học của em:<br>a) hai đường thẳng song song; &nbsp; b) hai đường thẳng chéo nhau; &nbsp; c) ba mặt phẳng đôi một cắt nhau theo ba giao tuyến đồng quy.",
      r"Ví dụ: a) mép trên và mép dưới của bảng; b) mép trần phía trước lớp và đường góc tường phía sau lớp; c) hai bức tường kề nhau và sàn nhà, ba giao tuyến gặp nhau ở góc phòng.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Hai đường thẳng không có điểm chung thì", "song song hoặc chéo nhau", ["song song", "chéo nhau", "trùng nhau"], r"Cần biết thêm chúng có đồng phẳng không."),
  C(r"Hai đường thẳng chéo nhau thì", "không đồng phẳng", ["đồng phẳng", "có một điểm chung", "song song"], r"Định nghĩa."),
  C(r"Trong hình hộp chữ nhật sau, đường thẳng song song với $AA'$ là" + LP, "$CC'$", ["$BC$", "$A'B'$", "$C'D'$"], r"Các cạnh bên song song."),
  C(r"Trong hình hộp chữ nhật sau, đường thẳng chéo nhau với $AB$ là" + LP, "$DD'$", ["$CD$", "$A'B'$", "$BC$"], r"$AB$ và $DD'$ không đồng phẳng."),
  C(r"Cho tứ diện $ABCD$. Cặp đường thẳng nào chéo nhau?", "$AB$ và $CD$", ["$AB$ và $AC$", "$BC$ và $BD$", "$AD$ và $CD$"], r"Hai cạnh đối của tứ diện."),
  C(r"Nếu $a$ // $b$ và $b$ // $c$ ($a$ khác $c$) thì", "$a$ // $c$", ["$a$ cắt $c$", "$a$ và $c$ chéo nhau", "$a\\perp c$"], r"Tính chất bắc cầu."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành. Giao tuyến của $(SAD)$ và $(SBC)$ là đường thẳng qua $S$ và song song với" + BH, "$BC$", ["$AB$", "$CD$", "$BD$"], r"$AD$ // $BC$."),
  C(r"Cho tứ diện $ABCD$; $M$, $N$ là trung điểm $AB$, $AC$. Đường thẳng $MN$ song song với", "$BC$", ["$CD$", "$BD$", "$AD$"], r"Đường trung bình."),
  C(r"Cho tứ diện $ABCD$; $G$, $E$ là trọng tâm các tam giác $ABC$, $ABD$. Đường thẳng $GE$ song song với", "$CD$", ["$AB$", "$BC$", "$AD$"], r"$M$ là trung điểm $AB$: $\dfrac{MG}{MC}=\dfrac{ME}{MD}=\dfrac13$."),
  C(r"Qua một điểm $A$ không thuộc $d$ có bao nhiêu đường thẳng chéo nhau với $d$?", "Vô số", ["$1$", "$2$", "$0$"], r"Mọi đường qua $A$ không nằm trong mặt phẳng $(A,d)$."),
  C(r"Ba mặt phẳng đôi một cắt nhau theo ba giao tuyến phân biệt, hai trong số đó song song. Khi đó giao tuyến thứ ba", "song song với hai giao tuyến kia", ["cắt cả hai giao tuyến kia", "chéo với hai giao tuyến kia", "trùng với một trong hai"], r"Đồng quy hoặc đôi một song song."),
  C(r"Một hình hộp chữ nhật có bao nhiêu cạnh song song với cạnh $AB$ (không kể $AB$)?" + LP, "$3$", ["$4$", "$1$", "$2$"], r"$CD$, $A'B'$, $C'D'$."),
 ], tf=[
  F(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành; $M$, $N$ là trung điểm của $SA$, $SB$." + TB, (r"$MN$ // $AB$.", 1, r"Đường trung bình."), (r"$MN$ // $CD$.", 1, r"Cùng song song với $AB$."), (r"$MN$ và $SC$ cắt nhau.", 0, r"Chéo nhau."), (r"$MNCD$ là hình thang.", 1, r"$MN$ // $CD$, $MN=\dfrac12CD$.")),
  F(r"Xét các khẳng định về hai đường thẳng trong không gian.", (r"Hai đường thẳng cùng nằm trong một mặt phẳng và không cắt nhau, không trùng nhau thì song song.", 1, r"Định nghĩa."), (r"Hai đường thẳng nằm trong hai mặt phẳng phân biệt thì chéo nhau.", 0, r"Có thể song song hoặc cắt nhau."), (r"Hai đường thẳng song song xác định một mặt phẳng.", 1, r"Cách xác định mặt phẳng."), (r"Nếu $a$, $b$ chéo nhau thì không có mặt phẳng nào chứa cả $a$ và $b$.", 1, r"Định nghĩa chéo nhau.")),
 ], sa=[
  S(r"Một hình tứ diện có bao nhiêu cặp cạnh chéo nhau?", 3, r"Ba cặp cạnh đối."),
  S(r"Trong hình hộp chữ nhật $ABCD.A'B'C'D'$, có bao nhiêu cạnh chéo nhau với cạnh $AB$?", 4, r"$CC'$, $DD'$, $A'D'$, $B'C'$."),
  S(r"Cho tứ diện $ABCD$ có $CD=12$. $G$, $E$ là trọng tâm tam giác $ABC$ và $ABD$. Tính $GE$.", 4, r"$GE=\dfrac13CD$."),
 ], es=[
  E(r"Cho tứ diện $ABCD$; $M$, $N$, $P$, $Q$, $R$, $S$ là trung điểm của $AB$, $CD$, $BC$, $AD$, $AC$, $BD$. Chứng minh ba đoạn thẳng $MN$, $PQ$, $RS$ đồng quy tại trung điểm mỗi đoạn.", r"$MP$ // $AC$ // $QN$ và $MP=QN=\dfrac12AC$ nên $MPNQ$ là hình bình hành: $MN$, $PQ$ cắt nhau tại trung điểm $G$ mỗi đường.<br>Tương tự $MR$ // $BC$ // $SN$, $MR=SN$ nên $MRNS$ là hình bình hành: $RS$ cũng đi qua trung điểm $G$ của $MN$."),
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình thang với $AD$ // $BC$." + HT + r"Tìm giao tuyến của $(SAD)$ và $(SBC)$; của $(SAB)$ và $(SCD)$.", r"$(SAD)\cap(SBC)$ là đường thẳng qua $S$, song song với $AD$ và $BC$.<br>Gọi $E=AB\cap CD$ thì $(SAB)\cap(SCD)=SE$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành, $M$ là trung điểm $SD$. Mặt phẳng $(ABM)$ cắt $SC$ tại $N$. Khi đó", "$N$ là trung điểm $SC$", ["$SN=\\dfrac13SC$", "$SN=\\dfrac23SC$", "$N$ trùng $C$"], r"Giao tuyến qua $M$ song song với $CD$."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành, $M$ là trung điểm $SD$. Mặt phẳng $(ABM)$ cắt $SC$ tại $N$. Tứ giác $ABNM$ là", "hình thang", ["hình bình hành", "hình thoi", "hình chữ nhật"], r"$MN$ // $AB$, $MN=\dfrac12AB$."),
  C(r"Cho tứ diện $ABCD$; $M$, $N$ là trung điểm $BC$, $BD$; $P$ thuộc $AD$. Giao tuyến của $(MNP)$ và $(ACD)$ là đường thẳng qua $P$ và song song với", "$CD$", ["$BC$", "$AC$", "$BD$"], r"$MN$ // $CD$."),
  C(r"Cho tứ diện $ABCD$; $M$, $N$, $P$, $Q$ là trung điểm của $AB$, $BC$, $CD$, $DA$. $MNPQ$ là hình thoi khi", "$AC=BD$", [r"$AC\perp BD$", "$AB=CD$", "$AD=BC$"], r"$MN=\dfrac12AC$, $NP=\dfrac12BD$."),
  C(r"Hai đường thẳng $a$, $b$ chéo nhau. Lấy $A$, $B$ thuộc $a$ và $C$, $D$ thuộc $b$ (phân biệt). Khẳng định nào đúng?", "$AC$ và $BD$ chéo nhau", ["$AC$ và $BD$ cắt nhau", "$AC$ // $BD$", "$AC$ và $BD$ trùng nhau"], r"Nếu $AC$, $BD$ đồng phẳng thì $a$, $b$ đồng phẳng, vô lí."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình thang, $AB$ // $CD$, $AB=3CD$. $M$ thuộc $SA$, $N$ thuộc $SB$ sao cho $MN$ // $AB$. $MNCD$ là hình bình hành khi", "$SM=\\dfrac13SA$", ["$SM=\\dfrac23SA$", "$SM=\\dfrac12SA$", "$SM=\\dfrac14SA$"], r"$MN=CD=\dfrac13AB$."),
  C(r"Cho hình hộp chữ nhật $ABCD.A'B'C'D'$. Tứ giác $ABC'D'$ là", "hình bình hành", ["hình thang có đáy không bằng nhau", "tứ giác không phẳng", "hình thoi"], r"$AB$ // $C'D'$ và $AB=C'D'$."),
  C(r"Cho hình hộp chữ nhật $ABCD.A'B'C'D'$. Hai đường thẳng $AC$ và $B'D'$" + LP, "chéo nhau", ["song song", "cắt nhau", "trùng nhau"], r"$AC$ // $A'C'$, $A'C'$ cắt $B'D'$; chúng nằm ở hai mặt đáy, không đồng phẳng."),
 ], tf=[
  F(r"Cho hình chóp $S.ABCD$ có đáy là hình thang, $AD$ // $BC$, $AD=2BC$; $M$, $N$ là trung điểm $SA$, $SD$." + chopt(day="ht", them=dict(M=(tg(.5, "S", "A"), "l"), N=(tg(.5, "S", "D"), "r")), lien="N-C", dut="M-N M-B"), (r"$MN$ // $BC$.", 1, r"Cùng song song với $AD$."), (r"$MNCB$ là hình bình hành.", 1, r"$MN=\dfrac12AD=BC$."), (r"$MB$ và $NC$ chéo nhau.", 0, r"$MB$ // $NC$."), (r"$(SAD)\cap(SBC)$ là đường thẳng qua $S$ song song với $MN$.", 1, r"$AD$ // $BC$ // $MN$.")),
  F(r"Cho tứ diện $ABCD$; $G$ là trọng tâm tam giác $BCD$, $M$ là trung điểm $AB$, $N$ là trung điểm $CD$.", (r"$MN$ và $AG$ cắt nhau.", 1, r"Cùng nằm trong $(ABN)$, cắt tại trọng tâm tứ diện."), (r"$MG$ và $AC$ cắt nhau.", 0, r"Chéo nhau."), (r"$B$, $G$, $N$ thẳng hàng.", 1, r"$BN$ là trung tuyến."), (r"$MG$ // $AN$.", 0, r"$\dfrac{BM}{BA}=\dfrac12\ne\dfrac{BG}{BN}=\dfrac23$.")),
 ], sa=[
  S(r"Cho tứ diện $ABCD$ có $AC=10$, $BD=8$. Tính chu vi hình bình hành tạo bởi trung điểm của $AB$, $BC$, $CD$, $DA$.", 18, r"$2(5+4)$."),
  S(r"Cho hình chóp $S.ABCD$ đáy là hình bình hành, $AB=12$. Điểm $M\in SA$ với $SM=\dfrac13SA$. Mặt phẳng $(MCD)$ cắt $SB$ tại $N$. Tính $MN$.", 4, r"$MN$ // $AB$, $MN=\dfrac13AB$."),
  S(r"Cho tứ diện đều $ABCD$ cạnh 6. Các điểm $M$, $N$, $P$, $Q$ lần lượt thuộc các cạnh $BC$, $AC$, $AD$, $BD$ sao cho $BM=\dfrac13BC$, $MN$ // $AB$, $NP$ // $CD$, $PQ$ // $AB$. Tính chu vi tứ giác $MNPQ$.", 12, r"$\dfrac{MN}{AB}=\dfrac{CM}{CB}=\dfrac23$ nên $MN=4$. $\dfrac{NP}{CD}=\dfrac{AN}{AC}=\dfrac{BM}{BC}=\dfrac13$ nên $NP=2$. $MNPQ$ là hình bình hành, chu vi $2(4+2)=12$."),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành; $I$, $K$ là trọng tâm tam giác $SAB$ và $SAD$. Chứng minh $IK$ // $BD$.", r"Gọi $E$, $F$ là trung điểm của $AB$, $AD$. $\dfrac{SI}{SE}=\dfrac{SK}{SF}=\dfrac23$ nên $IK$ // $EF$.<br>$EF$ là đường trung bình của tam giác $ABD$: $EF$ // $BD$. Vậy $IK$ // $BD$."),
  E(r"Cho tứ diện $ABCD$; $M$, $N$ là trung điểm $AC$, $BC$; $K$ thuộc cạnh $BD$ với $KD<KB$. Tìm giao tuyến của $(MNK)$ và $(ABD)$; giao điểm của $AD$ và $(MNK)$.", r"$MN$ // $AB$, $K$ là điểm chung của $(MNK)$ và $(ABD)$ nên giao tuyến là đường thẳng qua $K$, song song với $AB$.<br>Đường thẳng này cắt $AD$ tại $H$ với $KH$ // $AB$; $H$ là giao điểm của $AD$ và $(MNK)$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
  C(r"Một cây cầu vượt thẳng bắc ngang phía trên một con đường thẳng (không song song với đường). Coi hai tuyến đường là hai đường thẳng, chúng", "chéo nhau", ["cắt nhau", "song song", "trùng nhau"], r"Không cùng nằm trên một mặt phẳng."),
  C(r"Một tấm bìa hình chữ nhật $ABCD$ được gấp theo đường $MN$ song song với $AB$ rồi dựng đứng trên bàn. Khi đó $AB$ và $CD$", "song song với nhau", ["cắt nhau", "chéo nhau", "vuông góc với nhau"], r"Cùng song song với $MN$."),
  C(r"Cho hình chóp $S.ABCD$ đáy là hình bình hành; $G$ là trọng tâm tam giác $SAB$. Mặt phẳng $(GCD)$ cắt $SA$ tại $M$. Tỉ số $\dfrac{SM}{SA}$ bằng", r"$\dfrac23$", [r"$\dfrac13$", r"$\dfrac12$", r"$\dfrac34$"], r"Giao tuyến qua $G$ song song với $AB$."),
 ], tf=[
  F(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành tâm $O$; $M$, $N$, $P$ là trung điểm của $SB$, $SD$, $OC$.", (r"$MN$ // $BD$.", 1, r"Đường trung bình của tam giác $SBD$."), (r"Giao tuyến của $(MNP)$ và $(ABCD)$ đi qua $P$ và song song với $BD$.", 1, r"$MN$ // $BD$."), (r"Giao tuyến này cắt $BC$ tại trung điểm của $BC$.", 1, r"Đi qua trung điểm $OC$, song song với $OB$."), (r"$MN$ và $AC$ cắt nhau.", 0, r"Chéo nhau.")),
 ], sa=[
  S(r"Cho tứ diện $ABCD$ có $AB=6$, $CD=9$. Các điểm $M$, $N$, $P$, $Q$ lần lượt thuộc các cạnh $AC$, $BC$, $BD$, $AD$ sao cho $MN$ // $AB$, $NP$ // $CD$ và $MNPQ$ là hình thoi. Tính cạnh của hình thoi.", 3.6, r"Gọi cạnh là $x$: $\dfrac x6=\dfrac{MN}{AB}=\dfrac{CN}{CB}$, $\dfrac x9=\dfrac{NP}{CD}=\dfrac{BN}{BC}$. Cộng lại: $\dfrac x6+\dfrac x9=1\iff x=\dfrac{18}5$."),
  S(r"Cho hình chóp $S.ABCD$ đáy là hình thang, $AD$ // $BC$, $AD=12$, $BC=8$. $I$, $J$ là trọng tâm tam giác $SAD$, $SBC$. Mặt phẳng $(ADJ)$ cắt $SB$, $SC$ tại $M$, $N$. Tính $MN$ (làm tròn đến hàng phần mười).", 5.3, r"$MN$ qua $J$, song song với $BC$: $MN=\dfrac23\cdot8$."),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ đáy là hình bình hành; $M$ thuộc cạnh $SA$ ($M$ khác $S$, $A$), mặt phẳng $(MBC)$ cắt $SD$ tại $N$.<br>a) Chứng minh $MN$ // $AD$.<br>b) $BM$ cắt $CN$ tại $I$. Chứng minh $SI$ // $AB$.", r"a) $(MBC)\cap(SAD)=MN$; $BC$ // $AD$ nên $MN$ // $AD$.<br>b) $I\in BM\subset(SAB)$, $I\in CN\subset(SCD)$ nên $SI=(SAB)\cap(SCD)$. Vì $AB$ // $CD$ nên $SI$ // $AB$."),
 ]),
]
