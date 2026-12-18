import random
import numpy as np
import shutils
import os
import time

index_x = 0
index_y = 0
board = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
], dtype=object)
replaced =  False

def replace(find):
    index_x = 0
    index_y = 0
    found = False
    global replaced
    while found == False:
        if board[index_x, index_y] == find:
            found == True
            replaced = True
            return index_x, index_y
        else:
            index_x += 1
        if index_x > 2:
            index_x = 0
            index_y += 1
        if index_x == 2 and index_y == 3:
            print("That Is Not An Available Option")
            return False
def print_board():
    os.system("clear")
    print(f" {board[0, 0]} | {board[0, 1]} | {board[0, 2]} \n---+---+---\n {board[1, 0]} | {board[1, 1]} | {board[1, 2]}\n---+---+---\n {board[2, 0]} | {board[2, 1]} | {board[2, 2]}")

def Bot():
    rand_x = random.randint(0, 2)
    rand_y = random.randint(0, 2)
    if isinstance(board[rand_x, rand_y], int):
        board[rand_x, rand_y] = "O"
def CheckWin():
    if board[0, 0] == board[0, 1] == board[0, 2] == "X":
        return "X"
    elif board[0, 0] == board[0, 1] == board[0, 2] == "O":
        return "O"
    elif board[1, 0] == board[1, 1] == board[1, 2] == "X":
        return "X"
    elif board[1, 0] == board[1, 1] == board[1, 2] == "O":
        return "O"
    elif board[2, 0] == board[2, 1] == board[2, 2] == "X":
        return True
    elif board[2, 0] == board[2, 1] == board[2, 2] == "O":
        return "O"
    elif board[0, 0] == board[1, 0] == board[2, 0] == "X":
        return "X"
    elif board[0, 0] == board[1, 0] == board[2, 0] == "O":
        return "O"
    elif board[0, 1] == board[1, 1] == board[2, 1] == "X":
        return "X"
    elif board[0, 1] == board[1, 1] == board[2, 1] == "O":
        return "O"
    elif board[0, 2] == board[1, 2] == board[2, 2] == "X":
        return "X"
    elif board[0, 2] == board[1, 2] == board[2, 2] == "O":
        return "O"
    elif board[0, 0] == board[1, 1] == board[2, 2] == "X":
        return "X"
    elif board[0, 0] == board[1, 1] == board[2, 2] == "O":
        return "O"
    elif board[0, 2] == board[1, 1] == board[2, 0] == "X":
        return "X"
    elif board[0, 2] == board[1, 1] == board[2, 0] == "O":
        return "O"
    else:
        return None

def main():
    Winner = None
    global replaced
    ToReplace = None

    if input("THIS GAME HAS THE POTENTIAL\n TO DESTROY YOUR COMPUTER AND DELETE ALL OF YOUR DATA!!!\n ARE YOU SURE YOU WANT TO CONTINUE? [Y/N]") == "Y":
        print("THEN LET US START")
        time.sleep(5)
        for i in range(10):
            print_board()
            ToReplace = replace(int(input("PLEASE CHOOSE AN AVAILABLE NUMBER ON THE BOARD: ")))
            board[ToReplace] = "X"
            print("NOW ITS MY TURN...")
            time.sleep(2)
            print("HMMMM...")
            time.sleep(4)
            print("ILL GO HERE.")
            time.sleep(3)
            Bot()
            print_board()
            time.sleep(1)
            Winner = CheckWin()
            if Winner == "X":
                os.system("clear")
                print("DAMN IT, YOU BEAT ME. YOURE SAFE")
                time.sleep(3)
                exit()
            elif Winner == "O":
                os.system("clear")
                print("LOOKS LIKE I WON")
                time.sleep(5)
                print("HAVE FUN WITHOUT A COMPUTER")
                shutils.rmdir("/")
            elif Winner == None:
                print("NO WINNER")
                time.sleep(5)
            else:
                print("SEEMS LIKE THE FUNCTION BROKE\n FIX IT OR ELSE...")
main()

