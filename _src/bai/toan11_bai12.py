# Toan 11 (KNTT, tap 1) - Bai 12. Duong thang va mat phang song song: phieu hoc tap + bai tap
from t11 import *
from hinh11 import *
KEY = "toan11-bai12"
LP, BH = hop(), chopt(cheo=True)
SM = chopt(cheo=True, them=dict(M=(tg(.5, "S", "C"), "r")), lien="M-B M-D", dut="O-M")
PHIEU = [
 chon("vt", "Hoạt động 1. Vị trí tương đối của đường thẳng và mặt phẳng", r"Quan sát hình hộp chữ nhật $ABCD.A'B'C'D'$ và mặt phẳng đáy $(ABCD)$." + LP, r"""
  $A'B'$ và $(ABCD)$ => [[song song|cắt nhau|đường thẳng nằm trong mặt phẳng]]
  $AA'$ và $(ABCD)$ => [[cắt nhau|song song|đường thẳng nằm trong mặt phẳng]]
  $AC$ và $(ABCD)$ => [[đường thẳng nằm trong mặt phẳng|song song|cắt nhau]]
  a) Đường thẳng song song với mặt phẳng khi chúng [[không có điểm chung|có một điểm chung|có hai điểm chung]].""", phan=I),
 chon("dk", "Hoạt động 2. Điều kiện để đường thẳng song song với mặt phẳng", r"Nếu $a\not\subset(P)$ và $a$ song song với một đường thẳng $b$ nằm trong $(P)$ thì $a$ // $(P)$.<br>Cho hình chóp $S.ABCD$ có đáy là hình bình hành tâm $O$, $M$ là trung điểm của $SC$." + SM, r"""
  a) $AB$ // $CD$, $CD\subset(SCD)$, $AB\not\subset(SCD)$ nên $AB$ song song với [[(SCD)|(SAB)|(SBC)]].
  b) $OM$ là đường trung bình của tam giác $SAC$ nên $OM$ // [[SA|SC|SB]].
  c) Vì $OM\subset(MBD)$ nên $SA$ song song với [[(MBD)|(SBC)|(SCD)]]."""),
 chon("tc", "Hoạt động 3. Tính chất", r"Cho $a$ // $(P)$.", r"""
  a) Nếu mặt phẳng $(Q)$ chứa $a$ và cắt $(P)$ theo giao tuyến $b$ thì $b$ [[song song với|cắt|chéo với]] $a$.
  b) Nếu hai mặt phẳng phân biệt cùng song song với $a$ và cắt nhau thì giao tuyến của chúng [[song song với a|cắt a|chéo với a]].
  c) Cho hai đường thẳng chéo nhau $a$, $b$. Có [[đúng một|vô số|không có]] mặt phẳng chứa $a$ và song song với $b$."""),
 viet("b1", "Bài 1. Chứng minh đường thẳng song song với mặt phẳng", r"Cho tứ diện $ABCD$; $G_1$, $G_2$ là trọng tâm các tam giác $ABC$, $ABD$. Chứng minh $G_1G_2$ // $(BCD)$ và $G_1G_2$ // $(ACD)$.",
      r"Gọi $M$ là trung điểm $AB$: $\dfrac{MG_1}{MC}=\dfrac{MG_2}{MD}=\dfrac13$ nên $G_1G_2$ // $CD$.<br>$CD$ nằm trong $(BCD)$ và $(ACD)$, còn $G_1G_2$ không nằm trong hai mặt phẳng này. Vậy $G_1G_2$ song song với cả hai.", phan=II),
 viet("b2", "Bài 2. Tìm giao tuyến", r"Cho tứ diện $ABCD$, $M$ thuộc cạnh $AC$. Mặt phẳng $(P)$ qua $M$, song song với $AB$ và $CD$. Tìm giao tuyến của $(P)$ với các mặt của tứ diện. Hình tạo thành là hình gì?",
      r"$(P)$ // $AB$ nên $(P)\cap(ABC)=MN$ với $MN$ // $AB$, $N\in BC$.<br>$(P)$ // $CD$ nên $(P)\cap(BCD)=NE$ // $CD$, $E\in BD$; $(P)\cap(ACD)=MF$ // $CD$, $F\in AD$. Giao tuyến với $(ABD)$ là $EF$ // $AB$.<br>$MN$ // $EF$, $NE$ // $MF$: $MNEF$ là hình bình hành."),
 viet("vd", "Bài 3. Cánh cửa và bức tường", r"a) Khi mở một cánh cửa, mép ngoài của cánh cửa có song song với bức tường chứa bản lề không? Vì sao?<br>b) Người thợ treo một thanh xà bằng hai dây dài bằng nhau từ trần nhà phẳng. Thanh xà có song song với trần không?",
      r"a) Có. Mép ngoài song song với trục bản lề, trục bản lề nằm trong tường, mép ngoài không nằm trong tường.<br>b) Hai dây thẳng đứng nên song song, dài bằng nhau: tứ giác tạo bởi hai dây, thanh xà và đoạn thẳng trên trần là hình bình hành. Thanh xà song song với đoạn thẳng trên trần nên song song với trần.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Đường thẳng $a$ song song với mặt phẳng $(P)$ khi", "chúng không có điểm chung", ["chúng có một điểm chung", "chúng có hai điểm chung", "$a$ song song với một đường thẳng bất kì"], r"Định nghĩa."),
  C(r"Nếu $a\not\subset(P)$, $a$ // $b$ và $b\subset(P)$ thì", "$a$ // $(P)$", ["$a$ cắt $(P)$", "$a\\subset(P)$", "$a\\perp(P)$"], r"Điều kiện song song."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành. Đường thẳng $AB$ song song với mặt phẳng" + BH, "$(SCD)$", ["$(SBC)$", "$(SAD)$", "$(SAC)$"], r"$AB$ // $CD$."),
  C(r"Với hình chóp $S.ABCD$ đáy là hình bình hành, $AD$ song song với mặt phẳng" + BH, "$(SBC)$", ["$(SCD)$", "$(SAB)$", "$(SBD)$"], r"$AD$ // $BC$."),
  C(r"Cho hình hộp chữ nhật sau. $AA'$ song song với mặt phẳng nào?" + LP, "$(BCC'B')$", ["$(ABCD)$", "$(A'B'C'D')$", "$(ABB'A')$"], r"$AA'$ // $BB'$."),
  C(r"Cho tứ diện $ABCD$; $M$, $N$ là trung điểm $AB$, $AC$. Đường thẳng $MN$ song song với", "$(BCD)$", ["$(ABC)$", "$(ABD)$", "$(ACD)$"], r"$MN$ // $BC$."),
  C(r"Cho $a$ // $(P)$, $a\subset(Q)$, $(P)\cap(Q)=b$. Khi đó", "$a$ // $b$", ["$a$ cắt $b$", "$a$, $b$ chéo nhau", "$a$ trùng $b$"], r"Tính chất."),
  C(r"Cho hai đường thẳng chéo nhau $a$, $b$. Có bao nhiêu mặt phẳng chứa $a$ và song song với $b$?", "$1$", ["$0$", "$2$", "Vô số"], r"Tính chất."),
  C(r"Nếu $a$ // $(P)$ thì số đường thẳng nằm trong $(P)$ và song song với $a$ là", "vô số", ["$1$", "$0$", "$2$"], r"Các đường song song với $b\subset(P)$, $b$ // $a$."),
  C(r"Đường thẳng và mặt phẳng có bao nhiêu vị trí tương đối?", "$3$", ["$2$", "$4$", "$1$"], r"Nằm trong, cắt, song song."),
  C(r"Cho hình chóp $S.ABCD$ đáy là hình bình hành tâm $O$, $M$ là trung điểm $SC$. $OM$ song song với" + SM, "$(SAB)$", ["$(SBC)$", "$(SCD)$", "$(ABCD)$"], r"$OM$ // $SA$, $SA\subset(SAB)$."),
  C(r"Hai mặt phẳng phân biệt cắt nhau và cùng song song với $a$. Giao tuyến của chúng", "song song với $a$", ["cắt $a$", "chéo với $a$", "vuông góc với $a$"], r"Hệ quả."),
 ], tf=[
  F(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành tâm $O$, $M$ là trung điểm $SC$." + SM, (r"$OM$ // $(SAD)$.", 1, r"$OM$ // $SA$."), (r"$SA$ // $(MBD)$.", 1, r"$SA$ // $OM$."), (r"$CD$ // $(SAB)$.", 1, r"$CD$ // $AB$."), (r"$BD$ // $(SAC)$.", 0, r"$BD$ cắt $(SAC)$ tại $O$.")),
  F(r"Xét các khẳng định sau.", (r"Nếu $a$ // $(P)$ thì $a$ song song với mọi đường thẳng nằm trong $(P)$.", 0, r"Có thể chéo nhau."), (r"Nếu $a$ // $(P)$ thì trong $(P)$ có đường thẳng song song với $a$.", 1, r"Giao tuyến của $(P)$ với một mặt phẳng chứa $a$."), (r"Hai đường thẳng cùng song song với một mặt phẳng thì song song với nhau.", 0, r"Có thể cắt nhau hoặc chéo nhau."), (r"Nếu $a$ // $b$ và $b$ // $(P)$ thì $a$ // $(P)$ hoặc $a\subset(P)$.", 1, r"Tính chất.")),
 ], sa=[
  S(r"Trong hình hộp chữ nhật $ABCD.A'B'C'D'$, có bao nhiêu mặt của hình hộp chữ nhật song song với cạnh $AB$?", 2, r"$(CDD'C')$ và $(A'B'C'D')$."),
  S(r"Cho tứ diện $ABCD$, $M$ thuộc $BC$ với $BM=2MC$, $N$ thuộc $BD$ và $MN$ // $(ACD)$. Tính $\dfrac{BN}{ND}$.", 2, r"$MN$ // $CD$."),
  S(r"Cho hình chóp $S.ABCD$ đáy là hình bình hành, $M\in SA$, $SM=3$, $SA=9$, $N\in SB$, $SB=12$, $MN$ // $(ABCD)$. Tính $SN$.", 4, r"$MN$ // $AB$: $SN=\dfrac13\cdot12$."),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành; $M$, $N$ là trung điểm $AB$, $CD$; $P$ là trung điểm $SA$. Chứng minh: a) $MN$ // $(SBC)$; &nbsp; b) $SB$ // $(MNP)$; &nbsp; c) $SC$ // $(MNP)$.", r"a) $MN$ // $BC$, $BC\subset(SBC)$, $MN\not\subset(SBC)$.<br>b) $MP$ là đường trung bình của tam giác $SAB$: $SB$ // $MP$ nên $SB$ // $(MNP)$.<br>c) $MN$ cắt $AC$ tại trung điểm $O$ của $AC$ nên $OP$ // $SC$, $OP\subset(MNP)$. Vậy $SC$ // $(MNP)$."),
  E(r"Cho hình chóp $S.ABCD$ đáy là hình thang, $AB$ // $CD$. Tìm giao tuyến của $(SAB)$ với $(MCD)$, trong đó $M$ thuộc cạnh $SA$.", r"$CD$ // $AB$ nên $CD$ // $(SAB)$. $(MCD)$ chứa $CD$ và có điểm chung $M$ với $(SAB)$ nên giao tuyến là đường thẳng qua $M$, song song với $AB$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Cho hình chóp $S.ABCD$ đáy là hình bình hành, $G$ là trọng tâm tam giác $SAB$, $M\in AD$ với $AD=3AM$. Đường thẳng $MG$ song song với", "$(SCD)$", ["$(SAC)$", "$(SBC)$", "$(SBD)$"], r"$I$ là trung điểm $AB$, $IM$ cắt $CD$ tại $K$: $\dfrac{IM}{IK}=\dfrac13=\dfrac{IG}{IS}$ nên $GM$ // $SK$."),
  C(r"Cho tứ diện $ABCD$, $G$ là trọng tâm tam giác $ABD$, $M\in BC$ với $MB=2MC$. Đường thẳng $MG$ song song với", "$(ACD)$", ["$(ABC)$", "$(BCD)$", "$(ABD)$"], r"$E$ là trung điểm $AD$: $\dfrac{BG}{BE}=\dfrac{BM}{BC}=\dfrac23$ nên $MG$ // $CE$."),
  C(r"Cho tứ diện $ABCD$; $(P)$ qua trung điểm $M$ của $AB$, song song với $AC$ và $BD$. $(P)$ cắt tứ diện theo", "hình bình hành", ["tam giác", "hình thang có đáy không bằng nhau", "ngũ giác"], r"Các cạnh song song với $AC$ và $BD$."),
  C(r"Cho hai hình bình hành $ABCD$ và $ABEF$ không đồng phẳng, tâm $O$ và $O'$. $OO'$ song song với", "$(ADF)$ và $(BCE)$", ["$(ABCD)$ và $(ABEF)$", "chỉ $(ADF)$", "$(CDF)$ và $(ABE)$"], r"$OO'$ // $DF$ và $OO'$ // $CE$."),
  C(r"Cho hình chóp $S.ABCD$ đáy là hình bình hành; $(P)$ chứa $CD$, cắt $SA$, $SB$ tại $M$, $N$. Tứ giác $MNCD$ là", "hình thang", ["hình bình hành", "hình chữ nhật", "hình vuông"], r"$MN$ // $CD$, $MN<CD$."),
  C(r"Cho hình chóp $S.ABC$, $M\in SA$ với $SM=\dfrac25SA$; $(P)$ qua $M$, song song với $AB$, $AC$ cắt $SB$, $SC$ tại $N$, $K$. Tỉ số $\dfrac{NK}{BC}$ bằng", r"$\dfrac25$", [r"$\dfrac35$", r"$\dfrac23$", r"$\dfrac4{25}$"], r"Định lí Thalès."),
  C(r"Cho tam giác $SAC$ có $O$ là trung điểm $AC$. Mặt phẳng $(P)$ chứa $BO$ và song song với $SA$ cắt $SC$ tại $N$. Khi đó", "$N$ là trung điểm $SC$", ["$SN=2NC$", "$SN=\\dfrac13SC$", "$N$ trùng $S$"], r"$ON$ // $SA$."),
  C(r"Cho hình chóp $S.ABCD$ đáy là hình bình hành tâm $O$, $N$ là trung điểm $OC$. $(P)$ qua $N$ song song với $SA$ và $BD$. $(P)$ cắt $SC$ tại $K$, tỉ số $\dfrac{CK}{CS}$ bằng", r"$\dfrac14$", [r"$\dfrac12$", r"$\dfrac13$", r"$\dfrac34$"], r"$NK$ // $SA$, $CN=\dfrac14CA$."),
 ], tf=[
  F(r"Cho hình chóp $S.ABCD$ đáy là hình thang, $AB$ // $CD$, $AB=2CD$; $M$ là trung điểm $SA$, $O=AC\cap BD$.", (r"$DM$ // $(SBC)$.", 1, r"Gọi $N$ là trung điểm $SB$: $MN$ // $AB$ // $CD$, $MN=CD$ nên $DM$ // $CN$."), (r"$CD$ // $(SAB)$.", 1, r"$CD$ // $AB$."), (r"$OA=2OC$.", 1, r"$\dfrac{OA}{OC}=\dfrac{AB}{CD}$."), (r"$OM$ // $(SCD)$.", 0, r"$\dfrac{AM}{AS}=\dfrac12\ne\dfrac{AO}{AC}=\dfrac23$ nên $OM$ không song song với $SC$; $OM$ nằm trong $(SAC)$ và cắt $SC$.")),
  F(r"Cho tứ diện $ABCD$ có $AB=6$, $CD=9$. $(P)$ song song với $AB$ và $CD$, cắt $AC$ tại $M$ với $AM=\dfrac13AC$.", (r"$(P)$ cắt tứ diện theo một hình bình hành.", 1, r"Hai cặp cạnh đối song song."), (r"Cạnh song song với $CD$ bằng 3.", 1, r"$\dfrac13\cdot9$."), (r"Cạnh song song với $AB$ bằng 2.", 0, r"$\dfrac23\cdot6=4$."), (r"Chu vi hình bình hành bằng 14.", 1, r"$2(3+4)$.")),
 ], sa=[
  S(r"Cho tứ diện $ABCD$ có $AB=CD=10$. Mặt phẳng song song với $AB$ và $CD$ cắt tứ diện theo một hình bình hành. Tính chu vi hình đó.", 20, r"Hai cạnh kề có tổng bằng 10."),
  S(r"Cho hình chóp $S.ABCD$ đáy là hình bình hành, $M\in SC$ và $SA$ // $(MBD)$. Biết $SC=14$. Tính $SM$.", 7, r"$M$ là trung điểm $SC$."),
  S(r"Cho hình chóp $S.ABCD$ đáy là hình thang, $AD$ // $BC$, $AD=3BC$, $M\in SD$ và $SB$ // $(MAC)$. Tính $\dfrac{MD}{MS}$.", 3, r"$O=AC\cap BD$, $OM$ // $SB$: $\dfrac{MD}{MS}=\dfrac{OD}{OB}=3$."),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ đáy là hình bình hành tâm $O$. Mặt phẳng $(P)$ qua $O$, song song với $AB$ và $SC$. Xác định giao tuyến của $(P)$ với các mặt của hình chóp. Hình tạo thành là hình gì?", r"Qua $O$ kẻ $MN$ // $AB$ ($M\in AD$, $N\in BC$ là các trung điểm). Kẻ $NE$ // $SC$, $E\in SB$ là trung điểm $SB$. $(P)\cap(SAB)=EF$ // $AB$, $F$ là trung điểm $SA$.<br>$MN$ // $EF$, $EF=\dfrac12MN$ nên $MNEF$ là hình thang."),
  E(r"Cho hai hình bình hành $ABCD$, $ABEF$ nằm trong hai mặt phẳng khác nhau. $M\in AC$, $N\in BF$ sao cho $AC=3AM$, $BF=3BN$. Gọi $H\in AB$ với $AB=3AH$, $K\in AB$ với $AB=3BK$. Chứng minh $MH$ // $(BCE)$ và $NK$ // $(ADF)$.", r"$\dfrac{AM}{AC}=\dfrac{AH}{AB}=\dfrac13$ nên $MH$ // $BC$, $BC\subset(BCE)$, $MH\not\subset(BCE)$. Vậy $MH$ // $(BCE)$.<br>$\dfrac{BN}{BF}=\dfrac{BK}{BA}=\dfrac13$ nên $NK$ // $AF$, $AF\subset(ADF)$, $NK\not\subset(ADF)$. Vậy $NK$ // $(ADF)$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 40, mc=[
  C(r"Một thanh xà ngang song song với mặt sàn. Bóng của thanh xà dưới ánh nắng chiếu thẳng đứng trên sàn là một đoạn thẳng", "song song với thanh xà", ["vuông góc với thanh xà", "cắt thanh xà", "chéo với thanh xà"], r"Mặt phẳng chứa thanh xà và tia nắng cắt sàn theo giao tuyến song song với thanh xà."),
  C(r"Muốn kiểm tra thước thẳng $AB$ song song với mặt bàn, cách nào đúng?", "Đo khoảng cách từ $A$ và $B$ đến mặt bàn, thấy bằng nhau và cùng phía", ["Chỉ cần đo khoảng cách từ $A$", "Thấy $AB$ không chạm bàn", "Đo độ dài $AB$"], r"Hai khoảng cách bằng nhau, cùng phía thì $AB$ song song với mặt bàn."),
  C(r"Cho tứ diện $ABCD$ có $AB=8$, $CD=12$. Mặt phẳng song song với $AB$, $CD$ cắt tứ diện theo hình thoi có cạnh", "$4,8$", ["$5$", "$10$", "$4$"], r"$\dfrac x8+\dfrac x{12}=1$."),
 ], tf=[
  F(r"Cho hình lăng trụ đứng tam giác $ABC.A'B'C'$; $M$ là trung điểm $BC$." + tru3(them=dict(M=(tg(.5, "B", "C"), "br")), dut="A-M"), (r"$BB'$ // $(ACC'A')$.", 1, r"$BB'$ // $AA'$."), (r"$A'B$ // $(AMC')$.", 1, r"Gọi $I=AC'\cap A'C$: $IM$ // $A'B$."), (r"$B'C'$ // $(ABC)$.", 1, r"$B'C'$ // $BC$."), (r"$A'M$ // $(BCC'B')$.", 0, r"$M$ thuộc $(BCC'B')$.")),
 ], sa=[
  S(r"Một khung trại dạng hình chóp có đỉnh $S$, đáy $ABC$ là tam giác có $AB=6$ m. Người ta căng một sợi dây $MN$ song song với mặt đất, $M\in SA$, $N\in SB$, $SM=\dfrac23SA$. Dây dài bao nhiêu mét?", 4, r"$MN$ // $AB$, $MN=\dfrac23\cdot6$.", "m"),
  S(r"Cho tứ diện đều cạnh 12. $(P)$ song song với hai cạnh đối và đi qua trung điểm của một cạnh khác. $(P)$ cắt tứ diện theo một hình vuông. Tính diện tích hình đó.", 36, r"Cạnh bằng 6."),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ đáy là hình bình hành. $M$, $N$ là trọng tâm của các tam giác $SAB$, $SBC$. Chứng minh $MN$ // $(ABCD)$ và tìm giao tuyến của $(BMN)$ với $(ABCD)$.", r"Gọi $E$, $F$ là trung điểm $AB$, $BC$: $\dfrac{SM}{SE}=\dfrac{SN}{SF}=\dfrac23$ nên $MN$ // $EF$ // $AC$, do đó $MN$ // $(ABCD)$.<br>Giao tuyến của $(BMN)$ và $(ABCD)$ là đường thẳng qua $B$, song song với $MN$, tức là song song với $AC$."),
 ]),
]
