
#import
import re

#Sign in
def sign_in():
    #Getting Gmail ID from user
    num = ['0','1','2','3','4','5','6','7','8','9']
    tag = '@gmail.com'
    invalid_char = ['!','#', '$', '%', '^', '&', '*', '(', ')', '+','=','(',')',',','$','{','}','[',']','?','■','£','¥','₩','♤','♧','♡','◇','¿']
    gmail_id = input("Enter your Gmail ID : ")
    
    #Rules
    while not gmail_id:
        print("Gmail ID cant be empty")
        gmail_id = input("Enter your Gmail ID : ")
    while gmail_id[0] in num:
        print("Invalid - Started with a number")
        gmail_id = input("Enter your Gmail ID : ")
    while any(char in invalid_char for char in gmail_id):
        print("Invalid characters found!")
        gmail_id = input("Enter your Gmail ID : ")
    while len(gmail_id) > 16 or len(gmail_id) < 6:
        print("Invalid length it must be between 6 and 16")
        gmail_id = input("Enter your Gmail ID : ")
    if tag not in gmail_id:
        gmail_id = gmail_id + tag

    #Getting password from user
    password = input("Enter your password : ")
    #Rules
    while not password:
        print("Password cant be empty")
        password = input("Enter your password : ")
    while len(password) < 6 or len(password) > 15:
        print("Password must be between 6 and 15 characters")
        password = input("Enter your password : ")
    

    # Returning the Gmail_id and password
    print("Your Gmail Id : ",gmail_id)
    return gmail_id, password

#Log in
def log_in(gmail_id, password):
    l_gmail_id = input("Enter your Gmail ID : ")
    while l_gmail_id != gmail_id:
        print("Wrong Gmail ID ")
        l_gmail_id = input("Enter Gmail ID again : ")
    l_password = input("Enter your password : ")
    while l_password != password:
        print("Wrong password ")
        l_password = input("Enter password again : ")
    print("Log in Successful ")

#*********Main body*********
print("Enter your choice (1-3)")
print("1. Sign in")
print("2. Log in")
print("3. Exit")
while 1 == 1:
    try:
        choice = int(input("Enter your choice : "))
        while choice != 1 and choice != 2 and choice != 3:
             print("Invalid choice. Please enter 1, 2, or 3.")
             choice = int(input("Enter your choice : "))

        gone_through_choice1 = False
        if choice == 1:
            gmail_id, password = sign_in()
            print("Sign in successful")
            gone_through_choice1 = True
        choice = int(input("Enter your choice : "))
        while choice ==1 and gone_through_choice1 == True:
            print("You have already signed in")
            choice = int(input("Enter your choice : "))
        
        if choice == 2 and gone_through_choice1 == False:
            print("You didn't sign in yet")
        if choice == 2 and gone_through_choice1 == True:
            log_in(gmail_id, password)
        if choice == 3:
            print("You exit the program")
            break


    except ValueError:
        wrong_c  = True
        print("Invalid input. Please enter a number.")

