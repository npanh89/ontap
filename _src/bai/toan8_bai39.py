from t8 import doc
KEY, PHIEU, BAI_TAP = doc(39, r"""
== I. Hình thành kiến thức
# c nb Hoạt động 1. Nhận biết hình chóp tứ giác đều
Hình chóp tứ giác đều $S.ABCD$ có đáy là hình vuông, $O$ là giao điểm hai đường chéo của đáy, $M$ là trung điểm của $BC$.@chop4(them="M")@
- a) Đường cao :: [[SO|SM|SA|OM]]
- b) Trung đoạn :: [[SM|SO|SC|AC]]
- c) Số mặt bên :: [[4|3|5|8]]
- d) Số cạnh (cả cạnh đáy và cạnh bên) :: [[8|4|6|12]]
- e) Các mặt bên là :: [[tam giác cân bằng nhau|hình vuông|tam giác vuông|hình thang cân]]
! Hình chóp tứ giác đều có đáy là hình vuông, bốn cạnh bên bằng nhau, bốn mặt bên là các tam giác cân bằng nhau có chung đỉnh. Chân đường cao trùng với giao điểm hai đường chéo của đáy.
# c xq Hoạt động 2. Diện tích xung quanh
Hình chóp tứ giác đều có cạnh đáy 6 cm, trung đoạn 5 cm.
| a) Diện tích một mặt bên là [[15|30|11]] cm², bốn mặt bên là [[60|45|120]] cm².
| b) Nửa chu vi đáy $p=$ [[12|24|18]] cm; $p*d=$ [[60|120|30]] cm².
| c) Diện tích đáy là [[36|24|12]] cm² nên diện tích toàn phần là [[96|60|84]] cm².
! $S_{xq}=p*d$ ($p$: nửa chu vi đáy, $d$: trung đoạn).
# c tt Hoạt động 3. Thể tích
Hình chóp tứ giác đều có cạnh đáy 6 cm, chiều cao 4 cm.
| a) Diện tích đáy: $S=$ [[36|24|12]] cm².
| b) $V=\f{1}{3}*S*h=$ [[48|144|72]] cm³.
| c) Trung đoạn: $d^2=h^2+OM^2=4^2+3^2$ nên $d=$ [[5|7|25]] cm.
! $V=\f{1}{3}*S*h$. Ba đoạn $SO$, $OM$, $SM$ tạo thành tam giác vuông tại $O$, trong đó $OM$ bằng nửa cạnh đáy.
== II. Luyện tập
# c b1 Bài 1. Điền kết quả
Hình chóp tứ giác đều có cạnh đáy $a$, trung đoạn $d$, chiều cao $h$.
- a) $a=5$ cm, $d=8$ cm, diện tích xung quanh :: [[80 cm²|160 cm²|40 cm²]]
- b) $a=10$ cm, $h=12$ cm, thể tích :: [[400 cm³|1 200 cm³|600 cm³]]
- c) $a=10$ cm, $h=12$ cm, trung đoạn :: [[13 cm|17 cm|22 cm]]
- d) $a=3$ cm, $V=12$ cm³, chiều cao :: [[4 cm|12 cm|9 cm]]
# v b2 Bài 2. Tính từ cạnh bên
Hình chóp tứ giác đều $S.ABCD$ có cạnh đáy 12 cm, cạnh bên 10 cm. Tính trung đoạn, diện tích xung quanh và diện tích toàn phần.
> Gọi $M$ là trung điểm của $BC$: $BM=6$ cm, $SM^2=10^2-6^2=64$, $SM=8$ (cm).<br>$S_{xq}=\f{12*4}{2}*8=192$ (cm²).<br>Diện tích toàn phần: $192+12^2=336$ (cm²).
# v b3 Bài 3. Tìm chỗ sai
Hình chóp tứ giác đều có cạnh đáy 8 cm, chiều cao 3 cm. Bạn An tính $S_{xq}=16*3=48$ cm². An sai ở đâu? Sửa lại.
> An dùng chiều cao của hình chóp thay cho trung đoạn.<br>Trung đoạn: $d^2=3^2+4^2=25$, $d=5$ (cm).<br>$S_{xq}=16*5=80$ (cm²).
== III. Vận dụng
# v vd Bài 4. Kim tự tháp kính
Một mô hình kim tự tháp dạng hình chóp tứ giác đều có cạnh đáy 30 m, chiều cao 20 m.<br>a) Tính thể tích khoảng không bên trong.<br>b) Tính diện tích kính phủ bốn mặt bên.
> a) $V=\f{1}{3}*30^2*20=6000$ (m³).<br>b) $d^2=20^2+15^2=625$, $d=25$ (m). $S_{xq}=\f{30*4}{2}*25=1500$ (m²).
""", r"""
== cb 40
? Đáy của hình chóp tứ giác đều là
> hình vuông | hình chữ nhật | hình thoi | tam giác đều
= Theo định nghĩa, đáy là hình vuông.
? Hình chóp tứ giác đều có bao nhiêu mặt (kể cả mặt đáy)?
> 5 | 4 | 6 | 8
= 4 mặt bên và 1 mặt đáy, tất cả 5 mặt.
? Hình chóp tứ giác đều có số cạnh bên là
> 4 | 8 | 5 | 3
= Có 4 cạnh bên nối đỉnh với 4 đỉnh của đáy.
? Chân đường cao của hình chóp tứ giác đều $S.ABCD$ là
> giao điểm của $AC$ và $BD$ | đỉnh $A$ | trung điểm của $AB$ | trung điểm của $SC$
= Chân đường cao trùng với giao điểm hai đường chéo của đáy, tức giao điểm của $AC$ và $BD$.
? Trong hình chóp tứ giác đều, đoạn thẳng nối đỉnh với trung điểm một cạnh đáy gọi là
> trung đoạn | đường cao của hình chóp | cạnh bên | đường chéo
= Đó là đường cao của mặt bên, gọi là trung đoạn.
? Hình chóp tứ giác đều có cạnh đáy 4 cm, trung đoạn 9 cm. Diện tích xung quanh là
> 72 cm² | 144 cm² | 36 cm² | 54 cm²
= $\f{4*4}{2}*9=72$ (cm²).
? Hình chóp tứ giác đều có cạnh đáy 3 cm, chiều cao 5 cm. Thể tích là
> 15 cm³ | 45 cm³ | 20 cm³ | 22,5 cm³
= $\f{1}{3}*9*5=15$ (cm³).
? Hình chóp tứ giác đều có $S_{xq}=50$ cm², cạnh đáy 5 cm. Diện tích toàn phần là
> 75 cm² | 55 cm² | 70 cm² | 100 cm²
= $50+5^2=75$ (cm²).
? Hình chóp tứ giác đều $S.ABCD$ có $SA=10$ cm. Tổng độ dài các cạnh bên là
> 40 cm | 30 cm | 80 cm | 20 cm
= $10*4=40$ (cm).
? Hình chóp tứ giác đều có diện tích một mặt bên 12 cm² thì diện tích xung quanh là
> 48 cm² | 36 cm² | 60 cm² | 24 cm²
= $12*4=48$ (cm²).
? Trong hình, chiều cao của hình chóp là@chop4(ghi="SO:7 cm;SM:8 cm",them="M")@
> 7 cm | 8 cm | 15 cm | 1 cm
= Đường cao là $SO$, dài 7 cm.
? Hình chóp tứ giác đều có thể tích 64 cm³, cạnh đáy 4 cm. Chiều cao là
> 12 cm | 4 cm | 16 cm | 8 cm
= $h=\f{3*64}{16}=12$ (cm).
? Hình chóp tứ giác đều có $S_{xq}=96$ cm², trung đoạn 8 cm. Chu vi đáy là
> 24 cm | 12 cm | 6 cm | 48 cm
= $p=96:8=12$, chu vi đáy $12*2=24$ (cm).
? Vật nào sau đây có dạng hình chóp tứ giác đều?
> Kim tự tháp có đáy vuông | Hộp sữa hình hộp chữ nhật | Lon nước ngọt | Quả bóng đá
= Kim tự tháp có đáy vuông, bốn mặt bên là tam giác cân bằng nhau.
?? Hình chóp tứ giác đều $S.ABCD$ có $AB=10$ cm, trung đoạn 7 cm.
+ Diện tích đáy là 100 cm². :: $10^2=100$.
+ $S_{xq}=140$ cm². :: $20*7=140$.
- Diện tích toàn phần là 170 cm². :: $140+100=240$ cm².
- Mỗi mặt bên có diện tích 70 cm². :: $\f{1}{2}*10*7=35$ cm².
?? Mỗi khẳng định sau đúng hay sai?
+ Hình chóp tứ giác đều có 5 đỉnh. :: 4 đỉnh ở đáy và đỉnh $S$.
- Các mặt bên của hình chóp tứ giác đều luôn là tam giác đều. :: Chỉ chắc chắn là tam giác cân.
+ Đường cao ngắn hơn trung đoạn. :: Trong tam giác vuông $SOM$, $SM$ là cạnh huyền.
- Hình chóp và lăng trụ có cùng đáy, cùng chiều cao thì cùng thể tích. :: Thể tích hình chóp bằng $\f{1}{3}$.
?= Hình chóp tứ giác đều có cạnh đáy 7 cm, trung đoạn 10 cm. Tính diện tích xung quanh. :: 140 :: cm²
= $\f{7*4}{2}*10=140$ (cm²).
?= Hình chóp tứ giác đều có cạnh đáy 9 cm, chiều cao 8 cm. Tính thể tích. :: 216 :: cm³
= $\f{1}{3}*81*8=216$ (cm³).
?= Hình chóp tứ giác đều có $S_{xq}=120$ cm², cạnh đáy 10 cm. Tính trung đoạn. :: 6 :: cm
= $d=120:20=6$ (cm).
?= Hình chóp tứ giác đều có chiều cao 6 cm, thể tích 50 cm³. Tính cạnh đáy. :: 5 :: cm
= Diện tích đáy $\f{3*50}{6}=25$ (cm²), cạnh đáy $5$ cm.
?! Hình chóp tứ giác đều $S.ABCD$ có cạnh đáy 14 cm, trung đoạn 25 cm.<br>a) Tính diện tích xung quanh và diện tích toàn phần.<br>b) Tính chiều cao hình chóp.
= a) $S_{xq}=\f{14*4}{2}*25=700$ (cm²). Toàn phần: $700+196=896$ (cm²).<br>b) $h^2=25^2-7^2=625-49=576$, $h=24$ (cm).
?! Một chậu cây dạng hình chóp tứ giác đều (miệng chậu là đáy) có cạnh đáy 20 cm, sâu 30 cm.<br>a) Tính thể tích đất để đổ đầy chậu.<br>b) Một bao đất 10 dm³ đổ đầy được mấy chậu?
= a) $V=\f{1}{3}*20^2*30=4000$ (cm³) $=4$ dm³.<br>b) $10:4=2,5$ nên đổ đầy được 2 chậu, còn dư 2 dm³.
?! Hình chóp tứ giác đều có cạnh đáy 5 cm, diện tích xung quanh 60 cm². Tính trung đoạn và diện tích toàn phần.
= $d=60:10=6$ (cm). Diện tích toàn phần: $60+25=85$ (cm²).
== lt 45
? Hình chóp tứ giác đều có cạnh đáy 16 cm, chiều cao 15 cm. Diện tích xung quanh là
> 544 cm² | 480 cm² | 1 088 cm² | 272 cm²
= $d^2=225+64=289$, $d=17$. $S_{xq}=32*17=544$ (cm²).
? Hình chóp tứ giác đều có cạnh đáy 10 cm, trung đoạn 13 cm. Thể tích là
> 400 cm³ | 1 200 cm³ | $\f{1300}{3}$ cm³ | 260 cm³
= $h^2=169-25=144$, $h=12$. $V=\f{1}{3}*100*12=400$ (cm³).
? Hình chóp tứ giác đều có cạnh bên 5 cm, cạnh đáy 6 cm. Diện tích toàn phần là
> 84 cm² | 48 cm² | 96 cm² | 132 cm²
= $d^2=25-9=16$, $d=4$. $12*4+36=84$ (cm²).
? Khi cạnh đáy và chiều cao của hình chóp tứ giác đều cùng gấp đôi thì thể tích
> gấp 8 lần | gấp 4 lần | gấp 2 lần | gấp 6 lần
= Diện tích đáy gấp 4, chiều cao gấp 2 nên thể tích gấp 8 lần.
? Hình lập phương cạnh 6 cm và hình chóp tứ giác đều có đáy là một mặt, đỉnh là tâm của mặt đối diện. Thể tích hình chóp là
> 72 cm³ | 216 cm³ | 108 cm³ | 36 cm³
= $\f{1}{3}*36*6=72$ (cm³).
? Hình chóp tứ giác đều có tất cả các cạnh bằng 2 cm. Diện tích xung quanh là
> $4\sqrt{3}$ cm² | $8\sqrt{3}$ cm² | 8 cm² | 16 cm²
= $d=\sqrt{4-1}=\sqrt{3}$; $S_{xq}=4*\sqrt{3}$ (cm²).
? Hình chóp tứ giác đều $S.ABCD$ có $AC=8$ cm, $SA=5$ cm. Chiều cao là
> 3 cm | 4 cm | $\sqrt{39}$ cm | $\sqrt{89}$ cm
= $AO=4$ cm, $SO^2=25-16=9$, $SO=3$ cm.
? Lều trại hình chóp tứ giác đều có cạnh đáy 2 m, chiều cao 1,8 m. Thể tích không khí trong lều là
> 2,4 m³ | 7,2 m³ | 3,6 m³ | 1,2 m³
= $\f{1}{3}*4*1,8=2,4$ (m³).
? Hai hình chóp tứ giác đều có cùng chiều cao, thể tích gấp nhau 9 lần. Cạnh đáy gấp nhau
> 3 lần | 9 lần | 4,5 lần | 81 lần
= Diện tích đáy gấp 9 lần nên cạnh đáy gấp 3 lần.
? Hình chóp tứ giác đều có $S_{xq}$ gấp đôi diện tích đáy. Tỉ số trung đoạn và cạnh đáy là
> 1 | 2 | $\f{1}{2}$ | 4
= $2a*d=2a^2$ nên $d=a$, tỉ số bằng 1.
?? Hình chóp tứ giác đều có cạnh đáy 6 cm, chiều cao 4 cm.
+ Trung đoạn dài 5 cm. :: $16+9=25$.
+ Diện tích toàn phần là 96 cm². :: $12*5+36=96$.
- Cạnh bên dài 6 cm. :: $5^2+3^2=34$, cạnh bên $\sqrt{34}≈5,8$ cm.
- Thể tích là 144 cm³. :: $\f{1}{3}*36*4=48$ cm³.
?? Một mái nhà dạng hình chóp tứ giác đều có cạnh đáy 8 m, trung đoạn 5 m.
+ Diện tích lợp ngói là 80 m². :: $16*5=80$.
+ Mái cao 3 m so với mặt đáy của mái. :: $25-16=9$.
- Nếu 1 m² cần 22 viên ngói thì cần 880 viên. :: $80*22=1760$ viên.
- Khoảng không dưới mái (trong hình chóp) rộng 192 m³. :: $\f{1}{3}*64*3=64$ m³.
?= Hình chóp tứ giác đều có cạnh đáy 24 cm, cạnh bên 20 cm. Tính diện tích xung quanh. :: 768 :: cm²
= $d^2=400-144=256$, $d=16$. $S_{xq}=48*16=768$ (cm²).
?= Hình chóp tứ giác đều có thể tích 128 cm³, chiều cao 6 cm. Tính diện tích xung quanh, lấy trung đoạn bằng 7,2 cm. :: 115,2 :: cm²
= Diện tích đáy $\f{3*128}{6}=64$, cạnh đáy 8 cm. $S_{xq}=16*7,2=115,2$ (cm²).
?= Hình chóp tứ giác đều có diện tích mỗi mặt bên 60 cm², trung đoạn 12 cm. Tính diện tích toàn phần. :: 340 :: cm²
= Cạnh đáy $\f{2*60}{12}=10$ (cm). Diện tích toàn phần: $60*4+10^2=340$ (cm²).
?= Một bể nước hình hộp chữ nhật đáy vuông cạnh 30 cm, mực nước cao 20 cm. Thả chìm khối đá hình chóp tứ giác đều cạnh đáy 15 cm, cao 12 cm. Mực nước dâng thêm bao nhiêu xentimét? :: 1 :: cm
= Thể tích đá $\f{1}{3}*225*12=900$ (cm³). Nước dâng $900:900=1$ (cm).
?! Hình chóp tứ giác đều $S.ABCD$ có diện tích đáy 64 cm², diện tích xung quanh 80 cm².<br>a) Tính trung đoạn.<br>b) Tính chiều cao và thể tích.
= a) Cạnh đáy 8 cm, $p=16$ cm, $d=80:16=5$ (cm).<br>b) $h^2=25-16=9$, $h=3$ (cm). $V=\f{1}{3}*64*3=64$ (cm³).
?! Một cột bê tông gồm phần dưới là hình hộp chữ nhật đáy vuông cạnh 40 cm, cao 3 m; phần trên là hình chóp tứ giác đều cùng đáy, cao 15 cm.<br>a) Tính thể tích bê tông của cột (m³).<br>b) Người ta sơn các mặt xung quanh của cả hai phần. Tính diện tích cần sơn (m²).
= a) Hộp: $0,4*0,4*3=0,48$ (m³). Chóp: $\f{1}{3}*0,16*0,15=0,008$ (m³). Tổng: $0,488$ m³.<br>b) Hộp: $4*0,4*3=4,8$ (m²). Trung đoạn chóp: $d^2=0,15^2+0,2^2=0,0625$, $d=0,25$ (m); $S_{xq}=0,8*0,25=0,2$ (m²). Tổng: $5$ m².
?! Từ tấm bìa hình vuông cạnh 20 cm, cắt bỏ 4 tam giác cân ở bốn phía để được một hình gồm hình vuông cạnh 12 cm ở chính giữa (làm đáy) và bốn tam giác cân (làm mặt bên) có đỉnh là trung điểm của bốn cạnh tấm bìa.<br>a) Tính chiều cao của mỗi tam giác cân.<br>b) Hình đó có gấp được thành hình chóp không? Vì sao?
= a) Khoảng cách từ cạnh đáy đến cạnh tấm bìa: $(20-12):2=4$ (cm), đó là chiều cao của mỗi tam giác cân.<br>b) Không gấp được. Trung đoạn phải lớn hơn nửa cạnh đáy là $12:2=6$ cm, vì $d^2=h^2+6^2$, mà $4<6$.
== nc 50
? Hình chóp tứ giác đều có cạnh đáy $a$, chiều cao $h$. Bình phương cạnh bên bằng
> $h^2+\f{a^2}{2}$ | $h^2+\f{a^2}{4}$ | $h^2+a^2$ | $h^2+2a^2$
= Nửa đường chéo đáy có bình phương $\f{2a^2}{4}=\f{a^2}{2}$. Vậy bình phương cạnh bên là $h^2+\f{a^2}{2}$.
? Hình chóp tứ giác đều có các cạnh bằng nhau và bằng $a$. Chiều cao bằng
> $\f{a\sqrt{2}}{2}$ | $\f{a\sqrt{3}}{2}$ | $a$ | $\f{a}{2}$
= $h^2=a^2-\f{a^2}{2}=\f{a^2}{2}$ nên $h=\f{a\sqrt{2}}{2}$.
? Cắt hình chóp tứ giác đều cao 12 cm, cạnh đáy 9 cm bởi mặt phẳng song song với đáy, cách đỉnh 4 cm. Thể tích phần còn lại (phía dưới) là
> 312 cm³ | 324 cm³ | 216 cm³ | 288 cm³
= Cả hình: $\f{1}{3}*81*12=324$. Hình chóp trên có cạnh đáy $9*\f{4}{12}=3$: $\f{1}{3}*9*4=12$. Còn lại $324-12=312$ (cm³).
? Hình lập phương có 6 hình chóp tứ giác đều dựng từ tâm đến 6 mặt. Cạnh lập phương 6 cm. Thể tích mỗi hình chóp là
> 36 cm³ | 72 cm³ | 216 cm³ | 18 cm³
= $216:6=36$; kiểm tra: $\f{1}{3}*36*3=36$ (cm³).
? Hình chóp tứ giác đều có chiều cao bằng nửa cạnh đáy. Tỉ số diện tích xung quanh và diện tích đáy là
> $\sqrt{2}$ | 1 | 2 | $\f{\sqrt{2}}{2}$
= $h=\f{a}{2}$: $d^2=\f{a^2}{4}+\f{a^2}{4}=\f{a^2}{2}$, $d=\f{a\sqrt{2}}{2}$. $S_{xq}=2a*d=a^2\sqrt{2}$, tỉ số $\sqrt{2}$.
? Tăng cạnh đáy 20%, giảm chiều cao 25% thì thể tích hình chóp tứ giác đều
> tăng 8% | giảm 5% | giảm 10% | tăng 15%
= $1,2^2*0,75=1,44*0,75=1,08$ nên tăng 8%.
? Hình chóp tứ giác đều nằm trong hình hộp chữ nhật có cùng đáy vuông và cùng chiều cao. Phần không gian của hộp nằm ngoài hình chóp chiếm
> $\f{2}{3}$ thể tích hộp | $\f{1}{3}$ thể tích hộp | $\f{1}{2}$ thể tích hộp | $\f{3}{4}$ thể tích hộp
= Hình chóp chiếm $\f{1}{3}$, phần còn lại chiếm $\f{2}{3}$ thể tích hộp.
? Hình chóp tứ giác đều có trung đoạn 10 cm, diện tích toàn phần 384 cm². Cạnh đáy dài
> 12 cm | 16 cm | 14 cm | 10 cm
= $2a*10+a^2=384$, $a^2+20a-384=0$, $(a-12)(a+32)=0$, $a=12$ (cm).
?? Kim tự tháp dạng hình chóp tứ giác đều có cạnh đáy 220 m, chiều cao ban đầu 146 m, nay còn khoảng 138 m do phần đỉnh bị mòn.
+ Thể tích ban đầu khoảng 2,36 triệu mét khối. :: $\f{1}{3}*220^2*146≈2355467$ m³.
- Trung đoạn ban đầu dài 146 m. :: $d^2=146^2+110^2=33416$, $d≈183$ m.
+ Diện tích đáy là 4,84 ha. :: $220^2=48400$ m² $=4,84$ ha.
- Trên mô hình tỉ lệ 1 : 1 000, cạnh đáy dài 2,2 cm. :: $22000:1000=22$ cm.
?? Hình chóp tứ giác đều $S.ABCD$ có $SA=13$ cm, $AB=10$ cm, $O$ là tâm đáy.
+ Trung đoạn dài 12 cm. :: $169-25=144$.
+ $SO^2=119$. :: $144-25=119$.
- Tam giác $SAC$ là tam giác đều. :: $AC=10\sqrt{2}≈14,1$, khác 13.
+ Tam giác $SAC$ và tam giác $SBD$ bằng nhau. :: $SA=SB=SC=SD$, $AC=BD$.
?= Hình chóp tứ giác đều có chiều cao 8 cm, trung đoạn 10 cm. Tính thể tích. :: 384 :: cm³
= $OM^2=100-64=36$, $OM=6$, cạnh đáy 12 cm. $V=\f{1}{3}*144*8=384$ (cm³).
?= Hình chóp tứ giác đều có diện tích xung quanh 260 cm², trung đoạn 13 cm. Tính thể tích. :: 400 :: cm³
= $p=20$, cạnh đáy 10 cm, $h^2=169-25=144$, $h=12$. $V=\f{1}{3}*100*12=400$ (cm³).
?= Một phễu dạng hình chóp tứ giác đều cạnh đáy 12 cm, sâu 10 cm chứa nước đến độ cao 5 cm tính từ đỉnh phễu (đỉnh quay xuống dưới). Tính thể tích nước. :: 60 :: cm³
= Cạnh mặt nước $12*\f{5}{10}=6$ (cm). $V=\f{1}{3}*36*5=60$ (cm³).
?! Cho hình chóp tứ giác đều $S.ABCD$ có cạnh đáy 18 cm, chiều cao 12 cm.<br>a) Tính diện tích toàn phần và thể tích.<br>b) Cắt hình chóp bởi mặt phẳng song song với đáy đi qua trung điểm của $SO$. Tính tổng diện tích bốn mặt bên của phần dưới.
= a) $d^2=144+81=225$, $d=15$. $S_{xq}=36*15=540$; toàn phần $540+324=864$ (cm²). $V=\f{1}{3}*324*12=1296$ (cm³).<br>b) Hình chóp nhỏ phía trên đồng dạng với hình chóp lớn, tỉ số $\f{1}{2}$, có diện tích xung quanh $540*\f{1}{4}=135$ (cm²). Phần dưới: $540-135=405$ (cm²).
?! Một khối đồ chơi gồm hai hình chóp tứ giác đều chung đáy, đáy là hình vuông cạnh 8 cm, tất cả các cạnh đều dài 8 cm.<br>a) Khối có bao nhiêu mặt, bao nhiêu cạnh, bao nhiêu đỉnh?<br>b) Tính diện tích toàn phần của khối (làm tròn đến hàng phần mười).
= a) 8 mặt là tam giác đều, 12 cạnh, 6 đỉnh.<br>b) Trung đoạn $\sqrt{64-16}=\sqrt{48}$ (cm). Mỗi mặt: $\f{1}{2}*8*\sqrt{48}=4\sqrt{48}$. Tám mặt: $32\sqrt{48}≈221,7$ (cm²).
?! Người ta muốn làm một chiếc hộp hình chóp tứ giác đều không có đáy, thể tích 48 dm³, cạnh đáy 6 dm.<br>a) Tính chiều cao và trung đoạn.<br>b) Giá tấm nhôm 90 nghìn đồng mỗi 10 dm². Tính tiền nhôm, biết hao hụt 5%.
= a) $h=\f{3*48}{36}=4$ (dm); $d=\sqrt{16+9}=5$ (dm).<br>b) $S_{xq}=12*5=60$ (dm²). Cả hao hụt: $60*1,05=63$ (dm²). Tiền: $63:10*90=567$ (nghìn đồng).
?! Cho hình chóp tứ giác đều $S.ABCD$ có cạnh đáy $a$ (cm) và chiều cao $h$ (cm) thỏa mãn $a+h=9$.<br>a) Viết biểu thức tính thể tích theo $a$.<br>b) Tính thể tích khi $a=3$; $a=6$; $a=8$. Trong ba trường hợp đó, trường hợp nào thể tích lớn nhất?
= a) $V=\f{1}{3}a^2(9-a)$.<br>b) $a=3$: $\f{1}{3}*9*6=18$ (cm³). $a=6$: $\f{1}{3}*36*3=36$ (cm³). $a=8$: $\f{1}{3}*64*1=\f{64}{3}≈21,3$ (cm³).<br>Trong ba trường hợp, $a=6$ cho thể tích lớn nhất.
""")
