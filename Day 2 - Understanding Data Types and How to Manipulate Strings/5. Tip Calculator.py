print("Welcome To the Tip Calculator")
totalBill=float(input("What was the total Bill? $"))
tip=int(input("How Much Tip Would you like to give?:= 10,12, or 15?"))
peopleCount=int(input("How many people to split the bill?"))

print(f"Each Person Should Pay: {round(((totalBill+(totalBill*(tip/100)))/peopleCount ),2)}")