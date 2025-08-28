str1 = "srinivasan"
str2 = "sakthivel"


def remove_duplicate_chat(my_string):
    my_string = my_string.lower()
    print("".join(set(my_string)))


def remove_duplicate_chat_using_dict(my_string):
    print("".join(dict.fromkeys(my_string)))


remove_duplicate_chat(str1)
remove_duplicate_chat(str2)

remove_duplicate_chat_using_dict(str1)
remove_duplicate_chat_using_dict(str2)
