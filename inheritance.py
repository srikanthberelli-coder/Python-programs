#   inheritance = reusing code from another class
#types = 1. single
#        2. multiple
#      = 3. multi-level

#single = one parent -> one child
#example code:

class animal:
  def sound(self):
    print("animals make sound")

class dog(animal):
  def bark(self):
    print("Dog : Bow Bow \n")
   
d = dog()
d.sound()
d.bark()


# Multiple Inheritance
#one child inherit from 2 parents
#example code:

class father:
  def driving(self):
    print("Father knows driving")
class mother:
  def cooking(self):
    print("Mothehr knows cooking")
  
class child(father,mother):
  def dancing(self):
    print("child loves dancing \n")
  
c = child()
c.driving()
c.cooking()
c.dancing()

#multi-level inheritance
#grandparent -> father ->child
class grandpa:
  def house(self):
    print("Grandpa has own house")
class father(grandpa):
  def car(self):
    print("father has own car")
class child(father):
  def bike(self):
    print("Child has own bike")
    
c = child()
c.house()
c.car()
c.bike()