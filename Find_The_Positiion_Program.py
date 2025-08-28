from random import shuffle

mylist = ['', '0', '']


def shuffle_list(mylist):
    shuffle(mylist)
    return mylist


def user_guess():
    guess1 = ''
    while guess1 not in ['0', '1', '2']:
        guess1 = input("Pick a position of the number 'O' - Enter 0,1,2 : ")
    return int(guess1)


def check_guess():
    if mylist[guess] == '0':
        print("Correct guess")
        print(mylist)

    else:
        print("Wrong guess")
        print(mylist)


shuffled_list = shuffle_list(mylist)
guess = user_guess()
check_guess()
