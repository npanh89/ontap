# Toan 9 (KNTT, tap 1) - Bai 11. Ti so luong giac cua goc nhon
from toan9_chung import *; from hinh_toan9 import *
KEY = "toan9-bai11"
def TV(ab, ac, ten="", goc="", s=None, nhan="A:bl B:t C:br"):  # tam giac vuong tai A, AB dung, AC ngang; ten: "canh=chu"
    s = s or 130 / max(ab, ac)
    h = Hinh(dict(A=(0, 0), B=(0, ab), C=(ac, 0)), nhan, s).doan("A-B B-C C-A").vuong("B", "A", "C")
    for x in filter(None, ten.split("|")):
        k, t = x.split("=")
        if k == "BC":  # dat chu lech ra ngoai theo phuong vuong goc canh huyen
            d = (13 + 3 * len(t)) / s / (ab * ab + ac * ac) ** .5
            h.chu(ac / 2 + ab * d, ab / 2 + ac * d, t)
        else: h.giua(k[0], k[1], t, {"AB": "l", "AC": "b"}[k])
    if goc:
        d, t = goc.split("=")
        h.goc(*{"B": ("A", "B", "C"), "C": ("B", "C", "A")}[d], t)
    return str(h)
H0 = TV(3, 4, "AB=đối|AC=kề|BC=huyền", "C=α")
PHIEU = [
 dien("canh", "Hoạt động 1. Cạnh đối, cạnh kề", "Xét tam giác $ABC$ vuông tại $A$, góc nhọn $C=\\alpha$." + H0,
  "a) Cạnh đối của góc $C$ là [[AB|AC|BC]].", "b) Cạnh kề của góc $C$ là [[AC|AB|BC]].", "c) Cạnh huyền là [[BC|AB|AC]].", "d) Với góc $B$: cạnh đối là [[AC|AB|BC]], cạnh kề là [[AB|AC|BC]].", phan="I. Hình thành kiến thức"),
 dien("dn", "Hoạt động 2. Bốn tỉ số lượng giác", "Hoàn thành định nghĩa các tỉ số lượng giác của góc nhọn $\\alpha$.",
  "a) $\\sin\\alpha=$ [[đối : huyền|kề : huyền|đối : kề]]", "b) $\\cos\\alpha=$ [[kề : huyền|đối : huyền|kề : đối]]", "c) $\\tan\\alpha=$ [[đối : kề|kề : đối|đối : huyền]]", "d) $\\cot\\alpha=$ [[kề : đối|đối : kề|huyền : đối]]", "e) Với $AB=3$, $AC=4$, $BC=5$: $\\sin C=$ [[3/5|4/5|3/4]], $\\tan C=$ [[3/4|4/3|3/5]].", ghi=r"$0\lt\sin\alpha\lt 1$, $0\lt\cos\alpha\lt 1$; &nbsp; $\cot\alpha=\dfrac1{\tan\alpha}$."),
 dien("db", "Hoạt động 3. Các góc 30°, 45°, 60°", "Dùng nửa tam giác đều và tam giác vuông cân để tính.", "a) $\\sin 30^\\circ=$ [[1/2|√3/2|√2/2]], $\\cos 30^\\circ=$ [[√3/2|1/2|√2/2]], $\\tan 30^\\circ=$ [[√3/3|√3|1]]", "b) $\\sin 45^\\circ=\\cos 45^\\circ=$ [[√2/2|1/2|1]], $\\tan 45^\\circ=$ [[1|√2|√3]]", "c) $\\sin 60^\\circ=$ [[√3/2|1/2|√3]], $\\tan 60^\\circ=$ [[√3|√3/3|1]]"),
 dien("pn", "Hoạt động 4. Hai góc phụ nhau", "Hai góc $B$ và $C$ của tam giác vuông có tổng bằng [[90°|180°|45°]].", "a) $\\sin B=\\dfrac{AC}{BC}=$ [[cos C|sin C|tan C]]", "b) $\\tan B=\\dfrac{AC}{AB}=$ [[cot C|tan C|cos C]]", "c) $\\sin 65^\\circ=\\cos$ [[25°|65°|35°]]; $\\tan 20^\\circ=\\cot$ [[70°|20°|80°]].", ghi="Nếu hai góc phụ nhau thì sin góc này bằng côsin góc kia, tang góc này bằng côtang góc kia."),
 dien("may", "Hoạt động 5. Dùng máy tính cầm tay", "Đặt máy ở chế độ độ (D) rồi tính.", "a) $\\sin 40^\\circ\\approx$ [[0,643|0,766|0,839]]", "b) $\\tan\\alpha=1{,}2$ thì $\\alpha\\approx$ [[50°|45°|67°]]", "c) $\\cot 35^\\circ=\\tan$ [[55°|35°|65°]] $\\approx 1{,}428$", phan="II. Luyện tập"),
 viet("b2", "Bài 2. Tính đủ bốn tỉ số", "Tam giác $ABC$ vuông tại $A$ có $AB=5$ cm, $BC=13$ cm. Tính các tỉ số lượng giác của góc $B$.", r"$AC=\sqrt{13^2-5^2}=12$ (cm).<br>$\sin B=\dfrac{12}{13}$, $\cos B=\dfrac5{13}$, $\tan B=\dfrac{12}5$, $\cot B=\dfrac5{12}$."),
 viet("vd", "Bài 3. Độ dốc của dốc xe lăn", "Một dốc cho xe lăn cao 0,5 m, dài 6 m tính theo mặt dốc. Quy định góc dốc không quá 6°. Dốc này đạt yêu cầu không?", r"Gọi góc dốc là $\alpha$: $\sin\alpha=\dfrac{0{,}5}6\approx 0{,}0833$ nên $\alpha\approx 4{,}8^\circ\lt 6^\circ$. Dốc đạt yêu cầu.", phan="III. Vận dụng"),
]
BAI_TAP = [
 bo(11, "cb",
  tn("Tam giác $ABC$ vuông tại $A$. Khi đó $\\sin B$ bằng" + TV(3, 4), r"$\dfrac{AC}{BC}$", r"$\dfrac{AB}{BC}$", r"$\dfrac{AC}{AB}$", r"$\dfrac{AB}{AC}$", "Cạnh đối của góc $B$ là $AC$, cạnh huyền $BC$."),
  tn("Tam giác $ABC$ vuông tại $A$. Khi đó $\\tan C$ bằng", r"$\dfrac{AB}{AC}$", r"$\dfrac{AC}{AB}$", r"$\dfrac{AB}{BC}$", r"$\dfrac{AC}{BC}$", "Đối của góc $C$ là $AB$, kề là $AC$."),
  tn("Tam giác $ABC$ vuông tại $A$ có $AB=6$, $BC=10$. $\\cos B$ bằng", r"$\dfrac35$", r"$\dfrac45$", r"$\dfrac34$", r"$\dfrac53$", r"$\dfrac{AB}{BC}=\dfrac6{10}$."),
  tn("$\\sin 60^\\circ$ bằng", r"$\dfrac{\sqrt3}2$", r"$\dfrac12$", r"$\dfrac{\sqrt2}2$", "$\\sqrt3$", "Giá trị đặc biệt."),
  tn("$\\tan 45^\\circ$ bằng", "$1$", "$\\sqrt3$", r"$\dfrac{\sqrt2}2$", r"$\dfrac{\sqrt3}3$", "Tam giác vuông cân có hai cạnh góc vuông bằng nhau."),
  tn("$\\sin 35^\\circ$ bằng", "$\\cos 55^\\circ$", "$\\cos 35^\\circ$", "$\\sin 55^\\circ$", "$\\tan 55^\\circ$", "$35^\\circ+55^\\circ=90^\\circ$."),
  tn("$\\cot 30^\\circ$ bằng", "$\\sqrt3$", r"$\dfrac{\sqrt3}3$", "$1$", r"$\dfrac12$", "$\\cot 30^\\circ=\\tan 60^\\circ$."),
  tn("Với góc nhọn $\\alpha$, khẳng định nào đúng?", "$0\\lt\\sin\\alpha\\lt 1$", "$\\sin\\alpha\\gt 1$", "$\\cos\\alpha\\lt 0$", "$\\tan\\alpha\\lt 0$", "Cạnh góc vuông ngắn hơn cạnh huyền."),
  tn("Làm tròn đến hàng phần nghìn, $\\cos 50^\\circ$ xấp xỉ", "$0{,}643$", "$0{,}766$", "$1{,}192$", "$0{,}965$", "Bấm máy ở chế độ độ."),
  tn("Góc nhọn $\\alpha$ có $\\cos\\alpha=\\dfrac12$ thì $\\alpha$ bằng", "$60^\\circ$", "$30^\\circ$", "$45^\\circ$", "$50^\\circ$", "$\\cos 60^\\circ=\\dfrac12$."),
  tn("Nếu $\\tan\\alpha=\\dfrac25$ thì $\\cot\\alpha$ bằng", r"$\dfrac52$", r"$\dfrac25$", r"$\dfrac35$", r"$-\dfrac25$", r"$\cot\alpha=\dfrac1{\tan\alpha}$."),
  tn("Trong tam giác vuông ở hình dưới, $\\sin\\alpha$ bằng" + TV(5, 12, "AB=5|AC=12|BC=13", "C=α"), r"$\dfrac5{13}$", r"$\dfrac{12}{13}$", r"$\dfrac5{12}$", r"$\dfrac{12}5$", "Cạnh đối bằng 5, cạnh huyền bằng 13."),
  ds("Cho tam giác $ABC$ vuông tại $A$, $AB=8$ cm, $AC=15$ cm.", ("$BC=17$ cm.", True, "$\\sqrt{64+225}=17$."), (r"$\sin C=\dfrac8{17}$.", True, "Đối của góc $C$ là $AB$."), (r"$\tan B=\dfrac8{15}$.", False, r"$\tan B=\dfrac{AC}{AB}=\dfrac{15}8$."), ("$\\cos B=\\sin C$.", True, "$B$ và $C$ phụ nhau.")),
  ds("Mỗi khẳng định sau đúng hay sai?", ("$\\sin 30^\\circ=\\cos 60^\\circ$.", True, "Hai góc phụ nhau."), ("$\\tan 60^\\circ=\\sqrt3$.", True, "Giá trị đặc biệt."), ("$\\sin 45^\\circ\\gt\\cos 45^\\circ$.", False, "Hai giá trị bằng nhau."), ("$\\tan 25^\\circ\\cdot\\cot 25^\\circ=1$.", True, "Hai số nghịch đảo.")),
  tl("Cho tam giác $MNP$ vuông tại $M$ có $MN=9$ cm, $MP=12$ cm. Tính các tỉ số lượng giác của góc $N$.", r"$NP=\sqrt{81+144}=15$ (cm).<br>$\sin N=\dfrac{12}{15}=\dfrac45$; $\cos N=\dfrac9{15}=\dfrac35$; $\tan N=\dfrac{12}9=\dfrac43$; $\cot N=\dfrac34$."),
  tl("Viết các tỉ số sau thành tỉ số lượng giác của góc nhỏ hơn $45^\\circ$: $\\sin 72^\\circ$; $\\cos 68^\\circ$; $\\tan 80^\\circ$; $\\cot 50^\\circ$.", "$\\sin 72^\\circ=\\cos 18^\\circ$; $\\cos 68^\\circ=\\sin 22^\\circ$; $\\tan 80^\\circ=\\cot 10^\\circ$; $\\cot 50^\\circ=\\tan 40^\\circ$."),
  tl("Tính giá trị biểu thức $A=2\\sin 30^\\circ+\\tan 45^\\circ-\\cos 60^\\circ$.", r"$A=2\cdot\dfrac12+1-\dfrac12=\dfrac32$.")),
 bo(11, "lt",
  tn("Tam giác vuông có một góc nhọn $\\alpha$ với $\\sin\\alpha=\\dfrac35$. Khi đó $\\cos\\alpha$ bằng", r"$\dfrac45$", r"$\dfrac25$", r"$\dfrac34$", r"$\dfrac53$", "Chọn cạnh đối 3, huyền 5, cạnh kề 4."),
  tn("Giá trị của $\\sin^2 30^\\circ+\\cos^2 30^\\circ$ là", "$1$", "$\\dfrac12$", "$\\dfrac34$", "$2$", r"$\dfrac14+\dfrac34$."),
  tn("Tam giác $ABC$ vuông tại $A$, $\\widehat B=30^\\circ$, $BC=10$ cm. Độ dài $AC$ là", "$5$ cm", "$5\\sqrt3$ cm", "$10\\sqrt3$ cm", "$20$ cm", r"$\sin 30^\circ=\dfrac{AC}{10}$."),
  tn("Tam giác $ABC$ vuông tại $A$, $AB=4$ cm, $\\tan B=\\dfrac32$. Độ dài $AC$ là", "$6$ cm", "$\\dfrac83$ cm", "$12$ cm", "$5$ cm", r"$AC=4\cdot\dfrac32$."),
  tn("Giá trị của $\\dfrac{\\sin 20^\\circ}{\\cos 70^\\circ}+\\tan 35^\\circ-\\cot 55^\\circ$ là", "$1$", "$0$", "$2$", "$-1$", "$\\sin 20^\\circ=\\cos 70^\\circ$, $\\tan 35^\\circ=\\cot 55^\\circ$."),
  tn("Thứ tự tăng dần đúng là", "$\\sin 20^\\circ\\lt\\sin 45^\\circ\\lt\\cos 30^\\circ$", "$\\cos 30^\\circ\\lt\\sin 45^\\circ\\lt\\sin 20^\\circ$", "$\\sin 45^\\circ\\lt\\sin 20^\\circ\\lt\\cos 30^\\circ$", "$\\sin 20^\\circ\\lt\\cos 30^\\circ\\lt\\sin 45^\\circ$", "$0{,}342\\lt 0{,}707\\lt 0{,}866$."),
  tn("Một chiếc thang dài 4 m dựa vào tường, chân thang cách tường 1 m. Góc giữa thang và mặt đất khoảng", "$76^\\circ$", "$14^\\circ$", "$45^\\circ$", "$60^\\circ$", r"$\cos\alpha=\dfrac14$."),
  tn("Cho góc nhọn $\\alpha$ có $\\cot\\alpha=\\sqrt3$. Giá trị $\\sin\\alpha$ là", r"$\dfrac12$", r"$\dfrac{\sqrt3}2$", r"$\dfrac{\sqrt3}3$", "$1$", "$\\alpha=30^\\circ$."),
  tn("Bóng của một cột cờ trên mặt đất dài bằng chiều cao cột cờ. Góc tạo bởi tia nắng và mặt đất là", "$45^\\circ$", "$30^\\circ$", "$60^\\circ$", "$90^\\circ$", "$\\tan\\alpha=1$."),
  tn("Tam giác $ABC$ vuông tại $A$ có $\\sin B=\\dfrac5{13}$. Giá trị $\\tan C$ là", r"$\dfrac{12}5$", r"$\dfrac5{12}$", r"$\dfrac{12}{13}$", r"$\dfrac{13}5$", r"$AC=5$, $BC=13$, $AB=12$: $\tan C=\dfrac{AB}{AC}$."),
  ds("Cho tam giác $ABC$ cân tại $A$, $AB=AC=10$ cm, $BC=12$ cm, đường cao $AH$.", ("$BH=6$ cm.", True, "$H$ là trung điểm $BC$."), (r"$\cos B=\dfrac35$.", True, r"$\dfrac{BH}{AB}=\dfrac6{10}$."), (r"$\sin B=\dfrac45$.", True, r"$AH=8$."), (r"$\tan\widehat{BAH}=\dfrac43$.", False, r"$\tan\widehat{BAH}=\dfrac{BH}{AH}=\dfrac68=\dfrac34$.")),
  ds("Cho góc nhọn $\\alpha$ với $\\tan\\alpha=\\dfrac8{15}$.", (r"$\cot\alpha=\dfrac{15}8$.", True, "Nghịch đảo."), (r"$\sin\alpha=\dfrac8{17}$.", True, "Cạnh huyền $\\sqrt{64+225}=17$."), (r"$\cos\alpha=\dfrac{15}{17}$.", True, "Cạnh kề 15."), ("$\\alpha\\gt 30^\\circ$.", False, "$\\alpha\\approx 28^\\circ$.")),
  tl("Dựng góc nhọn $\\alpha$ biết $\\tan\\alpha=\\dfrac34$ và tính các tỉ số lượng giác còn lại.", r"Dựng góc vuông $xAy$; trên $Ax$ lấy $AC=4$, trên $Ay$ lấy $AB=3$ (cùng đơn vị). Góc $ACB$ là góc $\alpha$ cần dựng." + TV(3, 4, "AB=3|AC=4|BC=5", "C=α") + r"$BC=5$: $\sin\alpha=\dfrac35$, $\cos\alpha=\dfrac45$, $\cot\alpha=\dfrac43$."),
  tl("Tính: a) $\\sin^2 45^\\circ+\\cos^2 60^\\circ$; b) $\\tan 1^\\circ\\cdot\\tan 89^\\circ$; c) $\\dfrac{\\cos 33^\\circ}{\\sin 57^\\circ}$.", r"a) $\dfrac12+\dfrac14=\dfrac34$.<br>b) $\tan 89^\circ=\cot 1^\circ$ nên tích bằng $1$.<br>c) $\cos 33^\circ=\sin 57^\circ$ nên bằng $1$."),
  tl("Máy bay cất cánh bay thẳng 5 km theo đường nghiêng thì đạt độ cao 1,3 km. Tính góc nghiêng của đường bay so với mặt đất (làm tròn đến độ).", r"$\sin\alpha=\dfrac{1{,}3}5=0{,}26$ nên $\alpha\approx 15^\circ$.")),
 bo(11, "nc",
  tn("Giá trị của $\\sin^2 10^\\circ+\\sin^2 80^\\circ+\\sin^2 25^\\circ+\\sin^2 65^\\circ$ là", "$2$", "$1$", "$4$", "$1{,}5$", "$\\sin 80^\\circ=\\cos 10^\\circ$, $\\sin 65^\\circ=\\cos 25^\\circ$; mỗi cặp có tổng bằng 1."),
  tn("Tích $\\tan 10^\\circ\\cdot\\tan 20^\\circ\\cdot\\ldots\\cdot\\tan 80^\\circ$ bằng", "$1$", "$0$", "$8$", "$\\sqrt3$", "Ghép cặp $\\tan\\alpha\\cdot\\tan(90^\\circ-\\alpha)=1$."),
  tn(r"Cho $\tan\alpha=2$. Giá trị của $\dfrac{\sin\alpha+\cos\alpha}{\sin\alpha-\cos\alpha}$ là", "$3$", "$2$", "$1$", r"$\dfrac13$", r"Lấy tam giác vuông có cạnh đối $2$, cạnh kề $1$, cạnh huyền $\sqrt5$: tỉ số bằng $\dfrac{2+1}{2-1}$."),
  tn("Góc nhọn $\\alpha$ thoả mãn $\\sin\\alpha=\\cos(\\alpha+20^\\circ)$ là", "$35^\\circ$", "$55^\\circ$", "$45^\\circ$", "$20^\\circ$", "Hai góc phụ nhau: $\\alpha+\\alpha+20^\\circ=90^\\circ$."),
  tn("Trong tam giác $ABC$ vuông tại $A$, đường cao $AH$, tỉ số $\\dfrac{BH}{CH}$ bằng", "$\\tan^2C$", "$\\tan C$", "$\\cot^2C$", "$\\sin^2C$", r"$BH=AH\cot B=AH\tan C$, $CH=AH\cot C$."),
  tn("Tam giác $ABC$ vuông tại $A$ có $AC=\\dfrac12BC$. Số đo góc $C$ là", "$60^\\circ$", "$30^\\circ$", "$45^\\circ$", "$75^\\circ$", r"$\cos C=\dfrac{AC}{BC}=\dfrac12$."),
  ds("Với mọi góc nhọn $\\alpha$:", ("$\\sin^2\\alpha+\\cos^2\\alpha=1$.", True, "Theo định lí Pythagore."), (r"$\tan\alpha=\dfrac{\sin\alpha}{\cos\alpha}$.", True, "Chia hai tỉ số có cùng cạnh huyền."), (r"$1+\tan^2\alpha=\dfrac1{\cos^2\alpha}$.", True, r"$\dfrac{\cos^2\alpha+\sin^2\alpha}{\cos^2\alpha}$."), ("$\\sin\\alpha+\\cos\\alpha\\lt 1$.", False, "Tổng hai cạnh góc vuông lớn hơn cạnh huyền nên $\\sin\\alpha+\\cos\\alpha\\gt 1$.")),
  ds("Cho hình chữ nhật $ABCD$ có $AB=12$ cm, $AD=5$ cm.", ("$AC=13$ cm.", True, "Định lí Pythagore."), (r"$\sin\widehat{CAB}=\dfrac5{13}$.", True, "$BC=5$."), (r"$\tan\widehat{ACB}=\dfrac5{12}$.", False, r"$\dfrac{AB}{BC}=\dfrac{12}5$."), ("Góc nhọn giữa hai đường chéo gấp đôi góc $CAB$.", True, "Tam giác $OAB$ cân tại $O$, góc ngoài tại $O$ bằng $2\\widehat{CAB}\\approx 45{,}2^\\circ$.")),
  tl("Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$, $BH=4$ cm, $CH=9$ cm.<br>a) Tính $\\tan B$ và $\\tan C$ theo $AH$, từ đó tính $AH$.<br>b) Tính góc $B$ (làm tròn đến độ).", r"a) $\tan B=\dfrac{AH}4$, $\tan C=\dfrac{AH}9$. Vì $B$, $C$ phụ nhau nên $\tan B\cdot\tan C=\tan B\cdot\cot B=1$.<br>$\dfrac{AH^2}{36}=1$, $AH=6$ (cm).<br>b) $\tan B=\dfrac64=1{,}5$ nên $\widehat B\approx 56^\circ$."),
  tl("Cho tam giác nhọn $ABC$ có $AB=c$, $AC=b$. Chứng minh diện tích tam giác bằng $\\dfrac12bc\\sin A$. Áp dụng với $b=8$ cm, $c=5$ cm, $\\widehat A=60^\\circ$.", r"Kẻ đường cao $BH$. Tam giác $ABH$ vuông tại $H$: $BH=c\sin A$.<br>$S=\dfrac12AC\cdot BH=\dfrac12bc\sin A$.<br>Áp dụng: $S=\dfrac12\cdot 8\cdot 5\cdot\dfrac{\sqrt3}2=10\sqrt3$ (cm²)."),
  tl("Không dùng máy tính, tính $\\tan 15^\\circ$ (gợi ý: tam giác $ABC$ vuông tại $A$, $\\widehat B=30^\\circ$, kẻ phân giác của góc $B$).", r"Lấy $AC=1$: $BC=2$, $AB=\sqrt3$. Phân giác $BD$ ($D\in AC$): $\dfrac{DA}{DC}=\dfrac{AB}{BC}=\dfrac{\sqrt3}2$.<br>$DA=\dfrac{\sqrt3}{2+\sqrt3}$ nên $\tan 15^\circ=\dfrac{DA}{AB}=\dfrac1{2+\sqrt3}=2-\sqrt3$.")),
]
