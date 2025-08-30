class student:
  #method1
  def std_details(self,name,age):
    self.name = name
    self.age = age
  #method 2
  def display(self):
    print(f"name : {self.name}, age : {self.age}")
    
#creating objects

std1 = student()
std2 = student()

std1.std_details("Rahul","20")
std2.std_details("priya","21")

std1.display()
std2.display()