"""
PHẦN (1): PHÂN TÍCH LỖI (CODE REVIEW)

1. Giải thích lỗi IndexError: tuple index out of range ở dòng r = p[2]:
   - Đối với "Levi", dữ liệu đầu vào là một Tuple có đầy đủ 3 phần tử: ("Levi", 120, 2500).
     Do đó, p[0] lấy tên, p[1] lấy số trận, và p[2] lấy điểm MMR hoàn toàn hợp lệ.
   - Đến lượt "SofM", dữ liệu trả về từ API bị khuyết mất trường MMR: ("SofM", 150). 
     Tuple này chỉ có độ dài là 2 (chỉ có index 0 và 1). Khi cố tình truy cập vào 
     phần tử ở chỉ mục p[2], Python không tìm thấy dữ liệu nên ném ra ngoại lệ 
     IndexError và làm dừng toàn bộ hệ thống.

2. Nếu sửa SofM chạy tiếp, đến "Optimus" chương trình sẽ sập ở dòng nào? Lỗi gì?
   - Chương trình sẽ sập ở dòng tính toán tiền thưởng: b = (m * 10) + (int(r) * 0.5)
   - Tên ngoại lệ (Exception) in ra trên Console sẽ là: ValueError.
   - Nguyên nhân: Điểm MMR của Optimus đang để là chuỗi ký tự "N/A". Hàm int("N/A") 
     không thể ép kiểu một chuỗi chữ không phải định dạng số về số nguyên được.

3. Kỹ năng Debug bằng lệnh print("Đang xử lý:", p):
   - Việc chèn lệnh print() ngay đầu vòng lặp sẽ giúp lập trình viên theo dõi được 
     tiến độ chạy thực tế của chương trình theo thời gian thực (Real-time).
   - Khi chương trình bị sập, bản ghi cuối cùng được in ra trên màn hình Console chính 
     là đối tượng dữ liệu "bẩn" đang gây lỗi (trong trường hợp này màn hình sẽ dừng ngay 
     sau dòng "Đang xử lý: ('SofM', 150)"). Qua đó cô lập vùng lỗi nhanh chóng mà 
     không cần mò mẫm thủ công.

4. Đánh giá cách đặt tên biến và đề xuất chuẩn Clean Code:
   - Các tên biến cũ (ds, p, t, m, r, b) vi phạm nghiêm trọng quy tắc Clean Code vì 
     quá ngắn, mang tính viết tắt đại khái, khiến người đọc sau không hiểu ý nghĩa code.
   - Đề xuất đổi tên (Self-documenting code):
     + ds -> player_records (Danh sách hồ sơ tuyển thủ)
     + p  -> record         (Hồ sơ của từng tuyển thủ)
     + t  -> name           (Tên tuyển thủ)
     + m  -> matches        (Số trận đã chơi)
     + r  -> mmr            (Điểm xếp hạng MMR)
     + b  -> bonus          (Số điểm thưởng RP)
"""

player_records = [
    ("Levi", 120, 2500),      
    ("SofM", 150),            
    ("Optimus", 100, "N/A"), 
    ("Chovy", 140, 2900)      
]


def calculate_bonus(matches: int, mmr: str) -> float:
    """
    Hàm Modular chuyên biệt thực hiện logic tính toán tiền thưởng.
    Ép kiểu dữ liệu và áp dụng công thức nghiệp vụ của ban quản lý.
    """
    int_mmr = int(mmr)  
    return (matches * 10) + (int_mmr * 0.5)


def process_bonus_system(records_list):
    """Hàm duyệt danh sách hồ sơ tuyển thủ, thực hiện bẫy lỗi và in kết quả."""
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in records_list:
        try:
            name = record[0]
            matches = record[1]
            mmr = record[2]  
            
            bonus = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {name} nhận được {bonus:.1f} RP")
            
        except IndexError:
            player_name = record[0] if len(record) > 0 else "Ẩn danh"
            print(f"[{player_name}]: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue  
            
        except ValueError:
            print(f"[{record[0]}]: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue 

def main():
    """Hàm main điều phối, chứa toàn bộ menu tương tác sử dụng cấu trúc match-case."""
    while True:
        print("\n========================================")
        print("    RIKKEI ESPORTS - BONUS SYSTEM")
        print("========================================")
        print("1. Tính toán và in bảng thưởng RP cuối mùa")
        print("2. Thoát hệ thống")
        print("----------------------------------------")
        
        choice = input("Vui lòng nhập lựa chọn (1-2): ").strip()
        
        match choice:
            case "1":
                process_bonus_system(player_records)
            case "2":
                print("\nĐã đóng hệ thống trao thưởng Rikkei Esports. Tạm biệt!")
                break
            case _:
                print("\nLựa chọn không hợp lệ! Vui lòng thao tác lại từ 1 đến 2.")

if __name__ == "__main__":
    main()