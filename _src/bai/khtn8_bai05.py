# KHTN 8 (KNTT) - Bai 5
from khtn8_lib import *
def _can(w=460):
    def c(x0, a, b, t):
        g = hcn(x0, 130, 190, 34, "#cbd5e1", "#0f172a", 6) + hcn(x0 + 50, 138, 90, 19, "#0f172a", "#0f172a", 3) + chu(x0 + 95, 152, "156,8 g", "#4ade80", 13) + hcn(x0 + 10, 122, 170, 8, "#94a3b8", dw=1.2)
        def coc(x, m, h, n): return hcn(x, 122 - h, 55, h, m, "none", 2, 0) + duong(f"M{x} 65V122H{x+55}V65", w=2.5) + chu(x + 27, 57, n, s=11)
        return g + coc(x0 + 30, *a) + coc(x0 + 110, *b) + chu(x0 + 95, 186, t, s=13)
    g = c(10, ("#e0f2fe", 30, "Na₂SO₄"), ("#e0f2fe", 30, "BaCl₂"), "Trước phản ứng") + c(240, ("#ffffff", 0, "cốc rỗng"), ("#e0f2fe", 48, "hỗn hợp"), "Sau phản ứng")
    return svg(440, 196, g + hcn(351, 110, 53, 11, "#f8fafc", "#94a3b8", 2, 1), w)
