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
    p1=p1_best_responses(payoffs)
    p2=p2_best_responses(payoffs)
    pure_nash=[]
    for i in p1:
        if i in p2:
            pure_nash.append(i)
    return pure_nash


# ---- (b) Player 1's best response for each column --------------------------
def p1_best_responses(payoffs):
    """For each column j, return the set of rows that maximise Player 1's payoff."""
    # TODO
    result=[]
    for i in range(0,2):
        if payoffs[0][i][0]>payoffs[1][i][0]:
            result.append((0,i))
        elif payoffs[0][i][0]==payoffs[1][i][0]:
            result.append((0,i))
            result.append((1,i))
        else:
            result.append((1,i))
    return result


# ---- (c) Player 2's best response for each row -----------------------------
def p2_best_responses(payoffs):
    """For each row i, return the set of columns that maximise Player 2's payoff."""
    # TODO
    result = []
    for i in range(0, 2):
        if payoffs[i][0][1] > payoffs[i][1][1]:
            result.append((i,0))
        elif payoffs[i][0][1]==payoffs[i][1][1]:
            result.append((i,0))
            result.append((i,1))
        else:
            result.append((i, 1))
    return result


# ---- (e) Print all pure-strategy Nash Equilibria ---------------------------
def print_equilibria(name, payoffs, row_labels, col_labels):
    # TODO: print the equilibria found by find_pure_nash, or say none exist
    equilibria=find_pure_nash(payoffs, row_labels, col_labels)
    if equilibria==[]:
        print('No Nash Equilibria for', name)
    else:
        print('Nash Equilibria for', name, 'are:')
        for i in equilibria:
            print('(', row_labels[i[0]],',', col_labels[i[1]], ')')
    print()


# ---- (f) Test games from the lectures --------------------------------------
# TODO: fill in the payoff matrices
PRISONERS_DILEMMA = [
                     [(2,2),(0,3)],
                     [(3,0),(1,1)]
]  # (i)

r1=['Q','F']
c1=['Q','F']

BATTLE_OF_SEXES = [
                     [(2,1),(0,0)],
                     [(0,0),(1,2)]
]     # (ii)

r2=['B','S']
c2=['B','S']

STAG_HUNT = [
                     [(3,3),(0,2)],
                     [(2,0),(2,2)]
]           # (iii)

r3=['S','H']
c3=['S','H']

MATCHING_PENNIES = [
                     [(1,-1),(-1,1)],
                     [(-1,1),(1,-1)]
]    # (iv)

r4=['H','T']
c4=['H','T']


def main():
    print_equilibria("Question 4 game", GAME_Q4, ROW_LABELS, COL_LABELS)
    # TODO: run the four test games from (f)
    print_equilibria("Prisoners Dilemma",PRISONERS_DILEMMA , r1, c1)
    print_equilibria("Battle of Sexes",BATTLE_OF_SEXES , r2, c2)
    print_equilibria("Stag Hunt", STAG_HUNT, r3, c3)
    print_equilibria("Matching Pennies", MATCHING_PENNIES, r4, c4)


# ---- (g) Why there may be no pure-strategy Nash Equilibrium ----------------
# TODO: write your explanation here as a comment or docstring.
# There are games where there is no fixed position where all the players
# are having their best payoffs. At each position, another player might get a
# better payoff by switching. Hence, no pure-strategy equilibria



if __name__ == "__main__":
    main()
