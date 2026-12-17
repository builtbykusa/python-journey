'''This project captures a students infomation and mark percentages and evaluates level if achievment'''

stud_name = input("Enter student full name: ")
grade = int(input("Enter grade (8-12): "))

#Loop while grade is invalid (<12 >8)
while grade > 12 or grade < 8:
    print("\nInvalid grade")
    grade = int(input("Re Enter valid grade: ") )
    
sub_count = int(input("Enter No. of subjects (5-9): "))  

while sub_count < 5 or  sub_count > 9:
    print("Invalid No. of subjects")
    sub_count = int(input("Re Enter No. of subjects: "))

print("="*35)
# Tracking variables total_marks⁠ 
total_marks = 0.0
passed_sub = 0
failed_sub = 0
distinctions = 0
highest_mark = -1.0
lowest_mark = 101.0
failed_comp = False

# subject marks and validation
for subject in range(1, sub_count+1):
    print(f"Subject No.{subject}")
    compulsory = input("Is this a compulsory subject (yes or no): ")
   
    while compulsory != "yes" and compulsory != "no":
        compulsory = input("invalid enter yes or no: ")
        
 # subject mark handling         
    perc_mark = float(input(f"Subject {subject} - Enter Mark (0-100): "))
    
# loop when marks are invalid    
    while perc_mark < 0 or perc_mark > 100:
        if perc_mark < 0:    
            perc_mark = float(input("Invalid % cannot be less than 0.Try again: "))
        else:
            perc_mark = float(input("Invalid % cannot be greater than 100. Try again: "))
    print("")
    
    if perc_mark < lowest_mark:
        lowest_mark = perc_mark 
    if perc_mark > highest_mark:
        highest_mark = perc_mark        
      
    if compulsory == "yes" and perc_mark <50:
        failed_com = True    
    if perc_mark >= 80:
        distinctions +=1
        
    if perc_mark < 50:
        failed_sub +=1
        
    if perc_mark > 50:
        passed_sub +=1
                       
    total_marks += perc_mark
    
mark_ave = total_marks/sub_count

if mark_ave >= 75.0 and failed_sub == 0 and distinctions >= 3:
    status = "PROMOTED WITH HONOURS"  
    
elif  failed_comp == False and failed_sub <= 1 and mark_ave >= 50.0:
    status = "PROMOTED"
 
elif failed_sub == 1 and mark_ave >= 55.0 and failed_com == True:
    status = "CONDITIONAL PROMOTION"
  
else:
     status = "RETAINED"   
     
print("")     
print("="*35) 
print("="*15) 

print(f"ACADEMIC REPORT: {stud_name}")
print(f"GRADE: {grade}")
print(f"OVERALL AVERAGE: {mark_ave:.2f}")
print(f"LOWEST MARK: {lowest_mark}")
print(f"HIGHEST MARK: {highest_mark}")
print(f"SUBJECTS PASSED: {passed_sub}/{sub_count}")
print(f"DISTINCTIONS: {distinctions}")
print(f"STATUS: {status}")

print("="*35) 
print("="*15) 