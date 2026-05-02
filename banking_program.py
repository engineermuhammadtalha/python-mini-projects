# banking program 
def show_balance():
    pass

def deposit():
    pass

def withdraw():
    pass


Balance = 0
is_running = True

while is_running:
    print("Welcome to the Banking Program")
    print("1. Show Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    
    choice = input("Choose an option: ")
    
    if choice == '1':
        show_balance()
    elif choice == '2':
        deposit()
    elif choice == '3':
        withdraw()
    elif choice == '4':
        is_running = False
        print("Thank you for using the Banking Program.")
    else:
        print("Invalid option, please try again.")

    print(f"Your current balance is: ${Balance}")


