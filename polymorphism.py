# polymorphism  = one thing , many forms
# same method can behave differently depending on the object or situation
# 2- types
# 1.method-overriding
# 2.method-overloading(python not directly supported. we have to use default values or *Args)

# EXAMPLE-CODE ---METHOD OVERRIDING----

class  animal:
  def sound(self):
    print("Animals make sound")

class dog(animal):
  def sound(self):      #method overriding parent  method
    print("Dog : Bow Bow")

class cat(animal):
  def sound(self):      #method overriding parent  method
    print("Cat : meow meow")
    
a1 = dog()
c1= cat()
a1.sound()
c1.sound()

#EXAMPLE-CODE ----OVERLOADING-----

class math:
  def add(self, a=0,b=0,c=0):
    return a+b+c

m = math()
print(m.add(10,2))          # two arguments
print(m.add(10,10,10))     # three arguments
#print(m.add(10,10,10,2))-----> it shows error cuz, we declare 3 arguments but passing 4 arguments