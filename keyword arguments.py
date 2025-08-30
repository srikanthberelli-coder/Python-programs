#DEFAULT ARGUMENT
def net_price(list_price,discount=0,tax=0.5):
  return list_price * (1-discount) * (1+tax)

#print(net_price(500))
#print(net_price(500,0.1))
#print(net_price(500,0.1,0.2))

#KEYWORD ARGUMENT
def hello(greeting,title,first,last):
  print(f"{greeting} {title} {first} {last}")
hello("berelli","mr.","srikanth","hello")   #so here i changed the positions sentence became wrong to avoid this

hello("Hi",last="Berelli",first="Srikanth",title="Mr.") # now see the difference