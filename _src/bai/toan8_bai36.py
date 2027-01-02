from t8 import doc
KEY, PHIEU, BAI_TAP = doc(36, r"""
== I. Hình thành kiến thức
# c gn Hoạt động 1. Một góc nhọn bằng nhau
Hai tam giác $ABC$ (vuông tại $A$) và $DEF$ (vuông tại $D$) có $∠B=∠E$.@hinh("A 0 0;B 0 2;C 3 0;D 4.5 0;E 4.5 2.8;F 8.7 0","ABCA DEFD",vuong="BAC EDF",goc="ABC;DEF",w=320)@
| a) $∠A=∠D=$ [[90°|60°|45°]] và $∠B=∠$ [[E|D|F]].
| b) Vậy $△ABC∽△DEF$ theo trường hợp [[g.g|c.g.c|c.c.c]].
! Hai tam giác vuông có <b>một góc nhọn bằng nhau</b> thì đồng dạng.
# c gv Hoạt động 2. Hai cạnh góc vuông tỉ lệ
Tam giác $ABC$ vuông tại $A$ có $AB=3$, $AC=5$. Tam giác $DEF$ vuông tại $D$ có $DE=6$, $DF=10$.
| a) $\f{AB}{DE}=$ [[1/2|2|3/5]]; $\f{AC}{DF}=$ [[1/2|2|5/6]].
| b) Góc xen giữa là góc [[vuông|nhọn|tù]] nên $△ABC∽△DEF$ theo trường hợp [[c.g.c|g.g|c.c.c]].
! Hai tam giác vuông có <b>hai cạnh góc vuông</b> của tam giác này tỉ lệ với hai cạnh góc vuông của tam giác kia thì đồng dạng.
# c hv Hoạt động 3. Cạnh huyền và một cạnh góc vuông tỉ lệ
Tam giác $ABC$ vuông tại $A$ có $BC=5$, $AB=3$. Tam giác $DEF$ vuông tại $D$ có $EF=10$, $DE=6$.
| a) $\f{BC}{EF}=$ [[1/2|2|3/5]]; $\f{AB}{DE}=$ [[1/2|2|5/6]].
| b) Theo định lí Pythagore: $AC=$ [[4|8|2]], $DF=$ [[8|4|16]] nên $\f{AC}{DF}=$ [[1/2|2|4/5]].
| c) Ba cạnh tỉ lệ nên hai tam giác [[đồng dạng|không đồng dạng]].
! Nếu <b>cạnh huyền và một cạnh góc vuông</b> của tam giác vuông này tỉ lệ với cạnh huyền và một cạnh góc vuông của tam giác vuông kia thì hai tam giác vuông đó đồng dạng.
== II. Luyện tập
# c b1 Bài 1. Chọn trường hợp
Hai tam giác $ABC$ (vuông tại $A$) và $MNP$ (vuông tại $M$) có đồng dạng không? Theo trường hợp nào?
- a) $∠B=35°$, $∠P=55°$ :: [[Góc nhọn bằng nhau|Hai cạnh góc vuông|Cạnh huyền – cạnh góc vuông|Không đồng dạng]]
- b) $AB=4$, $AC=6$, $MN=6$, $MP=9$ :: [[Hai cạnh góc vuông|Góc nhọn bằng nhau|Cạnh huyền – cạnh góc vuông|Không đồng dạng]]
- c) $BC=13$, $AB=5$, $NP=39$, $MN=15$ :: [[Cạnh huyền – cạnh góc vuông|Hai cạnh góc vuông|Góc nhọn bằng nhau|Không đồng dạng]]
- d) $∠B=40°$, $∠N=60°$ :: [[Không đồng dạng|Góc nhọn bằng nhau|Hai cạnh góc vuông|Cạnh huyền – cạnh góc vuông]]
# c b2 Bài 2. Đường cao ứng với cạnh huyền
Tam giác $ABC$ vuông tại $A$, đường cao $AH$.@hinh("A 1.44 1.92;B 0 0;C 4 0;H 1.44 0","ABCA AH",vuong="BAC AHC",vt="H:b")@
| a) $△HBA∽△ABC$ vì là hai tam giác vuông có chung góc [[B|C|A]].
| b) $△HAC∽△ABC$ vì là hai tam giác vuông có chung góc [[C|B|A]].
| c) Suy ra $△HBA∽△$ [[HAC|HCA|AHC]].
| d) Từ câu c: $\f{HB}{HA}=\f{HA}{HC}$ nên $HA^2=$ [[HB.HC|HB.BC|AB.AC]].
! Từ các cặp tam giác đồng dạng này còn có $AB^2=BH*BC$ và $AC^2=CH*BC$.
# v b3 Bài 3. Tính độ dài
Tam giác $ABC$ vuông tại $A$, đường cao $AH$, $BH=4$ cm, $CH=9$ cm. Tính $AH$ và diện tích tam giác $ABC$.
> Hai tam giác vuông $HBA$ và $HAC$ có $∠HBA=∠HAC$ (cùng phụ với góc $C$) nên $△HBA∽△HAC$.<br>Suy ra $AH^2=BH*CH=4*9=36$, $AH=6$ (cm).<br>Diện tích: $\f{1}{2}*13*6=39$ (cm²).
== III. Vận dụng
# v vd Bài 4. Đo chiều cao tòa nhà bằng bóng nắng
Cùng một lúc, bóng của một tòa nhà trên mặt đất dài 27 m, bóng của một chiếc cọc cao 2 m dựng thẳng đứng dài 1,8 m. Tính chiều cao tòa nhà.
> Tia nắng tạo với mặt đất các góc bằng nhau nên hai tam giác vuông (vật, bóng, tia nắng) có một góc nhọn bằng nhau, do đó đồng dạng.<br>Gọi chiều cao tòa nhà là $h$ (m): $\f{h}{2}=\f{27}{1,8}$, suy ra $h=30$.<br>Tòa nhà cao 30 m.
""", r"""
== cb 45
? Hai tam giác vuông đồng dạng khi có
> một góc nhọn bằng nhau | một cạnh bằng nhau | hai góc vuông bằng nhau | cạnh huyền bằng nhau
= Thêm một góc nhọn bằng nhau thì hai tam giác có hai góc bằng nhau (g.g).
? Tam giác $ABC$ vuông tại $A$, $∠B=50°$; tam giác $DEF$ vuông tại $D$, $∠F=40°$. Khẳng định nào đúng?
> $△ABC∽△DEF$ | $△ABC∽△DFE$ | $△ABC∽△EDF$ | Hai tam giác không đồng dạng
= $∠E=90°-40°=50°=∠B$ nên $△ABC∽△DEF$.
? Tam giác $ABC$ vuông tại $A$ có $AB=6$, $AC=8$. Tam giác vuông nào đồng dạng với tam giác $ABC$?
> Hai cạnh góc vuông 9 và 12 | Hai cạnh góc vuông 8 và 10 | Hai cạnh góc vuông 12 và 18 | Hai cạnh góc vuông 3 và 5
= $\f{6}{9}=\f{8}{12}=\f{2}{3}$ nên chọn tam giác có hai cạnh góc vuông 9 và 12.
? Tam giác vuông có cạnh huyền 10, một cạnh góc vuông 6 đồng dạng với tam giác vuông có
> cạnh huyền 15, một cạnh góc vuông 9 | cạnh huyền 20, một cạnh góc vuông 10 | cạnh huyền 12, một cạnh góc vuông 8 | cạnh huyền 14, một cạnh góc vuông 10
= $\f{10}{15}=\f{6}{9}=\f{2}{3}$. Chọn cạnh huyền 15, một cạnh góc vuông 9.
? Tam giác $ABC$ vuông tại $A$, đường cao $AH$. Trong hình có bao nhiêu cặp tam giác đồng dạng khác nhau?
> 3 | 2 | 1 | 4
= Ba tam giác $ABC$, $HBA$, $HAC$ đôi một đồng dạng, có 3 cặp.
? Tam giác $ABC$ vuông tại $A$, đường cao $AH$. Hệ thức nào đúng?
> $AH^2=HB*HC$ | $AH^2=AB*AC$ | $AH=HB*HC$ | $AH^2=HB*BC$
= $△HBA∽△HAC$ nên $\f{HB}{HA}=\f{HA}{HC}$, suy ra $AH^2=HB*HC$.
? Tam giác $ABC$ vuông tại $A$, đường cao $AH$. Tam giác $ABC$ đồng dạng với
> $△HBA$ | $△HAB$ | $△AHB$ | $△BHA$
= Góc $B$ chung, $∠BAC=∠BHA=90°$: $A→H$, $B→B$, $C→A$. Vậy $△ABC∽△HBA$.
? Tam giác $ABC$ vuông tại $A$, $BH=2$, $BC=8$, $AH$ là đường cao. Độ dài $AB$ là
> $4$ | $16$ | $\sqrt{12}$ | $6$
= $AB^2=BH*BC=2*8=16$ nên $AB=4$.
? Hai tam giác vuông cân bất kì thì
> luôn đồng dạng | luôn bằng nhau | không đồng dạng | đồng dạng khi cạnh huyền bằng nhau
= Mỗi tam giác đều có góc nhọn 45° nên luôn đồng dạng.
? Trong hình, $DE ⊥ BC$ tại $E$. Tam giác $EBD$ đồng dạng với tam giác nào?@hinh("A 0 0;B 0 3;C 4 0;D 0 1;E 0.96 2.28","ABCA DE",vuong="BAC BED",w=230,vt="D:l")@
> $ABC$ | $ACB$ | $BAC$ | $CAB$
= Góc $B$ chung, $∠BED=∠BAC=90°$: $E→A$, $B→B$, $D→C$. Vậy $△EBD∽△ABC$.
? Cho $△ABC∽△DEF$, $∠A=∠D=90°$, $AB=5$, $DE=15$, $DF=36$. Độ dài $AC$ là
> $12$ | $18$ | $108$ | $13$
= $\f{AC}{DF}=\f{AB}{DE}=\f{1}{3}$ nên $AC=12$.
? Cọc cao 1,5 m có bóng dài 2 m. Cùng lúc đó một cái cây có bóng dài 12 m. Cây cao
> 9 m | 16 m | 11,5 m | 8 m
= $\f{h}{1,5}=\f{12}{2}=6$ nên $h=9$. Cây cao 9 m.
? Hai tam giác vuông có các cạnh góc vuông lần lượt là 3; 4 và 6; 7 thì
> không đồng dạng | đồng dạng theo tỉ số $\f{1}{2}$ | đồng dạng theo tỉ số $\f{4}{7}$ | đồng dạng theo tỉ số $\f{3}{7}$
= $\f{3}{6}=\f{1}{2}$; $\f{4}{7}!=\f{1}{2}$; $\f{3}{7}!=\f{4}{6}$ nên hai tam giác không đồng dạng.
? Hai tam giác vuông đồng dạng theo tỉ số $\f{1}{3}$. Tỉ số hai đường cao ứng với cạnh huyền là
> $\f{1}{3}$ | $\f{1}{9}$ | $3$ | $\f{2}{3}$
= Tỉ số hai đường cao tương ứng bằng tỉ số đồng dạng $\f{1}{3}$.
?? Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$.
+ $△HBA∽△ABC$. :: Hai tam giác vuông có chung góc $B$.
+ $AC^2=CH*CB$. :: $△HAC∽△ABC$ nên $\f{CH}{CA}=\f{CA}{CB}$.
- $AB^2=BH*CH$. :: $AB^2=BH*BC$, còn $BH*CH=AH^2$.
- $∠BAH=∠ABC$. :: $∠BAH=∠ACB$ (cùng phụ với góc $B$).
?? Mỗi khẳng định sau đúng hay sai?
+ Hai tam giác vuông có góc nhọn 25° và 65° thì đồng dạng. :: Góc nhọn còn lại của tam giác thứ nhất là 65°.
- Hai tam giác vuông bất kì luôn đồng dạng. :: Cần thêm một góc nhọn bằng nhau hoặc hai cặp cạnh tỉ lệ.
+ Hai tam giác vuông bằng nhau thì đồng dạng. :: Tỉ số đồng dạng bằng 1.
- Hai tam giác vuông có cạnh huyền tỉ lệ 1 : 2 thì đồng dạng. :: Mới có một cặp cạnh, cần thêm cạnh góc vuông cũng theo tỉ số đó.
?= Tam giác $ABC$ vuông tại $A$, đường cao $AH$, $HB=9$, $HC=16$. Tính $AH$. :: 12
= $AH^2=9*16=144$, $AH=12$.
?= Tam giác $ABC$ vuông tại $A$, đường cao $AH$, $CH=5$, $BC=20$. Tính $AC$. :: 10
= $AC^2=CH*CB=5*20=100$, $AC=10$.
?= Hai tam giác vuông đồng dạng, tam giác nhỏ có hai cạnh góc vuông 5 và 12, tam giác lớn có cạnh huyền 52. Tính cạnh góc vuông lớn của tam giác lớn. :: 48
= Cạnh huyền tam giác nhỏ: $13$. Tỉ số $\f{52}{13}=4$, cạnh cần tìm $12*4=48$.
?= Người cao 1,6 m có bóng dài 1,2 m, cùng lúc cột đèn có bóng dài 4,5 m. Cột đèn cao bao nhiêu mét? :: 6 :: m
= $\f{h}{1,6}=\f{4,5}{1,2}$ nên $h=6$ (m).
?! Hai tam giác sau có đồng dạng không? Vì sao?<br>a) Tam giác $ABC$ vuông tại $A$ có $AB=6$, $BC=10$; tam giác $MNP$ vuông tại $M$ có $MN=9$, $NP=15$.<br>b) Tam giác $ABC$ vuông tại $A$ có $∠B=32°$; tam giác $MNP$ vuông tại $M$ có $∠P=58°$.
= a) $\f{AB}{MN}=\f{6}{9}=\f{2}{3}$; $\f{BC}{NP}=\f{10}{15}=\f{2}{3}$. Hai tam giác đồng dạng (cạnh huyền – cạnh góc vuông).<br>b) $∠N=90°-58°=32°=∠B$ nên $△ABC∽△MNP$.
?! Cho tam giác $ABC$ vuông tại $A$, $AB=15$ cm, $AC=20$ cm, đường cao $AH$.<br>a) Chứng minh $△HBA∽△ABC$.<br>b) Tính $BC$, $AH$, $BH$.
= a) Hai tam giác vuông $HBA$ và $ABC$ có góc $B$ chung nên đồng dạng.<br>b) $BC^2=225+400=625$, $BC=25$ cm. Từ câu a: $\f{AH}{CA}=\f{BA}{BC}$, $AH=\f{20*15}{25}=12$ (cm); $BH=\f{AB^2}{BC}=\f{225}{25}=9$ (cm).
?! Cho góc nhọn $xOy$. Trên $Ox$ lấy $A$, $B$. Kẻ $AH$ và $BK$ vuông góc với $Oy$ ($H$, $K$ thuộc $Oy$). Biết $OA=5$ cm, $AH=3$ cm, $BK=7,5$ cm.<br>a) Chứng minh $△OAH∽△OBK$.<br>b) Tính $OB$ và $HK$.
= a) Hai tam giác vuông $OAH$ và $OBK$ có góc $O$ chung nên đồng dạng.<br>b) $\f{OB}{OA}=\f{BK}{AH}=\f{7,5}{3}=2,5$, $OB=12,5$ cm. $OH=\sqrt{25-9}=4$ cm, $OK=4*2,5=10$ cm, $HK=10-4=6$ cm.
== lt 50
? Tam giác $ABC$ vuông tại $A$, đường cao $AH$, $AB=6$, $BC=12$. Độ dài $HC$ là
> $9$ | $3$ | $6$ | $10$
= $BH=\f{AB^2}{BC}=\f{36}{12}=3$, $HC=12-3=9$.
? Tam giác nhọn $ABC$ có đường cao $AD$, $BE$ cắt nhau tại $H$. Tam giác $HAE$ đồng dạng với
> $△HBD$ | $△HDB$ | $△HBE$ | $△ABD$
= $∠AEH=∠BDH=90°$, $∠AHE=∠BHD$ nên $△HAE∽△HBD$.
? Hình chữ nhật $ABCD$ có $AB=8$, $AD=6$, $AH ⊥ BD$. Độ dài $DH$ là
> $3,6$ | $4,8$ | $6,4$ | $5$
= $BD=10$; $AD^2=DH*DB$ nên $DH=\f{36}{10}=3,6$.
? Tam giác $ABC$ vuông tại $A$, $D$ thuộc $AC$, $DE ⊥ BC$ tại $E$. Hệ thức nào đúng?
> $CE*CB=CD*CA$ | $CE*CD=CA*CB$ | $CE*CA=CD*CB$ | $DE*CB=CD*CA$
= $△EDC∽△ABC$ (góc $C$ chung): $\f{CE}{CA}=\f{CD}{CB}$ nên $CE*CB=CD*CA$.
? Tam giác $ABC$ vuông tại $A$, $AB=3$, $AC=4$, phân giác $BD$. Độ dài $AD$ là
> $1,5$ | $2$ | $2,5$ | $1$
= $BC=5$; $\f{AD}{DC}=\f{3}{5}$, $AD+DC=4$ nên $AD=1,5$.
? Tam giác $ABC$ vuông tại $A$, đường cao $AH$. Tỉ số diện tích hai tam giác $HBA$ và $HAC$ khi $AB=2$, $AC=3$ là
> $\f{4}{9}$ | $\f{2}{3}$ | $\f{4}{13}$ | $\f{9}{13}$
= $△HBA∽△HAC$ theo tỉ số $\f{AB}{AC}=\f{2}{3}$; cạnh đáy và chiều cao tương ứng cùng theo tỉ số đó nên tỉ số diện tích là $\f{2}{3}*\f{2}{3}=\f{4}{9}$.
? Một con dốc lên đều: đi 10 m trên dốc thì cao thêm 0,8 m. Đi hết dốc dài 125 m thì cao thêm
> 10 m | 12,5 m | 8 m | 100 m
= $\f{h}{0,8}=\f{125}{10}$ nên $h=10$. Cao thêm 10 m.
? Hình thang vuông $ABCD$ ($∠A=∠D=90°$), $M$ thuộc $AD$, $AM=3$, $AB=4$, $MD=8$, $DC=6$. Số đo góc $BMC$ là
> 90° | 60° | 120° | 45°
= $\f{AM}{DC}=\f{3}{6}=\f{1}{2}$, $\f{AB}{DM}=\f{4}{8}=\f{1}{2}$ nên $△ABM∽△DMC$, $∠AMB=∠DCM$. Suy ra $∠AMB+∠DMC=90°$ và $∠BMC=90°$.
? Tam giác $ABC$ vuông tại $A$ có $∠C=30°$. Tam giác $MNP$ vuông tại $M$ có $NP=2MN$. Hai tam giác này
> đồng dạng | bằng nhau | không đồng dạng | chỉ đồng dạng khi $AB=MN$
= Tam giác $ABC$ có góc 30° nên $BC=2AB$. Vậy $\f{AB}{MN}=\f{BC}{NP}$, hai tam giác đồng dạng.
? Hai tam giác vuông đồng dạng có diện tích 6 cm² và 54 cm². Cạnh huyền của tam giác nhỏ là 5 cm. Cạnh huyền của tam giác lớn là
> 15 cm | 45 cm | 14 cm | 30 cm
= Tỉ số diện tích là 9 nên tỉ số đồng dạng là 3. Cạnh huyền lớn dài 15 cm.
?? Cho tam giác $ABC$ vuông tại $A$, $AB=6$ cm, $AC=8$ cm, đường cao $AH$. Kẻ $HM ⊥ AB$, $HN ⊥ AC$.
+ $MN=4,8$ cm. :: $AMHN$ là hình chữ nhật, $MN=AH=\f{6*8}{10}=4,8$.
+ $AM*AB=AH^2$. :: $△AMH∽△AHB$.
+ $△AMN∽△ACB$. :: $AM*AB=AN*AC$ nên $\f{AM}{AC}=\f{AN}{AB}$, góc $A$ vuông chung.
- $MN // BC$. :: $∠AMN=∠C=∠ABC$ chỉ khi tam giác vuông cân, ở đây $AB!=AC$.
?? Cho hình vuông $ABCD$, $E$ thuộc $BC$ ($E$ khác $B$, $C$), $AE$ cắt đường thẳng $CD$ tại $F$.
+ $△ABE∽△FCE$. :: Hai tam giác vuông có $∠AEB=∠FEC$ (đối đỉnh).
+ $△ABE∽△FDA$. :: $∠BAE=∠DFA$ (so le trong), hai góc vuông.
+ $BE*DF=AB^2$. :: $\f{BE}{DA}=\f{AB}{FD}$, $DA=AB$.
- $AE=EF$. :: Chỉ đúng khi $E$ là trung điểm của $BC$.
?= Tam giác $ABC$ vuông tại $A$, $AC=12$, $D$ thuộc $AC$ với $CD=5$, $DE ⊥ BC$ tại $E$, $CE=4$. Tính $BC$. :: 15
= $△EDC∽△ABC$: $CE*CB=CD*CA$, $CB=\f{5*12}{4}=15$.
?= Tam giác nhọn $ABC$ có đường cao $BD$, $CE$; $AB=10$, $AC=12$, $AE=6$. Tính $AD$. :: 5
= $△ABD∽△ACE$: $\f{AB}{AC}=\f{AD}{AE}$, $AD=\f{10*6}{12}=5$.
?= Tam giác $ABC$ vuông tại $A$, đường cao $AH$, $AB=20$, $HC=9$. Tính $BC$. :: 25
= Đặt $BH=x$: $x(x+9)=400$; $16*25=400$ nên $x=16$. $BC=16+9=25$.
?= Người ta đặt thước dài 2 m nghiêng vào bờ tường, đầu trên cao 1,6 m. Một thang dài 5 m đặt nghiêng cùng góc với mặt đất thì đầu thang cao bao nhiêu mét? :: 4 :: m
= Hai tam giác vuông đồng dạng: $\f{h}{1,6}=\f{5}{2}$, $h=4$ (m).
?! Cho tam giác $ABC$ nhọn, ba đường cao $AD$, $BE$, $CF$ cắt nhau tại $H$.<br>a) Chứng minh $AF*AB=AE*AC$.<br>b) Chứng minh $HA*HD=HC*HF$.
= a) Hai tam giác vuông $AEB$ và $AFC$ có góc $A$ chung nên $△AEB∽△AFC$, $\f{AE}{AF}=\f{AB}{AC}$, suy ra $AF*AB=AE*AC$.<br>b) Hai tam giác vuông $HFA$ và $HDC$ có $∠AHF=∠CHD$ (đối đỉnh) nên $△HFA∽△HDC$, $\f{HF}{HD}=\f{HA}{HC}$, suy ra $HA*HD=HC*HF$.
?! Cho tam giác $ABC$ vuông tại $A$ có $AB=12$ cm, $AC=16$ cm, phân giác $AD$, đường cao $AH$.<br>a) Tính $BC$, $BD$, $CD$.<br>b) Tính $AH$ và $HD$.
= a) $BC=\sqrt{144+256}=20$ (cm). $\f{BD}{CD}=\f{12}{16}=\f{3}{4}$, $BD=\f{60}{7}$ (cm), $CD=\f{80}{7}$ (cm).<br>b) $AH=\f{12*16}{20}=9,6$ (cm); $BH=\f{144}{20}=7,2$ (cm). $HD=\f{60}{7}-7,2=\f{48}{35}$ (cm).
?! Hai cột thẳng đứng $AB=3$ m và $CD=6$ m, chân cột $B$ và $D$ cách nhau 12 m. Trên đoạn $BD$ cần tìm điểm $M$ sao cho dây $MA$ và $MC$ tạo với mặt đất hai góc bằng nhau. Điểm $M$ cách $B$ bao nhiêu mét? Khi đó tổng độ dài hai dây là bao nhiêu?
= Hai tam giác vuông $ABM$ và $CDM$ có $∠AMB=∠CMD$ nên $△ABM∽△CDM$: $\f{BM}{DM}=\f{AB}{CD}=\f{1}{2}$. Với $BM+DM=12$ thì $BM=4$ m, $DM=8$ m.<br>$MA=\sqrt{9+16}=5$ m, $MC=\sqrt{36+64}=10$ m. Tổng độ dài: 15 m.
== nc 55
? Tam giác $ABC$ vuông tại $A$, đường cao $AH$, $\f{AB}{AC}=\f{3}{4}$, $AH=12$. Độ dài $BC$ là
> $25$ | $20$ | $30$ | $24$
= $△HBA∽△HAC$: $\f{HB}{HA}=\f{HA}{HC}=\f{3}{4}$, $HB=9$, $HC=16$, $BC=25$.
? Tam giác $ABC$ vuông tại $A$, đường cao $AH$. Diện tích tam giác $HBA$ là 9 cm², tam giác $HAC$ là 16 cm². Tỉ số $\f{AB}{BC}$ bằng
> $\f{3}{5}$ | $\f{3}{4}$ | $\f{9}{25}$ | $\f{4}{5}$
= Diện tích tam giác $ABC$ là 25 cm². $△HBA∽△ABC$ theo tỉ số $\f{AB}{BC}$; cạnh đáy và chiều cao tương ứng cùng theo tỉ số đó nên bình phương của tỉ số này bằng tỉ số diện tích, tức là $\f{9}{25}$ nên $\f{AB}{BC}=\f{3}{5}$.
? Hình vuông $DEFG$ nội tiếp tam giác $ABC$ vuông tại $A$ ($D$, $E$ thuộc $BC$, $F$ thuộc $AC$, $G$ thuộc $AB$; $D$ gần $B$). Biết $BD=4$, $EC=9$. Cạnh hình vuông bằng
> $6$ | $6,5$ | $5$ | $13$
= $∠B+∠C=90°$ nên $△DBG∽△EFC$: $\f{DB}{EF}=\f{DG}{EC}$, $x^2=4*9=36$, $x=6$.
? Tam giác $ABC$ vuông tại $A$, $AB=6$, $AC=8$, $M$ là trung điểm của $BC$. Đường thẳng qua $M$ vuông góc với $BC$ cắt $AC$ tại $D$. Độ dài $MD$ là
> $3,75$ | $5$ | $4$ | $6,25$
= $△MDC∽△ABC$: $\f{MD}{AB}=\f{MC}{AC}$, $MD=\f{6*5}{8}=3,75$.
? Tam giác nhọn $ABC$ có $∠A=60°$, đường cao $BD$, $CE$. Tỉ số diện tích hai tam giác $ADE$ và $ABC$ là
> $\f{1}{4}$ | $\f{1}{2}$ | $\f{1}{3}$ | $\f{3}{4}$
= $∠ABD=30°$ nên $AD=\f{1}{2}AB$. $△ADE∽△ABC$ theo tỉ số $\f{AD}{AB}=\f{1}{2}$; cạnh đáy và chiều cao tương ứng cùng theo tỉ số đó nên tỉ số diện tích là $\f{1}{2}*\f{1}{2}=\f{1}{4}$.
? Tam giác $ABC$ vuông tại $A$ có phân giác $BD$ chia $AC$ thành $AD=3$, $DC=5$. Độ dài $BC$ là
> $10$ | $8$ | $12$ | $15$
= $\f{AB}{BC}=\f{3}{5}$: $AB=3x$, $BC=5x$, $AC=4x=8$, $x=2$, $BC=10$.
? Tam giác $ABC$ vuông tại $A$, $AB=1$, $AC=3$. Trên $AC$ lấy $D$, $E$ sao cho $AD=DE=EC=1$. Tổng $∠AEB+∠ACB$ bằng
> 45° | 60° | 30° | 90°
= $DB=\sqrt{2}$; $\f{DE}{DB}=\f{1}{\sqrt{2}}=\f{\sqrt{2}}{2}=\f{DB}{DC}$, góc $BDE$ chung nên $△DEB∽△DBC$, $∠DEB=∠DBC$. Vậy $∠AEB+∠ACB=∠DBC+∠DCB=∠ADB=45°$.
? Tam giác $ABC$ vuông tại $A$, đường cao $AH$, kẻ $HD ⊥ AB$, $HE ⊥ AC$. Biết $BH=4$, $CH=9$. Diện tích tứ giác $ADHE$ gần nhất với
> $16,6$ | $18$ | $36$ | $19,5$
= $AH=6$, $BC=13$, $AB^2=52$, $AC^2=117$. $AD=\f{36}{AB}$, $AE=\f{36}{AC}$. Diện tích $\f{36*36}{AB*AC}=\f{1296}{78}≈16,6$.
?? Cho tam giác $ABC$ nhọn có các đường cao $AD$, $BE$, $CF$ cắt nhau tại $H$.
+ $△AEF∽△ABC$. :: $\f{AE}{AB}=\f{AF}{AC}$ và góc $A$ chung.
+ $BD*DC=DH*DA$. :: $△BDH∽△ADC$ nên $\f{BD}{AD}=\f{DH}{DC}$.
- $∠AEF=∠ACB$. :: $∠AEF=∠ABC$ vì $E$ tương ứng với $B$.
+ $\f{HD}{AD}+\f{HE}{BE}+\f{HF}{CF}=1$. :: Mỗi tỉ số là tỉ số diện tích của các tam giác $HBC$, $HCA$, $HAB$ với tam giác $ABC$.
?? Cho tam giác $ABC$ vuông tại $A$, $AB<AC$, trung tuyến $AM$, đường cao $AH$, $BC=10$, $AH=4,8$.
+ $AM=5$. :: Trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền.
+ $HM=1,4$. :: $HM^2=25-23,04=1,96$.
+ $AB=6$. :: $BH=5-1,4=3,6$; $AB^2=3,6*10=36$.
- Diện tích tam giác $AHM$ bằng 6,72. :: $\f{1}{2}*4,8*1,4=3,36$.
?= Tam giác $ABC$ vuông tại $A$, $AB=6$, $AC=12$. Hình vuông $AMNP$ có $M$ thuộc $AB$, $N$ thuộc $BC$, $P$ thuộc $AC$. Tính cạnh hình vuông. :: 4
= $△MBN∽△ABC$: $\f{6-x}{6}=\f{x}{12}$, $72-12x=6x$, $x=4$.
?= Hình chữ nhật $ABCD$ có $AB=16$, $BC=12$. Đường trung trực của $AC$ cắt $AB$ tại $M$, cắt $CD$ tại $N$. Tính $MN$. :: 15
= $AC=20$, $O$ là trung điểm của $AC$, $AO=10$. $△AOM∽△ABC$: $\f{OM}{BC}=\f{AO}{AB}$, $OM=\f{12*10}{16}=7,5$, $MN=15$.
?= Tam giác $ABC$ vuông tại $A$, đường cao $AH$. Chu vi các tam giác $HBA$ và $HAC$ lần lượt là 30 cm và 40 cm. Tính chu vi tam giác $ABC$. :: 50 :: cm
= $\f{AB}{AC}=\f{30}{40}=\f{3}{4}$ nên $AB:AC:BC=3:4:5$. $△HBA∽△ABC$ theo tỉ số $\f{AB}{BC}=\f{3}{5}$, chu vi $ABC$ là $30:\f{3}{5}=50$ cm.
?! Cho hình chữ nhật $ABCD$, $AB=8$ cm, $BC=6$ cm. Kẻ $AH ⊥ BD$ tại $H$, tia $AH$ cắt $DC$ tại $K$.<br>a) Chứng minh $△AHB∽△BCD$.<br>b) Tính $AH$, $DH$.<br>c) Chứng minh $AH^2=HD*HB$ và tính $DK$.
= a) Hai tam giác vuông $AHB$ và $BCD$ có $∠ABH=∠BDC$ (so le trong) nên đồng dạng.<br>b) $BD=10$ cm, $AH=\f{8*6}{10}=4,8$ (cm), $DH=\sqrt{36-23,04}=3,6$ (cm).<br>c) $△HAD∽△HBA$ (cùng phụ) nên $AH^2=HD*HB$. $△HDK∽△HBA$ ($DK // AB$): $\f{DK}{AB}=\f{HD}{HB}=\f{3,6}{6,4}$, $DK=8*\f{3,6}{6,4}=4,5$ (cm).
?! Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Gọi $D$, $E$ là hình chiếu của $H$ trên $AB$, $AC$.<br>a) Chứng minh $AD*AB=AE*AC$.<br>b) Gọi $M$ là trung điểm của $BC$. Chứng minh $AM ⊥ DE$.
= a) $△ADH∽△AHB$ nên $AH^2=AD*AB$; $△AEH∽△AHC$ nên $AH^2=AE*AC$. Vậy $AD*AB=AE*AC$.<br>b) Từ a) $△ADE∽△ACB$ (góc $A$ vuông chung, $\f{AD}{AC}=\f{AE}{AB}$) nên $∠ADE=∠C$. $MA=MB$ nên $∠MAB=∠B$. Do đó $∠ADE+∠MAB=∠C+∠B=90°$, suy ra $AM ⊥ DE$.
?! Cho hình vuông $ABCD$ cạnh 6 cm, $E$ thuộc $AB$ với $AE=2$ cm. Đường thẳng $DE$ cắt đường thẳng $CB$ tại $K$.<br>a) Chứng minh $△ADE∽△BKE$ và tính $BK$.<br>b) Kẻ $CH ⊥ DE$ tại $H$. Chứng minh $△ADE∽△HCD$ và tính tỉ số diện tích hai tam giác đó.
= a) Hai tam giác vuông $ADE$ và $BKE$ có $∠AED=∠BEK$ (đối đỉnh) nên đồng dạng. $\f{BK}{AD}=\f{BE}{AE}=\f{4}{2}=2$, $BK=12$ (cm).<br>b) $∠AED=∠HDC$ (so le trong), $∠A=∠H=90°$ nên $△ADE∽△HCD$. Tỉ số đồng dạng $\f{DE}{CD}$ với $DE^2=36+4=40$, $CD^2=36$. Tỉ số diện tích: $\f{40}{36}=\f{10}{9}$.
?! Cho tam giác $ABC$ nhọn, đường cao $AD$, trực tâm $H$. Biết $H$ là trung điểm của $AD$.<br>a) Chứng minh $AD^2=2BD*CD$.<br>b) Nếu $BD=4$ cm, $CD=8$ cm, tính diện tích tam giác $ABC$.
= a) $∠HBD=∠CAD$ (cùng phụ với góc $C$) nên $△BDH∽△ADC$, $\f{BD}{AD}=\f{DH}{DC}$, $DH*AD=BD*CD$. Vì $DH=\f{1}{2}AD$ nên $AD^2=2BD*CD$.<br>b) $AD^2=2*4*8=64$, $AD=8$ cm. Diện tích $\f{1}{2}*12*8=48$ (cm²).
""")
