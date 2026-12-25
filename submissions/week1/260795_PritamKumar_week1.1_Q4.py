# This is solution to Question no 4 of assignment
import numpy as np

# Takes the payoff matrix as input from user
def mat():
    matrix = []
    game_name = input("Enter Game Name")
    row_label = tuple((input("Enter Row Actions").split()))
    col_label = tuple((input("Enter Col Actions").split()))
    print("Enter the Pay off set one by one:")
    for i in range(2):
        row = []
        for j in range(2):
            a,b = input().split()
            row.append((int(a),int(b)))
        matrix.append(row)
    return matrix, game_name, row_label, col_label 

def payoff_mat(matrix, game_name, row_label, col_label):

    player1 = np.zeros((2,2))
    player2 = np.zeros((2,2))

    # Finding Player 1's best response for each column
    for col in range(2):
        if(matrix[0][col][0] > matrix[1][col][0]):
            player1[0][col] = 1
        elif(matrix[0][col][0] < matrix[1][col][0]):
            player1[1][col] = 1
        else:
            player1[0][col], player1[1][col] = 1, 1

    # Finding Player 2's best response for each row
    for row in range(2):
        if(matrix[row][0][1] > matrix[row][1][1]):
            player2[row][0] = 1
        elif(matrix[row][0][1] < matrix[row][1][1]):
            player2[row][1] = 1
        else:
            player2[row][0], player2[row][1] = 1, 1

    count = 0
    print(f"Nash Equilibrium for {game_name} :")
    for i in range(2):
        for j in range(2):
            if(player1[i][j] == 1 and player2[i][j] == 1):
                count +=1
                print(f"({row_label[i]}, {col_label[j]})")

    if count == 0:
        print("No Nash Equilibrium Found")

    return count
# Test Cases in the Question
tests = [
    ("Q4 Matrix", [[(3, 2), (1, 4)], [(2, 1), (4, 3)]], ("U", "D"), ("L", "R")),
    ("Prisoner's Dilemma", [[(2, 2), (0, 3)], [(3, 0), (1, 1)]], ("Q", "F"), ("Q", "F")),
    ("Battle of the Sexes", [[(2, 1), (0, 0)], [(0, 0), (1, 2)]], ("B", "S"), ("B", "S")),
    ("Stag Hunt", [[(3, 3), (0, 2)], [(2, 0), (2, 2)]], ("S", "H"), ("S", "H")),
    ("Matching Pennies", [[(1, -1), (-1, 1)], [(-1, 1), (1, -1)]], ("H", "T"), ("H", "T")),
]

for game_name, matrix, row_label, col_label in tests:
    payoff_mat(matrix, game_name, row_label, col_label)