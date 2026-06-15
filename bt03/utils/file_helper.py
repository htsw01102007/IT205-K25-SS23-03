import os

def initialize_log_folder(folder_name):
    print("\n----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    if not os.path.exists(folder_name):
        os.mkdir(folder_name)
        print(f"[SYSTEM] Thư mục '{folder_name}' chưa tồn tại. Đang tiến hành khởi tạo...")
        print("[SYSTEM] Tạo thư mục thành công!")
    else:
        print(f"[SYSTEM] Thư mục '{folder_name}' đã tồn tại, bỏ qua bước khởi tạo.")