#Parent class/super class/Base class
class Animal:
    isMammal = True

    def speak(self):
        print("Animal is speaking")

 #Child class/sub class/derived class
class Cat(Animal):
    def meow(self):
        print("Cat is meowing")
    def Climb(self):
        print("Cat is climbing a tree")

class Donkey(Animal):
    hasTail = True
    def move(self):
        print("Donkey is moving")

a = Animal()

c = Cat()

d = Donkey()
