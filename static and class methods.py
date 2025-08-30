#STATIC METHOD ---> Doesn't care about class or object just for better organisation of code
#example-code:

class math:
  @staticmethod
  def add(a,b):
    return a+b
  
print(math.add(10,5))


#CLASS METHOD ----> Function inside a class that works with the class itself not the object
# we use "cls" as argurment instead of "self" we write code using @classmethod
#example-code:

class student:
  school_name = "ABC school"
  
  def __init__(self,name):
    self.name = name
  @classmethod
  def change_school_name(cls,new_name):
    cls.school_name = new_name
    
print(student.school_name)

student.change_school_name("XYZ School")

print(student.school_name)
    