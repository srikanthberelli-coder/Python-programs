class student:
  def __init__(self,name,age):    #constructor runs automatically
    self.name = name
    self.age = age
  def display(self):
    print(f"Name: {self.name}, Age: {self.age}")

#object 1

s1 = student("Rahul",20)  #constructor runs here
s1.display()

#object 2

s2 = student("Priya",22)  #constructor runs here
s2.display()