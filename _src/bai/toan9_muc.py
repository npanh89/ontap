# Danh muc cac bai Toan 9 da co trang: so bai -> (ten, bieu tuong, [(bieu tuong, muc, mo ta) x 3-4])
MUC = {
 18: ("Hàm số y = ax² (a ≠ 0)", "📈", [("🧮", "Hàm số y = ax²", "Lập bảng giá trị, tính giá trị của hàm số"), ("📈", "Đồ thị hàm số y = ax²", "Vẽ parabol, trục đối xứng, bề lõm"), ("🌉", "Bài toán thực tế", "Cổng vòm, vật rơi tự do, diện tích")]),
 19: ("Phương trình bậc hai một ẩn", "🧮", [("🔍", "Phương trình bậc hai", "Nhận biết, xác định hệ số a, b, c"), ("✂️", "Dạng đặc biệt", "Đặt nhân tử chung, lấy căn bậc hai"), ("🧮", "Công thức nghiệm", "Biệt thức Δ và công thức nghiệm thu gọn Δ′")]),
 20: ("Định lí Viète và ứng dụng", "🤝", [("➕", "Định lí Viète", "Tổng và tích hai nghiệm"), ("⚡", "Nhẩm nghiệm", "Trường hợp a + b + c = 0 và a − b + c = 0"), ("🔎", "Tìm hai số", "Biết tổng và tích của hai số")]),
 21: ("Giải bài toán bằng cách lập phương trình", "📝", [("🪜", "Ba bước giải", "Chọn ẩn, giải phương trình, trả lời"), ("🚤", "Chuyển động, năng suất", "Quãng đường, dòng nước, làm chung công việc"), ("💰", "Hình học, lãi suất", "Diện tích, lãi kép, giảm giá")]),
 22: ("Bảng tần số và biểu đồ tần số", "📊", [("🔢", "Tần số", "Đếm số lần xuất hiện của mỗi giá trị"), ("📋", "Bảng tần số", "Lập bảng, kiểm tra bằng cỡ mẫu"), ("📊", "Biểu đồ tần số", "Dạng cột và dạng đoạn thẳng")]),
 23: ("Bảng tần số tương đối và biểu đồ tần số tương đối", "🥧", [("％", "Tần số tương đối", "Tính tỉ số phần trăm của mỗi giá trị"), ("🥧", "Biểu đồ hình quạt tròn", "Tính số đo cung, đọc tỉ lệ"), ("⚖️", "So sánh công bằng", "Khi nào so sánh tỉ lệ thay cho số lượng?")]),
 24: ("Bảng tần số, tần số tương đối ghép nhóm và biểu đồ", "🗂️", [("🗂️", "Ghép nhóm dữ liệu", "Nhóm [a; b), tần số của nhóm"), ("📋", "Bảng ghép nhóm", "Tần số và tần số tương đối ghép nhóm"), ("📊", "Biểu đồ ghép nhóm", "Dạng cột và dạng đoạn thẳng")]),
 25: ("Phép thử ngẫu nhiên và không gian mẫu", "🎲", [("🎲", "Phép thử ngẫu nhiên", "Nhận biết phép thử và kết quả có thể"), ("🗃️", "Không gian mẫu", "Liệt kê, lập bảng, vẽ sơ đồ hình cây"), ("🔁", "Có hoàn lại, không hoàn lại", "Phân biệt hai cách lấy mẫu")]),
 26: ("Xác suất của biến cố liên quan tới phép thử", "🎯", [("✅", "Kết quả thuận lợi", "Đếm kết quả làm cho biến cố xảy ra"), ("🎯", "Tính xác suất", "Số kết quả thuận lợi chia cho số kết quả có thể"), ("⚖️", "Trò chơi công bằng", "Dùng xác suất để nhận xét trò chơi")]),
 27: ("Góc nội tiếp", "📐", [("🔍", "Góc nội tiếp", "Nhận biết góc nội tiếp và cung bị chắn"), ("📏", "Số đo góc nội tiếp", "Bằng nửa số đo cung bị chắn"), ("🧩", "Chứng minh hình học", "Góc vuông, góc bằng nhau, tam giác đồng dạng")]),
 28: ("Đường tròn ngoại tiếp và đường tròn nội tiếp của một tam giác", "⭕", [("⭕", "Đường tròn ngoại tiếp", "Giao điểm ba đường trung trực"), ("🔵", "Đường tròn nội tiếp", "Giao điểm ba đường phân giác"), ("🔺", "Tam giác vuông, tam giác đều", "Công thức tính R và r")]),
 29: ("Tứ giác nội tiếp", "🔶", [("🔶", "Tứ giác nội tiếp", "Bốn đỉnh cùng nằm trên một đường tròn"), ("➕", "Tổng hai góc đối", "Bằng 180°, áp dụng tính góc"), ("🟦", "Hình chữ nhật, hình vuông", "Tâm và bán kính đường tròn ngoại tiếp")]),
 30: ("Đa giác đều", "⬡", [("⬡", "Đa giác đều", "Các cạnh bằng nhau, các góc bằng nhau"), ("📐", "Số đo góc", "Góc trong và góc ở tâm của đa giác đều"), ("🔄", "Phép quay", "Các góc quay giữ nguyên đa giác đều")]),
 31: ("Hình trụ và hình nón", "🥫", [("🥫", "Hình trụ", "Diện tích xung quanh, toàn phần, thể tích"), ("🍦", "Hình nón", "Đường sinh, diện tích xung quanh, thể tích"), ("🏕️", "Bài toán thực tế", "Bể nước, nón lá, lều trại")]),
 32: ("Hình cầu", "🌏", [("🌏", "Hình cầu, mặt cầu", "Tâm, bán kính, mặt cắt là hình tròn"), ("🎨", "Diện tích mặt cầu", "S = 4πR²"), ("🎱", "Thể tích hình cầu", "V = 4πR³/3 và bài toán thực tế")]),
}
MAU = ["rgba(139,92,246,.25)", "rgba(34,211,238,.2)", "rgba(244,114,182,.22)", "rgba(251,191,36,.2)"]
LN = ["Tân binh", "Thợ giải hệ phương trình", "Cao thủ căn thức", "Người đo bóng nắng", "Hiệp sĩ đường tròn", "Bậc thầy parabol", "Thám tử số liệu", "Chuyên gia Toán 9", "Nhà toán học nhí", "Huyền thoại lớp 9"]
def BAI(struct):  # cho build.py
    return [dict(module=f"toan9_bai{k}", lop="9", mon="toan", so=k, ten=t, MON_NAME="Toán 9", MON_SHORT="Toán 9", MON_EMOJI=em, LN=LN, PANEL=struct([(i, MAU[j], a, b) for j, (i, a, b) in enumerate(r)])) for k, (t, em, r) in sorted(MUC.items())]
def MENU(): return ",\n            ".join(f'{{ url: "lop9/toan/bai{k}/", ten: "Bài {k}. {t}", mo: "Phiếu học tập · bài tập có lời giải" }}' for k, (t, _, _) in sorted(MUC.items()))
