import os
import hashlib
import json
import time


WATCH_DIRECTORY = r"C:\TestMonitor"
DB_FILE = "database.json"
SCAN_INTERVAL = 5  

def calculate_sha256(file_path):
    """Hàm tính mã băm SHA-256 của một file"""
    sha256_hash = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except FileNotFoundError:
        return None

def scan_current_directory():
    """Hàm quét thư mục hiện tại và trả về từ điển {đường_dẫn_file: mã_hash}"""
    current_status = {}
    if not os.path.exists(WATCH_DIRECTORY):
        print(f"Lỗi: Thư mục {WATCH_DIRECTORY} không tồn tại!")
        return current_status
        
    for root, dirs, files in os.walk(WATCH_DIRECTORY):
        for file in files:
            full_path = os.path.join(root, file)
            file_hash = calculate_sha256(full_path)
            if file_hash:
                current_status[full_path] = file_hash
    return current_status

def load_saved_database():
    """Hàm đọc dữ liệu cũ từ file JSON"""
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return {}
    return {}

def save_database(data):
    """Hàm ghi dữ liệu mới vào file JSON"""
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

# --- CHƯƠNG TRÌNH CHÍNH ---
print("==================================================")
print("  CHƯƠNG TRÌNH GIÁM SÁT THƯ MỤC AN TOÀN THÔNG TIN ")
print("==================================================")


db_status = load_saved_database()
if not db_status:
    print("[+] Chưa có dữ liệu cũ. Đang chụp ảnh thư mục làm mốc so sánh...")
    db_status = scan_current_directory()
    save_database(db_status)
    print(f"[+] Đã lưu thông tin của {len(db_status)} file vào {DB_FILE}.")
    print("[+] Hệ thống đã sẵn sàng giám sát.\n")
else:
    print("[+] Đã tải dữ liệu giám sát từ phiên làm việc trước.\n")

print("Đang chạy ngầm... Bấm Ctrl + C để dừng chương trình.\n")

try:
    while True:
        # 1. Quét trạng thái thực tế hiện tại của thư mục
        current_status = scan_current_directory()
        
        # Danh sách các file để kiểm tra
        saved_files = set(db_status.keys())
        current_files = set(current_status.keys())
        
        # 2. Phát hiện file bị XÓA
        deleted_files = saved_files - current_files
        for file in deleted_files:
            print(f"[-] CẢNH BÁO: File đã bị XÓA -> {file}")
            # Cập nhật lại bộ nhớ để tránh cảnh báo lặp lại
            del db_status[file]
            save_database(db_status)
            
        # 3. Phát hiện file MỚI được thêm vào
        new_files = current_files - saved_files
        for file in new_files:
            print(f"[+] CẢNH BÁO: Phát hiện file MỚI -> {file}")
            db_status[file] = current_status[file]
            save_database(db_status)
            
        # 4. Phát hiện file bị SỬA ĐỔI nội dung
        # Chỉ kiểm tra những file tồn tại ở cả bản cũ và bản mới
        common_files = saved_files & current_files
        for file in common_files:
            if db_status[file] != current_status[file]:
                print(f"[!] CẢNH BÁO: File bị THAY ĐỔI nội dung -> {file}")
                db_status[file] = current_status[file]
                save_database(db_status)
                
        # Ngủ 5 giây rồi lặp lại
        time.sleep(SCAN_INTERVAL)

except KeyboardInterrupt:
    print("\n[+] Đã dừng chương trình giám sát. Hẹn gặp lại!")