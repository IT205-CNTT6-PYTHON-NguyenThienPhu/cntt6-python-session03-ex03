# phần 1: phân tích và thiết kế giải pháp
# input: mã nhân viên, họ và tên, phòng ban 
# output: in ra phiếu hồ sơ điện tử hoặc in ra câu cảnh báo lỗi.
# đề xuất giải pháp thay vì gộp chung lỗi, ta xét từng trường hợp một. sai ở đâu báo lỗi ở đó cho dễ hiểu.

for i in range(1, 4):
    print("\n--- Nhập thông tin nhân sự thứ", i, "---")
    employee_id = input("Nhập mã nhân viên: ")
    full_name = input("Nhập họ và tên: ")
    department = input("Nhập phòng ban: ")
    if employee_id.strip() == "":
        print("Mã nhân viên đang bị trống! Hủy bỏ tạo hồ sơ.")
    elif full_name.strip() == "":
        print("Họ và tên đang bị trống! Hủy bỏ tạo hồ sơ.")
    else:
        print("\n========================================")
        print("          PHIẾU HỒ SƠ ĐIỆN TỬ")
        print("========================================")
        print("Mã nhân viên :", employee_id)
        print("Họ và tên    :", full_name)
        print("Phòng ban    :", department)
        print("========================================")
print("Đã hoàn thành chương trình kiosk nhập liệu")