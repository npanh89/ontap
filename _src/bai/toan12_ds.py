# Danh sach trang theo bai cua Toan 12 soan bang soan12.py (Bai 8, 9, 11, 12 khai bao san trong build.py)
def _b(so, ten, *rows):
    mau = ("rgba(139,92,246,.25)", "rgba(34,211,238,.2)", "rgba(244,114,182,.22)", "rgba(251,191,36,.2)")
    return dict(module=f"toan12_bai{so}", so=so, ten=ten, rows=[(i, c, t, d) for (i, t, d), c in zip(rows, mau)])
DS = [
 _b(13, "Ứng dụng hình học của tích phân", ("📐", "Diện tích hình phẳng", "Giới hạn bởi trục hoành hoặc bởi hai đồ thị"), ("🧊", "Thể tích vật thể", "Tính từ diện tích mặt cắt S(x)"), ("🏺", "Khối tròn xoay", "Quay hình phẳng quanh trục Ox")),
 _b(14, "Phương trình mặt phẳng", ("⬆️", "Vectơ pháp tuyến", "Cặp vectơ chỉ phương, tích có hướng"), ("📄", "Lập phương trình mặt phẳng", "Qua điểm và vectơ pháp tuyến, qua ba điểm, đoạn chắn"), ("📏", "Song song, vuông góc, khoảng cách", "Khoảng cách từ một điểm đến mặt phẳng")),
 _b(15, "Phương trình đường thẳng trong không gian", ("➡️", "Phương trình tham số, chính tắc", "Xác định điểm đi qua và vectơ chỉ phương"), ("🔀", "Vị trí tương đối", "Song song, trùng nhau, cắt nhau, chéo nhau"), ("🎯", "Hình chiếu và bài toán thực tế", "Đường bay, tia sáng, dây cáp")),
 _b(16, "Công thức tính góc trong không gian", ("📐", "Góc giữa hai đường thẳng", "Dùng côsin, có dấu giá trị tuyệt đối"), ("🛝", "Góc giữa đường thẳng và mặt phẳng", "Công thức dùng sin"), ("🏠", "Góc giữa hai mặt phẳng", "Mái nhà, tấm pin, hình chóp")),
 _b(17, "Phương trình mặt cầu", ("🌐", "Tâm và bán kính", "Đọc từ dạng chính tắc và dạng khai triển"), ("✍️", "Lập phương trình mặt cầu", "Đường kính, tiếp xúc, qua bốn điểm"), ("📡", "Bài toán thực tế", "Vùng phủ sóng, định vị, quả bóng")),
 _b(18, "Xác suất có điều kiện", ("🎲", "Xác suất có điều kiện", "Định nghĩa, tính bằng bảng số liệu"), ("✖️", "Công thức nhân xác suất", "Lấy lần lượt không hoàn lại"), ("🔗", "Biến cố độc lập", "Nhận biết bằng xác suất có điều kiện")),
 _b(19, "Công thức xác suất toàn phần và công thức Bayes", ("🌳", "Xác suất toàn phần", "Sơ đồ hình cây: nhân dọc nhánh, cộng các nhánh"), ("🔍", "Công thức Bayes", "Biết kết quả, tìm ngược nguyên nhân"), ("🧪", "Bài toán thực tế", "Xét nghiệm, phế phẩm, lọc thư rác")),
]
