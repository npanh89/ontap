# Toan 11 (KNTT, tap 2) - Bai 27. The tich: phieu hoc tap + bai tap
from t11 import *
from hinh11 import *
from hinh import khoi
KEY = "toan11-bai27"
S1 = chop4(); SD = chop4(False); S3 = chop3(); LP = hop(); LT = tru3()
def cut():
    A, B, C, D = (0, 0), (-1.3, -1.25), (1.9, -1.25), (3.2, 0); O = (.95, -.625); S = (.95, 4.2); k = .5
    f = lambda p: (p[0] + (S[0] - p[0]) * k, p[1] + (S[1] - p[1]) * k)
    P = dict(A=A, B=B, C=C, D=D, O=O, **{"A'": f(A), "B'": f(B), "C'": f(C), "D'": f(D), "O'": f(O)})
    return khoi(P, "B-C C-D A'-B' B'-C' C'-D' D'-A' B-B' C-C' D-D'", "A-B A-D A-A' O-O'", {"A": "tl", "B": "l", "C": "b", "D": "r", "O": "b", "A'": "tl", "B'": "l", "C'": "br", "D'": "r", "O'": "t"})
PHIEU = [
 chon("ct", "Hoạt động 1. Công thức thể tích", r"Gọi $S$ là diện tích đáy, $h$ là chiều cao.", r"""
  Khối lăng trụ => [[V = S·h|V = S·h/3|V = S·h/2]]
  Khối chóp => [[V = S·h/3|V = S·h|V = S·h/2]]
  Khối chóp cụt đều (đáy $S$, $S'$) => [[V = h(S + S' + √(S·S'))/3|V = h(S + S')/2|V = h(S + S')/3]]
  Khối hộp chữ nhật kích thước $a$, $b$, $c$ => [[V = abc|V = abc/3|V = ab + bc + ca]]
  Khối lập phương cạnh $a$ => [[V = a³|V = 3a|V = 6a²]]""", phan=I, ghi="Chiều cao của khối chóp là khoảng cách từ đỉnh đến mặt đáy; chiều cao của khối lăng trụ là khoảng cách giữa hai đáy."),
 chon("c1", "Hoạt động 2. Tính thể tích khối chóp", r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, góc giữa $SB$ và đáy bằng $60^\circ$." + S1, r"""
  Bước 1. Diện tích đáy bằng [[a²|4a|a²/2]].
  Bước 2. Góc giữa $SB$ và đáy là [[SBA|SBC|SBD]] nên $SA=AB\cdot\tan60^\circ=$ [[a√3|a√3/3|a/2]].
  Bước 3. $V=$ [[a³√3/3|a³√3|a³√3/2]]."""),
 chon("c2", "Hoạt động 3. Khối lăng trụ và tỉ số thể tích", r"Cho khối lăng trụ đứng $ABC.A'B'C'$ có đáy là tam giác đều cạnh $a$, $AA'=2a$." + LT, r"""
  a) Diện tích đáy bằng [[a²√3/4|a²√3/2|a²/2]] nên thể tích khối lăng trụ bằng [[a³√3/2|a³√3/6|2a³√3]].
  b) Khối chóp $A'.ABC$ có cùng đáy và chiều cao với lăng trụ nên thể tích bằng [[1/3|1/2|2/3]] thể tích lăng trụ.
  c) Khối chóp $A'.BCC'B'$ có thể tích bằng [[2/3|1/3|1/2]] thể tích lăng trụ."""),
 viet("b1", "Bài 1. Khối chóp đều", r"Cho hình chóp đều $S.ABCD$ có cạnh đáy $2a$, cạnh bên $a\sqrt5$. Tính thể tích khối chóp." + SD,
      r"$OA=a\sqrt2$, $SO=\sqrt{5a^2-2a^2}=a\sqrt3$.<br>$V=\dfrac13\cdot(2a)^2\cdot a\sqrt3=\dfrac{4a^3\sqrt3}3$.", phan=II),
 viet("b2", "Bài 2. Khoảng cách nhờ thể tích", r"Cho tứ diện $OABC$ có $OA$, $OB$, $OC$ đôi một vuông góc và $OA=OB=OC=a$.<br>a) Tính thể tích tứ diện.<br>b) Tính diện tích tam giác $ABC$, từ đó suy ra $d(O,(ABC))$.",
      r"a) $V=\dfrac13\cdot\dfrac{a^2}2\cdot a=\dfrac{a^3}6$.<br>b) $ABC$ đều cạnh $a\sqrt2$: $S=\dfrac{(a\sqrt2)^2\sqrt3}4=\dfrac{a^2\sqrt3}2$.<br>$d=\dfrac{3V}S=\dfrac{a^3/2}{a^2\sqrt3/2}=\dfrac{a\sqrt3}3$."),
 viet("vd", "Bài 3. Thùng đựng nước", r"Một chiếc thùng có dạng khối chóp cụt tứ giác đều, đáy nhỏ cạnh 30 cm, đáy lớn cạnh 50 cm, chiều cao 42 cm.<br>a) Tính thể tích thùng theo lít.<br>b) Mỗi lần múc được 7 lít nước thì cần múc bao nhiêu lần để đầy thùng?" + cut(),
      r"a) $S=2500$, $S'=900$, $\sqrt{SS'}=1500$. $V=\dfrac{42}3(2500+900+1500)=14\cdot4900=68\,600$ (cm³) $=68,6$ lít.<br>b) $68,6:7=9,8$ nên cần 10 lần.", phan=III),
]
BAI_TAP = [
 bo(KEY, "cb", "Bài tập cơ bản", "Cơ bản", 45, mc=[
  C(r"Thể tích khối chóp có diện tích đáy $S$, chiều cao $h$ là", r"$V=\dfrac13Sh$", ["$V=Sh$", r"$V=\dfrac12Sh$", "$V=3Sh$"], r"Công thức thể tích khối chóp."),
  C(r"Thể tích khối lăng trụ có diện tích đáy 12 cm², chiều cao 5 cm là", "$60$ cm³", ["$20$ cm³", "$30$ cm³", "$17$ cm³"], r"$V=Sh=12\cdot5$."),
  C(r"Thể tích khối chóp có diện tích đáy 12 cm², chiều cao 5 cm là", "$20$ cm³", ["$60$ cm³", "$30$ cm³", "$17$ cm³"], r"$V=\dfrac13\cdot12\cdot5$."),
  C(r"Thể tích khối hộp chữ nhật có ba kích thước 2; 3; 7 là", "$42$", ["$12$", "$14$", "$82$"], r"$2\cdot3\cdot7$."),
  C(r"Thể tích khối lập phương cạnh $2a$ là", "$8a^3$", ["$2a^3$", "$6a^3$", "$4a^3$"], r"$(2a)^3$."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, $SA=3a$. Thể tích khối chóp là" + S1, "$a^3$", ["$3a^3$", r"$\dfrac{a^3}3$", "$9a^3$"], r"$\dfrac13\cdot a^2\cdot3a$."),
  C(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, $SA=4$, tam giác $ABC$ vuông tại $B$, $AB=3$, $BC=5$. Thể tích khối chóp là" + S3, "$10$", ["$30$", "$20$", "$60$"], r"$\dfrac13\cdot\dfrac{15}2\cdot4=10$."),
  C(r"Khối lăng trụ đứng có đáy là tam giác đều cạnh $a$, chiều cao $a$ có thể tích", r"$\dfrac{a^3\sqrt3}4$", [r"$\dfrac{a^3\sqrt3}{12}$", r"$\dfrac{a^3\sqrt3}2$", "$a^3$"], r"$\dfrac{a^2\sqrt3}4\cdot a$."),
  C(r"Một khối chóp có thể tích 24, diện tích đáy 8. Chiều cao bằng", "$9$", ["$3$", "$6$", "$1$"], r"$h=\dfrac{3V}S=9$."),
  C(r"Một khối lăng trụ có thể tích 24, diện tích đáy 8. Chiều cao bằng", "$3$", ["$9$", "$6$", "$16$"], r"$h=\dfrac VS=3$."),
  C(r"Khối chóp cụt đều có diện tích hai đáy là 4 và 9, chiều cao 3. Thể tích bằng", "$19$", ["$13$", "$57$", r"$\dfrac{39}2$"], r"$\dfrac33(4+9+6)=19$."),
  C(r"Nếu giữ nguyên đáy và tăng chiều cao của khối chóp lên 3 lần thì thể tích", "tăng 3 lần", ["tăng 9 lần", "tăng 27 lần", "không đổi"], r"$V$ tỉ lệ thuận với $h$."),
 ], tf=[
  F(r"Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB=2$, $AD=3$, $AA'=4$." + LP, (r"Thể tích khối hộp bằng 24.", 1, r"$2\cdot3\cdot4$."), (r"Thể tích khối chóp $A'.ABCD$ bằng 8.", 1, r"$\dfrac13\cdot6\cdot4$."), (r"Thể tích khối tứ diện $A'ABD$ bằng 8.", 0, r"$\dfrac13\cdot3\cdot4=4$."), (r"Thể tích khối lăng trụ $ABD.A'B'D'$ bằng 12.", 1, r"Một nửa khối hộp.")),
  F(r"Cho hình chóp đều $S.ABC$ có cạnh đáy $a$, chiều cao $a\sqrt3$.", (r"Diện tích đáy bằng $\dfrac{a^2\sqrt3}4$.", 1, r"Tam giác đều cạnh $a$."), (r"Thể tích khối chóp bằng $\dfrac{a^3}4$.", 1, r"$\dfrac13\cdot\dfrac{a^2\sqrt3}4\cdot a\sqrt3$."), (r"Chân đường cao trùng với đỉnh $A$.", 0, r"Trùng với trọng tâm tam giác $ABC$."), (r"Tăng cạnh đáy lên 2 lần, giữ nguyên chiều cao thì thể tích tăng 2 lần.", 0, r"Diện tích đáy tăng 4 lần nên thể tích tăng 4 lần.")),
 ], sa=[
  S(r"Cho hình chóp đều $S.ABCD$ có cạnh đáy 6, chiều cao 5. Tính thể tích khối chóp.", 60, r"$\dfrac13\cdot36\cdot5$."),
  S(r"Cho hình lăng trụ đứng có đáy là tam giác vuông với hai cạnh góc vuông 3 và 4, chiều cao 10. Tính thể tích.", 60, r"$6\cdot10$."),
  S(r"Khối lập phương có thể tích 125. Cạnh của nó bằng bao nhiêu?", 5, r"$5^3=125$."),
 ], es=[
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình chữ nhật, $AB=a$, $AD=2a$, $SA\perp(ABCD)$, góc giữa $SC$ và đáy bằng $45^\circ$. Tính thể tích khối chóp.", r"$AC=a\sqrt5$, $SA=AC=a\sqrt5$.<br>$V=\dfrac13\cdot2a^2\cdot a\sqrt5=\dfrac{2a^3\sqrt5}3$."),
  E(r"Cho hình lăng trụ đứng $ABC.A'B'C'$ có đáy là tam giác vuông cân tại $B$, $AB=a$, $A'B=a\sqrt3$. Tính thể tích khối lăng trụ." + tru3(lien="A'-B"), r"$AA'=\sqrt{3a^2-a^2}=a\sqrt2$.<br>$V=\dfrac{a^2}2\cdot a\sqrt2=\dfrac{a^3\sqrt2}2$."),
 ]),
 bo(KEY, "lt", "Bài tập luyện thêm", "Vừa", 50, mc=[
  C(r"Thể tích khối tứ diện đều cạnh $a$ bằng", r"$\dfrac{a^3\sqrt2}{12}$", [r"$\dfrac{a^3\sqrt3}{12}$", r"$\dfrac{a^3\sqrt2}4$", r"$\dfrac{a^3\sqrt3}4$"], r"$\dfrac13\cdot\dfrac{a^2\sqrt3}4\cdot\dfrac{a\sqrt6}3$."),
  C(r"Thể tích khối chóp tứ giác đều có tất cả các cạnh bằng $a$ là", r"$\dfrac{a^3\sqrt2}6$", [r"$\dfrac{a^3\sqrt2}2$", r"$\dfrac{a^3\sqrt3}6$", r"$\dfrac{a^3}3$"], r"$SO=\dfrac{a\sqrt2}2$."),
  C(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, tam giác $SAB$ đều và nằm trong mặt phẳng vuông góc với đáy. Thể tích khối chóp là", r"$\dfrac{a^3\sqrt3}6$", [r"$\dfrac{a^3\sqrt3}2$", r"$\dfrac{a^3\sqrt3}3$", r"$\dfrac{a^3}6$"], r"$\dfrac13a^2\cdot\dfrac{a\sqrt3}2$."),
  C(r"Cho khối lăng trụ $ABC.A'B'C'$ có thể tích $V$. Thể tích khối chóp $A'.BCC'B'$ bằng" + LT, r"$\dfrac23V$", [r"$\dfrac13V$", r"$\dfrac12V$", r"$\dfrac34V$"], r"$V_{A'.ABC}=\dfrac13V$, phần còn lại là $\dfrac23V$."),
  C(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, tam giác $ABC$ đều cạnh $a$, góc giữa $(SBC)$ và $(ABC)$ bằng $60^\circ$. Thể tích khối chóp là", r"$\dfrac{a^3\sqrt3}8$", [r"$\dfrac{a^3\sqrt3}{24}$", r"$\dfrac{3a^3\sqrt3}8$", r"$\dfrac{a^3\sqrt3}4$"], r"$AM=\dfrac{a\sqrt3}2$, $SA=\dfrac{3a}2$, $V=\dfrac13\cdot\dfrac{a^2\sqrt3}4\cdot\dfrac{3a}2$."),
  C(r"Cho khối hộp $ABCD.A'B'C'D'$ có thể tích $V$. Thể tích khối tứ diện $A'ABD$ bằng" + LP, r"$\dfrac V6$", [r"$\dfrac V3$", r"$\dfrac V4$", r"$\dfrac V2$"], r"$S_{ABD}$ bằng nửa diện tích đáy hộp, cùng chiều cao: $\dfrac13\cdot\dfrac12V=\dfrac V6$."),
  C(r"Hình hộp chữ nhật có diện tích ba mặt chung đỉnh là 6; 8; 12. Thể tích bằng", "$24$", ["$26$", "$576$", "$48$"], r"$V^2=(ab)(bc)(ca)=576$."),
  C(r"Cho khối chóp $S.ABC$ có thể tích 12. Gọi $M$ là trung điểm $BC$. Thể tích khối chóp $S.ABM$ bằng", "$6$", ["$4$", "$3$", "$8$"], r"Cùng chiều cao, diện tích đáy giảm một nửa."),
 ], tf=[
  F(r"Cho hình chóp $S.ABCD$ có đáy là hình thang vuông tại $A$, $B$; $AB=BC=a$, $AD=2a$, $SA\perp(ABCD)$, $SA=a$.", (r"Diện tích đáy bằng $\dfrac{3a^2}2$.", 1, r"$\dfrac{(a+2a)a}2$."), (r"Thể tích khối chóp $S.ABCD$ bằng $\dfrac{a^3}2$.", 1, r"$\dfrac13\cdot\dfrac{3a^2}2\cdot a$."), (r"Thể tích khối chóp $S.ABC$ bằng $\dfrac{a^3}3$.", 0, r"$\dfrac13\cdot\dfrac{a^2}2\cdot a=\dfrac{a^3}6$."), (r"Thể tích khối chóp $S.ACD$ bằng hai lần thể tích khối chóp $S.ABC$.", 1, r"$S_{ACD}=a^2=2S_{ABC}$.")),
  F(r"Cho khối chóp đều $S.ABCD$ có cạnh đáy 4, góc giữa mặt bên và mặt đáy bằng $45^\circ$." + SD, (r"Chiều cao bằng 2.", 1, r"$OM=2$, $SO=OM\tan45^\circ$."), (r"Thể tích bằng $\dfrac{32}3$.", 1, r"$\dfrac13\cdot16\cdot2$."), (r"Cạnh bên bằng 4.", 0, r"$\sqrt{2^2+(2\sqrt2)^2}=2\sqrt3$."), (r"Diện tích một mặt bên bằng $4\sqrt2$.", 1, r"$SM=2\sqrt2$, diện tích $\dfrac12\cdot4\cdot2\sqrt2$.")),
 ], sa=[
  S(r"Cho hình chóp $S.ABC$ có $SA$, $SB$, $SC$ đôi một vuông góc, $SA=2$, $SB=3$, $SC=5$. Tính thể tích.", 5, r"$\dfrac16\cdot2\cdot3\cdot5$."),
  S(r"Cho hình lăng trụ tam giác đều có cạnh đáy 2, góc giữa $A'B$ và đáy bằng $60^\circ$. Tính thể tích.", 6, r"$AA'=2\sqrt3$, $V=\sqrt3\cdot2\sqrt3=6$."),
  S(r"Cho hình chóp $S.ABCD$ có thể tích 18, đáy là hình bình hành. Gọi $M$ là trung điểm $SC$. Tính thể tích khối chóp $M.BCD$.", 4.5, r"$S_{BCD}$ bằng nửa đáy, chiều cao từ $M$ bằng nửa chiều cao từ $S$: $18\cdot\dfrac14$."),
 ], es=[
  E(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, $SA=a$, tam giác $ABC$ vuông tại $B$, $AB=a$, $BC=a\sqrt3$.<br>a) Tính thể tích khối chóp.<br>b) Dùng thể tích, tính $d(A,(SBC))$.", r"a) $V=\dfrac13\cdot\dfrac{a^2\sqrt3}2\cdot a=\dfrac{a^3\sqrt3}6$.<br>b) $SB=a\sqrt2$, tam giác $SBC$ vuông tại $B$: $S=\dfrac{a\sqrt2\cdot a\sqrt3}2=\dfrac{a^2\sqrt6}2$.<br>$d=\dfrac{3V}S=\dfrac{a^3\sqrt3/2}{a^2\sqrt6/2}=\dfrac{a\sqrt2}2$."),
  E(r"Cho hình lăng trụ $ABC.A'B'C'$ có đáy là tam giác đều cạnh $a$, hình chiếu của $A'$ trên $(ABC)$ là trung điểm $H$ của $AB$, góc giữa $AA'$ và đáy bằng $60^\circ$. Tính thể tích khối lăng trụ.", r"$A'H=AH\tan60^\circ=\dfrac{a\sqrt3}2$.<br>$V=\dfrac{a^2\sqrt3}4\cdot\dfrac{a\sqrt3}2=\dfrac{3a^3}8$."),
 ]),
 bo(KEY, "vd", "Bài tập vận dụng", "Nâng cao", 55, mc=[
  C(r"Một bể cá hình hộp chữ nhật dài 80 cm, rộng 40 cm, nước cao 30 cm. Thả hòn non bộ chìm hẳn thì nước dâng thêm 2 cm. Thể tích hòn non bộ là", "$6,4$ lít", ["$96$ lít", "$64$ lít", "$3,2$ lít"], r"$80\cdot40\cdot2=6400$ cm³."),
  C(r"Từ tấm bìa hình vuông cạnh 60 cm, cắt ở bốn góc bốn hình vuông cạnh 10 cm rồi gấp lại thành hộp không nắp. Thể tích hộp là", r"$16\,000$ cm³", [r"$25\,000$ cm³", r"$36\,000$ cm³", r"$12\,000$ cm³"], r"$40\cdot40\cdot10$."),
  C(r"Một kim tự tháp dạng chóp tứ giác đều có cạnh đáy 230 m, chiều cao 147 m. Thể tích xấp xỉ", "$2,59$ triệu m³", ["$7,78$ triệu m³", "$3,89$ triệu m³", "$0,26$ triệu m³"], r"$\dfrac13\cdot230^2\cdot147=2\,592\,100$."),
 ], tf=[
  F(r"Một khối bê tông dạng chóp cụt tứ giác đều có cạnh đáy lớn 2 m, cạnh đáy nhỏ 1 m, chiều cao 1,5 m." + cut(), (r"Diện tích hai đáy là 4 m² và 1 m².", 1, r"$2^2$ và $1^2$."), (r"Thể tích khối bê tông là 3,5 m³.", 1, r"$\dfrac{1,5}3(4+1+2)=3,5$."), (r"Nếu 1 m³ bê tông nặng 2,4 tấn thì khối này nặng 8,4 tấn.", 1, r"$3,5\cdot2,4=8,4$."), (r"Thể tích bằng trung bình cộng thể tích hai khối hộp có đáy lần lượt là hai đáy, cùng chiều cao.", 0, r"Trung bình cộng bằng $\dfrac{6+1,5}2=3,75$, khác 3,5.")),
 ], sa=[
  S(r"Một bể bơi có mặt cắt dọc là hình thang vuông: dài 25 m, sâu 1 m ở đầu nông và 2 m ở đầu sâu. Bể rộng 10 m. Bể chứa được bao nhiêu mét khối nước?", 375, r"Khối lăng trụ đứng đáy hình thang: $\dfrac{(1+2)\cdot25}2\cdot10=375$.", "m³"),
  S(r"Một lều trại dạng chóp tứ giác đều, cạnh đáy 3 m, cạnh bên 2,5 m. Tính thể tích không khí trong lều theo mét khối (làm tròn đến hàng phần trăm).", 3.97, r"$SO=\sqrt{6,25-4,5}=\sqrt{1,75}$, $V=\dfrac13\cdot9\cdot\sqrt{1,75}\approx3,97$.", "m³"),
  S(r"Cho hình lập phương cạnh 6. Nối tâm 6 mặt tạo thành một khối tám mặt. Tính thể tích khối đó.", 36, r"Gồm hai khối chóp đáy là hình vuông có đường chéo 6 (diện tích 18), chiều cao 3: $2\cdot\dfrac13\cdot18\cdot3=36$."),
 ], es=[
  E(r"Người ta làm một khuôn đá dạng chóp cụt tứ giác đều: đáy trên cạnh 4 cm, đáy dưới cạnh 3 cm, chiều cao 3 cm. Khay có 12 khuôn như thế.<br>a) Tính thể tích một viên đá.<br>b) Cần bao nhiêu mililít nước để đổ đầy khay, biết nước khi đông tăng thể tích khoảng 9% và viên đá vừa đầy khuôn (làm tròn đến hàng đơn vị)?", r"a) $V=\dfrac33(16+9+12)=37$ (cm³).<br>b) Thể tích đá cả khay: $37\cdot12=444$ cm³. Thể tích nước cần: $444:1,09\approx407$ (ml)."),
  E(r"Cho hình chóp $S.ABCD$ có đáy là hình vuông cạnh $a$, $SA\perp(ABCD)$, $SA=a$. Gọi $M$ là trung điểm $SB$. Tính thể tích khối tứ diện $MACD$ và khoảng cách từ $D$ đến $(MAC)$.", r"Khoảng cách từ $M$ đến đáy bằng $\dfrac a2$: $V=\dfrac13\cdot\dfrac{a^2}2\cdot\dfrac a2=\dfrac{a^3}{12}$.<br>$MA=\dfrac{a\sqrt2}2$; $BC\perp(SAB)$ nên $MC=\sqrt{\dfrac{a^2}2+a^2}=\dfrac{a\sqrt6}2$; $AC=a\sqrt2$. $MA^2+MC^2=2a^2=AC^2$ nên tam giác $MAC$ vuông tại $M$, diện tích $\dfrac12\cdot\dfrac{a\sqrt2}2\cdot\dfrac{a\sqrt6}2=\dfrac{a^2\sqrt3}4$.<br>$d=\dfrac{3V}S=\dfrac{a^3/4}{a^2\sqrt3/4}=\dfrac{a\sqrt3}3$."),
  E(r"Một hộp sữa hình hộp chữ nhật có đáy là hình vuông cạnh $x$ (cm), thể tích 1000 cm³.<br>a) Viết chiều cao $h$ theo $x$.<br>b) Viết diện tích toàn phần $S(x)$ và tính $S$ khi $x=8$; $x=10$; $x=12$. Trong ba trường hợp, cạnh nào tốn ít vật liệu nhất?", r"a) $h=\dfrac{1000}{x^2}$.<br>b) $S(x)=2x^2+4xh=2x^2+\dfrac{4000}x$.<br>$S(8)=628$; $S(10)=600$; $S(12)\approx621,3$ (cm²). Cạnh 10 cm tốn ít nhất."),
 ]),
]
