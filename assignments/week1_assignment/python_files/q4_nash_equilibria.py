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
    pass


# ---- (b) Player 1's best response for each column --------------------------
def p1_best_responses(payoffs):
    """For each column j, return the set of rows that maximise Player 1's payoff."""
    # TODO
    pass


# ---- (c) Player 2's best response for each row -----------------------------
def p2_best_responses(payoffs):
    """For each row i, return the set of columns that maximise Player 2's payoff."""
    # TODO
    pass


# ---- (e) Print all pure-strategy Nash Equilibria ---------------------------
def print_equilibria(name, payoffs, row_labels, col_labels):
    # TODO: print the equilibria found by find_pure_nash, or say none exist
    pass


# ---- (f) Test games from the lectures --------------------------------------
# TODO: fill in the payoff matrices
PRISONERS_DILEMMA = None   # (i)
BATTLE_OF_SEXES = None     # (ii)
STAG_HUNT = None           # (iii)
MATCHING_PENNIES = None    # (iv)


def main():
    print_equilibria("Question 4 game", GAME_Q4, ROW_LABELS, COL_LABELS)
    # TODO: run the four test games from (f)


# ---- (g) Why there may be no pure-strategy Nash Equilibrium ----------------
# TODO: write your explanation here as a comment or docstring.


if __name__ == "__main__":
    main()
