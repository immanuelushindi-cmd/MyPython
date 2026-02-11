#Polymorphism is many forms a method can have.
class Rectangle:
     def draw(self):
         print("Drawing a Rectangle")

class Rhombus:
     def draw(self):
         print("Drawing Rhombus")

class Parallelogram:
     def draw(self):
         print("Drawing Parallelogram")

r= Rectangle()
r.draw()

rh = Rhombus()
rh.draw()

p = Parallelogram()
p.draw()
