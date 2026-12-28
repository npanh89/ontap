# Bảng điểm Google Sheet

Trang ôn tập cho học sinh lớp 8 (KHTN 8, sau này thêm Toán 8), cùng giao diện với trang Toán 12.
Địa chỉ trên GitHub Pages: `https://npanh89.github.io/ontap/lop8/`

## Bật bảng điểm trực tuyến (Google Sheet)

Đã bật (12/2026): Sheet "Bảng điểm ôn tập – trang ontap (lớp 8, 12)" trong Google Drive của anh Phan Anh. Cách làm lại từ đầu, nếu cần:

Mặc định kết quả chỉ lưu trên máy của học sinh. Để mỗi lần nộp bài thi thử được ghi vào Google Sheet của cô:

1. Tạo một Google Sheet mới, ví dụ “Bảng điểm ôn tập lớp 8”.
2. Trong Sheet: **Tiện ích mở rộng → Apps Script**, xóa code mẫu, dán toàn bộ nội dung file `apps-script/Code.gs`, bấm Lưu.
3. **Triển khai → Tác vụ triển khai mới → Ứng dụng web**: “Thực thi dưới dạng: Tôi”, “Người có quyền truy cập: Bất kỳ ai” → Triển khai, cấp quyền.
4. Sao chép URL Web App (kết thúc bằng `/exec`).
5. Dán URL vào file `config.js` ở thư mục gốc (`window.ONTAP_SHEET_URL = "..."`), commit. Trang lớp 8 và Toán 12 đều dùng URL này.

Sheet sẽ tự tạo trang tính `KetQua` với các cột: Thời gian, Họ và tên, Lớp, Môn, Bộ đề, Điểm, Trắc nghiệm, Đúng/Sai, Câu sai, Thời gian làm, Mã đề.
Bài làm gõ chữ (phiếu học tập, câu tự luận trong Thi thử) được ghi vào trang tính `BaiLam`, mỗi câu một dòng. Cột **Điểm** và **Nhận xét** để trống cho cô ghi khi chấm. Trang tính này tự tạo khi có bài nộp đầu tiên; đừng đổi tên hay đổi thứ tự cột. Hiện web chưa hiển thị lại điểm và nhận xét này cho học sinh.
Học sinh tra cứu lại kết quả của mình ở mục **📈 Kết quả** bằng họ tên + lớp.

Lưu ý: khi sửa `Code.gs` sau này, phải **Quản lý tác vụ triển khai → Chỉnh sửa → Phiên bản mới** thì URL cũ mới chạy code mới.

## Cập nhật Code.gs khi đã có bảng điểm

1. Mở Google Sheet bảng điểm → **Tiện ích mở rộng → Apps Script**.
2. Mở file `Code.gs`, chọn hết (Ctrl+A), dán đè toàn bộ `apps-script/Code.gs` mới, bấm **Lưu**.
3. **Triển khai → Quản lý các tùy chọn triển khai** → bấm bút chì (Chỉnh sửa) ở bản đang chạy → mục Phiên bản chọn **Phiên bản mới** → **Triển khai**. Đừng tạo tác vụ triển khai mới, vì như vậy URL sẽ đổi và phải sửa `config.js`.
4. Kiểm tra: mở một trang theo bài, nhập tên thử, làm phiếu, bấm **Nộp cho cô**. Trang phải báo "đã nộp cho cô" và Sheet có trang tính `BaiLam`. Xóa dòng thử.

Khi chưa cập nhật, trang vẫn chạy bình thường: điểm trắc nghiệm vẫn được ghi, còn bài gõ chữ báo "chưa nộp được", nằm chờ trên máy học sinh và tự gửi lại ở lần mở trang sau.

## Thêm bộ đề

Dữ liệu câu hỏi nằm trong thẻ `<script type="application/json" id="data">` (mỗi bộ đề có `id`, `subj` = `khtn` hoặc `toan`, `mc`, `tf`, `es`).
