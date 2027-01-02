from thpt import bai
B = bai("sinh10", 21, "Trao đổi chất, sinh trưởng và sinh sản ở vi sinh vật", "📈", """
⚗️ | Tổng hợp và phân giải | Ở vi sinh vật
📈 | Sinh trưởng của quần thể | Bốn pha, thời gian thế hệ
🌡️ | Yếu tố ảnh hưởng | Vật lí, hóa học, kháng sinh
🌱 | Hình thức sinh sản | Phân đôi, bào tử, nảy chồi
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Tổng hợp hay phân giải?
% Tổng hợp | Phân giải
* Vi khuẩn lam tạo glucose từ `CO2` và nước :: Tổng hợp
* Nấm mốc tiết enzyme biến tinh bột thành glucose :: Phân giải
* Nối các amino acid thành protein :: Tổng hợp
* Vi khuẩn lactic biến đường thành lactic acid :: Phân giải
! tổng hợp cần năng lượng; phân giải tạo ra năng lượng và nguyên liệu.
@ Hoạt động 2. Đường cong sinh trưởng
Nuôi cấy vi khuẩn trong bình kín, không bổ sung dinh dưỡng.<br>{{sinh_truong()}}
% Pha tiềm phát | Pha lũy thừa | Pha cân bằng | Pha suy vong
* Pha (1): số tế bào gần như chưa tăng, vi khuẩn thích nghi :: Pha tiềm phát
* Pha (2): số tế bào tăng theo cấp số nhân :: Pha lũy thừa
* Pha (3): số tế bào sinh ra bằng số tế bào chết đi :: Pha cân bằng
* Pha (4): số tế bào chết nhiều hơn số sinh ra :: Pha suy vong
! đây là nuôi cấy không liên tục. Nuôi cấy liên tục thì bổ sung dinh dưỡng và lấy bớt sản phẩm thường xuyên.
@ Hoạt động 3. Thời gian thế hệ
: a) Thời gian thế hệ (g) là thời gian để số tế bào của quần thể [[tăng gấp đôi|tăng gấp mười|giảm một nửa]].
: b) Nếu n là số lần phân chia thì số tế bào sau thời gian t là [[Nt = N₀ · 2ⁿ|Nt = N₀ · n²|Nt = N₀ + 2n]].
: c) Số lần phân chia trong thời gian t là [[n = t : g|n = t · g|n = g : t]].
: d) E. coli có g = 20 phút thì sau 1 giờ phân chia [[3 lần|2 lần|20 lần]].
@ Hoạt động 4. Các yếu tố ảnh hưởng và ứng dụng
% Nhiệt độ | Độ ẩm | Độ pH | Áp suất thẩm thấu | Bức xạ
* Giữ thịt cá trong ngăn đá :: Nhiệt độ
* Phơi khô thóc, sấy khô trái cây :: Độ ẩm
* Ngâm dưa chuột trong giấm :: Độ pH
* Ướp cá bằng muối, làm mứt bằng đường :: Áp suất thẩm thấu
* Khử trùng phòng mổ bằng đèn cực tím :: Bức xạ
@ Hoạt động 5. Hình thức sinh sản
% Phân đôi | Nảy chồi | Bào tử
* Vi khuẩn E. coli tạo vách ngăn, chia thành hai tế bào :: Phân đôi
* Tế bào nấm men mọc ra tế bào con ở một phía :: Nảy chồi
* Nấm mốc Penicillium phát tán các hạt nhỏ ở đầu sợi nấm :: Bào tử
! nội bào tử của vi khuẩn không phải hình thức sinh sản mà giúp vi khuẩn sống sót khi gặp điều kiện bất lợi.
@@ II. Luyện tập
@ Bài 1. Tính nhanh
Một quần thể vi khuẩn có g = 30 phút, ban đầu có 100 tế bào, đang ở pha lũy thừa.
: a) Sau 2 giờ, số lần phân chia là [[4|2|6]].
: b) Sau 2 giờ, số tế bào là [[1 600|800|400]].
: c) Để có 6 400 tế bào cần [[3 giờ|4 giờ|6 giờ]].
@ Bài 2. Kháng sinh
: a) Kháng sinh là chất có khả năng [[ức chế hoặc tiêu diệt vi khuẩn một cách chọn lọc|tiêu diệt mọi loại virus|làm vi khuẩn sinh sản nhanh hơn]].
: b) Kháng sinh không có tác dụng với bệnh do [[virus|vi khuẩn|xoắn khuẩn]].
: c) Dùng kháng sinh không đủ liều làm tăng nguy cơ vi khuẩn [[kháng thuốc|biến thành virus|mất khả năng sinh sản]].
@w Bài 3. Vì sao trong nuôi cấy không liên tục lại có pha suy vong?
Trả lời ngắn gọn.
> Môi trường không được bổ sung nên chất dinh dưỡng cạn dần, chất độc hại do vi khuẩn thải ra tích lũy ngày càng nhiều. Số tế bào chết vượt số tế bào sinh ra nên quần thể giảm.
@@ III. Vận dụng
@w Bài 4. Bảo quản thực phẩm ở nhà
Chọn ba cách bảo quản thực phẩm gia đình em hay dùng, giải thích cơ sở khoa học.
> Ví dụ: để tủ lạnh 4 °C (nhiệt độ thấp làm chậm phản ứng sinh hóa, kìm hãm vi sinh vật); phơi khô cá, mực (thiếu nước vi sinh vật không sinh trưởng được); muối dưa, ngâm giấm (pH thấp ức chế nhiều vi khuẩn gây thối); ướp muối, đường (áp suất thẩm thấu cao gây co nguyên sinh).
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Sinh trưởng của quần thể vi sinh vật là
= sự tăng số lượng tế bào của quần thể
- sự tăng kích thước của một tế bào
- sự tăng số loài trong môi trường
- sự tăng thể tích của môi trường nuôi
> Vì tế bào vi sinh vật rất nhỏ nên người ta xét ở mức quần thể.
? Thời gian thế hệ của quần thể vi khuẩn là
= thời gian để số tế bào của quần thể tăng gấp đôi
- thời gian sống của một tế bào
- thời gian để quần thể đạt pha cân bằng
- thời gian của toàn bộ bốn pha sinh trưởng
> Kí hiệu là g.
? Thứ tự các pha sinh trưởng trong nuôi cấy không liên tục là
= tiềm phát → lũy thừa → cân bằng → suy vong
- lũy thừa → tiềm phát → cân bằng → suy vong
- tiềm phát → cân bằng → lũy thừa → suy vong
- suy vong → tiềm phát → lũy thừa → cân bằng
> Còn gọi là pha lag, log, cân bằng, suy vong.
? Ở pha nào vi khuẩn phân chia mạnh nhất, số lượng tăng theo cấp số nhân?
= Pha lũy thừa
- Pha tiềm phát
- Pha cân bằng
- Pha suy vong
> Lúc này dinh dưỡng dồi dào, chất độc còn ít.
? Ở pha cân bằng, số lượng tế bào sống của quần thể không đổi vì
= số tế bào sinh ra bằng số tế bào chết đi
- không có tế bào nào sinh ra hoặc chết đi
- tất cả tế bào đều ở dạng bào tử
- dinh dưỡng được bổ sung liên tục
> Trao đổi chất và phân chia vẫn diễn ra.
? Trong nuôi cấy liên tục, quần thể vi khuẩn không có
= pha suy vong
- pha lũy thừa
- sự phân chia tế bào
- sự trao đổi chất
> Dinh dưỡng được bổ sung, chất thải được lấy ra thường xuyên.
? Hình thức sinh sản phổ biến nhất của vi khuẩn là
= phân đôi
- nảy chồi
- bào tử hữu tính
- tiếp hợp
> Mỗi tế bào mẹ tạo hai tế bào con giống nhau.
? Nấm men Saccharomyces cerevisiae sinh sản chủ yếu bằng
= nảy chồi
- phân mảnh
- nội bào tử
- phân đôi
> Chồi lớn dần rồi tách thành tế bào mới.
? Nội bào tử của vi khuẩn có vai trò
= giúp vi khuẩn tồn tại qua điều kiện bất lợi
- giúp vi khuẩn sinh sản nhanh hơn
- giúp vi khuẩn quang hợp
- giúp vi khuẩn di chuyển
> Một tế bào chỉ tạo một nội bào tử nên không làm tăng số lượng.
? Vi khuẩn gây bệnh ở người phần lớn thuộc nhóm
= ưa ấm
- ưa lạnh
- ưa nhiệt
- ưa siêu nhiệt
> Nhiệt độ cơ thể người khoảng 37 °C, nằm trong khoảng 20–40 °C.
? Ướp muối thực phẩm bảo quản được lâu vì
= nồng độ muối cao làm vi khuẩn co nguyên sinh, không phân chia được
- muối cung cấp dinh dưỡng cho vi khuẩn có lợi
- muối làm tăng nhiệt độ của thực phẩm
- muối làm thực phẩm chuyển sang dạng kiềm
> Nước trong tế bào vi khuẩn bị rút ra ngoài.
? Chất hữu cơ cần với lượng rất ít nhưng vi sinh vật không tự tổng hợp được gọi là
= nhân tố sinh trưởng
- chất ức chế
- chất kháng sinh
- nguồn năng lượng
> Ví dụ vitamin, một số amino acid.
? Kháng sinh có tác dụng đối với
= vi khuẩn
- virus cúm
- virus HIV
- virus sởi
> Virus không có cấu tạo tế bào nên kháng sinh không tác động được.
? Vi sinh vật nguyên dưỡng là vi sinh vật
= tự tổng hợp được mọi nhân tố sinh trưởng cần thiết
- không tự tổng hợp được nhân tố sinh trưởng
- chỉ sống được khi kí sinh trong vật chủ
- chỉ sống được ở nhiệt độ rất cao
> Ngược lại là vi sinh vật khuyết dưỡng.
? Quá trình phân giải protein của vi sinh vật được ứng dụng để sản xuất
= nước mắm, nước tương
- rượu, bia
- bánh mì
- sữa chua
> Enzyme protease phân giải protein thành amino acid.
?ds Quan sát đường cong sinh trưởng của vi khuẩn trong nuôi cấy không liên tục.<br>{{sinh_truong()}}
+ Giai đoạn (1) là lúc vi khuẩn thích nghi với môi trường. > Đây là pha tiềm phát.
+ Để thu sinh khối cao nhất nên dừng nuôi ở cuối giai đoạn (2), đầu giai đoạn (3). > Lúc này số lượng tế bào đạt cực đại.
- Ở giai đoạn (3), vi khuẩn ngừng phân chia hoàn toàn. > Vẫn phân chia, nhưng số sinh ra bằng số chết.
- Ở giai đoạn (4), dinh dưỡng trong môi trường tăng. > Dinh dưỡng cạn kiệt, chất độc tích lũy.
?ds Xét ảnh hưởng của nhiệt độ tới vi sinh vật.
+ Nhiệt độ cao làm biến tính protein của vi sinh vật. > Cơ sở của thanh trùng, tiệt trùng.
- Để thực phẩm trong tủ lạnh 4 °C sẽ tiêu diệt hết vi khuẩn. > Chỉ kìm hãm, làm chậm sinh trưởng.
+ Vi khuẩn ưa nhiệt sinh trưởng tốt ở khoảng 55–65 °C. > Có enzyme bền với nhiệt.
+ Mỗi loài có khoảng nhiệt độ sinh trưởng riêng. > Do enzyme của mỗi loài khác nhau.
?ds Xét các hình thức sinh sản của vi sinh vật.
+ Phân đôi của vi khuẩn không có thoi phân bào. > Vi khuẩn là tế bào nhân sơ.
- Nảy chồi luôn tạo ra hai tế bào con có kích thước bằng nhau. > Tế bào chồi nhỏ hơn tế bào mẹ.
+ Nấm mốc sinh sản bằng bào tử. > Ví dụ bào tử đính của Penicillium.
- Nội bào tử làm tăng số lượng tế bào vi khuẩn. > Mỗi tế bào tạo một nội bào tử.
?tl Nêu đặc điểm bốn pha sinh trưởng của quần thể vi khuẩn trong nuôi cấy không liên tục.
> Tiềm phát: vi khuẩn thích nghi, tổng hợp enzyme, số lượng gần như chưa tăng. Lũy thừa: phân chia mạnh, số lượng tăng theo cấp số nhân. Cân bằng: số lượng cực đại và không đổi vì số sinh ra bằng số chết đi. Suy vong: dinh dưỡng cạn, chất độc nhiều, số chết lớn hơn số sinh ra.
?tl So sánh nuôi cấy không liên tục và nuôi cấy liên tục.
> Không liên tục: không bổ sung dinh dưỡng, không lấy bớt sản phẩm; có đủ 4 pha; phù hợp nghiên cứu.<br>Liên tục: thường xuyên bổ sung dinh dưỡng và lấy ra lượng dịch nuôi tương đương; không có pha suy vong; dùng sản xuất sinh khối, enzyme, vitamin, ethanol.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Một quần thể E. coli có 10³ tế bào, g = 20 phút, không có pha tiềm phát. Sau 2 giờ số tế bào là
= 64 000
- 6 000
- 32 000
- 128 000
> n = 120 : 20 = 6; 1 000 · 2⁶ = 64 000.
? Từ 1 tế bào vi khuẩn, sau 3 giờ có 64 tế bào. Thời gian thế hệ là
= 30 phút
- 20 phút
- 60 phút
- 45 phút
> 64 = 2⁶ nên n = 6; g = 180 : 6 = 30 phút.
? Người ta cấy vi khuẩn đang sống trong môi trường glucose sang môi trường mới cũng là glucose. Pha tiềm phát sẽ
= ngắn hoặc gần như không có
- kéo dài hơn nhiều so với bình thường
- diễn ra sau pha lũy thừa
- kéo dài vô hạn
> Vi khuẩn đã có sẵn enzyme phân giải glucose nên không cần thích nghi lâu.
? Để sản xuất sinh khối vi sinh vật với năng suất cao và ổn định, nên dùng
= nuôi cấy liên tục
- nuôi cấy không liên tục tới hết pha suy vong
- nuôi cấy ở nhiệt độ dưới 0 °C
- nuôi cấy không có chất dinh dưỡng
> Duy trì quần thể ở trạng thái sinh trưởng mạnh, không suy vong.
? Chủng vi khuẩn A không tự tổng hợp được tryptophan. Muốn kiểm tra thực phẩm có tryptophan hay không, ta
= cấy chủng A lên môi trường đủ chất trừ tryptophan, có thêm thực phẩm đó
- cấy chủng A lên môi trường đầy đủ mọi chất
- cấy chủng nguyên dưỡng lên môi trường thiếu tryptophan
- cấy chủng A lên môi trường chỉ có nước cất
> Nếu vi khuẩn khuyết dưỡng mọc thì thực phẩm có tryptophan.
? Sữa chua ít bị vi khuẩn gây bệnh làm hỏng vì
= pH thấp ức chế phần lớn vi khuẩn gây bệnh
- có nồng độ muối rất cao
- không có chất dinh dưỡng
- có nhiệt độ rất cao
> Lactic acid làm pH giảm, vi khuẩn gây bệnh thường ưa trung tính.
? Vì sao khi bị bệnh do vi khuẩn, người bệnh cần uống kháng sinh đủ liều, đủ ngày dù đã thấy đỡ?
= Để tiêu diệt hết vi khuẩn, tránh còn sót vi khuẩn có khả năng kháng thuốc
- Để cơ thể quen với thuốc và không cần hệ miễn dịch nữa
- Để vi khuẩn có lợi trong ruột phát triển mạnh hơn
- Để thuốc tích lũy trong cơ thể phòng mọi bệnh về sau
> Ngừng thuốc sớm làm vi khuẩn kháng thuốc sống sót và nhân lên.
? Mứt dừa để lâu không bị vi khuẩn làm hỏng nhưng vẫn có thể bị mốc vì
= nấm mốc chịu được áp suất thẩm thấu cao và độ ẩm thấp tốt hơn vi khuẩn
- nấm mốc không cần chất dinh dưỡng để sinh trưởng
- đường trong mứt tiêu diệt nấm nhưng nuôi vi khuẩn
- nấm mốc là sinh vật quang tự dưỡng
> Vi khuẩn thường cần độ ẩm cao hơn.
? Thực phẩm đóng hộp được hấp ở 121 °C dưới áp suất cao chủ yếu để
= diệt cả nội bào tử vi khuẩn chịu nhiệt
- làm tăng lượng vitamin của thực phẩm
- làm vi khuẩn có lợi phát triển
- làm khô hoàn toàn thực phẩm
> Nội bào tử của Clostridium botulinum chịu được nước sôi 100 °C.
? Penicillin ức chế tổng hợp thành peptidoglycan. Vì sao thuốc này ít gây hại cho tế bào người?
= Tế bào người không có thành peptidoglycan
- Tế bào người có thành cellulose dày hơn
- Tế bào người không hấp thụ nước
- Tế bào người không phân chia
> Kháng sinh tác động chọn lọc lên cấu trúc chỉ có ở vi khuẩn.
? Nuôi nấm men trong dung dịch đường ở 30 °C, 10 °C và 80 °C. Lượng `CO2` thoát ra nhiều nhất ở
= 30 °C
- 10 °C
- 80 °C
- cả ba nhiệt độ như nhau
> Nấm men ưa ấm; 10 °C quá chậm, 80 °C làm chết nấm men.
? Rửa rau sống bằng nước muối pha loãng khoảng 5 đến 10 phút giúp
= gây co nguyên sinh, làm giảm một phần vi sinh vật bám trên rau
- tiêu diệt hoàn toàn mọi vi khuẩn và trứng giun
- cung cấp muối khoáng nuôi vi khuẩn có lợi
- phân hủy hết thuốc trừ sâu trong lá rau
> Nước muối chỉ hạn chế một phần, vẫn cần rửa dưới vòi nước chảy và chọn rau sạch.
? Trước đây người ta cho rằng loét dạ dày do ăn cay, căng thẳng. Ngày nay nhiều trường hợp được chữa khỏi bằng thuốc có kháng sinh vì
= vi khuẩn Helicobacter pylori là nguyên nhân thường gặp
- kháng sinh làm giảm vị cay của thức ăn
- virus cúm gây loét dạ dày
- kháng sinh tăng tiết acid dạ dày
> Kháng sinh tiêu diệt vi khuẩn, ổ loét có điều kiện lành lại.
? Một người bị cảm lạnh, hắt hơi, sổ mũi do virus tự mua kháng sinh uống. Nhận xét đúng là
= không nên, vì kháng sinh không diệt được virus và dễ gây kháng thuốc
- nên, vì kháng sinh diệt được mọi mầm bệnh
- nên, vì kháng sinh giúp hạ sốt
- không nên, vì kháng sinh làm virus sinh sản nhanh
> Chỉ dùng kháng sinh khi bác sĩ xác định nhiễm khuẩn.
? Dùng enzyme của vi sinh vật phân giải tinh bột thành đường để làm kẹo, siro là ứng dụng quá trình
= phân giải polysaccharide
- tổng hợp protein
- phân giải lipid
- tổng hợp nucleic acid
> Tinh bột là polysaccharide, bị amylase cắt thành đường.
?ds Nuôi vi khuẩn có g = 40 phút, ban đầu có 500 tế bào, không có pha tiềm phát.
+ Sau 4 giờ, mỗi tế bào đã phân chia 6 lần. > 240 : 40 = 6.
- Sau 4 giờ có 16 000 tế bào. > 500 · 2⁶ = 32 000.
+ Sau 2 giờ có 4 000 tế bào. > 500 · 2³ = 4 000.
- Nếu nuôi tiếp 10 ngày trong bình kín, số tế bào vẫn tăng theo công thức trên. > Dinh dưỡng cạn, quần thể vào pha cân bằng rồi suy vong.
?ds Đo đường kính vòng vô khuẩn quanh khoanh giấy tẩm kháng sinh trên đĩa vi khuẩn X: thuốc A 25 mm, B 8 mm, C 0 mm, D 18 mm.
+ Vi khuẩn X nhạy cảm nhất với thuốc A. > Vòng vô khuẩn rộng nhất.
+ Vi khuẩn X kháng thuốc C. > Không có vòng vô khuẩn.
- Nên chọn thuốc C để điều trị bệnh do X. > Thuốc C không có tác dụng.
- Kết quả này đúng với mọi loài vi khuẩn. > Mỗi loài, mỗi chủng có độ nhạy khác nhau.
?so Một quần thể vi khuẩn có 200 tế bào, g = 25 phút. Sau 125 phút ở pha lũy thừa có bao nhiêu tế bào? | 6400 | tế bào
> n = 125 : 25 = 5; 200 · 2⁵ = 6400.
?so Ở pha lũy thừa, số tế bào tăng từ 10⁴ lên 1,6 · 10⁵ trong 100 phút. Thời gian thế hệ là bao nhiêu phút? | 25 | phút
> 1,6 · 10⁵ : 10⁴ = 16 = 2⁴ nên n = 4; g = 100 : 4 = 25 phút.
?so Vi khuẩn có g = 20 phút, pha tiềm phát kéo dài 1 giờ. Từ 10 tế bào, sau 3 giờ kể từ lúc cấy có bao nhiêu tế bào? | 640 | tế bào
> Thời gian phân chia: 3 − 1 = 2 giờ = 120 phút; n = 6; 10 · 2⁶ = 640.
?so Ở pha lũy thừa, một chủng nấm men có g = 2 giờ. Cần bao nhiêu giờ để số tế bào tăng gấp 128 lần? | 14 | giờ
> 128 = 2⁷ nên cần 7 · 2 = 14 giờ.
?tl Giải thích cơ sở khoa học của ba cách: (a) thanh trùng sữa ở 72 °C trong 15 giây; (b) phơi khô cá; (c) ngâm măng trong giấm.
> (a) Nhiệt độ cao làm biến tính protein, diệt phần lớn vi sinh vật gây bệnh mà ít ảnh hưởng chất lượng sữa. (b) Giảm lượng nước, vi sinh vật thiếu nước nên không sinh trưởng. (c) Acid làm pH thấp, ức chế enzyme và màng của vi khuẩn gây thối.
?tl Nêu ba nguyên nhân dẫn đến vi khuẩn kháng kháng sinh và đề xuất cách hạn chế.
> Nguyên nhân: tự ý dùng thuốc; dùng không đủ liều, đủ ngày hoặc dùng cho bệnh do virus; lạm dụng trong chăn nuôi, thủy sản.<br>Cách hạn chế: chỉ dùng khi bác sĩ kê đơn, đủ liều; không dùng chung thuốc; kiểm soát kháng sinh trong chăn nuôi; vệ sinh, tiêm vaccine để giảm nhiễm khuẩn.
# nc | Bài tập vận dụng | Nâng cao | 30
? Hai ống cùng cấy 10³ vi khuẩn. Ống 1 chứa glucose, ống 2 chứa glucose và lactose. Đường cong ống 2 có hai pha lũy thừa cách nhau một đoạn nằm ngang. Giải thích hợp lí là
= vi khuẩn dùng hết glucose rồi mới tổng hợp enzyme để dùng lactose
- vi khuẩn dùng hết lactose rồi chết toàn bộ
- có hai loài vi khuẩn lạ lẫn vào ống 2
- lactose làm vi khuẩn ngừng phân chia vĩnh viễn
> Đoạn nằm ngang là pha tiềm phát thứ hai, lúc vi khuẩn tạo enzyme mới. Hiện tượng này gọi là sinh trưởng kép.
? Dịch nuôi E. coli được đun 80 °C trong 10 phút thì không còn khuẩn lạc nào. Dịch nuôi Bacillus subtilis đun như vậy vẫn còn khuẩn lạc. Nguyên nhân là
= Bacillus tạo được nội bào tử chịu nhiệt
- Bacillus không có protein nên không bị biến tính
- E. coli là vi khuẩn ưa siêu nhiệt
- E. coli sinh sản bằng nội bào tử
> Sau khi để nguội, nội bào tử nảy mầm thành tế bào sinh dưỡng.
? Trong nuôi cấy liên tục, nếu lấy dịch ra nhanh hơn tốc độ sinh trưởng của vi khuẩn thì
= mật độ vi khuẩn giảm dần, có thể bị rửa trôi hết
- mật độ vi khuẩn tăng dần theo cấp số nhân
- vi khuẩn chuyển sang sinh sản bằng bào tử
- mật độ vi khuẩn không đổi
> Cần điều chỉnh tốc độ bổ sung và lấy ra bằng tốc độ sinh trưởng.
? Dạ dày người có pH khoảng 2 nhưng Helicobacter pylori vẫn sống được vì vi khuẩn này
= tiết enzyme urease tạo ammonia trung hòa acid xung quanh
- không có màng sinh chất nên không bị acid phá hủy
- là virus nên không chịu ảnh hưởng của pH
- luôn tồn tại ở dạng nội bào tử trong dạ dày
> Nhờ đó chúng bám được vào niêm mạc dạ dày, gây viêm loét.
? Cho 4 chủng vi khuẩn với nhiệt độ sinh trưởng tối ưu: A 12 °C, B 37 °C, C 60 °C, D 90 °C. Chủng dễ làm hỏng thực phẩm để trong ngăn mát tủ lạnh nhất là
= A
- B
- C
- D
> A là vi khuẩn ưa lạnh, vẫn sinh trưởng được ở 4 đến 8 °C.
?ds Kết quả nuôi vi khuẩn lactic trong sữa ở 40 °C (số liệu giả định).{{bang("Thời gian (giờ) | 0 | 2 | 4 | 6 | 8 | 10;;Triệu tế bào/mL | 1 | 1,1 | 16 | 256 | 300 | 300;;pH | 6,5 | 6,4 | 5,9 | 4,8 | 4,3 | 4,2")}}
+ Từ 0 đến 2 giờ là pha tiềm phát. > Số lượng hầu như chưa tăng.
+ Từ 4 đến 6 giờ, thời gian thế hệ là 30 phút. > 256 : 16 = 16 = 2⁴; 120 : 4 = 30 phút.
- pH giảm vì vi khuẩn tiêu thụ hết acid. > pH giảm do vi khuẩn tạo ra lactic acid.
+ Từ giờ thứ 8, pH thấp là một nguyên nhân làm quần thể ngừng tăng. > Acid tích lũy ức chế chính vi khuẩn.
?so Một món ăn nhiễm 50 vi khuẩn mỗi gam để ở nhiệt độ phòng, g = 20 phút, không có pha tiềm phát. Sau bao nhiêu phút mật độ đạt 102 400 vi khuẩn mỗi gam? | 220 | phút
> 102 400 : 50 = 2 048 = 2¹¹; thời gian 11 · 20 = 220 phút.
?tl Giải thích vì sao thức ăn nấu chín nên ăn ngay hoặc cất tủ lạnh trong vòng 2 giờ.
> Nấu chín diệt phần lớn vi khuẩn nhưng thức ăn có thể nhiễm lại; ở nhiệt độ phòng (25 đến 37 °C) vi khuẩn ưa ấm phân chia rất nhanh, mỗi 20 đến 30 phút gấp đôi. Sau 2 giờ số lượng có thể tăng vài chục lần và tạo độc tố. Để tủ lạnh làm vi khuẩn sinh trưởng rất chậm.
?tl Nhà máy muốn sản xuất penicillin từ nấm Penicillium. Kháng sinh được tạo nhiều nhất ở pha cân bằng. Nên chọn nuôi cấy kiểu nào, thu sản phẩm lúc nào? Vì sao?
> Kháng sinh là chất trao đổi bậc hai, tạo nhiều khi sinh trưởng chậm lại ở cuối pha lũy thừa và trong pha cân bằng. Vì vậy thường nuôi không liên tục (có thể bổ sung dần dinh dưỡng để kéo dài pha cân bằng) và thu sản phẩm ở cuối pha cân bằng, trước khi vào pha suy vong.
""")
