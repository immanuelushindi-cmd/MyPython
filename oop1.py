from unicodedata import name


class Dog:
    def __init__(self,name,breed,hasfur):
        self.name = name
        self.breed = breed
        self.hasfur = hasfur
    def bark(self):
        print(self.name,"Woof!! Woof!!")

    def locomotive(self):
        print("Dog is walking")

dog1 = Dog("JJ","Bulldog",True)
print(dog1.name,dog1.breed,"Has Fur :",dog1.hasfur)
dog1.bark()
print()

dog2 = Dog("Tony","German Shepherd",True)
print(dog2.name,dog2.breed,"Has Fur :",dog2.hasfur)
dog2.bark()
print()

dog3 = Dog("Ann","Siberian Husky",True)
print(dog3.name,dog3.breed,"Has Fur :",dog3.hasfur)
dog3.bark()