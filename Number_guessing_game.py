import random
# Gets the number from the user/player
def genNum():
    a = int(input("Guess the number between 1-10 = "))
    if(a > 10):
        print("Out of scope")
        print("Try again")
        genNum()
    elif(a < 0):
        print("Out of scope")
        print("Try again")
        genNum()
    getNum(a)
# generate the number by the program
def getNum(a):
    b = random.randint(1,10)
    processNum(a,b)
#  Compares the player number with the guess number and generate the result 
def processNum(x,y):
    if(x == y):
        print("User have won the game")
    elif(x > y):
        print("Too high")
    elif(x < y):
        print("Too low")
    print(f'The number you have to guess is {y}')
    # After game is over the program asks the player whether he wants to play again or not
    b = input("Do you want to play again or not (y/n) = ")
    if(b == 'y'):
        genNum() # This will recursively call the function to make the game ongoing without running program again and again
    elif(b == 'n'):
        return

genNum()