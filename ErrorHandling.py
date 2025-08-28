# try:
#     result = 10 + 'po'
# except:
#     print("Add didn't go well")
# else:
#     print("Add went well!")
#     print(result)
# finally:
#     print("I always run")

def get_an_interger():
    while True:
        try:
            user_input = int(input("Enter a integer Value"))
        except:
            print("Enter a integer value")
            continue
        else:
            print('Yes updated')
            break

# get_an_interger()


max_val = 20
def get_an_int_value():
    while True:
        try:
            result = int(input("Enter an integer value less than 20: "))
            
        except ValueError:
            print("Enter an integer value between 1 to 20")
            continue
        else:
            if result < 1 or result > 20:
                continue
            else:
                return result


# print(get_an_int_value())


new_result = 10
new_array = [1, 2, 3]
print(new_result in new_array)
print(range(1,10))