import random

friends=['Satya','Siva','Venkata','Manideep']

# Option 1 using randomint giving range between 0 and (length of list-1)
random_int = random.randint(a=0,b=len(friends)-1)
print(f"{friends[random_int]} should pay the Bill")

# Option 2 using random.choice
print(f"{random.choice(friends)} should pay the bill" )

