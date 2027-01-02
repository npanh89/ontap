from t8 import doc
KEY, PHIEU, BAI_TAP = doc(11, r"""
== I. Hình thành kiến thức
# c ht Hoạt động 1. Hình thang
Hình thang là tứ giác có hai cạnh đối song song. Hình thang $ABCD$ có $AB // CD$.@hinh("A 1 2.4;B 3.4 2.4;C 5 0;D 0 0;H 1 0","ABCDA",dut="AH",vuong="AHC",vt="H:b")@
- a) Hai đáy :: [[AB và CD|AD và BC|AC và BD]]
- b) Hai cạnh bên :: [[AD và BC|AB và CD|AH và CD]]
- c) Đường cao :: [[AH|AD|BC]]
- d) $∠A+∠D$ bằng :: [[180°|90°|360°]]
! Hai góc kề một cạnh bên của hình thang bù nhau. Hình thang có một góc vuông là <b>hình thang vuông</b>.
# c htc Hoạt động 2. Hình thang cân
Hình thang cân là hình thang có hai góc kề một đáy bằng nhau. Hình thang cân $ABCD$ ($AB // CD$) có $∠D=65°$.@hinh("A 1.1 2.4;B 3.9 2.4;C 5 0;D 0 0","ABCDA",dut="AC BD",goc="CDA;BCD",bang="AD BC")@
| a) $∠C=$ [[65°|115°|90°]]; $∠A=$ [[115°|65°|125°]]; $∠B=$ [[115°|65°|100°]].
| b) Hai cạnh bên $AD$ và $BC$ [[bằng nhau|song song|vuông góc]].
| c) Hai đường chéo $AC$ và $BD$ [[bằng nhau|vuông góc|song song]].
! Trong hình thang cân: hai cạnh bên bằng nhau, hai đường chéo bằng nhau.
# c dh Hoạt động 3. Dấu hiệu nhận biết
Hình nào chắc chắn là hình thang cân?
- a) Hình thang có hai góc kề một đáy bằng nhau :: [[Là hình thang cân|Chưa chắc]]
- b) Hình thang có hai đường chéo bằng nhau :: [[Là hình thang cân|Chưa chắc]]
- c) Hình thang có hai cạnh bên bằng nhau :: [[Chưa chắc|Là hình thang cân]]
- d) Tứ giác có hai đường chéo bằng nhau :: [[Chưa chắc|Là hình thang cân]]
! Ở câu c, hình bình hành cũng có hai cạnh bên bằng nhau nhưng nói chung không là hình thang cân.
== II. Luyện tập
# c b1 Bài 1. Tính góc
Hình thang $ABCD$ có $AB // CD$.
- a) $∠A=120°$, $∠D$ bằng :: [[60°|120°|80°]]
- b) $∠B=100°$, $∠C$ bằng :: [[80°|100°|60°]]
- c) Hình thang cân có $∠A=130°$, $∠C$ bằng :: [[50°|130°|60°]]
- d) Hình thang vuông tại $A$ và $D$, $∠B=110°$, $∠C$ bằng :: [[70°|110°|90°]]
# v b2 Bài 2. Chứng minh hình thang cân
Cho tam giác $ABC$ cân tại $A$. Trên $AB$, $AC$ lấy $D$, $E$ sao cho $AD=AE$. Chứng minh $BDEC$ là hình thang cân.
> Tam giác $ADE$ cân tại $A$ nên $∠ADE=\f{180°-∠A}{2}$. Tam giác $ABC$ cân tại $A$ nên $∠ABC=\f{180°-∠A}{2}$.<br>Suy ra $∠ADE=∠ABC$ (đồng vị) nên $DE // BC$, $BDEC$ là hình thang.<br>Lại có $∠B=∠C$ nên $BDEC$ là hình thang cân.
# v b3 Bài 3. Tính độ dài
Hình thang cân $ABCD$ ($AB // CD$, $AB<CD$) có $AB=6$ cm, $CD=14$ cm. Kẻ $AH$, $BK$ vuông góc với $CD$. Tính $DH$ và $HC$.
> $△AHD=△BKC$ (cạnh huyền, góc nhọn) nên $DH=KC$. $HK=AB=6$ cm.<br>$DH=\f{14-6}{2}=4$ (cm), $HC=14-4=10$ (cm).
== III. Vận dụng
# v vd Bài 4. Mặt bàn ghép
Một mặt bàn hình thang cân có ba cạnh bằng nhau (đáy nhỏ và hai cạnh bên), góc kề đáy lớn bằng 60°. Ghép hai bàn như vậy theo đáy lớn được mặt bàn hình gì? Mỗi góc của nó bằng bao nhiêu?
> Góc kề đáy nhỏ bằng $180°-60°=120°$.<br>Ghép hai hình theo đáy lớn, ở hai đầu đáy lớn có góc $60°+60°=120°$.<br>Hình tạo thành có 6 cạnh bằng nhau, 6 góc đều bằng 120°, là hình lục giác đều.
""", r"""
== cb 40
? Hình thang là tứ giác có
> hai cạnh đối song song | hai cạnh kề bằng nhau | bốn góc bằng nhau | hai đường chéo bằng nhau
= Theo định nghĩa: hai cạnh đối song song.
? Hình thang $ABCD$ ($AB // CD$) có $∠A=105°$. Số đo góc $D$ là
> 75° | 105° | 85° | 95°
= $∠A+∠D=180°$ nên $∠D=75°$.
? Hình thang cân là hình thang có
> hai góc kề một đáy bằng nhau | hai đáy bằng nhau | hai góc đối bằng nhau | một góc vuông
= Theo định nghĩa: hai góc kề một đáy bằng nhau.
? Hình thang cân $ABCD$ ($AB // CD$) có $∠C=70°$. Số đo góc $A$ là
> 110° | 70° | 90° | 20°
= $∠D=∠C=70°$; $∠A=180°-70°=110°$.
? Hình thang cân $MNPQ$ ($MN // PQ$) có $MP=9$ cm. Độ dài $NQ$ là
> 9 cm | 4,5 cm | 18 cm | chưa tính được
= Hai đường chéo bằng nhau nên $NQ=MP=9$ cm.
? Hình thang cân $ABCD$ ($AB // CD$) có $AD=5$ cm thì
> $BC=5$ cm | $AB=5$ cm | $CD=5$ cm | $AC=5$ cm
= Hai cạnh bên bằng nhau nên $BC=5$ cm.
? Hình thang vuông là hình thang có
> một góc vuông | hai đường chéo vuông góc | hai cạnh bên vuông góc | hai cạnh bên bằng nhau
= Theo định nghĩa: có một góc vuông.
? Hình thang có thêm điều kiện nào thì là hình thang cân?
> Hai đường chéo bằng nhau | Hai cạnh bên bằng nhau | Hai đáy bằng nhau | Một góc vuông
= Dấu hiệu nhận biết: hai đường chéo bằng nhau.
? Diện tích hình thang có hai đáy 5 cm, 9 cm và chiều cao 4 cm là
> 28 cm² | 56 cm² | 14 cm² | 180 cm²
= $\f{(5+9)*4}{2}=28$ (cm²).
? Tứ giác $ABCD$ có $∠A=100°$, $∠D=80°$. Khẳng định nào đúng?
> $AB // CD$ | $AD // BC$ | $AB=CD$ | $AC=BD$
= Hai góc trong cùng phía $∠A+∠D=180°$ nên $AB // CD$.
? Trong hình thang cân, khẳng định nào <b>sai</b>?
> Hai góc đối bằng nhau | Hai cạnh bên bằng nhau | Hai đường chéo bằng nhau | Hai góc kề một đáy bằng nhau
= Hai góc đối của hình thang cân bù nhau, nói chung không bằng nhau.
? Hình thang cân có chu vi 30 cm, hai đáy 7 cm và 11 cm. Mỗi cạnh bên dài
> 6 cm | 12 cm | 9 cm | 5 cm
= $(30-7-11):2=6$ (cm).
? Số đo góc $B$ trong hình là ($AB // CD$)@hinh("A 1.2 2.4;B 3.8 2.4;C 5 0;D 0 0","ABCDA",goc="CDA:63°;ABC:?",bang="AD BC",w=220)@ biết $ABCD$ là hình thang cân
> 117° | 63° | 127° | 107°
= $∠C=∠D=63°$, $∠B=180°-63°=117°$.
? Hình thang có hai góc đối bằng 90° và 90° (khác hai góc kề một cạnh bên) thì
> là hình chữ nhật | là hình thang cân có hai đáy khác nhau | không tồn tại | là hình thang có hai góc tù
= $∠A=∠C=90°$, $∠D=180°-∠A=90°$, $∠B=90°$: là hình chữ nhật.
?? Hình thang $ABCD$ ($AB // CD$) có $∠A=3∠D$, $∠B=∠C$.
+ $∠D=45°$. :: $4∠D=180°$.
+ $∠A=135°$. :: $3*45°$.
- $∠B=45°$. :: $∠B+∠C=180°$ nên $∠B=90°$.
- $ABCD$ là hình thang cân. :: $∠C=90°$ khác $∠D=45°$.
?? Mỗi khẳng định sau đúng hay sai?
+ Hình thang cân có hai góc kề đáy lớn bằng nhau. :: Theo định nghĩa.
- Hình thang có hai cạnh bên bằng nhau luôn là hình thang cân. :: Hình bình hành là phản ví dụ.
+ Hai góc đối của hình thang cân bù nhau. :: $∠A+∠C=∠A+∠D=180°$.
- Hình thang vuông có đúng một góc vuông. :: Có ít nhất hai góc vuông.
?= Hình thang $ABCD$ ($AB // CD$) có $∠B=2∠C$. Tính $∠C$ (độ). :: 60
= $3∠C=180°$ nên $∠C=60°$.
?= Hình thang cân $ABCD$ ($AB // CD$) có $AB=8$, $CD=20$, đường cao $AH$. Tính $DH$. :: 6
= $DH=\f{20-8}{2}=6$.
?= Hình thang có diện tích 45 cm², hai đáy 6 cm và 9 cm. Tính chiều cao. :: 6 :: cm
= $h=\f{2*45}{6+9}=6$ (cm).
?= Hình thang cân có hai góc kề đáy lớn có tổng 110°. Tính mỗi góc kề đáy nhỏ (độ). :: 125
= Góc kề đáy lớn $55°$; góc kề đáy nhỏ $180°-55°=125°$.
?! Hình thang $ABCD$ ($AB // CD$) có $∠A-∠D=40°$, $∠B=2∠C$. Tính các góc của hình thang.
= $∠A+∠D=180°$, $∠A-∠D=40°$ nên $∠A=110°$, $∠D=70°$.<br>$∠B+∠C=180°$, $∠B=2∠C$ nên $∠C=60°$, $∠B=120°$.
?! Cho hình thang cân $ABCD$ ($AB // CD$), hai đường chéo cắt nhau tại $O$. Chứng minh $OA=OB$, $OC=OD$.@hinh("A 1.1 2.4;B 3.9 2.4;C 5 0;D 0 0;O 2.5 1.54","ABCDA AC BD",vt="O:t",bang="AD BC")@
= $△ABD=△BAC$ (c.c.c: $AB$ chung, $AD=BC$, $BD=AC$) nên $∠ABD=∠BAC$.<br>Tam giác $OAB$ cân tại $O$, $OA=OB$. Vì $AC=BD$ nên $OC=AC-OA=BD-OB=OD$.
?! Cho tam giác $ABC$ cân tại $A$, hai đường phân giác $BD$, $CE$ ($D$ thuộc $AC$, $E$ thuộc $AB$). Chứng minh $BEDC$ là hình thang cân.
= $△ABD=△ACE$ (góc $A$ chung, $AB=AC$, $∠ABD=∠ACE$) nên $AD=AE$.<br>Tam giác $ADE$ cân tại $A$ nên $∠AED=∠ABC=\f{180°-∠A}{2}$, suy ra $ED // BC$.<br>Hình thang $BEDC$ có $∠B=∠C$ nên là hình thang cân.
== lt 45
? Hình thang cân $ABCD$ ($AB // CD$) có $AB=AD$, $∠D=60°$, $CD=10$ cm. Nếu $AB=5$ cm thì chu vi hình thang là
> 25 cm | 20 cm | 30 cm | 35 cm
= $AD=BC=AB=5$ cm; chu vi $5*3+10=25$ (cm).
? Hình thang cân $ABCD$ ($AB // CD$) có $AB=AD$. Khi đó tia $DB$ là
> tia phân giác của góc $D$ | đường cao | đường trung trực của $AC$ | tia phân giác của góc $B$
= $∠ABD=∠ADB$ (tam giác cân), $∠ABD=∠BDC$ (so le trong) nên $DB$ là tia phân giác của góc $D$.
? Hình thang $ABCD$ ($AB // CD$) có $AC=BD$, $∠ADC=68°$. Số đo góc $ABC$ là
> 112° | 68° | 122° | 102°
= Hình thang cân nên $∠BCD=68°$, $∠ABC=112°$.
? Tam giác $ABC$ cân tại $A$, $∠A=40°$, $DE // BC$ ($D$ thuộc $AB$, $E$ thuộc $AC$). Số đo góc $BDE$ là
> 110° | 70° | 140° | 100°
= $∠B=70°$; $BDEC$ là hình thang cân nên $∠BDE=180°-70°=110°$.
? Hình thang cân có đáy lớn bằng tổng hai cạnh bên, đáy nhỏ bằng cạnh bên. Góc kề đáy lớn bằng
> 60° | 45° | 30° | 75°
= Ghép thành ba tam giác đều cạnh bằng cạnh bên nên góc kề đáy lớn là 60°.
? Hình thang $ABCD$ ($AB // CD$) có $AB=AD$, $∠BDC=30°$. Số đo góc $A$ là
> 120° | 60° | 150° | 100°
= $∠ABD=30°$ (so le trong), $∠ADB=30°$ nên $∠A=120°$.
? Hình thang cân $ABCD$ có đáy lớn $CD=a$, đáy nhỏ $AB=b$, đường cao $AH$. Độ dài $HC$ là
> $\f{a+b}{2}$ | $\f{a-b}{2}$ | $a-b$ | $\f{a}{2}$
= $DH=\f{a-b}{2}$ nên $HC=a-\f{a-b}{2}=\f{a+b}{2}$.
? Hình thang vuông $ABCD$ ($∠A=∠D=90°$) có $AB=AD=3$ cm, $CD=6$ cm. Số đo góc $C$ là
> 45° | 60° | 30° | 50°
= Kẻ $BH ⊥ CD$: $BH=3$, $HC=3$ nên tam giác $BHC$ vuông cân, $∠C=45°$.
? Hai tia phân giác của hai góc kề một cạnh bên của hình thang
> vuông góc với nhau | song song với nhau | trùng nhau | tạo với nhau góc 60°
= Nửa tổng hai góc là $180°:2=90°$ nên hai tia vuông góc với nhau.
? Hình thang cân có đường chéo vuông góc với cạnh bên, góc kề đáy lớn bằng 60°. Đáy lớn dài 12 cm thì cạnh bên dài
> 6 cm | 8 cm | 4 cm | 12 cm
= Tam giác vuông có góc 30° đối diện cạnh bên, cạnh bên bằng nửa đáy lớn: $12:2=6$ cm.
?? Cho hình thang cân $ABCD$ ($AB // CD$, $AB<CD$), $AD$ cắt $BC$ tại $E$.
+ Tam giác $ECD$ cân tại $E$. :: $∠C=∠D$.
+ $EA=EB$. :: Tam giác $EAB$ có hai góc ở đáy bằng nhau.
- $EA=AD$. :: Chỉ đúng khi $AB=\f{1}{2}CD$.
+ Đường thẳng nối $E$ với giao điểm $O$ hai đường chéo là trung trực của $AB$. :: $EA=EB$, $OA=OB$.
?? Hình thang $ABCD$ ($AB // CD$), hai tia phân giác của góc $A$ và $D$ cắt nhau tại $I$ thuộc $BC$.
+ $∠AID=90°$. :: Hai góc kề cạnh bên bù nhau.
- Tam giác $AID$ cân tại $I$. :: Tam giác vuông tại $I$, không nhất thiết cân.
+ $I$ cách đều $AB$, $AD$, $CD$. :: $I$ thuộc hai tia phân giác.
- $AD=2AB$. :: Kết quả đúng là $AD=AB+CD$.
?= Hình thang cân có chu vi 46 cm, cạnh bên 10 cm, đáy lớn hơn đáy nhỏ 6 cm. Tính đáy lớn. :: 16 :: cm
= Tổng hai đáy $46-20=26$; đáy lớn $(26+6):2=16$ (cm).
?= Hình thang $ABCD$ ($AB // CD$) có $∠A:∠B:∠C:∠D$ với $∠A=5x$, $∠D=4x$, $∠B=7y$, $∠C=2y$. Tính $∠A$ (độ). :: 100
= $9x=180°$, $x=20°$, $∠A=100°$.
?= Hình thang cân $ABCD$ ($AB // CD$) có $∠D=60°$, $AB=4$ cm, $CD=10$ cm. Tính cạnh bên $AD$. :: 6 :: cm
= $DH=3$ cm; tam giác $AHD$ vuông có $∠DAH=30°$ nên $AD=2DH=6$ (cm).
?= Hình thang $ABCD$ có hai đáy $AB=5$, $CD=11$, diện tích 64. Tính diện tích tam giác $ABC$. :: 20
= Chiều cao $\f{2*64}{16}=8$; diện tích $\f{1}{2}*5*8=20$.
?! Cho hình thang $ABCD$ ($AB // CD$) có $AC=BD$. Qua $B$ kẻ đường thẳng song song với $AC$, cắt đường thẳng $DC$ tại $E$.<br>a) Chứng minh tam giác $BDE$ cân.<br>b) Chứng minh $ABCD$ là hình thang cân.
= a) $△ABC=△ECB$ (g.c.g) nên $AC=BE$. Mà $AC=BD$ nên $BD=BE$, tam giác $BDE$ cân tại $B$.<br>b) $∠BDC=∠E=∠ACD$ (đồng vị). $△ACD=△BDC$ (c.g.c) nên $∠ADC=∠BCD$. Vậy $ABCD$ là hình thang cân.
?! Cho tam giác đều $ABC$, điểm $M$ nằm trong tam giác. Qua $M$ kẻ các đường thẳng song song với $BC$, $CA$, $AB$ cắt $AB$ tại $D$, cắt $BC$ tại $E$, cắt $AC$ tại $F$ (tương ứng).<br>a) Chứng minh $BDME$ là hình thang cân.<br>b) Chứng minh $DE=MB$.
= a) $MD // BE$ nên $BDME$ là hình thang. $ME // AC$ nên $∠MEB=∠C=60°=∠B$. Vậy $BDME$ là hình thang cân.<br>b) Hai đường chéo của hình thang cân bằng nhau nên $DE=MB$.
?! Một con đê có mặt cắt ngang hình thang cân, mặt đê rộng 6 m, chân đê rộng 30 m, cao 5 m.<br>a) Tính diện tích mặt cắt.<br>b) Tính thể tích đất đắp 200 m đê.
= a) $\f{(6+30)*5}{2}=90$ (m²).<br>b) $90*200=18000$ (m³).
== nc 45
? Hình thang cân $ABCD$ ($AB // CD$) có $AC ⊥ BD$, chiều cao 8 cm. Tổng hai đáy bằng
> 16 cm | 8 cm | 24 cm | 32 cm
= Các tam giác $OAB$, $OCD$ vuông cân nên chiều cao bằng nửa tổng hai đáy: tổng là $8*2=16$ cm.
? Hình thang $ABCD$ ($AB // CD$) có $AD+BC=CD-AB$ thì
> không tồn tại | là hình thang cân | là hình thang vuông | là hình chữ nhật
= Kẻ $AE // BC$ ($E$ thuộc $CD$), tam giác $ADE$ có $DE=CD-AB$ và $AD+AE>DE$ nên $AD+BC>CD-AB$: không tồn tại.
? Tứ giác $ABCD$ có $AB=BC=CD$, $∠B=∠C=108°$. Số đo góc $A$ là
> 72° | 108° | 90° | 62°
= $ABCD$ là hình thang cân đáy $BC$, $AD$ nên $∠A=180°-108°=72°$.
? Hình thang cân có ba cạnh bằng nhau và một đường chéo bằng đáy lớn. Góc kề đáy lớn bằng
> 72° | 60° | 54° | 75°
= Gọi góc giữa đường chéo và đáy lớn là $x$, góc kề đáy lớn bằng $2x$. Tam giác tạo bởi đường chéo, đáy lớn, cạnh bên cân: $x+2x+2x=180°$, $x=36°$, góc kề đáy lớn $72°$.
? Hình thang $ABCD$ ($AB // CD$) có $∠C+∠D=90°$. Gọi $E$ là giao điểm của $AD$ và $BC$. Tam giác $ECD$ là
> tam giác vuông tại $E$ | tam giác cân tại $E$ | tam giác đều | tam giác tù
= $∠E=180°-90°=90°$ nên tam giác vuông tại $E$.
? Hình thang cân $ABCD$ ($AB // CD$) có $E$, $F$ là trung điểm của hai đáy. Số trục đối xứng của hình thang cân (không là hình chữ nhật) là
> 1 | 2 | 0 | 4
= Chỉ có đường thẳng $EF$ đi qua trung điểm hai đáy: 1 trục.
? Hình thang $ABCD$ ($AB // CD$) có $AB=3$, $CD=8$, $∠C=40°$, $∠D=70°$. Độ dài $BC$ là
> 5 | 3 | 8 | 11
= Kẻ $AE // BC$, $E$ thuộc $CD$: $DE=5$, $∠AED=40°$, $∠D=70°$ nên $∠DAE=70°$, $AE=DE=5=BC$.
? Hình thang vuông $ABCD$ ($∠A=∠D=90°$) có $BC=CD=2AB$. Số đo góc $ABC$ là
> 120° | 60° | 135° | 150°
= Kẻ $BH ⊥ CD$: $HC=CD-AB=\f{1}{2}BC$ nên $∠HBC=30°$, $∠ABC=120°$.
?? Cho tam giác $ABC$ đều cạnh 6 cm. $D$ thuộc $AB$, $E$ thuộc $AC$, $DE // BC$.
+ $BDEC$ là hình thang cân. :: $DE // BC$, $∠B=∠C$.
+ Nếu $AD=2$ cm thì chu vi $BDEC$ là 16 cm. :: $DE=2$; $4+2+4+6=16$.
- Chu vi $BDEC$ không phụ thuộc vị trí $D$. :: Bằng $18-AD$.
+ Khi $D$ là trung điểm của $AB$, $BE ⊥ AC$. :: $E$ là trung điểm của $AC$, tam giác $ABC$ đều.
?? Cho hình thang cân $ABCD$ ($AB // CD$) có $∠D=60°$, $BD$ là tia phân giác của góc $D$, chu vi 20 cm.
+ $AB=AD$. :: $∠ABD=∠BDC=∠ADB$.
+ $BD ⊥ BC$. :: $∠BDC=30°$, $∠C=60°$.
+ $CD=8$ cm. :: $CD=2BC$; $5BC=20$, $BC=4$.
- $AB=5$ cm. :: $AB=4$ cm.
?= Hình thang $ABCD$ ($AB // CD$) có các tia phân giác của góc $C$ và $D$ cắt nhau tại một điểm $E$ thuộc $AB$. Biết $AD=7$, $BC=9$. Tính $AB$. :: 16
= $∠AED=∠EDC=∠ADE$ nên $AE=AD=7$; tương tự $BE=BC=9$. $AB=16$.
?= Hình thang cân có góc kề đáy lớn 45°, chiều cao 5 cm, đáy nhỏ 7 cm. Tính diện tích. :: 60 :: cm²
= Hình chiếu mỗi cạnh bên dài 5 cm, đáy lớn $7+5*2=17$ cm. Diện tích $\f{(7+17)*5}{2}=60$ (cm²).
?= Hình thang $ABCD$ ($AB // CD$) có $∠D=50°$, $∠C=80°$, $AB=4$, $BC=6$. Tính $CD$. :: 10
= Kẻ $AE // BC$ ($E$ thuộc $CD$): $∠AED=80°$, $∠D=50°$ nên $∠DAE=50°$, $DE=AE=6$. $CD=DE+EC=6+4=10$.
?! Cho hình thang $ABCD$ ($AB // CD$), $E$ là trung điểm của $BC$, $∠AED=90°$. Chứng minh $AD=AB+CD$ và $DE$ là tia phân giác của góc $D$.
= Gọi $F$ là giao điểm của $AE$ và $DC$. $△ABE=△FCE$ (g.c.g) nên $AB=CF$, $AE=EF$.<br>Tam giác $ADF$ có $DE$ vừa là đường cao vừa là trung tuyến nên cân tại $D$: $AD=DF=DC+CF=DC+AB$, và $DE$ là tia phân giác của góc $D$.
?! Chứng minh hình thang có hai đáy không bằng nhau và hai cạnh bên bằng nhau là hình thang cân.
= Giả sử $AB // CD$, $AB<CD$, $AD=BC$. Kẻ $AE // BC$ ($E$ thuộc $CD$).<br>$△ABC=△CEA$ (g.c.g) nên $AE=BC=AD$, tam giác $ADE$ cân tại $A$, $∠D=∠AED$.<br>Mà $∠AED=∠C$ (đồng vị) nên $∠D=∠C$. Vậy $ABCD$ là hình thang cân.
?! Cho tam giác $ABC$ cân tại $A$. Trên tia đối của tia $AB$ lấy $D$, trên tia đối của tia $AC$ lấy $E$ sao cho $AD=AE$.<br>a) Chứng minh $DEBC$ là hình thang cân ($DE // BC$).<br>b) Cần thêm điều kiện gì của $∠BAC$ để $BD ⊥ CE$?
= a) Tam giác $ADE$ cân tại $A$, $∠DAE=∠BAC$ (đối đỉnh) nên $∠ADE=∠ABC$, hai góc so le trong, suy ra $DE // BC$.<br>$BD=AB+AD=AC+AE=CE$, hình thang có hai đường chéo bằng nhau nên là hình thang cân.<br>b) $BD$ và $CE$ cắt nhau tại $A$ nên $BD ⊥ CE$ khi $∠BAC=90°$.
?! Cho hình thang cân $ABCD$ ($AB // CD$, $AB<CD$). Chứng minh $AC>\f{AB+CD}{2}$.
= Kẻ $AH ⊥ CD$. $DH=\f{CD-AB}{2}$ nên $HC=CD-DH=\f{AB+CD}{2}$.<br>Tam giác $AHC$ vuông tại $H$ có cạnh huyền $AC$ là cạnh lớn nhất nên $AC>HC=\f{AB+CD}{2}$.
""")
