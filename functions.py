import os
def printing(lesson1):
    print("\nWELCOME TO OUR VERY FIRST TOPIC!")

    print("\n\tPrinting in Python is the process of displaying text, numbers, and other information on the screen.")
    print("\tIt allows programmers to show messages, results, and outputs when a program runs.")

    while True:

        print("\n\t================= MENU =================")
        print("\t\t1. Basic Printing")
        print("\t\t2. Printing With Strings")
        print("\t\t3. Escape Sequence")
        print("\t\t4. Exit")
        print("\t=========================================")

        pilika = input("\nEnter a number you want to tackle: ")

        # BASIC PRINTING
        if pilika == "1":
            os.system('cls')
            print("\n========== BASIC PRINTING ==========")

            print('\nThe function we are going to use is |print("Your message here")|')

            print("\nExample 1: Printing a simple message")
            print('\nCode: ')
            print('\tprint("Hello, World!")')
            print("Output:")
            print("\tHello, World!")

            print("\nExample 2: Printing numbers")
            print("\nCode:" )
            print("\tprint(100)")
            print("Output: ")
            print("\t100")
            print("\nRemember you can print numbers without quotation mark")

            print("\nEXAMPLE 3: Printing Multiple Values")

            print("\nCode:")
            print('\tprint("My name is", "Lance")')
            print('\tprint("My age is", 17)')

            print("\nOutput:")
            print("\tMy name is Lance")
            print("\tMy age is 17")

            input("\nPress ENTER to return to the Printing Menu...")
        # PRINTING WITH STRINGS
        elif pilika == "2":
            os.system('cls')
            print("\n========== PRINTING WITH STRINGS ==========")

            print("\nWhat are Strings?")
            print("Strings are collections of characters such as letters,")
            print("words, sentences, and symbols enclosed in quotation marks.")

            print("\nTypes of quotation marks:")
            print('1. Double quotation marks: "Hello"')
            print("2. Single quotation marks: 'Hello'")
            print("\nBut remember you cannon't mix those")
            print("Example: \nprint('hatdog\")this code will give you syntax error")

            print("\nExample 1: Using double quotation marks")
            print('\nCode:')
            print('\tprint("Welcome to Python!")')
            print("Output: ")
            print("\tWelcome to Python!")

            print("\nExample 2: \n\tUsing single quotation marks")
            print("\nCode:")
            print("\tprint('I am learning Python.')")
            print("Output: ")
            print("\tI am learning Python.")

            print("\nExample 3: Combining Strings")

            print('\nCode:')
            print('\tcolor1 = "blue"')
            print('\tcolor2 = "white"')
            print('\tcolor3 = "green"')
            print('\tprint(color1 + color2  + color3)')

            print("\nOutput:")
            print("\tbluewhitegreen")
            
            print("\nTo add space in the to your output")
            
            print("\nCode: \n\tprint(color1+\" \"+color2+\" \"+color3)")

            print("\nOutput: ")
            print("\tblue white green")
            input("\nPress ENTER to return to the Printing Menu...")

        # ESCAPE SEQUENCE
        elif pilika == "3":
            os.system('cls')
            print("\n========== ESCAPE SEQUENCE ==========")

            print("\nWhat is an Escape Sequence?")
            print("Escape sequences are special characters used to control")
            print("the appearance and spacing of text in Python.")

            print("\nCommon Escape Sequences:")
            print(r"\n = Creates a new line")
            print(r"\t = Adds a horizontal tab or indentation")
            print(r"\' = Displays a single quotation mark")
            print(r'\" = Displays a double quotation mark')
            print(r"\\ = Displays a backslash")

            print("\nExample 1: New Line (\\n)")
            print('Code: \nprint("Hello\\nWorld")')
            print("Output:")
            print("Hello")
            print("World")

            print("\nExample 2: Tab (\\t)")
            print('Code: print("Hello\\tWorld")')
            print("Output:")
            print("Hello\tWorld")

            print("\nExample 3: Single Quotation Mark (\\')")
            print("Code: \nprint('I\\'m learning Python.')")
            print("Output:")
            print("I'm learning Python.")

            print("\nExample 4: Backslash (\\\\)")
            print('Code: \nprint("Python\\\\Lesson")')
            print("Output:")
            print("Python\\Lesson")

            print("\nRemember:")
            print("- \\n moves text to the next line.")
            print("- \\t adds a tab space.")
            print("- Escape sequences help organize displayed output.")

            input("\nPress ENTER to return to the Printing Menu...")

        # EXIT
        elif pilika == "4":
            os.system('cls')
            print("\nExiting Lesson 1...")
            break

        else:
            print("\nInvalid choice! Please enter numbers 1-4.")


