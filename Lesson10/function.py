# Function - Hàm / Chương trình con
    # Khái niệm: tập hợp câu lệnh để thực hiện 1 nhiệm vụ cụ thể
    # Ý nghĩa: có thể tái sử dụng (sử dụng lại nhiều lần)

# Cấu trúc cơ bản:
def introduce():
    print('Xin chào, tôi tên là Đức Trung')
    print('Tôi sinh năm 1996')
    print('Tôi đang làm việc tại MindX Technology School.')

# Sử dụng hàm
introduce()  

# Parameter - Tham số đầu vào
def introduce_2(name:str, age:int, school:str):
    print(f'Xin chào, tôi tên là {name}')
    print(f'Tôi đang {age} tuổi')
    print(f'Tôi đang học tại {school}.')
introduce_2('Đức Trung', 28, 'MindX Technology School')

# return - Giá trị trả về
    # Lưu ý: 
        # Hàm có return sẽ được sử dụng như 1 biến
        # Khi gặp return, hàm sẽ dừng lại (giống câu lệnh break trong vòng lặp)
def sum_to_n(n:int):
    total = 0
    for i in range(1, n+1):
        total += i
    return total
print('Hàm tính tổng:', sum_to_n(5))
