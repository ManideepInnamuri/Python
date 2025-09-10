height = int(input("enter your height: "))
age = int(input("enter your age: "))
bill=0
if height<120:
    print("can't ride")
else :
    if age<12:
        bill=5
    elif age<=18:
        bill=7
    elif age>=45 and age<=55: #another Syntax 45<=age<=55
        print("Everything is going to be ok. Have a free ride on us!")
    else:
        bill=12
    wants_photo=input("Do you want a photo take? type y for Yes and n for No.: ")
    if wants_photo=="y":
        bill+=3
    print(f"your total bill is ${bill}")
    
    
        
    
    
    
