from collections import Counter

my_list = ['a', 'a', 1, 2, 3, 4, 1, 2]
my_dict = (Counter(my_list))
print(my_dict['a'])


sentence = "How are you doing today?"
print(Counter(sentence.split()))