from k9 import bai
B = bai(36, "Khái quát về di truyền học", "🧬", """
🧬 | Di truyền và biến dị | Hai hiện tượng song song ở sinh vật
🫛 | Mendel và cây đậu hà lan | Người đặt nền móng cho di truyền học
📖 | Thuật ngữ | Tính trạng, allele, kiểu gene, kiểu hình…
✏️ | Kí hiệu | P, G, F, ×, ♂, ♀
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Di truyền và biến dị
: a) Di truyền là hiện tượng [[truyền đạt tính trạng của bố mẹ, tổ tiên cho con cháu|con sinh ra khác hoàn toàn bố mẹ|cơ thể lớn lên theo thời gian]].
: b) Biến dị là hiện tượng con sinh ra có đặc điểm [[khác nhau và khác bố mẹ|giống hệt nhau|giống hệt bố mẹ]].
: c) Di truyền học nghiên cứu về [[tính di truyền và tính biến dị|cấu tạo của các loại đá|chuyển động của các vật]] của sinh vật.
: d) Thông tin quy định tính trạng của sinh vật nằm ở [[gene|tinh bột|chất béo]].
! gene là trung tâm của di truyền học.
@ Hoạt động 2. Mendel với đậu hà lan
: a) Gregor Mendel (1822 – 1884) được coi là [[người đặt nền móng cho di truyền học|người phát minh ra kính hiển vi|cha đẻ của thuyết tiến hóa]].
: b) Đậu hà lan thuận lợi để nghiên cứu vì có khả năng [[tự thụ phấn|sống dưới nước|sinh sản bằng bào tử]] nghiêm ngặt, dễ tạo dòng thuần.
: c) Đậu hà lan có nhiều cặp tính trạng [[tương phản|giống nhau|không di truyền]] dễ quan sát, ví dụ hoa tím – hoa trắng.
: d) Mendel theo dõi sự di truyền của từng tính trạng qua nhiều thế hệ và dùng [[toán thống kê|kính thiên văn|phản ứng hóa học]] để phân tích số liệu.
! Mendel gọi yếu tố quy định tính trạng là nhân tố di truyền. Ngày nay ta gọi là gene.
@ Hoạt động 3. Các thuật ngữ
Ghép mỗi mô tả với thuật ngữ.
% Tính trạng | Kiểu gene | Kiểu hình | Allele | Dòng thuần
* Đặc điểm về hình thái, cấu tạo, sinh lí của cơ thể, ví dụ màu hoa :: Tính trạng
* Tổ hợp các gene của cơ thể, ví dụ Aa :: Kiểu gene
* Tổ hợp các tính trạng của cơ thể, ví dụ hoa tím, thân cao :: Kiểu hình
* Các trạng thái khác nhau của cùng một gene, ví dụ A và a :: Allele
* Đồng nhất về kiểu gene, các thế hệ con giống bố mẹ :: Dòng thuần
! kiểu gene AA, aa là đồng hợp; kiểu gene Aa là dị hợp.
@ Hoạt động 4. Kí hiệu
: a) P là [[cặp bố mẹ xuất phát|thế hệ con|giao tử]]; G là [[giao tử|cặp bố mẹ xuất phát|thế hệ con]]; F là [[thế hệ con|giao tử|giống cái]].
: b) Dấu × chỉ [[phép lai|phép chia tế bào|phép nhân đôi DNA]].
: c) ♂ là giống [[đực|cái]], ♀ là giống [[cái|đực]].
! `F1` là thế hệ con của P; `F2` là thế hệ con sinh ra từ `F1` tự thụ phấn hoặc giao phối giữa `F1` với nhau.
@@ II. Luyện tập
@ Bài 1. Đồng hợp hay dị hợp?
% Đồng hợp | Dị hợp
* AA :: Đồng hợp
* Aa :: Dị hợp
* bb :: Đồng hợp
* AaBb :: Dị hợp
* aaBB :: Đồng hợp
@ Bài 2. Di truyền hay biến dị?
% Di truyền | Biến dị
* Con có nhóm máu O giống bố và mẹ :: Di truyền
* Bố mẹ tóc thẳng sinh con tóc xoăn :: Biến dị
* Hạt của cây lúa thuần chủng mọc ra cây giống cây mẹ :: Di truyền
* Trong một ổ, mèo con có màu lông khác nhau :: Biến dị
@w Bài 3. Kiểu gene và kiểu hình
Ở đậu hà lan, allele A quy định hoa tím trội hoàn toàn so với allele a quy định hoa trắng. Viết các kiểu gene có thể có của cây hoa tím và cây hoa trắng. Cây nào thuần chủng?
> Cây hoa tím: AA hoặc Aa. Cây hoa trắng: aa.<br>Cây AA và aa là thuần chủng (đồng hợp). Cây Aa không thuần chủng.
@@ III. Vận dụng
@w Bài 4. Quan sát gia đình em
Chọn một tính trạng (hai mí/một mí, tóc xoăn/tóc thẳng, có/không có lúm đồng tiền). Lập bảng ghi lại tính trạng của các thành viên và nhận xét em giống ai.
> Ví dụ: ông ngoại hai mí, bà ngoại một mí, mẹ hai mí, bố hai mí, em một mí. Em có nét khác bố mẹ (biến dị) nhưng giống bà ngoại. Điều này cho thấy tính trạng có thể được truyền qua nhiều thế hệ. Kết quả của mỗi em sẽ khác nhau.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Di truyền là hiện tượng
= truyền đạt các tính trạng của bố mẹ, tổ tiên cho con cháu
- con sinh ra khác nhau và khác với bố mẹ
- cơ thể thay đổi để thích nghi với môi trường
- cơ thể lớn lên và sinh sản
> Nhờ di truyền, con có những đặc điểm giống bố mẹ, tổ tiên.
? Biến dị là hiện tượng
= con sinh ra có đặc điểm khác nhau và khác bố mẹ
- con sinh ra giống hệt bố mẹ
- bố mẹ truyền tính trạng cho con
- cơ thể ngừng sinh trưởng
> Di truyền và biến dị là hai hiện tượng song song, gắn liền với quá trình sinh sản.
? Người đặt nền móng cho di truyền học là
= Gregor Mendel
- Charles Darwin
- Louis Pasteur
- Isaac Newton
> Mendel công bố công trình lai đậu hà lan năm 1866.
? Đối tượng nghiên cứu chính của Mendel là
= đậu hà lan
- ruồi giấm
- chuột bạch
- cây ngô
> Ruồi giấm là đối tượng nghiên cứu của Morgan.
? Đặc điểm nào của đậu hà lan giúp Mendel dễ tạo dòng thuần?
= Tự thụ phấn nghiêm ngặt
- Có hoa màu đẹp
- Là cây leo
- Hạt ăn được
> Tự thụ phấn qua nhiều thế hệ tạo dòng thuần.
? Cặp tính trạng tương phản là
= hai trạng thái biểu hiện trái ngược nhau của cùng một tính trạng
- hai tính trạng khác nhau trên cùng một cơ thể sinh vật
- hai tính trạng giống nhau ở cả cơ thể bố và cơ thể mẹ
- hai tính trạng luôn di truyền cùng nhau qua các thế hệ
> Ví dụ hạt vàng – hạt xanh.
? Cặp nào sau đây là cặp tính trạng tương phản?
= Thân cao – thân thấp
- Thân cao – hoa trắng
- Hạt vàng – vỏ trơn
- Hoa tím – quả xanh
> Hai trạng thái phải thuộc cùng một tính trạng, ở đây là chiều cao thân.
? Kiểu gene là
= tổ hợp toàn bộ các gene trong tế bào của cơ thể
- tổ hợp toàn bộ các tính trạng của cơ thể
- tổ hợp các giao tử của bố và mẹ
- hình dạng bên ngoài của cơ thể
> Khi viết, người ta thường chỉ ghi các gene đang xét, ví dụ Aa.
? Kiểu hình là
= tổ hợp các tính trạng của cơ thể
- tổ hợp các gene của cơ thể
- tổ hợp các nhiễm sắc thể
- hình dạng của nhân tế bào
> Kiểu hình là kết quả tương tác giữa kiểu gene và môi trường.
? Kiểu gene nào sau đây là dị hợp?
= Aa
- AA
- aa
- BB
> Dị hợp có hai allele khác nhau của cùng một gene.
? Các trạng thái khác nhau của cùng một gene gọi là
= allele
- giao tử
- kiểu hình
- nhiễm sắc thể
> Ví dụ gene quy định màu hoa có allele A và allele a.
? Kí hiệu P trong phép lai là
= cặp bố mẹ xuất phát
- thế hệ con thứ nhất
- giao tử
- phép lai
> P viết tắt của parentes, nghĩa là bố mẹ.
? Kí hiệu `F1` chỉ
= thế hệ con của P
- thế hệ con của `F2`
- giao tử của P
- cặp bố mẹ xuất phát
> F viết tắt của filia, nghĩa là con cháu.
? Dòng thuần là dòng có
= kiểu gene đồng hợp, thế hệ con giống bố mẹ
- kiểu gene dị hợp, thế hệ con phân li
- nhiều kiểu hình khác nhau ở thế hệ con
- kiểu gene thay đổi sau mỗi thế hệ
> Khi dòng thuần tự thụ phấn, con giống bố mẹ về tính trạng đang xét.
? Tính trạng trội hoàn toàn là tính trạng
= biểu hiện ở cả cơ thể đồng hợp trội và dị hợp
- chỉ biểu hiện ở cơ thể đồng hợp lặn
- không bao giờ biểu hiện ra kiểu hình
- luôn có lợi hơn tính trạng lặn
> Với A trội hoàn toàn: AA và Aa đều có kiểu hình trội.
?ds Xét các khái niệm cơ bản.
+ Màu hoa, chiều cao thân, nhóm máu đều là tính trạng. > Đó là các đặc điểm hình thái, sinh lí của cơ thể.
- Cơ thể có kiểu hình trội chắc chắn có kiểu gene AA. > Có thể là AA hoặc Aa.
+ Cơ thể có kiểu hình lặn có kiểu gene aa. > Tính trạng lặn chỉ biểu hiện khi đồng hợp lặn.
- Hai cơ thể cùng kiểu hình luôn có cùng kiểu gene. > AA và Aa cùng kiểu hình trội nhưng khác kiểu gene.
?ds Xét phương pháp nghiên cứu của Mendel.
+ Mendel tạo các dòng thuần trước khi đem lai. > Nhờ đó ông biết chắc bố mẹ thuần chủng.
- Mendel theo dõi cùng lúc tất cả các tính trạng ngay từ đầu. > Ông theo dõi riêng từng tính trạng trước.
+ Mendel đếm số lượng con lai và dùng toán thống kê. > Đây là điểm mới so với các nhà khoa học trước đó.
- Mendel đã biết rõ gene nằm trên nhiễm sắc thể. > Thời đó chưa ai biết về DNA, gene và nhiễm sắc thể.
?ds Xét đặc điểm của đậu hà lan.
+ Hoa lưỡng tính, tự thụ phấn. > Hoa có cả nhị và nhụy, cánh hoa bao kín.
+ Thời gian sinh trưởng ngắn. > Có thể theo dõi nhiều thế hệ trong thời gian ngắn.
- Mỗi cây chỉ cho một hạt. > Cây cho nhiều hạt, giúp số liệu thống kê đáng tin cậy.
- Không thể cho giao phấn giữa các cây khác nhau. > Có thể cắt nhị và thụ phấn nhân tạo.
?tl Phân biệt kiểu gene và kiểu hình. Cho ví dụ ở đậu hà lan.
> Kiểu gene là tổ hợp các gene của cơ thể, kiểu hình là tổ hợp các tính trạng của cơ thể biểu hiện ra.<br>Ví dụ: kiểu gene AA và Aa đều cho kiểu hình hoa tím; kiểu gene aa cho kiểu hình hoa trắng.
?tl Vì sao khi lai hai cây đậu hà lan, Mendel phải cắt bỏ nhị của cây chọn làm mẹ từ khi hoa chưa chín?
> Đậu hà lan có hoa lưỡng tính, tự thụ phấn. Nếu không cắt nhị sớm, hạt phấn của chính hoa đó sẽ thụ phấn cho nhụy và phép lai không còn đúng. Cắt nhị rồi lấy phấn của cây làm bố rắc lên nhụy thì chắc chắn hạt tạo ra là hạt lai.
# lt | Luyện tập tổng hợp | Trung bình | 30
? Ở cà chua, allele R quy định quả đỏ trội hoàn toàn so với allele r quy định quả vàng. Cây quả đỏ không thuần chủng có kiểu gene là
= Rr
- RR
- rr
- R
> Không thuần chủng nghĩa là dị hợp.
? Cơ thể có kiểu gene Aa khi giảm phân bình thường cho các loại giao tử là
= A và a
- chỉ A
- chỉ a
- Aa
> Mỗi giao tử chỉ mang một allele của gene.
? Cơ thể có kiểu gene AABb có bao nhiêu cặp gene dị hợp?
= 1
- 2
- 0
- 4
> Chỉ có cặp Bb dị hợp, cặp AA đồng hợp.
? Nhóm nào sau đây gồm toàn kiểu gene đồng hợp?
= AABB, aabb, AAbb
- AABB, AaBB, aabb
- AaBb, Aabb, aaBb
- aabb, AaBB, AAbb
> Mọi cặp gene trong kiểu gene đều gồm hai allele giống nhau.
? Hai chị em sinh đôi cùng trứng, một người tập thể thao thường xuyên nên cơ bắp phát triển hơn. Điều này cho thấy
= kiểu hình chịu ảnh hưởng của cả kiểu gene và môi trường
- kiểu gene của hai chị em khác nhau hoàn toàn
- kiểu hình không liên quan gì đến kiểu gene
- việc tập luyện đã làm thay đổi toàn bộ kiểu gene
> Sinh đôi cùng trứng có cùng kiểu gene nhưng môi trường sống khác nhau.
? Nhân tố di truyền mà Mendel nói đến, ngày nay gọi là
= gene
- protein
- tế bào
- enzyme
> Gene là đoạn DNA mang thông tin quy định một sản phẩm nhất định.
? Trong phép lai `♀ hoa tím × ♂ hoa trắng`, cây hoa trắng có vai trò
= cho hạt phấn
- cho noãn
- tạo quả và hạt
- vừa cho phấn vừa cho noãn
> ♂ là cây làm bố, cung cấp hạt phấn.
? Để biết một giống đậu có thuần chủng về màu hoa không, Mendel thường
= cho cây tự thụ phấn rồi quan sát màu hoa ở đời con
- quan sát kĩ màu hoa của chính cây đó dưới nắng
- đếm số cánh hoa trên từng bông của cây đó
- ngâm hạt vào nước rồi xem hạt nổi hay chìm
> Con đồng tính giống bố mẹ qua nhiều thế hệ thì cây thuần chủng.
? Hiện tượng nào sau đây <b>không</b> liên quan tới di truyền?
= Người bị sẹo do ngã, con không có sẹo đó
- Bố mẹ da trắng, con da trắng
- Lợn con có lông đen giống lợn mẹ
- Cây con mọc từ hạt có lá giống cây mẹ
> Vết sẹo do tác động bên ngoài, không làm thay đổi gene nên không di truyền.
? Số kiểu gene có thể có của một gene có hai allele A và a là
= 3
- 2
- 4
- 1
> AA, Aa, aa.
? Một cây có kiểu gene AaBB. Các loại giao tử cây đó tạo ra là
= AB và aB
- Aa và BB
- AB và ab
- A, a và B
> Mỗi giao tử nhận một allele của mỗi gene.
? Di truyền học hiện nay có ứng dụng nào sau đây?
= Xác định huyết thống bằng xét nghiệm DNA
- Dự báo thời tiết hằng ngày
- Chế tạo vật liệu siêu dẫn
- Đo khoảng cách giữa các hành tinh
> Ngoài ra còn chọn giống, chẩn đoán bệnh di truyền, pháp y…
?ds Ở chuột, allele B quy định lông đen trội hoàn toàn so với allele b quy định lông trắng.
+ Chuột lông trắng có kiểu gene bb. > Lông trắng là tính trạng lặn.
- Chuột lông đen chỉ có một kiểu gene là BB. > Có thể là BB hoặc Bb.
+ Chuột Bb tạo ra hai loại giao tử B và b. > Mỗi loại chiếm một nửa.
- Hai chuột lông đen không bao giờ sinh ra chuột lông trắng. > Nếu cả hai là Bb thì có thể sinh chuột bb lông trắng.
?ds Bạn Lan lập bảng quan sát: bố tóc xoăn, mẹ tóc thẳng, Lan tóc xoăn, em trai tóc thẳng.
+ Lan giống bố về tính trạng dạng tóc. > Cả hai đều tóc xoăn.
+ Hai chị em khác nhau về dạng tóc là biểu hiện của biến dị. > Con cùng bố mẹ nhưng khác nhau.
- Dạng tóc không phải là tính trạng. > Dạng tóc là một đặc điểm hình thái.
- Nếu Lan uốn tóc thẳng thì con của Lan chắc chắn có tóc thẳng. > Uốn tóc không làm thay đổi gene.
?so Một gene có 2 allele, gene khác cũng có 2 allele, hai gene độc lập. Có tối đa bao nhiêu kiểu gene về cả hai gene? | 9 | kiểu gene
> Mỗi gene có 3 kiểu gene, tổ hợp 3 · 3 = 9.
?so Cơ thể có kiểu gene AaBb (các gene phân li độc lập) tạo ra tối đa bao nhiêu loại giao tử? | 4 | loại
> Gồm AB, Ab, aB, ab, tức 4 loại.
?so Mendel thu được 705 cây hoa tím và 224 cây hoa trắng ở `F2`. Tính tỉ số hoa tím : hoa trắng, làm tròn đến hàng phần trăm. | 3.15 | 
> 705 : 224 ≈ 3,15, gần bằng 3 : 1.
?tl Cho các thuật ngữ: tính trạng trội, tính trạng lặn, thể đồng hợp, thể dị hợp. Nêu khái niệm và ví dụ.
> Tính trạng trội: biểu hiện ở `F1` khi lai hai bố mẹ thuần chủng khác nhau về một cặp tính trạng tương phản, ví dụ hoa tím.<br>Tính trạng lặn: không biểu hiện ở `F1`, đến `F2` mới xuất hiện, ví dụ hoa trắng.<br>Thể đồng hợp: hai allele của một gene giống nhau: AA, aa.<br>Thể dị hợp: hai allele khác nhau: Aa.
?tl Vì sao nói di truyền và biến dị vừa trái ngược nhau vừa gắn liền với nhau?
> Di truyền làm con giống bố mẹ, biến dị làm con khác bố mẹ và khác nhau nên chúng trái ngược. Nhưng cả hai cùng diễn ra trong quá trình sinh sản: con nhận gene từ bố mẹ nên giống, nhưng các gene tổ hợp lại theo cách mới nên có nét khác. Nhờ vậy loài vừa ổn định vừa đa dạng.
# nc | Bài tập vận dụng | Nâng cao | 25
? Bố mẹ đều có hai mí, sinh con một mí. Biết một gene có hai allele quy định tính trạng này. Kết luận nào đúng?
= Hai mí là trội, bố mẹ đều dị hợp
- Một mí là trội, bố mẹ đều đồng hợp
- Hai mí là lặn, bố mẹ đều dị hợp
- Một mí là lặn, bố mẹ đều đồng hợp
> Con có tính trạng khác cả bố lẫn mẹ nên tính trạng đó là lặn (aa). Con nhận a từ cả bố và mẹ nên bố mẹ đều Aa.
? Cây hoa tím X tự thụ phấn cho đời con toàn hoa tím. Cây hoa tím Y tự thụ phấn cho cả hoa tím và hoa trắng. Kiểu gene của X và Y là
= X: AA; Y: Aa
- X: Aa; Y: AA
- X: AA; Y: aa
- X: aa; Y: Aa
> X thuần chủng nên con không phân li; Y dị hợp nên con phân li.
? Một gene có 3 allele khác nhau thì số kiểu gene đồng hợp và dị hợp lần lượt là
= 3 và 3
- 3 và 6
- 6 và 3
- 1 và 2
> Đồng hợp: `A1A1, A2A2, A3A3`. Dị hợp: `A1A2, A1A3, A2A3`.
? Cây hoa cẩm tú cầu cùng một giống, trồng ở đất chua cho hoa xanh, đất kiềm cho hoa hồng. Kết luận phù hợp là
= màu hoa phụ thuộc cả vào độ pH của đất
- đất chua làm cây biến thành loài khác
- màu hoa không do gene quy định
- hai cây này có kiểu gene khác nhau
> Cùng kiểu gene nhưng môi trường khác nhau tạo ra kiểu hình khác nhau.
?ds Cho cây đậu thân cao (Dd) tự thụ phấn. D quy định thân cao, trội hoàn toàn so với d quy định thân thấp.
+ Cây này tạo ra hai loại giao tử với tỉ lệ bằng nhau. > 1/2 D và 1/2 d.
+ Đời con có thể xuất hiện cây thân thấp. > Khi hai giao tử d kết hợp tạo dd.
- Đời con chỉ có hai kiểu gene. > Có ba kiểu gene: DD, Dd, dd.
- Mọi cây thân cao ở đời con đều thuần chủng. > Cây Dd thân cao nhưng không thuần chủng.
?so Cơ thể có kiểu gene AaBbDD (các gene phân li độc lập) tạo ra bao nhiêu loại giao tử? | 4 | loại
> Hai cặp gene dị hợp nên số loại giao tử là 2 · 2 = 4.
?tl Nếu Mendel chọn một loài cây giao phấn tự do, thời gian sinh trưởng 5 năm, mỗi lần chỉ cho vài hạt thì nghiên cứu sẽ gặp khó khăn gì?
> Giao phấn tự do nên khó tạo dòng thuần và khó kiểm soát bố mẹ của hạt lai. Thời gian sinh trưởng dài nên mất nhiều chục năm mới theo dõi được vài thế hệ. Số hạt ít làm số liệu thống kê không đáng tin cậy, khó nhận ra tỉ lệ 3 : 1.
?tl Một bạn cho rằng “Tính trạng trội là tính trạng tốt và phổ biến hơn tính trạng lặn”. Em hãy nhận xét.
> Không đúng. Trội hay lặn chỉ nói về cách biểu hiện khi hai allele cùng có mặt trong cơ thể dị hợp, không nói tính trạng tốt hay xấu. Ví dụ tật thừa ngón tay ở người là trội nhưng hiếm gặp; nhóm máu O là lặn nhưng rất phổ biến.
""")