def variables(lesson2):

   
    print("\nWELCOME TO VARIABLES IN PYTHON!")
    

    print("\n\tVariables are used to store information or data")
    print("\tthat we can use and change throughout our program.")

    while True:

        print("\n\t=================Variables Menu=================")
        print("\t\t1. Introduction to Variables")
        print("\t\t2. Types of Data in Python")
        print("\t\t3. Explanations/Application")
        print("\t\t4. Exit")
        print("\t================================================")

        pilika = input("\nEnter a number you want to tackle: ")

        # 1. INTRODUCTION TO VARIABLES
        if pilika == "1":

            os.system('cls')
            print("\n=================INTRODUCTION TO VARIABLES=================")
          

            print("\nWhat are Variables?")
            print("\n\tVariables are named containers used to store")
            print("\tinformation or data in a program.")
            
            print("\nWhat is Variable Assignment?")
            print("\n\tVariable assignment is the process of giving")
            print("\ta value to a variable using the equal sign (=).")


            print("\nExample : Creating a Variable")
            print("\nCode:\n\tname = \"Lance\"")
            print("\tprint(name)")

            print("\nOutput:")
            print("\tLance")
            print("-------------------------------------------------")
            print("\nParts of a Variable:")
            print('\tname  =  "Lance"')
            print("\t  |   |      |")
            print("\t  |   |      +-- Value")
            print("\t  |   +--------- Assignment Operator")
            print("\t  +------------- Variable Name")

            input("\nPress ENTER to return to the Variables Menu...")
            #Types of varibles
        elif pilika == "2":
            os.system('cls')
            print("\n=================Types of Variables=================")
            print("\n.1 String")
            print("\tUsed to store letters, words, sentences, and other characters enclosed in quotation marks.")
            print("\n2. Integer")
            print("\tUsed to store whole numbers without decimal points.")
            print("\n3. Float")
            print("\tUsed to store numbers that contain decimal points.")
            print("\n4. Boolean")
            print("\tUsed to store only two possible values: True or False.")

            print("-"*50)
            print("\t\t\tExamples")
            
            print("\nString")
            print("\nCode:")
            print("\tfruit=\"grapes\"")
            print("\tprint(fruit)")
            print("Output:")
            print("\tgrapes")
            print("-"*50)
            print("\nIntegers")
            print("\nCode:")
            print("\tage=30\n\tprint(age)")
            print("Output:")
            print("\t30")
            print("-"*50)
            print("\nFloat")
            print("\nCode:")
            print("\theight=1.75\n\tprint(height)")
            print("Output:")
            print("\t1.75")
            print("-"*50)
            print("\nBoolean")
            print("\nCode:")
            print("\tis_student=True\n\tprint(is_student)")
            print("Output:")
            print("\tTrue")

            input("\nPress ENTER to return to the Variables Menu...")

        elif pilika =="3" :
            os.system('cls')
            print("=================Explanation/Application=================")
            print("\n1. String")
            print("Code:")
            print('\tname = input("Enter your name: ")')
            print('\tprint("Hello,", name)')
            print("Output:")
            print("\tEnter your name: Lance")
            print("\tHello, Lance")
            print("-"*50)
            print("\n2. Integer")
            print("Code:")
            print('\tage = int(input("Enter your age: "))')
            print('\tprint("Your age is", age)')
            print("Output:")
            print("\tEnter your age: 17")
            print("\tYour age is 17")
            print("-"*50)
            print("\n3. Float")
            print("Code:")
            print('\theight = float(input("Enter your height: "))')
            print('\tprint("Your height is", height)')
            print("Output:")
            print("\tEnter your height: 1.75")
            print("\tYour height is 1.75")
            print("-"*50)
            print("\n4. Boolean")
            print("Code:")
            print("\tis_student = True")
            print('\tprint("Are you a student?", is_student)')
            print("Output:")
            print("\tAre you a student? True")
            print("-"*50)
            print("\n5. Using Variables in Calculations")
            print("Code:")
            print("\tfirst_number = 10")
            print("\tsecond_number = 5")
            print("\ttotal = first_number + second_number")
            print("\tprint(total)")

            print("Output:")
            print("\t15")

            input("\nPress ENTER to return to the Variables Menu...")
        elif pilika == "4" :
            os.system('cls')
            print("\nExiting Lesson 2...")
            break
        else:
            print("\nInvalid choice! Please enter numbers 1-4.")
