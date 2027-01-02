from li12 import bai
B = bai(22, "Phản ứng hạt nhân và năng lượng liên kết", "💥", """
⚖️ | Phản ứng hạt nhân | Bảo toàn số khối và điện tích
🔗 | Năng lượng liên kết | Độ hụt khối, E = mc²
📈 | Năng lượng liên kết riêng | So sánh độ bền vững của hạt nhân
💥 | Phân hạch, tổng hợp hạt nhân | Hai loại phản ứng tỏa năng lượng
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Phản ứng hạt nhân
: a) Phản ứng hạt nhân là quá trình dẫn đến sự biến đổi [[hạt nhân|lớp vỏ electron|phân tử]].
: b) Trong phản ứng hạt nhân có sự bảo toàn [[số khối và điện tích|số neutron|khối lượng nghỉ]].
: c) Phản ứng ¹⁴N + ⁴He → ¹⁷O + X. Hạt X có A = [[1|0|2]], Z = [[1|0|2]] nên là [[proton|neutron|electron]] (¹⁴N có Z = 7, O có Z = 8).
@ Hoạt động 2. Hệ thức Einstein và độ hụt khối
: a) Vật có khối lượng m thì có năng lượng tương ứng E = [[mc²|mc|mc²/2]].
: b) 1 amu·c² ≈ [[931,5 MeV|0,511 MeV|1 MeV]].
: c) Khối lượng hạt nhân luôn [[nhỏ hơn|lớn hơn|bằng]] tổng khối lượng các nucleon tạo thành nó. Phần chênh lệch gọi là [[độ hụt khối|số khối|độ phóng xạ]].
: d) Δm = [[Z·mₚ + (A − Z)·mₙ − m|m − Z·mₚ − (A − Z)·mₙ|Z·mₙ + (A − Z)·mₚ − m]].
@ Hoạt động 3. Năng lượng liên kết
: a) Năng lượng liên kết: E_lk = [[Δm·c²|Δm/c²|m·c²]], là năng lượng tối thiểu để [[tách hạt nhân thành các nucleon riêng rẽ|tách electron khỏi nguyên tử|đốt cháy hạt nhân]].
: b) Năng lượng liên kết riêng bằng [[E_lk/A|E_lk/Z|E_lk·A]].
: c) Hạt nhân có năng lượng liên kết riêng càng lớn thì càng [[bền vững|kém bền vững|nặng]].
: d) Các hạt nhân bền vững nhất có số khối A nằm trong khoảng [[từ 50 đến 80|từ 1 đến 20|trên 200]], năng lượng liên kết riêng cỡ [[8,8 MeV/nucleon|1 MeV/nucleon|88 MeV/nucleon]].
@ Hoạt động 4. Phân hạch và tổng hợp hạt nhân
{{phan_hach()}}
: a) Phản ứng phân hạch: một hạt nhân [[nặng|nhẹ]] vỡ thành hai hạt nhân [[nhẹ hơn|nặng hơn]], kèm theo một vài [[neutron|proton|electron]], tỏa năng lượng.
: b) Neutron sinh ra có thể gây phân hạch tiếp, tạo thành phản ứng [[dây chuyền|hóa học|thuận nghịch]].
: c) Phản ứng tổng hợp hạt nhân: hai hạt nhân [[nhẹ|nặng]] kết hợp thành hạt nhân [[nặng hơn|nhẹ hơn]], tỏa năng lượng.
: d) Phản ứng tổng hợp hạt nhân cần nhiệt độ [[hàng chục triệu đến hàng trăm triệu độ|vài trăm độ|rất thấp]]. Nó là nguồn năng lượng của [[Mặt Trời và các ngôi sao|nhà máy điện hạt nhân hiện nay|pin Mặt Trời]].
! cả hai phản ứng tỏa năng lượng vì hạt nhân tạo thành có năng lượng liên kết riêng lớn hơn.
@@ II. Vận dụng
@w Hoạt động 5. Tính năng lượng liên kết của heli
Cho m(⁴He) = 4,0015 amu, mₚ = 1,0073 amu, mₙ = 1,0087 amu, 1 amu·c² = 931,5 MeV. Tính độ hụt khối, năng lượng liên kết và năng lượng liên kết riêng.
> Δm = 2 · 1,0073 + 2 · 1,0087 − 4,0015 = 0,0305 amu. E_lk = 0,0305 · 931,5 ≈ 28,4 MeV. Năng lượng liên kết riêng: 28,4 : 4 ≈ 7,1 MeV/nucleon.
@w Hoạt động 6. So sánh phân hạch và tổng hợp hạt nhân
Lập bảng so sánh hai loại phản ứng về: hạt nhân tham gia, điều kiện, ứng dụng.
> {{bang(" | Phân hạch | Tổng hợp hạt nhân;;Hạt nhân tham gia | Hạt nhân nặng (²³⁵U, ²³⁹Pu) | Hạt nhân nhẹ (²H, ³H);;Điều kiện | Bắn neutron, đủ khối lượng tới hạn để duy trì dây chuyền | Nhiệt độ rất cao, mật độ đủ lớn, thời gian giữ đủ dài;;Có trong thực tế | Nhà máy điện hạt nhân, bom nguyên tử | Mặt Trời, các ngôi sao, bom khinh khí, lò thử nghiệm")}}
""", r"""
# cb | Kiến thức cơ bản | Cơ bản | 30
? Trong phản ứng hạt nhân, đại lượng nào sau đây KHÔNG được bảo toàn?
= Tổng khối lượng nghỉ.
- Tổng điện tích.
- Tổng số nucleon.
- Năng lượng toàn phần.
> Một phần khối lượng nghỉ chuyển thành năng lượng (hoặc ngược lại).
? Hệ thức Einstein giữa năng lượng và khối lượng là
= $E=mc^2$.
- $E=mc$.
- $E=\dfrac12mc^2$.
- $E=\dfrac{m}{c^2}$.
> c là tốc độ ánh sáng trong chân không.
? Độ hụt khối của hạt nhân $_Z^A\text{X}$ có khối lượng m là
= $\Delta m=Zm_p+(A-Z)m_n-m$.
- $\Delta m=Zm_n+(A-Z)m_p-m$.
- $\Delta m=m-Zm_p-(A-Z)m_n$.
- $\Delta m=Am_p-m$.
> Tổng khối lượng các nucleon riêng rẽ trừ khối lượng hạt nhân.
? Năng lượng liên kết của hạt nhân là
= năng lượng tối thiểu cần cung cấp để tách hạt nhân thành các nucleon riêng rẽ.
- năng lượng cần để tách electron khỏi nguyên tử.
- động năng của các nucleon trong hạt nhân.
- năng lượng tỏa ra khi hạt nhân phóng xạ.
> Cũng bằng năng lượng tỏa ra khi các nucleon riêng rẽ kết hợp thành hạt nhân.
? Mức độ bền vững của hạt nhân được đánh giá qua
= năng lượng liên kết riêng.
- năng lượng liên kết.
- độ hụt khối.
- số khối.
> Năng lượng liên kết riêng càng lớn thì hạt nhân càng bền.
? Năng lượng liên kết riêng được tính bằng
= $\dfrac{E_{lk}}{A}$.
- $\dfrac{E_{lk}}{Z}$.
- $E_{lk}\cdot A$.
- $\dfrac{E_{lk}}{A-Z}$.
> Là năng lượng liên kết tính cho một nucleon.
? Phản ứng phân hạch là phản ứng trong đó
= một hạt nhân nặng vỡ thành hai hạt nhân nhẹ hơn.
- hai hạt nhân nhẹ kết hợp thành hạt nhân nặng hơn.
- hạt nhân tự phát ra tia β.
- electron bật ra khỏi nguyên tử.
> Thường kèm theo phát ra 2 đến 3 neutron và tỏa năng lượng.
? Phản ứng nào sau đây là phản ứng tổng hợp hạt nhân?
= $_1^2\text{H}+{}_1^3\text{H}\to{}_2^4\text{He}+{}_0^1\text{n}$.
- $_0^1\text{n}+{}_{92}^{235}\text{U}\to{}_{39}^{95}\text{Y}+{}_{53}^{138}\text{I}+3{}_0^1\text{n}$.
- $_{88}^{226}\text{Ra}\to{}_2^4\text{He}+{}_{86}^{222}\text{Rn}$.
- $_6^{14}\text{C}\to{}_{-1}^{0}\text{e}+{}_7^{14}\text{N}$.
> Hai hạt nhân hydrogen nhẹ kết hợp thành heli.
? Năng lượng của Mặt Trời có nguồn gốc từ
= phản ứng tổng hợp hạt nhân.
- phản ứng phân hạch.
- phản ứng cháy của khí hydrogen với oxygen.
- sự phân rã phóng xạ của uranium.
> Hydrogen tổng hợp thành heli ở nhiệt độ hàng chục triệu độ.
? Hạt X trong phản ứng $_4^9\text{Be}+{}_2^4\text{He}\to{}_6^{12}\text{C}+\text{X}$ là
= neutron.
- proton.
- electron.
- hạt α.
> A = 9 + 4 − 12 = 1; Z = 4 + 2 − 6 = 0.
? Hạt X trong phản ứng $_{13}^{27}\text{Al}+{}_2^4\text{He}\to{}_{15}^{30}\text{P}+\text{X}$ là
= $_0^1\text{n}$.
- $_1^1\text{H}$.
- $_{-1}^{0}\text{e}$.
- $_1^2\text{H}$.
> A = 27 + 4 − 30 = 1; Z = 13 + 2 − 15 = 0.
? Để phản ứng phân hạch dây chuyền tự duy trì có kiểm soát, số neutron trung bình còn lại sau mỗi phân hạch gây được phân hạch mới là
= k = 1.
- k nhỏ hơn 1.
- k lớn hơn 1 nhiều.
- k = 0.
> k nhỏ hơn 1 thì phản ứng tắt dần, k lớn hơn 1 thì tăng nhanh như trong bom nguyên tử.
? Lí do chính làm phản ứng tổng hợp hạt nhân cần nhiệt độ rất cao là
= để các hạt nhân có động năng đủ lớn thắng lực đẩy tĩnh điện giữa chúng.
- để các hạt nhân vỡ ra thành nucleon.
- để tạo ra neutron tự do.
- để các electron kết hợp với hạt nhân.
> Các hạt nhân cùng mang điện dương nên đẩy nhau. Chúng phải đến rất gần thì lực hạt nhân mới tác dụng.
? Trong các hạt nhân sau, hạt nhân bền vững nhất là
= $_{26}^{56}\text{Fe}$.
- $_2^4\text{He}$.
- $_{92}^{235}\text{U}$.
- $_1^2\text{H}$.
> Năng lượng liên kết riêng của ⁵⁶Fe khoảng 8,8 MeV/nucleon, gần như lớn nhất.
?ds Xét năng lượng liên kết của hạt nhân.
+ Khối lượng hạt nhân nhỏ hơn tổng khối lượng các nucleon riêng rẽ tạo thành nó. > Vì có độ hụt khối.
- Hạt nhân có năng lượng liên kết càng lớn thì luôn càng bền vững. > Phải so sánh năng lượng liên kết riêng.
+ Năng lượng liên kết riêng của các hạt nhân trung bình lớn hơn của hạt nhân rất nặng. > Vì vậy phân hạch hạt nhân nặng tỏa năng lượng.
- Năng lượng liên kết của proton (¹H) bằng 938 MeV. > Hạt nhân ¹H chỉ có một nucleon nên năng lượng liên kết bằng 0.
?ds Phản ứng $_0^1\text{n}+{}_{92}^{235}\text{U}\to{}_{56}^{141}\text{Ba}+{}_{36}^{92}\text{Kr}+x\,{}_0^1\text{n}$.
+ Giá trị x = 3. > 1 + 235 = 141 + 92 + x. ## 236-141-92==3
+ Đây là phản ứng phân hạch. > Hạt nhân nặng vỡ thành hai hạt nhân trung bình.
- Phản ứng này thu năng lượng. > Mỗi phân hạch ²³⁵U tỏa khoảng 200 MeV.
- Tổng điện tích hai vế không bằng nhau. > 92 = 56 + 36. ## 56+36!=92
?ds So sánh phân hạch và tổng hợp hạt nhân.
+ Cả hai đều tỏa năng lượng. > Hạt nhân tạo thành có năng lượng liên kết riêng lớn hơn.
+ Tính trên cùng khối lượng nhiên liệu, tổng hợp hạt nhân tỏa năng lượng nhiều hơn phân hạch. > Khoảng 4 lần với nhiên liệu ²H và ³H so với ²³⁵U.
- Các nhà máy điện hạt nhân hiện nay dùng phản ứng tổng hợp hạt nhân. > Dùng phản ứng phân hạch.
- Phản ứng tổng hợp hạt nhân xảy ra dễ dàng ở nhiệt độ phòng. > Cần nhiệt độ rất cao.
?tl Nêu các định luật bảo toàn dùng trong phản ứng hạt nhân và viết hệ thức cho phản ứng $_{Z_1}^{A_1}\text{A}+{}_{Z_2}^{A_2}\text{B}\to{}_{Z_3}^{A_3}\text{C}+{}_{Z_4}^{A_4}\text{D}$.
> Bảo toàn số khối (số nucleon): A₁ + A₂ = A₃ + A₄. Bảo toàn điện tích: Z₁ + Z₂ = Z₃ + Z₄. Ngoài ra còn bảo toàn năng lượng toàn phần và bảo toàn động lượng. Khối lượng nghỉ không được bảo toàn.
?tl Vì sao cả phản ứng phân hạch hạt nhân nặng và tổng hợp hạt nhân nhẹ đều tỏa năng lượng?
> Hạt nhân có số khối trung bình (A từ 50 đến 80) có năng lượng liên kết riêng lớn nhất. Khi hạt nhân nặng vỡ thành hai hạt nhân trung bình, hoặc các hạt nhân nhẹ kết hợp thành hạt nhân nặng hơn, năng lượng liên kết riêng đều tăng. Tổng khối lượng nghỉ của các hạt sau phản ứng nhỏ hơn trước phản ứng, phần khối lượng giảm đi chuyển thành năng lượng tỏa ra.
# lt | Luyện tập: độ hụt khối, năng lượng liên kết | Trung bình | 40
? Hạt nhân deuterium $_1^2\text{H}$ có khối lượng 2,0136 amu, mₚ = 1,0073 amu, mₙ = 1,0087 amu. Độ hụt khối là
= 0,0024 amu. ## 1.0073+1.0087-2.0136
- 0,0240 amu.
- 2,0160 amu.
- 0,0014 amu.
> Δm = 1,0073 + 1,0087 − 2,0136 = 0,0024 amu.
? Hạt nhân deuterium có độ hụt khối 0,0024 amu. Năng lượng liên kết khoảng (1 amu·c² = 931,5 MeV)
= 2,24 MeV. ## .0024*931.5
- 22,4 MeV.
- 1,12 MeV.
- 0,22 MeV.
> 0,0024 · 931,5 ≈ 2,24 MeV.
? Hạt nhân $_{26}^{56}\text{Fe}$ có năng lượng liên kết 492 MeV. Năng lượng liên kết riêng khoảng
= 8,79 MeV/nucleon. ## 492/56
- 18,9 MeV/nucleon.
- 16,4 MeV/nucleon.
- 6,0 MeV/nucleon.
> 492 : 56 ≈ 8,79.
? Cho năng lượng liên kết: $_2^4\text{He}$ 28,4 MeV; $_3^7\text{Li}$ 39,2 MeV; $_{6}^{12}\text{C}$ 92,2 MeV; $_1^2\text{H}$ 2,2 MeV. Hạt nhân bền vững nhất là
= $_{6}^{12}\text{C}$.
- $_2^4\text{He}$.
- $_3^7\text{Li}$.
- $_1^2\text{H}$.
> Năng lượng liên kết riêng: He 7,1; Li 5,6; C 7,68; H 1,1 (MeV/nucleon). ## 92.2/12>28.4/4>39.2/7
? Phản ứng hạt nhân có tổng khối lượng nghỉ trước là 5,0301 amu, sau là 5,0113 amu. Phản ứng
= tỏa năng lượng 17,5 MeV.
- thu năng lượng 17,5 MeV.
- tỏa năng lượng 1,75 MeV.
- thu năng lượng 1,75 MeV.
> (5,0301 − 5,0113) · 931,5 = 0,0188 · 931,5 ≈ 17,5 MeV, khối lượng giảm nên tỏa năng lượng. ## abs(.0188*931.5-17.5)<.05
? Khối lượng 1 g vật chất, nếu chuyển hoàn toàn thành năng lượng, sẽ cho
= 9·10¹³ J. ## 1e-3*9e16
- 9·10¹⁶ J.
- 3·10⁵ J.
- 4,5·10¹³ J.
> E = 10⁻³ · (3·10⁸)² = 9·10¹³ J.
? Cho phản ứng $_1^1\text{p}+{}_3^7\text{Li}\to2\,\text{X}$. Hạt X là
= $_2^4\text{He}$.
- $_2^3\text{He}$.
- $_1^2\text{H}$.
- $_1^3\text{H}$.
> 2A = 8 nên A = 4; 2Z = 4 nên Z = 2.
? Mỗi phân hạch $_{92}^{235}\text{U}$ tỏa 200 MeV. Đổi ra jun, năng lượng này là
= 3,2·10⁻¹¹ J. ## 200*1.6e-13
- 3,2·10⁻¹⁷ J.
- 1,25·10¹⁵ J.
- 3,2·10⁻¹³ J.
> 200 · 1,6·10⁻¹³ = 3,2·10⁻¹¹ J.
? Cho đồ thị năng lượng liên kết riêng theo số khối. Nhận xét nào đúng?{{do_thi2([(XA, "", [(2, 1.1), (3, 2.7), (4, 7.1), (7, 5.6), (12, 7.7), (16, 8.0), (30, 8.5), (56, 8.8), (80, 8.7), (120, 8.5), (160, 8.2), (200, 7.9), (238, 7.6)])], "A", "MeV/nucleon", (0, 250, 50), (0, 10, 2))}}
= Các hạt nhân có A quanh 56 bền vững nhất.
- Hạt nhân càng nặng càng bền vững.
- Hạt nhân càng nhẹ càng bền vững.
- Mọi hạt nhân bền vững như nhau.
> Đồ thị đạt cực đại ở vùng A từ 50 đến 80.
? Muốn tách hạt nhân $_2^4\text{He}$ (E_lk = 28,4 MeV) thành hai hạt nhân $_1^2\text{H}$ (E_lk = 2,2 MeV mỗi hạt), cần cung cấp tối thiểu
= 24 MeV. ## 28.4-4.4
- 28,4 MeV.
- 26,2 MeV.
- 4,4 MeV.
> ΔE = 28,4 − 2 · 2,2 = 24 MeV.
? Phản ứng nào dưới đây viết ĐÚNG theo các định luật bảo toàn?
= $_7^{14}\text{N}+{}_2^4\text{He}\to{}_8^{17}\text{O}+{}_1^1\text{H}$.
- $_7^{14}\text{N}+{}_2^4\text{He}\to{}_8^{17}\text{O}+{}_0^1\text{n}$.
- $_7^{14}\text{N}+{}_2^4\text{He}\to{}_8^{18}\text{O}+{}_1^1\text{H}$.
- $_7^{14}\text{N}+{}_2^4\text{He}\to{}_9^{17}\text{F}+{}_1^1\text{H}$.
> 14 + 4 = 17 + 1 và 7 + 2 = 8 + 1. Đây là phản ứng đầu tiên do Rutherford thực hiện.
? Trong phản ứng dây chuyền với k = 2, từ 1 hạt nhân phân hạch ban đầu, đến thế hệ thứ 10 (coi hạt ban đầu là thế hệ 0) số phân hạch ở thế hệ đó là
= 1024. ## 2**10
- 20.
- 512.
- 100.
> Mỗi thế hệ tăng gấp đôi: 2¹⁰ = 1024.
?ds Hạt nhân $_8^{16}\text{O}$ có khối lượng 15,9904 amu, mₚ = 1,0073 amu, mₙ = 1,0087 amu, 1 amu·c² = 931,5 MeV.
+ Tổng khối lượng các nucleon riêng rẽ là 16,1280 amu. > 8 · (1,0073 + 1,0087). ## abs(8*2.016-16.128)<1e-9
+ Độ hụt khối là 0,1376 amu. > 16,1280 − 15,9904. ## abs(16.128-15.9904-.1376)<1e-9
- Năng lượng liên kết khoảng 12,8 MeV. > 0,1376 · 931,5 ≈ 128,2 MeV. ## .1376*931.5<20
+ Năng lượng liên kết riêng khoảng 8,0 MeV/nucleon. > 128,2 : 16. ## abs(.1376*931.5/16-8.01)<.01
?ds Phản ứng $_1^2\text{H}+{}_1^3\text{H}\to{}_2^4\text{He}+{}_0^1\text{n}$. Cho khối lượng: 2,0136; 3,0155; 4,0015; 1,0087 (amu).
+ Tổng khối lượng trước phản ứng là 5,0291 amu. > 2,0136 + 3,0155. ## abs(2.0136+3.0155-5.0291)<1e-9
+ Phản ứng tỏa năng lượng khoảng 17,6 MeV. > (5,0291 − 5,0102) · 931,5. ## abs((5.0291-5.0102)*931.5-17.6)<.05
- Đây là phản ứng phân hạch. > Là phản ứng tổng hợp hạt nhân.
- Năng lượng liên kết riêng của ⁴He nhỏ hơn của ²H. > Lớn hơn nhiều (7,1 so với 1,1 MeV/nucleon).
?ds Mỗi phân hạch ²³⁵U tỏa 200 MeV, N_A = 6,02·10²³ mol⁻¹. Xét 1 kg ²³⁵U phân hạch hết.
+ Số hạt nhân khoảng 2,56·10²⁴. > 1000/235 · 6,02·10²³. ## abs(1000/235*6.02e23-2.56e24)<1e22
+ Năng lượng tỏa ra khoảng 8,2·10¹³ J. > 2,56·10²⁴ · 3,2·10⁻¹¹. ## abs(1000/235*6.02e23*3.2e-11-8.2e13)<1e11
- Năng lượng này bằng năng lượng khi đốt 1 kg than (năng suất tỏa nhiệt 3·10⁷ J/kg). > Gấp khoảng 2,7 triệu lần.
- Khối lượng nghỉ của hệ không thay đổi sau phản ứng. > Giảm khoảng 0,9 g, ứng với năng lượng tỏa ra. ## 8.2e13/9e16*1000<.1
?so Hạt nhân có năng lượng liên kết 1784 MeV và số khối 235. Năng lượng liên kết riêng bằng bao nhiêu MeV/nucleon (làm tròn đến hàng phần trăm)? | round(1784/235,2) | MeV/nucleon
> 1784 : 235 ≈ 7,59 MeV/nucleon.
?so Độ hụt khối của hạt nhân $_{3}^{7}\text{Li}$ là 0,0421 amu. Năng lượng liên kết bằng bao nhiêu MeV (làm tròn đến hàng phần mười)? Lấy 1 amu·c² = 931,5 MeV. | round(.0421*931.5,1) | MeV
> 0,0421 · 931,5 ≈ 39,2 MeV.
?so Trong phản ứng $_0^1\text{n}+{}_{92}^{235}\text{U}\to{}_{38}^{94}\text{Sr}+{}_{54}^{140}\text{Xe}+x\,{}_0^1\text{n}$, x bằng bao nhiêu? | 236-94-140 |
> 1 + 235 = 94 + 140 + x nên x = 2.
?so Phản ứng có tổng khối lượng nghỉ giảm 0,02 amu. Năng lượng tỏa ra bằng bao nhiêu MeV (làm tròn đến hàng phần mười)? Lấy 1 amu·c² = 931,5 MeV. | round(.02*931.5,1) | MeV
> 0,02 · 931,5 = 18,63 ≈ 18,6 MeV.
# vd | Vận dụng, nâng cao | Nâng cao | 35
? Mặt Trời có công suất bức xạ 3,8·10²⁶ W. Mỗi giây khối lượng Mặt Trời giảm khoảng
= 4,2·10⁹ kg. ## 3.8e26/9e16
- 1,3·10¹⁸ kg.
- 4,2·10⁶ kg.
- 3,8·10⁹ kg.
> m = E/c² = 3,8·10²⁶ : 9·10¹⁶ ≈ 4,2·10⁹ kg, rất nhỏ so với khối lượng Mặt Trời (2·10³⁰ kg).
? Hạt nhân U (A = 236, năng lượng liên kết riêng 7,6 MeV/nucleon) vỡ thành hai mảnh có A = 118 (năng lượng liên kết riêng 8,5 MeV/nucleon). Năng lượng tỏa ra khoảng
= 212 MeV. ## 236*.9
- 106 MeV.
- 0,9 MeV.
- 2006 MeV.
> ΔE = 236 · (8,5 − 7,6) ≈ 212 MeV.
? Bắn hạt α có động năng vào $_7^{14}\text{N}$ đứng yên: $_2^4\text{He}+{}_7^{14}\text{N}\to{}_8^{17}\text{O}+{}_1^1\text{p}$. Tổng khối lượng nghỉ sau lớn hơn trước 0,0013 amu. Phản ứng
= thu năng lượng khoảng 1,21 MeV.
- tỏa năng lượng khoảng 1,21 MeV.
- không thu, không tỏa năng lượng.
- thu năng lượng khoảng 12,1 MeV.
> 0,0013 · 931,5 ≈ 1,21 MeV, khối lượng tăng nên phản ứng thu năng lượng, lấy từ động năng hạt α. ## abs(.0013*931.5-1.21)<.005
? Một lí do khiến chưa có nhà máy điện dùng phản ứng tổng hợp hạt nhân là
= rất khó giữ plasma ở nhiệt độ hàng trăm triệu độ đủ lâu.
- nhiên liệu deuterium quá hiếm trên Trái Đất.
- phản ứng này thu năng lượng.
- sản phẩm heli rất độc.
> Deuterium có nhiều trong nước biển, heli không độc. Khó khăn chính là điều kiện nhiệt độ, mật độ và thời gian giam giữ.
?ds Lò phản ứng dùng ²³⁵U có công suất nhiệt 3000 MW. Mỗi phân hạch tỏa 3,2·10⁻¹¹ J.
+ Mỗi giây có khoảng 9,4·10¹⁹ phân hạch. > 3·10⁹ : 3,2·10⁻¹¹. ## abs(3e9/3.2e-11-9.4e19)<1e18
+ Mỗi ngày tiêu thụ khoảng 3,2 kg ²³⁵U. > 9,375·10¹⁹ · 86400 · 235/6,02·10²³ ≈ 3160 g. ## abs(3e9/3.2e-11*86400*235/6.02e23/1000-3.16)<.02
- Nếu hiệu suất phát điện là 33% thì công suất điện là 2000 MW. > 0,33 · 3000 ≈ 1000 MW. ## abs(.33*3000-2000)<50
- Trong lò, hệ số nhân neutron phải giữ ở mức k = 2. > Phải giữ k = 1.
?ds Một phương án tổng hợp hạt nhân: $_1^2\text{H}+{}_1^3\text{H}\to{}_2^4\text{He}+{}_0^1\text{n}$, mỗi phản ứng tỏa 17,6 MeV, N_A = 6,02·10²³ mol⁻¹.
+ Tổng hợp được 4 g heli thì tỏa năng lượng khoảng 1,7·10¹² J. > 6,02·10²³ · 17,6 · 1,6·10⁻¹³. ## abs(6.02e23*17.6*1.6e-13-1.7e12)<1e10
- Sản phẩm của phản ứng là các đồng vị phóng xạ sống rất lâu. > Sản phẩm là heli bền và neutron. Tuy vậy neutron có thể làm vật liệu lò nhiễm xạ.
+ Năng lượng tính trên mỗi nucleon khoảng 3,5 MeV. > 17,6 : 5. ## abs(17.6/5-3.52)<1e-9
- Phân hạch ²³⁵U (200 MeV) tỏa năng lượng trên mỗi nucleon lớn hơn. > 200 : 236 ≈ 0,85 MeV, nhỏ hơn. ## 200/236>3.52
?so Tính năng lượng tỏa ra (theo MeV, làm tròn đến hàng phần mười) của phản ứng $_1^1\text{p}+{}_3^7\text{Li}\to2\,{}_2^4\text{He}$. Cho mₚ = 1,0073; m(Li) = 7,0144; m(He) = 4,0015 (amu), 1 amu·c² = 931,5 MeV. | round((1.0073+7.0144-8.003)*931.5,1) | MeV
> Δm = 1,0073 + 7,0144 − 2 · 4,0015 = 0,0187 amu; ΔE = 0,0187 · 931,5 ≈ 17,4 MeV.
?so Một tàu ngầm hạt nhân có công suất nhiệt 160 MW. Mỗi phân hạch ²³⁵U tỏa 3,2·10⁻¹¹ J. Trong 1 giây có x·10¹⁸ phân hạch. Tìm x. | round(160e6/3.2e-11/1e18,6) |
> 1,6·10⁸ : 3,2·10⁻¹¹ = 5·10¹⁸ nên x = 5.
?so Hạt nhân X có năng lượng liên kết riêng 8,6 MeV/nucleon, năng lượng liên kết 1032 MeV. Số khối của X bằng bao nhiêu? | round(1032/8.6,6) |
> A = 1032 : 8,6 = 120.
?so Năng lượng 7,2·10¹³ J tương ứng với khối lượng nghỉ bao nhiêu gam? Lấy c = 3·10⁸ m/s. | round(7.2e13/9e16*1000,6) | g
> m = 7,2·10¹³ : 9·10¹⁶ = 8·10⁻⁴ kg = 0,8 g.
?tl Một nhà máy điện hạt nhân có công suất điện 1000 MW, hiệu suất 32%. Mỗi phân hạch ²³⁵U tỏa 200 MeV. Tính khối lượng ²³⁵U phân hạch trong một năm (365 ngày).
> Công suất nhiệt: 1000 : 0,32 = 3125 MW. Năng lượng trong một năm: 3,125·10⁹ · 3,15·10⁷ ≈ 9,86·10¹⁶ J. Số phân hạch: 9,86·10¹⁶ : 3,2·10⁻¹¹ ≈ 3,08·10²⁷. Khối lượng: 3,08·10²⁷ : 6,02·10²³ · 235 ≈ 1,2·10⁶ g = 1200 kg.
?tl So sánh ưu, nhược điểm của năng lượng tổng hợp hạt nhân so với năng lượng phân hạch.
> Ưu điểm: nhiên liệu (deuterium trong nước biển) dồi dào; năng lượng trên mỗi kilôgam nhiên liệu lớn hơn; sản phẩm chính là heli không phóng xạ; không có nguy cơ phản ứng dây chuyền mất kiểm soát. Nhược điểm: cần nhiệt độ hàng trăm triệu độ và giam giữ plasma nên công nghệ rất khó, đến nay chưa có nhà máy thương mại; neutron sinh ra làm vật liệu thành lò nhiễm xạ.
""")
