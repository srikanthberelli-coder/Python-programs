#find the circumference of a triangle input from the user
import math
radius=float(input("enter the radius of the circle:"))
#formula for circumference of the circle is radius=2*pi*r
circumference=2*math.pi*radius
print(f"The circumference of the circle is:{round(circumference,2)}")

#find the area of the circle take input from the user
area=float(input("enter the radius of the circle to find the RADIUS:"))
#formula for the area of the circle is pi*r*r
result=math.pi*pow(area,2)
print(f"The area of the circle is:{round(result,2)}") 

#find the hypotenus of Right Triangle take 2 sides of triangle from the user

a=float(input("enter side A:"))
b=float(input("enter side B:"))
#formula  for find hypotenus is hypotenus squate=side square+side square
c=math.sqrt(pow(a,2)+pow(b,2))
print(f"side C:",c)