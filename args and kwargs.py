def hello(*args):
  for x in args:
    print(x,end=" ")
    
#hello("srikanth","berelli") #no need of print() to display this

#ADD PROGRAM USING *ARGS

def add(*addition):
  total =0
  for y in addition:
    total+=y
  return total

#print(add(1,3,4,5)

# **KWARGS-- key value pairs like dictionaries

def address(**kwargs):
  for key,value in kwargs.items():
    print(f"{key}:{value}")
  
  """
(address(village = "Tekulapalli",
        mandal = "penuballi",
        district = "khammam",
        State = "Telangana",
        country = "india",
        pincode = "507209"))   #i'm not using because i'm getting none value while using print
        
"""

# *ARGS AND **KWARGS TOGETHER

def shipping_label(*args,**kwargs):
  for arg in args:
    print(arg,end="")
  print()
  for key,value in kwargs.items():
    print(f"{key}:{value}")
    
shipping_label("Srikanth","  Berelli",
              village = "Tekulapalli",
              mandal = "penuballi",
              district = "khammam",
              State = "Telangana",
              country = "india",
              pincode = "507209")






