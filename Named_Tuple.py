from collections import namedtuple

Dog = namedtuple('Dog', ['age', 'breed'])
sammy = Dog(age=5, breed = 'Huskey')
print(sammy.age)