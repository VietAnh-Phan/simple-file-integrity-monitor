# Simple File Integrity Monitor (FIM)

Một công cụ nhỏ chạy bằng dòng lệnh (CLI) giúp giám sát thư mục và phát hiện các thay đổi (thêm, sửa, xóa file) theo thời gian thực dựa trên thuật toán băm SHA-256. 

Dự án này được thực hiện trong năm nhất đại học nhằm hiểu sâu hơn về nguyên lý bảo mật hệ thống, tính toàn vẹn của dữ liệu (Integrity) và cách các hệ thống IDS/Antivirus phát hiện mã độc.

## 🚀 Tính năng chính
- **Chụp ảnh phân tích (Baseline):** Tự động quét và lưu lại "dấu vân tay" SHA-256 của toàn bộ file hệ thống tại thời điểm bắt đầu.
- **Giám sát thời gian thực:** Quét định kỳ sau mỗi 5 giây để so sánh trạng thái hiện tại với dữ liệu đã lưu.
- **Cảnh báo thông minh:**
  - `[+] MỚI` khi có file lạ hoặc mã độc xuất hiện.
  - `[-] XÓA` khi có dữ liệu bị mất hoặc bị can thiệp xóa bỏ.
  - `[!] THAY ĐỔI` khi file bị sửa đổi nội dung (ngay cả khi chỉ đổi 1 ký tự).

## 🛠️ Công nghệ sử dụng
- Ngôn ngữ: Python 3
- Thư viện core: `hashlib` (Tính toán mã băm), `os` (Tương tác hệ thống tệp), `json` (Lưu trữ cơ sở dữ liệu tạm), `time` (Vòng lặp thời gian).

## 📦 Hướng dẫn cài đặt và chạy
1. Tải hoặc sao chép mã nguồn về máy.
2. Tạo một thư mục cần giám sát tại ổ C máy tính với đường dẫn: `C:\TestMonitor`.
3. Mở Terminal tại thư mục chứa dự án và chạy lệnh:
   ```bash
   python main.py