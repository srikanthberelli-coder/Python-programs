class person:
  def show_name(self):
    print("Name : Srikanth")

class employee(person):
  def show_salary(self):
    print("Salary : 70000")
    
class manager(employee):
  def show_department(self):
    print("Department : Artificial Intelligence")
  
c = manager()
c.show_name()
c.show_salary()
c.show_department()