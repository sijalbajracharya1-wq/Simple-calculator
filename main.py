a=float(input("Enter a first number"))
operator=input("Enter operator(+,-,*,/)")
b=float(input("Enter a second number"))

if(operator == "+"):
    print(a+b)
elif(operator == "-"):
    print(a-b)
elif(operator == "*"):
    print(a*b)
elif(operator == "/"):
    if(b==0):
        print("You cannot divide by 0")
    else:
        print(a/b)
else:
    print("Invalid operator")