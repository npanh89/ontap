# KHTN 8 (KNTT) - Bai 32
from khtn8_lib import *
def ong():
    b = ["Miệng", "Họng", "Thực quản", "Dạ dày", "Ruột non", "Ruột già", "Hậu môn"]; g = ""
    for i, t in enumerate(b):
        y = 14 + 36 * i; g += hcn(120, y, 110, 24, "#ffedd5" if i != 4 else "#bbf7d0", "#c2410c", 6, 1.5) + chu(175, y + 17, t, s=13) + (ten(175, y + 24, 175, y + 35, "#c2410c") if i < 6 else "")
    for t, x, y, x2, y2 in (("Tuyến nước bọt", 55, 26, 119, 26), ("Tuyến vị (trong thành dạ dày)", 330, 134, 231, 134), ("Gan (dịch mật)", 55, 160, 119, 168), ("Tụy (dịch tụy)", 55, 186, 119, 176), ("Tuyến ruột", 300, 170, 231, 170)):
        r = x > 200; g += chu(238 if r else 4, y + 5, t, "#1d4ed8", 12, "start") if r else chu(4, y + 5, t, "#1d4ed8", 12, "start")
        if not r: g += ten(100, y, x2, y2, "#1d4ed8", 1.5, 6)
    return svg(430, 270, g)
