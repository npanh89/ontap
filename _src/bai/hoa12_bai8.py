from thpt import bai
B = bai("hoa12", 8, "Amine", "🐟", """
🏷️ | Khái niệm, danh pháp | Phân loại theo bậc và theo gốc, đồng phân
🔬 | Cấu tạo, tính chất vật lí | Cặp electron chưa liên kết trên N
🧪 | Tính chất hóa học | Tính base, tạo phức, với nitrous acid, aniline với bromine
🏭 | Ứng dụng, điều chế | Alkyl hóa ammonia, khử hợp chất nitro
""", r"""
@@ I. Hình thành kiến thức
@ Hoạt động 1. Khái niệm và phân loại
: a) Thay thế nguyên tử H trong phân tử [[ammonia|nước|methane]] bằng gốc hydrocarbon ta được amine.
: b) Bậc của amine là số [[gốc hydrocarbon|nguyên tử H|nguyên tử C]] liên kết trực tiếp với nguyên tử nitrogen.
: c) `C6H5NH2` thuộc loại [[arylamine|alkylamine]], còn `CH3NH2` thuộc loại [[alkylamine|arylamine]].
% Bậc một | Bậc hai | Bậc ba
* `CH3CH2NH2` :: Bậc một
* `CH3NHCH3` :: Bậc hai
* `(CH3)3N` :: Bậc ba
* `C6H5NH2` :: Bậc một
@ Hoạt động 2. Danh pháp
% propan-1-amine | N-methylethanamine | N,N-dimethylmethanamine
* `CH3CH2CH2NH2` (propylamine) :: propan-1-amine
* `CH3CH2NHCH3` (ethylmethylamine) :: N-methylethanamine
* `(CH3)3N` (trimethylamine) :: N,N-dimethylmethanamine
! `C6H5NH2` có tên thông thường là aniline.
@ Hoạt động 3. Cấu tạo và tính chất vật lí
: a) Nguyên tử N trong amine còn [[một cặp|hai cặp|không còn]] electron chưa liên kết, nên amine có tính chất giống ammonia.
: b) Ở điều kiện thường, methylamine, ethylamine, dimethylamine, trimethylamine là chất [[khí|lỏng|rắn]], mùi khai hoặc tanh. Aniline là chất [[lỏng|khí|rắn]], ít tan trong nước.
: c) Amine có số C nhỏ tan tốt trong nước nhờ tạo được [[liên kết hydrogen|liên kết ion|liên kết kim loại]] với nước.
@ Hoạt động 4. Thí nghiệm về tính base và tạo phức của methylamine
: a) Dung dịch methylamine làm quỳ tím chuyển [[xanh|đỏ|không đổi màu]]. Thêm phenolphthalein thì dung dịch có màu hồng, nhỏ tiếp HCl đến dư thì màu hồng [[mất đi|đậm lên]].
: b) Nhỏ dung dịch methylamine vào dung dịch `FeCl3`: có kết tủa màu [[nâu đỏ|trắng|xanh lam]].
: c) Nhỏ từ từ đến dư methylamine vào dung dịch `CuSO4`: có kết tủa [[xanh lam|nâu đỏ|trắng]], sau đó kết tủa [[tan|không tan]] tạo dung dịch màu xanh lam đậm.
: d) Dung dịch aniline [[không làm|làm]] đổi màu quỳ tím vì tính base rất yếu.
@ Hoạt động 5. Phản ứng với nitrous acid và phản ứng thế ở vòng thơm của aniline
: a) Alkylamine bậc một tác dụng với `HNO2` ở nhiệt độ thường giải phóng khí [[`N2`|`NO2`|`NH3`]] và tạo [[alcohol|aldehyde|ester]].
: b) Aniline tác dụng với `HNO2` ở 0–5 °C (có HCl) tạo muối [[diazonium|ammonium|nitrate]].
: c) Nhỏ nước bromine vào dung dịch aniline xuất hiện [[kết tủa trắng|kết tủa vàng|khí mùi khai]] là 2,4,6-tribromoaniline.
@@ II. Luyện tập
@w Bài 1. Viết đồng phân
Viết công thức cấu tạo, gọi tên thay thế và xác định bậc các amine có công thức `C3H9N`.
> Bậc một: `CH3CH2CH2NH2` (propan-1-amine), `CH3CH(NH2)CH3` (propan-2-amine). Bậc hai: `CH3CH2NHCH3` (N-methylethanamine). Bậc ba: `(CH3)3N` (N,N-dimethylmethanamine).
@w Bài 2. Viết phương trình
Viết phương trình: a) methylamine với HCl; b) methylamine với `FeCl3` trong nước; c) ethylamine với `HNO2`; d) aniline với nước bromine.
> a) `CH3NH2 + HCl -> CH3NH3Cl`<br>b) `3CH3NH2 + FeCl3 + 3H2O -> Fe(OH)3 + 3CH3NH3Cl`<br>c) `C2H5NH2 + HNO2 -> C2H5OH + N2 + H2O`<br>d) `C6H5NH2 + 3Br2 -> C6H2Br3NH2 + 3HBr`
@@ III. Vận dụng
@w Bài 3. Khử mùi tanh của cá
Mùi tanh của cá do một số amine như trimethylamine gây ra. Vì sao người ta rửa cá bằng giấm hoặc chanh trước khi nấu? Viết phương trình.
> Amine có tính base, tác dụng với acid trong giấm tạo muối dễ tan trong nước, không bay hơi nên rửa trôi được: `CH3COOH + (CH3)3N -> CH3COONH(CH3)3`.
@w Bài 4. Rửa dụng cụ dính aniline
Ống nghiệm dính aniline rửa bằng nước không sạch. Nêu cách rửa và giải thích.
> Tráng bằng dung dịch HCl loãng: aniline chuyển thành muối `C6H5NH3Cl` tan tốt trong nước, sau đó rửa lại bằng nước.
""", r"""
# cb | Bài tập cơ bản | Cơ bản | 30
? Chất nào là amine?
= `CH3NH2`
- `CH3OH`
- `CH3COOH`
- `CH3COOCH3`
> Có gốc `CH3` liên kết với N.
? Amine nào là amine bậc hai?
= `CH3NHC2H5`
- `CH3CH(NH2)CH3`
- `(CH3)3N`
- `C6H5NH2`
> Nguyên tử N liên kết với hai gốc hydrocarbon.
? `C6H5NH2` có tên thông thường là
= aniline
- benzylamine
- phenol
- alanine
> Tên gốc – chức là phenylamine.
? Tên thay thế của `CH3CH2NH2` là
= ethanamine
- methanamine
- N-methylmethanamine
- propan-1-amine
> Mạch 2 carbon, nhóm chức amine.
? Tên gốc – chức của `CH3NHCH3` là
= dimethylamine
- ethylamine
- methylamine
- trimethylamine
> Hai gốc methyl.
? Ở điều kiện thường, chất nào là chất lỏng?
= Aniline
- Methylamine
- Ethylamine
- Trimethylamine
> Ba chất còn lại là chất khí.
? Dung dịch chất nào làm quỳ tím chuyển xanh?
= Methylamine
- Aniline
- Acetic acid
- Ethanol
> Alkylamine có tính base đủ mạnh.
? Amine có tính base vì nguyên tử N
= còn cặp electron chưa liên kết
- có độ âm điện nhỏ
- mang điện tích dương
- không liên kết với H
> Cặp electron này có thể nhận `H^+`.
? Nhỏ nước bromine vào dung dịch aniline, hiện tượng là
= xuất hiện kết tủa trắng
- xuất hiện kết tủa vàng
- có khí mùi khai
- dung dịch chuyển xanh
> Tạo 2,4,6-tribromoaniline.
? Ethylamine phản ứng với `HNO2` ở nhiệt độ thường tạo ra
= ethanol và khí nitrogen
- muối diazonium bền
- ethane và ammonia
- acetic acid và hydrogen
> `C2H5NH2 + HNO2 -> C2H5OH + N2 + H2O`.
? Nhỏ dung dịch methylamine vào dung dịch `FeCl3` thu được
= kết tủa nâu đỏ
- kết tủa xanh lam
- dung dịch không màu
- khí màu nâu
> Tạo `Fe(OH)3`.
? Công thức muối tạo bởi aniline và HCl là
= `C6H5NH3Cl`
- `C6H5Cl`
- `C6H5NHCl`
- `C6H5NH2Cl2`
> `C6H5NH2 + HCl -> C6H5NH3Cl` (phenylammonium chloride).
? Aniline được điều chế bằng cách khử chất nào?
= Nitrobenzene
- Benzene
- Phenol
- Toluene
> Dùng kim loại (Fe, Zn) và dung dịch HCl.
? Ứng dụng nào là của aniline?
= Sản xuất phẩm nhuộm, dược phẩm
- Làm gia vị thực phẩm
- Làm phân đạm bón trực tiếp
- Làm nhiên liệu đun nấu
> Aniline là nguyên liệu tổng hợp, rất độc.
? Chất nào dùng để tổng hợp nylon-6,6?
= Hexamethylenediamine
- Trimethylamine
- Aniline
- Methylamine
> `H2N[CH2]6NH2` cùng với adipic acid.
? Mùi tanh của cá chủ yếu do
= các amine như trimethylamine
- các alcohol
- các ester
- các carbohydrate
> Có thể khử bằng giấm, chanh.
? Trong phân tử methylamine, nguyên tử N tạo ba liên kết đơn và còn một cặp electron chưa liên kết. Ba liên kết quanh nguyên tử N sắp xếp theo dạng
= chóp tam giác, giống ammonia
- tam giác phẳng
- đường thẳng
- vuông phẳng
> Nguyên tử N có 4 cặp electron (3 cặp liên kết, 1 cặp chưa liên kết) nên các liên kết quanh N có dạng chóp tam giác như `NH3`.
?ds Xét các amine.
+ Ethylamine và dimethylamine là đồng phân của nhau. > Cùng công thức `C2H7N`.
- Aniline tan tốt trong nước lạnh. > Aniline ít tan.
+ Methylamine có nhiệt độ sôi cao hơn methane. > Có liên kết hydrogen giữa các phân tử.
- Độ tan trong nước của alkylamine tăng khi số C tăng. > Độ tan giảm.
?ds Xét aniline.
+ Là arylamine bậc một. > Nhóm `NH2` gắn trực tiếp vào vòng benzene.
+ Tác dụng với dung dịch HCl. > Tạo muối tan.
- Làm quỳ tím chuyển sang màu xanh. > Tính base quá yếu.
+ Dễ tham gia phản ứng thế ở vòng thơm hơn benzene. > Do ảnh hưởng của nhóm `NH2`.
?ds Nhỏ từ từ dung dịch methylamine đến dư vào ống nghiệm đựng dung dịch `CuSO4`.
+ Ban đầu có kết tủa xanh lam. > `Cu(OH)2`.
+ Khi dư methylamine, kết tủa tan. > Tạo phức chất tan.
- Dung dịch cuối cùng không màu. > Màu xanh lam đậm.
+ Hiện tượng tương tự khi thay bằng dung dịch ammonia. > Ammonia cũng tạo phức với `Cu^2+`.
?tl Viết công thức cấu tạo và gọi tên gốc – chức, tên thay thế các amine có công thức `C2H7N`.
> `CH3CH2NH2`: ethylamine, ethanamine (bậc một). `CH3NHCH3`: dimethylamine, N-methylmethanamine (bậc hai).
?tl Trình bày cách phân biệt ba chất lỏng: dung dịch ethylamine, aniline, ethanol.
> Quỳ tím ẩm chuyển xanh: ethylamine. Hai chất còn lại cho tác dụng với nước bromine: aniline tạo kết tủa trắng, ethanol không có hiện tượng.
# lt | Luyện tập tổng hợp | Trung bình | 40
? Số đồng phân amine bậc một có công thức `C3H9N` là
= 2
- 1
- 3
- 4
> Propan-1-amine và propan-2-amine.
? Số đồng phân amine có công thức `C4H11N` là
= 8
- 4
- 6
- 7
> 4 amine bậc một, 3 amine bậc hai, 1 amine bậc ba.
? Cho 9,3 g aniline tác dụng với nước bromine dư, khối lượng kết tủa thu được là
= 33,0 g
- 25,1 g
- 16,5 g
- 40,9 g
> n = 0,1 mol, M(`C6H2Br3NH2`) = 330, m = 33,0 g.
? Cho 4,5 g ethylamine tác dụng vừa đủ với HCl, khối lượng muối thu được là
= 8,15 g
- 4,85 g
- 7,65 g
- 8,10 g
> n = 0,1 mol; m = 4,5 + 3,65 = 8,15 g.
? Cho 11,8 g một amine đơn chức, no, mạch hở tác dụng vừa đủ với 200 mL dung dịch HCl 1 M. Công thức phân tử của amine là
= `C3H9N`
- `C2H7N`
- `CH5N`
- `C4H11N`
> M = 11,8/0,2 = 59.
? Cho các chất: ammonia, methylamine, aniline. Thứ tự tính base tăng dần là
= aniline, ammonia, methylamine
- ammonia, aniline, methylamine
- methylamine, ammonia, aniline
- aniline, methylamine, ammonia
> Gốc alkyl làm tăng, gốc phenyl làm giảm tính base.
? Alkyl hóa ammonia bằng `C2H5I` theo tỉ lệ mol 1 : 1, sản phẩm amine chính tạo ra trước tiên là
= ethylamine
- diethylamine
- triethylamine
- aniline
> Thay thế lần lượt từng nguyên tử H của `NH3`.
? Chất nào <b>không</b> phản ứng với aniline?
= Dung dịch NaOH
- Dung dịch HCl
- Nước bromine
- `HNO2` trong HCl, 0–5 °C
> Aniline có tính base nên không tác dụng với NaOH.
? Dẫn khí methylamine lại gần đũa thủy tinh nhúng HCl đặc thấy
= khói trắng
- khói nâu
- ngọn lửa xanh
- không có hiện tượng
> Tạo tinh thể `CH3NH3Cl`.
? Để tách aniline khỏi hỗn hợp với benzene, có thể dùng lần lượt
= dung dịch HCl, chiết, rồi dung dịch NaOH
- dung dịch NaOH, chiết, rồi dung dịch HCl
- nước bromine rồi lọc
- dung dịch NaCl rồi chiết
> Aniline thành muối tan vào lớp nước, sau đó NaOH giải phóng lại aniline.
?ds Khử 24,6 g nitrobenzene bằng Fe trong HCl rồi kiềm hóa thu aniline, hiệu suất 80%.
+ Số mol nitrobenzene là 0,2 mol. > 24,6/123.
+ Khối lượng aniline thu được là 14,88 g. > 0,2·0,8·93.
- Nếu không kiềm hóa vẫn thu được aniline tự do. > Aniline ở dạng muối `C6H5NH3Cl`.
+ Nitrobenzene đóng vai trò chất oxi hóa. > Bị khử thành aniline.
?ds Hai ống nghiệm: ống 1 chứa dung dịch ethylamine, ống 2 chứa dung dịch aniline.
+ Chỉ ống 1 làm phenolphthalein chuyển hồng. > Ethylamine có tính base mạnh hơn.
- Chỉ ống 2 tác dụng với dung dịch HCl. > Cả hai đều tác dụng.
+ Chỉ ống 2 tạo kết tủa trắng với nước bromine. > Phản ứng thế ở vòng thơm.
+ Thêm `HNO2` ở nhiệt độ thường, ống 1 sủi bọt khí. > Khí `N2`.
?so Cho 6,2 g methylamine tác dụng với dung dịch `FeCl3` dư thu được bao nhiêu gam kết tủa? (làm tròn đến hàng phần trăm) | 7.13 | g
> n(amine) = 0,2; n(`Fe(OH)3`) = 0,2/3; m = 107·0,2/3 = 7,13 g.
?so Cho 9 g ethylamine tác dụng với `HNO2` dư, thể tích khí `N2` thu được (đkc) là bao nhiêu lít? (làm tròn đến hàng phần trăm) | 4.96 | L
> n = 0,2 mol, V = 0,2·24,79 = 4,96 L.
?so Cho 20 g hỗn hợp methylamine và ethylamine tác dụng vừa đủ với V mL dung dịch HCl 1 M thu được 38,25 g muối. Giá trị của V là bao nhiêu? | 500 | mL
> m(HCl) = 18,25 g, n = 0,5 mol, V = 500 mL.
?tl Viết các phương trình điều chế aniline từ benzene (ghi điều kiện).
> `C6H6 + HNO3 -> C6H5NO2 + H2O` (`H2SO4` đặc, t°); `C6H5NO2 + 6[H] -> C6H5NH2 + 2H2O` (Fe, HCl, t°; sau đó kiềm hóa để thu aniline từ muối).
# nc | Vận dụng, nâng cao | Nâng cao | 25
? Đốt cháy hoàn toàn 0,1 mol amine X đơn chức, no, mạch hở thu được 0,3 mol `CO2`, hơi nước và `N2`. Biết X là amine bậc ba. Tên của X là
= trimethylamine
- propylamine
- ethylmethylamine
- triethylamine
> X có 3 C, bậc ba chỉ có `(CH3)3N`.
? Từ 78 kg benzene điều chế aniline qua hai giai đoạn với hiệu suất lần lượt là 80% và 75%. Khối lượng aniline thu được là
= 55,8 kg
- 93,0 kg
- 69,75 kg
- 74,4 kg
> 1 kmol · 0,8 · 0,75 · 93 = 55,8 kg.
?ds Muối diazonium của aniline dùng tổng hợp phẩm nhuộm azo.
+ Muối này được điều chế ở 0–5 °C. > Nhiệt độ cao muối bị phân hủy.
- Có thể thay aniline bằng ethylamine để được muối bền tương tự. > Alkylamine cho alcohol và `N2`.
+ Phản ứng cần có HCl và `NaNO2`. > `NaNO2` với HCl tạo `HNO2`.
+ Công thức muối là `C6H5N2Cl`. > Benzenediazonium chloride.
?so Cho hỗn hợp gồm 0,1 mol aniline và 0,15 mol ethylamine tác dụng với dung dịch HCl dư. Khối lượng muối thu được là bao nhiêu gam? (làm tròn đến hàng phần trăm) | 25.18 | g
> 0,1·129,5 + 0,15·81,5 = 12,95 + 12,225 = 25,175 ≈ 25,18 g.
?tl Nước thải một xưởng nhuộm có lẫn aniline. Nêu một cách nhận ra và một cách thu hồi aniline, đồng thời nêu lưu ý an toàn.
> Nhận ra: nước bromine tạo kết tủa trắng. Thu hồi: acid hóa bằng HCl để giữ aniline ở dạng muối tan, tách phần không tan, rồi kiềm hóa bằng NaOH để aniline tách lớp và chiết bằng dung môi hữu cơ. Aniline độc, thấm qua da: mang găng tay, kính, làm trong tủ hút, không xả ra môi trường.
""")
