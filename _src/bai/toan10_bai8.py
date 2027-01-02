# Toan 10 (KNTT, tap 1) - Bai 8. Tong va hieu cua hai vecto: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai8"
v = lambda s: r"\overrightarrow{%s}" % s
BD = ve((-.5, 5), (-.5, 3.4), s=44, truc=False, vec=[((0, 0), (3, 2.5)), ((3, 2.5), (4.5, 0)), ((0, 0), (4.5, 0), DO)], diem=[(0, 0, "A", "l"), (3, 2.5, "B", "t"), (4.5, 0, "C", "r")], chu=[(1.5, 1.25, "a", "tl"), (3.75, 1.25, "b", "r"), (2.25, 0, "a + b", "b")])
HB = ve((-.5, 5.7), (-.5, 3.1), s=44, truc=False, doan=[((1.2, 2.5), (5.2, 2.5)), ((4, 0), (5.2, 2.5))], vec=[((0, 0), (4, 0)), ((0, 0), (1.2, 2.5)), ((0, 0), (5.2, 2.5), DO)], diem=[(0, 0, "A", "l"), (4, 0, "B", "b"), (5.2, 2.5, "C", "t"), (1.2, 2.5, "D", "t")])
PHIEU = [
 chon("t", "Hoạt động 1. Tổng của hai vectơ", r"Từ điểm $A$ dựng $\overrightarrow{AB}=\vec a$, từ $B$ dựng $\overrightarrow{BC}=\vec b$." + BD,
      r"<p>a) $\vec a+\vec b=$ [[vectơ AC|vectơ CA|vectơ BC]].</p><p>b) Quy tắc ba điểm: $\overrightarrow{AB}+\overrightarrow{BC}=$ [[vectơ AC|vectơ CA|vectơ BA]]; $\overrightarrow{MN}+\overrightarrow{NP}=$ [[vectơ MP|vectơ PM|vectơ NM]].</p>", phan="I. Hình thành kiến thức"),
 chon("hb", "Hoạt động 2. Quy tắc hình bình hành", "Cho hình bình hành $ABCD$." + HB,
      r"<p>a) $\overrightarrow{BC}=$ [[vectơ AD|vectơ DA|vectơ CB]] nên $\overrightarrow{AB}+\overrightarrow{AD}=\overrightarrow{AB}+\overrightarrow{BC}=$ [[vectơ AC|vectơ BD|vectơ DB]].</p><p>b) $\overrightarrow{CB}+\overrightarrow{CD}=$ [[vectơ CA|vectơ AC|vectơ BD]].</p>",
      r"Tính chất: $\vec a+\vec b=\vec b+\vec a$; $(\vec a+\vec b)+\vec c=\vec a+(\vec b+\vec c)$; $\vec a+\vec0=\vec a$. Với mọi $\vec a,\vec b$: $|\vec a+\vec b|\le|\vec a|+|\vec b|$."),
 chon("h", "Hoạt động 3. Hiệu của hai vectơ", r"Vectơ đối của $\vec a$, kí hiệu $-\vec a$, là vectơ ngược hướng và cùng độ dài với $\vec a$. Hiệu $\vec a-\vec b=\vec a+(-\vec b)$.",
      r"<p>a) $-\overrightarrow{AB}=$ [[vectơ BA|vectơ AB|vectơ 0]].</p><p>b) $\overrightarrow{OA}-\overrightarrow{OB}=\overrightarrow{OA}+\overrightarrow{BO}=$ [[vectơ BA|vectơ AB|vectơ OB]].</p><p>c) $\overrightarrow{MN}-\overrightarrow{MP}=$ [[vectơ PN|vectơ NP|vectơ PM]].</p>", "Ghi nhớ: hai vectơ chung điểm đầu thì hiệu là vectơ nối hai điểm cuối, chiều từ điểm cuối của vectơ trừ đến điểm cuối của vectơ bị trừ."),
 chon("tt", "Hoạt động 4. Trung điểm và trọng tâm", "Điền kết quả.", r"<p>a) $I$ là trung điểm của đoạn $AB$ khi và chỉ khi $\overrightarrow{IA}+\overrightarrow{IB}=$ [[vectơ 0|vectơ AB|vectơ IA]].</p><p>b) $G$ là trọng tâm của tam giác $ABC$ khi và chỉ khi $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}=$ [[vectơ 0|vectơ GA|vectơ AC]].</p>"),
 viet("l1", "Bài 1. Rút gọn", r"Rút gọn:<br>a) $\overrightarrow{AB}+\overrightarrow{CD}+\overrightarrow{BC}$;<br>b) $\overrightarrow{MA}-\overrightarrow{MB}+\overrightarrow{AC}$.", r"a) $=(\overrightarrow{AB}+\overrightarrow{BC})+\overrightarrow{CD}=\overrightarrow{AC}+\overrightarrow{CD}=\overrightarrow{AD}$.<br>b) $=\overrightarrow{BA}+\overrightarrow{AC}=\overrightarrow{BC}$.", "II. Luyện tập"),
 viet("l2", "Bài 2. Tính độ dài", r"Cho hình vuông $ABCD$ cạnh 2. Tính $|\overrightarrow{AB}+\overrightarrow{AD}|$ và $|\overrightarrow{AB}-\overrightarrow{AC}|$.", r"$|\overrightarrow{AB}+\overrightarrow{AD}|=|\overrightarrow{AC}|=2\sqrt2$.<br>$|\overrightarrow{AB}-\overrightarrow{AC}|=|\overrightarrow{CB}|=2$."),
 viet("l3", "Bài 3. Chứng minh đẳng thức", r"Cho bốn điểm $A$, $B$, $C$, $D$. Chứng minh $\overrightarrow{AB}+\overrightarrow{CD}=\overrightarrow{AD}+\overrightarrow{CB}$.", r"$\overrightarrow{AB}+\overrightarrow{CD}=(\overrightarrow{AD}+\overrightarrow{DB})+(\overrightarrow{CB}+\overrightarrow{BD})=\overrightarrow{AD}+\overrightarrow{CB}+(\overrightarrow{DB}+\overrightarrow{BD})=\overrightarrow{AD}+\overrightarrow{CB}$."),
 viet("vd", "Bài 4. Thuyền qua sông", "Một thuyền máy đi vuông góc với bờ sông, vận tốc của thuyền so với nước là 8 km/h. Dòng nước chảy với vận tốc 6 km/h dọc theo bờ. Tính độ lớn vận tốc thực của thuyền so với bờ.", r"Vận tốc thực là tổng của hai vectơ vận tốc vuông góc. Theo quy tắc hình bình hành (ở đây là hình chữ nhật), độ lớn là $\sqrt{8^2+6^2}=10$ km/h.", "III. Vận dụng"),
]
BAI_TAP = [
 bo("toan10-bai8-cb", "Bài tập cơ bản", "Cơ bản", 40, mc=[
   C(f"Với ba điểm $A$, $B$, $C$ bất kì, ${v('AB')}+{v('BC')}$ bằng", f"${v('AC')}$", f"${v('CA')}$", f"${v('BA')}$", r"$\vec0$", "Quy tắc ba điểm."),
   C(f"Với ba điểm $O$, $A$, $B$, ${v('OA')}-{v('OB')}$ bằng", f"${v('BA')}$", f"${v('AB')}$", f"${v('OB')}$", f"${v('AO')}$", "Quy tắc hiệu: từ $B$ đến $A$."),
   C(f"Cho hình bình hành $ABCD$. ${v('AB')}+{v('AD')}$ bằng", f"${v('AC')}$", f"${v('BD')}$", f"${v('CA')}$", f"${v('DB')}$", "Quy tắc hình bình hành."),
   C(f"Cho hình bình hành $ABCD$. ${v('AB')}-{v('AD')}$ bằng", f"${v('DB')}$", f"${v('BD')}$", f"${v('AC')}$", f"${v('CA')}$", "Quy tắc hiệu."),
   C(f"Vectơ đối của ${v('MN')}$ là", f"${v('NM')}$", f"${v('MN')}$", r"$\vec0$", "$MN$", "Cùng độ dài, ngược hướng."),
   C("$I$ là trung điểm của $AB$. Khẳng định nào đúng?", f"${v('IA')}+{v('IB')}=\\vec0$", f"${v('IA')}={v('IB')}$", f"${v('AI')}+{v('IB')}=\\vec0$", f"${v('IA')}-{v('IB')}=\\vec0$", "Hai vectơ đối nhau."),
   C("$G$ là trọng tâm tam giác $ABC$. Khẳng định nào đúng?", f"${v('GA')}+{v('GB')}+{v('GC')}=\\vec0$", f"${v('AG')}+{v('BG')}={v('CG')}$", f"${v('GA')}={v('GB')}={v('GC')}$", f"${v('GA')}+{v('GB')}={v('GC')}$", "Tính chất trọng tâm."),
   C(f"${v('AB')}+{v('BC')}+{v('CD')}$ bằng", f"${v('AD')}$", f"${v('DA')}$", f"${v('BD')}$", f"${v('AC')}$", "Áp dụng quy tắc ba điểm liên tiếp."),
   C(f"${v('MN')}+{v('PM')}$ bằng", f"${v('PN')}$", f"${v('NP')}$", f"${v('MP')}$", f"${v('NM')}$", f"${v('PM')}+{v('MN')}={v('PN')}$."),
   C(f"Cho tam giác đều $ABC$ cạnh 3. $|{v('AB')}+{v('BC')}|$ bằng", "$3$", "$6$", r"$3\sqrt3$", "$0$", f"$|{v('AC')}|=3$."),
   C(f"Cho hình vuông $ABCD$ cạnh 5. $|{v('AB')}+{v('AD')}|$ bằng", r"$5\sqrt2$", "$10$", "$5$", r"$\dfrac{5\sqrt2}2$", f"$|{v('AC')}|=5\\sqrt2$."),
   C(r"Hai lực cùng hướng có độ lớn 30 N và 50 N. Hợp lực có độ lớn", "80 N", "20 N", "40 N", "1500 N", "Cùng hướng thì độ dài của tổng bằng tổng độ dài."),
   C(f"Cho tam giác $ABC$. Đẳng thức nào <b>sai</b>?", f"${v('AB')}-{v('AC')}={v('BC')}$", f"${v('AB')}+{v('BC')}={v('AC')}$", f"${v('CA')}+{v('AB')}={v('CB')}$", f"${v('BA')}-{v('BC')}={v('CA')}$", f"${v('AB')}-{v('AC')}={v('CB')}$."),
   C(f"Cho hình bình hành $ABCD$ tâm $O$. ${v('OA')}+{v('OB')}+{v('OC')}+{v('OD')}$ bằng", r"$\vec0$", f"${v('AC')}$", f"${v('AB')}$", f"${v('OA')}$", f"${v('OA')}+{v('OC')}=\\vec0$, ${v('OB')}+{v('OD')}=\\vec0$."),
  ], tf=[
   D("Cho hình bình hành $ABCD$." + HB, (f"${v('BA')}+{v('BC')}={v('BD')}$.", True, "Quy tắc hình bình hành tại đỉnh $B$."), (f"${v('AC')}-{v('AB')}={v('AD')}$.", True, f"${v('BC')}={v('AD')}$."), (f"${v('AB')}+{v('CD')}=\\vec0$.", True, "Hai vectơ đối nhau."), (f"${v('AD')}+{v('BC')}=\\vec0$.", False, "Hai vectơ bằng nhau, tổng khác $\\vec0$.")),
   D("Cho tam giác $ABC$ vuông tại $A$, $AB=3$, $AC=4$.", (f"$|{v('AB')}+{v('AC')}|=5$.", True, "Đường chéo hình chữ nhật có hai cạnh 3 và 4."), (f"$|{v('AB')}-{v('AC')}|=5$.", True, f"$|{v('CB')}|=5$."), (f"$|{v('BA')}+{v('AC')}|=7$.", False, f"$|{v('BC')}|=5$."), (f"${v('AB')}+{v('BC')}+{v('CA')}=\\vec0$.", True, f"${v('AC')}+{v('CA')}=\\vec0$.")),
  ], sa=[
   S(f"Cho hình chữ nhật $ABCD$ có $AB=6$, $BC=8$. Tính $|{v('AB')}+{v('AD')}|$.", 10, f"$|{v('AC')}|=\\sqrt{{36+64}}$."),
   S("Hai lực vuông góc có độ lớn 5 N và 12 N cùng tác dụng vào một vật. Độ lớn hợp lực là bao nhiêu niu-tơn?", 13, r"$\sqrt{25+144}$.", "N"),
   S(f"Cho đoạn thẳng $AB=10$ với trung điểm $I$. Tính $|{v('IA')}-{v('IB')}|$.", 10, f"$|{v('BA')}|=10$."),
  ]),
 bo("toan10-bai8-lt", "Bài tập luyện thêm", "Vừa", 45, mc=[
   C(f"Rút gọn ${v('AB')}-{v('CB')}+{v('CD')}$ được", f"${v('AD')}$", f"${v('DA')}$", f"${v('AC')}$", f"${v('BD')}$", f"${v('AB')}+{v('BC')}+{v('CD')}$."),
   C(f"Cho tam giác đều $ABC$ cạnh $a$. $|{v('AB')}+{v('AC')}|$ bằng", r"$a\sqrt3$", "$a$", "$2a$", r"$\dfrac{a\sqrt3}2$", r"Hai lần đường trung tuyến: $2\cdot\dfrac{a\sqrt3}2$."),
   C(f"Cho tam giác đều $ABC$ cạnh $a$, trọng tâm $G$. $|{v('GB')}+{v('GC')}|$ bằng", r"$\dfrac{a\sqrt3}3$", r"$\dfrac{2a\sqrt3}3$", r"$\dfrac{a\sqrt3}6$", "$a$", f"${v('GB')}+{v('GC')}=-{v('GA')}$; $GA=\\dfrac{{a\\sqrt3}}3$."),
   C("Cho lục giác đều $ABCDEF$ tâm $O$. " + f"${v('OA')}+{v('OC')}+{v('OE')}$ bằng", r"$\vec0$", f"${v('OB')}$", f"${v('OD')}$", f"${v('AE')}$", "$O$ là trọng tâm tam giác đều $ACE$."),
   C(f"Điểm $M$ thỏa mãn ${v('MA')}-{v('MB')}+{v('MC')}=\\vec0$ ($A$, $B$, $C$ không thẳng hàng). Khẳng định nào đúng?", "$ABCM$ là hình bình hành", "$M$ là trọng tâm tam giác $ABC$", "$ACBM$ là hình bình hành", "$M$ là trung điểm của $AC$", f"${v('BA')}+{v('MC')}=\\vec0\\Rightarrow{v('MC')}={v('AB')}$, nên $ABCM$ là hình bình hành."),
   C(r"Cho $|\vec a|=3$, $|\vec b|=5$. Giá trị lớn nhất của $|\vec a+\vec b|$ là", "$8$", "$2$", r"$\sqrt{34}$", "$15$", "Đạt khi hai vectơ cùng hướng."),
   C(r"Cho $|\vec a|=3$, $|\vec b|=5$ và $\vec a$, $\vec b$ ngược hướng. $|\vec a+\vec b|$ bằng", "$2$", "$8$", "$4$", "$15$", "$5-3=2$."),
   C("Hai lực cùng độ lớn 100 N tạo với nhau góc $120^\\circ$. Hợp lực có độ lớn", "100 N", r"$100\sqrt3$ N", "200 N", "50 N", "Hình thoi có góc $120^\\circ$, đường chéo xuất phát từ đỉnh đó bằng cạnh."),
   C("Cho tam giác $ABC$ có $M$ là trung điểm của $BC$. " + f"${v('AM')}-{v('BM')}$ bằng", f"${v('AB')}$", f"${v('BA')}$", f"${v('AC')}$", f"${v('MC')}$", f"${v('AM')}+{v('MB')}={v('AB')}$."),
   C("Cho 5 điểm $A,B,C,D,E$. " + f"${v('AB')}+{v('CD')}+{v('EA')}+{v('BC')}$ bằng", f"${v('ED')}$", f"${v('DE')}$", f"${v('AE')}$", r"$\vec0$", f"${v('EA')}+{v('AB')}+{v('BC')}+{v('CD')}={v('ED')}$."),
  ], tf=[
   D("Cho hình vuông $ABCD$ cạnh $a$, tâm $O$.", (f"$|{v('OA')}+{v('OB')}|=a$.", True, "Tổng là đường chéo của hình vuông dựng trên $OA$, $OB$, dài $a$."), (f"$|{v('AB')}+{v('AC')}|=a\\sqrt5$.", True, r"Hai lần trung tuyến từ $A$ đến trung điểm $BC$: $2\cdot\dfrac{a\sqrt5}2$."), (f"${v('AB')}+{v('CD')}+{v('BC')}={v('AD')}$.", True, "Đổi thứ tự rồi dùng quy tắc ba điểm."), (f"$|{v('AC')}+{v('BD')}|=a\\sqrt2$.", False, f"${v('AC')}+{v('BD')}=2{v('AD')}$, độ dài $2a$.")),
   D("Một máy bay bay về hướng bắc với vận tốc 400 km/h so với không khí, gió thổi về hướng đông với vận tốc 30 km/h.", ("Vận tốc của máy bay so với mặt đất là tổng của hai vectơ vận tốc trên.", True, "Quy tắc cộng vận tốc."), ("Độ lớn vận tốc so với mặt đất là 430 km/h.", False, r"$\sqrt{400^2+30^2}\approx401{,}1$ km/h."), ("Máy bay bị lệch về phía đông so với hướng bắc.", True, "Do có thành phần gió về hướng đông."), ("Nếu gió thổi về hướng nam thì độ lớn vận tốc so với mặt đất là 370 km/h.", True, "Hai vectơ ngược hướng.")),
  ], sa=[
   S("Cho hình thoi $ABCD$ cạnh 6, $\\widehat{BAD}=60^\\circ$. Tính " + f"$|{v('AB')}-{v('AD')}|$.", 6, "$|\\overrightarrow{DB}|=6$ vì tam giác $ABD$ đều."),
   S("Cho tam giác $ABC$ vuông tại $A$ có $BC=14$, $M$ là trung điểm $BC$. Tính " + f"$|{v('AB')}+{v('AC')}|$.", 14, "$2AM=BC=14$."),
   S("Ba lực cùng tác dụng vào một vật, vật đứng yên. Hai lực đầu vuông góc, có độ lớn 9 N và 12 N. Độ lớn lực thứ ba là bao nhiêu niu-tơn?", 15, r"Lực thứ ba đối với hợp lực của hai lực đầu: $\sqrt{81+144}=15$.", "N"),
   S("Cho hình chữ nhật $ABCD$ có $AB=4$, $AD=3$, tâm $O$. Tính " + f"$|{v('OA')}+{v('OB')}|$.", 3, "Bằng hai lần khoảng cách từ $O$ đến trung điểm $AB$: $2\\cdot1{,}5=3$."),
  ], es=[
   E(f"Cho hình bình hành $ABCD$ và điểm $M$ bất kì. Chứng minh ${v('MA')}+{v('MC')}={v('MB')}+{v('MD')}$.", f"${v('MA')}-{v('MB')}={v('BA')}$ và ${v('MD')}-{v('MC')}={v('CD')}$. Vì $ABCD$ là hình bình hành nên ${v('BA')}={v('CD')}$. Suy ra ${v('MA')}-{v('MB')}={v('MD')}-{v('MC')}$, hay ${v('MA')}+{v('MC')}={v('MB')}+{v('MD')}$."),
   E(f"Cho sáu điểm $A,B,C,D,E,F$. Chứng minh ${v('AD')}+{v('BE')}+{v('CF')}={v('AE')}+{v('BF')}+{v('CD')}$.", f"Vế trái trừ vế phải: $({v('AD')}-{v('AE')})+({v('BE')}-{v('BF')})+({v('CF')}-{v('CD')})={v('ED')}+{v('FE')}+{v('DF')}={v('ED')}+{v('DF')}+{v('FE')}=\\vec0$. Vậy hai vế bằng nhau."),
  ]),
 bo("toan10-bai8-vd", "Bài tập vận dụng", "Nâng cao", 45, mc=[
   C(f"Cho hai điểm $A$, $B$ phân biệt. Tập hợp các điểm $M$ thỏa mãn $|{v('MA')}+{v('MB')}|=|{v('MA')}-{v('MB')}|$ là", "đường tròn đường kính $AB$", "đường trung trực của $AB$", "trung điểm của $AB$", "đường thẳng $AB$", "Vế trái bằng $2MI$ ($I$ là trung điểm), vế phải bằng $AB$. Vậy $MI=\\dfrac{AB}2$."),
   C(r"Cho $\vec a$, $\vec b$ khác $\vec0$ thỏa mãn $|\vec a+\vec b|=|\vec a-\vec b|$. Khi đó $\vec a$ và $\vec b$ có giá", "vuông góc", "song song", "trùng nhau", "tạo góc $60^\\circ$", "Hình bình hành có hai đường chéo bằng nhau là hình chữ nhật."),
   C(f"Cho tam giác $ABC$ và điểm $M$ thỏa mãn $|{v('MA')}-{v('MB')}|=|{v('MC')}|$. Tập hợp điểm $M$ là", "đường tròn tâm $C$ bán kính $AB$", "đường tròn đường kính $AB$", "đường trung trực của $AB$", "đường tròn tâm $C$ bán kính $\\dfrac{AB}2$", f"${v('MA')}-{v('MB')}={v('BA')}$ nên $MC=AB$."),
   C("Thuyền đi với vận tốc 10 km/h so với nước, nước chảy 5 km/h dọc bờ. Để thuyền sang bờ bên kia theo đường vuông góc với bờ, độ lớn vận tốc thực là", r"$5\sqrt3$ km/h", r"$5\sqrt5$ km/h", "$15$ km/h", "$5$ km/h", r"Vận tốc so với nước là cạnh huyền: $\sqrt{100-25}=5\sqrt3$."),
   C(r"Cho $|\vec a|=|\vec b|=|\vec a-\vec b|=4$. $|\vec a+\vec b|$ bằng", r"$4\sqrt3$", "$8$", "$4$", r"$4\sqrt2$", r"Tam giác đều cạnh 4, tổng bằng hai lần đường cao: $2\cdot2\sqrt3$."),
   C("Ba lực cùng độ lớn $F$ tác dụng vào một điểm, đôi một tạo với nhau góc $120^\\circ$ trong mặt phẳng. Hợp lực có độ lớn", "$0$", "$F$", "$3F$", "$2F$", "Hai lực đầu có hợp lực độ lớn $F$, ngược hướng với lực thứ ba."),
  ], tf=[
   D("Một vật nặng có trọng lượng 60 N được treo bởi hai sợi dây như nhau, mỗi dây tạo với phương thẳng đứng góc $60^\\circ$ ở hai phía. Vật đứng yên.", ("Tổng của trọng lực và hai lực căng dây bằng $\\vec0$.", True, "Vật cân bằng."), ("Hợp lực của hai lực căng dây có độ lớn 60 N.", True, "Cân bằng với trọng lực."), ("Mỗi dây chịu lực căng 60 N.", True, "Hai lực căng bằng nhau, góc giữa chúng $120^\\circ$ nên hợp lực bằng mỗi lực."), ("Nếu hai dây thẳng đứng thì mỗi dây vẫn chịu lực căng 60 N.", False, "Khi đó mỗi dây chịu 30 N.")),
  ], sa=[
   S("Cho hình thang vuông $ABCD$ ($\\widehat A=\\widehat D=90^\\circ$) có $AB=2$, $AD=4$, $CD=5$. Tính " + f"$|{v('AD')}+{v('DC')}+{v('CB')}|$.", 2, f"Bằng $|{v('AB')}|=2$."),
   S("Cho tam giác đều $ABC$ cạnh 6, $H$ là trung điểm $BC$. Tính " + f"$|{v('CA')}-{v('HC')}|^2$.", 63, r"$\overrightarrow{CA}-\overrightarrow{HC}=\overrightarrow{CA}+\overrightarrow{CH}$, độ dài gấp đôi trung tuyến từ $C$ của tam giác $CAH$. $AH\perp CH$, $AH=3\sqrt3$, $CH=3$. Trung tuyến bình phương $=3^2+\left(\dfrac{3\sqrt3}2\right)^2=\dfrac{63}4$. Gấp đôi độ dài thì bình phương bằng 63."),
   S("Hai người kéo một vật bằng hai lực vuông góc nhau, hợp lực 50 N, một lực có độ lớn 30 N. Lực còn lại có độ lớn bao nhiêu niu-tơn?", 40, r"$\sqrt{2500-900}$.", "N"),
   S("Cho tam giác $ABC$ nội tiếp đường tròn bán kính 5, tâm $O$, $BC=8$, góc $A$ nhọn. Tính " + f"$|{v('OB')}+{v('OC')}|$.", 6, "Khoảng cách từ $O$ đến trung điểm $BC$: $\\sqrt{25-16}=3$. Tổng có độ dài 6."),
  ], es=[
   E(f"Cho tam giác $ABC$. Về phía ngoài tam giác vẽ các hình bình hành $ABIJ$, $BCPQ$, $CARS$. Chứng minh ${v('RJ')}+{v('IQ')}+{v('PS')}=\\vec0$.", f"${v('RJ')}={v('RA')}+{v('AJ')}$, ${v('IQ')}={v('IB')}+{v('BQ')}$, ${v('PS')}={v('PC')}+{v('CS')}$.<br>Từ các hình bình hành: ${v('AJ')}={v('BI')}=-{v('IB')}$; ${v('BQ')}={v('CP')}=-{v('PC')}$; ${v('CS')}={v('AR')}=-{v('RA')}$.<br>Cộng lại được $\\vec0$."),
   E("Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$, trực tâm $H$, $D$ là điểm đối xứng của $A$ qua $O$. Chứng minh " + f"${v('HB')}+{v('HC')}={v('HD')}$.", "$DB\\perp AB$, $DC\\perp AC$ (góc nội tiếp chắn nửa đường tròn). $CH\\perp AB$, $BH\\perp AC$ nên $CH\\parallel DB$, $BH\\parallel DC$. Tứ giác $HBDC$ là hình bình hành, do đó " + f"${v('HB')}+{v('HC')}={v('HD')}$."),
   E("Một chiếc thuyền muốn đi từ $A$ sang đúng điểm $B$ đối diện bên kia sông rộng 600 m. Nước chảy 3 km/h, thuyền có vận tốc 5 km/h so với nước. Hỏi thuyền phải hướng mũi thế nào và mất bao lâu?", "Mũi thuyền phải chếch về phía thượng nguồn sao cho thành phần vận tốc dọc bờ bằng 3 km/h ngược dòng. Gọi $\\alpha$ là góc giữa hướng mũi thuyền và $AB$: $\\sin\\alpha=\\dfrac35$, $\\alpha\\approx37^\\circ$.<br>Vận tốc thực: $\\sqrt{25-9}=4$ km/h. Thời gian: $0{,}6:4=0{,}15$ giờ $=9$ phút."),
  ]),
]
