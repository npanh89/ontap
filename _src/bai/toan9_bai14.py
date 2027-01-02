# Toan 9 (KNTT, tap 1) - Bai 14. Cung va day cua mot duong tron
from toan9_chung import *; from hinh_toan9 import *
KEY = "toan9-bai14"
def DAY(g=100, chu="", ten="A:bl B:br O:t", H=False):
    a, b = 270 - g / 2, 270 + g / 2
    P = dict(O=(0, 0), A=cuc(2, a), B=cuc(2, b))
    if H: P["H"] = ((P["A"][0] + P["B"][0]) / 2, P["A"][1]); ten += " H:b"
    h = Hinh(P, ten, 42).tron("O", 2).cung("O", 2, a, b).doan("O-A O-B A-B").goc("A", "O", "B", chu)
    if H: h.doan("O-H", True).vuong("O", "H", "B")
    return str(h)
PHIEU = [
 dien("day", "Hoạt động 1. Dây và đường kính", "Đoạn thẳng nối hai điểm phân biệt của một đường tròn gọi là một <b>dây</b>.", "a) Dây đi qua tâm gọi là [[đường kính|bán kính|cung]].", "b) Với dây $AB$ không qua tâm: trong tam giác $OAB$, $AB$ [[<|>|=]] $OA+OB=2R$.", "c) Vậy trong các dây của một đường tròn, [[đường kính|bán kính]] là dây lớn nhất.", phan="I. Hình thành kiến thức"),
 dien("cung", "Hoạt động 2. Góc ở tâm và cung bị chắn", "Góc có đỉnh trùng với tâm đường tròn gọi là <b>góc ở tâm</b>." + DAY(100), "a) Trong hình, góc ở tâm là [[AOB|OAB|OBA]].", "b) Hai điểm A, B chia đường tròn thành hai cung: cung nằm trong góc AOB (tô đỏ) là [[cung nhỏ|cung lớn|nửa đường tròn]].", "c) Nếu AB là đường kính thì mỗi cung là một [[nửa đường tròn|cung nhỏ|cung lớn]]."),
 dien("so", "Hoạt động 3. Số đo cung", "Số đo cung nhỏ bằng số đo góc ở tâm chắn cung đó. Số đo cung lớn bằng $360^\\circ$ trừ số đo cung nhỏ có chung hai mút.", "a) $\\widehat{AOB}=100^\\circ$: cung nhỏ AB có số đo [[100°|50°|260°]], cung lớn AB có số đo [[260°|100°|80°]].", "b) Nửa đường tròn có số đo [[180°|90°|360°]].", "c) Hai cung của một đường tròn bằng nhau khi chúng có số đo [[bằng nhau|khác nhau]].", ghi=r"Nếu $C$ nằm trên cung $AB$ thì $\text{sđ}\overset{\frown}{AB}=\text{sđ}\overset{\frown}{AC}+\text{sđ}\overset{\frown}{CB}$."),
 dien("tinh", "Hoạt động 4. Tính độ dài dây", "Cho $(O;R)$, dây $AB$ và $OH\\perp AB$ tại $H$." + DAY(110, H=True), "a) Tam giác $OAB$ cân tại O nên H là [[trung điểm|một đầu mút]] của AB.", "b) $R=5$ cm, $OH=3$ cm: $AH=$ [[4|3|8]] cm, $AB=$ [[8|4|10]] cm."),
 dien("b1", "Bài 1. Đồng hồ", "Xét góc nhỏ tạo bởi kim giờ và kim phút.", "Lúc 3 giờ, cung nhỏ có số đo [[90°|30°|60°]].", "Lúc 4 giờ, cung nhỏ có số đo [[120°|40°|90°]], cung lớn có số đo [[240°|120°|200°]].", "Lúc 6 giờ, mỗi cung là [[nửa đường tròn|cung nhỏ]].", phan="II. Luyện tập"),
 viet("b2", "Bài 2. Tam giác đều", "Cho đường tròn $(O;4\\text{ cm})$ và dây $AB=4$ cm. Tính số đo cung nhỏ và cung lớn $AB$.", "$OA=OB=AB$ nên tam giác $OAB$ đều, $\\widehat{AOB}=60^\\circ$.<br>Cung nhỏ $60^\\circ$, cung lớn $300^\\circ$."),
 viet("vd", "Bài 3. Cửa vòm", "Một cửa vòm là một cung tròn bán kính 1,3 m, chân cửa là dây rộng 2,4 m (cung nhỏ). Tính chiều cao của vòm tính từ dây đến điểm cao nhất.", "Khoảng cách từ tâm đến dây: $\\sqrt{1{,}3^2-1{,}2^2}=0{,}5$ (m).<br>Chiều cao vòm: $1{,}3-0{,}5=0{,}8$ (m).", phan="III. Vận dụng"),
]
BAI_TAP = [
 bo(14, "cb",
  tn("Dây lớn nhất của đường tròn $(O;6\\text{ cm})$ dài", "$12$ cm", "$6$ cm", "$3$ cm", "$36$ cm", "Là đường kính."),
  tn("Góc ở tâm là góc có đỉnh", "trùng với tâm đường tròn", "nằm trên đường tròn", "nằm trong đường tròn tuỳ ý", "nằm ngoài đường tròn", "Theo định nghĩa."),
  tn("Góc ở tâm $\\widehat{AOB}=75^\\circ$. Số đo cung nhỏ $AB$ là", "$75^\\circ$", "$37{,}5^\\circ$", "$150^\\circ$", "$285^\\circ$", "Bằng số đo góc ở tâm."),
  tn("Cung nhỏ $AB$ có số đo $110^\\circ$. Cung lớn $AB$ có số đo", "$250^\\circ$", "$70^\\circ$", "$110^\\circ$", "$220^\\circ$", "$360^\\circ-110^\\circ$."),
  tn("Nửa đường tròn có số đo", "$180^\\circ$", "$90^\\circ$", "$360^\\circ$", "$270^\\circ$", "Theo quy ước."),
  tn("Trong hình dưới, số đo cung nhỏ $AB$ (tô đỏ) là" + DAY(80, "80°"), "$80^\\circ$", "$40^\\circ$", "$280^\\circ$", "$160^\\circ$", "Góc ở tâm $80^\\circ$."),
  tn("Cho $(O;5\\text{ cm})$. Độ dài nào <b>không</b> thể là độ dài một dây?", "$11$ cm", "$10$ cm", "$5$ cm", "$0{,}5$ cm", "Dây không vượt quá đường kính 10 cm."),
  tn("Cho $(O;10\\text{ cm})$, khoảng cách từ $O$ đến dây $AB$ là 6 cm. Độ dài $AB$ là", "$16$ cm", "$8$ cm", "$4$ cm", "$12$ cm", "Nửa dây $\\sqrt{100-36}=8$."),
  tn("Hai kim đồng hồ lúc 2 giờ tạo thành góc ở tâm", "$60^\\circ$", "$30^\\circ$", "$20^\\circ$", "$120^\\circ$", "Mỗi giờ ứng với $30^\\circ$."),
  tn("$C$ thuộc cung nhỏ $AB$, sđ cung $AC=40^\\circ$, sđ cung $CB=35^\\circ$. Số đo cung nhỏ $AB$ là", "$75^\\circ$", "$5^\\circ$", "$285^\\circ$", "$37{,}5^\\circ$", "Cộng số đo hai cung."),
  tn("Đường tròn được chia thành 5 cung bằng nhau. Mỗi cung có số đo", "$72^\\circ$", "$60^\\circ$", "$36^\\circ$", "$90^\\circ$", "$360^\\circ:5$."),
  tn("Cho $(O;R)$ và dây $AB=R$. Số đo góc $AOB$ là", "$60^\\circ$", "$90^\\circ$", "$45^\\circ$", "$30^\\circ$", "Tam giác $OAB$ đều."),
  ds("Cho đường tròn $(O;5\\text{ cm})$, góc ở tâm $\\widehat{AOB}=90^\\circ$.", ("Cung nhỏ $AB$ có số đo $90^\\circ$.", True, "Bằng góc ở tâm."), ("Cung lớn $AB$ có số đo $270^\\circ$.", True, "$360^\\circ-90^\\circ$."), ("$AB=5\\sqrt2$ cm.", True, "Tam giác $OAB$ vuông cân."), ("$AB$ là dây lớn nhất.", False, "Đường kính dài 10 cm mới là dây lớn nhất.")),
  ds("Mỗi khẳng định sau đúng hay sai?", ("Mọi dây đều không lớn hơn đường kính.", True, "Đường kính là dây lớn nhất."), ("Cung nhỏ có số đo nhỏ hơn $180^\\circ$.", True, "Theo định nghĩa."), ("Hai cung có số đo bằng nhau thì luôn bằng nhau.", False, "Phải xét trong một đường tròn hoặc hai đường tròn bằng nhau."), ("Cả đường tròn có số đo $360^\\circ$.", True, "Theo quy ước.")),
  tl("Cho $(O;13\\text{ cm})$ và dây $AB=24$ cm. Tính khoảng cách từ $O$ đến $AB$.", "Kẻ $OH\\perp AB$, $H$ là trung điểm $AB$, $AH=12$ cm.<br>$OH=\\sqrt{169-144}=5$ (cm)."),
  tl("Cho $(O)$ và góc ở tâm $\\widehat{AOB}=130^\\circ$. Tia đối của tia $OA$ cắt đường tròn tại $C$. Tính số đo các cung nhỏ $AB$, $BC$.", "Cung nhỏ $AB$: $130^\\circ$.<br>$\\widehat{BOC}=180^\\circ-130^\\circ=50^\\circ$ nên cung nhỏ $BC$ là $50^\\circ$."),
  tl("Chứng minh hai cung nhỏ $AB$ và $CD$ của đường tròn $(O)$ bằng nhau khi dây $AB$ bằng dây $CD$.", "$\\triangle OAB=\\triangle OCD$ (c.c.c) nên $\\widehat{AOB}=\\widehat{COD}$. Hai góc ở tâm bằng nhau nên hai cung nhỏ bằng nhau.")),
 bo(14, "lt",
  tn("Cho $(O;R)$ và dây $AB=R\\sqrt2$. Số đo cung nhỏ $AB$ là", "$90^\\circ$", "$60^\\circ$", "$45^\\circ$", "$120^\\circ$", "$OA^2+OB^2=AB^2$."),
  tn("Cho $(O;R)$ và dây $AB=R\\sqrt3$. Số đo cung nhỏ $AB$ là", "$120^\\circ$", "$60^\\circ$", "$90^\\circ$", "$150^\\circ$", r"$\sin\widehat{AOH}=\dfrac{\sqrt3}2$."),
  tn("Cho $(O;8\\text{ cm})$, $\\widehat{AOB}=120^\\circ$. Khoảng cách từ $O$ đến $AB$ là", "$4$ cm", "$4\\sqrt3$ cm", "$8$ cm", "$2$ cm", "$8\\cos 60^\\circ$."),
  tn("Trên đường tròn $(O)$ lấy $A$, $B$, $C$ sao cho tam giác $ABC$ đều. Số đo cung nhỏ $AB$ là", "$120^\\circ$", "$60^\\circ$", "$90^\\circ$", "$180^\\circ$", "Ba cung bằng nhau."),
  tn("Cung lớn $AB$ gấp 3 lần cung nhỏ $AB$. Góc $AOB$ bằng", "$90^\\circ$", "$60^\\circ$", "$120^\\circ$", "$45^\\circ$", "$4x=360^\\circ$."),
  tn("Từ 1 giờ đến 1 giờ 20 phút, kim phút quét một cung có số đo", "$120^\\circ$", "$20^\\circ$", "$60^\\circ$", "$100^\\circ$", "$20\\cdot 6^\\circ$."),
  tn("Hai dây song song $AB=6$ cm, $CD=8$ cm của $(O;5\\text{ cm})$ nằm khác phía với $O$. Khoảng cách hai dây là", "$7$ cm", "$1$ cm", "$5$ cm", "$14$ cm", "$4+3$."),
  tn("Cho $(O;5\\text{ cm})$ và $M$ với $OM=3$ cm. Dây ngắn nhất đi qua $M$ dài", "$8$ cm", "$4$ cm", "$10$ cm", "$6$ cm", "Dây vuông góc với $OM$ tại $M$: $2\\sqrt{25-9}$."),
  tn("Cho $(O)$ và dây $AB$ có $\\widehat{OAB}=35^\\circ$. Số đo cung nhỏ $AB$ là", "$110^\\circ$", "$70^\\circ$", "$35^\\circ$", "$145^\\circ$", "$180^\\circ-2\\cdot 35^\\circ$."),
  tn("Một biểu đồ hình quạt có phần “Đi bộ” chiếm 30%. Cung tương ứng có số đo", "$108^\\circ$", "$30^\\circ$", "$54^\\circ$", "$100^\\circ$", "$0{,}3\\cdot 360^\\circ$."),
  ds("Cho $(O;6\\text{ cm})$, hai điểm $A$, $B$ với $\\widehat{AOB}=60^\\circ$; $C$ là điểm chính giữa cung nhỏ $AB$ (sđ cung $AC$ bằng sđ cung $CB$).", ("$AB=6$ cm.", True, "Tam giác $OAB$ đều."), ("Sđ cung $AC=30^\\circ$.", True, "Một nửa của $60^\\circ$."), ("$OC\\perp AB$.", True, "$OC$ là phân giác của tam giác cân $OAB$."), ("$AC=3$ cm.", False, "$AC=2\\cdot 6\\sin 15^\\circ\\approx 3{,}1$ cm.")),
  ds("Đường tròn $(O;R)$ có đường kính $AB$, $M$ thuộc đường tròn sao cho $\\widehat{MAB}=30^\\circ$.", ("$\\widehat{MOB}=60^\\circ$.", True, "Góc ngoài tam giác cân $OAM$."), ("$MB=R$.", True, "Tam giác $OMB$ đều."), ("Cung nhỏ $AM$ có số đo $120^\\circ$.", True, "$180^\\circ-60^\\circ$."), ("$MA=2R$.", False, "$MA=R\\sqrt3$.")),
  tl("Cho đường tròn $(O;R)$, hai dây $AB=CD$. Chứng minh hai dây cách đều tâm.", r"Kẻ $OH\perp AB$, $OK\perp CD$: $AH=\dfrac{AB}2=\dfrac{CD}2=CK$.<br>$OH=\sqrt{R^2-AH^2}=\sqrt{R^2-CK^2}=OK$."),
  tl("Cho nửa đường tròn đường kính $AB$, $C$ và $D$ thuộc nửa đường tròn sao cho sđ cung $AC=50^\\circ$, sđ cung $BD=70^\\circ$ ($C$ nằm giữa $A$ và $D$). Tính $\\widehat{COD}$ và độ dài $CD$ theo bán kính $R$.", "$\\widehat{COD}=180^\\circ-50^\\circ-70^\\circ=60^\\circ$. Tam giác $OCD$ cân có góc $60^\\circ$ nên đều, $CD=R$."),
  tl("Một đường ống nước hình trụ nằm ngang có bán kính trong 10 cm, mặt nước rộng 16 cm và mực nước thấp hơn tâm. Tính độ sâu của nước.", "Khoảng cách từ tâm đến mặt nước: $\\sqrt{10^2-8^2}=6$ (cm). Độ sâu: $10-6=4$ (cm).")),
 bo(14, "nc",
  tn("Một vòm cầu là cung tròn có dây 40 m, chiều cao vòm 8 m. Bán kính cung tròn là", "$29$ m", "$25$ m", "$20$ m", "$32$ m", "$R^2=20^2+(R-8)^2$, $16R=464$."),
  tn("Cho $(O;R)$, hai dây $AB$, $CD$ vuông góc tại $I$ nằm trong đường tròn, $OI=d$. Giá trị $AB^2+CD^2$ bằng", "$8R^2-4d^2$", "$4R^2-d^2$", "$8R^2+4d^2$", "$4R^2$", "$AB^2=4(R^2-a^2)$, $CD^2=4(R^2-b^2)$, $a^2+b^2=d^2$."),
  tn("Cho $(O;5)$, dây $AB=8$, dây $AC=6$ với $\\widehat{BAC}=90^\\circ$. Khoảng cách từ $A$ đến $BC$ là", "$4{,}8$", "$5$", "$4$", "$2{,}4$", "$BC=10$; $6\\cdot 8:10$."),
  tn("Trên đường tròn $(O)$ lấy lần lượt $A$, $B$, $C$, $D$ với số đo các cung $AB$, $BC$, $CD$, $DA$ tỉ lệ $1:2:3:4$. Góc $COD$ bằng", "$108^\\circ$", "$72^\\circ$", "$144^\\circ$", "$36^\\circ$", "$3\\cdot 36^\\circ$."),
  tn("Cho $(O;R)$, dây $AB$ có cung nhỏ $120^\\circ$, $M$ là điểm chính giữa cung nhỏ. Tứ giác $OAMB$ là", "hình thoi", "hình vuông", "hình chữ nhật", "hình thang vuông", "$OA=OB=AM=MB=R$."),
  tn("Trong đường tròn bán kính 1, dây căng cung $36^\\circ$ dài khoảng", "$0{,}618$", "$0{,}5$", "$0{,}588$", "$0{,}628$", "$2\\sin 18^\\circ$."),
  ds("Cho $(O;10\\text{ cm})$, dây $AB=16$ cm, $I$ là trung điểm $AB$; tia $OI$ cắt đường tròn tại $C$.", ("$OI=6$ cm.", True, "$\\sqrt{100-64}$."), ("$IC=4$ cm.", True, "$10-6$."), ("$AC=4\\sqrt5$ cm.", True, "$\\sqrt{64+16}=\\sqrt{80}$."), ("Cung nhỏ $AB$ có số đo nhỏ hơn $90^\\circ$.", False, "$\\cos\\widehat{AOI}=0{,}6$, $\\widehat{AOI}\\approx 53^\\circ$ nên cung khoảng $106^\\circ$.")),
  ds("Hai đường tròn đồng tâm $O$, bán kính 5 cm và 3 cm. Một đường thẳng cắt đường tròn lớn tại $A$, $D$, cắt đường tròn nhỏ tại $B$, $C$ (thứ tự $A$, $B$, $C$, $D$).", ("$AB=CD$.", True, "Kẻ $OH$ vuông góc, $HA=HD$, $HB=HC$."), ("Nếu $OH=0$ thì $AB=2$ cm.", True, "$5-3$."), ("$AB\\cdot BD=16$.", True, "$(HA-HB)(HA+HB)=HA^2-HB^2=25-9$."), ("$AB$ không phụ thuộc vị trí đường thẳng.", False, "$AB=\\sqrt{25-d^2}-\\sqrt{9-d^2}$ thay đổi theo $d$.")),
  tl("Cho đường tròn $(O;R)$ đường kính $AB$, dây $CD$ không cắt $AB$. Kẻ $AH$, $BK$ vuông góc với đường thẳng $CD$. Chứng minh $CH=DK$.", "Kẻ $OM\\perp CD$: $M$ là trung điểm $CD$. $AH\\parallel OM\\parallel BK$ và $O$ là trung điểm $AB$ nên $M$ là trung điểm $HK$.<br>$MH=MK$, $MC=MD$ nên $CH=DK$."),
  tl("Cho $(O;R)$ và điểm $M$ nằm trong đường tròn ($M\\ne O$). Chứng minh dây đi qua $M$ và vuông góc với $OM$ là dây ngắn nhất trong các dây đi qua $M$.", "Với dây $CD$ bất kì qua $M$, kẻ $OH\\perp CD$: $OH\\le OM$ nên $CD=2\\sqrt{R^2-OH^2}\\ge 2\\sqrt{R^2-OM^2}$.<br>Dấu “=” khi $H\\equiv M$, tức là $CD\\perp OM$."),
  tl("Một mảnh đĩa cổ bị vỡ còn một cung tròn. Nhà khảo cổ đo được dây $AB=24$ cm và khoảng cách từ trung điểm dây đến điểm chính giữa cung là 6 cm. Tính đường kính chiếc đĩa.", "Gọi bán kính $R$: $R^2=12^2+(R-6)^2$, $12R=180$, $R=15$ (cm). Đường kính 30 cm.")),
]
