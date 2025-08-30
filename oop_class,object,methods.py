class car:
  #method
  def car_details(self,brand,model):
    self.brand = brand
    self.model = model
  #method2
  def car_display(self):
    print(f"car : {self.brand},{self.model}")
# creating objects
car1 = car()
car2 = car()
 
car1.car_details("Toyota","Fortuner")
car2.car_details("Tesla","Model X")

car1.car_display()
car2.car_display()
