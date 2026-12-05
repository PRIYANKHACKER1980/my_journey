# WAP to check if a number is a multiple of 7 or not

num = int(input("enter the number:"))
check = num%7
if(check == 0):
    print("multiple")
else:
    print("no multiple")