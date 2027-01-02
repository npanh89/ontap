from t8 import doc
KEY, PHIEU, BAI_TAP = doc(38, r"""
== I. Hình thành kiến thức
# c nb Hoạt động 1. Nhận biết hình chóp tam giác đều
Hình chóp tam giác đều $S.ABC$ có đáy $ABC$ là tam giác đều, $G$ là trọng tâm của đáy, $M$ là trung điểm của $BC$.@chop3(them="M")@
- a) Đỉnh của hình chóp :: [[S|A|G|M]]
- b) Đường cao :: [[SG|SA|SM|AM]]
- c) Trung đoạn :: [[SM|SG|SC|AG]]
- d) Các cạnh bên :: [[SA, SB, SC|AB, BC, CA|SG, SM, SA]]
- e) Các mặt bên :: [[SAB, SBC, SCA|ABC, SAB, SBC|SAM, SBC, ABC]]
! Hình chóp tam giác đều có đáy là tam giác đều; ba cạnh bên bằng nhau; ba mặt bên là các tam giác cân bằng nhau có chung đỉnh. <b>Trung đoạn</b> là đường cao của mặt bên kẻ từ đỉnh $S$.
# c xq Hoạt động 2. Diện tích xung quanh
Hình chóp tam giác đều có cạnh đáy 6 cm, trung đoạn 5 cm.
| a) Diện tích một mặt bên: $\f{1}{2}*6*5=$ [[15|30|11]] (cm²).
| b) Hình chóp có [[3|4|6]] mặt bên nên $S_{xq}=$ [[45|60|30]] (cm²).
| c) Nửa chu vi đáy: $p=$ [[9|18|6]] (cm); $p*d=9*5=$ [[45|90|30]], đúng bằng $S_{xq}$.
! $S_{xq}=p*d$, trong đó $p$ là nửa chu vi đáy, $d$ là trung đoạn. Diện tích toàn phần bằng diện tích xung quanh cộng diện tích đáy.
# c tt Hoạt động 3. Thể tích
Một chiếc cốc dạng hình chóp tam giác đều và một hộp dạng lăng trụ đứng có cùng đáy và cùng chiều cao. Phải đổ 3 cốc nước mới đầy hộp.
| a) Thể tích hình chóp bằng [[1/3|1/2|3]] thể tích lăng trụ.
| b) Công thức: $V=$ [[1/3 . S . h|S . h|1/2 . S . h]], với $S$ là diện tích đáy, $h$ là chiều cao.
| c) $S=12$ cm², $h=5$ cm thì $V=$ [[20|60|30]] cm³.
== II. Luyện tập
# c b1 Bài 1. Điền kết quả
Hình chóp tam giác đều có cạnh đáy $a$, trung đoạn $d$, diện tích đáy $S$, chiều cao $h$.
- a) $a=4$ cm, $d=7$ cm, diện tích xung quanh :: [[42 cm²|84 cm²|28 cm²]]
- b) $a=10$ cm, $d=12$ cm, diện tích xung quanh :: [[180 cm²|360 cm²|120 cm²]]
- c) $S=15$ cm², $h=8$ cm, thể tích :: [[40 cm³|120 cm³|60 cm³]]
- d) $V=36$ cm³, $S=9$ cm², chiều cao :: [[12 cm|4 cm|27 cm]]
# v b2 Bài 2. Tính diện tích toàn phần
Hình chóp tam giác đều có cạnh đáy 8 cm, trung đoạn 10 cm, chiều cao của tam giác đáy khoảng 6,9 cm. Tính diện tích xung quanh và diện tích toàn phần.
> $S_{xq}=\f{8*3}{2}*10=120$ (cm²).<br>Diện tích đáy: $\f{1}{2}*8*6,9=27,6$ (cm²).<br>Diện tích toàn phần: $120+27,6=147,6$ (cm²).
# v b3 Bài 3. Cạnh bên và trung đoạn
Hình chóp tam giác đều $S.ABC$ có cạnh bên $SA=13$ cm, cạnh đáy $AB=10$ cm. Tính trung đoạn và diện tích xung quanh.
> Gọi $M$ là trung điểm của $BC$. Tam giác $SBC$ cân tại $S$ nên $SM ⊥ BC$, $BM=5$ cm.<br>$SM^2=13^2-5^2=144$, $SM=12$ (cm).<br>$S_{xq}=\f{10*3}{2}*12=180$ (cm²).
== III. Vận dụng
# v vd Bài 4. Hộp quà hình chóp
Lan gấp hộp quà dạng hình chóp tam giác đều, cạnh đáy 12 cm, trung đoạn 9 cm. Lan dán giấy màu kín ba mặt bên của 20 hộp. Biết phần giấy hao hụt là 10% diện tích cần dán. Lan cần bao nhiêu xentimét vuông giấy màu?
> Một hộp: $S_{xq}=\f{12*3}{2}*9=162$ (cm²).<br>20 hộp: $162*20=3240$ (cm²).<br>Tính cả hao hụt: $3240*1,1=3564$ (cm²).
""", r"""
== cb 40
? Đáy của hình chóp tam giác đều là
> tam giác đều | tam giác vuông | tam giác bất kì | hình vuông
= Theo định nghĩa, đáy là tam giác đều.
? Hình chóp tam giác đều có bao nhiêu mặt (kể cả mặt đáy)?
> 4 | 3 | 5 | 6
= Có 3 mặt bên và 1 mặt đáy, tất cả 4 mặt.
? Hình chóp tam giác đều có bao nhiêu cạnh?
> 6 | 3 | 4 | 8
= Có 3 cạnh bên và 3 cạnh đáy, tất cả 6 cạnh.
? Các mặt bên của hình chóp tam giác đều là
> các tam giác cân bằng nhau | các tam giác vuông | các hình chữ nhật | các hình thang cân
= Ba mặt bên là ba tam giác cân bằng nhau có chung đỉnh.
? Chân đường cao kẻ từ đỉnh của hình chóp tam giác đều trùng với
> trọng tâm của đáy | một đỉnh của đáy | trung điểm một cạnh đáy | một điểm bất kì của đáy
= Đường cao đi qua trọng tâm của tam giác đáy.
? Trong hình, trung đoạn của hình chóp là@chop3(them="M")@
> $SM$ | $SG$ | $SA$ | $AM$
= $SM$ là đường cao của mặt bên $SBC$ nên là trung đoạn.
? Công thức tính diện tích xung quanh của hình chóp tam giác đều ($p$: nửa chu vi đáy, $d$: trung đoạn) là
> $S_{xq}=p*d$ | $S_{xq}=2p*d$ | $S_{xq}=\f{1}{3}p*d$ | $S_{xq}=\f{1}{2}p*d$
= Diện tích xung quanh bằng nửa chu vi đáy nhân với trung đoạn: $S_{xq}=p*d$.
? Công thức tính thể tích của hình chóp tam giác đều là
> $V=\f{1}{3}S*h$ | $V=S*h$ | $V=\f{1}{2}S*h$ | $V=3S*h$
= Thể tích bằng một phần ba diện tích đáy nhân chiều cao: $V=\f{1}{3}S*h$.
? Hình chóp tam giác đều có cạnh đáy 5 cm, trung đoạn 6 cm. Diện tích xung quanh là
> 45 cm² | 90 cm² | 30 cm² | 15 cm²
= $\f{5*3}{2}*6=45$ (cm²).
? Hình chóp có diện tích đáy 24 cm², chiều cao 7 cm. Thể tích là
> 56 cm³ | 168 cm³ | 84 cm³ | 31 cm³
= $\f{1}{3}*24*7=56$ (cm³).
? Hình chóp tam giác đều có diện tích một mặt bên là 14 cm². Diện tích xung quanh là
> 42 cm² | 56 cm² | 28 cm² | 14 cm²
= $14*3=42$ (cm²).
? Hình chóp tam giác đều có $S_{xq}=60$ cm², diện tích đáy 15,6 cm². Diện tích toàn phần là
> 75,6 cm² | 44,4 cm² | 91,2 cm² | 135,6 cm²
= $60+15,6=75,6$ (cm²).
? Hình chóp tam giác đều $S.ABC$ có $SA=7$ cm. Độ dài $SB$ là
> 7 cm | 14 cm | 3,5 cm | chưa tính được
= Các cạnh bên bằng nhau nên $SB=SA=7$ cm.
? Tấm bìa nào gấp được hình chóp tam giác đều?
> Một tam giác đều và ba tam giác cân bằng nhau có cạnh đáy bằng cạnh tam giác đều, đủ cao | Một hình vuông và bốn tam giác cân bằng nhau | Hai tam giác đều và ba hình chữ nhật | Một tam giác đều và ba hình vuông
= Cần một mặt đáy là tam giác đều và ba mặt bên là tam giác cân bằng nhau.
?? Cho hình chóp tam giác đều $S.ABC$ có $AB=6$ cm, trung đoạn 8 cm.
+ Nửa chu vi đáy là 9 cm. :: $\f{6*3}{2}=9$.
+ Diện tích xung quanh là 72 cm². :: $9*8=72$.
- Diện tích mỗi mặt bên là 48 cm². :: $\f{1}{2}*6*8=24$ cm².
- Cạnh bên dài 8 cm. :: Cạnh bên lớn hơn trung đoạn nên lớn hơn 8 cm.
?? Mỗi khẳng định sau đúng hay sai?
+ Hình chóp tam giác đều có 4 đỉnh. :: $S$, $A$, $B$, $C$.
- Trung đoạn của hình chóp tam giác đều luôn bằng đường cao của hình chóp. :: Trung đoạn là đường cao của mặt bên, dài hơn đường cao của hình chóp.
+ Ba cạnh bên của hình chóp tam giác đều bằng nhau. :: Tính chất của hình chóp tam giác đều.
- Thể tích hình chóp bằng diện tích đáy nhân chiều cao. :: Còn phải nhân với $\f{1}{3}$.
?= Hình chóp tam giác đều có cạnh đáy 7 cm, trung đoạn 4 cm. Tính diện tích xung quanh. :: 42 :: cm²
= $\f{7*3}{2}*4=42$ (cm²).
?= Hình chóp tam giác đều có diện tích đáy 27 cm², chiều cao 10 cm. Tính thể tích. :: 90 :: cm³
= $\f{1}{3}*27*10=90$ (cm³).
?= Hình chóp tam giác đều có $S_{xq}=90$ cm², chu vi đáy 30 cm. Tính trung đoạn. :: 6 :: cm
= $d=90:15=6$ (cm).
?= Hình chóp tam giác đều có thể tích 50 cm³, diện tích đáy 25 cm². Tính chiều cao. :: 6 :: cm
= $h=\f{3*50}{25}=6$ (cm).
?! Cho hình chóp tam giác đều $S.ABC$ có $AB=8$ cm, $SA=9$ cm.<br>a) Kể tên các cạnh bên, cạnh đáy, mặt bên, mặt đáy.<br>b) Tính $SB$, $SC$, $BC$, $CA$.
= a) Cạnh bên: $SA$, $SB$, $SC$. Cạnh đáy: $AB$, $BC$, $CA$. Mặt bên: $SAB$, $SBC$, $SCA$. Mặt đáy: $ABC$.<br>b) $SB=SC=SA=9$ cm; $BC=CA=AB=8$ cm.
?! Hình chóp tam giác đều có cạnh đáy 10 cm, trung đoạn 12 cm, chiều cao của tam giác đáy khoảng 8,7 cm. Tính diện tích xung quanh và diện tích toàn phần.
= $S_{xq}=\f{10*3}{2}*12=180$ (cm²).<br>Diện tích đáy: $\f{1}{2}*10*8,7=43,5$ (cm²).<br>Diện tích toàn phần: $180+43,5=223,5$ (cm²).
?! Một khối rubik dạng hình chóp tam giác đều có diện tích đáy 22,5 cm², chiều cao 5,2 cm. Tính thể tích khối rubik đó.
= $V=\f{1}{3}*22,5*5,2=39$ (cm³).
== lt 45
? Hình chóp tam giác đều có tất cả các cạnh bằng 2 cm. Trung đoạn dài
> $\sqrt{3}$ cm | 1 cm | 2 cm | $\sqrt{5}$ cm
= $d^2=2^2-1^2=3$ nên $d=\sqrt{3}$ cm.
? Hình chóp tam giác đều có cạnh bên 10 cm, cạnh đáy 12 cm. Diện tích xung quanh là
> 144 cm² | 180 cm² | 288 cm² | 48 cm²
= $d^2=100-36=64$, $d=8$. $S_{xq}=18*8=144$ (cm²).
? Nếu giữ nguyên đáy và tăng chiều cao hình chóp gấp 3 lần thì thể tích
> gấp 3 lần | gấp 9 lần | không đổi | gấp 27 lần
= $V=\f{1}{3}S*h$ tỉ lệ thuận với $h$ nên gấp 3 lần.
? Nếu cạnh đáy gấp đôi, chiều cao giữ nguyên thì thể tích hình chóp tam giác đều
> gấp 4 lần | gấp 2 lần | gấp 8 lần | gấp 6 lần
= Diện tích đáy gấp 4 lần nên thể tích gấp 4 lần.
? Một hình chóp tam giác đều và một lăng trụ đứng tam giác có cùng đáy, cùng thể tích. Chiều cao lăng trụ là 4 cm thì chiều cao hình chóp là
> 12 cm | 4 cm | $\f{4}{3}$ cm | 8 cm
= $\f{1}{3}S*h=S*4$ nên $h=12$ cm.
? Hình chóp tam giác đều có $S_{xq}=108$ cm², trung đoạn 9 cm. Cạnh đáy dài
> 8 cm | 12 cm | 4 cm | 24 cm
= $p=108:9=12$, chu vi đáy 24 cm, cạnh đáy 8 cm.
? Tứ diện có bốn mặt là tam giác đều diện tích 10 cm². Diện tích xung quanh và toàn phần lần lượt là
> 30 cm² và 40 cm² | 40 cm² và 30 cm² | 30 cm² và 50 cm² | 20 cm² và 40 cm²
= Xung quanh 3 mặt: 30 cm²; toàn phần 4 mặt: 40 cm².
? Hình chóp tam giác đều $S.ABC$ có $SG=12$ cm ($G$ là trọng tâm đáy), $GM=5$ cm ($M$ là trung điểm $BC$). Trung đoạn $SM$ dài
> 13 cm | 17 cm | 7 cm | 12,5 cm
= Tam giác $SGM$ vuông tại $G$: $SM^2=144+25=169$, $SM=13$ cm.
? Hình chóp tam giác đều $S.ABC$ có $AG=6$ cm, cạnh bên $SA=10$ cm. Chiều cao $SG$ là
> 8 cm | 4 cm | 16 cm | $\sqrt{136}$ cm
= Tam giác $SGA$ vuông tại $G$: $SG^2=100-36=64$, $SG=8$ cm.
? Một lều trại dạng hình chóp tam giác đều cạnh đáy 3 m, trung đoạn 2,4 m. Diện tích vải ba mặt bên là
> 10,8 m² | 21,6 m² | 7,2 m² | 3,6 m²
= $\f{3*3}{2}*2,4=10,8$ (m²).
?? Hình chóp tam giác đều $S.ABC$ có $AB=12$ cm, $SM=10$ cm ($M$ là trung điểm của $BC$).
+ $S_{xq}=180$ cm². :: $18*10=180$.
+ $SB^2=136$. :: $10^2+6^2=136$.
- Diện tích tam giác $SBC$ là 120 cm². :: $\f{1}{2}*12*10=60$ cm².
- Khi tăng trung đoạn thêm 2 cm, diện tích xung quanh tăng thêm 2 cm². :: Tăng thêm $18*2=36$ cm².
?? Hình chóp tam giác đều có diện tích đáy $S$, chiều cao $h$, thể tích $V$.
+ $h=\f{3V}{S}$. :: Suy ra từ $V=\f{1}{3}S*h$.
- Nếu $S$ tăng gấp 2, $h$ giảm một nửa thì $V$ giảm một nửa. :: $V$ không đổi.
+ Với $S=18$, $h=5$ thì $V=30$. :: $\f{1}{3}*18*5=30$.
- Khi $V=20$, $S=10$ thì $h=2$. :: $h=\f{60}{10}=6$.
?= Hình chóp tam giác đều có cạnh bên 17 cm, cạnh đáy 16 cm. Tính diện tích xung quanh. :: 360 :: cm²
= $d^2=289-64=225$, $d=15$. $S_{xq}=24*15=360$ (cm²).
?= Hình chóp tam giác đều có cạnh đáy 6 cm, chiều cao tam giác đáy lấy bằng 5,2 cm, chiều cao hình chóp 10 cm. Tính thể tích. :: 52 :: cm³
= Diện tích đáy $\f{1}{2}*6*5,2=15,6$ (cm²). $V=\f{1}{3}*15,6*10=52$ (cm³).
?= Đổ nước đầy một cốc hình chóp tam giác đều có diện tích đáy 30 cm², cao 12 cm rồi rót hết vào bình lăng trụ đứng có diện tích đáy 40 cm². Mực nước trong bình cao bao nhiêu xentimét? :: 3 :: cm
= Thể tích nước $\f{1}{3}*30*12=120$ (cm³). Mực nước: $120:40=3$ (cm).
?= Hình chóp tam giác đều có $S_{xq}$ gấp 3 lần diện tích đáy, diện tích đáy 20 cm². Tính diện tích toàn phần. :: 80 :: cm²
= $20*3+20=80$ (cm²).
?! Hình chóp tam giác đều $S.ABC$ có $AB=10$ cm, diện tích xung quanh 195 cm².<br>a) Tính trung đoạn.<br>b) Tính độ dài cạnh bên (làm tròn đến hàng phần mười).
= a) $p=15$ cm, $d=195:15=13$ (cm).<br>b) $SB^2=13^2+5^2=194$, $SB≈13,9$ (cm).
?! Một chi tiết máy gồm lăng trụ đứng đáy tam giác đều và hình chóp tam giác đều chung đáy đặt chồng lên. Diện tích đáy 45 cm², lăng trụ cao 8 cm, hình chóp cao 6 cm.<br>a) Tính thể tích chi tiết.<br>b) 1 cm³ kim loại nặng 7,8 g. Chi tiết nặng bao nhiêu kilôgam?
= a) $45*8+\f{1}{3}*45*6=360+90=450$ (cm³).<br>b) $450*7,8=3510$ (g) $=3,51$ kg.
?! Một đèn lồng dạng hình chóp tam giác đều có cạnh bên 26 cm, cạnh đáy 20 cm. Người ta dán giấy kín ba mặt bên và đáy, chiều cao tam giác đáy lấy 17,3 cm. Tính diện tích giấy cần dùng.
= Trung đoạn: $d^2=26^2-10^2=576$, $d=24$ (cm).<br>$S_{xq}=\f{20*3}{2}*24=720$ (cm²). Diện tích đáy: $\f{1}{2}*20*17,3=173$ (cm²).<br>Diện tích giấy: $720+173=893$ (cm²).
== nc 50
? Hình chóp tam giác đều cạnh đáy $a$. Diện tích đáy bằng
> $\f{a^2\sqrt{3}}{4}$ | $\f{a^2\sqrt{3}}{2}$ | $\f{a^2}{2}$ | $a^2\sqrt{3}$
= Chiều cao tam giác đều: $\f{a\sqrt{3}}{2}$. Diện tích $\f{1}{2}*a*\f{a\sqrt{3}}{2}=\f{a^2\sqrt{3}}{4}$.
? Hình chóp tam giác đều có ba mặt bên là tam giác vuông cân tại đỉnh $S$, $SA=6$ cm. Thể tích hình chóp là
> 36 cm³ | 72 cm³ | 108 cm³ | 18 cm³
= Coi $SBC$ là đáy: diện tích $\f{1}{2}*6*6=18$, $SA$ vuông góc với mặt $SBC$ nên chiều cao là 6. $V=\f{1}{3}*18*6=36$ (cm³).
? Trong hình chóp tam giác đều $S.ABC$, gọi $G$ là trọng tâm đáy, $M$ là trung điểm $BC$, $AM=9$ cm, $SG=4$ cm. Trung đoạn $SM$ dài
> 5 cm | $\sqrt{97}$ cm | $\sqrt{52}$ cm | 7 cm
= $GM=\f{1}{3}AM=3$ cm. $SM^2=16+9=25$, $SM=5$ cm.
? Cắt ba cạnh bên của hình chóp tam giác đều bởi mặt phẳng đi qua trung điểm của chúng. Hình chóp nhỏ phía trên có thể tích bằng bao nhiêu phần hình chóp ban đầu?
> $\f{1}{8}$ | $\f{1}{4}$ | $\f{1}{2}$ | $\f{1}{6}$
= Diện tích đáy còn $\f{1}{4}$, chiều cao còn $\f{1}{2}$ nên thể tích còn $\f{1}{4}*\f{1}{2}=\f{1}{8}$.
? Tăng cạnh đáy của hình chóp tam giác đều thêm 10% và giữ nguyên chiều cao thì thể tích tăng
> 21% | 10% | 20% | 33,1%
= Diện tích đáy nhân $1,1^2=1,21$ nên thể tích tăng 21%.
? Hai hình chóp tam giác đều có cùng thể tích, cạnh đáy theo tỉ lệ 1 : 2. Tỉ số chiều cao tương ứng là
> 4 : 1 | 2 : 1 | 1 : 4 | 8 : 1
= Diện tích đáy theo tỉ lệ 1 : 4 nên chiều cao theo tỉ lệ nghịch 4 : 1.
? Trải phẳng ba mặt bên của hình chóp tam giác đều $S.ABC$ theo cạnh $SA$, góc mỗi mặt bên tại $S$ là 30°, $SA=5$ cm. Đường ngắn nhất trên mặt bên đi từ $A$ vòng quanh ba mặt bên trở về $A$ dài
> $5\sqrt{2}$ cm | 15 cm | 10 cm | $5\sqrt{3}$ cm
= Hình trải có góc $30°*3=90°$ tại $S$. Đường ngắn nhất là cạnh huyền tam giác vuông cân cạnh 5 cm: $5\sqrt{2}$ cm.
? Hình chóp tam giác đều có cạnh đáy bằng trung đoạn và bằng $x$. Biết $S_{xq}=54$ cm². Giá trị của $x$ là
> 6 cm | 9 cm | 3 cm | 18 cm
= $\f{3x}{2}*x=54$, $x^2=36$, $x=6$ (cm).
?? Hình chóp tam giác đều $S.ABC$ có $SA=5$ cm, $BC=6$ cm, $M$ là trung điểm của $BC$, $G$ là trọng tâm đáy.
+ $SM=4$ cm. :: $25-9=16$.
+ $AM=3\sqrt{3}$ cm. :: $AM^2=36-9=27$.
- $SG=4$ cm. :: $GM=\sqrt{3}$, $SG^2=16-3=13$.
+ $S_{xq}=36$ cm². :: $9*4=36$.
?? Một khối gỗ hình chóp tam giác đều có thể tích 200 cm³.
+ Khối gỗ có cùng đáy, chiều cao gấp rưỡi có thể tích 300 cm³. :: $200*1,5=300$.
- Khối gỗ phóng to theo tỉ số 2 có thể tích 800 cm³. :: Diện tích đáy gấp 4, chiều cao gấp 2 nên thể tích gấp 8: 1 600 cm³.
+ Lăng trụ cùng đáy, cùng chiều cao có thể tích 600 cm³. :: Gấp 3 lần hình chóp.
- Nếu diện tích đáy 50 cm² thì chiều cao là 4 cm. :: $h=\f{600}{50}=12$ cm.
?= Hình chóp tam giác đều có $SG=8$ cm, trung đoạn 10 cm, diện tích đáy lấy bằng 187 cm². Khoảng cách $GM$ bằng bao nhiêu? :: 6 :: cm
= $GM^2=100-64=36$, $GM=6$ (cm).
?= Người ta nấu chảy 4 khối sáp hình chóp tam giác đều (diện tích đáy 21 cm², cao 10 cm) để đúc một khối hình chóp có diện tích đáy 70 cm². Khối mới cao bao nhiêu xentimét? :: 12 :: cm
= Thể tích $4*\f{1}{3}*21*10=280$ (cm³). $h=\f{3*280}{70}=12$ (cm).
?= Một bể lăng trụ đứng đáy tam giác đều cao 20 cm chứa đầy nước. Đặt vào bể một khối hình chóp tam giác đều đặc có cùng đáy, cao 15 cm. Lượng nước tràn ra chiếm bao nhiêu phần trăm thể tích bể? :: 25 :: %
= $\f{1}{3}*S*15=5S$; $\f{5S}{20S}=0,25=25%$.
?! Hình chóp tam giác đều $S.ABC$ có $AB=6$ cm, $SA=6$ cm.<br>a) Tính trung đoạn $SM$ và diện tích toàn phần.<br>b) Tính chiều cao $SG$ và thể tích (làm tròn đến hàng phần mười).
= a) $SM=\sqrt{36-9}=3\sqrt{3}$ (cm). Bốn mặt bằng nhau: $4*\f{1}{2}*6*3\sqrt{3}=36\sqrt{3}≈62,4$ (cm²).<br>b) $AM=3\sqrt{3}$, $GM=\sqrt{3}$, $SG^2=27-3=24$, $SG=\sqrt{24}≈4,9$ (cm).<br>Diện tích đáy $9\sqrt{3}$ cm². $V=\f{1}{3}*9\sqrt{3}*\sqrt{24}≈25,5$ (cm³).
?! Cho hình chóp tam giác đều $S.ABC$ có cạnh đáy $a$, trung đoạn $d$, chiều cao $h$.<br>a) Chứng minh $d^2=h^2+\f{a^2}{12}$.<br>b) Tính $d$ khi $a=6$ cm, $h=1$ cm.
= a) $AM^2=a^2-\f{a^2}{4}=\f{3a^2}{4}$. $GM=\f{1}{3}AM$ nên $GM^2=\f{1}{9}*\f{3a^2}{4}=\f{a^2}{12}$. Tam giác $SGM$ vuông tại $G$: $d^2=h^2+\f{a^2}{12}$.<br>b) $d^2=1+\f{36}{12}=4$, $d=2$ (cm).
?! Một mái che dạng hình chóp tam giác đều cạnh đáy 4 m, cạnh bên 2,9 m.<br>a) Tính diện tích tôn lợp ba mặt (làm tròn đến hàng phần mười).<br>b) Giá tôn 180 nghìn đồng mỗi mét vuông, hao hụt 5%. Ước tính tiền mua tôn (dùng kết quả câu a).
= a) $d^2=2,9^2-2^2=8,41-4=4,41$, $d=2,1$ (m). $S_{xq}=\f{4*3}{2}*2,1=12,6$ (m²).<br>b) $12,6*1,05=13,23$ (m²); $13,23*180=2381,4$ (nghìn đồng), khoảng 2,4 triệu đồng.
?! Từ tấm bìa hình tam giác đều cạnh 20 cm, nối trung điểm các cạnh rồi gấp theo các đường nối đó.<br>a) Chứng tỏ gấp được một hình chóp tam giác đều có các cạnh bằng nhau. Cạnh đó dài bao nhiêu?<br>b) Tính diện tích toàn phần của hình chóp (chiều cao tam giác đều cạnh 20 cm lấy 17,3 cm).
= a) Các đường trung bình chia tam giác thành 4 tam giác đều bằng nhau cạnh $20:2=10$ cm. Gấp ba tam giác ở góc lên, ba đỉnh chụm lại thành một điểm, ta được hình chóp có 4 mặt là tam giác đều cạnh 10 cm.<br>b) Diện tích toàn phần bằng diện tích tấm bìa: $\f{1}{2}*20*17,3=173$ (cm²).
""")
