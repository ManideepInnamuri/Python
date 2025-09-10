print("Welcome to Python Pizza deliveries")
size=input("What size pizza do you want? S, M or L: ")
pepporoni=input("Do you want pepporoni on your pizza? Y or N: ")
extra_cheese=input("Do you want extra Cheese? Y or N: ")

# Small Pizza Price  = $15, Add Pepperoni = $2, Add Cheese = $1
# Medium Pizza Price = $20, Add Pepperoni = $3, Add Cheese = $1
# Large Pizza Price  = $25, Add Pepperoni = $3, Add Cheese = $1

bill=0

if(size=="S" or size =="s"):
    bill=15
    

elif(size=="M" or size =="m"):
    bill=20
    
        
elif(size=="L" or size =="l"):
    bill=25
    

else:
    print("please enter proper details")
    
if pepporoni=="Y" or pepporoni=="y":
    if size=="S" or size=="s":
        bill+=2
    else:
        bill+=3

    
if extra_cheese=="Y" or extra_cheese=="y":
    bill+=1
    
print(f"your total Bill is {bill}")
   
    

