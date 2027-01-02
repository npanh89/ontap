from t8 import doc
KEY, PHIEU, BAI_TAP = doc(34, r"""
== I. Hình thành kiến thức
# c ccc Hoạt động 1. Trường hợp cạnh – cạnh – cạnh
Tam giác $ABC$ có $AB=4$, $BC=6$, $CA=8$. Tam giác $MNP$ có $MN=6$, $NP=9$, $PM=12$.
| a) $\f{AB}{MN}=$ [[2/3|3/2|1/2]]; $\f{BC}{NP}=$ [[2/3|3/2|3/4]]; $\f{CA}{PM}=$ [[2/3|3/2|1/2]].
| b) Ba tỉ số [[bằng nhau|khác nhau]] nên $△ABC$ [[đồng dạng|không đồng dạng]] với $△MNP$.
! Trường hợp 1 (c.c.c): nếu ba cạnh của tam giác này tỉ lệ với ba cạnh của tam giác kia thì hai tam giác đồng dạng. Nên xếp các cạnh theo thứ tự từ nhỏ đến lớn rồi lập tỉ số.
# c cgc Hoạt động 2. Trường hợp cạnh – góc – cạnh
@hinh("A 0.8 2.6;B 0 0;C 3 0;D 5.2 3.9;E 4 0;F 8.5 0","ABCA DEFD",goc="ABC:70°;DEF:70°",ghi="AB:4;BC:5;DE:6;EF:7,5",w=320)@
| a) $\f{AB}{DE}=\f{4}{6}=$ [[2/3|3/2|4/5]] và $\f{BC}{EF}=\f{5}{7,5}=$ [[2/3|3/2|1/2]].
| b) Góc xen giữa hai cạnh: $∠B=$ [[góc E|góc D|góc F]] $=70°$.
| c) Vậy $△ABC∽△DEF$ theo trường hợp [[c.g.c|c.c.c|g.g]].
! Trường hợp 2 (c.g.c): hai cạnh tỉ lệ và <b>góc xen giữa</b> hai cạnh đó bằng nhau.
# c gg Hoạt động 3. Trường hợp góc – góc
Tam giác $ABC$ có $∠A=60°$, $∠B=50°$. Tam giác $DEF$ có $∠D=60°$, $∠F=70°$.
| a) $∠E=$ [[50°|60°|70°]].
| b) $∠A=∠D$, $∠B=$ [[góc E|góc F|góc D]] nên $△ABC∽△$ [[DEF|DFE|EDF]] theo trường hợp [[g.g|c.g.c|c.c.c]].
! Trường hợp 3 (g.g): hai góc của tam giác này lần lượt bằng hai góc của tam giác kia. Đây là trường hợp hay dùng nhất.
# c tt Hoạt động 4. Tỉ số hai đường trung tuyến tương ứng
Cho $△MNP∽△ABC$ với tỉ số $k$, $AD$ và $MQ$ là hai đường trung tuyến ($D$ thuộc $BC$, $Q$ thuộc $NP$).
| a) $\f{NP}{BC}=k$, mà $NQ=\f{1}{2}NP$, $BD=\f{1}{2}BC$ nên $\f{NQ}{BD}=$ [[k|k/2|2k]].
| b) $∠N=∠B$ và $\f{MN}{AB}=\f{NQ}{BD}$ nên $△MNQ∽△ABD$ theo trường hợp [[c.g.c|c.c.c|g.g]].
| c) Suy ra $\f{MQ}{AD}=$ [[k|k/2|1]].
! Hai tam giác đồng dạng với tỉ số $k$ thì tỉ số hai đường trung tuyến tương ứng, hai đường phân giác tương ứng cũng bằng $k$.
== II. Luyện tập
# c b1 Bài 1. Chọn trường hợp đồng dạng
Hai tam giác $ABC$ và $MNP$ đồng dạng theo trường hợp nào?
- a) $∠A=∠M$, $∠C=∠P$ :: [[g.g|c.c.c|c.g.c|Chưa đủ điều kiện]]
- b) $AB=3$, $BC=5$, $CA=7$, $MN=6$, $NP=10$, $PM=14$ :: [[c.c.c|g.g|c.g.c|Chưa đủ điều kiện]]
- c) $\f{AB}{MN}=\f{AC}{MP}$ và $∠A=∠M$ :: [[c.g.c|c.c.c|g.g|Chưa đủ điều kiện]]
- d) $\f{AB}{MN}=\f{AC}{MP}$ và $∠B=∠N=40°$ :: [[Chưa đủ điều kiện|c.g.c|g.g|c.c.c]]
! Ở câu d, góc bằng nhau không xen giữa hai cạnh tỉ lệ nên chưa kết luận được.
# c b2 Bài 2. Tính độ dài
Trong tam giác $ABC$ có $AB=6$, $AC=9$. Điểm $D$ thuộc cạnh $AC$ sao cho $∠ABD=∠ACB$.@hinh("A 1.2 3;B 0 0;C 5.5 0;D 2.83 1.86","ABCA BD",goc="ABD;BCA",ghi="AB:6",vt="D:tr")@
| a) Hai tam giác $ABD$ và $ACB$ có góc chung là góc [[A|B|C]] và $∠ABD=∠ACB$ nên $△ABD∽△$ [[ACB|ABC|CAB]] (g.g).
| b) Suy ra $\f{AB}{AC}=\f{AD}{AB}$, do đó $AD=\f{AB^2}{AC}=$ [[4|6|3]].
| c) $DC=$ [[5|4|3]].
# v b3 Bài 3. Chứng minh đồng dạng
Cho tam giác $ABC$ có $AB=8$ cm, $AC=12$ cm. Trên $AB$ lấy $E$, trên $AC$ lấy $F$ sao cho $AE=6$ cm, $AF=4$ cm. Chứng minh $△AEF∽△ACB$.
> $\f{AE}{AC}=\f{6}{12}=\f{1}{2}$; $\f{AF}{AB}=\f{4}{8}=\f{1}{2}$.<br>Hai tam giác $AEF$ và $ACB$ có góc $A$ chung và $\f{AE}{AC}=\f{AF}{AB}$ nên $△AEF∽△ACB$ (c.g.c).
== III. Vận dụng
# v vd Bài 4. Đo chiều cao cây bằng gương
Đặt một chiếc gương nhỏ tại $C$ trên mặt đất, cách gốc cây 9 m. Bạn Hà đứng lùi lại cách gương 1,5 m thì nhìn thấy ngọn cây trong gương. Mắt Hà cách mặt đất 1,4 m. Biết góc tạo bởi tia tới và tia phản xạ với mặt gương bằng nhau. Tính chiều cao của cây.@hinh("A 0 3.9;B 0 0;C 4.5 0;D 6 0;E 6 1.3","AB BD AC EC ED",vuong="ABC EDC",goc="BCA;ECD",ghi="BC:9 m;CD:1,5 m;ED:1,4 m",w=300,vt="C:b")@
> Hai tam giác $ABC$ và $EDC$ có $∠B=∠D=90°$, $∠ACB=∠ECD$ nên $△ABC∽△EDC$ (g.g).<br>$\f{AB}{ED}=\f{BC}{DC}=\f{9}{1,5}=6$, suy ra $AB=1,4*6=8,4$ (m).
""", r"""
== cb 45
? Hai tam giác có hai góc lần lượt bằng nhau thì đồng dạng theo trường hợp
> góc – góc | cạnh – cạnh – cạnh | cạnh – góc – cạnh | chưa kết luận được
= Đó là trường hợp góc – góc (g.g).
? Tam giác có ba cạnh 2; 3; 4 đồng dạng với tam giác có ba cạnh
> $8;12;16$ | $4;5;6$ | $4;6;9$ | $6;9;16$
= $\f{8}{2}=\f{12}{3}=\f{16}{4}=4$ nên đồng dạng với tam giác có ba cạnh $8;12;16$.
? Tam giác $ABC$ có $∠A=40°$, $∠B=75°$. Tam giác nào sau đây đồng dạng với tam giác $ABC$?
> Tam giác có hai góc 40° và 65° | Tam giác có hai góc 40° và 70° | Tam giác có hai góc 75° và 60° | Tam giác có hai góc 65° và 65°
= $∠C=180°-40°-75°=65°$. Tam giác có hai góc 40° và 65° thì góc còn lại là 75°, đồng dạng với tam giác $ABC$.
? Hai tam giác $ABC$ và $DEF$ có $\f{AB}{DE}=\f{BC}{EF}$. Cần thêm điều kiện nào để $△ABC∽△DEF$ (c.g.c)?
> $∠B=∠E$ | $∠A=∠D$ | $∠C=∠F$ | $∠A=∠E$
= Góc phải xen giữa hai cạnh tỉ lệ: $AB$, $BC$ xen góc $B$; $DE$, $EF$ xen góc $E$. Vậy cần $∠B=∠E$.
? Hai tam giác $ABC$ và $MNP$ có $\f{AB}{NP}=\f{BC}{PM}=\f{CA}{MN}$. Khi đó
> $△ABC∽△NPM$ | $△ABC∽△MNP$ | $△ABC∽△PNM$ | $△ABC∽△NMP$
= $AB$ ứng với $NP$, $BC$ ứng với $PM$, $CA$ ứng với $MN$, nên $A→N$, $B→P$, $C→M$: $△ABC∽△NPM$.
? Tam giác $ABC$ có $AB=5$, $AC=8$, $∠A=60°$. Tam giác $DEF$ có $DE=15$, $DF=24$. Để hai tam giác đồng dạng theo trường hợp c.g.c cần
> $∠D=60°$ | $∠E=60°$ | $∠F=60°$ | $EF=21$
= $\f{AB}{DE}=\f{AC}{DF}=\f{1}{3}$ nên góc xen giữa $∠D$ phải bằng $∠A$, tức là $∠D=60°$.
? Trong hình có $∠ADE=∠ACB$. Khẳng định nào đúng?@hinh("A 1.5 3.5;B 0 0;C 5 0;D 0.75 1.75;E 2.54 2.46","ABCA DE",goc="ADE;ACB",vt="E:tr;D:l")@
> $△ADE∽△ACB$ | $△ADE∽△ABC$ | $△ADE∽△BAC$ | $△ADE∽△CAB$
= Góc $A$ chung, $∠ADE=∠ACB$ nên $D$ tương ứng với $C$: $△ADE∽△ACB$ (g.g).
? Cho $△ABC∽△DEF$ (g.g), $AB=6$, $BC=10$, $DE=9$. Độ dài $EF$ là
> $15$ | $13$ | $\f{20}{3}$ | $5,4$
= $\f{EF}{BC}=\f{DE}{AB}=\f{9}{6}=1,5$ nên $EF=15$.
? Hai tam giác cân có góc ở đỉnh bằng nhau thì
> đồng dạng với nhau | bằng nhau | không đồng dạng | chỉ đồng dạng khi có cạnh đáy bằng nhau
= Góc ở đỉnh bằng nhau nên các góc ở đáy cũng bằng nhau, hai tam giác đồng dạng (g.g).
? Cặp tam giác nào <b>không</b> đồng dạng, biết độ dài ba cạnh của chúng?
> $3;4;6$ và $9;12;15$ | $3;4;5$ và $6;8;10$ | $2;3;3$ và $4;6;6$ | $5;6;7$ và $10;12;14$
= $\f{9}{3}=\f{12}{4}=3$ nhưng $\f{15}{6}=2,5$ nên cặp $3;4;6$ và $9;12;15$ không đồng dạng.
? Tam giác $ABC$ có $AB=4$, $BC=6$, $∠B=50°$; tam giác $MNP$ có $MN=6$, $NP=9$, $∠N=50°$. Tỉ số $\f{AC}{MP}$ bằng
> $\f{2}{3}$ | $\f{3}{2}$ | $\f{4}{9}$ | $1$
= $\f{AB}{MN}=\f{BC}{NP}=\f{2}{3}$, $∠B=∠N$ nên $△ABC∽△MNP$ (c.g.c). Do đó $\f{AC}{MP}=\f{2}{3}$.
? Cho tam giác $ABC$, $D$ thuộc $AB$, $E$ thuộc $AC$ với $AD=2$, $AB=6$, $AE=3$, $AC=9$. Khẳng định nào đúng?
> $△ADE∽△ABC$ | $△ADE∽△ACB$ | $△AED∽△ABC$ | Hai tam giác không đồng dạng
= $\f{AD}{AB}=\f{2}{6}=\f{1}{3}$; $\f{AE}{AC}=\f{3}{9}=\f{1}{3}$, góc $A$ chung nên $△ADE∽△ABC$ (c.g.c).
? Hai đường cao $BD$, $CE$ của tam giác nhọn $ABC$. Hai tam giác $ABD$ và $ACE$ đồng dạng vì
> có góc $A$ chung và $∠ADB=∠AEC=90°$ | có ba cạnh bằng nhau | $AB=AC$ | $BD=CE$
= Hai tam giác có góc $A$ chung và $∠ADB=∠AEC=90°$ nên đồng dạng (g.g).
? $AB$ và $CD$ cắt nhau tại $O$, $∠OAC=∠ODB$. Khi đó
> $△OAC∽△ODB$ | $△OAC∽△OBD$ | $△OCA∽△ODB$ | $△AOC∽△BOD$
= $∠AOC=∠DOB$ (đối đỉnh) và $∠OAC=∠ODB$ nên $△OAC∽△ODB$ (g.g).
?? Cho tam giác $ABC$ có $AB=6$, $BC=8$, $CA=10$ và tam giác $DEF$ có $DE=9$, $EF=12$, $FD=15$.
+ $\f{AB}{DE}=\f{2}{3}$. :: $\f{6}{9}=\f{2}{3}$.
+ $△ABC∽△DEF$ (c.c.c). :: $\f{6}{9}=\f{8}{12}=\f{10}{15}$.
- $∠A=∠E$. :: $A$ tương ứng với $D$ nên $∠A=∠D$.
- Chu vi tam giác $DEF$ gấp 2 lần chu vi tam giác $ABC$. :: $36:24=1,5$.
?? Mỗi khẳng định sau đúng hay sai?
+ Hai tam giác có một cặp góc bằng nhau và hai cạnh kề góc đó tương ứng tỉ lệ thì đồng dạng. :: Trường hợp c.g.c.
- Hai tam giác có một góc bằng nhau thì đồng dạng. :: Cần ít nhất hai góc bằng nhau hoặc thêm điều kiện về cạnh.
+ Hai tam giác vuông cân luôn đồng dạng. :: Đều có các góc 90°, 45°, 45°.
- Hai tam giác có hai cạnh tỉ lệ thì đồng dạng. :: Cần thêm góc xen giữa bằng nhau hoặc cạnh thứ ba tỉ lệ.
?= Tam giác $ABC$ có ba cạnh 5; 6; 9. Tam giác $DEF$ đồng dạng với nó có cạnh nhỏ nhất bằng 15. Tính cạnh lớn nhất của tam giác $DEF$. :: 27
= Tỉ số $\f{15}{5}=3$, cạnh lớn nhất $9*3=27$.
?= Cho $∠A=∠D$, $∠B=∠E$, $AC=12$, $DF=8$, $AB=9$. Tính $DE$. :: 6
= $△ABC∽△DEF$ (g.g): $\f{DE}{AB}=\f{DF}{AC}=\f{8}{12}=\f{2}{3}$, $DE=9*\f{2}{3}=6$.
?= Tam giác $ABC$ có $D$ thuộc $BC$ sao cho $∠BAD=∠BCA$, $AB=8$, $BD=4$. Tính $BC$. :: 16
= $△BAD∽△BCA$ (góc $B$ chung, $∠BAD=∠BCA$), $\f{BA}{BC}=\f{BD}{BA}$, $BC=\f{8*8}{4}=16$.
?= Hai tam giác $ABC$ và $MNP$ có $AB=4$, $AC=6$, $∠A=∠M$, $MN=10$, $MP=15$, $BC=7$. Tính $NP$. :: 17,5
= $\f{MN}{AB}=\f{MP}{AC}=2,5$, $∠A=∠M$ nên hai tam giác đồng dạng (c.g.c), $NP=7*2,5=17,5$.
?! Hai tam giác có độ dài các cạnh như sau có đồng dạng không? Vì sao?<br>a) 4 cm, 5 cm, 6 cm và 8 cm, 10 cm, 12 cm; &nbsp; b) 3 cm, 4 cm, 6 cm và 9 cm, 15 cm, 18 cm.
= a) $\f{4}{8}=\f{5}{10}=\f{6}{12}=\f{1}{2}$ nên đồng dạng (c.c.c).<br>b) $\f{3}{9}=\f{1}{3}$; $\f{4}{15}!=\f{1}{3}$ nên không đồng dạng.
?! Cho tam giác $ABC$ có $AB=10$ cm, $AC=20$ cm. Trên $AC$ lấy $D$ sao cho $AD=5$ cm. Chứng minh $∠ABD=∠ACB$.
= $\f{AD}{AB}=\f{5}{10}=\f{1}{2}$; $\f{AB}{AC}=\f{10}{20}=\f{1}{2}$.<br>Hai tam giác $ABD$ và $ACB$ có góc $A$ chung, $\f{AD}{AB}=\f{AB}{AC}$ nên $△ABD∽△ACB$ (c.g.c). Suy ra $∠ABD=∠ACB$.
?! Cho hình thang $ABCD$ ($AB // CD$) có $∠DAB=∠DBC$, $AB=4$ cm, $DB=6$ cm.<br>a) Chứng minh $△ABD∽△BDC$.<br>b) Tính $CD$.@hinh("A 0.6 1.5;B 2.6 1.5;C 4.5 0;D 0 0","ABCDA BD",goc="DAB;DBC",ghi="AB:4")@
= a) $∠DAB=∠DBC$ (giả thiết), $∠ABD=∠BDC$ (so le trong, $AB // CD$). Vậy $△ABD∽△BDC$ (g.g).<br>b) $\f{AB}{BD}=\f{BD}{DC}$ nên $CD=\f{6*6}{4}=9$ (cm).
== lt 50
? Tam giác $ABC$ có $AB=12$, $AC=15$, $BC=18$. Trên $AB$ lấy $M$ với $AM=10$, trên $AC$ lấy $N$ với $AN=8$. Độ dài $MN$ là
> $12$ | $15$ | $10$ | $9,6$
= $\f{AM}{AC}=\f{10}{15}=\f{2}{3}$, $\f{AN}{AB}=\f{8}{12}=\f{2}{3}$, góc $A$ chung nên $△AMN∽△ACB$. $MN=18*\f{2}{3}=12$.
? Tam giác nhọn $ABC$ có hai đường cao $BD$, $CE$ cắt nhau tại $H$. Khẳng định nào đúng?
> $HB*HD=HC*HE$ | $HB*HE=HC*HD$ | $HB*HC=HD*HE$ | $HB=HC$
= $△HBE∽△HCD$ (g.g) nên $\f{HB}{HC}=\f{HE}{HD}$, suy ra $HB*HD=HC*HE$.
? Tam giác $ABC$ có $∠B=2∠C$, $BD$ là tia phân giác của góc $B$ ($D$ thuộc $AC$). Tam giác $ABD$ đồng dạng với tam giác
> $ACB$ | $ABC$ | $BCD$ | $CAB$
= $∠ABD=\f{1}{2}∠B=∠C$, góc $A$ chung nên $△ABD∽△ACB$. Tam giác cần tìm là $ACB$.
? Tam giác $ABC$ có $D$ thuộc $AC$, $∠ABD=∠C$, $AD=4$, $DC=5$. Độ dài $AB$ là
> $6$ | $4,5$ | $\sqrt{20}$ | $9$
= $AB^2=AD*AC=4*9=36$ nên $AB=6$.
? Hình bình hành $ABCD$, $E$ thuộc $BC$, $DE$ cắt đường thẳng $AB$ tại $F$. Tam giác $FBE$ đồng dạng với tam giác
> $DCE$ | $CDE$ | $ECD$ | $ADE$
= $∠FEB=∠DEC$ (đối đỉnh), $∠FBE=∠DCE$ (so le trong) nên $△FBE∽△DCE$: $F$ ứng với $D$, $B$ ứng với $C$.
? Hai tam giác đồng dạng có tỉ số $\f{2}{5}$. Tỉ số hai đường trung tuyến tương ứng là
> $\f{2}{5}$ | $\f{4}{25}$ | $\f{5}{2}$ | $\f{1}{5}$
= Dùng trường hợp c.g.c cho hai tam giác tạo bởi trung tuyến, tỉ số hai trung tuyến bằng tỉ số đồng dạng $\f{2}{5}$.
? Hai tam giác đồng dạng theo tỉ số $3$. Tỉ số diện tích của chúng là
> $9$ | $3$ | $6$ | $27$
= Cạnh đáy và chiều cao đều gấp 3 lần nên diện tích gấp $3*3=9$ lần.
? Tứ giác $ABCD$ có $AB=4$, $BC=5$ và $AC=6$, $AD=9$, $∠BAC=∠CAD$. Độ dài $CD$ là
> $7,5$ | $6$ | $10$ | $8$
= $\f{AB}{AC}=\f{4}{6}=\f{6}{9}=\f{AC}{AD}$, $∠BAC=∠CAD$ nên $△ABC∽△ACD$ (c.g.c). $CD=5*\f{6}{4}=7,5$.
? Tam giác $ABC$ cân tại $A$, $∠A=36°$, $BD$ là phân giác góc $B$. Tam giác nào đồng dạng với tam giác $ABC$?
> tam giác $BCD$ | tam giác $ABD$ | cả hai tam giác $ABD$ và $BCD$ | không có tam giác nào
= $∠B=∠C=72°$, $∠DBC=36°$, $∠C=72°$. $A→B$, $B→C$, $C→D$: $△ABC∽△BCD$.
? Cột cờ có bóng dài 10 m, cùng lúc thước 1 m đặt vuông góc với mặt đất có bóng 0,8 m. Cột cờ cao
> 12,5 m | 8 m | 10,8 m | 9,2 m
= Hai tam giác đồng dạng (g.g): $\f{h}{1}=\f{10}{0,8}=12,5$. Cột cờ cao 12,5 m.
?? Cho tam giác $ABC$ nhọn, đường cao $BD$ và $CE$.
+ $△ABD∽△ACE$. :: Góc $A$ chung, hai góc vuông tại $D$ và $E$.
+ $AE*AB=AD*AC$. :: Từ $\f{AB}{AC}=\f{AD}{AE}$.
+ $∠AED=∠ACB$. :: $\f{AD}{AB}=\f{AE}{AC}$, góc $A$ chung nên $△ADE∽△ABC$ (c.g.c), $∠AED=∠ACB$.
- $DE // BC$. :: $∠AED=∠ACB$, không phải $∠AED=∠ABC$, nên nói chung $DE$ không song song với $BC$.
?? Cho góc $xOy$. Trên tia $Ox$ lấy $A$, $B$ với $OA=5$, $OB=16$. Trên tia $Oy$ lấy $C$, $D$ với $OC=8$, $OD=10$.
+ $△OCB∽△OAD$. :: $\f{OC}{OA}=\f{8}{5}$, $\f{OB}{OD}=\f{16}{10}=\f{8}{5}$, góc $O$ chung.
- $△OAC∽△OBD$. :: $\f{OA}{OB}=\f{5}{16}$, $\f{OC}{OD}=\f{4}{5}$, khác nhau.
+ $\f{CB}{AD}=\f{8}{5}$. :: Tỉ số đồng dạng của $△OCB$ với $△OAD$.
- $∠OBC=∠OAD$. :: $∠OBC=∠ODA$ vì $B$ tương ứng với $D$.
?= Tam giác $ABC$ có $AB=9$, $AC=12$, $BC=7$. Trên tia đối của tia $AB$ lấy $D$ với $AD=4$, trên tia đối của tia $AC$ lấy $E$ với $AE=3$. Tính tỉ số $\f{BC}{DE}$. :: 3
= $\f{AB}{AE}=\f{9}{3}=3$; $\f{AC}{AD}=\f{12}{4}=3$; $∠BAC=∠EAD$ (đối đỉnh). $△ABC∽△AED$ (c.g.c), tỉ số bằng $3$.
?= Tam giác $ABC$ có $AB=6$, $BC=9$, $D$ thuộc $BC$ với $BD=4$. Biết $AC=7,5$. Tính $AD$. :: 5
= $\f{BD}{BA}=\f{4}{6}=\f{2}{3}$; $\f{BA}{BC}=\f{6}{9}=\f{2}{3}$; góc $B$ chung nên $△BDA∽△BAC$. $AD=7,5*\f{2}{3}=5$.
?= Hai tam giác đồng dạng có chu vi 15 cm và 20 cm. Diện tích tam giác nhỏ là 27 cm². Tính diện tích tam giác lớn. :: 48 :: cm²
= Tỉ số đồng dạng $\f{15}{20}=\f{3}{4}$; cạnh đáy và chiều cao tương ứng cùng theo tỉ số đó nên tỉ số diện tích là $\f{3}{4}*\f{3}{4}=\f{9}{16}$. Diện tích tam giác lớn: $27:\f{9}{16}=48$ (cm²).
?= Hình thang $ABCD$ ($AB // CD$), $∠A=∠CBD$, $AB=9$, $CD=16$. Tính $BD$. :: 12
= $△ABD∽△BDC$ (g.g) nên $BD^2=AB*CD=9*16=144$, $BD=12$.
?! Cho tam giác $ABC$, $D$ thuộc $BC$ sao cho $∠DAC=∠ABC$.<br>a) Chứng minh $AC^2=CD*CB$.<br>b) Biết $AC=6$ cm, $CD=3$ cm, $AB=8$ cm. Tính $BD$ và $AD$.
= a) $△CAD∽△CBA$ (góc $C$ chung, $∠DAC=∠ABC$) nên $\f{CA}{CB}=\f{CD}{CA}$, suy ra $AC^2=CD*CB$.<br>b) $CB=\f{36}{3}=12$ (cm), $BD=12-3=9$ (cm). $\f{AD}{BA}=\f{CA}{CB}=\f{1}{2}$ nên $AD=4$ (cm).
?! Cho tam giác $ABC$ nhọn, các đường cao $AD$, $BE$ cắt nhau tại $H$.<br>a) Chứng minh $△CDA∽△CEB$.<br>b) Chứng minh $HA*HD=HB*HE$.<br>c) Chứng minh $△CDE∽△CAB$.
= a) Góc $C$ chung, $∠CDA=∠CEB=90°$ nên $△CDA∽△CEB$ (g.g).<br>b) $∠AEH=∠BDH=90°$, $∠AHE=∠BHD$ (đối đỉnh) nên $△HAE∽△HBD$, $\f{HA}{HB}=\f{HE}{HD}$, suy ra $HA*HD=HB*HE$.<br>c) Từ a): $\f{CD}{CE}=\f{CA}{CB}$ nên $\f{CD}{CA}=\f{CE}{CB}$, góc $C$ chung. Vậy $△CDE∽△CAB$ (c.g.c).
?! Hai tam giác $ABC$ và $A'B'C'$ đồng dạng với tỉ số $k$. Gọi $AM$, $A'M'$ là hai trung tuyến tương ứng. Chứng minh $\f{AM}{A'M'}=k$.
= $\f{AB}{A'B'}=\f{BC}{B'C'}=k$ và $∠B=∠B'$. Vì $BM=\f{1}{2}BC$, $B'M'=\f{1}{2}B'C'$ nên $\f{BM}{B'M'}=k$.<br>Do đó $△ABM∽△A'B'M'$ (c.g.c) với tỉ số $k$, suy ra $\f{AM}{A'M'}=k$.
== nc 55
? Tam giác $ABC$ có $AB=4$, $AC=5$, $BC=6$. Khẳng định nào đúng?
> $∠A=2∠C$ | $∠A=2∠B$ | $∠B=2∠C$ | $∠A=∠B+∠C$
= Trên tia đối của tia $AB$ lấy $D$ sao cho $AD=AC=5$, $BD=9$. $\f{BA}{BC}=\f{4}{6}=\f{6}{9}=\f{BC}{BD}$ nên $△BAC∽△BCD$, $∠BCA=∠BDC$. Mà $∠BAC=2∠D$ (góc ngoài tam giác cân $ACD$) nên $∠A=2∠C$.
? Hình vuông $ABCD$ cạnh 4, $M$ là trung điểm của $AB$, $N$ thuộc $BC$ sao cho $∠DMN=90°$. Độ dài $BN$ là
> $1$ | $2$ | $1,5$ | $0,5$
= $∠AMD+∠BMN=90°$, $∠AMD+∠ADM=90°$ nên $∠ADM=∠BMN$. $△ADM∽△BMN$: $\f{BN}{AM}=\f{BM}{AD}=\f{2}{4}$, $BN=1$.
? Tam giác $ABC$ có ba góc nhọn, đường cao $AD$, trực tâm $H$, $BD=3$, $DC=4$, $AD=6$. Độ dài $HD$ là
> $2$ | $3$ | $1,5$ | $2,5$
= $△HBD∽△CAD$ (cùng phụ với góc $C$): $\f{HD}{CD}=\f{BD}{AD}$, $HD=\f{3*4}{6}=2$.
? Cho tam giác $ABC$, $D$ trên $AB$, $E$ trên $AC$ với $AD*AB=AE*AC$. Biết $DE=5$, $BC=10$, diện tích tam giác $ADE$ bằng 6. Diện tích tứ giác $BCED$ là
> $18$ | $24$ | $12$ | $6$
= $△ADE∽△ACB$ (c.g.c) với tỉ số $\f{1}{2}$. Diện tích tam giác $ABC$ là $6*4=24$, tứ giác là $24-6=18$.
? Tam giác $ABC$ có $AB=AC$, $M$ là trung điểm của $BC$, $D$ thuộc $AB$, $E$ thuộc $AC$ với $∠DME=∠B$. Tích $BD*CE$ bằng
> $BM^2$ | $AB^2$ | $DE^2$ | $BC^2$
= $∠BMD+∠DME+∠EMC=180°$, $∠BMD+∠B+∠BDM=180°$ nên $∠EMC=∠BDM$. $△BDM∽△CME$, $BD*CE=BM*CM=BM^2$.
? Cho tam giác $ABC$ có $G$ là trọng tâm, đường thẳng qua $G$ song song với $BC$ chia tam giác thành hai phần. Tỉ số diện tích phần chứa $A$ và cả tam giác là
> $\f{4}{9}$ | $\f{2}{3}$ | $\f{1}{2}$ | $\f{5}{9}$
= Tỉ số đồng dạng là $\f{2}{3}$; cạnh đáy và chiều cao tương ứng cùng theo tỉ số đó nên tỉ số diện tích là $\f{2}{3}*\f{2}{3}=\f{4}{9}$.
? Tam giác $ABC$ có $∠A=120°$, $AD$ là phân giác, $AB=3$, $AC=6$. Độ dài $AD$ là
> $2$ | $3$ | $2,5$ | $1,5$
= Kẻ $DE // AB$ ($E$ thuộc $AC$). $∠ADE=∠BAD=60°=∠DAE$ nên tam giác $ADE$ đều, $AD=DE=AE=x$. $\f{DE}{AB}=\f{CE}{CA}$: $\f{x}{3}=\f{6-x}{6}$, $6x=18-3x$, $x=2$.
? Hai tam giác đồng dạng có diện tích $16$ cm² và $49$ cm². Một cạnh của tam giác nhỏ dài 12 cm. Cạnh tương ứng của tam giác lớn dài
> 21 cm | 36,75 cm | 19 cm | 28 cm
= Gọi tỉ số đồng dạng là $k$; cạnh đáy và chiều cao tương ứng cùng theo tỉ số $k$ nên $k^2=\f{16}{49}$, $k=\f{4}{7}$. Cạnh tương ứng: $12*\f{7}{4}=21$ cm.
?? Cho hình bình hành $ABCD$, $AC>BD$. Kẻ $CE ⊥ AB$ tại $E$, $CF ⊥ AD$ tại $F$, $BH ⊥ AC$ tại $H$.
+ $△ABH∽△ACE$. :: Góc $A$ chung, hai góc vuông tại $H$, $E$.
+ $AB*AE=AC*AH$. :: Từ $\f{AB}{AC}=\f{AH}{AE}$.
+ $△CBH∽△ACF$. :: $∠BCH=∠CAF$ (so le trong), hai góc vuông tại $H$, $F$.
- $AB*AE+AD*AF=2AC^2$. :: $AB*AE+AD*AF=AC*AH+AC*CH=AC*(AH+CH)=AC^2$.
?? Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$, $BH=4$, $CH=9$.
+ $△HBA∽△HAC$. :: $∠AHB=∠CHA=90°$, $∠HBA=∠HAC$ (cùng phụ với góc $C$).
+ $AH=6$. :: $AH^2=BH*CH=36$.
- $△ABC∽△HAB$. :: Đúng thứ tự phải là $△ABC∽△HBA$.
- Diện tích tam giác $ABC$ bằng 78. :: $\f{1}{2}*13*6=39$.
?= Hình chữ nhật $ABCD$ có $AB=12$, $BC=9$. Kẻ $AH ⊥ BD$. Biết $BD=15$. Tính $AH$. :: 7,2
= $△AHB∽△DAB$ (góc $B$ chung, góc vuông): $\f{AH}{DA}=\f{AB}{DB}$, $AH=\f{9*12}{15}=7,2$.
?= Tam giác $ABC$ có $AB=8$, $AC=6$, $D$ thuộc $BC$ sao cho $∠ADC=∠BAC$, $BC=9$. Tính $CD$. :: 4
= $△ADC∽△BAC$ (góc $C$ chung): $\f{CD}{CA}=\f{CA}{CB}$, $CD=\f{36}{9}=4$.
?= Hình thang vuông $ABCD$ ($∠A=∠D=90°$) có $AC ⊥ BD$, $AB=4$, $CD=9$. Tính $AD$. :: 6
= $∠ABD=∠DAC$ (cùng phụ với $∠ADB$) nên $△ABD∽△DAC$: $\f{AB}{DA}=\f{AD}{DC}$, $AD^2=36$, $AD=6$.
?! Cho tam giác $ABC$ nhọn, các đường cao $AD$, $BE$, $CF$ cắt nhau tại $H$.<br>a) Chứng minh $BH*BE=BD*BC$.<br>b) Chứng minh $BH*BE+CH*CF=BC^2$.<br>c) Chứng minh $H$ cách đều ba cạnh của tam giác $DEF$.
= a) $△BDH∽△BEC$ (góc $B$ chung, góc vuông) nên $\f{BD}{BE}=\f{BH}{BC}$, suy ra $BH*BE=BD*BC$.<br>b) Tương tự $CH*CF=CD*BC$. Cộng lại: $BH*BE+CH*CF=BC*(BD+CD)=BC^2$.<br>c) $△BDF∽△BAC$ (c.g.c, suy ra từ $△BDA∽△BFC$) nên $∠BDF=∠BAC$; tương tự $∠CDE=∠BAC$. Do đó $∠ADF=∠ADE$, $DA$ là phân giác góc $EDF$. Tương tự $EB$, $FC$ là phân giác hai góc còn lại nên $H$ là giao điểm ba đường phân giác, cách đều ba cạnh.
?! Cho tam giác $ABC$ có $AB=6$ cm, $AC=12$ cm, $AD$ là phân giác góc $A$ ($D$ thuộc $BC$). Trên tia $AD$ lấy $E$ sao cho $∠ACE=∠ADB$.<br>a) Chứng minh $△ABD∽△AEC$ và $AB*AC=AD*AE$.<br>b) Chứng minh $AD*DE=BD*DC$.<br>c) Suy ra $AD^2=AB*AC-BD*DC$.
= a) $∠BAD=∠EAC$, $∠ADB=∠ACE$ nên $△ABD∽△AEC$ (g.g). Suy ra $\f{AB}{AE}=\f{AD}{AC}$, $AB*AC=AD*AE$.<br>b) $∠ABD=∠AEC$, tức là $∠ABD=∠CED$; $∠ADB=∠CDE$ (đối đỉnh) nên $△ADB∽△CDE$, $\f{AD}{CD}=\f{DB}{DE}$, $AD*DE=BD*DC$.<br>c) $AD^2=AD*(AE-DE)=AD*AE-AD*DE=AB*AC-BD*DC$.
?! Hình vuông $ABCD$, $E$ là trung điểm của $AB$, $F$ thuộc $BC$ với $BF=\f{1}{4}BC$.<br>a) Chứng minh $△EBF∽△DAE$.<br>b) Chứng minh $∠DEF=90°$.<br>c) Chứng minh $△DEF∽△DAE$.
= Gọi cạnh hình vuông là $4a$: $AE=EB=2a$, $BF=a$, $AD=4a$.<br>a) $\f{EB}{DA}=\f{2a}{4a}=\f{1}{2}$; $\f{BF}{AE}=\f{a}{2a}=\f{1}{2}$; $∠B=∠A=90°$. Vậy $△EBF∽△DAE$ (c.g.c).<br>b) $∠BEF=∠ADE$ nên $∠BEF+∠AED=∠ADE+∠AED=90°$, suy ra $∠DEF=90°$.<br>c) $\f{EF}{DE}=\f{1}{2}=\f{AE}{DA}$ nên $\f{EF}{AE}=\f{DE}{DA}$, $∠DEF=∠DAE=90°$. Vậy $△DEF∽△DAE$ (c.g.c).
?! Cho tam giác đều $ABC$, $M$ là trung điểm của $BC$. Góc $xMy=60°$ quay quanh $M$ sao cho $Mx$ cắt $AB$ tại $D$, $My$ cắt $AC$ tại $E$.<br>a) Chứng minh $△BDM∽△CME$.<br>b) Chứng minh $DM$ là tia phân giác của góc $BDE$.
= a) $∠BDM+∠BMD=120°$ (vì $∠B=60°$), $∠CME+∠BMD=120°$ (vì $∠DME=60°$) nên $∠BDM=∠CME$. Cùng với $∠B=∠C=60°$ suy ra $△BDM∽△CME$ (g.g).<br>b) Từ a): $\f{BD}{CM}=\f{DM}{ME}$, mà $CM=BM$ nên $\f{BD}{BM}=\f{DM}{ME}$. Lại có $∠B=∠DME=60°$ nên $△BDM∽△MDE$ (c.g.c). Suy ra $∠BDM=∠MDE$, $DM$ là phân giác góc $BDE$.
""")
