# KHTN 8 (KNTT) - Bai 36
from khtn8_lib import *
def sd():
    g = hcn(20, 60, 90, 60, "#fecaca", r=10) + chu(65, 95, "Máu", s=16) + hcn(165, 60, 120, 60, "#dbeafe", r=10) + chu(225, 95, "Dịch mô", s=16) + hcn(345, 60, 90, 60, "#dcfce7", r=10) + chu(390, 95, "Tế bào", s=16)
    R, B = "#dc2626", "#2563eb"
    g += ten(112, 78, 163, 78, R, 2.5) + ten(287, 78, 343, 78, R, 2.5) + ten(343, 104, 287, 104, B, 2.5) + ten(163, 104, 112, 104, B, 2.5)
    g += hcn(165, 160, 120, 40, "#fef3c7", r=10) + chu(225, 185, "Bạch huyết") + ten(225, 122, 225, 158, "#a16207", 2.5) + duong("M165 180H65V130", "#a16207", 2.5) + ten(65, 140, 65, 122, "#a16207", 2.5)
    return svg(455, 212, g + chu(225, 30, "O₂, chất dinh dưỡng →", R, 14) + chu(225, 50, "← CO₂, chất thải", B, 14))
META, KEY, PHIEU, BAI_TAP = doc(36, r"""
TEN Điều hòa môi trường trong của cơ thể người | ⚖️
IC 💧 | Môi trường trong | Máu, dịch mô, dịch bạch huyết
IC ⚖️ | Cân bằng môi trường trong | Duy trì các chỉ số ổn định
IC 📋 | Đọc kết quả xét nghiệm | Đường huyết, uric acid
PHAN I. Hình thành kiến thức
@ mt | Hoạt động 1. Môi trường trong của cơ thể
de: Quan sát sơ đồ.{{sd}}
a) Môi trường trong của cơ thể gồm máu, [[dịch mô|nước tiểu|dịch vị]] và dịch [[bạch huyết|mật|tụy]].
b) Dịch mô nằm ở [[khe giữa các tế bào|trong dạ dày|trong tế bào]].
c) Oxygen và chất dinh dưỡng đi từ máu qua [[dịch mô|nước tiểu|không khí]] vào tế bào; carbon dioxide và chất thải đi theo chiều [[ngược lại|giống như vậy]].
d) Dịch bạch huyết cuối cùng đổ vào [[máu|ruột già|phổi]].
@ cb | Hoạt động 2. Cân bằng môi trường trong
de: Chọn cụm từ thích hợp.
a) Duy trì sự ổn định của môi trường trong gọi là [[cân bằng môi trường trong|tiêu hóa|tuần hoàn]].
b) Khi nhiệt độ cơ thể, lượng đường, độ pH của máu… thay đổi quá mức bình thường thì cơ thể [[bị rối loạn, sinh bệnh|hoạt động tốt hơn]].
c) Các cơ quan như thận, gan, phổi, da hoạt động dưới sự điều khiển của hệ [[thần kinh và nội tiết|tiêu hóa|sinh dục]] để giữ cân bằng.
@ dh | Hoạt động 3. Đường huyết sau bữa ăn
de: Lượng đường glucose trong máu của một người khỏe mạnh.{{dh}}
a) Sau khi ăn, đường huyết [[tăng|giảm]] vì glucose từ [[ruột non|phổi|da]] được hấp thụ vào máu.
b) Sau khoảng 2 giờ, đường huyết [[trở về gần mức ban đầu|tiếp tục tăng|giảm về 0]].
c) Nhờ tuyến tụy tiết hormone [[insulin|testosterone|thyroxine]] giúp tế bào lấy glucose và gan dự trữ dưới dạng [[glycogen|protein|urea]].
@ ua | Hoạt động 4. Uric acid và bệnh gout
de: Chọn cụm từ thích hợp.
a) Uric acid là chất thải sinh ra khi cơ thể phân giải purine, có nhiều trong [[nội tạng động vật, hải sản|rau xanh|gạo]].
b) Bình thường uric acid được [[thận|dạ dày|tim]] thải ra ngoài theo nước tiểu.
c) Khi uric acid trong máu quá cao, tinh thể muối urate lắng đọng ở [[khớp|tóc|răng]] gây sưng, đau, gọi là bệnh [[gout|loãng xương|hen suyễn]].
PHAN II. Luyện tập
@ b1 | Bài 1. Đọc phiếu xét nghiệm
de: Kết quả xét nghiệm máu (lúc đói) của hai người.<div class="tkwrap"><table class="tk"><tr><th>Chỉ số</th><th>Bình thường</th><th>Ông An (nam)</th><th>Cô Bích (nữ)</th></tr><tr><td>Glucose (mmol/L)</td><td>3,9–6,4</td><td>9,2</td><td>5,1</td></tr><tr><td>Uric acid (mg/dL)</td><td>nam 2,5–7,0; nữ 1,5–6,0</td><td>6,0</td><td>7,8</td></tr></table></div>
a) Glucose của ông An [[cao hơn|thấp hơn|trong]] mức bình thường, ông có nguy cơ mắc bệnh [[đái tháo đường|gout|thiếu máu]].
b) Uric acid của ông An [[trong mức bình thường|cao hơn bình thường]].
c) Uric acid của cô Bích [[cao hơn|trong|thấp hơn]] mức bình thường, cô có nguy cơ mắc bệnh [[gout|đái tháo đường|suy tim]].
@ b2 | Bài 2. Cơ quan nào điều hòa?
de: Ghép mỗi chỉ số với cơ quan có vai trò chính giúp giữ ổn định.
= Lượng khí carbon dioxide trong máu => Phổi
= Lượng nước và muối khoáng trong máu => Thận
= Nhiệt độ cơ thể => Da
= Lượng đường trong máu => Tụy và gan
@ b3 | Bài 3. Trời nóng, uống ít nước
de: Một bạn chơi thể thao dưới nắng hai tiếng mà không uống nước, sau đó chóng mặt, khô miệng, nước tiểu vàng đậm. Giải thích dựa vào cân bằng môi trường trong.
mau: Ra nhiều mồ hôi làm cơ thể mất nước và muối khoáng, máu cô đặc hơn, môi trường trong mất cân bằng nên não và cơ hoạt động kém, gây chóng mặt, mệt.
mau: Cơ thể phản ứng bằng cảm giác khát và thận giữ nước lại nên nước tiểu ít, đậm màu. Bạn cần vào chỗ mát, uống nước hoặc oresol từng ngụm.
PHAN III. Vận dụng
@ vd | Bài 4. Phòng bệnh đái tháo đường và gout
de: Hãy đề xuất chế độ ăn uống, sinh hoạt giúp phòng hai bệnh trên.
mau: Phòng đái tháo đường: hạn chế đường, nước ngọt, tinh bột tinh chế; ăn nhiều rau; giữ cân nặng hợp lí; tập thể dục ít nhất 30 phút mỗi ngày; kiểm tra đường huyết định kì.
mau: Phòng gout: hạn chế nội tạng, hải sản, thịt đỏ, không uống rượu bia; uống đủ nước để thận thải uric acid; khám định kì.
=== cb | Bài tập cơ bản | Cơ bản | 30
? Môi trường trong của cơ thể gồm
+ máu, dịch mô, dịch bạch huyết
- máu, nước tiểu, mồ hôi
- dịch vị, dịch mật, dịch ruột
- nước bọt, nước mắt, máu
> Ba thành phần này liên hệ với nhau và bao quanh tế bào.
? Tế bào trao đổi chất với môi trường ngoài thông qua
+ môi trường trong
- lớp da
- lớp mỡ
- bộ xương
> Chất dinh dưỡng, oxygen vào máu, qua dịch mô rồi mới tới tế bào.
? Dịch mô được hình thành từ
+ huyết tương thấm qua thành mao mạch
- nước tiểu thấm qua bóng đái
- dịch vị của dạ dày
- mồ hôi
> Một phần huyết tương thấm qua thành mao mạch vào khe giữa các tế bào tạo thành dịch mô.
? Cân bằng môi trường trong là
+ duy trì sự ổn định các chỉ số của môi trường trong
- giữ cơ thể không chuyển động
- ăn và uống lượng bằng nhau
- giữ cho cân nặng không đổi
> Ví dụ nhiệt độ cơ thể quanh 37 °C, lượng đường trong máu ổn định.
? Lượng glucose trong máu lúc đói của người bình thường khoảng
+ 3,9–6,4 mmol/L
- 10–15 mmol/L
- 0–1 mmol/L
- 20–30 mmol/L
> Cao hơn mức này kéo dài là dấu hiệu của bệnh đái tháo đường.
? Hormone làm giảm đường huyết là
+ insulin
- glucagon
- adrenaline
- testosterone
> Insulin do tuyến tụy tiết ra, giúp glucose đi vào tế bào và được dự trữ ở gan.
? Bệnh gout liên quan đến chất nào tăng cao trong máu?
+ Uric acid
- Glucose
- Oxygen
- Calcium
> Tinh thể muối urate lắng đọng ở khớp gây sưng, đau.
? Người bệnh gout nên hạn chế
+ nội tạng động vật, hải sản, rượu bia
- rau xanh
- nước lọc
- gạo, khoai
> Các thực phẩm này chứa nhiều purine, làm tăng uric acid.
? Cơ quan giữ vai trò chính trong điều hòa lượng nước và muối khoáng là
+ thận
- dạ dày
- mũi
- xương
> Thận tăng hoặc giảm thải nước, muối khoáng theo nhu cầu cơ thể.
? Khi hoạt động mạnh, lượng CO₂ trong máu tăng, cơ thể phản ứng bằng cách
+ thở nhanh và sâu hơn
- thở chậm lại
- ngừng ra mồ hôi
- giảm nhịp tim
> Thở nhanh giúp thải CO₂, đưa chỉ số này về mức bình thường.
? Nhiệt độ cơ thể bình thường của người khoảng
+ 37 °C
- 30 °C
- 40 °C
- 25 °C
> Trên 38 °C là sốt, cần theo dõi và xử lí.
? Hai hệ cơ quan điều khiển việc giữ cân bằng môi trường trong là
+ thần kinh và nội tiết
- tiêu hóa và sinh dục
- vận động và hô hấp
- sinh dục và vận động
> Chúng nhận biết thay đổi và điều khiển các cơ quan phản ứng lại.
? Nếu môi trường trong mất cân bằng kéo dài thì
+ tế bào, cơ quan hoạt động rối loạn, sinh bệnh
- cơ thể khỏe mạnh hơn
- không ảnh hưởng gì
- cơ thể ngừng cần oxygen
> Tế bào chỉ hoạt động bình thường trong điều kiện ổn định.
? Trước khi lấy máu xét nghiệm đường huyết lúc đói, người bệnh cần
+ nhịn ăn khoảng 8 giờ
- ăn no
- uống nước ngọt
- chạy bộ
> Nếu ăn trước đó, glucose từ thức ăn làm kết quả tăng cao.
T Xét sơ đồ quan hệ giữa các thành phần của môi trường trong.{{sd}}
+ Máu không tiếp xúc trực tiếp với phần lớn tế bào. | Giữa máu và tế bào có dịch mô.
- Dịch bạch huyết không quay về máu. | Dịch bạch huyết đổ vào tĩnh mạch rồi về tim.
+ CO₂ từ tế bào vào dịch mô rồi vào máu. | Chiều mũi tên xanh trong sơ đồ.
- Nước tiểu là một phần của môi trường trong. | Nước tiểu được thải ra ngoài, không thuộc môi trường trong.
T Xét sự cân bằng đường huyết.
+ Sau bữa ăn đường huyết tăng rồi trở về bình thường. | Nhờ insulin và hoạt động của gan, tế bào.
- Người khỏe mạnh có đường huyết bằng nhau ở mọi thời điểm. | Đường huyết dao động trong một khoảng hẹp.
+ Khi đói, gan phân giải glycogen để bổ sung glucose cho máu. | Nhờ hormone glucagon của tuyến tụy.
- Đường huyết càng cao càng có nhiều năng lượng, càng tốt. | Đường huyết cao kéo dài làm hỏng mạch máu, thận, mắt.
T Xét phiếu xét nghiệm của một người đàn ông: glucose 5,4 mmol/L (bình thường 3,9–6,4); uric acid 8,1 mg/dL (bình thường 2,5–7,0).
+ Chỉ số glucose bình thường. | 5,4 nằm trong khoảng 3,9–6,4.
+ Chỉ số uric acid cao. | 8,1 lớn hơn 7,0.
- Người này chắc chắn đã mắc bệnh đái tháo đường. | Glucose bình thường nên không có dấu hiệu này.
- Người này nên ăn nhiều tim, gan, lòng lợn. | Các món này làm uric acid tăng thêm.
E Môi trường trong gồm những thành phần nào? Nêu vai trò của môi trường trong.
> Gồm máu, dịch mô và dịch bạch huyết.
> Vai trò: là nơi trung gian giúp tế bào trao đổi chất với môi trường ngoài và tạo điều kiện ổn định cho tế bào hoạt động.
E Cân bằng môi trường trong là gì? Lấy hai ví dụ.
> Là sự duy trì ổn định các điều kiện, thành phần của môi trường trong.
> Ví dụ: nhiệt độ cơ thể giữ khoảng 37 °C dù trời nóng hay lạnh; lượng glucose trong máu được giữ trong khoảng 3,9–6,4 mmol/L.
E Vì sao khi đi khám sức khỏe, bác sĩ thường yêu cầu xét nghiệm máu?
> Máu là thành phần của môi trường trong, liên hệ với mọi cơ quan. Các chỉ số trong máu thay đổi khi cơ quan hoạt động không bình thường. Nhờ xét nghiệm, bác sĩ phát hiện sớm bệnh như thiếu máu, đái tháo đường, gout, viêm nhiễm.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Đường huyết của ba người sau khi uống nước đường 2 giờ: X 5,6; Y 7,0; Z 13,5 mmol/L. Mức bình thường sau 2 giờ là dưới 7,8 mmol/L. Người có nguy cơ đái tháo đường là
+ Z
- X
- Y
- cả ba
> 13,5 lớn hơn 7,8. Cơ thể Z không đưa được đường huyết về bình thường.
? Dựa vào đồ thị sau, đường huyết cao nhất vào lúc nào?{{dh}}
+ Khoảng 1 giờ sau ăn
- Ngay khi bắt đầu ăn
- 2 giờ sau ăn
- 3 giờ sau ăn
> Điểm cao nhất của đồ thị ứng với 1 giờ, khoảng 7,5 mmol/L.
? Người bị tiêu chảy nặng cần uống oresol chứ không chỉ uống nước lọc vì
+ cơ thể mất cả nước và muối khoáng
- nước lọc làm tăng đường huyết
- oresol có kháng sinh
- nước lọc làm tiêu chảy nặng hơn
> Oresol bù cả nước, muối khoáng và glucose, giúp khôi phục cân bằng.
? Nhảy từ nơi nóng vào phòng rất lạnh, da nổi gai ốc, run cơ. Phản ứng run có tác dụng
+ tạo thêm nhiệt cho cơ thể
- làm mát cơ thể
- tăng đường huyết
- thải chất độc
> Cơ co liên tục sinh nhiệt giúp giữ nhiệt độ cơ thể ổn định.
? Một người nhịn ăn cả ngày mà đường huyết vẫn ở mức 4,2 mmol/L. Nguyên nhân là
+ gan phân giải glycogen thành glucose đưa vào máu
- thận tạo ra glucose từ nước tiểu
- người đó không dùng năng lượng
- máy đo bị sai
> Gan là kho dự trữ giúp giữ đường huyết ổn định khi đói.
? Bơm tim, lọc thận, thông khí phổi đều phối hợp để giữ môi trường trong. Khi thận suy, chỉ số nào trong máu tăng rõ?
+ Urea
- Oxygen
- Hemoglobin
- Vitamin C
> Urea là chất thải được thận lọc ra. Thận suy thì urea tích tụ trong máu.
? Cơ chế nào sau đây giống với cách cơ thể giữ cân bằng?
+ Máy lạnh tự tắt khi phòng đủ lạnh, tự bật khi phòng nóng lên
- Nước chảy từ trên cao xuống
- Xe trôi xuống dốc nhanh dần
- Pin dùng lâu thì hết điện
> Hệ thống nhận biết sự thay đổi và phản ứng ngược lại để đưa về mức ổn định.
? Người leo núi cao thở nhanh, tim đập nhanh trong những ngày đầu. Đó là phản ứng để
+ bù lại lượng oxygen ít trong không khí loãng
- giảm lượng máu trong cơ thể
- làm mát cơ thể
- thải bớt nước
> Cơ thể tăng lấy và vận chuyển oxygen để giữ oxygen trong máu ở mức cần thiết.
T Kết quả đo đường huyết của một bệnh nhân đái tháo đường (mmol/L): trước khi tiêm insulin 14,0; sau 2 giờ 7,2; quên ăn và sau 4 giờ 3,0.
+ Insulin làm đường huyết giảm 6,8 mmol/L sau 2 giờ. | 14,0 − 7,2 = 6,8.
+ Sau 4 giờ người này bị hạ đường huyết. | 3,0 thấp hơn 3,9.
- Khi thấy run tay, vã mồ hôi do hạ đường huyết, nên tiêm thêm insulin. | Cần uống nước đường hoặc ăn kẹo ngay, tiêm thêm insulin rất nguy hiểm.
- Người bệnh không cần theo dõi chế độ ăn vì đã có thuốc. | Ăn uống, vận động và thuốc phải phối hợp với nhau.
T Bốn bạn đo nhiệt độ cơ thể và nhiệt độ phòng: phòng 18 °C, 25 °C, 30 °C, 36 °C; nhiệt độ cơ thể lần lượt 36,8; 36,9; 37,0; 37,1 °C.
+ Nhiệt độ cơ thể gần như không đổi dù nhiệt độ phòng thay đổi nhiều. | Phòng thay đổi 18 °C, cơ thể chỉ thay đổi 0,3 °C.
+ Da và mạch máu dưới da tham gia giữ ổn định nhiệt độ. | Toát mồ hôi, dãn mạch khi nóng; co mạch khi lạnh.
- Ở phòng 36 °C cơ thể không cần tỏa nhiệt. | Cơ thể luôn sinh nhiệt nên vẫn phải tỏa nhiệt, chủ yếu qua mồ hôi.
- Số liệu chứng tỏ cơ thể người không cân bằng được nhiệt độ. | Số liệu chứng tỏ điều ngược lại.
S Trong 100 ml máu có 90 mg glucose. Một người có 5 lít máu thì tổng lượng glucose trong máu là bao nhiêu gam?
= 4,5 | g | 90*50/1000
> 5 lít = 5 000 ml, gấp 50 lần 100 ml. Lượng glucose: 90 · 50 = 4 500 (mg), tức là 4,5 g.
S Một người đo uric acid được 9,1 mg/dL, sau điều trị còn 5,6 mg/dL. Chỉ số giảm bao nhiêu mg/dL?
= 3,5 | mg/dL | 9.1-5.6
> 9,1 − 5,6 = 3,5 (mg/dL).
E Vẽ hoặc mô tả bằng mũi tên cách cơ thể điều hòa khi đường huyết tăng sau bữa ăn.
> Ăn cơm → đường huyết tăng → tuyến tụy tiết insulin → tế bào lấy glucose vào, gan chuyển glucose thành glycogen dự trữ → đường huyết giảm về mức bình thường → tụy giảm tiết insulin.
E Bố bạn Trí 45 tuổi, hay nhậu, ăn nhiều lòng và hải sản, gần đây ngón chân cái sưng đỏ, đau dữ dội ban đêm. Em nghĩ tới bệnh gì? Khuyên bố bạn Trí thế nào?
> Dấu hiệu giống bệnh gout do uric acid trong máu cao. Nội tạng, hải sản chứa nhiều purine; rượu bia làm tăng tạo và giảm thải uric acid.
> Khuyên: đi khám và xét nghiệm uric acid, dùng thuốc theo đơn; ngừng rượu bia; hạn chế nội tạng, hải sản, thịt đỏ; uống đủ nước; giữ cân nặng hợp lí.
E Vì sao người sốt cao, tiêu chảy, mất máu nhiều đều nguy hiểm đến tính mạng? Hãy giải thích chung bằng khái niệm cân bằng môi trường trong.
> Sốt cao làm nhiệt độ cơ thể vượt mức bình thường; tiêu chảy làm mất nước, muối khoáng; mất máu làm giảm thể tích máu và lượng oxygen tới tế bào.
> Cả ba đều làm các chỉ số của môi trường trong lệch quá xa mức ổn định, cơ thể không kịp điều hòa. Tế bào não, tim hoạt động rối loạn nên nguy hiểm đến tính mạng. Cần cấp cứu kịp thời.
""", hinh=dict(sd=sd(), dh=__import__("khtn8_bai27").do_thi([(0, 5), (.5, 6.6), (1, 7.5), (1.5, 6.4), (2, 5.4), (3, 5)], "Thời gian sau ăn (giờ)", "Đường huyết (mmol/L)", 3.2, 8.5, [0, 1, 2, 3], [2, 4, 6, 8])))