def operations(lesson3):
    print("\nWELCOME TO THE OPERATOS SECTION!")

    print("\n\tOperations are actions performed on data or values using operators.")
    print("\tThey allow us to perform calculations, compare values, and make decisions in our programs.")

    while True :
        print("\n\t=================OPERATOS MENU=================")
        print("\t\t1.Arithmetic Operations")
        print("\t\t2.Assignment Operations")
        print("\t\t3.Comparison Operations")
        print("\t\t4.Exit")
        print("\t===============================================")

        pilikad2 =input("\nEnter a number you want to tackle: ")
        os.system('cls')
        if pilikad2 == "1":
            print("==============================================")
            print("|             ARITHMETIC OPERATIONS           |")
            print("==============================================")
            print("|       Operator      |       Operation       |")
            print("----------------------------------------------")
            print("|           +         |       Addition        |")
            print("|           -         |      Subtraction      |")
            print("|           *         |     Multiplication    |")
            print("|           /         |       Division        |")
            print("|          //         |     Floor Division    |")
            print("|           %         |       Reminder        |")
            print("|          **         |     Exponentiation    |")
            print("==============================================")

            print("\nExample")
            print("Code:")
            print("\tnum1=10")
            print("\tnum2=5")
            print("\tprint(num1 + num2)\t\t <----Basically Add The Two Numbers")
            print("\tprint(num1 - num2)\t\t <----Substract The Two Numbers")
            print("\tprint(num1 * num2)\t\t <----Multiply The Two Numbers")
            print("\tprint(num1 / num2)\t\t <----Divide The Two Numbers")
            print("\tprint(num1 // num2)\t\t <---Divide Two Numbers And Get The Whole Number (Without The Reminder")
            print("\tprint(num1 % num2)\t\t <----Get The Remainder")
            print("\tprint(num1 ** num2)\t\t <----Raise The First Number To The Power Of The Second Number")

            print("\nOutput:")
            print("\t15")
            print("\t5")
            print("\t50")
            print("\t2.0")
            print("\t2")
            print("\t0")
            print("\t100000")

            input("\nPress ENTER to return to the Operations Menu...")

        elif pilikad2 == "2":
            os.system('cls')
            print("Welcome to Assignment Operations!")

            print("\nAssignment Operations")
            print("\tThese are used to assign values to variables or update their existing values.")

            print("==============================================")
            print("|             ASSIGNMENT OPERATIONS           |")
            print("==============================================")
            print("|       Operator      |        Examples       |")
            print("----------------------------------------------")
            print("|          +=         |        x += 5         |")
            print("|          -=         |        x -= 5         |")
            print("|          *=         |        x *= 5         |")
            print("|          /=         |        x /= 5         |")
            print("|          //=        |        x //= 5        |")
            print("|          %=         |        x %= 5         |")
            print("|          **=        |        x **= 5        |")
            print("==============================================")
            print("\nExamples")
            print("           \t _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ")
            print("Code:     \t|          The Value is 5         |")
            print("\tx=5     |       our x is 5 so 5+5=10      |")
            print("\tx += 5  |     our x is 10 so 10-2 = 8     |")
            print("\tx -= 2  |    our x now is 8,10 * 2 = 16   |")
            print("\tx *= 2   _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ")
            print("\tprint(x)                |")
            print("                          \t|")
            print("Output                    \t|")
            print("\t16   <-------------------")

            input("\nPress ENTER to return to the Operations Menu...")
        elif pilikad2 == "3":
            os.system('cls')
            print("Welcome To Comparison Operations")

            print("\nComparison Operations")
            print("\tThese are used to compare two values." \
            " The result will always be either True or False.")


            print("=================================================")
            print("|             COMPARISON OPERATIONS              |")
            print("=================================================")
            print("|       Operator      |          Meaning         |")
            print("-------------------------------------------------")
            print("|          ==         |         Equal to         |")
            print("|          !=         |       Not Equal to       |")
            print("|          >          |       Greater than       |")
            print("|          <          |         Less than        |")
            print("|          >=         | Greater than or equal to |")
            print("|          <=         |  Less than or equal to   |")
            print("=================================================")

            print("\nExample")
            print("\nCode:")
            print("\t x = 4")
            print("\t y = 4")
            print("\tprint(x == y)")

            print("\nOutput")
            print("\tTrue")

            print("Now you try.......")

            x = 10
            y = 5
            print("\nCode:")
            print("\tx = 10")
            print("\ty = 5")

            print("\nWhat is the output of the following comparison operations?")
            print("Answer:True or False")

            answer1 = input("1. What is the result of x > y? ")
            if answer1.lower() == "true":
                print("CORRECT!")
            else:
                print("WRONG!")

            answer2 = input("2. What is the result of x < y? ")
            if answer2.lower() == "false":
                print("CORRECT!")
            else:
                print("WRONG!")

            answer3 = input("3. What is the result of x == y? ")
            if answer3.lower() == "false":
                print("CORRECT!")
            else:
                print("WRONG!")

            answer4 = input("4. What is the result of x != y? ")
            if answer4.lower() == "true":
                print("CORRECT!")
            else:
                print("WRONG!")

            print("You Learning Something Keep it up")

            input("\nPress ENTER to return to the Operations Menu...")

        elif pilikad2 == "4":
            os.system('cls')
            print("\nExiting Lesson 3...")
            break
        else:
            print("\nInvalid choice! Please enter numbers 1-4.")

