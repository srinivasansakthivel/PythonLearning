def reverse_the_numbers(num):
    rev_num = 0
    while (num > 0):
        rev_num = rev_num * 10 + num % 10
        num = num // 10
    return rev_num


user_input = int(input("Enter an integer: "))
reversed_input = reverse_the_numbers(user_input)
print(reversed_input)