META, KEY, PHIEU, BAI_TAP = doc(5, r"""
TEN Định luật bảo toàn khối lượng và phương trình hóa học | ⚖️
IC ⚖️ | Định luật bảo toàn khối lượng | Tổng khối lượng trước bằng sau phản ứng
IC ✍️ | Phương trình hóa học | Ba bước lập phương trình
IC 🔢 | Ý nghĩa | Tỉ lệ số phân tử, số mol các chất
PHAN I. Hình thành kiến thức
@ dl | Hoạt động 1. Định luật bảo toàn khối lượng
de: Đặt hai cốc đựng dung dịch Na₂SO₄ và BaCl₂ lên cân, rồi đổ cốc này vào cốc kia và cân lại.{{can}}
a) Dấu hiệu có phản ứng: xuất hiện [[kết tủa trắng|khí màu nâu|ánh sáng]].
b) Tổng khối lượng trước và sau phản ứng [[bằng nhau|khác nhau]].
c) Trong một phản ứng hóa học, tổng khối lượng [[các sản phẩm|chất xúc tác]] bằng tổng khối lượng [[các chất phản ứng|nước]].
d) Nguyên nhân: số [[nguyên tử|phân tử]] của mỗi nguyên tố không đổi, khối lượng nguyên tử [[không đổi|thay đổi]].
@ ad | Hoạt động 2. Áp dụng định luật
de: Phản ứng: A + B → C + D thì m_A + m_B = m_C + m_D.
a) Đốt 12 g carbon với 32 g oxygen vừa đủ thu được [[44|20|32]] g carbon dioxide.
b) Nung 100 g CaCO₃ thu được 56 g CaO và [[44|156|56]] g CO₂.
c) Cho 13 g Zn tác dụng vừa đủ 14,6 g HCl, thoát ra 0,4 g H₂. Khối lượng ZnCl₂ là 13 + 14,6 − 0,4 = [[27,2|28|27,6]] g.
@ pt | Hoạt động 3. Lập phương trình hóa học
de: Lập phương trình của phản ứng giữa hydrogen và oxygen tạo thành nước.
a) Bước 1. Viết sơ đồ phản ứng: H₂ + O₂ ⟶ [[H₂O|HO₂|H₂O₂]].
b) Bước 2. So sánh số nguyên tử: vế trái có [[2|1|3]] O, vế phải có [[1|2|3]] O. Đặt hệ số [[2|3|4]] trước H₂O.
c) Lúc này vế phải có 4 H nên đặt hệ số [[2|4|1]] trước H₂.
d) Bước 3. Viết phương trình: [[2H₂ + O₂ → 2H₂O|H₂ + O₂ → H₂O₂|4H + O₂ → 2H₂O]].
ghi: Lưu ý: không được thay đổi chỉ số trong công thức hóa học, chỉ thêm hệ số trước công thức.
@ hs | Hoạt động 4. Tìm hệ số
de: Chọn bộ hệ số đúng.
a) Mg + O₂ → MgO: [[2, 1, 2|1, 1, 1|1, 2, 2]].
b) Al + O₂ → Al₂O₃: [[4, 3, 2|2, 3, 1|2, 1, 1]].
c) Fe + Cl₂ → FeCl₃: [[2, 3, 2|1, 3, 1|1, 1, 1]].
d) CH₄ + O₂ → CO₂ + H₂O: [[1, 2, 1, 2|1, 1, 1, 1|2, 2, 1, 2]].
@ yn | Hoạt động 5. Ý nghĩa của phương trình hóa học
de: Xét phương trình: 4Al + 3O₂ → 2Al₂O₃.
a) Tỉ lệ số nguyên tử Al : số phân tử O₂ : số phân tử Al₂O₃ = [[4 : 3 : 2|4 : 6 : 2|2 : 3 : 1]].
b) Cứ 4 mol Al phản ứng với [[3|4|2]] mol O₂ tạo [[2|3|4]] mol Al₂O₃.
c) Với 0,4 mol Al cần [[0,3|0,4|3]] mol O₂.
PHAN II. Luyện tập
@ b1 | Bài 1. Cân bằng phương trình
de: Điền hệ số còn thiếu.
a) 2Na + Cl₂ → [[2|1|3]] NaCl.
b) Zn + [[2|1|4]] HCl → ZnCl₂ + H₂.
c) [[3|2|1]] Fe + 2O₂ → Fe₃O₄.
d) 2Al + [[6|3|2]] HCl → 2AlCl₃ + [[3|2|6]] H₂.
e) [[2|1|3]] KClO₃ → 2KCl + [[3|2|1]] O₂.
@ b2 | Bài 2. Có trái định luật không?
de: Đốt một thanh củi 2 kg chỉ còn 0,05 kg tro. Nung một thanh sắt trong không khí thì khối lượng tăng thêm. Hai hiện tượng này có trái với định luật bảo toàn khối lượng không?
mau: Không. Khi củi cháy, khối lượng củi + khối lượng oxygen = khối lượng tro + khối lượng khí CO₂, hơi nước, khói. Các khí đã bay đi nên chỉ còn lại ít tro.
mau: Khi nung, sắt kết hợp với oxygen của không khí nên khối lượng chất rắn tăng đúng bằng khối lượng oxygen đã phản ứng.
PHAN III. Vận dụng
@ vd | Bài 3. Thí nghiệm với viên sủi
de: Thiết kế thí nghiệm dùng viên sủi, chai nhựa có nắp, cân để chứng minh định luật bảo toàn khối lượng. Vì sao phải đậy kín chai?
mau: Cân chai chứa nước, nắp và viên sủi. Thả viên sủi vào rồi vặn chặt nắp ngay, chờ sủi hết bọt, cân lại: khối lượng không đổi. Mở nắp cho khí thoát ra rồi cân: khối lượng giảm.
mau: Phải đậy kín để giữ khí CO₂ trong chai. Dùng chai nhựa chịu áp, chỉ dùng nửa viên sủi để chai không bị nổ, không dùng chai thủy tinh.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Theo định luật bảo toàn khối lượng, trong phản ứng hóa học
+ tổng khối lượng sản phẩm bằng tổng khối lượng chất phản ứng
- tổng khối lượng sản phẩm lớn hơn tổng khối lượng chất phản ứng
- tổng số phân tử sản phẩm bằng tổng số phân tử chất phản ứng
- tổng thể tích sản phẩm bằng tổng thể tích chất phản ứng
> Số nguyên tử mỗi nguyên tố giữ nguyên nên khối lượng được bảo toàn.
? Đốt 2,4 g Mg cần 1,6 g O₂. Khối lượng MgO thu được là
+ 4,0 g
- 0,8 g
- 2,4 g
- 3,8 g
> 2,4 + 1,6 = 4,0 (g).
? Nung 20 g đá vôi (CaCO₃) thu được 11,2 g CaO. Khối lượng CO₂ là
+ 8,8 g
- 31,2 g
- 11,2 g
- 9,8 g
> 20 − 11,2 = 8,8 (g).
? Khi lập phương trình hóa học, ta được phép thay đổi
+ hệ số đứng trước công thức
- chỉ số trong công thức
- kí hiệu nguyên tố
- số loại nguyên tử
> Thay đổi chỉ số sẽ thành chất khác.
? Phương trình nào cân bằng đúng?
+ 2H₂ + O₂ → 2H₂O
- H₂ + O₂ → H₂O
- H₂ + O₂ → 2H₂O
- 2H₂ + 2O₂ → 2H₂O
> Mỗi vế có 4 H và 2 O.
? Hệ số của O₂ trong phương trình 4P + …O₂ → 2P₂O₅ là
+ 5
- 2
- 3
- 10
> Vế phải có 10 O nên cần 5 phân tử O₂.
? Trong phương trình N₂ + 3H₂ → 2NH₃, tỉ lệ số mol N₂ : H₂ là
+ 1 : 3
- 3 : 1
- 1 : 2
- 2 : 3
> Tỉ lệ bằng tỉ lệ hệ số.
? Phương trình: Zn + 2HCl → ZnCl₂ + H₂. 1 mol Zn tạo ra
+ 1 mol H₂
- 2 mol H₂
- 0,5 mol H₂
- 3 mol H₂
> Hệ số của Zn và H₂ đều bằng 1.
? Tổng hệ số (tối giản) của phương trình Fe₂O₃ + 3CO → 2Fe + 3CO₂ là
+ 9
- 8
- 6
- 7
> 1 + 3 + 2 + 3 = 9.
? Trong phương trình CaCO₃ → CaO + CO₂, số nguyên tử O ở mỗi vế là
+ 3
- 2
- 1
- 4
> Vế trái 3; vế phải 1 + 2 = 3.
? Kim loại đồng cháy: 2Cu + O₂ → 2CuO. Chất phản ứng là
+ Cu và O₂
- CuO
- Cu và CuO
- O₂ và CuO
> Chất phản ứng viết bên trái mũi tên.
? Bộ hệ số đúng của Na + H₂O → NaOH + H₂ là
+ 2, 2, 2, 1
- 1, 1, 1, 1
- 2, 1, 2, 1
- 1, 2, 1, 2
> Mỗi vế có 2 Na, 4 H, 2 O.
? 5,6 g Fe tác dụng hết với S tạo 8,8 g FeS. Khối lượng S phản ứng là
+ 3,2 g
- 14,4 g
- 2,3 g
- 5,6 g
> 8,8 − 5,6 = 3,2 (g).
? Phương trình hóa học cho biết
+ tỉ lệ số nguyên tử, phân tử giữa các chất
- màu sắc của các chất
- thời gian phản ứng
- giá thành các chất
> Tỉ lệ này cũng là tỉ lệ số mol.
? Đốt than trong bình kín, khối lượng của cả bình
+ không đổi
- tăng lên
- giảm đi
- bằng 0
> Không có chất nào đi ra hoặc đi vào bình.
? Kí hiệu “2O₂” nghĩa là
+ 2 phân tử oxygen
- 2 nguyên tử oxygen
- 4 phân tử oxygen
- 1 phân tử có 4 nguyên tử
> Số 2 đứng trước là hệ số. 2O₂ chứa 4 nguyên tử O.
T Xét phương trình 2Al + 3H₂SO₄ → Al₂(SO₄)₃ + 3H₂.
+ Phương trình đã cân bằng. | Mỗi vế: 2 Al, 6 H, 3 S, 12 O.
+ 2 mol Al tạo ra 3 mol H₂. | Theo hệ số.
- Tổng số phân tử H₂SO₄ nhiều gấp 3 lần số nguyên tử Al. | Tỉ lệ là 3 : 2, gấp 1,5 lần.
- Tỉ lệ số mol Al : Al₂(SO₄)₃ là 1 : 1. | Tỉ lệ là 2 : 1.
T Đốt 9 g kim loại Mg trong không khí thu được 15 g MgO.
+ Phương trình chữ: Magnesium + Oxygen → Magnesium oxide. | Đúng chất phản ứng và sản phẩm.
+ Khối lượng oxygen đã phản ứng là 6 g. | 15 − 9 = 6.
- Khối lượng chất rắn tăng là trái với định luật bảo toàn khối lượng. | Phần tăng là oxygen kết hợp vào.
- Hệ số cân bằng của Mg, O₂, MgO là 1, 1, 1. | Là 2, 1, 2.
T Xét việc lập phương trình hóa học.
+ Phải viết đúng công thức hóa học của các chất trước khi cân bằng. | Sai công thức thì phương trình sai.
- Có thể đổi H₂O thành H₂O₂ để đủ số nguyên tử O. | H₂O₂ là chất khác.
+ Số nguyên tử mỗi nguyên tố ở hai vế phải bằng nhau. | Theo bảo toàn nguyên tử.
- Hệ số 2 trong 2HCl nghĩa là có 2 nguyên tử H và 1 nguyên tử Cl. | Có 2 H và 2 Cl.
E Phát biểu định luật bảo toàn khối lượng và giải thích.
> Trong một phản ứng hóa học, tổng khối lượng của các sản phẩm bằng tổng khối lượng của các chất phản ứng.
> Vì trong phản ứng chỉ có liên kết giữa các nguyên tử thay đổi, còn số nguyên tử mỗi nguyên tố và khối lượng nguyên tử không đổi.
E Lập phương trình hóa học: a) K + O₂ → K₂O; b) Fe + HCl → FeCl₂ + H₂; c) Al + CuCl₂ → AlCl₃ + Cu.
> a) 4K + O₂ → 2K₂O.
> b) Fe + 2HCl → FeCl₂ + H₂.
> c) 2Al + 3CuCl₂ → 2AlCl₃ + 3Cu.
E Cho 10,6 g Na₂CO₃ tác dụng vừa đủ với 11,1 g CaCl₂ thu được 10 g CaCO₃ và NaCl. Tính khối lượng NaCl và lập phương trình.
> m NaCl = 10,6 + 11,1 − 10 = 11,7 (g).
> Na₂CO₃ + CaCl₂ → CaCO₃ + 2NaCl.
=== vd | Bài tập vận dụng | Nâng cao | 40
? Nung 150 kg đá vôi chứa 80% CaCO₃ thu được 67,2 kg CaO. Khối lượng CO₂ thoát ra là (CaCO₃ phân hủy hết)
+ 52,8 kg
- 82,8 kg
- 67,2 kg
- 120 kg
> CaCO₃: 150 · 0,8 = 120 (kg); CO₂: 120 − 67,2 = 52,8 (kg).
? Sơ đồ: Fe_xO_y + H₂ → Fe + H₂O. Biết oxide là Fe₃O₄, hệ số của H₂ là
+ 4
- 3
- 1
- 2
> Fe₃O₄ + 4H₂ → 3Fe + 4H₂O.
? Đốt hết 4,6 g ethanol (C₂H₆O) cần 9,6 g O₂, tạo 8,8 g CO₂ và nước. Khối lượng nước là
+ 5,4 g
- 14,2 g
- 4,2 g
- 23 g
> 4,6 + 9,6 − 8,8 = 5,4 (g).
? Phương trình đốt ethanol cân bằng đúng là
+ C₂H₆O + 3O₂ → 2CO₂ + 3H₂O
- C₂H₆O + O₂ → CO₂ + H₂O
- C₂H₆O + 2O₂ → 2CO₂ + 3H₂O
- 2C₂H₆O + 3O₂ → 4CO₂ + 3H₂O
> Mỗi vế có 2 C, 6 H, 7 O.
? Hệ số tối giản của các chất trong phản ứng Al(OH)₃ → Al₂O₃ + H₂O lần lượt là
+ 2, 1, 3
- 1, 1, 3
- 2, 1, 2
- 3, 2, 1
> 2Al(OH)₃ → Al₂O₃ + 3H₂O. Mỗi vế: 2 Al, 6 O, 6 H.
? Ngâm 11,2 g Fe vào dung dịch CuSO₄ dư. Cu sinh ra bám hết vào đinh. Biết cứ 56 g Fe tạo 64 g Cu, khối lượng chất rắn thu được là
+ 12,8 g
- 11,2 g
- 24 g
- 9,8 g
> 11,2 : 56 · 64 = 12,8 (g).
? Đặt lên hai đĩa cân hai cốc dung dịch HCl như nhau, cân thăng bằng. Cho CaCO₃ 5 g vào cốc trái, 5 g muối ăn vào cốc phải. Sau một lúc cân nghiêng về bên
+ phải, vì cốc trái có khí CO₂ thoát ra
- trái, vì có phản ứng xảy ra
- trái, vì CaCO₃ nặng hơn NaCl
- không nghiêng, vì khối lượng bảo toàn
> Cốc trái mất khối lượng khí CO₂. Muối ăn chỉ tan, không sinh khí.
? Cho phản ứng: 2X + 3Cl₂ → 2XCl₃. Nếu X là kim loại có 5,4 g phản ứng với 21,3 g Cl₂ thì khối lượng XCl₃ là
+ 26,7 g
- 15,9 g
- 53,4 g
- 21,3 g
> 5,4 + 21,3 = 26,7 (g).
? Trong phương trình aFe(OH)₃ → bFe₂O₃ + cH₂O (tối giản), a + b + c bằng
+ 6
- 5
- 4
- 3
> 2Fe(OH)₃ → Fe₂O₃ + 3H₂O: 2 + 1 + 3 = 6.
T Nung nóng 31,6 g KMnO₄, sau một thời gian chất rắn còn lại nặng 30 g. Phản ứng: 2KMnO₄ → K₂MnO₄ + MnO₂ + O₂.
+ Khối lượng O₂ thoát ra là 1,6 g. | 31,6 − 30 = 1,6.
+ Phương trình đã cân bằng. | Mỗi vế: 2 K, 2 Mn, 8 O.
- Chất rắn còn lại chỉ có K₂MnO₄. | Có K₂MnO₄, MnO₂ và có thể còn KMnO₄ dư.
+ Số mol O₂ thoát ra là 0,05 mol. | 1,6 : 32 = 0,05.
T Đốt cháy hết 6 g carbon trong khí oxygen, thu được 22 g khí carbon dioxide: C + O₂ → CO₂.
+ Khối lượng oxygen đã phản ứng là 16 g. | 22 − 6 = 16.
+ Tổng khối lượng carbon và oxygen phản ứng bằng 22 g. | Định luật bảo toàn khối lượng.
- Carbon bị mất đi sau phản ứng. | Nguyên tử carbon nằm trong phân tử CO₂.
- Tỉ lệ số nguyên tử C và số phân tử O₂ phản ứng là 1 : 2. | Theo phương trình, tỉ lệ là 1 : 1.
S Đốt hoàn toàn 3,2 g CH₄ cần 12,8 g O₂, thu được 7,2 g nước. Khối lượng CO₂ là bao nhiêu?
= 8,8 | g | 3.2+12.8-7.2
> 3,2 + 12,8 − 7,2 = 8,8 (g).
S Tổng các hệ số (tối giản) trong phương trình C₃H₈ + O₂ → CO₂ + H₂O là bao nhiêu?
= 13 | | 1+5+3+4
> C₃H₈ + 5O₂ → 3CO₂ + 4H₂O: 1 + 5 + 3 + 4 = 13.
E Lập phương trình hóa học: a) Fe₃O₄ + CO → Fe + CO₂; b) Al(OH)₃ + H₂SO₄ → Al₂(SO₄)₃ + H₂O; c) C₄H₁₀ + O₂ → CO₂ + H₂O.
> a) Fe₃O₄ + 4CO → 3Fe + 4CO₂.
> b) 2Al(OH)₃ + 3H₂SO₄ → Al₂(SO₄)₃ + 6H₂O.
> c) 2C₄H₁₀ + 13O₂ → 8CO₂ + 10H₂O.
E Đốt 16,8 g sắt trong oxygen thu được 23,2 g oxide sắt từ Fe₃O₄. a) Lập phương trình. b) Tính khối lượng và thể tích O₂ (đkc) đã phản ứng.
> a) 3Fe + 2O₂ → Fe₃O₄.
> b) m O₂ = 23,2 − 16,8 = 6,4 (g); n = 6,4 : 32 = 0,2 (mol); V = 0,2 · 24,79 = 4,958 (L).
E Vì sao vôi sống (CaO) để lâu trong không khí nặng thêm, còn viên than tổ ong sau khi cháy lại nhẹ đi?
> CaO hút hơi nước và CO₂ trong không khí tạo Ca(OH)₂, CaCO₃. Khối lượng tăng bằng khối lượng nước và CO₂ đã phản ứng.
> Than cháy: carbon kết hợp với oxygen tạo CO₂, CO bay đi, chỉ còn xỉ nên nhẹ hơn. Cả hai đều tuân theo định luật bảo toàn khối lượng nếu tính cả các khí.
""", hinh=dict(can=_can()))