def conditionals(lesson4):
    print("\nWELCOME TO THE CONDITIONAL STATEMENT!")

    
    print("\tA conditional statement is a part of a program that makes a decision based on a condition.")
    print("\tIt tells the computer what to do depending on whether something is TRUE or FALSE.")
    while True:

        print("\n\t========== Conditional Menu ==========")
        print("\t\t1.Basic Condition")
        print("\t\t2.Nested Condition")
        print("\t\t3.Exit")
        print("\t======================================")

        pilikad3=input("\nEnter a number you want to tackle: ")

        if pilikad3 == "1":
            os.system('cls')
            print("Welcome to Basic Condition Statement")

            print("\n1. IF STATEMENT")
            print("\tExecutes a block of code if the condition is True.")

            print("\nCode:")
            print("\tage = 18")
            print("\tif age >= 18:")
            print('\t    print("You are an adult.")')

            print("\nOutput:")
            print("\tYou are an adult.")

            print("\n2. IF-ELSE STATEMENT")
            print("\tProvides an alternative action if the condition is False.")

            print("\nCode:")
            print("\tscore = 70")
            print("\tif score >= 75:")
            print('\t    print("Passed!")')
            print("\telse:")
            print('\t    print("Failed!")')

            print("\nOutput:")
            print("\tFailed!")

            print("\n3. IF-ELIF-ELSE STATEMENT")
            print("\tAllows the program to check multiple conditions.")
            print("\nCode:")
            print("\tscore = 90")
            print("\tif score >= 90:")
            print('\t    print("Excellent!")')
            print("\telif score >= 75:")
            print('\t    print("Passed!")')
            print("\telse:")
            print('\t    print("Failed!")')

            print("\nOutput:")
            print("\tExcellent!")

            print("\nRemember:")
            print("\tif   - Checks the first condition.")
            print("\telif - Checks another condition if the previous one is False.")
            print("\telse - Executes if all previous conditions are False.")

            input("\nPress ENTER to return to the Conditionals Menu...")

        elif pilikad3 == "2" :
            os.system('cls')
            print("Welcome to Nested Condition")
            print("\nWhat are Nested Conditionals?")
            print("\tNested conditionals happen when an if statement")
            print("\tis placed inside another if statement.")

            print("\nExample:")
            print("\nCode:")
            print("\tage = 18")
            print("\thas_id = True")
            print("\tif age >= 18:")
            print("\t    if has_id:")
            print('\t        print("You meet the requirements.")')
            print("\t    else:")
            print('\t        print("Please present your ID.")')
            print("\telse:")
            print('\t    print("You do not meet the age requirement.")')

            print("\nOutput:")
            print("\tYou meet the requirements.")

            print("\nExplanation:")
            print("\tFirst, the program checks if the age is 18 or above.")
            print("\tIf True, it checks whether the person has an ID.")
            print("\tIf both conditions are True, it displays the message.")

        elif pilikad3 == "3" :
            os.system('cls')
            print("\nExiting Lesson 4...")
            break
        else:
            print("\nInvalid choice! Please enter numbers 1-3")
