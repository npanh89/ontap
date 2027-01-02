from k9 import bai
B = bai(37, "Các quy luật di truyền của Mendel", "🫛", """
🫛 | Quy luật phân li | Lai một cặp tính trạng, tỉ lệ 3 : 1
🔍 | Phép lai phân tích | Xác định kiểu gene của cơ thể trội
🎲 | Quy luật phân li độc lập | Lai hai cặp tính trạng, tỉ lệ 9 : 3 : 3 : 1
🧮 | Giải bài tập | Viết sơ đồ lai, tính tỉ lệ
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Thí nghiệm lai một cặp tính trạng
Mendel lai cây đậu hà lan thuần chủng hoa tím với cây thuần chủng hoa trắng. `F1` toàn hoa tím. Cho `F1` tự thụ phấn, `F2` có 705 cây hoa tím và 224 cây hoa trắng.
: a) Tính trạng trội là [[hoa tím|hoa trắng]], tính trạng lặn là [[hoa trắng|hoa tím]].
: b) Tỉ lệ kiểu hình ở `F2` xấp xỉ [[3 hoa tím : 1 hoa trắng|1 hoa tím : 1 hoa trắng|9 hoa tím : 7 hoa trắng]].
: c) Quy ước A: hoa tím, a: hoa trắng. Kiểu gene của P là [[AA × aa|Aa × Aa|Aa × aa]], của `F1` là [[Aa|AA|aa]].
! lai một cặp tính trạng là phép lai giữa hai cơ thể bố mẹ khác nhau về một cặp tính trạng tương phản.
@ Hoạt động 2. Sơ đồ lai và quy luật phân li
Cho `F1` (Aa) tự thụ phấn. Hoàn thành bảng `F2`.{{bang("♀ \\ ♂ | 1/2 A | 1/2 a;;1/2 A | (1) | (2);;1/2 a | (3) | (4)")}}
: Ô (1): [[1/4 AA|1/4 Aa|1/4 aa]]
: Ô (2) và ô (3): mỗi ô [[1/4 Aa|1/4 AA|1/2 Aa]]
: Ô (4): [[1/4 aa|1/4 Aa|1/4 AA]]
: Tỉ lệ kiểu gene ở `F2`: [[1 AA : 2 Aa : 1 aa|3 AA : 1 aa|1 AA : 1 Aa]]
! quy luật phân li: mỗi tính trạng do một cặp allele quy định. Khi giảm phân, các allele trong cặp phân li đồng đều về các giao tử, mỗi giao tử chỉ chứa một allele của cặp.
@ Hoạt động 3. Phép lai phân tích
Lai phân tích là lai cơ thể mang tính trạng trội chưa biết kiểu gene với cơ thể mang tính trạng lặn.
: a) Cơ thể mang tính trạng lặn có kiểu gene [[aa|Aa|AA]].
: b) Nếu đời con [[đồng tính trội|phân li 1 trội : 1 lặn|đồng tính lặn]] thì cơ thể trội có kiểu gene AA.
: c) Nếu đời con [[phân li 1 trội : 1 lặn|đồng tính trội|phân li 3 trội : 1 lặn]] thì cơ thể trội có kiểu gene Aa.
! lai phân tích giúp kiểm tra độ thuần chủng của giống.
@ Hoạt động 4. Lai hai cặp tính trạng
P thuần chủng: hạt vàng, vỏ trơn × hạt xanh, vỏ nhăn. `F1`: 100% vàng, trơn. `F2`: 315 vàng, trơn : 101 vàng, nhăn : 108 xanh, trơn : 32 xanh, nhăn.
: a) Tỉ lệ kiểu hình ở `F2` xấp xỉ [[9 : 3 : 3 : 1|3 : 1|1 : 1 : 1 : 1]].
: b) Xét riêng màu hạt: vàng : xanh ≈ [[3 : 1|9 : 1|1 : 1]]. Xét riêng vỏ hạt: trơn : nhăn ≈ [[3 : 1|9 : 1|1 : 1]].
: c) Vì (3 : 1) × (3 : 1) = 9 : 3 : 3 : 1 nên hai cặp tính trạng di truyền [[độc lập với nhau|cùng nhau|phụ thuộc giới tính]].
: d) `F1` có kiểu gene AaBb, tạo ra [[4 loại giao tử AB, Ab, aB, ab|2 loại giao tử AB, ab|1 loại giao tử AaBb]].
! quy luật phân li độc lập: các cặp allele quy định các tính trạng khác nhau phân li độc lập trong quá trình hình thành giao tử.
@@ II. Luyện tập
@ Bài 1. Tỉ lệ kiểu hình ở đời con
A trội hoàn toàn so với a. Chọn tỉ lệ kiểu hình.
% 100% trội | 3 trội : 1 lặn | 1 trội : 1 lặn | 100% lặn
* AA × aa :: 100% trội
* Aa × Aa :: 3 trội : 1 lặn
* Aa × aa :: 1 trội : 1 lặn
* aa × aa :: 100% lặn
* AA × Aa :: 100% trội
@ Bài 2. Số loại giao tử
: a) Cơ thể AABb cho [[2|1|4]] loại giao tử.
: b) Cơ thể AaBb cho [[4|2|8]] loại giao tử.
: c) Cơ thể aabb cho [[1|2|4]] loại giao tử.
@w Bài 3. Viết sơ đồ lai
Ở cà chua, quả đỏ (R) trội hoàn toàn so với quả vàng (r). Cho cây quả đỏ dị hợp lai với cây quả vàng. Viết sơ đồ lai.
> P: Rr (quả đỏ) × rr (quả vàng)<br>G: 1/2 R, 1/2 r ; r<br>`F1`: 1/2 Rr : 1/2 rr<br>Kiểu hình: 1 quả đỏ : 1 quả vàng.
@@ III. Vận dụng
@w Bài 4. Chọn giống
Một người trồng cà chua muốn có giống quả đỏ luôn cho con quả đỏ. Người đó có nhiều cây quả đỏ chưa rõ kiểu gene. Em hãy hướng dẫn hai cách để chọn cây thuần chủng.
> Cách 1: cho lai phân tích với cây quả vàng (rr). Cây nào cho đời con toàn quả đỏ là RR; đời con có cả quả vàng thì cây đó là Rr.<br>Cách 2: cho từng cây tự thụ phấn. Cây nào cho đời con toàn quả đỏ là RR; đời con có quả vàng thì là Rr.<br>Cần theo dõi số lượng cây con đủ lớn để kết luận chắc chắn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Khi lai hai bố mẹ thuần chủng khác nhau về một cặp tính trạng tương phản (trội hoàn toàn), `F1` có kiểu hình
= đồng tính, mang tính trạng trội
- phân li 3 trội : 1 lặn
- đồng tính, mang tính trạng lặn
- phân li 1 trội : 1 lặn
> P: AA × aa cho `F1` 100% Aa, kiểu hình trội.
? Tỉ lệ kiểu hình ở `F2` trong phép lai một cặp tính trạng của Mendel xấp xỉ
= 3 trội : 1 lặn
- 1 trội : 1 lặn
- 1 trội : 3 lặn
- 9 trội : 7 lặn
> `F1`: Aa × Aa cho 3 (A–) : 1 aa.
? Tỉ lệ kiểu gene ở đời con của phép lai Aa × Aa là
= 1 AA : 2 Aa : 1 aa
- 3 AA : 1 aa
- 1 AA : 1 aa
- 1 Aa : 1 aa
> Kết hợp ngẫu nhiên hai loại giao tử A và a của mỗi bên.
? Theo quy luật phân li, khi hình thành giao tử, mỗi giao tử chứa
= một allele của cặp allele
- cả hai allele của cặp allele
- không có allele nào
- nhiều bản sao của cả hai allele
> Hai allele của cặp phân li đồng đều về các giao tử.
? Phép lai phân tích là phép lai giữa
= cơ thể mang tính trạng trội chưa biết kiểu gene và cơ thể mang tính trạng lặn
- hai cơ thể mang tính trạng trội chưa biết kiểu gene với nhau
- hai cơ thể cùng mang tính trạng lặn và đều thuần chủng
- cơ thể `F1` và cơ thể `F2` bất kì lấy từ cùng một phép lai
> Kiểu hình đời con giúp suy ra kiểu gene của cơ thể mang tính trạng trội.
? Lai phân tích cơ thể trội cho đời con 1 trội : 1 lặn. Cơ thể trội có kiểu gene
= Aa
- AA
- aa
- AA hoặc Aa
> Aa × aa cho 1 Aa : 1 aa.
? Phép lai nào sau đây cho đời con 100% kiểu hình trội?
= AA × Aa
- Aa × Aa
- Aa × aa
- aa × aa
> Con luôn nhận ít nhất một allele A từ cơ thể AA.
? Tỉ lệ kiểu hình `F2` trong phép lai hai cặp tính trạng của Mendel là
= 9 : 3 : 3 : 1
- 3 : 1
- 1 : 1 : 1 : 1
- 1 : 2 : 1
> (3 : 1) × (3 : 1) = 9 : 3 : 3 : 1.
? Cơ thể có kiểu gene AaBb, các cặp gene phân li độc lập, tạo ra các loại giao tử
= AB, Ab, aB, ab
- AB, ab
- Aa, Bb
- A, a, B, b
> Mỗi loại chiếm 1/4.
? Các cặp allele quy định các tính trạng khác nhau phân li độc lập trong quá trình hình thành giao tử là nội dung của quy luật
= phân li độc lập
- phân li
- di truyền liên kết
- di truyền giới tính
> Đây là quy luật thứ hai của Mendel.
? Cơ thể nào sau đây chỉ tạo ra một loại giao tử?
= AAbb
- Aabb
- AaBb
- AABb
> AAbb đồng hợp về cả hai gene nên chỉ cho giao tử Ab.
? Ở người, mắt nâu (B) trội hoàn toàn so với mắt xanh (b). Bố mắt xanh, mẹ mắt nâu thuần chủng thì con có
= 100% mắt nâu
- 50% mắt nâu, 50% mắt xanh
- 75% mắt nâu, 25% mắt xanh
- 100% mắt xanh
> bb × BB cho 100% Bb, mắt nâu.
? Ý nghĩa của quy luật phân li độc lập là
= giải thích sự xuất hiện nhiều biến dị tổ hợp ở loài sinh sản hữu tính
- giải thích vì sao con luôn luôn giống hệt với bố mẹ
- giải thích vì sao các tính trạng luôn di truyền cùng nhau
- giải thích vì sao loài sinh sản vô tính rất đa dạng
> Sự tổ hợp lại các tính trạng của P tạo kiểu hình mới gọi là biến dị tổ hợp.
? Trong phép lai hạt vàng, trơn × hạt xanh, nhăn của Mendel, biến dị tổ hợp ở `F2` là
= vàng, nhăn và xanh, trơn
- vàng, trơn và xanh, nhăn
- chỉ có vàng, trơn
- chỉ có xanh, nhăn
> Đó là các kiểu hình khác P do tổ hợp lại các tính trạng.
? Cơ thể Aa tự thụ phấn, xác suất xuất hiện cây aa ở đời con là
= 1/4
- 1/2
- 3/4
- 1
> 1/2 a × 1/2 a = 1/4 aa.
?ds Ở đậu hà lan, thân cao (D) trội hoàn toàn so với thân thấp (d). Cho Dd × Dd.
+ Đời con có 3 kiểu gene. > DD, Dd, dd.
+ Đời con có tỉ lệ 3 thân cao : 1 thân thấp. > 1 DD : 2 Dd : 1 dd.
- Cây thân cao thuần chủng chiếm 3/4 đời con. > DD chỉ chiếm 1/4.
- Cây thân thấp ở đời con tự thụ phấn có thể cho cây thân cao. > dd chỉ tạo giao tử d nên con toàn dd.
?ds Xét phép lai phân tích.
+ Cơ thể đem lai với cơ thể cần kiểm tra có kiểu gene đồng hợp lặn. > Cơ thể lặn chỉ cho một loại giao tử mang allele lặn.
- Con đồng tính trội chứng tỏ cơ thể trội dị hợp. > Chứng tỏ cơ thể trội đồng hợp AA.
+ Phép lai này dùng để kiểm tra giống có thuần chủng hay không. > Giống thuần chủng cho con đồng tính.
- Phải lai hai cơ thể cùng mang tính trạng trội mới là lai phân tích. > Một bên phải mang tính trạng lặn.
?ds Xét phép lai AaBb × AaBb (trội hoàn toàn, phân li độc lập).
+ Mỗi bên tạo 4 loại giao tử. > AB, Ab, aB, ab.
+ Đời con có 16 tổ hợp giao tử. > 4 · 4 = 16.
- Đời con có 16 kiểu gene khác nhau. > Chỉ có 3 · 3 = 9 kiểu gene.
+ Kiểu hình mang hai tính trạng lặn chiếm 1/16. > 1/4 aa × 1/4 bb = 1/16.
?tl Phát biểu quy luật phân li và quy luật phân li độc lập.
> Quy luật phân li: mỗi tính trạng do một cặp allele quy định; khi hình thành giao tử, hai allele trong cặp phân li đồng đều về các giao tử, mỗi giao tử chỉ chứa một allele của cặp.<br>Quy luật phân li độc lập: các cặp allele quy định các cặp tính trạng khác nhau phân li độc lập với nhau trong quá trình hình thành giao tử.
?tl Ở chuột, lông đen (B) trội hoàn toàn so với lông trắng (b). Cho chuột đen thuần chủng lai với chuột trắng, rồi cho `F1` lai với nhau. Viết sơ đồ lai từ P đến `F2`.
> P: BB (đen) × bb (trắng)<br>G: B ; b<br>`F1`: 100% Bb (đen)<br>`F1 × F1`: Bb × Bb<br>G: 1/2 B, 1/2 b ; 1/2 B, 1/2 b<br>`F2`: 1 BB : 2 Bb : 1 bb<br>Kiểu hình: 3 đen : 1 trắng.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Cho cây hoa tím lai với cây hoa trắng (aa) được 48 cây hoa tím và 52 cây hoa trắng. Kiểu gene của cây hoa tím là
= Aa
- AA
- aa
- AA hoặc Aa
> Tỉ lệ xấp xỉ 1 : 1 là kết quả của Aa × aa.
? Hai cây thân cao lai với nhau, đời con có 302 cao : 99 thấp. Kiểu gene của P là
= Dd × Dd
- DD × Dd
- DD × dd
- Dd × dd
> 302 : 99 ≈ 3 : 1.
? Trong phép lai Aa × Aa, nếu chỉ xét các cây mang tính trạng trội ở đời con, tỉ lệ cây thuần chủng là
= 1/3
- 1/4
- 1/2
- 3/4
> Cây trội gồm 1 AA : 2 Aa nên AA chiếm 1/3.
? Phép lai nào cho đời con tỉ lệ kiểu hình 1 : 1 : 1 : 1?
= AaBb × aabb
- AaBb × AaBb
- AABb × aabb
- AaBB × aabb
> (1 : 1) × (1 : 1) = 1 : 1 : 1 : 1.
? Cho AaBb × Aabb (trội hoàn toàn, phân li độc lập). Tỉ lệ kiểu hình mang cả hai tính trạng trội là
= 3/8
- 9/16
- 1/4
- 3/16
> A– chiếm 3/4; Bb chiếm 1/2; tích 3/4 · 1/2 = 3/8.
? Ở một loài, lá to (T) trội hoàn toàn so với lá nhỏ (t). Cây lá to lai với cây lá nhỏ được toàn cây lá to. Cho các cây lá to này tự thụ phấn, tỉ lệ cây lá nhỏ ở đời tiếp theo là
= 25%
- 50%
- 75%
- 0%
> `F1` là Tt; tự thụ phấn cho 1/4 tt.
? Phép lai AaBB × aaBb cho đời con có số kiểu gene là
= 4
- 2
- 6
- 9
> Aa × aa cho 2 kiểu gene; BB × Bb cho 2 kiểu gene; 2 · 2 = 4.
? Ở người, tóc xoăn (A) trội hoàn toàn so với tóc thẳng (a). Mẹ tóc thẳng, con trai tóc xoăn. Kiểu gene của con trai là
= Aa
- AA
- aa
- AA hoặc Aa
> Con chắc chắn nhận a từ mẹ (aa) và có kiểu hình trội nên là Aa.
? Để `F1` đồng loạt biểu hiện tính trạng trội, người ta cần lai
= hai dòng thuần chủng khác nhau về tính trạng đó
- hai cơ thể dị hợp về tính trạng đó
- cơ thể dị hợp với cơ thể lặn
- hai cơ thể cùng mang tính trạng lặn
> AA × aa cho 100% Aa.
? Mendel giải thích kết quả 9 : 3 : 3 : 1 dựa trên việc
= tỉ lệ này bằng tích tỉ lệ của từng cặp tính trạng
- các tính trạng luôn đi cùng nhau qua các thế hệ
- mỗi cây chỉ tạo ra một loại giao tử duy nhất
- số hạt thu được ở mỗi cây luôn bằng nhau
> (3 : 1) × (3 : 1) chứng tỏ hai cặp tính trạng di truyền độc lập.
? Cho cây AaBb tự thụ phấn, tỉ lệ cây có kiểu gene AaBb ở đời con là
= 1/4
- 1/16
- 1/8
- 9/16
> 1/2 Aa · 1/2 Bb = 1/4.
? Bò lông đen (B) trội hoàn toàn so với lông vàng (b). Một bò đực đen giao phối với nhiều bò cái vàng, sinh 20 bê đều đen. Kết luận hợp lí là
= bò đực rất có thể có kiểu gene BB
- bò đực chắc chắn có kiểu gene Bb
- bò cái có kiểu gene Bb
- lông vàng là tính trạng trội
> Nếu bò đực Bb thì khoảng một nửa số bê có lông vàng. Xác suất cả 20 bê đều đen khi đó rất nhỏ.
?ds Cây cà chua quả đỏ, thân cao (RrDd) lai với cây quả vàng, thân thấp (rrdd). Các gene phân li độc lập, trội hoàn toàn.
+ Cây RrDd tạo 4 loại giao tử với tỉ lệ bằng nhau. > RD, Rd, rD, rd, mỗi loại 1/4.
- Đời con có tỉ lệ kiểu hình 9 : 3 : 3 : 1. > Tỉ lệ 1 : 1 : 1 : 1.
+ Cây quả đỏ, thân thấp chiếm 25%. > Kiểu gene Rrdd = 1/2 · 1/2 = 1/4.
- Tất cả cây quả đỏ, thân cao ở đời con đều thuần chủng. > Kiểu gene của chúng là RrDd.
?ds Ở `F2` của phép lai hoa tím × hoa trắng (thuần chủng) có 400 cây.
+ Số cây hoa trắng khoảng 100. > 400 · 1/4 = 100.
+ Số cây hoa tím dị hợp khoảng 200. > 400 · 1/2 = 200.
- Số cây thuần chủng khoảng 100. > AA khoảng 100, aa khoảng 100, tổng khoảng 200.
- Cho tất cả cây hoa tím `F2` lai phân tích, mọi cây đều cho đời con đồng tính. > Chỉ 1/3 số cây hoa tím (AA) cho đời con đồng tính.
?so `F2` của phép lai một cặp tính trạng có 1 200 hạt. Theo lí thuyết có bao nhiêu hạt mang kiểu hình lặn? | 300 | hạt
> 1 200 · 1/4 = 300 (hạt).
?so Phép lai AaBb × AaBb tạo ra 960 cây. Theo lí thuyết có bao nhiêu cây mang hai tính trạng trội? | 540 | cây
> 960 · 9/16 = 540 (cây).
?so Cho AaBb × aaBb. Tính phần trăm số cây aabb ở đời con. | 12.5 | %
> aa: 1/2; bb: 1/4; 1/2 · 1/4 = 1/8 = 12,5%.
?so Cây Aa tự thụ phấn qua 2 thế hệ. Tính phần trăm số cây Aa ở thế hệ thứ hai. | 25 | %
> Mỗi thế hệ tự thụ phấn, tỉ lệ dị hợp giảm một nửa: 100% → 50% → 25%.
?tl Ở đậu hà lan, hạt vàng (A) trội hoàn toàn so với hạt xanh (a), vỏ trơn (B) trội hoàn toàn so với vỏ nhăn (b), hai gene phân li độc lập. Cho cây AaBb lai với cây aabb. Viết sơ đồ lai, xác định tỉ lệ kiểu hình.
> P: AaBb (vàng, trơn) × aabb (xanh, nhăn)<br>G: 1/4 AB, 1/4 Ab, 1/4 aB, 1/4 ab ; ab<br>`F1`: 1/4 AaBb : 1/4 Aabb : 1/4 aaBb : 1/4 aabb<br>Kiểu hình: 1 vàng, trơn : 1 vàng, nhăn : 1 xanh, trơn : 1 xanh, nhăn.
?tl Một cặp vợ chồng đều có má lúm đồng tiền (trội, L), sinh con đầu lòng không có má lúm. Xác định kiểu gene của bố mẹ và khả năng đứa con tiếp theo có má lúm (giả sử do một gene quy định).
> Con không có má lúm là ll, nhận l từ cả bố và mẹ. Bố mẹ có má lúm nên đều là Ll.<br>Ll × Ll cho 3/4 L– : 1/4 ll. Khả năng con tiếp theo có má lúm là 3/4 = 75%.
# nc | Bài tập vận dụng | Nâng cao | 40
? Cho hai cây lai với nhau được đời con: 297 cao, đỏ : 302 cao, vàng : 101 thấp, đỏ : 98 thấp, vàng. Biết cao (D), đỏ (R) trội hoàn toàn. Kiểu gene của P là
= DdRr × Ddrr
- DdRr × DdRr
- DdRr × ddrr
- DdRR × Ddrr
> Cao : thấp = 599 : 199 ≈ 3 : 1 nên Dd × Dd. Đỏ : vàng = 398 : 400 ≈ 1 : 1 nên Rr × rr.
? Cho các cây hoa tím ở `F2` (1/3 AA : 2/3 Aa) tự thụ phấn. Tỉ lệ cây hoa trắng ở `F3` là
= 1/6
- 1/4
- 1/3
- 1/12
> Chỉ Aa cho hoa trắng: 2/3 · 1/4 = 1/6.
? Ở người, da bình thường (A) trội hoàn toàn so với bạch tạng (a). Bố mẹ bình thường, sinh con đầu bị bạch tạng. Xác suất để người con tiếp theo bình thường là
= 3/4
- 1/4
- 1/2
- 1
> Bố mẹ đều Aa nên ở mỗi lần sinh, xác suất con bình thường là 3/4, không phụ thuộc người con trước.
? Cơ thể AaBb lai phân tích (phân li độc lập, trội hoàn toàn). Tỉ lệ cơ thể mang cả hai tính trạng lặn ở đời con là
= 1/4
- 1/16
- 1/2
- 9/16
> AaBb cho giao tử ab với tỉ lệ 1/4, aabb chỉ cho giao tử ab.
?ds Ở lúa, thân cao (A), hạt tròn (B) trội hoàn toàn so với thân thấp (a), hạt dài (b), phân li độc lập. Lai cây thuần chủng cao, dài với cây thuần chủng thấp, tròn.
+ `F1` có kiểu gene AaBb. > AAbb × aaBB cho 100% AaBb.
+ `F2` xuất hiện cây thấp, hạt dài với tỉ lệ 1/16. > aabb = 1/16.
- Cây thấp, hạt tròn thuần chủng ở `F2` chiếm 3/16. > aaBB = 1/4 · 1/4 = 1/16.
+ Trong số cây thấp, hạt tròn ở `F2`, có 1/3 là thuần chủng. > aaBB : aaBb = 1 : 2.
?so Cho AaBb × AaBb. Tính phần trăm số cây thuần chủng về cả hai cặp gene ở đời con. | 25 | %
> Thuần chủng: AABB, AAbb, aaBB, aabb, mỗi loại 1/16, tổng 4/16 = 25%.
?tl Ở một loài thú, lông ngắn (S) trội hoàn toàn so với lông dài (s). Một cặp bố mẹ lông ngắn qua nhiều lứa sinh 29 con lông ngắn và 11 con lông dài. a) Xác định kiểu gene bố mẹ. b) Làm thế nào biết một con lông ngắn của chúng là SS hay Ss?
> a) 29 : 11 ≈ 2,6 : 1, gần với 3 : 1 nên P: Ss × Ss.<br>b) Cho con lông ngắn đó lai phân tích với con lông dài (ss). Nếu đời con toàn lông ngắn qua nhiều lứa thì là SS; nếu có con lông dài thì là Ss.
?tl Một trang trại cần giống lúa thấp cây (a), hạt thơm (b). Cả hai đều là tính trạng lặn, do hai gene phân li độc lập quy định. Hiện có giống AAbb và aaBB. Hãy nêu các bước tạo giống mong muốn và giải thích vì sao giống này thuần chủng ngay khi thu được.
> Bước 1: lai AAbb × aaBB được `F1` 100% AaBb.<br>Bước 2: cho `F1` tự thụ phấn, `F2` có 1/16 cây aabb (thấp, thơm).<br>Bước 3: chọn cây thấp, hạt thơm ở `F2`, nhân giống.<br>Cây mang hai tính trạng lặn chắc chắn có kiểu gene aabb, đồng hợp về cả hai gene nên thuần chủng, không cần kiểm tra thêm.
?tl Vì sao hai anh em ruột (không sinh đôi cùng trứng) hầu như không bao giờ giống hệt nhau?
> Mỗi người có rất nhiều cặp gene dị hợp. Khi giảm phân, các cặp allele phân li và tổ hợp tự do tạo ra vô số loại giao tử khác nhau. Sự thụ tinh lại kết hợp ngẫu nhiên giao tử của bố và mẹ. Vì vậy xác suất hai anh em có cùng kiểu gene gần như bằng 0. Ngoài ra môi trường sống cũng góp phần tạo khác biệt.
""")
