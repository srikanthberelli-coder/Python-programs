#string to integer
a="12"
b=int(a)+5
print(b)
print(type(b))

#float to integer
x=3.4
y=int(x)
print(y)

#integer to string

num=99
z=str(num)
print("score:"+z)
print(type(z))

#list to set
lst=[1,2,2,3]
s=set(lst)
print(s)
print(type(s))

#integer to string

num2=99
xx=str(num)+"1" #991 because string cannot do arithemetic operation. They only concanenate.
print(xx)
print(type(xx))

#error
aa="123"
bb="abc"
cc=int(bb)
print(aa+cc) # invalid literal error occur because we cannot  do addtion with numbers and alphabets.