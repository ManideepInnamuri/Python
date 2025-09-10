direction = input("Please enter the Direction you want to turn L for Left R for Right: ")


if not direction=="L":
    print("Fall into a Hole Game Over")
else:
    swim = input("Do you want to swim or wait? S for swim , W for Wait: ")
    

    if not swim=="W":
        print("Attacked By Trait Game Over")
    else:
        door_color=input("Which Door you want to take? B for Blue, R for Red and Y for Yellow: ")
        if door_color=="B":
            print("Eaten by beasts.Game Over.")
        elif door_color=="R":
            print("Burned by fire.Game Over.")
        elif door_color=="Y":
            print("You Win!")
        else:
            print("Game Over")

        

