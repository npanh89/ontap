# KHTN 8 (KNTT) - Bai 6
from khtn8_lib import *
def _sd(w=480):
    def o(x, t, m): return hcn(x, 35, 132, 52, m, "#0891b2", 10) + chu(x + 66, 58, t[0], s=12) + chu(x + 66, 76, t[1], s=12)
    g = o(8, ("Khối lượng, thể tích", "chất đã biết"), "#ecfeff") + o(200, ("Số mol", "chất đã biết"), "#fef9c3") + o(392, ("Số mol", "chất cần tìm"), "#fef9c3") + o(392, ("", ""), "none")
    g += ten(142, 61, 198, 61) + ten(334, 61, 390, 61) + ten(458, 89, 458, 118) + hcn(392, 120, 132, 52, "#dcfce7", "#15803d", 10) + chu(458, 143, "Khối lượng, thể tích", s=12) + chu(458, 161, "chất cần tìm", s=12)
    return svg(535, 180, g + chu(170, 52, "bước 2", s=11) + chu(362, 52, "bước 3", s=11) + chu(448, 108, "bước 4", s=11, a="end") + chu(200, 24, "Bước 1: viết phương trình hóa học", s=13), w)
META, KEY, PHIEU, BAI_TAP = doc(6, r"""
TEN Tính theo phương trình hóa học | 🧮
IC 🪜 | Bốn bước tính | Phương trình, số mol, tỉ lệ, kết quả
IC ⚗️ | Tính lượng chất | Khối lượng, thể tích khí ở đkc
IC 📉 | Hiệu suất | So sánh lượng thực tế và lí thuyết
PHAN I. Hình thành kiến thức
@ cb | Hoạt động 1. Các bước tính theo phương trình
de: Quan sát sơ đồ các bước và sắp xếp.{{sd}}
= Viết phương trình hóa học và cân bằng => Bước 1
= Tính số mol chất đã biết từ khối lượng hoặc thể tích => Bước 2
= Dựa vào tỉ lệ hệ số tính số mol chất cần tìm => Bước 3
= Đổi số mol ra khối lượng hoặc thể tích => Bước 4
@ v1 | Hoạt động 2. Tính lượng chất tham gia
de: Tính khối lượng Al cần dùng để tạo ra 10,2 g Al₂O₃ (Al = 27, O = 16).
a) Phương trình: 4Al + 3O₂ → [[2|1|4]] Al₂O₃.
b) Số mol Al₂O₃: 10,2 : 102 = [[0,1|1|0,01]] mol.
c) Theo phương trình, 4 mol Al tạo 2 mol Al₂O₃ nên số mol Al là [[0,2|0,1|0,05]] mol.
d) Khối lượng Al: 0,2 · 27 = [[5,4|2,7|10,8]] g.
@ v2 | Hoạt động 3. Tính lượng chất sản phẩm
de: Cho 6,5 g Zn (M = 65) tác dụng hết với dung dịch HCl: Zn + 2HCl → ZnCl₂ + H₂.
a) Số mol Zn là [[0,1|1|0,01]] mol.
b) Số mol H₂ là [[0,1|0,2|0,05]] mol, thể tích ở đkc là [[2,479|4,958|24,79]] L.
c) Số mol HCl đã phản ứng là [[0,2|0,1|0,05]] mol.
d) Khối lượng ZnCl₂ (M = 136) là [[13,6|27,2|6,8]] g.
@ hs | Hoạt động 4. Hiệu suất phản ứng
de: Trong thực tế, lượng sản phẩm thu được (m') thường ít hơn lượng tính theo phương trình (m). Hiệu suất: H = m' · 100% : m. Cũng có thể tính theo số mol: H = n' · 100% : n.
a) Nung 10 g CaCO₃, theo phương trình thu được 5,6 g CaO nhưng thực tế được 4,48 g. Hiệu suất là [[80|125|44,8]] %.
b) Cho 0,2 mol Fe₂O₃ tác dụng với khí H₂ (Fe₂O₃ + 3H₂ → 2Fe + 3H₂O). Theo phương trình thu được [[0,4|0,2|0,6]] mol Fe. Thực tế thu được 0,3 mol Fe thì hiệu suất là [[75|133|60]] %.
c) Nếu hiệu suất là 100% thì khối lượng CaO thu được ở câu a là [[5,6|4,48|10]] g.
d) Nếu hiệu suất nhỏ hơn 100% thì lượng chất tham gia cần dùng trong thực tế [[nhiều hơn|ít hơn]] lí thuyết.
PHAN II. Luyện tập
@ b1 | Bài 1. Đốt cháy magnesium
de: Đốt 4,8 g Mg (M = 24) trong oxygen: 2Mg + O₂ → 2MgO.
a) n(Mg) = [[0,2|2|0,1]] mol.
b) n(O₂) = [[0,1|0,2|0,4]] mol, V(O₂) ở đkc = [[2,479|4,958|9,916]] L.
c) n(MgO) = [[0,2|0,1|0,4]] mol, m(MgO) = [[8|4,8|16]] g.
d) Kiểm tra bằng bảo toàn khối lượng: 4,8 + 0,1 · 32 = [[8|4,9|8,2]] g.
@ b2 | Bài 2. Điều chế oxygen
de: Nung KClO₃ (M = 122,5): 2KClO₃ → 2KCl + 3O₂. Cần bao nhiêu gam KClO₃ để thu được 7,437 L khí O₂ ở đkc?
mau: n(O₂) = 7,437 : 24,79 = 0,3 (mol).
mau: Theo phương trình: n(KClO₃) = 0,3 · 2 : 3 = 0,2 (mol).
mau: m(KClO₃) = 0,2 · 122,5 = 24,5 (g).
PHAN III. Vận dụng
@ vd | Bài 3. Lò nung vôi
de: Một lò nung 2 tấn đá vôi chứa 90% CaCO₃, hiệu suất 85%. Tính khối lượng vôi sống CaO thu được (CaCO₃ = 100, CaO = 56) và nêu một tác động đến môi trường.
mau: Khối lượng CaCO₃: 2 · 0,9 = 1,8 (tấn). Theo phương trình, CaO tối đa: 1,8 · 56 : 100 = 1,008 (tấn).
mau: Thực tế: 1,008 · 0,85 = 0,8568 (tấn).
mau: Lò vôi thải nhiều CO₂, bụi, khí độc CO, cần xây xa khu dân cư, có ống khói cao và hệ thống lọc bụi.
=== cb | Bài tập cơ bản | Cơ bản | 35
? Bước đầu tiên khi tính theo phương trình hóa học là
+ viết và cân bằng phương trình hóa học
- tính khối lượng chất cần tìm
- tính thể tích khí thoát ra
- đổi số mol ra khối lượng
> Cần có tỉ lệ hệ số đúng.
? Cho C + O₂ → CO₂. Đốt 0,5 mol C thu được
+ 0,5 mol CO₂
- 1 mol CO₂
- 0,25 mol CO₂
- 2 mol CO₂
> Tỉ lệ 1 : 1.
? Cho 2H₂ + O₂ → 2H₂O. Để tạo 0,6 mol nước cần
+ 0,3 mol O₂
- 0,6 mol O₂
- 1,2 mol O₂
- 0,2 mol O₂
> 0,6 : 2 = 0,3 (mol).
? Cho Fe + 2HCl → FeCl₂ + H₂. Hòa tan 5,6 g Fe (M = 56) thu được thể tích H₂ ở đkc là
+ 2,479 L
- 4,958 L
- 24,79 L
- 1,2395 L
> n = 0,1 (mol); V = 0,1 · 24,79 = 2,479 (L).
? Cho 2Al + 6HCl → 2AlCl₃ + 3H₂. 0,2 mol Al tạo ra
+ 0,3 mol H₂
- 0,2 mol H₂
- 0,6 mol H₂
- 0,1 mol H₂
> 0,2 · 3 : 2 = 0,3 (mol).
? Nung CaCO₃ → CaO + CO₂. Từ 25 g CaCO₃ (M = 100) thu được số mol CO₂ là
+ 0,25 mol
- 0,5 mol
- 2,5 mol
- 0,1 mol
> 25 : 100 = 0,25 (mol).
? Khối lượng Cu (M = 64) tạo ra khi 0,15 mol CuO tác dụng hết với H₂ (CuO + H₂ → Cu + H₂O) là
+ 9,6 g
- 6,4 g
- 12 g
- 19,2 g
> 0,15 · 64 = 9,6 (g).
? Cho 4P + 5O₂ → 2P₂O₅. Đốt 0,4 mol P cần
+ 0,5 mol O₂
- 0,4 mol O₂
- 0,32 mol O₂
- 2 mol O₂
> 0,4 · 5 : 4 = 0,5 (mol).
? Hiệu suất phản ứng được tính bằng
+ lượng sản phẩm thực tế chia lượng theo lí thuyết, nhân 100%
- lượng sản phẩm lí thuyết chia lượng thực tế, nhân 100%
- lượng chất tham gia chia lượng sản phẩm, nhân 100%
- lượng sản phẩm thực tế nhân lượng theo lí thuyết
> H = m' · 100% : m.
? Theo lí thuyết thu được 20 g, thực tế thu được 15 g sản phẩm. Hiệu suất là
+ 75%
- 133%
- 5%
- 35%
> 15 : 20 = 0,75.
? Cho S + O₂ → SO₂. Đốt 3,2 g S (M = 32) thu được khối lượng SO₂ (M = 64) là
+ 6,4 g
- 3,2 g
- 64 g
- 4,8 g
> n = 0,1 (mol); m = 6,4 (g).
? Cho 2Na + Cl₂ → 2NaCl. Để có 11,7 g NaCl (M = 58,5) cần khối lượng Na (M = 23) là
+ 4,6 g
- 2,3 g
- 9,2 g
- 11,5 g
> n = 11,7 : 58,5 = 0,2 (mol); m = 0,2 · 23 = 4,6 (g).
? Cho CH₄ + 2O₂ → CO₂ + 2H₂O. Đốt 2 L CH₄ cần thể tích O₂ (cùng điều kiện) là
+ 4 L
- 2 L
- 1 L
- 8 L
> Tỉ lệ thể tích khí bằng tỉ lệ số mol.
? Hiệu suất phản ứng trong thực tế thường nhỏ hơn 100% vì
+ chất phản ứng không hết hoặc sản phẩm bị hao hụt
- khối lượng không được bảo toàn trong phản ứng
- phương trình hóa học chưa được cân bằng
- nguyên tử bị mất đi trong phản ứng
> Khối lượng vẫn được bảo toàn.
? Phản ứng tạo ra 0,2 mol khí CO₂. Thể tích ở đkc là
+ 4,958 L
- 2,479 L
- 8,8 L
- 49,58 L
> 0,2 · 24,79 = 4,958 (L).
? Cho Mg + H₂SO₄ → MgSO₄ + H₂. Để thu được 0,3 mol H₂ cần khối lượng Mg (M = 24) là
+ 7,2 g
- 2,4 g
- 3,6 g
- 72 g
> 0,3 · 24 = 7,2 (g).
T Cho 13 g Zn (M = 65) tác dụng hết với dung dịch H₂SO₄ loãng: Zn + H₂SO₄ → ZnSO₄ + H₂.
+ Số mol Zn là 0,2 mol. | 13 : 65 = 0,2.
+ Thể tích H₂ ở đkc là 4,958 L. | 0,2 · 24,79 = 4,958.
- Khối lượng H₂SO₄ (M = 98) phản ứng là 9,8 g. | 0,2 · 98 = 19,6 g.
- Khối lượng ZnSO₄ (M = 161) là 16,1 g. | 0,2 · 161 = 32,2 g.
T Cho 2KMnO₄ → K₂MnO₄ + MnO₂ + O₂, nung 31,6 g KMnO₄ (M = 158).
+ Số mol KMnO₄ là 0,2 mol. | 31,6 : 158 = 0,2.
- Số mol O₂ tối đa là 0,2 mol. | 0,2 : 2 = 0,1 mol.
+ Thể tích O₂ tối đa ở đkc là 2,479 L. | 0,1 · 24,79 = 2,479.
- Nếu thu được 1,9832 L O₂ thì hiệu suất là 90%. | 1,9832 : 2,479 = 0,8, tức 80%.
T Xét việc tính theo phương trình.
+ Phải đổi về số mol trước khi dùng tỉ lệ hệ số. | Hệ số cho biết tỉ lệ số mol.
- Tỉ lệ khối lượng các chất bằng tỉ lệ hệ số. | Còn phụ thuộc khối lượng mol.
+ Với các chất khí cùng điều kiện, tỉ lệ thể tích bằng tỉ lệ hệ số. | Cùng thể tích chứa cùng số mol.
- Hiệu suất phản ứng có thể lớn hơn 100%. | Sản phẩm thu được không vượt quá lượng lí thuyết.
E Đốt hết 6,2 g P (M = 31) trong oxygen dư: 4P + 5O₂ → 2P₂O₅ (M = 142). Tính khối lượng P₂O₅ và thể tích O₂ ở đkc.
> n(P) = 6,2 : 31 = 0,2 (mol).
> n(P₂O₅) = 0,2 · 2 : 4 = 0,1 (mol); m = 0,1 · 142 = 14,2 (g).
> n(O₂) = 0,2 · 5 : 4 = 0,25 (mol); V = 0,25 · 24,79 = 6,1975 (L).
E Dùng H₂ khử 16 g CuO (M = 80). Tính khối lượng Cu (M = 64) và thể tích H₂ ở đkc.
> CuO + H₂ → Cu + H₂O. n(CuO) = 16 : 80 = 0,2 (mol).
> m(Cu) = 0,2 · 64 = 12,8 (g); V(H₂) = 0,2 · 24,79 = 4,958 (L).
E Nung 50 g CaCO₃ thu được 21 g CaO. Tính hiệu suất phản ứng (CaCO₃ = 100, CaO = 56).
> n(CaCO₃) = 0,5 (mol); theo phương trình m(CaO) = 0,5 · 56 = 28 (g).
> H = 21 · 100% : 28 = 75%.
=== vd | Bài tập vận dụng | Nâng cao | 45
? Cho 11,2 g Fe (M = 56) tác dụng hết với dung dịch H₂SO₄ loãng: Fe + H₂SO₄ → FeSO₄ + H₂. Khối lượng FeSO₄ (M = 152) thu được là
+ 30,4 g
- 15,2 g
- 60,8 g
- 11,2 g
> n(Fe) = 0,2 (mol) = n(FeSO₄); m = 0,2 · 152 = 30,4 (g).
? Theo phương trình, một phản ứng tạo ra tối đa 0,5 mol sản phẩm nhưng thực tế chỉ thu được 0,4 mol. Hiệu suất phản ứng là
+ 80%
- 125%
- 20%
- 90%
> H = 0,4 · 100% : 0,5 = 80%.
? Khử 24 g Fe₂O₃ (M = 160) bằng khí CO: Fe₂O₃ + 3CO → 2Fe + 3CO₂, hiệu suất 80%. Khối lượng Fe thu được là
+ 13,44 g
- 16,8 g
- 21 g
- 6,72 g
> n = 0,15 (mol); Fe lí thuyết: 0,3 · 56 = 16,8 (g); thực tế: 16,8 · 0,8 = 13,44 (g).
? Để điều chế 5,6 g CaO với hiệu suất 80%, khối lượng CaCO₃ cần dùng là
+ 12,5 g
- 10 g
- 8 g
- 7 g
> Lí thuyết cần 10 g; thực tế: 10 : 0,8 = 12,5 (g).
? Khí H₂ cháy trong khí O₂: 2H₂ + O₂ → 2H₂O. Để đốt cháy hết 4,958 L khí H₂ (đkc) cần thể tích khí O₂ (đkc) là
+ 2,479 L
- 4,958 L
- 9,916 L
- 1,2395 L
> n(H₂) = 0,2 (mol); n(O₂) = 0,1 (mol); V = 2,479 (L).
? Kim loại R hóa trị II. Cho 3,6 g R tác dụng hết với HCl thu được 3,7185 L H₂ ở đkc. R là
+ Mg (24)
- Zn (65)
- Fe (56)
- Ca (40)
> n(H₂) = 0,15 (mol) = n(R); M = 3,6 : 0,15 = 24.
? Đốt 1 kg than chứa 96% carbon (C = 12) cần thể tích O₂ ở đkc là
+ 1 983,2 L
- 2 065,8 L
- 2 479 L
- 960 L
> n(C) = 960 : 12 = 80 (mol); V = 80 · 24,79 = 1 983,2 (L).
? Từ 0,1 mol N₂ và H₂ dư thu được 0,05 mol NH₃ (N₂ + 3H₂ → 2NH₃). Hiệu suất phản ứng là
+ 25%
- 50%
- 75%
- 20%
> Lí thuyết: 0,2 mol NH₃; 0,05 : 0,2 = 0,25.
? Hòa tan 2,7 g Al (M = 27) trong 100 mL dung dịch HCl vừa đủ. Nồng độ mol của HCl là
+ 3 mol/L
- 1 mol/L
- 0,3 mol/L
- 6 mol/L
> n(Al) = 0,1; n(HCl) = 0,3 (mol); 0,3 : 0,1 = 3 (mol/L).
T Cho 5,6 g Fe (M = 56) tác dụng hết với dung dịch HCl 1 mol/L: Fe + 2HCl → FeCl₂ + H₂.
+ Số mol HCl phản ứng là 0,2 mol. | 0,1 · 2 = 0,2.
+ Cần ít nhất 200 mL dung dịch HCl. | 0,2 : 1 = 0,2 (L).
- Thể tích H₂ ở đkc là 4,958 L. | 0,1 · 24,79 = 2,479 (L).
+ Khối lượng FeCl₂ (M = 127) là 12,7 g. | 0,1 · 127 = 12,7.
T Một nhà máy nung 10 tấn CaCO₃ nguyên chất, thu được 4,76 tấn CaO.
+ Theo lí thuyết thu được 5,6 tấn CaO. | 10 · 56 : 100 = 5,6.
+ Hiệu suất là 85%. | 4,76 : 5,6 = 0,85.
- Khối lượng CO₂ thoát ra là 4,4 tấn. | Chỉ 85% phản ứng: 4,4 · 0,85 = 3,74 (tấn).
- Muốn hiệu suất cao hơn thì để đá vôi thành khối thật to. | Nên đập nhỏ vừa phải để nhiệt truyền đều.
S Đốt hết 7,437 L khí CH₄ (đkc): CH₄ + 2O₂ → CO₂ + 2H₂O. Khối lượng nước thu được là bao nhiêu?
= 10,8 | g | 7.437/24.79*2*18
> n(CH₄) = 0,3 (mol); n(H₂O) = 0,6 (mol); m = 0,6 · 18 = 10,8 (g).
S Cần bao nhiêu gam KClO₃ (M = 122,5) để điều chế 4,8 g O₂ (2KClO₃ → 2KCl + 3O₂)?
= 12,25 | g | 4.8/32*2/3*122.5
> n(O₂) = 0,15 (mol); n(KClO₃) = 0,1 (mol); m = 12,25 (g).
E Cho 5,4 g Al (M = 27) tác dụng hết với khí chlorine: 2Al + 3Cl₂ → 2AlCl₃ (M = 133,5). Tính thể tích khí Cl₂ cần dùng ở đkc và khối lượng AlCl₃ thu được.
> n(Al) = 5,4 : 27 = 0,2 (mol).
> n(Cl₂) = 0,2 · 3 : 2 = 0,3 (mol); V = 0,3 · 24,79 = 7,437 (L).
> n(AlCl₃) = 0,2 (mol); m = 0,2 · 133,5 = 26,7 (g).
E Cho 24 g Fe₂O₃ (M = 160) tác dụng với khí H₂ dư ở nhiệt độ cao: Fe₂O₃ + 3H₂ → 2Fe + 3H₂O. Thực tế thu được 12,6 g Fe (M = 56). Tính hiệu suất phản ứng theo hai cách: theo khối lượng và theo số mol.
> n(Fe₂O₃) = 24 : 160 = 0,15 (mol). Theo phương trình: n(Fe) = 0,3 (mol), m(Fe) = 0,3 · 56 = 16,8 (g).
> Theo khối lượng: H = 12,6 · 100% : 16,8 = 75%.
> Theo số mol: n'(Fe) = 12,6 : 56 = 0,225 (mol); H = 0,225 · 100% : 0,3 = 75%.
E Một bình gas chứa 12 kg butane C₄H₁₀ (M = 58). Tính khối lượng CO₂ (M = 44) thải ra khi dùng hết bình và cho nhận xét.
> 2C₄H₁₀ + 13O₂ → 8CO₂ + 10H₂O.
> n(C₄H₁₀) = 12 000 : 58 ≈ 206,9 (mol); n(CO₂) ≈ 206,9 · 4 = 827,6 (mol); m ≈ 827,6 · 44 ≈ 36 414 (g), khoảng 36,4 kg.
> Lượng CO₂ gấp khoảng 3 lần khối lượng gas do có thêm oxygen của không khí. Nên tiết kiệm gas, chọn nồi phù hợp, bếp hiệu suất cao.
""", hinh=dict(sd=_sd()))
