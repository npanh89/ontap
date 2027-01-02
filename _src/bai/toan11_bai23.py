# Toan 11 (KNTT, tap 2) - Bai 23. Duong thang vuong goc voi mat phang: phieu hoc tap + bai tap
from t11 import *
from hinh11 import *
KEY = "toan11-bai23"
S1 = chop4(); S3 = chop3(); LP = hop()
AH = chop4(them=dict(H=(tg(.45, "S", "B"), "l"), K=(tg(.45, "S", "D"), "tr")), dut="A-H A-K", cheo=False)
PHIEU = [
 chon("dn", "Hoạt động 1. Định nghĩa và điều kiện vuông góc", r"Đường thẳng $\Delta$ gọi là vuông góc với mặt phẳng $(P)$ nếu $\Delta$ vuông góc với mọi đường thẳng nằm trong $(P)$.", r"""
  a) Dựng một quyển sách mở trên bàn, gáy sách vuông góc với hai mép dưới của bìa. Khi đó gáy sách [[vuông góc với mặt bàn|song song với mặt bàn|nằm trong mặt bàn]].
  b) Muốn chứng minh $\Delta\perp(P)$, ta chỉ cần chứng minh $\Delta$ vuông góc với [[hai đường thẳng cắt nhau|hai đường thẳng song song|một đường thẳng]] nằm trong $(P)$.
  c) Nếu $\Delta\perp(P)$ và $a\subset(P)$ thì [[Δ ⊥ a|Δ // a|Δ cắt a]].
  d) Nếu một đường thẳng vuông góc với hai cạnh của một tam giác thì nó [[vuông góc với cạnh thứ ba|song song với cạnh thứ ba|đi qua trọng tâm]].""", phan=I),
 chon("cm", "Hoạt động 2. Chứng minh đường thẳng vuông góc với mặt phẳng", r"Cho hình chóp $S.ABCD$ có đáy là hình vuông, $SA\perp(ABCD)$. Chứng minh $BC\perp(SAB)$." + chop4(cheo=False), r"""
  Bước 1. Vì $SA\perp(ABCD)$ và $BC\subset(ABCD)$ nên [[SA ⊥ BC|SA // BC|SC ⊥ BC]].
  Bước 2. Vì $ABCD$ là hình vuông nên [[BC ⊥ AB|BC // AB|BC ⊥ AC]].
  Bước 3. $SA$ và $AB$ là hai đường thẳng [[cắt nhau|song song|chéo nhau]] trong mặt phẳng $(SAB)$.
  Kết luận: $BC\perp$ [[(SAB)|(SBC)|(SAC)]]. Từ đó suy ra $BC\perp$ [[SB|SC|SD]], tức là tam giác $SBC$ vuông tại [[B|C|S]]."""),
 chon("tc", "Hoạt động 3. Liên hệ giữa song song và vuông góc", r"Cho $a$, $b$ là hai đường thẳng phân biệt, $(P)$, $(Q)$ là hai mặt phẳng phân biệt.", r"""
  a) $a\parallel b$ và $a\perp(P)$ thì [[b ⊥ (P)|b // (P)|b ⊂ (P)]].
  b) $a\perp(P)$ và $b\perp(P)$ thì [[a // b|a ⊥ b|a cắt b]].
  c) $(P)\parallel(Q)$ và $a\perp(P)$ thì [[a ⊥ (Q)|a // (Q)|a ⊂ (Q)]].
  d) $a\perp(P)$ và $a\perp(Q)$ thì [[(P) // (Q)|(P) cắt (Q)|(P) trùng (Q)]].
  e) Qua một điểm cho trước có [[đúng một|vô số|hai]] đường thẳng vuông góc với một mặt phẳng cho trước."""),
 viet("b1", "Bài 1. Hình chóp có cạnh bên vuông góc với đáy", r"Cho hình chóp $S.ABCD$ có đáy là hình vuông tâm $O$, $SA\perp(ABCD)$. Chứng minh:<br>a) $CD\perp(SAD)$; &nbsp; b) $BD\perp(SAC)$." + S1,
      r"a) $SA\perp(ABCD)$ nên $SA\perp CD$. $ABCD$ là hình vuông nên $CD\perp AD$. $SA$, $AD$ cắt nhau trong $(SAD)$ nên $CD\perp(SAD)$.<br>b) $SA\perp BD$; $AC\perp BD$ (hai đường chéo hình vuông). $SA$, $AC$ cắt nhau trong $(SAC)$ nên $BD\perp(SAC)$.", phan=II),
 viet("b2", "Bài 2. Đường cao trong tam giác", r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, tam giác $ABC$ vuông tại $B$. Kẻ $AH\perp SB$ tại $H$. Chứng minh $BC\perp(SAB)$ và $AH\perp SC$." + chop3(them=dict(H=(tg(.55, "S", "B"), "tr")), lien="A-H"),
      r"$SA\perp BC$, $AB\perp BC$ nên $BC\perp(SAB)$, suy ra $BC\perp AH$.<br>Lại có $AH\perp SB$, mà $SB$, $BC$ cắt nhau trong $(SBC)$ nên $AH\perp(SBC)$. Vậy $AH\perp SC$."),
 viet("vd", "Bài 3. Dựng cột thẳng đứng", r"Khi dựng cột bóng rổ, người thợ dùng ê ke kiểm tra góc giữa cột và hai đường thẳng kẻ trên sân đi qua chân cột. Vì sao chỉ cần kiểm tra hai đường thẳng (không trùng nhau) là biết cột đã vuông góc với mặt sân?",
      r"Hai đường kẻ trên sân cắt nhau tại chân cột và nằm trong mặt sân. Cột vuông góc với hai đường thẳng cắt nhau của mặt sân nên vuông góc với mặt sân, theo điều kiện đường thẳng vuông góc với mặt phẳng.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
  C(r"Đường thẳng $d$ vuông góc với mặt phẳng $(P)$ khi $d$ vuông góc với", "hai đường thẳng cắt nhau nằm trong $(P)$", ["một đường thẳng nằm trong $(P)$", "hai đường thẳng song song nằm trong $(P)$", "hai đường thẳng phân biệt nằm trong $(P)$"], r"Hai đường thẳng đó phải cắt nhau."),
  C(r"Cho $d\perp(P)$ và $a\subset(P)$. Khẳng định nào đúng?", r"$d\perp a$", [r"$d\parallel a$", r"$d$ cắt $a$", r"$d$ và $a$ chéo nhau"], r"$d$ vuông góc với mọi đường thẳng nằm trong $(P)$."),
  C(r"Qua điểm $O$ cho trước, có bao nhiêu mặt phẳng vuông góc với đường thẳng $d$ cho trước?", "1", ["0", "2", "Vô số"], r"Có đúng một mặt phẳng."),
  C(r"Hai đường thẳng phân biệt cùng vuông góc với một mặt phẳng thì", "song song với nhau", ["vuông góc với nhau", "chéo nhau", "cắt nhau"], r"Tính chất liên hệ giữa quan hệ song song và vuông góc."),
  C(r"Hai mặt phẳng phân biệt cùng vuông góc với một đường thẳng thì", "song song với nhau", ["vuông góc với nhau", "cắt nhau", "trùng nhau"], r"Tính chất liên hệ giữa quan hệ song song và vuông góc."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình chữ nhật, $SA\perp(ABCD)$. Đường thẳng $BC$ vuông góc với mặt phẳng nào?" + S1, "$(SAB)$", ["$(SAC)$", "$(SAD)$", "$(SCD)$"], r"$BC\perp AB$, $BC\perp SA$."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông, $SA\perp(ABCD)$. Khẳng định nào <b>sai</b>?", r"$SC\perp(ABCD)$", [r"$CD\perp(SAD)$", r"$BD\perp(SAC)$", r"$BC\perp(SAB)$"], r"Qua $S$ chỉ có một đường thẳng vuông góc với đáy, đó là $SA$."),
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$. Đường thẳng $AA'$ vuông góc với mặt phẳng nào?" + LP, "$(A'B'C'D')$", ["$(ABB'A')$", "$(BDD'B')$", "$(ACC'A')$"], r"$AA'\perp A'B'$ và $AA'\perp A'D'$."),
  C(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$ và tam giác $ABC$ vuông tại $B$. Số mặt là tam giác vuông của hình chóp là" + S3, "4", ["2", "3", "1"], r"$SAB$, $SAC$ vuông tại $A$; $ABC$ vuông tại $B$; $BC\perp(SAB)$ nên $SBC$ vuông tại $B$."),
  C(r"Nếu $d\perp(P)$ và $d\parallel a$ thì", r"$a\perp(P)$", [r"$a\parallel(P)$", r"$a\subset(P)$", r"$a$ cắt $(P)$ nhưng không vuông góc"], r"Hai đường thẳng song song cùng vuông góc với $(P)$."),
  C(r"Mặt phẳng trung trực của đoạn thẳng $AB$ là mặt phẳng", "vuông góc với $AB$ tại trung điểm của $AB$", ["đi qua trung điểm của $AB$", "vuông góc với $AB$", "chứa $AB$"], r"Theo định nghĩa."),
  C(r"Tập hợp các điểm trong không gian cách đều hai điểm $A$ và $B$ là", "mặt phẳng trung trực của đoạn thẳng $AB$", ["đường trung trực của đoạn thẳng $AB$", "trung điểm của $AB$", "mặt cầu đường kính $AB$"], r"Mở rộng của đường trung trực trong mặt phẳng."),
 ], tf=[
  F(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông tâm $O$, $SA\perp(ABCD)$." + S1, (r"$SA\perp BD$.", 1, r"$BD\subset(ABCD)$."), (r"$BD\perp SC$.", 1, r"$BD\perp(SAC)$."), (r"$SO\perp(ABCD)$.", 0, r"$SA$ là đường duy nhất qua $S$ vuông góc với đáy."), (r"Tam giác $SCD$ vuông tại $D$.", 1, r"$CD\perp(SAD)$ nên $CD\perp SD$.")),
  F(r"Cho các đường thẳng phân biệt $a$, $b$ và mặt phẳng $(P)$.", (r"Nếu $a\parallel(P)$ và $b\perp(P)$ thì $a\perp b$.", 1, r"$a$ song song với một đường thẳng $a'\subset(P)$, mà $b\perp a'$."), (r"Nếu $a\perp(P)$ và $a\perp b$ thì $b\parallel(P)$.", 0, r"$b$ có thể nằm trong $(P)$."), (r"Nếu $a\perp(P)$, $b\perp(P)$ thì $a\parallel b$.", 1, r"Tính chất."), (r"Nếu $a\parallel(P)$, $b\perp a$ thì $b\perp(P)$.", 0, r"$b$ có thể song song hoặc nằm trong $(P)$.")),
 ], sa=[
  S(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh 3, $SA\perp(ABCD)$, $SA=4$. Tính $SB$.", 5, r"Tam giác $SAB$ vuông tại $A$: $SB=\sqrt{16+9}=5$."),
  S(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, $SA=12$, $AB=3$, $BC=4$, $\widehat{ABC}=90^\circ$. Tính $SC$.", 13, r"$AC=5$, $SC=\sqrt{144+25}=13$."),
  S(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông, $SA\perp(ABCD)$. Có bao nhiêu mặt của hình chóp là tam giác vuông?", 4, r"Bốn mặt bên: $SAB$, $SAD$ vuông tại $A$; $SBC$ vuông tại $B$; $SCD$ vuông tại $D$."),
 ], es=[
  E(r"Cho hình chóp $S.ABC$ có đáy là tam giác cân tại $A$, $SA\perp(ABC)$, $M$ là trung điểm $BC$. Chứng minh $BC\perp(SAM)$." + chop3(them=dict(M=(tg(.5, "B", "C"), "br")), lien="S-M", dut="A-M"), r"$SA\perp(ABC)$ nên $SA\perp BC$. Tam giác $ABC$ cân tại $A$ nên $AM\perp BC$.<br>$SA$, $AM$ cắt nhau tại $A$ trong $(SAM)$. Vậy $BC\perp(SAM)$."),
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình thoi tâm $O$, $SA=SC$, $SB=SD$. Chứng minh:<br>a) $SO\perp(ABCD)$; &nbsp; b) $AC\perp(SBD)$." + chop4(False), r"a) $O$ là trung điểm $AC$, $BD$. Tam giác $SAC$ cân nên $SO\perp AC$; tam giác $SBD$ cân nên $SO\perp BD$. Vậy $SO\perp(ABCD)$.<br>b) $AC\perp BD$ (đáy là hình thoi), $AC\perp SO$. Vậy $AC\perp(SBD)$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông, $SA\perp(ABCD)$. Gọi $H$, $K$ là hình chiếu của $A$ trên $SB$, $SD$. Khẳng định nào đúng?" + AH, r"$SC\perp(AHK)$", [r"$SB\perp(AHK)$", r"$SD\perp(AHK)$", r"$SA\perp(AHK)$"], r"$AH\perp(SBC)$ nên $AH\perp SC$; tương tự $AK\perp SC$."),
  C(r"Cho tứ diện $ABCD$ có $AB=AC$, $DB=DC$. Khẳng định nào đúng?", r"$BC\perp AD$", [r"$AB\perp CD$", r"$AC\perp BD$", r"$AB\perp(BCD)$"], r"Gọi $M$ là trung điểm $BC$: $BC\perp AM$, $BC\perp DM$ nên $BC\perp(ADM)$."),
  C(r"Cho tứ diện $OABC$ có $OA$, $OB$, $OC$ đôi một vuông góc. Hình chiếu $H$ của $O$ trên $(ABC)$ là", "trực tâm tam giác $ABC$", ["trọng tâm tam giác $ABC$", "tâm đường tròn ngoại tiếp tam giác $ABC$", "tâm đường tròn nội tiếp tam giác $ABC$"], r"$OA\perp(OBC)$ nên $OA\perp BC$; $OH\perp BC$ nên $BC\perp(OAH)$, suy ra $AH\perp BC$. Tương tự với $BH$."),
  C(r"Cho hình chóp $S.ABC$ có $SA=SB=SC$. Chân đường vuông góc hạ từ $S$ xuống $(ABC)$ là", "tâm đường tròn ngoại tiếp tam giác $ABC$", ["trọng tâm tam giác $ABC$", "trực tâm tam giác $ABC$", "trung điểm của $BC$"], r"Các tam giác vuông $SHA$, $SHB$, $SHC$ bằng nhau nên $HA=HB=HC$."),
  C(r"Cho hình lập phương $ABCD.A'B'C'D'$. Đường thẳng $A'C$ vuông góc với mặt phẳng nào?" + hop(dut="A'-C"), "$(AB'D')$", ["$(A'BD)$", "$(ABCD)$", "$(ACC'A')$"], r"$B'D'\perp(ACC'A')$ nên $B'D'\perp A'C$; $AB'\perp(A'BCD')$ nên $AB'\perp A'C$."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình chữ nhật, $SA\perp(ABCD)$, $AB=a$, $AD=a\sqrt3$, $SA=a$. Độ dài $SC$ là", r"$a\sqrt5$", ["$2a$", r"$a\sqrt3$", r"$a\sqrt6$"], r"$AC=2a$, $SC=\sqrt{a^2+4a^2}=a\sqrt5$."),
  C(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, $ABC$ là tam giác nhọn có trực tâm $H$. Đường thẳng $BH$ vuông góc với mặt phẳng nào?", "$(SAC)$", ["$(SBC)$", "$(SAB)$", "$(SAH)$"], r"$BH\perp AC$ và $BH\perp SA$."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình thang vuông tại $A$ và $D$, $SA\perp(ABCD)$. Khẳng định nào đúng?", r"$CD\perp(SAD)$", [r"$BC\perp(SAB)$", r"$BD\perp(SAC)$", r"$BC\perp(SAC)$"], r"$CD\perp AD$ và $CD\perp SA$."),
 ], tf=[
  F(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, tam giác $ABC$ vuông tại $B$. Kẻ $AH\perp SB$ tại $H$, $AK\perp SC$ tại $K$." + chop3(them=dict(H=(tg(.55, "S", "B"), "bl"), K=(tg(.4, "S", "C"), "tr")), lien="A-H H-K", dut="A-K"), (r"$AH\perp(SBC)$.", 1, r"$AH\perp SB$ và $AH\perp BC$ vì $BC\perp(SAB)$."), (r"$SC\perp(AHK)$.", 1, r"$SC\perp AK$, $SC\perp AH$."), (r"$AK\perp(SBC)$.", 0, r"$AH$ là đường duy nhất qua $A$ vuông góc với $(SBC)$."), (r"Tam giác $AHK$ vuông tại $H$.", 1, r"$AH\perp(SBC)$ nên $AH\perp HK$.")),
  F(r"Cho tứ diện $ABCD$ có $AB\perp(BCD)$ và tam giác $BCD$ vuông cân tại $C$, $AB=BC=a$.", (r"$CD\perp(ABC)$.", 1, r"$CD\perp BC$, $CD\perp AB$."), (r"Tam giác $ACD$ vuông tại $C$.", 1, r"$CD\perp AC$."), (r"$AD=2a$.", 0, r"$BD=a\sqrt2$, $AD=\sqrt{a^2+2a^2}=a\sqrt3$."), (r"$BC\perp AD$.", 0, r"Nếu $BC\perp AD$ thì $BC\perp(ABD)$, suy ra $BC\perp BD$, vô lí.")),
 ], sa=[
  S(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh 2, $SA\perp(ABCD)$, $SA=2$. Gọi $H$ là chân đường cao kẻ từ $A$ của tam giác $SAB$. Tính $AH^2$.", 2, r"$\dfrac1{AH^2}=\dfrac14+\dfrac14=\dfrac12$."),
  S(r"Cho hình hộp chữ nhật có ba kích thước 2; 3; 6. Tính độ dài đường chéo.", 7, r"$\sqrt{4+9+36}=7$."),
  S(r"Cho hình chóp $S.ABC$ có $SA=SB=SC=13$, tam giác $ABC$ vuông tại $A$ có $BC=10$. Tính khoảng cách từ $S$ đến chân đường vuông góc $H$ hạ từ $S$ xuống $(ABC)$.", 12, r"$H$ là trung điểm $BC$, $HB=5$, $SH=\sqrt{169-25}=12$."),
 ], es=[
  E(r"Cho hình lăng trụ $ABC.A'B'C'$ có $AA'\perp(ABC)$, tam giác $ABC$ vuông tại $B$.<br>a) Chứng minh $BC\perp(ABB'A')$.<br>b) Kẻ $AH\perp A'B$ tại $H$. Chứng minh $AH\perp(A'BC)$." + tru3(them=dict(H=(tg(.5, "A'", "B"), "r")), lien="A'-B A-H", dut="A'-C"), r"a) $AA'\perp(ABC)$ nên $AA'\perp BC$; $AB\perp BC$. Vậy $BC\perp(ABB'A')$.<br>b) $AH\subset(ABB'A')$ nên $BC\perp AH$. Kết hợp $AH\perp A'B$ suy ra $AH\perp(A'BC)$."),
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, $SA=a\sqrt2$. Gọi $H$ là hình chiếu của $A$ trên $SC$.<br>a) Tính $SC$ và $AH$.<br>b) $H$ nằm ở vị trí nào trên $SC$?", r"a) $AC=a\sqrt2=SA$ nên tam giác $SAC$ vuông cân tại $A$: $SC=2a$, $AH=a$.<br>b) $H$ là trung điểm của $SC$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 50, mc=[
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, tam giác $SAB$ đều, $SC=a\sqrt2$. Gọi $H$ là trung điểm $AB$. Khẳng định nào đúng?", r"$SH\perp(ABCD)$", [r"$SA\perp(ABCD)$", r"$SC\perp(ABCD)$", r"$SB\perp(ABCD)$"], r"$SB^2+BC^2=2a^2=SC^2$ nên $BC\perp SB$; $BC\perp AB$ nên $BC\perp(SAB)$, suy ra $BC\perp SH$. Mà $SH\perp AB$."),
  C(r"Cho hình lập phương cạnh $a$. Mặt phẳng trung trực của đường chéo $A'C$ cắt hình lập phương theo một hình lục giác đều có cạnh bằng", r"$\dfrac{a\sqrt2}2$", ["$a$", r"$\dfrac a2$", r"$a\sqrt2$"], r"Thiết diện đi qua trung điểm của 6 cạnh, mỗi cạnh lục giác nối hai trung điểm của hai cạnh kề nhau."),
  C(r"Một cây thông cao 8 m mọc thẳng đứng trên mặt đất phẳng. Từ ngọn cây căng một dây xuống điểm cách gốc 6 m. Độ dài dây là", "10 m", ["14 m", "12 m", r"$\sqrt{28}$ m"], r"Cây vuông góc với mặt đất nên $\sqrt{64+36}=10$."),
 ], tf=[
  F(r"Cho tứ diện $OABC$ có $OA$, $OB$, $OC$ đôi một vuông góc, $OH\perp(ABC)$ tại $H$." + chop3(dinh="AOBC"), (r"$OA\perp BC$.", 1, r"$OA\perp(OBC)$."), (r"$BC\perp(OAH)$.", 1, r"$BC\perp OA$, $BC\perp OH$."), (r"$\dfrac1{OH^2}=\dfrac1{OA^2}+\dfrac1{OB^2}+\dfrac1{OC^2}$.", 1, r"Gọi $D=AH\cap BC$: $\dfrac1{OH^2}=\dfrac1{OA^2}+\dfrac1{OD^2}$ và $\dfrac1{OD^2}=\dfrac1{OB^2}+\dfrac1{OC^2}$."), (r"Tam giác $ABC$ có thể là tam giác vuông.", 0, r"$AB^2+AC^2=2OA^2+OB^2+OC^2>BC^2$, tương tự với các góc khác nên tam giác luôn nhọn.")),
 ], sa=[
  S(r"Cho tứ diện $OABC$ có $OA$, $OB$, $OC$ đôi một vuông góc, $OA=OB=OC=\sqrt3$. Tính khoảng cách từ $O$ đến hình chiếu $H$ của $O$ trên $(ABC)$.", 1, r"$\dfrac1{OH^2}=\dfrac13\cdot3=1$."),
  S(r"Cột ăng ten cao 24 m đứng thẳng, được giữ bởi 4 dây cáp nối từ đỉnh cột xuống 4 điểm trên mặt đất, mỗi điểm cách chân cột 7 m. Tổng độ dài 4 dây cáp là bao nhiêu mét?", 100, r"Mỗi dây dài $\sqrt{24^2+7^2}=25$ m, 4 dây dài 100 m.", "m"),
  S(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, $SA=3$, tam giác $ABC$ vuông tại $B$, $AB=4$. Gọi $H$ là hình chiếu của $A$ trên $SB$. Tính $AH$.", 2.4, r"$AH=\dfrac{3\cdot4}5=2,4$."),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, $SA=a$. Gọi $H$, $K$ là hình chiếu của $A$ trên $SB$, $SD$.<br>a) Chứng minh $SC\perp(AHK)$.<br>b) Gọi $I$ là giao điểm của $SC$ với $(AHK)$. Chứng minh $HK\perp AI$.<br>c) Tính diện tích tứ giác $AHIK$." + AH,
    r"a) $BC\perp(SAB)$ nên $BC\perp AH$, mà $AH\perp SB$ nên $AH\perp(SBC)$, suy ra $AH\perp SC$. Tương tự $AK\perp SC$. Vậy $SC\perp(AHK)$.<br>b) $SH=HB$, $SK=KD$ nên $HK\parallel BD$. $BD\perp(SAC)$ nên $HK\perp(SAC)$, suy ra $HK\perp AI$.<br>c) $HK=\dfrac{BD}2=\dfrac{a\sqrt2}2$. $AI\perp SC$: $AI=\dfrac{SA\cdot AC}{SC}=\dfrac{a\cdot a\sqrt2}{a\sqrt3}=\dfrac{a\sqrt6}3$.<br>Diện tích $=\dfrac12HK\cdot AI=\dfrac12\cdot\dfrac{a\sqrt2}2\cdot\dfrac{a\sqrt6}3=\dfrac{a^2\sqrt3}6$."),
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình chữ nhật, $SA\perp(ABCD)$. Chứng minh $SB^2+SD^2=SA^2+SC^2$.", r"$SB^2=SA^2+AB^2$; $SD^2=SA^2+AD^2$; $SC^2=SA^2+AC^2=SA^2+AB^2+AD^2$.<br>$SB^2+SD^2=2SA^2+AB^2+AD^2=SA^2+SC^2$."),
  E(r"Người ta treo một ngọn đèn chùm bằng một sợi dây thẳng đứng từ trần nhà. Trần nhà song song với sàn nhà. Chứng tỏ sợi dây vuông góc với sàn nhà và mọi đường kẻ gạch trên sàn.", r"Dây vuông góc với trần, trần song song với sàn nên dây vuông góc với sàn. Các đường kẻ gạch nằm trong mặt sàn nên đều vuông góc với dây."),
 ]),
]
