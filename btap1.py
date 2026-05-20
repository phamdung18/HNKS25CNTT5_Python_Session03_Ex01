'''biến total_budget được đặt bên trong vòng lặp nên mỗi lần lặp, chương trình lại tạo lại giá trị mới bằng 0, dữ liệu cộng dồn trước đó bị xóa sạch
Vì vậy chương trình không cộng dồn tổng lương mà chỉ giữ giá trị của nhân viên cuối cùng'''
'''lỗi phổ biến khi học vòng lặp khởi tạo biến tích lũy (sum, total, count, average...),nhưng lại đặt bên trong vòng lặp
Nguyên tắc đúng biến dùng để cộng dồn phải được khởi tạo trước vòng lặp trong vòng lặp chỉ cập nhật giá trị'''

print("PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG")
total_budget = 0
for i in range(1, 4):
    print("Đang xử lý nhân viên số", i)
    salary = int(input("Nhập mức lương (VND): "))
    total_budget = total_budget + salary
print("Tổng ngân sách cần chuẩn bị là:", total_budget, "VND")