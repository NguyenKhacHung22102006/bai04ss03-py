employee_count = 0
while employee_count <= 0:
    try:
        user_input = input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ")
        employee_count = int(user_input)
        if employee_count <= 0:
            print(" Số lượng phải là số nguyên lớn hơn 0. Vui lòng nhập lại!")
    except ValueError:
        # Xử lý nếu nhập không phải số
        print("Vui lòng nhập một số nguyên hợp lệ!")
# Input / Output

# Input: chuỗi từ input() → cần chuyển sang số nguyên (int) và loại khoảng trắng
# Output:
# Hợp lệ (> 0) → “Ghi nhận thành công”
# Không hợp lệ → báo lỗi và nhập lại

#  Hai cách làm

# Cách 1: lặp vô hạn rồi thoát khi đúng (while True + break)
# Cách 2: lặp dựa vào điều kiện (while employee_count <= 0)
