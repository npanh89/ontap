# Toan 11 (KNTT, tap 1) - Bai 10. Duong thang va mat phang trong khong gian: phieu hoc tap + bai tap
from t11 import *
from hinh11 import *
KEY = "toan11-bai10"
BH = chopt(cheo=True)
TD = chop3(False, dinh="ABCD")
MN = chop3(False, dinh="ABCD", them=dict(M=(tg(.5, "A", "B"), "l"), N=(tg(.33, "A", "C"), "r")), lien="M-N")
PHIEU = [
 chon("tc", "Hoạt động 1. Các tính chất thừa nhận", r"Chọn nội dung đúng. Kí hiệu mặt phẳng: $(P)$, $(ABC)$; điểm thuộc mặt phẳng: $A\in(P)$.", r"""
  a) Qua hai điểm phân biệt có [[đúng một đường thẳng|vô số đường thẳng|hai đường thẳng]].
  b) Qua ba điểm [[không thẳng hàng|thẳng hàng|bất kì]] có đúng một mặt phẳng.
  c) Nếu một đường thẳng có hai điểm phân biệt thuộc một mặt phẳng thì [[mọi điểm của nó thuộc mặt phẳng đó|nó song song với mặt phẳng đó|nó cắt mặt phẳng đó]].
  d) Nếu hai mặt phẳng phân biệt có một điểm chung thì chúng có chung [[một đường thẳng đi qua điểm đó|duy nhất điểm đó|hai đường thẳng]], gọi là giao tuyến.""", phan=I),
 chon("xd", "Hoạt động 2. Các cách xác định một mặt phẳng", r"Chiếc ghế ba chân đặt trên sàn luôn vững. Vì sao?", r"""
  a) Vì qua ba điểm không thẳng hàng có [[đúng một mặt phẳng|vô số mặt phẳng]] nên ba đầu chân ghế luôn nằm trên mặt sàn.
  b) Một mặt phẳng được xác định khi biết một đường thẳng và một điểm [[không thuộc đường thẳng đó|thuộc đường thẳng đó]].
  c) Một mặt phẳng được xác định khi biết nó chứa [[hai đường thẳng cắt nhau|hai đường thẳng trùng nhau|một đường thẳng]]."""),
 chon("chop", "Hoạt động 3. Hình chóp và hình tứ diện", r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành tâm $O$." + BH, r"""
  a) Hình chóp $S.ABCD$ có [[4|5|8]] mặt bên, [[4|8|5]] cạnh bên và [[8|4|6]] cạnh tất cả.
  b) Điểm chung của hai mặt phẳng $(SAC)$ và $(SBD)$ là S và [[O|A|D]].
  c) Vậy giao tuyến của $(SAC)$ và $(SBD)$ là [[SO|SA|AC]].
  d) Hình tứ diện có [[4|3|6]] mặt, [[6|4|8]] cạnh, [[4|6|5]] đỉnh."""),
 viet("b1", "Bài 1. Tìm giao tuyến", r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là tứ giác, $AB$ và $CD$ cắt nhau tại $E$. Tìm giao tuyến của: a) $(SAC)$ và $(SBD)$; &nbsp; b) $(SAB)$ và $(SCD)$.",
      r"a) Gọi $O=AC\cap BD$. $S$ và $O$ là hai điểm chung nên giao tuyến là $SO$.<br>b) $E\in AB\subset(SAB)$, $E\in CD\subset(SCD)$. $S$ và $E$ là hai điểm chung nên giao tuyến là $SE$.", phan=II),
 viet("b2", "Bài 2. Tìm giao điểm", r"Cho tứ diện $ABCD$, $M$ là trung điểm của $AB$, $N$ thuộc cạnh $AC$ sao cho $AN=\dfrac13AC$." + MN + r"Tìm giao điểm của đường thẳng $MN$ và mặt phẳng $(BCD)$.",
      r"Vì $\dfrac{AM}{AB}\ne\dfrac{AN}{AC}$ nên $MN$ không song song với $BC$. Trong mặt phẳng $(ABC)$, gọi $K=MN\cap BC$.<br>$K\in BC\subset(BCD)$ và $K\in MN$ nên $K$ là giao điểm cần tìm."),
 viet("vd", "Bài 3. Người thợ mộc", r"Để kiểm tra bốn chân bàn có cùng nằm trên một mặt phẳng, người thợ căng hai sợi dây nối hai cặp đầu chân bàn đối diện.<br>a) Nếu hai sợi dây cắt nhau thì kết luận gì?<br>b) Giải thích.",
      r"a) Bốn đầu chân bàn cùng nằm trên một mặt phẳng, bàn không bị cập kênh.<br>b) Hai đường thẳng cắt nhau xác định một mặt phẳng, mặt phẳng đó chứa cả bốn đầu dây.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Có bao nhiêu mặt phẳng đi qua ba điểm không thẳng hàng?", "$1$", ["$0$", "$2$", "Vô số"], r"Tính chất thừa nhận."),
  C(r"Hình tứ diện có bao nhiêu cạnh?", "$6$", ["$4$", "$8$", "$3$"], r"3 cạnh bên và 3 cạnh đáy."),
  C(r"Hình chóp có đáy là ngũ giác có bao nhiêu mặt?", "$6$", ["$5$", "$10$", "$7$"], r"5 mặt bên và 1 mặt đáy."),
  C(r"Cách nào sau đây không xác định được duy nhất một mặt phẳng?", "Một đường thẳng và một điểm thuộc nó", ["Ba điểm không thẳng hàng", "Hai đường thẳng cắt nhau", "Một đường thẳng và một điểm không thuộc nó"], r"Có vô số mặt phẳng chứa một đường thẳng."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành tâm $O$. Giao tuyến của $(SAC)$ và $(SBD)$ là" + BH, "$SO$", ["$SA$", "$SB$", "$AC$"], r"$S$ và $O$ là hai điểm chung."),
  C(r"Cho hình chóp $S.ABCD$ như hình. Giao tuyến của $(SAB)$ và $(SBC)$ là" + BH, "$SB$", ["$SA$", "$SC$", "$BC$"], r"$S$, $B$ thuộc cả hai mặt phẳng."),
  C(r"Cho tứ diện $ABCD$. Giao tuyến của $(ABC)$ và $(BCD)$ là" + TD, "$BC$", ["$AB$", "$CD$", "$AD$"], r"$B$, $C$ là hai điểm chung."),
  C(r"Nếu $A\in d$ và $d\subset(P)$ thì", r"$A\in(P)$", [r"$A\notin(P)$", r"$A\subset(P)$", r"$d\in(P)$"], r"Mọi điểm của $d$ thuộc $(P)$."),
  C(r"Hai mặt phẳng phân biệt có điểm chung $A$ thì chúng", "có chung một đường thẳng đi qua $A$", ["chỉ có điểm chung $A$", "trùng nhau", "có đúng hai điểm chung"], r"Tính chất giao tuyến."),
  C(r"Khi vẽ hình biểu diễn của hình không gian, đường bị che khuất được vẽ bằng", "nét đứt", ["nét liền", "nét đậm", "không vẽ"], r"Quy tắc vẽ hình."),
  C(r"Hình chóp $S.ABCD$ có các mặt bên là các", "tam giác", ["hình bình hành", "tứ giác", "hình thang"], r"Các mặt bên có chung đỉnh $S$."),
  C(r"Bốn điểm không đồng phẳng xác định được bao nhiêu mặt phẳng đi qua ba trong bốn điểm đó?", "$4$", ["$3$", "$6$", "$1$"], r"Bốn mặt của tứ diện."),
 ], tf=[
  F(r"Cho tứ diện $ABCD$. Gọi $M$ là trung điểm của $CD$." + chop3(False, dinh="ABCD", them=dict(M=(tg(.5, "C", "D"), "r")), lien="A-M", dut="B-M"), (r"$M\in(BCD)$.", 1, r"$M\in CD\subset(BCD)$."), (r"Giao tuyến của $(ABM)$ và $(BCD)$ là $BM$.", 1, r"$B$, $M$ là hai điểm chung."), (r"Giao tuyến của $(ABM)$ và $(ACD)$ là $AC$.", 0, r"Là $AM$."), (r"Hai đường thẳng $AB$ và $CD$ cắt nhau.", 0, r"$A$, $B$, $C$, $D$ không đồng phẳng.")),
  F(r"Xét các khẳng định về điểm, đường thẳng, mặt phẳng.", (r"Tồn tại bốn điểm không cùng thuộc một mặt phẳng.", 1, r"Tính chất thừa nhận."), (r"Nếu ba điểm cùng thuộc hai mặt phẳng phân biệt thì ba điểm đó thẳng hàng.", 1, r"Chúng thuộc giao tuyến."), (r"Qua hai đường thẳng bất kì luôn có một mặt phẳng.", 0, r"Có những cặp đường thẳng không đồng phẳng."), (r"Mặt phẳng hoàn toàn xác định khi biết nó chứa hai đường thẳng cắt nhau.", 1, r"Cách xác định mặt phẳng.")),
 ], sa=[
  S(r"Hình chóp có 16 cạnh thì có bao nhiêu mặt?", 9, r"$2n=16\iff n=8$; $n+1$ mặt."),
  S(r"Có bao nhiêu mặt phẳng chứa đường thẳng $SA$ và đi qua một trong các đỉnh $B$, $C$, $D$ của hình chóp $S.ABCD$?", 3, r"$(SAB)$, $(SAC)$, $(SAD)$."),
  S(r"Cho 5 điểm trong đó không có 4 điểm nào đồng phẳng. Có bao nhiêu mặt phẳng đi qua 3 trong 5 điểm đó?", 10, r"$C_5^3$."),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành tâm $O$, $M$ là trung điểm $SC$." + chopt(cheo=True, them=dict(M=(tg(.5, "S", "C"), "r")), dut="A-M") + r"Tìm giao điểm $I$ của $AM$ và mặt phẳng $(SBD)$. Chứng minh $IA=2IM$.", r"Trong $(SAC)$, gọi $I=AM\cap SO$. Vì $SO\subset(SBD)$ nên $I$ là giao điểm cần tìm.<br>$AM$, $SO$ là hai trung tuyến của tam giác $SAC$ nên $I$ là trọng tâm, suy ra $IA=2IM$."),
  E(r"Cho tứ diện $ABCD$. Gọi $M$, $N$ là điểm thuộc cạnh $AB$, $AD$ sao cho $MN$ cắt $BD$ tại $K$. Tìm giao tuyến của $(CMN)$ và $(BCD)$.", r"$K\in MN\subset(CMN)$, $K\in BD\subset(BCD)$; $C$ cũng là điểm chung. Giao tuyến là $CK$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình thang, $AD$ // $BC$, $AD>BC$. Giao tuyến của $(SAB)$ và $(SCD)$ là $SE$ với $E$ là giao điểm của" + chopt(day="ht"), "$AB$ và $CD$", ["$AC$ và $BD$", "$AD$ và $BC$", "$SA$ và $SD$"], r"$E\in AB$, $E\in CD$."),
  C(r"Cho tứ diện $ABCD$, $G$ là trọng tâm tam giác $BCD$. Giao tuyến của $(ACD)$ và $(ABG)$ là", "$AM$ với $M$ là trung điểm $CD$", ["$AN$ với $N$ là trung điểm $BC$", "$AG$", "$AK$ với $K$ là trung điểm $BD$"], r"$BG$ cắt $CD$ tại trung điểm $M$."),
  C(r"Cho hình chóp $S.ABCD$, $M$ thuộc cạnh $SC$ ($M$ khác $S$, $C$). Mặt phẳng $(ABM)$ cắt các mặt của hình chóp, tạo thành một", "tứ giác có hai cạnh là $AB$ và $BM$", ["tam giác $ABM$", "ngũ giác", "hình bình hành"], r"$(ABM)$ cắt $(SAB)$ theo $AB$, cắt $(SBC)$ theo $BM$, cắt $SD$ tại một điểm $N$: tứ giác $ABMN$."),
  C(r"Muốn chứng minh ba điểm $M$, $N$, $K$ thẳng hàng, ta có thể chứng minh chúng", "cùng thuộc hai mặt phẳng phân biệt", ["cùng thuộc một mặt phẳng", "không đồng phẳng", "là trọng tâm của ba tam giác"], r"Chúng nằm trên giao tuyến."),
  C(r"Cho tứ diện $ABCD$; $M$, $N$ là trung điểm của $AB$, $CD$. Giao tuyến của $(ABN)$ và $(CDM)$ là", "$MN$", ["$AN$", "$CM$", "$AD$"], r"$M\in AB$, $N\in CD$ đều là điểm chung."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành tâm $O$; $M$ là trung điểm $SB$. Giao điểm của $DM$ với $(SAC)$ là", "trọng tâm tam giác $SBD$", ["trung điểm của $SO$", "điểm $O$", "trung điểm của $DM$"], r"$DM$ cắt $SO$ tại giao hai trung tuyến của tam giác $SBD$."),
  C(r"Trong không gian có 4 đường thẳng đôi một cắt nhau và không cùng đi qua một điểm. Khẳng định nào đúng?", "Cả 4 đường thẳng đồng phẳng", ["Có đúng 3 đường đồng phẳng", "Không có 3 đường nào đồng phẳng", "4 đường thẳng đôi một trùng nhau"], r"Lấy ba đường tạo thành tam giác; đường thứ tư có ít nhất hai điểm chung với mặt phẳng đó."),
  C(r"Một hình chóp có số cạnh nhiều hơn số mặt là 7. Đáy là đa giác bao nhiêu cạnh?", "$8$", ["$7$", "$6$", "$14$"], r"$2n-(n+1)=7$."),
 ], tf=[
  F(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành tâm $O$; $M$, $N$ là trung điểm của $SB$, $SD$." + chopt(cheo=True, them=dict(M=(tg(.5, "S", "B"), "l"), N=(tg(.5, "S", "D"), "r")), dut="M-N S-O"), (r"$MN$ cắt $SO$ tại trung điểm $I$ của $SO$.", 1, r"$MN$ là đường trung bình của tam giác $SBD$."), (r"$I\in(SAC)$.", 1, r"$I\in SO\subset(SAC)$."), (r"Giao tuyến của $(AMN)$ và $(SAC)$ là $AI$.", 1, r"$A$, $I$ là hai điểm chung."), (r"$AI$ cắt $SC$ tại trung điểm của $SC$.", 0, r"$AI$ cắt $SC$ tại $K$ với $SK=\dfrac13SC$.")),
  F(r"Cho tứ diện $ABCD$, $M\in AB$, $N\in AC$ và $MN$ cắt $BC$ tại $K$.", (r"$K\in(BCD)$.", 1, r"$K\in BC$."), (r"$K\in(DMN)$.", 1, r"$K\in MN$."), (r"Giao tuyến của $(DMN)$ và $(BCD)$ là $DK$.", 1, r"Hai điểm chung $D$, $K$."), (r"$K$ nằm giữa $B$ và $C$.", 0, r"$M$, $N$ nằm trong các cạnh $AB$, $AC$ nên đường thẳng $MN$ cắt $BC$ ở ngoài đoạn $BC$.")),
 ], sa=[
  S(r"Cho tam giác $SAC$ có $O$ là trung điểm $AC$, $I$ là trung điểm $SO$. Đường thẳng $AI$ cắt $SC$ tại $K$. Tính tỉ số $\dfrac{KC}{SK}$.", 2, r"Kẻ $OH$ // $AK$ ($H\in SC$): $SK=KH=HC$."),
  S(r"Cho tứ diện $ABCD$; $M$ là trung điểm $AB$, $N\in AC$ với $AN=2NC$. $MN$ cắt $BC$ tại $K$. Tính $\dfrac{KB}{KC}$.", 2, r"Kẻ $CE$ // $AB$ ($E\in MN$). Theo định lí Thalès: $\dfrac{CE}{AM}=\dfrac{CN}{NA}=\dfrac12$. Mà $AM=MB$ nên $\dfrac{KC}{KB}=\dfrac{CE}{MB}=\dfrac12$."),
  S(r"Cho 4 điểm không đồng phẳng. Có bao nhiêu đường thẳng đi qua 2 trong 4 điểm đó?", 6, r"$C_4^2$."),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ có $AB$ và $CD$ cắt nhau tại $E$; $M$ thuộc cạnh $SC$. Tìm giao điểm $N$ của $SD$ với mặt phẳng $(ABM)$ và xác định hình tạo bởi các giao tuyến của $(ABM)$ với các mặt của hình chóp.", r"$E\in AB\subset(ABM)$ và $E\in(SCD)$. Trong $(SCD)$, $EM$ cắt $SD$ tại $N$. Vì $EM\subset(ABM)$ nên $N=SD\cap(ABM)$.<br>Các giao tuyến là $AB$, $BM$, $MN$, $NA$: tứ giác $ABMN$."),
  E(r"Cho tứ diện $SABC$. Lấy $D$, $E$, $F$ lần lượt trên $SA$, $SB$, $SC$ sao cho $DE$ cắt $AB$ tại $I$, $EF$ cắt $BC$ tại $J$, $FD$ cắt $CA$ tại $K$. Chứng minh $I$, $J$, $K$ thẳng hàng.", r"$I$, $J$, $K$ cùng thuộc mặt phẳng $(DEF)$ (vì nằm trên $DE$, $EF$, $FD$) và cùng thuộc $(ABC)$.<br>Hai mặt phẳng này phân biệt nên $I$, $J$, $K$ nằm trên giao tuyến của chúng, do đó thẳng hàng."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
  C(r"Giá đỡ máy ảnh thường có ba chân vì", "ba điểm không thẳng hàng luôn cùng thuộc một mặt phẳng", ["ba chân nhẹ hơn bốn chân", "ba điểm luôn thẳng hàng", "ba chân luôn dài bằng nhau"], r"Đầu ba chân luôn cùng chạm một mặt phẳng."),
  C(r"Hai bức tường phẳng kề nhau của căn phòng gặp nhau theo một đường thẳng. Tính chất nào giải thích điều đó?", "Hai mặt phẳng phân biệt có điểm chung thì có chung một đường thẳng", ["Qua hai điểm có một đường thẳng", "Qua ba điểm không thẳng hàng có một mặt phẳng", "Có bốn điểm không đồng phẳng"], r"Giao tuyến của hai mặt phẳng."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành; $M$, $N$, $P$ là trung điểm của $BC$, $CD$, $SA$. Mặt phẳng $(MNP)$ cắt các mặt của hình chóp tạo thành", "ngũ giác", ["tứ giác", "tam giác", "lục giác"], r"$MN$ cắt $AB$, $AD$ kéo dài tại $E$, $F$; $PE$ cắt $SB$, $PF$ cắt $SD$: ngũ giác."),
 ], tf=[
  F(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành tâm $O$; $M$ là trung điểm của $SC$, $N$ là giao điểm của $SD$ với $(ABM)$." + chopt(cheo=True, them=dict(M=(tg(.5, "S", "C"), "r")), lien="M-B", dut="A-M"), (r"Giao điểm $I$ của $AM$ với $(SBD)$ nằm trên $SO$.", 1, r"$I=AM\cap SO$."), (r"$B$, $I$, $N$ thẳng hàng.", 1, r"Cùng thuộc $(ABM)$ và $(SBD)$."), (r"$N$ là trung điểm của $SD$.", 1, r"$I$ là trọng tâm tam giác $SBD$ nên $BI$ đi qua trung điểm $SD$."), (r"$SI=\dfrac13SO$.", 0, r"$SI=\dfrac23SO$.")),
 ], sa=[
  S(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành; $M$, $N$, $P$ là trung điểm $BC$, $CD$, $SA$. Mặt phẳng $(MNP)$ cắt $SB$ tại $K$. Tính $\dfrac{KS}{KB}$.", 3, r"$MN$ cắt $AB$ tại $E$ với $BE=\dfrac12AB$, $EA=3EB$; $K$ là giao điểm của $PE$ và $SB$. Kẻ $BF$ // $SA$ ($F\in PE$): $\dfrac{BF}{AP}=\dfrac{EB}{EA}=\dfrac13$. Mà $AP=SP$ nên $\dfrac{KB}{KS}=\dfrac{BF}{SP}=\dfrac13$."),
  S(r"Cho tứ diện $ABCD$; $I$, $J$ là trung điểm của $AC$, $BC$; $K\in BD$ với $BK=2KD$. Đường thẳng $JK$ cắt $CD$ tại $E$. Tính $\dfrac{EC}{ED}$.", 2, r"Kẻ $DF$ // $BC$ ($F\in JE$): $\dfrac{DF}{BJ}=\dfrac{KD}{KB}=\dfrac12$. Mà $BJ=CJ$ nên $\dfrac{ED}{EC}=\dfrac{DF}{CJ}=\dfrac12$."),
 ], es=[
  E(r"Cho tứ diện $ABCD$; $I$, $J$ là trung điểm của $AC$, $BC$; $K\in BD$ với $BK=2KD$. Tìm giao điểm của $(IJK)$ với $CD$ và $AD$, từ đó tính $\dfrac{FA}{FD}$ với $F=AD\cap(IJK)$.", r"Trong $(BCD)$: $JK$ cắt $CD$ tại $E$, $E=CD\cap(IJK)$. Kẻ $DG$ // $BC$ ($G\in JE$): $\dfrac{ED}{EC}=\dfrac{DG}{CJ}=\dfrac{DG}{BJ}=\dfrac{KD}{KB}=\dfrac12$.<br>Trong $(ACD)$: $EI$ cắt $AD$ tại $F$, $F=AD\cap(IJK)$.<br>Kẻ $DH$ // $AC$ ($H\in EI$): $\dfrac{DH}{CI}=\dfrac{ED}{EC}=\dfrac12$. Mà $CI=AI$ nên $\dfrac{FD}{FA}=\dfrac{DH}{AI}=\dfrac12$, tức là $\dfrac{FA}{FD}=2$."),
 ]),
]
