class book:
  def __init__(self,title,author):
    self.title = title
    self.author = author
  
  def display(self):
    print(f"Title = {self.title}, Author = {self.author}")
  
#obj1

b1 = book("Rich dad poor dad","Srikanth")

#obj2
b2 = book("Golden days","Berelli")

b1.display()
b2.display()


