'''This is a single-session banking program that tracks an account balance, enforces security lockouts and withdrawal rules, and calculates accurate totals using only core Python fundamentals.
'''

start_balance = 5000
pin = 1234
daily_withdrawal_limit = 1500
running = True
incorrect_pin_attempts = 3

while running == True:
    account_holder = input("Enter Username: ")
    login_pin = int(input(f"Enter {account_holder}'s PIN: "))
        
    
    while login_pin != pin:
       incorrect_pin_attempts -= 1
       if login_pin > 9999:
           print("PIN CANNOT BE LONGER THAN 4 DIGITS")
       elif login_pin < 1000:
           print("PIN CANNOT BE SHORTER THAN 4 DIGITS")
       else:
           print("INCORRECT")
       print(f"You have {incorrect_pin_attempts} attempts remaining")
       login_pin = int(input("TRY AGAIN: "))
       
       if incorrect_pin_attempts <2 :
           print("TO MANY PIN ATTEMPT. YOU HAVE BEEN LOCKED OUT")
           running = False
           
    if login_pin == pin:
       print(f"WELCOME BACK {account_holder}")
       input = input("Do you want to: 1.Check balance, 2.Deposit, 3.Withdraw 4.Exit \n: ")
       
       
       