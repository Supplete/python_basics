#if statement
num=int(input("Enter an number"))
if num%2==0:
 print(f'{num} is even number')
else:
 print(f'{num}number is odd')
#if else if
marks=int(input("Enter your marks"))
if marks >=80 and marks <=100:
 print(f"{marks} is an A")
elif marks>=50 and marks <=79:
 print(f"{marks} is a B")
else:
 print(f"{marks} is F")
