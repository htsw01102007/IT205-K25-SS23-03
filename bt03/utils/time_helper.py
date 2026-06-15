from datetime import datetime, timedelta

def calculate_eta(flight_list, flight_id):
    f = next((x for x in flight_list if x['flight_id'] == flight_id.strip().upper()), None)
    if not f:
        print(">> Không tìm thấy mã chuyến bay!")
        return
    
    start = datetime.strptime(f['depart_time'], "%Y-%m-%d %H:%M:%S")
    eta = start + timedelta(minutes=f['duration_min'])
    print(f"-> Chuyến bay {f['flight_id']} cất cánh lúc: {f['depart_time']}")
    print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta}")