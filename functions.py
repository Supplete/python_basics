def myfunction():
    print("This is my function")
myfunction()
myfunction()
myfunction()

#function with parameter
def student(name,age,gender):
    print(f"student name is {name}")
    print(f"student age is {age}")
    print(f"Student gender is {gender}")
student(name="Trizah" ,age=21,gender="female")
student(name="zErick", age=24,gender="male")
student("Moses",20,"male")
#function with return values
def add_numbers(a,b):
    return a+b
result=add_numbers(a=3,b=3)
print(result)