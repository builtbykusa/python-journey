'''This is a single-session banking program that tracks an account balance, enforces security lockouts and withdrawal rules, and calculates accurate totals using only core Python fundamentals.
'''
pin = 1234
incorrect_pin_attempts = 3

account_holder = input("Enter Username: ")
login_pin = int(input(f"Enter 4 digits PIN: "))
running = True
total_deposit = 0.0
total_transaction = 0
 
 #pin validation           
while login_pin != pin:
     incorrect_pin_attempts -= 1
    
     if incorrect_pin_attempts == 0 :
         print("TOO MANY PIN ATTEMPT. YOU HAVE BEEN LOCKED OUT")          
         running = False
         break
           
     elif login_pin > 9999:
         print("PIN CANNOT BE LONGER THAN 4 DIGITS")
     elif login_pin < 1000:
         print("PIN CANNOT BE SHORTER THAN 4 DIGITS")
     else:
         print("INCORRECT")
         print(f"You have {incorrect_pin_attempts} attempts remaining")
          
     login_pin = int(input("TRY AGAIN: "))
              
if login_pin == pin:
     print(f"\nWELCOME BACK {account_holder}")
         

balance = 5000.00
daily_withdrawal = 0.0

#main loop
while running == True:      
#Menu
       print("\n=== BANK MENU ===")             
       option = int(input("Do you want to:\n1.Check balance,\n2.Deposit,\n3.Withdraw\n4.Exit \n: "))
       
#Option Validation       
       while option > 4 or option < 1:
           option = int(input("INVALID INPUT. Re Enter: "))
           
#Balance       
       if option == 1:
          print(f"YOUR CURRENT BALANCE IS: R{balance}")
          
# Deposit          
       elif option == 2:
           deposit = float(input("Enter a Deposit amount: "))
           while deposit <= 0:
               deposit = float(input("INVALID AMOUNT. Re Enter: "))             
  
           balance += deposit         
           print(f"Successful✅.\nDeposit Amount: R{deposit}\nNew Balance: R{balance}")
           total_deposit += deposit
           total_transaction += 1

#withdrawal           
       elif option == 3:           
           fee = 7.50
#withdrawal limit and insufficient amount
           withdrawal_amount = float(input("Enter withdrawal Amount: "))
           limit = withdrawal_amount + daily_withdrawal
           
           if limit > 5000 and limit < balance:
               print("DAILY LIMIT EXCEEDED. withdrawal FAILED❌")
           elif withdrawal_amount >= balance:
               print("INSUFFICIENT AMOUNT. withdrawal FAILED❌")
                       

#successful withdrawal                          
           elif  withdrawal_amount <= 500:
               balance -= withdrawal_amount
               daily_withdrawal +=withdrawal_amount
               
               print("Successeful✅.")
               print(f"Amount Withdrawn: R{withdrawal_amount}\nFees: R0\nNew Balance: R{balance}")
               total_transaction += 1
                
           elif withdrawal_amount > 500.0:
               if withdrawal_amount + fee >= balance:
                   print("Insufficient Amount. Withdrawal FAILED❌ ")
               else:    
                   withdrawal_amount_fee = withdrawal_amount + fee
                   daily_withdrawal += withdrawal_amount
               
                   balance -= withdrawal_amount_fee
               
                   print("Successeful✅.")
                   print(f"Amount Withdrawn: R{withdrawal_amount}\nFees: R{fee}\nNew Balance: R{balance}")
                   total_transaction += 1

# exit
       elif option == 4:
           print("=== SESSION SUMMARY ===")
           print(f"\nTotal Transaction: {total_transaction}\nTotal deposited: R{total_deposit}\nTotal withdrawn: R{daily_withdrawal}\nClosing balance: R{balance}")
           running = False
                
             
          

       
         
              
  
  
  
              
              
        
         
       
       