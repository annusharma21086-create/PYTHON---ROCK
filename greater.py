a = int(input("enter 1st:"))
b = int(input("enter 2nd:"))
c = int(input("enter 3rd:"))

if((a>b)and(a>c)):
    print("a is greater than both b and c")
elif((b>c) and (b>a)):
    print("b is greater")
else:
    print("c is greater")        