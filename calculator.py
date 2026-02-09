x = float(input("Enter first number"))
operator = input("Enter operator")
y = float(input("Enter second number"))

if operator == "+":
    print(x+y)
elif operator == "-":
    print(x-y)
elif operator == "*":
    print(x*y)
elif operator == "/":
    print(x/y)
else:
    print("Enter a valid operator")