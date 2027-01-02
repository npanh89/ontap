from t8 import doc
KEY, PHIEU, BAI_TAP = doc(33, r"""
== I. Hình thành kiến thức
# c dn Hoạt động 1. Hai tam giác đồng dạng
Quan sát hai tam giác có các góc bằng nhau từng đôi.@hinh("A 1 3;B 0 0;C 4 0;M 6.5 1.5;N 6 0;P 8 0","ABCA MNPM",goc="ABC;MNP;BCA*;NPM*",ghi="AB:6;BC:8;CA:7;MN:3;NP:4;PM:3,5",w=330,vt="N:l")@
| a) $\f{MN}{AB}=\f{3}{6}=$ [[1/2|2|1/3]]; $\f{NP}{BC}=\f{4}{8}=$ [[1/2|2|1/4]]; $\f{PM}{CA}=\f{3,5}{7}=$ [[1/2|2|0,35]].
| b) Ba góc bằng nhau từng đôi và ba tỉ số cạnh [[bằng nhau|khác nhau]] nên hai tam giác [[đồng dạng|bằng nhau]].
| c) Đỉnh $M$ tương ứng với đỉnh [[A|B|C]], nên viết $△MNP∽△$ [[ABC|BAC|CBA]]. Tỉ số đồng dạng là [[1/2|2|1]].
! Ghi nhớ: $△A'B'C'∽△ABC$ nếu $∠A'=∠A$; $∠B'=∠B$; $∠C'=∠C$ và $\f{A'B'}{AB}=\f{B'C'}{BC}=\f{C'A'}{CA}$. Tỉ số này gọi là tỉ số đồng dạng. Khi viết kí hiệu, các đỉnh tương ứng phải theo đúng thứ tự.
# c tc Hoạt động 2. Nhận xét
Chọn từ hoặc số thích hợp.
- a) Hai tam giác bằng nhau thì đồng dạng với tỉ số :: [[1|0|2]]
- b) $△ABC∽△MNP$ với tỉ số $3$ thì $△MNP∽△ABC$ với tỉ số :: [[1/3|3|−3]]
- c) Hai tam giác đều bất kì :: [[Luôn đồng dạng|Chưa chắc đồng dạng]]
- d) Hai tam giác cân bất kì :: [[Chưa chắc đồng dạng|Luôn đồng dạng]]
- e) $△ABC∽△MNP$ với tỉ số $2$, $△MNP∽△DEF$ với tỉ số $3$ thì $△ABC∽△DEF$ với tỉ số :: [[6|5|2/3]]
! Tổng quát: nếu $△ABC∽△MNP$ với tỉ số $k$ và $△MNP∽△DEF$ với tỉ số $m$ thì $△ABC∽△DEF$ với tỉ số $k*m$.
# c dl Hoạt động 3. Định lí
Trong tam giác $ABC$, đường thẳng song song với $BC$ cắt $AB$, $AC$ lần lượt tại $M$, $N$.@hinh("A 1.5 4;B 0 0;C 5 0;M 0.9 2.4;N 2.9 2.4","ABCA MN",goc="AMN;ABC",ghi="AM:2;-MB:3")@
| a) Vì $MN$ // $BC$ nên $∠AMN$ bằng góc [[ABC|ACB|BAC]] (hai góc [[đồng vị|so le trong|kề bù]]).
| b) $△AMN∽△$ [[ABC|ACB|BAC]].
| c) Với $AM=2$, $MB=3$ thì tỉ số đồng dạng $\f{AM}{AB}$ bằng [[2/5|2/3|3/5]].
! Định lí: nếu một đường thẳng cắt hai cạnh của tam giác và song song với cạnh còn lại thì nó tạo thành một tam giác mới đồng dạng với tam giác đã cho. Định lí vẫn đúng khi đường thẳng cắt phần kéo dài của hai cạnh.
== II. Luyện tập
# c b1 Bài 1. Tính góc và cạnh
Cho $△ABC∽△DEF$, biết $∠A=50°$, $∠B=60°$, $AB=4$, $BC=6$, $DE=6$.
- a) $∠D$ :: [[50°|60°|70°]]
- b) $∠F$ :: [[70°|60°|50°]]
- c) $EF$ :: [[9|4|8]]
- d) Tỉ số đồng dạng của $△ABC$ với $△DEF$ :: [[2/3|3/2|1]]
# v b2 Bài 2. Tính độ dài
Cho tam giác $ABC$ có $AB=9$ cm, $AC=12$ cm, $BC=15$ cm. Trên cạnh $AB$ lấy điểm $M$ sao cho $AM=3$ cm. Qua $M$ kẻ đường thẳng song song với $BC$, cắt $AC$ tại $N$. Tính $AN$ và $MN$.
> $MN // BC$ nên $△AMN∽△ABC$. Suy ra $\f{AN}{AC}=\f{MN}{BC}=\f{AM}{AB}=\f{3}{9}=\f{1}{3}$.<br>$AN=12:3=4$ (cm); $MN=15:3=5$ (cm).
# v b3 Bài 3. Viết cho đúng kí hiệu
Hai tam giác $ABC$ và $MNP$ có $∠A=∠P$, $∠B=∠M$, $∠C=∠N$ và các cạnh tương ứng tỉ lệ. Bạn Duy viết $△ABC∽△MNP$. Duy viết đúng chưa? Vì sao?
> Chưa đúng, vì thứ tự đỉnh không tương ứng. $A$ tương ứng với $P$, $B$ với $M$, $C$ với $N$ nên phải viết $△ABC∽△PMN$.
== III. Vận dụng
# v vd Bài 4. Đo chiều rộng khúc sông
Để đo khoảng cách $AB$ giữa hai bờ sông, bạn Lan chọn các điểm như hình vẽ, $BC // DE$ và $A$, $B$, $D$ thẳng hàng, $A$, $C$, $E$ thẳng hàng. Lan đo được $BD=10$ m, $BC=24$ m, $DE=30$ m. Tính $AB$.@hinh("A 0 5;B 0 1;D 0 0;C 2.4 1;E 3 0","AD DE AE BC",ghi="BC:24 m;DE:30 m;BD:10 m",vt="A:l;B:l;D:l;C:r;E:r",w=150)@
> $BC // DE$ nên $△ABC∽△ADE$, suy ra $\f{AB}{AD}=\f{BC}{DE}=\f{24}{30}=\f{4}{5}$.<br>Gọi $AB=x$ (m) thì $AD=x+10$. Ta có $5x=4(x+10)$, $x=40$. Vậy $AB=40$ m.
""", r"""
== cb 45
? Nếu $△ABC∽△MNP$ thì
> $∠B=∠N$ | $∠B=∠M$ | $∠A=∠N$ | $∠C=∠M$
= Đỉnh $B$ tương ứng với đỉnh $N$ nên $∠B=∠N$.
? Nếu $△ABC∽△MNP$ thì
> $\f{AB}{MN}=\f{AC}{MP}$ | $\f{AB}{MN}=\f{AC}{NP}$ | $\f{AB}{NP}=\f{BC}{MN}$ | $\f{AB}{MP}=\f{AC}{MN}$
= $AB$ tương ứng với $MN$, $AC$ tương ứng với $MP$: $\f{AB}{MN}=\f{AC}{MP}$.
? $△ABC∽△DEF$ với tỉ số đồng dạng $2$ và $DE=5$ cm. Độ dài $AB$ là
> $10$ cm | $2,5$ cm | $7$ cm | $3$ cm
= $\f{AB}{DE}=2$ nên $AB=2*5=10$ cm.
? $△ABC∽△DEF$ với tỉ số đồng dạng $\f{3}{4}$. Khi đó $△DEF∽△ABC$ với tỉ số đồng dạng
> $\f{4}{3}$ | $\f{3}{4}$ | $\f{1}{4}$ | $\f{9}{16}$
= Đổi thứ tự hai tam giác thì tỉ số đồng dạng nghịch đảo: $\f{4}{3}$.
? Hai tam giác bằng nhau thì đồng dạng với tỉ số
> $1$ | $0$ | $2$ | $\f{1}{2}$
= Các cạnh tương ứng bằng nhau nên tỉ số bằng $1$.
? $△ABC∽△MNP$, $∠A=70°$, $∠P=45°$. Số đo góc $B$ là
> $65°$ | $45°$ | $70°$ | $75°$
= $∠C=∠P=45°$ nên $∠B=180°-70°-45°=65°$.
? Trong hình, $DE // BC$. Khẳng định nào đúng?@hinh("A 2 4;B 0 0;C 5 0;D 1 2;E 3.5 2","ABCA DE")@
> $△ADE∽△ABC$ | $△ADE∽△ACB$ | $△AED∽△ABC$ | $△DAE∽△ABC$
= $D$ nằm trên $AB$, $E$ nằm trên $AC$ và $DE // BC$ nên $△ADE∽△ABC$.
? Tam giác $ABC$ có $MN // BC$ ($M$ thuộc $AB$, $N$ thuộc $AC$), $AM=4$, $AB=10$, $BC=15$. Độ dài $MN$ là
> $6$ | $9$ | $37,5$ | $7,5$
= $\f{MN}{BC}=\f{AM}{AB}=\f{4}{10}$ nên $MN=15*0,4=6$.
? Khẳng định nào sau đây đúng?
> Hai tam giác đều luôn đồng dạng | Hai tam giác cân luôn đồng dạng | Hai tam giác vuông luôn đồng dạng | Hai tam giác đồng dạng luôn bằng nhau
= Hai tam giác đều có các góc đều bằng 60° và các cạnh tương ứng tỉ lệ nên luôn đồng dạng.
? $△ABC∽△DEF$, $AB=6$, $DE=9$, $AC=8$. Độ dài $DF$ là
> $12$ | $11$ | $5$ | $\f{16}{3}$
= $\f{DF}{AC}=\f{DE}{AB}=\f{9}{6}=1,5$ nên $DF=8*1,5=12$.
? Nếu $△ABC∽△MNP$ và $△MNP∽△DEF$ thì
> $△ABC∽△DEF$ | $△ABC∽△EDF$ | $△ABC=△DEF$ | $△ABC∽△FED$
= Đồng dạng có tính chất bắc cầu, giữ đúng thứ tự đỉnh: $△ABC∽△DEF$.
? Tam giác có ba cạnh 3 cm, 5 cm, 6 cm đồng dạng với tam giác có ba cạnh
> 6 cm, 10 cm, 12 cm | 5 cm, 7 cm, 8 cm | 6 cm, 8 cm, 12 cm | 9 cm, 15 cm, 20 cm
= $\f{6}{3}=\f{10}{5}=\f{12}{6}=2$ nên hai tam giác có các cạnh tỉ lệ.
? $△ABC∽△A'B'C'$ với tỉ số $k=\f{1}{3}$. Chu vi tam giác $ABC$ là 12 cm. Chu vi tam giác $A'B'C'$ là
> 36 cm | 4 cm | 24 cm | 108 cm
= Mỗi cạnh của tam giác $A'B'C'$ gấp 3 lần cạnh tương ứng của tam giác $ABC$ nên chu vi là $12*3=36$ cm.
? Gọi $M$, $N$ lần lượt là trung điểm của $AB$, $AC$. Tam giác $AMN$ đồng dạng với tam giác $ABC$ với tỉ số
> $\f{1}{2}$ | $2$ | $1$ | $\f{1}{4}$
= $MN$ là đường trung bình nên $MN // BC$ và $\f{AM}{AB}=\f{1}{2}$.
?? Cho $△ABC∽△DEF$, biết $AB=5$ cm, $BC=7$ cm, $CA=8$ cm, $DE=15$ cm.
+ Tỉ số đồng dạng của $△ABC$ với $△DEF$ là $\f{1}{3}$. :: $\f{AB}{DE}=\f{5}{15}=\f{1}{3}$.
- $EF=24$ cm. :: $EF=3*BC=21$ cm.
+ $FD=24$ cm. :: $FD=3*CA=24$ cm.
- Chu vi tam giác $DEF$ là 40 cm. :: Chu vi là $15+21+24=60$ cm.
?? Cho tam giác $ABC$, $D$ thuộc $AB$, $E$ thuộc $AC$ và $DE // BC$, $AD=3$, $DB=6$.
+ $△ADE∽△ABC$. :: Đường thẳng song song với một cạnh của tam giác.
- Tỉ số đồng dạng của hai tam giác này là $\f{1}{2}$. :: Tỉ số là $\f{AD}{AB}=\f{3}{9}=\f{1}{3}$.
+ Nếu $BC=12$ thì $DE=4$. :: $DE=12:3=4$.
- $∠ADE=∠ACB$. :: $∠ADE=∠ABC$ (đồng vị).
?= $△ABC∽△MNP$, $∠A=80°$, $∠N=35°$. Tính số đo góc $C$ (độ). :: 65 :: độ
= $∠B=∠N=35°$, $∠C=180°-80°-35°=65°$.
?= $△ABC∽△DEF$ với $AB=8$, $DE=12$, $EF=15$. Tính $BC$. :: 10
= $\f{BC}{EF}=\f{AB}{DE}=\f{8}{12}=\f{2}{3}$ nên $BC=15*\f{2}{3}=10$.
?= Tam giác $ABC$ có $MN // BC$, $AM=6$, $MB=4$, $MN=9$. Tính $BC$. :: 15
= $\f{MN}{BC}=\f{6}{10}$ nên $BC=9:0,6=15$.
?= Tam giác $ABC$ có chu vi 18 cm, đồng dạng với tam giác $DEF$ theo tỉ số $\f{3}{5}$. Tính chu vi tam giác $DEF$. :: 30 :: cm
= $18:\f{3}{5}=30$ (cm).
?! Cho $△ABC∽△MNP$, biết $AB=6$ cm, $AC=9$ cm, $MN=4$ cm, $NP=5$ cm.<br>a) Viết các cặp góc bằng nhau và dãy tỉ số các cạnh tương ứng.<br>b) Tính $BC$, $MP$.
= a) $∠A=∠M$; $∠B=∠N$; $∠C=∠P$; $\f{AB}{MN}=\f{BC}{NP}=\f{AC}{MP}$.<br>b) Tỉ số đồng dạng là $\f{6}{4}=1,5$. $BC=5*1,5=7,5$ (cm); $MP=9:1,5=6$ (cm).
?! Cho tam giác $ABC$ có $AB=8$ cm, $AC=10$ cm, $BC=12$ cm. Điểm $D$ trên cạnh $AB$ sao cho $AD=6$ cm. Qua $D$ kẻ đường thẳng song song với $BC$ cắt $AC$ tại $E$. Tính chu vi tam giác $ADE$.
= $DE // BC$ nên $△ADE∽△ABC$ với tỉ số $\f{6}{8}=\f{3}{4}$.<br>$AE=10*\f{3}{4}=7,5$ (cm); $DE=12*\f{3}{4}=9$ (cm).<br>Chu vi tam giác $ADE$ là $6+7,5+9=22,5$ (cm).
?! Cho hình bình hành $ABCD$. Đường thẳng qua $A$ cắt cạnh $BC$ tại $E$ và cắt tia $DC$ tại $F$. Kể tên các cặp tam giác đồng dạng trong hình.@hinh("A 1 2.5;B 5 2.5;C 4 0;D 0 0;E 4.5 1.25;F 8 0","ABCDA AF CF",w=300)@
= $EC // AD$ nên $△FEC∽△FAD$.<br>$AB // CF$ nên $△EAB∽△EFC$.<br>Từ hai kết quả trên suy ra $△ABE∽△FCE∽△FDA$.
== lt 50
? Trong hình, $AB // CD$, hai đường chéo cắt nhau tại $O$. Khẳng định nào đúng?@hinh("A 1 2.5;B 4 2.5;C 6 0;D 0 0;O 2.6667 1.6667","ABCDA AC BD",vt="O:b")@
> $△OAB∽△OCD$ | $△OAB∽△ODC$ | $△OAD∽△OBC$ | $△ABC∽△CDA$
= $AB // CD$ nên $△OAB∽△OCD$ ($A$ tương ứng với $C$, $B$ với $D$).
? Hình thang $ABCD$ có $AB // CD$, $AB=6$, $CD=15$, $O$ là giao điểm hai đường chéo, $OA=4$. Độ dài $OC$ là
> $10$ | $8$ | $1,6$ | $13$
= $△OAB∽△OCD$ nên $\f{OC}{OA}=\f{CD}{AB}=\f{15}{6}=2,5$, $OC=4*2,5=10$.
? $△ABC∽△DEF$ với tỉ số $\f{2}{3}$, tổng chu vi hai tam giác là 50 cm. Chu vi tam giác $ABC$ là
> 20 cm | 30 cm | 25 cm | 33 cm
= Tỉ số chu vi bằng $\f{2}{3}$. Chu vi tam giác $ABC$: $50*\f{2}{5}=20$ cm.
? Tam giác $ABC$ có ba cạnh 6 cm, 8 cm, 12 cm. Tam giác $DEF$ đồng dạng với nó có cạnh lớn nhất 9 cm. Cạnh nhỏ nhất của tam giác $DEF$ là
> 4,5 cm | 6 cm | 3 cm | 5 cm
= Tỉ số là $\f{9}{12}=\f{3}{4}$. Cạnh nhỏ nhất: $6*\f{3}{4}=4,5$ cm.
? $△ABC∽△MNP$ với tỉ số $\f{1}{2}$; $△MNP∽△DEF$ với tỉ số $\f{3}{5}$. Tỉ số đồng dạng của $△ABC$ với $△DEF$ là
> $\f{3}{10}$ | $\f{5}{6}$ | $\f{11}{10}$ | $\f{6}{5}$
= $\f{AB}{DE}=\f{AB}{MN}*\f{MN}{DE}=\f{1}{2}*\f{3}{5}$, tức là $\f{3}{10}$.
? Cho tam giác $ABC$, đường thẳng song song với $BC$ cắt tia đối của các tia $AB$, $AC$ lần lượt tại $D$, $E$. Biết $AB=6$, $AD=4$, $DE=8$. Độ dài $BC$ là
> $12$ | $10$ | $\f{16}{3}$ | $14$
= $△ADE∽△ABC$ nên $\f{BC}{DE}=\f{AB}{AD}=\f{6}{4}$, $BC=8*1,5=12$.
? Tam giác $ABC$ có $AB=4$, $BC=5$, $CA=6$, đồng dạng với tam giác $DEF$ có chu vi 45. Cạnh $EF$ (tương ứng với $BC$) là
> $15$ | $12$ | $18$ | $20$
= Tỉ số chu vi $\f{45}{4+5+6}=3$, $EF=5*3=15$.
? Bóng của một cái cây dài 7,5 m. Cùng lúc đó, cọc tre cao 2 m vuông góc với mặt đất có bóng dài 1,5 m. Chiều cao của cây là
> 10 m | 5,6 m | 8 m | 15 m
= Hai tam giác tạo bởi vật và bóng đồng dạng: $\f{h}{2}=\f{7,5}{1,5}=5$, $h=10$ m.
? Cho tam giác $ABC$ có $∠A=60°$, $∠B=80°$; tam giác $DEF$ đồng dạng với nó (chưa biết thứ tự đỉnh) có $∠D=40°$. Đỉnh $D$ tương ứng với đỉnh
> $C$ | $A$ | $B$ | không xác định được
= $∠C=180°-60°-80°=40°$ nên $D$ tương ứng với $C$.
? Tam giác $ABC$ có $DE // BC$, $DF // AC$ ($D$ thuộc $AB$, $E$ thuộc $AC$, $F$ thuộc $BC$). Số cặp tam giác đồng dạng (trong ba tam giác $ABC$, $ADE$, $DBF$) là
> $3$ | $1$ | $2$ | $0$
= $△ADE∽△ABC$, $△DBF∽△ABC$, suy ra $△ADE∽△DBF$. Có $3$ cặp.
?? Cho tam giác $ABC$ có $AB=12$ cm, $AC=18$ cm, $BC=21$ cm. Lấy $M$ trên $AB$, $N$ trên $AC$ sao cho $MN // BC$ và $MN=14$ cm.
+ Tỉ số đồng dạng của $△AMN$ với $△ABC$ là $\f{2}{3}$. :: $\f{MN}{BC}=\f{14}{21}=\f{2}{3}$.
+ $AM=8$ cm. :: $12*\f{2}{3}=8$.
- $NC=12$ cm. :: $AN=18*\f{2}{3}=12$ cm, $NC=18-12=6$ cm.
- Chu vi tam giác $AMN$ bằng 51 cm. :: $51$ cm là chu vi tam giác $ABC$. Chu vi tam giác $AMN$ là $51*\f{2}{3}=34$ cm.
?? Cho hình thang $ABCD$ ($AB // CD$) có hai cạnh bên kéo dài cắt nhau tại $I$, $AB=4$, $CD=10$, $AD=9$.
+ $△IAB∽△IDC$. :: $AB // CD$.
+ $\f{IA}{ID}=\f{2}{5}$. :: $\f{AB}{DC}=\f{4}{10}=\f{2}{5}$.
- $IA=4$. :: $5IA=2(IA+9)$, $3IA=18$, $IA=6$.
- $ID=13$. :: $ID=6+9=15$.
?= Hình thang $ABCD$ ($AB // CD$) có $AB=5$, $CD=8$, đường chéo $AC=26$ cắt $BD$ tại $O$. Tính $OA$. :: 10
= $\f{OA}{OC}=\f{AB}{CD}=\f{5}{8}$ nên $OA=26*\f{5}{13}=10$.
?= $△ABC∽△DEF$ với tỉ số $\f{3}{7}$. Hiệu chu vi hai tam giác là 24 cm. Tính chu vi tam giác $ABC$. :: 18 :: cm
= Chu vi tam giác $ABC$ là $3x$, tam giác $DEF$ là $7x$: $7x-3x=24$, $x=6$. Chu vi tam giác $ABC$ là $18$ cm.
?= Tam giác $ABC$ có $BC=20$. Trên $AB$ lấy $D$, $E$ sao cho $AD=DE=EB$. Các đường thẳng qua $D$, $E$ song song với $BC$ cắt $AC$ tại $M$, $N$. Tính $DM+EN$. :: 20
= $DM=\f{1}{3}BC$, $EN=\f{2}{3}BC$ nên tổng bằng $BC$, tức là $20$.
?= Trên bản vẽ tỉ lệ 1 : 500, một khu đất hình tam giác có ba cạnh 3 cm, 4 cm, 6 cm. Chu vi thật của khu đất là bao nhiêu mét? :: 65 :: m
= Chu vi trên bản vẽ 13 cm. Chu vi thật: $13*500=6500$ cm, tức là $65$ m.
?! Cho tam giác $ABC$, điểm $D$ trên cạnh $AB$ sao cho $AD=2DB$. Kẻ $DE // BC$ ($E$ thuộc $AC$), $EF // AB$ ($F$ thuộc $BC$).<br>a) Chứng minh $△ADE∽△EFC$.<br>b) Tìm tỉ số đồng dạng của hai tam giác đó.
= a) $DE // BC$ nên $△ADE∽△ABC$. $EF // AB$ nên $△EFC∽△ABC$. Suy ra $△ADE∽△EFC$.<br>b) $\f{AD}{AB}=\f{2}{3}$ và $\f{DE}{BC}=\f{2}{3}$. Tứ giác $DEFB$ là hình bình hành nên $EF=DB$.<br>Tỉ số đồng dạng là $\f{AD}{EF}=\f{AD}{DB}=2$.
?! Cho hình thang $ABCD$ có $AB // CD$, $AB=6$ cm, $CD=9$ cm, hai đường chéo cắt nhau tại $O$, $BD=10$ cm.<br>a) Chứng minh $OA*OD=OB*OC$.<br>b) Tính $OB$, $OD$.
= a) $AB // CD$ nên $△OAB∽△OCD$, suy ra $\f{OA}{OC}=\f{OB}{OD}$, do đó $OA*OD=OB*OC$.<br>b) $\f{OB}{OD}=\f{AB}{CD}=\f{2}{3}$ và $OB+OD=10$ nên $OB=10*\f{2}{5}=4$ (cm), $OD=6$ (cm).
?! Một người đứng cách chân cột đèn 6 m, bóng của người đó trên mặt đất dài 2 m. Người cao 1,6 m. Tính chiều cao cột đèn.@hinh("A 0 3.2;B 0 0;D 3 0;C 3 0.8;E 4 0","AB BE AE CD",vuong="ABD CDE",ghi="BD:6 m;DE:2 m;-CD:1,6 m",w=270)@
= $CD // AB$ nên $△ECD∽△EAB$, suy ra $\f{CD}{AB}=\f{ED}{EB}=\f{2}{8}=\f{1}{4}$.<br>$AB=1,6*4=6,4$ (m). Cột đèn cao 6,4 m.
== nc 55
? Tam giác $ABC$ có $AB=6$, $AC=9$, $BC=10$. Đường thẳng song song với $BC$ cắt $AB$, $AC$ tại $M$, $N$ sao cho $AM=NC$. Độ dài $AM$ là
> $3,6$ | $4$ | $4,5$ | $3$
= $\f{AM}{6}=\f{AN}{9}=\f{9-AM}{9}$. Gọi $AM=x$: $9x=6(9-x)$, $15x=54$, $x=3,6$.
? Hình bình hành $ABCD$, $M$ là trung điểm của $BC$, $AM$ cắt $BD$ tại $G$. Tỉ số $\f{BG}{BD}$ bằng
> $\f{1}{3}$ | $\f{1}{2}$ | $\f{2}{3}$ | $\f{1}{4}$
= $BM // AD$ nên $△GBM∽△GDA$, $\f{GB}{GD}=\f{BM}{AD}=\f{1}{2}$. Suy ra $\f{BG}{BD}=\f{1}{3}$.
? Tam giác $ABC$ có $MN // BC$ và $△AMN∽△ABC$ với tỉ số $\f{3}{5}$. Chu vi tứ giác $BMNC$ hơn chu vi tam giác $AMN$ là 8 cm, $BC=20$ cm. Chu vi tam giác $ABC$ là
> 80 cm | 60 cm | 50 cm | 100 cm
= Gọi chu vi tam giác $ABC$ là $x$. Chu vi tam giác $AMN$ là $0,6x$, $MN=12$. Chu vi $BMNC$ là $x-0,6x+2*12=0,4x+24$. Ta có $0,4x+24-0,6x=8$, $x=80$.
? Cho tam giác $ABC$ đều cạnh 6. Đường thẳng song song với $BC$ cắt $AB$, $AC$ tại $M$, $N$ sao cho chu vi tam giác $AMN$ bằng chu vi hình thang $BMNC$. Độ dài $AM$ là
> $4,5$ | $3$ | $4$ | $5$
= Gọi $AM=x$, tam giác $AMN$ đều. $3x=x+2(6-x)+6$, $4x=18$, $x=4,5$.
? Cho tam giác $ABC$, $D$ trên cạnh $BC$ với $BD=2DC$. Qua $D$ kẻ đường thẳng song song với $AB$ cắt $AC$ tại $E$. Tỉ số $\f{DE}{AB}$ bằng
> $\f{1}{3}$ | $\f{2}{3}$ | $\f{1}{2}$ | $\f{3}{2}$
= $△CDE∽△CBA$ nên $\f{DE}{AB}=\f{CD}{CB}=\f{1}{3}$.
? Hai cột điện cao 6 m và 9 m dựng thẳng đứng. Nối đỉnh cột này với chân cột kia bằng hai dây, hai dây cắt nhau ở độ cao (m)
> $3,6$ | $7,5$ | $3$ | $4,5$
= Gọi độ cao là $h$: $\f{h}{6}+\f{h}{9}=1$ (cộng hai tỉ số từ hai cặp tam giác đồng dạng), $3h+2h=18$, $h=3,6$.
? Tam giác $ABC$ có các cạnh $AB=4$, $BC=6$, $CA=8$. Tam giác $DEF$ đồng dạng với tam giác $ABC$ (chưa biết thứ tự đỉnh) có một cạnh dài 12. Chu vi lớn nhất của tam giác $DEF$ là
> $54$ | $36$ | $27$ | $48$
= Chu vi lớn nhất khi cạnh 12 tương ứng với cạnh nhỏ nhất 4, tỉ số 3: $18*3=54$.
? Cho $△ABC∽△DEF$, $AB+DE=14$, $BC=9$, $EF=12$. Độ dài $AB$ là
> $6$ | $8$ | $7$ | $5$
= $\f{AB}{DE}=\f{9}{12}=\f{3}{4}$ nên $AB=14*\f{3}{7}=6$.
?? Cho hình bình hành $ABCD$. Một đường thẳng qua $A$ cắt $BD$ tại $E$, cắt $BC$ tại $K$ và cắt tia $DC$ tại $G$ ($K$ nằm giữa $B$ và $C$).
+ $△EBK∽△EDA$. :: $BK // AD$.
+ $△EAB∽△EGD$. :: $AB // DG$.
- $AE^2=EK*GK$. :: $\f{EK}{EA}=\f{EB}{ED}=\f{EA}{EG}$ nên $EA^2=EK*EG$.
- $BK*DG$ thay đổi khi đường thẳng quay quanh $A$. :: $\f{BK}{AD}=\f{EB}{ED}=\f{AB}{DG}$ nên $BK*DG=AB*AD$, không đổi.
?? Cho tam giác $ABC$ có trung tuyến $AD$, $M$ thuộc $AD$ với $AM=2MD$. Đường thẳng qua $M$ song song với $BC$ cắt $AB$, $AC$ tại $P$, $Q$.
+ $△APQ∽△ABC$ với tỉ số $\f{2}{3}$. :: $\f{AP}{AB}=\f{AM}{AD}=\f{2}{3}$.
+ $M$ là trung điểm của $PQ$. :: $\f{PM}{BD}=\f{AM}{AD}=\f{MQ}{DC}$ và $BD=DC$ nên $PM=MQ$.
- Nếu $BC=18$ thì $PQ=9$. :: $PQ=18*\f{2}{3}=12$.
- Chu vi tam giác $APQ$ bằng một nửa chu vi tam giác $ABC$. :: Bằng $\f{2}{3}$ chu vi tam giác $ABC$.
?= Hình thang $ABCD$ ($AB // CD$) có $AB=3$, $CD=12$. Đường thẳng qua giao điểm $O$ hai đường chéo, song song với hai đáy, cắt $AD$ tại $M$. Tính $OM$. :: 2,4
= $\f{OM}{DC}=\f{AO}{AC}=\f{3}{15}=\f{1}{5}$ nên $OM=12:5=2,4$.
?= Tam giác $ABC$ có $AB=10$, $AC=15$. Hình thoi $ADEF$ có $D$ thuộc $AB$, $E$ thuộc $BC$, $F$ thuộc $AC$. Tính cạnh hình thoi. :: 6
= Gọi cạnh là $x$. $DE // AC$ nên $\f{DE}{AC}=\f{BD}{BA}$: $\f{x}{15}=\f{10-x}{10}$, $10x=150-15x$, $x=6$.
?= Tam giác $ABC$ có $BC=12$ cm, đường cao $AH=8$ cm. Hình vuông $MNPQ$ có $M$ thuộc $AB$, $N$ thuộc $AC$, $P$, $Q$ thuộc $BC$. Tính cạnh hình vuông. :: 4,8 :: cm
= $△AMN∽△ABC$ nên tỉ số đường cao bằng tỉ số cạnh: $\f{8-x}{8}=\f{x}{12}$, $12(8-x)=8x$, $20x=96$, $x=4,8$.
?! Cho tam giác $ABC$ có $BC=a$. Trên đường cao $AH$ lấy $K$ sao cho $AK=\f{1}{3}AH$. Đường thẳng qua $K$ song song với $BC$ cắt $AB$, $AC$ tại $M$, $N$.<br>a) Chứng minh $△AMN∽△ABC$, tìm tỉ số đồng dạng.<br>b) Biết diện tích tam giác $ABC$ là 72 cm². Tính diện tích tam giác $AMN$.
= a) $MN // BC$ nên $△AMN∽△ABC$. $MK // BH$ nên $△AMK∽△ABH$, suy ra $\f{AM}{AB}=\f{AK}{AH}=\f{1}{3}$. Tỉ số đồng dạng là $\f{1}{3}$.<br>b) $MN=\f{1}{3}BC$, $AK=\f{1}{3}AH$ nên $S_{AMN}=\f{1}{2}*\f{1}{3}BC*\f{1}{3}AH=\f{1}{9}S_{ABC}=8$ (cm²).
?! Cho tam giác $ABC$, $M$ là trung điểm của $BC$. Một đường thẳng cắt các cạnh $AB$, $AC$ lần lượt tại $D$, $E$ và cắt tia $BC$ tại $F$ ($C$ nằm giữa $B$, $F$). Qua $C$ kẻ đường thẳng song song với $AB$ cắt $DF$ tại $G$.<br>a) Chứng minh $△FCG∽△FBD$ và $△ECG∽△EAD$.<br>b) Suy ra $\f{FB}{FC}*\f{EC}{EA}*\f{DA}{DB}=1$.
= a) $CG // BD$ nên $△FCG∽△FBD$. $CG // AD$ nên $△ECG∽△EAD$.<br>b) Từ a): $\f{FB}{FC}=\f{BD}{CG}$; $\f{EC}{EA}=\f{CG}{AD}$.<br>Nhân lại: $\f{FB}{FC}*\f{EC}{EA}*\f{DA}{DB}=\f{BD}{CG}*\f{CG}{AD}*\f{AD}{BD}=1$.
?! Để đo chiều cao một tòa nhà, bạn Phong cắm một cọc cao 2 m cách tòa nhà 27 m, rồi lùi lại cách cọc 1,5 m thì mắt nhìn thấy đỉnh cọc và đỉnh tòa nhà thẳng hàng. Mắt Phong cách mặt đất 1,5 m. Tính chiều cao tòa nhà.
= Xét phần trên đường ngang tầm mắt: cọc nhô lên $2-1,5=0,5$ (m), cách mắt 1,5 m; tòa nhà cách mắt $27+1,5=28,5$ (m).<br>Cọc song song với tòa nhà nên hai tam giác đồng dạng: $\f{h}{0,5}=\f{28,5}{1,5}=19$, $h=9,5$ (m).<br>Chiều cao tòa nhà: $9,5+1,5=11$ (m).
?! Cho hình thang $ABCD$ ($AB // CD$, $AB<CD$), $O$ là giao điểm hai đường chéo. Đường thẳng qua $O$ song song với $AB$ cắt $AD$, $BC$ tại $M$, $N$.<br>a) Chứng minh $OM=ON$.<br>b) Chứng minh $\f{1}{AB}+\f{1}{CD}=\f{1}{OM}$.
= a) $OM // CD$ nên $\f{OM}{CD}=\f{AO}{AC}$; $ON // CD$ nên $\f{ON}{CD}=\f{BO}{BD}$. Vì $△OAB∽△OCD$ nên $\f{AO}{OC}=\f{BO}{OD}$, suy ra $\f{AO}{AC}=\f{BO}{BD}$. Vậy $OM=ON$.<br>b) $OM // CD$: $\f{OM}{CD}=\f{AM}{AD}$; $OM // AB$: $\f{OM}{AB}=\f{DM}{DA}$.<br>Cộng lại: $\f{OM}{CD}+\f{OM}{AB}=\f{AM+DM}{AD}=1$. Chia hai vế cho $OM$ được điều phải chứng minh.
""")