META, KEY, PHIEU, BAI_TAP = doc(32, r"""
TEN Dinh dưỡng và tiêu hóa ở người | 🍚
IC 🥗 | Chất dinh dưỡng | Khái niệm, vai trò, chế độ ăn hợp lí
IC 🧫 | Tiêu hóa thức ăn | Tiêu hóa cơ học và hóa học trong ống tiêu hóa
IC 🧼 | An toàn thực phẩm | Chọn, bảo quản và chế biến an toàn
IC 🦷 | Bệnh đường tiêu hóa | Sâu răng, viêm loét dạ dày, tiêu chảy
PHAN I. Hình thành kiến thức
@ dd | Hoạt động 1. Chất dinh dưỡng và dinh dưỡng
de: Ghép nhóm chất với vai trò chính và thực phẩm tiêu biểu.
= Nguồn năng lượng chính, có nhiều trong cơm, bánh mì, khoai => Carbohydrate
= Xây dựng tế bào, có nhiều trong thịt, cá, trứng, đậu => Protein
= Dự trữ năng lượng, có nhiều trong dầu, mỡ, lạc => Lipid
= Cần lượng nhỏ nhưng thiếu sẽ sinh bệnh, có nhiều trong rau, quả => Vitamin và chất khoáng
ghi: Ghi nhớ: dinh dưỡng là quá trình thu nhận, biến đổi và sử dụng chất dinh dưỡng để duy trì sự sống của cơ thể. Nước và chất xơ cũng rất cần cho cơ thể.
@ ott | Hoạt động 2. Các cơ quan tiêu hóa
de: Quan sát sơ đồ ống tiêu hóa và các tuyến tiêu hóa.{{ong}}
a) Thức ăn đi qua miệng, họng, [[thực quản|khí quản|phế quản]], dạ dày, ruột non, ruột già rồi thải phân qua hậu môn.
b) Dịch mật do [[gan|tụy|dạ dày]] tiết ra, giúp tiêu hóa [[lipid|tinh bột|vitamin]].
c) Dịch tụy, dịch mật và dịch ruột đều đổ vào [[ruột non|ruột già|dạ dày]].
d) Tuyến nước bọt tiết nước bọt vào [[khoang miệng|dạ dày|ruột non]].
@ qt | Hoạt động 3. Quá trình tiêu hóa
de: Chọn cụm từ thích hợp.
a) Ở miệng, răng nghiền nhỏ thức ăn là tiêu hóa [[cơ học|hóa học]]; enzyme amylase trong nước bọt biến một phần tinh bột chín thành đường maltose là tiêu hóa [[hóa học|cơ học]].
b) Ở dạ dày, enzyme pepsin trong dịch vị tiêu hóa một phần [[protein|lipid|tinh bột]].
c) Ở ruột non, tinh bột được biến đổi thành [[đường đơn|amino acid|chất xơ]], protein thành [[amino acid|đường đơn|glycerol]], lipid thành acid béo và [[glycerol|amino acid|đường đơn]].
d) Nơi hấp thụ hầu hết chất dinh dưỡng vào máu và bạch huyết là [[ruột non|dạ dày|ruột già]].
e) Ruột già chủ yếu hấp thụ thêm [[nước|protein|lipid]] và tạo phân.
@ at | Hoạt động 4. An toàn vệ sinh thực phẩm
de: Việc làm sau là nên hay không nên?
= Rửa tay bằng xà phòng trước khi ăn => Nên
= Mua thực phẩm không rõ nguồn gốc vì rẻ => Không nên
= Để thịt sống lẫn với thức ăn chín trong tủ lạnh => Không nên
= Nấu chín kĩ, ăn ngay sau khi nấu => Nên
= Đọc hạn sử dụng trên bao bì => Nên
= Cắt bỏ chỗ mốc trên bánh mì rồi ăn tiếp => Không nên
ghi: Thực phẩm có thể mất an toàn do vi sinh vật, do hóa chất (thuốc bảo vệ thực vật, kim loại nặng như chì, formaldehyde) hoặc do có sẵn độc tố: solanine trong khoai tây mọc mầm, tetrodotoxin trong cá nóc, histamine trong cá biển ươn.
PHAN II. Luyện tập
@ b1 | Bài 1. Tính khẩu phần ăn
de: Trong 100 g gạo có 75 g carbohydrate; 100 g thịt lợn nạc có 19 g protein. Một bữa trưa của bạn An gồm 80 g gạo và 60 g thịt nạc.
a) Lượng carbohydrate từ gạo: 75 · 80 : 100 = [[60|75|94]] g.
b) Lượng protein từ thịt: 19 · 60 : 100 = [[11,4|19|31,7]] g.
c) 1 g carbohydrate cung cấp khoảng 4,3 kcal. Lượng gạo trên cung cấp khoảng 60 · 4,3 = [[258|64,3|240]] kcal từ carbohydrate.
d) Bữa ăn này còn thiếu nhóm [[rau, quả|tinh bột|thịt]].
@ b2 | Bài 2. Bệnh về tiêu hóa
de: Ghép nguyên nhân chủ yếu với bệnh.
= Vi khuẩn (như Streptococcus mutans) trong mảng bám phân giải đường, tạo acid ăn mòn men răng => Sâu răng
= Vi khuẩn <i>Helicobacter pylori</i>, căng thẳng, ăn uống thất thường => Viêm loét dạ dày
= Ăn thức ăn ôi thiu, nước bẩn có vi khuẩn gây bệnh => Tiêu chảy, ngộ độc thực phẩm
= Ăn ít chất xơ, uống ít nước, ngồi nhiều => Táo bón
@ b3 | Bài 3. Nhai kĩ no lâu
de: Giải thích câu "Nhai kĩ no lâu" dựa vào kiến thức về tiêu hóa.
mau: Nhai kĩ làm thức ăn được nghiền nhỏ, trộn đều với nước bọt, diện tích tiếp xúc với enzyme tăng. Nhờ vậy thức ăn được tiêu hóa triệt để hơn, cơ thể hấp thụ được nhiều chất dinh dưỡng hơn nên no lâu hơn.
PHAN III. Vận dụng
@ vd | Bài 4. Thực đơn một ngày của em
de: Hãy lập thực đơn một ngày cho em (ba bữa chính, một hoặc hai bữa phụ) và cho biết thực đơn đáp ứng nguyên tắc dinh dưỡng hợp lí thế nào.
mau: Ví dụ: Sáng: phở bò, một quả chuối. Trưa: cơm, cá kho, canh rau ngót, đậu hũ. Phụ: sữa chua. Tối: cơm, trứng chiên, rau luộc, cam.
mau: Thực đơn cần: đủ các nhóm chất; đủ năng lượng theo lứa tuổi, giới tính, mức vận động; thay đổi món; nhiều rau quả, uống đủ nước; hạn chế muối, đường, đồ chiên rán, nước ngọt.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Dinh dưỡng là quá trình
+ thu nhận, biến đổi và sử dụng chất dinh dưỡng
- thải các chất cặn bã ra ngoài
- trao đổi khí ở phổi
- vận chuyển máu trong cơ thể
> Dinh dưỡng giúp duy trì sự sống và hoạt động của cơ thể.
? Chất nào là nguồn cung cấp năng lượng chính cho cơ thể?
+ Carbohydrate
- Vitamin
- Chất khoáng
- Nước
> Carbohydrate (tinh bột, đường) cung cấp phần lớn năng lượng hằng ngày.
? Phần nào thuộc ống tiêu hóa?
+ Thực quản
- Gan
- Tụy
- Tuyến nước bọt
> Gan, tụy, tuyến nước bọt là các tuyến tiêu hóa.
? Enzyme amylase trong nước bọt tác động lên
+ tinh bột chín
- protein
- lipid
- vitamin
> Amylase biến đổi một phần tinh bột chín thành đường maltose.
? Nhai cơm lâu thấy có vị ngọt vì
+ một phần tinh bột đã biến thành đường
- nước bọt có vị ngọt
- cơm chứa sẵn nhiều đường
- protein trong cơm bị phân giải
> Enzyme amylase biến tinh bột thành đường maltose có vị ngọt.
? Ở dạ dày, chất được tiêu hóa hóa học chủ yếu là
+ protein
- tinh bột
- lipid
- chất xơ
> Enzyme pepsin trong dịch vị phân giải một phần protein trong môi trường acid.
? Cơ quan nào hấp thụ hầu hết chất dinh dưỡng?
+ Ruột non
- Dạ dày
- Ruột già
- Thực quản
> Ruột non dài, có nhiều nếp gấp và lông ruột nên diện tích hấp thụ rất lớn.
? Dịch mật được tạo ra ở
+ gan
- túi mật
- tụy
- ruột non
> Gan tạo dịch mật, túi mật là nơi dự trữ.
? Protein sau khi tiêu hóa hoàn toàn thành
+ amino acid
- đường đơn
- acid béo và glycerol
- chất xơ
> Amino acid được hấp thụ qua thành ruột non vào máu.
? Vai trò chính của ruột già là
+ hấp thụ nước và tạo phân
- tiêu hóa protein
- tiết dịch mật
- nghiền nhỏ thức ăn
> Thức ăn không tiêu hóa được đi tới ruột già, nước được hấp thụ lại, phần còn lại thành phân.
? Chất nào <b>không</b> cần biến đổi khi tiêu hóa mà được hấp thụ trực tiếp?
+ Nước
- Tinh bột
- Protein
- Lipid
> Nước, vitamin, chất khoáng có phân tử nhỏ nên được hấp thụ trực tiếp.
? Nguyên nhân trực tiếp gây sâu răng là
+ vi khuẩn phân giải đường tạo acid làm mòn men răng
- ăn nhiều rau xanh
- uống nhiều nước lọc
- đánh răng hai lần mỗi ngày
> Acid phá huỷ men răng, tạo lỗ sâu. Cần đánh răng sau bữa ăn và hạn chế đồ ngọt.
? Dấu hiệu nào cho thấy đồ hộp <b>không</b> nên dùng?
+ Hộp bị phồng
- Hộp còn hạn sử dụng
- Hộp có ghi thành phần
- Hộp được bảo quản nơi khô ráo
> Hộp phồng do vi khuẩn phát triển sinh ra khí, có thể chứa chất độc.
? Uống nước ép không thay được hoàn toàn việc ăn trái cây vì nước ép
+ mất phần lớn chất xơ
- không chứa nước
- không có vitamin
- không có đường
> Chất xơ nằm nhiều trong bã. Chất xơ giúp ruột hoạt động tốt, phòng táo bón.
? Biện pháp nào giúp phòng ngộ độc thực phẩm?
+ Ăn chín, uống sôi
- Ăn gỏi cá sống thường xuyên
- Để thức ăn chín ngoài trời qua đêm
- Dùng chung thớt cho thịt sống và đồ chín
> Nấu chín tiêu diệt phần lớn vi khuẩn, kí sinh trùng.
? Cơ thể thiếu sắt lâu ngày dễ bị
+ thiếu máu
- bướu cổ
- quáng gà
- còi xương
> Sắt cần để tạo huyết sắc tố trong hồng cầu. Thiếu iodine gây bướu cổ, thiếu vitamin A gây quáng gà, thiếu vitamin D gây còi xương.
? Ăn phải cá nóc rất nguy hiểm vì trong cá nóc có
+ độc tố tetrodotoxin gây liệt cơ, có thể tử vong
- quá nhiều protein nên khó tiêu hóa
- nhiều xương nhỏ gây hóc
- vi khuẩn gây sâu răng
> Độc tố này không bị phá hủy khi nấu chín.
T Xét sơ đồ hệ tiêu hóa.{{ong}}
+ Thức ăn không đi qua gan. | Gan là tuyến tiêu hóa, tiết dịch mật đổ vào ruột non.
- Dịch tụy đổ vào dạ dày. | Dịch tụy đổ vào đoạn đầu ruột non.
+ Dạ dày nằm giữa thực quản và ruột non. | Thức ăn từ thực quản xuống dạ dày rồi sang ruột non.
- Ruột già là nơi tiêu hóa hóa học mạnh nhất. | Ruột non là nơi tiêu hóa hóa học mạnh nhất vì có dịch mật, dịch tụy, dịch ruột.
T Xét tiêu hóa cơ học và tiêu hóa hóa học.
+ Dạ dày co bóp nhào trộn thức ăn là tiêu hóa cơ học. | Thức ăn chỉ nhỏ và nhuyễn hơn, chưa thành chất khác.
+ Tinh bột thành đường là tiêu hóa hóa học. | Có chất mới tạo thành nhờ enzyme.
- Răng nghiền thức ăn là tiêu hóa hóa học. | Đó là tiêu hóa cơ học.
- Tiêu hóa hóa học chỉ xảy ra ở ruột non. | Ở miệng và dạ dày cũng có tiêu hóa hóa học.
T Xét chế độ dinh dưỡng của học sinh.
+ Cần ăn đa dạng thực phẩm. | Không loại thực phẩm nào có đủ mọi chất.
- Nhịn ăn sáng giúp học tốt hơn. | Nhịn ăn sáng làm cơ thể thiếu năng lượng, khó tập trung.
- Người béo phì cần bỏ hẳn tinh bột, chất béo. | Cần giảm hợp lí, vẫn phải đủ các nhóm chất.
+ Người vận động nhiều cần nhiều năng lượng hơn. | Nhu cầu dinh dưỡng phụ thuộc mức độ hoạt động.
E Trình bày đường đi của thức ăn trong ống tiêu hóa và cho biết ở đâu có tiêu hóa hóa học.
> Miệng, họng, thực quản, dạ dày, ruột non, ruột già, hậu môn.
> Tiêu hóa hóa học xảy ra ở miệng (amylase tác động lên tinh bột), dạ dày (pepsin tác động lên protein), ruột non (các enzyme tiêu hóa tất cả các nhóm chất).
E Nêu ba đặc điểm của ruột non phù hợp với chức năng hấp thụ chất dinh dưỡng.
> Ruột non rất dài, ở người trưởng thành khoảng 3 m đến 6 m.
> Niêm mạc có nhiều nếp gấp, trên đó có lông ruột và lông cực nhỏ làm diện tích hấp thụ rất lớn.
> Mạng mao mạch máu và bạch huyết dày đặc trong lông ruột giúp vận chuyển chất dinh dưỡng đi nhanh.
E Kể bốn việc em làm để bảo vệ răng và dạ dày.
> Đánh răng hai lần mỗi ngày, hạn chế đồ ngọt, khám răng định kì.
> Ăn đúng giờ, nhai kĩ, không ăn quá cay hoặc quá chua, không thức khuya, giữ tinh thần thoải mái.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Ống nghiệm 1: hồ tinh bột và nước cất. Ống 2: hồ tinh bột và nước bọt. Để ở 37 °C trong 15 phút rồi nhỏ iodine. Kết quả là
+ ống 1 màu xanh tím, ống 2 gần như không có màu xanh tím
- ống 1 không đổi màu, ống 2 màu xanh tím
- cả hai ống màu xanh tím như nhau
- cả hai ống không đổi màu
> Iodine làm tinh bột có màu xanh tím. Ở ống 2, amylase đã biến tinh bột thành đường.
? Nếu đun sôi nước bọt rồi mới trộn với hồ tinh bột thì tinh bột không bị biến đổi vì
+ enzyme bị hỏng ở nhiệt độ cao
- nước bọt bay hơi hết
- tinh bột bị cháy
- enzyme hoạt động quá mạnh
> Enzyme tiêu hóa hoạt động tốt ở khoảng 37 °C và mất hoạt tính khi bị đun sôi.
? Người bị cắt túi mật nên hạn chế ăn
+ thức ăn nhiều dầu mỡ
- cơm và bánh mì
- rau xanh
- trái cây
> Không có túi mật dự trữ, lượng mật đổ vào ruột mỗi bữa ít hơn nên tiêu hóa lipid kém.
? Một gói mì 75 g cung cấp 350 kcal. Một học sinh cần khoảng 2 100 kcal mỗi ngày. Gói mì đáp ứng khoảng bao nhiêu phần nhu cầu?
+ 1/6
- 1/3
- 1/2
- 1/10
> 2 100 : 350 = 6 nên gói mì đáp ứng 1/6 nhu cầu năng lượng. Mì gói thiếu protein, vitamin và chất xơ.
? Nhãn một chai nước ngọt 390 ml ghi 10,6 g đường trong 100 ml. Cả chai có khoảng bao nhiêu gam đường?
+ 41 g
- 10,6 g
- 39 g
- 106 g
> 10,6 · 390 : 100 ≈ 41 (g). Lượng đường nên dùng mỗi ngày chỉ khoảng 25 g, vì vậy cần hạn chế nước ngọt.
? Vì sao khi ăn không nên nói chuyện, cười đùa?
+ Thức ăn dễ lọt vào khí quản gây sặc
- Nước bọt không tiết ra được
- Dạ dày ngừng co bóp
- Enzyme bị mất tác dụng
> Khi nuốt, nắp thanh quản đậy kín đường thở. Cười nói làm nắp này mở ra, thức ăn dễ lọt vào.
? Thành dạ dày không bị dịch vị tiêu hóa nhờ
+ lớp chất nhầy bảo vệ
- thành dạ dày không chứa protein
- dịch vị không có enzyme
- thức ăn luôn che kín thành dạ dày
> Chất nhầy ngăn acid và pepsin tiếp xúc với tế bào. Khi lớp này bị tổn thương thì dễ viêm loét.
? Khi bị tiêu chảy nhiều lần, việc cần làm trước hết là
+ bù nước và chất điện giải (oresol)
- nhịn uống nước
- ăn nhiều đồ chiên rán
- uống nước ngọt có gas
> Tiêu chảy làm mất nhiều nước, muối khoáng. Pha oresol đúng hướng dẫn và đi khám nếu nặng.
T Bảng nhu cầu năng lượng mỗi ngày (kcal) tham khảo: nam 13 tuổi 2 200; nữ 13 tuổi 2 050. Bạn Mai (nữ, 13 tuổi) ăn khẩu phần 1 640 kcal.
+ Khẩu phần của Mai đạt 80% nhu cầu. | 1 640 : 2 050 = 0,8.
+ Mai cần ăn thêm khoảng 410 kcal. | 2 050 − 1 640 = 410 (kcal).
- Nam và nữ 13 tuổi có nhu cầu như nhau. | Nam cần nhiều hơn 150 kcal.
- Mai chỉ cần uống thêm nước lọc để đủ năng lượng. | Nước không cung cấp năng lượng.
T Xét các tình huống về an toàn thực phẩm.
+ Khoai tây mọc mầm có chất độc, không nên ăn. | Mầm khoai tây chứa solanine gây ngộ độc.
- Thức ăn đã nấu chín thì để ở nhiệt độ phòng bao lâu cũng được. | Vi khuẩn phát triển nhanh ở nhiệt độ phòng, chỉ nên để tối đa khoảng 2 giờ.
+ Rau sống cần rửa kĩ dưới vòi nước chảy. | Giảm đất bẩn, thuốc trừ sâu, trứng giun.
- Cấp đông thực phẩm tiêu diệt hết vi khuẩn. | Đông lạnh chỉ làm vi khuẩn ngừng phát triển.
S 1 g protein cung cấp khoảng 4,1 kcal. Một quả trứng có 6 g protein. Hai quả trứng cung cấp bao nhiêu kilôcalo từ protein?
= 49,2 | kcal | 2*6*4.1
> 2 · 6 = 12 (g). 12 · 4,1 = 49,2 (kcal).
S Gạo có 1% phần thải bỏ, rau muống có 15% phần thải bỏ. Mua 400 g rau muống thì phần ăn được là bao nhiêu gam?
= 340 | g | 400*0.85
> Phần thải bỏ: 400 · 15 : 100 = 60 (g). Phần ăn được: 400 − 60 = 340 (g).
E Một bữa trưa gồm 100 g gạo (75 g carbohydrate, 8 g protein, 1 g lipid) và 100 g thịt (19 g protein, 7 g lipid). Biết 1 g carbohydrate, protein, lipid cung cấp lần lượt 4,3 kcal; 4,1 kcal; 9,3 kcal. Tính năng lượng của bữa ăn.
> Carbohydrate: 75 · 4,3 = 322,5 (kcal).
> Protein: (8 + 19) · 4,1 = 110,7 (kcal).
> Lipid: (1 + 7) · 9,3 = 74,4 (kcal).
> Tổng: 322,5 + 110,7 + 74,4 = 507,6 (kcal).
E Bạn Khang hay ăn khuya đồ chiên, uống nước ngọt, ít ăn rau, bị táo bón và thừa cân. Hãy giải thích và đưa ra lời khuyên.
> Đồ chiên, nước ngọt nhiều năng lượng, ăn khuya ít vận động nên năng lượng dư tích lại thành mỡ. Ít rau thì thiếu chất xơ, ruột già co bóp kém, phân khô gây táo bón.
> Lời khuyên: ăn nhiều rau, trái cây; uống đủ nước lọc; giảm đồ chiên, nước ngọt; ăn đúng giờ, không ăn khuya; vận động ít nhất 60 phút mỗi ngày.
E Một lớp liên hoan, 12 bạn ăn bánh mì kẹp thịt mua ở quán ven đường thì sau 4 giờ bị đau bụng, nôn, tiêu chảy. Nguyên nhân có thể là gì? Cần xử lí thế nào?
> Nguyên nhân có thể: thịt, sốt bị nhiễm vi khuẩn do chế biến không hợp vệ sinh hoặc để lâu.
> Xử lí: ngừng ăn, báo thầy cô và gia đình; cho uống oresol từng ngụm nhỏ; đưa tới cơ sở y tế, nhất là bạn sốt cao, nôn nhiều, lừ đừ; giữ lại mẫu thức ăn để kiểm nghiệm và báo cho cơ quan y tế.
""", hinh=dict(ong=ong()))
