# Lesson7 bài 1: Dãy số lớn nhất có tổng lớn hơn n
# try:
#     n = int(input('Nhập n: '))
#     if n <= 0:
#         print('Không có dãy số đáp ứng điều kiện.')
#     else:
#         sum = 0
#         for i in range(1, n+2):
#             sum += i
#             print(i, end = ' ')
#             if sum > n: 
#                 break
# except:
#     print('Nhập sai n')

try:
    n = int(input('Nhập n: '))
    if n <= 0:
        print('Không có dãy số đáp ứng điều kiện.')
    else:
        sum = 0
        i = 1
        while sum <= n:
            print(i, end = ' ')
            sum += i
            i += 1
except:
    print('Nhập sai n')