def loops(lesson5):
    print("\nWELCOME TO THE LOOPS SECTION!")

    print("\tA loop is a programming structure that allows a program ")
    print("\tto repeat a block of code multiple times as long as a certain condition is met.")
    while True:
    
        print("\n\t============= Loop Menu ==============")
        print("\t\t  1.Basic Loop")
        print("\t\t  2.While Loop")
        print("\t\t  3.Exit")
        print("\t======================================")

        pilikad4=input("\nEnter a number you want to tackle: ")

        if pilikad4 == "1":
            os.system('cls')
            print("Welcome to basic looping")
            print("\nParts of a For Loop:")
            print("\tfor i in range(1, 6):")
            print("\t|   |          |  |")
            print("\t|   |          |  +-- Stop Value")
            print("\t|   |          +------ Starting Value")
            print("\t|   +----------------- Loop Variable")
            print("\t+--------------------- For Keyword")
            print("\n\tprint(i) = Output")

            print("\nExample")
            print("\nCode:")
            print("\tfor i in range(1,7):")
            print("\t   print(i) <------it should be indented")
            print("Output")
            print("\t1")
            print("\t2")
            print("\t3")
            print("\t4")
            print("\t5")
            print("\t6")
            print("\tWhy it stop in 6 instead of 7?")
            print("\tIn Python, the stop value in range() is not included.")
            print("\tThis means Python starts counting from 1 but stops in 7")

            print("\nAnother Example")
            print("\nCode:")
            print("\tfor i in range(1, 7, 2):")
            print("\t    print(i)")

            print("\nOutput:")
            print("\t1")
            print("\t3")
            print("\t5")

            print("\nWhy does it display 1, 3, and 5?")
            print("\tThe number 2 is the STEP VALUE.")
            print("\tIt tells Python how much to increase the")
            print("\tvalue in every repetition.")

            print("\nRemember:")
            print("\trange(start, stop, step)")
            print("\tstart = Where counting begins")
            print("\tstop  = Where counting stops (not included)")
            print("\tstep  = How much the number increases or decreases")

            input("\nPress ENTER to return to the Loops Menu...")

        elif pilikad4 == "2":
            os.system('cls')
            print("Welcome to while loop")

            print("\nCode:")
            print('\tkaya = True')
            print('\twhile kaya == True:')
            print('\t    ask = input("Kaya pa ba? (yes/no): ")')
            print('\t    if ask.lower() == "yes":')
            print('\t        print("GO GO GO GO!")')
            print('\t        continue')
            print('\t    else:')
            print('\t        print("Pahinge muna ikaw!")')
            print('\t        break')

            print("\nHow does the While Loop work?")
            print("\t1. kaya = True")
            print("\t   - Allows the loop to start.")
            print("\t2. while kaya == True:")
            print("\t   - Repeats the code while the condition is TRUE.")
            print("\t3. input()")
            print("\t   - Asks the user if they can continue.")
            print("\t4. if ask.lower() == 'yes':")
            print("\t   - Checks if the user's answer is yes.")
            print("\t5. continue")
            print("\t   - Repeats the loop.")
            print("\t6. break")
            print("\t   - Stops the loop immediately.")

            print("\nOutput:")
            print("\n\tKaya pa ba? (yes/no): yes")
            print("\tGO GO GO GO!")

            print("\n\tKaya pa ba? (yes/no): yes")
            print("\tGO GO GO GO!")

            print("\n\tKaya pa ba? (yes/no): no")
            print("\tPahinge muna ikaw!")

            input("\nPress ENTER to return to the Loops Menu...")

        elif pilikad4 == "3" :
            os.system('cls')
            print("\nExiting Lesson 5...")
            break
        else:
            print("\nInvalid choice! Please enter numbers 1-3")

