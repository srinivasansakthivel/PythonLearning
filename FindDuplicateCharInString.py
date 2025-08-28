str1 = "srinivasan"
str2 = "sakthivel"


def find_duplicates(my_string):
    my_dict = {}
    for i in my_string:
        my_dict[i] = my_dict.get(i, 0) + 1
    print(my_dict)


find_duplicates(str1)
