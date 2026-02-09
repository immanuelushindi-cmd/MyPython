age = 18 #integer
length = 45.6 #Float
greeting = "Hello there" #String
hasFeathers = True #Boolean

#Data structures- Multiple values stored in one variable
#one variable.
fruits = ["Banana","Mango","Pineapple"] # List - Ordered and changeable-different data types
courses=["MIT","Datascience","Cybersecurity"] #Array- similar data types
cars = ("Mercedes", "Ford","Nissan","Toyota","G-Wagon") # Tuple - Ordered and unchangeable
country = {"Zambia", "Canada","India",} #set- Unordered and unchangeable
student = {
    "firstname":"Immanuel",
    "course":"MIT",
    "age":19,
    "nationality":"Kenya",
    "gender":"Male"
    #Dictionary- Ket value pair
}

print(age)
print("The length is",length)
print(fruits)
print(country)
print(student)
print(student["nationality"])
#Typecasting - Converting one datatype to another.
print(float(age))
print(int(length))