def listdicto(lesson6):
    print("\nWELCOME TO LIST AND DICTIONARY SECTION")
    print("\n\tA list is useful because it allows us to store multiple items in one variable, \n\tmaking information easier to organize and manage")
    print("\n\tA dictionary is useful because it stores related information using key-value pairs,\n\tmaking it easier to find specific data.")
    while True:
        print("\n\t============= MENU =============")
        print("\t\t    1.List")
        print("\t\t    2.Dictionary")
        print("\t\t    3.Exit")
        print("\t================================")

        pilikad5=input("\nEnter a number you want to tackle: ")

        if pilikad5 == "1":
            os.system('cls')
            print("WELCOME TO THE LIST SECTION")

            print("\n\tlist is a data structure in Python that allows you to store multiple items")
            print("\tor values in a single variable. It is written using square brackets [],\n\tand each item is separated by a comma.")

            print("\t==============================================")
            print("\t|               LIST FUNCTIONS               |")
            print("\t==============================================")
            print("\t|    Function       |         Meaning        |")
            print("\t----------------------------------------------")
            print("\t|    append()       |  Add item at the end   |")
            print("\t|    insert()       |  Add item at position  |")
            print("\t|    remove()       |  Remove specific item  |")
            print("\t|    pop()          |  Remove item by index  |")
            print("\t|    len()          |  Count total items     |")
            print("\t==============================================")

            print("\nExamples")
            print("\nExample: append()")
            print("\nCode:")
            print('\tnames = ["Lance", "John", "Mark"]')
            print('\tnames.append("David")')
            print("\tprint(names)")
            print("\nOutput:")
            print("\t['Lance', 'John', 'Mark', 'David']")

            print("\nExample: insert()")
            print("\nCode:")
            print('\tnames = ["Lance", "John", "Mark"]')
            print('\tnames.insert(1, "David")')
            print("\tprint(names)")
            print("\nOutput:")
            print("\t['Lance', 'David', 'John', 'Mark']")
            print("\nWhy is David not in the first position?")
            print("\tBecause python start counting 0, not 1")
            print("\tIndex:   0       1       2")
            print("\tItems:  Lance   John    Mark")

            print("\nDifference between append() and insert():")
            print("\tappend() - Adds an item automatically at the end.")
            print("\tinsert() - Adds an item at a specific position using an index.")

            print("\nExample: remove()")
            print("\nCode:")
            print('\tnames = ["Lance", "John", "Mark"]')
            print('\tnames.remove("John")')
            print("\tprint(names)")
            print("\nOutput:")
            print("\t['Lance', 'Mark']")

            print("\nExample: pop()")
            print("\nCode:")
            print('\tnames = ["Lance", "John", "Mark"]')
            print("\tnames.pop(1)")
            print("\tprint(names)")
            print("\nOutput:")
            print("\t['Lance', 'Mark']")

            print("\nDifference between remove() and pop():")
            print("\tremove() - Removes a specific item using its value.")
            print("\tpop() - Removes an item using its index or position.")

            print("\nExample: len()")
            print("\nCode:")
            print('\tnames = ["Lance", "John", "Mark"]')
            print("\tprint(len(names))")
            print("\nOutput:")
            print("\t3")
            print("\nExplanation:")
            print("\tlen() counts the total number of items in the list.")

            input("\nPress ENTER to return to the List and Dictionary Menu...")
        elif pilikad5 == "2":
            os.system('cls')
            print("WELCOME TO DICTIONARY SECTION")

            print("\tdictionary is a data structure that stores information in key-value pairs. \n\tEach key has a corresponding value.")

            print("\nExample:")
            print('\tstudent = {"name": "Lance", "age": 18, "course": "BSIT"}')

            print("\nKey and Value:")
            print('\t"name" = Key')
            print('\t"Lance" = Value')
            print('\t"age" = Key')
            print('\t18 = Value')
            print('\t"course" = Key')
            print('\t"BSIT" = Value')

            print("\nCode:")
            print('\tstudent = {"name": "Lance", "age": 18, "course": "BSIT"}')
            print("\tprint(student[\"age\"])")

            print("\nOutput:")
            print("\t18")

            print("\nRemember:")
            print("\tDictionary uses curly brackets {}.\n\tWhile List uses square brackets [].")

            input("\nPress ENTER to return to the List and Dictionary Menu...")

        elif pilikad5 == "3" :
            os.system('cls')
            print("\nExiting Lesson 6...")
            break
        else:
            print("\nInvalid choice! Please enter numbers 1-3")


