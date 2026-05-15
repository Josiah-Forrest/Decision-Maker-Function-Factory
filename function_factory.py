def welcome_message(name):
    print(f"Welcome to the Decision Maker, {name}!")
    
welcome_message("Alice")

def greet_user(name):
    print(f"Hello, {name}! I hope you're having a great day!")

name = input("Please enter your name: ")
greet_user(name)

def checking_account_balance():
    print("Let's check your account balance.")
    print(f"Do you have money in your checking account, {name}?")
    yes = input("Please enter 'yes' or 'no': ").lower() == 'yes'
    if yes:
        balance = float(input("Please enter your account balance: "))
    else:
        balance = 0.0 # Assuming no money in the account if the user says no
    if balance < 0:
        print("Your account is overdrawn.")
    elif balance == 0:
        print("Your account balance is zero.")
    elif balance > 100:
        print(f"Your account is in good standing! Your account has: ${balance} in it.")
    else:
        print(f"Your account balance is ${balance}.")

checking_account_balance()

def add_numbers(num1, num2):
    return num1 + num2
print(f"{name}, Please enter two numbers to add.")
num1 = float(input("Please enter the first number: "))
num2 = float(input("Please enter the second number: "))
result = add_numbers(num1, num2)
print(f"Here is the result {name}. The sum of {num1} and {num2} is {result}.")
if result > 100:
    print(f"Wow {name}, that's a big number!")
elif result < 0:
    print(f"Uh oh {name}, that's a negative number!")
else:
    print(f"That's a nice number, {name}!")

add_numbers(num1, num2)