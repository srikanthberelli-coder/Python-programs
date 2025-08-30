temp=float(input("enter the temperature: "))
unit=input("is this temperature is Celsius or Fahrenheit (C/F):")
if unit=="C":
  temp=(temp*9/5)+32
  print(f"the temperature in Fahrenheit is:{round(temp,2)}°F")
elif unit=="F":
  temp=(temp-32)*5/9
  print(f"the temperature in Celsius is:{round(temp,2)}°C")
else:
  print(f"{unit} is not valid or measured unit")