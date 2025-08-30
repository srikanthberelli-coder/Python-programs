# STRING EXERCISE
#1.TAKE USER INPUT 
# -> NAME <12 CHARACTERS
# -> NAME CANNOT  CONTAIN SPACES
# -> NO  DIGITS IN THE NAME
name=input("enter your name: ")
if len(name)>12:
  print("name should not exceed 12 characters")
elif not name.find(" ")==-1:
  print("name should not contain spaces")
elif not name.isalpha():
  print("name should not contain digits")
else:
  print(f"welcome {name}")