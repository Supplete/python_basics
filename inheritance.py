class Person:
    def __init__(self,name):
        self.name=name

    def greet(self):
        print(f"Hello my name is {self.name}")
class Teacher(Person): #inherits from person class
    def __init__(self, name,subject):
        super().__init__(name)  #tells you to inherit the name from person
        self.subject=subject

    def teach(self):
        print(f"{self.name} is teaching {self.subject}")


class Student(Person):
    def __init__(self, name ,grade):
        super().__init__(name)
        self.grade=grade

    def study(self):
        print(f"{self.name} is studying {self.grade}")

t1=Teacher("Erick","Python")
t1.teach()