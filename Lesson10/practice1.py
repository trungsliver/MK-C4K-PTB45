# Bài 1: Kiểm tra chẵn lẻ
    # Tên hàm: check_even
    # Parameter: n (int)
    # return: True nếu n là số chẵn, False nếu n là số lẻ
def check_even(n:int):
    if n % 2 == 0:
        return True
    else:
        return False
print('5 là số chẵn:', check_even(5))
print('10 là số chẵn:', check_even(10))
