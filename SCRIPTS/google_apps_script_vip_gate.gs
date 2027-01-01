/**
 * google_apps_script_vip_gate.gs — Cổng Thu Data 4 Trường 0 Đồng (Bảo Mật Tuyệt Đối)
 * Tác giả duy nhất: DRHAODUONG | Cổng thông tin: drhaoduong.com
 *
 * HƯỚNG DẪN TRIỂN KHAI AN TOÀN (KHÔNG LỘ TOKEN TRONG MÃ NGUỒN / HTML):
 * 1. Mở https://sheets.new -> Extensions -> Apps Script -> dán mã này -> Lưu (Ctrl+S).
 * 2. Vào Project Settings (biểu tượng bánh răng) -> Script Properties -> thêm:
 *    - TELEGRAM_BOT_TOKEN : Token Bot từ @BotFather
 *    - TELEGRAM_CHAT_ID   : @drhaoduong_suckhoe40 (hoặc ID số kênh/nhóm)
 * 3. Deploy -> New deployment -> Web app -> Execute as: Me -> Who has access: Anyone.
 * 4. Copy link https://script.google.com/macros/s/.../exec và gửi để gắn vào data-endpoint.
 */

function doPost(e) {
  try {
    var data = JSON.parse(e.postData.contents);
    var lang = data.lang === "en" ? "en" : "vi";
    var thoiGian = data.thoiGian || new Date().toLocaleString("vi-VN");
    var hoTen = String(data.full_name || data.hoTen || data.name || "").trim();
    var email = String(data.email || "").trim();
    var sdt = String(data.phone_whatsapp || data.sdtZalo || data.phone || "").trim();
    var sdtFormatted = sdt ? "'" + sdt : "";
    var quocGia = String(data.country || data.quocGia || (lang === "en" ? "United States" : "Việt Nam")).trim();

    // 1. Lưu thẳng vào Google Sheets (tách riêng tab VI và US English)
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sheetName = lang === "en" ? "DATA_US_ENGLISH" : "DATA_TIENG_VIET";
    var sheet = ss.getSheetByName(sheetName) || ss.insertSheet(sheetName);
    if (sheet.getLastRow() === 0) {
      sheet.appendRow(["Thời gian", "Ngôn ngữ", "Họ và tên", "Email", "Số điện thoại / WhatsApp", "Quốc gia"]);
    }
    sheet.appendRow([thoiGian, lang.toUpperCase(), hoTen, email, sdtFormatted, quocGia]);

    // 2. Tự động gửi Email tặng Ebook tách biệt đúng ngôn ngữ
    if (email) {
      var subject = lang === "en"
        ? "[DRHAODUONG] Your Free US English Vitality 35+ Handbook"
        : "[DRHAODUONG] Quà Tặng Sổ Tay Bảo Dưỡng Vùng Chậu & Cơ Lõi 35+";
      var body = lang === "en"
        ? "Hello " + hoTen + ",\n\nThank you for joining Vitality 35+ | DRHAODUONG.\nAccess your handbook at: https://drhaoduong.com\n\n— DRHAODUONG"
        : "Chào " + hoTen + ",\n\nCảm ơn bạn đã đăng ký nhận tài liệu từ DRHAODUONG.\nBạn có thể tải sổ tay miễn phí tại: https://drhaoduong.com\n\n— DRHAODUONG";
      MailApp.sendEmail(email, subject, body);
    }

    // 3. Bắn tin nhắn báo về Telegram từ Script Properties (tuyệt đối không ghi cứng Token vào code)
    var props = PropertiesService.getScriptProperties();
    var botToken = props.getProperty("TELEGRAM_BOT_TOKEN");
    var chatId = props.getProperty("TELEGRAM_CHAT_ID") || "@drhaoduong_suckhoe40";
    if (botToken && chatId) {
      var msg = "🔔 CÓ KHÁCH VIP MỚI ĐĂNG KÝ [" + lang.toUpperCase() + "]:\n"
              + "👤 Họ tên: " + hoTen + "\n"
              + "📧 Email: " + email + "\n"
              + "📞 SĐT/WhatsApp: " + sdt + "\n"
              + "🌍 Quốc gia: " + quocGia + "\n"
              + "⏰ Lúc: " + thoiGian;
      UrlFetchApp.fetch("https://api.telegram.org/bot" + botToken + "/sendMessage", {
        method: "post",
        contentType: "application/json",
        payload: JSON.stringify({ chat_id: chatId, text: msg }),
        muteHttpExceptions: true
      });
    }

    return ContentService.createTextOutput(JSON.stringify({ status: "success", lang: lang }))
      .setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService.createTextOutput(JSON.stringify({ status: "error", message: err.toString() }))
      .setMimeType(ContentService.MimeType.JSON);
  }
}
