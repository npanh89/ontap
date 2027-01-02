# Toan 10 (KNTT, tap 1) - Bai 7. Cac khai niem mo dau ve vecto: phieu hoc tap + 3 bo bai tap
from toan10_chung import *
KEY = "toan10-bai7"
LD = ve((0, 9), (0, 5), s=36, truc=False, luoi=True, vec=[((1, 1), (3, 2)), ((4, 1), (6, 2), DO), ((3, 4), (1, 3)), ((5, 3), (8, 4.5))], chu=[(2, 1.5, "a", "t"), (5, 1.5, "b", "t"), (2, 3.5, "c", "t"), (6.5, 3.75, "d", "t")])
HBH = ve((-.5, 6), (-.5, 3.5), s=42, truc=False, doan=[((1.2, 3), (5.4, 3)), ((5.4, 3), (4.2, 0)), ((4.2, 0), (0, 0)), ((0, 0), (1.2, 3)), ((1.2, 3), (4.2, 0)), ((5.4, 3), (0, 0))], diem=[(1.2, 3, "A", "t"), (5.4, 3, "B", "t"), (4.2, 0, "C", "b"), (0, 0, "D", "b"), (2.7, 1.5, "O", "b")])
PHIEU = [
 chon("kn", "Hoạt động 1. Khái niệm vectơ", "Một ô tô chạy 50 km theo hướng từ $A$ đến $B$. Đại lượng này có cả độ lớn và hướng.",
      r"<p>a) Vectơ là một [[đoạn thẳng có hướng|đoạn thẳng|đường thẳng]].</p><p>b) Vectơ có điểm đầu $A$, điểm cuối $B$ kí hiệu là [[vectơ AB|vectơ BA|đoạn AB]].</p><p>c) Độ dài của $\overrightarrow{AB}$, kí hiệu $|\overrightarrow{AB}|$, là [[khoảng cách giữa A và B|hướng từ A đến B|diện tích]].</p><p>d) Hai vectơ $\overrightarrow{AB}$ và $\overrightarrow{BA}$ có độ dài [[bằng nhau|khác nhau]] và hướng [[ngược nhau|giống nhau]].</p>", phan="I. Hình thành kiến thức"),
 chon("cp", "Hoạt động 2. Hai vectơ cùng phương, cùng hướng, bằng nhau", r"Quan sát các vectơ $\vec a,\vec b,\vec c,\vec d$ trên lưới ô vuông." + LD,
      r"<p>a) $\vec a$ và $\vec b$: [[cùng hướng|ngược hướng|không cùng phương]], độ dài [[bằng nhau|khác nhau]], nên $\vec a$ [[=|≠]] $\vec b$.</p><p>b) $\vec a$ và $\vec c$: [[ngược hướng|cùng hướng|không cùng phương]], độ dài [[bằng nhau|khác nhau]].</p><p>c) $\vec a$ và $\vec d$: [[cùng hướng|ngược hướng|không cùng phương]], độ dài [[khác nhau|bằng nhau]].</p>",
      r"Ghi nhớ: hai vectơ cùng phương nếu giá của chúng song song hoặc trùng nhau. $\vec a=\vec b$ khi chúng cùng hướng và cùng độ dài. Vectơ-không $\vec0$ có độ dài 0, cùng phương và cùng hướng với mọi vectơ."),
 chon("hbh", "Hoạt động 3. Vectơ bằng nhau trong hình bình hành", "Cho hình bình hành $ABCD$ tâm $O$." + HBH,
      hang((r"a) $\overrightarrow{AB}$ bằng vectơ", "[[vectơ DC|vectơ CD|vectơ BA]]"), (r"b) $\overrightarrow{AD}$ bằng vectơ", "[[vectơ BC|vectơ CB|vectơ DA]]"), (r"c) $\overrightarrow{AO}$ bằng vectơ", "[[vectơ OC|vectơ OA|vectơ OB]]"), (r"d) $\overrightarrow{OB}$ bằng vectơ", "[[vectơ DO|vectơ OD|vectơ BO]]")), r"Ghi nhớ: tứ giác $ABCD$ là hình bình hành khi và chỉ khi $\overrightarrow{AB}=\overrightarrow{DC}$."),
 chon("l1", "Bài 1. Ba điểm thẳng hàng", "Ba điểm phân biệt $A$, $B$, $C$ thẳng hàng, $B$ nằm giữa $A$ và $C$.", hang((r"a) $\overrightarrow{AB}$ và $\overrightarrow{AC}$", "[[cùng hướng|ngược hướng]]"), (r"b) $\overrightarrow{BA}$ và $\overrightarrow{BC}$", "[[ngược hướng|cùng hướng]]"), (r"c) $\overrightarrow{CA}$ và $\overrightarrow{CB}$", "[[cùng hướng|ngược hướng]]")), r"Ba điểm phân biệt $A$, $B$, $C$ thẳng hàng khi và chỉ khi $\overrightarrow{AB}$ và $\overrightarrow{AC}$ cùng phương.", "II. Luyện tập"),
 viet("l2", "Bài 2. Tính độ dài", "Cho hình vuông $ABCD$ cạnh 4, tâm $O$. Tính $|\\overrightarrow{AC}|$, $|\\overrightarrow{OB}|$ và kể tên các vectơ bằng $\\overrightarrow{AB}$, có điểm đầu, điểm cuối là các đỉnh.", r"$|\overrightarrow{AC}|=4\sqrt2$; $|\overrightarrow{OB}|=\dfrac{BD}2=2\sqrt2$. Ngoài chính $\overrightarrow{AB}$ chỉ có $\overrightarrow{DC}=\overrightarrow{AB}$."),
 viet("l3", "Bài 3. Chứng minh", "Cho tam giác $ABC$, $M$, $N$, $P$ lần lượt là trung điểm của $AB$, $BC$, $CA$. Chứng minh $\\overrightarrow{MN}=\\overrightarrow{AP}$.", r"$MN$ là đường trung bình của tam giác $ABC$ nên $MN\parallel AC$ và $MN=\dfrac12AC=AP$. Hai vectơ $\overrightarrow{MN}$, $\overrightarrow{AP}$ cùng hướng (cùng hướng với $\overrightarrow{AC}$) và cùng độ dài nên bằng nhau."),
 viet("vd", "Bài 4. Hai thuyền trên sông", "Hai thuyền xuất phát cùng lúc: thuyền I từ $A$ đến $B$ cách 3 km về hướng đông; thuyền II từ $C$ đến $D$ cũng 3 km về hướng đông.<br>a) So sánh $\\overrightarrow{AB}$ và $\\overrightarrow{CD}$.<br>b) Nếu $A$, $B$, $C$, $D$ không thẳng hàng thì $ABDC$ là hình gì?", r"a) Hai vectơ cùng hướng, cùng độ dài nên $\overrightarrow{AB}=\overrightarrow{CD}$.<br>b) $AB\parallel CD$, $AB=CD$ nên $ABDC$ là hình bình hành.", "III. Vận dụng"),
]
v = lambda s: r"\overrightarrow{%s}" % s
BAI_TAP = [
 bo("toan10-bai7-cb", "Bài tập cơ bản", "Cơ bản", 35, mc=[
   C("Vectơ là", "một đoạn thẳng có hướng", "một đoạn thẳng", "một đường thẳng", "một tia", "Vectơ có điểm đầu, điểm cuối phân biệt rõ."),
   C("Vectơ có điểm đầu $M$, điểm cuối $N$ được kí hiệu là", f"${v('MN')}$", f"${v('NM')}$", "$MN$", "$|MN|$", "Viết điểm đầu trước, điểm cuối sau."),
   C("Hai vectơ bằng nhau khi chúng", "cùng hướng và cùng độ dài", "cùng phương và cùng độ dài", "cùng hướng", "cùng độ dài", "Cùng phương chưa đủ vì có thể ngược hướng."),
   C(r"Trong hình, vectơ nào bằng vectơ $\vec a$?" + LD, r"$\vec b$", r"$\vec c$", r"$\vec d$", "không có vectơ nào", r"$\vec b$ cùng hướng, cùng độ dài với $\vec a$; $\vec c$ ngược hướng; $\vec d$ dài hơn."),
   C("Cho hình bình hành $ABCD$. Khẳng định nào đúng?", f"${v('AB')}={v('DC')}$", f"${v('AB')}={v('CD')}$", f"${v('AD')}={v('CB')}$", f"${v('AC')}={v('BD')}$", "$AB$ và $DC$ song song, bằng nhau và cùng hướng."),
   C("Từ hai điểm phân biệt $A$, $B$ có bao nhiêu vectơ khác $\\vec0$?", "$2$", "$1$", "$3$", "$4$", f"${v('AB')}$ và ${v('BA')}$."),
   C("Cho tam giác $ABC$. Số vectơ khác $\\vec0$ có điểm đầu, điểm cuối là các đỉnh của tam giác là", "$6$", "$3$", "$9$", "$12$", "$3\\cdot2=6$."),
   C("Cho tam giác đều $ABC$ cạnh 5. Khẳng định nào đúng?", f"$|{v('AB')}|=|{v('BC')}|=5$", f"${v('AB')}={v('BC')}$", f"${v('AB')}={v('AC')}$", f"$|{v('AB')}|=10$", "Cùng độ dài nhưng khác hướng nên không bằng nhau."),
   C("$M$ là trung điểm của đoạn $AB$ khi", f"${v('MA')}$ và ${v('MB')}$ ngược hướng, cùng độ dài", f"${v('MA')}={v('MB')}$", f"${v('AM')}={v('BM')}$", f"$|{v('MA')}|=|{v('MB')}|$", "Nếu chỉ có $MA=MB$ thì $M$ có thể nằm ngoài đường thẳng $AB$."),
   C(r"Khẳng định nào <b>sai</b> về vectơ-không?", "Vectơ-không có độ dài bằng 1", "Vectơ-không có điểm đầu trùng điểm cuối", "Vectơ-không cùng phương với mọi vectơ", "Vectơ-không cùng hướng với mọi vectơ", "Độ dài của $\\vec0$ bằng 0."),
   C("Cho hình chữ nhật $ABCD$ có $AB=6$, $AD=8$. Độ dài của $\\overrightarrow{AC}$ là", "$10$", "$14$", "$7$", "$100$", "$\\sqrt{36+64}=10$."),
   C("Hai vectơ gọi là cùng phương nếu", "giá của chúng song song hoặc trùng nhau", "chúng cùng độ dài", "chúng có chung điểm đầu", "giá của chúng cắt nhau", "Theo định nghĩa."),
  ], tf=[
   D("Cho hình bình hành $ABCD$ tâm $O$." + HBH, (f"${v('OA')}$ và ${v('OC')}$ ngược hướng.", True, "$O$ nằm giữa $A$ và $C$."), (f"${v('OA')}={v('OC')}$.", False, "Cùng độ dài nhưng ngược hướng."), (f"${v('BO')}={v('OD')}$.", True, "$O$ là trung điểm $BD$."), (f"${v('AD')}$ và ${v('BC')}$ cùng hướng.", True, "Chúng bằng nhau.")),
   D("Cho ba điểm $A$, $B$, $C$ thẳng hàng theo thứ tự, $AB=2$, $BC=3$.", (f"${v('AB')}$ và ${v('BC')}$ cùng hướng.", True, "Đều hướng từ $A$ sang $C$."), (f"${v('BA')}$ và ${v('BC')}$ cùng hướng.", False, "$B$ nằm giữa nên chúng ngược hướng."), (f"$|{v('AC')}|=5$.", True, "$2+3$."), (f"${v('CA')}$ và ${v('AB')}$ cùng phương.", True, "Cùng nằm trên một đường thẳng.")),
  ], sa=[
   S("Cho tứ giác $ABCD$. Có bao nhiêu vectơ khác $\\vec0$ có điểm đầu, điểm cuối là các đỉnh của tứ giác?", 12, "$4\\cdot3=12$."),
   S("Cho tam giác $ABC$ vuông tại $A$, $AB=5$, $AC=12$. Tính $|\\overrightarrow{BC}|$.", 13, "$\\sqrt{25+144}=13$."),
  ]),
 bo("toan10-bai7-lt", "Bài tập luyện thêm", "Vừa", 40, mc=[
   C("Cho lục giác đều $ABCDEF$ tâm $O$. Vectơ nào bằng $\\overrightarrow{AB}$?", f"${v('ED')}$", f"${v('DE')}$", f"${v('CO')}$", f"${v('BC')}$", f"${v('AB')}={v('ED')}={v('FO')}={v('OC')}$."),
   C("Cho lục giác đều $ABCDEF$ tâm $O$. Số vectơ khác $\\overrightarrow{OC}$, bằng $\\overrightarrow{OC}$, có điểm đầu và điểm cuối là các đỉnh của lục giác là", "$2$", "$3$", "$4$", "$1$", f"${v('AB')}$ và ${v('ED')}$ (còn ${v('FO')}$ có điểm cuối là $O$)."),
   C("Cho $\\overrightarrow{AB}=\\overrightarrow{CD}$ và $A$, $B$, $C$ không thẳng hàng. Khẳng định nào đúng?", "$ABDC$ là hình bình hành", "$ABCD$ là hình bình hành", "$AD=BC$", "$AB$ cắt $CD$", "$AB$ và $CD$ song song, cùng hướng, bằng nhau nên $ABDC$ là hình bình hành."),
   C("Cho hình thoi $ABCD$ cạnh $a$, $\\widehat{BAD}=60^\\circ$. Độ dài $\\overrightarrow{AC}$ là", r"$a\sqrt3$", "$a$", r"$\dfrac{a\sqrt3}2$", "$2a$", r"Tam giác $ABD$ đều, $AC=2\cdot\dfrac{a\sqrt3}2$."),
   C("Cho tam giác $ABC$, $M$, $N$, $P$ là trung điểm của $BC$, $CA$, $AB$. Số vectơ bằng $\\overrightarrow{MN}$ (không kể chính nó) lấy từ 6 điểm trên là", "$2$", "$1$", "$3$", "$4$", f"${v('BP')}$ và ${v('PA')}$."),
   C("Cho hình thang $ABCD$ có hai đáy $AB$, $CD$ ($AB\\lt CD$). Khẳng định nào đúng?", f"${v('AB')}$ và ${v('DC')}$ cùng hướng", f"${v('AB')}={v('DC')}$", f"${v('AD')}={v('BC')}$", f"${v('AB')}$ và ${v('CD')}$ cùng hướng", "Hai đáy song song, $A$ nối $D$, $B$ nối $C$ nên $\\overrightarrow{AB}$, $\\overrightarrow{DC}$ cùng hướng."),
   C("Điều kiện cần và đủ để ba điểm phân biệt $A$, $B$, $C$ thẳng hàng là", f"${v('AB')}$ và ${v('AC')}$ cùng phương", f"${v('AB')}={v('AC')}$", f"${v('AB')}$ và ${v('AC')}$ cùng hướng", f"$|{v('AB')}|=|{v('BC')}|$", "Cùng phương và chung điểm $A$ thì hai giá trùng nhau."),
   C("Cho $\\vec a\\ne\\vec0$ và điểm $O$. Có bao nhiêu điểm $M$ để $\\overrightarrow{OM}=\\vec a$?", "$1$", "$0$", "$2$", "vô số", "Từ một điểm cho trước chỉ dựng được một vectơ bằng vectơ đã cho."),
   C("Cho $\\vec a\\ne\\vec0$ và điểm $O$. Có bao nhiêu điểm $M$ để $|\\overrightarrow{OM}|=|\\vec a|$?", "vô số", "$1$", "$2$", "$0$", "Các điểm trên đường tròn tâm $O$ bán kính $|\\vec a|$."),
   C("Trong các đại lượng: khối lượng, lực, vận tốc, nhiệt độ, độ dịch chuyển, có bao nhiêu đại lượng cần biểu diễn bằng vectơ?", "$3$", "$2$", "$4$", "$5$", "Lực, vận tốc, độ dịch chuyển có cả độ lớn và hướng."),
  ], tf=[
   D("Cho lục giác đều $ABCDEF$ tâm $O$, cạnh 2.", (f"${v('AD')}$ và ${v('BC')}$ cùng hướng.", True, "$AD\\parallel BC$ và cùng chiều."), (f"$|{v('AD')}|=4$.", True, "$AD$ là đường kính."), (f"$|{v('AC')}|=2\\sqrt3$.", True, "Hai lần đường cao của tam giác đều cạnh 2."), (f"${v('OA')}={v('OD')}$.", False, "Hai vectơ ngược hướng.")),
   D("Cho tứ giác $ABCD$ có $M$, $N$, $P$, $Q$ là trung điểm của $AB$, $BC$, $CD$, $DA$.", (f"${v('MN')}={v('QP')}$.", True, "Cùng hướng và bằng nửa $\\overrightarrow{AC}$."), ("$MNPQ$ là hình bình hành.", True, "Suy từ câu trên."), (f"${v('MQ')}={v('PN')}$.", False, f"${v('MQ')}={v('NP')}$."), (f"${v('MN')}$ cùng phương với ${v('AC')}$.", True, "$MN$ là đường trung bình của tam giác $ABC$.")),
  ], sa=[
   S("Cho 6 điểm phân biệt. Có bao nhiêu vectơ khác $\\vec0$ có điểm đầu, điểm cuối thuộc 6 điểm đó?", 30, "$6\\cdot5=30$."),
   S("Cho hình chữ nhật $ABCD$ tâm $O$ có $AB=8$, $|\\overrightarrow{OA}|=5$. Tính $|\\overrightarrow{AD}|$.", 6, "$AC=10$; $AD=\\sqrt{100-64}=6$."),
   S("Cho hình bình hành $ABCD$ tâm $O$. Trong các vectơ khác $\\vec0$ có điểm đầu, điểm cuối thuộc $\\{A;B;C;D;O\\}$, có bao nhiêu vectơ cùng phương với $\\overrightarrow{AC}$ (kể cả $\\overrightarrow{AC}$)?", 6, f"${v('AC')},{v('CA')},{v('AO')},{v('OA')},{v('OC')},{v('CO')}$."),
  ], es=[
   E("Cho hình bình hành $ABCD$. Gọi $E$, $F$ lần lượt là trung điểm của $AB$, $CD$. Chứng minh $\\overrightarrow{AE}=\\overrightarrow{FC}$ và $\\overrightarrow{AF}=\\overrightarrow{EC}$.", r"$AE=\dfrac12AB=\dfrac12DC=FC$, $AE\parallel FC$ và cùng hướng nên $\overrightarrow{AE}=\overrightarrow{FC}$. Suy ra $AECF$ là hình bình hành, do đó $\overrightarrow{AF}=\overrightarrow{EC}$."),
   E("Cho lục giác đều $ABCDEF$ tâm $O$. Kể tên các vectơ có điểm đầu, điểm cuối thuộc $\\{A;B;C;D;E;F;O\\}$ và<br>a) bằng $\\overrightarrow{OA}$; &nbsp; b) cùng hướng với $\\overrightarrow{OA}$ nhưng không bằng nó.", r"a) $\overrightarrow{OA}$, $\overrightarrow{DO}$, $\overrightarrow{CB}$, $\overrightarrow{EF}$.<br>b) $\overrightarrow{DA}$."),
  ]),
 bo("toan10-bai7-vd", "Bài tập vận dụng", "Nâng cao", 40, mc=[
   C("Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$, trực tâm $H$, $AA'$ là đường kính. Khẳng định nào đúng?", f"${v('BH')}={v('A' + chr(39) + 'C')}$", f"${v('BH')}={v('CA' + chr(39))}$", f"${v('HC')}={v('A' + chr(39) + 'B')}$", f"${v('HA')}={v('HA' + chr(39))}$", "$BH$ và $A'C$ cùng vuông góc với $AC$; $CH$ và $A'B$ cùng vuông góc với $AB$. Vậy $BHCA'$ là hình bình hành."),
   C("Điểm $M$ thay đổi sao cho $\\overrightarrow{AM}$ cùng phương với $\\overrightarrow{BC}$ ($A$, $B$, $C$ không thẳng hàng). Tập hợp điểm $M$ là", "đường thẳng qua $A$ song song với $BC$", "đường thẳng $BC$", "đường tròn tâm $A$", "tia $AM$", "Giá của $\\overrightarrow{AM}$ đi qua $A$ và song song với $BC$ (kể cả $M\\equiv A$)."),
   C("Cho 4 điểm $A$, $B$, $C$, $D$ thỏa mãn $\\overrightarrow{AB}=\\overrightarrow{DC}$ và $|\\overrightarrow{AC}|=|\\overrightarrow{BD}|$, $A$, $B$, $C$ không thẳng hàng. Tứ giác $ABCD$ là", "hình chữ nhật", "hình thoi", "hình vuông", "hình thang cân", "Hình bình hành có hai đường chéo bằng nhau."),
   C("Một người đi bộ 3 km về hướng đông rồi 4 km về hướng bắc. Độ dài của vectơ độ dịch chuyển là", "5 km", "7 km", "1 km", "12 km", "$\\sqrt{3^2+4^2}=5$."),
   C("Cho tam giác đều $ABC$ cạnh $a$, trọng tâm $G$. Độ dài $\\overrightarrow{AG}$ là", r"$\dfrac{a\sqrt3}3$", r"$\dfrac{a\sqrt3}2$", r"$\dfrac{a\sqrt3}6$", r"$\dfrac a2$", r"$AG=\dfrac23\cdot\dfrac{a\sqrt3}2$."),
   C("Cho hai điểm phân biệt $A$, $B$. Tập hợp các điểm $M$ thỏa mãn $|\\overrightarrow{MA}|=|\\overrightarrow{MB}|$ là", "đường trung trực của đoạn $AB$", "trung điểm của $AB$", "đường tròn đường kính $AB$", "đường thẳng $AB$", "$MA=MB$."),
  ], tf=[
   D("Cho hình vuông $ABCD$ cạnh 6, $M$ là trung điểm $BC$, $N$ là điểm trên cạnh $AD$ sao cho $\\overrightarrow{AN}=\\overrightarrow{BM}$.", ("$N$ là trung điểm của $AD$.", True, "$AN=BM=3$."), (f"${v('NM')}={v('AB')}$.", True, "$ABMN$ là hình bình hành."), (f"$|{v('AM')}|=3\\sqrt5$.", True, "$\\sqrt{36+9}$."), (f"${v('AM')}={v('CN')}$.", False, f"${v('AM')}={v('NC')}$.")),
  ], sa=[
   S("Trên lưới ô vuông cạnh 1, $\\overrightarrow{AB}$ có điểm cuối ở bên phải điểm đầu 8 ô và ở trên 6 ô. Tính $|\\overrightarrow{AB}|$.", 10, "$\\sqrt{64+36}=10$."),
   S("Lưới gồm $3\\times3$ điểm (cách đều nhau 1 đơn vị theo hàng và cột). Có bao nhiêu vectơ có điểm đầu, điểm cuối thuộc lưới và bằng $\\vec u$, với $\\vec u$ có điểm cuối ở bên phải điểm đầu 1 đơn vị, cùng hàng?", 6, "Mỗi hàng có 2 vectơ, 3 hàng có 6."),
   S("Cho hình thang vuông $ABCD$ có $\\widehat A=\\widehat D=90^\\circ$, $AB=4$, $AD=3$, $DC=8$. Tính $|\\overrightarrow{BC}|$.", 5, "Kẻ $BH\\perp DC$: $BH=3$, $HC=4$."),
  ], es=[
   E("Cho tam giác $ABC$ có $D$ là điểm đối xứng với $B$ qua tâm $O$ của đường tròn ngoại tiếp, $H$ là trực tâm. Chứng minh $\\overrightarrow{AH}=\\overrightarrow{DC}$.", "$BD$ là đường kính nên $DC\\perp BC$, $DA\\perp AB$. Mà $AH\\perp BC$, $CH\\perp AB$. Suy ra $AH\\parallel DC$ và $CH\\parallel DA$, nên $AHCD$ là hình bình hành và $\\overrightarrow{AH}=\\overrightarrow{DC}$."),
   E("Cho tứ giác $ABCD$. Chứng minh rằng nếu $\\overrightarrow{AD}=\\overrightarrow{BC}$ thì $\\overrightarrow{AB}=\\overrightarrow{DC}$.", "$ABCD$ là tứ giác và $\\overrightarrow{AD}=\\overrightarrow{BC}$ nên $AD\\parallel BC$, $AD=BC$ và cùng hướng, suy ra $ABCD$ là hình bình hành. Do đó $\\overrightarrow{AB}=\\overrightarrow{DC}$."),
   E("Hai lực $\\vec{F_1}$, $\\vec{F_2}$ cùng tác dụng lên một vật đứng yên, vật vẫn đứng yên. Nêu nhận xét về phương, hướng, độ lớn của hai lực. Biết $|\\vec{F_1}|=20$ N, tính $|\\vec{F_2}|$.", "Hai lực cân bằng: cùng phương (cùng giá), ngược hướng, cùng độ lớn. Vậy $|\\vec{F_2}|=20$ N."),
  ]),
]
