#Import module
import random

#Generate random number
number = random.randint(999, 10000)
t_num = list(str(number))
print(number)
#Player have 5 chances to find the number
for i in range(5):
    correct = 0
    #User input
    guess = list(input("Guess the 4 digit number : "))
    for j in guess:
        if j in t_num:
            correct += 1
    print("Correct digits : ",correct)
    if guess == t_num:
        print("You won !")
        break
else:
    print("You lost ☠.The number was : ",number)
