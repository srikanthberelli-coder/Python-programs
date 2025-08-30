# switch statement is used to avoid the elif statement
# switch is simple and easier to read and understand compared to elif

def day_of_week(day):
  match day:
    case 1:
      return "Monday"
    case 2:
      return "Tuesday"
    case 3:
      return "Wednesday"
    case 4:
      return "Thursday"
    case 5:
      return "Friday"
    case 6:
      return "Saturday"
    case _:
      return "Invalid day"
    
#print(day_of_week("pizza"))

# CHECKING WEEKENDS AND WORKING DAYS

def weekend(x):
  match x: 
    case "sunday"| "saturday":
      return "weekends"
    case "monday"| "tuesday"|"thursday"|"friday":
      return "working days"

print(weekend("friday"))
