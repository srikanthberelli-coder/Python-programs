# LIST COMPREHENSIONs -- used to extract the  length of list in simple way

# syntax [ expression for item in iterable if condition]

# 1. SQUARE OF NUMBERS
square = [x **2 for x in range(5,11)]
print(square)

# 2. WITH CONDITION EVEN ONLY
even = [z for z in range(10) if z%2==0]
print(even)
 # ODD ONLY
odds = [odd for odd in range(20) if odd%2 !=0]
print(odds)

# FROM STRING GET VOWELS
#a = input("enter a sentence: ").lower()
#get_vowels = [ch for ch in a if ch in 'aeiou']
#for A in get_vowels:
  #print(A,end=" ")
  
# USING IF-ELSE IN LIST COMPREHENSION

even_odd = (["even" if x%2==0 else "odd" for x in range(10)])
print(even_odd)