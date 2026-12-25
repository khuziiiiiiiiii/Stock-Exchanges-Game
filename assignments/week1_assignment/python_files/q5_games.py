"""
Question 5: Comparing the Prisoner's Dilemma, Battle of the Sexes and Stag Hunt.

Payoff matrix format: payoffs[row][col] = (player1_payoff, player2_payoff)
"""

# ---- Game A: Prisoner's Dilemma (P1: Q/F, P2: Q/F) -------------------------
GAME_A = [
    [(2, 2), (0, 3)],
    [(3, 0), (1, 1)],
]
A_ROWS, A_COLS = ["Q", "F"], ["Q", "F"]

# ---- Game B: Battle of the Sexes (P1: B/S, P2: B/S) ------------------------
GAME_B = [
    [(2, 1), (0, 0)],
    [(0, 0), (1, 2)],
]
B_ROWS, B_COLS = ["B", "S"], ["B", "S"]

# ---- Game C: Stag Hunt (P1: S/H, P2: S/H) ----------------------------------
GAME_C = [
    [(3, 3), (0, 2)],
    [(2, 0), (2, 2)],
]
C_ROWS, C_COLS = ["S", "H"], ["S", "H"]

GAMES = {
    "A (Prisoner's Dilemma)": (GAME_A, A_ROWS, A_COLS),
    "B (Battle of the Sexes)": (GAME_B, B_ROWS, B_COLS),
    "C (Stag Hunt)": (GAME_C, C_ROWS, C_COLS),
}


# ---- (a) Pure-strategy Nash Equilibria -------------------------------------
def pure_nash(payoffs):
    """Return list of (row, col) index pairs that are pure Nash Equilibria."""
    # TODO (you may reuse your function from q4_nash_equilibria.py)
    pass


# ---- (b) Dominant strategies -----------------------------------------------
def dominant_strategies(payoffs):
    """Return (p1_dominant_row or None, p2_dominant_col or None)."""
    # TODO
    pass


# ---- (c), (d) Multiple equilibria / coordination ---------------------------
# TODO: use pure_nash results to identify games with more than one equilibrium,
#       and the game where coordination is needed to reach the best outcome.


# ---- (e) Why Nash Equilibrium need not be socially optimal -----------------
# TODO: write your explanation here as a comment, with reference to Game A.


# ---- (f) Comparison table --------------------------------------------------
TABLE_COLUMNS = [
    "Game",
    "Dominant strategies",
    "Number of pure Nash Equilibria",
    "Whether cooperation is beneficial",
    "Main strategic challenge",
]


def print_comparison_table():
    # TODO: build and print the table using TABLE_COLUMNS
    pass


def main():
    for name, (payoffs, rows, cols) in GAMES.items():
        print(f"Game {name}")
        # TODO: print equilibria and dominant strategies
    print_comparison_table()


if __name__ == "__main__":
    main()
