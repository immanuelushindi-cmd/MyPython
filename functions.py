#functions/methods - A block of code used to perform a task
# 1. Standard-library/inbuilt functions - Already exists
y = max(56,67,345,213,5667,4478,8734,5785)
print(y)
x = min(47,45455,756,45,568,488,567,55,345,13,34)
print(x)

#2. User-Defined Functions
def school():
    print("eMobilis")
school() #calling a function

def student(name, age, gender):
    print(name, age, gender)
student( "Immanuel","18","male")
student("Louis", "18", "male")
student("Manuel", "18", "male")

def multiply(x,y):
    print(x*y)
multiply(34,13)
multiply(12,11)
