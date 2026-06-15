from core.logistics import display_schedule
from core.manager import add_flight
from utils.time_helper import calculate_eta
from utils.file_helper import initialize_log_folder

flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}
]

def main():
    while True:
        print("\n===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
        print("1. Hiển thị lịch trình và Thống kê hậu cần\n2. Tiếp nhận chuyến bay mới\n3. Tính ETA\n4. Khởi tạo thư mục log\n5. Thoát")
        try:
            choice = int(input("Nhập lựa chọn của bạn: "))
            if choice == 1: display_schedule(flights)
            elif choice == 2: add_flight(flights)
            elif choice == 3:
                fid = input("Nhập mã chuyến bay cần tính: ")
                calculate_eta(flights, fid)
            elif choice == 4: initialize_log_folder("aviation_logs")
            elif choice == 5:
                print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
                break
        except ValueError:
            print(">> Lựa chọn không hợp lệ! Vui lòng nhập số từ 1-5.")

if __name__ == "__main__":
    main()