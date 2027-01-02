from t8 import doc
KEY, PHIEU, BAI_TAP = doc(13, r"""
== I. Hình thành kiến thức
# c tc Hoạt động 1. Hình chữ nhật và tính chất
Hình chữ nhật là tứ giác có bốn góc vuông. Hình chữ nhật $ABCD$ có hai đường chéo cắt nhau tại $O$, $AC=10$ cm.@hinh("A 0 2.6;B 4.4 2.6;C 4.4 0;D 0 0;O 2.2 1.3","ABCDA AC BD",vuong="DAB ABC BCD CDA",vt="O:b")@
| a) Hình chữ nhật cũng là [[hình bình hành|hình tam giác]] và là hình thang cân.
| b) $BD=$ [[10 cm|5 cm|20 cm]]; $OA=$ [[5 cm|10 cm|2,5 cm]]; $OB=$ [[5 cm|10 cm|2,5 cm]].
| c) Tam giác $OAB$ là tam giác [[cân|vuông|đều]] vì $OA=OB$.
! Hai đường chéo của hình chữ nhật <b>bằng nhau</b> và cắt nhau tại trung điểm của mỗi đường.
# c dh Hoạt động 2. Dấu hiệu nhận biết
Hình nào chắc chắn là hình chữ nhật?
- a) Tứ giác có ba góc vuông :: [[Là hình chữ nhật|Chưa chắc]]
- b) Hình bình hành có một góc vuông :: [[Là hình chữ nhật|Chưa chắc]]
- c) Hình bình hành có hai đường chéo bằng nhau :: [[Là hình chữ nhật|Chưa chắc]]
- d) Tứ giác có hai đường chéo bằng nhau :: [[Chưa chắc|Là hình chữ nhật]]
- e) Tứ giác có hai góc vuông :: [[Chưa chắc|Là hình chữ nhật]]
# c tt Hoạt động 3. Trung tuyến của tam giác vuông
Tam giác $ABC$ vuông tại $A$, $M$ là trung điểm của $BC$. Trên tia đối của tia $MA$ lấy $D$ với $MD=MA$.@hinh("A 0 0;B 0 2.6;C 4 0;D 4 2.6;M 2 1.3","ABCA AM",dut="BD CD MD",vuong="BAC",bang="MB MC;MA MD",vt="M:b")@
| a) $ABDC$ có hai đường chéo cắt nhau tại trung điểm mỗi đường nên là [[hình bình hành|hình thang cân]].
| b) $∠A=90°$ nên $ABDC$ là [[hình chữ nhật|hình thang]].
| c) $AD=BC$ nên $AM=\f{1}{2}AD=$ [[1/2 BC|BC|1/3 BC]].
! Trong tam giác vuông, đường trung tuyến ứng với cạnh huyền bằng <b>nửa cạnh huyền</b>. Ngược lại, tam giác có đường trung tuyến bằng nửa cạnh tương ứng thì là tam giác vuông.
== II. Luyện tập
# c b1 Bài 1. Tính nhanh
Chọn kết quả đúng.
- a) Hình chữ nhật có $AC=16$ cm, $BD$ bằng :: [[16 cm|8 cm|32 cm]]
- b) Tam giác vuông có cạnh huyền 14 cm, trung tuyến ứng với cạnh huyền bằng :: [[7 cm|14 cm|28 cm]]
- c) Hình chữ nhật $ABCD$ có $∠BAC=35°$, $∠ABD$ bằng :: [[35°|55°|70°]]
- d) Hình chữ nhật có $OA=4$ cm ($O$ là giao điểm hai đường chéo), $BD$ bằng :: [[8 cm|4 cm|2 cm]]
# v b2 Bài 2. Chứng minh hình chữ nhật
Cho tam giác $ABC$ vuông tại $A$, $M$ thuộc $BC$. Kẻ $MD ⊥ AB$, $ME ⊥ AC$. Chứng minh $AM=DE$.
> Tứ giác $ADME$ có $∠A=∠D=∠E=90°$ nên là hình chữ nhật.<br>Hai đường chéo của hình chữ nhật bằng nhau nên $AM=DE$.
# v b3 Bài 3. Dùng trung tuyến
Cho tam giác $ABC$ có các đường cao $BD$, $CE$; $M$ là trung điểm của $BC$. Chứng minh tam giác $MDE$ cân.
> Tam giác $BDC$ vuông tại $D$, $DM$ là trung tuyến ứng với cạnh huyền nên $DM=\f{1}{2}BC$.<br>Tương tự tam giác $BEC$ vuông tại $E$: $EM=\f{1}{2}BC$.<br>Suy ra $DM=EM$, tam giác $MDE$ cân tại $M$.
== III. Vận dụng
# v vd Bài 4. Kiểm tra khung cửa
Người thợ làm khung cửa hình tứ giác có hai cặp cạnh đối bằng nhau. Chỉ với một thước dây, làm thế nào để biết khung có vuông góc ở bốn góc hay không? Giải thích.
> Khung có các cạnh đối bằng nhau nên là hình bình hành.<br>Dùng thước dây đo hai đường chéo. Nếu hai đường chéo bằng nhau thì hình bình hành đó là hình chữ nhật, bốn góc đều vuông. Nếu không bằng nhau thì khung bị lệch.
""", r"""
== cb 40
? Hình chữ nhật là tứ giác có
> bốn góc vuông | bốn cạnh bằng nhau | hai đường chéo vuông góc | hai cạnh kề bằng nhau
= Theo định nghĩa: bốn góc vuông.
? Hình chữ nhật $ABCD$ có $AC=12$ cm. Độ dài $BD$ là
> 12 cm | 6 cm | 24 cm | 10 cm
= Hai đường chéo của hình chữ nhật bằng nhau nên $BD=12$ cm.
? Tam giác vuông có cạnh huyền 18 cm. Đường trung tuyến ứng với cạnh huyền dài
> 9 cm | 18 cm | 6 cm | 36 cm
= Bằng nửa cạnh huyền: $18:2=9$ (cm).
? Hình bình hành có thêm điều kiện nào thì là hình chữ nhật?
> Một góc vuông | Hai cạnh kề bằng nhau | Hai đường chéo vuông góc | Các góc đối bằng nhau
= Dấu hiệu nhận biết: hình bình hành có một góc vuông.
? Hình bình hành $ABCD$ có $AC=BD$ thì $ABCD$ là
> hình chữ nhật | hình thoi | hình thang vuông không có bốn góc vuông | tứ giác bất kì
= Hình bình hành có hai đường chéo bằng nhau là hình chữ nhật.
? Khẳng định nào <b>sai</b> với mọi hình chữ nhật có hai cạnh kề khác nhau?
> Hai đường chéo vuông góc | Hai đường chéo bằng nhau | Các cạnh đối bằng nhau | Bốn góc bằng nhau
= Hai đường chéo chỉ vuông góc khi hai cạnh kề bằng nhau.
? Hình chữ nhật có hai cạnh 7 cm và 4 cm. Chu vi và diện tích là
> 22 cm và 28 cm² | 11 cm và 28 cm² | 28 cm và 22 cm² | 22 cm và 14 cm²
= Chu vi $2*(7+4)=22$ cm, diện tích $7*4=28$ cm².
? Tam giác $ABC$ có $M$ là trung điểm của $BC$, $AM=\f{1}{2}BC$. Số đo góc $A$ là
> 90° | 60° | 45° | 120°
= Trung tuyến bằng nửa cạnh tương ứng nên tam giác vuông tại $A$.
? Hình chữ nhật $ABCD$, $O$ là giao điểm hai đường chéo, $∠AOB=100°$. Số đo góc $OAB$ là
> 40° | 50° | 80° | 100°
= Tam giác $OAB$ cân tại $O$: $(180°-100°):2=40°$.
? Hình thang cân có thêm điều kiện nào thì là hình chữ nhật?
> Một góc vuông | Hai đường chéo bằng nhau | Hai cạnh bên bằng nhau | Hai góc kề một đáy bằng nhau
= Hình thang cân có một góc vuông thì cả bốn góc đều vuông.
? Tứ giác có ba góc vuông là
> hình chữ nhật | hình thang cân có hai đáy khác nhau | hình bình hành không có góc vuông | không tồn tại
= Góc thứ tư bằng $360°-270°=90°$ nên là hình chữ nhật.
? Trong hình, $ABC$ vuông tại $A$, $M$ là trung điểm của $BC$. Độ dài $AM$ là@hinh("A 0 0;B 0 2.4;C 4 0;M 2 1.2","ABCA AM",vuong="BAC",bang="MB MC",ghi="BM:6,5 cm",vt="M:tr")@
> 6,5 cm | 13 cm | 3,25 cm | 6 cm
= $AM=\f{1}{2}BC=BM=6,5$ cm.
? Số trục đối xứng của hình chữ nhật (không phải hình vuông) là
> 2 | 1 | 4 | 0
= Hai đường thẳng đi qua trung điểm của các cặp cạnh đối: 2 trục.
? Hình chữ nhật $ABCD$ có $OA=2x-1$, $OB=7$ ($O$ là giao điểm hai đường chéo). Giá trị của $x$ là
> 4 | 3 | 7 | 8
= $OA=OB$ nên $2x-1=7$, $x=4$.
?? Cho hình chữ nhật $ABCD$, $O$ là giao điểm hai đường chéo.
+ $OA=OB=OC=OD$. :: Hai đường chéo bằng nhau và cắt nhau tại trung điểm.
- $∠AOB=90°$. :: Chỉ đúng khi $AB=BC$.
+ Tam giác $OAD$ cân. :: $OA=OD$.
- $AC=AB+BC$. :: $AC<AB+BC$ theo bất đẳng thức tam giác.
?? Mỗi khẳng định sau đúng hay sai?
+ Hình chữ nhật là hình bình hành. :: Có các cạnh đối song song.
+ Hình chữ nhật là hình thang cân. :: Hai góc kề một đáy bằng nhau.
- Hình bình hành là hình chữ nhật. :: Cần thêm một góc vuông.
- Tứ giác có hai đường chéo bằng nhau là hình chữ nhật. :: Hình thang cân là phản ví dụ.
?= Hình chữ nhật có chu vi 40 cm, chiều dài gấp 3 lần chiều rộng. Tính chiều dài. :: 15 :: cm
= Nửa chu vi 20; chiều rộng $20:4=5$, chiều dài $15$ cm.
?= Tam giác $ABC$ vuông tại $A$ có trung tuyến $AM=8$ cm. Tính $BC$. :: 16 :: cm
= $BC=2AM=16$ (cm).
?= Hình chữ nhật $ABCD$ có $∠ACB=62°$. Tính $∠CAB$ (độ). :: 28
= $90°-62°=28°$.
?= Hình chữ nhật có diện tích 84 cm², chiều rộng 7 cm. Tính chu vi. :: 38 :: cm
= Chiều dài $84:7=12$; chu vi $2*(12+7)=38$ (cm).
?! Cho tam giác $ABC$ cân tại $A$, $M$ là trung điểm của $BC$, $N$ là trung điểm của $AC$. Trên tia đối của tia $NM$ lấy $E$ sao cho $NE=NM$. Chứng minh $AMCE$ là hình chữ nhật.
= $N$ là trung điểm của $AC$ và $ME$ nên $AMCE$ là hình bình hành.<br>Tam giác $ABC$ cân tại $A$ có $AM$ là trung tuyến nên $AM ⊥ BC$, $∠AMC=90°$. Vậy $AMCE$ là hình chữ nhật.
?! Cho hình chữ nhật $ABCD$, $O$ là giao điểm hai đường chéo, $∠AOD=60°$, $AD=5$ cm. Tính $AC$ và các góc của tam giác $OAB$.
= $OA=OD$, $∠AOD=60°$ nên tam giác $OAD$ đều, $OA=5$ cm, $AC=10$ cm.<br>$∠AOB=120°$, tam giác $OAB$ cân nên $∠OAB=∠OBA=30°$.
?! Cho tứ giác $ABCD$ có $AB // CD$, $AB=CD$ và $∠A=90°$.<br>a) Chứng minh $ABCD$ là hình chữ nhật.<br>b) Biết $AC=17$ cm, tính $BD$ và khoảng cách từ giao điểm $O$ của hai đường chéo đến mỗi đỉnh.
= a) $AB // CD$, $AB=CD$ nên $ABCD$ là hình bình hành; có $∠A=90°$ nên là hình chữ nhật.<br>b) $BD=AC=17$ cm; $OA=OB=OC=OD=17:2=8,5$ (cm).
== lt 45
? Tam giác $ABC$ vuông tại $A$, $∠C=30°$, $M$ là trung điểm của $BC$. Tam giác $ABM$ là tam giác
> đều | vuông | tù | cân không đều
= $MA=MB$, $∠B=60°$ nên tam giác $ABM$ đều.
? Tam giác $ABC$ vuông tại $A$, $M$ là trung điểm của $BC$, $∠B=55°$. Số đo góc $AMC$ là
> 110° | 70° | 55° | 125°
= Tam giác $MAB$ cân tại $M$: $∠AMC=∠B+∠MAB=110°$.
? Hình chữ nhật $ABCD$ có $AH ⊥ BD$, $∠ABD=30°$. Số đo góc $HAO$ ($O$ là giao điểm hai đường chéo) là
> 30° | 60° | 45° | 15°
= $∠AOH=2*30°=60°$ (góc ngoài tam giác cân $OAB$), $∠HAO=90°-60°=30°$.
? Tam giác $ABC$ vuông tại $A$, $D$ thuộc $BC$, $DE ⊥ AB$, $DF ⊥ AC$. $EF$ ngắn nhất khi $D$ là
> chân đường cao kẻ từ $A$ | trung điểm của $BC$ | chân đường phân giác kẻ từ $A$ | điểm $B$
= $AEDF$ là hình chữ nhật nên $EF=AD$; $AD$ ngắn nhất khi $AD ⊥ BC$, tức $D$ là chân đường cao kẻ từ $A$.
? Trên hình chữ nhật $ABCD$, $M$ là trung điểm $CD$ và $∠AMB=90°$. Khi đó tỉ số $\f{AB}{AD}$ bằng
> 2 | 1 | 3 | $\f{3}{2}$
= $△ADM=△BCM$ nên tam giác $AMB$ vuông cân, $∠MAB=45°$, $∠DAM=45°$, $DM=AD$, $AB=2AD$.
? Hình chữ nhật có hai cạnh 8 cm và 6 cm, mỗi đường chéo 10 cm. Chu vi tam giác tạo bởi cạnh 8 cm và hai nửa đường chéo là
> 18 cm | 28 cm | 24 cm | 16 cm
= $8+5+5=18$ (cm).
? Tam giác $ABC$ có đường cao $BD$, $CE$, $∠A=60°$, $M$ là trung điểm của $BC$. Tam giác $MDE$ là
> tam giác đều | tam giác vuông | tam giác tù | tam giác vuông cân
= $MD=ME=\f{1}{2}BC$; $∠DME=180°-2∠A=60°$ nên tam giác đều.
? Hình thang vuông $ABCD$ ($∠A=∠D=90°$) có $AB=5$ cm, $CD=9$ cm, kẻ $BH ⊥ CD$. Độ dài $HC$ là
> 4 cm | 5 cm | 7 cm | 14 cm
= $ABHD$ là hình chữ nhật nên $DH=5$, $HC=9-5=4$ (cm).
? Gấp một tờ giấy chữ nhật theo đường chéo. Phần hai lớp giấy chồng lên nhau có dạng
> tam giác cân | tam giác vuông | hình chữ nhật | tam giác đều
= Hai góc ở hai đầu đường chéo bằng nhau (so le trong và do gấp) nên là tam giác cân.
? Hình chữ nhật $ABCD$ có chu vi 28 cm, chu vi tam giác $ABC$ là 24 cm. Độ dài $BD$ là
> 10 cm | 14 cm | 4 cm | 12 cm
= $AB+BC=14$ nên $AC=24-14=10$; $BD=AC=10$ cm.
?? Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Kẻ $HD ⊥ AB$, $HE ⊥ AC$.
+ $AH=DE$. :: $ADHE$ là hình chữ nhật.
+ $∠ADE=∠C$. :: $∠ADE=∠DAH$ (tính chất hình chữ nhật), $∠DAH=∠C$ (cùng phụ với góc $B$).
- $DE // BC$. :: $∠ADE=∠C$, chỉ song song khi $∠B=∠C$.
- $ADHE$ là hình vuông với mọi tam giác $ABC$. :: Chỉ khi $AH$ là phân giác góc $A$.
?? Cho hình chữ nhật $ABCD$, $M$, $N$ là trung điểm của $AB$, $CD$.
+ $AMND$ là hình chữ nhật. :: $AM // DN$, $AM=DN$, $∠A=90°$.
+ $MN=AD$. :: Cạnh đối của hình chữ nhật $AMND$.
- $AMCN$ là hình chữ nhật. :: Là hình bình hành, góc $A$ của nó không vuông.
+ $AN=CM$. :: Cạnh đối của hình bình hành $AMCN$.
?= Tam giác $ABC$ vuông tại $A$, trung tuyến $AM$, $∠AMB=50°$. Tính $∠C$ (độ). :: 25
= $∠AMB$ là góc ngoài của tam giác cân $MAC$: $2∠C=50°$, $∠C=25°$.
?= Hình chữ nhật $ABCD$ có tia phân giác của góc $A$ cắt $CD$ tại $E$, $DE=5$ cm, $EC=3$ cm. Tính chu vi. :: 26 :: cm
= Tam giác $ADE$ vuông cân nên $AD=DE=5$; $CD=8$; chu vi $2*(8+5)=26$ (cm).
?= Hình chữ nhật $ABCD$ có $AH ⊥ BD$ tại $H$, $H$ là trung điểm của $OB$ ($O$ là giao điểm hai đường chéo), $AB=6$ cm. Tính $BD$. :: 12 :: cm
= Tam giác $ABO$ cân tại $A$ (đường cao là trung tuyến) và $OA=OB$ nên đều; $OB=6$, $BD=12$ (cm).
?= Tứ giác $ABCD$ có $∠A=∠B=∠C=90°$, $AB=9$, $AD=5$. Tính diện tích. :: 45
= Là hình chữ nhật, diện tích $9*5=45$.
?! Cho tam giác $ABC$ vuông tại $A$, $AB<AC$, đường cao $AH$, trung tuyến $AM$.<br>a) Chứng minh $∠BAH=∠C$.<br>b) Chứng minh $∠BAH=∠MAC$.
= a) $∠BAH$ và $∠C$ cùng phụ với góc $B$ nên bằng nhau.<br>b) $MA=MC$ (trung tuyến ứng với cạnh huyền) nên $∠MAC=∠C$. Vậy $∠BAH=∠MAC$.
?! Cho tứ giác $ABCD$ có $∠A=∠C=90°$. Gọi $O$ là trung điểm của $BD$.<br>a) Chứng minh $OA=OC$.<br>b) Gọi $I$ là trung điểm của $AC$. Chứng minh $OI ⊥ AC$ (khi $O$ khác $I$).
= a) Tam giác $ABD$ vuông tại $A$: $OA=\f{1}{2}BD$. Tam giác $CBD$ vuông tại $C$: $OC=\f{1}{2}BD$. Vậy $OA=OC$.<br>b) Tam giác $OAC$ cân tại $O$ có $OI$ là trung tuyến nên $OI ⊥ AC$.
?! Một bác nông dân cắm bốn cọc $A$, $B$, $C$, $D$ thành một mảnh vườn. Bác đo được $AB=CD=12$ m, $AD=BC=9$ m, $AC=15$ m, $BD=15$ m.<br>a) Mảnh vườn hình gì? Vì sao?<br>b) Tính chi phí rào quanh vườn, biết mỗi mét rào 65 nghìn đồng.
= a) Các cạnh đối bằng nhau nên $ABCD$ là hình bình hành, $AC=BD$ nên là hình chữ nhật.<br>b) Chu vi $2*(12+9)=42$ (m); chi phí $42*65=2730$ (nghìn đồng).
== nc 45
? Tam giác $ABC$ vuông tại $A$, đường cao $AH$, trung tuyến $AM$, $∠HAM=20°$. Góc nhọn nhỏ hơn của tam giác $ABC$ bằng
> 35° | 20° | 55° | 25°
= $∠AMH=70°=2∠C$ (góc ngoài tam giác cân) nên $∠C=35°$.
? Hình chữ nhật $ABCD$, $AE ⊥ BD$ tại $E$, $DE=\f{1}{3}EB$. Số đo góc $AOD$ ($O$ là giao điểm hai đường chéo) là
> 60° | 90° | 45° | 120°
= $DE=\f{1}{4}BD=\f{1}{2}DO$ nên $E$ là trung điểm của $DO$, $AD=AO=DO$, tam giác $AOD$ đều, góc bằng 60°.
? Điểm $M$ nằm trên cạnh $BC$ của tam giác $ABC$ vuông cân tại $A$ ($AB=8$ cm), $MD ⊥ AB$, $ME ⊥ AC$. Chu vi tứ giác $ADME$ là
> 16 cm | 8 cm | 24 cm | 32 cm
= $MD=DB$ nên $AD+DM=AB=8$; chu vi 16 cm.
? Tứ giác $ABCD$ có $∠B=∠D=90°$, $∠A=60°$, $M$ là trung điểm của $AC$. Số đo góc $BMD$ là
> 120° | 60° | 90° | 150°
= $∠BMC=2∠BAC$, $∠DMC=2∠DAC$ nên $∠BMD=2∠A=120°$.
? Trong các hình chữ nhật có chu vi 24 cm, hình có diện tích lớn nhất có diện tích
> 36 cm² | 32 cm² | 35 cm² | 24 cm²
= $x(12-x)=36-(x-6)^2<=36$.
? Hình chữ nhật $ABCD$ có $AB=2BC$. Điểm $E$ thuộc $AB$ sao cho $DE=DC$. Số đo góc $ADE$ là
> 60° | 45° | 30° | 75°
= Tam giác $ADE$ vuông tại $A$ có cạnh huyền $DE=2AD$ nên $∠AED=30°$, $∠ADE=60°$.
? Tam giác $ABC$ có $AB=AC$, $BD$ là đường cao, $M$ thuộc $BC$, $ME ⊥ AB$, $MF ⊥ AC$. Khẳng định nào đúng?
> $ME+MF=BD$ | $ME*MF=BD$ | $ME+MF=BC$ | $ME-MF=BD$
= Kẻ $MK ⊥ BD$: $MKDF$ là hình chữ nhật nên $MF=KD$; $△BEM=△MKB$ nên $ME=BK$. Vậy $ME+MF=BD$.
? Cho hình chữ nhật $ABCD$, các tia phân giác của bốn góc cắt nhau tạo thành hình có
> bốn góc vuông và bốn cạnh bằng nhau | bốn góc vuông, hai cạnh kề luôn khác nhau | bốn góc 60° | ba cạnh
= Các góc đều vuông, và do tính đối xứng hai đường chéo vuông góc nên bốn cạnh bằng nhau ($AB!=BC$).
?? Cho tam giác $ABC$ vuông tại $A$, $M$ là trung điểm của $BC$, $D$ đối xứng với $A$ qua $M$ ($M$ là trung điểm của $AD$).
+ $ABDC$ là hình chữ nhật. :: Hình bình hành có góc $A$ vuông.
+ $M$ cách đều bốn điểm $A$, $B$, $C$, $D$. :: $M$ là giao điểm hai đường chéo bằng nhau.
- $AM=\f{1}{3}BC$. :: $AM=\f{1}{2}BC$.
- Nếu $AB<AC$ thì $AD ⊥ BC$. :: Hai đường chéo chỉ vuông góc khi $AB=AC$.
?? Cho hình chữ nhật $ABCD$, $P$ là điểm trên đường chéo $BD$, $E$ thuộc tia đối của tia $PC$ với $PE=PC$. Kẻ $EH ⊥ AB$, $EK ⊥ AD$. ($O$ là giao điểm hai đường chéo.)
+ $P$ là trung điểm của $CE$. :: $P$ nằm giữa $C$, $E$ và $PE=PC$.
+ $AHEK$ là hình chữ nhật. :: Có ba góc vuông.
+ $HK=AE$. :: Hai đường chéo của hình chữ nhật.
- $AE=AC$ với mọi vị trí của $P$. :: Khi $P$ trùng với $O$ thì $E$ trùng với $A$.
?= Tam giác $ABC$ vuông tại $A$, $∠B=75°$, $BC=12$ cm. Tính đường cao $AH$. :: 3 :: cm
= Trung tuyến $AM=6$; $∠AMB=180°-2*75°=30°$; tam giác $AHM$ vuông có góc 30° nên $AH=\f{1}{2}AM=3$ (cm).
?= Hình chữ nhật $ABCD$ có $AB=12$, $AD=5$, $AC=13$. $M$ là trung điểm của $AC$. Tính chu vi tam giác $MAD$. :: 18
= $MA=MD=6,5$; chu vi $6,5+6,5+5=18$.
?= Tam giác $ABC$ có $∠A=45°$, đường cao $BD$, $CE$, $M$ là trung điểm của $BC$. Tính $∠DME$ (độ). :: 90
= $∠DME=180°-2∠A=90°$.
?! Cho tam giác $ABC$ vuông tại $A$, $D$ thuộc $BC$, $E$ và $F$ là hình chiếu của $D$ trên $AB$, $AC$, $I$ là trung điểm của $EF$.<br>a) Chứng minh $A$, $I$, $D$ thẳng hàng.<br>b) $H$ là chân đường cao kẻ từ $A$. Chứng minh $∠EHF=90°$.
= a) $AEDF$ có ba góc vuông nên là hình chữ nhật, hai đường chéo $AD$, $EF$ cắt nhau tại trung điểm mỗi đường. Vậy $I$ là trung điểm của $AD$: $A$, $I$, $D$ thẳng hàng.<br>b) Tam giác $AHD$ vuông tại $H$ có $HI$ là trung tuyến nên $HI=\f{1}{2}AD=\f{1}{2}EF$. Tam giác $EHF$ có trung tuyến $HI$ bằng nửa $EF$ nên vuông tại $H$.
?! Cho hình chữ nhật $ABCD$, kẻ $BH ⊥ AC$. Gọi $M$, $K$ là trung điểm của $AH$, $CD$, $N$ là trung điểm của $BH$. Biết $MN // AB$ và $MN=\f{1}{2}AB$.<br>a) Chứng minh $MNCK$ là hình bình hành.<br>b) Chứng minh $BM ⊥ MK$.
= a) $MN // AB // CK$, $MN=\f{1}{2}AB=\f{1}{2}CD=CK$ nên $MNCK$ là hình bình hành.<br>b) $MN // AB$, $AB ⊥ BC$ nên $MN ⊥ BC$. Tam giác $BMC$ có $BH ⊥ MC$, $MN ⊥ BC$, hai đường cao cắt nhau tại $N$ nên $CN ⊥ BM$. Mà $MK // CN$ nên $BM ⊥ MK$.
?! Cho tam giác $ABC$ có $∠A=90°$, $AB<AC$. Trên $AC$ lấy $D$ với $AD=AB$, $M$ là trung điểm của $BC$, $E$ là trung điểm của $BD$.<br>a) Tính $∠ADB$.<br>b) Chứng minh $AE ⊥ BD$ và $AE=\f{1}{2}BD$.
= a) Tam giác $ABD$ vuông cân tại $A$ nên $∠ADB=45°$.<br>b) $AE$ là trung tuyến của tam giác cân tại $A$ nên $AE ⊥ BD$; là trung tuyến ứng với cạnh huyền nên $AE=\f{1}{2}BD$.
?! Chứng minh rằng trong hình chữ nhật $ABCD$, nếu $M$ là điểm bất kì trên cạnh $AB$ thì tổng khoảng cách từ $M$ đến hai đường chéo không đổi.
= Gọi $O$ là giao điểm hai đường chéo, $ME ⊥ OA$, $MF ⊥ OB$.<br>$S_{OAB}=S_{MOA}+S_{MOB}=\f{1}{2}OA*ME+\f{1}{2}OB*MF=\f{1}{2}OA*(ME+MF)$ vì $OA=OB$.<br>Suy ra $ME+MF=\f{2S_{OAB}}{OA}$, không phụ thuộc vị trí của $M$.
""")
