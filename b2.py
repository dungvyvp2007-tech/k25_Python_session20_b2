"""
Câu 1 (IndexError tại r = p[2]): Do "SofM" chỉ có 2 phần tử (chỉ số 0 và 1), chương trình cố truy cập phần tử thứ 3 (chỉ số 2) không tồn tại nên bị sập. "Levi" có đủ 3 phần tử nên chạy bình thường.
Câu 2 (Lỗi tiếp theo với "Optimus"): Chương trình sẽ sập tại dòng tính toán b = ... (int(r) ...). Tên lỗi xuất hiện là ValueError vì hàm int() không thể chuyển đổi chuỗi chữ "N/A" thành số nguyên.
Câu 3 (Tác dụng lệnh print()): Giúp lập trình viên thấy ngay bản ghi dữ liệu cuối cùng hiển thị trên màn hình trước khi sập là của ai ("SofM"), từ đó xác định chính xác vị trí dữ liệu lỗi để xử lý mà không cần đoán mò.

"""
data = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]

def calculate_bonus_rp(matches_played, mmr_raw):
    try:
        mmr = int(mmr_raw)
        return (matches_played * 10) + (mmr * 0.5)
    except (ValueError, TypeError):
        return None

def process_rewards(player_list):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for player in player_list:
        if len(player) < 3:
            print(f"Tuyển thủ {player[0]}: Lỗi thiếu trường MMR")
            continue
            
        name, matches_played, mmr_raw = player
        bonus_rp = calculate_bonus_rp(matches_played, mmr_raw)
        
        if bonus_rp is None:
            print(f"Tuyển thủ {name}: Lỗi định dạng MMR không hợp lệ")
        else:
            print(f"Tuyển thủ {name} nhận được {bonus_rp:.1f} RP")
            
    print("--- HOÀN TẤT ---")

process_rewards(data)