def create_cubes(n):
    for x in range(n):
        yield x**3

print(list(create_cubes(10)))



def remove_odd(nums):
    for num in range(nums):
        if (num%2 == 0):
            yield num

print(list(remove_odd(20)))
g= remove_odd(10)
print(next(g))
print(next(g))
print(next(g))
print(next(g))
print(next(g))


my_list = [1,2,3,4,5,6,7,8,9,10]
gen_comp = [item for item in my_list if item>3]
print(gen_comp)
