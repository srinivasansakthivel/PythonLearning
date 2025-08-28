my_string = 'Srinivasan'
my_list = []
for letter in my_string:
    my_list.append(letter)
print(my_list)

my_list2 = [letter for letter in my_string]
print(my_list2)


num = [1, 2, 3, 2, 5]
my_list3 = [i**2 for i in num]
print(my_list3)

my_list4 = [i**2 for i in range(0,11) if i % 2 == 0]
print(my_list4)

my_list5 = [j if j % 2 == 0 else 'ODD' for j in range(0, 30)]
print(my_list5)

my_list6 = [i*j for i in range(0,11) for j in range(1,12)]
print(my_list6)

my_list7 = num.copy()
my_list7.append(2)
print(my_list7)
# my_list7.clear()
# print(my_list7)
print(my_list7.count(2))
print(my_list7)
# print(my_list7.extend(my_list5))
# print(my_list7)
my_list7.remove(1)
print(my_list7)
my_list7.pop(0)
print(my_list7)

str_list = ['a', 'b', 'c']
print(''.join(str_list))




