from t8 import doc
KEY, PHIEU, BAI_TAP = doc(17, r"""
== I. Hình thành kiến thức
# c kp Hoạt động 1. Đo và so sánh
Tam giác $ABC$ có $AB=3$ cm, $AC=6$ cm, $AD$ là đường phân giác. Đo được $DB=2,4$ cm, $DC=4,8$ cm.
| a) $\f{AB}{AC}=$ [[1/2|2|1/3]]; $\f{DB}{DC}=$ [[1/2|2|1/3]].
| b) Hai tỉ số [[bằng nhau|khác nhau]].
# c dl Hoạt động 2. Tính chất đường phân giác
Trong tam giác, đường phân giác của một góc chia cạnh đối diện thành hai đoạn thẳng <b>tỉ lệ</b> với hai cạnh kề hai đoạn ấy.@hinh("A 1.5 3.4;B 0 0;C 5.5 0;D 2.1985 0","ABCA AD",goc="BAD;DAC",vt="D:b")@
- a) Đoạn $DB$ kề với cạnh :: [[AB|AC|BC]]
- b) Đoạn $DC$ kề với cạnh :: [[AC|AB|BC]]
- c) $\f{DB}{DC}$ bằng :: [[AB/AC|AC/AB|AB/BC]]
- d) $\f{DB}{AB}$ bằng :: [[DC/AC|AC/DC|DC/AB]]
! $AD$ là đường phân giác của tam giác $ABC$ thì $\f{DB}{DC}=\f{AB}{AC}$.
# c cm Hoạt động 3. Vì sao đúng?
Qua $B$ kẻ đường thẳng song song với $AD$, cắt đường thẳng $AC$ tại $E$.
| a) $∠ABE=∠BAD$ (so le trong), $∠AEB=∠DAC$ (đồng vị). Hai góc $BAD$, $DAC$ [[bằng nhau|bù nhau]] nên tam giác $ABE$ [[cân tại A|cân tại B|vuông tại A]], suy ra $AE=AB$.
| b) Trong tam giác $CBE$, $AD // BE$ nên $\f{DB}{DC}=$ [[AE/AC|AC/AE|BE/AC]] (định lí Thalès).
| c) Thay $AE=AB$ được $\f{DB}{DC}=$ [[AB/AC|AC/AB|BC/AB]].
== II. Luyện tập
# c b1 Bài 1. Tính độ dài
$AD$ là đường phân giác của tam giác $ABC$.
- a) $AB=4$, $AC=6$, $DB=2$, $DC$ bằng :: [[3|4|12]]
- b) $AB=5$, $AC=10$, $DC=6$, $DB$ bằng :: [[3|12|5]]
- c) $DB=3$, $DC=5$, $AC=10$, $AB$ bằng :: [[6|8|16,7]]
- d) $AB=AC$, $BC=8$, $DB$ bằng :: [[4|8|2]]
# v b2 Bài 2. Chia theo tỉ lệ
Tam giác $ABC$ có $AB=6$ cm, $AC=9$ cm, $BC=10$ cm, $AD$ là đường phân giác. Tính $DB$, $DC$.
> $\f{DB}{DC}=\f{AB}{AC}=\f{6}{9}=\f{2}{3}$ nên $DB=\f{2}{5}BC=4$ (cm), $DC=\f{3}{5}BC=6$ (cm).
# v b3 Bài 3. Tỉ số diện tích
Với tam giác $ABC$ ở Bài 2, tính tỉ số diện tích của hai tam giác $ABD$ và $ACD$.
> Hai tam giác có chung đường cao kẻ từ $A$ nên tỉ số diện tích bằng tỉ số hai đáy: $\f{DB}{DC}=\f{2}{3}$.
== III. Vận dụng
# v vd Bài 4. Chia mảnh đất
Mảnh đất hình tam giác $ABC$ có $AB=20$ m, $AC=30$ m, $BC=40$ m. Người ta làm hàng rào $AD$ là đường phân giác của góc $A$.<br>a) $D$ cách $B$ bao nhiêu mét?<br>b) Phần đất nào rộng hơn và rộng gấp mấy lần phần kia?
> a) $\f{DB}{DC}=\f{20}{30}=\f{2}{3}$ nên $DB=40*\f{2}{5}=16$ (m).<br>b) $DC=24$ m. Hai phần có chung đường cao kẻ từ $A$ nên phần $ADC$ rộng gấp $24:16=1,5$ lần phần $ABD$.
""", r"""
== cb 40
? $AD$ là đường phân giác của tam giác $ABC$. Hệ thức đúng là
> $\f{DB}{DC}=\f{AB}{AC}$ | $\f{DB}{DC}=\f{AC}{AB}$ | $\f{DB}{BC}=\f{AB}{AC}$ | $\f{AD}{DC}=\f{AB}{AC}$
= Theo tính chất đường phân giác: $\f{DB}{DC}=\f{AB}{AC}$.
? $BE$ là đường phân giác của tam giác $ABC$ ($E$ thuộc $AC$). Hệ thức đúng là
> $\f{EA}{EC}=\f{BA}{BC}$ | $\f{EA}{EC}=\f{BC}{BA}$ | $\f{EA}{EC}=\f{AB}{AC}$ | $\f{EA}{AC}=\f{BA}{BC}$
= $E$ chia $AC$ thành hai đoạn tỉ lệ với $BA$, $BC$: $\f{EA}{EC}=\f{BA}{BC}$.
? Tam giác $ABC$ có phân giác $AD$, $AB=6$, $AC=8$, $DB=3$. Độ dài $DC$ là
> 4 | 2,25 | 5 | 16
= $DC=\f{3*8}{6}=4$.
? Tam giác $ABC$ có phân giác $AD$, $DB=4$, $DC=6$, $AB=10$. Độ dài $AC$ là
> 15 | $\f{20}{3}$ | 12 | 2,4
= $AC=\f{10*6}{4}=15$.
? Độ dài $x$ trong hình là@hinh("A 1.5 3.4;B 0 0;C 5.5 0;D 2.1985 0","ABCA AD",goc="BAD;DAC",ghi="AB:6;AC:9;-DB:4;-CD:x",vt="D:b")@
> 6 | $\f{8}{3}$ | 7 | 13,5
= $\f{4}{x}=\f{6}{9}$ nên $x=6$.
? Tam giác $ABC$ có $AB=5$, $AC=7$, phân giác $AD$. Tỉ số $\f{DB}{BC}$ là
> $\f{5}{12}$ | $\f{5}{7}$ | $\f{7}{12}$ | $\f{7}{5}$
= $DB$ chiếm 5 phần trong 12 phần: $\f{5}{12}$.
? Phân giác $AD$ của tam giác $ABC$ thoả mãn $DB=DC$. Tam giác $ABC$ là tam giác
> cân tại $A$ | vuông tại $A$ | cân tại $B$ | vuông tại $B$
= $\f{AB}{AC}=\f{DB}{DC}=1$ nên $AB=AC$: cân tại $A$.
? Tam giác $ABC$ có phân giác $AD$, $AB=4$, $AC=8$. Tỉ số diện tích $ABD$ và $ACD$ là
> $\f{1}{2}$ | 2 | $\f{1}{4}$ | $\f{1}{3}$
= Bằng $\f{DB}{DC}=\f{4}{8}=\f{1}{2}$.
? Tam giác $ABC$ có $AB=3$, $AC=5$, $BC=6,4$, $AD$ là phân giác. Độ dài $DB$ và $DC$ lần lượt là
> 2,4 và 4 | 4 và 2,4 | 3,2 và 3,2 | 3 và 3,4
= $DB=6,4*\f{3}{8}=2,4$; $DC=4$.
? Tam giác $MNP$ có phân giác $MK$, $MN=9$, $MP=12$, $KP=8$. Độ dài $KN$ là
> 6 | $\f{32}{3}$ | 5 | 13,5
= $KN=\f{8*9}{12}=6$.
? Tam giác $ABC$ có $∠A=80°$, $D$ thuộc $BC$, $∠BAD=40°$. Khẳng định đúng là
> $DB*AC=DC*AB$ | $DB*AB=DC*AC$ | $DB=DC$ | $AB=AC$
= $AD$ là phân giác nên $\f{DB}{DC}=\f{AB}{AC}$, tức là $DB*AC=DC*AB$.
? Tam giác $ABC$ có $AB=12$, $BC=18$, phân giác $BE$, $AC=15$. Độ dài $EA$ là
> 6 | 9 | 7,5 | 10
= $\f{EA}{EC}=\f{12}{18}=\f{2}{3}$ nên $EA=15*\f{2}{5}=6$.
? Trong tam giác $ABC$, $AB<AC$, phân giác $AD$. Khi đó
> $DB<DC$ | $DB>DC$ | $DB=DC$ | $DB=AD$
= $\f{DB}{DC}=\f{AB}{AC}<1$ nên $DB<DC$.
? Tam giác $ABC$ có $\f{AB}{AC}=\f{3}{4}$, phân giác $AD$, $BC=21$. Độ dài $DC$ là
> 12 | 9 | 15,75 | 14
= $DC=21*\f{4}{7}=12$.
?? Tam giác $ABC$ có $AB=8$, $AC=12$, $BC=15$, $AD$ là phân giác.
+ $\f{DB}{DC}=\f{2}{3}$. :: $\f{8}{12}$.
+ $DB=6$. :: $15*\f{2}{5}=6$.
- $DC=10$. :: $15-6=9$.
- Diện tích $ABD$ bằng $\f{2}{3}$ diện tích $ABC$. :: Bằng $\f{DB}{BC}=\f{2}{5}$.
?? Cho tam giác $ABC$, $D$ nằm giữa $B$ và $C$.
+ Nếu $AD$ là phân giác thì $\f{DB}{AB}=\f{DC}{AC}$. :: Đổi chỗ trong tỉ lệ thức.
+ Nếu $AB=AC$ và $AD$ là phân giác thì $D$ là trung điểm của $BC$. :: $\f{DB}{DC}=1$.
- Nếu $AD$ là trung tuyến thì $\f{DB}{DC}=\f{AB}{AC}$ với mọi tam giác. :: Chỉ đúng khi $AB=AC$.
- Nếu $AD$ là phân giác thì $AD ⊥ BC$. :: Chỉ đúng khi tam giác cân tại $A$.
?= Tam giác $ABC$ có phân giác $AD$, $AB=14$, $AC=21$, $DB=8$. Tính $DC$. :: 12
= $DC=\f{8*21}{14}=12$.
?= Tam giác $ABC$ có phân giác $AD$, $AB=9$, $AC=15$, $BC=16$. Tính $DB$. :: 6
= $DB=16*\f{9}{24}=6$.
?= Tam giác $ABC$ có phân giác $CF$ ($F$ thuộc $AB$), $CA=10$, $CB=15$, $FA=4$. Tính $AB$. :: 10
= $FB=\f{4*15}{10}=6$; $AB=10$.
?= Tam giác $ABC$ có phân giác $AD$, $DB=5$, $DC=7$, $AB+AC=24$. Tính $AC$. :: 14
= $AC=24*\f{7}{12}=14$.
?! Tam giác $ABC$ có $AB=10$ cm, $AC=15$ cm, $BC=20$ cm, phân giác $AD$.<br>a) Tính $DB$, $DC$.<br>b) Diện tích $ABD$ bằng bao nhiêu phần diện tích $ABC$?
= a) $\f{DB}{DC}=\f{10}{15}=\f{2}{3}$; $DB=20*\f{2}{5}=8$ (cm), $DC=12$ (cm).<br>b) Hai tam giác chung đường cao kẻ từ $A$ nên bằng $\f{DB}{BC}=\f{2}{5}$ diện tích $ABC$.
?! Tam giác $ABC$ có trung tuyến $AM$. Tia phân giác của góc $AMB$ cắt $AB$ tại $D$, tia phân giác của góc $AMC$ cắt $AC$ tại $E$. Chứng minh $DE // BC$.
= $\f{DA}{DB}=\f{MA}{MB}$, $\f{EA}{EC}=\f{MA}{MC}$. Vì $MB=MC$ nên $\f{DA}{DB}=\f{EA}{EC}$, theo định lí Thalès đảo $DE // BC$.
?! Tam giác $ABC$ cân tại $A$ có $AB=AC=10$ cm, $BC=6$ cm, phân giác $BD$ ($D$ thuộc $AC$). Tính $DA$, $DC$.
= $\f{DA}{DC}=\f{BA}{BC}=\f{10}{6}=\f{5}{3}$; $DA=10*\f{5}{8}=6,25$ (cm), $DC=3,75$ (cm).
== lt 45
? Tam giác $ABC$ có phân giác $AD$, $AB=x$, $AC=x+4$, $DB=6$, $DC=9$. Giá trị $x$ là
> 8 | 12 | 6 | 10
= $\f{x}{x+4}=\f{2}{3}$, $3x=2x+8$, $x=8$.
? Tam giác $ABC$ có chu vi 36, phân giác $AD$, $DB=4$, $DC=5$. Độ dài $AB$ là
> 12 | 15 | 9 | 16
= $AB+AC=36-9=27$, $\f{AB}{AC}=\f{4}{5}$, $AB=27*\f{4}{9}=12$.
? Tam giác $ABC$ có ba đường phân giác $AD$, $BE$, $CF$. Giá trị $\f{DB}{DC}*\f{EC}{EA}*\f{FA}{FB}$ là
> 1 | 2 | 3 | phụ thuộc tam giác
= $\f{AB}{AC}*\f{BC}{BA}*\f{CA}{CB}=1$.
? Tam giác $ABC$ có $AB=6$, $AC=12$, phân giác $AD$, $DE // AC$ ($E$ thuộc $AB$). Độ dài $BE$ là
> 2 | 3 | 4 | 1,5
= $\f{BE}{BA}=\f{BD}{BC}=\f{6}{18}=\f{1}{3}$ nên $BE=2$.
? Tam giác $ABC$ có $AB=6$, $AC=12$, phân giác $AD$, $DE // AC$ ($E$ thuộc $AB$). Độ dài $DE$ là
> 4 | 2 | 6 | 3
= $BE=2$ nên $EA=4$; tam giác $AED$ cân tại $E$ nên $DE=EA=4$.
? Tam giác $ABC$ có $I$ là giao điểm các đường phân giác, $AB=4$, $AC=6$, $BC=5$, $AI$ cắt $BC$ tại $D$. Tỉ số $\f{IA}{ID}$ là
> 2 | 3 | 1,5 | 2,5
= $DB=5*\f{4}{10}=2$; trong tam giác $ABD$, $BI$ là phân giác: $\f{IA}{ID}=\f{BA}{BD}=\f{4}{2}=2$.
? Diện tích tam giác $ABC$ là 50 cm², $AB=12$ cm, $AC=18$ cm, $M$ là trung điểm của $BC$, $AD$ là phân giác. Diện tích $ADM$ là
> 5 cm² | 10 cm² | 20 cm² | 2,5 cm²
= $S_{ABD}=50*\f{2}{5}=20$, $S_{ABM}=25$ nên $S_{ADM}=5$ cm².
? Tam giác vuông $ABC$ tại $A$ có $AB=6$, $AC=8$, $BC=10$, phân giác $BD$ ($D$ thuộc $AC$). Độ dài $AD$ là
> 3 | 5 | 4 | $\f{24}{7}$
= $\f{AD}{DC}=\f{6}{10}=\f{3}{5}$ nên $AD=8*\f{3}{8}=3$.
? Hình bình hành $ABCD$ có $AB=6$, $BC=4$, phân giác của góc $B$ cắt $AC$ tại $E$. Tỉ số $\f{EA}{EC}$ là
> $\f{3}{2}$ | $\f{2}{3}$ | 1 | $\f{3}{5}$
= Trong tam giác $ABC$, $BE$ là phân giác: $\f{EA}{EC}=\f{BA}{BC}=\f{3}{2}$.
? Tam giác $ABC$ có $AB=8$, $AC=10$, $D$ thuộc $BC$ với $DB=4$, $DC=5$. Khi đó $AD$ là
> đường phân giác | đường trung tuyến | đường cao | đường trung trực
= $\f{DB}{DC}=\f{4}{5}=\f{AB}{AC}$; điểm chia $BC$ theo tỉ số đó là duy nhất nên $AD$ là đường phân giác.
?? Tam giác $ABC$ vuông tại $A$ có $AB=9$, $AC=12$, $BC=15$; $AD$ là phân giác, $DH ⊥ AB$ tại $H$.
+ $\f{DB}{DC}=\f{3}{4}$. :: $\f{9}{12}$.
- $DB=\f{60}{7}$. :: $DB=15*\f{3}{7}=\f{45}{7}$.
+ $DH=\f{36}{7}$. :: $DH // AC$, tam giác $AHD$ vuông cân nên $DH=AH=AB*\f{DC}{BC}=9*\f{4}{7}=\f{36}{7}$.
+ Diện tích $ABD$ bằng $\f{162}{7}$. :: $\f{1}{2}*9*\f{36}{7}=\f{162}{7}$.
?? Tam giác $ABC$ có $AB=6$, $BC=9$, $AC=10$; $BD$ là phân giác ($D$ thuộc $AC$), $DE // BC$ ($E$ thuộc $AB$).
+ $DA=4$. :: $10*\f{6}{15}=4$.
+ $\f{AE}{AB}=\f{2}{5}$. :: $DE // BC$ nên bằng $\f{AD}{AC}$.
+ Tam giác $BED$ cân. :: $∠EDB=∠DBC=∠EBD$.
- $DE=2,4$. :: $DE=EB=6-2,4=3,6$.
?= Tam giác $ABC$ có phân giác $AD$, $AB=2x+1$, $AC=3x$, $DB=3,5$, $DC=4,5$. Tính $x$. :: 3
= $4,5(2x+1)=3,5*3x$, $9x+4,5=10,5x$, $x=3$.
?= Tam giác $ABC$ có $AB=5$, $BC=6$, $CA=7$, $I$ là giao điểm ba phân giác, $AD$ là phân giác. Tính $\f{IA}{ID}$. :: 2
= $DB=6*\f{5}{12}=2,5$; $\f{IA}{ID}=\f{BA}{BD}=\f{5}{2,5}=2$.
?= Tam giác $ABC$ có $AB=12$, $AC=18$, $AD$ là phân giác, $M$ là trung điểm của $BC$, $DM=2$. Tính $BC$. :: 20
= $DB=\f{2}{5}BC$, $MB=\f{1}{2}BC$; $DM=\f{1}{10}BC=2$ nên $BC=20$.
?= Tam giác $ABC$ có phân giác $BE$, $CF$; $AB=8$, $AC=10$, $BC=12$. Tính $EC-FB$ (làm tròn đến hàng phần trăm). :: 1,64
= $EC=10*\f{12}{20}=6$; $FB=8*\f{12}{22}=\f{48}{11}≈4,36$; $EC-FB≈1,64$.
?! Tam giác $ABC$ có $AB=12$, $AC=20$, $BC=24$, phân giác $AD$; kẻ $DE // AC$ ($E$ thuộc $AB$), $DF // AB$ ($F$ thuộc $AC$).<br>a) Tính $DB$, $DC$.<br>b) Chứng minh $AEDF$ là hình thoi và tính cạnh của nó.
= a) $\f{DB}{DC}=\f{3}{5}$: $DB=9$, $DC=15$.<br>b) $AEDF$ là hình bình hành có $AD$ là phân giác nên là hình thoi. $\f{AE}{AB}=\f{CD}{CB}=\f{15}{24}=\f{5}{8}$ nên $AE=7,5$.
?! Tam giác $ABC$ có $AB=4$ cm, $AC=5$ cm, $BC=6$ cm; $BD$, $CE$ là hai đường phân giác.<br>a) Tính $AD$, $AE$.<br>b) $DE$ có song song với $BC$ không?
= a) $\f{AD}{DC}=\f{4}{6}$ nên $AD=5*\f{4}{10}=2$ (cm). $\f{AE}{EB}=\f{5}{6}$ nên $AE=4*\f{5}{11}=\f{20}{11}$ (cm).<br>b) $\f{AD}{AC}=\f{2}{5}$, $\f{AE}{AB}=\f{5}{11}$: khác nhau nên $DE$ không song song với $BC$.
?! Tam giác $ABC$ cân tại $A$, hai phân giác $BD$, $CE$.<br>a) Chứng minh $DE // BC$.<br>b) Biết $AB=10$ cm, $BC=5$ cm. Tính $AD$, $DC$, $DE$.
= a) $\f{DA}{DC}=\f{BA}{BC}$, $\f{EA}{EB}=\f{CA}{CB}$, $BA=CA$ nên hai tỉ số bằng nhau, $DE // BC$.<br>b) $\f{DA}{DC}=\f{10}{5}=2$: $DA=\f{20}{3}$ (cm), $DC=\f{10}{3}$ (cm). $∠EDB=∠DBC=∠EBD$ nên $DE=EB=DC=\f{10}{3}$ (cm).
== nc 45
? Tam giác $ABC$ có $AB=6$, $AC=8$, $BC=7$; $I$ là giao điểm ba phân giác, $G$ là trọng tâm. Khẳng định đúng là
> $IG // BC$ | $IG ⊥ BC$ | $I$ trùng $G$ | $IG // AB$
= $DB=3$, $\f{IA}{ID}=\f{6}{3}=2=\f{GA}{GM}$ nên $IG // BC$.
? Tam giác $ABC$ có $∠A=2∠B$, phân giác $AD$, $AB=15$, $AC=12$, $DA=10$. Độ dài $DC$ là
> 8 | 10 | 12,5 | 6
= $∠DAB=∠B$ nên $DB=DA=10$; $DC=\f{10*12}{15}=8$.
? Tam giác $ABC$ có phân giác $AD$, trung tuyến $AM$, $AB=m$, $AC=n$ ($m<n$). Tỉ số $\f{DM}{BC}$ bằng
> $\f{n-m}{2(m+n)}$ | $\f{n-m}{m+n}$ | $\f{m}{m+n}$ | $\f{n+m}{2(n-m)}$
= $\f{1}{2}-\f{m}{m+n}=\f{n-m}{2(m+n)}$.
? Tam giác $ABC$ có $AB=4$, $AC=6$, phân giác góc ngoài tại $A$ cắt đường thẳng $BC$ tại $E$, $\f{EB}{EC}=\f{AB}{AC}$, $BC=5$. Độ dài $EB$ là
> 10 | 2 | 15 | 7,5
= $\f{EB}{EB+5}=\f{2}{3}$ nên $EB=10$.
? Tam giác $ABC$ có ba phân giác cắt nhau tại $I$, $AD$ là phân giác. Tỉ số $\f{IA}{ID}$ bằng
> $\f{AB+AC}{BC}$ | $\f{BC}{AB+AC}$ | $\f{AB}{AC}$ | $\f{AB+BC}{AC}$
= $\f{IA}{ID}=\f{AB}{BD}=\f{AC}{DC}=\f{AB+AC}{BC}$.
? Tam giác $ABC$ có phân giác $AD$, diện tích $ABD$ là 12, $ACD$ là 20, $AB=9$. Độ dài $AC$ là
> 15 | 5,4 | 12 | 18
= $\f{AB}{AC}=\f{12}{20}=\f{3}{5}$ nên $AC=15$.
? Hình thoi $ABCD$ có $E$ trên $BC$, $∠BAE=∠EAC$, $AB=5$, $AC=6$. Độ dài $BE$ là
> $\f{25}{11}$ | $\f{30}{11}$ | 2,5 | $\f{5}{6}$
= $\f{BE}{EC}=\f{5}{6}$, $BC=5$ nên $BE=\f{25}{11}$.
? Tam giác $ABC$ có $AB=3$, $AC=6$, $∠A=120°$, phân giác $AD$. Kẻ $DE // AB$ ($E$ thuộc $AC$). Độ dài $AD$ là
> 2 | 3 | 4 | 4,5
= Tam giác $ADE$ cân tại $E$, $∠EAD=60°$ nên đều. $\f{AE}{AC}=\f{BD}{BC}=\f{1}{3}$ nên $AE=2$, $AD=2$.
?? Tam giác $ABC$ có $AB=12$, $AC=15$, $BC=18$; $AD$, $BE$ là phân giác cắt nhau tại $I$.
+ $DB=8$. :: $18*\f{12}{27}=8$.
+ $\f{IA}{ID}=\f{3}{2}$. :: $\f{BA}{BD}=\f{12}{8}$.
+ $EA=6$. :: $15*\f{12}{30}=6$.
- $\f{IB}{IE}=\f{3}{2}$. :: $\f{IB}{IE}=\f{AB}{AE}=\f{12}{6}=2$.
?? Hình vuông $ABCD$ cạnh $a$, $O$ là giao điểm hai đường chéo, phân giác góc $BAC$ cắt $BD$ tại $E$, cắt $BC$ tại $F$.
+ $\f{EB}{EO}=\f{AB}{AO}$. :: $AE$ là phân giác trong tam giác $ABO$.
+ $\f{FB}{FC}=\f{AB}{AC}$. :: $AF$ là phân giác trong tam giác $ABC$.
+ $BE=BF$. :: $∠BEF=∠ABE+∠BAE=67,5°$, $∠BFA=90°-22,5°=67,5°$.
- $F$ là trung điểm của $BC$. :: $AB<AC$ nên $FB<FC$.
?= Tam giác $ABC$ có $AB=8$, $BC=10$, $CA=12$, $AD$ là phân giác, $DE // AB$ ($E$ thuộc $AC$). Tính $DE$. :: 4,8
= $DB=4$, $\f{AE}{AC}=\f{BD}{BC}=\f{2}{5}$, $AE=4,8$; tam giác $AED$ cân tại $E$ nên $DE=4,8$.
?= Tam giác $ABC$ có diện tích 66, $AB=15$, $AC=18$, $AD$ là phân giác, $E$ là trung điểm của $AD$. Tính diện tích $BED$. :: 15
= $S_{ABD}=66*\f{5}{11}=30$; $BE$ là trung tuyến của tam giác $ABD$ nên $S_{BED}=15$.
?= Tam giác $ABC$ có $BC=24$, $AB=2AC$; phân giác trong và phân giác góc ngoài tại $A$ cắt đường thẳng $BC$ tại $D$, $E$ (biết $\f{EB}{EC}=\f{AB}{AC}$). Tính $DE$. :: 32
= $DC=8$; $\f{EB}{EC}=2$ nên $C$ là trung điểm của $EB$, $EC=24$; $DE=8+24=32$.
?! Tam giác $ABC$ có $AB<AC$, phân giác $AD$, $M$ là trung điểm của $BC$. Qua $M$ kẻ đường thẳng song song với $AD$, cắt $AC$ tại $E$, cắt đường thẳng $AB$ tại $F$. Chứng minh:<br>a) Tam giác $AEF$ cân. &nbsp; b) $BF=CE$.
= a) $∠AFE=∠BAD$ (đồng vị), $∠AEF=∠DAC$ (so le trong), hai góc $BAD$, $DAC$ bằng nhau nên tam giác $AEF$ cân tại $A$.<br>b) $AD // MF$ nên trong tam giác $BFM$: $\f{BF}{BA}=\f{BM}{BD}$. $ME // AD$ nên $\f{CE}{CA}=\f{CM}{CD}$.<br>Suy ra $BF=\f{BA*BM}{BD}$, $CE=\f{CA*CM}{CD}$. Vì $\f{BA}{BD}=\f{CA}{CD}$ và $BM=CM$ nên $BF=CE$.
?! Tam giác $ABC$ có $AB=c$, $AC=b$, $BC=a$, ba đường phân giác $AD$, $BE$, $CF$ cắt nhau tại $I$.<br>a) Chứng minh $\f{ID}{AD}=\f{a}{a+b+c}$.<br>b) Tính $\f{ID}{AD}+\f{IE}{BE}+\f{IF}{CF}$.
= a) $BD=\f{ac}{b+c}$; $\f{ID}{IA}=\f{BD}{BA}=\f{a}{b+c}$ nên $\f{ID}{AD}=\f{a}{a+b+c}$.<br>b) Tương tự $\f{IE}{BE}=\f{b}{a+b+c}$, $\f{IF}{CF}=\f{c}{a+b+c}$. Tổng bằng 1.
?! Tam giác $ABC$ có $2BC=AB+AC$, $G$ là trọng tâm, $I$ là giao điểm các đường phân giác ($AB!=AC$). Chứng minh $IG // BC$.
= Gọi $AD$ là phân giác, $AM$ là trung tuyến. $\f{IA}{ID}=\f{BA}{BD}=\f{CA}{CD}=\f{AB+AC}{BC}=2$; $\f{GA}{GM}=2$.<br>Trong tam giác $ADM$: $\f{IA}{ID}=\f{GA}{GM}$ nên $IG // DM$, tức là $IG // BC$.
?! Tam giác $ABC$ có $AB=6$, $AC=9$, $BC=10$. $AD$ là phân giác, $DE // AB$ ($E$ thuộc $AC$).<br>a) Tính $DC$, $DE$.<br>b) $EF$ là phân giác của tam giác $DEC$ ($F$ thuộc $DC$). Chứng minh $EF // AD$ và tính $FC$.
= a) $DB=4$, $DC=6$. $\f{AE}{AC}=\f{BD}{BC}=\f{2}{5}$, $AE=3,6$; tam giác $AED$ cân tại $E$ nên $DE=3,6$.<br>b) $∠DEC=∠BAC$ (đồng vị), nên $∠FEC=\f{1}{2}∠DEC=\f{1}{2}∠BAC=∠DAC$, hai góc đồng vị bằng nhau: $EF // AD$.<br>$\f{FC}{DC}=\f{EC}{AC}=\f{5,4}{9}=\f{3}{5}$ nên $FC=3,6$.
""")
