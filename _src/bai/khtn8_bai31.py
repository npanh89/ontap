# KHTN 8 (KNTT) - Bai 31
from khtn8_lib import *
def tay():
    g = duong("M70 40V150", "#e7e5e4", 20) + duong("M70 40V150", "#a8a29e", 1) + duong("M70 160H270", "#e7e5e4", 16) + tron(70, 158, 11, "#d6d3d1")
    g += '<path d="M78 45C118 75 118 110 98 150L92 152C98 110 92 80 76 55Z" fill="#ef4444" opacity=".8"/>' + '<path d="M60 50C36 80 40 120 58 148C46 120 52 80 62 58Z" fill="#f87171" opacity=".7"/>'
    g += tron(262, 145, 14, "#64748b") + ten(95, 148, 95, 100, "#dc2626", 2.5) + ten(262, 160, 262, 205, "#2563eb", 2.5)
    return svg(400, 215, g + chu(125, 95, "cơ hai đầu (bắp tay trước)", "#dc2626", 13, "start") + chu(34, 100, "", s=12) + chu(70, 195, "khớp khuỷu", s=13) + chu(284, 142, "quả tạ", s=13, a="start") + chu(276, 200, "trọng lượng", "#2563eb", 13, "start"))
META, KEY, PHIEU, BAI_TAP = doc(31, r"""
TEN Hệ vận động ở người | 💪
IC 🦴 | Cấu tạo và chức năng | Xương, khớp, cơ vân phối hợp vận động
IC 🏃 | Tập thể dục, thể thao | Lợi ích và cách tập phù hợp
IC 🩹 | Bệnh, tật và sơ cứu | Cong vẹo cột sống, loãng xương, gãy xương
PHAN I. Hình thành kiến thức
@ ct | Hoạt động 1. Cấu tạo hệ vận động
de: Chọn cụm từ thích hợp cho mỗi chỗ trống.
a) Hệ vận động gồm bộ xương và hệ [[cơ|mạch máu|thần kinh]].
b) Bộ xương người trưởng thành có khoảng [[206|106|600]] xương, chia thành xương đầu, xương [[thân|bụng|cổ]] và xương chi.
c) Nơi hai hay nhiều xương tiếp giáp với nhau gọi là [[khớp|gân|sụn]].
d) Cơ bám vào xương nhờ các mô liên kết như [[gân|da|mỡ]].
e) Bộ xương tạo thành bộ khung giúp cơ thể có hình dạng nhất định, [[bảo vệ các nội quan|tiêu hóa thức ăn|lọc máu]] và cùng cơ giúp cơ thể vận động.
@ xg | Hoạt động 2. Thành phần của xương
de: Lấy hai xương đùi ếch. Xương 1 ngâm trong dung dịch acid loãng, xương 2 đốt trên ngọn lửa tới khi không còn khói.
a) Acid hòa tan [[chất khoáng|chất hữu cơ]] nên xương 1 trở nên [[mềm dẻo, dễ uốn cong|cứng, giòn]].
b) Đốt làm cháy hết [[chất hữu cơ|chất khoáng]] nên xương 2 [[giòn, bóp nhẹ là vỡ|mềm dẻo]].
c) Vậy chất khoáng (chủ yếu chứa calcium, phosphorus) làm xương [[cứng chắc|đàn hồi]], chất hữu cơ làm xương có tính [[đàn hồi|cứng chắc]].
ghi: Liên hệ: xương trẻ em có tỉ lệ chất hữu cơ cao nên dẻo hơn, người già tỉ lệ này thấp nên xương giòn, dễ gãy.
@ kh | Hoạt động 3. Ba loại khớp
de: Ghép mỗi khớp với loại khớp của nó.
= Khớp giữa các xương hộp sọ => Khớp bất động
= Khớp giữa các đốt sống => Khớp bán động
= Khớp khuỷu tay => Khớp động
= Khớp gối => Khớp động
= Khớp giữa hai xương mu => Khớp bán động
= Khớp vai => Khớp động
@ dx | Hoạt động 4. Cơ, xương, khớp phối hợp
de: Hình vẽ cánh tay đang nâng quả tạ.{{tay}}
a) Khi nâng tạ, cơ hai đầu ở phía trước cánh tay [[co|dãn]], cơ ba đầu ở phía sau [[dãn|co]].
b) Khớp khuỷu đóng vai trò [[điểm tựa|lực kéo|vật nặng]], xương cẳng tay là [[đòn bẩy|điểm tựa|lò xo]].
c) Cơ chỉ tạo ra lực [[kéo|đẩy]] lên xương khi co. Vì vậy, các cơ thường hoạt động theo [[cặp đối kháng|từng cơ riêng lẻ]].
@ tt | Hoạt động 5. Lợi ích của tập thể dục, thể thao
de: Chọn từ thích hợp.
a) Tập thể dục đều đặn làm cơ nở nang, khối lượng cơ và sức bền [[tăng|giảm]].
b) Xương [[chắc khỏe hơn|giòn hơn]], tim và phổi hoạt động [[tốt hơn|kém hơn]].
c) Nên tập [[vừa sức, đều đặn, khởi động kĩ|thật nặng ngay từ đầu|chỉ khi có đau cơ]].
PHAN II. Luyện tập
@ b1 | Bài 1. Bệnh, tật của hệ vận động
de: Ghép đặc điểm với tên bệnh, tật.
= Cột sống cong bất thường do ngồi học sai tư thế, mang cặp lệch => Cong vẹo cột sống
= Mật độ chất khoáng trong xương giảm, xương xốp, dễ gãy => Loãng xương
= Khớp sưng, đau, khó cử động => Viêm khớp
= Lòng bàn chân phẳng, không có vòm => Bàn chân bẹt
= Trẻ thiếu vitamin D và calcium nên xương mềm, chân cong => Còi xương
@ b2 | Bài 2. Sơ cứu khi nghi gãy xương cẳng tay
de: Chọn việc làm theo đúng thứ tự.
Bước 1: [[Giữ nạn nhân bất động, gọi người lớn hoặc 115|Nắn lại xương ngay|Xoa bóp dầu nóng]].
Bước 2: [[Đặt hai nẹp (dài khoảng 30–40 cm, rộng 4–5 cm) dọc hai bên chỗ gãy, lót vải mềm ở đầu xương|Cho nạn nhân cử động tay thử|Chườm nước nóng]].
Bước 3: [[Dùng dây vải buộc cố định nẹp, không quá chặt|Buộc thật chặt để máu ngừng chảy tới tay|Tháo nẹp ngay]].
Bước 4: [[Dùng khăn treo tay vào cổ, đưa tới cơ sở y tế|Cho nạn nhân về nhà nghỉ|Đắp lá thuốc]].
@ b3 | Bài 3. Tư thế ngồi học
de: Nêu tư thế ngồi học đúng và giải thích vì sao ngồi sai tư thế lâu ngày dễ bị cong vẹo cột sống.
mau: Tư thế đúng: lưng thẳng, hai vai ngang bằng, đầu hơi cúi, mắt cách vở khoảng 25–30 cm, hai bàn chân đặt trên sàn, bàn ghế vừa chiều cao.
mau: Xương tuổi học sinh còn nhiều chất hữu cơ, mềm dẻo, đang phát triển. Ngồi lệch lâu ngày, cột sống chịu lực không đều nên bị cong dần và khó trở lại bình thường.
PHAN III. Vận dụng
@ vd | Bài 4. Kế hoạch luyện tập
de: Em hãy lập kế hoạch luyện tập thể dục, thể thao trong một tuần phù hợp với mình: môn tập, thời gian, số buổi, điều cần lưu ý.
mau: Ví dụ: sáng tập thể dục 10–15 phút mỗi ngày; chiều thứ 3, 5, 7 chơi cầu lông hoặc bơi 45 phút; chủ nhật đi xe đạp cùng gia đình 60 phút.
mau: Lưu ý: khởi động 5–10 phút, tăng dần cường độ, mang giày phù hợp, uống đủ nước, dừng lại khi đau hoặc chóng mặt, không tập ngay sau khi ăn no.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Hệ vận động gồm
+ bộ xương và hệ cơ
- tim và mạch máu
- não và tuỷ sống
- da và lớp mỡ
> Xương, khớp và cơ phối hợp giúp cơ thể vận động.
? Bộ xương người trưởng thành có khoảng bao nhiêu xương?
+ 206
- 106
- 306
- 600
> Trẻ sơ sinh có nhiều xương hơn, khi lớn một số xương dính lại với nhau, còn khoảng 206 xương.
? Chất nào làm cho xương cứng chắc?
+ Chất khoáng
- Chất hữu cơ
- Nước
- Chất béo
> Chất khoáng, chủ yếu là calcium và phosphorus, làm xương cứng chắc. Chất hữu cơ làm xương đàn hồi.
? Khớp nào là khớp bất động?
+ Khớp giữa các xương hộp sọ
- Khớp vai
- Khớp gối
- Khớp cổ tay
> Các xương hộp sọ ghép chặt với nhau bằng đường răng cưa để bảo vệ não.
? Khớp cử động dễ dàng nhất là
+ khớp động
- khớp bán động
- khớp bất động
- khớp giữa các đốt sống
> Khớp động có sụn trơn bóng và dịch khớp giúp cử động linh hoạt.
? Cơ vân bám vào xương nhờ
+ gân
- da
- sụn sườn
- mạch máu
> Gân là mô liên kết chắc, nối bắp cơ với xương.
? Tính chất cơ bản của cơ là
+ co và dãn
- cứng chắc
- dẫn máu
- tiết mồ hôi
> Khi co, cơ ngắn lại và kéo xương chuyển động.
? Khi gập khuỷu tay, cơ nào co?
+ Cơ hai đầu ở phía trước cánh tay
- Cơ ba đầu ở phía sau cánh tay
- Cơ đùi
- Cơ hoành
> Cơ hai đầu co, cơ ba đầu dãn làm cẳng tay gập lại.
? Lồng ngực có vai trò
+ bảo vệ tim và phổi
- bảo vệ não
- nâng đỡ chân
- chứa dạ dày
> Lồng ngực gồm các đốt sống ngực, xương sườn và xương ức.
? Nguyên nhân thường gặp gây cong vẹo cột sống ở học sinh là
+ ngồi học sai tư thế
- uống nhiều sữa
- tập bơi
- ngủ đủ giấc
> Ngồi lệch, mang cặp nặng một bên vai lâu ngày làm cột sống bị cong.
? Loãng xương thường gặp nhất ở
+ người cao tuổi
- trẻ sơ sinh
- học sinh tiểu học
- vận động viên trẻ
> Ở người già, chất khoáng trong xương giảm nên xương xốp, dễ gãy.
? Vitamin nào giúp cơ thể hấp thụ calcium để xương phát triển?
+ Vitamin D
- Vitamin C
- Vitamin A
- Vitamin B1
> Da tổng hợp được vitamin D dưới ánh nắng. Thiếu vitamin D, trẻ em dễ bị còi xương.
? Nhóm thực phẩm nào giàu calcium?
+ Sữa, tôm, cua, cá nhỏ ăn cả xương
- Đường, bánh kẹo
- Nước ngọt có gas
- Dầu ăn, mỡ
> Sữa và các loại hải sản nhỏ có vỏ, xương chứa nhiều calcium.
? Khi có người nghi bị gãy xương, việc <b>không</b> nên làm là
+ tự nắn lại xương
- giữ yên chỗ gãy
- dùng nẹp cố định
- gọi cấp cứu 115
> Nắn bừa có thể làm đầu xương gãy đâm vào mạch máu, dây thần kinh.
? Đau mỏi cơ sau khi tập quá sức được giảm bằng cách
+ nghỉ ngơi, xoa bóp nhẹ
- tập nặng hơn ngay
- nhịn uống nước
- đứng yên một chỗ nhiều giờ
> Nghỉ ngơi và xoa bóp giúp máu lưu thông, cung cấp oxygen và thải chất gây mỏi.
? Trước khi tập thể thao cần
+ khởi động kĩ
- ăn thật no
- uống nước đá
- nín thở lâu
> Khởi động làm nóng cơ, khớp linh hoạt hơn, tránh chấn thương.
T Xét thí nghiệm với xương đùi ếch: xương 1 ngâm acid loãng, xương 2 đốt cháy hoàn toàn.
+ Khi ngâm trong acid có bọt khí thoát ra. | Muối carbonate trong xương tác dụng với acid tạo khí CO₂.
+ Xương 1 sau khi ngâm có thể uốn cong. | Chất khoáng đã bị hòa tan, còn lại chất hữu cơ dẻo.
- Xương 2 sau khi đốt vẫn dẻo dai. | Chất hữu cơ cháy hết nên xương giòn, dễ vỡ.
- Thí nghiệm chứng tỏ xương chỉ gồm chất khoáng. | Xương gồm cả chất hữu cơ và chất khoáng.
T Xét sự phối hợp của cơ, xương, khớp khi nâng tạ.{{tay}}
+ Khớp khuỷu là điểm tựa. | Xương cẳng tay quay quanh khớp khuỷu.
- Cơ hai đầu dãn ra để nâng quả tạ. | Cơ hai đầu co lại kéo cẳng tay lên.
+ Xương cẳng tay hoạt động như một đòn bẩy. | Lực của cơ và trọng lượng quả tạ tác dụng lên xương cẳng tay.
- Khi duỗi tay, cơ hai đầu đẩy cẳng tay ra. | Cơ không đẩy được. Cơ ba đầu co kéo cẳng tay duỗi ra.
T Xét việc bảo vệ hệ vận động.
+ Mang cặp bằng hai vai tốt hơn mang một vai. | Lực chia đều hai vai, cột sống không bị lệch.
- Chỉ người già mới cần bổ sung calcium. | Trẻ em đang lớn cũng rất cần calcium.
+ Nên phơi nắng nhẹ buổi sáng. | Giúp da tổng hợp vitamin D.
- Càng tập nặng càng tốt cho xương khớp. | Tập quá sức gây chấn thương. Cần tập vừa sức.
E Nêu các chức năng của bộ xương.
> Tạo khung giúp cơ thể có hình dạng nhất định và nâng đỡ cơ thể.
> Bảo vệ các nội quan: hộp sọ bảo vệ não, lồng ngực bảo vệ tim, phổi.
> Là chỗ bám của cơ, cùng cơ và khớp giúp cơ thể vận động.
E Vì sao người già bị ngã dễ gãy xương và lâu lành hơn trẻ em?
> Xương người già có tỉ lệ chất hữu cơ thấp nên kém đàn hồi, chất khoáng cũng giảm làm xương xốp, giòn, dễ gãy. Tế bào xương phân chia chậm nên vết gãy lâu lành.
E Nêu bốn việc em làm để phòng tránh cong vẹo cột sống.
> Ngồi học thẳng lưng; dùng bàn ghế vừa tầm; mang cặp bằng hai vai, không quá nặng; tập thể dục đều đặn, đổi tư thế sau mỗi 45 phút ngồi học; ăn đủ calcium và vitamin D.
=== vd | Bài tập vận dụng | Nâng cao | 30
? Khi nhón gót chân, cơ bắp chân co kéo gót lên. Đòn bẩy ở đây là
+ xương bàn chân
- cơ bắp chân
- gân gót chân
- khớp gối
> Xương bàn chân quay quanh điểm tựa ở phần đầu bàn chân, lực kéo do cơ bắp chân tạo ra.
? Vận động viên cử tạ thường bị chuột rút do cơ co cứng kéo dài. Cách xử lí ban đầu là
+ dừng vận động, kéo dãn cơ nhẹ nhàng và xoa bóp
- tiếp tục tập cho hết đau
- bó chặt chỗ đau bằng nẹp gỗ
- chạy nhanh tại chỗ
> Kéo dãn và xoa bóp giúp cơ dãn ra, máu lưu thông tốt hơn. Cần bổ sung nước và muối khoáng.
? Cặp của bạn Huy nặng 6 kg, Huy nặng 40 kg. Cặp không nên nặng quá 10% khối lượng cơ thể. Cặp của Huy vượt mức này bao nhiêu kilôgam?
+ 2 kg
- 4 kg
- 6 kg
- 0,6 kg
> Mức tối đa: 40 · 10 : 100 = 4 (kg). Vượt 6 − 4 = 2 (kg).
? Xương dài ra nhờ
+ sự phân chia của tế bào ở sụn tăng trưởng
- sự co của cơ
- chất khoáng trong máu đông lại
- màng khớp tiết dịch
> Sụn tăng trưởng nằm gần hai đầu xương. Khi sụn hóa xương hoàn toàn thì người không cao thêm nữa.
? Bị bong gân cổ chân khi đá bóng, trong ngày đầu nên
+ nghỉ, chườm lạnh, băng ép nhẹ, kê cao chân
- xoa dầu nóng thật mạnh
- đi lại nhiều cho quen
- nắn mạnh khớp cổ chân
> Chườm lạnh làm giảm sưng, chảy máu bên trong. Xoa dầu nóng và vận động làm sưng nặng hơn.
? Một trường khám 400 học sinh, có 28 em bị cong vẹo cột sống. Tỉ lệ mắc là
+ 7%
- 28%
- 14%
- 0,7%
> 28 : 400 = 0,07, tức là 7%.
? Khớp gối có dịch khớp. Dịch khớp có tác dụng
+ giảm ma sát giữa hai đầu xương
- nuôi cơ đùi
- làm xương dài ra
- tạo ra máu
> Dịch khớp như chất bôi trơn, cùng sụn khớp giúp khớp cử động êm.
? Khi đứng yên lâu ở tư thế nghiêm vẫn mỏi chân vì
+ nhiều cơ chân và lưng vẫn phải co để giữ thăng bằng
- cơ hoàn toàn không hoạt động
- xương chân ngắn lại
- máu ngừng chảy tới chân
> Các cơ đối kháng cùng co để giữ cơ thể đứng vững, tiêu tốn năng lượng nên bị mỏi.
T Khảo sát thời gian tập thể dục và tỉ lệ học sinh đau lưng: nhóm không tập 24%; nhóm tập 1–2 buổi mỗi tuần 15%; nhóm tập từ 3 buổi mỗi tuần 8%.
+ Nhóm không tập có tỉ lệ đau lưng cao nhất. | 24% lớn hơn 15% và 8%.
+ Tỉ lệ của nhóm không tập gấp 3 lần nhóm tập từ 3 buổi. | 24 : 8 = 3.
- Tập thể dục chắc chắn không bao giờ bị đau lưng. | Nhóm tập từ 3 buổi vẫn có 8% bị đau lưng.
+ Kết quả ủng hộ việc tập thể dục đều đặn. | Tập nhiều buổi hơn thì tỉ lệ đau lưng thấp hơn.
T Bạn Nam ngã xe, cẳng tay sưng, đau dữ dội, biến dạng.
+ Cần nghĩ tới gãy xương và cố định tay bằng nẹp. | Sưng, đau dữ dội, biến dạng là dấu hiệu của gãy xương.
- Nên kéo thẳng tay cho hết biến dạng. | Kéo, nắn có thể làm tổn thương mạch máu, dây thần kinh.
+ Nếu có vết thương hở, cần cầm máu và băng lại trước khi nẹp. | Để tránh mất máu và nhiễm trùng.
- Có thể nẹp bằng dây chun mềm là đủ. | Nẹp phải cứng (gỗ, tre, bìa cứng) mới giữ yên được xương.
E Hãy chứng minh cấu tạo của xương và khớp phù hợp với chức năng vận động.
> Xương có chất khoáng nên cứng chắc, chịu được lực; có chất hữu cơ nên đàn hồi, ít gãy. Xương dài có dạng ống, nhẹ mà chắc, như đòn bẩy.
> Khớp động có đầu xương bọc sụn trơn, có dịch khớp làm giảm ma sát, có dây chằng giữ chắc, nhờ vậy cử động linh hoạt.
E Vì sao cơ hai đầu và cơ ba đầu ở cánh tay được gọi là cặp cơ đối kháng? Điều gì xảy ra nếu cơ ba đầu bị liệt?
> Khi cơ này co thì cơ kia dãn, hai cơ kéo cẳng tay theo hai chiều ngược nhau: cơ hai đầu gập tay, cơ ba đầu duỗi tay.
> Nếu cơ ba đầu bị liệt, người đó vẫn gập được khuỷu nhưng không chủ động duỗi tay được, chỉ duỗi nhờ trọng lượng cẳng tay.
E Mẹ của Thảo 50 tuổi, lo bị loãng xương. Hãy viết lời khuyên gồm ít nhất ba ý cho mẹ Thảo.
> Ăn thực phẩm giàu calcium (sữa, tôm, cá, rau xanh đậm) và đủ vitamin D; phơi nắng nhẹ buổi sáng.
> Tập đi bộ, dưỡng sinh đều đặn, vừa sức. Hạn chế rượu bia, thuốc lá, ăn quá mặn.
> Đi khám đo mật độ xương định kì, không tự ý uống thuốc; sắp xếp nhà cửa gọn gàng, sàn khô ráo để tránh ngã.
""", hinh=dict(tay=tay()))
