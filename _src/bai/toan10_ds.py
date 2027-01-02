# Danh sach bai Toan 10 (KNTT): so bai, ten, 3 dong "Trong bai nay". Bai co file toan10_bai<so>.py thi moi dung trang.
import os
MAU = ["rgba(139,92,246,.25)", "rgba(34,211,238,.2)", "rgba(244,114,182,.22)"]
DS = [
 (1, "Mệnh đề", ("💬", "Mệnh đề, mệnh đề chứa biến", "Nhận biết, xét tính đúng sai, mệnh đề phủ định"), ("➡️", "Mệnh đề kéo theo, tương đương", "Mệnh đề đảo, điều kiện cần, điều kiện đủ"), ("∀", "Kí hiệu ∀, ∃", "Viết và phủ định mệnh đề có kí hiệu")),
 (2, "Tập hợp và các phép toán trên tập hợp", ("🗂️", "Tập hợp, tập con", "Cách viết tập hợp, tập rỗng, hai tập hợp bằng nhau"), ("📏", "Khoảng, đoạn, nửa khoảng", "Biểu diễn trên trục số"), ("🔗", "Giao, hợp, hiệu", "Phép toán và bài toán dùng biểu đồ Ven")),
 (3, "Bất phương trình bậc nhất hai ẩn", ("⚖️", "Bất phương trình bậc nhất hai ẩn", "Nhận biết, kiểm tra nghiệm"), ("🗺️", "Miền nghiệm", "Biểu diễn trên mặt phẳng tọa độ"), ("🛒", "Bài toán thực tế", "Lập bất phương trình từ tình huống")),
 (4, "Hệ bất phương trình bậc nhất hai ẩn", ("🧩", "Hệ bất phương trình", "Nhận biết, kiểm tra nghiệm"), ("🗺️", "Miền nghiệm của hệ", "Tìm phần chung của các nửa mặt phẳng"), ("💰", "Bài toán tối ưu", "Giá trị lớn nhất, nhỏ nhất trên miền đa giác")),
 (5, "Giá trị lượng giác của một góc từ 0° đến 180°", ("🧭", "Nửa đường tròn đơn vị", "Định nghĩa sin, côsin, tang, côtang"), ("↔️", "Góc bù nhau, phụ nhau", "Quan hệ giữa các giá trị lượng giác"), ("🧮", "Tính giá trị biểu thức", "Các góc đặc biệt, hệ thức cơ bản")),
 (6, "Hệ thức lượng trong tam giác", ("📐", "Định lí côsin, định lí sin", "Tính cạnh, tính góc của tam giác"), ("🔺", "Diện tích tam giác", "Các công thức, công thức Heron"), ("🏔️", "Giải tam giác và thực tế", "Đo chiều cao, khoảng cách")),
 (7, "Các khái niệm mở đầu", ("➡️", "Vectơ", "Điểm đầu, điểm cuối, độ dài"), ("↔️", "Cùng phương, cùng hướng", "Nhận biết từ hình vẽ"), ("🟰", "Hai vectơ bằng nhau", "Cùng hướng và cùng độ dài, vectơ-không")),
 (8, "Tổng và hiệu của hai vectơ", ("➕", "Tổng của hai vectơ", "Quy tắc ba điểm, quy tắc hình bình hành"), ("➖", "Hiệu của hai vectơ", "Vectơ đối, quy tắc hiệu"), ("⛵", "Ứng dụng", "Trung điểm, trọng tâm, hợp lực")),
 (9, "Tích của một vectơ với một số", ("✖️", "Tích của vectơ với một số", "Hướng, độ dài, tính chất"), ("📍", "Cùng phương, thẳng hàng", "Điều kiện cùng phương, trung điểm, trọng tâm"), ("🧩", "Phân tích vectơ", "Biểu thị theo hai vectơ không cùng phương")),
 (10, "Vectơ trong mặt phẳng tọa độ", ("🧭", "Tọa độ của vectơ, của điểm", "Vectơ đơn vị, hoành độ, tung độ"), ("🧮", "Biểu thức tọa độ", "Cộng, trừ, nhân với một số, độ dài"), ("📍", "Trung điểm, trọng tâm", "Thẳng hàng, hình bình hành, bài toán thực tế")),
 (11, "Tích vô hướng của hai vectơ", ("📐", "Góc giữa hai vectơ", "Xác định góc, hai vectơ vuông góc"), ("✖️", "Tích vô hướng", "Định nghĩa, biểu thức tọa độ, tính chất"), ("⚙️", "Ứng dụng", "Tính góc, độ dài, công của lực")),
 (12, "Số gần đúng và sai số", ("≈", "Số gần đúng", "Nhận biết số gần đúng trong thực tế"), ("📏", "Sai số tuyệt đối, tương đối", "Độ chính xác, so sánh hai phép đo"), ("✂️", "Quy tròn số gần đúng", "Theo hàng cho trước, theo độ chính xác")),
 (13, "Các số đặc trưng đo xu thế trung tâm", ("➗", "Số trung bình", "Mẫu số liệu và bảng tần số"), ("🎯", "Trung vị, tứ phân vị", "Sắp xếp rồi chia đôi, chia tư"), ("🏆", "Mốt", "Chọn số đặc trưng phù hợp")),
 (14, "Các số đặc trưng đo độ phân tán", ("↔️", "Khoảng biến thiên, khoảng tứ phân vị", "Đo độ trải của số liệu"), ("📊", "Phương sai, độ lệch chuẩn", "Tính và so sánh độ phân tán"), ("🔍", "Giá trị bất thường", "Phát hiện bằng khoảng tứ phân vị")),
 (15, "Hàm số", ("🔢", "Khái niệm hàm số", "Tập xác định, tập giá trị"), ("📈", "Đồ thị của hàm số", "Đọc đồ thị, kiểm tra điểm thuộc đồ thị"), ("↗️", "Đồng biến, nghịch biến", "Nhận biết từ đồ thị và từ công thức")),
 (16, "Hàm số bậc hai", ("🎢", "Parabol", "Đỉnh, trục đối xứng, bề lõm"), ("📈", "Biến thiên của hàm số", "Khoảng đồng biến, nghịch biến, giá trị lớn nhất, nhỏ nhất"), ("🏀", "Bài toán thực tế", "Quỹ đạo ném bóng, cổng vòm, doanh thu")),
 (17, "Dấu của tam thức bậc hai", ("➕", "Định lí về dấu", "Xét dấu theo Δ và hệ số a"), ("⚖️", "Bất phương trình bậc hai", "Giải bằng bảng xét dấu"), ("🎯", "Bài toán chứa tham số, thực tế", "Điều kiện luôn dương, luôn âm")),
 (18, "Phương trình quy về phương trình bậc hai", ("🟰", "Dạng hai căn thức bằng nhau", "Bình phương hai vế rồi thử lại"), ("√", "Dạng căn thức bằng biểu thức bậc nhất", "Nhận ra nghiệm ngoại lai"), ("🚤", "Bài toán thực tế", "Khoảng cách, thời gian di chuyển")),
 (19, "Phương trình đường thẳng", ("➡️", "Phương trình tổng quát", "Vectơ pháp tuyến, viết phương trình"), ("🧭", "Phương trình tham số", "Vectơ chỉ phương, đường thẳng qua hai điểm"), ("🌡️", "Bài toán thực tế", "Chuyển động thẳng, quan hệ bậc nhất")),
 (20, "Vị trí tương đối giữa hai đường thẳng. Góc và khoảng cách", ("✖️", "Vị trí tương đối", "Cắt nhau, song song, trùng nhau, vuông góc"), ("📐", "Góc giữa hai đường thẳng", "Tính qua vectơ pháp tuyến"), ("📏", "Khoảng cách", "Từ một điểm đến một đường thẳng")),
 (21, "Đường tròn trong mặt phẳng tọa độ", ("⭕", "Phương trình đường tròn", "Tìm tâm, bán kính, viết phương trình"), ("📏", "Tiếp tuyến", "Phương trình tiếp tuyến tại một điểm"), ("📡", "Bài toán thực tế", "Vùng phủ sóng, quỹ đạo tròn")),
 (22, "Ba đường conic", ("🥚", "Elip", "Phương trình chính tắc, tiêu điểm, tiêu cự"), ("🔀", "Hypebol", "Phương trình chính tắc, tiêu điểm"), ("🔦", "Parabol", "Tiêu điểm, đường chuẩn, ứng dụng của ba đường conic")),
 (23, "Quy tắc đếm", ("➕", "Quy tắc cộng", "Chia thành các phương án, sơ đồ hình cây"), ("✖️", "Quy tắc nhân", "Chia thành các công đoạn liên tiếp"), ("🔢", "Kết hợp hai quy tắc", "Đếm số, đếm phần bù")),
 (24, "Hoán vị, chỉnh hợp và tổ hợp", ("🔄", "Hoán vị", "Sắp xếp tất cả các phần tử"), ("🥇", "Chỉnh hợp", "Chọn có thứ tự"), ("🤝", "Tổ hợp", "Chọn không kể thứ tự")),
 (25, "Nhị thức Newton", ("🔺", "Khai triển (a + b)⁴", "Công thức và tam giác Pascal"), ("🧮", "Khai triển (a + b)⁵", "Tìm hệ số của một số hạng"), ("≈", "Ứng dụng", "Tính gần đúng, tính tổng các tổ hợp")),
 (26, "Biến cố và định nghĩa cổ điển của xác suất", ("🎲", "Phép thử, không gian mẫu", "Mô tả các kết quả có thể"), ("🎯", "Biến cố, biến cố đối", "Viết tập hợp kết quả thuận lợi"), ("📊", "Định nghĩa cổ điển", "P(E) = n(E) / n(Ω), nguyên lí xác suất bé")),
 (27, "Thực hành tính xác suất theo định nghĩa cổ điển", ("🤝", "Dùng tổ hợp", "Đếm kết quả khi lấy vật, chọn người"), ("🌳", "Dùng sơ đồ hình cây", "Phép thử gồm nhiều bước"), ("🔁", "Biến cố đối", "P(Ē) = 1 − P(E)")),
]
NOTE = "Đáp án và lời giải đã được kiểm tra. Điểm thi thử: mỗi câu trắc nghiệm, Đúng/Sai, trả lời ngắn có cùng số điểm; câu Đúng/Sai chấm theo số ý đúng (1 ý: 10%, 2 ý: 25%, 3 ý: 50%, 4 ý: 100%). Phần tự luận em tự chấm theo lời giải."
CO = [x for x in DS if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"toan10_bai{x[0]}.py"))]
def BAI(struct, LN):
    return [dict(module=f"toan10_bai{so}", lop="10", mon="toan", so=so, ten=ten, MON_NAME="Toán 10", MON_SHORT="Toán 10", MON_EMOJI="📐", LN=LN, SCORE_NOTE=NOTE, PANEL=struct([(i, c, t, d) for c, (i, t, d) in zip(MAU, muc)])) for so, ten, *muc in CO]
