from sinh12 import bai
B = bai(3, "Điều hoà biểu hiện gene", "🎚️", """
🧪 | Thí nghiệm của Monod và Jacob | Phát hiện operon lac ở E. coli
🎚️ | Cơ chế operon lac | Có và không có lactose
💡 | Ý nghĩa | Tiết kiệm, biệt hoá tế bào
🌾 | Ứng dụng | Y dược, trồng trọt, chăn nuôi
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Thí nghiệm phát hiện operon lac
: a) Monod và Jacob nuôi vi khuẩn [[E. coli|nấm men|HIV]] trong môi trường không có và có đường [[lactose|cellulose|tinh bột]] rồi đo lượng enzyme.
: b) Khi thêm lactose, lượng của ba enzyme tăng mạnh và [[đồng thời|lần lượt từng ngày|không thay đổi]].
: c) Các nhà khoa học suy ra ba gene quy định ba enzyme nằm [[liền nhau và được điều hoà chung|ở ba tế bào khác nhau|trên ba NST khác nhau]].
@ Hoạt động 2. Cấu trúc operon lac
% Promoter (P) | Operator (O) | lacZ, lacY, lacA | Gene điều hoà lacI
* Nơi RNA polymerase liên kết, khởi đầu phiên mã :: Promoter (P)
* Nơi protein ức chế liên kết :: Operator (O)
* Quy định các enzyme chuyển hoá lactose :: lacZ, lacY, lacA
* Quy định protein ức chế, nằm ngoài operon :: Gene điều hoà lacI
@ Hoạt động 3. Khi môi trường không có lactose
Quan sát hình.{{H.operon(0)}}
: a) Gene lacI [[vẫn được phiên mã|không được phiên mã]], tạo protein [[ức chế|kích thích|vận chuyển]].
: b) Protein ức chế gắn vào [[operator|promoter|lacZ]], ngăn RNA polymerase phiên mã.
: c) Kết quả: các gene cấu trúc [[không được phiên mã|được phiên mã mạnh]].
@ Hoạt động 4. Khi môi trường có lactose
Quan sát hình.{{H.operon(1)}}
: a) Một số phân tử lactose chuyển thành [[allolactose|glucose|glycogen]], chất này gắn với protein ức chế.
: b) Protein ức chế bị [[thay đổi cấu hình không gian|phân cắt thành amino acid|chuyển thành enzyme]] nên không gắn được vào operator.
: c) RNA polymerase phiên mã tạo mRNA rồi dịch mã ra các enzyme [[phân giải lactose|tổng hợp DNA|phân giải protein]].
! điều hoà biểu hiện gene là điều hoà lượng sản phẩm của gene được tạo ra. Ở operon lac, lactose đóng vai trò chất cảm ứng; khi lactose hết, operon ngừng hoạt động.
@ Hoạt động 5. Ý nghĩa và ứng dụng
: a) Nhờ điều hoà biểu hiện gene, tế bào chỉ tổng hợp sản phẩm [[khi cần và với lượng cần thiết|liên tục với lượng tối đa|một lần trong đời]].
: b) Ở sinh vật đa bào, các tế bào có cùng hệ gene nhưng khác nhau về cấu tạo, chức năng do [[biểu hiện các gene khác nhau|mất bớt gene|có số NST khác nhau]].
: c) Thuốc tamoxifen dùng trong điều trị [[ung thư vú|sốt rét|cận thị]] vì ngăn gene liên quan hoạt động quá mức.
@@ II. Luyện tập
@ Bài 1. Có lactose hay không?
% Chỉ khi không có lactose | Chỉ khi có lactose | Cả hai trường hợp
* Gene điều hoà lacI tạo protein ức chế :: Cả hai trường hợp
* Protein ức chế gắn vào operator :: Chỉ khi không có lactose
* Allolactose làm protein ức chế bất hoạt :: Chỉ khi có lactose
* RNA polymerase phiên mã lacZ, lacY, lacA :: Chỉ khi có lactose
@ Bài 2. Hỏng ở đâu?
: a) Vùng operator đột biến, protein ức chế không gắn được: các gene cấu trúc phiên mã [[liên tục, kể cả không có lactose|không bao giờ|chỉ khi có lactose]].
: b) Promoter của operon đột biến, RNA polymerase không gắn được: các gene cấu trúc [[không phiên mã được, kể cả có lactose|luôn phiên mã|phiên mã khi có lactose]].
: c) Gene lacI hỏng, không tạo được protein ức chế: operon [[luôn hoạt động|luôn bị ức chế|chỉ hoạt động khi có lactose]].
@w Bài 3. Lợi ích của việc gom gene thành operon
Nêu ý nghĩa của việc điều hoà đồng thời nhiều gene cùng lúc kiểu operon lac.
> Các enzyme cùng tham gia một con đường chuyển hoá được tạo ra cùng lúc, với lượng phù hợp khi có cơ chất; chỉ cần một vùng điều hoà nên đáp ứng nhanh với thay đổi của môi trường, tiết kiệm nguyên liệu và năng lượng.
@@ III. Vận dụng
@w Bài 4. Nông nghiệp
Sưu tầm hai ví dụ ứng dụng điều hoà biểu hiện gene trong trồng trọt và chăn nuôi.
> Trồng trọt: điều chỉnh thời gian chiếu sáng, chất điều hoà sinh trưởng để hoa cúc, thanh long ra hoa trái vụ; dùng ethylene kích thích gene làm chín quả. Chăn nuôi: cho cá rô phi bột ăn hormone để tạo đàn phần lớn là cá đực lớn nhanh; dùng hormone gây động dục đồng loạt ở lợn nái.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Điều hoà biểu hiện gene là điều hoà
= lượng sản phẩm của gene được tạo ra
- số lượng gene có trong tế bào
- trình tự nucleotide của gene
- vị trí của gene trên nhiễm sắc thể
> Tế bào điều chỉnh gene nào, lúc nào, tạo bao nhiêu sản phẩm.
? Hai nhà khoa học phát hiện operon lac ở E. coli là
= Monod và Jacob
- Watson và Crick
- Meselson và Stahl
- Mendel và Morgan
> Công trình mang lại giải Nobel năm 1965.
? Trong operon lac, protein ức chế liên kết với
= operator (O)
- promoter (P)
- gene lacZ
- gene lacA
> Khi gắn vào O, nó cản RNA polymerase phiên mã.
? RNA polymerase liên kết với vùng nào của operon lac để khởi đầu phiên mã?
= Promoter
- Operator
- Gene lacY
- Gene lacI
> Promoter nằm trước operator.
? Gene điều hoà lacI có chức năng
= quy định protein ức chế
- quy định enzyme phân giải lactose
- là nơi RNA polymerase gắn để phiên mã lacZ
- là nơi protein ức chế liên kết
> lacI nằm ngoài operon, có promoter riêng.
? Các gene cấu trúc của operon lac là
= lacZ, lacY, lacA
- lacI, lacP, lacO
- lacI, lacZ, lacO
- lacP, lacO, lacZ
> Quy định β-galactosidase, permease, transacetylase.
? Thành phần nào không thuộc operon lac?
= Gene điều hoà lacI
- Vùng promoter
- Vùng operator
- Gene lacZ
> Operon gồm P, O và các gene cấu trúc.
? Khi môi trường không có lactose, protein ức chế
= gắn vào operator, ngăn phiên mã
- gắn vào promoter, tăng phiên mã
- bị bất hoạt bởi allolactose
- không được tổng hợp
> Các gene cấu trúc không tạo sản phẩm.
? Khi môi trường có lactose, chất trực tiếp gắn làm bất hoạt protein ức chế là
= allolactose
- glucose
- galactose
- ATP
> Allolactose là chất được chuyển hoá từ lactose.
? Enzyme β-galactosidase do gene lacZ quy định có vai trò
= phân giải lactose
- tổng hợp lactose
- tổng hợp protein ức chế
- phiên mã gene lacY
> Cắt lactose thành glucose và galactose.
? Gene lacI của E. coli được phiên mã
= cả khi có và không có lactose
- chỉ khi môi trường có lactose
- chỉ khi môi trường không có lactose
- chỉ khi tế bào phân chia
> Protein ức chế luôn được tạo ra với lượng nhỏ.
? Khi lactose trong môi trường bị phân giải hết thì
= protein ức chế lại gắn vào operator
- operon tiếp tục phiên mã mãi
- gene lacI bị phân huỷ
- promoter bị cắt khỏi operon
> Operon trở về trạng thái đóng.
? Tế bào gan và tế bào thần kinh của một người khác nhau vì
= có các gene được biểu hiện khác nhau
- có trình tự DNA khác nhau hoàn toàn
- có số lượng nhiễm sắc thể khác nhau
- có mã di truyền khác nhau
> Điều hoà biểu hiện gene dẫn đến biệt hoá tế bào.
? Rối loạn điều hoà biểu hiện gene, làm gene kích thích phân bào hoạt động quá mức, có thể gây
= ung thư
- cận thị
- gãy xương
- còi xương do thiếu vitamin D
> Tế bào phân chia không kiểm soát.
? Tamoxifen là thuốc ứng dụng hiểu biết về điều hoà biểu hiện gene để điều trị
= ung thư vú
- bệnh sốt rét
- bệnh tiểu đường
- bệnh cúm mùa
> Thuốc cạnh tranh gắn với thụ thể estrogen, giảm hoạt động của gene kích thích tế bào u phân chia.
?ds Xét operon lac khi môi trường không có lactose.
+ Gene lacI được phiên mã và dịch mã. > Tạo protein ức chế.
+ Protein ức chế có cấu hình gắn được vào operator. > Vì không có allolactose.
- RNA polymerase bị phân huỷ. > Chỉ bị cản không phiên mã được.
- Tế bào tổng hợp nhiều β-galactosidase. > Các gene cấu trúc không hoạt động.
?ds Xét operon lac khi môi trường có lactose.
+ Protein ức chế bị biến đổi cấu hình. > Do allolactose gắn vào.
+ lacZ, lacY, lacA được phiên mã thành một mRNA chung. > Chung một promoter.
- Lactose gắn vào operator thay cho protein ức chế. > Allolactose gắn vào protein ức chế.
- Gene lacI ngừng hoạt động. > lacI vẫn được phiên mã.
?ds Xét ý nghĩa của điều hoà biểu hiện gene.
+ Giúp tế bào tiết kiệm nguyên liệu, năng lượng. > Chỉ tổng hợp khi cần.
+ Giúp các tế bào của phôi biệt hoá thành nhiều loại mô. > Bật, tắt các gene khác nhau.
- Làm thay đổi trình tự nucleotide của gene. > Trình tự gene không đổi.
- Chỉ có ở vi khuẩn. > Có ở mọi sinh vật.
?tl Mô tả cấu trúc operon lac và chức năng từng thành phần.
> Operon lac gồm: promoter (P) là nơi RNA polymerase liên kết; operator (O) là nơi protein ức chế liên kết; nhóm gene cấu trúc lacZ, lacY, lacA quy định các enzyme chuyển hoá lactose.<br>Gene điều hoà lacI nằm ngoài operon, quy định protein ức chế.
?tl Giải thích cơ chế hoạt động của operon lac khi không có và khi có lactose.
> Không có lactose: protein ức chế do lacI tạo ra gắn vào operator, RNA polymerase không phiên mã được, không tạo enzyme.<br>Có lactose: allolactose gắn làm protein ức chế đổi cấu hình, không gắn được vào operator; RNA polymerase phiên mã lacZ, lacY, lacA; mRNA được dịch mã thành các enzyme phân giải lactose. Khi hết lactose, protein ức chế hoạt động trở lại.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Ở một chủng E. coli, operon lac hoạt động ngay cả khi không có lactose. Nguyên nhân có thể là
= gene lacI đột biến, không tạo được protein ức chế
- promoter của operon bị mất hoàn toàn
- gene lacZ đột biến, tạo enzyme mất hoạt tính
- môi trường thiếu amino acid để dịch mã
> Cũng có thể do operator đột biến nên protein ức chế không gắn được.
? Chủng E. coli bị mất promoter của operon lac. Khi có lactose thì
= không tạo được enzyme phân giải lactose
- tạo enzyme nhiều hơn bình thường
- tạo enzyme như chủng bình thường
- protein ức chế không được tạo ra
> RNA polymerase không có chỗ gắn.
? Trong thí nghiệm của Monod và Jacob, dùng amino acid đánh dấu phóng xạ nhằm
= phát hiện enzyme mới được tổng hợp sau khi thêm lactose
- làm vi khuẩn sinh trưởng nhanh hơn
- gây đột biến gene lacI
- phân giải lactose trong môi trường
> Enzyme mới chứa amino acid đánh dấu nên chứng tỏ được tổng hợp mới, không phải có sẵn.
? E. coli ngừng tổng hợp các enzyme tạo tryptophan khi môi trường có sẵn nhiều tryptophan. Ý nghĩa của hiện tượng này là
= tránh lãng phí năng lượng, nguyên liệu
- giúp vi khuẩn tạo nhiều tryptophan hơn
- làm tăng số gene trong tế bào
- làm vi khuẩn ngừng phân chia
> Chất đã có sẵn thì không cần tổng hợp.
? Khi nuôi E. coli có lactose, lượng mRNA của operon lac thay đổi theo trình tự
= thấp → tăng → giảm khi lactose cạn
- cao → giảm → tăng khi lactose cạn
- thấp → tăng → tiếp tục tăng khi lactose cạn
- không đổi trong suốt quá trình
> Operon được cảm ứng rồi lại bị ức chế.
? Gene tạo hemoglobin có trong mọi tế bào có nhân của người nhưng chỉ biểu hiện ở tế bào tiền thân hồng cầu. Đây là ví dụ về
= điều hoà biểu hiện gene đặc trưng cho loại tế bào
- đột biến gene xảy ra trong quá trình phát triển
- mất gene khi tế bào biệt hoá
- khác nhau về mã di truyền giữa các mô
> Ở tế bào khác, gene này ở trạng thái không hoạt động.
? Người ta bổ sung hormone sinh dục đực vào thức ăn cá rô phi bột để
= tác động đến biểu hiện gene, tạo phần lớn cá đực
- làm thay đổi trình tự DNA của cá bột
- làm cá cái đẻ nhiều trứng hơn
- tăng số lượng nhiễm sắc thể của cá
> Cá rô phi đực lớn nhanh hơn cá cái.
? Permease do lacY quy định giúp đưa lactose qua màng. Nếu lacY mất chức năng thì khi có lactose
= tế bào khó lấy lactose, sinh trưởng kém
- operon mất luôn cả promoter và operator
- protein ức chế không được tạo ra nữa
- β-galactosidase tự khuếch tán ra môi trường
> Lactose không vào được tế bào với lượng đủ.
? Điểm giống nhau giữa việc mất gene lacI và việc hỏng vùng operator là
= các gene cấu trúc được phiên mã thường xuyên
- các gene cấu trúc không bao giờ phiên mã
- tế bào không tạo được protein ức chế
- RNA polymerase không gắn được vào promoter
> Khi hỏng operator, protein ức chế vẫn được tạo nhưng không gắn được.
?ds Ba chủng E. coli được nuôi trong hai môi trường, đo β-galactosidase (đơn vị quy ước).{{bang("Chủng|Không lactose|Có lactose;;1|2|100;;2|98|100;;3|0|0")}}
+ Chủng 1 có operon hoạt động bình thường. > Chỉ tạo nhiều enzyme khi có lactose.
+ Chủng 2 có thể hỏng gene lacI hoặc operator. > Tạo enzyme cả khi không có lactose.
- Chủng 3 chắc chắn hỏng operator. > Hỏng operator thì tạo enzyme liên tục; chủng 3 có thể hỏng promoter hoặc lacZ.
- Chủng 2 là chủng tiết kiệm năng lượng nhất. > Tạo enzyme cả khi không cần.
?ds Theo dõi E. coli: phút 0 chưa có lactose; phút 10 thêm lactose; phút 40 lactose cạn.
+ Trước phút 10, các gene lacZ, lacY, lacA hầu như không phiên mã. > Bị ức chế.
+ Từ phút 10 đến phút 40, lượng ba enzyme cùng tăng. > Điều hoà chung.
- Sau phút 40, enzyme biến mất ngay lập tức. > Enzyme giảm dần do bị phân huỷ, pha loãng.
- Gene lacI chỉ hoạt động từ phút 40. > Hoạt động suốt quá trình.
?so Một operon có 3 gene cấu trúc được phiên mã 10 lần, mỗi mRNA được 8 ribosome dịch mã trọn vẹn cả ba gene. Tổng số chuỗi polypeptide được tạo ra là bao nhiêu? | 240 | chuỗi
> 10 · 8 · 3 = 240.
?so Cho các thành phần: promoter, operator, lacI, lacZ, lacY, lacA. Có bao nhiêu thành phần thuộc operon lac? | 5 | thành phần
> Trừ lacI, còn 5 thành phần.
?so Cho các đột biến: hỏng lacI; hỏng operator; hỏng promoter của operon; hỏng lacZ. Có bao nhiêu trường hợp làm các gene cấu trúc được phiên mã cả khi không có lactose? | 2 | trường hợp
> Hỏng lacI (không có protein ức chế bình thường) và hỏng operator: 2 trường hợp.
?tl Tại sao khi môi trường có lactose thì protein ức chế lại không liên kết được với operator?
> Một phần lactose chuyển thành allolactose, gắn vào protein ức chế làm thay đổi cấu hình không gian của nó. Vùng gắn DNA không còn khớp với trình tự operator nên protein ức chế rời khỏi hoặc không gắn được vào operator.
?tl Môi trường nuôi E. coli không có lactose nhưng operon lac vẫn hoạt động. Nêu các khả năng có thể và cách kiểm tra.
> Khả năng 1: gene lacI đột biến nên không có protein ức chế hoặc protein ức chế mất khả năng gắn operator. Khả năng 2: operator đột biến nên protein ức chế không nhận ra. Khả năng 3: promoter của lacI hỏng nên không tạo protein ức chế. Khả năng 4: môi trường có chất khác giống allolactose.<br>Kiểm tra: giải trình tự lacI, operator; đưa thêm gene lacI bình thường trên plasmid: nếu operon bị ức chế trở lại thì lỗi ở lacI, nếu không thì lỗi ở operator.
# nc | Bài tập vận dụng | Nâng cao | 30
? Một chủng có protein ức chế đột biến không gắn được allolactose nhưng vẫn gắn được vào operator. Khi có lactose, operon lac
= không hoạt động
- hoạt động bình thường
- hoạt động mạnh hơn bình thường
- hoạt động cả khi không có lactose
> Protein ức chế luôn gắn vào operator vì không bị bất hoạt.
? Người ta gắn gene quy định protein phát sáng vào sau promoter và operator của operon lac trong E. coli. Vi khuẩn phát sáng khi
= môi trường có lactose
- môi trường không có lactose
- gene lacI hoạt động mạnh hơn bình thường
- protein ức chế gắn vào operator
> Gene được điều khiển bởi vùng P–O của operon lac; đây là nguyên lí tạo cảm biến sinh học.
? Chủng E. coli bị hỏng operator được nhận thêm plasmid mang một bản sao lacI bình thường. Khi không có lactose, các gene cấu trúc trên NST
= vẫn được phiên mã
- bị ức chế trở lại
- bị cắt khỏi NST
- chỉ phiên mã lacA
> Có thêm protein ức chế cũng không có chỗ gắn.
?ds Streptococcus pneumoniae khi gặp môi trường bất lợi biểu hiện các gene giúp tế bào lấy DNA từ môi trường ngoài.
+ Đây là ví dụ về điều hoà biểu hiện gene theo tín hiệu môi trường. > Gene chỉ bật khi cần.
+ Nhận DNA lạ có thể giúp vi khuẩn có thêm gene có lợi. > Như gene kháng kháng sinh.
- Các gene này mới được sinh ra do môi trường bất lợi. > Gene đã có sẵn, chỉ được hoạt hoá.
- Biểu hiện liên tục các gene này luôn có lợi hơn. > Tốn năng lượng, có thể nhận DNA có hại.
?so Mỗi phân tử β-galactosidase cần khoảng 4 000 ATP để tổng hợp. Một tế bào hỏng lacI tạo thừa 3 000 phân tử mỗi thế hệ khi không có lactose. Số ATP lãng phí là bao nhiêu triệu? | 12 | triệu ATP
> 4 000 · 3 000 = 12 000 000, tức 12 triệu.
?tl Vì sao hiểu biết về điều hoà biểu hiện gene giúp tìm thuốc chữa ung thư?
> Nhiều loại ung thư phát sinh do gene kích thích phân bào hoạt động quá mức hoặc gene ức chế khối u bị tắt. Khi biết yếu tố bật, tắt các gene này (thụ thể, protein điều hoà), có thể thiết kế chất gắn vào để ngăn gene kích thích hoạt động hoặc khôi phục gene ức chế khối u. Ví dụ tamoxifen cạnh tranh với estrogen tại thụ thể ở tế bào ung thư vú.
?tl Thiết kế thí nghiệm chứng minh lactose làm tăng tổng hợp enzyme β-galactosidase ở E. coli.
> Chuẩn bị hai bình nuôi cùng chủng E. coli, cùng mật độ, nhiệt độ; bình 1 chỉ có glycerol, bình 2 có glycerol và lactose. Lấy mẫu sau mỗi 10 phút, phá tế bào, thêm cơ chất tạo màu khi bị β-galactosidase phân giải, đo độ đậm màu. Nếu bình 2 đậm dần còn bình 1 gần như không đổi thì lactose đã cảm ứng tổng hợp enzyme. Lặp lại ít nhất 3 lần.
""")
