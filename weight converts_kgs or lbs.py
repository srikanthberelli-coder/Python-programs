weight=float(input("enter you weight :"))
unit=input("what is the units (KGS/LBS) K or L :")
if unit=="k":
  weight= weight * 2.205
  unit="LBs"
  print(f"your weight is {round(weight,2)}{unit}")
elif unit=="L":
  weight=weight/2.205
  unit="KGs"
  print(f"your weight is {round(weight,2)}{unit}")
else:
  print(f"{unit} was not valid")

