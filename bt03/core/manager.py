from datetime import datetime

def check_duplicate_id(flight_id, flight_list):
    return any(f['flight_id'] == flight_id.strip().upper() for f in flight_list)

def add_flight(flight_list):
    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    f_id = input("Nhập mã chuyến bay: ").strip().upper()
    if check_duplicate_id(f_id, flight_list):
        print(">> Lỗi: Mã chuyến bay đã tồn tại!")
        return

    try:
        passengers = int(input("Nhập số lượng hành khách: "))
        depart_time = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")
        # Validate format
        datetime.strptime(depart_time, "%Y-%m-%d %H:%M:%S")
        duration = int(input("Nhập số phút bay: "))
        
        flight_list.append({
            "flight_id": f_id, "passengers": passengers, 
            "depart_time": depart_time, "duration_min": duration
        })
        print(f">> Thêm chuyến bay {f_id} thành công!")
    except ValueError:
        print(">> Sai định dạng dữ liệu (Ngày tháng hoặc Số lượng)!")