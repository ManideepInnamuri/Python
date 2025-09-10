import random

letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['!','#','$','%','&','(',')','*','+']

print("Welcome to PyPassword Generator!")
number_of_Letters=int(input("How many Letters would you like in your password? "))
number_of_Symbols=int(input("How many Symbols would you like? "))
number_of_numbers=int(input("How many Numbers would you like? "))

# Easy Level
password=''
for char in range(0,number_of_Letters):
    password+=random.choice(letters)
    
for char in range(0,number_of_Symbols):
    password+=random.choice(symbols)
    
for char in range(0,number_of_numbers):
    password+=random.choice(numbers)


print(f'Easy Level password is : {password}')


# Hard level
passwordList=[]
for char in range(0,number_of_Letters):
    passwordList.append(random.choice(letters))
    
for char in range(0,number_of_Symbols):
    passwordList.append(random.choice(symbols))
    
for char in range(0,number_of_numbers):
    passwordList.append(random.choice(numbers))

random.shuffle(passwordList)

hard_level_password=''
for char in passwordList:
    hard_level_password+=char
print(f'Hard Level password is : {hard_level_password}')
