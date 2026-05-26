# 1. Phân tích Input / Output:
# - Input: Nhập liệu tuần tự 3 lần từ bàn phím cho 3 nhân viên, mỗi lần gồm 3 biến chuỗi (String):
#   + raw_employee_id: Mã nhân viên (Ví dụ: NV001)
#   + raw_full_name: Họ và tên nhân viên
#   + raw_department: Phòng ban công tác (Ví dụ: IT)
# - Output: 
#   + Nếu dữ liệu hợp lệ: In "Phiếu Hồ sơ Điện tử" được định dạng đẹp mắt của nhân viên đó, sau đó tiếp tục vòng lặp.
#   + Nếu dính bẫy dữ liệu (Mã hoặc Tên trống/chỉ chứa khoảng trắng): Lập tức hiển thị cảnh báo lỗi, bỏ qua việc in phiếu của người này và chuyển ngay sang lượt nhập tiếp theo.

# 2. Đề xuất giải pháp xử lý logic:
# - Sử dụng vòng lặp "for i in range(1, 4):" để cố định số lượng xử lý chính xác là 3 nhân viên.
# - Sử dụng phương thức ".strip()" để làm sạch dữ liệu đầu vào (loại bỏ toàn bộ khoảng trắng thừa ở hai đầu chuỗi). Nếu chuỗi sau khi xử lý bằng ".strip()" trở thành rỗng (""), chứng tỏ người dùng đã bỏ trống hoặc chỉ nhập toàn khoảng trắng (dữ liệu rác).
# - Sử dụng toán tử logic "or" để kiểm tra bẫy dữ liệu: Nếu (Mã nhân viên rỗng) HOẶC (Họ tên rỗng) thì kích hoạt nhánh báo lỗi.
# - Sử dụng từ khóa "continue" để điều hướng luồng chạy: Khi phát hiện lỗi dữ liệu, "continue" sẽ ngắt lượt lặp hiện tại ngay lập tức để nhảy sang lượt lặp của nhân viên tiếp theo, bảo vệ hệ thống không bị in ra phiếu hồ sơ rác.

# 3. Thiết kế thuật toán (Pseudocode):
# LẶP i TỪ 1 ĐẾN 3:
#     IN "Bắt đầu nhập liệu cho nhân viên số i"
#     NHẬP raw_employee_id, raw_full_name, raw_department từ bàn phím
    
#     employee_id = Xóa_khoảng_trắng(raw_employee_id)
#     full_name = Xóa_khoảng_trắng(raw_full_name)
#     department = Xóa_khoảng_trắng(raw_department)
    
#     NẾU (employee_id == "") HOẶC (full_name == "") THÌ
#         IN "LỖI: Mã nhân viên hoặc Họ tên không được để trống hoặc chứa toàn khoảng trắng!"
#         CONTINUE (Chuyển thẳng sang lượt lặp i tiếp theo)
#     HẾT NẾU
    
#     IN "PHIẾU HỒ SƠ NHÂN SỰ ĐIỆN TỬ" kèm theo thông tin đã chuẩn hóa
# HẾT LẶP
# IN "Hoàn thành thủ tục onboarding cho 3 nhân sự mới!"

# code

print("=== HỆ THỐNG KIOSK NHẬP LIỆU NHÂN SỰ SỐ ===")

# Vòng lặp chạy đúng 3 lần tương ứng với 3 nhân sự mới cần onboarding
for i in range(1, 4):
    print("\n" + "="*50)
    print(" LƯỢT NHẬP LIỆU CHO NHÂN VIÊN SỐ {}".format(i))
    print("="*50)
    
    # Tiếp nhận dữ liệu thô từ bộ phận HR
    raw_employee_id = input("Nhập mã nhân viên: ")
    raw_full_name = input("Nhập họ và tên nhân viên: ")
    raw_department = input("Nhập phòng ban công tác: ")
    
    # Tiền xử lý dữ liệu: Loại bỏ khoảng trắng ở hai đầu để chống bẫy dữ liệu rác
    employee_id = raw_employee_id.strip()
    full_name = raw_full_name.strip()
    department = raw_department.strip()
    
    # XỬ LÝ EDGE CASES (BẪY DỮ LIỆU): Kiểm tra trường bắt buộc bị bỏ trống hoặc chứa toàn khoảng trắng
    if employee_id == "" or full_name == "":
        print("\n[CẢNH BÁO ĐỎ]: LỖI ĐẦU VÀO!")
        print("Mã nhân viên hoặc Họ tên không được để trống hoặc chứa toàn khoảng trắng.")
        print("Hệ thống hủy in phiếu cho nhân sự này. Vui lòng kiểm tra lại!")
        continue  # Bỏ qua khối lệnh in phiếu bên dưới, nhảy sang lượt tiếp theo
        
    # IN PHIẾU HỒ SƠ ĐIỆN TỬ: Chỉ thực thi khi dữ liệu vượt qua tầng kiểm tra lỗi thành công
    print("\n------------------------------------------")
    print("       PHIẾU HỒ SƠ NHÂN SỰ ĐIỆN TỬ        ")
    print("------------------------------------------")
    print(" * Mã nhân viên : {}".format(employee_id))
    print(" * Họ và tên    : {}".format(full_name))
    print(" * Phòng ban    : {}".format(department if department != "" else "Chưa phân bổ"))
    print("------------------------------------------")
    print("=> Hệ thống: Lưu hồ sơ và cấp tài khoản nội bộ thành công.")

print("\n" + "="*50)
print(" HỆ THỐNG: ĐÃ HOÀN THÀNH QUÁ TRÌNH DUYỆT 3 NHÂN SỰ MỚI! ")
print("="*50)