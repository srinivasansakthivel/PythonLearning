class Animal():
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError("Subclass should implemented this")
        # print("Animal is speaking")

class Dog(Animal):
    def __init__(self, name):
        Animal.__init__(self, name)
        self.name = name
        print("Inside dog")

    def speak(self):
        return self.name + " " + "Says woof!"


new_dog = Dog(name="Julie")
print(new_dog.speak())
new_animal = Animal(name='Shah')
new_animal.speak()


