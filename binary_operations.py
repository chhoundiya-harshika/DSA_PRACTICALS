#find if a number is even or odd with using binary operator
num=9
if num & 1 == 0:
    print(f"{num} is Even")
else:
    print(f"{num} is Odd")
    
#2.
num=6
num1=6
if num ^ num1 == 0:
    print(f"{num} is Even")
else:
    print(f"{num} is Odd")