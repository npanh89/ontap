# Toan 11 (KNTT, tap 2) - Bai 22. Hai duong thang vuong goc: phieu hoc tap + bai tap
from t11 import *
from hinh11 import *
KEY = "toan11-bai22"
LP = hop(); LPC = hop(dut="A'-C' A-C")
TD = chop3(False, dict(M=(tg(.5, "A", "B"), "bl"), N=(tg(.5, "C", "D"), "tr"), P=(tg(.5, "A", "C"), "t")), lien="", dut="M-N M-P P-N", dinh="ABCD")
S1 = chop4(); S3 = chop3()
PHIEU = [
 chon("goc", "Hoạt động 1. Góc giữa hai đường thẳng", r"Góc giữa hai đường thẳng $a$ và $b$ trong không gian là góc giữa hai đường thẳng $a'$, $b'$ cùng đi qua một điểm và lần lượt song song (hoặc trùng) với $a$, $b$. Quan sát hình lập phương $ABCD.A'B'C'D'$." + LP, r"""
  a) Để tìm góc giữa $AB$ và $B'C'$, ta thấy $B'C'$ song song với [[BC|AB|CC']] nên góc cần tìm bằng góc giữa $AB$ và $BC$, tức là [[90°|45°|60°]].
  b) Góc giữa $AC$ và $B'C'$ bằng góc giữa $AC$ và $BC$, tức là [[45°|90°|30°]].
  c) Góc giữa $AB$ và $C'D'$ là [[0°|90°|180°]] vì hai đường thẳng này song song.
  d) Góc giữa hai đường thẳng luôn nằm trong đoạn [[[0°; 90°]|[0°; 180°]|[90°; 180°]]].""", phan=I),
 chon("vg", "Hoạt động 2. Hai đường thẳng vuông góc", r"Hai đường thẳng $a$, $b$ gọi là vuông góc với nhau, kí hiệu $a\perp b$, nếu góc giữa chúng bằng $90^\circ$. Xét hình lập phương ở Hoạt động 1.", r"""
  a) $AA'$ và $BC$ [[vuông góc với nhau|song song với nhau|tạo với nhau góc 45°]] vì $BC\mathrel{/\!/} AD$ và $AA'\perp AD$.
  b) Hai đường thẳng $AA'$ và $BC$ [[không cắt nhau|cắt nhau]]. Vậy hai đường thẳng vuông góc [[có thể cắt nhau hoặc chéo nhau|luôn cắt nhau|luôn chéo nhau]].
  c) Nếu $a\mathrel{/\!/} b$ và $c\perp a$ thì [[c ⊥ b|c // b|c trùng b]].
  d) Trong không gian, hai đường thẳng cùng vuông góc với đường thẳng thứ ba thì [[không nhất thiết song song|luôn song song|luôn cắt nhau]].""", ghi=r"Ví dụ cho ý d): trong hình lập phương, $AB$ và $AD$ cùng vuông góc với $AA'$ nhưng chúng cắt nhau."),
 chon("vd", "Hoạt động 3. Tính góc theo ba bước", r"Cho tứ diện đều $ABCD$ cạnh $a$. Gọi $M$, $P$, $N$ lần lượt là trung điểm của $AB$, $AC$, $CD$. Tính góc giữa $BC$ và $AD$." + TD, r"""
  Bước 1. Vì $MP$ là đường trung bình của tam giác $ABC$ nên $MP\mathrel{/\!/}$ [[BC|AD|CD]] và $MP=$ [[a/2|a|2a]].
  Bước 2. Vì $PN$ là đường trung bình của tam giác $ACD$ nên $PN\mathrel{/\!/}$ [[AD|BC|AC]] và $PN=$ [[a/2|a|2a]].
  Bước 3. $MN^2=CM^2-CN^2=\dfrac{3a^2}4-\dfrac{a^2}4=\dfrac{a^2}2=MP^2+PN^2$ nên tam giác $MPN$ [[vuông tại P|đều|vuông tại M]].
  Vậy góc giữa $BC$ và $AD$ bằng [[90°|60°|45°]]."""),
 viet("b1", "Bài 1. Hình lập phương", r"Cho hình lập phương $ABCD.A'B'C'D'$. Tính góc giữa các cặp đường thẳng:<br>a) $AB$ và $DD'$; &nbsp; b) $AC$ và $A'B'$; &nbsp; c) $A'B$ và $B'C$." + LP,
      r"a) $DD'\mathrel{/\!/} AA'$, $AA'\perp AB$ nên góc bằng $90^\circ$.<br>b) $A'B'\mathrel{/\!/} AB$ nên góc bằng $\widehat{BAC}=45^\circ$.<br>c) $B'C\mathrel{/\!/} A'D$. Tam giác $A'BD$ có ba cạnh là ba đường chéo của ba mặt nên là tam giác đều. Góc bằng $\widehat{BA'D}=60^\circ$.", phan=II),
 viet("b2", "Bài 2. Hình chóp", r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật, $SA=a$, $AB=a$, $SA\perp AB$. Tính góc giữa $SB$ và $CD$." + S1,
      r"$CD\mathrel{/\!/} AB$ nên góc giữa $SB$ và $CD$ bằng góc giữa $SB$ và $AB$.<br>Tam giác $SAB$ vuông cân tại $A$ nên $\widehat{SBA}=45^\circ$. Vậy góc cần tìm bằng $45^\circ$."),
 viet("vd1", "Bài 3. Quan sát thực tế", r"Trong lớp học, mép trên của bảng là đường thẳng nằm ngang, đường giao nhau của hai bức tường là đường thẳng đứng.<br>a) Hai đường thẳng này có vuông góc với nhau không? Chúng có cắt nhau không?<br>b) Em tìm thêm hai cặp đường thẳng vuông góc mà không cắt nhau trong lớp học.",
      r"a) Hai đường thẳng vuông góc với nhau. Chúng thường không cắt nhau vì bảng không kéo tới góc tường.<br>b) Ví dụ: cạnh bàn và chân đèn treo thẳng đứng; mép cửa sổ nằm ngang và cạnh đứng của cửa ra vào ở bức tường khác.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Góc giữa hai đường thẳng trong không gian có số đo lớn nhất là", r"$90^\circ$", [r"$180^\circ$", r"$60^\circ$", r"$45^\circ$"], r"Góc giữa hai đường thẳng từ $0^\circ$ đến $90^\circ$."),
  C(r"Hai đường thẳng song song thì góc giữa chúng bằng", r"$0^\circ$", [r"$90^\circ$", r"$180^\circ$", r"$45^\circ$"], r"Theo quy ước, góc giữa hai đường thẳng song song hoặc trùng nhau bằng $0^\circ$."),
  C(r"Cho $a\mathrel{/\!/} b$ và $c\perp a$. Khẳng định nào đúng?", r"$c\perp b$", [r"$c\mathrel{/\!/} b$", r"$c$ cắt $b$", r"$c$ và $b$ tạo với nhau góc $45^\circ$"], r"Góc giữa $c$ và $b$ bằng góc giữa $c$ và $a$."),
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$. Góc giữa $AB$ và $CC'$ bằng" + LP, r"$90^\circ$", [r"$0^\circ$", r"$45^\circ$", r"$60^\circ$"], r"$CC'\mathrel{/\!/} BB'$ và $BB'\perp AB$."),
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$. Góc giữa $BD$ và $B'C'$ bằng", r"$45^\circ$", [r"$90^\circ$", r"$60^\circ$", r"$30^\circ$"], r"$B'C'\mathrel{/\!/} BC$, $\widehat{CBD}=45^\circ$."),
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$. Góc giữa $AC$ và $B'D'$ bằng", r"$90^\circ$", [r"$45^\circ$", r"$60^\circ$", r"$0^\circ$"], r"$B'D'\mathrel{/\!/} BD$ và $AC\perp BD$."),
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$. Đường thẳng nào <b>không</b> vuông góc với $AA'$?", "$A'C$", ["$BC$", "$B'D'$", "$CD$"], r"$A'C$ cắt $AA'$ tại $A'$ và góc $\widehat{AA'C}<90^\circ$. Ba đường còn lại đều vuông góc với $AA'$."),
  C(r"Trong không gian, khẳng định nào sau đây đúng?", "Hai đường thẳng vuông góc có thể chéo nhau", ["Hai đường thẳng vuông góc luôn cắt nhau", "Hai đường thẳng cùng vuông góc với đường thẳng thứ ba thì song song", "Hai đường thẳng vuông góc thì luôn chéo nhau"], r"Trong hình lập phương, $AA'$ và $BC$ vuông góc và chéo nhau."),
  C(r"Cho tứ diện $ABCD$ có $M$, $N$ lần lượt là trung điểm của $AB$, $AC$. Góc giữa $MN$ và $CD$ bằng góc nào?", r"Góc giữa $BC$ và $CD$", [r"Góc giữa $AC$ và $CD$", r"Góc giữa $AB$ và $CD$", r"Góc giữa $AD$ và $CD$"], r"$MN\mathrel{/\!/} BC$ (đường trung bình)."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành. Góc giữa $SA$ và $CD$ bằng góc giữa" + S1, "$SA$ và $AB$", ["$SA$ và $AC$", "$SA$ và $AD$", "$SC$ và $CD$"], r"$CD\mathrel{/\!/} AB$."),
  C(r"Cho tam giác $ABC$ đều và $d$ là đường thẳng song song với $AB$. Góc giữa $d$ và $AC$ bằng", r"$60^\circ$", [r"$120^\circ$", r"$30^\circ$", r"$90^\circ$"], r"Bằng góc giữa $AB$ và $AC$."),
  C(r"Nếu hai đường thẳng cắt nhau tạo thành góc $130^\circ$ thì góc giữa hai đường thẳng đó là", r"$50^\circ$", [r"$130^\circ$", r"$40^\circ$", r"$90^\circ$"], r"Lấy góc không tù: $180^\circ-130^\circ=50^\circ$."),
 ], tf=[
  F(r"Cho hình lập phương $ABCD.A'B'C'D'$." + LP, (r"$AD\perp CC'$.", 1, r"$CC'\mathrel{/\!/} DD'$, $DD'\perp AD$."), (r"$A'D'$ và $BC$ vuông góc với nhau.", 0, r"$A'D'\mathrel{/\!/} BC$ nên góc bằng $0^\circ$."), (r"Góc giữa $A'B$ và $CD$ bằng $45^\circ$.", 1, r"$CD\mathrel{/\!/} AB$, $\widehat{A'BA}=45^\circ$."), (r"Góc giữa $AB'$ và $CD'$ bằng $0^\circ$.", 0, r"$CD'\mathrel{/\!/} A'B$, mà $A'B\perp AB'$ (hai đường chéo của hình vuông) nên góc bằng $90^\circ$.")),
  F(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông và $SA\perp AB$, $SA\perp AD$.", (r"$SA\perp CD$.", 1, r"$CD\mathrel{/\!/} AB$."), (r"$SA\perp BC$.", 1, r"$BC\mathrel{/\!/} AD$."), (r"$SB\perp CD$.", 0, r"$CD\mathrel{/\!/} AB$ mà góc $\widehat{SBA}$ nhọn."), (r"$AC\perp BD$.", 1, r"Hai đường chéo của hình vuông.")),
 ], sa=[
  S(r"Cho hình lập phương $ABCD.A'B'C'D'$. Góc giữa $A'C'$ và $AD$ bằng bao nhiêu độ?", 45, r"$A'C'\mathrel{/\!/} AC$, $\widehat{CAD}=45^\circ$.", "độ"),
  S(r"Cho hình lập phương $ABCD.A'B'C'D'$. Góc giữa $AD'$ và $A'B'$ bằng bao nhiêu độ?", 90, r"$A'B'\mathrel{/\!/} AB$. Tam giác $ABD'$ có $AB=a$, $AD'=a\sqrt2$, $BD'=a\sqrt3$ nên vuông tại $A$.", "độ"),
  S(r"Hình lập phương có bao nhiêu cạnh vuông góc với cạnh $AB$?", 8, r"Mỗi phương của $AD$ và $AA'$ có 4 cạnh: $4+4=8$."),
 ], es=[
  E(r"Cho hình hộp $ABCD.A'B'C'D'$ có các mặt là hình thoi, $\widehat{BAD}=60^\circ$. Tính góc giữa: a) $AB$ và $B'C'$; b) $AC$ và $B'D'$.", r"a) $B'C'\mathrel{/\!/} AD$ nên góc bằng góc giữa $AB$ và $AD$, bằng $60^\circ$.<br>b) $B'D'\mathrel{/\!/} BD$. $ABCD$ là hình thoi nên $AC\perp BD$. Góc bằng $90^\circ$."),
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình chữ nhật, $SA\perp AD$, $SA=a\sqrt3$, $AD=a$. Tính góc giữa $SD$ và $BC$." + S1, r"$BC\mathrel{/\!/} AD$ nên góc bằng $\widehat{SDA}$.<br>$\tan\widehat{SDA}=\dfrac{SA}{AD}=\sqrt3$ nên góc bằng $60^\circ$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$. Góc giữa $A'C'$ và $B'C$ bằng" + LP, r"$60^\circ$", [r"$90^\circ$", r"$45^\circ$", r"$30^\circ$"], r"$A'C'\mathrel{/\!/} AC$. Tam giác $ACB'$ đều nên góc bằng $60^\circ$."),
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$. Góc giữa $AC$ và $D'B'$, góc giữa $AB'$ và $BC'$ lần lượt là", r"$90^\circ$ và $60^\circ$", [r"$90^\circ$ và $45^\circ$", r"$45^\circ$ và $60^\circ$", r"$60^\circ$ và $90^\circ$"], r"$AC\perp BD$; $BC'\mathrel{/\!/} AD'$ và tam giác $AB'D'$ đều."),
  C(r"Cho tứ diện đều $ABCD$. Góc giữa $AB$ và $CD$ bằng", r"$90^\circ$", [r"$60^\circ$", r"$45^\circ$", r"$30^\circ$"], r"Trong tứ diện đều, hai cạnh đối vuông góc với nhau."),
  C(r"Cho hình chóp $S.ABC$ có $SA=SB=SC=a$ và $SA$, $SB$, $SC$ đôi một vuông góc. Góc giữa $SA$ và $BC$ bằng", r"$90^\circ$", [r"$60^\circ$", r"$45^\circ$", r"$0^\circ$"], r"Lấy $M$, $N$, $P$ là trung điểm $SB$, $AB$, $AC$: $MN\mathrel{/\!/} SA$, $NP\mathrel{/\!/} BC$. Tính được $MN=\dfrac a2$, $NP=\dfrac{a\sqrt2}2$, $MP=\dfrac{a\sqrt3}2$ nên góc $\widehat{MNP}=90^\circ$."),
  C(r"Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB=a$, $AA'=a\sqrt3$. Góc giữa $A'B$ và $CD$ bằng", r"$60^\circ$", [r"$30^\circ$", r"$45^\circ$", r"$90^\circ$"], r"$CD\mathrel{/\!/} AB$; $\tan\widehat{A'BA}=\sqrt3$."),
  C(r"Cho tứ diện $ABCD$ có $AB=CD=2a$. Gọi $M$, $N$ là trung điểm của $BC$, $AD$, biết $MN=a\sqrt3$. Góc giữa $AB$ và $CD$ bằng", r"$60^\circ$", [r"$120^\circ$", r"$30^\circ$", r"$90^\circ$"], r"Gọi $P$ là trung điểm $AC$: $PM=PN=a$. $\cos\widehat{MPN}=\dfrac{a^2+a^2-3a^2}{2a^2}=-\dfrac12$ nên $\widehat{MPN}=120^\circ$, góc giữa hai đường thẳng là $60^\circ$."),
  C(r"Cho hình chóp $S.ABCD$ có tất cả các cạnh bằng $a$. Góc giữa $SA$ và $CD$ bằng" + chop4(False), r"$60^\circ$", [r"$90^\circ$", r"$45^\circ$", r"$30^\circ$"], r"$CD\mathrel{/\!/} AB$, tam giác $SAB$ đều."),
  C(r"Với hình chóp $S.ABCD$ có tất cả các cạnh bằng $a$, góc giữa $SA$ và $SC$ bằng", r"$90^\circ$", [r"$60^\circ$", r"$45^\circ$", r"$120^\circ$"], r"$AC=a\sqrt2$, $SA^2+SC^2=2a^2=AC^2$ nên tam giác $SAC$ vuông tại $S$."),
 ], tf=[
  F(r"Cho tứ diện đều $ABCD$ cạnh $a$, $M$ là trung điểm $BC$.", (r"$BC\perp AM$.", 1, r"$AM$ là trung tuyến của tam giác đều."), (r"Góc giữa $AB$ và $AC$ bằng $60^\circ$.", 1, r"Tam giác $ABC$ đều."), (r"Góc giữa $AM$ và $CD$ bằng $90^\circ$.", 0, r"Gọi $E$ là trung điểm $BD$: $ME\mathrel{/\!/} CD$, $AM=AE=\dfrac{a\sqrt3}2$, $ME=\dfrac a2$, $\cos\widehat{AME}=\dfrac{ME}{2AM}=\dfrac{\sqrt3}6\ne0$."), (r"$AD\perp BC$.", 1, r"Hai cạnh đối của tứ diện đều vuông góc.")),
  F(r"Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB=3$, $AD=4$, $AA'=5$." + LP, (r"$AB\perp DD'$.", 1, r"$DD'\mathrel{/\!/} AA'$."), (r"Góc giữa $AC$ và $A'B'$ có côsin bằng $\dfrac35$.", 1, r"$\cos\widehat{BAC}=\dfrac{AB}{AC}=\dfrac35$."), (r"Góc giữa $A'C$ và $AA'$ bằng $45^\circ$.", 1, r"$AC=5=AA'$, tam giác $A'AC$ vuông cân tại $A$."), (r"$AC\perp B'D'$.", 0, r"$ABCD$ không là hình vuông nên $AC$, $BD$ không vuông góc.")),
 ], sa=[
  S(r"Cho tứ diện $ABCD$ có $AB=6$, $CD=8$. Gọi $M$, $N$ lần lượt là trung điểm của $BC$, $AD$. Biết $AB\perp CD$, tính $MN$.", 5, r"Gọi $P$ là trung điểm $AC$: $PM=3$, $PN=4$, $\widehat{MPN}=90^\circ$ nên $MN=5$."),
  S(r"Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB=AD=1$, $AA'=2$. Tính côsin của góc giữa $A'B$ và $B'C$.", 0.8, r"$B'C\mathrel{/\!/} A'D$. $A'B=A'D=\sqrt5$, $BD=\sqrt2$. $\cos=\dfrac{5+5-2}{2\cdot5}=0,8$."),
  S(r"Cho hình chóp $S.ABCD$ có đáy là hình thoi, $SA=AB$ và $SA\perp BC$. Góc giữa $SD$ và $BC$ bằng bao nhiêu độ?", 45, r"$BC\mathrel{/\!/} AD$ nên $SA\perp AD$; $SA=AD$ nên $\widehat{SDA}=45^\circ$.", "độ"),
 ], es=[
  E(r"Cho hình chóp $S.ABC$ có $SA=SB=SC=AB=AC=a$, $BC=a\sqrt2$. Tính góc giữa $SC$ và $AB$.", r"Gọi $M$, $N$, $P$ là trung điểm của $SA$, $SB$, $AC$: $MN\mathrel{/\!/} AB$, $MP\mathrel{/\!/} SC$, $MN=MP=\dfrac a2$.<br>Tam giác $SAC$ đều nên $SP=\dfrac{a\sqrt3}2$. Tam giác $ABC$ vuông tại $A$ ($AB^2+AC^2=BC^2$) nên $BP^2=a^2+\dfrac{a^2}4=\dfrac{5a^2}4$.<br>$PN$ là trung tuyến của tam giác $SPB$: $PN^2=\dfrac{SP^2+BP^2}2-\dfrac{SB^2}4=a^2-\dfrac{a^2}4=\dfrac{3a^2}4$.<br>$\cos\widehat{NMP}=\dfrac{\frac{a^2}4+\frac{a^2}4-\frac{3a^2}4}{2\cdot\frac{a^2}4}=-\dfrac12$, suy ra góc giữa $SC$ và $AB$ bằng $60^\circ$."),
  E(r"Cho tứ diện $ABCD$ có $AB=AC=AD$ và $\widehat{BAC}=\widehat{BAD}=60^\circ$. Gọi $M$ là trung điểm $CD$. Chứng minh $CD\perp AM$ và $CD\perp BM$.", r"Tam giác $ABC$, $ABD$ đều nên $BC=BD=AB$.<br>Tam giác $ACD$ cân tại $A$, $AM$ là trung tuyến nên $AM\perp CD$.<br>Tam giác $BCD$ cân tại $B$, $BM$ là trung tuyến nên $BM\perp CD$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
  C(r"Cho tứ diện $OABC$ có $OA$, $OB$, $OC$ đôi một vuông góc và bằng nhau. Gọi $M$ là trung điểm $BC$. Góc giữa $OM$ và $AB$ bằng", r"$60^\circ$", [r"$45^\circ$", r"$90^\circ$", r"$30^\circ$"], r"Gọi $N$ là trung điểm $AC$: $MN\mathrel{/\!/} AB$. $OM=ON=MN=\dfrac{OA\sqrt2}2$ nên tam giác $OMN$ đều."),
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$ có $M$, $N$ là trung điểm của $AB$, $AD$. Góc giữa $MN$ và $A'C'$ bằng", r"$90^\circ$", [r"$45^\circ$", r"$60^\circ$", r"$0^\circ$"], r"$MN\mathrel{/\!/} BD$, $A'C'\mathrel{/\!/} AC$, $AC\perp BD$."),
  C(r"Cho hình lăng trụ $ABC.A'B'C'$ có đáy là tam giác đều, các mặt bên là hình vuông. Góc giữa $AB$ và $B'C'$ bằng" + tru3(dut="", lien=""), r"$60^\circ$", [r"$90^\circ$", r"$45^\circ$", r"$30^\circ$"], r"$B'C'\mathrel{/\!/} BC$, $\widehat{ABC}=60^\circ$."),
  C(r"Một cột cờ vuông góc với mọi đường thẳng kẻ trên sân phẳng qua chân cột. Góc giữa cột cờ và đường biên của sân (không đi qua chân cột) bằng", r"$90^\circ$", [r"$0^\circ$", r"$45^\circ$", "Không xác định được"], r"Kẻ qua chân cột đường thẳng song song với đường biên, đường này vuông góc với cột."),
 ], tf=[
  F(r"Kim tự tháp có dạng hình chóp $S.ABCD$, đáy là hình vuông cạnh 230 m, các cạnh bên bằng nhau và bằng 219 m." + chop4(False), (r"Góc giữa $SA$ và $CD$ bằng góc $\widehat{SAB}$.", 1, r"$CD\mathrel{/\!/} AB$ và $\widehat{SAB}$ nhọn."), (r"$\cos\widehat{SAB}=\dfrac{115}{219}$.", 1, r"Tam giác $SAB$ cân tại $S$: $\cos\widehat{SAB}=\dfrac{AB/2}{SA}$."), (r"Góc giữa $SA$ và $CD$ xấp xỉ $32^\circ$.", 0, r"$\cos^{-1}\dfrac{115}{219}\approx58^\circ$."), (r"$SO\perp AC$ và $SO\perp BD$.", 1, r"Tam giác $SAC$, $SBD$ cân tại $S$, $SO$ là trung tuyến.")),
 ], sa=[
  S(r"Cho tứ diện $ABCD$ có $AB=CD=4$. Gọi $M$, $N$ là trung điểm $BC$, $AD$ và $MN=2$. Góc giữa $AB$ và $CD$ bằng bao nhiêu độ?", 60, r"$PM=PN=2=MN$ ($P$ là trung điểm $AC$) nên tam giác $MPN$ đều.", "độ"),
  S(r"Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB=2$, $AD=2$, $AA'=1$. Góc giữa $AC$ và $A'B'$ bằng bao nhiêu độ?", 45, r"Đáy là hình vuông, $A'B'\mathrel{/\!/} AB$.", "độ"),
  S(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh 2, $SA=2$, $SA\perp AB$, $SA\perp AD$. Gọi $M$ là trung điểm $SB$. Góc giữa $AM$ và $SC$ bằng bao nhiêu độ?" + chop4(them=dict(M=(tg(.5, "S", "B"), "l")), dut="A-M"), 90, r"$BC\perp AB$, $BC\perp SA$. Gọi $E$ là trung điểm $BC$: $ME\mathrel{/\!/} SC$, $ME=\dfrac{SC}2=\sqrt3$, $AM=\sqrt2$, $AE=\sqrt5$. $AM^2+ME^2=5=AE^2$ nên $\widehat{AME}=90^\circ$.", "độ"),
 ], es=[
  E(r"Cho tứ diện $ABCD$ có $AB\perp CD$. Gọi $M$, $N$, $P$, $Q$ lần lượt là trung điểm của $AC$, $BC$, $BD$, $AD$.<br>a) Chứng minh $MNPQ$ là hình chữ nhật.<br>b) Cho $AB=6$ cm, $CD=10$ cm. Tính diện tích $MNPQ$.", r"a) $MN\mathrel{/\!/} AB\mathrel{/\!/} PQ$, $MN=PQ=\dfrac{AB}2$ nên $MNPQ$ là hình bình hành. $NP\mathrel{/\!/} CD$. Vì $AB\perp CD$ nên $MN\perp NP$. Vậy $MNPQ$ là hình chữ nhật.<br>b) $MN=3$ cm, $NP=5$ cm. Diện tích bằng 15 cm²."),
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình chữ nhật, $AB=a$, $AD=a\sqrt3$, các cạnh bên đều bằng $2a$. Tính góc giữa (làm tròn đến độ):<br>a) $SA$ và $CD$; &nbsp; b) $SB$ và $AD$.", r"a) $CD\mathrel{/\!/} AB$ nên góc cần tìm là $\widehat{SAB}$. Tam giác $SAB$ cân tại $S$: $\cos\widehat{SAB}=\dfrac{AB:2}{SA}=\dfrac14$, góc $\approx76^\circ$.<br>b) $AD\mathrel{/\!/} BC$ nên góc cần tìm là $\widehat{SBC}$. Tam giác $SBC$ cân tại $S$: $\cos\widehat{SBC}=\dfrac{BC:2}{SB}=\dfrac{\sqrt3}4$, góc $\approx64^\circ$."),
  E(r"Để kiểm tra hai thanh thép $a$ và $b$ không cắt nhau trên giàn có vuông góc với nhau không, người thợ đặt một thanh thước song song với $a$ sao cho cắt $b$, rồi dùng ê ke đo góc giữa thước và $b$. Cách làm này đúng không? Giải thích.", r"Cách làm đúng. Thước song song với $a$ nên góc giữa $a$ và $b$ bằng góc giữa thước và $b$. Nếu ê ke cho góc $90^\circ$ thì $a\perp b$."),
 ]),
]
