from abc import ABC,abstractmethod
class vehicle(ABC):
  @abstractmethod
  def start(self):
    pass
class car(vehicle):
  def start(self):
    print("car engine started")

class bike(vehicle):
  def start(self):
    print("Bike engine ON")

#a = vehicle()
#a.start()    it don't work because it is in abstract class

c = car()
b = bike()
c.start()
b.start()