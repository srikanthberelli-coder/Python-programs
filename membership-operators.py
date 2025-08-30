# 2. types i) in ii) not in we can use membership operators in(lsit,tuple,sets,dictionary,strings etc...)

#using 'in' with a list
fruits = ["apple","banana","carrot","orange"]
"""
print("apple" in fruits)
print("potato" in fruits)
"""

#using 'not in' with a string
string = "hello world"

"""
print("hello" not in string)
print("h"not in string)
print("srikanth" not in string)

"""

#with tuples
num = (1,2,3,4,5)
"""
print(3 in num)
print(10 not in num)

"""

#with dictionaries(checks keys)

student = {"name":"srikanth","age":21,"gender":"Male"}
"""
print("name"in student)
print(20 not in student)

"""

# with sets
colors = {"red","green","blue"}

print("red" in colors)
print("white" in colors)

 