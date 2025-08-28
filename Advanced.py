def find_missing_elements(my_list):
    compare_list = [1,2,3,4,5,6,7,8,9]
    for i in my_list:
        if i in compare_list:
            compare_list.remove(i)
    return compare_list


# my_list = [1,2,4,5,6,8,9]
my_list = [1,2,3,4,5,6,9]
missing_elements = find_missing_elements(my_list)
print(missing_elements)