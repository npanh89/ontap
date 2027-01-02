# Toan 11 (KNTT, tap 1) - Bai 14. Phep chieu song song: phieu hoc tap + bai tap
from t11 import *
from hinh11 import *
KEY = "toan11-bai14"
LP, LT, BH = hop(), tru3(), chopt(cheo=True)
PHIEU = [
 chon("dn", "Hoạt động 1. Phép chiếu song song", r"Bóng của các chấn song cửa sổ in xuống nền nhà dưới ánh nắng là hình ảnh của phép chiếu song song: tia nắng là phương chiếu, nền nhà là mặt phẳng chiếu.", r"""
  a) Cho mặt phẳng $(P)$ và đường thẳng $\Delta$ cắt $(P)$. Hình chiếu của điểm $M$ theo phương $\Delta$ là giao điểm của $(P)$ với đường thẳng qua $M$ và [[song song hoặc trùng với Δ|vuông góc với Δ|song song với (P)]].
  b) Nếu $M\in(P)$ thì hình chiếu của $M$ là [[chính M|một điểm khác M|không có]].
  c) Trong hình hộp dưới đây, hình chiếu của $A'$ trên $(ABCD)$ theo phương $BB'$ là [[A|B|D]], hình chiếu của đoạn $A'C'$ là [[AC|BD|AB]].""" + "", ghi=LP, phan=I),
 chon("tc", "Hoạt động 2. Tính chất của phép chiếu song song", r"Xét hình chiếu của các đường thẳng, đoạn thẳng không song song và không trùng với phương chiếu.", r"""
  Ba điểm thẳng hàng => [[biến thành ba điểm thẳng hàng|biến thành ba đỉnh của tam giác|biến thành một điểm]]
  Hai đường thẳng song song => [[biến thành hai đường thẳng song song hoặc trùng nhau|biến thành hai đường thẳng cắt nhau|biến thành hai đường thẳng chéo nhau]]
  Trung điểm của đoạn thẳng => [[biến thành trung điểm của đoạn chiếu|có thể không còn là trung điểm]]
  Độ dài đoạn thẳng => [[có thể thay đổi|luôn giữ nguyên]]
  Số đo góc => [[có thể thay đổi|luôn giữ nguyên]]"""),
 chon("bd", "Hoạt động 3. Hình biểu diễn của một hình không gian", r"Hình biểu diễn là hình chiếu song song của hình đó lên một mặt phẳng (hoặc hình đồng dạng với hình chiếu đó).", r"""
  Hình biểu diễn của tam giác đều => [[một tam giác|luôn là tam giác đều|một hình thang]]
  Hình biểu diễn của hình chữ nhật, hình vuông, hình thoi => [[một hình bình hành|luôn là hình chữ nhật|một hình thang có đáy không bằng nhau]]
  Hình biểu diễn của đường tròn => [[một elip hoặc đường tròn|luôn là đường tròn|một hình vuông]]
  Hình biểu diễn của hình thang $AB$ // $CD$, $AB=2CD$ => [[hình thang có đáy này gấp đôi đáy kia|hình thang bất kì|hình bình hành]]"""),
 viet("b1", "Bài 1. Tìm hình chiếu", r"Cho hình lăng trụ $ABC.A'B'C'$, $M$ là trung điểm của $B'C'$." + tru3(them=dict(M=(tg(.5, "B'", "C'"), "br"))) + r"Tìm hình chiếu của tam giác $A'B'M$ trên $(ABC)$ theo phương $AA'$.",
      r"$A'$, $B'$ có hình chiếu là $A$, $B$. $M$ là trung điểm của $B'C'$ nên hình chiếu $N$ của $M$ là trung điểm của $BC$.<br>Hình chiếu của tam giác $A'B'M$ là tam giác $ABN$.", phan=II),
 viet("b2", "Bài 2. Vẽ hình biểu diễn", r"Cho tam giác đều $ABC$ có trọng tâm $G$. Hãy vẽ hình biểu diễn của tam giác, trọng tâm $G$ và đường cao $AH$. Giải thích cách vẽ.",
      r"Vẽ một tam giác $ABC$ bất kì. $H$ là trung điểm của $BC$ (trong tam giác đều, đường cao cũng là trung tuyến).<br>Phép chiếu giữ nguyên tỉ số trên một đường thẳng nên lấy $G$ trên $AH$ với $AG=\dfrac23AH$."),
 viet("vd", "Bài 3. Bóng nắng", r"Buổi trưa, hai cây cột thẳng đứng cao 3 m và 5 m đứng trên sân phẳng. Bóng của cột thấp dài 1,8 m.<br>a) Bóng của hai cột có song song (hoặc cùng nằm trên một đường thẳng) không?<br>b) Bóng của cột cao dài bao nhiêu?",
      r"a) Có, vì hai cột song song và phép chiếu song song biến hai đường thẳng song song thành hai đường thẳng song song hoặc trùng nhau.<br>b) Tỉ số độ dài hai đoạn song song được giữ nguyên: $\dfrac53\cdot1,8=3$ (m).", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 35, mc=[
  C(r"Phép chiếu song song được xác định khi biết", "mặt phẳng chiếu và phương chiếu", ["chỉ mặt phẳng chiếu", "chỉ phương chiếu", "một điểm và hình chiếu của nó"], r"Định nghĩa."),
  C(r"Hình chiếu song song của một đường thẳng không song song với phương chiếu là", "một đường thẳng", ["một điểm", "một mặt phẳng", "một tia"], r"Tính chất."),
  C(r"Hình chiếu song song của một đường thẳng song song với phương chiếu là", "một điểm", ["một đường thẳng", "một đoạn thẳng", "một tia"], r"Mọi điểm có cùng hình chiếu."),
  C(r"Trong hình hộp sau, hình chiếu của $B'$ trên $(ABCD)$ theo phương $CC'$ là" + LP, "$B$", ["$A$", "$C$", "$D$"], r"$BB'$ // $CC'$."),
  C(r"Trong hình hộp sau, hình chiếu của $C'$ trên $(ABCD)$ theo phương $A'B$ là" + LP, "điểm đối xứng với $D$ qua $C$", ["$C$", "$D$", "$B$"], r"$A'B$ // $D'C$. Kẻ $C'E$ // $D'C$ với $E\in DC$ thì $D'C'EC$ là hình bình hành, nên $CE=D'C'=DC$: $C$ là trung điểm của $DE$."),
  C(r"Hình chiếu song song của hai đường thẳng song song có thể là", "hai đường thẳng song song hoặc trùng nhau", ["hai đường thẳng cắt nhau", "hai đường thẳng chéo nhau", "một tam giác"], r"Tính chất."),
  C(r"Phép chiếu song song không nhất thiết giữ nguyên", "độ dài đoạn thẳng", ["tính thẳng hàng", "tính song song (hoặc trùng) của hai đường thẳng song song", "trung điểm của đoạn thẳng"], r"Độ dài có thể thay đổi."),
  C(r"Hình biểu diễn của hình vuông thường là", "hình bình hành", ["hình thang cân", "tam giác", "hình tròn"], r"Giữ tính song song."),
  C(r"Hình nào không thể là hình biểu diễn của hình bình hành?", "Hình thang có hai đáy không bằng nhau", ["Hình chữ nhật", "Hình vuông", "Hình thoi"], r"Hai cặp cạnh đối phải song song."),
  C(r"Điểm $M$ là trung điểm của $AB$; hình chiếu của $A$, $B$, $M$ là $A'$, $B'$, $M'$ ($A'\ne B'$). Khi đó", "$M'$ là trung điểm $A'B'$", ["$M'$ nằm ngoài đoạn $A'B'$", "$M'A'=2M'B'$", "$M'$ trùng $A'$"], r"Giữ tỉ số trên đường thẳng."),
  C(r"Trong lăng trụ sau, hình chiếu của tam giác $A'B'C'$ trên $(ABC)$ theo phương $AA'$ là" + LT, "tam giác $ABC$", ["đoạn $AB$", "điểm $A$", "đoạn $BC$"], r"$AA'$ // $BB'$ // $CC'$."),
  C(r"Hình biểu diễn của đường tròn thường vẽ là", "elip", ["hình vuông", "hình chữ nhật", "hình thoi"], r"Trừ trường hợp đặc biệt vẫn là đường tròn."),
 ], tf=[
  F(r"Xét các tính chất của phép chiếu song song.", (r"Biến ba điểm thẳng hàng thành ba điểm thẳng hàng (phương chiếu không song song với đường thẳng đó).", 1, r"Tính chất."), (r"Biến tam giác đều thành tam giác đều.", 0, r"Chỉ là một tam giác nào đó."), (r"Giữ nguyên tỉ số độ dài của hai đoạn thẳng cùng nằm trên một đường thẳng.", 1, r"Tính chất."), (r"Giữ nguyên số đo góc.", 0, r"Góc có thể thay đổi.")),
  F(r"Cho hình hộp $ABCD.A'B'C'D'$, chiếu lên $(ABCD)$ theo phương $AA'$." + LP, (r"Hình chiếu của $C'$ là $C$.", 1, r"$CC'$ // $AA'$."), (r"Hình chiếu của đoạn $A'B'$ là đoạn $AB$.", 1, r"Hai đầu mút có hình chiếu $A$, $B$."), (r"Hình chiếu của đoạn $BD'$ là đoạn $BD$.", 1, r"$B$ giữ nguyên, $D'$ thành $D$."), (r"Hình chiếu của đoạn $CC'$ là đoạn $CD$.", 0, r"Là điểm $C$.")),
 ], sa=[
  S(r"Cho $A$, $B$, $C$ thẳng hàng với $AB=4$, $BC=6$. Hình chiếu $A'$, $B'$, $C'$ có $A'B'=3$. Tính $B'C'$.", 4.5, r"$\dfrac{A'B'}{B'C'}=\dfrac46$."),
  S(r"Hình thang $ABCD$ có $AB$ // $CD$, $AB=10$, $CD=4$. Trong hình biểu diễn, đáy $A'B'$ dài 5 cm. Đáy $C'D'$ phải vẽ dài bao nhiêu cm?", 2, r"$5\cdot\dfrac4{10}$.", "cm"),
 ], es=[
  E(r"Cho hình hộp $ABCD.A'B'C'D'$, $O'$ là tâm của $A'B'C'D'$. Tìm hình chiếu của $O'$ và của tam giác $A'O'B'$ trên $(ABCD)$ theo phương $AA'$.", r"$A'C'$, $B'D'$ có hình chiếu $AC$, $BD$. $O'$ là trung điểm $A'C'$ nên có hình chiếu là trung điểm $O$ của $AC$.<br>Hình chiếu của tam giác $A'O'B'$ là tam giác $AOB$."),
  E(r"Vẽ hình biểu diễn của hình vuông $ABCD$ cùng trung điểm $M$ của cạnh $AB$ và giao điểm $I$ của $DM$ và $AC$. Nêu cách xác định $I$.", r"Vẽ hình bình hành $ABCD$, $M$ là trung điểm $AB$.<br>$I=DM\cap AC$; vì $AM$ // $CD$, $AM=\dfrac12CD$ nên $AI=\dfrac13AC$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 40, mc=[
  C(r"Cho tứ diện $ABCD$; $M$ là trung điểm $AB$. Hình chiếu của $M$ trên $(BCD)$ theo phương $AC$ là", "trung điểm của $BC$", ["trung điểm của $CD$", "trung điểm của $BD$", "trọng tâm tam giác $BCD$"], r"Đường thẳng qua $M$ song song với $AC$."),
  C(r"Cho tứ diện $ABCD$; $M$ là trung điểm $AB$, $G$ là trọng tâm tam giác $ABC$. Hình chiếu của $G$ trên $(BCD)$ theo phương $AD$ là điểm $G'$ thỏa mãn", "$G'$ là trọng tâm tam giác $BCD$", ["$G'$ là trung điểm $BC$", "$G'$ là trung điểm $CD$", "$G'$ trùng $D$"], r"$A$ thành $D$; trọng tâm tam giác $ABC$ thành trọng tâm tam giác $DBC$."),
  C(r"Cho hình chóp $S.ABCD$ đáy là hình bình hành tâm $O$, $M$ là trung điểm $SC$. Hình chiếu của $M$ trên $(ABCD)$ theo phương $SA$ là" + BH, "$O$", ["$A$", "$C$", "trung điểm $BC$"], r"$OM$ // $SA$."),
  C(r"Hai đường thẳng chéo nhau có thể có hình chiếu song song là", "hai đường thẳng cắt nhau hoặc song song", ["hai đường thẳng chéo nhau", "luôn là hai đường thẳng trùng nhau", "luôn là một điểm và một đường thẳng"], r"Hai hình chiếu cùng nằm trong một mặt phẳng nên không thể chéo nhau."),
  C(r"Hình biểu diễn của lục giác đều $ABCDEF$ tâm $O$ cần bảo đảm", "$ABOF$, $BCDO$ là các hình bình hành", ["các cạnh bằng nhau", "các góc bằng $120^\\circ$", "$ABCDEF$ nội tiếp đường tròn"], r"Giữ tính song song và tỉ số trên các đường song song."),
  C(r"Tam giác $ABC$ vuông tại $A$ có $AB=3$, $AC=4$. Khi vẽ hình biểu diễn, chân đường cao $H$ trên $BC$ phải thỏa mãn", "$BH:HC=9:16$", ["$BH:HC=3:4$", "$BH=HC$", "$AH\\perp BC$ trên hình vẽ"], r"$\dfrac{BH}{HC}=\dfrac{AB^2}{AC^2}$."),
  C(r"Một tam giác có hình chiếu song song là một đoạn thẳng khi", "phương chiếu song song với mặt phẳng chứa tam giác", ["tam giác nằm trong mặt phẳng chiếu", "tam giác song song với mặt phẳng chiếu", "phương chiếu vuông góc với mặt phẳng chiếu"], r"Cả mặt phẳng chứa tam giác được chiếu thành một đường thẳng."),
 ], tf=[
  F(r"Cho hình chóp $S.ABCD$ đáy là hình bình hành tâm $O$. Chiếu lên $(ABCD)$ theo phương $SA$." + BH, (r"Hình chiếu của $S$ là $A$.", 1, r"$SA$ cắt $(ABCD)$ tại $A$."), (r"Hình chiếu của $SC$ là $AC$.", 1, r"$S$ thành $A$, $C$ giữ nguyên."), (r"Hình chiếu của trung điểm $SB$ là trung điểm $AB$.", 1, r"Giữ trung điểm."), (r"Hình chiếu của tam giác $SBD$ là tam giác $OBD$.", 0, r"Là tam giác $ABD$.")),
  F(r"Hình biểu diễn của một tam giác đều $ABC$ là tam giác $A'B'C'$.", (r"$A'B'C'$ có thể là tam giác vuông.", 1, r"Hình biểu diễn là tam giác tùy ý."), (r"Trọng tâm của $ABC$ được biểu diễn bởi trọng tâm của $A'B'C'$.", 1, r"Giữ tỉ số trên trung tuyến."), (r"Tâm đường tròn ngoại tiếp của $ABC$ được biểu diễn bởi tâm đường tròn ngoại tiếp của $A'B'C'$.", 0, r"Được biểu diễn bởi trọng tâm của $A'B'C'$."), (r"Đường cao $AH$ được biểu diễn bởi trung tuyến $A'H'$.", 1, r"$H$ là trung điểm $BC$.")),
 ], sa=[
  S(r"Cho tam giác $ABC$, $M\in BC$ với $BM=3$, $MC=5$. Trong hình biểu diễn, $B'C'=4$ cm. Tính $B'M'$.", 1.5, r"$4\cdot\dfrac38$.", "cm"),
  S(r"Cho tứ diện $ABCD$, $M\in AB$ với $AM=\dfrac13AB$. Hình chiếu của $M$ trên $(BCD)$ theo phương $AC$ là $M'$. Tính $\dfrac{BM'}{BC}$ (làm tròn đến hàng phần trăm).", 0.67, r"$MM'$ // $AC$: $\dfrac{BM'}{BC}=\dfrac{BM}{BA}=\dfrac23$."),
 ], es=[
  E(r"Cho hình hộp $ABCD.A'B'C'D'$; $M$, $N$ là trung điểm của $CD$, $CC'$.<br>a) Xác định hình chiếu của $A'$, $N$ trên $(ABCD)$ theo phương $BB'$.<br>b) Xác định hình chiếu của đoạn $A'M$.", r"a) $A'$ có hình chiếu $A$; $N$ có hình chiếu $C$.<br>b) $M\in(ABCD)$ nên giữ nguyên. Hình chiếu của $A'M$ là đoạn $AM$."),
  E(r"Cho tam giác $ABC$ nằm ngoài $(P)$, hình chiếu song song trên $(P)$ là tam giác $A'B'C'$. Chứng minh hình chiếu của trọng tâm $G$ là trọng tâm của tam giác $A'B'C'$.", r"Gọi $M$ là trung điểm $BC$ thì hình chiếu $M'$ là trung điểm $B'C'$.<br>$G$ thuộc đoạn $AM$, $AG=2GM$ nên hình chiếu $G'$ thuộc đoạn $A'M'$ và $A'G'=2G'M'$. Vậy $G'$ là trọng tâm tam giác $A'B'C'$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 35, mc=[
  C(r"Bóng của một khung cửa sổ hình chữ nhật trên nền nhà dưới ánh nắng (không có cạnh nào song song với tia nắng) thường có dạng", "hình bình hành", ["hình thang không có hai cặp cạnh song song", "tam giác", "hình tròn"], r"Giữ tính song song của các cạnh."),
  C(r"Ánh sáng từ một bóng đèn nhỏ treo trên trần chiếu vật xuống sàn có phải là phép chiếu song song không?", "Không, vì các tia sáng cùng xuất phát từ một điểm", ["Có, vì tia sáng là đường thẳng", "Có, vì sàn là mặt phẳng", "Không, vì sàn không phải mặt phẳng"], r"Các tia không song song."),
  C(r"Một cột cờ cao 9 m có bóng dài 6 m trên sân. Cùng lúc đó, cột thẳng đứng cao 2,4 m có bóng dài", "$1,6$ m", ["$3,6$ m", "$1,2$ m", "$2$ m"], r"$2,4\cdot\dfrac69$."),
 ], tf=[
  F(r"Một bức tranh vẽ căn phòng theo phép chiếu song song. Trên thực tế, sàn nhà hình chữ nhật 6 m × 4 m, có các đường gạch song song với các cạnh.", (r"Trong tranh, sàn nhà là hình bình hành.", 1, r"Giữ tính song song."), (r"Trong tranh, các đường gạch song song vẫn song song.", 1, r"Tính chất."), (r"Trong tranh, tỉ số hai cạnh kề của sàn chắc chắn là $3:2$.", 0, r"Hai cạnh kề không song song nên tỉ số có thể thay đổi."), (r"Điểm chính giữa sàn là giao điểm hai đường chéo của hình bình hành trong tranh.", 1, r"Giữ giao điểm và trung điểm.")),
 ], sa=[
  S(r"Một chiếc thang dựa tường có 9 bậc cách đều. Bóng của đoạn từ bậc 1 đến bậc 9 trên sàn phẳng dài 2,4 m. Bóng của đoạn từ bậc 1 đến bậc 4 dài bao nhiêu mét?", 0.9, r"$2,4\cdot\dfrac38$.", "m"),
  S(r"Cho hình hộp $ABCD.A'B'C'D'$, đáy có diện tích 20. Hình chiếu của tam giác $A'B'D'$ lên $(ABCD)$ theo phương $AC'$ có diện tích bằng bao nhiêu?", 10, r"Mặt phẳng $(A'B'D')$ song song với mặt phẳng chiếu nên hình chiếu bằng tam giác $A'B'D'$, diện tích $\dfrac{20}2$."),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình bình hành tâm $O$; $M$, $N$ là trung điểm của $SB$, $SD$. Xét phép chiếu song song lên $(ABCD)$ theo phương $SA$.<br>a) Xác định hình chiếu của $S$, $M$, $N$.<br>b) Chứng minh hình chiếu của đoạn thẳng $MN$ đi qua trung điểm của $AO$.", r"a) Hình chiếu của $S$ là $A$. $B$, $D$ là hình chiếu của chính nó. Phép chiếu song song giữ nguyên trung điểm nên hình chiếu của $M$ là trung điểm $E$ của $AB$, hình chiếu của $N$ là trung điểm $F$ của $AD$.<br>b) Hình chiếu của $MN$ là $EF$. $EF$ là đường trung bình của tam giác $ABD$. Gọi $I=EF\cap AO$: $EI$ // $BO$, $E$ là trung điểm $AB$ nên $I$ là trung điểm $AO$."),
 ]),
]
