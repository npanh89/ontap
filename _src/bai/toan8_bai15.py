from t8 import doc
KEY, PHIEU, BAI_TAP = doc(15, r"""
== I. Hình thành kiến thức
# c ts Hoạt động 1. Đoạn thẳng tỉ lệ
Tỉ số của hai đoạn thẳng là tỉ số độ dài của chúng theo cùng một đơn vị đo.
| a) $AB=6$ cm, $CD=9$ cm thì $\f{AB}{CD}=$ [[2/3|3/2|1/3]].
| b) $MN=2$ dm, $PQ=5$ cm thì $\f{MN}{PQ}=$ [[4|2/5|5/2]] (đổi về cùng đơn vị).
| c) $\f{AB}{CD}=\f{2}{3}$ và $\f{EF}{GH}=\f{4}{6}$ nên $AB$, $CD$ [[tỉ lệ với|không tỉ lệ với]] $EF$, $GH$.
! Hai đoạn thẳng $AB$, $CD$ tỉ lệ với hai đoạn thẳng $A'B'$, $C'D'$ nếu $\f{AB}{CD}=\f{A'B'}{C'D'}$.
# c dl Hoạt động 2. Định lí Thalès
Đường thẳng song song với $BC$ cắt $AB$, $AC$ tại $B'$, $C'$. Cạnh $AB$ được chia thành 5 phần bằng nhau, $AB'$ chiếm 2 phần.@hinh("A 1.5 4;B 0 0;C 5 0;B' 0.9 2.4;C' 2.9 2.4","ABCA B'C'",ghi="AB':2;B'B:3",vt="B':l;C':r")@
- a) $\f{AB'}{AB}=\f{AC'}{AC}$, mỗi tỉ số bằng :: [[2/5|2/3|3/5]]
- b) $\f{AB'}{B'B}=\f{AC'}{C'C}$, mỗi tỉ số bằng :: [[2/3|2/5|3/2]]
- c) $\f{B'B}{AB}=\f{C'C}{AC}$, mỗi tỉ số bằng :: [[3/5|2/5|3/2]]
! Định lí Thalès: nếu một đường thẳng cắt hai cạnh của tam giác và song song với cạnh còn lại thì nó định ra trên hai cạnh đó những đoạn thẳng <b>tương ứng tỉ lệ</b>.
# c dao Hoạt động 3. Định lí Thalès đảo
Tam giác $ABC$ có $AB=6$, $AC=9$. Trên $AB$ lấy $D$ với $AD=2$, trên $AC$ lấy $E$ với $AE=3$.
| a) $\f{AD}{AB}=$ [[1/3|1/2|2/3]]; $\f{AE}{AC}=$ [[1/3|1/2|2/3]].
| b) Hai tỉ số [[bằng nhau|khác nhau]] nên $DE$ [[song song với|cắt|vuông góc với]] $BC$.
! Định lí Thalès đảo: nếu một đường thẳng cắt hai cạnh của tam giác và định ra trên hai cạnh đó những đoạn thẳng tương ứng tỉ lệ thì nó song song với cạnh còn lại.
== II. Luyện tập
# c b1 Bài 1. Tính độ dài
Tam giác $ABC$ có $MN // BC$ ($M$ thuộc $AB$, $N$ thuộc $AC$).
- a) $AM=4$, $MB=2$, $AN=6$, $NC$ bằng :: [[3|12|4]]
- b) $AM=3$, $AB=9$, $AC=12$, $AN$ bằng :: [[4|3|8]]
- c) $AN=5$, $NC=10$, $AB=12$, $AM$ bằng :: [[4|6|8]]
- d) $MB=2$, $AB=8$, $AC=20$, $NC$ bằng :: [[5|15|4]]
# v b2 Bài 2. Kiểm tra song song
Tam giác $ABC$ có $D$ thuộc $AB$, $E$ thuộc $AC$, $AD=6$ cm, $DB=4$ cm, $AE=9$ cm, $EC=6$ cm. Chứng minh $DE // BC$.
> $\f{AD}{DB}=\f{6}{4}=\f{3}{2}$; $\f{AE}{EC}=\f{9}{6}=\f{3}{2}$.<br>Suy ra $\f{AD}{DB}=\f{AE}{EC}$ nên theo định lí Thalès đảo, $DE // BC$.
# v b3 Bài 3. Tìm chỗ sai
Cho $MN // BC$, $AM=3$, $MB=5$, $AC=16$. Bạn Huy viết $\f{AM}{MB}=\f{AN}{AC}$ rồi tính $AN=9,6$. Huy sai ở đâu? Sửa lại.
> Huy lập tỉ lệ không tương ứng: $MB$ là phần còn lại nhưng $AC$ là cả cạnh.<br>Đúng là $\f{AM}{AB}=\f{AN}{AC}$ với $AB=3+5=8$: $\f{3}{8}=\f{AN}{16}$, $AN=6$.
== III. Vận dụng
# v vd Bài 4. Chia đều đoạn đường
Để chia đoạn thẳng $AB$ thành 3 phần bằng nhau mà không cần đo $AB$, bạn An vẽ tia $Ax$, trên đó lấy liên tiếp ba đoạn bằng nhau $AC=CD=DE$, nối $EB$, rồi kẻ các đường thẳng qua $C$, $D$ song song với $EB$, cắt $AB$ tại $M$, $N$. Giải thích vì sao $AM=MN=NB$.
> Trong tam giác $AEB$: $CM // EB$ nên $\f{AM}{AB}=\f{AC}{AE}=\f{1}{3}$.<br>$DN // EB$ nên $\f{AN}{AB}=\f{AD}{AE}=\f{2}{3}$.<br>Vậy $AM=\f{1}{3}AB$, $MN=AN-AM=\f{1}{3}AB$, $NB=AB-AN=\f{1}{3}AB$, tức là $AM=MN=NB$.
""", r"""
== cb 40
? Tỉ số của hai đoạn thẳng $AB=8$ cm và $CD=12$ cm là
> $\f{2}{3}$ | $\f{3}{2}$ | $\f{1}{4}$ | $\f{2}{5}$
= $\f{AB}{CD}=\f{8}{12}=\f{2}{3}$.
? Tỉ số của $MN=3$ dm và $PQ=15$ cm là
> 2 | $\f{1}{5}$ | $\f{1}{2}$ | 5
= $3$ dm $=30$ cm; $\f{30}{15}=2$.
? Tam giác $ABC$ có $MN // BC$ ($M$ thuộc $AB$, $N$ thuộc $AC$). Hệ thức đúng là
> $\f{AM}{MB}=\f{AN}{NC}$ | $\f{AM}{MB}=\f{AN}{AC}$ | $\f{AM}{AB}=\f{NC}{AC}$ | $\f{AM}{AN}=\f{NC}{MB}$
= Theo định lí Thalès các đoạn tương ứng tỉ lệ: $\f{AM}{MB}=\f{AN}{NC}$.
? Tam giác $ABC$ có $DE // BC$, $AD=3$, $DB=6$, $AE=4$. Độ dài $EC$ là
> 8 | 2 | 12 | 4,5
= $\f{3}{6}=\f{4}{EC}$ nên $EC=8$.
? Độ dài $x$ trong hình ($MN // BC$) là@hinh("A 1.5 4;B 0 0;C 5 0;M 0.9 2.4;N 2.9 2.4","ABCA MN",ghi="AM:4;MB:6;AN:5;NC:x",vt="M:l;N:r")@
> 7,5 | 7 | $\f{10}{3}$ | 4,8
= $\f{4}{6}=\f{5}{x}$ nên $x=\f{30}{4}=7,5$.
? Tam giác $ABC$ có $MN // BC$, $AM=2$, $AB=5$, $AC=15$. Độ dài $AN$ là
> 6 | 9 | 7,5 | 3
= $\f{AN}{15}=\f{2}{5}$ nên $AN=6$.
? Điều kiện nào suy ra $DE // BC$ ($D$ thuộc $AB$, $E$ thuộc $AC$)?
> $\f{AD}{AB}=\f{AE}{AC}$ | $\f{AD}{AB}=\f{EC}{AC}$ | $\f{AD}{DB}=\f{EC}{AE}$ | $\f{AD}{AE}=\f{AC}{AB}$
= Theo định lí Thalès đảo: $\f{AD}{AB}=\f{AE}{AC}$.
? Hai đoạn thẳng 4 cm, 6 cm tỉ lệ với hai đoạn thẳng
> 10 cm, 15 cm | 8 cm, 10 cm | 6 cm, 8 cm | 3 cm, 2 cm
= $\f{4}{6}=\f{10}{15}=\f{2}{3}$ nên chọn 10 cm, 15 cm.
? Cho $\f{AB}{CD}=\f{3}{4}$ và $CD=12$ cm. Độ dài $AB$ là
> 9 cm | 16 cm | 8 cm | 15 cm
= $AB=12*\f{3}{4}=9$ cm.
? Điểm $M$ thuộc đoạn $AB$ sao cho $\f{MA}{MB}=\f{2}{3}$. Tỉ số $\f{MA}{AB}$ bằng
> $\f{2}{5}$ | $\f{2}{3}$ | $\f{3}{5}$ | $\f{3}{2}$
= $MA$ chiếm 2 phần, $AB$ chiếm 5 phần: $\f{2}{5}$.
? Tam giác $ABC$ có $AD=2$, $DB=3$, $AE=4$, $EC=5$ ($D$ thuộc $AB$, $E$ thuộc $AC$). Khi đó
> $DE$ không song song với $BC$ | $DE // BC$ | $DE=BC$ | chưa kết luận được
= $\f{2}{3}!=\f{4}{5}$ nên $DE$ không song song với $BC$.
? Tam giác $ABC$ có $PQ // AB$ ($P$ thuộc $AC$, $Q$ thuộc $BC$). Hệ thức đúng là
> $\f{CP}{CA}=\f{CQ}{CB}$ | $\f{CP}{PA}=\f{CB}{CQ}$ | $\f{AP}{AC}=\f{CQ}{CB}$ | $\f{CP}{CQ}=\f{QB}{PA}$
= Đường thẳng $PQ$ cắt hai cạnh $CA$, $CB$ nên $\f{CP}{CA}=\f{CQ}{CB}$.
? Trên bản đồ, $A$, $B$, $C$ thẳng hàng theo thứ tự, $AB=4$ cm, $BC=6$ cm. Tỉ số $\f{AB}{AC}$ bằng
> $\f{2}{5}$ | $\f{2}{3}$ | $\f{3}{5}$ | $\f{5}{2}$
= $AC=10$ cm; $\f{4}{10}=\f{2}{5}$.
? Tam giác $ABC$ có $DE // BC$, $\f{AD}{DB}=1$ và $AC=14$. Độ dài $AE$ là
> 7 | 14 | 3,5 | 28
= $\f{AE}{EC}=1$ nên $AE=14:2=7$.
?? Tam giác $ABC$ có $AB=10$, $AC=15$, $M$ thuộc $AB$ với $AM=4$, $MN // BC$ ($N$ thuộc $AC$).
+ $\f{AM}{AB}=\f{2}{5}$. :: $\f{4}{10}$.
+ $AN=6$. :: $15*\f{2}{5}=6$.
- $NC=10$. :: $15-6=9$.
- $\f{AM}{MB}=\f{2}{5}$. :: $\f{4}{6}=\f{2}{3}$.
?? Mỗi khẳng định sau đúng hay sai?
+ Tỉ số của hai đoạn thẳng không phụ thuộc đơn vị đo (nếu cùng đơn vị). :: Cả hai độ dài cùng nhân với một số.
- Tỉ số của $AB=1$ m và $CD=20$ cm là $\f{1}{20}$. :: $\f{100}{20}=5$.
+ Nếu $\f{AD}{DB}=\f{AE}{EC}$ thì $DE // BC$ ($D$ thuộc $AB$, $E$ thuộc $AC$). :: Định lí Thalès đảo.
- Nếu $AD=AE$ thì $DE // BC$. :: Chỉ đúng khi $AB=AC$.
?= Tam giác $ABC$ có $MN // BC$, $AM=6$, $MB=4$, $AN=9$. Tính $NC$. :: 6
= $NC=\f{9*4}{6}=6$.
?= Tam giác $ABC$ có $DE // BC$, $AD=5$, $AB=8$, $AC=24$. Tính $EC$. :: 9
= $AE=24*\f{5}{8}=15$; $EC=24-15=9$.
?= Tam giác $ABC$ có $AB=12$, $AC=18$, $D$ thuộc $AB$ với $AD=8$, $E$ thuộc $AC$. Tính $AE$ để $DE // BC$. :: 12
= $\f{AE}{18}=\f{8}{12}$ nên $AE=12$.
?= Đoạn thẳng $AB=35$ cm được chia bởi điểm $M$ theo tỉ số $\f{MA}{MB}=\f{3}{4}$. Tính $MA$. :: 15 :: cm
= $MA=35:7*3=15$ (cm).
?! Tam giác $ABC$ có $DE // BC$ ($D$ thuộc $AB$, $E$ thuộc $AC$), $AD=6$ cm, $DB=9$ cm, $AC=20$ cm. Tính $AE$ và $EC$.
= $AB=6+9=15$ (cm). $\f{AE}{AC}=\f{AD}{AB}=\f{6}{15}=\f{2}{5}$, $AE=20*\f{2}{5}=8$ (cm), $EC=12$ (cm).
?! Tam giác $ABC$ có $M$ thuộc $AB$, $N$ thuộc $AC$. Hỏi $MN$ có song song với $BC$ không, biết:<br>a) $AM=4$, $MB=6$, $AN=6$, $AC=15$; &nbsp; b) $AM=3$, $AB=8$, $AN=4$, $NC=7$.
= a) $\f{AM}{AB}=\f{4}{10}=\f{2}{5}$; $\f{AN}{AC}=\f{6}{15}=\f{2}{5}$: bằng nhau nên $MN // BC$.<br>b) $\f{AM}{AB}=\f{3}{8}$; $\f{AN}{AC}=\f{4}{11}$: khác nhau nên $MN$ không song song với $BC$.
?! Ba đoạn thẳng $AB=6$ cm, $CD=8$ cm, $EF=9$ cm. Tìm độ dài đoạn $GH$ để $AB$, $CD$ tỉ lệ với $EF$, $GH$.
= $\f{AB}{CD}=\f{EF}{GH}$: $\f{6}{8}=\f{9}{GH}$, $GH=\f{9*8}{6}=12$ (cm).
== lt 45
? Tam giác $ABC$ có $MN // BC$, $AM=x$, $MB=x+3$, $AN=4$, $NC=6$. Giá trị của $x$ là
> 6 | 4 | 9 | 3
= $\f{x}{x+3}=\f{4}{6}$, $6x=4x+12$, $x=6$.
? Tam giác $ABC$, $D$ thuộc $AB$, $DE // BC$, $EF // CD$ ($E$ thuộc $AC$, $F$ thuộc $AB$). Hệ thức đúng là
> $AD^2=AF*AB$ | $AD^2=AF*FB$ | $AF^2=AD*AB$ | $AD*AF=AB^2$
= $\f{AD}{AB}=\f{AE}{AC}=\f{AF}{AD}$ nên $AD^2=AF*AB$.
? Trọng tâm $G$ của tam giác $ABC$, đường thẳng qua $G$ song song với $BC$ cắt $AB$ tại $D$. Tỉ số $\f{AD}{DB}$ là
> 2 | $\f{2}{3}$ | 3 | $\f{1}{2}$
= Gọi $M$ là trung điểm của $BC$: $\f{AD}{DB}=\f{AG}{GM}=2$.
? Hình thang $ABCD$ ($AB // CD$), đường thẳng song song với hai đáy cắt $AD$, $BC$ tại $E$, $F$. Biết $AE=3$, $ED=5$, $BF=4,5$. Độ dài $FC$ là
> 7,5 | 6,5 | 2,7 | 8
= Dùng đường chéo $AC$ cắt $EF$ tại $I$: $\f{AE}{ED}=\f{AI}{IC}=\f{BF}{FC}$, $FC=\f{4,5*5}{3}=7,5$.
? Tam giác $ABC$ có $AB=9$, $AC=12$, $DE // BC$ và $AD+AE=14$. Độ dài $AD$ là
> 6 | 8 | 7 | 5
= $\f{AD}{9}=\f{AE}{12}=\f{14}{21}=\f{2}{3}$ nên $AD=6$.
? Tam giác $ABC$ có $D$ thuộc $BC$ với $\f{BD}{DC}=\f{2}{3}$, $DE // AC$ ($E$ thuộc $AB$), $AB=20$. Độ dài $BE$ là
> 8 | 12 | $\f{40}{3}$ | 10
= $\f{BE}{BA}=\f{BD}{BC}=\f{2}{5}$ nên $BE=8$.
? Cho góc $xOy$, trên $Ox$ lấy $A$, $B$, trên $Oy$ lấy $C$, $D$ với $OA=4$, $AB=6$, $OC=6$, $CD=9$. Khi đó
> $AC // BD$ | $AC=BD$ | $AD // BC$ | $AC ⊥ BD$
= $\f{OA}{AB}=\f{4}{6}=\f{OC}{CD}=\f{6}{9}$ nên $AC // BD$.
? Tam giác $ABC$ có $M$ là trung điểm của $AB$, $MN // BC$ ($N$ thuộc $AC$), $NP // AB$ ($P$ thuộc $BC$). Tỉ số $\f{BP}{PC}$ bằng
> 1 | 2 | $\f{1}{2}$ | $\f{1}{3}$
= $\f{AN}{NC}=\f{AM}{MB}=1$; $\f{BP}{PC}=\f{AN}{NC}=1$.
? Ba đường thẳng song song cắt hai đường thẳng $d_1$ tại $A$, $B$, $C$ và $d_2$ tại $D$, $E$, $F$. Biết $AB=4$, $BC=6$, $DF=15$. Độ dài $DE$ là
> 6 | 9 | 10 | 7,5
= $\f{DE}{DF}=\f{AB}{AC}=\f{4}{10}$ nên $DE=6$.
? Tam giác $ABC$ có $DE // BC$, $\f{AE}{EC}=\f{3}{2}$ và $DB=6$. Độ dài $AB$ là
> 15 | 9 | 10 | 12
= $\f{AD}{DB}=\f{3}{2}$ nên $AD=9$, $AB=15$.
?? Tam giác $ABC$ có $AB=15$, $AC=10$, $D$ thuộc $AB$ với $AD=6$, $E$ thuộc $AC$ với $AE=4$, $F$ thuộc $BC$ với $\f{BF}{BC}=\f{3}{5}$.
+ $DE // BC$. :: $\f{6}{15}=\f{4}{10}=\f{2}{5}$.
+ $DF // AC$. :: $\f{BD}{BA}=\f{9}{15}=\f{3}{5}=\f{BF}{BC}$.
+ $DECF$ là hình bình hành. :: Có các cạnh đối song song.
- $EF // AB$. :: $\f{CE}{CA}=\f{6}{10}=\f{3}{5}$; $\f{CF}{CB}=\f{2}{5}$, khác nhau.
?? Cho hình thang $ABCD$ ($AB // CD$), hai đường chéo cắt nhau tại $O$, qua $O$ kẻ đường thẳng song song với hai đáy cắt $AD$, $BC$ tại $M$, $N$.
+ $\f{AM}{MD}=\f{AO}{OC}$. :: $MO // DC$ trong tam giác $ADC$.
+ $\f{BN}{NC}=\f{BO}{OD}$. :: $ON // DC$ trong tam giác $BDC$.
+ $\f{AM}{MD}=\f{BN}{NC}$. :: $ON // AB$ trong tam giác $ABC$: $\f{BN}{NC}=\f{AO}{OC}$.
- $\f{AM}{AD}=\f{NC}{BC}$. :: $\f{AM}{AD}=\f{BN}{BC}$.
?= Tam giác $ABC$ có $DE // BC$, $AD=x$, $DB=x-2$, $AE=x+2$, $EC=x-1$. Tính $x$. :: 4
= $x(x-1)=(x-2)(x+2)$, $x^2-x=x^2-4$, $x=4$.
?= Tam giác $ABC$ có $AB=8$, $AC=12$. $M$ thuộc $AB$, $N$ thuộc $AC$, $MN // BC$ và $AM=NC$. Tính $AM$. :: 4,8
= $\f{AM}{8}=\f{12-AM}{12}$; $12AM=96-8AM$; $AM=4,8$.
?= Tam giác $ABC$, $D$ thuộc $AB$ với $AD=6$, $DB=3$, $DE // BC$, $EF // AB$ ($F$ thuộc $BC$), $BC=15$. Tính $BF$. :: 10
= $\f{BF}{BC}=\f{AE}{AC}=\f{AD}{AB}=\f{2}{3}$ nên $BF=10$.
?= Tam giác $ABC$ có trung tuyến $AM$, $D$ thuộc $AM$ với $AD=\f{1}{3}AM$, đường thẳng qua $D$ song song với $BC$ cắt $AB$ tại $E$, $AB=21$. Tính $AE$. :: 7
= $\f{AE}{AB}=\f{AD}{AM}=\f{1}{3}$ nên $AE=7$.
?! Cho tam giác $ABC$, $M$ thuộc $BC$. Kẻ $MD // AC$ ($D$ thuộc $AB$), $ME // AB$ ($E$ thuộc $AC$). Chứng minh $\f{AD}{AB}+\f{AE}{AC}=1$.
= $MD // AC$ nên $\f{AD}{AB}=\f{CM}{CB}$. $ME // AB$ nên $\f{AE}{AC}=\f{BM}{BC}$.<br>Cộng lại: $\f{AD}{AB}+\f{AE}{AC}=\f{CM+BM}{BC}=1$.
?! Cho tứ giác $ABCD$, hai đường chéo cắt nhau tại $O$. Lấy điểm $I$ thuộc đoạn $OA$, kẻ $IM // AB$ ($M$ thuộc $OB$), $IN // AD$ ($N$ thuộc $OD$). Chứng minh $\f{OM}{OB}=\f{ON}{OD}$.
= $IM // AB$ nên $\f{OM}{OB}=\f{OI}{OA}$. $IN // AD$ nên $\f{ON}{OD}=\f{OI}{OA}$. Suy ra $\f{OM}{OB}=\f{ON}{OD}$.
?! Khung mái nhà hình tam giác $ABC$ có $AB=2,4$ m, $AC=3$ m. Thợ đặt thanh ngang $DE // BC$ ($D$ thuộc $AB$, $E$ thuộc $AC$) với $AD=1,6$ m.<br>a) Tính $AE$.<br>b) Thợ đặt thêm thanh $FG$ với $F$ thuộc $AB$, $AF=0,6$ m, $G$ thuộc $AC$, $AG=0,75$ m. Thanh $FG$ có song song với $BC$ không?
= a) $\f{AE}{3}=\f{1,6}{2,4}=\f{2}{3}$ nên $AE=2$ (m).<br>b) $\f{AF}{AB}=\f{0,6}{2,4}=\f{1}{4}$; $\f{AG}{AC}=\f{0,75}{3}=\f{1}{4}$. Hai tỉ số bằng nhau nên $FG // BC$.
== nc 45
? Tam giác $ABC$ có trung tuyến $AM$, $E$ là trung điểm của $AM$, $BE$ cắt $AC$ tại $F$. Tỉ số $\f{AF}{FC}$ bằng
> $\f{1}{2}$ | $\f{1}{3}$ | $\f{2}{3}$ | 1
= Kẻ $MK // BF$ ($K$ thuộc $AC$): $\f{FK}{KC}=\f{BM}{MC}=1$, $\f{AF}{FK}=\f{AE}{EM}=1$ nên $AF=FK=KC$, tỉ số là $\f{1}{2}$.
? Tam giác $ABC$ có $D$ thuộc $BC$, $\f{BD}{DC}=\f{1}{2}$, $E$ là trung điểm của $AD$, $BE$ cắt $AC$ tại $F$. Tỉ số $\f{AF}{FC}$ bằng
> $\f{1}{3}$ | $\f{1}{2}$ | $\f{1}{4}$ | $\f{2}{3}$
= Kẻ $DK // BF$: $\f{FK}{KC}=\f{BD}{DC}=\f{1}{2}$; $AF=FK$. Vậy $KC=2AF$, $FC=3AF$, tỉ số $\f{1}{3}$.
? Cho tam giác $ABC$, đường thẳng cắt $AB$, $AC$ tại $M$, $N$, cắt trung tuyến $AI$ tại trọng tâm $G$. Giá trị của $\f{AB}{AM}+\f{AC}{AN}$ là
> 3 | 2 | 1 | 4
= Kẻ $BE // MN$, $CF // MN$ ($E$, $F$ thuộc $AI$): $\f{AB}{AM}+\f{AC}{AN}=\f{AE+AF}{AG}=\f{2AI}{AG}=3$.
? Hình bình hành $ABCD$, $M$ thuộc $AB$ với $AM=\f{1}{3}AB$, $DM$ cắt $AC$ tại $K$. Kẻ $BN // DM$ ($N$ thuộc $CD$), cắt $AC$ tại $H$. Tỉ số $\f{AK}{KH}$ bằng
> $\f{1}{2}$ | $\f{1}{3}$ | 1 | 2
= Trong tam giác $ABH$: $MK // BH$ nên $\f{AK}{KH}=\f{AM}{MB}=\f{1}{2}$.
? Đoạn $AB=24$ cm, $C$ thuộc đoạn $AB$ với $\f{CA}{CB}=\f{5}{3}$; $D$ thuộc tia đối của tia $BA$ với $\f{DA}{DB}=\f{5}{3}$. Độ dài $CD$ là
> 45 cm | 36 cm | 27 cm | 60 cm
= $CB=9$; $DA-DB=24$, $\f{DA}{DB}=\f{5}{3}$ nên $DB=36$. $CD=9+36=45$ cm.
? Tam giác $ABC$ có $DE // BC$, $DF // BE$ ($F$ thuộc $AC$). Biết $AF=4$, $AC=9$. Độ dài $AE$ là
> 6 | 6,5 | 5 | 36
= $\f{AF}{AE}=\f{AD}{AB}=\f{AE}{AC}$ nên $AE^2=4*9=36$, $AE=6$.
? Ba điểm $D$, $E$, $F$ thuộc $AB$, $AC$, $BC$ sao cho $DEFB$ là hình bình hành. Nếu $\f{AD}{DB}=\f{3}{4}$ thì $\f{BF}{FC}$ bằng
> $\f{3}{4}$ | $\f{4}{3}$ | $\f{3}{7}$ | $\f{4}{7}$
= $\f{BF}{FC}=\f{AE}{EC}=\f{AD}{DB}=\f{3}{4}$.
? Tam giác $ABC$ có $M$ thuộc trung tuyến $AD$ với $\f{AM}{MD}=\f{1}{2}$. $BM$ cắt $AC$ tại $E$. Tỉ số $\f{AE}{AC}$ bằng
> $\f{1}{5}$ | $\f{1}{4}$ | $\f{1}{3}$ | $\f{1}{6}$
= Kẻ $DK // BE$: $EK=KC$, $\f{AE}{EK}=\f{AM}{MD}=\f{1}{2}$ nên $EK=KC=2AE$, $AC=5AE$.
?? Cho tam giác $ABC$, $D$ thuộc $AB$, $E$ thuộc tia đối của tia $CA$, $BD=CE$, $DE$ cắt $BC$ tại $K$. Kẻ $DF // AC$ ($F$ thuộc $BC$).
+ $\f{BD}{BA}=\f{BF}{BC}$. :: $DF // AC$.
- $DF=CE$ với mọi tam giác $ABC$. :: Chỉ đúng khi $DF=BD$, tức là tam giác $ABC$ cân tại $A$.
+ Nếu $AB=AC$ thì $KD=KE$. :: $DF=BD=CE$, $DF // CE$ nên $DFEC$ là hình bình hành.
- $K$ luôn là trung điểm của $BC$. :: $K$ phụ thuộc vị trí của $D$.
?? Cho hình thang $ABCD$ ($AB // CD$). Đường thẳng song song với hai đáy cắt $AD$, $AC$, $BD$, $BC$ tại $M$, $N$, $P$, $Q$ (theo một thứ tự nào đó trên đường thẳng).
+ $\f{AM}{AD}=\f{AN}{AC}$. :: $MN // DC$ trong tam giác $ADC$.
+ $\f{BP}{BD}=\f{BQ}{BC}$. :: $PQ // DC$ trong tam giác $BDC$.
+ $\f{AM}{AD}=\f{BQ}{BC}$. :: $NQ // AB$ nên $\f{BQ}{BC}=\f{AN}{AC}$.
- $\f{DP}{DB}=\f{AM}{AD}$. :: $MP // AB$ nên $\f{DP}{DB}=\f{DM}{DA}$.
?= Tam giác $ABC$ có $E$ thuộc $AC$, $\f{AE}{EC}=\f{1}{3}$, $D$ là trung điểm của $BC$, $BE$ cắt $AD$ tại $I$. Tính $\f{AI}{ID}$ (viết dưới dạng số thập phân làm tròn đến hàng phần trăm). :: 0,67
= Kẻ $DK // BE$: $EK=KC=\f{3}{2}AE$. $\f{AI}{ID}=\f{AE}{EK}=\f{2}{3}≈0,67$.
?= Tam giác $ABC$ có $AB=10$, $D$ trên $AB$. $DE // BC$, $EF // CD$ ($F$ thuộc $AD$), $AF=3,6$. Tính $AD$. :: 6
= $AD^2=AF*AB=3,6*10=36$ nên $AD=6$.
?= Hình thang $ABCD$ ($AB // CD$) có $E$ thuộc $AD$, $\f{AE}{ED}=\f{2}{3}$, $EF // CD$ ($F$ thuộc $BC$), $BC=25$. Tính $FC$. :: 15
= $\f{BF}{FC}=\f{2}{3}$ nên $FC=25*\f{3}{5}=15$.
?! Cho tam giác $ABC$, $M$ là trung điểm của $BC$, $D$ thuộc $AM$. $BD$ cắt $AC$ tại $E$, $CD$ cắt $AB$ tại $F$. Trên tia đối của tia $MD$ lấy $K$ với $MK=MD$.<br>a) Chứng minh $BDCK$ là hình bình hành.<br>b) Chứng minh $EF // BC$.
= a) $M$ là trung điểm của $BC$ và $DK$ nên $BDCK$ là hình bình hành.<br>b) $DF // BK$ nên $\f{AF}{AB}=\f{AD}{AK}$; $DE // KC$ nên $\f{AE}{AC}=\f{AD}{AK}$. Suy ra $\f{AF}{AB}=\f{AE}{AC}$, theo định lí Thalès đảo $EF // BC$.
?! Cho tam giác $ABC$, $D$ thuộc $BC$. Qua $D$ kẻ đường thẳng song song với trung tuyến $AM$, cắt đường thẳng $AB$ tại $E$, cắt đường thẳng $AC$ tại $F$ ($D$ nằm giữa $B$ và $M$). Chứng minh $\f{AE}{AB}=\f{AF}{AC}$.
= $DE // AM$ nên $\f{AE}{AB}=\f{MD}{MB}$.<br>$DF // AM$, $F$ thuộc tia đối của tia $AC$: $\f{AF}{AC}=\f{MD}{MC}$.<br>Vì $MB=MC$ nên $\f{AE}{AB}=\f{AF}{AC}$.
?! Cho tam giác $ABC$, $DE // BC$ ($D$ thuộc $AB$, $E$ thuộc $AC$). Đường thẳng qua $C$ song song với $BE$ cắt đường thẳng $AB$ tại $F$.<br>a) Chứng minh $AB^2=AD*AF$.<br>b) Biết $AD=4$ cm, $DB=2$ cm. Tính $BF$.
= a) $DE // BC$ nên $\f{AD}{AB}=\f{AE}{AC}$. Trong tam giác $AFC$, $BE // FC$ nên $\f{AB}{AF}=\f{AE}{AC}$.<br>Suy ra $\f{AD}{AB}=\f{AB}{AF}$, tức là $AB^2=AD*AF$.<br>b) $AB=6$, $AF=36:4=9$, $BF=9-6=3$ (cm).
?! Cho điểm $O$ nằm trong tam giác $ABC$. Trên $OA$ lấy $M$, kẻ $MN // AB$ ($N$ thuộc $OB$), $NP // BC$ ($P$ thuộc $OC$).<br>a) Chứng minh $MP // AC$.<br>b) Biết $OM=\f{2}{5}OA$ và $OC=15$ cm. Tính $PC$.
= a) $MN // AB$ nên $\f{OM}{OA}=\f{ON}{OB}$; $NP // BC$ nên $\f{ON}{OB}=\f{OP}{OC}$. Suy ra $\f{OM}{OA}=\f{OP}{OC}$, theo định lí Thalès đảo $MP // AC$.<br>b) $OP=\f{2}{5}*15=6$ (cm), $PC=15-6=9$ (cm).
""")
