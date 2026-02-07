a=int(input("enter number"))
b=int(input("enter a vallu"))
print("+")
print("-")
print("*")
print("%")
num=input("+,-,*,%")
if num == "+":
    print(a+b)
elif num=="-":
    print(a-b)
elif num =="*":
    print(a*b)
elif num=="/":
    print(a/b)
else:
    print("div zero")
