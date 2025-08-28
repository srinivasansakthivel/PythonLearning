# def hello():
#     return 'Hello!'
#
# print(hello())
# new_fun = hello
# print(new_fun())


def hello():
    return 'Hi Srini'


def other(some_def_fun):
    print("Other code")
    print(some_def_fun())
    print('other code 2')

other(hello)