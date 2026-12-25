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
    p1_best = p1_best_responses(payoffs)
    p2_best = p2_best_responses(payoffs)

    equilibria = []

    for i in range(2):
        for j in range(2):
            if i in p1_best[j] and j in p2_best[i]:
                """condition for nash equilibrium"""
                equilibria.append((i, j))

    return equilibria



# ---- (b) Player 1's best response for each column --------------------------
def p1_best_responses(payoffs):
    """For each column j, return the set of rows that maximise Player 1's payoff."""
    best_responses = []
    
    for j in range(2):
        maximum = max(payoffs[i][j][0] for i in range(2))
        best_rows = {
            i for i in range(2)
            if payoffs[i][j][0] == maximum
        }
        best_responses.append(best_rows)

    return best_responses


# ---- (c) Player 2's best response for each row -----------------------------
def p2_best_responses(payoffs):
    """For each row i, return the set of columns that maximise Player 2's payoff."""
    best_responses = []

    for i in range(2):
        maximum = max(payoffs[i][j][1] for j in range(2))
        best_cols = {
            j for j in range(2)
            if payoffs[i][j][1] == maximum
        }
        best_responses.append(best_cols)

    return best_responses


# ---- (e) Print all pure-strategy Nash Equilibria ---------------------------
def print_equilibria(name, payoffs, row_labels, col_labels):
    equilibria = find_pure_nash(payoffs, row_labels, col_labels)
    print("\n" + name)

    if len(equilibria) == 0:
        print("No pure-strategy Nash Equilibrium exists.")
    else:
        print("Pure-strategy Nash Equilibria:")
        for i, j in equilibria:
            print(
                "(" + row_labels[i] + ", " + col_labels[j] + ")",
                "with payoffs:", payoffs[i][j]
            )


# ---- (f) Test games from the lectures --------------------------------------
# TODO: fill in the payoff matrices
PRISONERS_DILEMMA = [
    [(2, 2), (0, 3)],
    [(3, 0), (1, 1)]
]   
BATTLE_OF_SEXES = [
    [(2, 1), (0, 0)],
    [(0, 0), (1, 2)]
]   
STAG_HUNT = [
    [(2, 2), (0, 1)],
    [(1, 0), (1, 1)]
]       
MATCHING_PENNIES = [
    [(1, -1), (-1, 1)],
    [(-1, 1), (1, -1)]
]
   


def main():
    print_equilibria("Question 4 game", GAME_Q4, ROW_LABELS, COL_LABELS)
    
    print_equilibria(
        "Prisoner's Dilemma", PRISONERS_DILEMMA, ["Q", "F"], ["Q", "F"]
    )

    print_equilibria(
        "Battle of the Sexes", BATTLE_OF_SEXES, ["B", "S"], ["B", "S"]
    )

    print_equilibria(
        "Stag Hunt",STAG_HUNT,["S", "H"], ["S", "H"]
    )

    print_equilibria(
        "Matching Pennies", MATCHING_PENNIES,["H", "T"],["H", "T"]
    )


# ---- (g) Why there may be no pure-strategy Nash Equilibrium ----------------
# TODO: write your explanation here as a comment or docstring.
"""A pure strategy nash equilibrium is when both the players are simultaneuosly playing their best possible moves ie. neither one has a more favourable option that will make them want to switch. However sometimes this equilibrium is not able to be achieved. For eg. in the matching pennies game, a pure strategy nash equilibria is not possible as each opponent wants to choose the opposite move."""

if __name__ == "__main__":
    main()
