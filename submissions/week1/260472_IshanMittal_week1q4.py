"""
Question 4: Pure-strategy Nash Equilibria of a 2x2 game.

Payoff matrix format: payoffs[row][col] = (player1_payoff, player2_payoff)
Rows    = Player 1 actions (index 0, 1)
Columns = Player 2 actions (index 0, 1)
"""

# ---- Game from the question ------------------------------------------------
#              L        R
#      U    (3, 2)   (1, 4)
#      D    (2, 1)   (4, 3)
GAME_Q4 = [
    [(3, 2), (1, 4)],
    [(2, 1), (4, 3)],
]
ROW_LABELS = ["U", "D"]
COL_LABELS = ["L", "R"]


# ---- (a) Function accepting a 2x2 payoff matrix ----------------------------
def find_pure_nash(payoffs, row_labels=("Row 0", "Row 1"), col_labels=("Col 0", "Col 1")):
    """Return a list of (row_index, col_index) pure-strategy Nash Equilibria."""
    # TODO: call p1_best_responses and p2_best_responses, then intersect them (d)
    best_p1 = p1_best_responses(payoffs)
    best_p2 = p2_best_responses(payoffs)
    pure_nash = list(best_p1 & best_p2)
    return pure_nash

# ---- (b) Player 1's best response for each column --------------------------
def p1_best_responses(payoffs):
    """For each column j, return the set of rows that maximise Player 1's payoff."""
    # TODO
    best = set()
    for j in range(len(payoffs[0])):
        p1_best = max(payoffs[i][j][0] for i in range(len(payoffs)))
        for i in range(len(payoffs)):
            if payoffs[i][j][0] == p1_best:
                best.add((i, j))

    return best


# ---- (c) Player 2's best response for each row -----------------------------
def p2_best_responses(payoffs):
    """For each row i, return the set of columns that maximise Player 2's payoff."""
    # TODO
    best = set()
    for i in range(len(payoffs)):
        p2_best = max(payoffs[i][j][1] for j in range(len(payoffs[0])))
        for j in range(len(payoffs[0])):
            if payoffs[i][j][1]==p2_best:
                best.add((i,j))
    return best            


# ---- (e) Print all pure-strategy Nash Equilibria ---------------------------
def print_equilibria(name, payoffs, row_labels, col_labels):
    # TODO: print the equilibria found by find_pure_nash, or say none exist
    print(name)
    pure_nash = find_pure_nash(payoffs)
    if len(pure_nash)==0:
        print("None Exist")
    else:
        for i in range(len(pure_nash)):
            #print(pure_nash[i])
            print("(",row_labels[pure_nash[i][0]],",",col_labels[pure_nash[i][1]],")")

# ---- (f) Test games from the lectures --------------------------------------
# TODO: fill in the payoff matrices
PRISONERS_DILEMMA = [
    [(2, 2), (0, 3)],
    [(3, 0), (1, 1)],
]    # (i)
A_ROWS, A_COLS = ["Q", "F"], ["Q", "F"]

BATTLE_OF_SEXES = [
    [(2, 1), (0, 0)],
    [(0, 0), (1, 2)],
]    # (ii)
B_ROWS, B_COLS = ["B", "S"], ["B", "S"]

STAG_HUNT = [
    [(3, 3), (0, 2)],
    [(2, 0), (2, 2)],
]    # (iii)
C_ROWS, C_COLS = ["S", "H"], ["S", "H"]

MATCHING_PENNIES = [
    [(1, -1), (-1, 1)],
    [(-1, 1), (1, -1)],
]    # (iv)
D_ROWS, D_COLS = ["H", "T"], ["H", "T"]

def main():
    print_equilibria("Question 4 game", GAME_Q4, ROW_LABELS, COL_LABELS)
    # TODO: run the four test games from (f)
    print_equilibria("PRISONERS_DILEMMA", PRISONERS_DILEMMA, A_ROWS, A_COLS)
    print_equilibria("BATTLE_OF_SEXES", BATTLE_OF_SEXES, B_ROWS, B_COLS )
    print_equilibria("STAG_HUNT", STAG_HUNT,C_ROWS, C_COLS)
    print_equilibria("MATCHING_PENNIES", MATCHING_PENNIES, D_ROWS, D_COLS)



# ---- (g) Why there may be no pure-strategy Nash Equilibrium ----------------
# TODO: write your explanation here as a comment or docstring.
#there may be no pyre_strategy nash equilbirum when both players have only exactly opposite aims in such cases mixed nash equilibirum may exist
#in such cases the best respones will never interesect 
#for example in case of matching pennies one player wants the pennies to match and the other player wants the next opposite i.e no pennies to match
#thus in case of matching pennies there is a mixed nash equilibrium

if __name__ == "__main__":
    main()