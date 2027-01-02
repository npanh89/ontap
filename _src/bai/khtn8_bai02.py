# KHTN 8 (KNTT) - Bai 2
from khtn8_lib import *
H_, O_ = "#e2e8f0", "#f87171"
def _pt(w=460):
    """2H2 + O2 -> 2H2O"""
    def hh(x, y): return tron(x, y, 11, H_, dw=1.8) + tron(x + 20, y, 11, H_, dw=1.8)
    def oo(x, y): return tron(x, y, 17, O_, dw=1.8) + tron(x + 31, y, 17, O_, dw=1.8)
    def w2(x, y): return tron(x - 16, y + 12, 11, H_, dw=1.8) + tron(x + 16, y + 12, 11, H_, dw=1.8) + tron(x, y, 17, O_, dw=1.8)
    g = hh(35, 45) + hh(35, 95) + chu(90, 76, "+", s=22) + oo(125, 70) + ten(195, 70, 255, 70) + w2(310, 38) + w2(310, 96)
    return svg(370, 155, g + chu(45, 140, "hydrogen") + chu(140, 140, "oxygen") + chu(310, 140, "nước"), w)
def _nl(w=440):
    def mot(x0, a, b, t, d):
        y1, y2 = (55, 130) if a else (130, 55)
        return ten(x0, 165, x0, 18) + duong(f"M{x0+12} {y1}h60", "#2563eb", 3.5) + duong(f"M{x0+105} {y2}h60", "#dc2626", 3.5) + chu(x0 + 42, y1 - 8, "chất đầu", s=12) + chu(x0 + 135, y2 + (18 if a else -8), "sản phẩm", s=12) + duong(f"M{x0+72} {y1}H{x0+104}", "#94a3b8", 1.3, "4 3") + ten(x0 + 88, y1, x0 + 88, y2, b) + chu(x0 + 90, 186, t, s=13)
    return svg(430, 195, mot(30, 1, "#ea580c", "Hình a", "tỏa nhiệt") + mot(245, 0, "#0284c7", "Hình b", "thu nhiệt") + chu(36, 16, "năng lượng", s=11, a="start") + chu(251, 16, "năng lượng", s=11, a="start"), w)
