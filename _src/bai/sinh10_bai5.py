from thpt import bai
B = bai("sinh10", 5, "Các phân tử sinh học", "🍚", """
🍚 | Carbohydrate | Đường đơn, đường đôi, đường đa
🥑 | Lipid | Dầu mỡ, phospholipid, steroid
🥩 | Protein | Amino acid, bốn bậc cấu trúc
🧬 | Nucleic acid | DNA, RNA và cách tính nucleotide
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Bốn nhóm phân tử sinh học
% Carbohydrate | Lipid | Protein | Nucleic acid
* Đơn phân là đường đơn như glucose :: Carbohydrate
* Kị nước, không có cấu trúc đa phân :: Lipid
* Đơn phân là amino acid :: Protein
* Đơn phân là nucleotide :: Nucleic acid
! carbohydrate (đường đa), protein, nucleic acid có cấu trúc đa phân (polymer).
@ Hoạt động 2. Các loại carbohydrate
% Đường đơn | Đường đôi | Đường đa
* Glucose, fructose, galactose :: Đường đơn
* Saccharose (sucrose), lactose, maltose :: Đường đôi
* Tinh bột, glycogen, cellulose, chitin :: Đường đa
: a) Đường đa dự trữ năng lượng ở thực vật là [[tinh bột|glycogen|cellulose]], ở động vật là [[glycogen|tinh bột|chitin]].
: b) Đường đa cấu tạo thành tế bào thực vật là [[cellulose|tinh bột|glycogen]], thành tế bào nấm là [[chitin|cellulose|tinh bột]].
@ Hoạt động 3. Nguồn thực phẩm
% Nhiều carbohydrate | Nhiều lipid | Nhiều protein
* Gạo, khoai, mía :: Nhiều carbohydrate
* Dầu thực vật, mỡ, bơ, hạt lạc :: Nhiều lipid
* Thịt nạc, cá, trứng, đậu :: Nhiều protein
@ Hoạt động 4. Các loại lipid
% Dầu, mỡ | Phospholipid | Steroid
* 1 glycerol liên kết với 3 acid béo, dự trữ năng lượng :: Dầu, mỡ
* 1 glycerol, 2 acid béo và 1 nhóm phosphate, cấu tạo màng tế bào :: Phospholipid
* Cholesterol, estrogen, testosterone :: Steroid
! phospholipid có một đầu ưa nước và hai đuôi kị nước nên gọi là phân tử lưỡng cực.
@ Hoạt động 5. Bốn bậc cấu trúc của protein
% Bậc 1 | Bậc 2 | Bậc 3 | Bậc 4
* Trình tự các amino acid trong chuỗi polypeptide :: Bậc 1
* Chuỗi polypeptide cuộn xoắn hoặc gấp nếp :: Bậc 2
* Chuỗi cuộn gập tạo cấu trúc không gian ba chiều đặc trưng :: Bậc 3
* Hai hay nhiều chuỗi polypeptide liên kết với nhau :: Bậc 4
! nhiệt độ cao, pH không phù hợp làm protein mất cấu trúc không gian (biến tính) và mất chức năng.
@ Hoạt động 6. DNA và RNA
% DNA | RNA
* Đường deoxyribose; base A, T, G, C :: DNA
* Đường ribose; base A, U, G, C :: RNA
* Thường gồm hai mạch polynucleotide ngược chiều :: DNA
* Thường gồm một mạch polynucleotide :: RNA
: Trong DNA mạch kép: A liên kết với T bằng [[2|3|1]] liên kết hydrogen, G liên kết với C bằng [[3|2|1]] liên kết hydrogen.
@@ II. Luyện tập
@ Bài 1. Chức năng của protein
% Xúc tác | Vận chuyển | Bảo vệ | Cấu trúc | Vận động
* Enzyme amylase phân giải tinh bột :: Xúc tác
* Hemoglobin mang oxygen :: Vận chuyển
* Kháng thể chống vi khuẩn :: Bảo vệ
* Keratin tạo tóc, móng :: Cấu trúc
* Actin và myosin giúp co cơ :: Vận động
@ Bài 2. Hoàn thành mạch bổ sung
{{dna("ATGCA", "?????", ("Mạch 1", "Mạch 2"))}}
: a) Mạch 2 là [[T A C G T|A T G C A|U A C G U]].
: b) Đoạn DNA này có [[12|10|15]] liên kết hydrogen.
: c) Tổng số nucleotide của đoạn là [[10|5|20]].
@w Bài 3. Vì sao trâu bò và người cùng ăn rau nhưng chỉ trâu bò lấy được nhiều năng lượng từ cellulose?
Trả lời ngắn gọn.
> Người không có enzyme phân giải liên kết trong cellulose. Trâu bò có vi sinh vật cộng sinh trong dạ cỏ tiết cellulase, phân giải cellulose thành đường. Với người, cellulose là chất xơ giúp nhu động ruột tốt hơn.
@@ III. Vận dụng
@w Bài 4. Giải thích hiện tượng
Giải thích: (a) lòng trắng trứng đông lại khi luộc; (b) dầu thực vật lỏng, mỡ lợn đặc ở nhiệt độ phòng.
> (a) Nhiệt độ cao phá vỡ liên kết yếu giữ cấu trúc không gian của albumin, protein biến tính, các chuỗi duỗi ra, phần kị nước lộ ra và kết dính nhau thành khối đông. (b) Dầu chứa nhiều acid béo không no, mạch gấp khúc nên xếp lỏng lẻo, nóng chảy ở nhiệt độ thấp; mỡ chứa nhiều acid béo no, mạch thẳng xếp sít nhau nên ở thể rắn.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 35
? Nhóm chất nào sau đây KHÔNG có cấu trúc đa phân?
= Lipid
- Protein
- Nucleic acid
- Đường đa
> Lipid không được tạo từ các đơn phân giống nhau lặp lại.
? Đơn phân của protein là
= amino acid
- nucleotide
- glucose
- acid béo
> Có 20 loại amino acid cấu tạo nên protein.
? Các đơn phân của tinh bột, glycogen, cellulose đều là
= glucose
- fructose
- galactose
- saccharose
> Chúng khác nhau ở kiểu liên kết và mức phân nhánh.
? Đường nào sau đây là đường đôi?
= Lactose
- Glucose
- Fructose
- Cellulose
> Lactose gồm galactose và glucose.
? Saccharose (đường mía) được tạo từ
= glucose và fructose
- glucose và galactose
- hai phân tử glucose
- hai phân tử fructose
> Liên kết với nhau bằng liên kết glycosidic.
? Phân tử dầu, mỡ gồm
= 1 glycerol và 3 acid béo
- 1 glycerol và 2 acid béo
- 3 glycerol và 1 acid béo
- 2 glycerol và 1 nhóm phosphate
> Gọi là triglyceride.
? Thành phần lipid chính của màng sinh chất là
= phospholipid
- dầu
- mỡ
- carotenoid
> Tính lưỡng cực giúp tạo lớp kép.
? Liên kết giữa các amino acid trong chuỗi polypeptide là liên kết
= peptide
- hydrogen
- glycosidic
- ion
> Hình thành giữa nhóm carboxyl và nhóm amino, loại một phân tử nước.
? Cấu trúc bậc 1 của protein là
= trình tự sắp xếp các amino acid
- chuỗi cuộn xoắn hoặc gấp nếp
- hình dạng không gian ba chiều
- nhiều chuỗi polypeptide kết hợp
> Cấu trúc bậc 1 quyết định các bậc cao hơn.
? Đường trong nucleotide của DNA là
= deoxyribose
- ribose
- glucose
- fructose
> RNA có đường ribose.
? Base nào có ở RNA mà không có ở DNA?
= Uracil
- Thymine
- Adenine
- Guanine
> Ở RNA, U thay cho T.
? Theo nguyên tắc bổ sung trong DNA,
= A liên kết với T, G liên kết với C
- A liên kết với G, T liên kết với C
- A liên kết với C, G liên kết với T
- A liên kết với U, G liên kết với C
> Nên A = T, G = C trong DNA mạch kép.
? Loại RNA làm khuôn để tổng hợp protein là
= mRNA
- tRNA
- rRNA
- DNA
> tRNA vận chuyển amino acid, rRNA cấu tạo ribosome.
? Hiện tượng protein mất cấu trúc không gian do nhiệt độ cao gọi là
= biến tính
- thủy phân
- lên men
- tái bản
> Protein biến tính mất chức năng sinh học.
? Vitamin nào sau đây tan trong dầu, mỡ?
= Vitamin A
- Vitamin C
- Vitamin B1
- Vitamin B12
> Các vitamin A, D, E, K tan trong dầu mỡ.
?ds Xét carbohydrate.
+ Glycogen là dạng dự trữ năng lượng ở gan và cơ của người. > Khi cần, glycogen được phân giải thành glucose.
- Cellulose là nguồn năng lượng chính cho người. > Người không tiêu hóa được cellulose.
+ Chitin có ở vỏ tôm, cua và thành tế bào nấm. > Là đường đa có chứa nitrogen.
- Glucose là đường có 5 nguyên tử carbon. > Glucose có 6 carbon.
?ds Xét lipid.
+ Lipid cung cấp nhiều năng lượng hơn carbohydrate khi cùng khối lượng. > Khoảng 9 kcal/g so với 4 kcal/g.
+ Cholesterol là thành phần của màng tế bào động vật. > Giúp ổn định độ linh hoạt của màng.
- Nên loại bỏ hoàn toàn chất béo khỏi khẩu phần. > Cần lượng vừa phải để hấp thụ vitamin, cấu tạo màng, hormone.
- Dầu thực vật tan tốt trong nước. > Lipid kị nước.
?ds Xét đoạn DNA.<br>{{dna("ATGCCA")}}
+ Đoạn này có 12 nucleotide. > 6 cặp.
- Đoạn này có 12 liên kết hydrogen. > 3 cặp A – T và 3 cặp G – C: 3 · 2 + 3 · 3 = 15.
+ Số nucleotide loại A bằng số nucleotide loại T. > Mỗi loại 3.
- Hai mạch có chiều giống nhau. > Hai mạch ngược chiều nhau.
?tl So sánh tinh bột, glycogen và cellulose về cấu tạo và chức năng.
> Giống: đều là đường đa, đơn phân glucose. Tinh bột: ít phân nhánh, dự trữ năng lượng ở thực vật. Glycogen: phân nhánh nhiều, dự trữ năng lượng ở động vật, nấm. Cellulose: mạch thẳng, xếp song song thành bó sợi bền, cấu tạo thành tế bào thực vật.
?tl Lập bảng so sánh DNA và RNA (đơn phân, số mạch, chức năng).
> DNA: nucleotide có đường deoxyribose, base A, T, G, C; thường hai mạch ngược chiều, xoắn kép; mang, bảo quản, truyền thông tin di truyền. RNA: đường ribose, base A, U, G, C; thường một mạch; mRNA làm khuôn dịch mã, tRNA vận chuyển amino acid, rRNA cấu tạo ribosome.
# lt | Luyện tập tổng hợp | Trung bình | 45
? Hai protein đều có 100 amino acid với thành phần giống hệt nhau nhưng chức năng khác nhau. Nguyên nhân là
= trình tự sắp xếp các amino acid khác nhau
- số lượng amino acid khác nhau
- một protein không có liên kết peptide
- một protein được cấu tạo từ nucleotide
> Trình tự khác dẫn đến cấu trúc không gian khác.
? Nhai kĩ cơm thấy vị ngọt vì
= amylase trong nước bọt biến tinh bột thành đường maltose
- protein trong cơm biến thành đường
- nước bọt có chứa sẵn đường glucose
- cellulose trong cơm bị phân giải
> Maltose có vị ngọt nhẹ.
? Chuỗi polypeptide gồm 50 amino acid được tạo thành đã giải phóng bao nhiêu phân tử nước?
= 49
- 50
- 51
- 100
> Có 49 liên kết peptide, mỗi liên kết loại 1 phân tử nước.
? Một phân tử DNA mạch kép có A chiếm 30%. Tỉ lệ của G là
= 20%
- 30%
- 40%
- 70%
> A + G = 50% nên G = 20%.
? Vì sao người ta dệt vải, làm giấy từ các vật liệu chứa cellulose?
= Cellulose có các phân tử xếp song song, liên kết thành bó sợi bền chắc
- Cellulose tan tốt trong nước nóng
- Cellulose dễ bị enzyme của người phân giải
- Cellulose có cấu trúc phân nhánh rất nhiều
> Các phân tử liên kết với nhau bằng nhiều liên kết hydrogen.
? Bệnh hồng cầu hình liềm do thay 1 amino acid trong chuỗi hemoglobin. Điều này chứng tỏ
= thay đổi cấu trúc bậc 1 có thể làm thay đổi hình dạng, chức năng protein
- cấu trúc bậc 1 không ảnh hưởng đến chức năng protein
- hemoglobin không có cấu trúc bậc 4
- mọi thay đổi amino acid đều gây chết
> Hemoglobin bất thường kết dính làm hồng cầu biến dạng.
? Hemoglobin gồm 4 chuỗi polypeptide. Bậc cấu trúc cao nhất của nó là
= bậc 4
- bậc 1
- bậc 2
- bậc 3
> Từ hai chuỗi trở lên mới có cấu trúc bậc 4.
? Ăn quá nhiều hải sản, nội tạng động vật làm tăng nguy cơ gout vì các thực phẩm này giàu
= nucleic acid (purine), khi phân giải tạo uric acid
- cellulose, khi phân giải tạo lactic acid
- tinh bột, khi phân giải tạo glucose
- vitamin C, khi phân giải tạo muối khoáng
> Uric acid kết tinh ở khớp gây đau.
? Người ăn chay nên kết hợp nhiều loại đậu, ngũ cốc để
= có đủ các loại amino acid không thay thế
- có đủ cholesterol cho cơ thể
- tránh hoàn toàn lipid
- giảm lượng nước trong cơ thể
> Mỗi loại thực vật thường thiếu một vài amino acid không thay thế.
? Một phân tử mRNA có 1 500 nucleotide thì không thể chứa
= thymine
- uracil
- adenine
- cytosine
> RNA có U thay cho T.
? Gấu Bắc Cực, hải cẩu có lớp mỡ dày dưới da vì mỡ giúp
= cách nhiệt và dự trữ năng lượng
- tăng khả năng hòa tan trong nước
- tổng hợp protein nhanh hơn
- hấp thụ ánh sáng mặt trời
> Mỡ dẫn nhiệt kém.
? Chất nào sau đây KHÔNG có bản chất là protein?
= Testosterone
- Insulin
- Kháng thể
- Amylase
> Testosterone là steroid (lipid).
?ds Một đoạn DNA mạch kép có 3 000 nucleotide, A = 900.
+ Số nucleotide loại G là 600. > G = 1 500 − 900 = 600.
+ Đoạn DNA có 3 600 liên kết hydrogen. > 2 · 900 + 3 · 600 = 3 600.
- Số nucleotide loại T là 600. > T = A = 900.
+ Tỉ lệ A : G là 3 : 2. > 900 : 600.
?ds Ba mẫu chất X, Y, Z: X chứa C, H, O tỉ lệ H : O = 2 : 1; Y chứa C, H, O, N, S; Z chứa C, H, O, N, P.
+ X có thể là tinh bột. > Carbohydrate có tỉ lệ H : O = 2 : 1.
+ Y có thể là protein. > Protein có N và thường có S.
+ Z có thể là nucleic acid. > Có N và P.
- Đun nóng Y không làm Y thay đổi cấu trúc. > Protein bị biến tính khi đun nóng.
?so Một gene có 1 200 cặp nucleotide, trong đó G = 480. Tính số nucleotide loại A. | 720 | nucleotide
> A + G = 1 200 nên A = 1 200 − 480 = 720.
?so Một đoạn DNA mạch kép có A = 400, G = 350. Tính số liên kết hydrogen. | 1850 | liên kết
> 2 · 400 + 3 · 350 = 1850.
?so Khẩu phần có 300 g carbohydrate, 60 g protein, 50 g lipid. Biết 1 g tương ứng cho 4, 4, 9 kcal. Tổng năng lượng là bao nhiêu kcal? | 1890 | kcal
> 300 · 4 + 60 · 4 + 50 · 9 = 1 200 + 240 + 450 = 1890.
? Yếu tố của DNA đặc trưng cho mỗi loài là
= số lượng, thành phần và trình tự sắp xếp các nucleotide
- loại đường trong nucleotide
- loại base có trong DNA
- kiểu liên kết giữa hai mạch
> Đường, bốn loại base và cách liên kết giống nhau ở mọi loài.
?tl Vì sao protein có tính đa dạng và đặc thù cao?
> Có 20 loại amino acid; số lượng, thành phần và trình tự sắp xếp khác nhau tạo vô số chuỗi polypeptide. Mỗi chuỗi lại cuộn gập thành cấu trúc không gian riêng, các chuỗi kết hợp khác nhau ở bậc 4. Vì vậy mỗi loại protein có cấu trúc và chức năng riêng.
?tl Một gene có 2 400 nucleotide, A = 20%. Tính số nucleotide từng loại và số liên kết hydrogen.
> A = T = 2 400 · 20% = 480. G = C = 2 400 · 30% = 720. H = 2 · 480 + 3 · 720 = 960 + 2 160 = 3 120.
# nc | Bài tập vận dụng | Nâng cao | 30
? Đoạn DNA 1 có 40% G + C, đoạn DNA 2 có 60% G + C, cùng chiều dài. Khi đun nóng dần, kết quả là
= DNA 2 tách mạch ở nhiệt độ cao hơn
- DNA 1 tách mạch ở nhiệt độ cao hơn
- hai đoạn tách mạch cùng nhiệt độ
- cả hai không tách mạch ở bất kì nhiệt độ nào
> Cặp G – C có 3 liên kết hydrogen nên cần nhiều nhiệt hơn để tách.
? Một nucleic acid có A = 25%, U = 25%, G = 25%, C = 25%. Kết luận chắc chắn đúng là
= đây là RNA, chưa chắc mạch kép
- đây là DNA mạch kép
- đây là RNA mạch đơn chắc chắn
- đây là DNA mạch đơn
> Có U nên là RNA; A = U, G = C có thể gặp ở mạch kép hoặc ngẫu nhiên ở mạch đơn.
? Nên nấu cà chua, cà rốt với một ít dầu, mỡ vì
= carotenoid, vitamin A tan trong dầu, mỡ nên được hấp thụ tốt hơn
- dầu, mỡ làm tăng lượng cellulose trong cà chua
- carotenoid chỉ tan trong nước sôi
- dầu, mỡ biến carotenoid thành protein
> Carotenoid thuộc nhóm lipid, vào cơ thể được chuyển thành vitamin A.
? Bò, mối tiêu hóa được cellulose nhưng người thì không. Sự khác nhau này là do
= bò, mối có vi sinh vật cộng sinh tạo enzyme cellulase
- cellulose trong cỏ khác cellulose trong rau
- người có dạ dày quá nhỏ để chứa cellulose
- bò, mối có tế bào không cần enzyme
> Enzyme amylase của người không cắt được liên kết trong cellulose.
?ds Bảng thành phần chính trong 100 g của một số thực phẩm (số liệu gần đúng).{{bang("Thực phẩm | Carbohydrate (g) | Protein (g) | Lipid (g);;Gạo | 78 | 8 | 1;;Thịt bò nạc | 0 | 21 | 4;;Dầu ăn | 0 | 0 | 100;;Đậu nành | 25 | 34 | 18")}}
+ Gạo là nguồn cung cấp carbohydrate chủ yếu trong bốn loại. > 78 g trong 100 g.
+ Người ăn chay có thể dùng đậu nành để bổ sung protein. > Đậu nành có 34 g protein.
- Chỉ cần ăn dầu và gạo là đủ các nhóm chất. > Thiếu protein, vitamin, chất khoáng.
+ Cùng khối lượng, dầu ăn cho nhiều năng lượng nhất. > Lipid cho khoảng 9 kcal/g, cao hơn carbohydrate và protein.
?so Một protein gồm 4 chuỗi polypeptide, tổng 574 amino acid. Tính số liên kết peptide. | 570 | liên kết
> Mỗi chuỗi có số liên kết bằng số amino acid trừ 1: 574 − 4 = 570.
?tl Giải thích vì sao khẩu phần ăn thiếu protein kéo dài làm trẻ chậm lớn, dễ mắc bệnh, phù nề.
> Protein cấu tạo nên tế bào, mô nên thiếu protein thì chậm lớn, cơ teo. Kháng thể là protein nên thiếu thì sức đề kháng kém. Enzyme, hormone, protein vận chuyển đều thiếu làm chuyển hóa rối loạn. Protein trong máu giảm làm nước thoát ra mô nhiều hơn, gây phù.
?tl Bạn em muốn giảm cân bằng cách bỏ hẳn cơm và chất béo, chỉ ăn thịt nạc. Dùng kiến thức bài học để tư vấn.
> Không nên. Carbohydrate là nguồn năng lượng chính, thiếu sẽ mệt, hạ đường huyết; chất béo cần để hấp thụ vitamin A, D, E, K, cấu tạo màng tế bào, hormone. Ăn quá nhiều thịt làm tăng uric acid, gánh nặng cho thận. Nên ăn đủ nhóm chất với lượng hợp lí, giảm đồ ngọt, đồ chiên, tăng rau xanh và vận động.
""")
