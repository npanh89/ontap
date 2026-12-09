# Ôn tập Cuối HK1 – Lớp 8

Trang ôn tập cho học sinh lớp 8 (KHTN 8, sau này thêm Toán 8), cùng giao diện với trang Toán 12.
Địa chỉ trên GitHub Pages: `https://npanh89.github.io/ontap-toan12/lop8/`

## Bật bảng điểm trực tuyến (Google Sheet)

Đã bật (12/2026): Sheet "Bảng điểm ôn tập – trang ontap (lớp 8, 12)" trong Google Drive của anh Phan Anh. Cách làm lại từ đầu, nếu cần:

Mặc định kết quả chỉ lưu trên máy của học sinh. Để mỗi lần nộp bài thi thử được ghi vào Google Sheet của cô:

1. Tạo một Google Sheet mới, ví dụ “Bảng điểm ôn tập lớp 8”.
2. Trong Sheet: **Tiện ích mở rộng → Apps Script**, xóa code mẫu, dán toàn bộ nội dung file `apps-script/Code.gs`, bấm Lưu.
3. **Triển khai → Tác vụ triển khai mới → Ứng dụng web**: “Thực thi dưới dạng: Tôi”, “Người có quyền truy cập: Bất kỳ ai” → Triển khai, cấp quyền.
4. Sao chép URL Web App (kết thúc bằng `/exec`).
5. Dán URL vào file `config.js` ở thư mục gốc (`window.ONTAP_SHEET_URL = "..."`), commit. Trang lớp 8 và Toán 12 đều dùng URL này.

Sheet sẽ tự tạo trang tính `KetQua` với các cột: Thời gian, Họ và tên, Lớp, Môn, Bộ đề, Điểm, Trắc nghiệm, Đúng/Sai, Câu sai, Thời gian làm, Mã đề.
Học sinh tra cứu lại kết quả của mình ở mục **📈 Kết quả** bằng họ tên + lớp.

Lưu ý: khi sửa `Code.gs` sau này, phải **Quản lý tác vụ triển khai → Chỉnh sửa → Phiên bản mới** thì URL cũ mới chạy code mới.

## Thêm bộ đề

Dữ liệu câu hỏi nằm trong thẻ `<script type="application/json" id="data">` (mỗi bộ đề có `id`, `subj` = `khtn` hoặc `toan`, `mc`, `tf`, `es`).
