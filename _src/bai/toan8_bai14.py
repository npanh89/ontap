from t8 import doc
KEY, PHIEU, BAI_TAP = doc(14, r"""
== I. Hình thành kiến thức
# c ht Hoạt động 1. Hình thoi
Hình thoi là tứ giác có bốn cạnh bằng nhau. Hình thoi $ABCD$ có $O$ là giao điểm hai đường chéo.@hinh("A 0 1.5;B 2.4 3;C 4.8 1.5;D 2.4 0;O 2.4 1.5","ABCDA AC BD",bang="AB BC CD DA",vuong="AOB",vt="O:br")@
- a) $AB=5$ cm, chu vi hình thoi :: [[20 cm|10 cm|25 cm]]
- b) Góc $AOB$ :: [[90°|60°|45°]]
- c) $∠OAB=32°$, góc $OAD$ :: [[32°|58°|64°]]
- d) $∠OAB=32°$, góc $ABC$ :: [[116°|64°|58°]]
! Hình thoi có mọi tính chất của hình bình hành. Ngoài ra, hai đường chéo <b>vuông góc</b> với nhau và là các đường <b>phân giác</b> của các góc.
# c dh Hoạt động 2. Dấu hiệu nhận biết hình thoi
Hình nào chắc chắn là hình thoi?
- a) Hình bình hành có hai cạnh kề bằng nhau :: [[Là hình thoi|Chưa chắc]]
- b) Hình bình hành có hai đường chéo vuông góc :: [[Là hình thoi|Chưa chắc]]
- c) Hình bình hành có một đường chéo là phân giác của một góc :: [[Là hình thoi|Chưa chắc]]
- d) Tứ giác có hai đường chéo vuông góc :: [[Chưa chắc|Là hình thoi]]
# c hv Hoạt động 3. Hình vuông
Hình vuông là tứ giác có bốn góc vuông và bốn cạnh bằng nhau.@hinh("A 0 3;B 3 3;C 3 0;D 0 0;O 1.5 1.5","ABCDA AC BD",bang="AB BC CD DA",vuong="DAB ABC BCD CDA",vt="O:r",w=170)@
| a) Hình vuông vừa là [[hình chữ nhật|hình tam giác]] vừa là [[hình thoi|hình tròn]].
| b) Hai đường chéo của hình vuông bằng nhau, [[vuông góc|song song]] với nhau tại trung điểm của mỗi đường.
| c) Góc $OAB$ bằng [[45°|90°|30°]].
| d) Hình chữ nhật có hai cạnh kề bằng nhau là [[hình vuông|hình thoi không vuông]]; hình thoi có một góc vuông là [[hình vuông|hình chữ nhật không vuông]].
! Muốn chứng minh hình vuông: chứng minh là hình chữ nhật rồi thêm dấu hiệu của hình thoi (hoặc ngược lại).
== II. Luyện tập
# c b1 Bài 1. Hình gì?
Cho hình bình hành $ABCD$. Với mỗi điều kiện thêm, $ABCD$ trở thành hình gì (trả lời chính xác nhất)?
- a) $AB=BC$ :: [[Hình thoi|Hình chữ nhật|Hình vuông]]
- b) $∠A=90°$ :: [[Hình chữ nhật|Hình thoi|Hình vuông]]
- c) $AC ⊥ BD$ và $AC=BD$ :: [[Hình vuông|Hình thoi|Hình chữ nhật]]
- d) $AB=BC$ và $∠A=90°$ :: [[Hình vuông|Hình thoi|Hình chữ nhật]]
# v b2 Bài 2. Chứng minh hình thoi
Cho tam giác $ABC$, tia phân giác của góc $A$ cắt $BC$ tại $D$. Kẻ $DE // AC$ ($E$ thuộc $AB$), $DF // AB$ ($F$ thuộc $AC$). Chứng minh $AEDF$ là hình thoi.
> $DE // AF$, $DF // AE$ nên $AEDF$ là hình bình hành.<br>Đường chéo $AD$ là tia phân giác của góc $A$ nên $AEDF$ là hình thoi.
# v b3 Bài 3. Thêm điều kiện
Ở Bài 2, tam giác $ABC$ cần thêm điều kiện gì để $AEDF$ là hình vuông?
> $AEDF$ là hình thoi nên là hình vuông khi có một góc vuông, tức là $∠A=90°$.<br>Vậy tam giác $ABC$ cần vuông tại $A$.
== III. Vận dụng
# v vd Bài 4. Gấp và cắt giấy
Gấp đôi một tờ giấy hai lần để được một góc vuông ở đỉnh gấp, rồi cắt theo một đoạn thẳng nối hai mép gấp.<br>a) Mở phần giấy cắt ra được hình gì? Vì sao?<br>b) Phải cắt thế nào để được hình vuông?
> a) Bốn cạnh của hình mở ra là cùng một vết cắt nên bằng nhau. Hình nhận được là hình thoi.<br>b) Cắt sao cho hai đoạn trên hai mép gấp bằng nhau (vết cắt tạo với mép gấp góc 45°). Khi đó hai đường chéo bằng nhau nên hình thoi là hình vuông.
""", r"""
== cb 40
? Hình thoi là tứ giác có
> bốn cạnh bằng nhau | bốn góc bằng nhau | hai đường chéo bằng nhau | hai cạnh đối bằng nhau
= Theo định nghĩa: bốn cạnh bằng nhau.
? Hình thoi có cạnh 7 cm. Chu vi là
> 28 cm | 14 cm | 49 cm | 21 cm
= $7*4=28$ (cm).
? Hai đường chéo của hình thoi
> vuông góc với nhau | luôn bằng nhau | song song với nhau | tạo với nhau góc 60°
= Tính chất của hình thoi: hai đường chéo vuông góc với nhau.
? Hình vuông là
> hình chữ nhật có hai cạnh kề bằng nhau | hình thoi có hai cạnh kề bằng nhau | hình bình hành có một góc vuông | tứ giác có bốn góc bằng nhau
= Dấu hiệu nhận biết: hình chữ nhật có hai cạnh kề bằng nhau.
? Hình thoi $ABCD$ có $∠A=80°$. Số đo góc $ABD$ là
> 50° | 40° | 80° | 100°
= $∠ABC=100°$, $BD$ là phân giác nên $∠ABD=50°$.
? Hình bình hành có hai đường chéo vuông góc là
> hình thoi | hình chữ nhật | hình thang cân | hình thang vuông
= Dấu hiệu nhận biết hình thoi.
? Hình thoi có một góc vuông là
> hình vuông | hình chữ nhật có hai cạnh kề khác nhau | hình thang cân có hai đáy khác nhau | hình tam giác
= Hình thoi có một góc vuông thì bốn góc đều vuông nên là hình vuông.
? Hình vuông có chu vi 36 cm. Diện tích là
> 81 cm² | 36 cm² | 72 cm² | 324 cm²
= Cạnh $36:4=9$ cm; diện tích $9^2=81$ cm².
? Khẳng định nào <b>sai</b>?
> Mọi hình thoi đều là hình vuông | Mọi hình vuông đều là hình thoi | Mọi hình vuông đều là hình chữ nhật | Mọi hình thoi đều là hình bình hành
= Hình thoi cần thêm một góc vuông mới là hình vuông.
? Hình thoi có hai đường chéo 6 cm và 8 cm. Diện tích là
> 24 cm² | 48 cm² | 14 cm² | 12 cm²
= $\f{1}{2}*6*8=24$ (cm²).
? Trong hình, $ABCD$ là hình thoi. Số đo $x$ là@hinh("A 0 1.4;B 2.4 2.8;C 4.8 1.4;D 2.4 0","ABCDA AC",goc="BAC:30°;ABC:x",bang="AB BC CD DA",w=230)@
> 120° | 60° | 150° | 30°
= Tam giác $ABC$ cân tại $B$ có góc ở đáy 30° nên $x=180°-60°=120°$.
? Hình vuông có bao nhiêu trục đối xứng?
> 4 | 2 | 1 | 8
= Hai đường chéo và hai đường thẳng đi qua trung điểm các cặp cạnh đối: 4 trục.
? Góc tạo bởi đường chéo và một cạnh của hình vuông bằng
> 45° | 90° | 30° | 60°
= Đường chéo là phân giác của góc vuông nên góc bằng 45°.
? Hình chữ nhật có hai đường chéo vuông góc là
> hình vuông | hình thoi không có góc vuông | hình thang vuông | không tồn tại
= Dấu hiệu nhận biết hình vuông.
?? Cho hình thoi $ABCD$ có $∠A=60°$, $AB=6$ cm.
+ Tam giác $ABD$ đều. :: $AB=AD$, $∠A=60°$.
+ $BD=6$ cm. :: Cạnh của tam giác đều $ABD$.
- $AC=BD$. :: Hình thoi không có góc vuông thì hai đường chéo khác nhau.
- $∠B=60°$. :: $∠B=120°$.
?? Mỗi khẳng định sau đúng hay sai?
+ Hình thoi có các góc đối bằng nhau. :: Hình thoi là hình bình hành.
- Tứ giác có hai đường chéo vuông góc là hình thoi. :: Cần thêm hai đường chéo cắt nhau tại trung điểm mỗi đường.
+ Hình vuông có hai đường chéo bằng nhau. :: Hình vuông là hình chữ nhật.
- Hình chữ nhật có một đường chéo bằng 5 cm thì là hình vuông. :: Cần hai cạnh kề bằng nhau.
?= Hình thoi có chu vi 52 cm. Tính cạnh. :: 13 :: cm
= $52:4=13$ (cm).
?= Hình thoi $ABCD$ có $∠ABC=130°$. Tính $∠BAC$ (độ). :: 25
= $∠BAD=50°$, $AC$ là phân giác nên $∠BAC=25°$.
?= Hình thoi có diện tích 60 cm², một đường chéo 10 cm. Tính đường chéo còn lại. :: 12 :: cm
= $60*2:10=12$ (cm).
?= Hình thoi $ABCD$ có $AB=3x-2$, $BC=x+8$. Tính $x$. :: 5
= $3x-2=x+8$, $2x=10$, $x=5$.
?! Cho tam giác $ABC$ cân tại $A$, $M$ là trung điểm của $BC$. Trên tia đối của tia $MA$ lấy $D$ với $MD=MA$. Tứ giác $ABDC$ là hình gì? Vì sao?
= $M$ là trung điểm của $BC$ và $AD$ nên $ABDC$ là hình bình hành. Lại có $AB=AC$ (hai cạnh kề) nên $ABDC$ là hình thoi.
?! Cho hình vuông $ABCD$, $M$ thuộc $AB$, $N$ thuộc $BC$ sao cho $AM=BN$. Chứng minh $DM=AN$ và $DM ⊥ AN$.@hinh("A 0 3;B 3 3;C 3 0;D 0 0;M 1.1 3;N 3 1.9","ABCDA DM AN",bang="AM BN",w=180,vt="M:t;N:r")@
= $△DAM=△ABN$ (hai cạnh góc vuông: $DA=AB$, $AM=BN$) nên $DM=AN$, $∠ADM=∠BAN$.<br>$∠BAN+∠AMD=∠ADM+∠AMD=90°$ nên $DM ⊥ AN$.
?! Hình thoi $ABCD$ có $∠A=120°$, $AC=8$ cm.<br>a) Chứng minh tam giác $ABC$ đều.<br>b) Tính chu vi hình thoi.
= a) $AC$ là phân giác nên $∠BAC=60°$; $BA=BC$ nên tam giác $ABC$ đều.<br>b) $AB=AC=8$ cm; chu vi $8*4=32$ (cm).
== lt 45
? Cho hình thoi $ABCD$ có $∠A=60°$, $AB=10$ cm. Kẻ $BH ⊥ AD$. Độ dài $AH$ là
> 5 cm | 10 cm | 2,5 cm | 8 cm
= Tam giác $ABD$ đều, $BH$ là đường cao nên $H$ là trung điểm của $AD$: $AH=5$ cm.
? Tam giác $ABC$ vuông tại $A$, $D$ là giao điểm của $BC$ với tia phân giác góc $A$, $DE ⊥ AB$, $DF ⊥ AC$. Tứ giác $AEDF$ là
> hình vuông | hình chữ nhật có hai cạnh kề khác nhau | hình thoi không có góc vuông | hình thang cân
= Ba góc vuông nên là hình chữ nhật, $AD$ là phân giác nên là hình vuông.
? Trong hình vuông $ABCD$ vẽ tam giác đều $ABE$ ($E$ nằm trong hình vuông). Số đo góc $DEC$ là
> 150° | 120° | 135° | 105°
= $AD=AE$, $∠DAE=30°$ nên $∠ADE=75°$, $∠EDC=15°$; tương tự $∠ECD=15°$; $∠DEC=150°$.
? Hình thoi có hai góc kề một cạnh hơn kém nhau 40°. Góc nhỏ bằng
> 70° | 40° | 110° | 50°
= $(180°-40°):2=70°$.
? Hình vuông $ABCD$ có $E$, $F$, $G$, $H$ trên $AB$, $BC$, $CD$, $DA$ với $AE=BF=CG=DH$. Tứ giác $EFGH$ là
> hình vuông | hình chữ nhật có hai cạnh kề khác nhau | hình thoi không có góc vuông | hình thang
= Bốn tam giác vuông ở góc bằng nhau nên bốn cạnh bằng nhau; $∠HEF=180°-90°=90°$: hình vuông.
? Hình thoi có chu vi 40 cm, khoảng cách giữa hai cạnh đối là 8 cm. Diện tích là
> 80 cm² | 320 cm² | 40 cm² | 160 cm²
= Cạnh 10 cm, diện tích $10*8=80$ (cm²).
? Diện tích hình vuông có đường chéo 6 cm là
> 18 cm² | 36 cm² | 9 cm² | 12 cm²
= Hình vuông là hình thoi có hai đường chéo bằng nhau: $\f{1}{2}*6*6=18$ (cm²).
? Hai dải giấy cùng bề rộng đặt chéo lên nhau. Phần chồng lên nhau luôn là
> hình thoi | hình vuông | hình chữ nhật có hai cạnh kề khác nhau | hình thang cân
= Là hình bình hành có hai đường cao bằng nhau nên hai cạnh kề bằng nhau: hình thoi.
? Hình thoi $ABCD$ có $AC=10$, $BD=24$, cạnh bằng 13. Đường cao của hình thoi (làm tròn đến hàng phần mười) là
> 9,2 | 18,5 | 12 | 4,6
= Diện tích $\f{1}{2}*10*24=120$; đường cao $\f{120}{13}≈9,2$.
? Tứ giác $ABCD$ có $AC ⊥ BD$, hai đường chéo cắt nhau tại trung điểm mỗi đường và $AC=BD$. Tứ giác đó là
> hình vuông | hình thoi không có góc vuông | hình chữ nhật có hai cạnh kề khác nhau | hình thang vuông
= Hình bình hành có hai đường chéo vuông góc và bằng nhau là hình vuông.
?? Cho hình vuông $ABCD$ cạnh 4 cm, $O$ là giao điểm hai đường chéo.
+ $OA=OB=OC=OD$. :: Hình vuông là hình chữ nhật.
+ Diện tích tam giác $OAB$ là 4 cm². :: $16:4=4$.
- $AC=8$ cm. :: $AC<AB+BC=8$.
- Tam giác $OAB$ đều. :: $∠OAB=45°$: tam giác vuông cân.
?? Cho tam giác $ABC$ vuông tại $A$, $M$ là trung điểm của $BC$, $D$ là điểm sao cho $ADCM$ là hình bình hành.
+ $ADCM$ là hình thoi. :: $MA=MC$.
+ $MD ⊥ AC$. :: Hai đường chéo của hình thoi.
+ $ABMD$ là hình bình hành. :: $AD // MC$ nên $AD // BM$, $AD=MC=BM$.
- $ADCM$ là hình vuông với mọi tam giác vuông $ABC$. :: Chỉ khi $AM ⊥ BC$, tức là $AB=AC$.
?= Hình thoi có tổng hai đường chéo 20 cm, hiệu hai đường chéo 4 cm. Tính diện tích. :: 48 :: cm²
= Hai đường chéo 12 cm và 8 cm; $\f{1}{2}*12*8=48$ (cm²).
?= Hình vuông $ABCD$, $E$ thuộc $BC$ sao cho $∠BAE=25°$. Tia phân giác của góc $DAE$ cắt $CD$ tại $F$. Tính $∠DAF$ (độ). :: 32,5
= $∠DAE=65°$; $∠DAF=65°:2=32,5°$.
?= Hình thoi $ABCD$ có chu vi 24 cm, $∠B=60°$. Tính $AC$. :: 6 :: cm
= Cạnh 6 cm, tam giác $ABC$ đều nên $AC=6$ (cm).
?= Hình chữ nhật $ABCD$ có $AB=12$, $BC=7$. Hai điểm $E$, $F$ thuộc $AB$, $CD$ sao cho $AEFD$ là hình vuông. Tính diện tích $EBCF$. :: 35
= $AE=7$, $EB=5$; diện tích $5*7=35$.
?! Cho hình bình hành $ABCD$ có $AB=2AD$, $M$, $N$ là trung điểm của $AB$, $CD$.<br>a) Chứng minh $AMND$ là hình thoi.<br>b) $AN$ cắt $DM$ tại $E$, $BN$ cắt $CM$ tại $F$. Chứng minh $EMFN$ là hình chữ nhật.<br>c) Hình bình hành $ABCD$ cần thêm điều kiện gì để $EMFN$ là hình vuông?
= a) $AM // DN$, $AM=DN$ nên $AMND$ là hình bình hành; $AM=\f{1}{2}AB=AD$ nên là hình thoi.<br>b) $AN ⊥ DM$ nên $∠MEN=90°$; tương tự $MBCN$ là hình thoi nên $∠MFN=90°$. $ME$, $MF$ là phân giác của hai góc kề bù $AMN$, $NMB$ nên $∠EMF=90°$. Vậy $EMFN$ là hình chữ nhật.<br>c) $EMFN$ là hình vuông khi $MN$ là phân giác góc $EMF$, tức là $∠AMN=∠NMB=90°$. Khi đó $ABCD$ là hình chữ nhật.
?! Cho tam giác $ABC$, $D$ thuộc $BC$. Qua $D$ kẻ $DE // AC$, $DF // AB$ ($E$ thuộc $AB$, $F$ thuộc $AC$).<br>a) Xác định vị trí của $D$ để $AEDF$ là hình thoi.<br>b) Tam giác $ABC$ cần điều kiện gì để $AEDF$ là hình chữ nhật?
= $AEDF$ luôn là hình bình hành.<br>a) Là hình thoi khi $AD$ là tia phân giác của góc $A$: $D$ là chân đường phân giác kẻ từ $A$.<br>b) Là hình chữ nhật khi $∠A=90°$: tam giác $ABC$ vuông tại $A$.
?! Một sân hình thoi có hai đường chéo 16 m và 12 m, cạnh 10 m.<br>a) Tính diện tích sân.<br>b) Người ta trồng cây quanh sân, mỗi đỉnh một cây, hai cây cách nhau 2 m. Cần bao nhiêu cây?
= a) $\f{1}{2}*16*12=96$ (m²).<br>b) Chu vi $10*4=40$ m; số cây $40:2=20$ (cây).
== nc 45
? Cho hình vuông $ABCD$, $E$ thuộc $BC$, $F$ thuộc $CD$ sao cho $∠EAF=45°$. Khẳng định nào đúng?
> $EF=BE+DF$ | $EF=AE$ | $EF=BE*DF$ | $EF=2BE$
= Trên tia đối của $DC$ lấy $G$ với $DG=BE$: $△ADG=△ABE$, $△AEF=△AGF$ nên $EF=GF=GD+DF=BE+DF$.
? Dựng ra ngoài tam giác $ABC$ hai hình vuông $ABDE$ và $ACFG$. Khẳng định nào đúng?
> $BG=CE$ và $BG ⊥ CE$ | $BG=CE$ và $BG // CE$ | $BG=BC$ | $BG ⊥ BC$
= $△ABG=△AEC$ (c.g.c) nên $BG=CE$, và hai góc tương ứng bằng nhau cho $BG ⊥ CE$.
? Hình thoi $ABCD$ có $∠A=60°$. $E$ thuộc $AB$, $F$ thuộc $BC$ với $AE=BF$. Tam giác $DEF$ là
> tam giác đều | tam giác vuông | tam giác vuông cân | tam giác tù
= $△ADE=△BDF$ (c.g.c) nên $DE=DF$, $∠EDF=∠ADB=60°$: tam giác đều.
? Trong các hình thoi cạnh 5 cm, hình có diện tích lớn nhất là hình vuông, diện tích đó bằng
> 25 cm² | 12,5 cm² | 20 cm² | 50 cm²
= Đường cao không lớn hơn cạnh nên diện tích không vượt quá $5*5=25$ cm².
? Hình vuông $ABCD$ cạnh $a$. $M$ thuộc đường chéo $AC$, $ME ⊥ AB$, $MF ⊥ BC$. Chu vi $MEBF$ bằng
> $2a$ | $a$ | $4a$ | $3a$
= $ME=AE$ nên $ME+EB=a$; chu vi $2a$.
? Cho hình thoi $ABCD$ có $AB=BD$. Số đo góc $C$ là
> 60° | 120° | 90° | 45°
= Tam giác $ABD$ đều nên $∠A=60°$, $∠C=∠A=60°$.
? Hai hình vuông cạnh 10 cm, đỉnh của hình thứ hai đặt tại tâm của hình thứ nhất. Diện tích phần chung (khi hình thứ hai quay quanh tâm đó) luôn bằng
> 25 cm² | 50 cm² | 100 cm² | thay đổi theo vị trí
= Hai tam giác tạo thành hai bên bằng nhau (g.c.g) nên phần chung luôn bằng $\f{1}{4}$ hình vuông: 25 cm².
? Tứ giác $ABCD$ có $AB=BC=CD=DA$ và $AC=AB$. Số đo góc $ABC$ là
> 60° | 90° | 120° | 45°
= Tam giác $ABC$ đều nên $∠ABC=60°$.
?? Cho hình vuông $ABCD$, $E$ là điểm trên tia đối của tia $CB$, $F$ trên cạnh $CD$ sao cho $CE=CF$.
+ $△BCF=△DCE$. :: $BC=DC$, $CF=CE$, góc vuông tại $C$.
+ $BF=DE$. :: Hai cạnh tương ứng.
+ $BF ⊥ DE$. :: $∠CBF+∠BED=∠CDE+∠CED=90°$.
- $DF=CF$. :: $F$ bất kì trên $CD$.
?? Cho hình thoi $ABCD$ có $∠B=120°$, $E$ thuộc $AD$, $F$ thuộc $CD$ với $∠EBF=60°$.
+ Tam giác $ABD$ đều. :: $∠ABD=60°$, $AB=AD$.
+ $BE=BF$. :: $△ABE=△DBF$ (g.c.g).
+ $DE+DF=AD$. :: $DF=AE$.
- $EF$ có độ dài không đổi khi góc $EBF$ quay quanh $B$. :: $EF=BE$ thay đổi, ngắn nhất khi $BE ⊥ AD$.
?= Hình vuông $ABCD$ cạnh 12 cm, $M$ thuộc $AB$ với $AM=5$ cm, $DM=13$ cm. Đường thẳng qua $A$ vuông góc với $DM$ cắt $BC$ tại $N$. Tính $AN$. :: 13 :: cm
= $△DAM=△ABN$ (cạnh góc vuông, góc nhọn) nên $AN=DM=13$ (cm).
?= Hình thoi $ABCD$ có góc $A$ nhọn, hai đường cao $BE ⊥ AD$, $BF ⊥ CD$, $∠EBF=50°$. Tính $∠A$ (độ). :: 50
= Tứ giác $BEDF$ có hai góc vuông nên $∠D=180°-50°=130°$; $∠A=50°$.
?= Hình vuông $ABCD$ có $E$ thuộc đường chéo $AC$ với $AE=AB$. Tính $∠EBC$ (độ). :: 22,5
= Tam giác $ABE$ cân tại $A$, $∠BAE=45°$ nên $∠ABE=67,5°$; $∠EBC=22,5°$.
?! Cho hình vuông $ABCD$, $E$ thuộc $BC$, tia phân giác của góc $DAE$ cắt $CD$ tại $F$. Chứng minh $AE=BE+DF$.
= Trên tia đối của tia $BC$ lấy $G$ với $BG=DF$. $△ABG=△ADF$ (c.g.c) nên $∠G=∠AFD$, $∠BAG=∠DAF=∠EAF$.<br>$∠GAE=∠BAG+∠BAE=∠EAF+∠BAE=∠BAF=∠AFD$ (so le trong, $AB // CD$).<br>Suy ra $∠GAE=∠G$, tam giác $AEG$ cân tại $E$: $AE=EG=BE+BG=BE+DF$.
?! Cho tam giác $ABC$ vuông tại $A$. Dựng ra ngoài hai hình vuông $ABDE$ và $ACFG$.<br>a) Chứng minh $D$, $A$, $F$ thẳng hàng.<br>b) Chứng minh $BEGC$ là hình thang cân.
= a) $∠DAB=45°$, $∠BAC=90°$, $∠CAF=45°$, tổng $180°$ nên $D$, $A$, $F$ thẳng hàng.<br>b) $E$, $A$, $C$ thẳng hàng và $B$, $A$, $G$ thẳng hàng. Tam giác $ABE$, $ACG$ vuông cân tại $A$ nên $∠AEB=∠ACG=45°$, so le trong, suy ra $BE // CG$.<br>$BG=AB+AG=AE+AC=EC$: hình thang có hai đường chéo bằng nhau nên là hình thang cân.
?! Cho hình vuông $ABCD$, $M$ thuộc cạnh $AB$. Đường thẳng qua $D$ vuông góc với $DM$ cắt đường thẳng $BC$ tại $N$.<br>a) Chứng minh tam giác $DMN$ vuông cân.<br>b) Dựng hình vuông $DMEN$. Chứng minh $∠EBN$ không phụ thuộc vị trí của $M$ bằng cách kẻ $EH ⊥ BC$.
= a) $∠ADM=∠CDN$ (cùng phụ với $∠MDC$), $AD=CD$, $∠A=∠DCN=90°$ nên $△ADM=△CDN$, $DM=DN$. Tam giác $DMN$ vuông cân tại $D$.<br>b) $∠ENH=∠NDC$ (cùng phụ với $∠DNC$), $EN=ND$ nên $△ENH=△NDC$: $EH=NC$, $HN=DC=BC$. Suy ra $BH=CN$ (cộng hoặc trừ đoạn $HC$), do đó $EH=BH$.<br>Tam giác $EHB$ vuông cân tại $H$ nên góc giữa $BE$ và $BC$ luôn bằng 45°.
?! Cho tứ giác $ABCD$ có hai đường chéo cắt nhau tại $O$ và chu vi bốn tam giác $OAB$, $OBC$, $OCD$, $ODA$ bằng nhau. Biết $ABCD$ là hình bình hành, chứng minh $ABCD$ là hình thoi.
= Chu vi $OAB$ bằng chu vi $OBC$: $OA+OB+AB=OB+OC+BC$.<br>$ABCD$ là hình bình hành nên $OA=OC$, suy ra $AB=BC$.<br>Hình bình hành có hai cạnh kề bằng nhau là hình thoi.
""")
