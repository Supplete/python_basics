#define a class blueprint of an object
class Student:

    #defining a constructor method that initializes
    def __init__(self,name,score):
      self.name=name
      self.score=score

    #defining a method
    def display(self):
       print(f"Name:{self.name} Score:{self.score}")
#check if student passed
    def check_pass(self):
       return self.score>=50
    

    #Create objects
s1=Student("Trizah",89)
s2=Student("Trina",90)

#use methods
s1.display()
print(f"passed status:{s1.check_pass()}")

