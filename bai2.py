# code ban đầu

# PEINT("- PHẦN MỀM TỈNH TỔNG QUỸ LƯƠNG ")
# # Vòng lặp chạy 3 lần để nhập Lương cho 3 nhân viên for employee_number in range(1, 4):
# # Khởi tạo chiếc hộp dựng tổng tiên
# total budget - 8
# print("Đang xử lý nhân viên số", employee number)
# # Nhập mức lương
# salary (input(" Nhập mức lương (VND): "))
# # Thực hiện thao tác cộng dồn tiền vào chiếc hộp total budget total budget salary
# # Sau khi nhập xong cả 3 người, in tống tiền ra màn hình
# print(" KẾT QUẢ: TỔNG NGÂN SÁCH CÂN CHUẨN BỊ LÀ:", total budget, "VND")


'''
phân tích lỗi

biến total_budget không cộng dồn được vì nó bị gán lại giá trị ở mỗi vòng lặp.

thay vì:

total_budget = total_budget + salary

code lại dùng:

total_budget = salary

=> giá trị cũ bị ghi đè.

lỗi logic kinh điển khi dùng vòng lặp: dùng phép gán thay cho phép cộng dồn.
'''


#Sửa lỗi

print("- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG -")
total_budget = 0
for employee_number in range(1, 4):

    print("Đang xử lý nhân viên số", employee_number)

    salary = int(input("Nhập mức lương (VND): "))

    total_budget = total_budget + salary

print("KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:",
      total_budget, "VND")