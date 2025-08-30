def show_balance(balance):
  print("******************")
  print(f"your balance is ${balance :.2f}")
  print("******************")
def deposit():
  amount = float(input("Enter the amount to depost: "))
  if amount <=0:
    print("**************")
    print("INVALID AMOUNT")
    print("**************")
    return 0
  else:
    return amount
def withdraw(balance):
  amount = float(input("Enter the amount to be Withdrawn: "))
  if amount > balance:
    print("*********************")
    print("Insufficient Funds...")
    print("*********************")
  elif amount <= 0:
    print("*************************************************")
    print("Amount must be Greater than 0 to be withdrawn...)")
    print("*************************************************")
    return 0
  else:
    return amount
def main():
  balance = 0
  is_running =True
  while is_running:
    print("***************")
    print("Welcome to DIGITAL BANKING")
    print("1.Show Balance: ")
    print("2.Deposit: ")
    print("3.Withdraw: ")
    print("4.EXIT: ")
    print("****************")
    
    choice = int(input("ENTER your Choice (1-4): \n"))
    if choice == 1:
      show_balance(balance)
    elif choice == 2:
      balance += deposit()
    elif choice == 3:
     balance -= withdraw(balance)
    elif choice == 4:
      is_running = False
    else:
      print("-----------------------")
      print("Choice is not valid")
      print("-----------------------") 
  print("Thanks for visiting! Have a nice day")
  print("_________end__________________")

if __name__ == "__main__":
  main()