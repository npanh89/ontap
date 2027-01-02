# Toan 11 (KNTT, tap 1) - Bai 13. Hai mat phang song song: phieu hoc tap + bai tap
from t11 import *
from hinh11 import *
KEY = "toan11-bai13"
LP, LT = hop(), tru3()
TG = chopt(cheo=True, them=dict(M=(tg(.5, "S", "A"), "r"), N=(tg(.5, "S", "B"), "l"), P=(tg(.5, "S", "C"), "r"), Q=(tg(.5, "S", "D"), "r")), lien="N-P P-Q", dut="M-N M-Q")
CUT = chop3(False, dinh="SABC", them={"A'": (tg(.5, "S", "A"), "l"), "B'": (tg(.5, "S", "B"), "r"), "C'": (tg(.5, "S", "C"), "r")}, lien="A'-B' B'-C'", dut="A'-C'")
PHIEU = [
 chon("dk", "Hoạt động 1. Hai mặt phẳng song song", r"Hai mặt phẳng $(P)$, $(Q)$ song song nếu chúng không có điểm chung.", r"""
  a) Mặt bàn và mặt sàn của lớp học là hình ảnh hai mặt phẳng [[song song|cắt nhau|trùng nhau]].
  b) Nếu $(P)$ chứa hai đường thẳng [[cắt nhau|song song|bất kì]] và cả hai cùng song song với $(Q)$ thì $(P)$ // $(Q)$.
  c) Qua một điểm nằm ngoài $(P)$ có [[đúng một|vô số|hai]] mặt phẳng song song với $(P)$.
  d) Hai mặt phẳng phân biệt cùng song song với mặt phẳng thứ ba thì [[song song với nhau|cắt nhau|vuông góc với nhau]].""", phan=I),
 chon("tc", "Hoạt động 2. Tính chất và định lí Thalès trong không gian", r"Cho $(P)$ // $(Q)$ và hình chóp $S.ABC$ bị cắt bởi mặt phẳng $(A'B'C')$ // $(ABC)$." + CUT, r"""
  a) Nếu một mặt phẳng cắt $(P)$ thì nó [[cũng cắt (Q)|song song với (Q)|không cắt (Q)]] và hai giao tuyến [[song song với nhau|cắt nhau|chéo nhau]].
  b) Trong hình trên, $A'B'$ // [[AB|BC|AC]] và $B'C'$ // [[BC|AB|AC]].
  c) Định lí Thalès: ba mặt phẳng đôi một song song chắn trên hai cát tuyến bất kì các đoạn thẳng tương ứng [[tỉ lệ|bằng nhau|vuông góc]].
  d) Nếu $SA'=2$, $A'A=3$, $SB'=4$ thì $B'B=$ [[6|5|8]]."""),
 chon("lt", "Hoạt động 3. Hình lăng trụ và hình hộp", r"Quan sát hình lăng trụ tam giác $ABC.A'B'C'$ và hình hộp $ABCD.A'B'C'D'$." + LT + LP, r"""
  a) Hai mặt đáy của hình lăng trụ nằm trong hai mặt phẳng [[song song|cắt nhau|vuông góc]].
  b) Các cạnh bên của hình lăng trụ [[song song và bằng nhau|cắt nhau tại một điểm|chéo nhau]], các mặt bên là [[hình bình hành|tam giác|hình thang]].
  c) Hình hộp là hình lăng trụ có đáy là [[hình bình hành|tam giác|hình thang]], có [[6|4|8]] mặt và [[4|2|3]] đường chéo cắt nhau tại trung điểm mỗi đường."""),
 viet("b1", "Bài 1. Chứng minh hai mặt phẳng song song", r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành; $M$, $N$, $P$, $Q$ là trung điểm của $SA$, $SB$, $SC$, $SD$." + TG + r"Chứng minh bốn điểm $M$, $N$, $P$, $Q$ đồng phẳng và $(MNPQ)$ // $(ABCD)$.",
      r"$MN$ // $AB$, $PQ$ // $CD$, $AB$ // $CD$ nên $MN$ // $PQ$: bốn điểm đồng phẳng.<br>$MN$ // $AB$ nên $MN$ // $(ABCD)$; $NP$ // $BC$ nên $NP$ // $(ABCD)$. $MN$, $NP$ cắt nhau trong $(MNPQ)$ nên $(MNPQ)$ // $(ABCD)$.", phan=II),
 viet("b2", "Bài 2. Hình hộp", r"Cho hình hộp $ABCD.A'B'C'D'$." + LP + r"Chứng minh $(A'BD)$ // $(B'D'C)$.",
      r"$BD$ // $B'D'$ (vì $BB'D'D$ là hình bình hành) nên $BD$ // $(B'D'C)$.<br>$A'B$ // $D'C$ (vì $A'D'CB$ là hình bình hành) nên $A'B$ // $(B'D'C)$.<br>$BD$, $A'B$ cắt nhau tại $B$ và nằm trong $(A'BD)$ nên $(A'BD)$ // $(B'D'C)$."),
 viet("vd", "Bài 3. Chiếc kệ sách", r"Một kệ sách có ba tấm ván nằm ngang song song với nhau, khoảng cách theo thanh đứng là 30 cm và 40 cm. Một thanh chéo xiên từ tấm trên xuống tấm dưới dài 84 cm. Tấm ván giữa chia thanh chéo thành hai đoạn dài bao nhiêu?",
      r"Theo định lí Thalès, hai đoạn tỉ lệ với 30 và 40: $84\cdot\dfrac37=36$ (cm) và $84\cdot\dfrac47=48$ (cm).", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Hai mặt phẳng song song khi chúng", "không có điểm chung", ["có một đường thẳng chung", "có một điểm chung", "cùng chứa một đường thẳng"], r"Định nghĩa."),
  C(r"$(P)$ chứa hai đường thẳng $a$, $b$ cùng song song với $(Q)$. Cần thêm điều kiện nào để $(P)$ // $(Q)$?", "$a$ và $b$ cắt nhau", ["$a$ // $b$", "$a$ trùng $b$", "Không cần thêm"], r"Điều kiện song song."),
  C(r"Qua một điểm nằm ngoài $(P)$ có bao nhiêu mặt phẳng song song với $(P)$?", "$1$", ["$0$", "$2$", "Vô số"], r"Tính chất."),
  C(r"Trong hình hộp sau, mặt phẳng $(ABB'A')$ song song với" + LP, "$(DCC'D')$", ["$(ABCD)$", "$(ADD'A')$", "$(BCC'B')$"], r"Hai mặt đối diện."),
  C(r"Cho $(P)$ // $(Q)$, $a\subset(P)$. Khi đó", "$a$ // $(Q)$", ["$a$ cắt $(Q)$", "$a\\subset(Q)$", "$a$ song song với mọi đường thẳng của $(Q)$"], r"$a$ và $(Q)$ không có điểm chung."),
  C(r"Cho $(P)$ // $(Q)$, $(R)$ cắt $(P)$, $(Q)$ theo giao tuyến $a$, $b$. Khi đó", "$a$ // $b$", ["$a$ cắt $b$", "$a$, $b$ chéo nhau", "$a$ trùng $b$"], r"Tính chất."),
  C(r"Các mặt bên của hình lăng trụ là", "hình bình hành", ["tam giác", "hình thang", "hình vuông"], r"Hai cạnh bên song song và bằng nhau."),
  C(r"Hình lăng trụ ngũ giác có bao nhiêu mặt?", "$7$", ["$5$", "$6$", "$10$"], r"5 mặt bên, 2 đáy."),
  C(r"Hình lăng trụ tam giác có bao nhiêu cạnh?" + LT, "$9$", ["$6$", "$12$", "$8$"], r"$3\cdot3$."),
  C(r"Cho tứ diện $SABC$; $M$, $N$, $P$ là trung điểm của $SA$, $SB$, $SC$. $(MNP)$ song song với", "$(ABC)$", ["$(SAB)$", "$(SBC)$", "$(SAC)$"], r"$MN$ // $AB$, $NP$ // $BC$."),
  C(r"Ba mặt phẳng song song cắt đường thẳng $d$ tại $A$, $B$, $C$ và cắt $d'$ tại $A'$, $B'$, $C'$. Biết $AB=2$, $BC=6$, $A'B'=3$. Độ dài $B'C'$ là", "$9$", ["$7$", "$4$", "$6$"], r"$\dfrac{AB}{A'B'}=\dfrac{BC}{B'C'}$."),
  C(r"Hình nào là hình hộp?", "Hình lăng trụ có đáy là hình bình hành", ["Hình chóp có đáy là hình bình hành", "Hình lăng trụ tam giác", "Hình tứ diện"], r"Định nghĩa."),
 ], tf=[
  F(r"Cho hình hộp $ABCD.A'B'C'D'$." + LP, (r"$(ABCD)$ // $(A'B'C'D')$.", 1, r"Hai đáy."), (r"$(A'BD)$ // $(CB'D')$.", 1, r"$BD$ // $B'D'$, $A'B$ // $D'C$."), (r"$(ABB'A')$ // $(BCC'B')$.", 0, r"Cắt nhau theo $BB'$."), (r"Bốn đường chéo cắt nhau tại trung điểm mỗi đường.", 1, r"Tính chất hình hộp.")),
  F(r"Xét các khẳng định sau.", (r"Hai mặt phẳng cùng song song với một đường thẳng thì song song với nhau.", 0, r"Chúng có thể cắt nhau."), (r"Hai mặt phẳng phân biệt cùng song song với mặt phẳng thứ ba thì song song với nhau.", 1, r"Tính chất."), (r"Nếu $(P)$ // $(Q)$ thì mọi đường thẳng trong $(P)$ đều song song với $(Q)$.", 1, r"Không có điểm chung."), (r"Nếu $(P)$ // $(Q)$ thì mọi đường thẳng trong $(P)$ song song với mọi đường thẳng trong $(Q)$.", 0, r"Có thể chéo nhau.")),
 ], sa=[
  S(r"Hình lăng trụ có 18 cạnh thì có bao nhiêu mặt?", 8, r"$3n=18\iff n=6$; $n+2$."),
  S(r"Hình hộp có bao nhiêu cặp mặt song song?", 3, r"Ba cặp mặt đối diện."),
  S(r"Cho hình chóp $S.ABC$, $(P)$ // $(ABC)$ cắt $SA$, $SB$ tại $M$, $N$. Biết $SM=4$, $MA=2$, $AB=9$. Tính $MN$.", 6, r"$\dfrac{MN}{AB}=\dfrac46$."),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ đáy là hình bình hành tâm $O$; $M$, $N$ là trung điểm $SA$, $CD$. Chứng minh $(OMN)$ // $(SBC)$.", r"$OM$ // $SC$ (đường trung bình của tam giác $SAC$) nên $OM$ // $(SBC)$.<br>$ON$ // $BC$ nên $ON$ // $(SBC)$.<br>$OM$, $ON$ cắt nhau tại $O$ nên $(OMN)$ // $(SBC)$."),
  E(r"Cho lăng trụ $ABC.A'B'C'$; $M$, $M'$ là trung điểm $BC$, $B'C'$." + tru3(them={"M": (tg(.5, "B", "C"), "br"), "M'": (tg(.5, "B'", "C'"), "br")}, lien="M-M' A'-M' M'-B", dut="A-M") + r"Chứng minh: a) $AM$ // $A'M'$; &nbsp; b) $(AMC')$ // $(A'M'B)$.", r"a) $MM'$ // $BB'$ // $AA'$ và $MM'=BB'=AA'$ nên $AMM'A'$ là hình bình hành, suy ra $AM$ // $A'M'$.<br>b) $BM$ // $M'C'$, $BM=M'C'$ nên $BMC'M'$ là hình bình hành, $MC'$ // $BM'$.<br>$AM$, $MC'$ cắt nhau tại $M$, lần lượt song song với $A'M'$, $BM'$ nên $(AMC')$ // $(A'M'B)$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Cho tứ diện $ABCD$; $G_1$, $G_2$, $G_3$ là trọng tâm các tam giác $ABC$, $ACD$, $ADB$. $(G_1G_2G_3)$ song song với", "$(BCD)$", ["$(ABC)$", "$(ACD)$", "$(ABD)$"], r"Tỉ số $\dfrac23$ trên ba trung tuyến kẻ từ $A$."),
  C(r"Cho tứ diện $ABCD$; $G_1$, $G_2$, $G_3$ là trọng tâm các tam giác $ABC$, $ACD$, $ADB$. Biết diện tích tam giác $BCD$ bằng 36. Diện tích tam giác $G_1G_2G_3$ là", "$4$", ["$9$", "$16$", "$12$"], r"$G_1G_2=\dfrac23\cdot\dfrac12=\dfrac13$ cạnh tương ứng, diện tích bằng $\dfrac19$."),
  C(r"Cho hình chóp $S.ABCD$, $(P)$ // $(ABCD)$ cắt $SA$ tại $M$ với $SM=\dfrac13SA$. Tứ giác giao tuyến có diện tích bằng bao nhiêu phần diện tích $ABCD$?", r"$\dfrac19$", [r"$\dfrac13$", r"$\dfrac23$", r"$\dfrac49$"], r"Đồng dạng tỉ số $\dfrac13$."),
  C(r"Cho hai hình bình hành $ABCD$, $ABEF$ không đồng phẳng. $(ADF)$ song song với", "$(BCE)$", ["$(ABCD)$", "$(ABEF)$", "$(CDF)$"], r"$AD$ // $BC$, $AF$ // $BE$."),
  C(r"Cho hình hộp $ABCD.A'B'C'D'$. Mặt phẳng $(AB'D')$ song song với", "$(BC'D)$", ["$(A'BD)$", "$(BCA')$", "$(ACC'A')$"], r"$AB'$ // $DC'$, $B'D'$ // $BD$."),
  C(r"Cho hình hộp $ABCD.A'B'C'D'$. Đường chéo $AC'$ cắt $(A'BD)$ tại $G$. Khi đó $\dfrac{AG}{AC'}$ bằng", r"$\dfrac13$", [r"$\dfrac12$", r"$\dfrac14$", r"$\dfrac23$"], r"$G$ là trọng tâm tam giác $A'BD$."),
  C(r"Mặt phẳng cắt hai mặt đối diện của hình hộp thì hai giao tuyến", "song song với nhau", ["cắt nhau", "chéo nhau", "vuông góc với nhau"], r"Hai mặt đối diện song song."),
  C(r"Cho $(P)$ // $(Q)$. Hai đường thẳng song song cắt $(P)$ tại $A$, $B$ và cắt $(Q)$ tại $A'$, $B'$. Khẳng định nào đúng?", "$AA'=BB'$", ["$AA'=AB$", "$AB$ cắt $A'B'$", "$AA'=2BB'$"], r"$AB$ // $A'B'$ nên $ABB'A'$ là hình bình hành."),
 ], tf=[
  F(r"Cho lăng trụ $ABC.A'B'C'$; $M$, $N$, $P$ là trung điểm của $AA'$, $BB'$, $CC'$." + tru3(them=dict(M=(tg(.5, "A", "A'"), "l"), N=(tg(.5, "B", "B'"), "r"), P=(tg(.5, "C", "C'"), "r")), lien="M-N N-P", dut="M-P"), (r"$(MNP)$ // $(ABC)$.", 1, r"$MN$ // $AB$, $NP$ // $BC$."), (r"Tam giác $MNP$ bằng tam giác $ABC$.", 1, r"Các cạnh tương ứng bằng nhau."), (r"$(AB'C')$ // $(A'BC)$.", 0, r"$AB'$ cắt $A'B$."), (r"$(ANC')$ chứa điểm $M$.", 0, r"Giao của $(ANC')$ với $AA'$ chỉ là $A$.")),
  F(r"Cho hình chóp $S.ABCD$ đáy là hình bình hành tâm $O$; $M$, $N$, $P$, $Q$ là trung điểm $SA$, $SB$, $SC$, $SD$." + TG, (r"$(MNP)$ // $(ABCD)$.", 1, r"Đường trung bình."), (r"$(OMN)$ // $(SCD)$.", 1, r"$OM$ // $SC$, $MN$ // $CD$."), (r"$MNPQ$ là hình bình hành.", 1, r"$MN$ // $PQ$, $MN=PQ$."), (r"$(OPQ)$ // $(SAD)$.", 0, r"$PQ$ // $CD$ cắt $(SAD)$.")),
 ], sa=[
  S(r"Cho hình hộp $ABCD.A'B'C'D'$ có $AC'=15$. $AC'$ cắt $(A'BD)$, $(CB'D')$ tại $G$, $G'$. Tính $GG'$.", 5, r"$AG=GG'=G'C'$."),
  S(r"Cho hình chóp $S.ABC$, mặt phẳng song song với $(ABC)$ cắt $SA$, $SB$, $SC$ tại $A'$, $B'$, $C'$. Biết $AB=12$, $A'B'=8$, $BC=9$. Tính $B'C'$.", 6, r"$\dfrac{B'C'}{BC}=\dfrac{A'B'}{AB}=\dfrac8{12}$."),
  S(r"Cho hình chóp $S.ABC$ có diện tích đáy 50. $(P)$ // $(ABC)$ cắt $SA$ tại $M$, $SM=0,6SA$. Tính diện tích hình tam giác tạo thành.", 18, r"$0,36\cdot50$."),
 ], es=[
  E(r"Cho hai hình vuông $ABCD$, $ABEF$ nằm trong hai mặt phẳng khác nhau. $M\in AC$, $N\in BF$ với $AM=BN$. Kẻ $MM'$ // $AB$ ($M'\in AD$), $NN'$ // $AB$ ($N'\in AF$). Chứng minh $M'N'$ // $DF$ và $MN$ // $(DEF)$.", r"$\dfrac{AM'}{AD}=\dfrac{AM}{AC}$, $\dfrac{AN'}{AF}=\dfrac{BN}{BF}$. Vì $AC=BF$, $AM=BN$ nên hai tỉ số bằng nhau, suy ra $M'N'$ // $DF$.<br>$MM'$ // $AB$ // $EF$ nên $(MM'N'N)$ chứa hai đường thẳng cắt nhau $M'N'$, $MM'$ cùng song song với $(DEF)$. Vậy $(MM'N'N)$ // $(DEF)$, do đó $MN$ // $(DEF)$."),
  E(r"Cho hình hộp $ABCD.A'B'C'D'$. Chứng minh $AC'$ đi qua trọng tâm $G_1$ của tam giác $A'BD$.", r"Gọi $O$ là tâm $ABCD$. Trong $(ACC'A')$: $A'O$ cắt $AC'$ tại $G_1$.<br>$AO$ // $A'C'$, $AO=\dfrac12A'C'$ nên $\dfrac{G_1O}{G_1A'}=\dfrac12$. $A'O$ là trung tuyến của tam giác $A'BD$ nên $G_1$ là trọng tâm."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 40, mc=[
  C(r"Một chiếc bánh kem hình hộp được cắt bởi một nhát dao phẳng cắt cả mặt trên và mặt dưới. Hai vết cắt trên hai mặt đó", "song song với nhau", ["cắt nhau", "chéo nhau", "vuông góc với nhau"], r"Mặt phẳng cắt hai mặt phẳng song song."),
  C(r"Cầu thang có các bậc song song và cách đều nhau. Một tay vịn thẳng bị các mặt phẳng chứa bậc thang chắn thành các đoạn", "bằng nhau", ["dài dần", "ngắn dần", "không so sánh được"], r"Định lí Thalès."),
  C(r"Cho hình hộp $ABCD.A'B'C'D'$; $M$, $N$, $P$ là trung điểm $AB$, $B'C'$, $DD'$. $(MNP)$ cắt các mặt hình hộp tạo thành", "lục giác", ["tam giác", "tứ giác", "ngũ giác"], r"Mặt phẳng này đi qua trung điểm của sáu cạnh $AB$, $BB'$, $B'C'$, $C'D'$, $D'D$, $DA$."),
 ], tf=[
  F(r"Một tòa nhà có các sàn song song, cách đều 3 m theo phương thẳng đứng. Một thang cuốn thẳng nối tầng 1 và tầng 3 dài 12 m.", (r"Sàn tầng 2 chia thang cuốn thành hai phần bằng nhau.", 1, r"Định lí Thalès."), (r"Mỗi phần dài 6 m.", 1, r"$12:2$."), (r"Góc giữa thang cuốn và mặt sàn là $30^\circ$.", 1, r"$\sin\alpha=\dfrac6{12}$."), (r"Thang cuốn song song với mặt sàn tầng 2.", 0, r"Cắt mặt sàn tầng 2.")),
 ], sa=[
  S(r"Ba tầng kệ song song cách nhau lần lượt 25 cm và 35 cm. Một thanh giằng xiên dài 72 cm nối tầng trên với tầng dưới. Đoạn nằm giữa tầng trên và tầng giữa dài bao nhiêu cm?", 30, r"$72\cdot\dfrac{25}{60}$.", "cm"),
  S(r"Cắt một hình chóp bằng mặt phẳng song song với đáy rồi bỏ phần chứa đỉnh, ta được hình dạng của một chụp đèn. Chụp đèn có cạnh đáy lớn 30 cm, cạnh đáy nhỏ 12 cm, cạnh bên 24 cm. Kéo dài các cạnh bên thành hình chóp. Cạnh bên của hình chóp dài bao nhiêu cm?", 40, r"$\dfrac{x-24}x=\dfrac{12}{30}$.", "cm"),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ đáy là hình bình hành tâm $O$, tam giác $SBD$ đều, $AC=12$, $BD=8$. Mặt phẳng $(P)$ // $(SBD)$, cắt $AC$ tại $I$ thuộc đoạn $OA$ với $AI=3$. Xác định hình tạo bởi giao tuyến của $(P)$ với hình chóp và tính diện tích hình đó.", r"Qua $I$ kẻ $MN$ // $BD$ ($M\in AB$, $N\in AD$); qua $M$ kẻ $MK$ // $SB$ ($K\in SA$). $(P)$ cắt hình chóp theo tam giác $KMN$ có các cạnh song song với các cạnh của tam giác $SBD$.<br>Tỉ số $\dfrac{AI}{AO}=\dfrac36=\dfrac12$ nên $KMN$ là tam giác đều cạnh 4, diện tích $\dfrac{16\sqrt3}4=4\sqrt3$."),
 ]),
]
