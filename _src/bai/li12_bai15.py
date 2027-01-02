from li12 import bai
B = bai(15, "Lực từ tác dụng lên dây dẫn mang dòng điện. Cảm ứng từ", "🖐️", """
🖐️ | Hướng của lực từ | Quy tắc bàn tay trái
📏 | Độ lớn cảm ứng từ | B = F/(I·L), đơn vị tesla (T)
🧮 | Công thức lực từ | F = B·I·L·sin θ
⚖️ | Đo cảm ứng từ | Thí nghiệm với cân dòng điện
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Lực từ tác dụng lên đoạn dây dẫn
: a) Một đoạn dây dẫn có dòng điện đặt trong từ trường (không song song với đường sức từ) sẽ chịu tác dụng của [[lực từ|lực điện|lực ma sát]].
: b) Lực từ có phương [[vuông góc với cả đoạn dây và vectơ cảm ứng từ|song song với đoạn dây|song song với vectơ cảm ứng từ]].
: c) Đổi chiều dòng điện (giữ nguyên từ trường) thì lực từ [[đổi chiều|giữ nguyên chiều|mất đi]].
: d) Đổi chiều dòng điện và đổi cả chiều từ trường thì lực từ [[giữ nguyên chiều|đổi chiều|mất đi]].
@ Hoạt động 2. Quy tắc bàn tay trái
{{luc_tu("vao", "phai", "len")}}
: a) Đặt bàn tay trái sao cho [[các đường sức từ|dòng điện|lực từ]] hướng vào lòng bàn tay.
: b) Chiều từ cổ tay đến các ngón tay là chiều [[dòng điện|lực từ|đường sức từ]].
: c) Ngón tay cái choãi ra 90° chỉ chiều của [[lực từ|dòng điện|đường sức từ]].
: d) Trong hình, từ trường hướng vào trong mặt giấy, dòng điện sang phải thì lực từ hướng [[lên trên|xuống dưới|sang trái|ra ngoài]].
@ Hoạt động 3. Độ lớn của cảm ứng từ
: a) Khi đoạn dây vuông góc với từ trường, độ lớn cảm ứng từ: [[B = F/(I·L)|B = F·I·L|B = I·L/F]].
: b) Đơn vị của cảm ứng từ là [[tesla (T)|vêbe (Wb)|niutơn (N)|ampe (A)]], 1 T = [[1 N/(A·m)|1 N·A·m|1 A·m/N]].
: c) Cảm ứng từ là đại lượng [[vectơ|vô hướng]], đặc trưng cho [[độ mạnh yếu và hướng|nhiệt độ|năng lượng]] của từ trường tại một điểm.
: d) Lực từ 0,03 N tác dụng lên đoạn dây dài 0,1 m có dòng 2 A đặt vuông góc với từ trường. Cảm ứng từ B = [[0,15 T|0,6 T|0,006 T]]. ## abs(.03/(2*.1)-.15)<1e-9
@ Hoạt động 4. Công thức tổng quát
: a) Nếu góc giữa đoạn dây (chiều dòng điện) và vectơ cảm ứng từ là θ thì F = [[B·I·L·sin θ|B·I·L·cos θ|B·I·L/sin θ]].
: b) Lực từ lớn nhất khi θ = [[90°|0°|45°]], khi đó F = [[B·I·L|0|B·I·L/2]].
: c) Lực từ bằng 0 khi đoạn dây [[song song với đường sức từ|vuông góc với đường sức từ]].
: d) B = 0,2 T, I = 5 A, L = 0,4 m, θ = 30°: F = [[0,2 N|0,4 N|0,35 N]]. ## abs(.2*5*.4*.5-.2)<1e-9
! $F = BIL\sin\theta$, với F (N), B (T), I (A), L (m).
@@ II. Vận dụng
@w Hoạt động 5. Đo cảm ứng từ bằng cân dòng điện
Một nam châm chữ U đặt trên cân điện tử. Đoạn dây dẫn nằm ngang, giữ cố định giữa hai cực nam châm, vuông góc với đường sức từ. Khi dòng điện trong dây tăng thì số chỉ của cân thay đổi. Giải thích và nêu cách tính B.
> Từ trường của nam châm tác dụng lên dây một lực từ F theo phương thẳng đứng. Theo định luật 3 Newton, dây tác dụng lên nam châm một lực có cùng độ lớn, ngược chiều, nên số chỉ của cân thay đổi một lượng Δm ứng với F = Δm·g. Đo thêm cường độ dòng điện I và chiều dài L của đoạn dây nằm trong từ trường, ta tính B = Δm·g/(I·L).
@w Hoạt động 6. Động cơ điện
Một khung dây hình chữ nhật có dòng điện đặt giữa hai cực của nam châm (mặt phẳng khung song song với đường sức từ). Vì sao khung quay được?
> Hai cạnh vuông góc với đường sức từ có dòng điện ngược chiều nhau nên chịu hai lực từ ngược chiều, cùng độ lớn. Hai lực này tạo thành ngẫu lực làm khung quay quanh trục. Đó là nguyên tắc hoạt động của động cơ điện.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Lực từ tác dụng lên một đoạn dây dẫn có dòng điện đặt trong từ trường đều có phương
= vuông góc với mặt phẳng chứa đoạn dây và vectơ cảm ứng từ.
- song song với đoạn dây.
- song song với vectơ cảm ứng từ.
- luôn thẳng đứng.
> Lực từ vuông góc đồng thời với đoạn dây và với $\vec B$.
? Chiều của lực từ tác dụng lên đoạn dây dẫn có dòng điện được xác định bằng quy tắc
= bàn tay trái.
- bàn tay phải (nắm tay phải).
- hình bình hành.
- cộng vectơ.
> Quy tắc nắm tay phải dùng cho chiều đường sức từ của dòng điện. Lực từ dùng quy tắc bàn tay trái.
? Trong quy tắc bàn tay trái, ngón tay cái choãi ra chỉ chiều của
= lực từ.
- dòng điện.
- cảm ứng từ.
- vận tốc dây dẫn.
> Đường sức hướng vào lòng bàn tay, chiều từ cổ tay đến ngón tay là chiều dòng điện, ngón cái chỉ chiều lực từ.
? Đơn vị của cảm ứng từ trong hệ SI là
= tesla (T).
- vêbe (Wb).
- niutơn (N).
- vôn (V).
> Wb là đơn vị từ thông.
? 1 tesla bằng
= 1 N/(A·m).
- 1 N·A/m.
- 1 A·m/N.
- 1 N·m/A.
> Từ $B=\dfrac{F}{IL}$ suy ra 1 T = 1 N/(A·m).
? Độ lớn lực từ tác dụng lên đoạn dây dài L có dòng điện I, hợp với vectơ cảm ứng từ góc θ trong từ trường đều B là
= $F=BIL\sin\theta$.
- $F=BIL\cos\theta$.
- $F=BIL\tan\theta$.
- $F=\dfrac{BI}{L}\sin\theta$.
> Lực từ lớn nhất khi dây vuông góc với $\vec B$ và bằng 0 khi dây song song với $\vec B$.
? Lực từ tác dụng lên đoạn dây dẫn có dòng điện bằng 0 khi đoạn dây
= song song với các đường sức từ.
- vuông góc với các đường sức từ.
- hợp với đường sức từ góc 45°.
- hợp với đường sức từ góc 60°.
> Khi đó sin 0° = 0 (hoặc sin 180° = 0).
? Một đoạn dây dẫn đặt vuông góc với từ trường đều. Nếu cường độ dòng điện tăng gấp đôi thì độ lớn lực từ
= tăng 2 lần.
- giảm 2 lần.
- tăng 4 lần.
- không đổi.
> F tỉ lệ thuận với I.
? Một đoạn dây dẫn có dòng điện đặt trong từ trường đều, nếu đồng thời tăng chiều dài dây lên 3 lần và giảm cường độ dòng điện 3 lần thì độ lớn lực từ
= không đổi.
- tăng 9 lần.
- tăng 3 lần.
- giảm 3 lần.
> Tích I·L không đổi.
? Một đoạn dây dài 0,5 m có dòng điện 4 A đặt vuông góc với từ trường đều B = 0,3 T. Lực từ tác dụng lên đoạn dây là
= 0,6 N. ## .3*4*.5
- 6 N.
- 0,06 N.
- 2,4 N.
> F = BIL = 0,3 · 4 · 0,5 = 0,6 N.
? Một đoạn dây dài 10 cm có dòng điện 5 A, vuông góc với từ trường đều, chịu lực từ 0,04 N. Cảm ứng từ có độ lớn là
= 0,08 T. ## .04/(5*.1)
- 0,8 T.
- 0,02 T.
- 0,008 T.
> $B=\dfrac{F}{IL}=\dfrac{0,04}{5\cdot0,1}=0,08$ T.
? Nếu đổi chiều dòng điện đồng thời đổi chiều từ trường thì lực từ tác dụng lên dây
= có chiều không đổi.
- có chiều ngược lại.
- bằng không.
- có phương song song với dây.
> Mỗi lần đổi làm lực đảo chiều một lần, đảo hai lần thì trở về chiều cũ.
? Vectơ cảm ứng từ tại một điểm có hướng
= trùng với hướng của từ trường tại điểm đó.
- vuông góc với đường sức từ tại điểm đó.
- trùng với hướng của lực từ tại điểm đó.
- ngược với hướng của từ trường tại điểm đó.
> $\vec B$ nằm trên tiếp tuyến của đường sức từ và cùng chiều đường sức.
? Từ trường có thể tác dụng lực lên vật nào sau đây?
= Một đoạn dây dẫn có dòng điện đặt vuông góc với đường sức từ.
- Một đoạn dây dẫn không có dòng điện.
- Một quả cầu nhựa tích điện đứng yên.
- Một thanh đồng đứng yên, không nối với nguồn điện.
> Lực từ chỉ tác dụng lên dòng điện (điện tích chuyển động) và nam châm.
?ds Đoạn dây dẫn MN có dòng điện đặt trong từ trường đều.
+ Lực từ luôn vuông góc với MN. > Phương của lực từ vuông góc với dây.
- Lực từ cùng hướng với vectơ cảm ứng từ. > Lực từ vuông góc với vectơ cảm ứng từ.
+ Độ lớn lực từ lớn nhất khi MN vuông góc với đường sức từ. > sin 90° = 1.
- Khi MN song song với đường sức từ thì lực từ có giá trị bằng BIL. > Khi đó lực từ bằng 0.
?ds Xét cảm ứng từ tại một điểm.
+ Cảm ứng từ đặc trưng cho từ trường về phương diện tác dụng lực. > Từ trường càng mạnh thì lực từ càng lớn.
- Cảm ứng từ là đại lượng vô hướng. > Cảm ứng từ là đại lượng vectơ.
+ Trong từ trường đều, cảm ứng từ tại mọi điểm như nhau cả về hướng và độ lớn. > Định nghĩa từ trường đều.
- Cảm ứng từ tại một điểm phụ thuộc vào cường độ dòng điện của đoạn dây thử đặt tại đó. > Tỉ số F/(IL) không phụ thuộc đoạn dây thử.
?ds Một đoạn dây dài 20 cm có dòng điện 3 A đặt vuông góc với từ trường đều B = 0,5 T.
+ Lực từ có độ lớn 0,3 N. > 0,5 · 3 · 0,2 = 0,3 N. ## abs(.5*3*.2-.3)<1e-9
+ Nếu xoay dây để hợp với đường sức góc 30° thì lực từ còn 0,15 N. > 0,3 · sin 30°. ## abs(.3*.5-.15)<1e-9
- Nếu tăng dòng điện lên 6 A thì lực từ là 1,2 N. > Lực từ là 0,6 N. ## abs(.5*6*.2-1.2)<1e-9
- Lực từ song song với đường sức từ. > Lực từ vuông góc với đường sức từ.
?tl Phát biểu quy tắc bàn tay trái xác định chiều lực từ tác dụng lên đoạn dây dẫn có dòng điện.
> Đặt bàn tay trái sao cho các đường sức từ (vectơ $\vec B$) hướng vào lòng bàn tay, chiều từ cổ tay đến các ngón tay trùng với chiều dòng điện. Khi đó ngón tay cái choãi ra 90° chỉ chiều của lực từ tác dụng lên đoạn dây.
?tl Nêu đặc điểm (phương, chiều, độ lớn) của lực từ tác dụng lên đoạn dây dẫn có dòng điện đặt trong từ trường đều.
> Phương: vuông góc với đoạn dây và vectơ $\vec B$. Chiều: xác định theo quy tắc bàn tay trái. Độ lớn: $F=BIL\sin\theta$, với θ là góc giữa chiều dòng điện và $\vec B$.
# lt | Luyện tập: hướng và độ lớn của lực từ | Trung bình | 40
? Từ trường đều hướng từ ngoài vào trong mặt giấy, đoạn dây có dòng điện hướng lên trên như hình. Lực từ tác dụng lên đoạn dây có hướng{{luc_tu("vao", "len")}}
= sang trái.
- sang phải.
- từ trong ra ngoài mặt giấy.
- xuống dưới.
> Bàn tay trái: lòng bàn tay hướng về phía người nhìn (đón đường sức đi vào giấy), các ngón chỉ lên, ngón cái chỉ sang trái.
? Từ trường đều hướng từ trong ra ngoài mặt giấy, dòng điện hướng sang phải như hình. Lực từ có hướng{{luc_tu("ra", "phai")}}
= xuống dưới.
- lên trên.
- sang trái.
- vào trong mặt giấy.
> So với trường hợp từ trường hướng vào trong (lực hướng lên), từ trường đổi chiều nên lực hướng xuống.
? Từ trường đều nằm ngang hướng sang phải, dòng điện hướng lên trên như hình. Lực từ có hướng{{luc_tu("phai", "len")}}
= từ ngoài vào trong mặt giấy.
- từ trong ra ngoài mặt giấy.
- sang trái.
- xuống dưới.
> Bàn tay trái: lòng bàn tay quay sang trái để đón đường sức, các ngón chỉ lên, ngón cái chỉ vào trong mặt giấy.
? Từ trường đều hướng lên trên, dây dẫn vuông góc với mặt giấy có dòng điện hướng từ ngoài vào trong mặt giấy. Lực từ có hướng{{luc_tu("len", "vao")}}
= sang phải.
- sang trái.
- lên trên.
- xuống dưới.
> Bàn tay trái: lòng bàn tay úp xuống dưới để đón đường sức đi lên, các ngón chỉ vào trong giấy, ngón cái chỉ sang phải.
? Trong trường hợp nào dưới đây đoạn dây KHÔNG chịu lực từ?
= Từ trường hướng sang phải, dòng điện hướng sang trái.
- Từ trường hướng sang phải, dòng điện hướng lên trên.
- Từ trường hướng vào trong giấy, dòng điện hướng sang phải.
- Từ trường hướng lên trên, dòng điện hướng ra ngoài giấy.
> Dòng điện song song (ngược chiều) với đường sức từ thì sin 180° = 0.
? Một đoạn dây dài 25 cm có dòng điện 8 A, hợp với vectơ cảm ứng từ góc 30°. Biết B = 0,4 T. Lực từ có độ lớn
= 0,4 N. ## .4*8*.25*sin(30)
- 0,8 N.
- 0,69 N.
- 4 N.
> F = 0,4 · 8 · 0,25 · sin 30° = 0,4 N.
? Một đoạn dây dài 0,2 m, dòng điện 10 A, đặt trong từ trường đều 0,05 T thì chịu lực từ 0,05 N. Góc giữa dây và vectơ cảm ứng từ là
= 30°. ## 30 if abs(.05*10*.2*sin(30)-.05)<1e-9 else 0
- 60°.
- 45°.
- 90°.
> $\sin\theta=\dfrac{F}{BIL}=\dfrac{0,05}{0,05\cdot10\cdot0,2}=0,5$ nên θ = 30°.
? Đồ thị biểu diễn độ lớn lực từ F theo cường độ dòng điện I của một đoạn dây đặt vuông góc với từ trường đều là
= đường thẳng đi qua gốc tọa độ.
- đường hyperbol.
- đường parabol.
- đường thẳng song song với trục I.
> F = (BL)·I nên F tỉ lệ thuận với I. Hệ số góc là B·L.
? Đồ thị lực từ theo dòng điện của một đoạn dây dài 0,1 m vuông góc với từ trường đều như hình. Cảm ứng từ có độ lớn là{{do_thi2([(XA, "F", [(0, 0), (5, 0.2)])], "I (A)", "F (N)", (0, 5, 1), (0, 0.25, 0.05))}}
= 0,4 T. ## .2/(5*.1)
- 0,04 T.
- 0,1 T.
- 4 T.
> Khi I = 5 A thì F = 0,2 N, nên B = 0,2 : (5 · 0,1) = 0,4 T.
? Một khung dây hình vuông có dòng điện đặt trong từ trường đều, mặt phẳng khung vuông góc với đường sức từ. Lực từ tác dụng lên các cạnh
= chỉ có tác dụng kéo giãn hoặc nén khung, không làm khung quay.
- làm khung quay quanh trục đi qua tâm.
- đều bằng không.
- làm khung chuyển động tịnh tiến theo đường sức.
> Các lực nằm trong mặt phẳng khung, từng cặp cạnh đối chịu hai lực trực đối nên khung không quay.
? Dây điện thoại, dây dẫn đặt trong từ trường Trái Đất. Một đoạn dây dài 50 m nằm ngang theo hướng Đông – Tây có dòng điện 100 A, cảm ứng từ Trái Đất 5·10⁻⁵ T vuông góc với dây. Lực từ tác dụng lên đoạn dây là
= 0,25 N. ## 5e-5*100*50
- 2,5 N.
- 0,025 N.
- 25 N.
> F = 5·10⁻⁵ · 100 · 50 = 0,25 N, rất nhỏ so với trọng lượng dây.
? Đoạn dây thẳng dài L gập đôi tại điểm giữa thành hình chữ V góc vuông, mặt phẳng chữ V vuông góc với $\vec B$, dòng điện I. So với khi dây thẳng (vuông góc với $\vec B$), hợp lực từ tác dụng lên dây
= giảm còn $\dfrac{1}{\sqrt2}$ lần.
- không đổi.
- tăng $\sqrt2$ lần.
- giảm còn một nửa.
> Mỗi nửa chịu lực BIL/2, hai lực vuông góc nhau, hợp lực là $\dfrac{BIL}{2}\sqrt2=\dfrac{BIL}{\sqrt2}$.
?ds Đoạn dây CD dài 30 cm nằm ngang, vuông góc với từ trường đều nằm ngang, B = 0,2 T. Dòng điện 5 A, lực từ hướng thẳng đứng lên trên.
+ Lực từ có độ lớn 0,3 N. > 0,2 · 5 · 0,3. ## abs(.2*5*.3-.3)<1e-9
+ Nếu đổi chiều dòng điện thì lực từ hướng thẳng đứng xuống dưới. > Lực từ đảo chiều khi dòng điện đảo chiều.
- Nếu quay từ trường để song song với CD thì lực từ hướng nằm ngang. > Khi đó lực từ bằng 0.
+ Lực từ đủ nâng đoạn dây có khối lượng 25 g (g = 10 m/s²). > P = 0,25 N nhỏ hơn 0,3 N. ## .025*10<.3
?ds Thí nghiệm khảo sát lực từ với L = 5 cm, dây vuông góc với từ trường.{{bang("I (A) | 1 | 2 | 3 | 4;;F (mN) | 4 | 8 | 12 | 16")}}
+ F tỉ lệ thuận với I. > Tỉ số F/I không đổi, bằng 4 mN/A.
+ Cảm ứng từ của nam châm khoảng 0,08 T. > 0,004 : (1 · 0,05) = 0,08 T. ## abs(.004/.05-.08)<1e-9
- Khi I = 2,5 A thì F = 20 mN. > F = 4 · 2,5 = 10 mN. ## 4*2.5==20
- Thay dây bằng đoạn dài 10 cm (vẫn nằm trong từ trường) thì tỉ số F/I không đổi. > F/I = B·L tăng gấp đôi.
?ds Hai dây dẫn thẳng, dài, song song có dòng điện cùng chiều.
+ Mỗi dây nằm trong từ trường của dây kia. > Mỗi dòng điện đều sinh ra từ trường quanh nó.
+ Lực từ giữa hai dây là lực hút. > Hai dòng điện cùng chiều hút nhau.
- Tăng dòng điện ở một dây thì chỉ lực tác dụng lên dây đó tăng. > Hai lực là lực và phản lực nên cả hai cùng tăng như nhau.
- Đổi chiều cả hai dòng điện thì lực trở thành lực đẩy. > Hai dòng điện vẫn cùng chiều nhau nên vẫn hút nhau.
?so Một đoạn dây dài 40 cm có dòng điện 2,5 A đặt vuông góc với từ trường đều 0,6 T. Độ lớn lực từ bằng bao nhiêu niutơn? | .4*2.5*.6 | N
> F = BIL = 0,6 · 2,5 · 0,4 = 0,6 N.
?so Đoạn dây dài 15 cm vuông góc với từ trường đều 0,08 T chịu lực từ 0,036 N. Cường độ dòng điện trong dây bằng bao nhiêu ampe? | round(.036/(.08*.15),6) | A
> $I=\dfrac{F}{BL}=\dfrac{0,036}{0,08\cdot0,15}=3$ A.
?so Một khung dây hình chữ nhật kích thước 20 cm × 10 cm gồm 50 vòng, dòng điện 2 A, đặt trong từ trường đều 0,1 T. Cạnh dài 20 cm vuông góc với đường sức từ. Lực từ tác dụng lên toàn bộ 50 dây của một cạnh dài bằng bao nhiêu niutơn? | 50*.1*2*.2 | N
> F = N·B·I·L = 50 · 0,1 · 2 · 0,2 = 2 N.
?so Dùng cân dòng điện: khi cho dòng điện 4 A chạy qua đoạn dây dài 5 cm (vuông góc với từ trường), số chỉ của cân tăng thêm 1,2 g. Lấy g = 10 m/s². Cảm ứng từ bằng bao nhiêu militesla (mT)? | round(.0012*10/(4*.05)*1000,6) | mT
> F = 0,0012 · 10 = 0,012 N; B = 0,012 : (4 · 0,05) = 0,06 T = 60 mT.
# vd | Vận dụng, nâng cao | Nâng cao | 35
? Một thanh dẫn khối lượng 20 g, dài 50 cm được treo nằm ngang bằng hai dây dẫn mảnh, nhẹ trong từ trường đều nằm ngang, vuông góc với thanh, B = 0,2 T. Lấy g = 10 m/s². Để lực căng của dây treo bằng 0, cường độ dòng điện phải bằng
= 2 A. ## .02*10/(.2*.5)
- 4 A.
- 0,2 A.
- 1 A.
> Lực từ hướng lên cân bằng trọng lực: BIL = mg, I = 0,2 : (0,2 · 0,5) = 2 A.
? Thanh dẫn khối lượng m, chiều dài L treo nằm ngang bằng hai dây nhẹ, trong từ trường đều thẳng đứng B. Khi có dòng điện I, dây treo lệch góc α so với phương thẳng đứng. Hệ thức đúng là
= $\tan\alpha=\dfrac{BIL}{mg}$.
- $\sin\alpha=\dfrac{BIL}{mg}$.
- $\cos\alpha=\dfrac{BIL}{mg}$.
- $\tan\alpha=\dfrac{mg}{BIL}$.
> Lực từ nằm ngang, trọng lực thẳng đứng, hợp lực nằm dọc theo dây treo nên $\tan\alpha=\dfrac FP$.
? Trong loa điện động, màng loa dao động là nhờ
= lực từ tác dụng lên cuộn dây có dòng điện biến đổi, đặt trong từ trường của nam châm.
- lực điện giữa hai bản tụ điện.
- lực hấp dẫn giữa nam châm và màng loa.
- nhiệt do dòng điện tỏa ra làm màng loa nở.
> Dòng điện đổi chiều liên tục theo tín hiệu âm thanh nên lực từ đổi chiều, cuộn dây kéo màng loa dao động.
? Động cơ điện biến đổi chủ yếu
= điện năng thành cơ năng.
- cơ năng thành điện năng.
- nhiệt năng thành cơ năng.
- điện năng thành hóa năng.
> Lực từ làm khung dây có dòng điện quay, sinh công cơ học.
?ds Thanh MN dài 20 cm, khối lượng 10 g đặt nằm ngang trên hai ray nằm ngang, từ trường đều thẳng đứng B = 0,1 T. Cho dòng điện 2 A chạy qua thanh. Bỏ qua ma sát và cảm ứng điện từ.
+ Lực từ tác dụng lên thanh có phương nằm ngang. > Lực từ vuông góc với B (thẳng đứng) và với thanh.
+ Độ lớn lực từ là 0,04 N. > 0,1 · 2 · 0,2. ## abs(.1*2*.2-.04)<1e-9
- Gia tốc của thanh là 0,4 m/s². > a = 0,04 : 0,01 = 4 m/s². ## abs(.04/.01-.4)<1e-9
- Muốn thanh chuyển động theo chiều ngược lại phải đổi cả chiều dòng điện và chiều từ trường. > Chỉ đổi một trong hai chiều. Đổi cả hai thì lực giữ nguyên chiều.
?ds Khung dây chữ nhật ABCD có dòng điện 2 A, AB = CD = 10 cm, BC = DA = 5 cm, đặt trong từ trường đều 0,3 T. Mặt phẳng khung song song với đường sức từ, cạnh BC và DA song song với đường sức.
+ Lực từ tác dụng lên cạnh BC bằng 0. > Cạnh BC song song với đường sức từ.
+ Lực từ tác dụng lên cạnh AB là 0,06 N. > 0,3 · 2 · 0,1. ## abs(.3*2*.1-.06)<1e-9
- Hai lực từ lên AB và CD cùng chiều nhau. > Dòng điện trong hai cạnh ngược chiều nên hai lực ngược chiều.
+ Khung chịu tác dụng của ngẫu lực có momen 0,003 N·m. > M = F·d = 0,06 · 0,05. ## abs(.06*.05-.003)<1e-9
?so Thanh dẫn dài 25 cm, khối lượng 50 g treo nằm ngang bằng hai dây nhẹ trong từ trường đều thẳng đứng, B = 0,4 T. Lấy g = 10 m/s². Cho dòng điện I chạy qua, dây treo lệch 45° so với phương thẳng đứng. I bằng bao nhiêu ampe? | round(.05*10/(.4*.25),6) | A
> tan 45° = BIL/(mg) = 1 nên I = mg/(BL) = 0,5 : (0,4 · 0,25) = 5 A.
?so Một đoạn dây đồng dài 1 m, khối lượng 60 g nằm ngang trong từ trường đều nằm ngang 0,3 T vuông góc với dây. Lấy g = 9,8 m/s². Cường độ dòng điện để lực từ cân bằng trọng lực là bao nhiêu ampe (làm tròn đến hàng phần mười)? | round(.06*9.8/.3,1) | A
> $I=\dfrac{mg}{BL}=\dfrac{0,06\cdot9,8}{0,3\cdot1}=1,96\approx2$ A (làm tròn đến hàng phần mười là 2,0 A).
?so Dây dẫn MN gấp khúc thành hai đoạn vuông góc trong mặt phẳng vuông góc với từ trường đều 0,5 T, hai đoạn dài 6 cm và 8 cm, dòng điện 4 A. Hợp lực từ tác dụng lên dây bằng bao nhiêu niutơn? | round(.5*4*.1,6) | N
> Hai lực: 0,5 · 4 · 0,06 = 0,12 N và 0,5 · 4 · 0,08 = 0,16 N, vuông góc nhau. Hợp lực $\sqrt{0,12^2+0,16^2}=0,2$ N.
?so Nam châm chữ U đặt trên cân. Khi chưa có dòng điện cân chỉ 150,0 g; khi có dòng điện 5 A qua đoạn dây dài 8 cm nằm ngang, vuông góc với từ trường, cân chỉ 152,4 g. Lấy g = 10 m/s². Cảm ứng từ bằng bao nhiêu tesla? | round(.0024*10/(5*.08),6) | T
> F = (0,1524 − 0,1500) · 10 = 0,024 N; B = 0,024 : (5 · 0,08) = 0,06 T.
?tl Thanh dẫn dài 30 cm, khối lượng 30 g đặt nằm ngang trên mặt phẳng nghiêng nhẵn góc 30°, trong từ trường đều thẳng đứng. Dòng điện 5 A chạy qua thanh thì thanh nằm yên. Lấy g = 10 m/s². Tính độ lớn cảm ứng từ.
> Thanh chịu trọng lực P = 0,3 N thẳng đứng, lực từ F nằm ngang, phản lực vuông góc với mặt nghiêng. Chiếu lên phương song song mặt nghiêng: F cos 30° = P sin 30° nên F = P tan 30° ≈ 0,173 N. Suy ra $B=\dfrac{F}{IL}=\dfrac{0,173}{5\cdot0,3}\approx0,115$ T.
?tl Thiết kế một phương án đo cảm ứng từ giữa hai cực nam châm chữ U với cân điện tử. Nêu dụng cụ, các bước và cách giảm sai số.
> Dụng cụ: nam châm chữ U, cân điện tử, dây dẫn cứng, nguồn điện điều chỉnh được, ampe kế, thước. Các bước: (1) đặt nam châm lên cân, chỉnh cân về 0; (2) giữ dây nằm ngang, vuông góc với đường sức, nằm giữa hai cực, không chạm nam châm; (3) cho dòng điện I chạy qua, đọc số chỉ Δm; (4) thay đổi I vài lần, ghi bảng số liệu; (5) đo L và tính B = Δm·g/(I·L). Giảm sai số: đo nhiều giá trị I rồi vẽ đồ thị F theo I, lấy hệ số góc chia cho L; đổi chiều dòng điện rồi lấy trung bình.
""")
