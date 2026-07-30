class Student :

  def __init__(self,name,age,course):
    self.name = name
    self.age = age
    self.course = course

  def display(self):
    print("Name : ", self.name)
    print("Age : ", self.age)
    print("Course : ",self.course)

Student1 = Student("Sona", 23 , "Python")

Student1.display()


    