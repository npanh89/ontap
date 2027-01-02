# Toan 11 (KNTT, tap 2) - Bai 26. Khoang cach: phieu hoc tap + bai tap
from t11 import *
from hinh11 import *
KEY = "toan11-bai26"
S1 = chop4(); SD = chop4(False); S3 = chop3(); LP = hop()
SH = chop4(them=dict(H=(tg(.45, "S", "B"), "l")), dut="A-H", cheo=False)
OMH = chop4(False, dict(M=(tg(.5, "C", "D"), "br"), H=(lambda P: (P["S"][0] * .36 + (P["C"][0] + P["D"][0]) / 2 * .64, P["S"][1] * .36 + (P["C"][1] + P["D"][1]) / 2 * .64), "tr")), lien="S-M", dut="O-M O-H")
PHIEU = [
 chon("dm", "Hoạt động 1. Khoảng cách từ một điểm đến đường thẳng, mặt phẳng", r"Khoảng cách từ điểm $M$ đến đường thẳng $a$ (mặt phẳng $(P)$) là độ dài $MH$, với $H$ là hình chiếu vuông góc của $M$ trên $a$ (trên $(P)$). Kí hiệu $d(M,a)$, $d(M,(P))$. Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, $SA=a$." + S1, r"""
  a) $d(S,(ABCD))=$ [[SA|SO|SC]] $=a$.
  b) $d(S,BC)=$ [[SB|SC|SA]] vì $SB\perp BC$. Độ dài này bằng [[a√2|a|a√3]].
  c) $d(D,(SAB))=$ [[DA|DS|DB]] vì $DA\perp(SAB)$.
  d) Nếu $M\in(P)$ thì $d(M,(P))=$ [[0|1|không xác định]].""", phan=I),
 chon("ss", "Hoạt động 2. Khoảng cách giữa các đối tượng song song", r"Quan sát hình lập phương $ABCD.A'B'C'D'$ cạnh $a$." + LP, r"""
  a) Khoảng cách giữa đường thẳng $a$ và mặt phẳng $(P)$ song song với nó là khoảng cách từ [[một điểm bất kì trên a đến (P)|một điểm đặc biệt trên a đến (P)|giao điểm của a và (P)]].
  b) $d(A'B',(ABCD))=$ [[a|a√2|0]]. $d((ABB'A'),(DCC'D'))=$ [[a|a√2|a√3]].
  c) $d(AC,(A'B'C'D'))=$ [[a|a√2|a/2]] vì $AC$ song song với mặt phẳng đó."""),
 chon("cn", "Hoạt động 3. Khoảng cách giữa hai đường thẳng chéo nhau", r"Đường thẳng cắt hai đường thẳng chéo nhau $a$, $b$ và cùng vuông góc với chúng gọi là đường vuông góc chung. Nếu nó cắt $a$, $b$ tại $M$, $N$ thì $d(a,b)=MN$. Xét hình lập phương ở Hoạt động 2.", r"""
  a) Đường vuông góc chung của $AA'$ và $BC$ là đường thẳng [[AB|AC|A'B]] nên $d(AA',BC)=$ [[a|a√2|a/2]].
  b) Gọi $O$ là tâm của $ABCD$. Vì $AO\perp BD$ và $AO\perp AA'$ nên $d(AA',BD)=$ [[AO = a√2/2|AB = a|AD = a]].
  c) Cách khác: $d(a,b)$ bằng khoảng cách giữa $a$ và mặt phẳng [[chứa b và song song với a|chứa b và vuông góc với b|chứa cả a và b]].""", ghi="Với khoảng cách giữa hai đường chéo nhau, cách hay dùng nhất là đưa về khoảng cách từ một điểm đến một mặt phẳng."),
 viet("b1", "Bài 1. Khoảng cách từ chân đường cao đến mặt bên", r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, $SA=a\sqrt3$. Kẻ $AH\perp SB$ tại $H$.<br>a) Chứng minh $AH\perp(SBC)$.<br>b) Tính $d(A,(SBC))$ và $d(D,(SBC))$." + SH,
      r"a) $BC\perp(SAB)$ nên $BC\perp AH$. Lại có $AH\perp SB$. Vậy $AH\perp(SBC)$.<br>b) $d(A,(SBC))=AH=\dfrac{SA\cdot AB}{SB}=\dfrac{a\sqrt3\cdot a}{2a}=\dfrac{a\sqrt3}2$.<br>$AD\mathrel{/\!/} BC$ nên $AD\mathrel{/\!/}(SBC)$, suy ra $d(D,(SBC))=d(A,(SBC))=\dfrac{a\sqrt3}2$.", phan=II),
 viet("b2", "Bài 2. Hình chóp đều", r"Cho hình chóp đều $S.ABCD$ có cạnh đáy $2a$, chiều cao $SO=a\sqrt3$. Gọi $M$ là trung điểm $CD$, kẻ $OH\perp SM$ tại $H$. Tính $d(O,(SCD))$ và $d(A,(SCD))$." + OMH,
      r"$CD\perp OM$, $CD\perp SO$ nên $CD\perp(SOM)$, suy ra $OH\perp CD$; $OH\perp SM$ nên $OH\perp(SCD)$.<br>$OM=a$, $SM=2a$, $OH=\dfrac{a\cdot a\sqrt3}{2a}=\dfrac{a\sqrt3}2$.<br>$AC$ cắt $(SCD)$ tại $C$, $AC=2OC$ nên $d(A,(SCD))=2d(O,(SCD))=a\sqrt3$."),
 viet("vd", "Bài 3. Chiều cao của gầm cầu", r"Trên một cây cầu có mặt cầu nằm ngang, song song với mặt nước. Người ta thả một dây dọi từ mặt cầu xuống tới mặt nước, đo được 12 m.<br>a) 12 m là khoảng cách giữa hai đối tượng nào?<br>b) Nếu thả dây ở vị trí khác trên cầu thì số đo có thay đổi không? Vì sao?",
      r"a) Khoảng cách giữa hai mặt phẳng song song: mặt cầu và mặt nước.<br>b) Không đổi, vì khoảng cách từ mọi điểm của mặt cầu đến mặt nước đều bằng nhau khi hai mặt phẳng song song.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Khoảng cách từ điểm $M$ đến mặt phẳng $(P)$ là độ dài đoạn $MH$, trong đó $H$ là", "hình chiếu vuông góc của $M$ trên $(P)$", ["một điểm bất kì của $(P)$", "điểm thuộc $(P)$ xa $M$ nhất", "trung điểm của một đoạn thẳng trong $(P)$"], r"Theo định nghĩa."),
  C(r"Cho hình chóp $S.ABCD$ có $SA\perp(ABCD)$. Khoảng cách từ $S$ đến $(ABCD)$ bằng" + S1, "$SA$", ["$SB$", "$SC$", "$SO$"], r"$A$ là hình chiếu của $S$."),
  C(r"Cho hình lập phương cạnh $a$. Khoảng cách giữa hai mặt phẳng $(ABCD)$ và $(A'B'C'D')$ bằng" + LP, "$a$", [r"$a\sqrt2$", r"$a\sqrt3$", r"$\dfrac a2$"], r"Bằng $AA'=a$."),
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Khoảng cách từ $B$ đến $(ACC'A')$ bằng", r"$\dfrac{a\sqrt2}2$", ["$a$", r"$a\sqrt2$", r"$\dfrac a2$"], r"$BO\perp(ACC'A')$, $BO=\dfrac{BD}2$."),
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Khoảng cách giữa $AB$ và $CC'$ bằng", "$a$", [r"$a\sqrt2$", r"$\dfrac{a\sqrt2}2$", r"$a\sqrt3$"], r"$BC$ là đường vuông góc chung."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình chữ nhật, $SA\perp(ABCD)$. Khoảng cách từ $C$ đến $(SAB)$ bằng", "$CB$", ["$CA$", "$CS$", "$CD$"], r"$CB\perp(SAB)$."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình chữ nhật, $SA\perp(ABCD)$. Khoảng cách giữa $CD$ và $(SAB)$ bằng", "$AD$", ["$SD$", "$AC$", "$AB$"], r"$CD\mathrel{/\!/}(SAB)$, $DA\perp(SAB)$."),
  C(r"Đường vuông góc chung của hai đường thẳng chéo nhau $a$, $b$ là đường thẳng", "cắt cả $a$, $b$ và vuông góc với cả $a$, $b$", ["vuông góc với cả $a$ và $b$", "cắt cả $a$ và $b$", "song song với $a$ và vuông góc với $b$"], r"Phải có đủ hai điều kiện: cắt và vuông góc."),
  C(r"Cho $SA\perp(ABC)$, tam giác $ABC$ vuông tại $B$. Khoảng cách từ $S$ đến $BC$ bằng" + S3, "$SB$", ["$SC$", "$SA$", "$AB$"], r"$BC\perp(SAB)$ nên $SB\perp BC$."),
  C(r"Tam giác $SAB$ vuông tại $A$, $SA=3$, $AB=4$. Khoảng cách từ $A$ đến $SB$ bằng", r"$\dfrac{12}5$", ["$5$", r"$\dfrac5{12}$", r"$\dfrac{7}{5}$"], r"$\dfrac{3\cdot4}5$."),
  C(r"Nếu $I$ là trung điểm $AB$ và $AB$ không song song, không nằm trong $(P)$, $A\in(P)$ thì", r"$d(B,(P))=2\,d(I,(P))$", [r"$d(B,(P))=d(I,(P))$", r"$d(I,(P))=2\,d(B,(P))$", r"$d(B,(P))=4\,d(I,(P))$"], r"Tỉ số khoảng cách bằng tỉ số $\dfrac{AB}{AI}=2$."),
  C(r"Nếu $AB\mathrel{/\!/}(P)$ thì", r"$d(A,(P))=d(B,(P))$", [r"$d(A,(P))=AB$", r"$d(A,(P))=0$", r"$d(A,(P))>d(B,(P))$"], r"Mọi điểm trên $AB$ cách đều $(P)$."),
 ], tf=[
  F(r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh 1." + LP, (r"$d(A,(CDD'C'))=1$.", 1, r"$AD\perp(CDD'C')$."), (r"$d(A,CC')=1$.", 0, r"$d(A,CC')=AC=\sqrt2$."), (r"$d(AB,C'D')=\sqrt2$.", 1, r"Hai đường song song, khoảng cách là $BC'=\sqrt2$ vì $BC'\perp AB$."), (r"$d(AA',(BDD'B'))=\dfrac{\sqrt2}2$.", 1, r"Bằng $AO$.")),
  F(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, $SA=a$.", (r"$d(B,(SAD))=a$.", 1, r"$BA\perp(SAD)$."), (r"$d(A,(SBC))=\dfrac{a\sqrt2}2$.", 1, r"$AH=\dfrac{SA\cdot AB}{SB}$."), (r"$d(SA,CD)=a\sqrt2$.", 0, r"$AD$ là đường vuông góc chung, bằng $a$."), (r"$d(D,(SAC))=\dfrac{a\sqrt2}2$.", 1, r"$DO\perp(SAC)$.")),
 ], sa=[
  S(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, $SA=6$, tam giác $ABC$ vuông tại $B$, $AB=8$. Tính $d(A,(SBC))$.", 4.8, r"$\dfrac{6\cdot8}{10}=4,8$."),
  S(r"Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB=3$, $AD=4$, $AA'=5$. Tính $d(A,(BDD'B'))$.", 2.4, r"Kẻ $AH\perp BD$: $AH=\dfrac{3\cdot4}5$."),
  S(r"Cho hình hộp chữ nhật có $AB=3$, $AD=4$, $AA'=5$. Tính khoảng cách giữa $AA'$ và $CD$.", 4, r"$AD$ là đường vuông góc chung."),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình chữ nhật, $AB=a$, $AD=2a$, $SA\perp(ABCD)$, $SA=a$. Tính: a) $d(S,CD)$; b) $d(A,(SCD))$; c) $d(B,(SCD))$.", r"a) $CD\perp(SAD)$ nên $d(S,CD)=SD=a\sqrt5$.<br>b) Kẻ $AK\perp SD$ thì $AK\perp(SCD)$, $AK=\dfrac{a\cdot2a}{a\sqrt5}=\dfrac{2a\sqrt5}5$.<br>c) $AB\mathrel{/\!/}(SCD)$ nên $d(B,(SCD))=\dfrac{2a\sqrt5}5$."),
  E(r"Cho hình lăng trụ đứng $ABC.A'B'C'$ có đáy là tam giác vuông cân tại $A$, $AB=a$, $AA'=a\sqrt2$. Tính: a) $d(AA',(BCC'B'))$; b) $d(AB,A'C')$.", r"a) Gọi $M$ là trung điểm $BC$: $AM\perp BC$, $AM\perp BB'$ nên $d=AM=\dfrac{a\sqrt2}2$.<br>b) $AA'$ cắt và vuông góc với cả $AB$, $A'C'$ nên $d=AA'=a\sqrt2$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Cho hình chóp đều $S.ABCD$ có cạnh đáy $a$, chiều cao $a$. Khoảng cách từ $O$ đến $(SCD)$ bằng" + OMH, r"$\dfrac{a\sqrt5}5$", [r"$\dfrac{a\sqrt5}{10}$", r"$\dfrac{2a\sqrt5}5$", r"$\dfrac a2$"], r"$OM=\dfrac a2$, $SM=\dfrac{a\sqrt5}2$, $OH=\dfrac{a\cdot\frac a2}{\frac{a\sqrt5}2}$."),
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Khoảng cách từ $A$ đến $(A'BD)$ bằng", r"$\dfrac{a\sqrt3}3$", [r"$\dfrac{a\sqrt3}2$", r"$\dfrac{a\sqrt2}2$", r"$\dfrac a3$"], r"$\dfrac1{d^2}=\dfrac3{a^2}$."),
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Khoảng cách giữa $CC'$ và $BD$ bằng", r"$\dfrac{a\sqrt2}2$", [r"$a\sqrt2$", "$a$", r"$\dfrac a2$"], r"$O$ là tâm $ABCD$: $CO\perp BD$, $CO\perp CC'$ nên $CO$ là đoạn vuông góc chung."),
  C(r"Cho hình chóp $S.ABC$ có đáy là tam giác đều cạnh $a$, $SA\perp(ABC)$, $SA=\dfrac{a\sqrt3}2$. Khoảng cách từ $A$ đến $(SBC)$ bằng" + chop3(them=dict(M=(tg(.5, "B", "C"), "br")), lien="S-M", dut="A-M"), r"$\dfrac{a\sqrt6}4$", [r"$\dfrac{a\sqrt3}4$", r"$\dfrac{a\sqrt3}2$", r"$\dfrac{a\sqrt6}2$"], r"$AM=SA=\dfrac{a\sqrt3}2$, tam giác $SAM$ vuông cân nên $AH=\dfrac{SA}{\sqrt2}$."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, tam giác $SAB$ đều và nằm trong mặt phẳng vuông góc với đáy. Khoảng cách từ $S$ đến $(ABCD)$ bằng", r"$\dfrac{a\sqrt3}2$", ["$a$", r"$\dfrac a2$", r"$a\sqrt3$"], r"Bằng đường cao của tam giác đều $SAB$."),
  C(r"Cho tứ diện $OABC$ có $OA$, $OB$, $OC$ đôi một vuông góc, $OA=1$, $OB=2$, $OC=2$. Khoảng cách từ $O$ đến $(ABC)$ bằng", r"$\dfrac{\sqrt6}3$", [r"$\dfrac{\sqrt6}2$", r"$\dfrac23$", "$1$"], r"$\dfrac1{d^2}=1+\dfrac14+\dfrac14=\dfrac32$."),
  C(r"Cho tứ diện đều cạnh $a$. Khoảng cách từ một đỉnh đến mặt đối diện bằng", r"$\dfrac{a\sqrt6}3$", [r"$\dfrac{a\sqrt3}2$", r"$\dfrac{a\sqrt6}2$", r"$\dfrac{a\sqrt3}3$"], r"$\sqrt{a^2-\dfrac{a^2}3}=\dfrac{a\sqrt6}3$."),
  C(r"Cho tứ diện đều cạnh $a$. Khoảng cách giữa hai cạnh đối bằng", r"$\dfrac{a\sqrt2}2$", [r"$\dfrac{a\sqrt3}2$", r"$\dfrac a2$", r"$\dfrac{a\sqrt6}3$"], r"Đoạn nối trung điểm hai cạnh đối: $\sqrt{\dfrac{3a^2}4-\dfrac{a^2}4}$."),
 ], tf=[
  F(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh 2, $SA\perp(ABCD)$, $SA=2\sqrt3$." + SH, (r"$d(A,(SBC))=\sqrt3$.", 1, r"$\dfrac{2\sqrt3\cdot2}4$."), (r"$d(O,(SBC))=\sqrt3$.", 0, r"$O$ là trung điểm $AC$ nên bằng $\dfrac{\sqrt3}2$."), (r"$d(AD,SB)=\sqrt3$.", 1, r"$AD\mathrel{/\!/}(SBC)$ nên bằng $d(A,(SBC))$."), (r"$d(BD,SC)=\sqrt2$.", 0, r"Kẻ $OI\perp SC$: $OI$ là đường vuông góc chung, $OI=\dfrac{OC\cdot SA}{SC}=\dfrac{\sqrt2\cdot2\sqrt3}{2\sqrt5}=\dfrac{\sqrt{30}}5$.")),
  F(r"Cho hình lăng trụ tam giác đều $ABC.A'B'C'$ có tất cả các cạnh bằng $a$." + tru3(them=dict(M=(tg(.5, "B", "C"), "br")), dut="A-M"), (r"$d(A,(BCC'B'))=\dfrac{a\sqrt3}2$.", 1, r"$AM\perp(BCC'B')$."), (r"$d(AA',BC)=a$.", 0, r"$AM$ là đường vuông góc chung, bằng $\dfrac{a\sqrt3}2$."), (r"$d(AB,(A'B'C'))=a$.", 1, r"Bằng $AA'$."), (r"$d(AB,CC')=\dfrac{a\sqrt3}2$.", 1, r"$CC'\mathrel{/\!/}(ABB'A')$, bằng đường cao của tam giác đều.")),
 ], sa=[
  S(r"Cho hình chóp $S.ABC$ có $SA=SB=SC=10$, tam giác $ABC$ vuông tại $A$, $AB=6\sqrt3$, $AC=6$. Tính $d(S,(ABC))$.", 8, r"$BC=12$, $H$ là trung điểm $BC$, $HB=6$, $SH=\sqrt{100-36}=8$."),
  S(r"Cho hình chóp đều $S.ABCD$ có cạnh đáy 6, chiều cao 4. Tính $d(A,(SCD))$.", 4.8, r"$OM=3$, $SM=5$, $d(O,(SCD))=\dfrac{12}5=2,4$. Gấp đôi được 4,8."),
  S(r"Cho tứ diện $OABC$ có $OA$, $OB$, $OC$ đôi một vuông góc, $OA=OB=OC=2$. Tính $d(OA,BC)^2$.", 2, r"$M$ là trung điểm $BC$, $OM$ là đường vuông góc chung, $OM=\sqrt2$."),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, $SA=a\sqrt2$. Tính: a) $d(A,(SBD))$; b) $d(C,(SBD))$; c) $d(BD,SC)$.", r"a) $BD\perp(SAC)$. Kẻ $AH\perp SO$ thì $AH\perp(SBD)$. $AO=\dfrac{a\sqrt2}2$, $SO=\sqrt{2a^2+\dfrac{a^2}2}=\dfrac{a\sqrt{10}}2$, $AH=\dfrac{a\sqrt2\cdot\frac{a\sqrt2}2}{\frac{a\sqrt{10}}2}=\dfrac{a\sqrt{10}}5$.<br>b) $O$ là trung điểm $AC$ nên $d(C,(SBD))=d(A,(SBD))=\dfrac{a\sqrt{10}}5$.<br>c) Kẻ $OI\perp SC$: $OI$ là đường vuông góc chung. Tam giác $SAC$ vuông cân tại $A$ nên $\widehat{SCA}=45^\circ$, $OI=\dfrac{OC}{\sqrt2}=\dfrac a2$."),
  E(r"Cho hình lăng trụ tam giác đều $ABC.A'B'C'$ có cạnh đáy $a$, cạnh bên $a$. Tính $d(A,(A'BC))$ và $d(B',(A'BC))$.", r"$M$ là trung điểm $BC$: $BC\perp(A'AM)$. Kẻ $AH\perp A'M$ thì $AH\perp(A'BC)$.<br>$\dfrac1{AH^2}=\dfrac1{a^2}+\dfrac4{3a^2}=\dfrac7{3a^2}$ nên $AH=\dfrac{a\sqrt{21}}7$.<br>$AB'$ cắt $(A'BC)$ tại trung điểm của $AB'$ nên $d(B',(A'BC))=d(A,(A'BC))=\dfrac{a\sqrt{21}}7$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, tam giác $SAB$ đều và nằm trong mặt phẳng vuông góc với đáy. Khoảng cách từ $A$ đến $(SCD)$ bằng", r"$\dfrac{a\sqrt{21}}7$", [r"$\dfrac{a\sqrt{21}}{14}$", r"$\dfrac{a\sqrt3}2$", r"$\dfrac{a\sqrt7}3$"], r"$AB\mathrel{/\!/}(SCD)$ nên bằng $d(H,(SCD))$, $SH=\dfrac{a\sqrt3}2$, $HK=a$: $\dfrac1{d^2}=\dfrac4{3a^2}+\dfrac1{a^2}=\dfrac7{3a^2}$."),
  C(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, $SA=a$, tam giác $ABC$ đều cạnh $a$. Khoảng cách giữa $SA$ và $BC$ bằng", r"$\dfrac{a\sqrt3}2$", ["$a$", r"$\dfrac{a\sqrt{21}}7$", r"$\dfrac a2$"], r"$AM$ ($M$ là trung điểm $BC$) là đường vuông góc chung."),
  C(r"Trong căn phòng hình hộp chữ nhật rộng 4 m, dài 6 m, cao 3 m, một bóng đèn ở tâm trần nhà. Khoảng cách từ bóng đèn đến một góc sàn nhà bằng", r"$\sqrt{22}$ m", ["$5$ m", r"$\sqrt{61}$ m", "$3$ m"], r"$\sqrt{3^2+2^2+3^2}=\sqrt{22}$."),
 ], tf=[
  F(r"Một căn phòng hình hộp chữ nhật dài 8 m, rộng 5 m, cao 3 m.", (r"Khoảng cách giữa trần và sàn là 3 m.", 1, r"Chiều cao của phòng."), (r"Khoảng cách giữa một cạnh đứng ở góc phòng và cạnh sàn theo chiều dài ở bức tường đối diện là 5 m.", 1, r"Đường vuông góc chung là cạnh sàn theo chiều rộng."), (r"Khoảng cách từ một góc sàn đến góc trần đối diện xa nhất nhỏ hơn 9 m.", 0, r"$\sqrt{64+25+9}=\sqrt{98}\approx9,9$ m."), (r"Khoảng cách giữa hai cạnh đứng ở hai góc đối diện của phòng khoảng 9,4 m.", 1, r"$\sqrt{64+25}\approx9,43$ m.")),
 ], sa=[
  S(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh 4, $SA\perp(ABCD)$, $SA=3$. Gọi $M$ là trung điểm $SD$. Tính khoảng cách từ $M$ đến $(SBC)$.", 1.2, r"$D$ và $M$: $S\in(SBC)$, $SD=2SM$ nên $d(M)=\dfrac12d(D)=\dfrac12d(A)=\dfrac12\cdot\dfrac{12}5=1,2$."),
  S(r"Hai đường dây điện thẳng, một đường chạy theo hướng bắc nam ở độ cao 9 m, một đường chạy theo hướng đông tây ở độ cao 6,5 m. Khoảng cách giữa hai đường dây là bao nhiêu mét?", 2.5, r"Đường vuông góc chung là đoạn thẳng đứng: $9-6,5=2,5$ (m).", "m"),
  S(r"Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB=6$, $AD=8$, $AA'=5$. Tính khoảng cách giữa $CC'$ và $BD$.", 4.8, r"Kẻ $CK\perp BD$; $CC'\perp(ABCD)$ nên $CK\perp CC'$. Vậy $CK$ là đoạn vuông góc chung: $CK=\dfrac{6\cdot8}{10}=4,8$."),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, $SA=a$. Xác định đoạn vuông góc chung rồi tính khoảng cách giữa:<br>a) $SB$ và $CD$; &nbsp; b) $AD$ và $SB$.", r"a) $BC\perp AB$, $BC\perp SA$ nên $BC\perp(SAB)$, suy ra $BC\perp SB$. Lại có $BC\perp CD$. Vậy $BC$ là đoạn vuông góc chung, khoảng cách bằng $a$.<br>b) Kẻ $AH\perp SB$ tại $H$. $AD\perp(SAB)$ nên $AD\perp AH$. Vậy $AH$ là đoạn vuông góc chung.<br>Tam giác $SAB$ vuông cân tại $A$ nên $AH=\dfrac{SB}2=\dfrac{a\sqrt2}2$."),
  E(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, $SA=a$, tam giác $ABC$ đều cạnh $2a$, $M$ là trung điểm $BC$. Tính:<br>a) khoảng cách giữa $SA$ và $BC$; &nbsp; b) khoảng cách từ $A$ đến $(SBC)$.", r"a) $AM\perp BC$, $AM\perp SA$ nên $AM$ là đoạn vuông góc chung, $d(SA,BC)=AM=a\sqrt3$.<br>b) $BC\perp(SAM)$. Kẻ $AH\perp SM$ thì $AH\perp(SBC)$.<br>$SM=\sqrt{a^2+3a^2}=2a$, $AH=\dfrac{SA\cdot AM}{SM}=\dfrac{a\cdot a\sqrt3}{2a}=\dfrac{a\sqrt3}2$."),
  E(r"Người ta muốn đặt một ống thẳng nối ngắn nhất giữa hai ống nước: một ống chạy sát trần dọc theo cạnh $AB$ của căn phòng hình hộp, một ống chạy sát sàn dọc theo cạnh chéo nhau và vuông góc với $AB$. Phòng cao 3,2 m. Ống nối dài ít nhất bao nhiêu và đặt thế nào?", r"Ống nối ngắn nhất là đoạn vuông góc chung của hai đường thẳng chéo nhau. Cạnh tường thẳng đứng cắt và vuông góc với cả hai ống, nên ống nối đặt dọc theo cạnh tường đó và dài 3,2 m."),
 ]),
]
