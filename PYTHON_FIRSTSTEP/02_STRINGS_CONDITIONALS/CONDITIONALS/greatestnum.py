# wap program to find the greatest of 3 numbers entered by user

a =int(input("enter number 1: "))
b =int(input("enter number 2: "))
c =int(input("enter number 3: "))

# if(a >= b):
#     if(a>=c):
#         print(a)
#     else:
#         print(c)
# elif(b>=c):
#     print(b)
# else:
#     print(c)

if(a>b and a>c):
    print(a)
elif(b>c):
    print(b)
else:
    print(c)