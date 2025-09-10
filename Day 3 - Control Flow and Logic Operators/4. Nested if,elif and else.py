height = int(input("enter your height: "))
age = int(input("enter your age: "))
if height<120:
    print("can't ride")
else :
    if age<12:
        print ("please pay $5")
    elif age>12 and age<=18:
        print("please pay $7")
    else:
        print("please pay $12")
    
    
