from functions import printing
from functions import variables
from functions import operations
from functions import conditionals
from functions import loops
from functions import listdicto
from functions import functions
import os
name = input("Hi, Please Enter your name: ")
print("Hello There Ka IT", name, "☻")

print("\nAre you ready to explore the world of Python?")
print("Don't worry if you're a beginner. We'll learn everything step by step!")

while True:

    system = input("\nDo you want to learn Python with me? (Yes/No): ").lower()
    print("\nAwesome! Let's get started.")

    if system == "yes":

        while True:
            os.system('cls')
            print("\t================= MENU =================")
            print("\t\t1. Printing")
            print("\t\t2. Variables")
            print("\t\t3. Operators")
            print("\t\t4. Conditionals")
            print("\t\t5. Loops")
            print("\t\t6. Lists and Dictionaries")
            print("\t\t7. Functions")
            print("\t\t8. Exit")
            print("\t=========================================")

            pili = input("\nPick A Number You Want To Learn -------> ")

            if pili == "1":
                os.system('cls')
                print("\nYou selected PRINTING!")
                printing(1)

            elif pili == "2":
                os.system('cls')
                print("\nYou selected VARIABLES!")
                variables(2)


            elif pili == "3":
                os.system('cls')
                print("\nYou selected OPERATORS!")
                operations(3)

            elif pili == "4":
                os.system('cls')
                print("\nYou selected CONDITIONALS!")
                conditionals(4)


            elif pili == "5":
                os.system('cls')
                print("\nYou selected LOOPS!")
                loops(5)

            elif pili == "6":
                os.system('cls')
                print("\nYou selected LISTS AND DICTIONARIES!")
                listdicto(6)

            elif pili == "7":
                os.system('cls')
                print("\nYou selected FUNCTIONS!")
                functions(7)

            elif pili == "8":
                os.system('cls')
                print("\nThank you for learning Python with me!")
                print("SYSTEM EXIT")
                break

            else:
                print("\nInvalid Choice! Please Enter a Number from 1-8.")

        break

    elif system == "no":
        print("\nOkay, maybe next time!")
        break

    else:
        print("\nPlease Make A Decision. Enter Yes or No.")