META, KEY, PHIEU, BAI_TAP = doc(2, r"""
TEN Phản ứng hóa học | 🔥
IC 🧊 | Biến đổi vật lí, hóa học | Có chất mới tạo thành hay không
IC 🔁 | Phản ứng hóa học | Liên kết thay đổi, nguyên tử giữ nguyên
IC 🔥 | Năng lượng | Phản ứng tỏa nhiệt, thu nhiệt
PHAN I. Hình thành kiến thức
@ bd | Hoạt động 1. Biến đổi vật lí và biến đổi hóa học
de: Xếp mỗi hiện tượng vào loại biến đổi thích hợp.
= Nước đá tan thành nước lỏng => Biến đổi vật lí
= Đốt cháy tờ giấy thành than, khói => Biến đổi hóa học
= Hòa tan đường vào nước => Biến đổi vật lí
= Thanh sắt bị gỉ trong không khí ẩm => Biến đổi hóa học
= Thức ăn bị ôi thiu => Biến đổi hóa học
= Cồn để trong lọ hở bị bay hơi => Biến đổi vật lí
ghi: Ghi nhớ: biến đổi vật lí không tạo chất mới. Biến đổi hóa học có tạo thành chất mới.
@ pu | Hoạt động 2. Phản ứng hóa học
de: Đốt khí hydrogen trong oxygen thu được nước.
a) Quá trình biến đổi từ chất này thành chất khác gọi là [[phản ứng hóa học|sự bay hơi|sự hòa tan]].
b) Chất phản ứng (chất đầu) là [[hydrogen và oxygen|nước]]; sản phẩm là [[nước|hydrogen|oxygen]].
c) Phương trình chữ: Hydrogen + [[Oxygen|Nước]] → [[Nước|Oxygen]].
d) Trong quá trình phản ứng, lượng chất phản ứng [[giảm dần|tăng dần]], lượng sản phẩm [[tăng dần|giảm dần]].
@ lk | Hoạt động 3. Điều gì xảy ra với các phân tử?
de: Sơ đồ phản ứng giữa hydrogen và oxygen.{{pt}}
a) Trước phản ứng, H liên kết với [[H|O]], O liên kết với [[O|H]].
b) Sau phản ứng, mỗi O liên kết với [[2|1|4]] H.
c) Số nguyên tử H trước và sau phản ứng đều là [[4|2|8]], số nguyên tử O đều là [[2|1|4]].
d) Trong phản ứng hóa học chỉ có [[liên kết giữa các nguyên tử|số nguyên tử|loại nguyên tử]] thay đổi.
@ dh | Hoạt động 4. Dấu hiệu có phản ứng hóa học
de: Ghép hiện tượng với dấu hiệu.
= Cho zinc vào dung dịch HCl thấy sủi bọt => Có chất khí thoát ra
= Nhỏ dung dịch BaCl₂ vào dung dịch H₂SO₄ thấy vẩn đục trắng => Tạo chất kết tủa
= Chuối xanh chuyển sang vàng khi chín => Thay đổi màu sắc
= Đốt nến thấy sáng và nóng => Tỏa nhiệt, phát sáng
@ nl | Hoạt động 5. Năng lượng của phản ứng
de: Quan sát sơ đồ năng lượng.{{nl}}
a) Hình a biểu diễn phản ứng [[tỏa nhiệt|thu nhiệt]], ví dụ [[đốt than|nung đá vôi]].
b) Hình b biểu diễn phản ứng [[thu nhiệt|tỏa nhiệt]], ví dụ [[nung đá vôi|đốt than]].
c) Phản ứng đốt cháy xăng, dầu, khí gas là phản ứng [[tỏa nhiệt|thu nhiệt]], cung cấp năng lượng cho sinh hoạt và sản xuất.
PHAN II. Luyện tập
@ b1 | Bài 1. Viết phương trình chữ
de: Chọn chất thích hợp.
a) Sắt tác dụng với lưu huỳnh: Iron + Sulfur → [[Iron(II) sulfide|Iron oxide|Sulfuric acid]].
b) Than cháy trong không khí: Carbon + [[Oxygen|Nitrogen|Hydrogen]] → Carbon dioxide.
c) Nung đá vôi: Calcium carbonate → Calcium oxide + [[Carbon dioxide|Oxygen|Nước]].
d) Đường bị nung nóng: Đường → Carbon + [[Nước|Oxygen|Muối]].
@ b2 | Bài 2. Cây nến cháy
de: Khi đốt nến, nến chảy lỏng thấm vào bấc, sau đó thành hơi rồi hơi nến cháy tạo khí carbon dioxide và hơi nước. Chỉ ra giai đoạn biến đổi vật lí, biến đổi hóa học, viết phương trình chữ.
mau: Biến đổi vật lí: nến rắn chảy lỏng, nến lỏng hóa hơi (vẫn là chất paraffin).
mau: Biến đổi hóa học: hơi nến cháy, tạo chất mới. Paraffin + Oxygen → Carbon dioxide + Nước.
PHAN III. Vận dụng
@ vd | Bài 3. Trong gian bếp
de: Kể hai biến đổi vật lí và hai biến đổi hóa học khi em nấu một bữa cơm. Nêu dấu hiệu nhận biết.
mau: Vật lí: nước sôi bay hơi; hòa muối vào canh (không có chất mới, vị mặn vẫn còn).
mau: Hóa học: gas cháy (tỏa nhiệt, phát sáng); cơm cháy đen ở đáy nồi (đổi màu, mùi khét).
=== cb | Bài tập cơ bản | Cơ bản | 35
? Hiện tượng nào là biến đổi vật lí?
+ Thủy tinh nóng chảy được thổi thành bình
- Sắt bị gỉ
- Sữa chua lên men
- Đốt than trong lò
> Thủy tinh chỉ đổi trạng thái, hình dạng.
? Hiện tượng nào là biến đổi hóa học?
+ Đinh sắt để ngoài mưa bị gỉ nâu
- Nước bay hơi
- Nghiền nhỏ viên phấn
- Băng tan
> Gỉ sắt là chất mới, khác sắt.
? Phản ứng hóa học là
+ quá trình biến đổi từ chất này thành chất khác
- quá trình chất chuyển từ rắn sang lỏng
- sự hòa tan chất rắn vào nước
- sự thay đổi hình dạng của vật
> Kết quả có chất mới sinh ra.
? Trong phản ứng hóa học, yếu tố nào thay đổi?
+ Liên kết giữa các nguyên tử
- Số nguyên tử mỗi nguyên tố
- Loại nguyên tử
- Khối lượng nguyên tử
> Liên kết cũ bị phá, liên kết mới hình thành.
? Chất mới sinh ra trong phản ứng gọi là
+ sản phẩm
- chất phản ứng
- chất xúc tác
- dung môi
> Chất bị biến đổi là chất phản ứng.
? Đốt lưu huỳnh: Sulfur + Oxygen → Sulfur dioxide. Sản phẩm là
+ sulfur dioxide
- sulfur
- oxygen
- sulfur và oxygen
> Sản phẩm viết ở bên phải mũi tên.
? Phản ứng tỏa nhiệt là phản ứng
+ giải phóng năng lượng dưới dạng nhiệt ra môi trường
- lấy nhiệt từ môi trường
- không kèm theo thay đổi năng lượng
- chỉ xảy ra khi làm lạnh
> Ví dụ: các phản ứng cháy.
? Phản ứng nào là phản ứng thu nhiệt?
+ Nung đá vôi
- Đốt cồn
- Đốt than
- Đốt khí gas
> Phải cung cấp nhiệt liên tục thì đá vôi mới phân hủy.
? Dấu hiệu nào cho thấy có phản ứng khi thả viên sủi vào nước?
+ Có bọt khí thoát ra
- Nước bị vẩn bụi
- Cốc nặng hơn
- Viên sủi chìm
> Khí CO₂ tạo thành từ phản ứng giữa các chất trong viên sủi.
? Nhỏ giấm vào vỏ trứng thấy sủi bọt vì
+ acid trong giấm phản ứng với calcium carbonate
- vỏ trứng chứa không khí
- giấm bị sôi
- vỏ trứng bị nóng chảy
> Phản ứng tạo khí carbon dioxide.
? Lượng chất phản ứng trong quá trình phản ứng
+ giảm dần
- tăng dần
- không đổi
- tăng rồi giảm
> Chất phản ứng chuyển dần thành sản phẩm.
? Khí gas cháy trong bếp là phản ứng
+ tỏa nhiệt
- thu nhiệt
- không kèm nhiệt
- làm lạnh môi trường
> Nhiệt tỏa ra dùng để nấu ăn.
? Quá trình nào có chất mới tạo thành?
+ Quang hợp ở lá cây
- Sương đọng trên lá
- Gió làm khô quần áo
- Xay gạo thành bột
> Quang hợp tạo glucose và oxygen.
? Để phân biệt biến đổi vật lí và hóa học, ta dựa vào
+ có chất mới tạo thành hay không
- có thay đổi hình dạng hay không
- có đun nóng hay không
- có nước hay không
> Đây là dấu hiệu bản chất.
? Muốn phản ứng xảy ra, các chất phản ứng phải
+ tiếp xúc với nhau
- có khối lượng bằng nhau
- cùng màu
- cùng ở thể khí
> Nhiều phản ứng còn cần đun nóng hoặc chất xúc tác.
? Đường bị đun lâu chuyển thành than đen và nước. Đó là
+ biến đổi hóa học
- biến đổi vật lí
- sự nóng chảy
- sự hòa tan
> Than và nước là chất mới.
T Xét sơ đồ phản ứng của hydrogen và oxygen.{{pt}}
+ Có 2 phân tử H₂ phản ứng với 1 phân tử O₂. | Đếm trên hình.
+ Liên kết giữa các nguyên tử H với nhau bị phá vỡ. | Sau phản ứng H liên kết với O.
- Số nguyên tử O giảm sau phản ứng. | Trước và sau đều có 2 nguyên tử O.
- Nguyên tử hydrogen biến thành nguyên tử oxygen. | Loại nguyên tử không đổi.
T Trộn bột sắt với bột lưu huỳnh, lấy một nửa đem đun nóng được chất rắn màu đen, nam châm không hút.
+ Hỗn hợp chưa đun bị nam châm hút bớt sắt. | Sắt vẫn giữ tính chất khi chỉ trộn lẫn.
+ Khi đun đã xảy ra phản ứng hóa học. | Chất rắn đen là iron(II) sulfide, chất mới.
- Trộn hai bột với nhau là biến đổi hóa học. | Trộn lẫn chưa tạo chất mới.
- Sản phẩm có tính chất giống hệt sắt. | Sản phẩm không bị nam châm hút.
T Xét năng lượng của phản ứng.
+ Phản ứng cháy của xăng tỏa nhiệt. | Dùng chạy động cơ.
- Mọi phản ứng cần đun nóng lúc đầu đều thu nhiệt. | Than phải mồi lửa nhưng khi cháy lại tỏa nhiệt.
+ Nung đá vôi phải cung cấp nhiệt liên tục. | Phản ứng thu nhiệt, ngừng cấp nhiệt thì phản ứng dừng.
- Phản ứng thu nhiệt làm môi trường xung quanh nóng lên. | Phản ứng lấy nhiệt nên môi trường lạnh đi nếu không được cấp nhiệt.
E Phân biệt biến đổi vật lí và biến đổi hóa học. Mỗi loại cho hai ví dụ.
> Biến đổi vật lí: chỉ thay đổi trạng thái, hình dạng, kích thước, không có chất mới. Ví dụ: nước đóng băng, dây đồng bị uốn cong.
> Biến đổi hóa học: có chất mới tạo thành. Ví dụ: gỗ cháy, sắt bị gỉ.
E Viết phương trình chữ: a) đốt magnesium trong oxygen tạo magnesium oxide; b) kẽm tác dụng hydrochloric acid tạo zinc chloride và khí hydrogen.
> a) Magnesium + Oxygen → Magnesium oxide.
> b) Zinc + Hydrochloric acid → Zinc chloride + Hydrogen.
E Nêu các dấu hiệu thường gặp cho biết có phản ứng hóa học xảy ra.
> Tạo chất khí (sủi bọt), tạo kết tủa, thay đổi màu sắc, thay đổi mùi, vị, tỏa nhiệt hoặc phát sáng.
=== vd | Bài tập vận dụng | Nâng cao | 35
? Hòa tan viên vitamin C sủi vào nước, cốc nước lạnh đi. Nhận xét đúng là
+ quá trình này thu nhiệt từ nước
- quá trình này tỏa nhiệt mạnh
- nhiệt độ giảm vì bọt khí lạnh sẵn
- không có phản ứng hóa học
> Nhiệt được lấy từ nước nên nước lạnh đi. Bọt khí CO₂ chứng tỏ có phản ứng.
? Bẻ gãy que phát sáng, hai chất lỏng trộn vào nhau và phát sáng. Năng lượng hóa học chuyển thành
+ quang năng
- cơ năng
- điện năng
- thế năng
> Phản ứng giải phóng năng lượng dưới dạng ánh sáng.
? Vì sao than đã nhóm cháy thì tự cháy tiếp mà không cần mồi?
+ Nhiệt tỏa ra đủ giữ nhiệt độ cháy
- Than hút nhiệt từ không khí
- Than tự tạo ra oxygen
- Lúc đó phản ứng thu nhiệt
> Phản ứng cháy tỏa nhiệt nên duy trì được nhiệt độ cần thiết.
? Đập nhỏ than trước khi đốt giúp
+ tăng diện tích tiếp xúc giữa than và oxygen
- làm giảm lượng khí CO₂ tạo ra
- biến than thành chất khác
- giảm nhiệt tỏa ra
> Tiếp xúc nhiều hơn thì cháy nhanh hơn.
? Trong phản ứng: 2 phân tử CO và 1 phân tử O₂ tạo thành 2 phân tử CO₂. Tổng số nguyên tử O trước phản ứng là
+ 4
- 2
- 3
- 6
> 2 · 1 + 1 · 2 = 4, sau phản ứng cũng là 2 · 2 = 4.
? Nước vôi trong để lâu trong không khí có lớp váng trắng vì
+ tác dụng với CO₂ tạo calcium carbonate
- nước bị đóng băng
- bụi rơi vào
- vôi bị bay hơi
> Calcium hydroxide + Carbon dioxide → Calcium carbonate + Nước.
? Quá trình nào gồm cả biến đổi vật lí và hóa học?
+ Nến cháy
- Nước đá tan
- Nghiền đường
- Đun sôi nước
> Nến chảy, bay hơi (vật lí) rồi hơi nến cháy (hóa học).
? Túi chườm nóng dùng bột sắt: khi mở túi, sắt tác dụng với oxygen và túi nóng lên. Phản ứng này
+ tỏa nhiệt
- thu nhiệt
- không tạo chất mới
- là sự nóng chảy
> Sắt bị oxi hóa tạo gỉ sắt và tỏa nhiệt.
? Đốt cháy 1 g khí gas tỏa khoảng 50 kJ. Đun một ấm nước cần 700 kJ và chỉ 40% nhiệt được nước hấp thụ. Khối lượng gas cần dùng là
+ 35 g
- 14 g
- 5,6 g
- 28 g
> Nhiệt cần tỏa: 700 : 0,4 = 1 750 (kJ). Khối lượng: 1 750 : 50 = 35 (g).
T Một bạn cho thuốc muối (sodium hydrogencarbonate) vào ống nghiệm đựng giấm, ống nghiệm mát đi và sủi bọt, khí thoát ra làm đục nước vôi trong.
+ Có chất khí mới tạo thành. | Khí làm đục nước vôi trong là CO₂.
+ Phản ứng này thu nhiệt. | Ống nghiệm mát đi vì phản ứng lấy nhiệt của dung dịch.
- Bọt khí là hơi nước do giấm sôi. | Ống nghiệm không nóng lên, khí làm đục nước vôi trong.
- Đây là biến đổi vật lí vì thuốc muối chỉ tan trong giấm. | Có khí CO₂ là chất mới nên là biến đổi hóa học.
T Xét ba quá trình: (1) cơm nguội bị thiu; (2) hơi nước ngưng trên nắp nồi; (3) rượu để lâu thành giấm.
+ (1) và (3) là biến đổi hóa học. | Có chất mới, mùi vị thay đổi.
+ (2) là biến đổi vật lí. | Nước chỉ đổi thể.
- Giữ cơm trong tủ lạnh làm phản ứng ở (1) nhanh hơn. | Nhiệt độ thấp làm chậm quá trình thiu.
- Ở (3) chỉ có nước bay hơi khỏi rượu. | Ethanol phản ứng với oxygen tạo acetic acid.
S Một phân tử methane CH₄ cháy cần 2 phân tử O₂. Sản phẩm gồm CO₂ và H₂O. Số phân tử H₂O tạo ra là bao nhiêu?
= 2 | phân tử | 4/2
> Có 4 nguyên tử H, mỗi phân tử H₂O chứa 2 nguyên tử H: 4 : 2 = 2.
S Đốt 1 kg củi tỏa 10 000 kJ. Đốt 3,5 kg củi tỏa bao nhiêu kilôjun?
= 35000 | kJ | 3.5*10000
> 3,5 · 10 000 = 35 000 (kJ).
E Cho sơ đồ: 1 phân tử N₂ phản ứng với 3 phân tử H₂ tạo thành 2 phân tử NH₃. Chỉ ra liên kết nào bị phá vỡ, liên kết nào được tạo ra, kiểm tra số nguyên tử.
> Bị phá vỡ: liên kết giữa N với N, giữa H với H. Tạo ra: liên kết giữa N với H.
> N: trước 2, sau 2 · 1 = 2. H: trước 3 · 2 = 6, sau 2 · 3 = 6. Số nguyên tử mỗi nguyên tố không đổi.
E Vì sao để đề phòng hỏa hoạn, người ta không để giẻ lau dính dầu thành đống nơi kín gió?
> Dầu phản ứng chậm với oxygen trong không khí và tỏa nhiệt. Trong đống giẻ kín gió, nhiệt tích tụ làm nhiệt độ tăng dần đến khi tự bốc cháy.
> Nên trải ra, cất trong thùng kim loại có nắp kín hoặc xử lí ngay.
E Nêu ba ứng dụng của phản ứng tỏa nhiệt trong đời sống và một tác hại nếu không kiểm soát.
> Đốt gas nấu ăn; đốt xăng chạy xe; đốt than sản xuất điện; túi sưởi.
> Tác hại: cháy nổ, hỏa hoạn, thải nhiều CO₂, khí độc CO khi đốt than trong phòng kín.
""", hinh=dict(pt=_pt(), nl=_nl()))
