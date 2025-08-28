import timeit


def func_one(n):
    return [str(num) for num in range(n)]


def func_two(n):
    return list(map(str, range(n)))



import time

start_time = time.time()
func_one(100000)
end_time = time.time()
print(end_time-start_time)


start_time = time.time()
func_two(100000)
end_time = time.time()
print(end_time-start_time)



stmt = 'func_one(10)'
print(timeit.timeit(stmt,setup="def func_one(n): return [str(num) for num in range(n)]", number=100000))



