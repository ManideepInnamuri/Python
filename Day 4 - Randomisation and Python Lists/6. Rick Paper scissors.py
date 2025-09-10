import random

user_input=int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors: "))

if not user_input>=0 and user_input<=2:
    print("please Enter Valid Input")

computer_Input = random.randint(a=0,b=2)
print(f"User Choice is {user_input}")
print(f"Computer Choice is {computer_Input}")

if user_input==computer_Input:
    print("It's a Draw!")
elif user_input==0 and computer_Input==2:
    print("You Win!")
elif user_input==2 and computer_Input==1:
    print("You Win!")
elif user_input==1 and computer_Input==0:
    print("You Win!")
else:
    print("Computer Wins!")
