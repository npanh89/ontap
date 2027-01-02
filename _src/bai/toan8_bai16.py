from t8 import doc
KEY, PHIEU, BAI_TAP = doc(16, r"""
== I. Hình thành kiến thức
# c dn Hoạt động 1. Nhận biết đường trung bình
Đường trung bình của tam giác là đoạn thẳng nối trung điểm hai cạnh của tam giác. Trong hình, $M$, $N$, $P$ là trung điểm của $AB$, $AC$, $BC$.@hinh("A 1.5 4;B 0 0;C 5 0;M 0.75 2;N 3.25 2;P 2.5 0","ABCA MN",dut="MP",bang="AM MB;AN NC",vt="M:l;N:r;P:b")@
- a) Đường trung bình ứng với cạnh $BC$ :: [[MN|MP|NP]]
- b) Đường trung bình ứng với cạnh $AC$ :: [[MP|MN|NP]]
- c) Số đường trung bình của một tam giác :: [[3|1|2|6]]
- d) Đoạn nối đỉnh $A$ với $P$ là :: [[đường trung tuyến|đường trung bình|đường cao]]
# c tc Hoạt động 2. Tính chất
$M$, $N$ là trung điểm của $AB$, $AC$.
| a) $\f{AM}{AB}=\f{AN}{AC}=$ [[1/2|1/3|2]] nên theo [[định lí Thalès đảo|tổng ba góc]] thì $MN$ [[song song với|vuông góc với]] $BC$.
| b) $P$ là trung điểm của $BC$. Tương tự $NP // AB$ nên $MNPB$ là [[hình bình hành|hình vuông|hình thang cân]].
| c) Suy ra $MN=BP=$ [[1/2|1/3|2]] $BC$.
! Đường trung bình của tam giác <b>song song</b> với cạnh thứ ba và bằng <b>nửa</b> cạnh ấy.
# c dh Hoạt động 3. Đi qua trung điểm
Tam giác $ABC$, $M$ là trung điểm của $AB$, đường thẳng qua $M$ song song với $BC$ cắt $AC$ tại $N$.
| a) Theo định lí Thalès, $\f{AN}{NC}=\f{AM}{MB}=$ [[1|2|1/2]].
| b) Vậy $N$ là [[trung điểm|một điểm bất kì]] của $AC$ và $MN$ là [[đường trung bình|đường trung tuyến|đường cao]] của tam giác $ABC$.
! Đường thẳng đi qua trung điểm một cạnh và song song với cạnh thứ hai thì đi qua trung điểm cạnh thứ ba.
== II. Luyện tập
# c b1 Bài 1. Tính nhanh
Tam giác $ABC$ có $M$, $N$, $P$ là trung điểm của $AB$, $AC$, $BC$.
- a) $BC=14$ cm, $MN$ bằng :: [[7 cm|28 cm|14 cm]]
- b) $MP=5$ cm, $AC$ bằng :: [[10 cm|2,5 cm|5 cm]]
- c) $∠B=65°$, $∠AMN$ bằng :: [[65°|115°|25°]]
- d) Chu vi $ABC$ là 30 cm, chu vi $MNP$ là :: [[15 cm|10 cm|60 cm]]
# v b2 Bài 2. Tứ giác trung điểm
Cho tứ giác $ABCD$, $E$, $F$, $G$, $H$ là trung điểm của $AB$, $BC$, $CD$, $DA$. Chứng minh $EFGH$ là hình bình hành.
> Tam giác $ABC$ có đường trung bình $EF$: $EF // AC$, $EF=\f{1}{2}AC$.<br>Tam giác $ADC$ có đường trung bình $HG$: $HG // AC$, $HG=\f{1}{2}AC$.<br>Suy ra $EF // HG$, $EF=HG$ nên $EFGH$ là hình bình hành.
# v b3 Bài 3. Tính độ dài
Tam giác $ABC$ cân tại $A$, $AB=10$ cm, $BC=12$ cm. $M$, $N$ là trung điểm của $AB$, $AC$. Tính chu vi tứ giác $BMNC$.
> $MN=\f{1}{2}BC=6$ cm, $BM=NC=5$ cm.<br>Chu vi: $5+6+5+12=28$ (cm).
== III. Vận dụng
# v vd Bài 4. Đo khoảng cách qua hồ
Muốn đo khoảng cách hai điểm $B$, $C$ ở hai bên bờ hồ, người ta chọn điểm $A$ trên bờ, lấy trung điểm $M$ của $AB$, trung điểm $N$ của $AC$ và đo được $MN=45$ m. Tính $BC$. Vì sao cách này thuận tiện?
> $MN$ là đường trung bình của tam giác $ABC$ nên $BC=2MN=90$ (m).<br>Cách này chỉ cần đo các đoạn trên bờ, không phải đo qua mặt hồ.
""", r"""
== cb 40
? Đường trung bình của tam giác là đoạn thẳng
> nối trung điểm hai cạnh của tam giác | nối một đỉnh với trung điểm cạnh đối diện | song song với một cạnh của tam giác | vuông góc với một cạnh tại trung điểm
= Theo định nghĩa: nối trung điểm hai cạnh của tam giác.
? Mỗi tam giác có bao nhiêu đường trung bình?
> 3 | 1 | 2 | 6
= Ba cạnh có ba trung điểm, nối từng đôi được 3 đường.
? Tam giác $ABC$ có $M$, $N$ là trung điểm của $AB$, $AC$, $BC=18$ cm. Độ dài $MN$ là
> 9 cm | 36 cm | 6 cm | 18 cm
= $MN=\f{1}{2}*18=9$ cm.
? Tam giác $ABC$ có đường trung bình $DE // BC$, $DE=6,5$ cm. Độ dài $BC$ là
> 13 cm | 3,25 cm | 6,5 cm | 19,5 cm
= $BC=2*6,5=13$ cm.
? Tam giác $ABC$ có $M$ là trung điểm của $AB$, $MN // BC$ ($N$ thuộc $AC$), $AC=16$ cm. Độ dài $AN$ là
> 8 cm | 4 cm | 16 cm | 6 cm
= $N$ là trung điểm của $AC$ nên $AN=8$ cm.
? Giá trị $x$ trong hình là@hinh("A 1.5 4;B 0 0;C 5 0;M 0.75 2;N 3.25 2","ABCA MN",bang="AM MB;AN NC",ghi="MN:x;BC:7",vt="M:l;N:r")@
> 3,5 | 14 | 7 | 5
= $MN$ là đường trung bình nên $x=7:2=3,5$.
? Tam giác đều cạnh 10 cm. Độ dài mỗi đường trung bình là
> 5 cm | 10 cm | 20 cm | 2,5 cm
= $10:2=5$ cm.
? $M$, $N$ là trung điểm của $AB$, $AC$, $∠C=50°$. Số đo góc $ANM$ là
> 50° | 130° | 40° | 25°
= $MN // BC$ nên $∠ANM=∠C=50°$ (đồng vị).
? $M$, $N$ là trung điểm của $AB$, $AC$, $∠B=70°$. Số đo góc $BMN$ là
> 110° | 70° | 20° | 35°
= $MN // BC$ nên $∠BMN=180°-70°=110°$.
? Tam giác có ba cạnh 6 cm, 8 cm, 12 cm. Chu vi tam giác tạo bởi ba đường trung bình là
> 13 cm | 26 cm | 52 cm | 6,5 cm
= $(6+8+12):2=13$ cm.
? Cho $M$, $N$ là trung điểm của $AB$, $AC$. Tứ giác $BMNC$ là
> hình thang | hình bình hành | hình chữ nhật | hình thoi
= $MN // BC$ và $MN=\f{1}{2}BC$ nên chỉ là hình thang.
? Tam giác $ABC$ <b>cân</b> tại $A$, $M$, $N$ là trung điểm của $AB$, $AC$. Tứ giác $BMNC$ là
> hình thang cân | hình thang vuông | hình bình hành | hình thoi
= Hình thang có $∠B=∠C$ nên là hình thang cân.
? Hai cạnh của tam giác có trung điểm $M$, $N$ với $MN=3x-1$, cạnh thứ ba bằng $4x+4$. Giá trị $x$ là
> 3 | 5 | 1 | 6
= $2(3x-1)=4x+4$, $2x=6$, $x=3$.
? Tam giác $ABC$ có $N$ là trung điểm của $AC$, $P$ là trung điểm của $BC$. Khẳng định đúng là
> $NP // AB$ và $NP=\f{1}{2}AB$ | $NP // BC$ | $NP=\f{1}{2}AC$ | $NP ⊥ AB$
= $NP$ là đường trung bình ứng với cạnh $AB$: $NP // AB$ và $NP=\f{1}{2}AB$.
?? Tam giác $ABC$ có $AB=8$, $AC=10$, $BC=12$; $M$, $N$, $P$ là trung điểm của $AB$, $AC$, $BC$.
+ $MN=6$. :: $12:2=6$.
+ $NP=4$. :: $8:2=4$.
- $MP=6$. :: $MP=10:2=5$.
- Chu vi tam giác $MNP$ bằng 30. :: $6+4+5=15$.
?? Cho tam giác $ABC$, $D$ thuộc $AB$, $E$ thuộc $AC$.
+ Nếu $D$, $E$ là trung điểm của $AB$, $AC$ thì $DE // BC$. :: Tính chất đường trung bình.
+ Nếu $DA=DB$ và $DE // BC$ thì $EA=EC$. :: Đi qua trung điểm một cạnh, song song cạnh thứ hai.
- Nếu $DE // BC$ thì $DE$ là đường trung bình. :: $D$ phải là trung điểm của $AB$.
- Nếu $DE=\f{1}{2}BC$ thì $DE$ luôn là đường trung bình. :: $DE$ có thể không song song với $BC$.
?= Tam giác $ABC$ có $M$, $N$ là trung điểm của $AB$, $AC$, $MN=11$ cm. Tính $BC$. :: 22 :: cm
= $BC=2*11=22$ (cm).
?= Tam giác có chu vi 46 cm. Tính chu vi tam giác có đỉnh là trung điểm ba cạnh. :: 23 :: cm
= $46:2=23$ (cm).
?= Tam giác $ABC$ có $∠A=80°$, $∠B=60°$, $M$, $N$ là trung điểm của $AB$, $AC$. Tính $∠MNC$ (độ). :: 140
= $∠C=40°$; $∠MNC=180°-40°=140°$.
?= Tam giác $ABC$ cân tại $A$, $AB=14$ cm, $M$ là trung điểm của $AB$, $MN // BC$ ($N$ thuộc $AC$). Tính $AN$. :: 7 :: cm
= $N$ là trung điểm của $AC$, $AC=AB=14$ nên $AN=7$ (cm).
?! Tam giác $ABC$ có $AB=9$ cm, $AC=12$ cm, $BC=15$ cm. $D$, $E$ là trung điểm của $AB$, $AC$.<br>a) Tính $DE$.<br>b) Tính chu vi hình thang $BDEC$.
= a) $DE=\f{1}{2}BC=7,5$ (cm).<br>b) $BD=4,5$, $EC=6$. Chu vi: $4,5+7,5+6+15=33$ (cm).
?! Cho tam giác $ABC$, $M$ là trung điểm của $BC$, $MN // AB$ ($N$ thuộc $AC$), $MP // AC$ ($P$ thuộc $AB$). Chứng minh $NP$ là đường trung bình của tam giác $ABC$.
= $MN$ qua trung điểm $M$ của $BC$ và song song với $AB$ nên $N$ là trung điểm của $AC$. Tương tự $P$ là trung điểm của $AB$.<br>Vậy $NP$ là đường trung bình của tam giác $ABC$.
?! Hình bình hành $ABCD$ có $O$ là giao điểm hai đường chéo, $E$ là trung điểm của $BC$, $AB=8$ cm.<br>a) Chứng minh $OE // AB$.<br>b) Tính $OE$.
= a) $O$ là trung điểm của $AC$, $E$ là trung điểm của $BC$ nên $OE$ là đường trung bình của tam giác $ABC$: $OE // AB$.<br>b) $OE=\f{1}{2}AB=4$ (cm).
== lt 45
? Tứ giác $ABCD$ có $AC=10$, $BD=16$. Chu vi tứ giác có đỉnh là trung điểm bốn cạnh là
> 26 | 52 | 13 | 32
= Hai cạnh bằng $\f{AC}{2}=5$, hai cạnh bằng $\f{BD}{2}=8$: $2*(5+8)=26$.
? Hình chữ nhật $ABCD$, trung điểm bốn cạnh là bốn đỉnh của
> hình thoi | hình thang vuông | tam giác | hình chữ nhật có hai cạnh kề khác nhau
= Hai đường chéo bằng nhau nên bốn cạnh của hình trung điểm bằng nhau: hình thoi.
? Hình thoi $ABCD$, trung điểm bốn cạnh là bốn đỉnh của
> hình chữ nhật | hình thang cân không có góc vuông | hình thoi không có góc vuông | hình thang vuông
= Hai đường chéo vuông góc nên hình bình hành trung điểm có một góc vuông: hình chữ nhật.
? Hình thang $ABCD$ ($AB // CD$), $E$, $F$ là trung điểm của $AD$, $AC$, $CD=14$. Độ dài $EF$ là
> 7 | 14 | 28 | 3,5
= $EF$ là đường trung bình của tam giác $ADC$: $EF=14:2=7$.
? Hình thang $ABCD$ có hai đáy $AB=6$, $CD=10$; $E$, $F$ là trung điểm của $AD$, $BC$; $EF$ cắt $AC$ tại $I$ ($I$ là trung điểm của $AC$). Độ dài $EF$ là
> 8 | 16 | 5 | 3
= $EI=\f{10}{2}=5$, $IF=\f{6}{2}=3$, $EF=8$.
? Tam giác $ABC$ có hai trung tuyến $BD$, $CE$ cắt nhau tại $G$; $I$, $K$ là trung điểm của $GB$, $GC$. Khẳng định đúng là
> $EDKI$ là hình bình hành | $DE=2IK$ | $DE ⊥ IK$ | $EDKI$ luôn là hình vuông
= $DE$ và $IK$ cùng song song với $BC$, cùng bằng $\f{1}{2}BC$ nên $EDKI$ là hình bình hành.
? Tam giác $ABC$ có $M$ là trung điểm của $AB$, $N$ thuộc $AC$ với $AN=NC$, diện tích $ABC$ là 40 cm². Diện tích $AMN$ là
> 10 cm² | 20 cm² | 5 cm² | 8 cm²
= Ba đường trung bình chia tam giác thành 4 tam giác bằng nhau: $40:4=10$ cm².
? Tam giác $ABC$ vuông tại $A$, $M$, $N$ là trung điểm của $BC$, $AC$. Góc $MNC$ bằng
> 90° | 45° | 60° | 120°
= $MN // AB$, $AB ⊥ AC$ nên $MN ⊥ AC$, góc bằng 90°.
? Cho tam giác $ABC$, $E$ trên tia đối của tia $AB$ với $AE=AB$, $AM // EC$ ($M$ thuộc $BC$). Khẳng định đúng là
> $M$ là trung điểm của $BC$ | $AM ⊥ BC$ | $AM$ là phân giác góc $A$ | $AM=EC$
= Trong tam giác $BEC$, $A$ là trung điểm của $BE$, $AM // EC$ nên $M$ là trung điểm của $BC$.
? Ba điểm $M$, $N$, $P$ là trung điểm ba cạnh của tam giác $ABC$. Hình vẽ có bao nhiêu hình bình hành (đỉnh lấy trong các điểm $A$, $B$, $C$, $M$, $N$, $P$)?
> 3 | 1 | 2 | 4
= Mỗi đỉnh của tam giác $ABC$ cho một hình bình hành với ba trung điểm: 3 hình.
?? Cho tứ giác $ABCD$ có $AC=BD$; $E$, $F$, $G$, $H$ là trung điểm của $AB$, $BC$, $CD$, $DA$.
+ $EF=\f{1}{2}AC$. :: Đường trung bình của tam giác $ABC$.
+ $EFGH$ là hình thoi. :: $EF=\f{1}{2}AC=\f{1}{2}BD=FG$.
+ $EG ⊥ FH$. :: Hai đường chéo của hình thoi.
- $EG=FH$ với mọi tứ giác như trên. :: Chỉ khi $AC ⊥ BD$ thì $EFGH$ mới là hình vuông.
?? Cho tam giác $ABC$ có đường cao $AH$; $M$, $N$, $P$ là trung điểm của $AB$, $AC$, $BC$ ($H$ khác $P$).
+ $MN // HP$. :: $MN // BC$.
+ $HM=\f{1}{2}AB$. :: Trung tuyến ứng với cạnh huyền của tam giác vuông $AHB$.
+ $MHPN$ là hình thang có $HM=NP$. :: $NP=\f{1}{2}AB=HM$.
- $MN=HP$ với mọi tam giác $ABC$. :: $MN=\f{1}{2}BC$, $HP$ thay đổi theo vị trí của $H$.
?= Tam giác $ABC$ có $BC=24$; $D$, $E$ là trung điểm của $AB$, $AC$; $M$, $N$ là trung điểm của $AD$, $AE$. Tính $MN$. :: 6
= $DE=12$, $MN=\f{1}{2}DE=6$.
?= Tam giác $ABC$ có $G$ là trọng tâm, $BC=9$ cm; $I$, $K$ là trung điểm của $GB$, $GC$. Tính $IK$. :: 4,5 :: cm
= $IK$ là đường trung bình của tam giác $GBC$: $IK=4,5$ (cm).
?= Hình thang $ABCD$ ($AB // CD$) có $AB=7$, $CD=15$; $M$, $N$ là trung điểm của hai đường chéo $AC$, $BD$. Gọi $E$ là trung điểm của $AD$. Tính $MN$. :: 4
= $EM=\f{CD}{2}=7,5$, $EN=\f{AB}{2}=3,5$, $E$, $N$, $M$ thẳng hàng (cùng song song với đáy) nên $MN=7,5-3,5=4$.
?= Tứ giác $ABCD$ có $AC ⊥ BD$, $AC=12$, $BD=18$. Tính diện tích tứ giác có đỉnh là trung điểm bốn cạnh. :: 54
= Là hình chữ nhật có hai cạnh 6 và 9: $6*9=54$.
?! Cho tam giác $ABC$ có trung tuyến $AM$, $D$ thuộc $AC$ với $AD=\f{1}{2}DC$. $BD$ cắt $AM$ tại $I$. Gọi $E$ là trung điểm của $DC$.<br>a) Chứng minh $ME // BD$.<br>b) Chứng minh $I$ là trung điểm của $AM$.
= a) $M$, $E$ là trung điểm của $BC$, $DC$ nên $ME$ là đường trung bình của tam giác $BDC$: $ME // BD$.<br>b) $AD=\f{1}{2}DC=DE$ nên $D$ là trung điểm của $AE$. Trong tam giác $AME$, $DI // EM$ nên $I$ là trung điểm của $AM$.
?! Cho tam giác $ABC$, hai trung tuyến $BD$, $CE$ cắt nhau tại $G$; $I$, $K$ là trung điểm của $GB$, $GC$.<br>a) Chứng minh $DE // IK$ và $DE=IK$.<br>b) Tam giác $ABC$ cần điều kiện gì để $EDKI$ là hình chữ nhật?
= a) $DE$ là đường trung bình của tam giác $ABC$, $IK$ là đường trung bình của tam giác $GBC$: cùng song song với $BC$ và bằng $\f{1}{2}BC$.<br>b) $EDKI$ là hình bình hành. $EI$ là đường trung bình của tam giác $ABG$ nên $EI // AG$. Hình chữ nhật khi $EI ⊥ IK$, tức là $AG ⊥ BC$, khi đó trung tuyến kẻ từ $A$ cũng là đường cao: tam giác $ABC$ cân tại $A$.
?! Một mái nhà hình tam giác cân có khung $ABC$, $BC=8$ m, $AB=AC=5$ m. Người ta gắn thanh nối trung điểm của $AB$ và $AC$, cùng hai thanh nối trung điểm của $BC$ với hai trung điểm đó.<br>a) Tính tổng chiều dài ba thanh gắn thêm.<br>b) Mỗi mét thanh giá 120 nghìn đồng. Tính số tiền mua ba thanh.
= a) Ba thanh là ba đường trung bình: $(8+5+5):2=9$ (m).<br>b) $9*120=1080$ (nghìn đồng), tức là 1 080 000 đồng.
== nc 45
? Tam giác $ABC$ có $AB<AC$, kẻ $BD$ vuông góc với tia phân giác của góc $A$ tại $D$; $M$ là trung điểm của $BC$; $AB=6$, $AC=10$. Độ dài $DM$ là
> 2 | 4 | 3 | 8
= $BD$ cắt $AC$ tại $E$: tam giác $ABE$ cân tại $A$, $D$ là trung điểm của $BE$, $EC=10-6=4$; $DM=\f{1}{2}EC=2$.
? Tứ giác $ABCD$ có $AD=BC$; $M$, $N$, $P$ là trung điểm của $AB$, $CD$, $AC$. Tam giác $MNP$ là
> tam giác cân tại $P$ | tam giác vuông tại $P$ | tam giác đều | tam giác cân tại $M$
= $PM=\f{1}{2}BC$, $PN=\f{1}{2}AD$ nên $PM=PN$: tam giác cân tại $P$.
? Tứ giác $ABCD$ có $AB=6$, $CD=10$; $E$, $F$ là trung điểm của $AD$, $BC$. Giá trị lớn nhất của $EF$ là
> 8 | 16 | 5 | 4
= $K$ là trung điểm của $AC$: $EF<=EK+KF=5+3=8$, xảy ra khi $AB // CD$.
? Tam giác $ABC$ có $H$ là trực tâm; $M$, $N$, $P$, $Q$ là trung điểm của $AB$, $AC$, $HC$, $HB$. Tứ giác $MNPQ$ là
> hình chữ nhật | hình thoi không có góc vuông | hình thang vuông không phải hình chữ nhật | hình bình hành không có góc vuông
= $MN // BC // QP$, $MQ // AH // NP$; $AH ⊥ BC$ nên $MNPQ$ là hình chữ nhật.
? Tam giác đều $ABC$ cạnh 16. Nối trung điểm ba cạnh được tam giác thứ hai, làm tiếp như vậy. Chu vi tam giác thứ tư là
> 6 | 12 | 3 | 24
= Chu vi lần lượt 48, 24, 12, 6.
? Hình bình hành $ABCD$, $M$, $N$ là trung điểm của $AB$, $CD$; $AN$, $CM$ cắt $BD$ tại $E$, $F$. Khẳng định đúng là
> $DE=EF=FB$ | $DE=2EF$ | $EF=\f{1}{2}BD$ | $DE=EF+FB$
= $AMCN$ là hình bình hành nên $AN // CM$; $N$ là trung điểm của $CD$ nên $DE=EF$; tương tự $BF=EF$. Vậy $DE=EF=FB$.
? Tam giác $ABC$ có $D$ là trung điểm của $AC$, $E$ trên $BC$ với $BE=\f{1}{3}BC$, $AE$ cắt $BD$ tại $O$. Tỉ số $\f{BO}{OD}$ là
> 1 | 2 | $\f{1}{2}$ | $\f{1}{3}$
= $K$ là trung điểm của $EC$: $DK // AE$; $E$ là trung điểm của $BK$ nên $O$ là trung điểm của $BD$: tỉ số 1.
? Hình thang $ABCD$ ($AB // CD$, $AB<CD$), đường thẳng qua trung điểm của $AD$ song song với $CD$ cắt $BD$, $AC$ tại $P$, $Q$. Biết $PQ=3$, $AB=4$. Độ dài $CD$ là
> 10 | 7 | 11 | 8
= $PQ=\f{CD-AB}{2}$ nên $CD=2*3+4=10$.
?? Cho tam giác $ABC$ vuông cân tại $A$, $M$ là trung điểm của $BC$, $E$ thuộc $AB$, $F$ thuộc $AC$ với $AE=CF$; $I$ là trung điểm của $EF$.
+ $△AEM=△CFM$. :: $AE=CF$, $∠EAM=∠C=45°$, $AM=CM$.
+ Tam giác $MEF$ vuông cân tại $M$. :: $ME=MF$, $∠EMF=∠AMC=90°$.
+ $IA=IM$. :: Cùng bằng $\f{1}{2}EF$ (trung tuyến của hai tam giác vuông).
- $I$ cố định khi $E$, $F$ thay đổi. :: $I$ chạy trên đường trung trực của $AM$, tức là đường trung bình ứng với cạnh $BC$.
?? Cho tứ giác $ABCD$, $M$, $N$, $P$, $Q$ là trung điểm của $AB$, $BC$, $CD$, $DA$; $I$, $K$ là trung điểm của $AC$, $BD$.
+ $MP$ và $NQ$ cắt nhau tại trung điểm mỗi đoạn. :: $MNPQ$ là hình bình hành.
+ $MI // BC$. :: Đường trung bình của tam giác $ABC$.
+ Nếu $MIPK$ là một tứ giác thì nó là hình bình hành. :: $MI$ và $KP$ cùng song song với $BC$, cùng bằng $\f{1}{2}BC$.
- $IK=\f{1}{2}AB$ với mọi tứ giác $ABCD$. :: Nếu $ABCD$ là hình bình hành thì $I$ trùng với $K$.
?= Tam giác $ABC$ có $AB=12$, $AC=20$. $BD$ vuông góc với tia phân giác góc ngoài tại $A$ ($D$ là chân đường vuông góc), $M$ là trung điểm của $BC$. Tính $DM$. :: 16
= $BD$ cắt đường thẳng $AC$ tại $E$: $AE=AB=12$, $D$ là trung điểm của $BE$; $EC=32$; $DM=16$.
?= Hai điểm $B$, $C$ nằm cùng một phía của đường thẳng $d$, cách $d$ lần lượt 5 cm và 9 cm. Gọi $M$ là trung điểm của $BC$. Tính khoảng cách từ $M$ đến $d$. :: 7 :: cm
= Kẻ $BB'$, $CC'$, $MM'$ vuông góc với $d$. Đường thẳng $MM'$ cắt $BC'$ tại trung điểm $I$ của $BC'$: $MI=\f{1}{2}CC'=4,5$, $IM'=\f{1}{2}BB'=2,5$ nên $MM'=7$ (cm).
?= Tứ giác $ABCD$ có hai đường thẳng $AB$, $CD$ vuông góc với nhau, $AB=CD=8$; $M$, $N$, $I$, $K$ là trung điểm của $AD$, $BC$, $AC$, $BD$. Tính diện tích $MINK$. :: 16
= $MI // CD // KN$, $MK // AB // IN$, $MI=MK=4$, $MI ⊥ MK$: hình vuông cạnh 4, diện tích $4*4=16$.
?! Cho tứ giác $ABCD$ có $AB=CD$; $M$, $N$ là trung điểm của $AD$, $BC$. Đường thẳng $MN$ cắt đường thẳng $AB$, $CD$ tại $E$, $F$. Chứng minh $∠AEM=∠DFM$.
= Gọi $I$ là trung điểm của $BD$. $MI // AB$, $MI=\f{1}{2}AB$; $NI // CD$, $NI=\f{1}{2}CD$.<br>$AB=CD$ nên $IM=IN$, tam giác $IMN$ cân tại $I$: $∠IMN=∠INM$.<br>$MI // AB$ nên $∠IMN=∠AEM$; $NI // CD$ nên $∠INM=∠DFM$. Suy ra $∠AEM=∠DFM$.
?! Cho tam giác $ABC$ có $H$ là trực tâm, $O$ là giao điểm ba đường trung trực, $M$ là trung điểm của $BC$. Trên tia đối của tia $OB$ lấy $K$ với $OK=OB$.<br>a) Chứng minh $AHCK$ là hình bình hành.<br>b) Suy ra $AH=2OM$.
= a) $OB=OC=OK$ nên tam giác $BCK$ vuông tại $C$: $KC ⊥ BC$, mà $AH ⊥ BC$ nên $KC // AH$. Tương tự $KA ⊥ AB$, $CH ⊥ AB$ nên $KA // CH$. Vậy $AHCK$ là hình bình hành.<br>b) $OM$ là đường trung bình của tam giác $BCK$ nên $KC=2OM$; $AH=KC=2OM$.
?! Cho tam giác $ABC$, dựng ra ngoài hai tam giác vuông cân $ABD$, $ACE$ tại $A$. $M$, $N$, $P$ là trung điểm của $BD$, $CE$, $BC$. Chứng minh tam giác $MNP$ vuông cân tại $P$.
= $△ABE=△ADC$ (c.g.c) nên $BE=DC$ và $BE ⊥ DC$.<br>$PM$ là đường trung bình của tam giác $BCD$: $PM // DC$, $PM=\f{1}{2}DC$. $PN$ là đường trung bình của tam giác $BCE$: $PN // BE$, $PN=\f{1}{2}BE$.<br>Suy ra $PM=PN$, $PM ⊥ PN$.
?! Cho hình thang $ABCD$ ($AB // CD$) có $AB+CD=AD$; $M$ là trung điểm của $BC$. Chứng minh $∠AMD=90°$.
= Gọi $E$ là giao điểm của $AM$ và đường thẳng $DC$. $△ABM=△ECM$ (g.c.g) nên $AB=EC$, $AM=ME$.<br>$DE=DC+CE=DC+AB=AD$ nên tam giác $ADE$ cân tại $D$, trung tuyến $DM$ cũng là đường cao: $∠AMD=90°$.
""")
