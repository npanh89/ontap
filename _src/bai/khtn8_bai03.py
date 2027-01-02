# KHTN 8 (KNTT) - Bai 3
from khtn8_lib import *
def _sd(w=460):
    def o(x, t, s): return hcn(x, 50, 100, 52, "#ecfeff", "#0891b2", 10) + chu(x + 50, 73, t) + chu(x + 50, 92, s, "#475569", 12)
    g = o(10, "Khối lượng", "m (g)") + o(190, "Số mol", "n (mol)") + o(370, "Thể tích khí", "V (L), đkc")
    g += ten(112, 66, 188, 66) + ten(188, 88, 112, 88) + ten(292, 66, 368, 66) + ten(368, 88, 292, 88)
    return svg(480, 130, g + chu(150, 57, "n = m : M", s=12) + chu(150, 106, "m = n · M", s=12) + chu(330, 57, "V = n · 24,79", s=12) + chu(330, 106, "n = V : 24,79", s=12), w)
META, KEY, PHIEU, BAI_TAP = doc(3, r"""
TEN Mol và tỉ khối chất khí | ⚗️
IC 🔢 | Mol | 6,022 · 10²³ hạt, khối lượng mol
IC 🎈 | Thể tích mol | 24,79 lít ở 25 °C, 1 bar
IC ⚖️ | Tỉ khối | So sánh độ nặng nhẹ của các khí
PHAN I. Hình thành kiến thức
@ mo | Hoạt động 1. Mol là gì?
de: Mol là lượng chất chứa 6,022 · 10²³ nguyên tử hoặc phân tử của chất đó.
a) 1 mol nguyên tử carbon chứa [[6,022 · 10²³|12|1]] nguyên tử carbon.
b) 2 mol phân tử nước chứa [[12,044 · 10²³|6,022 · 10²³|3,011 · 10²³]] phân tử nước.
c) 0,5 mol phân tử O₂ chứa [[3,011 · 10²³|6,022 · 10²³|0,5]] phân tử O₂.
d) Số 6,022 · 10²³ gọi là số [[Avogadro|Pascal|Archimedes]], kí hiệu N_A.
@ km | Hoạt động 2. Khối lượng mol
de: Khối lượng mol (M) là khối lượng của 1 mol chất, tính bằng g/mol, có trị số bằng khối lượng nguyên tử hoặc phân tử tính theo amu. Ghép chất với khối lượng mol (H = 1, C = 12, O = 16, Na = 23, Cl = 35,5, Ca = 40).
= H₂O => 18 g/mol
= CO₂ => 44 g/mol
= NaCl => 58,5 g/mol
= O₂ => 32 g/mol
= CaCO₃ => 100 g/mol
@ tt | Hoạt động 3. Thể tích mol của chất khí
de: Ở điều kiện chuẩn (25 °C, 1 bar), 1 mol của mọi chất khí có thể tích 24,79 lít.
a) 2 mol khí H₂ ở đkc có thể tích 2 · 24,79 = [[49,58|24,79|12,395]] L.
b) 0,1 mol khí CO₂ ở đkc có thể tích [[2,479|24,79|247,9]] L.
c) 12,395 L khí N₂ ở đkc có số mol là [[0,5|2|1]] mol.
d) Ở cùng nhiệt độ, áp suất, hai thể tích khí bằng nhau chứa số phân tử [[bằng nhau|khác nhau]].
@ cd | Hoạt động 4. Chuyển đổi giữa các đại lượng
de: Dùng sơ đồ để tính.{{sd}}
a) Số mol của 36 g nước là 36 : 18 = [[2|0,5|648]] mol.
b) Khối lượng của 0,25 mol CaCO₃ là [[25|400|100,25]] g.
c) Số mol của 8 g khí O₂ là [[0,25|0,5|4]] mol; thể tích ở đkc là [[6,1975|12,395|24,79]] L.
@ tk | Hoạt động 5. Tỉ khối của chất khí
de: Tỉ khối của khí A so với khí B: d(A/B) = M_A : M_B. Coi không khí gồm 20% O₂ và 80% N₂ về thể tích thì 1 mol không khí nặng 0,2 · 32 + 0,8 · 28 = 28,8 (g), nên khối lượng mol trung bình là 28,8 g/mol (có thể làm tròn 29 g/mol).
a) Tỉ khối của CO₂ so với H₂ là 44 : 2 = [[22|88|42]].
b) Khí CO₂ [[nặng hơn|nhẹ hơn]] không khí khoảng 44 : 28,8 ≈ [[1,53|0,65|15,2]] lần.
c) Khí H₂ [[nhẹ hơn|nặng hơn]] không khí nên bóng bơm hydrogen sẽ [[bay lên|rơi xuống]].
d) Thu khí CO₂ bằng cách đẩy không khí phải đặt bình [[ngửa|úp]], thu khí H₂ phải đặt bình [[úp|ngửa]].
PHAN II. Luyện tập
@ b1 | Bài 1. Hoàn thành bảng
de: Ở đkc, tính các giá trị còn thiếu.
a) 11 g CO₂: n = [[0,25|4|0,5]] mol; V = [[6,1975|2,479|99,16]] L.
b) 7,437 L khí SO₂ (M = 64): n = [[0,3|3|0,03]] mol; m = [[19,2|64|213]] g.
c) 0,15 mol khí H₂: m = [[0,3|0,15|3]] g; V = [[3,7185|24,79|37,185]] L.
@ b2 | Bài 2. Tìm khí chưa biết
de: Khí X có tỉ khối so với hydrogen là 16. Tính khối lượng mol, biết X là đơn chất, cho biết X nặng hay nhẹ hơn không khí.
mau: M của X = 16 · 2 = 32 (g/mol). X là đơn chất khí có M = 32 nên X là O₂.
mau: 32 : 28,8 ≈ 1,11 nên X nặng hơn không khí khoảng 1,11 lần.
PHAN III. Vận dụng
@ vd | Bài 3. An toàn ở đáy giếng
de: Vì sao trong lòng giếng khơi bỏ hoang, hầm sâu thường tích tụ khí carbon dioxide? Nêu cách kiểm tra và việc cần làm trước khi xuống giếng.
mau: CO₂ nặng hơn không khí khoảng 1,53 lần nên lắng xuống đáy giếng, đẩy oxygen lên trên. Khí này sinh ra do phân hủy chất hữu cơ.
mau: Thả ngọn nến đang cháy xuống, nếu nến tắt thì thiếu oxygen, không được xuống. Cần bơm thông khí, có người ở trên, dây an toàn và thiết bị thở.
=== cb | Bài tập cơ bản | Cơ bản | 35
? 1 mol chất chứa bao nhiêu nguyên tử hoặc phân tử chất đó?
+ 6,022 · 10²³
- 6,022 · 10²²
- 3,011 · 10²³
- 24,79
> Đó là số Avogadro.
? Khối lượng mol có đơn vị là
+ g/mol
- g
- mol
- L/mol
> Là khối lượng của 1 mol chất tính bằng gam.
? Ở 25 °C, 1 bar, 1 mol khí bất kì có thể tích
+ 24,79 L
- 22,4 L
- 24 L
- 28,8 L
> Đây là điều kiện chuẩn (đkc).
? Công thức tính số mol theo khối lượng là
+ n = m : M
- n = m · M
- n = M : m
- n = m + M
> Ví dụ 18 g nước có n = 18 : 18 = 1 (mol).
? Khối lượng mol của H₂SO₄ (H = 1, S = 32, O = 16) là
+ 98 g/mol
- 49 g/mol
- 96 g/mol
- 82 g/mol
> 2 · 1 + 32 + 4 · 16 = 98.
? Số mol của 5,6 g sắt (Fe = 56) là
+ 0,1 mol
- 1 mol
- 10 mol
- 0,01 mol
> 5,6 : 56 = 0,1 (mol).
? Khối lượng của 0,2 mol NaOH (M = 40) là
+ 8 g
- 200 g
- 4 g
- 0,005 g
> 0,2 · 40 = 8 (g).
? Thể tích của 0,3 mol khí O₂ ở đkc là
+ 7,437 L
- 24,79 L
- 9,6 L
- 74,37 L
> 0,3 · 24,79 = 7,437 (L).
? Số mol của 4,958 L khí H₂ ở đkc là
+ 0,2 mol
- 2 mol
- 0,5 mol
- 0,4 mol
> 4,958 : 24,79 = 0,2 (mol).
? Tỉ khối của khí O₂ so với khí H₂ là
+ 16
- 32
- 8
- 2
> 32 : 2 = 16.
? Khí nào nhẹ hơn không khí?
+ NH₃ (M = 17)
- CO₂ (M = 44)
- SO₂ (M = 64)
- Cl₂ (M = 71)
> 17 nhỏ hơn 28,8.
? Khí nào nặng hơn không khí?
+ CO₂ (M = 44)
- H₂ (M = 2)
- CH₄ (M = 16)
- N₂ (M = 28)
> 44 lớn hơn 28,8.
? 3 mol phân tử nước chứa
+ 18,066 · 10²³ phân tử
- 6,022 · 10²³ phân tử
- 2,007 · 10²³ phân tử
- 54 · 10²³ phân tử
> 3 · 6,022 · 10²³ = 18,066 · 10²³.
? Ở cùng điều kiện, 1 mol khí H₂ và 1 mol khí CO₂ có
+ thể tích bằng nhau
- khối lượng bằng nhau
- số nguyên tử bằng nhau
- màu khác nhau
> Ở cùng nhiệt độ, áp suất, 1 mol khí nào cũng chiếm thể tích như nhau. Khối lượng là 2 g và 44 g.
? Thu khí hydrogen bằng cách đẩy không khí phải
+ úp miệng bình xuống
- ngửa miệng bình lên
- đặt bình nằm ngang
- đổ đầy cát vào bình
> Hydrogen nhẹ hơn không khí nên bay lên, giữ lại trong bình úp.
? Bóng bơm khí nào bay lên được trong không khí?
+ Helium (M = 4)
- Oxygen (M = 32)
- Carbon dioxide (M = 44)
- Argon (M = 40)
> Helium nhẹ hơn không khí và không cháy nên an toàn hơn hydrogen.
T Xét 6,4 g khí O₂ ở đkc (M = 32).
+ Số mol là 0,2 mol. | 6,4 : 32 = 0,2.
+ Thể tích là 4,958 L. | 0,2 · 24,79 = 4,958.
- Số phân tử là 6,022 · 10²³. | 0,2 · 6,022 · 10²³ = 1,2044 · 10²³.
- Số mol nguyên tử O là 0,2 mol. | Mỗi phân tử có 2 nguyên tử nên là 0,4 mol.
T Xét khái niệm mol và khối lượng mol.
+ 1 mol Fe nặng 56 g. | Fe = 56 amu nên M = 56 g/mol.
- 1 mol Fe và 1 mol Cu có khối lượng bằng nhau. | 56 g và 64 g.
+ 1 mol Fe và 1 mol Cu có số nguyên tử bằng nhau. | Đều là 6,022 · 10²³.
- 1 mol nước lỏng có thể tích 24,79 L. | Thể tích mol 24,79 L chỉ dùng cho chất khí ở đkc.
T Xét khí A có tỉ khối so với H₂ bằng 22.
+ Khối lượng mol của A là 44 g/mol. | 22 · 2 = 44.
+ A có thể là CO₂. | 12 + 2 · 16 = 44.
- A nhẹ hơn không khí. | 44 : 28,8 ≈ 1,53 nên nặng hơn.
+ 0,5 mol khí A nặng 22 g. | 0,5 · 44 = 22.
E Tính khối lượng mol của: a) Al₂O₃; b) Ca(OH)₂; c) C₆H₁₂O₆ (Al = 27, O = 16, Ca = 40, H = 1, C = 12).
> a) 2 · 27 + 3 · 16 = 102 (g/mol).
> b) 40 + 2 · (16 + 1) = 74 (g/mol).
> c) 6 · 12 + 12 · 1 + 6 · 16 = 180 (g/mol).
E Tính khối lượng và thể tích ở đkc của 0,4 mol khí N₂ (M = 28).
> m = 0,4 · 28 = 11,2 (g).
> V = 0,4 · 24,79 = 9,916 (L).
E Tính tỉ khối của khí CH₄ và khí SO₂ so với không khí. Kết luận.
> CH₄: 16 : 28,8 ≈ 0,56, nhẹ hơn không khí.
> SO₂: 64 : 28,8 ≈ 2,22, nặng hơn không khí khoảng 2,22 lần.
=== vd | Bài tập vận dụng | Nâng cao | 40
? Hỗn hợp gồm 0,1 mol CO₂ và 0,3 mol O₂ ở đkc có thể tích
+ 9,916 L
- 2,479 L
- 7,437 L
- 4,958 L
> (0,1 + 0,3) · 24,79 = 9,916 (L).
? Khối lượng của 3,7185 L khí NH₃ (M = 17) ở đkc là
+ 2,55 g
- 0,15 g
- 17 g
- 63,2 g
> n = 3,7185 : 24,79 = 0,15 (mol); m = 0,15 · 17 = 2,55 (g).
? Khí X gồm nguyên tố S và O, có tỉ khối so với H₂ là 32. Công thức của X là
+ SO₂
- SO₃
- S₂O
- SO
> M = 32 · 2 = 64 = 32 + 2 · 16.
? Khối lượng của hỗn hợp 0,2 mol H₂ và 0,1 mol N₂ là
+ 3,2 g
- 9 g
- 30 g
- 2,8 g
> 0,2 · 2 + 0,1 · 28 = 3,2 (g).
? Có 9 g nước. Số nguyên tử hydrogen trong đó là
+ 6,022 · 10²³
- 3,011 · 10²³
- 12,044 · 10²³
- 9 · 10²³
> n nước = 9 : 18 = 0,5 (mol); H là 0,5 · 2 = 1 (mol) nguyên tử.
? Coi không khí gồm 20% O₂ và 80% N₂ về thể tích. Trong 1 mol không khí, khối lượng N₂ (M = 28) là
+ 22,4 g
- 28 g
- 6,4 g
- 80 g
> n(N₂) = 0,8 (mol); m = 0,8 · 28 = 22,4 (g).
? 4,8 g một kim loại có số mol 0,2 mol. Kim loại đó là
+ Mg (24)
- Fe (56)
- Al (27)
- Ca (40)
> M = 4,8 : 0,2 = 24 (g/mol).
? Khi bị rò rỉ gas (chủ yếu propane, butane, M = 44 và 58), khí gas thường
+ tích tụ ở sát sàn nhà
- bay lên trần nhà
- tan hết trong tường
- biến mất ngay
> Gas nặng hơn không khí nên lắng xuống thấp, phải mở cửa, không bật công tắc điện.
? Một giọt nước nặng 0,05 g có số mol khoảng
+ 0,0028 mol
- 0,9 mol
- 0,05 mol
- 0,28 mol
> 0,05 : 18 ≈ 0,0028 (mol).
T Bình A chứa 8 g khí O₂, bình B chứa 11 g khí CO₂, hai bình cùng nhiệt độ, áp suất.
+ Số mol khí trong hai bình bằng nhau. | 8 : 32 = 0,25 và 11 : 44 = 0,25.
+ Thể tích hai bình bằng nhau. | Cùng số mol, cùng điều kiện.
- Số nguyên tử O trong hai bình khác nhau. | Mỗi phân tử O₂ và CO₂ đều có 2 nguyên tử O nên bằng nhau.
- Bình B có nhiều phân tử hơn vì nặng hơn. | Số phân tử bằng nhau.
T Một khinh khí cầu chứa 991,6 L khí helium (M = 4) ở đkc.
+ Số mol helium là 40 mol. | 991,6 : 24,79 = 40.
+ Khối lượng helium là 160 g. | 40 · 4 = 160.
- Khối lượng không khí cùng thể tích nhẹ hơn 160 g. | 40 · 28,8 = 1 152 (g), nặng hơn.
- Thay helium bằng CO₂ thì khí cầu vẫn bay lên. | CO₂ nặng hơn không khí.
S Cần bao nhiêu gam khí N₂ (M = 28) để có thể tích bằng thể tích của 16 g khí O₂ ở cùng điều kiện?
= 14 | g | 16/32*28
> n = 16 : 32 = 0,5 (mol); m = 0,5 · 28 = 14 (g).
S Khí Y có tỉ khối so với không khí bằng 1,25. Khối lượng mol của Y là bao nhiêu (lấy không khí 28,8 g/mol)?
= 36 | g/mol | 1.25*28.8
> 1,25 · 28,8 = 36 (g/mol).
E Một quả bóng chứa 0,5 mol khí helium (M = 4), quả bóng khác chứa 0,5 mol khí CO₂ (M = 44), hai quả cùng điều kiện. So sánh thể tích khí, khối lượng khí và cho biết quả nào có thể bay lên, giải thích bằng tỉ khối so với không khí.
> Thể tích hai khí bằng nhau vì cùng số mol, cùng điều kiện.
> Khối lượng helium: 0,5 · 4 = 2 (g); khối lượng CO₂: 0,5 · 44 = 22 (g).
> Tỉ khối so với không khí: helium 4 : 28,8 ≈ 0,14; CO₂ 44 : 28,8 ≈ 1,53. Chỉ quả chứa helium có thể bay lên vì helium nhẹ hơn không khí.
E Có ba bình khí mất nhãn: H₂, O₂, CO₂, cùng thể tích, cùng điều kiện, vỏ bình giống nhau. Nêu cách nhận biết chỉ bằng cân và giải thích.
> Cùng thể tích, cùng điều kiện nên số mol bằng nhau. Khối lượng khí tỉ lệ với khối lượng mol: H₂ (2), O₂ (32), CO₂ (44).
> Bình nhẹ nhất chứa H₂, bình nặng nhất chứa CO₂, bình còn lại chứa O₂.
E Một người hít vào khoảng 0,5 L không khí mỗi lần, 16 lần mỗi phút; O₂ chiếm 20% thể tích. Tính số mol O₂ hít vào trong 1 giờ ở đkc (làm tròn đến hàng phần mười).
> Thể tích không khí trong 1 giờ: 0,5 · 16 · 60 = 480 (L).
> Thể tích O₂: 480 · 0,2 = 96 (L). Số mol: 96 : 24,79 ≈ 3,9 (mol).
""", hinh=dict(sd=_sd()))
