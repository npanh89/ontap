from li12 import bai
B = bai(2, "Nội năng. Định luật I của nhiệt động lực học", "🔥", """
🔋 | Nội năng | Tổng động năng và thế năng của các phân tử
🔨 | Hai cách làm thay đổi nội năng | Thực hiện công và truyền nhiệt
⚖️ | Định luật I | ΔU = A + Q, quy ước dấu
🚂 | Ứng dụng | Động cơ nhiệt, hiệu suất
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Nội năng
: a) Nội năng của một vật là tổng [[động năng và thế năng của các phân tử|động năng và thế năng của cả vật|nhiệt lượng mà vật nhận được]] cấu tạo nên vật. Kí hiệu [[U|Q|A]], đơn vị [[jun (J)|oát (W)|kenvin (K)]].
: b) Động năng phân tử phụ thuộc vào [[nhiệt độ|thể tích|màu sắc]] của vật. Thế năng phân tử phụ thuộc vào [[khoảng cách giữa các phân tử (thể tích)|tốc độ của vật|độ cao của vật]].
: c) Vậy nội năng của vật phụ thuộc vào [[nhiệt độ và thể tích|độ cao và tốc độ]] của vật.
@ Hoạt động 2. Hai cách làm thay đổi nội năng
% thực hiện công | truyền nhiệt
* Cọ xát miếng kim loại lên bàn :: thực hiện công
* Thả miếng kim loại vào nước nóng :: truyền nhiệt
* Nén nhanh khí trong xilanh :: thực hiện công
* Phơi chai nước ngoài nắng :: truyền nhiệt
: Trong quá trình thực hiện công có sự [[chuyển hóa năng lượng từ dạng khác sang nội năng|truyền nội năng từ vật này sang vật khác]]. Trong quá trình truyền nhiệt chỉ có sự [[truyền nội năng từ vật này sang vật khác|chuyển hóa cơ năng sang nội năng]].
@ Hoạt động 3. Định luật I của nhiệt động lực học
: a) Độ biến thiên nội năng của hệ bằng tổng [[công và nhiệt lượng hệ nhận được|công và động năng|nhiệt lượng và khối lượng]]: ΔU = [[A + Q|A − Q|Q/A]].
: b) Quy ước: hệ nhận nhiệt thì Q [[dương|âm]], hệ truyền nhiệt ra ngoài thì Q [[âm|dương]].
: c) Hệ nhận công thì A [[dương|âm]], hệ thực hiện công lên vật khác thì A [[âm|dương]].
: d) Nội năng của hệ tăng khi ΔU [[lớn hơn 0|nhỏ hơn 0|bằng 0]].
@ Hoạt động 4. Áp dụng định luật I
{{xilanh(luc="đẩy", h=90)}}
Khí trong xilanh nhận nhiệt lượng 100 J, dãn ra đẩy pit-tông và thực hiện công 70 J.
: a) Q = [[+100 J|−100 J]], A = [[−70 J|+70 J]].
: b) ΔU = [[30 J|170 J|−30 J]]. Nội năng của khí [[tăng|giảm]]. ## 100-70==30
: c) Nếu giữ pit-tông cố định và truyền 100 J cho khí thì A = [[0|70 J|−70 J]], ΔU = [[100 J|30 J|170 J]].
! khi hệ không trao đổi nhiệt (Q = 0), nén khí thì khí nóng lên, khí dãn thì lạnh đi.
@@ II. Vận dụng
@w Hoạt động 5. Bơm xe đạp
Khi bơm xe đạp nhanh và nhiều lần, thân bơm nóng lên. Giải thích bằng định luật I của nhiệt động lực học.
> Khi bơm, ta nén khí, khí nhận công (A lớn hơn 0). Quá trình nhanh nên nhiệt truyền ra ngoài không kịp, Q ≈ 0. Theo định luật I, ΔU = A lớn hơn 0 nên nội năng và nhiệt độ khí tăng. Khí nóng truyền nhiệt cho thân bơm. Ngoài ra ma sát giữa pit-tông và thân bơm cũng làm nóng thêm.
@w Hoạt động 6. Hiệu suất động cơ nhiệt
Một động cơ nhiệt trong mỗi chu trình nhận từ nguồn nóng 800 J và truyền cho nguồn lạnh 600 J. Tính công động cơ sinh ra và hiệu suất. Có thể chế tạo động cơ có hiệu suất 100% không?
> Công A = 800 − 600 = 200 J. Hiệu suất H = 200 : 800 = 25%. Không thể có động cơ nhiệt hiệu suất 100%, vì động cơ luôn phải truyền một phần nhiệt cho nguồn lạnh.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Nội năng của một vật là
= tổng động năng và thế năng của các phân tử cấu tạo nên vật.
- tổng động năng và thế năng của vật.
- nhiệt lượng vật nhận được khi bị nung nóng.
- công mà vật thực hiện được.
> Nội năng là năng lượng bên trong vật, khác với cơ năng của cả vật.
? Nội năng của một vật phụ thuộc vào
= nhiệt độ và thể tích của vật.
- tốc độ và độ cao của vật.
- nhiệt độ và tốc độ của vật.
- áp suất khí quyển và vị trí của vật.
> Động năng phân tử phụ thuộc nhiệt độ, thế năng phân tử phụ thuộc khoảng cách giữa các phân tử.
? Biểu thức của định luật I nhiệt động lực học là
= $\Delta U=A+Q$.
- $\Delta U=A-Q$.
- $\Delta U=\dfrac{A}{Q}$.
- $A=\Delta U+Q$.
> A, Q là công và nhiệt lượng hệ nhận được (có dấu).
? Theo quy ước dấu, khi hệ nhận nhiệt và thực hiện công lên vật khác thì
= Q > 0 và A < 0.
- Q > 0 và A > 0.
- Q < 0 và A > 0.
- Q < 0 và A < 0.
> Đại lượng hệ nhận vào mang dấu dương, hệ đưa ra mang dấu âm.
? Cách nào sau đây làm thay đổi nội năng bằng thực hiện công?
= Xoa hai bàn tay vào nhau cho ấm.
- Hơ tay trên bếp lửa.
- Nhúng tay vào nước ấm.
- Áp tay vào cốc trà nóng.
> Lực ma sát thực hiện công, cơ năng chuyển hóa thành nội năng. Các cách còn lại là truyền nhiệt.
? Nhiệt lượng là
= số đo phần nội năng vật nhận được hoặc mất đi trong quá trình truyền nhiệt.
- tổng nội năng của vật.
- nhiệt độ của vật đo bằng jun.
- công mà lực ma sát thực hiện.
> Không nói "vật chứa nhiệt lượng". Nhiệt lượng chỉ có trong quá trình truyền nhiệt.
? Đơn vị của nội năng trong hệ SI là
= jun (J).
- oát (W).
- kenvin (K).
- niutơn (N).
> Nội năng là một dạng năng lượng.
? Nhiệt tự truyền từ
= vật có nhiệt độ cao sang vật có nhiệt độ thấp hơn.
- vật có nội năng lớn sang vật có nội năng nhỏ hơn.
- vật có khối lượng lớn sang vật có khối lượng nhỏ hơn.
- vật có thể tích lớn sang vật có thể tích nhỏ hơn.
> Chiều truyền nhiệt do nhiệt độ quyết định, không do nội năng.
? Khí trong bình kín có thể tích không đổi được nung nóng. Hệ thức đúng là
= $\Delta U=Q$ với Q > 0.
- $\Delta U=A$ với A > 0.
- $\Delta U=0$.
- $\Delta U=A+Q$ với A < 0.
> Thể tích không đổi nên khí không nhận và không thực hiện công, A = 0.
? Người ta thực hiện công 120 J để nén khí, khí truyền ra ngoài nhiệt lượng 40 J. Độ biến thiên nội năng của khí là
= 80 J. ## 120-40
- 160 J.
- −80 J.
- −160 J.
> A = 120 J, Q = −40 J, ΔU = 80 J.
? Khí nhận nhiệt lượng 250 J và dãn ra thực hiện công 180 J. Độ biến thiên nội năng là
= 70 J. ## 250-180
- 430 J.
- −70 J.
- −430 J.
> ΔU = 250 − 180 = 70 J.
? Động cơ nhiệt là thiết bị
= biến đổi một phần nhiệt lượng nhận được thành công cơ học.
- biến đổi hoàn toàn nhiệt lượng thành công.
- biến đổi công thành nhiệt lượng.
- truyền nhiệt từ vật lạnh sang vật nóng.
> Luôn có một phần nhiệt truyền cho nguồn lạnh.
? Hai vật tiếp xúc nhau, không truyền nhiệt cho nhau khi chúng có cùng
= nhiệt độ.
- khối lượng.
- nội năng.
- thể tích.
> Khi đó hai vật ở trạng thái cân bằng nhiệt.
? Nếu ΔU < 0 thì
= nội năng của hệ giảm.
- nội năng của hệ tăng.
- nội năng của hệ bằng 0.
- hệ nhận nhiệt và nhận công.
> ΔU là hiệu nội năng lúc sau và lúc đầu.
?ds Xét nội năng của các vật.
+ Mọi vật luôn có nội năng. > Các phân tử luôn chuyển động và tương tác.
- Vật đứng yên trên mặt đất có nội năng bằng 0. > Nội năng không phụ thuộc chuyển động của cả vật.
+ Nung nóng một vật thì nội năng của vật tăng. > Động năng phân tử tăng.
- Hai vật có cùng nhiệt độ thì có cùng nội năng. > Còn phụ thuộc khối lượng, chất và thể tích.
?ds Một lượng khí trong xilanh nhận công 200 J và truyền ra môi trường 50 J.
+ A = 200 J. > Khí nhận công.
+ Q = −50 J. > Khí truyền nhiệt ra ngoài.
- ΔU = 250 J. > ΔU = 200 − 50 = 150 J. ## 200-50==250
- Nội năng của khí giảm. > ΔU dương nên nội năng tăng.
?ds So sánh công và nhiệt lượng.
+ Công và nhiệt lượng đều có đơn vị là jun. > Đều là số đo năng lượng trao đổi.
+ Thực hiện công và truyền nhiệt đều làm thay đổi nội năng. > Hai cách làm thay đổi nội năng.
- Truyền nhiệt luôn kèm theo sự chuyển hóa từ cơ năng sang nội năng. > Chỉ truyền nội năng từ vật này sang vật khác.
- Vật lạnh không thể nhận nhiệt từ vật nóng nếu hai vật không chạm nhau. > Có thể truyền nhiệt bằng bức xạ, đối lưu.
?tl Phát biểu định luật I của nhiệt động lực học, viết biểu thức và nêu quy ước dấu.
> Độ biến thiên nội năng của hệ bằng tổng công và nhiệt lượng mà hệ nhận được: ΔU = A + Q. Quy ước: Q > 0 khi hệ nhận nhiệt, Q < 0 khi hệ truyền nhiệt; A > 0 khi hệ nhận công, A < 0 khi hệ thực hiện công; ΔU > 0 khi nội năng tăng, ΔU < 0 khi nội năng giảm.
?tl Nêu sự khác nhau giữa thực hiện công và truyền nhiệt. Cho mỗi cách một ví dụ.
> Thực hiện công: có sự chuyển hóa từ dạng năng lượng khác (như cơ năng) sang nội năng, ví dụ cọ xát miếng đồng làm nó nóng lên. Truyền nhiệt: không có sự chuyển hóa dạng năng lượng, chỉ có nội năng truyền từ vật nóng sang vật lạnh hơn, ví dụ thả miếng đồng vào nước nóng.
# lt | Luyện tập: vận dụng định luật I | Trung bình | 40
? Khí trong xilanh dãn ra, thực hiện công 400 J đồng thời nội năng tăng 150 J. Khí đã
= nhận nhiệt lượng 550 J. ## 400+150
- truyền nhiệt lượng 550 J.
- nhận nhiệt lượng 250 J.
- truyền nhiệt lượng 250 J.
> Q = ΔU − A = 150 − (−400) = 550 J.
? Một lượng khí dãn nở ở áp suất không đổi 10⁵ Pa từ 2 lít đến 5 lít. Độ lớn công khí thực hiện là
= 300 J. ## 1e5*3e-3
- 30 J.
- 500 J.
- 3000 J.
> Độ lớn công: p(V₂ − V₁) = 10⁵ · 3·10⁻³ = 300 J.
? Khí lí tưởng dãn nở ở áp suất không đổi 2·10⁵ Pa, thể tích tăng thêm 1,5 lít và nhận nhiệt lượng 1000 J. Độ biến thiên nội năng là
= 700 J. ## 1000-2e5*1.5e-3
- 1300 J.
- 970 J.
- 300 J.
> Khí thực hiện công 2·10⁵ · 1,5·10⁻³ = 300 J nên ΔU = 1000 − 300 = 700 J.
? Một động cơ nhiệt nhận từ nguồn nóng 1200 J, truyền cho nguồn lạnh 900 J trong mỗi chu trình. Hiệu suất là
= 25%. ## 300/12
- 75%.
- 33%.
- 20%.
> H = (1200 − 900) : 1200 = 25%.
? Một viên đạn chì bay với tốc độ 200 m/s, khối lượng 10 g, găm vào tấm gỗ và dừng lại. Nội năng của đạn và gỗ tăng thêm
= 200 J. ## .5*.01*200**2
- 400 J.
- 20 J.
- 1 J.
> Động năng ½ · 0,01 · 200² = 200 J chuyển hết thành nội năng.
? Nước rơi từ thác cao 84 m xuống. Coi toàn bộ cơ năng chuyển thành nội năng của nước, c = 4200 J/(kg·K), g = 10 m/s². Nhiệt độ của nước tăng thêm
= 0,2 °C. ## 10*84/4200
- 2 °C.
- 0,5 °C.
- 0,02 °C.
> mgh = mcΔt nên Δt = 840 : 4200 = 0,2 °C.
? Khí trong xilanh cách nhiệt bị nén nhanh. Nhiệt độ khí tăng vì
= khí nhận công nên nội năng tăng.
- khí nhận nhiệt từ thành xilanh.
- số phân tử khí tăng.
- các phân tử khí nở ra.
> Q = 0 nên ΔU = A, A dương.
? Khi mở van một bình khí nén, khí phụt ra ngoài và dãn nở nhanh thì miệng van lạnh đi vì
= khí thực hiện công nhờ giảm nội năng.
- khí nhận nhiệt rất lớn từ van.
- khí nhận công từ không khí.
- khối lượng khí giảm.
> Quá trình nhanh, Q ≈ 0 nên ΔU = A, A âm.
? Một quả bóng rơi từ độ cao 2 m, nảy lên 1,5 m. Khối lượng bóng 0,4 kg, g = 10 m/s². Phần cơ năng chuyển thành nội năng của bóng, sàn và không khí là
= 2 J. ## .4*10*.5
- 8 J.
- 6 J.
- 0,2 J.
> mg(h₁ − h₂) = 0,4 · 10 · 0,5 = 2 J.
? Hệ thức ΔU = A + Q với Q > 0, A = 0 mô tả quá trình nào?
= Nung nóng khí trong bình kín có thể tích không đổi.
- Nén khí trong xilanh cách nhiệt.
- Khí dãn nở trong xilanh cách nhiệt.
- Làm lạnh khí trong bình kín có thể tích không đổi.
> Thể tích không đổi nên A = 0, khí nhận nhiệt nên Q dương.
? Một lượng khí thực hiện chu trình rồi trở về trạng thái ban đầu. Trong cả chu trình
= ΔU = 0.
- A = 0.
- Q = 0.
- ΔU > 0.
> Nội năng chỉ phụ thuộc trạng thái nên trở về giá trị ban đầu, suy ra A = −Q.
? Khí trong xilanh nhận nhiệt 50 J, pit-tông dịch chuyển đều 10 cm, lực của khí tác dụng lên pit-tông là 200 N. Độ biến thiên nội năng của khí là
= 30 J. ## 50-200*.1
- 70 J.
- 20 J.
- −30 J.
> Khí thực hiện công 200 · 0,1 = 20 J nên ΔU = 50 − 20 = 30 J.
? Đun nóng ống nghiệm chứa không khí được đậy bằng nút bấc, một lúc sau nút bấc bật ra. Giải thích đúng là
= không khí nhận nhiệt, nội năng tăng, phân tử khí va chạm vào nút mạnh hơn rồi đẩy nút, thực hiện công.
- nút bấc nhận nhiệt nên tự nóng chảy.
- không khí trong ống giảm nội năng nên co lại.
- số phân tử khí trong ống tăng lên khi đun.
> Một phần nội năng của khí chuyển thành động năng của nút bấc.
? Ba bộ phận cơ bản của động cơ nhiệt là
= nguồn nóng, bộ phận phát động (chứa tác nhân sinh công), nguồn lạnh.
- nguồn điện, dây dẫn, bóng đèn.
- pit-tông, bánh xe, phanh.
- nguồn nóng, dây dẫn, máy phát điện.
> Tác nhân nhận nhiệt từ nguồn nóng, dãn nở sinh công rồi truyền phần nhiệt còn lại cho nguồn lạnh.
?ds Khí trong xilanh nằm ngang nhận nhiệt lượng 2,4 kJ, dãn nở đẩy pit-tông đi 15 cm với lực không đổi 6000 N.
+ Khí thực hiện công 900 J. > 6000 · 0,15. ## abs(6000*.15-900)<1e-6
+ Nội năng của khí tăng 1500 J. > 2400 − 900. ## 2400-900==1500
- Nếu pit-tông bị giữ chặt, với cùng nhiệt lượng trên nội năng tăng 900 J. > Khi đó ΔU = Q = 2400 J.
- Trong biểu thức định luật I, A = +900 J. > Khí thực hiện công nên A = −900 J.
?ds Một động cơ ô tô mỗi giây nhận 90 kJ nhiệt lượng từ nhiên liệu, hiệu suất 30%.
+ Công suất có ích là 27 kW. > 0,3 · 90. ## abs(.3*90-27)<1e-9
+ Mỗi giây truyền ra môi trường 63 kJ. > 90 − 27. ## 90-27==63
- Có thể tăng hiệu suất lên 100% nếu không có ma sát. > Vẫn phải truyền nhiệt cho nguồn lạnh.
- Nước làm mát giúp tăng nhiệt lượng nhận từ nhiên liệu. > Nước làm mát lấy nhiệt thải, giữ động cơ không quá nóng.
?ds Cọ xát hoặc đun nóng một thanh kim loại để nhiệt độ của nó tăng như nhau.
+ Độ biến thiên nội năng của thanh trong hai trường hợp bằng nhau. > Trạng thái đầu và cuối như nhau.
- Khi cọ xát, thanh nhận nhiệt lượng. > Nhận công, không phải nhận nhiệt lượng.
+ Khi đun nóng, thanh nhận nhiệt lượng. > Truyền nhiệt từ ngọn lửa.
- Không nhìn quá trình, chỉ đo nhiệt độ cuối vẫn biết thanh đã được cọ xát hay đun. > Trạng thái cuối giống nhau nên không phân biệt được.
?so Khí nhận công 350 J và nội năng tăng 210 J. Khí đã truyền ra ngoài nhiệt lượng bằng bao nhiêu jun? | 140 | J
> Q = ΔU − A = 210 − 350 = −140 J, tức là truyền ra ngoài 140 J.
?so Một lượng khí dãn nở ở áp suất không đổi 1,5·10⁵ Pa, thể tích tăng từ 4 lít đến 10 lít. Khí thực hiện công bao nhiêu jun? | round(1.5e5*6e-3,6) | J
> 1,5·10⁵ · 6·10⁻³ = 900 J.
?so Búa máy khối lượng 500 kg rơi từ độ cao 2 m xuống một vật bằng thép. 60% cơ năng chuyển thành nội năng của vật. Nội năng của vật tăng bao nhiêu kilôjun? Lấy g = 10 m/s². | 6 | kJ
> mgh = 500 · 10 · 2 = 10 000 J; 60% là 6000 J = 6 kJ.
?so Động cơ nhiệt có hiệu suất 20%, mỗi chu trình sinh công 300 J. Nhiệt lượng truyền cho nguồn lạnh trong mỗi chu trình bằng bao nhiêu jun? | 1200 | J
> Q nhận = 300 : 0,2 = 1500 J; truyền cho nguồn lạnh 1500 − 300 = 1200 J.
# vd | Vận dụng, nâng cao | Nâng cao | 35
? Một quả bóng bay chứa khí nóng bay lên cao, khí trong bóng dãn nở nhanh. Nhiệt độ khí trong bóng
= giảm vì khí thực hiện công.
- tăng vì khí nhận công.
- không đổi vì khối lượng khí không đổi.
- tăng vì áp suất khí quyển giảm.
> Khi dãn nhanh, nhiệt trao đổi không đáng kể nên nội năng giảm.
? Trong động cơ diesel không có bugi, nhiên liệu tự bốc cháy vì
= khí bị nén mạnh nên nhiệt độ tăng cao hơn nhiệt độ tự cháy của nhiên liệu.
- nhiên liệu diesel tự cháy ở nhiệt độ phòng.
- pit-tông cọ xát tạo tia lửa.
- nước làm mát quá nóng.
> Khí nhận công trong quá trình nén nhanh nên nội năng tăng.
? Một học sinh cho rằng bật tủ lạnh và mở cửa tủ trong phòng kín cách nhiệt sẽ làm mát cả phòng. Thực tế nhiệt độ trung bình của phòng
= tăng lên.
- giảm xuống.
- không đổi.
- giảm rồi trở về như cũ.
> Tủ lạnh tỏa ra phòng nhiệt lượng lấy từ trong tủ cộng với điện năng tiêu thụ, nên phòng nhận thêm năng lượng.
? Khí thực hiện chu trình 1 → 2 → 3 → 1 như hình. Trong cả chu trình, công khí thực hiện có độ lớn{{qua_trinh("pV", [("1", 1, 1), ("2", 1, 3), ("3", 4, 1), ("1", 1, 1)], "V (lít)", "p (10⁵ Pa)", (0, 5, 1), (0, 4, 1))}}
= 300 J. ## .5*3e-3*2e5
- 600 J.
- 900 J.
- 150 J.
> Công bằng diện tích tam giác: ½ · 3·10⁻³ m³ · 2·10⁵ Pa = 300 J.
?ds Khí thực hiện quá trình từ trạng thái 1 đến trạng thái 2 theo hai cách. Cách a: nhận nhiệt 800 J, thực hiện công 300 J. Cách b: thực hiện công 100 J.
+ Độ biến thiên nội năng theo cách a là 500 J. > 800 − 300. ## 800-300==500
+ Độ biến thiên nội năng theo cách b cũng là 500 J. > Cùng trạng thái đầu và cuối.
- Theo cách b, khí nhận nhiệt lượng 400 J. > Q = 500 + 100 = 600 J. ## 500+100==400
- Nhiệt lượng khí nhận không phụ thuộc cách thực hiện quá trình. > Nhiệt lượng và công phụ thuộc quá trình.
?ds Một máy khoan có công suất 600 W khoan vào khối sắt 2 kg trong 1 phút. 80% công suất làm nóng khối sắt, c của sắt là 460 J/(kg·K).
+ Năng lượng làm nóng khối sắt là 28,8 kJ. > 0,8 · 600 · 60. ## abs(.8*600*60-28800)<1e-6
+ Nhiệt độ khối sắt tăng khoảng 31 °C. > 28 800 : (2 · 460). ## abs(28800/920-31.3)<.1
- Nội năng của sắt tăng do truyền nhiệt từ mũi khoan nóng sẵn. > Chủ yếu do thực hiện công (ma sát, cắt gọt).
- Nếu khoan trong 2 phút thì nhiệt độ tăng khoảng 125 °C (tỏa nhiệt không đáng kể). > Tăng khoảng 62,6 °C. ## abs(57600/920-125)<5
?so Người ta truyền cho khí trong xilanh nhiệt lượng 120 J. Khí dãn ra đẩy pit-tông có diện tích 50 cm² đi 8 cm, áp suất khí không đổi 1,5·10⁵ Pa. Độ biến thiên nội năng của khí bằng bao nhiêu jun? | round(120-1.5e5*50e-4*.08,6) | J
> Công khí thực hiện: 1,5·10⁵ · 50·10⁻⁴ · 0,08 = 60 J. ΔU = 120 − 60 = 60 J.
?so Ô tô khối lượng 1200 kg đang chạy 20 m/s thì phanh dừng hẳn. 75% động năng làm nóng đĩa phanh (tổng khối lượng 20 kg, c = 460 J/(kg·K)). Nhiệt độ đĩa phanh tăng bao nhiêu độ (làm tròn đến hàng phần mười)? | round(.75*.5*1200*400/(20*460),1) | °C
> Động năng: ½ · 1200 · 20² = 240 000 J; làm nóng đĩa: 180 000 J. Δt = 180 000 : 9200 ≈ 19,6 °C.
?so Khí thực hiện một chu trình, tổng nhiệt lượng nhận từ nguồn nóng là 2000 J, tổng nhiệt lượng truyền cho nguồn lạnh là 1400 J. Hiệu suất bằng bao nhiêu phần trăm? | 30 | %
> Công thực hiện là 600 J, H = 600 : 2000 = 30%.
?so Nhà máy nhiệt điện có hiệu suất 40%, công suất điện 600 MW. Mỗi giây nhà máy truyền ra môi trường nhiệt lượng bao nhiêu MJ? | 900 | MJ
> Nhiệt nhận mỗi giây: 600 : 0,4 = 1500 MJ; truyền ra môi trường 1500 − 600 = 900 MJ.
?tl Một lượng khí trong xilanh có pit-tông nhẹ, diện tích 100 cm², áp suất khí quyển 10⁵ Pa. Truyền cho khí nhiệt lượng 250 J, pit-tông dịch chuyển chậm ra ngoài 10 cm. Lực ma sát giữa pit-tông và xilanh là 50 N. Tính độ biến thiên nội năng của khí.
> Lực khí tác dụng lên pit-tông: F = p₀S + F_ms = 10⁵ · 10⁻² + 50 = 1050 N. Công khí thực hiện: 1050 · 0,1 = 105 J. ΔU = 250 − 105 = 145 J.
?tl Nêu hai biện pháp nâng cao hiệu suất sử dụng năng lượng của động cơ ô tô và giải thích.
> Ví dụ: (1) bảo dưỡng, bôi trơn để giảm ma sát, giảm phần năng lượng chuyển thành nhiệt vô ích; (2) tận dụng nhiệt khí thải để quay tuabin tăng áp; (3) cho nhiên liệu cháy hoàn toàn nhờ điều khiển phun điện tử; (4) dùng xe lai điện để thu hồi động năng khi phanh. Dù vậy hiệu suất luôn nhỏ hơn 100%.
""")
