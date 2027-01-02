from t8 import doc
KEY, PHIEU, BAI_TAP = doc(12, r"""
== I. Hình thành kiến thức
# c dn Hoạt động 1. Hình bình hành và tính chất
Hình bình hành là tứ giác có các cạnh đối song song. Hình bình hành $ABCD$ có $AB=5$ cm, $AD=3$ cm, $∠A=110°$, hai đường chéo cắt nhau tại $O$.@hinh("A 1.03 2.82;B 6.03 2.82;C 5 0;D 0 0;O 3.015 1.41","ABCDA AC BD",ghi="AB:5;AD:3",vt="O:t")@
| a) $CD=$ [[5 cm|3 cm|8 cm]]; $BC=$ [[3 cm|5 cm|4 cm]].
| b) $∠C=$ [[110°|70°|90°]]; $∠B=$ [[70°|110°|80°]].
| c) $OA=$ [[OC|OB|OD]]; $OB=$ [[OD|OA|OC]].
! Trong hình bình hành: các cạnh đối bằng nhau; các góc đối bằng nhau; hai đường chéo cắt nhau tại trung điểm của mỗi đường.
# c dh Hoạt động 2. Dấu hiệu nhận biết
Tứ giác nào chắc chắn là hình bình hành?
- a) Có các cạnh đối bằng nhau :: [[Là hình bình hành|Chưa chắc]]
- b) Có hai cạnh đối vừa song song vừa bằng nhau :: [[Là hình bình hành|Chưa chắc]]
- c) Có các góc đối bằng nhau :: [[Là hình bình hành|Chưa chắc]]
- d) Có hai đường chéo cắt nhau tại trung điểm mỗi đường :: [[Là hình bình hành|Chưa chắc]]
- e) Có hai cạnh đối này song song, hai cạnh đối kia bằng nhau :: [[Chưa chắc|Là hình bình hành]]
! Ở câu e, hình thang cân là một phản ví dụ.
# c ap Hoạt động 3. Áp dụng dấu hiệu
Cho hình bình hành $ABCD$, $E$ là trung điểm của $AB$, $F$ là trung điểm của $CD$.
| a) $AE$ [[song song với|vuông góc với|cắt]] $CF$ vì $AB // CD$.
| b) $AE=\f{1}{2}AB$, $CF=\f{1}{2}CD$ nên $AE$ [[bằng|lớn hơn|nhỏ hơn]] $CF$.
| c) Vậy $AECF$ là [[hình bình hành|hình thang cân|hình vuông]] vì có hai cạnh đối song song và bằng nhau.
== II. Luyện tập
# c b1 Bài 1. Tính toán
Cho hình bình hành $ABCD$.
- a) $∠A=65°$, $∠B$ bằng :: [[115°|65°|125°]]
- b) $AB=7$ cm, $BC=4$ cm, chu vi bằng :: [[22 cm|11 cm|28 cm]]
- c) $AC=10$ cm, $O$ là giao điểm hai đường chéo, $OA$ bằng :: [[5 cm|10 cm|2,5 cm]]
- d) $∠A-∠B=40°$, $∠A$ bằng :: [[110°|70°|140°]]
# v b2 Bài 2. Chứng minh hình bình hành
Cho tam giác $ABC$, $M$ là trung điểm của $BC$. Trên tia đối của tia $MA$ lấy $D$ sao cho $MD=MA$. Chứng minh $ABDC$ là hình bình hành.
> $M$ là trung điểm của $BC$ (giả thiết) và là trung điểm của $AD$ (vì $MD=MA$).<br>Tứ giác $ABDC$ có hai đường chéo $AD$, $BC$ cắt nhau tại trung điểm mỗi đường nên là hình bình hành.
# v b3 Bài 3. Hai đường song song
Cho hình bình hành $ABCD$. Kẻ $AH ⊥ BD$, $CK ⊥ BD$ ($H$, $K$ thuộc $BD$). Chứng minh $AHCK$ là hình bình hành.
> $△AHD=△CKB$ (cạnh huyền $AD=CB$, góc nhọn $∠ADH=∠CBK$) nên $AH=CK$.<br>$AH$, $CK$ cùng vuông góc với $BD$ nên $AH // CK$. Vậy $AHCK$ là hình bình hành.
== III. Vận dụng
# v vd Bài 4. Cửa xếp
Cửa xếp, giá treo đồ xếp được tạo bởi nhiều hình bình hành nối khớp. Một ô hình bình hành có hai cạnh 20 cm và 20 cm, góc $A$ đang bằng 120°. Khi kéo cửa, góc $A$ giảm còn 80°.<br>a) Các góc còn lại của ô bằng bao nhiêu trước và sau khi kéo?<br>b) Chu vi của ô có đổi không? Vì sao các thanh đối diện luôn song song?
> a) Trước: $∠C=120°$, $∠B=∠D=60°$. Sau: $∠C=80°$, $∠B=∠D=100°$.<br>b) Độ dài các thanh không đổi nên chu vi luôn là 80 cm. Các cạnh đối luôn bằng nhau nên ô luôn là hình bình hành, do đó các thanh đối diện luôn song song.
""", r"""
== cb 40
? Hình bình hành là tứ giác có
> các cạnh đối song song | hai cạnh kề bằng nhau | một góc vuông | hai đường chéo bằng nhau
= Theo định nghĩa: các cạnh đối song song.
? Hình bình hành $ABCD$ có $∠A=75°$. Số đo góc $C$ là
> 75° | 105° | 90° | 15°
= Hai góc đối bằng nhau: $∠C=∠A=75°$.
? Hình bình hành $ABCD$ có $∠D=50°$. Số đo góc $A$ là
> 130° | 50° | 40° | 140°
= $∠A+∠D=180°$ nên $∠A=130°$.
? Hình bình hành $MNPQ$ có $MN=8$ cm, $NP=5$ cm. Chu vi là
> 26 cm | 13 cm | 40 cm | 21 cm
= $2*(8+5)=26$ (cm).
? Hình bình hành $ABCD$ có hai đường chéo cắt nhau tại $O$. Khẳng định nào đúng?
> $OA=OC$ | $OA=OB$ | $AC=BD$ | $AC ⊥ BD$
= Hai đường chéo cắt nhau tại trung điểm của mỗi đường nên $OA=OC$.
? Khẳng định nào <b>sai</b> với mọi hình bình hành không có góc vuông?
> Hai đường chéo bằng nhau | Các cạnh đối bằng nhau | Các góc đối bằng nhau | Hai góc kề một cạnh bù nhau
= Hình bình hành có hai đường chéo bằng nhau thì có góc vuông, trái giả thiết.
? Tứ giác $ABCD$ có $AB // CD$ và $AB=CD$ thì $ABCD$ là
> hình bình hành | hình thang cân | hình thang vuông | tứ giác bất kì
= Có hai cạnh đối song song và bằng nhau nên là hình bình hành.
? Tứ giác $ABCD$ có $AB=CD$. Cần thêm điều kiện nào để $ABCD$ là hình bình hành?
> $AD=BC$ | $AC=BD$ | $AB=AD$ | $∠A=∠B$
= Các cạnh đối bằng nhau: thêm $AD=BC$.
? Hình bình hành $ABCD$ có $AC=12$ cm, $BD=8$ cm, $O$ là giao điểm hai đường chéo. Tổng $OA+OB$ bằng
> 10 cm | 20 cm | 6 cm | 4 cm
= $6+4=10$ (cm).
? Trong hình, $ABCD$ là hình bình hành. Giá trị của $x$ là@hinh("A 1.2 2.4;B 5.2 2.4;C 4 0;D 0 0","ABCDA",ghi="AB:3x;CD:12 cm",w=230)@
> 4 cm | 12 cm | 9 cm | 36 cm
= $AB=CD$ nên $3x=12$, $x=4$ cm.
? Hình thang có thêm điều kiện nào thì là hình bình hành?
> Hai đáy bằng nhau | Hai cạnh bên bằng nhau | Hai đường chéo bằng nhau | Một góc vuông
= Hai đáy song song và bằng nhau thì là hình bình hành.
? Hình bình hành có diện tích 30 cm², một cạnh 6 cm. Chiều cao ứng với cạnh đó là
> 5 cm | 10 cm | 2,5 cm | 15 cm
= $30:6=5$ (cm).
? Giao điểm hai đường chéo của hình bình hành là
> trung điểm của mỗi đường chéo | trọng tâm của hình | điểm cách đều bốn cạnh | điểm cách đều bốn đỉnh
= Tính chất: giao điểm là trung điểm của mỗi đường chéo.
? Tứ giác có các góc lần lượt 70°, 110°, 70°, 110° là
> hình bình hành | hình thang cân | hình thang vuông | không tồn tại
= Các góc đối bằng nhau nên là hình bình hành.
?? Hình bình hành $ABCD$ có $AB=6$ cm, $AD=4$ cm, $∠A=60°$.
+ $∠B=120°$. :: $180°-60°$.
+ Chu vi bằng 20 cm. :: $2*(6+4)$.
- $∠D=60°$. :: $∠D=∠B=120°$.
- $AC=BD$. :: Hình bình hành không có góc vuông thì hai đường chéo không bằng nhau.
?? Mỗi khẳng định sau đúng hay sai?
+ Hình bình hành cũng là hình thang. :: Có hai cạnh đối song song.
- Hình thang cân luôn là hình bình hành. :: Hai cạnh bên của hình thang cân nói chung không song song.
+ Tứ giác có hai đường chéo cắt nhau tại trung điểm mỗi đường là hình bình hành. :: Dấu hiệu nhận biết.
- Tứ giác có hai góc đối bằng nhau là hình bình hành. :: Cần cả hai cặp góc đối bằng nhau.
?= Hình bình hành có chu vi 36 cm, một cạnh 7 cm. Tính cạnh còn lại. :: 11 :: cm
= $36:2-7=11$ (cm).
?= Hình bình hành $ABCD$ có $∠A=3∠B$. Tính $∠B$ (độ). :: 45
= $4∠B=180°$, $∠B=45°$.
?= Hình bình hành $ABCD$ có $OA=2x+1$, $OC=9$ ($O$ là giao điểm hai đường chéo). Tính $x$. :: 4
= $2x+1=9$ nên $x=4$.
?= Hình bình hành có cạnh 9 cm, chiều cao tương ứng 4 cm. Tính diện tích. :: 36 :: cm²
= $9*4=36$ (cm²).
?! Cho hình bình hành $ABCD$ có $∠A=2∠B$, $AB=8$ cm, chu vi 26 cm. Tính các góc và các cạnh.
= $∠A+∠B=180°$, $∠A=2∠B$ nên $∠B=60°$, $∠A=120°$. $∠C=120°$, $∠D=60°$.<br>$AD=26:2-8=5$ (cm). Vậy $AB=CD=8$ cm, $AD=BC=5$ cm.
?! Cho hình bình hành $ABCD$, $E$ là trung điểm của $AD$, $F$ là trung điểm của $BC$. Chứng minh $BE=DF$.
= $DE // BF$; $DE=\f{1}{2}AD=\f{1}{2}BC=BF$ nên $BEDF$ là hình bình hành.<br>Suy ra $BE=DF$ (cạnh đối).
?! Cho hình bình hành $ABCD$, $O$ là giao điểm hai đường chéo. Một đường thẳng qua $O$ cắt $AB$ tại $M$, cắt $CD$ tại $N$. Chứng minh $OM=ON$.
= $∠OAM=∠OCN$ (so le trong), $OA=OC$, $∠AOM=∠CON$ (đối đỉnh) nên $△AOM=△CON$ (g.c.g). Suy ra $OM=ON$.
== lt 45
? Hình bình hành $ABCD$ có tia phân giác của góc $A$ cắt $CD$ tại $E$, $AD=5$, $AB=8$. Độ dài $CE$ là
> 3 | 5 | 8 | 4
= $∠DAE=∠BAE=∠DEA$ nên $DE=DA=5$; $CE=8-5=3$.
? Hình bình hành $ABCD$ có $AC=10$ cm, $BD=14$ cm, $AB=6$ cm. Chu vi tam giác $OAB$ ($O$ là giao điểm hai đường chéo) là
> 18 cm | 30 cm | 24 cm | 15 cm
= $5+7+6=18$ (cm).
? Hai tia phân giác của hai góc kề một cạnh của hình bình hành
> vuông góc với nhau | song song | trùng nhau | tạo góc 60°
= Hai góc bù nhau, nửa tổng bằng 90° nên hai tia phân giác vuông góc với nhau.
? Hình bình hành $ABCD$, $M$, $N$ là trung điểm của $AB$, $CD$; $O$ là giao điểm hai đường chéo. Khẳng định nào đúng?
> $O$ là trung điểm của $MN$ | $MN ⊥ AB$ | $MN=AC$ | $O$ không thuộc $MN$
= $AMCN$ là hình bình hành nên $MN$ đi qua trung điểm của $AC$: $O$ là trung điểm của $MN$.
? Hình bình hành $ABCD$ có $∠ABD=90°$, $∠A=45°$, $AB=4$ cm. Diện tích hình bình hành là
> 16 cm² | 8 cm² | 32 cm² | 12 cm²
= Tam giác $ABD$ vuông cân tại $B$ nên $BD=4$; diện tích $4*4=16$ (cm²).
? Hai đường cao ứng với hai cạnh 8 cm và 6 cm của hình bình hành. Đường cao ứng với cạnh 8 cm dài 3 cm thì đường cao kia dài
> 4 cm | 3 cm | 2,25 cm | 5 cm
= Diện tích $8*3=24$; đường cao kia $24:6=4$ (cm).
? Tam giác $ABC$ có $AB=AC=7$. $D$ thuộc $BC$, $DE // AC$ ($E$ thuộc $AB$), $DF // AB$ ($F$ thuộc $AC$). Chu vi tứ giác $AEDF$ bằng
> 14 | 12 | 24 | 7
= Khi tam giác cân tại $A$: $ED=EB$ nên $AE+ED=AB=7$; chu vi $2*7=14$.
? Trong mặt phẳng, ba đỉnh $A$, $B$, $C$ không thẳng hàng cho trước. Số điểm $D$ để bốn điểm là bốn đỉnh của một hình bình hành là
> 3 | 1 | 2 | 4
= Mỗi cạnh của tam giác $ABC$ làm đường chéo cho một hình bình hành: 3 điểm.
? Hình bình hành có một góc bằng 50° và một đường chéo vuông góc với một cạnh. Góc giữa đường chéo đó và cạnh còn lại là
> 40° | 50° | 90° | 30°
= Tam giác vuông có góc nhọn 50° nên góc nhọn kia là 40°.
? Chu vi hình bình hành $ABCD$ là 24 cm, chu vi tam giác $ABC$ là 19 cm. Độ dài $AC$ là
> 7 cm | 5 cm | 12 cm | 9,5 cm
= $AB+BC=12$ nên $AC=19-12=7$ (cm).
?? Cho hình bình hành $ABCD$, $M$ là trung điểm của $AB$, $N$ là trung điểm của $CD$; $AN$, $CM$ cắt $BD$ tại $E$, $F$.
+ $AMCN$ là hình bình hành. :: $AM // CN$, $AM=CN$.
+ $AN // CM$. :: Cạnh đối của hình bình hành $AMCN$.
- $E$ là trung điểm của $BD$. :: $E$ là trọng tâm tam giác $ACD$, $DE=\f{1}{3}BD$.
+ $DE=EF=FB$. :: Mỗi đoạn bằng $\f{1}{3}BD$.
?? Cho hình bình hành $ABCD$ có $AB=2AD$, $M$ là trung điểm của $CD$.
+ Tam giác $ADM$ cân tại $D$. :: $DM=\f{1}{2}CD=AD$.
+ $AM$ là tia phân giác của góc $A$. :: $∠DAM=∠DMA=∠MAB$.
+ $∠AMB=90°$. :: $AM$, $BM$ là hai tia phân giác của hai góc bù nhau.
- $AM=BM$. :: Chỉ đúng khi $ABCD$ có góc vuông.
?= Hình bình hành $ABCD$ có $∠A=∠B+50°$. Tính $∠A$ (độ). :: 115
= $∠A+∠B=180°$ nên $2∠A=230°$, $∠A=115°$.
?= Hình bình hành $ABCD$ có tia phân giác góc $D$ cắt $AB$ tại trung điểm $M$ của $AB$, $AD=6$ cm. Tính chu vi hình bình hành. :: 36 :: cm
= $AM=AD=6$, $AB=12$; chu vi $2*(12+6)=36$ (cm).
?= Hình bình hành có hai cạnh tỉ lệ với 3 và 5, chu vi 48 cm. Tính cạnh lớn. :: 15 :: cm
= Nửa chu vi 24, cạnh lớn $24:8*5=15$ (cm).
?= Tam giác $ABC$ có $BC=10$. Qua $A$ kẻ đường thẳng song song với $BC$, qua $B$ kẻ đường thẳng song song với $AC$, qua $C$ kẻ đường thẳng song song với $AB$, chúng cắt nhau tạo thành tam giác $DEF$. Tính cạnh của tam giác $DEF$ song song với $BC$. :: 20
= Cạnh đó gồm hai đoạn nhận $A$ làm điểm chung, mỗi đoạn bằng $BC$ (cạnh đối hình bình hành): $10+10=20$.
?! Cho tam giác $ABC$ có trực tâm $H$. Đường thẳng qua $B$ vuông góc với $AB$ cắt đường thẳng qua $C$ vuông góc với $AC$ tại $D$.<br>a) Chứng minh $BHCD$ là hình bình hành.<br>b) Gọi $M$ là trung điểm của $BC$. Chứng minh $H$, $M$, $D$ thẳng hàng.
= a) $CH ⊥ AB$, $BD ⊥ AB$ nên $CH // BD$; $BH ⊥ AC$, $CD ⊥ AC$ nên $BH // CD$. Vậy $BHCD$ là hình bình hành.<br>b) Hai đường chéo $BC$ và $HD$ cắt nhau tại trung điểm mỗi đường, $M$ là trung điểm của $BC$ nên $M$ thuộc $HD$.
?! Cho hình bình hành $ABCD$. Trên đường chéo $AC$ lấy $E$, $F$ sao cho $AE=CF$ ($E$ nằm giữa $A$ và $F$).<br>a) Chứng minh $BEDF$ là hình bình hành.<br>b) Chứng minh $∠ABE=∠CDF$.
= a) Gọi $O$ là giao điểm hai đường chéo: $OB=OD$, $OE=OA-AE=OC-CF=OF$. Tứ giác $BEDF$ có hai đường chéo cắt nhau tại trung điểm mỗi đường nên là hình bình hành.<br>b) $△ABE=△CDF$ (c.g.c: $AB=CD$, $∠BAE=∠DCF$, $AE=CF$) nên $∠ABE=∠CDF$.
?! Hai bạn muốn đo khoảng cách giữa hai cây $A$, $B$ ở hai bên một hồ nước. Họ chọn điểm $O$, trên tia đối của $OA$ lấy $C$ với $OC=OA$, trên tia đối của $OB$ lấy $D$ với $OD=OB$, rồi đo $CD=37$ m. Giải thích cách đo và cho biết $AB$.
= $ABCD$ có hai đường chéo $AC$, $BD$ cắt nhau tại trung điểm $O$ của mỗi đường nên là hình bình hành.<br>Suy ra $AB=CD=37$ m.
== nc 45
? Cho hình bình hành $ABCD$ có diện tích 40 cm², $M$ là trung điểm của $BC$. Diện tích tam giác $ADM$ là
> 20 cm² | 10 cm² | 40 cm² | 15 cm²
= Tam giác $ADM$ và hình bình hành có cùng đáy $AD$, cùng chiều cao nên diện tích bằng một nửa: $20$ cm².
? Các tia phân giác của bốn góc hình bình hành (không phải hình thoi) cắt nhau tạo thành
> tứ giác có bốn góc vuông | hình thoi không có góc vuông | tam giác | hình thang không có góc vuông
= Hai tia phân giác của hai góc kề một cạnh vuông góc với nhau nên tứ giác tạo thành có bốn góc vuông.
? Hình bình hành $ABCD$ có $∠A=110°$. Vẽ ra ngoài hai tam giác đều $ABE$ và $ADF$. Tam giác $CEF$ là tam giác
> đều | vuông | cân không đều | tù
= $△AEF$, $△BEC$, $△DCF$ bằng nhau (c.g.c: hai cạnh bằng $AB$, $AD$, góc xen giữa đều bằng 130°) nên $CE=CF=EF$: tam giác đều.
? Hình bình hành có chu vi 20 cm, hai đường cao 2 cm và 3 cm. Diện tích hình bình hành là
> 12 cm² | 24 cm² | 6 cm² | 15 cm²
= $2a=3b$, $a+b=10$ nên $a=6$, $b=4$; diện tích $2*6=12$ (cm²).
? Hình bình hành $ABCD$ có $AB=10$, $BC=6$. Tia phân giác góc $A$ cắt $CD$ tại $E$, tia phân giác góc $B$ cắt $CD$ tại $F$. Độ dài $EF$ là
> 2 | 4 | 6 | 1
= $DE=AD=6$, $CF=BC=6$; $EF=6+6-10=2$.
? Cho hình bình hành $ABCD$, điểm $M$ nằm trong hình. Tổng diện tích hai tam giác $MAB$ và $MCD$ bằng
> nửa diện tích hình bình hành | một phần ba diện tích hình bình hành | diện tích hình bình hành | một phần tư diện tích hình bình hành
= Hai đường cao cộng lại bằng chiều cao của hình bình hành nên tổng bằng nửa diện tích hình bình hành.
? Tứ giác $ABCD$ có $E$, $F$ là trung điểm của $AB$, $CD$; $M$, $N$, $P$, $Q$ là trung điểm của $AF$, $CE$, $BF$, $DE$. Tứ giác $MNPQ$ là
> hình bình hành | hình thang cân | tứ giác có bốn góc vuông | không xác định được dạng
= Hai đường chéo của $MNPQ$ cắt nhau tại trung điểm của $EF$ và nhận đó là trung điểm nên là hình bình hành.
? Hình bình hành $ABCD$ có $AC ⊥ AB$, $∠B=45°$, $AC=6$ cm. Diện tích hình bình hành là
> 36 cm² | 18 cm² | 24 cm² | 72 cm²
= Tam giác $ABC$ vuông cân tại $A$ nên $AB=AC=6$; diện tích $6*6=36$ (cm²).
?? Cho tam giác $ABC$, trọng tâm $G$, $M$ là trung điểm của $BC$. Trên tia đối của tia $MG$ lấy $D$ với $MD=MG$.
+ $BGCD$ là hình bình hành. :: Hai đường chéo cắt nhau tại trung điểm.
+ $GD=AG$. :: $GD=2GM=AG$.
- $BD=\f{1}{3}$ độ dài trung tuyến kẻ từ $C$. :: $BD=CG$ bằng $\f{2}{3}$ trung tuyến kẻ từ $C$.
+ Ba cạnh của tam giác $BGD$ bằng $\f{2}{3}$ ba trung tuyến của tam giác $ABC$. :: $BG$, $GD=AG$, $BD=CG$.
?? Cho hình bình hành $ABCD$, $O$ là giao điểm hai đường chéo, $d$ là đường thẳng qua $O$ cắt $AB$ tại $M$, $CD$ tại $N$.
+ $AM=CN$. :: $△AOM=△CON$.
+ $d$ chia hình bình hành thành hai phần có diện tích bằng nhau. :: Hai hình thang $AMND$ và $CNMB$ bằng nhau.
- $MN$ ngắn nhất khi $d$ trùng với $AC$. :: Ngắn nhất khi $MN ⊥ AB$.
+ $BMDN$ là hình bình hành. :: $OM=ON$, $OB=OD$.
?= Hình bình hành $ABCD$ có $AD=\f{1}{2}AB$, $∠A=60°$, $M$ là trung điểm của $AB$. Tính $∠ADB$ (độ). :: 90
= Tam giác $ADM$ đều nên $DM=AM=MB$; tam giác $MDB$ cân có góc ngoài 60° nên $∠MDB=30°$; $∠ADB=60°+30°=90°$.
?= Hình bình hành $ABCD$ có diện tích 72 cm². $E$ thuộc $AB$ sao cho $AE=2EB$. Tính diện tích tam giác $AED$. :: 24 :: cm²
= $S_{ABD}=36$; $S_{AED}=\f{2}{3}*36=24$ (cm²).
?= Chu vi hình bình hành $ABCD$ là 30 cm, $O$ là giao điểm hai đường chéo. Chu vi tam giác $OAB$ hơn chu vi tam giác $OBC$ 3 cm. Tính $AB$. :: 9 :: cm
= $AB-BC=3$, $AB+BC=15$ nên $AB=9$ (cm).
?! Cho hình bình hành $ABCD$. Lấy $AB$, $AD$ làm cạnh, dựng ra phía ngoài hai tam giác đều $ABE$ và $ADF$, với $∠BAD=100°$. Chứng minh tam giác $CEF$ đều.
= $BE=AB=DC$, $BC=AD=DF$.<br>$∠EBC=60°+∠ABC=60°+80°=140°$; $∠CDF=60°+∠ADC=60°+80°=140°$; $∠EAF=360°-60°-60°-100°=140°$.<br>$△EBC=△CDF=△EAF$ (c.g.c) nên $CE=FC=EF$. Vậy tam giác $CEF$ đều.
?! Cho tam giác $ABC$, $D$ và $E$ trên cạnh $AB$ sao cho $AD=BE$ ($D$ nằm giữa $A$ và $E$). Qua $D$, $E$ kẻ các đường thẳng song song với $BC$, cắt $AC$ tại $M$, $N$. Chứng minh $DM+EN=BC$.
= Kẻ $NK // AB$ ($K$ thuộc $BC$). $ENKB$ là hình bình hành nên $EN=BK$, $NK=EB=AD$.<br>$△ADM=△NKC$ (g.c.g: $∠A=∠KNC$, $AD=NK$, $∠ADM=∠ABC=∠NKC$) nên $DM=KC$.<br>Vậy $DM+EN=KC+BK=BC$.
?! Hai ngôi nhà $A$, $B$ nằm ở hai bên một con sông có hai bờ song song $a$, $b$. Cần xây cầu $MN$ vuông góc với bờ sông sao cho đường đi $AMNB$ ngắn nhất ($M$ thuộc $a$, $N$ thuộc $b$). Nêu cách xác định vị trí cầu.
= Lấy $A'$ sao cho $AA'$ vuông góc với bờ sông, hướng về phía sông và $AA'=MN$ (bề rộng sông).<br>$AMNA'$ là hình bình hành nên $AM=A'N$. Đường đi $AM+MN+NB=MN+(A'N+NB)$.<br>$MN$ không đổi, $A'N+NB$ ngắn nhất khi $A'$, $N$, $B$ thẳng hàng. Vậy $N$ là giao điểm của $A'B$ với bờ $b$.
?! Cho hình bình hành $ABCD$, $M$ là trung điểm của $BC$, $AM$ cắt đường thẳng $DC$ tại $E$.<br>a) Chứng minh $ABEC$ là hình bình hành.<br>b) Chứng minh $C$ là trung điểm của $DE$.<br>c) Hình bình hành $ABCD$ cần thêm điều kiện gì để tam giác $ADE$ cân tại $A$?
= a) $△ABM=△ECM$ (g.c.g) nên $AB=EC$; $AB // EC$. Vậy $ABEC$ là hình bình hành.<br>b) $EC=AB=DC$ và $C$ nằm giữa $D$ và $E$ nên $C$ là trung điểm của $DE$.<br>c) Tam giác $ADE$ cân tại $A$ khi trung tuyến $AC$ cũng là đường cao, tức là $AC ⊥ CD$.
""")
