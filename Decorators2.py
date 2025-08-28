def function1():
    print("I want to be decorated")

def new_function1(dec_fun):
    def wrap_new_code():
        print("New code")
        dec_fun()
        print("Extra code")
    return wrap_new_code()


new_function1(function1)

@new_function1
def function2():
    print(' I am inside function 2')


