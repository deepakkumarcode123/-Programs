accounts={}
def create_account():
    name=input("Enter your name :")
    if name in accounts:
        print("this Account alreaduy exists")
        return
    pin=input("Enter the 4 digit PIN : ")
    accounts[name]={'pin':pin,'balance':0.0}
    print("Account create sucessfully for :",name)

def show_balance():
    name=input("Enter your name :")
    pin=input("Enter the PIN : ")
    if name in accounts and accounts[name]['pin']==pin:
             print("Your current Balance : ",accounts[name]['balance'])
    else:
        print("Invalid name or pin")

def deposit():
    name = input("Enter your name: ")
    pin = input("Enter your PIN: ")
    if name in accounts and accounts[name]['pin'] == pin:
        amount = float(input("Enter amount to deposit: "))
        if amount <= 0:
            print("Enter a valid amount.")
        else:
            accounts[name]['balance'] += amount
            print("amount deposited successfully : ",amount)
    else:
        print("Invalid name or PIN.")

def withdraw():
    name = input("Enter your name: ")
    pin =input("Enter your PIN: ")
    if name in accounts and accounts[name]["pin"] == pin:
        amount = float(input("Enter amount to withdraw: "))
        if amount <= 0:
            print("Enter a valid amount.")
        elif amount > accounts[name]["balance"]:
            print("no withdraw,Enter amount grater than your account balance")
        else:
            accounts[name]["balance"] -= amount
            print("Amount withdrawn successfully : ",amount)
    else:
        print("Invalid name or PIN.")

def delete_account():
    name = input("Enter your name: ")
    pin =input("Enter your PIN: ")
    if name in accounts and accounts[name]["pin"] == pin:
        del accounts[name]
        print("Account deleted successfully")
    else:
        print("Invalid name or PIN.")

def change_pin():
    name = input("Enter your name: ")
    pin =input("Enter your current PIN: ")
    if name in accounts and accounts[name]["pin"] == pin:
        new_pin =input("Enter new 4-digit PIN: ")
        if len(new_pin)== 4 and new_pin.isdigit():
            accounts[name]["pin"] = new_pin
            print("PIN changed successfully.")
        else:
            print("New PIN must be 4 digits.")
    else:
        print("Invalid name or PIN.")


def main():
    print("--------WELCOME TO ATM MACHINE-------")
    while True:
        print("\n***** ATM Menu ******")
        print("1. Create Account")
        print("2. Show Balance")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Delete Account")
        print("6. change PIN")
        print("7. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            create_account()
        elif choice == '2':
            show_balance()
        elif choice == '3':
            deposit()
        elif choice == '4':
            withdraw()
        elif choice == '5':
            delete_account()
        elif choice == '6':
            change_pin()
        elif choice == '7':
            print("Thank you for using the ATM ")
            break
        else:
            print("Invalid choice Please try again")
main()
