import demo_main

def func():
    print("Func() in two.py")
print("Top level in two.py")

demo_main.func()

if __name__ == '__main__':
    print("two.py is being run directly")
else:
    print("two.py is imported")