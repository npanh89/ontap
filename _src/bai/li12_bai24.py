from li12 import bai
B = bai(24, "Công nghiệp hạt nhân", "🏭", """
🏭 | Nhà máy điện hạt nhân | Lò phản ứng, nguyên tắc hoạt động, chất thải
🏥 | Y học hạt nhân | Chẩn đoán bằng chất đánh dấu, xạ trị
🌾 | Sinh học, thực phẩm | Gây đột biến giống cây, chiếu xạ bảo quản
⚖️ | Lợi ích và rủi ro | An toàn, xử lí chất thải phóng xạ
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Nhà máy điện hạt nhân
{{khoi("Lò phản ứng/(phân hạch)", "Bộ sinh hơi", "Tuabin", "Máy phát điện")}}
: a) Nhà máy điện hạt nhân hiện nay dùng năng lượng từ phản ứng [[phân hạch|tổng hợp hạt nhân|hóa học]] có điều khiển.
: b) Chuỗi biến đổi năng lượng: năng lượng hạt nhân → [[nhiệt năng|quang năng|hóa năng]] → [[cơ năng|hóa năng|quang năng]] → điện năng.
: c) Các thanh điều khiển (chứa boron hoặc cadmium) dùng để [[hấp thụ bớt neutron|sinh thêm neutron|làm nóng nước]].
: d) Chất làm chậm (ví dụ nước) dùng để [[giảm tốc độ neutron|tăng tốc độ neutron|hấp thụ hết tia γ]].
: e) Lò hoạt động ổn định khi hệ số nhân neutron k [[bằng 1|lớn hơn 1|nhỏ hơn 1]].
@ Hoạt động 2. Ưu điểm và hạn chế
: a) Khi vận hành, nhà máy điện hạt nhân [[hầu như không thải khí CO₂|thải nhiều CO₂|thải nhiều khói bụi than]].
: b) Từ một lượng nhiên liệu [[rất nhỏ|rất lớn]] có thể thu được năng lượng rất lớn.
: c) Chất thải phóng xạ có thể chứa đồng vị sống lâu như ⁹⁰Sr, ¹³⁷Cs (chu kì bán rã khoảng [[30 năm|30 ngày|30 giây]]) nên phải lưu giữ [[hàng trăm năm trở lên|vài ngày|vài tháng]].
@ Hoạt động 3. Y học hạt nhân
: a) Trong chẩn đoán, người ta đưa vào cơ thể [[dược chất phóng xạ|chất nhuộm màu|thuốc kháng sinh]] rồi dùng thiết bị ghi nhận [[tia phóng xạ|sóng âm|ánh sáng nhìn thấy]] để theo dõi sự phân bố của nó.
: b) Chất dùng để chẩn đoán nên có chu kì bán rã [[ngắn (vài giờ đến vài ngày)|rất dài (hàng nghìn năm)]] để bệnh nhân [[nhận ít liều phóng xạ|phải nằm viện lâu]].
: c) Trong điều trị ung thư, tia phóng xạ dùng để [[tiêu diệt tế bào ung thư|nuôi tế bào khỏe|giảm đau tức thời]].
@ Hoạt động 4. Các ứng dụng khác
% gây đột biến gene để chọn giống mới | tiệt trùng, kéo dài thời gian bảo quản | theo dõi đường đi của chất trong cây | dò khuyết tật trong vật đúc, mối hàn
* Chiếu xạ hạt giống :: gây đột biến gene để chọn giống mới
* Chiếu xạ thực phẩm :: tiệt trùng, kéo dài thời gian bảo quản
* Nguyên tử đánh dấu :: theo dõi đường đi của chất trong cây
* Chụp ảnh bằng tia γ :: dò khuyết tật trong vật đúc, mối hàn
! thực phẩm chiếu xạ đúng quy định không trở thành chất phóng xạ.
@@ II. Vận dụng
@w Hoạt động 5. So sánh nhiệt điện than và điện hạt nhân
Nêu hai điểm giống nhau và hai điểm khác nhau giữa nhà máy nhiệt điện than và nhà máy điện hạt nhân.
> Giống nhau: đều dùng nhiệt để đun nước thành hơi; hơi nước làm quay tuabin nối với máy phát điện. Khác nhau: nguồn nhiệt là than cháy (phản ứng hóa học) và phân hạch hạt nhân; nhà máy than thải nhiều CO₂, bụi, còn nhà máy hạt nhân hầu như không thải CO₂ khi vận hành nhưng tạo chất thải phóng xạ phải xử lí, lưu giữ lâu dài.
@w Hoạt động 6. Nêu ý kiến
Theo em, Việt Nam có nên phát triển điện hạt nhân không? Nêu ít nhất hai lí do ủng hộ và hai điều cần cân nhắc.
> Bài viết cần có lập luận hai phía. Lí do ủng hộ: nhu cầu điện tăng; nguồn điện ổn định, công suất lớn; giảm phát thải CO₂. Điều cần cân nhắc: an toàn lò phản ứng, nguy cơ sự cố; xử lí chất thải phóng xạ lâu dài; vốn đầu tư lớn; cần đội ngũ chuyên gia và khung pháp lí chặt chẽ. Kết luận tùy quan điểm nhưng phải dựa trên lí do đã nêu.
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Nhà máy điện hạt nhân hiện nay hoạt động dựa trên
= phản ứng phân hạch dây chuyền có điều khiển.
- phản ứng tổng hợp hạt nhân.
- phản ứng cháy của uranium với oxygen.
- sự phóng xạ tự nhiên của chì.
> Nhiên liệu thường dùng là uranium làm giàu ²³⁵U.
? Trong lò phản ứng hạt nhân, các thanh điều khiển có tác dụng
= hấp thụ neutron để điều chỉnh tốc độ phản ứng.
- phát ra neutron để bắt đầu phản ứng.
- dẫn điện ra ngoài.
- làm nhiên liệu dự trữ.
> Các thanh này chứa boron hoặc cadmium. Cắm sâu hơn thì phản ứng chậm lại.
? Chất làm chậm trong lò phản ứng có tác dụng
= làm giảm tốc độ của neutron để dễ gây phân hạch ²³⁵U.
- làm giảm nhiệt độ của tuabin.
- làm giảm độ phóng xạ của chất thải.
- làm chậm dòng nước trong ống.
> Nước thường, nước nặng hoặc than chì có thể làm chất làm chậm.
? Trong nhà máy điện hạt nhân, tuabin quay được là nhờ
= hơi nước có áp suất cao.
- dòng neutron.
- tia γ.
- lực từ của lò phản ứng.
> Nhiệt từ phân hạch đun nước thành hơi.
? Một ưu điểm của điện hạt nhân so với nhiệt điện than là
= hầu như không phát thải CO₂ khi vận hành.
- không tạo ra chất thải nguy hại.
- chi phí xây dựng rất thấp.
- không cần nước làm mát.
> Chất thải phóng xạ, chi phí xây dựng lớn và nhu cầu nước làm mát là các hạn chế.
? Khó khăn lớn khi xử lí chất thải hạt nhân là
= chất thải chứa đồng vị có chu kì bán rã dài, phải lưu giữ an toàn rất lâu.
- chất thải có khối lượng lớn hơn nhiều so với xỉ than.
- chất thải dễ cháy.
- chất thải không thể vận chuyển.
> Khối lượng chất thải hạt nhân nhỏ nhưng có độ phóng xạ cao.
? Trong y học hạt nhân, chất đánh dấu phóng xạ dùng để
= theo dõi sự phân bố và chuyển động của chất trong cơ thể.
- làm tăng nhiệt độ cơ thể.
- thay thế máu.
- tạo ra từ trường trong cơ thể.
> Tia phóng xạ phát ra được máy ghi nhận và dựng thành hình ảnh.
? Chất phóng xạ dùng để chẩn đoán trong cơ thể nên có chu kì bán rã
= ngắn, cỡ vài giờ đến vài ngày.
- rất dài, cỡ hàng triệu năm.
- đúng bằng tuổi bệnh nhân.
- càng dài càng tốt.
> Chu kì ngắn giúp chất phóng xạ nhanh chóng giảm hoạt tính sau khi chụp.
? Phương pháp xạ trị dùng tia phóng xạ để
= tiêu diệt hoặc kìm hãm tế bào ung thư.
- làm lành xương gãy.
- hạ sốt.
- bổ sung vitamin.
> Tia phóng xạ làm hỏng DNA của tế bào ung thư.
? Chiếu xạ thực phẩm nhằm
= diệt vi khuẩn, nấm mốc, kéo dài thời gian bảo quản.
- làm thực phẩm trở thành chất phóng xạ.
- làm tăng khối lượng thực phẩm.
- thay đổi hoàn toàn mùi vị thực phẩm.
> Thực phẩm chiếu xạ bằng tia γ không bị nhiễm phóng xạ.
? Trong nông nghiệp, tia phóng xạ được dùng để
= gây đột biến gene, chọn tạo giống cây trồng mới.
- thay thế ánh sáng Mặt Trời cho cây quang hợp.
- làm phân bón.
- tưới tiêu cho cây.
> Ví dụ nhiều giống lúa đột biến có năng suất cao, chịu sâu bệnh.
? Để kiểm tra khuyết tật trong một mối hàn đường ống thép dày, người ta dùng
= tia γ.
- tia α.
- ánh sáng nhìn thấy.
- tia β⁻.
> Tia γ xuyên qua được thép, chỗ rỗng làm ảnh đậm hơn.
? Lò phản ứng hoạt động ổn định với công suất không đổi khi hệ số nhân neutron
= k = 1.
- k nhỏ hơn 1.
- k lớn hơn 1.
- k = 0.
> Số phân hạch trong mỗi giây không đổi.
? Trong một nhà máy điện hạt nhân, lớp bê tông cốt thép rất dày bao quanh lò phản ứng dùng để
= ngăn tia phóng xạ và chất phóng xạ thoát ra môi trường.
- làm tăng tốc độ phản ứng.
- cung cấp neutron cho lò.
- làm nguội hơi nước.
> Đây là một trong nhiều lớp bảo vệ của nhà máy.
?ds Xét nhà máy điện hạt nhân.
+ Nhiệt từ phản ứng phân hạch được dùng để tạo hơi nước. > Hơi nước làm quay tuabin.
+ Cần hệ thống làm mát hoạt động cả sau khi dừng lò. > Các sản phẩm phân hạch vẫn phóng xạ và tỏa nhiệt.
- Lò phản ứng có thể nổ như bom nguyên tử vì dùng cùng nhiên liệu có độ làm giàu như nhau. > Nhiên liệu lò có tỉ lệ ²³⁵U thấp (khoảng 3–5%), không thể nổ như bom.
- Điện được tạo ra trực tiếp từ các neutron. > Điện do máy phát điện tạo ra theo hiện tượng cảm ứng điện từ.
?ds Xét ứng dụng của đồng vị phóng xạ trong y học.
+ Iodine-131 tập trung ở tuyến giáp nên dùng để chẩn đoán và điều trị bệnh tuyến giáp. > Tuyến giáp hấp thụ iodine.
+ Phải tính toán liều chiếu cẩn thận cho bệnh nhân. > Tia phóng xạ cũng làm hại tế bào lành.
- Chất đánh dấu phát tia α là lựa chọn tốt nhất để chụp ảnh từ bên ngoài cơ thể. > Tia α không ra khỏi cơ thể, thường dùng chất phát tia γ hoặc β⁺.
- Mọi kĩ thuật chụp ảnh y học đều dùng chất phóng xạ. > Siêu âm, cộng hưởng từ không dùng.
?ds Xét chiếu xạ trong đời sống.
+ Có thể khử khuẩn dụng cụ y tế bằng tia γ ngay cả khi đã đóng gói kín. > Tia γ xuyên qua bao bì.
- Ăn thực phẩm chiếu xạ đúng quy định làm cơ thể nhiễm phóng xạ. > Chiếu tia γ không làm thực phẩm trở thành nguồn phóng xạ.
+ Giống cây tạo ra bằng đột biến phóng xạ phải qua chọn lọc nhiều thế hệ. > Đột biến xảy ra ngẫu nhiên, chỉ một số ít có lợi.
- Nhân viên vận hành máy chiếu xạ không cần che chắn. > Phải có tường chắn và quy trình an toàn nghiêm ngặt.
?tl Trình bày nguyên tắc hoạt động của nhà máy điện hạt nhân.
> Trong lò phản ứng xảy ra phân hạch dây chuyền có điều khiển, tỏa nhiệt. Chất tải nhiệt (thường là nước áp suất cao) đưa nhiệt từ lò sang bộ sinh hơi, làm nước sôi thành hơi áp suất cao. Hơi nước làm quay tuabin nối với rôto máy phát điện, tạo ra điện. Hơi sau đó ngưng tụ thành nước và quay lại chu trình. Các thanh điều khiển hấp thụ neutron để giữ k = 1.
?tl Nêu ba ứng dụng của đồng vị phóng xạ ngoài việc phát điện và giải thích ngắn gọn.
> Ví dụ: (1) chẩn đoán bệnh: tiêm dược chất phóng xạ, máy ghi tia γ để dựng ảnh cơ quan; (2) xạ trị: dùng tia γ của ⁶⁰Co tiêu diệt tế bào ung thư; (3) xác định tuổi cổ vật bằng ¹⁴C; (4) chiếu xạ thực phẩm để diệt khuẩn; (5) chụp ảnh tia γ để tìm khuyết tật kim loại.
# lt | Luyện tập: tính toán trong công nghiệp hạt nhân | Trung bình | 40
? Một lò phản ứng có công suất nhiệt 1600 MW, mỗi phân hạch tỏa 3,2·10⁻¹¹ J. Số phân hạch trong mỗi giây là
= 5·10¹⁹. ## 1.6e9/3.2e-11
- 5·10¹⁶.
- 2·10¹⁹.
- 5·10²¹.
> 1,6·10⁹ : 3,2·10⁻¹¹ = 5·10¹⁹.
? Nhà máy có công suất điện 1000 MW, hiệu suất 32%. Công suất nhiệt của lò là
= 3125 MW. ## 1000/.32
- 320 MW.
- 1320 MW.
- 2125 MW.
> P = 1000 : 0,32 = 3125 MW.
? Cesium-137 có chu kì bán rã 30 năm. Sau 90 năm, phần còn lại trong chất thải là
= 12,5%. ## 100/8
- 33,3%.
- 25%.
- 6,25%.
> 3 chu kì bán rã: 1/8.
? Để lượng ⁹⁰Sr (T ≈ 29 năm) trong chất thải giảm còn dưới 1/1000, cần lưu giữ ít nhất khoảng
= 290 năm. ## 29*10
- 29 năm.
- 100 năm.
- 29 000 năm.
> 2¹⁰ = 1024 nên cần khoảng 10 chu kì bán rã.
? Khi 1 kg ²³⁵U phân hạch hết tỏa năng lượng khoảng 8,2·10¹³ J. Khối lượng than có năng suất tỏa nhiệt 2,7·10⁷ J/kg cần đốt để có năng lượng tương đương khoảng
= 3 040 tấn. ## 8.2e13/2.7e7/1000
- 30 tấn.
- 300 tấn.
- 3 triệu tấn.
> 8,2·10¹³ : 2,7·10⁷ ≈ 3,04·10⁶ kg = 3040 tấn.
? Khi cắm sâu thêm các thanh điều khiển vào lò phản ứng thì
= số neutron giảm, công suất lò giảm.
- số neutron tăng, công suất lò tăng.
- số neutron không đổi.
- nhiên liệu nóng chảy ngay.
> Thanh điều khiển hấp thụ nhiều neutron hơn.
? Trong chụp PET, positron phát ra gặp electron trong cơ thể thì hủy cặp, tạo ra hai photon γ. Mỗi photon có năng lượng khoảng
= 0,511 MeV.
- 1,02 MeV.
- 931,5 MeV.
- 0,255 MeV.
> Tổng năng lượng nghỉ của electron và positron là 2 · 0,511 MeV, chia đều cho hai photon bay ngược chiều nhau.
? Nguồn ⁶⁰Co của máy xạ trị có chu kì bán rã 5,27 năm. Sau bao lâu thì độ phóng xạ của nguồn giảm còn một nửa và cần tăng thời gian chiếu lên gấp đôi?
= 5,27 năm.
- 10,54 năm.
- 2,64 năm.
- 1 năm.
> Độ phóng xạ giảm một nửa sau một chu kì bán rã, nên muốn cùng liều phải chiếu lâu gấp đôi.
? Một nhà máy dùng nguồn β để kiểm soát độ dày tấm nhôm: máy đếm đặt phía bên kia tấm nhôm. Khi số xung đếm được tăng lên thì
= tấm nhôm đang mỏng hơn mức yêu cầu.
- tấm nhôm đang dày hơn mức yêu cầu.
- nguồn phóng xạ mạnh lên.
- máy bị hỏng.
> Tấm nhôm mỏng hấp thụ ít tia β hơn nên số xung tăng.
? Không dùng nguồn α để đo độ dày tấm nhôm như trên vì
= tia α bị chặn hoàn toàn bởi lá nhôm mỏng.
- tia α đi qua nhôm không bị hấp thụ.
- tia α làm nhôm tan chảy.
- tia α không đếm được bằng máy.
> Không có tia α nào đi qua nên không so sánh được độ dày.
? Một trạm dùng ²³⁸Pu (chu kì bán rã 88 năm) làm nguồn điện cho tàu vũ trụ. Ưu điểm chính so với pin Mặt Trời khi bay rất xa Mặt Trời là
= không phụ thuộc vào ánh sáng Mặt Trời và hoạt động nhiều chục năm.
- không tỏa nhiệt.
- có khối lượng bằng 0.
- không phát ra tia phóng xạ.
> Nhiệt do phóng xạ α được biến đổi thành điện.
?ds Nhà máy điện hạt nhân có công suất điện 1200 MW, hiệu suất 33%.
+ Công suất nhiệt khoảng 3636 MW. > 1200 : 0,33. ## abs(1200/.33-3636)<1
+ Công suất nhiệt thải ra môi trường khoảng 2436 MW. > 3636 − 1200. ## abs(1200/.33-1200-2436)<1
- Mỗi ngày nhà máy cung cấp khoảng 1,2 triệu kWh. > 1 200 000 kW · 24 h = 28,8 triệu kWh. ## 1.2e6*24<2e6
- Nhiệt thải này do tia phóng xạ thoát ra ngoài. > Là nhiệt truyền cho nước làm mát ở bộ ngưng tụ.
?ds Bệnh nhân được tiêm ¹⁸F (T = 110 phút, phóng xạ β⁺) có độ phóng xạ 360 MBq để chụp PET.
+ Hạt nhân con của ¹⁸F là ¹⁸O. > Z giảm từ 9 xuống 8.
+ Sau 220 phút, độ phóng xạ còn 90 MBq (bỏ qua đào thải). > 2 chu kì bán rã. ## 360/4==90
- Cần sản xuất ¹⁸F trước khi chụp vài tuần. > Sau vài tuần ¹⁸F phân rã gần hết, phải sản xuất gần nơi chụp và dùng trong ngày.
+ Sau 11 giờ, độ phóng xạ còn khoảng 5,6 MBq. > 660 phút = 6T: 360 : 64. ## abs(360/64-5.6)<.05
?ds So sánh phát điện từ 1 kg ²³⁵U (tỏa 8,2·10¹³ J, hiệu suất 30%) và từ than (2,5·10⁷ J/kg, hiệu suất 40%).
+ 1 kg ²³⁵U cho điện năng khoảng 2,5·10¹³ J. > 0,3 · 8,2·10¹³. ## abs(.3*8.2e13-2.46e13)<1e12
+ 1 kg than cho điện năng 10⁷ J. > 0,4 · 2,5·10⁷. ## abs(.4*2.5e7-1e7)<1
- Để thay 1 kg ²³⁵U cần khoảng 25 tấn than. > 2,46·10¹³ : 10⁷ ≈ 2,5·10⁶ kg = 2500 tấn. ## abs(2.46e13/1e7/1000-25)<5
- Đốt than không thải ra chất nào gây hại. > Thải CO₂, bụi mịn, SO₂.
?so Một lò phản ứng tiêu thụ 3 kg ²³⁵U mỗi ngày. Mỗi kilôgam tỏa 8,2·10¹³ J. Công suất nhiệt của lò bằng bao nhiêu MW (làm tròn đến hàng đơn vị)? | round(3*8.2e13/86400/1e6) | MW
> P = 2,46·10¹⁴ : 86 400 ≈ 2,847·10⁹ W ≈ 2847 MW.
?so Nguồn phóng xạ dùng khử trùng có độ phóng xạ ban đầu 1200 TBq, chu kì bán rã 5,3 năm. Sau 15,9 năm độ phóng xạ còn bao nhiêu TBq? | 150 | TBq
> 15,9 : 5,3 = 3 chu kì, 1200 : 8 = 150 TBq.
?so Một nhà máy điện hạt nhân có công suất điện 1050 MW, công suất nhiệt 3000 MW. Hiệu suất bằng bao nhiêu phần trăm? | 35 | %
> H = 1050 : 3000 = 0,35 = 35%.
?so Cường độ tia γ giảm một nửa khi qua mỗi 5 cm bê tông. Để cường độ giảm 64 lần cần lớp bê tông dày bao nhiêu xentimét? | 30 | cm
> 64 = 2⁶ nên cần 6 lớp, 6 · 5 = 30 cm.
# vd | Vận dụng, nâng cao | Nâng cao | 30
? Nước thải phóng xạ của bệnh viện chứa ¹³¹I (T = 8 ngày) được giữ trong bể chứa trước khi xả để độ phóng xạ giảm còn dưới 1% ban đầu. Thời gian giữ tối thiểu khoảng
= 54 ngày. ## round(8*ln(100)/ln(2)+.5)
- 16 ngày.
- 8 ngày.
- 100 ngày.
> 2^(−t/8) = 0,01 nên t = 8 · log₂100 ≈ 8 · 6,64 ≈ 53 ngày, chọn 54 ngày để dưới 1%.
? Lò phản ứng đang chạy ổn định. Nếu hệ số nhân tăng lên 1,001 và mỗi thế hệ neutron kéo dài 0,1 s thì sau 100 s, công suất tăng khoảng
= 2,7 lần. ## 1.001**1000
- 1,1 lần.
- 100 lần.
- 1000 lần.
> Số thế hệ: 100 : 0,1 = 1000. 1,001¹⁰⁰⁰ ≈ 2,72. Vì vậy phải điều chỉnh thanh điều khiển kịp thời.
? Trong sự cố nhà máy điện hạt nhân, người dân gần đó có thể được phát viên iodine bền (¹²⁷I) để uống nhằm
= làm tuyến giáp bão hòa iodine, giảm hấp thụ ¹³¹I phóng xạ.
- trung hòa mọi tia phóng xạ trong cơ thể.
- làm giảm chu kì bán rã của ¹³¹I.
- chữa bỏng do tia γ.
> Chỉ uống khi có hướng dẫn của cơ quan y tế.
? Dầu chảy trong đường ống dài chôn ngầm bị rò rỉ. Cách tìm chỗ rò bằng đồng vị phóng xạ là
= pha vào dầu một lượng nhỏ đồng vị phát tia γ có chu kì bán rã ngắn rồi đo cường độ tia dọc đường ống.
- pha vào dầu đồng vị phát tia α có chu kì bán rã rất dài.
- chiếu tia γ vào đường ống để ống sáng lên.
- đun nóng đường ống bằng phản ứng phân hạch.
> Chỗ rò có dầu thấm ra đất nên cường độ tia γ cao hơn. Chu kì ngắn để không gây ô nhiễm lâu dài.
?ds Nhà máy điện hạt nhân công suất điện 1000 MW, hiệu suất 35%, mỗi phân hạch ²³⁵U tỏa 200 MeV = 3,2·10⁻¹¹ J, N_A = 6,02·10²³ mol⁻¹.
+ Mỗi giây có khoảng 8,9·10¹⁹ phân hạch. > 10⁹ : 0,35 : 3,2·10⁻¹¹. ## abs(1e9/.35/3.2e-11-8.93e19)<1e17
+ Mỗi ngày phân hạch khoảng 3 kg ²³⁵U. > 8,93·10¹⁹ · 86 400 : 6,02·10²³ · 235 ≈ 3010 g. ## abs(1e9/.35/3.2e-11*86400/6.02e23*.235-3.01)<.02
- Nếu nhiên liệu chứa 4% ²³⁵U thì mỗi ngày dùng khoảng 12 kg nhiên liệu. > 3 : 0,04 = 75 kg. ## abs(3/.04-12)<1
- Nhà máy nhiệt điện than cùng công suất thải ít CO₂ hơn. > Thải nhiều hơn rất nhiều.
?ds Bác sĩ dùng nguồn ⁶⁰Co xạ trị từ bên ngoài cơ thể, chiếu từ nhiều hướng vào khối u.
+ Chiếu từ nhiều hướng để khối u nhận liều lớn, mô lành nhận liều nhỏ. > Các chùm tia cắt nhau ở khối u.
- Sau khi xạ trị ngoài, cơ thể bệnh nhân trở thành nguồn phóng xạ. > Tia γ đi qua hoặc bị hấp thụ, không để lại chất phóng xạ.
+ Khi nguồn cũ đi, thời gian mỗi lần chiếu phải tăng lên. > Độ phóng xạ của nguồn giảm theo thời gian.
- Kĩ thuật viên có thể đứng trong phòng khi máy đang chiếu. > Phải ở ngoài phòng có tường chắn.
?so Một bệnh nhân được tiêm ⁹⁹ᵐTc (T = 6 giờ) có độ phóng xạ 480 MBq. Ngoài phân rã, cơ thể đào thải làm lượng chất giảm một nửa sau mỗi 12 giờ. Sau 12 giờ, độ phóng xạ trong cơ thể còn bao nhiêu MBq? | 480/4/2 | MBq
> Do phân rã còn 1/4, do đào thải còn 1/2: 480 · 1/4 · 1/2 = 60 MBq.
?so Nguồn ²³⁸Pu trên tàu vũ trụ có công suất nhiệt ban đầu 2400 W, chu kì bán rã 88 năm. Sau 44 năm, công suất nhiệt còn bao nhiêu oát (làm tròn đến hàng đơn vị)? | round(2400/2**.5) | W
> P = 2400 · 2^(−0,5) ≈ 1697 W.
?so Nhà máy điện hạt nhân công suất điện 1000 MW chạy liên tục một năm (8760 giờ) với hệ số công suất 90%. Điện năng cung cấp bằng bao nhiêu tỉ kWh (làm tròn đến hàng phần trăm)? | round(1e6*8760*.9/1e9,2) | tỉ kWh
> 10⁶ kW · 8760 h · 0,9 = 7,884·10⁹ kWh ≈ 7,88 tỉ kWh.
?tl Giải thích vì sao sau khi dừng phản ứng dây chuyền, lò phản ứng vẫn phải được làm mát, và hậu quả nếu mất hệ thống làm mát.
> Dừng phản ứng dây chuyền chỉ làm ngừng phân hạch. Các sản phẩm phân hạch trong nhiên liệu vẫn tiếp tục phóng xạ và tỏa nhiệt (lúc mới dừng khoảng vài phần trăm công suất lò). Nếu không làm mát, nhiệt độ tăng cao làm thanh nhiên liệu nóng chảy, nước bị phân hủy sinh ra hydrogen có thể gây nổ, chất phóng xạ thoát ra môi trường, như sự cố Fukushima năm 2011.
?tl Chọn đồng vị phù hợp (²⁴Na: β⁻ và γ, T = 15 giờ; ²⁴¹Am: α, T = 432 năm; ⁶⁰Co: β⁻ và γ, T = 5,27 năm) cho các việc: (a) tìm chỗ rò rỉ ống nước ngầm, (b) máy báo khói, (c) khử khuẩn dụng cụ y tế. Giải thích.
> (a) ²⁴Na: tia γ xuyên qua đất để đo được, chu kì bán rã ngắn nên không gây ô nhiễm lâu. (b) ²⁴¹Am: tia α ion hóa không khí mạnh, bị chặn bởi vỏ máy nên an toàn, chu kì dài nên dùng được lâu. (c) ⁶⁰Co: tia γ mạnh, xuyên qua bao bì để diệt khuẩn, chu kì vài năm nên nguồn dùng được lâu.
""")
