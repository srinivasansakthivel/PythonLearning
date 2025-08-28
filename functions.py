def method1():
    print("Method 1 function")


def method2(name='srini'):
    print("Method 1 function " + name)


def method3(num1, num2):
    return num1 + num2


method1()
method2(name='balaji')
print(method3(num1=5, num2=6))


# num_list = [1, 4, 6, 8, 10]
def check_even_list(num_list):
    for i in num_list:
        if i % 2 == 0:
            return True
        else:
            pass


print(check_even_list([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))


# work_hours = [('srini', 1000), ('balaji', 200), ('deva', 400), ('praba', 600)]
# def employee_check(work_hours):
#     current_max = 0
#     employee_of_month = ''
#     for employee,time in work_hours:
#         if time > current_max:
#             employee_of_month = employee
#             current_max =  time
#         else:
#             pass
#     return employee_of_month
#
#
# print(employee_check(work_hours))


def my_func(*args):
    print(args)
my_func(10,20,30,40)