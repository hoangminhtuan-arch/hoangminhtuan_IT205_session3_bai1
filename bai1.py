print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")

# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1, 4):

    # Khởi tạo chiếc hộp đựng tổng tiền
    total_budget = 0

    print("Đang xử lý nhân viên số", employee_number)
    # Nhập mức lương
    salary = int(input(" Nhập mức lương (VNĐ): "))

    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print("=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")

# Do khoi tao bien total_budget trong vong lap for gay nen khi chay qua moi vong lap thi total_budget tu dong reset lai ve 0

# Fix code

print("--- Sau khi Fix ---")

print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")

total_budget = 0
for employee_number in range(1, 4):

    print("Đang xử lý nhân viên số", employee_number)
    
    salary = int(input(" Nhập mức lương (VNĐ): "))

    total_budget = total_budget + salary

print("=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")