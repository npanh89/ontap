# Danh sach cac bai Toan 11 soan bang t11.py: so bai, ten, 3 muc "Trong bai nay". build.py doc BAI o day
_MAU = ["rgba(139,92,246,.25)", "rgba(34,211,238,.2)", "rgba(244,114,182,.22)"]
DS = [
 (1, "Giá trị lượng giác của góc lượng giác", [("🔄", "Góc lượng giác, radian", "Đổi đơn vị, độ dài cung tròn"), ("⭕", "Giá trị lượng giác", "Đường tròn lượng giác, dấu, giá trị đặc biệt"), ("🔗", "Hệ thức cơ bản", "Các góc có liên quan đặc biệt")]),
 (2, "Công thức lượng giác", [("➕", "Công thức cộng", "sin, cos, tan của tổng và hiệu"), ("✌️", "Nhân đôi, hạ bậc", "Từ góc a sang góc 2a"), ("🔀", "Tích và tổng", "Biến đổi tích thành tổng, tổng thành tích")]),
 (3, "Hàm số lượng giác", [("🪞", "Chẵn, lẻ, tuần hoàn", "Tính đối xứng và chu kì"), ("🌊", "Đồ thị", "y = sin x, cos x, tan x, cot x"), ("🎡", "Bài toán thực tế", "Thủy triều, nhiệt độ, guồng nước")]),
 (4, "Phương trình lượng giác cơ bản", [("🟰", "sin x = m, cos x = m", "Điều kiện có nghiệm, công thức nghiệm"), ("📐", "tan x = m, cot x = m", "Luôn có nghiệm, chu kì π"), ("🎡", "Bài toán thực tế", "Đu quay, tầm bắn, thủy triều")]),
 (5, "Dãy số", [("🔢", "Dãy số và cách cho", "Số hạng tổng quát, hệ thức truy hồi"), ("📈", "Tăng, giảm, bị chặn", "Xét hiệu hai số hạng liên tiếp"), ("🏦", "Bài toán thực tế", "Lãi kép, trả góp, xếp hình")]),
 (6, "Cấp số cộng", [("➕", "Định nghĩa", "Công sai, nhận biết cấp số cộng"), ("🔢", "Số hạng tổng quát", "Tìm số hạng đầu, công sai"), ("Σ", "Tổng n số hạng đầu", "Hàng ghế, lương, khoan giếng")]),
 (8, "Mẫu số liệu ghép nhóm", [("📊", "Nhóm và tần số", "Đầu mút, độ dài nhóm, cỡ mẫu"), ("🗂️", "Ghép nhóm", "Chia nhóm, lập bảng tần số"), ("🔍", "Đọc bảng", "Tỉ lệ phần trăm, nhận xét")]),
 (9, "Các số đặc trưng đo xu thế trung tâm", [("⚖️", "Số trung bình", "Dùng giá trị đại diện của nhóm"), ("✂️", "Trung vị, tứ phân vị", "Chia mẫu thành hai, bốn phần"), ("🏆", "Mốt", "Giá trị xuất hiện nhiều nhất")]),
 (10, "Đường thẳng và mặt phẳng trong không gian", [("📐", "Tính chất thừa nhận", "Xác định mặt phẳng, giao tuyến"), ("✂️", "Giao điểm, giao tuyến", "Cách tìm trong hình chóp"), ("🔺", "Hình chóp, tứ diện", "Đỉnh, cạnh, mặt")]),
 (11, "Hai đường thẳng song song", [("〰️", "Vị trí tương đối", "Cắt nhau, song song, chéo nhau"), ("🟰", "Tính chất", "Bắc cầu, ba giao tuyến"), ("✏️", "Chứng minh", "Đường trung bình, định lí Thalès")]),
 (12, "Đường thẳng và mặt phẳng song song", [("📏", "Điều kiện song song", "Song song với một đường trong mặt phẳng"), ("✂️", "Tính chất giao tuyến", "Giao tuyến song song với đường thẳng"), ("🚪", "Thực tế", "Cánh cửa, thanh xà")]),
 (13, "Hai mặt phẳng song song", [("📚", "Điều kiện song song", "Hai đường thẳng cắt nhau"), ("📏", "Định lí Thalès", "Ba mặt phẳng song song"), ("📦", "Lăng trụ, hình hộp", "Cạnh bên, mặt bên, đường chéo")]),
 (14, "Phép chiếu song song", [("☀️", "Phép chiếu", "Phương chiếu, mặt phẳng chiếu"), ("🔗", "Tính chất", "Giữ thẳng hàng, song song, tỉ số"), ("✏️", "Hình biểu diễn", "Vẽ hình không gian đúng cách")]),
 (16, "Giới hạn của hàm số", [("🎯", "Giới hạn tại một điểm", "Khử dạng 0/0, giới hạn một bên"), ("♾️", "Giới hạn tại vô cực", "Chia cho lũy thừa cao nhất"), ("🚀", "Giới hạn vô cực", "Xét dấu tử và mẫu")]),
 (17, "Hàm số liên tục", [("🔗", "Liên tục tại một điểm", "So sánh giới hạn và giá trị hàm số"), ("📏", "Liên tục trên khoảng, đoạn", "Đa thức, phân thức, lượng giác"), ("🔍", "Tồn tại nghiệm", "Hàm số đổi dấu trên một đoạn")]),
 (19, "Lôgarit", [("🔎", "Khái niệm lôgarit", "Định nghĩa, tính giá trị"), ("🧮", "Tính chất", "Lôgarit của tích, thương, lũy thừa; đổi cơ số"), ("🧪", "Ứng dụng", "Độ pH, mức cường độ âm, độ Richter")]),
 (20, "Hàm số mũ và hàm số lôgarit", [("📈", "Hàm số mũ", "Tập xác định, tính đồng biến, đồ thị"), ("📉", "Hàm số lôgarit", "Tập xác định, tính đồng biến, đồ thị"), ("🏙️", "Ứng dụng", "Dân số, lãi kép, phóng xạ, nhiệt độ")]),
 (21, "Phương trình, bất phương trình mũ và lôgarit", [("🟰", "Phương trình mũ, lôgarit", "Đưa về cùng cơ số, đặt ẩn phụ"), ("⚖️", "Bất phương trình mũ, lôgarit", "Chú ý cơ số và điều kiện"), ("🏦", "Bài toán thực tế", "Tìm thời gian gửi tiền, phân rã, nguội dần")]),
 (22, "Hai đường thẳng vuông góc", [("📐", "Góc giữa hai đường thẳng", "Đưa về hai đường thẳng cắt nhau"), ("✖️", "Hai đường thẳng vuông góc", "Cắt nhau hoặc chéo nhau"), ("🧊", "Luyện trên hình quen thuộc", "Hình lập phương, hình chóp, tứ diện")]),
 (23, "Đường thẳng vuông góc với mặt phẳng", [("📍", "Điều kiện vuông góc", "Vuông góc với hai đường thẳng cắt nhau"), ("🔗", "Liên hệ song song, vuông góc", "Các tính chất hay dùng"), ("🏀", "Bài toán thực tế", "Dựng cột, căng dây cáp")]),
 (24, "Phép chiếu vuông góc. Góc giữa đường thẳng và mặt phẳng", [("🔦", "Phép chiếu vuông góc", "Hình chiếu, định lí ba đường vuông góc"), ("📐", "Góc giữa đường thẳng và mặt phẳng", "Xác định và tính góc"), ("🪜", "Bài toán thực tế", "Thang dựa tường, bóng nắng, máy bay")]),
 (25, "Hai mặt phẳng vuông góc", [("📖", "Góc giữa hai mặt phẳng", "Góc nhị diện, góc phẳng nhị diện"), ("🧱", "Hai mặt phẳng vuông góc", "Điều kiện và tính chất"), ("🏛️", "Một số hình đặc biệt", "Lăng trụ đứng, hình hộp, chóp đều, chóp cụt đều")]),
 (26, "Khoảng cách", [("📏", "Điểm đến đường thẳng, mặt phẳng", "Tìm hình chiếu rồi tính độ dài"), ("🟰", "Các đối tượng song song", "Chọn điểm dễ tính nhất"), ("🔀", "Hai đường thẳng chéo nhau", "Đường vuông góc chung")]),
 (27, "Thể tích", [("🔺", "Khối chóp, khối chóp cụt đều", "Công thức và cách tìm chiều cao"), ("📦", "Khối lăng trụ, khối hộp", "Công thức, tỉ số thể tích"), ("🏊", "Bài toán thực tế", "Bể bơi, khuôn đá, khối bê tông")]),
 (28, "Biến cố hợp, biến cố giao, biến cố độc lập", [("➕", "Biến cố hợp", "Ít nhất một biến cố xảy ra"), ("🔁", "Biến cố giao", "Cả hai biến cố cùng xảy ra"), ("🎲", "Biến cố độc lập", "Không ảnh hưởng xác suất của nhau")]),
 (29, "Công thức cộng xác suất", [("🚫", "Biến cố xung khắc", "Không thể cùng xảy ra"), ("➕", "Công thức cộng", "Cho hai biến cố xung khắc và hai biến cố bất kì"), ("📋", "Bài toán thực tế", "Khảo sát sở thích, dịch vụ, bảo hiểm")]),
 (30, "Công thức nhân xác suất cho hai biến cố độc lập", [("✖️", "Công thức nhân", "Dùng khi hai biến cố độc lập"), ("🌳", "Sơ đồ hình cây", "Chia trường hợp, tính nhanh bằng biến cố đối"), ("🎯", "Bài toán thực tế", "Bắn bia, thi đấu, máy móc dự phòng")]),
 (31, "Định nghĩa và ý nghĩa của đạo hàm", [("🚗", "Từ vận tốc tức thời", "Giới hạn của vận tốc trung bình"), ("📖", "Định nghĩa đạo hàm", "Tính đạo hàm tại một điểm"), ("📐", "Tiếp tuyến của đồ thị", "Hệ số góc, phương trình tiếp tuyến")]),
 (32, "Các quy tắc tính đạo hàm", [("🧾", "Bảng đạo hàm cơ bản", "Lũy thừa, lượng giác, mũ, lôgarit"), ("🧮", "Quy tắc tính", "Tổng, hiệu, tích, thương, hàm số hợp"), ("🌊", "Bài toán thực tế", "Tốc độ thay đổi, tiếp tuyến")]),
 (33, "Đạo hàm cấp hai", [("✌️", "Khái niệm", "Đạo hàm của đạo hàm"), ("🧮", "Cách tính", "Tính hai lần liên tiếp"), ("🎢", "Ý nghĩa cơ học", "Gia tốc của chuyển động thẳng")]),
]
def bai(struct, LN, note):
    note = note.replace("mỗi câu trắc nghiệm và mỗi câu Đúng/Sai", "mỗi câu trắc nghiệm, Đúng/Sai và trả lời ngắn")
    return [dict(module=f"toan11_bai{so}", lop="11", mon="toan", so=so, ten=ten, MON_NAME="Toán 11", MON_SHORT="Toán 11", MON_EMOJI="∞", LN=LN, SCORE_NOTE=note,
                 PANEL=struct([(i, c, t, d) for (i, t, d), c in zip(muc, _MAU)])) for so, ten, muc in DS]
