height = int(input("enter your height: "))
age = int(input("enter your age: "))
bill=0
if height<120:
    print("can't ride")
else :
    if age<12:
        bill=5
    elif age>12 and age<=18:
        bill=7
    else:
        bill=12
    wants_photo=input("Do you want a photo take? type y for Yes and n for No.: ")
    if wants_photo=="y":
        bill+=3
    print(f"your total bill is ${bill}")
    
    
        
    
    
    
