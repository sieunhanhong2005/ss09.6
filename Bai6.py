#Input:

#Lựa chọn chức năng từ menu chính: Chuỗi ký tự (str).

#Output:

#Bảng báo cáo doanh thu căn lề ngay ngắn, hiển thị trạng thái "Đạt" / "Không Đạt" và tổng doanh thu.

#Tên chi nhánh và số doanh thu của cơ sở Cao nhất / Thấp nhất.

#Cấu trúc danh sách failed_branches chứa tên các chi nhánh không đạt chỉ tiêu.

#Các câu thông báo trạng thái, thông báo lỗi hệ thống bằng tiếng Việt.

#2. Đề xuất giải pháp
#Liên kết dữ liệu: Do dữ liệu đầu vào là 3 danh sách song song, ta sử dụng hàm range(len(branch_names)) hoặc hàm zip() để duyệt đồng thời các phần tử tại cùng một chỉ số chỉ định (index).

#Hiển thị định dạng bảng (Chức năng 1): Sử dụng kỹ thuật định dạng chuỗi (f-string) với đặc tả độ rộng cố định (ví dụ: {:<25}) để căn lề trái đều nhau cho các cột dữ liệu.

#Truy vết Cao nhất / Thấp nhất (Chức năng 2): Dùng hàm max(daily_revenues) và min(daily_revenues). Sau đó dùng phương thức .index(value) trên danh sách doanh thu để lấy ra chỉ số vị trí, từ đó truy xuất sang danh sách tên tương ứng.

#Lọc dữ liệu (Chức năng 3): Duyệt danh sách, kiểm tra điều kiện target_achieved[i] == False. Nếu thỏa mãn, gọi failed_branches.append(branch_names[i]).

#Bẫy dữ liệu Menu (Edge Case): Dùng cấu trúc if-elif-else để bọc các lựa chọn hợp lệ từ '1' đến '4'. Mọi ký tự lạ hoặc số nằm ngoài vùng này sẽ rơi vào nhánh else để thông báo lỗi và lặp lại vòng điều khiển.

branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")
    
    user_choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if user_choice == "1":
        print(f"\n{'-'*65}")
        print(f"{'STT':<5}{'Tên Chi Nhánh':<25}{'Doanh Thu (VNĐ)':<20}{'Trạng Thái':<15}")
        print(f"{'-'*65}")
        
        for i in range(len(branch_names)):
            status = "Đạt" if target_achieved[i] else "Không Đạt"
            print(f"{i+1:<5}{branch_names[i]:<25}{daily_revenues[i]:<20,}{status:<15}")
            
        print(f"{'-'*65}")
        print(f"Tổng doanh thu toàn hệ thống: {sum(daily_revenues):,} VNĐ")
        print(f"{'-'*65}")
        
    elif user_choice == "2":
        max_revenue = max(daily_revenues)
        min_revenue = min(daily_revenues)
        
        max_index = daily_revenues.index(max_revenue)
        min_index = daily_revenues.index(min_revenue)
        
        print("\n===== THỐNG KÊ DOANH THU KỶ LỤC =====")
        print(f"-> Cao nhất: {branch_names[max_index]} với {max_revenue:,} VNĐ")
        print(f"-> Thấp nhất: {branch_names[min_index]} với {min_revenue:,} VNĐ")
        
    elif user_choice == "3":
        failed_branches = []
        
        for i in range(len(branch_names)):
            if not target_achieved[i]:
                failed_branches.append(branch_names[i])
                
        print("\n===== DANH SÁCH CƠ SỞ CHƯA ĐẠT CHỈ TIÊU =====")
        print("failed_branches =", failed_branches)
        
    elif user_choice == "4":
        print("\nHệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break
        
    else:
        print("\n[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")