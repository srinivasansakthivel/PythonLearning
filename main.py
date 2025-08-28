import os

# string1 = "Name"
# string2 = "Srini"
#
# list1 = string2.split("i")
# print(list1)
#
# print(" The {2} {1} {0}".format('fox', 'brown', 'quick'))
# print("The {q} {f} {h}".format(f='fox',q='quick',h='hen'))
# result = 100/777
# print("The result was {r:1.8f}".format(r=result))
# name = 'Srini'
# print(f'My name is {name}')
# print('I am going to %s here' %'inject')
#
# print('I once caught a fish %s' %'this \t big')
# print('I once caught a fish %r' %'this \t big')
# print('I got %d marks' %3.4)
# print('Floating decimla digits %5.2f' %13.455)
#
#
# list1 = ['srini', 5.8, 7299192099]
# list2 = ['vasan', 'who are you', 78]
# print(list1 + list2)
#
# list3 =[1,55,3,9,2]
# print(sorted(list3))
# list3.append(33)
# print(list3)
# list3.pop()
# print(list3)
# print(list3.sort())
# list3.reverse()
# print(list3)
#
#
# my_dic = {'key1': 'value1', 'key2': 'value2', 'key3': 78, 'key4': {'k1': 'v1', 'k2': 'v2'}}
# print(my_dic['key1'])
# print(my_dic['key4']['k1'])
# print(my_dic.get('key3'))
# print(my_dic.pop('key2'))
# print(my_dic)
# my_dic.update({"key3":98})
# print(my_dic)
# my_dic2 = my_dic.copy()
# print(my_dic2)
# del my_dic['key3']
# print(my_dic)
# # my_dic.clear()
# # print(my_dic)
# print(my_dic.keys())
# print(my_dic.values())
# print(my_dic.items())
#
# t = ('a','a', 1, 3, 5, 6.5)
# set_t = set(t)
# print(set_t)
# print(t.count('a'))
# print(t[1])
#
# my_set = set()
# my_set.add(1)
# my_set.add(2)
#
# print(my_set)
#
# print(type(False))

#Method 1 to read the content in the file
# myfile = open("/Users/srinivasansakthivel/Desktop/SampleText.txt")
# print(myfile.read())
# myfile.seek(0)
# print(myfile.readlines())
# myfile.seek(0)
# print(myfile.readline())
# myfile.close()

#Method 2 to read the content in the file
# with open("/Users/srinivasansakthivel/Desktop/SampleText.txt") as myfile_new:
#     contents = myfile_new.read()
#     print(contents)
#
# with open("/Users/srinivasansakthivel/Desktop/SampleText.txt", mode='w') as f:
#     f.write("This is a new line\n")
#     # print(f.read())

# os.remove("/Users/srinivasansakthivel/Desktop/SampleText.txt")


# print(2.0==2)
# print(2.0!=2)
#
# print(2==2 and 3!=1)
# print(not 3!=1)

print(list(range(0,11,2)))


my_word = "name"
for index,letter in enumerate(my_word):
    print(index)
    print(letter)

my_list5 = [1, 2, 3, 4]
my_list6 = ['a', 'b', 'c','d', 'e']
# for item in zip(my_list5,my_list6):
#     print(item)

my_list7 = list(zip(my_list5,my_list6))
print(my_list7)

d = {'mykey': 345}
print(345 in d.values())
print('mykey' in d.keys())

print(min(my_list5))
print(max(my_list5))

user_input = input("What is your name: Please Type here\n")
print("Your Name is: " + user_input)
print(int(user_input))