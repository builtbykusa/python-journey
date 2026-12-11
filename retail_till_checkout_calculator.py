
#Retail Till & Discount Checkout Calculator

#A terminal-based checkout system that captures customer details, validates item quantities, calculates subtotals, and applies discounts using variables, loops, and conditional statements.


cust_name = input("Enter customer name: ")
no_items = int(input("Enter number of different items: "))
print("")
sub_total = 0
total_unit = 0

#Checking if number of items entered is invalid
while no_items <= 0:    
        no_items = int(input("Invalid count. Please enter at least 1 item: "))

#looping over every item based on number of items enter     
for item in range(1, no_items+1):
   print(f"{"="*10} item No.{item} {"="*10}")
   
# price and quantity of each item    
   price = float(input("Enter item cost (R): "))
   quantity = int(input("Enter item quantity: "))
   print("")
   
# If price or quantity is less or equal to Zero
   while price <= 0 or quantity <= 0:
       print("Invalid (price and quantity cannot be less or equal to ZERO)")
       price = float(input("Re Enter price: "))
       quantity = int(input("Re Enter quantity: "))  
       print("") 
          
   total_cost = quantity * price
   sub_total += total_cost 
   total_unit += quantity
   
#discount calculations
if sub_total < 250:
    discount = 0
elif sub_total >= 250 and sub_total < 500:
    discount = 0.08    
else:
    discount = 0.15 
    
discounted_amount = sub_total * discount
discounted_total = sub_total - discounted_amount

#tax calculations 
taxed_amount = discounted_total * 0.15
final_amount = discounted_total + taxed_amount

#Receipt 
print("="*35)
print(f"RECEIPT FOR: {cust_name}")
print(f"Total units: {total_unit}") 
print(f"SubTotal: {sub_total:.2f}")
print(f"Discount ({discount*100}%): -{discounted_amount:.2f}")  
print(f"VAT(15%): +{taxed_amount:.2f}")  
print(f"Final Amount (R): {final_amount:.2f}") 
print("="*35)