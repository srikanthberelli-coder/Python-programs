from abc import ABC,abstractmethod
import math
class shape(ABC):
  @abstractmethod
  def area(self):
    pass
  def perimeter(self):
    pass

class rectangle(shape):
  def __init__(self,length,width):
    self.length = length
    self.width = width

  def area(self):
    return self.length * self.width
  def perimeter(self):
      return 2 * (self.length + self.width)

class  circle(shape):
  def __init__(self,radius):
    self.radius = radius
    
  def area(self):
    return math.pi * self.radius * self.radius
  
  def perimeter(self):
    return 2 * math.pi * self.radius
     
r = rectangle(10,5)
print("Rectangle area :",r.area())
print("Rectangle perimeter :",r.perimeter())

c = circle(5)
print("Circle area:",c.area())
print("Circle perimeter:",c.perimeter())

