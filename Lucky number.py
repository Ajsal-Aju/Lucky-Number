import random


print("Guess any number between 1 and 100")

x=random.randint(1,100)
for i in range(7):
    y = int(input("Enter the number: "))
    if x==y:
        print("Congratulations")
        print(f"You guessed the number in {i+1} chances")
        break


    elif x<y:
            print("Too high")

    elif x>y:
            print("Too Low")
else:
    print("You are out of chances\n The correct number was ",x)


