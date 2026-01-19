#mini bank work
from practice import menu

print ("welcome to ghareebo bank")
#--------taking user data ----------
information={
"talha": {"pin": 1243, "balance": 45000},
"bilal": {"pin": 1122, "balance": 13000},
"hamza": {"pin": 3344, "balance": 35000},
"habib": {"pin": 5566, "balance": 23000}
}
menu()
#-----------for creating account----------
def account_creation():
    user_name = input("what is your name?")
    pin = int(input("what pin do you want?"))
    balance = int(input("what is your initial transaction?"))
    information[user_name] = {"pin": pin, "balance": balance}
    return information

account_creation()


def deposit():
    user_nickname = input("enter your name :")
    pin = int(input("enter your pin :"))
    balance = int(input("enter amount to deposit:"))
    if user_nickname in information:
        if (information[user_nickname]["pin"] == pin):
            information[user_nickname]["balance"] += balance
            print("Deposit successful!")
            print("New balance:", information[user_nickname]["balance"])
        else:
            print("Wrong PIN")
    else:
        print("Account not found")

deposit()

def withdraw():
    user = input("what is your name?")
    pin = int(input("what is your pin :"))
    balance = int(input("enter amount to withdraw:"))
    if user in information:
        information[user]["pin"] == pin
        if information[user]["balance"] >= balance:
            information[user]["balance"] -= balance
            print("Withdraw successful!")
            print("New balance:", information[user]["balance"])
        else:
            print("balance insufficient")


withdraw()
def check_balance():
    name1 = input("what is your name?")
    pin = int(input("enter your pin :"))
    information[name1]["pin"] == pin
    print("Balance:", information[name1]["balance"])

check_balance()

def menu ():
    while True:
        print("\n=======ghareeboo bank=======")
        print("1. create account")
        print("2. deposit money")
        print("3. withdraw money")
        print("4. check balance")
        print("5. exit")
        choice=input("select (1,5) :")
        if choice ==("1"):
            account_creation()
        elif choice==("2"):
            deposit()
        elif choice ==("3"):
            withdraw()
        elif choice ==("4"):
            check_balance()
        elif choice ==("5"):
            print("Thank you for your time")
        else:
            print("invalid choice")
            break
menu()

