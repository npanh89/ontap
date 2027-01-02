from t8 import doc
KEY, PHIEU, BAI_TAP = doc(37, r"""
== I. Hình thành kiến thức
# c pc Hoạt động 1. Hình đồng dạng phối cảnh
Từ điểm $O$, trên các tia $OA$, $OB$, $OC$ lấy $A'$, $B'$, $C'$ sao cho $OA'=2OA$, $OB'=2OB$, $OC'=2OC$.@hinh("O 0 0;A 2 2;B 1.7 0.1;C 3 0.7;A' 4 4;B' 3.4 0.2;C' 6 1.4","ABCA A'B'C'A'",dut="OA' OB' OC'",w=320,vt="O:l;B:b;B':b")@
| a) $\f{OA'}{OA}=\f{OB'}{OB}=\f{OC'}{OC}=$ [[2|1/2|4]].
| b) Theo định lí Thalès đảo, $A'B'$ [[song song với|vuông góc với|cắt]] $AB$.
| c) $\f{A'B'}{AB}=$ [[2|1/2|4]] nên tam giác $A'B'C'$ [[đồng dạng|không đồng dạng]] với tam giác $ABC$.
! Hình $H'$ tạo bởi các điểm $M'$ trên tia $OM$ sao cho $OM'=k*OM$ ($k>0$, $M$ chạy trên hình $H$) gọi là hình <b>đồng dạng phối cảnh</b> với $H$; $O$ là <b>tâm phối cảnh</b>, $k$ là <b>tỉ số đồng dạng</b> (tỉ số vị tự).
# c pt Hoạt động 2. Phóng to và thu nhỏ
Hình $H'$ đồng dạng phối cảnh với $H$ theo tỉ số $k$.
- a) $k=3$ :: [[H' là hình phóng to của H|H' là hình thu nhỏ của H|H' bằng H]]
- b) $k=0,4$ :: [[H' là hình thu nhỏ của H|H' là hình phóng to của H|H' bằng H]]
- c) $k=1$ :: [[H' bằng H|H' là hình phóng to của H|H' là hình thu nhỏ của H]]
! $k>1$: phóng to. $k<1$: thu nhỏ. Mọi độ dài nhân với $k$, số đo góc giữ nguyên.
# c dd Hoạt động 3. Hình đồng dạng
Hai hình gọi là đồng dạng nếu hình này <b>bằng</b> một hình phóng to hoặc thu nhỏ của hình kia. Các cặp hình sau có luôn đồng dạng không?
- a) Hai hình vuông bất kì :: [[Luôn đồng dạng|Chưa chắc đồng dạng]]
- b) Hai hình tròn bất kì :: [[Luôn đồng dạng|Chưa chắc đồng dạng]]
- c) Hai hình chữ nhật bất kì :: [[Chưa chắc đồng dạng|Luôn đồng dạng]]
- d) Hai tam giác đều bất kì :: [[Luôn đồng dạng|Chưa chắc đồng dạng]]
- e) Hai hình thoi bất kì :: [[Chưa chắc đồng dạng|Luôn đồng dạng]]
! Hai hình đồng dạng có cùng hình dạng nhưng kích thước có thể khác nhau.
== II. Luyện tập
# c b1 Bài 1. Tính độ dài và diện tích
Hình chữ nhật $ABCD$ có $AB=4$ cm, $BC=3$ cm. Hình chữ nhật $A'B'C'D'$ đồng dạng phối cảnh với nó theo tỉ số $k=\f{5}{2}$.
| a) $A'B'=$ [[10 cm|6,5 cm|1,6 cm]]; $B'C'=$ [[7,5 cm|5,5 cm|1,2 cm]].
| b) Tỉ số chu vi của hình mới và hình cũ là [[5/2|25/4|2/5]].
| c) Tỉ số diện tích của hình mới và hình cũ là [[25/4|5/2|5]].
! Chu vi nhân với $k$, diện tích nhân với $k^2$.
# v b2 Bài 2. Vẽ hình phóng to
Cho tam giác $ABC$ và điểm $O$ nằm ngoài tam giác. Nêu cách vẽ tam giác $A'B'C'$ đồng dạng phối cảnh với tam giác $ABC$, tâm phối cảnh $O$, tỉ số 3.
> Vẽ các tia $OA$, $OB$, $OC$.<br>Trên các tia đó lấy $A'$, $B'$, $C'$ sao cho $OA'=3OA$, $OB'=3OB$, $OC'=3OC$.<br>Nối $A'$, $B'$, $C'$ ta được tam giác cần vẽ. Kiểm tra: $A'B' // AB$ và $A'B'=3AB$.
# v b3 Bài 3. Hai khung ảnh
Ảnh cỡ 10 cm x 15 cm và khung ảnh cỡ 13 cm x 18 cm có đồng dạng không? Nếu phóng ảnh để chiều rộng bằng 13 cm thì chiều dài là bao nhiêu?
> $\f{13}{10}=1,3$; $\f{18}{15}=1,2$ khác nhau nên hai hình không đồng dạng.<br>Phóng ảnh theo tỉ số $1,3$ thì chiều dài là $15*1,3=19,5$ (cm).
== III. Vận dụng
# v vd Bài 4. Bản vẽ căn phòng
Trên bản vẽ tỉ lệ 1 : 50, một căn phòng hình chữ nhật có kích thước 12 cm x 9 cm. Tính diện tích thật của căn phòng và số gạch vuông cạnh 60 cm cần để lát kín nền.
> Kích thước thật: $12*50=600$ cm $=6$ m; $9*50=450$ cm $=4,5$ m.<br>Diện tích: $6*4,5=27$ (m²).<br>Mỗi viên gạch: $0,6*0,6=0,36$ (m²). Theo diện tích cần $27:0,36=75$ viên. Chiều 4,5 m ứng với $7,5$ viên nên có một hàng phải cắt gạch, thực tế nên mua dư vài viên.
""", r"""
== cb 40
? Hình $H'$ đồng dạng phối cảnh với hình $H$, tâm $O$, tỉ số 3. Điểm $M$ của $H$ tương ứng với $M'$. Khi đó
> $OM'=3OM$ | $OM=3OM'$ | $OM'=OM+3$ | $MM'=3OM$
= Theo định nghĩa, $M'$ thuộc tia $OM$ và $OM'=3OM$.
? Hai hình nào sau đây luôn đồng dạng?
> Hai hình tròn | Hai hình chữ nhật | Hai hình bình hành | Hai tam giác cân
= Mọi hình tròn đều là hình phóng to hoặc thu nhỏ của nhau.
? Hai hình nào sau đây <b>chưa chắc</b> đồng dạng?
> Hai hình thoi | Hai hình vuông | Hai tam giác đều | Hai hình lục giác đều
= Hai hình thoi có thể có các góc khác nhau.
? Hình $H'$ là hình thu nhỏ của $H$ theo tỉ số $\f{1}{4}$. Đoạn thẳng dài 20 cm trong $H$ ứng với đoạn thẳng trong $H'$ dài
> 5 cm | 80 cm | 16 cm | 4 cm
= $20*\f{1}{4}=5$ (cm).
? Khi phóng to một tam giác theo tỉ số 2, số đo các góc
> không đổi | gấp đôi | giảm một nửa | gấp bốn lần
= Hình phóng to đồng dạng với hình ban đầu nên số đo các góc không đổi.
? Hình chữ nhật 2 cm x 5 cm đồng dạng với hình chữ nhật
> 6 cm x 15 cm | 4 cm x 7 cm | 3 cm x 6 cm | 5 cm x 8 cm
= $\f{6}{2}=\f{15}{5}=3$ nên đồng dạng với hình chữ nhật 6 cm x 15 cm.
? Hình vuông cạnh 3 cm được phóng to thành hình vuông cạnh 12 cm. Tỉ số phóng to là
> 4 | 9 | 16 | $\f{1}{4}$
= $\f{12}{3}=4$.
? Hình tròn bán kính 2 cm phóng to theo tỉ số 3. Bán kính hình tròn mới là
> 6 cm | 5 cm | 18 cm | 1,5 cm
= $2*3=6$ (cm).
? Phóng to một hình theo tỉ số 2 thì diện tích hình đó
> gấp 4 lần | gấp 2 lần | gấp 8 lần | không đổi
= Diện tích nhân với $2^2=4$.
? Trong hình, $B'C'$ đồng dạng phối cảnh với $BC$, tâm $A$. Tỉ số đồng dạng là@hinh("A 1.6 3;B 0.8 1.5;C 2.6 1.5;B' 0 0;C' 3.6 0","AB' AC' BC B'C'",ghi="AB:3;BB':3",vt="B:l;C:r")@
> $2$ | $1$ | $\f{1}{2}$ | $3$
= $\f{AB'}{AB}=\f{3+3}{3}=2$.
? Bản đồ tỉ lệ 1 : 1000. Con đường dài 7 cm trên bản đồ thì thực tế dài
> 70 m | 7 m | 700 m | 7 000 m
= $7*1000=7000$ cm $=70$ m.
? Hình đồng dạng phối cảnh với đoạn thẳng $AB=6$ cm theo tỉ số $\f{2}{3}$ là đoạn thẳng dài
> 4 cm | 9 cm | 2 cm | 3 cm
= $6*\f{2}{3}=4$ (cm).
? Ảnh gốc 800 x 600 điểm ảnh. Ảnh nào sau đây là ảnh thu nhỏ không bị méo?
> 400 x 300 | 400 x 200 | 600 x 400 | 500 x 300
= $\f{400}{800}=\f{300}{600}=\f{1}{2}$ nên ảnh 400 x 300 không bị méo.
? $A'$, $B'$ lần lượt là trung điểm của $OA$, $OB$. Đoạn $A'B'$ là hình đồng dạng phối cảnh của $AB$ với tâm $O$, tỉ số
> $\f{1}{2}$ | $2$ | $\f{1}{4}$ | $1$
= $OA'=\f{1}{2}OA$, $OB'=\f{1}{2}OB$ nên tỉ số là $\f{1}{2}$.
?? Tam giác $A'B'C'$ đồng dạng phối cảnh với tam giác $ABC$, tâm $O$ nằm ngoài tam giác, tỉ số $k=3$.
+ $A'B' // AB$. :: $\f{OA'}{OA}=\f{OB'}{OB}=3$, theo định lí Thalès đảo.
+ $B'C'=3BC$. :: Tỉ số đồng dạng bằng 3.
- $∠A'=3∠A$. :: Các góc tương ứng bằng nhau.
+ Ba đường thẳng $AA'$, $BB'$, $CC'$ cùng đi qua $O$. :: $A'$, $B'$, $C'$ thuộc các tia $OA$, $OB$, $OC$.
?? Mỗi khẳng định sau đúng hay sai?
+ Hai hình bằng nhau thì đồng dạng. :: Tỉ số đồng dạng bằng 1.
- Hai hình đồng dạng thì bằng nhau. :: Kích thước có thể khác nhau.
+ Nếu hai hình chữ nhật đồng dạng thì tỉ số chiều dài và chiều rộng của chúng bằng nhau. :: $\f{a'}{a}=\f{b'}{b}$ nên $\f{a'}{b'}=\f{a}{b}$.
- Hai tam giác vuông bất kì luôn đồng dạng. :: Các góc nhọn có thể khác nhau.
?= Hình vuông cạnh 5 cm được phóng to theo tỉ số 1,8. Tính cạnh hình vuông mới. :: 9 :: cm
= $5*1,8=9$ (cm).
?= $M'$ thuộc tia $OM$, $OM=4$ cm, $OM'=14$ cm. Tính tỉ số phối cảnh tâm $O$ của $M'$ so với $M$. :: 3,5
= $k=\f{14}{4}=3,5$.
?= Mô hình ô tô tỉ lệ 1 : 24 dài 18 cm. Chiếc ô tô thật dài bao nhiêu mét? :: 4,32 :: m
= $18*24=432$ cm $=4,32$ m.
?= Hai hình đồng dạng có tỉ số $\f{1}{3}$. Hình nhỏ có chu vi 14 cm. Tính chu vi hình lớn. :: 42 :: cm
= Chu vi hình lớn: $14*3=42$ (cm).
?! Cho tam giác $ABC$ có $AB=3$ cm, $BC=5$ cm, $CA=6$ cm. Tam giác $A'B'C'$ đồng dạng phối cảnh với tam giác $ABC$ theo tỉ số 1,5. Tính độ dài các cạnh và chu vi tam giác $A'B'C'$.
= $A'B'=3*1,5=4,5$ (cm); $B'C'=5*1,5=7,5$ (cm); $C'A'=6*1,5=9$ (cm).<br>Chu vi: $4,5+7,5+9=21$ (cm).
?! Các cặp hình chữ nhật sau có đồng dạng không?<br>a) 4 cm x 6 cm và 10 cm x 15 cm; &nbsp; b) 5 cm x 8 cm và 7 cm x 10 cm.
= a) $\f{10}{4}=\f{15}{6}=2,5$: đồng dạng.<br>b) $\f{7}{5}=1,4$; $\f{10}{8}=1,25$: không đồng dạng.
?! Cho tam giác $ABC$, $M$ là trung điểm của $AB$, $N$ là trung điểm của $AC$. Chỉ ra tâm phối cảnh và tỉ số để:<br>a) $MN$ là hình đồng dạng phối cảnh của $BC$;<br>b) $BC$ là hình đồng dạng phối cảnh của $MN$.
= a) Tâm $A$, vì $AM=\f{1}{2}AB$, $AN=\f{1}{2}AC$ nên tỉ số là $\f{1}{2}$.<br>b) Tâm $A$, $AB=2AM$, $AC=2AN$ nên tỉ số là 2.
== lt 45
? Hình chữ nhật có chu vi 28 cm, diện tích 48 cm² được phóng to theo tỉ số 2,5. Diện tích hình mới là
> 300 cm² | 120 cm² | 240 cm² | 175 cm²
= $48*2,5^2=48*6,25=300$ (cm²).
? Hai hình tròn có diện tích $9π$ cm² và $49π$ cm². Tỉ số đồng dạng của hình nhỏ và hình lớn là
> $\f{3}{7}$ | $\f{9}{49}$ | $\f{7}{3}$ | $\f{3}{49}$
= Bán kính là 3 cm và 7 cm nên tỉ số là $\f{3}{7}$.
? Một mảnh đất có diện tích 2 400 m². Trên bản đồ tỉ lệ 1 : 200, mảnh đất có diện tích
> 600 cm² | 12 cm² | 1 200 cm² | 60 cm²
= Diện tích trên bản đồ: $\f{2400}{200^2}=0,06$ (m²) $=600$ cm².
? Hai hình chữ nhật đồng dạng, hình thứ nhất 8 cm x 12 cm, hình thứ hai có chu vi 60 cm. Kích thước hình thứ hai là
> 12 cm x 18 cm | 10 cm x 20 cm | 16 cm x 24 cm | 14 cm x 16 cm
= Chu vi hình thứ nhất 40 cm, tỉ số $\f{60}{40}=1,5$. Kích thước: 12 cm x 18 cm.
? $O$ là giao điểm hai đường chéo của hình vuông $ABCD$; $M$, $N$, $P$, $Q$ là trung điểm của $OA$, $OB$, $OC$, $OD$. Diện tích $ABCD$ là 64 cm². Diện tích $MNPQ$ là
> 16 cm² | 32 cm² | 8 cm² | 4 cm²
= $MNPQ$ đồng dạng phối cảnh với $ABCD$, tâm $O$, tỉ số $\f{1}{2}$. Diện tích $64*\f{1}{4}=16$ (cm²).
? Một bức ảnh được phóng to theo tỉ số 2 rồi lại thu nhỏ theo tỉ số $\f{3}{4}$. Ảnh cuối so với ảnh ban đầu có tỉ số
> 1,5 | 2,75 | $\f{8}{3}$ | 1,25
= $2*\f{3}{4}=1,5$.
? Tăng mỗi cạnh của một hình thêm 20% (giữ nguyên hình dạng) thì diện tích tăng
> 44% | 20% | 40% | 120%
= Tỉ số $1,2$; diện tích nhân $1,2^2=1,44$, tức là tăng 44%.
? Tam giác $ABC$ có diện tích 20 cm². Tam giác $A'B'C'$ đồng dạng phối cảnh với nó, tâm $O$, $OA=5$ cm, $AA'=10$ cm ($A$ nằm giữa $O$ và $A'$). Diện tích tam giác $A'B'C'$ là
> 180 cm² | 80 cm² | 60 cm² | 40 cm²
= $OA'=15$ cm, $k=3$. Diện tích $20*9=180$ (cm²).
? Máy chiếu đặt cách màn 2 m cho hình rộng 1,5 m. Muốn hình rộng 2,4 m (không đổi chế độ thu phóng) phải đặt máy cách màn
> 3,2 m | 2,9 m | 3 m | 1,25 m
= Tỉ số $\f{2,4}{1,5}=1,6$; khoảng cách $2*1,6=3,2$ (m).
? Tờ giấy chữ nhật có chiều dài $a$, chiều rộng $b$. Gấp đôi theo chiều dài được tờ giấy đồng dạng với tờ ban đầu. Khi đó
> $a^2=2b^2$ | $a=2b$ | $a^2=b^2$ | $a=b+2$
= Tờ mới có cạnh dài $b$, cạnh ngắn $\f{a}{2}$: $\f{a}{b}=\f{b}{a:2}$ nên $a^2=2b^2$.
?? Bản vẽ ngôi nhà tỉ lệ 1 : 100.
+ Phòng khách dài 6 m thì trên bản vẽ dài 6 cm. :: $600:100=6$ cm.
- Phòng có diện tích 24 cm² trên bản vẽ thì thực tế rộng 2 400 m². :: $24*100^2=240000$ cm² $=24$ m².
+ Góc nhà vuông thì trên bản vẽ cũng vuông. :: Số đo góc không đổi.
- Cửa cao 2,2 m thì trên bản vẽ cao 22 cm. :: $220:100=2,2$ cm.
?? Hình $H$ được phóng to theo tỉ số $k$ thành $H'$, diện tích $H'$ gấp 9 lần diện tích $H$.
+ $k=3$. :: $k^2=9$ và $k>0$.
- Chu vi của $H'$ gấp 9 lần chu vi của $H$. :: Gấp 3 lần.
+ $H$ là hình thu nhỏ của $H'$ theo tỉ số $\f{1}{3}$. :: Tỉ số nghịch đảo.
- Mỗi góc của $H'$ lớn gấp 3 lần góc tương ứng của $H$. :: Các góc bằng nhau.
?= Hai hình vuông có diện tích 16 cm² và 100 cm². Tính tỉ số phóng to từ hình nhỏ thành hình lớn. :: 2,5
= Cạnh 4 cm và 10 cm, tỉ số $\f{10}{4}=2,5$.
?= Khu vườn trên bản đồ tỉ lệ 1 : 500 là hình chữ nhật 6 cm x 4 cm. Tính diện tích thật của khu vườn. :: 600 :: m²
= Kích thước thật: $6*500=3000$ cm $=30$ m; $4*500=2000$ cm $=20$ m. Diện tích $30*20=600$ (m²).
?= Tam giác $A'B'C'$ đồng dạng phối cảnh với tam giác $ABC$ tâm $O$, $OB=6$ cm, $BB'=3$ cm ($B$ nằm giữa $O$ và $B'$), $AC=8$ cm. Tính $A'C'$. :: 12 :: cm
= $OB'=9$ cm, $k=\f{9}{6}=1,5$, $A'C'=8*1,5=12$ (cm).
?= Hai hình chữ nhật đồng dạng, hiệu hai chiều dài là 6 cm, tỉ số đồng dạng hình nhỏ so với hình lớn là $\f{3}{5}$. Tính chiều dài hình lớn. :: 15 :: cm
= Chiều dài hình lớn $x$: $x-\f{3}{5}x=6$, $\f{2}{5}x=6$, $x=15$.
?! Cho hình vuông $ABCD$ cạnh 4 cm. Lấy $A$ làm tâm phối cảnh, vẽ hình đồng dạng phối cảnh $AB'C'D'$ theo tỉ số 1,5.<br>a) Nêu vị trí của $B'$, $C'$, $D'$.<br>b) Tính diện tích phần nằm ngoài hình vuông $ABCD$ và trong hình vuông $AB'C'D'$.
= a) $B'$ thuộc tia $AB$, $AB'=6$ cm; $D'$ thuộc tia $AD$, $AD'=6$ cm; $C'$ thuộc tia $AC$, $AC'=1,5AC$.<br>b) $6^2-4^2=36-16=20$ (cm²).
?! Một tấm áp phích đồng dạng với tờ giấy 21 cm x 30 cm, chiều rộng áp phích là 84 cm.<br>a) Tính chiều dài áp phích.<br>b) In tờ giấy hết 2 nghìn đồng. Nếu giá in tỉ lệ thuận với diện tích thì in áp phích hết bao nhiêu?
= a) Tỉ số $\f{84}{21}=4$, chiều dài $30*4=120$ (cm).<br>b) Diện tích gấp $4^2=16$ lần, giá $2*16=32$ (nghìn đồng).
?! Cho tam giác $ABC$ có ba trung tuyến $AM$, $BN$, $CP$ cắt nhau tại $G$. Gọi $D$, $E$, $F$ là trung điểm của $GA$, $GB$, $GC$.<br>a) Chứng minh tam giác $DEF$ đồng dạng phối cảnh với tam giác $ABC$.<br>b) Chứng minh $△DEF=△MNP$.
= a) $D$, $E$, $F$ thuộc các tia $GA$, $GB$, $GC$ và $GD=\f{1}{2}GA$, $GE=\f{1}{2}GB$, $GF=\f{1}{2}GC$. Vậy tam giác $DEF$ đồng dạng phối cảnh với tam giác $ABC$, tâm $G$, tỉ số $\f{1}{2}$.<br>b) $DE=\f{1}{2}AB=MN$, $EF=\f{1}{2}BC=NP$, $DF=\f{1}{2}AC=MP$ (đường trung bình). Vậy $△DEF=△MNP$ (c.c.c).
== nc 50
? Một cái bánh tròn đường kính 20 cm giá 80 nghìn đồng, bánh cùng loại đường kính 30 cm (cùng độ dày) nên có giá bao nhiêu để giá mỗi cm² như nhau?
> 180 nghìn đồng | 120 nghìn đồng | 160 nghìn đồng | 240 nghìn đồng
= Tỉ số $1,5$, diện tích gấp $2,25$ lần: $80*2,25=180$ (nghìn đồng).
? Chia tam giác $ABC$ bởi đường thẳng song song với $BC$ thành hai phần có diện tích bằng nhau. Tỉ số đồng dạng của tam giác nhỏ và tam giác $ABC$ là
> $\f{\sqrt{2}}{2}$ | $\f{1}{2}$ | $\f{1}{4}$ | $\f{2}{3}$
= $k^2=\f{1}{2}$ nên $k=\f{1}{\sqrt{2}}=\f{\sqrt{2}}{2}$.
? Khung tranh hình chữ nhật 30 cm x 40 cm, viền rộng đều $x$ cm ($x>0$) bao quanh bên ngoài. Hình chữ nhật cả viền và hình ban đầu
> không đồng dạng | luôn đồng dạng | đồng dạng khi $x=5$ | đồng dạng khi $x=10$
= Nếu đồng dạng thì $\f{30+2x}{30}=\f{40+2x}{40}$, suy ra $x=0$. Vì $x>0$ nên không đồng dạng.
? Bản đồ tỉ lệ 1 : 20 000. Hồ nước trên bản đồ có diện tích 15 cm². Diện tích thật của hồ là
> 60 ha | 6 ha | 30 ha | 600 ha
= $15*20000^2=6000000000$ cm² $=600000$ m² $=60$ ha.
? Hình chữ nhật $ABCD$ được chia thành hình vuông cạnh $b$ và hình chữ nhật nhỏ đồng dạng với $ABCD$. Chiều dài $a$, chiều rộng $b$ thỏa mãn
> $a^2-ab-b^2=0$ | $a^2+ab-b^2=0$ | $a^2=2b^2$ | $a=2b$
= Hình nhỏ có kích thước $b$ và $a-b$: $\f{a}{b}=\f{b}{a-b}$, $a^2-ab=b^2$.
? Tam giác $ABC$ có diện tích 50 cm². Lấy $D$, $E$ trên $AB$, $AC$ sao cho $DE // BC$ và $\f{AD}{DB}=\f{3}{2}$. Diện tích hình thang $DECB$ là
> 32 cm² | 18 cm² | 20 cm² | 30 cm²
= $\f{AD}{AB}=\f{3}{5}$, diện tích $ADE$ là $50*\f{9}{25}=18$, hình thang là $50-18=32$ (cm²).
? Bóng của một tấm bìa tròn bán kính 10 cm in trên tường (tấm bìa song song với tường), nguồn sáng nhỏ cách bìa 40 cm, cách tường 2 m. Bán kính của bóng là
> 50 cm | 40 cm | 60 cm | 20 cm
= Tâm phối cảnh là nguồn sáng, $k=\f{200}{40}=5$, bán kính bóng $50$ cm.
? Phóng to một hình theo tỉ số $k$ thì diện tích tăng thêm 300%. Giá trị của $k$ là
> 2 | 3 | 4 | $\sqrt{3}$
= Diện tích mới bằng 400% diện tích cũ, $k^2=4$, $k=2$.
?? Từ hình $H$, phóng to theo tỉ số 3 tâm $O$ được $H_1$, rồi thu nhỏ $H_1$ theo tỉ số $\f{1}{2}$ cùng tâm $O$ được $H_2$.
+ $H_2$ đồng dạng phối cảnh với $H$, tâm $O$, tỉ số 1,5. :: $OM_2=\f{1}{2}*3OM=1,5OM$.
+ Diện tích $H_2$ gấp 2,25 lần diện tích $H$. :: $1,5^2=2,25$.
- Nếu thu nhỏ trước rồi phóng to sau thì kết quả khác đi. :: $3*\f{1}{2}=\f{1}{2}*3$ nên kết quả như nhau.
- Chu vi của $H_2$ bằng nửa chu vi của $H$. :: Gấp 1,5 lần.
?? Cho hình thang $ABCD$ ($AB // CD$), $AB=4$, $CD=10$, hai đường chéo cắt nhau tại $O$, hai đường thẳng $AD$ và $BC$ cắt nhau tại $S$.
+ $CD$ là hình đồng dạng phối cảnh của $AB$ với tâm $S$, tỉ số 2,5. :: $\f{SD}{SA}=\f{SC}{SB}=\f{10}{4}$.
- Với tâm $S$, $AB$ là hình đồng dạng phối cảnh của $CD$ với tỉ số 2,5. :: Tỉ số là $\f{4}{10}=0,4$.
+ $\f{OC}{OA}=\f{5}{2}$. :: $△OCD∽△OAB$.
- Diện tích tam giác $SAB$ bằng $\f{2}{5}$ diện tích tam giác $SDC$. :: Tỉ số diện tích là $\f{4}{25}$.
?= Nguồn sáng nhỏ cách bìa 30 cm, bìa song song với tường. Bóng của bìa có diện tích gấp 16 lần diện tích bìa. Bìa cách tường bao nhiêu xentimét? :: 90 :: cm
= $k=4$, nguồn sáng cách tường $30*4=120$ (cm), bìa cách tường $120-30=90$ (cm).
?= Hai khu vườn đồng dạng có tổng diện tích 1 300 m², tỉ số đồng dạng $\f{2}{3}$. Tính diện tích khu vườn lớn. :: 900 :: m²
= Tỉ số diện tích $\f{4}{9}$; khu lớn: $1300:13*9=900$ (m²).
?= Giảm mỗi kích thước của một bức ảnh đi 10% (giữ nguyên hình dạng) thì diện tích giảm bao nhiêu phần trăm? :: 19 :: %
= $0,9^2=0,81$; giảm $1-0,81=0,19=19%$.
?! Cho tam giác $ABC$ nhọn. Nêu cách dựng hình vuông $MNPQ$ có $M$, $N$ thuộc $BC$, $P$ thuộc $AC$, $Q$ thuộc $AB$ bằng cách dùng hình đồng dạng phối cảnh.
= Lấy điểm $Q'$ trên $AB$, kẻ $Q'M' ⊥ BC$ tại $M'$, dựng hình vuông $M'N'P'Q'$ có $N'$ thuộc tia $M'C$.<br>Tia $BP'$ cắt $AC$ tại $P$. Kẻ $PN ⊥ BC$ tại $N$, kẻ $PQ // BC$ ($Q$ thuộc $AB$), kẻ $QM ⊥ BC$ tại $M$.<br>Vì $\f{BP}{BP'}=\f{PN}{P'N'}=\f{PQ}{P'Q'}$ và $P'N'=P'Q'$ nên $PN=PQ$. Tứ giác $MNPQ$ là hình chữ nhật có hai cạnh kề bằng nhau nên là hình vuông, đồng dạng phối cảnh với $M'N'P'Q'$, tâm $B$.
?! Giấy khổ A có tính chất: cắt đôi theo chiều dài thì được khổ tiếp theo đồng dạng với khổ cũ. Khổ A0 có diện tích 1 m².<br>a) Tính tỉ số chiều dài và chiều rộng.<br>b) Tính diện tích tờ A4 (theo cm²).<br>c) Muốn phóng một trang A4 lên khổ A3 thì mỗi kích thước phải nhân với bao nhiêu?
= a) Gọi chiều dài $a$, chiều rộng $b$: $\f{a}{b}=\f{b}{a:2}$, $a^2=2b^2$ nên $\f{a}{b}=\sqrt{2}$.<br>b) Từ A0 đến A4 cắt đôi 4 lần: $10000:16=625$ (cm²).<br>c) Diện tích A3 gấp 2 lần A4 nên $k^2=2$, $k=\sqrt{2}≈1,41$ (máy photocopy ghi 141%).
?! Cho tam giác $ABC$, điểm $O$ nằm trong tam giác. Gọi $A'$, $B'$, $C'$ lần lượt thuộc các đoạn $OA$, $OB$, $OC$ sao cho $\f{OA'}{OA}=\f{OB'}{OB}=\f{OC'}{OC}=\f{2}{3}$.<br>a) Chứng minh tam giác $A'B'C'$ đồng dạng với tam giác $ABC$.<br>b) Tính tỉ số diện tích phần nằm giữa hai tam giác và diện tích tam giác $ABC$.
= a) $A'$, $B'$, $C'$ thuộc các tia $OA$, $OB$, $OC$ với cùng tỉ số $\f{2}{3}$ nên tam giác $A'B'C'$ đồng dạng phối cảnh với tam giác $ABC$.<br>b) Diện tích tam giác $A'B'C'$ bằng $\f{4}{9}$ diện tích tam giác $ABC$, phần nằm giữa bằng $1-\f{4}{9}=\f{5}{9}$ diện tích tam giác $ABC$.
?! Một bể cá cảnh mô hình làm theo tỉ lệ 1 : 20 của hồ thật hình chữ nhật. Mặt nước mô hình có diện tích 0,5 m², chiều dài gấp đôi chiều rộng.<br>a) Tính kích thước mặt nước của mô hình và của hồ thật.<br>b) Người ta rải sỏi một lối đi rộng đều 1 m bao quanh hồ thật. Tính diện tích lối đi.
= a) Chiều rộng mô hình $x$ (m): $2x*x=0,5$, $x^2=0,25$, $x=0,5$. Mô hình 1 m x 0,5 m, hồ thật 20 m x 10 m.<br>b) $(20+2)*(10+2)-20*10=264-200=64$ (m²).
""")
