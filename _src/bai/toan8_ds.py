# Danh sach bai Toan 8 hoc theo bai: (so, ten bai, 3 dong tom tat cho khung ben phai). build.py doc file nay de dung trang va Menu.
DS = [
 (21, "Phân thức đại số", ("➗", "Phân thức đại số", "Nhận biết phân thức, tử thức và mẫu thức"), ("⚖️", "Hai phân thức bằng nhau", "Kiểm tra bằng cách so sánh hai tích A·D và B·C"), ("🔑", "Điều kiện xác định, giá trị", "Mẫu thức khác 0, thay số để tính giá trị")),
 (22, "Tính chất cơ bản của phân thức đại số", ("🟰", "Tính chất cơ bản", "Nhân, chia cả tử và mẫu; quy tắc đổi dấu"), ("✂️", "Rút gọn phân thức", "Phân tích thành nhân tử, chia cho nhân tử chung"), ("🔗", "Quy đồng mẫu thức", "Tìm mẫu thức chung và nhân tử phụ")),
 (23, "Phép cộng và phép trừ phân thức đại số", ("➕", "Cộng, trừ cùng mẫu thức", "Cộng, trừ các tử, giữ nguyên mẫu"), ("🔗", "Cộng, trừ khác mẫu thức", "Quy đồng mẫu thức rồi cộng, trừ"), ("🛶", "Bài toán thực tế", "Thời gian đi và về, làm chung công việc")),
 (24, "Phép nhân và phép chia phân thức đại số", ("✖️", "Nhân hai phân thức", "Nhân tử với tử, mẫu với mẫu rồi rút gọn"), ("➗", "Chia hai phân thức", "Nhân với phân thức nghịch đảo"), ("🧮", "Tính có nhiều phép toán", "Thứ tự thực hiện, tính hợp lí")),
 (25, "Phương trình bậc nhất một ẩn", ("🟰", "Phương trình một ẩn", "Kiểm tra một số có là nghiệm không"), ("📏", "Phương trình bậc nhất", "Dạng ax + b = 0 và cách giải"), ("🧹", "Đưa về dạng bậc nhất", "Khử mẫu, bỏ ngoặc, chuyển vế")),
 (26, "Giải bài toán bằng cách lập phương trình", ("🔤", "Chọn ẩn", "Biểu diễn các đại lượng qua ẩn"), ("🧩", "Lập và giải phương trình", "Ba bước giải, đối chiếu điều kiện"), ("🚲", "Các dạng thường gặp", "Chuyển động, công việc, tuổi, phần trăm")),
 (27, "Khái niệm hàm số và đồ thị của hàm số", ("🔁", "Khái niệm hàm số", "Mỗi giá trị của x cho một giá trị của y"), ("🗺️", "Mặt phẳng tọa độ", "Hoành độ viết trước, tung độ viết sau"), ("📍", "Đồ thị của hàm số", "Tập hợp các điểm (x; f(x))")),
 (28, "Hàm số bậc nhất và đồ thị của hàm số bậc nhất", ("📐", "Hàm số bậc nhất", "Dạng y = ax + b với a khác 0"), ("📈", "Vẽ đồ thị", "Đường thẳng qua hai điểm trên hai trục"), ("💧", "Bài toán thực tế", "Tiền cước, bể nước, chiều cao cây")),
 (29, "Hệ số góc của đường thẳng", ("⛰️", "Hệ số góc", "Dấu của a và góc tạo với trục Ox"), ("🛤️", "Vị trí hai đường thẳng", "Song song, cắt nhau, trùng nhau"), ("✏️", "Viết phương trình", "Biết hệ số góc và một điểm")),
 (30, "Kết quả có thể và kết quả thuận lợi", ("🎲", "Kết quả có thể", "Liệt kê mọi kết quả của hành động, thực nghiệm"), ("🎯", "Kết quả thuận lợi", "Những kết quả làm cho biến cố xảy ra"), ("🧺", "Liệt kê đủ, không trùng", "Dùng bảng, sơ đồ để đếm")),
 (31, "Cách tính xác suất của biến cố bằng tỉ số", ("⚖️", "Kết quả đồng khả năng", "Khi nào được dùng công thức"), ("➗", "Công thức xác suất", "Số kết quả thuận lợi chia cho số kết quả có thể"), ("🃏", "Vận dụng", "Gieo xúc xắc, rút thẻ, chọn người")),
 (32, "Mối liên hệ giữa xác suất thực nghiệm với xác suất và ứng dụng", ("🧪", "Xác suất thực nghiệm", "Số lần xảy ra chia cho số lần thực hiện"), ("🔗", "Mối liên hệ", "Thực nghiệm càng nhiều càng gần xác suất"), ("📊", "Ứng dụng", "Ước lượng xác suất và dự đoán số lần")),
 (33, "Hai tam giác đồng dạng", ("🔺", "Định nghĩa", "Góc bằng nhau, cạnh tương ứng tỉ lệ"), ("🔤", "Viết đúng thứ tự đỉnh", "Tỉ số đồng dạng và các cặp tương ứng"), ("📏", "Định lí", "Đường thẳng song song với một cạnh")),
 (34, "Ba trường hợp đồng dạng của hai tam giác", ("3️⃣", "Cạnh – cạnh – cạnh", "Ba cặp cạnh tỉ lệ"), ("📐", "Cạnh – góc – cạnh", "Hai cạnh tỉ lệ và góc xen giữa bằng nhau"), ("🔺", "Góc – góc", "Hai góc lần lượt bằng nhau")),
 (35, "Định lí Pythagore và ứng dụng", ("📐", "Định lí Pythagore", "Tính cạnh của tam giác vuông"), ("🔄", "Định lí đảo", "Nhận biết tam giác vuông từ ba cạnh"), ("🪜", "Ứng dụng", "Thang, đường chéo, khoảng cách ngắn nhất")),
 (36, "Các trường hợp đồng dạng của hai tam giác vuông", ("📐", "Một góc nhọn bằng nhau", "Dấu hiệu dùng nhiều nhất"), ("📏", "Các cặp cạnh tỉ lệ", "Hai cạnh góc vuông, cạnh huyền – cạnh góc vuông"), ("🌳", "Ứng dụng", "Đường cao ứng với cạnh huyền, đo chiều cao")),
 (37, "Hình đồng dạng", ("🔦", "Đồng dạng phối cảnh", "Tâm phối cảnh và tỉ số đồng dạng"), ("🔍", "Phóng to, thu nhỏ", "Độ dài, chu vi, diện tích thay đổi thế nào"), ("🗺️", "Trong thực tế", "Bản đồ, bản vẽ, ảnh")),
 (38, "Hình chóp tam giác đều", ("🔺", "Nhận biết", "Đỉnh, đường cao, trung đoạn, mặt bên"), ("🎁", "Diện tích xung quanh", "Nửa chu vi đáy nhân trung đoạn"), ("💧", "Thể tích", "Một phần ba diện tích đáy nhân chiều cao")),
 (39, "Hình chóp tứ giác đều", ("⛺", "Nhận biết", "Đáy hình vuông, bốn mặt bên bằng nhau"), ("🏠", "Diện tích", "Xung quanh và toàn phần"), ("🧊", "Thể tích", "Chiều cao, trung đoạn và định lí Pythagore")),
]
def BAI(struct, **chung):
    mau = ["rgba(139,92,246,.25)", "rgba(34,211,238,.2)", "rgba(244,114,182,.22)"]
    return [dict(chung, module=f"toan8_bai{so}", so=so, ten=ten, PANEL=struct([(i, c, t, d) for c, (i, t, d) in zip(mau, muc)])) for so, ten, *muc in DS]
