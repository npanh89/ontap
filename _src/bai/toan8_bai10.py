from t8 import doc
KEY, PHIEU, BAI_TAP = doc(10, r"""
== I. Hình thành kiến thức
# c nb Hoạt động 1. Tứ giác lồi
Tứ giác $ABCD$ gồm bốn đoạn thẳng $AB$, $BC$, $CD$, $DA$, trong đó không có hai đoạn nào nằm trên cùng một đường thẳng.@hinh("A 0.8 3;B 4 3.4;C 5 0.3;D 0 0","ABCDA",dut="AC BD")@
- a) Hai đỉnh kề nhau :: [[A và B|A và C|B và D]]
- b) Hai đỉnh đối nhau :: [[A và C|A và B|C và D]]
- c) Hai đường chéo :: [[AC và BD|AB và CD|AD và BC]]
- d) Hai cạnh đối :: [[AB và CD|AB và BC|AC và BD]]
! Tứ giác lồi luôn nằm về một phía của đường thẳng chứa bất kì cạnh nào. Từ nay nói tứ giác mà không chú thích gì thêm là nói tứ giác lồi.
# c tong Hoạt động 2. Tổng bốn góc
Kẻ đường chéo $AC$ của tứ giác $ABCD$.
| a) Tứ giác được chia thành [[2|3|4]] tam giác.
| b) Tổng ba góc của mỗi tam giác là [[180°|360°|90°]].
| c) Tổng bốn góc của tứ giác là [[360°|180°|540°]].
! Tổng các góc của một tứ giác bằng 360°.
# c tinh Hoạt động 3. Tính góc chưa biết
- a) $∠A=90°$, $∠B=80°$, $∠C=110°$, $∠D$ bằng :: [[80°|100°|70°]]
- b) Ba góc 120°, 60°, 120°, góc thứ tư bằng :: [[60°|120°|90°]]
- c) Bốn góc bằng nhau, mỗi góc bằng :: [[90°|60°|45°]]
== II. Luyện tập
# c b1 Bài 1. Đúng hay sai?
Xét các khẳng định về tứ giác (lồi).
- a) Tứ giác có thể có 4 góc nhọn :: [[Sai|Đúng]]
- b) Tứ giác có thể có 3 góc tù :: [[Đúng|Sai]]
- c) Tứ giác có thể có 4 góc vuông :: [[Đúng|Sai]]
- d) Tứ giác có thể có 4 góc tù :: [[Sai|Đúng]]
! Bốn góc nhọn có tổng nhỏ hơn 360°, bốn góc tù có tổng lớn hơn 360°.
# v b2 Bài 2. Tìm số đo góc theo $x$
Tứ giác $ABCD$ có $∠A=x$, $∠B=2x$, $∠C=3x$, $∠D=4x$. Tính các góc.
> $x+2x+3x+4x=360°$ nên $10x=360°$, $x=36°$.<br>$∠A=36°$, $∠B=72°$, $∠C=108°$, $∠D=144°$.
# v b3 Bài 3. Góc ngoài
Tứ giác $ABCD$ có $∠A=75°$, $∠B=100°$, $∠D=85°$. Tính $∠C$ và góc ngoài tại đỉnh $C$ (góc kề bù với góc $C$).
> $∠C=360°-(75°+100°+85°)=100°$.<br>Góc ngoài tại $C$: $180°-100°=80°$.
== III. Vận dụng
# v vd Bài 4. Cánh diều
Cánh diều hình tứ giác $ABCD$ có $AB=AD$, $CB=CD$, $∠B=110°$, $∠C=60°$.@hinh("A 2 5.84;B 0 3.46;C 2 0;D 4 3.46","ABCDA",dut="AC BD",bang="AB AD;CB CD",goc="BCD:60°")@<br>a) Chứng minh $△ABC=△ADC$.<br>b) Tính $∠D$ và $∠A$ của cánh diều.
> a) $AB=AD$, $CB=CD$, $AC$ chung nên $△ABC=△ADC$ (c.c.c).<br>b) Suy ra $∠D=∠B=110°$. $∠A=360°-(110°+60°+110°)=80°$.
""", r"""
== cb 40
? Tổng bốn góc của một tứ giác bằng
> 360° | 180° | 540° | 720°
= Đường chéo chia tứ giác thành hai tam giác nên tổng là $2*180°=360°$.
? Tứ giác $ABCD$ có $∠A=70°$, $∠B=90°$, $∠C=120°$. Số đo góc $D$ là
> 80° | 90° | 100° | 70°
= $360°-(70°+90°+120°)=80°$.
? Hai đường chéo của tứ giác $MNPQ$ là
> $MP$ và $NQ$ | $MN$ và $PQ$ | $MQ$ và $NP$ | $MN$ và $NP$
= Đường chéo nối hai đỉnh đối nhau: $MP$ và $NQ$.
? Trong tứ giác $ABCD$, cạnh đối của cạnh $AD$ là
> $BC$ | $AB$ | $CD$ | $BD$
= $AD$ và $BC$ không có đỉnh chung nên đối nhau.
? Tứ giác có bốn góc bằng nhau thì mỗi góc bằng
> 90° | 60° | 45° | 120°
= $360°:4=90°$.
? Một tứ giác có nhiều nhất bao nhiêu góc tù?
> 3 | 4 | 2 | 1
= Bốn góc tù có tổng lớn hơn 360° nên nhiều nhất 3 góc.
? Một tứ giác có nhiều nhất bao nhiêu góc nhọn?
> 3 | 4 | 2 | 1
= Bốn góc nhọn có tổng nhỏ hơn 360° nên nhiều nhất 3 góc.
? Tứ giác có ba góc 100°, 100°, 100° thì góc thứ tư là
> 60° | 80° | 100° | 90°
= $360°-300°=60°$.
? Góc ngoài tại đỉnh $A$ của tứ giác bằng 65° thì góc trong tại $A$ bằng
> 115° | 65° | 25° | 295°
= $180°-65°=115°$.
? Số đo $x$ trong hình là@hinh("A 0.6 3;B 4 3;C 4.9 0;D 0 0","ABCDA",goc="DAB:101°;ABC:107°;BCD:73°;CDA:x",an="A B C D")@
> 79° | 89° | 69° | 101°
= $360°-(101°+107°+73°)=79°$.
? Trong tứ giác $ABCD$, hai góc đối nhau là
> $∠A$ và $∠C$ | $∠A$ và $∠B$ | $∠C$ và $∠D$ | $∠A$ và $∠D$
= Hai góc ở hai đỉnh đối nhau: $∠A$ và $∠C$.
? Tứ giác có chu vi 30 cm, ba cạnh dài 6 cm, 7 cm, 9 cm. Cạnh còn lại dài
> 8 cm | 7 cm | 10 cm | 22 cm
= $30-(6+7+9)=8$ (cm).
? Tứ giác $ABCD$ có $∠A+∠C=170°$ thì $∠B+∠D$ bằng
> 190° | 170° | 180° | 10°
= $360°-170°=190°$.
? Bộ bốn góc nào là bốn góc của một tứ giác?
> 50°; 100°; 120°; 90° | 60°; 70°; 80°; 90° | 100°; 100°; 100°; 100° | 30°; 60°; 90°; 120°
= $50°+100°+120°+90°=360°$.
?? Tứ giác $ABCD$ có $∠A=∠C=90°$, $∠B=50°$.
+ $∠D=130°$. :: $360°-90°-90°-50°=130°$.
- $∠B+∠D=170°$. :: $50°+130°=180°$.
+ Góc ngoài tại $D$ bằng 50°. :: $180°-130°=50°$.
- Tứ giác có hai góc tù. :: Chỉ có góc $D$ tù.
?? Mỗi khẳng định sau đúng hay sai?
+ Tứ giác có bốn cạnh và hai đường chéo. :: $AC$ và $BD$.
- Tứ giác có ba góc vuông thì góc thứ tư là góc nhọn. :: $360°-270°=90°$.
+ Tứ giác có một góc tù thì có ít nhất một góc nhọn. :: Nếu ba góc còn lại đều không nhọn thì tổng lớn hơn 360°.
- Hai đỉnh $A$ và $D$ của tứ giác $ABCD$ đối nhau. :: $AD$ là một cạnh nên hai đỉnh kề nhau.
?= Tứ giác có ba góc 85°, 95°, 65°. Tính góc còn lại (độ). :: 115
= $360-85-95-65=115$.
?= Tứ giác có $∠A=∠B=∠C=3∠D$. Tính $∠D$ (độ). :: 36
= $10∠D=360°$ nên $∠D=36°$.
?= Tứ giác $ABCD$ có $∠A=x+20°$, $∠B=x$, $∠C=x+40°$, $∠D=90°$. Tính $x$ (độ). :: 70
= $3x+60+90=360$, $3x=210$, $x=70$.
?= Tứ giác có $AB=5$, $BC=7$, $CD=AB$, $DA$ gấp đôi $AB$ (cm). Tính chu vi. :: 27 :: cm
= $5+7+5+10=27$ (cm).
?! Tính các góc chưa biết của tứ giác $ABCD$:<br>a) $∠A=110°$, $∠B=70°$, $∠C=95°$; &nbsp; b) $∠A=90°$, $∠D=90°$, $∠B=∠C+40°$.
= a) $∠D=360°-(110°+70°+95°)=85°$.<br>b) $∠B+∠C=180°$, $2∠C+40°=180°$ nên $∠C=70°$, $∠B=110°$.
?! Tứ giác $ABCD$ có $∠A:∠B:∠C:∠D=2:3:3:4$. Tính các góc.
= Tổng số phần: $2+3+3+4=12$, mỗi phần $360°:12=30°$.<br>$∠A=60°$, $∠B=90°$, $∠C=90°$, $∠D=120°$.
?! Tứ giác $ABCD$ có $AB=BC$, $CD=DA$, $∠A=100°$, $∠B=90°$.<br>a) Chứng minh $∠C=∠A$.<br>b) Tính $∠D$.
= a) $△ABD=△CBD$ (c.c.c: $AB=CB$, $AD=CD$, $BD$ chung) nên $∠C=∠A=100°$.<br>b) $∠D=360°-(100°+90°+100°)=70°$.
== lt 45
? Tổng bốn góc ngoài (mỗi đỉnh lấy một góc) của tứ giác bằng
> 360° | 180° | 720° | 540°
= $4*180°-360°=360°$.
? Tứ giác $ABCD$ có $∠A-∠B=20°$, $∠C=∠D=80°$. Số đo góc $A$ là
> 110° | 90° | 100° | 120°
= $∠A+∠B=200°$, $∠A-∠B=20°$ nên $∠A=110°$.
? Tứ giác $ABCD$ có $∠C=60°$, $∠D=80°$. Hai tia phân giác của góc $A$ và $B$ cắt nhau tại $I$. Số đo góc $AIB$ là
> 70° | 110° | 140° | 80°
= $∠A+∠B=220°$; $∠AIB=180°-110°=70°$.
? Tứ giác $ABCD$ có $AB=AD$, $∠A=90°$, $∠CBD=60°$, $∠BDC=60°$. Số đo góc $ABC$ là
> 105° | 90° | 120° | 150°
= Tam giác $ABD$ vuông cân nên $∠ABD=45°$; $∠ABC=45°+60°=105°$.
? Tứ giác $ABCD$ có góc ngoài tại $A$, $B$, $C$ lần lượt là 70°, 80°, 100°. Góc trong tại $D$ là
> 70° | 110° | 80° | 250°
= Góc ngoài tại $D$: $360°-250°=110°$, góc trong là $70°$.
? Tứ giác có bốn góc tỉ lệ với 1; 2; 4; 5. Góc lớn nhất là
> 150° | 120° | 144° | 100°
= $360°:12=30°$; góc lớn nhất $5*30°=150°$.
? Trong tứ giác $ABCD$, hai đường chéo cắt nhau tại $O$. Khẳng định nào đúng?
> $AC+BD>AB+CD$ | $AC+BD<AB$ | $AC+BD=AB+CD$ | $AC+BD<AB+CD$
= $OA+OB>AB$, $OC+OD>CD$; cộng lại $AC+BD>AB+CD$.
? Tứ giác $ABCD$ có $∠A=∠B$, $∠C=∠D$. Khi đó
> $AB // CD$ | $AD // BC$ | $AC ⊥ BD$ | $AB=CD$
= $2∠A+2∠D=360°$ nên $∠A+∠D=180°$, suy ra $AB // CD$.
? Tứ giác $ABCD$ có $∠A+∠B=150°$ và $∠C=2∠D$. Số đo góc $C$ là
> 140° | 70° | 100° | 120°
= $∠C+∠D=360°-150°=210°$, $3∠D=210°$, $∠D=70°$, $∠C=140°$.
? Một tứ giác có ba cạnh 3 cm, 4 cm, 5 cm. Cạnh thứ tư <b>không thể</b> dài
> 13 cm | 10 cm | 6 cm | 2 cm
= Mỗi cạnh nhỏ hơn tổng ba cạnh kia: cạnh thứ tư nhỏ hơn $3+4+5=12$ cm.
?? Tứ giác $ABCD$ có $∠B=∠D=90°$, $∠A=2∠C$.
+ $∠A+∠C=180°$. :: $360°-180°$.
+ $∠C=60°$. :: $3∠C=180°$.
- $∠A=100°$. :: $∠A=120°$.
- Góc ngoài tại đỉnh $C$ bằng 60°. :: $180°-60°=120°$.
?? Cho tứ giác $ABCD$ có $AB=AD$, $CB=CD$.
+ $AC$ là đường trung trực của $BD$. :: $A$ và $C$ cùng cách đều $B$, $D$.
+ $∠B=∠D$. :: $△ABC=△ADC$ (c.c.c).
- $∠A=∠C$. :: Chỉ đúng khi $AB=CB$.
+ $AC ⊥ BD$. :: Đường trung trực vuông góc với đoạn thẳng.
?= Tứ giác có $∠A=3x$, $∠B=4x$, $∠C=5x$, $∠D=x+48°$. Tính $x$ (độ). :: 24
= $13x+48=360$, $13x=312$, $x=24$.
?= Tứ giác $ABCD$ có $∠C=70°$, $∠D=90°$, $∠A-∠B=40°$. Tính $∠B$ (độ). :: 80
= $∠A+∠B=200°$; $2∠B=160°$, $∠B=80°$.
?= Tứ giác $ABCD$ có $∠A=100°$, $∠B=120°$. Hai tia phân giác của góc $C$ và $D$ cắt nhau tại $E$. Tính $∠CED$ (độ). :: 110
= $∠C+∠D=140°$; $∠CED=180°-70°=110°$.
?= Một lục giác được chia từ một đỉnh thành 4 tam giác. Tổng các góc của lục giác là bao nhiêu độ? :: 720
= $4*180=720$.
?! Tứ giác $ABCD$ có $∠A=∠C=90°$. Tia phân giác của góc $B$ cắt cạnh $AD$ tại $E$, tia phân giác của góc $D$ cắt cạnh $BC$ tại $F$. Chứng minh $BE // DF$.
= $∠B+∠D=180°$ nên $∠ABE+∠ADF=90°$.<br>Tam giác $ABE$ vuông tại $A$: $∠ABE+∠AEB=90°$.<br>Suy ra $∠AEB=∠ADF$, hai góc đồng vị bằng nhau nên $BE // DF$.
?! Cho tứ giác $ABCD$ có chu vi 40 cm. Chứng minh tổng hai đường chéo lớn hơn 20 cm.
= Gọi $O$ là giao điểm hai đường chéo.<br>$OA+OB>AB$; $OB+OC>BC$; $OC+OD>CD$; $OD+OA>DA$.<br>Cộng lại: $2(AC+BD)>AB+BC+CD+DA=40$. Vậy $AC+BD>20$ (cm).
?! Một viên gạch lát hình tứ giác có bốn góc $∠A=60°$, $∠B=90°$, $∠C$ và $∠D$, trong đó $∠C$ lớn hơn $∠D$ là 30°.<br>a) Tính $∠C$, $∠D$.<br>b) Giải thích vì sao bốn viên gạch như nhau có thể ghép quanh một điểm mà không hở.
= a) $∠C+∠D=210°$, $∠C-∠D=30°$ nên $∠C=120°$, $∠D=90°$.<br>b) Tại điểm ghép đặt bốn góc $∠A$, $∠B$, $∠C$, $∠D$ của bốn viên, tổng đúng bằng 360° nên kín.
== nc 45
? Tứ giác $ABCD$ có $∠A=∠B+∠C+∠D-120°$. Số đo góc $A$ là
> 120° | 240° | 100° | 150°
= $∠A=360°-∠A-120°$ nên $2∠A=240°$, $∠A=120°$.
? Tứ giác $ABCD$ có $∠B+∠D=180°$, $CB=CD$. Khẳng định nào đúng?
> $AC$ là tia phân giác của góc $A$ | $AC ⊥ BD$ | $AB=AD$ | $∠B=∠D$
= Trên tia đối của $DA$ lấy $E$ với $DE=AB$: $△CDE=△CBA$, $CE=CA$ nên $∠CAE=∠E=∠CAB$. Vậy $AC$ là tia phân giác của góc $A$.
? Hai tia phân giác của hai góc kề một cạnh của tứ giác vuông góc với nhau khi hai góc đó
> bù nhau | phụ nhau | bằng nhau | đều nhọn
= Nửa tổng hai góc bằng 90° nên tổng bằng 180°, tức là bù nhau.
? Tứ giác $ABCD$ có $∠A-∠B=∠B-∠C=∠C-∠D=20°$. Góc lớn nhất của tứ giác bằng
> 120° | 110° | 100° | 140°
= Đặt $∠D=x$ thì các góc là $x$; $x+20°$; $x+40°$; $x+60°$. $4x+120°=360°$, $x=60°$, góc lớn nhất là 120°.
? Tứ giác $ABCD$ có $AB=BC=CD$, $∠B=90°$, $∠C=150°$. Tam giác $ACD$ có góc $ACD$ bằng
> 105° | 60° | 90° | 75°
= Tam giác $ABC$ vuông cân nên $∠ACB=45°$; $∠ACD=150°-45°=105°$.
? Điểm $M$ nằm trong tứ giác $ABCD$. Tổng $MA+MB+MC+MD$ nhỏ nhất khi $M$ là
> giao điểm hai đường chéo | trung điểm $AC$ | trung điểm $BD$ | trọng tâm tam giác $ABC$
= $MA+MC>=AC$, $MB+MD>=BD$, dấu bằng khi $M$ thuộc cả $AC$ và $BD$.
? Tứ giác có độ dài các cạnh là bốn số tự nhiên liên tiếp, chu vi 30 cm. Cạnh dài nhất là
> 9 cm | 8 cm | 10 cm | 12 cm
= $4n+6=30$, $n=6$; các cạnh 6; 7; 8; 9.
? Tứ giác $ABCD$ có $∠A=130°$, $∠B=90°$, $AB=AD$, và $∠ADC=90°$. Số đo góc $BCA$ là
> 25° | 50° | 40° | 65°
= $∠BCD=50°$; $△ABC=△ADC$ (cạnh huyền, cạnh góc vuông) nên $∠BCA=25°$.
?? Cho tứ giác $ABCD$, $M$ là điểm nằm trong tứ giác.
+ $MA+MB+MC+MD>=AC+BD$. :: Bất đẳng thức tam giác.
- $MA+MB+MC+MD$ luôn lớn hơn chu vi tứ giác. :: Với hình vuông cạnh 1, tổng hai đường chéo nhỏ hơn 4.
+ $MA+MB+MC+MD$ lớn hơn nửa chu vi. :: Cộng $MA+MB>AB$ và ba bất đẳng thức tương tự.
+ Tổng bốn góc $AMB$, $BMC$, $CMD$, $DMA$ bằng 360°. :: Bốn góc quanh điểm $M$.
?? Tứ giác $ABCD$ có $∠A+∠B=200°$. Hai tia phân giác của góc $C$ và góc $D$ cắt nhau tại $E$.
+ $∠C+∠D=160°$. :: $360°-200°$.
+ $∠CED=100°$. :: $∠ECD+∠EDC=160°:2=80°$ nên $∠CED=180°-80°$.
- $∠CED=80°$ vì bằng nửa tổng $∠C+∠D$. :: $∠CED$ bằng nửa tổng $∠A+∠B$, tức là 100°.
- Cả bốn góc của tứ giác có thể cùng nhỏ hơn 100°. :: Nếu $∠A$ và $∠B$ cùng nhỏ hơn 100° thì tổng nhỏ hơn 200°.
?= Các góc $A$, $B$, $C$, $D$ của một tứ giác tỉ lệ với 5; 8; 13; 10. Góc lớn nhất hơn góc nhỏ nhất bao nhiêu độ? :: 80
= $5+8+13+10=36$, $360°:36=10°$. Các góc là 50°, 80°, 130°, 100°; hiệu $130°-50°=80°$.
?= Tứ giác $ABCD$ có chu vi 66 cm, chu vi tam giác $ABC$ là 56 cm, chu vi tam giác $ACD$ là 60 cm. Tính $AC$. :: 25 :: cm
= Tổng chu vi hai tam giác bằng chu vi tứ giác cộng $2AC$: $2AC=56+60-66=50$, $AC=25$ (cm).
?= Tứ giác $ABCD$ có $AB=AC=AD$, $∠BCD=130°$. Tính $∠BAD$ (độ). :: 100
= $∠B=∠ACB$, $∠D=∠ACD$ nên $∠B+∠D=130°$; $∠BAD=360°-260°=100°$.
?! Cho tứ giác $ABCD$, hai đường thẳng $AB$ và $CD$ cắt nhau tại $E$, hai đường thẳng $AD$ và $BC$ cắt nhau tại $F$. Các tia phân giác của góc $E$ và góc $F$ cắt nhau tại $I$. Biết $∠BAD=130°$, $∠BCD=50°$. Chứng minh $∠EIF=90°$.@hinh("C 0 0;D 3 0;B 1.93 2.3;A 2.67 1.87;E 5.91 0;F 2.48 2.96;I 1.97 1.06","CE BE CF DF EI FI",dut="EF",w=300,vt="A:tr;I:l;D:b;B:l")@
= Nối $EF$. Xét góc trong tam giác: $∠EIF=180°-(∠IEF+∠IFE)$.<br>Gọi $∠E=2e$, $∠F=2f$, $∠AEF=m$, $∠AFE=n$. Từ tam giác $AEF$: $∠EAF=180°-m-n$; từ tam giác $CEF$: $∠C=180°-(m+2e)-(n+2f)$.<br>Từ tam giác $IEF$: $∠EIF=180°-(m+e)-(n+f)=\f{∠EAF+∠C}{2}$.<br>$∠EAF=∠BAD=130°$ (đối đỉnh) nên $∠EIF=\f{130°+50°}{2}=90°$.
?! Chứng minh trong một tứ giác, mỗi đường chéo nhỏ hơn nửa chu vi.
= $AC<AB+BC$ và $AC<AD+DC$.<br>Cộng lại: $2AC<AB+BC+CD+DA$, nên $AC$ nhỏ hơn nửa chu vi. Tương tự với $BD$.
?! Tứ giác $ABCD$ có $∠A=∠B=60°$, $AD+BC=AB$.<br>a) Gọi $E$ là giao điểm của $AD$ và $BC$. Tam giác $ABE$ là tam giác gì?<br>b) Chứng minh $ED+EC=AB$.
= a) Tam giác $ABE$ có $∠A=∠B=60°$ nên là tam giác đều.<br>b) $ED+EC=(EA-AD)+(EB-BC)=2AB-(AD+BC)=2AB-AB=AB$.
?! Trên bản đồ, bốn trạm $A$, $B$, $C$, $D$ là bốn đỉnh một tứ giác với $AC=12$ km, $BD=9$ km. Cần xây một trung tâm $M$ để tổng khoảng cách đến bốn trạm nhỏ nhất.<br>a) Đặt $M$ ở đâu? Tổng khoảng cách nhỏ nhất là bao nhiêu?<br>b) Chi phí kéo cáp từ $M$ đến các trạm là 150 triệu đồng mỗi km. Tính chi phí ít nhất.
= a) $MA+MC>=AC$, $MB+MD>=BD$ nên tổng nhỏ nhất là $12+9=21$ (km), khi $M$ là giao điểm của $AC$ và $BD$.<br>b) $21*150=3150$ (triệu đồng).
""")
