# Toan 9 (KNTT, tap 1) - Bai 17. Vi tri tuong doi cua hai duong tron
from toan9_chung import *; from hinh_toan9 import *
KEY = "toan9-bai17"
def HAI(R, r, d, diem=""):  # hai duong tron (O;R), (O';r), OO' = d
    P = {"O": (0, 0), "O'": (d, 0)}; n = "O:b O':b"
    if diem == "2":
        x = (d * d + R * R - r * r) / (2 * d); y = (R * R - x * x) ** .5
        P.update(A=(x, y), B=(x, -y)); n += " A:t B:b"
    if diem == "1": P["A"] = (R, 0); n += " A:tr"
    h = Hinh(P, n, 36, 22).tron("O", R).tron("O'", r, "#dc2626").doan("O-O'", True)
    if diem == "1" and d < R: h.doan("O-A", True)
    return str(h)
PHIEU = [
 dien("ba", "Hoạt động 1. Cắt nhau, tiếp xúc nhau", "Quan sát ba hình, trong đó $(O;R)$ màu xanh và $(O';r)$ màu đỏ." + HAI(1.5, 1.1, 2, "2") + HAI(1.4, .9, 2.3, "1") + HAI(1.7, .8, .9, "1"), "a) Hình 1: hai đường tròn có [[2|1|0]] điểm chung, gọi là [[cắt nhau|tiếp xúc nhau|không giao nhau]].", "b) Hình 2: có một điểm chung, hai đường tròn nằm ngoài nhau: [[tiếp xúc ngoài|tiếp xúc trong|cắt nhau]].", "c) Hình 3: có một điểm chung, đường tròn nhỏ nằm trong: [[tiếp xúc trong|tiếp xúc ngoài|cắt nhau]].", phan="I. Hình thành kiến thức"),
 dien("kg", "Hoạt động 2. Không giao nhau", "Hai đường tròn không có điểm chung." + HAI(1.2, .8, 2.7) + HAI(1.7, .6, .8), "a) Hình 1: hai đường tròn [[ở ngoài nhau|đựng nhau|đồng tâm]].", "b) Hình 2: đường tròn $(O)$ [[đựng|cắt|tiếp xúc]] đường tròn $(O')$.", "c) Khi $O\\equiv O'$ và $R\\ne r$, ta có hai đường tròn [[đồng tâm|cắt nhau|bằng nhau]]."),
 dien("ht", "Hoạt động 3. Hệ thức giữa OO', R và r", "Cho $(O;R)$, $(O';r)$ với $R\\gt r$.", "a) Cắt nhau: [[R − r < OO' < R + r|OO' > R + r|OO' < R − r]].", "b) Tiếp xúc ngoài: $OO'=$ [[R + r|R − r|R]]; tiếp xúc trong: $OO'=$ [[R − r|R + r|r]].", "c) Ở ngoài nhau: $OO'$ [[> R + r|= R + r|< R − r]]; đựng nhau: $OO'$ [[< R − r|> R + r|= R − r]].", ghi="Khi tiếp xúc nhau, tiếp điểm nằm trên đường nối tâm $OO'$. Khi cắt nhau tại $A$, $B$ thì $OO'$ là trung trực của $AB$."),
 dien("b1", "Bài 1. Xét vị trí", "Cho $(O;5\\text{ cm})$ và $(O';3\\text{ cm})$.", "$OO'=8$ cm: [[tiếp xúc ngoài|cắt nhau|ở ngoài nhau]]", "$OO'=6$ cm: [[cắt nhau|tiếp xúc trong|ở ngoài nhau]]", "$OO'=2$ cm: [[tiếp xúc trong|đựng nhau|cắt nhau]]", "$OO'=1$ cm: [[đựng nhau|tiếp xúc trong|cắt nhau]]", "$OO'=10$ cm: [[ở ngoài nhau|cắt nhau|tiếp xúc ngoài]]", phan="II. Luyện tập"),
 viet("b2", "Bài 2. Dây chung", "Hai đường tròn $(O;13\\text{ cm})$ và $(O';15\\text{ cm})$ cắt nhau tại $A$, $B$, $AB=24$ cm, $O$ và $O'$ nằm khác phía với $AB$. Tính $OO'$.", "Gọi $H$ là giao của $OO'$ và $AB$: $AH=12$ cm, $OO'\\perp AB$.<br>$OH=\\sqrt{169-144}=5$, $O'H=\\sqrt{225-144}=9$. $OO'=14$ (cm)."),
 viet("vd", "Bài 3. Bánh răng", "Hai bánh răng khớp nhau được mô tả bởi hai đường tròn tiếp xúc ngoài, tâm cách nhau 21 cm. Bánh lớn có bán kính gấp 2,5 lần bánh nhỏ. Tính hai bán kính. Bánh lớn quay 1 vòng thì bánh nhỏ quay mấy vòng?", "$R+r=21$, $R=2{,}5r$ nên $r=6$ cm, $R=15$ cm.<br>Chu vi bánh lớn gấp 2,5 lần bánh nhỏ nên bánh nhỏ quay 2,5 vòng.", phan="III. Vận dụng"),
]
BAI_TAP = [
 bo(17, "cb",
  tn("Hai đường tròn cắt nhau có số điểm chung là", "$2$", "$1$", "$0$", "vô số", "Theo định nghĩa."),
  tn("Hai đường tròn $(O;R)$, $(O';r)$ tiếp xúc ngoài khi", "$OO'=R+r$", "$OO'=R-r$", "$OO'\\gt R+r$", "$OO'\\lt R+r$", "Tiếp điểm nằm giữa hai tâm."),
  tn("Cho $(O;4\\text{ cm})$, $(O';3\\text{ cm})$, $OO'=5$ cm. Hai đường tròn", "cắt nhau", "tiếp xúc ngoài", "ở ngoài nhau", "đựng nhau", "$1\\lt 5\\lt 7$."),
  tn("Cho $(O;7\\text{ cm})$, $(O';2\\text{ cm})$, $OO'=5$ cm. Hai đường tròn", "tiếp xúc trong", "tiếp xúc ngoài", "cắt nhau", "đựng nhau", "$7-2=5$."),
  tn("Cho $(O;6\\text{ cm})$, $(O';4\\text{ cm})$, $OO'=12$ cm. Hai đường tròn", "ở ngoài nhau", "cắt nhau", "tiếp xúc ngoài", "đựng nhau", "$12\\gt 10$."),
  tn("Hai đường tròn có cùng tâm, bán kính khác nhau gọi là", "hai đường tròn đồng tâm", "hai đường tròn bằng nhau", "hai đường tròn cắt nhau", "hai đường tròn tiếp xúc trong", "Theo định nghĩa."),
  tn("Trong hình dưới, hai đường tròn" + HAI(1.4, 1, 1.9, "2"), "cắt nhau", "tiếp xúc ngoài", "tiếp xúc trong", "không giao nhau", "Có hai điểm chung $A$, $B$."),
  tn("Trong hình dưới, hai đường tròn" + HAI(1.7, .7, 1, "1"), "tiếp xúc trong", "tiếp xúc ngoài", "cắt nhau", "đồng tâm", "Có một điểm chung, đường tròn nhỏ nằm trong."),
  tn("Hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$, $B$. Khẳng định đúng là", "$OO'$ là trung trực của $AB$", "$AB$ là trung trực của $OO'$", "$OO'\\parallel AB$", "$OO'=AB$", "$OA=OB$, $O'A=O'B$."),
  tn("Hai đường tròn tiếp xúc nhau tại $A$. Khi đó", "$O$, $O'$, $A$ thẳng hàng", "$OA\\perp O'A$", "tam giác $OAO'$ đều", "$OA=O'A$", "Tiếp điểm nằm trên đường nối tâm."),
  tn("Cho $(O;5\\text{ cm})$, $(O';5\\text{ cm})$ tiếp xúc ngoài. Độ dài $OO'$ là", "$10$ cm", "$5$ cm", "$0$ cm", "$25$ cm", "$5+5$."),
  tn("Đường tròn $(O;8\\text{ cm})$ đựng $(O';3\\text{ cm})$. Giá trị nào có thể là $OO'$?", "$4$ cm", "$5$ cm", "$8$ cm", "$11$ cm", "$OO'\\lt 5$."),
  ds("Cho $(O;9\\text{ cm})$ và $(O';4\\text{ cm})$.", ("$OO'=13$ cm thì hai đường tròn tiếp xúc ngoài.", True, "$9+4$."), ("$OO'=5$ cm thì hai đường tròn tiếp xúc trong.", True, "$9-4$."), ("$OO'=4$ cm thì hai đường tròn cắt nhau.", False, "$4\\lt 5$ nên đựng nhau."), ("$OO'=10$ cm thì hai đường tròn có hai điểm chung.", True, "$5\\lt 10\\lt 13$.")),
  ds("Mỗi khẳng định sau đúng hay sai?", ("Hai đường tròn phân biệt có nhiều nhất hai điểm chung.", True, "Qua ba điểm không thẳng hàng chỉ có một đường tròn."), ("Hai đường tròn bằng nhau không thể tiếp xúc trong.", True, "$R-r=0$ thì trùng nhau."), ("Hai đường tròn không có điểm chung thì luôn ở ngoài nhau.", False, "Có thể đựng nhau."), ("Khi cắt nhau tại $A$, $B$ thì $OO'\\perp AB$.", True, "$OO'$ là trung trực của $AB$.")),
  tl("Xác định vị trí tương đối của $(O;R)$ và $(O';r)$: a) $R=6$, $r=5$, $OO'=11$; b) $R=6$, $r=2$, $OO'=3$; c) $R=7$, $r=5$, $OO'=4$ (cùng đơn vị cm).", "a) $6+5=11$: tiếp xúc ngoài. b) $3\\lt 6-2$: $(O)$ đựng $(O')$. c) $2\\lt 4\\lt 12$: cắt nhau."),
  tl("Cho $(O;5\\text{ cm})$ và $(O';r)$ với $OO'=8$ cm. Tìm $r$ để hai đường tròn: a) tiếp xúc ngoài; b) tiếp xúc trong.", "a) $5+r=8$, $r=3$ cm. b) $|r-5|=8$ nên $r=13$ cm (đường tròn $(O')$ lớn hơn)."),
  tl("Hai đường tròn $(O)$, $(O')$ cắt nhau tại $A$, $B$. Chứng minh $\\widehat{OAO'}=\\widehat{OBO'}$.", "$\\triangle OAO'=\\triangle OBO'$ (c.c.c) vì $OA=OB$, $O'A=O'B$, $OO'$ chung. Suy ra hai góc bằng nhau.")),
 bo(17, "lt",
  tn("Cho $(O;8\\text{ cm})$, $(O';6\\text{ cm})$ cắt nhau tại $A$, $B$, $OO'=10$ cm. Độ dài $AB$ là", "$9{,}6$ cm", "$4{,}8$ cm", "$10$ cm", "$12$ cm", "Tam giác $OAO'$ vuông tại $A$, đường cao $4{,}8$."),
  tn("Ba đường tròn $(A)$, $(B)$, $(C)$ tiếp xúc ngoài đôi một, $AB=7$, $BC=9$, $CA=8$. Bán kính đường tròn $(A)$ là", "$3$", "$4$", "$5$", "$3{,}5$", r"$\dfrac{7+8-9}2$."),
  tn("Cho $(O;6\\text{ cm})$ và đường tròn đường kính $OA$ với $A$ thuộc $(O)$. Hai đường tròn", "tiếp xúc trong", "tiếp xúc ngoài", "cắt nhau", "đựng nhau", "Khoảng cách tâm $3=6-3$."),
  tn("Hai đường tròn $(O;4)$ và $(O';9)$ tiếp xúc ngoài. Tiếp tuyến chung ngoài $BC$ ($B\\in(O)$, $C\\in(O')$) dài", "$12$", "$13$", "$6$", "$5$", "$\\sqrt{13^2-5^2}$."),
  tn("Trên mặt phẳng toạ độ, đường tròn tâm $O$ bán kính 2 và đường tròn tâm $I(3;4)$ bán kính 3", "tiếp xúc ngoài", "cắt nhau", "ở ngoài nhau", "tiếp xúc trong", "$OI=5=2+3$."),
  tn("Cho $(O;R)$, $(O';r)$ cắt nhau, $R=10$, $r=4$. Số giá trị nguyên của $OO'$ là", "$7$", "$8$", "$6$", "$9$", "$6\\lt OO'\\lt 14$: $7;8;\\ldots;13$."),
  tn("Hai đồng xu bán kính 1,2 cm và 1 cm đặt tiếp xúc ngoài nhau trên bàn. Khoảng cách xa nhất giữa hai điểm trên hai đồng xu là", "$4{,}4$ cm", "$2{,}2$ cm", "$2{,}4$ cm", "$3{,}4$ cm", "Tổng hai đường kính."),
  tn("Hai đường tròn $(O)$, $(O')$ cùng bán kính $R$, mỗi đường tròn đi qua tâm của đường tròn kia, cắt nhau tại $A$, $B$. Độ dài $AB$ là", "$R\\sqrt3$", "$R$", "$2R$", r"$\dfrac{R\sqrt3}2$", "Tam giác $OAO'$ đều cạnh $R$."),
  tn("Đường tròn $(O';r)$ lăn bên trong và tiếp xúc trong với $(O;10)$, $r=3$. Tâm $O'$ chạy trên đường tròn", "tâm $O$ bán kính 7", "tâm $O$ bán kính 13", "tâm $O$ bán kính 10", "tâm $O$ bán kính 3", "$OO'=10-3$."),
  tn("Một logo gồm 5 đường tròn bằng nhau bán kính 2 cm, hai đường tròn cạnh nhau thì cắt nhau. Khoảng cách tâm hai đường tròn cạnh nhau có thể là", "$3$ cm", "$4$ cm", "$5$ cm", "$0$ cm", "$0\\lt d\\lt 4$."),
  ds("Hai đường tròn $(O;15)$ và $(O';13)$ cắt nhau tại $A$, $B$ với $AB=24$, hai tâm khác phía với $AB$.", ("$AB$ cắt $OO'$ tại trung điểm $H$ của $AB$.", True, "$OO'$ là trung trực của $AB$."), ("$OH=9$.", True, "$\\sqrt{225-144}$."), ("$O'H=5$.", True, "$\\sqrt{169-144}$."), ("$OO'=4$.", False, "$9+5=14$.")),
  ds("Hai đường tròn $(O;R)$, $(O';r)$ tiếp xúc ngoài tại $A$. Tiếp tuyến chung ngoài $BC$ ($B\\in(O)$, $C\\in(O')$), tiếp tuyến chung tại $A$ cắt $BC$ tại $I$.", ("$IB=IA=IC$.", True, "Hai tiếp tuyến cắt nhau."), ("$\\widehat{BAC}=90^\\circ$.", True, r"$IA=\dfrac{BC}2$."), ("$\\widehat{OIO'}=90^\\circ$.", True, "$IO$, $IO'$ là phân giác hai góc kề bù."), ("$BC=\\sqrt{Rr}$.", False, "$IA^2=Rr$ nên $BC=2\\sqrt{Rr}$.")),
  tl("Cho hai đường tròn đồng tâm $O$. Dây $AB$ của đường tròn lớn cắt đường tròn nhỏ tại $C$, $D$. Chứng minh $AC=BD$.", "Kẻ $OH\\perp AB$: $H$ là trung điểm của cả $AB$ và $CD$. $AC=|HA-HC|=|HB-HD|=BD$."),
  tl("Hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$, $B$. Kẻ các đường kính $AC$ của $(O)$, $AD$ của $(O')$. Chứng minh $C$, $B$, $D$ thẳng hàng và $CD=2OO'$.", "$OB=OA=OC$ nên $\\widehat{ABC}=90^\\circ$; tương tự $\\widehat{ABD}=90^\\circ$. Do đó $C$, $B$, $D$ cùng nằm trên đường thẳng vuông góc với $AB$ tại $B$.<br>$OO'$ là đường trung bình của tam giác $ACD$ nên $CD=2OO'$."),
  tl("Hai trạm phát sóng $A$, $B$ cách nhau 50 km, bán kính phủ sóng 30 km và 25 km. Có vùng được cả hai trạm phủ sóng không? Trên đoạn $AB$, đoạn được cả hai trạm phủ dài bao nhiêu?", "$30-25\\lt 50\\lt 30+25$ nên hai đường tròn cắt nhau, có vùng chung.<br>Đoạn chung trên $AB$: $30+25-50=5$ (km).")),
 bo(17, "nc",
  tn("Ba đường tròn bằng nhau bán kính 2 cm tiếp xúc ngoài đôi một. Bán kính đường tròn nhỏ ở giữa tiếp xúc ngoài với cả ba là", r"$\dfrac{4\sqrt3}3-2$ cm", "$1$ cm", r"$2\sqrt3-2$ cm", r"$\dfrac{2\sqrt3}3$ cm", r"Tâm cách mỗi đỉnh tam giác đều cạnh 4 là $\dfrac{4\sqrt3}3$."),
  tn("Cho $(O;3)$ và $(O';1)$, $OO'=5$. Độ dài tiếp tuyến chung trong là", "$3$", "$4$", "$\\sqrt{21}$", "$5$", "$\\sqrt{5^2-(3+1)^2}$."),
  tn("Cho $(O;5)$, $(O';r)$, $OO'=7$. Hai đường tròn cắt nhau khi", "$2\\lt r\\lt 12$", "$0\\lt r\\lt 2$", "$r\\gt 12$", "$5\\lt r\\lt 7$", "$|5-r|\\lt 7\\lt 5+r$."),
  tn("Số đường tròn bán kính 1 cm tiếp xúc với cả hai đường tròn đồng tâm bán kính 3 cm và 5 cm, nằm giữa chúng, xếp không chồng lên nhau, nhiều nhất là", "$12$", "$10$", "$13$", "$8$", r"Tâm trên đường tròn bán kính 4; mỗi cặp kề nhau chiếm góc $\alpha$ với $\sin\dfrac\alpha2=\dfrac14$, $\alpha\approx 28{,}96^\circ$; $360:28{,}96\approx 12{,}4$."),
  tn("Cho $(O;R)$ và $(O';r)$ tiếp xúc ngoài, tiếp tuyến chung ngoài $BC=12$, $R=9$. Khi đó $r$ bằng", "$4$", "$3$", "$6$", "$16$", "$BC=2\\sqrt{Rr}$, $9r=36$."),
  tn("Hai đường tròn bán kính $R$ có mỗi đường tròn đi qua tâm của đường tròn kia. Chu vi của hình chung là", r"$\dfrac{4\pi R}3$", r"$\dfrac{2\pi R}3$", "$2\\pi R$", "$\\pi R$", "Hai cung $120^\\circ$."),
  ds("Cho nửa đường tròn $(O)$ đường kính $AB=12$, vẽ đường tròn $(I)$ đường kính $OA$ và đường tròn $(K)$ đường kính $OB$.", ("$(I)$ và $(K)$ tiếp xúc ngoài tại $O$.", True, "$IK=6=3+3$."), ("$(I)$ tiếp xúc trong với $(O;6)$.", True, "$OI=3=6-3$."), ("Đường tròn nằm trong nửa hình tròn, tiếp xúc với cả ba đường tròn có bán kính 2.", True, "$(6-x)^2+3^2=(3+x)^2$ nên $36=18x$, $x=2$."), ("Tổng chu vi $(I)$ và $(K)$ nhỏ hơn chu vi $(O;6)$.", False, "Cùng bằng $12\\pi$.")),
  ds("Hai đường tròn $(O;R)$, $(O';R)$ cắt nhau tại $A$, $B$.", ("Tứ giác $OAO'B$ là hình thoi.", True, "Bốn cạnh bằng $R$."), ("$AB$ là trung trực của $OO'$.", True, "$AO=AO'$, $BO=BO'$."), ("Nếu $OO'=R\\sqrt2$ thì $OAO'B$ là hình vuông.", True, "$OA\\perp O'A$."), ("$AB+OO'=2R$ luôn đúng.", False, "Khi $OO'=R\\sqrt2$: $AB+OO'=2\\sqrt2R$.")),
  tl("Hai đường tròn $(O;R)$, $(O';r)$ tiếp xúc ngoài tại $A$. Gọi $BC$ là tiếp tuyến chung ngoài. Chứng minh $BC=2\\sqrt{Rr}$.", "Giả sử $R\\ge r$. Kẻ $O'H\\perp OB$: $O'HBC$ là hình chữ nhật, $O'H=BC$, $OH=R-r$.<br>$BC^2=(R+r)^2-(R-r)^2=4Rr$ nên $BC=2\\sqrt{Rr}$."),
  tl("Ba đường tròn $(A;a)$, $(B;b)$, $(C;c)$ cùng tiếp xúc với đường thẳng $d$ và tiếp xúc ngoài đôi một, $(C)$ nằm giữa hai đường tròn kia và $d$. Chứng minh $\\dfrac1{\\sqrt c}=\\dfrac1{\\sqrt a}+\\dfrac1{\\sqrt b}$.", r"Theo công thức đoạn tiếp tuyến chung ngoài, các tiếp điểm trên $d$ cách nhau $2\sqrt{ab}$, $2\sqrt{ac}$, $2\sqrt{bc}$.<br>$2\sqrt{ab}=2\sqrt{ac}+2\sqrt{bc}$. Chia hai vế cho $2\sqrt{abc}$: $\dfrac1{\sqrt c}=\dfrac1{\sqrt b}+\dfrac1{\sqrt a}$."),
  tl("Một ống tròn bán kính trong 15 cm chứa vừa khít ba ống nhỏ bằng nhau, mỗi ống tiếp xúc trong với ống lớn và tiếp xúc ngoài với hai ống còn lại. Tính bán kính ống nhỏ (làm tròn đến hàng phần mười).", r"Ba tâm tạo thành tam giác đều cạnh $2r$, tâm ống lớn cách mỗi tâm $\dfrac{2r}{\sqrt3}$.<br>$\dfrac{2r}{\sqrt3}+r=15$, $r=\dfrac{15\sqrt3}{2+\sqrt3}\approx 7{,}0$ (cm).")),
]
