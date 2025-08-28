def square(num):
    return num**2


mylist = [1, 2, 3, 4, 5]
for item in map(square, mylist):
    print(item)

print(list(map(square, mylist)))

def check_even(num):
    return num%2 == 0

for item1 in filter(check_even, mylist):
    print(item1)

my_lamda = lambda num: num**2
print(my_lamda(5))

print(list(map(lambda num: num**2, [1,25, 10, 35, 45])))


name = 'srini'
def greet(name='john'):
    # name = 'john'
    def hello():
        print("Hello " + name)
    hello()
greet(name)