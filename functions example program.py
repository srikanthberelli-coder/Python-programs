def add(x,y):
  z= x+y
  return z

def sub(x,y):
  z= x-y
  return z

def mul(x,y):
  z= x*y
  return z

def div(x,y):
  z= x/y
  return z

#print(add(10,5))
#print(sub(10,5))
#print(mul(10,5))
#print(div(10,5))

def name(first,last):
  first=first.capitalize()
  last=last.capitalize()
  return first + " " + last

full_name = name("srikanth","berelli")
#print(full_name)

import time
def count(end,start=0):
  for x in range(start,end+1):  #in bro code he used ("end+1") it is useful for print all the numbers in the range
    print(x)
    time.sleep(1)
  print("DONE")

count(20,5)
  