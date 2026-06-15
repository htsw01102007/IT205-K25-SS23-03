import math

def display_schedule(flight_list):
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for idx, f in enumerate(flight_list, 1):
        # 10 khách/thùng, làm tròn lên
        reserve = math.ceil(f['passengers'] / 10)
        print(f"{idx}. Mã: {f['flight_id']} | Khởi hành: {f['depart_time']} | Số khách: {f['passengers']} | Dự phòng: {reserve} thùng nước.")