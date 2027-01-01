/**
 * google_apps_script_vip_gate.gs — Cổng Thu Data 4 Trường 0 Đồng (Bảo Mật Tuyệt Đối)
 * Tác giả duy nhất: DRHAODUONG | Cổng thông tin: drhaoduong.com
 *
 * HƯỚNG DẪN TRIỂN KHAI (MIỄN PHÍ 0 ĐỒNG):
 * 1. Mở Google Sheets thu Data -> Extensions -> Apps Script -> dán mã này.
 * 2. Vào Project Settings -> Script Properties, thêm 2 khóa bí mật:
 *    - TELEGRAM_BOT_TOKEN (không bao giờ để trong HTML)
 *    - TELEGRAM_CHAT_ID (ID kênh/nhóm nhận thông báo)
 * 3. Deploy -> New deployment -> Web app -> Execute as: Me -> Who has access: Anyone.
 */

function doPost(e) {
  try {
    var payload = JSON.parse(e.postData.contents);
    var lang = payload.lang === 'en' ? 'en' : 'vi';
    var name = String(payload.name || '').trim();
    var email = String(payload.email || '').trim();
    var phone = String(payload.phone || '').trim();
    var country = String(payload.country || '').trim();

    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sheetName = lang === 'en' ? 'DATA_US_ENGLISH' : 'DATA_TIENG_VIET';
    var sheet = ss.getSheetByName(sheetName) || ss.insertSheet(sheetName);
    if (sheet.getLastRow() === 0) {
      sheet.appendRow(['Timestamp', 'Language', 'Full Name', 'Email', 'Phone/WhatsApp', 'Country']);
    }
    sheet.appendRow([new Date(), lang.toUpperCase(), name, email, phone, country]);

    // Tự động gửi Email tặng Ebook tách biệt đúng ngôn ngữ
    if (email) {
      var subject = lang === 'en'
        ? '[DRHAODUONG] Your Free US English Vitality 35+ Handbook'
        : '[DRHAODUONG] Quà Tặng Sổ Tay Bảo Dưỡng Vùng Chậu & Cơ Lõi 35+';
      var body = lang === 'en'
        ? 'Hello ' + name + ',\n\nThank you for joining Vitality 35+ | DRHAODUONG.\nAccess your handbook at: https://drhaoduong.com\n\n— DRHAODUONG'
        : 'Chào ' + name + ',\n\nCảm ơn bạn đã đăng ký nhận tài liệu từ DRHAODUONG.\nBạn có thể tải sổ tay miễn phí tại: https://drhaoduong.com\n\n— DRHAODUONG';
      MailApp.sendEmail(email, subject, body);
    }

    // Bắn thông báo về Telegram từ server Google (tuyệt đối không lộ Token ra HTML)
    var props = PropertiesService.getScriptProperties();
    var botToken = props.getProperty('TELEGRAM_BOT_TOKEN');
    var chatId = props.getProperty('TELEGRAM_CHAT_ID');
    if (botToken && chatId) {
      var msg = '🔔 DATA VIP MỚI [' + lang.toUpperCase() + '] — DRHAODUONG\n'
        + '• Họ tên: ' + name + '\n'
        + '• Email: ' + email + '\n'
        + '• SĐT/WA: ' + phone + '\n'
        + '• Quốc gia: ' + country;
      UrlFetchApp.fetch('https://api.telegram.org/bot' + botToken + '/sendMessage', {
        method: 'post',
        contentType: 'application/json',
        payload: JSON.stringify({ chat_id: chatId, text: msg })
      });
    }

    return ContentService.createTextOutput(JSON.stringify({ ok: true, lang: lang }))
      .setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService.createTextOutput(JSON.stringify({ ok: false, error: String(err) }))
      .setMimeType(ContentService.MimeType.JSON);
  }
}