def functions(lesson7):
    print("\nWELCOME TO THE FUNCTION SECTION!")

    print("\n\tFunctions are important because they make our programs easier to write, understand, and manage.")
    print("\tInstead of repeating the same instructions, we can create a function once and use it whenever we need it.")

    while True:
        print("\n\t========== FUNCTION MENU ==========")
        print("\t\t1. Function Definition")
        print("\t\t2. Function Examples")
        print("\t\t3. Exit")
        print("\t===================================")
        pilikad6 = input("\nEnter a number you want to tackle: ")

        if pilikad6 == "1":
            os.system('cls')
            print("\nWhat is a Function?")
            print("\tA function is a reusable block of code")
            print("\tthat performs a specific task.")
            print("\tIt helps us avoid writing the same code repeatedly.")

            print("\nParts of a Function:")
            print('\tdef greet(name):')
            print('\t|    |     |')
            print('\t|    |     +-- Parameter')
            print('\t|    +-------- Function Name')
            print('\t+------------- def Keyword')
            print('\t              : Colon')
            print("\nCode:")
            print("\tdef greet(name):")
            print('\t\tprint("Hello", name)')
            print('\tgreet("Lance") <-------- executes the function.')

            print("\nOutput:")
            print("\tHello Lance")
            input("\nPress ENTER to return to the List and Dictionary Menu...")

        elif pilikad6 == "2":
            os.system('cls')
            print("\n========== FUNCTION EXAMPLES ==========")

            print("\nExample 1: Basic Function")
            print("\nCode:")
            print("\tdef greet(name):")
            print('\t\tprint("Hello", name)')
            print('\tgreet("Lance")')

            print("\nOutput:")
            print("\tHello Lance")

            print("\nExplanation:")
            print("\tThe greet function receives a name through its parameter.")
            print("\tWhen we call greet('Lance'), it displays Hello Lance.")

            print("\nExample 2: Function with Return Value")
            print("\nCode:")
            print('\tnum = int(input("Enter a number ---> "))')
            print("\tdef factorial_ko_ito(tamang_sagot):")
            print("\t\tfact = 1")
            print("\t\tfor x in range(tamang_sagot, 0, -1):")
            print("\t\t\tfact *= x")
            print("\t\treturn fact")
            print("\tprint('Output:', factorial_ko_ito(num))")

            print("\nOutput:")
            print("\tEnter a number ---> 5")
            print("\tOutput: 120")

            print("\nExplanation:")
            print("\tThe function receives a number through its parameter.")
            print("\tThe for loop calculates its factorial.")
            print("\tThe return keyword sends the answer back.")
            print("\tFinally, print() displays the result.")

            input("\nPress ENTER to return to the List and Dictionary Menu...")

        elif pilikad6 == "3":
            os.system('cls')
            print("\nExiting Lesson 7...")
            break
        else:
            print("\nInvalid choice! Please enter numbers 1-3")