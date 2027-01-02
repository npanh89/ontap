from t8 import doc
KEY, PHIEU, BAI_TAP = doc(35, r"""
== I. Hình thành kiến thức
# c dl Hoạt động 1. Định lí Pythagore
Tam giác $ABC$ vuông tại $A$ có $AB=3$ cm, $AC=4$ cm. Em vẽ hình ra giấy, đo $BC$ rồi điền.@hinh("A 0 0;B 0 3;C 4 0","ABCA",vuong="BAC",ghi="AB:3 cm;AC:4 cm;BC:?")@
| a) Đo được $BC=$ [[5|6|7]] cm.
| b) $AB^2+AC^2=9+16=$ [[25|49|12]]; $BC^2=$ [[25|10|36]].
| c) Ta thấy $BC^2$ [[bằng|lớn hơn|nhỏ hơn]] $AB^2+AC^2$.
! Định lí Pythagore: trong một tam giác vuông, bình phương của cạnh huyền bằng tổng các bình phương của hai cạnh góc vuông.
# c td Hoạt động 2. Tính độ dài cạnh
Chọn kết quả đúng ($BC$ là cạnh huyền của tam giác $ABC$ vuông tại $A$).
- a) $AB=6$, $AC=8$ thì $BC$ bằng :: [[10|14|100]]
- b) $BC=13$, $AB=5$ thì $AC$ bằng :: [[12|8|√194]]
- c) $AB=1$, $AC=2$ thì $BC$ bằng :: [[√5|3|5]]
- d) $BC=7$, $AC=4$ thì $AB$ bằng :: [[√33|3|√65]]
! Tìm cạnh huyền thì cộng hai bình phương, tìm cạnh góc vuông thì lấy bình phương cạnh huyền trừ bình phương cạnh kia, sau đó lấy căn bậc hai.
! Khi cần tính đường cao $AH$ ứng với cạnh huyền, viết diện tích tam giác theo hai cách: $\f{1}{2}AB*AC=\f{1}{2}BC*AH$, suy ra $AB*AC=BC*AH$.
# c dd Hoạt động 3. Định lí Pythagore đảo
Nếu một tam giác có bình phương của một cạnh bằng tổng các bình phương của hai cạnh kia thì tam giác đó là tam giác vuông. Tam giác có ba cạnh sau có vuông không?
- a) 9 cm, 12 cm, 15 cm :: [[Vuông|Không vuông]]
- b) 4 cm, 5 cm, 6 cm :: [[Không vuông|Vuông]]
- c) 8 cm, 15 cm, 17 cm :: [[Vuông|Không vuông]]
- d) 1 cm, 1 cm, √2 cm :: [[Vuông|Không vuông]]
! Luôn lấy bình phương cạnh <b>lớn nhất</b> so với tổng bình phương hai cạnh còn lại.
# c xi Hoạt động 4. Đường vuông góc và đường xiên
$AH ⊥ d$, $B$ và $C$ thuộc $d$.@hinh("A 2 3;H 2 0;B 0 0;C 5 0","AB AC AH BC",vuong="AHC",vt="H:b")@
| a) $AB^2=AH^2+$ [[HB²|HC²|BC²]] nên $AB$ [[lớn hơn|nhỏ hơn|bằng]] $AH$.
| b) Nếu $HC>HB$ thì $AC$ [[lớn hơn|nhỏ hơn|bằng]] $AB$.
! Trong các đường xiên và đường vuông góc kẻ từ một điểm đến cùng một đường thẳng: đường vuông góc ngắn nhất; đường xiên nào có hình chiếu lớn hơn thì lớn hơn.
== II. Luyện tập
# c b1 Bài 1. Tính nhanh
Chọn đáp số đúng.
- a) Hai cạnh góc vuông 9 cm và 12 cm, cạnh huyền :: [[15 cm|21 cm|225 cm]]
- b) Cạnh huyền 25 cm, một cạnh góc vuông 24 cm, cạnh còn lại :: [[7 cm|1 cm|49 cm]]
- c) Đường chéo hình vuông cạnh 5 cm :: [[5√2 cm|10 cm|25 cm]]
- d) Đường chéo hình chữ nhật 12 cm và 5 cm :: [[13 cm|17 cm|√119 cm]]
# v b2 Bài 2. Chiều cao tam giác cân
Cho tam giác $ABC$ cân tại $A$ có $AB=AC=13$ cm, $BC=10$ cm. Tính đường cao $AH$ và diện tích tam giác.
> $AH$ là đường cao nên cũng là trung tuyến: $BH=5$ cm.<br>Tam giác $ABH$ vuông tại $H$: $AH^2=13^2-5^2=169-25=144$, $AH=12$ (cm).<br>Diện tích: $\f{1}{2}*10*12=60$ (cm²).
# v b3 Bài 3. Tìm chỗ sai
Tam giác có ba cạnh 7 cm, 25 cm, 24 cm. Bạn Sơn tính $7^2+25^2=674$, khác $24^2=576$ nên kết luận tam giác không vuông. Sơn sai ở đâu?
> Sơn chưa so với cạnh lớn nhất. Cạnh lớn nhất là 25 cm: $25^2=625$; $7^2+24^2=49+576=625$.<br>Hai kết quả bằng nhau nên tam giác vuông, góc vuông đối diện với cạnh 25 cm.
== III. Vận dụng
# v vd Bài 4. Chiếc thang cứu hỏa
Một chiếc thang dài 6,5 m dựa vào tường, chân thang cách tường 2,5 m.<br>a) Thang chạm tường ở độ cao bao nhiêu?<br>b) Nếu kéo chân thang ra xa tường thêm 1,4 m thì đầu thang tụt xuống bao nhiêu mét?
> a) Độ cao $h$: $h^2=6,5^2-2,5^2=42,25-6,25=36$, $h=6$ (m).<br>b) Chân thang cách tường $3,9$ m: $h^2=42,25-15,21=27,04$, $h=5,2$ (m). Đầu thang tụt xuống $6-5,2=0,8$ (m).
""", r"""
== cb 45
? Tam giác $ABC$ vuông tại $A$. Hệ thức đúng là
> $BC^2=AB^2+AC^2$ | $AB^2=AC^2+BC^2$ | $AC^2=AB^2+BC^2$ | $BC=AB+AC$
= Cạnh huyền là $BC$ nên $BC^2=AB^2+AC^2$.
? Tam giác $MNP$ vuông tại $N$. Hệ thức đúng là
> $MP^2=MN^2+NP^2$ | $MN^2=MP^2+NP^2$ | $NP^2=MN^2+MP^2$ | $MP^2=MN^2-NP^2$
= Cạnh đối diện góc vuông $N$ là $MP$, nên $MP^2=MN^2+NP^2$.
? Tam giác vuông có hai cạnh góc vuông 6 cm và 8 cm. Cạnh huyền dài
> 10 cm | 14 cm | 100 cm | 12 cm
= $6^2+8^2=100$, cạnh huyền dài 10 cm.
? Tam giác vuông có cạnh huyền 17 cm, một cạnh góc vuông 15 cm. Cạnh góc vuông còn lại dài
> 8 cm | 2 cm | 16 cm | 32 cm
= $17^2-15^2=289-225=64$, cạnh còn lại dài 8 cm.
? Bộ ba số nào là độ dài ba cạnh của một tam giác vuông?
> $5;12;13$ | $4;6;8$ | $5;6;7$ | $2;3;4$
= $5^2+12^2=169=13^2$ nên bộ ba $5;12;13$ thỏa mãn.
? Đường chéo của hình vuông cạnh 1 dm dài
> $\sqrt{2}$ dm | $2$ dm | $1$ dm | $\sqrt{3}$ dm
= $1^2+1^2=2$ nên đường chéo dài $\sqrt{2}$ dm.
? Độ dài $x$ trong hình là@hinh("A 0 0;B 0 2;C 3.5 0","ABCA",vuong="BAC",ghi="AB:20;AC:x;BC:29",an="A B C")@
> $21$ | $9$ | $\sqrt{1241}$ | $24$
= $29^2-20^2=841-400=441$ nên $x=21$.
? Tam giác có ba cạnh 6 cm, 8 cm, 10 cm là tam giác
> vuông | đều | cân | tù
= $6^2+8^2=36+64=100=10^2$ nên tam giác vuông.
? Hình chữ nhật có hai cạnh 9 cm và 40 cm. Đường chéo dài
> 41 cm | 49 cm | 31 cm | 45 cm
= $9^2+40^2=81+1600=1681=41^2$. Đường chéo dài 41 cm.
? Trong các đoạn thẳng nối điểm $A$ với các điểm của đường thẳng $d$ ($A$ không thuộc $d$), đoạn ngắn nhất là
> đoạn vuông góc kẻ từ $A$ đến $d$ | đoạn tạo với $d$ góc 45° | đoạn có hình chiếu dài nhất | đoạn tạo với $d$ góc 60°
= Đường vuông góc ngắn hơn mọi đường xiên.
? Tam giác $ABC$ có $AB=3$, $AC=4$, $BC=5$. Góc vuông là góc
> $A$ | $B$ | $C$ | không có góc vuông
= $3^2+4^2=5^2$ nên góc đối diện cạnh $BC$ là góc vuông, đó là góc $A$.
? Tam giác vuông cân có cạnh huyền $\sqrt{18}$ cm. Mỗi cạnh góc vuông dài
> 3 cm | 9 cm | $\sqrt{6}$ cm | 6 cm
= $x^2+x^2=18$, $x^2=9$, $x=3$. Mỗi cạnh dài 3 cm.
? Một cây bị gió bẻ gãy ngang thân, ngọn chạm đất cách gốc 4 m, chỗ gãy cách mặt đất 3 m. Chiều cao ban đầu của cây là
> 8 m | 7 m | 5 m | 9 m
= Phần gãy dài $\sqrt{3^2+4^2}=5$ m. Cây cao $3+5=8$ m.
? Màn hình ti vi hình chữ nhật dài 80 cm, rộng 60 cm. Đường chéo màn hình dài
> 100 cm | 140 cm | 120 cm | 70 cm
= $\sqrt{80^2+60^2}=\sqrt{10000}=100$ cm.
?? Cho tam giác $ABC$ vuông tại $A$, $AB=9$ cm, $BC=15$ cm.
+ $AC^2=BC^2-AB^2$. :: Suy ra từ $BC^2=AB^2+AC^2$.
+ $AC=12$ cm. :: $225-81=144$.
- Diện tích tam giác là 108 cm². :: $\f{1}{2}*9*12=54$ cm².
- Chu vi tam giác là 24 cm. :: $9+12+15=36$ cm.
?? Mỗi khẳng định sau đúng hay sai?
+ Tam giác có ba cạnh 10; 24; 26 là tam giác vuông. :: $100+576=676=26^2$.
- Tam giác có ba cạnh 2; 2; 4 là tam giác vuông. :: $2+2=4$ nên không tạo thành tam giác.
+ Trong tam giác vuông, cạnh huyền là cạnh lớn nhất. :: Bình phương cạnh huyền bằng tổng hai bình phương nên lớn hơn mỗi bình phương.
- Tam giác vuông có hai cạnh 3 và 4 thì cạnh thứ ba luôn bằng 5. :: Nếu 4 là cạnh huyền thì cạnh thứ ba bằng $\sqrt{7}$.
?= Tam giác vuông có hai cạnh góc vuông 12 cm và 16 cm. Tính cạnh huyền. :: 20 :: cm
= $12^2+16^2=144+256=400$, cạnh huyền dài $20$ cm.
?= Tam giác $ABC$ vuông tại $B$, $AC=6,1$, $AB=6$. Tính $BC$. :: 1,1
= $6,1^2-6^2=37,21-36=1,21$, $BC=1,1$.
?= Tam giác vuông có hai cạnh góc vuông là $\sqrt{5}$ và $2$. Tính cạnh huyền. :: 3
= $5+4=9$, cạnh huyền bằng $3$.
?= Một người đi về hướng Bắc 7 km rồi rẽ sang hướng Đông đi 24 km. Người đó cách điểm xuất phát bao nhiêu kilômét (theo đường thẳng)? :: 25 :: km
= $7^2+24^2=49+576=625$, khoảng cách là $25$ km.
?! Tính độ dài cạnh còn lại của tam giác $ABC$ vuông tại $A$ biết:<br>a) $AB=5$ cm, $AC=12$ cm; &nbsp; b) $BC=20$ cm, $AC=16$ cm; &nbsp; c) $AB=2$ cm, $AC=3$ cm.
= a) $BC^2=25+144=169$, $BC=13$ (cm).<br>b) $AB^2=400-256=144$, $AB=12$ (cm).<br>c) $BC^2=4+9=13$, $BC=\sqrt{13}$ (cm).
?! Tam giác nào là tam giác vuông trong các tam giác có ba cạnh sau? Vuông ở góc đối diện cạnh nào?<br>a) 15 cm, 20 cm, 25 cm; &nbsp; b) 6 cm, 9 cm, 11 cm; &nbsp; c) 1,5 cm, 2 cm, 2,5 cm.
= a) $15^2+20^2=225+400=625=25^2$: vuông, góc vuông đối diện cạnh 25 cm.<br>b) $6^2+9^2=117$; $11^2=121$, khác nhau: không vuông.<br>c) $1,5^2+2^2=2,25+4=6,25=2,5^2$: vuông, góc vuông đối diện cạnh 2,5 cm.
?! Một con diều được thả với đoạn dây dài 50 m (dây căng thẳng), hình chiếu của diều trên mặt đất cách người thả 30 m. Tay người thả cách mặt đất 1,5 m. Tính độ cao của diều so với mặt đất.
= Độ cao của diều so với tay: $h^2=50^2-30^2=2500-900=1600$, $h=40$ (m).<br>Độ cao so với mặt đất: $40+1,5=41,5$ (m).
== lt 50
? Hình thoi có hai đường chéo 10 cm và 24 cm. Cạnh hình thoi dài
> 13 cm | 17 cm | 26 cm | 12 cm
= Hai đường chéo vuông góc tại trung điểm: $5^2+12^2=169$, cạnh dài 13 cm.
? Tam giác đều cạnh 2 cm có đường cao dài
> $\sqrt{3}$ cm | $1$ cm | $\sqrt{5}$ cm | $2$ cm
= $2^2-1^2=3$ nên đường cao dài $\sqrt{3}$ cm.
? Trong mặt phẳng tọa độ, khoảng cách giữa $A(1;2)$ và $B(4;6)$ là
> $5$ | $7$ | $\sqrt{7}$ | $25$
= Hai cạnh góc vuông dài 3 và 4 nên $AB=\sqrt{3^2+4^2}=5$.
? Tam giác vuông có một cạnh góc vuông 8 cm, cạnh huyền hơn cạnh góc vuông kia 2 cm. Cạnh huyền dài
> 17 cm | 15 cm | 10 cm | 16 cm
= Gọi cạnh góc vuông kia là $x$: $(x+2)^2=x^2+64$, $4x+4=64$, $x=15$. Cạnh huyền dài 17 cm.
? Hình thang cân $ABCD$ ($AB // CD$) có $AB=6$, $CD=16$, $AD=13$. Chiều cao hình thang là
> $12$ | $5$ | $10$ | $11$
= Kẻ $AH ⊥ CD$: $DH=(16-6):2=5$. $AH^2=13^2-5^2=144$, $AH=12$.
? Tam giác $ABC$ có $AH ⊥ BC$ ($H$ nằm giữa $B$, $C$), $AB=10$, $AH=8$, $HC=15$. Độ dài $AC$ là
> $17$ | $13$ | $23$ | $\sqrt{161}$
= $AC^2=8^2+15^2=64+225=289$, $AC=17$.
? Hình hộp chữ nhật có đáy 3 cm x 4 cm và chiều cao 12 cm. Chiếc que dài nhất đặt vừa trong hộp dài
> 13 cm | 12 cm | 19 cm | 5 cm
= Đường chéo đáy 5 cm. Đường chéo hộp: $5^2+12^2=169$, dài 13 cm.
? Tam giác vuông có tỉ số hai cạnh góc vuông là $3:4$ và cạnh huyền 30 cm. Chu vi tam giác là
> 72 cm | 60 cm | 70 cm | 90 cm
= Ba cạnh $3x$, $4x$, $5x$; $5x=30$, $x=6$. Chu vi $12*6=72$ cm.
? Từ $A$ kẻ $AH ⊥ d$ và hai đường xiên $AB$, $AC$ với $AB=7$, $AC=9$. Khẳng định nào đúng?
> $HB<HC$ | $HB>HC$ | $HB=HC$ | $AH>7$
= Đường xiên lớn hơn có hình chiếu lớn hơn, $AB<AC$ nên $HB<HC$.
? Hai tàu cùng rời cảng, một tàu đi về hướng Nam 20 km/h, một tàu đi về hướng Tây 15 km/h. Sau 2 giờ hai tàu cách nhau
> 50 km | 70 km | 25 km | 35 km
= Quãng đường 40 km và 30 km, khoảng cách $\sqrt{40^2+30^2}=50$ km.
?? Cho tam giác $ABC$ có $AB=15$, $AC=20$, $BC=25$, đường cao $AH$.
+ Tam giác $ABC$ vuông tại $A$. :: $225+400=625$.
+ $AH=12$. :: $AH=\f{15*20}{25}=12$ (tính diện tích theo hai cách).
- $HB=10$. :: $HB^2=225-144=81$, $HB=9$.
+ $HC=16$. :: $25-9=16$.
?? Hình chữ nhật $ABCD$ có $AB=8$ cm, đường chéo $AC=10$ cm.
+ $BC=6$ cm. :: $100-64=36$.
- Diện tích hình chữ nhật là 80 cm². :: $8*6=48$ cm².
- Khoảng cách từ $B$ đến $AC$ là 5 cm. :: $\f{6*8}{10}=4,8$ cm.
+ Giao điểm $O$ của hai đường chéo cách $A$ 5 cm. :: $OA=\f{1}{2}AC=5$ cm.
?= Hình thang vuông $ABCD$ ($∠A=∠D=90°$) có $AB=5$, $AD=8$, $CD=11$. Tính $BC$. :: 10
= Kẻ $BH ⊥ CD$: $BH=8$, $HC=6$. $BC^2=64+36=100$, $BC=10$.
?= Tam giác $ABC$ cân tại $A$ có $BC=16$, đường cao $AH=15$. Tính $AB$. :: 17
= $BH=8$, $AB^2=64+225=289$, $AB=17$.
?= Tam giác $ABC$ vuông tại $A$, $AB=6$, $AC=8$, $AM$ là trung tuyến. Tính $AM$. :: 5
= $BC=10$, trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền: $AM=5$.
?= Một chiếc cầu trượt có mặt trượt dài 2,6 m, chân mặt trượt cách chân thang 2,4 m. Thang vuông góc với mặt đất cao bao nhiêu mét? :: 1 :: m
= $2,6^2-2,4^2=6,76-5,76=1$, thang cao $1$ m.
?! Cho tam giác $ABC$ có $AB=13$ cm, $AC=15$ cm, đường cao $AH=12$ cm ($H$ nằm giữa $B$ và $C$).<br>a) Tính $BC$.<br>b) Tính diện tích tam giác $ABC$.<br>c) Tam giác $ABC$ có vuông không?
= a) $BH^2=169-144=25$, $BH=5$; $CH^2=225-144=81$, $CH=9$. $BC=14$ (cm).<br>b) $\f{1}{2}*14*12=84$ (cm²).<br>c) Cạnh lớn nhất là 15: $15^2=225$; $13^2+14^2=365!=225$ nên tam giác không vuông.
?! Cho hình vuông $ABCD$ cạnh 12 cm, $M$ thuộc $AB$ với $AM=3$ cm, $N$ thuộc $AD$ với $AN=4$ cm.<br>a) Tính $MN$, $MC$, $NC$.<br>b) Tam giác $MNC$ có vuông không?
= a) $MN^2=9+16=25$, $MN=5$. $MB=9$: $MC^2=81+144=225$, $MC=15$. $ND=8$: $NC^2=64+144=208$, $NC=\sqrt{208}$ (cm).<br>b) Cạnh lớn nhất là $MC$: $MC^2=225$; $MN^2+NC^2=25+208=233!=225$ nên tam giác $MNC$ không vuông.
?! Một khu vườn hình tam giác $ABC$ vuông tại $A$, $AB=60$ m, $AC=80$ m. Người ta làm con đường ngắn nhất từ $A$ đến cạnh $BC$.<br>a) Con đường đó dài bao nhiêu mét?<br>b) Chi phí làm đường là 250 nghìn đồng mỗi mét. Tính tổng chi phí.
= a) Đường ngắn nhất là đường vuông góc $AH$. $BC=\sqrt{60^2+80^2}=100$ (m). $AH=\f{60*80}{100}=48$ (m).<br>b) $48*250=12000$ (nghìn đồng), tức là 12 triệu đồng.
== nc 55
? Tam giác $ABC$ vuông tại $A$ có $BC=13$, $AB+AC=17$. Diện tích tam giác là
> $30$ | $60$ | $32,5$ | $36$
= $(AB+AC)^2=AB^2+AC^2+2AB*AC$: $289=169+2AB*AC$, $AB*AC=60$. Diện tích $30$.
? Điểm $M$ nằm trong hình chữ nhật $ABCD$ có $MA=3$, $MB=4$, $MC=5$. Độ dài $MD$ là
> $3\sqrt{2}$ | $4$ | $\sqrt{50}$ | $6$
= $MA^2+MC^2=MB^2+MD^2$ nên $MD^2=9+25-16=18$, $MD=3\sqrt{2}$.
? Tam giác $ABC$ vuông tại $A$ có hai trung tuyến $BM=\sqrt{52}$ và $CN=\sqrt{73}$. Độ dài $BC$ là
> $10$ | $12$ | $\sqrt{125}$ | $11$
= $AB=c$, $AC=b$: $c^2+\f{b^2}{4}=52$; $b^2+\f{c^2}{4}=73$. Cộng lại: $\f{5}{4}(b^2+c^2)=125$, $b^2+c^2=100$, $BC=10$.
? Một tờ giấy hình chữ nhật $ABCD$ có $AB=8$, $BC=10$. Gấp giấy theo đường thẳng qua $A$ sao cho $D$ rơi vào điểm $E$ trên $BC$. Độ dài $BE$ là
> $6$ | $8$ | $5$ | $4$
= $AE=AD=10$, tam giác $ABE$ vuông tại $B$: $BE^2=100-64=36$, $BE=6$.
? Tam giác có ba cạnh $n^2-1$; $2n$; $n^2+1$ (với $n>1$) là tam giác
> vuông | nhọn | tù | cân
= $(n^2-1)^2+(2n)^2=n^4-2n^2+1+4n^2=(n^2+1)^2$ nên là tam giác vuông.
? Diện tích nửa hình tròn dựng trên hai cạnh góc vuông của một tam giác vuông là 18 cm² và 32 cm². Diện tích nửa hình tròn dựng trên cạnh huyền là
> 50 cm² | 25 cm² | 40 cm² | 100 cm²
= Diện tích nửa hình tròn tỉ lệ với bình phương đường kính, nên theo định lí Pythagore diện tích bằng $18+32=50$ cm².
? Cho $A(0;0)$, $B(6;0)$, $C(6;8)$. Khoảng cách từ $B$ đến đường thẳng $AC$ là
> $4,8$ | $5$ | $6$ | $2,4$
= Tam giác vuông tại $B$, $AC=10$. Khoảng cách $\f{6*8}{10}=4,8$.
? Cây tre cao 10 thước, gió làm gãy, ngọn chạm đất cách gốc 3 thước (bài toán cổ). Chỗ gãy cách mặt đất (thước)
> $4,55$ | $5,45$ | $4$ | $7$
= $x^2+9=(10-x)^2$, $20x=91$, $x=4,55$.
?? Cho tam giác $ABC$ nhọn, đường cao $AH$.
+ $AB^2-AC^2=HB^2-HC^2$. :: $AH^2=AB^2-HB^2=AC^2-HC^2$.
- $AB^2+AC^2=BC^2$. :: Chỉ đúng khi tam giác vuông tại $A$.
+ Với $M$ bất kì trên $AH$, $MB^2-MC^2=AB^2-AC^2$. :: Cả hai đều bằng $HB^2-HC^2$.
- Nếu $AB>AC$ thì $HB<HC$. :: Đường xiên lớn hơn có hình chiếu lớn hơn nên $HB>HC$.
?? Tam giác $ABC$ vuông tại $A$, $AB=5$, $AC=12$.
+ $BC=13$. :: $25+144=169$.
+ Bán kính đường tròn nằm trong và tiếp xúc ba cạnh bằng 2. :: $S=30=\f{1}{2}*r*(5+12+13)=15r$ nên $r=2$.
- Đường cao ứng với cạnh huyền bằng $\f{13}{60}$. :: $\f{5*12}{13}=\f{60}{13}$.
- Nếu tăng mỗi cạnh góc vuông thêm 1 thì cạnh huyền tăng thêm 1. :: $6^2+13^2=205$, $\sqrt{205}≈14,3$, tăng thêm khoảng 1,3.
?= Tam giác $ABC$ vuông tại $A$, $AB=8$, $BC-AC=4$. Tính $BC$. :: 10
= $BC^2-AC^2=64$, $(BC-AC)(BC+AC)=64$ nên $BC+AC=16$. $BC=\f{16+4}{2}=10$.
?= Con kiến bò trên mặt ngoài một hình hộp chữ nhật từ đỉnh $A$ ở đáy đến đỉnh đối diện $C'$ ở mặt trên, đi qua hai mặt bên kề nhau. Đáy hộp có hai cạnh 5 cm và 7 cm, chiều cao 9 cm. Tính độ dài ngắn nhất của đường đi đó. :: 15 :: cm
= Trải phẳng hai mặt bên thành hình chữ nhật $12$ cm x $9$ cm. Đường ngắn nhất: $12^2+9^2=225$, dài $15$ cm.
?= Hình thang $ABCD$ ($AB // CD$) có hai đường chéo vuông góc, $AC=9$, $BD=12$. Tính tổng hai đáy. :: 15
= Kẻ $BE // AC$ ($E$ thuộc đường thẳng $DC$): $CE=AB$, $BE=9$, tam giác $DBE$ vuông tại $B$. $DE^2=81+144=225$, $AB+CD=15$.
?! Cho tứ giác $ABCD$ có hai đường chéo vuông góc với nhau tại $O$.<br>a) Chứng minh $AB^2+CD^2=AD^2+BC^2$.<br>b) Biết $AB=7$, $BC=9$, $CD=11$. Tính $AD$.
= a) $AB^2+CD^2=(OA^2+OB^2)+(OC^2+OD^2)$; $AD^2+BC^2=(OA^2+OD^2)+(OB^2+OC^2)$. Hai tổng bằng nhau.<br>b) $AD^2=49+121-81=89$, $AD=\sqrt{89}$.
?! Cho tam giác $ABC$ vuông tại $A$, $M$ là trung điểm của $AC$, kẻ $MH ⊥ BC$ tại $H$. Chứng minh $BH^2-CH^2=AB^2$.
= Tam giác $BHM$ vuông: $BH^2=BM^2-MH^2$. Tam giác $CHM$ vuông: $CH^2=CM^2-MH^2$.<br>$BH^2-CH^2=BM^2-CM^2=BM^2-AM^2$ (vì $CM=AM$).<br>Tam giác $ABM$ vuông tại $A$: $BM^2-AM^2=AB^2$. Vậy $BH^2-CH^2=AB^2$.
?! Hai cột thẳng đứng cao 5 m và 10 m, cách nhau 12 m trên mặt đất phẳng.<br>a) Tính độ dài dây nối hai đỉnh cột.<br>b) Một con chim đậu ở đỉnh cột thấp bay xuống mặt đất (trên đoạn nối hai chân cột) lấy thức ăn rồi bay lên đỉnh cột cao. Quãng đường ngắn nhất là bao nhiêu (làm tròn đến hàng phần mười)?
= a) Chênh lệch chiều cao 5 m: $\sqrt{12^2+5^2}=13$ (m).<br>b) Lấy điểm đối xứng với đỉnh cột thấp qua mặt đất. Quãng đường ngắn nhất là đoạn thẳng nối điểm đối xứng với đỉnh cột cao: hai cạnh góc vuông là 12 m và $5+10=15$ m.<br>$\sqrt{12^2+15^2}=\sqrt{369}≈19,2$ (m).
?! Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Biết $AB:AC=3:4$ và $BC=25$ cm.<br>a) Tính $AB$, $AC$.<br>b) Tính $AH$, $BH$, $CH$.<br>c) Tính khoảng cách từ $H$ đến $AB$.
= a) $AB=3x$, $AC=4x$: $25x^2=625$, $x=5$. $AB=15$ cm, $AC=20$ cm.<br>b) $AH=\f{15*20}{25}=12$ (cm); $BH=\sqrt{225-144}=9$ (cm); $CH=16$ (cm).<br>c) Gọi khoảng cách là $h$: diện tích tam giác $ABH$ là $\f{1}{2}*9*12=\f{1}{2}*15*h$, $h=7,2$ (cm).
""")
