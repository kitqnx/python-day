def armstrong_number(num):
    str_num = str(num)
    num_digits = len(str_num)
    
    armstrong_sum = sum(int(digit) ** num_digits for digit in str_num)
    
    return armstrong_sum == num
print(armstrong_number(153))  # True
print(armstrong_number(9474))  # True
print(armstrong_number(123)) # False
