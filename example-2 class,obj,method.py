class rectangle:
  def area(self,length,breadth):
    self.length = length
    self.breadth = breadth
  
  def dispaly(self):
    print(f"area =",self.length * self.breadth)
    
a = rectangle()
b = rectangle()

a.area(10,5)
b.area(6,4)

a.dispaly()
b.dispaly()