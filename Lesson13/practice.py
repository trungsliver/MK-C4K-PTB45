# Bài 1 (lesson 10):
n = int(input('Nhập số lượng bài kiểm tra: '))
    
scores = []
if n <= 0:
    print('Số lượng bài kiểm tra phải lớn hơn 0.')
else:
    # Nhập điểm cho bài kiểm tra
    for i in range(n):
        score = float(input(f'Nhập điểm cho bài kiểm tra {i + 1}: '))
        # Thêm điểm vừa nhập vào danh sách
        scores.append(score)
    # Hiển thị danh sách điểm
    print('Danh sách điểm:', scores)

# Sắp xếp điểm tăng dần
scores.sort()
print('Danh sách sau sắp xếp:', scores)

# Xóa điểm nhỏ nhất
for item in scores:
    if item == min(scores):
        scores.remove(item)
print('Danh sách sau khi xóa:', scores)

# Đếm số lượng điểm >= 8
count = 0
for item in scores:
    if item >= 8:
        count += 1
print('Số lượng điểm >= 8:', count)

# Bài 1 (lesson 11):
s = input('Nhập chuỗi có định dạng dd/mm/yyyy: ')
arr = s.split('/')
print('Ngày:', arr[0])
print('Tháng:', arr[1])
print('Năm:', arr[2])

# Bài 2 (lesson 11):
s = input('Nhập dánh ách điểm: ')
arr = s.split()
# Chuyển điểm thành số thực
scores = [float(item) for item in arr]
print('Danh sách điểm:', scores)
# Tính số lượng điểm 10
count = 0
for item in scores:
    if item == 10:
        count += 1
if count == 0:
    print('Không có điểm 10 nào')
else: 
    print('Số lượng điểm 10:', count)

# bài 1 (lesson 12):
def print_characters(s):
    str = ""
    for char in s:
        str += char
        print(str)
print_characters("MindX")

# Bài 2 (lesson 12):
def calculate_average(arr:list):
    # Tính tổng điểm
    total = 0
    for score in arr:
        total += score
    # Cộng thêm phần tử cuối cùng
    total += arr[-1]
    # Số lượng phần tử
    count = len(arr) + 1
    return round(total / count, 2)

scores = [9, 6, 10, 7]
print('Điểm trung bính:', calculate_average(scores))