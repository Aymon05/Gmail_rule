#Import Modules
from random import randint

#Main Board
class Board:
    def __init__(self,spaces):
        
        self.spaces = spaces
    def board(self,player1,player2,num):
        char1 = 'X'
        char2 = 'O'
        
        self.spaces[player1] = char1
        if num < 5:
            self.spaces[player2] = char2
        print("   |   |   ")
        print(self.spaces[0]," |",self.spaces[1],"|",self.spaces[2]," ")
        print("___|___|___")
        print("   |   |   ")
        print(self.spaces[3]," |",self.spaces[4],"|",self.spaces[5]," ")
        print("___|___|___")
        print("   |   |   ")
        print(self.spaces[6]," |",self.spaces[7],"|",self.spaces[8]," ")
        print("   |   |   ")
        
#Classifying Winner       
class Winner:
    def Select_Winner(choice,spaces):
          
#Row wise
        if spaces[0] == 'X' and spaces[1] == 'X' and spaces[2] == 'X':
            if choice == 1:
                print('You won!!')
            else:
                print('Player 1 won!!')
            return 1
        if spaces[3] == 'X' and spaces[4] == 'X' and spaces[5] == 'X':
            if choice == 1:
                print('You won!!')
            else:
                print('Player 1 won!!')
            return 1
        if spaces[6] == 'X' and spaces[7] == 'X' and spaces[8] == 'X':
            if choice == 1:
                print('You won!!')
            else:
                print('Player 1 won!!')
            return 1
 #Cross wise           
        if spaces[0] == 'X' and spaces[4] == 'X' and spaces[8] == 'X':
            if choice == 1:
                print('You won!!')
            else:
                print('Player 1 won!!')
            return 1
        if spaces[2] == 'X' and spaces[4] == 'X' and spaces[6] == 'X':
            if choice == 1:
                print('You won!!')
            else:
                print('Player 1 won!!')
            return 1
#Column Wise
        if spaces[0] == 'X' and spaces[3] == 'X' and spaces[6] == 'X':
            if choice == 1:
                print('You won!!')
            else:
                print('Player 1 won!!')
            return 1
        if spaces[1] == 'X' and spaces[4] == 'X' and spaces[7] == 'X':
            if choice == 1:
                print('You won!!')
            else:
                print('Player 1 won!!')
            return 1
        if spaces[2] == 'X' and spaces[5] == 'X' and spaces[8] == 'X':
            if choice == 1:
                print('You won!!')
            else:
                print('Player 1 won!!')
            return 1
#For Opponent
        #Row wise
        if spaces[0] == 'O' and spaces[1] == 'O' and spaces[2] == 'O':
            if choice == 1:
                print('Computer won!!')
            else:
                print('Player 2 won!!')
            return 1
        if spaces[3] == 'O' and spaces[4] == 'O' and spaces[5] == 'O':
            if choice == 1:
                print('Computer won!!')
            else:
                print('Player 2 won!!')
            return 1
        if spaces[6] == 'O' and spaces[7] == 'O' and spaces[8] == 'O':
            if choice == 1:
                print('Computer won!!')
            else:
                print('Player 2 won!!')
            return 1
 #Cross wise           
        if spaces[0] == 'O' and spaces[4] == 'O' and spaces[8] == 'O':
            if choice == 1:
                print('Computer won!!')
            else:
                print('Player 2 won!!')
            return 1
        if spaces[2] == 'O' and spaces[4] == 'O' and spaces[6] == 'O':
            if choice == 1:
                print('Computer won!!')
            else:
                print('Player 2 won!!')
            return 1
#Column Wise
        if spaces[0] == 'O' and spaces[3] == 'O' and spaces[6] == 'O':
            if choice == 1:
                print('Computer won!!')
            else:
                print('Player 2 won!!')
            return 1
        if spaces[1] == 'O' and spaces[4] == 'O' and spaces[7] == 'O':
            if choice == 1:
                print('Computer won!!')
            else:
                print('Player 2 won!!')
            return 1
        if spaces[2] == 'O' and spaces[5] == 'O' and spaces[8] == 'O':
            if choice == 1:
                print('Computer won!!')
            else:
                print('Player 2 won!!')
            return 1
            
            
 #Main Body
print("Tic-Tac-Toe Game \n1.Enter 1 to play with computer \n2.Enter 2 to play multiplayer")
choice = int
while choice != 1 and choice != 2 :
    try:
        choice = int(input("Enter your choice : "))
    except ValueError:
        print("Enter valid choice!!")
    
winner = Winner
if choice == 1:
    spaces = [' ',' ',' ',' ',' ',' ',' ',' ',' ']
    print("(0-8) are only valid")
    board = Board(spaces)
    invalid = []
    stop = False
    for i in range(5):
        try:
            player_choice = int(input("Enter your position : "))
            
            comp_choice = randint(0,8)
            
            while comp_choice == player_choice or spaces[comp_choice] == 'X' or spaces[comp_choice] == 'O' or comp_choice in invalid:
                comp_choice = randint(0,8)
                print("Passed")
                if i < 5:
                    break
                
            invalid.append(comp_choice)
            
            
            while spaces[player_choice] == 'X' or spaces[player_choice] == 'O':
                player_choice = int(input("Took place previous or invalid input .Enter your position : "))
            print(comp_choice)
            print(invalid)
            board.board(player_choice,comp_choice,i)
            
            stop = winner.Select_Winner(choice,spaces)
            if stop == 1:
                break
                
        except ValueError:
            print("Invalid input")
        except IndexError:
            print("Enter between 1-8")
            
            
if choice == 2:
    spaces = [' ',' ',' ',' ',' ',' ',' ',' ',' ']
    print("(0-8) are only valid")
    board = Board(spaces)
    player2_choice = int
    for i in range(9):
        try:
            player1_choice = int(input("Player1(X) enter your position : "))            
            while spaces[player1_choice] == 'X' or spaces[player1_choice] == 'O':
                player1_choice = int(input("Player1(X) enter your position : "))   
                
            player2_choice = int(input("Player2(O) enter your position  : "))                
            while spaces[player2_choice] == 'X' or spaces[player2_choice] == 'O' or player2_choice == player1_choice and i < 5:
                player2_choice = int(input("Took place previous or invalid input .Enter your position : "))
            
            board.board(player1_choice,player2_choice,i)
            
            stop = winner.Select_Winner(choice,spaces)
            if stop == 1:
                break
            
        except ValueError:
            print("Invalid input")
        except IndexError:
            print("Enter between 1-8")
            

            
     