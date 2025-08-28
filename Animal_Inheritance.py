class Animal():
    def __init__(self):
        print("Animal Created")

    def who_am_i(self):
        print("I am an animal")

    def eat(self):
        print("I am eating")


class Dog(Animal):
    def __init__(self):
        print("Dog Created")
        Animal.__init__(self)

    def eat(self):
        print("i am a dog and i am eating")

    def bark(self):
        print("woof!")


my_dog = Dog()
my_dog.eat()
my_dog.who_am_i()