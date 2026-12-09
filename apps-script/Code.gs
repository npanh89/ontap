/**
 * Bảng điểm trực tuyến cho trang "Ôn tập Cuối HK1 – Lớp 8".
 * Gắn script này vào một Google Sheet (Tiện ích mở rộng → Apps Script), rồi
 * Triển khai → Tác vụ triển khai mới → Loại: Ứng dụng web
 *   - Thực thi dưới dạng: Tôi
 *   - Người có quyền truy cập: Bất kỳ ai
 * Sao chép URL Web App (…/exec) và dán vào biến SHEET_URL trong lop8/index.html.
 *
 * doPost: trang web gửi 1 dòng kết quả mỗi lần học sinh nộp bài thi thử.
 * doGet : học sinh tra cứu lại kết quả của mình theo Họ tên + Lớp.
 */
const SHEET_NAME = 'KetQua';
const HEADERS = ['Thời gian', 'Họ và tên', 'Lớp', 'Môn', 'Bộ đề', 'Điểm', 'Trắc nghiệm', 'Đúng/Sai', 'Câu sai', 'Thời gian làm (phút)', 'Mã đề', 'Đợt'];

function sheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(SHEET_NAME);
  if (!sh) {
    sh = ss.insertSheet(SHEET_NAME);
    sh.appendRow(HEADERS);
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, HEADERS.length).setFontWeight('bold');
  }
  return sh;
}

// Chống chèn công thức (=, +, -, @) và giới hạn độ dài chuỗi do người dùng nhập
function clean_(v, max) {
  let s = String(v == null ? '' : v).trim().slice(0, max || 80);
  if (/^[=+\-@]/.test(s)) s = "'" + s;
  return s;
}
// Luôn lưu dạng chữ (tránh Sheet tự đổi '2/4', '8/1' thành ngày tháng)
const txt_ = (v, max) => { const s = clean_(v, max); return s && s[0] !== "'" ? "'" + s : s; };
const norm_ = s => String(s || '').trim().toLowerCase().replace(/\s+/g, ' ');

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000); // tránh 2 học sinh nộp cùng lúc ghi đè dòng
  try {
    const d = JSON.parse(e.postData.contents);
    const score = Number(d.score);
    if (!d.name || !d.cls || !(score >= 0 && score <= 10)) return out_({ ok: false, error: 'invalid' });
    sheet_().appendRow([
      new Date(), clean_(d.name), txt_(d.cls, 20), clean_(d.subj, 20), clean_(d.title),
      score, txt_(d.mc, 20), txt_(d.tf, 20), txt_(d.wrong, 200),
      Math.round((Number(d.secs) || 0) / 60), clean_(d.set, 40), clean_(d.dot, 20)
    ]);
    return out_({ ok: true });
  } catch (err) {
    return out_({ ok: false, error: String(err) });
  } finally {
    lock.releaseLock();
  }
}

function doGet(e) {
  const name = norm_(e.parameter.name), cls = norm_(e.parameter.cls);
  if (!name || !cls) return out_({ rows: [] });
  const tz = Session.getScriptTimeZone();
  const values = sheet_().getDataRange().getValues().slice(1);
  const rows = values
    .filter(r => norm_(r[1]) === name && norm_(r[2]) === cls)
    .slice(-100)
    .map(r => ({
      time: r[0] instanceof Date ? Utilities.formatDate(r[0], tz, 'dd/MM HH:mm') : String(r[0]),
      title: r[4], score: r[5], wrong: r[8], dot: r[11] || ''
    }));
  return out_({ rows });
}

function out_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
